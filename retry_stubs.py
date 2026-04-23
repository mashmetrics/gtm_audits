#!/usr/bin/env python3
"""
Retry GTM collection for sites that returned stubs.
Tries to dismiss consent banners and extracts GTM IDs from HTML,
then fetches the container JS directly if needed.
"""

import asyncio
import re
import json
import urllib.request
from pathlib import Path
from playwright.async_api import async_playwright

BASE_DIR = Path(__file__).parent

STUBS = [
    ("1password",         "1Password",                 "https://www.1password.com"),
    ("plymouthrock",      "Plymouth Rock Assurance",   "https://www.plymouthrock.com"),
    ("realtor",           "Realtor.com",               "https://www.realtor.com"),
    ("bmc",               "BMC Software",              "https://www.bmc.com"),
    ("loopnet",           "LoopNet",                   "https://www.loopnet.com"),
    ("livingspaces",      "Living Spaces",             "https://www.livingspaces.com"),
    ("natureconservancy", "The Nature Conservancy",    "https://www.nature.org"),
]

# Consent banner accept button selectors (ordered by specificity)
CONSENT_SELECTORS = [
    # OneTrust
    "#onetrust-accept-btn-handler",
    "button#onetrust-accept-btn-handler",
    ".onetrust-accept-btn-handler",
    # Generic text-based
    "button:has-text('Accept All')",
    "button:has-text('Accept all')",
    "button:has-text('Accept all cookies')",
    "button:has-text('Accept All Cookies')",
    "button:has-text('I Accept')",
    "button:has-text('I agree')",
    "button:has-text('Agree')",
    "button:has-text('Allow all')",
    "button:has-text('Allow All')",
    "button:has-text('OK')",
    "button:has-text('Got it')",
    # CookieBot
    "#CybotCookiebotDialogBodyLevelButtonLevelOptinAllowAll",
    # TrustArc
    ".trustarc-agree-btn",
    "[data-testid='allow-all-button']",
    # Consent.js
    ".js-accept-cookies",
    "#accept-cookies",
    ".accept-all-cookies",
    # Quantcast
    ".qc-cmp2-summary-buttons button:last-child",
]


def fetch_gtm_direct(container_id: str) -> str | None:
    """Directly fetch a GTM container via the public CDN URL."""
    gtm_url = f"https://www.googletagmanager.com/gtm.js?id={container_id}"
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0.0.0 Safari/537.36"
        )
    }
    try:
        req = urllib.request.Request(gtm_url, headers=headers)
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.read().decode("utf-8", errors="replace")
    except Exception as e:
        print(f"        FETCH ERR: {e}")
        return None


async def retry_company(browser, slug: str, company_name: str, url: str, idx: int, total: int):
    out_dir = BASE_DIR / slug
    out_dir.mkdir(exist_ok=True)
    print(f"\n[{idx}/{total}] {company_name} — retry")

    containers: dict[str, str] = {}

    context = await browser.new_context(
        user_agent=(
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0.0.0 Safari/537.36"
        ),
    )
    page = await context.new_page()

    async def handle_response(response):
        try:
            resp_url = response.url
            if "googletagmanager.com/gtm.js" in resp_url:
                m = re.search(r"[?&]id=(GTM-[A-Z0-9]+)", resp_url)
                cid = m.group(1) if m else "GTM-UNKNOWN"
                if cid not in containers:
                    body = await response.text()
                    if body.strip():
                        containers[cid] = body
                        kb = round(len(body.encode()) / 1024, 1)
                        print(f"        GTM : {cid}  ({kb} KB)")
        except Exception:
            pass

    page.on("response", handle_response)

    try:
        await page.goto(url, wait_until="domcontentloaded", timeout=40000)
    except Exception as e:
        print(f"        NAV : {e}")

    await page.wait_for_timeout(3000)

    # Try to click consent button
    for selector in CONSENT_SELECTORS:
        try:
            btn = page.locator(selector).first
            if await btn.is_visible(timeout=1500):
                await btn.click()
                print(f"        CONSENT: clicked '{selector}'")
                await page.wait_for_timeout(3000)
                break
        except Exception:
            pass

    # Extra scroll + dwell
    try:
        await page.evaluate("window.scrollTo(0, document.body.scrollHeight / 2)")
        await page.wait_for_timeout(2000)
    except Exception:
        pass

    await page.wait_for_timeout(4000)

    # Extract GTM IDs from HTML regardless
    gtm_ids_in_html: set[str] = set()
    try:
        html = await page.content()
        gtm_ids_in_html = set(re.findall(r"GTM-[A-Z0-9]+", html))
        if gtm_ids_in_html:
            print(f"        HTML IDs: {', '.join(sorted(gtm_ids_in_html))}")
    except Exception:
        pass

    await context.close()

    # For IDs found in HTML but not captured via response, fetch directly
    for cid in gtm_ids_in_html:
        if cid not in containers:
            print(f"        DIRECT fetch: {cid}")
            js = fetch_gtm_direct(cid)
            if js:
                containers[cid] = js
                kb = round(len(js.encode()) / 1024, 1)
                print(f"        DIRECT ok: {cid}  ({kb} KB)")

    if not containers:
        print(f"        RESULT: still no GTM — stub unchanged")
        return False

    return containers


async def main():
    total = len(STUBS)
    print(f"Retry pass — {total} stubbed companies\n")

    # Import analysis + report functions from main script
    import sys
    sys.path.insert(0, str(BASE_DIR))
    from gtm_audit import analyze_container, generate_readme, AUDIT_DATE

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        for i, (slug, name, url) in enumerate(STUBS, start=1):
            try:
                result = await retry_company(browser, slug, name, url, i, total)
                if result and isinstance(result, dict):
                    out_dir = BASE_DIR / slug
                    for j, (cid, js_text) in enumerate(result.items()):
                        js_fname = "gtm.js" if j == 0 else f"gtm_{j + 1}.js"
                        (out_dir / js_fname).write_text(js_text, encoding="utf-8")
                        print(f"        OUT : {js_fname} saved")

                        analysis = analyze_container(js_text, cid, url)
                        readme   = generate_readme(analysis, name, url)

                        readme_path = out_dir / "README.md"
                        if j == 0:
                            readme_path.write_text(readme, encoding="utf-8")
                        else:
                            existing = readme_path.read_text(encoding="utf-8")
                            readme_path.write_text(
                                existing + f"\n\n---\n\n# Additional Container: {cid}\n\n" + readme,
                                encoding="utf-8",
                            )

                    # Write .claude settings
                    claude_dir = out_dir / ".claude"
                    claude_dir.mkdir(exist_ok=True)
                    first_js = str(out_dir / "gtm.js").replace("\\", "\\\\")
                    settings = {"permissions": {"allow": [
                        f'Bash(grep -oE \'"(name|eventName)":"[^"]{1,100}"\' "{first_js}")'
                    ]}}
                    (claude_dir / "settings.local.json").write_text(
                        json.dumps(settings, indent=2), encoding="utf-8"
                    )
                    print(f"        OUT : README.md written")
            except Exception as e:
                print(f"        ERR : {e}")
        await browser.close()

    print("\nRetry pass complete.")


if __name__ == "__main__":
    asyncio.run(main())

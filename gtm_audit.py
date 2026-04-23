#!/usr/bin/env python3
"""
GTM Audit Script
Automates GTM container collection and audit report generation for a list of URLs.
Uses Playwright to open a real Chromium browser, intercepts GTM responses,
saves each container JS, then generates a structured audit README.
"""

import asyncio
import re
import json
from datetime import date
from pathlib import Path
from playwright.async_api import async_playwright

# ─── Company definitions ───────────────────────────────────────────────────────

COMPANIES = [
    ("1password",         "1Password",                       "https://www.1password.com"),
    ("plymouthrock",      "Plymouth Rock Assurance",         "https://www.plymouthrock.com"),
    ("ascentiumcapital",  "Ascentium Capital",               "https://www.ascentiumcapital.com"),
    ("realtor",           "Realtor.com",                     "https://www.realtor.com"),
    ("progressive",       "Progressive Insurance",           "https://www.progressive.com"),
    ("bmc",               "BMC Software",                    "https://www.bmc.com"),
    ("loopnet",           "LoopNet",                         "https://www.loopnet.com"),
    ("ncino",             "nCino",                           "https://www.ncino.com"),
    ("veteransunited",    "Veterans United Home Loans",      "https://www.veteransunited.com"),
    ("uga",               "University of Georgia",           "https://www.uga.edu"),
    ("atlantafed",        "Federal Reserve Bank of Atlanta", "https://www.atlantafed.org"),
    ("livingspaces",      "Living Spaces",                   "https://www.livingspaces.com"),
    ("nordstrom",         "Nordstrom",                       "https://www.nordstrom.com"),
    ("natureconservancy", "The Nature Conservancy",          "https://www.nature.org"),
    ("hermes",            "Hermès",                          "https://www.hermes.com"),
]

BASE_DIR = Path(__file__).parent
AUDIT_DATE = date.today().strftime("%B %d, %Y")

# ─── Tag function → human label ───────────────────────────────────────────────

TAG_FUNCTIONS = {
    "__ua":      "Universal Analytics (UA)",
    "__googtag": "Google Tag (GA4 / Ads Config)",
    "__awct":    "Google Ads Conversion Tracking",
    "__gclidw":  "GCLID Writer",
    "__fls":     "Floodlight Sales",
    "__flsa":    "Floodlight Activity",
    "__flc":     "Floodlight Counter",
    "__rep":     "Google Ads Remarketing",
    "__gcs":     "Google Consent Signal",
    "__ogt":     "Google Tag Config",
    "__sp":      "Scroll Depth Trigger",
    "__cl":      "Click Listener",
    "__et":      "Element Visibility Trigger",
    "__hc":      "History Change Trigger",
    "__lc":      "Link Click Trigger",
    "__cegg":    "Form Submit Listener",
    "__html":    "Custom HTML",
    "__img":     "Custom Image Pixel",
    "__baut":    "Bounce Rate Alteration",
    "__paused":  "Paused Tag",
}

# ─── Third-party vendor domain signatures ─────────────────────────────────────

VENDOR_DOMAINS = {
    "connect.facebook.net":      "Meta / Facebook Pixel",
    "facebook.com/tr":           "Meta / Facebook Pixel (img)",
    "snap.licdn.com":            "LinkedIn Insight Tag",
    "platform.linkedin.com":     "LinkedIn",
    "px.ads.linkedin.com":       "LinkedIn Conversion",
    "analytics.twitter.com":     "Twitter / X Ads",
    "static.ads-twitter.com":    "Twitter / X Ads",
    "alb.reddit.com":            "Reddit Pixel",
    "rdt.li":                    "Reddit Pixel",
    "js.adsrvr.org":             "The Trade Desk",
    "insight.adsrvr.org":        "The Trade Desk",
    "analytics.tiktok.com":      "TikTok Pixel",
    "bat.bing.com":              "Microsoft / Bing Ads",
    "s.pinimg.com":              "Pinterest Tag",
    "ct.pinterest.com":          "Pinterest Tag",
    "dynamic.criteo.com":        "Criteo",
    "static.criteo.net":         "Criteo",
    "cdn.segment.com":           "Segment",
    "api.segment.io":            "Segment",
    "heapanalytics.com":         "Heap Analytics",
    "static.hotjar.com":         "Hotjar",
    "script.hotjar.com":         "Hotjar",
    "widget.intercom.io":        "Intercom",
    "js.hs-analytics.net":       "HubSpot",
    "js.hsforms.net":            "HubSpot Forms",
    "js.hsleadflows.net":        "HubSpot Lead Flows",
    "pi.pardot.com":             "Pardot",
    "munchkin.marketo.net":      "Marketo Munchkin",
    "js.marketo.com":            "Marketo",
    "googleoptimize.com":        "Google Optimize",
    "optimize.google.com":       "Google Optimize",
    "cookielaw.org":             "OneTrust",
    "onetrust.com":              "OneTrust",
    "cookiebot.com":             "Cookiebot",
    "truste.eu":                 "TrustArc",
    "trustarc.com":              "TrustArc",
    "quantserve.com":            "Quantcast",
    "scorecardresearch.com":     "comScore",
    "amazon-adsystem.com":       "Amazon DSP",
    "advertising.amazon.com":    "Amazon Advertising",
    "nr-data.net":               "New Relic",
    "newrelic.com":              "New Relic",
    "datadoghq.com":             "Datadog",
    "fullstory.com":             "FullStory",
    "clarity.ms":                "Microsoft Clarity",
    "luckyorange.net":           "Lucky Orange",
    "mouseflow.com":             "Mouseflow",
    "crazyegg.com":              "Crazy Egg",
    "vwo.com":                   "VWO",
    "ab.tasty.com":              "AB Tasty",
    "appsflyer.com":             "AppsFlyer",
    "branch.io":                 "Branch",
    "adjust.com":                "Adjust",
    "kochava.com":               "Kochava",
    "sc-static.net":             "Snapchat",
    "snapchat.com":              "Snapchat Pixel",
    "bizographics.com":          "LinkedIn Bizographics",
    "tags.tiqcdn.com":           "Tealium",
    "assets.adobedtm.com":       "Adobe Launch",
    "d.turn.com":                "Amobee",
    "nexus.ensighten.com":       "Ensighten",
    "tracking.g2crowd.com":      "G2 Crowd",
    "wistia.com":                "Wistia",
    "vimeo.com":                 "Vimeo",
}

CONSENT_SIGNALS = [
    "ad_storage",
    "analytics_storage",
    "ad_user_data",
    "ad_personalization",
    "functionality_storage",
    "personalization_storage",
    "security_storage",
]

ECOM_EVENTS = [
    "view_item_list",
    "select_item",
    "view_item",
    "add_to_cart",
    "remove_from_cart",
    "view_cart",
    "begin_checkout",
    "add_payment_info",
    "add_shipping_info",
    "purchase",
    "refund",
    "view_promotion",
    "select_promotion",
]

# ─── Analysis ─────────────────────────────────────────────────────────────────

def analyze_container(js_text: str, container_id: str, url: str) -> dict:
    d = {
        "container_id": container_id,
        "url": url,
        "file_size_kb": round(len(js_text.encode("utf-8")) / 1024, 1),
        "line_count": js_text.count("\n") + 1,
        "container_version": None,
        "tags": {},
        "custom_templates": [],
        "ua_ids": [],
        "ga4_ids": [],
        "ads_ids": [],
        "floodlight_ids": [],
        "third_party_vendors": {},
        "events": [],
        "ecommerce_events": [],
        "has_ecommerce": False,
        "consent_signals": [],
        "consent_platform": None,
        "has_linker": False,
        "cross_domain_domains": [],
        "tag_id_count": 0,
    }

    # Container version
    m = re.search(r'"version":"(\d+)"', js_text)
    if m:
        d["container_version"] = m.group(1)

    # Tag function instance counts
    for fn, label in TAG_FUNCTIONS.items():
        count = len(re.findall(re.escape(fn), js_text))
        if count:
            d["tags"][label] = count

    # Custom templates
    d["custom_templates"] = sorted(set(re.findall(r'"function":"(__cvt_[a-f0-9]+)"', js_text)))

    # Property / measurement IDs
    d["ua_ids"]          = sorted(set(re.findall(r'UA-\d+-\d+', js_text)))
    d["ga4_ids"]         = sorted(set(re.findall(r'G-[A-Z0-9]{4,}', js_text)))
    d["ads_ids"]         = sorted(set(re.findall(r'AW-\d{6,}', js_text)))
    d["floodlight_ids"]  = sorted(set(re.findall(r'DC-\d{5,}', js_text)))

    # Numeric tag IDs (rough count via tag_id field)
    tag_ids = set(re.findall(r'"tag_id":(\d+)', js_text))
    if not tag_ids:
        tag_ids = set(re.findall(r',"tid":(\d+)', js_text))
    d["tag_id_count"] = len(tag_ids)

    # Third-party vendors
    all_js_urls = re.findall(r'https?://[^\s\'"\\,\]}\)]+', js_text)
    found_vendors: dict[str, set] = {}
    for u in all_js_urls:
        for domain, vendor in VENDOR_DOMAINS.items():
            if domain in u.lower():
                found_vendors.setdefault(vendor, set()).add(u[:120])
    d["third_party_vendors"] = {k: sorted(v) for k, v in found_vendors.items()}

    # DataLayer events
    raw = set(re.findall(r'"event":"([^"]{2,80})"', js_text))
    raw |= set(re.findall(r'"eventName":"([^"]{2,80})"', js_text))
    d["events"] = sorted(raw)

    # Ecommerce
    d["ecommerce_events"] = [e for e in ECOM_EVENTS if e in js_text]
    d["has_ecommerce"] = bool(d["ecommerce_events"])

    # Consent signals
    d["consent_signals"] = [s for s in CONSENT_SIGNALS if s in js_text]

    # Consent platform
    js_lower = js_text.lower()
    if "optanoncons" in js_lower or "onetrustactivegr" in js_lower or "onetrust" in js_lower:
        d["consent_platform"] = "OneTrust"
    elif "cookieconsent" in js_lower or "cookiebot" in js_lower:
        d["consent_platform"] = "Cookiebot"
    elif "__tcfapi" in js_text:
        d["consent_platform"] = "IAB TCF (CMP unidentified)"
    elif "truste" in js_lower or "trustarc" in js_lower:
        d["consent_platform"] = "TrustArc"
    elif "cookiepro" in js_lower:
        d["consent_platform"] = "CookiePro"

    # Cross-domain linker
    if "_ga_linker" in js_text or ("linker" in js_lower and "domain" in js_lower):
        d["has_linker"] = True
    for match in re.findall(r'"domains":\[([^\]]+)\]', js_text):
        d["cross_domain_domains"].extend(re.findall(r'"([^"]+\.[^"]+)"', match))
    d["cross_domain_domains"] = sorted(set(d["cross_domain_domains"]))

    return d


def _size_label(kb: float) -> str:
    if kb < 100:
        return "small"
    if kb < 400:
        return "medium-sized"
    return "large"


def build_anomalies(d: dict) -> list[dict]:
    anomalies = []
    n = 1

    has_ua  = any("Universal Analytics" in k for k in d["tags"])
    has_ga4 = any("GA4" in k or "Google Tag" in k for k in d["tags"])

    if has_ua:
        anomalies.append({
            "n": n, "sev": "HIGH",
            "title": "Universal Analytics (UA) Tags Still Active",
            "detail": (
                f"Detected {d['tags'].get('Universal Analytics (UA)', 0)} UA tag(s); "
                f"property IDs: {', '.join(d['ua_ids']) or 'not extractable'}. "
                "Google sunset UA on July 1, 2024 — these tags no longer record hits. "
                "They add dead weight and can confuse analytics consumers."
            ),
            "rec": "Remove all UA tags, UA-scoped variables, and UA-specific triggers. "
                   "Validate GA4 coverage before removal.",
        })
        n += 1

    if has_ua and has_ga4:
        anomalies.append({
            "n": n, "sev": "MEDIUM",
            "title": "Incomplete GA4 Migration — Dual UA + GA4 Configuration",
            "detail": (
                "Both UA and GA4 tag types are present, indicating the GA4 migration is "
                "either in progress or stalled. Historical UA data and GA4 data will diverge."
            ),
            "rec": "Complete the GA4 migration: implement all equivalent GA4 events, validate "
                   "conversion actions, then decommission all UA tags.",
        })
        n += 1

    if len(d["ads_ids"]) > 1:
        anomalies.append({
            "n": n, "sev": "MEDIUM",
            "title": f"Multiple Google Ads Accounts Detected ({len(d['ads_ids'])})",
            "detail": (
                f"Accounts: {', '.join(d['ads_ids'])}. "
                "Multiple accounts in a single container can lead to duplicate conversion "
                "reporting and inflated bid signals."
            ),
            "rec": "Confirm each account is intentional. "
                   "Remove any accounts that are legacy, test, or belong to former agencies.",
        })
        n += 1

    if not d["consent_signals"]:
        anomalies.append({
            "n": n, "sev": "HIGH",
            "title": "Google Consent Mode v2 Not Implemented",
            "detail": (
                "No Google Consent Mode signals (ad_storage, analytics_storage, etc.) "
                "were found in the container. Google Consent Mode v2 has been required for "
                "EU traffic since March 2024 to maintain conversion measurement and modeling."
            ),
            "rec": "Implement Google Consent Mode v2 via a recognised CMP. "
                   "Ensure default state is set before GTM fires.",
        })
        n += 1
    elif d["consent_signals"] and not d["consent_platform"]:
        anomalies.append({
            "n": n, "sev": "MEDIUM",
            "title": "Consent Signals Present But No Recognised CMP Detected",
            "detail": (
                f"Signals found: {', '.join(d['consent_signals'])}. "
                "No recognised CMP (OneTrust, Cookiebot, TrustArc, etc.) was identified. "
                "Consent may be managed by a custom or unrecognised solution."
            ),
            "rec": "Document the CMP in use. Ensure the implementation satisfies "
                   "Google CMP Partner certification requirements.",
        })
        n += 1

    if d["tag_id_count"] > 150:
        anomalies.append({
            "n": n, "sev": "MEDIUM",
            "title": f"High Tag Volume — {d['tag_id_count']} Unique Tag IDs",
            "detail": (
                "Containers exceeding 150 tags are associated with slower page-load "
                "performance (additional JS parse/execute time), higher maintenance burden, "
                "and increased risk of tag conflicts or race conditions."
            ),
            "rec": "Conduct a tag audit. Archive any tag inactive for 90+ days. "
                   "Evaluate whether low-volume tags could be managed server-side.",
        })
        n += 1

    html_count = d["tags"].get("Custom HTML", 0)
    if html_count > 5:
        anomalies.append({
            "n": n, "sev": "LOW-MEDIUM",
            "title": f"High Custom HTML Tag Count ({html_count} tags)",
            "detail": (
                "Custom HTML tags execute arbitrary JavaScript in the page context, "
                "expanding the XSS attack surface and making auditing difficult. "
                f"{html_count} instances were detected."
            ),
            "rec": "Replace Custom HTML tags with first-party tag templates where available. "
                   "Any remaining Custom HTML should be reviewed for injection risks and "
                   "submitted to a security review process.",
        })
        n += 1

    if d["has_linker"] and d["cross_domain_domains"]:
        anomalies.append({
            "n": n, "sev": "INFORMATIONAL",
            "title": "Cross-Domain Linker Active",
            "detail": (
                f"Auto-linker is decorating outbound links to: "
                f"{', '.join(d['cross_domain_domains'])}. "
                "Ensure all destination domains are correctly configured to accept the "
                "linker parameter, otherwise sessions will be broken."
            ),
            "rec": "Test the cross-domain flow end-to-end. "
                   "Confirm destination domains list is current and minimal.",
        })
        n += 1

    for vendor in d["third_party_vendors"]:
        if vendor in ("Reddit Pixel", "Snapchat Pixel", "TikTok Pixel"):
            anomalies.append({
                "n": n, "sev": "INFORMATIONAL",
                "title": f"{vendor} Present",
                "detail": (
                    f"{vendor} is firing from this container. "
                    "Confirm the tag has a consent prerequisite trigger aligned "
                    "with the site's cookie policy."
                ),
                "rec": f"Verify {vendor} fires only when ad_storage consent is granted.",
            })
            n += 1

    return anomalies


# ─── Report generation ────────────────────────────────────────────────────────

def generate_readme(d: dict, company_name: str, url: str) -> str:
    cid = d["container_id"]
    lines = []

    # Header
    lines += [
        f"# GTM Audit: {company_name} — {cid}",
        "",
        f"**Audit Date:** {AUDIT_DATE}  ",
        f"**URL Audited:** {url}  ",
        f"**GTM Container:** `{cid}`  ",
        f"**Container Version:** {d['container_version'] or 'N/A'}  ",
        "",
        "---",
        "",
    ]

    # 1. Executive Summary
    total_instances = sum(d["tags"].values())
    lines += [
        "## 1. Executive Summary",
        "",
        f"`{cid}` is a {_size_label(d['file_size_kb'])} GTM container "
        f"(**{d['file_size_kb']} KB**, {d['line_count']:,} lines) deployed on **{company_name}**. "
        f"The container exposes **{len(d['tags'])} distinct tag function type(s)** "
        f"({total_instances} total function references), "
        f"**{len(d['third_party_vendors'])} third-party vendor(s)**, "
        f"and **{len(d['events'])} unique dataLayer event name(s)**.",
        "",
    ]
    if d["ua_ids"]:
        lines.append(
            f"Universal Analytics properties ({', '.join(d['ua_ids'])}) are still present "
            "and should be removed — UA stopped recording hits on July 1, 2024."
        )
    if d["ga4_ids"]:
        lines.append(f"GA4 measurement ID(s) detected: {', '.join(d['ga4_ids'])}.")
    if d["ads_ids"]:
        lines.append(f"Google Ads conversion account(s): {', '.join(d['ads_ids'])}.")
    if d["consent_platform"]:
        lines.append(f"Consent is managed via **{d['consent_platform']}**.")
    elif d["consent_signals"]:
        lines.append("Consent signals are present but the CMP platform was not identified.")
    else:
        lines.append(
            "**No Google Consent Mode v2 signals were detected** — this is a high-priority gap."
        )
    if d["has_ecommerce"]:
        lines.append(
            f"Ecommerce tracking is active with {len(d['ecommerce_events'])} GA4 "
            f"ecommerce event(s) present."
        )
    lines += ["", "---", ""]

    # 2. Container Overview
    lines += [
        "## 2. Container Overview",
        "",
        "| Attribute | Value |",
        "|-----------|-------|",
        f"| Container ID | `{cid}` |",
        f"| Container Version | {d['container_version'] or '—'} |",
        f"| File Size | {d['file_size_kb']} KB |",
        f"| Line Count | {d['line_count']:,} |",
        f"| Unique Tag IDs (approx) | {d['tag_id_count'] or '—'} |",
        f"| Tag Function Types | {len(d['tags'])} |",
        f"| Custom Templates | {len(d['custom_templates'])} |",
        f"| Third-Party Vendors | {len(d['third_party_vendors'])} |",
        f"| Ecommerce Tracking | {'Yes — ' + str(len(d['ecommerce_events'])) + ' event(s)' if d['has_ecommerce'] else 'No'} |",
        f"| Consent Platform | {d['consent_platform'] or 'Not detected'} |",
        f"| Consent Mode Signals | {len(d['consent_signals'])} / {len(CONSENT_SIGNALS)} |",
        f"| Cross-Domain Linker | {'Yes' if d['has_linker'] else 'No'} |",
        "",
        "---",
        "",
    ]

    # 3. Tags & Vendors Inventory
    lines += ["## 3. Tags & Vendors Inventory", ""]

    # Helper to bucket tags
    def _google_tag(k):
        return any(kw in k for kw in [
            "Universal Analytics", "Google Tag", "Google Ads", "Floodlight",
            "GCLID", "Remarketing", "Consent Signal", "Bounce",
        ])
    def _trigger_tag(k):
        return any(kw in k for kw in [
            "Click", "Listener", "History", "Scroll", "Visibility", "Form", "Trigger",
        ])
    def _utility_tag(k):
        return any(kw in k for kw in ["Custom HTML", "Custom Image", "Pixel", "Config", "Paused"])

    google_tags  = {k: v for k, v in d["tags"].items() if _google_tag(k)}
    trigger_tags = {k: v for k, v in d["tags"].items() if _trigger_tag(k)}
    utility_tags = {k: v for k, v in d["tags"].items() if _utility_tag(k)}
    other_tags   = {k: v for k, v in d["tags"].items()
                    if not _google_tag(k) and not _trigger_tag(k) and not _utility_tag(k)}

    def _tag_table(tag_dict):
        if not tag_dict:
            return ["_None detected._", ""]
        rows = ["| Tag Type | Count |", "|----------|-------|"]
        for name, count in sorted(tag_dict.items()):
            rows.append(f"| {name} | {count} |")
        rows.append("")
        return rows

    lines += ["### 3.1 Google Tags", ""] + _tag_table(google_tags)
    lines += ["### 3.2 Trigger / Detection Tags", ""] + _tag_table(trigger_tags)
    lines += ["### 3.3 Utility & Misc Tags", ""] + _tag_table({**utility_tags, **other_tags})

    lines += ["### 3.4 Custom Vendor Templates", ""]
    if d["custom_templates"]:
        lines += ["| Template ID |", "|-------------|"]
        for tmpl in d["custom_templates"]:
            lines.append(f"| `{tmpl}` |")
        lines.append("")
    else:
        lines += ["_No custom vendor templates detected._", ""]

    lines += ["### 3.5 Third-Party Vendors", ""]
    if d["third_party_vendors"]:
        lines += ["| Vendor | Sample Endpoint |", "|--------|-----------------|"]
        for vendor, urls in sorted(d["third_party_vendors"].items()):
            lines.append(f"| {vendor} | `{urls[0]}` |")
        lines.append("")
    else:
        lines += ["_No third-party vendor scripts detected._", ""]

    lines += ["---", ""]

    # 4. Conversion Tracking
    lines += ["## 4. Conversion Tracking", ""]
    if d["ads_ids"] or d["floodlight_ids"]:
        if d["ads_ids"]:
            lines += ["**Google Ads Accounts:**", ""]
            for a in d["ads_ids"]:
                lines.append(f"- `{a}`")
            lines.append("")
        if d["floodlight_ids"]:
            lines += ["**Floodlight / Campaign Manager IDs:**", ""]
            for f in d["floodlight_ids"]:
                lines.append(f"- `{f}`")
            lines.append("")
        conv_tags = d["tags"].get("Google Ads Conversion Tracking", 0)
        fls_tags  = (d["tags"].get("Floodlight Sales", 0)
                     + d["tags"].get("Floodlight Activity", 0)
                     + d["tags"].get("Floodlight Counter", 0))
        lines += [
            "| Metric | Value |",
            "|--------|-------|",
            f"| Ads Conversion Tags | {conv_tags} |",
            f"| Floodlight Tags | {fls_tags} |",
            "",
        ]
    else:
        lines += ["_No Google Ads or Floodlight conversion IDs detected._", ""]
    lines += ["---", ""]

    # 5. DataLayer Events
    lines += ["## 5. DataLayer Events", ""]
    if d["events"]:
        display_events = d["events"][:80]
        lines += ["| Event Name |", "|------------|"]
        for e in sorted(display_events):
            lines.append(f"| `{e}` |")
        if len(d["events"]) > 80:
            lines.append(f"| _…and {len(d['events']) - 80} more_ |")
        lines.append("")
    else:
        lines += ["_No explicit `event` keys detected in container source._", ""]
    lines += ["---", ""]

    # 6. Variables & Macros
    lines += [
        "## 6. Variables & Macros",
        "",
        "_Full variable extraction requires decompiling the GTM resource block. "
        "Key identifiers extracted via pattern matching:_",
        "",
        "| Category | Detected Values |",
        "|----------|-----------------|",
        f"| UA Property IDs | {', '.join(d['ua_ids']) or '—'} |",
        f"| GA4 Measurement IDs | {', '.join(d['ga4_ids']) or '—'} |",
        f"| Google Ads IDs | {', '.join(d['ads_ids']) or '—'} |",
        f"| Floodlight / CM IDs | {', '.join(d['floodlight_ids']) or '—'} |",
        "",
        "---",
        "",
    ]

    # 7. Ecommerce Tracking
    lines += ["## 7. Ecommerce Tracking", ""]
    if d["has_ecommerce"]:
        lines += [
            "GA4 Enhanced Ecommerce events are present in the container.",
            "",
            "| Event | Status |",
            "|-------|--------|",
        ]
        for e in ECOM_EVENTS:
            status = "✅ Present" if e in d["ecommerce_events"] else "❌ Not detected"
            lines.append(f"| `{e}` | {status} |")
        lines.append("")
    else:
        lines += ["_No GA4 enhanced ecommerce events detected in container._", ""]
    lines += ["---", ""]

    # 8. Consent & Privacy
    lines += ["## 8. Consent & Privacy", ""]
    if d["consent_platform"]:
        lines += [f"**Consent Management Platform:** {d['consent_platform']}", ""]
    if d["consent_signals"]:
        lines += [
            "**Google Consent Mode v2 signal coverage:**",
            "",
            "| Signal | Detected |",
            "|--------|----------|",
        ]
        for sig in CONSENT_SIGNALS:
            mark = "✅" if sig in d["consent_signals"] else "❌"
            lines.append(f"| `{sig}` | {mark} |")
        lines.append("")
    else:
        lines += [
            "**⚠ No Google Consent Mode v2 signals detected.**",
            "",
            "Consent Mode v2 has been required for EU/EEA traffic since March 6, 2024. "
            "Without it, conversion modelling is unavailable and data may be lost for "
            "users who decline tracking.",
            "",
        ]
    lines += ["---", ""]

    # 9. Cross-Domain Tracking
    lines += ["## 9. Cross-Domain Tracking", ""]
    if d["has_linker"]:
        lines.append("**Cross-domain linker is active.**")
        lines.append("")
        if d["cross_domain_domains"]:
            lines += ["Domains configured for cross-domain linking:", ""]
            for dom in d["cross_domain_domains"]:
                lines.append(f"- `{dom}`")
            lines.append("")
        else:
            lines += [
                "_Domain list could not be extracted from minified source. "
                "Verify domain list in the GTM container UI._",
                "",
            ]
    else:
        lines += ["_No cross-domain linker detected._", ""]
    lines += ["---", ""]

    # 10. Anomalies & Issues
    anomalies = build_anomalies(d)
    lines += ["## 10. Anomalies & Issues", ""]
    if anomalies:
        for a in anomalies:
            lines += [
                f"### 10.{a['n']}. [{a['sev']}] {a['title']}",
                "",
                a["detail"],
                "",
                f"**Recommendation:** {a['rec']}",
                "",
            ]
    else:
        lines += ["_No significant anomalies detected._", ""]
    lines += ["---", ""]

    # 11. Recommendations
    lines += ["## 11. Recommendations Summary", ""]
    if anomalies:
        p1 = [a for a in anomalies if "HIGH"          in a["sev"]]
        p2 = [a for a in anomalies if "MEDIUM"        in a["sev"]]
        p3 = [a for a in anomalies if "LOW" in a["sev"] or "INFORMATIONAL" in a["sev"]]
        if p1:
            lines += ["### P1 — Immediate Action Required", ""]
            for a in p1:
                lines.append(f"- **{a['title']}:** {a['rec']}")
            lines.append("")
        if p2:
            lines += ["### P2 — Address Within 30 Days", ""]
            for a in p2:
                lines.append(f"- **{a['title']}:** {a['rec']}")
            lines.append("")
        if p3:
            lines += ["### P3 — Review / Informational", ""]
            for a in p3:
                lines.append(f"- **{a['title']}:** {a['rec']}")
            lines.append("")
    else:
        lines += ["_No recommendations at this time._", ""]
    lines += ["---", ""]

    # 12. File Statistics
    lines += [
        "## 12. File Statistics",
        "",
        "| Metric | Value |",
        "|--------|-------|",
        f"| Container ID | `{cid}` |",
        f"| Container Version | {d['container_version'] or '—'} |",
        f"| File Size | {d['file_size_kb']} KB |",
        f"| Line Count | {d['line_count']:,} |",
        f"| Unique Tag IDs (approx) | {d['tag_id_count'] or '—'} |",
        f"| Tag Function Types | {len(d['tags'])} |",
        f"| Custom Templates | {len(d['custom_templates'])} |",
        f"| GA4 IDs | {', '.join(d['ga4_ids']) or '—'} |",
        f"| UA IDs | {', '.join(d['ua_ids']) or '—'} |",
        f"| Google Ads IDs | {', '.join(d['ads_ids']) or '—'} |",
        f"| Floodlight IDs | {', '.join(d['floodlight_ids']) or '—'} |",
        f"| Third-Party Vendors | {len(d['third_party_vendors'])} |",
        f"| DataLayer Events | {len(d['events'])} |",
        f"| Ecommerce Events | {len(d['ecommerce_events'])} |",
        f"| Consent Signals Present | {len(d['consent_signals'])} / {len(CONSENT_SIGNALS)} |",
        f"| Anomalies Found | {len(anomalies)} |",
        "",
        "---",
        "",
        f"_Automated GTM audit generated on {AUDIT_DATE}._",
    ]

    return "\n".join(lines)


# ─── Playwright collection ────────────────────────────────────────────────────

async def audit_company(
    browser,
    slug: str,
    company_name: str,
    url: str,
    index: int,
    total: int,
):
    out_dir = BASE_DIR / slug
    out_dir.mkdir(exist_ok=True)
    print(f"\n[{index}/{total}] {company_name}")
    print(f"        URL : {url}")

    containers: dict[str, str] = {}  # GTM-ID → js text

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
                        print(f"        GTM : {cid}  ({kb} KB captured)")
        except Exception:
            pass

    page.on("response", handle_response)

    # Navigate
    try:
        await page.goto(url, wait_until="domcontentloaded", timeout=35000)
    except Exception as nav_err:
        print(f"        NAV : warning — {nav_err}")

    # Scroll to trigger lazy-loaded scripts
    try:
        await page.evaluate("window.scrollTo(0, document.body.scrollHeight / 2)")
        await page.wait_for_timeout(2000)
        await page.evaluate("window.scrollTo(0, 0)")
    except Exception:
        pass

    # Extra dwell for async GTM loads
    await page.wait_for_timeout(4000)

    # Fallback: extract container IDs from HTML (covers noscript iframes / inline snippets)
    try:
        html = await page.content()
        html_ids = set(re.findall(r"GTM-[A-Z0-9]+", html)) - set(containers.keys())
        for cid in html_ids:
            print(f"        HTML: {cid} found in source (no JS response captured)")
    except Exception:
        pass

    await context.close()

    if not containers:
        stub = (
            f"# GTM Audit: {company_name}\n\n"
            f"**Audit Date:** {AUDIT_DATE}  \n"
            f"**URL:** {url}  \n\n"
            "## Result\n\n"
            "No GTM container JavaScript was captured during this audit session.\n\n"
            "**Possible causes:**\n"
            "- A consent banner blocks GTM until user interaction\n"
            "- The site uses server-side GTM (sGTM / Stape)\n"
            "- Bot-detection blocks headless Chromium\n"
            "- GTM is loaded via a custom loader that does not hit `gtm.js`\n\n"
            "**Next steps:**\n"
            "1. Open the URL manually in Chrome with the Network tab open\n"
            "2. Filter requests by `gtm.js`\n"
            "3. Check page source for `GTM-XXXXX` container ID references\n"
        )
        (out_dir / "README.md").write_text(stub, encoding="utf-8")
        print("        OUT : No GTM captured — stub README written")
        return

    # Save containers + generate reports
    for i, (cid, js_text) in enumerate(containers.items()):
        js_fname = "gtm.js" if i == 0 else f"gtm_{i + 1}.js"
        (out_dir / js_fname).write_text(js_text, encoding="utf-8")
        kb = round(len(js_text.encode()) / 1024, 1)
        print(f"        OUT : saved {js_fname}  ({kb} KB)")

        analysis = analyze_container(js_text, cid, url)
        readme   = generate_readme(analysis, company_name, url)

        readme_path = out_dir / "README.md"
        if i == 0:
            readme_path.write_text(readme, encoding="utf-8")
        else:
            existing = readme_path.read_text(encoding="utf-8")
            readme_path.write_text(
                existing + f"\n\n---\n\n# Additional Container: {cid}\n\n" + readme,
                encoding="utf-8",
            )

    # Mirror .claude/settings.local.json from cheesecakefactory pattern
    claude_dir = out_dir / ".claude"
    claude_dir.mkdir(exist_ok=True)
    first_js_path = str(out_dir / "gtm.js").replace("\\", "\\\\")
    settings = {
        "permissions": {
            "allow": [
                f'Bash(grep -oE \'"(name|eventName)":"[^"]{1,100}"\' "{first_js_path}")'
            ]
        }
    }
    (claude_dir / "settings.local.json").write_text(
        json.dumps(settings, indent=2), encoding="utf-8"
    )
    print(f"        OUT : README.md written  ({len(containers)} container(s))")


async def main():
    companies_to_audit = [c for c in COMPANIES if c[0] != "cheesecakefactory"]
    total = len(companies_to_audit)

    print("=" * 60)
    print(f"  GTM Audit Script  —  {AUDIT_DATE}")
    print(f"  {total} companies to process (cheesecakefactory skipped)")
    print("=" * 60)

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        for i, (slug, name, url) in enumerate(companies_to_audit, start=1):
            try:
                await audit_company(browser, slug, name, url, i, total)
            except Exception as e:
                print(f"        ERR : {e}")
                err_dir = BASE_DIR / slug
                err_dir.mkdir(exist_ok=True)
                (err_dir / "README.md").write_text(
                    f"# GTM Audit: {name}\n\n**Error during audit:** `{e}`\n",
                    encoding="utf-8",
                )
        await browser.close()

    print("\n" + "=" * 60)
    print(f"  Done — {total} companies processed.")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())

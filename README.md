# Website Analytics & Tag Audits — 16 Companies

This repository contains individual audit reports for 16 companies, examining how each company tracks visitors, runs advertising, and manages data privacy on their website. Each audit was produced by analyzing the company's live website in a real browser and recording all the tools and platforms communicating in the background during a normal visit.

---

## How to use this repository

Each company has its own folder. Open the folder, then open **README.md** inside it — that is the audit report for that company.

```
loopnet/
  README.md        ← the audit report
  gtm.js           ← raw tag container file (technical, ignore if not needed)
```

The audit reports are written for a technical audience but the opening **Executive Summary** and the **Recommendations** sections at the end of each report are the most relevant for client discussions. The recommendations are grouped by urgency:

- **P1 — Immediate Action Required** — active compliance risks or broken measurement that should be addressed now
- **P2 — Address Within 30 Days** — significant issues that are not emergencies but need a remediation plan
- **P3 — Review / Informational** — lower-priority items worth discussing

---

## Company Summary

| Company | Folder | Tag System | Key Finding | Audit Status |
|---------|--------|------------|-------------|--------------|
| 1Password | `1password/` | Google Tag Manager (server-side) | Strong privacy setup — best consent implementation of all 16 sites. Defunct legacy analytics still running. | Full report |
| Plymouth Rock | `plymouthrock/` | Google Tag Manager | Full audit available — see P1/P2 recommendations in report | Full report |
| Ascentium Capital | `ascentiumcapital/` | Google Tag Manager | Full audit available — see P1/P2 recommendations in report | Full report |
| Realtor.com | `realtor/` | Google Tag Manager (server-side) + Adobe Launch | Two separate analytics systems running simultaneously, fragmenting data. No consent management. | Full report |
| Progressive Insurance | `progressive/` | Google Tag Manager | Full audit available — see P1/P2 recommendations in report | Full report |
| BMC Software | `bmc/` | Google Tag Manager (server-side) + Adobe Launch | Two duplicate Floodlight ad accounts causing attribution confusion. Two separate session recording tools running at once. No consent management. | Full report |
| LoopNet | `loopnet/` | Google Tag Manager | **Critical:** visitor IP addresses and precise GPS coordinates are being sent to Google Analytics — a Terms of Service violation with CCPA/GDPR exposure. Legacy analytics running with no data recorded. | Full report |
| nCino | `ncino/` | Google Tag Manager | Full audit available — see P1/P2 recommendations in report | Full report |
| Veterans United | `veteransunited/` | Google Tag Manager | Full audit available — see P1/P2 recommendations in report | Full report |
| Univ. of Georgia | `uga/` | Google Tag Manager | Full audit available — see P1/P2 recommendations in report | Full report |
| Atlanta Fed | `atlantafed/` | Google Tag Manager | Full audit available — see P1/P2 recommendations in report | Full report |
| Living Spaces | `livingspaces/` | Tealium (not Google Tag Manager) | Legacy analytics still running since July 2024 with no data being recorded. No consent management. TikTok pixel completely broken. | Full report |
| Nordstrom | `nordstrom/` | Google Tag Manager | Full audit available — see P1/P2 recommendations in report | Full report |
| Cheesecake Factory | `cheesecakefactory/` | Google Tag Manager | Full audit available — see P1/P2 recommendations in report | Full report |
| The Nature Conservancy | `natureconservancy/` | Tealium (not Google Tag Manager) | No consent management despite confirmed EU visitor traffic — direct GDPR exposure. TikTok pixel broken. | Full report |
| Hermès | `hermes/` | Google Tag Manager | Full audit available — see P1/P2 recommendations in report | Full report |

---

## What the audits cover

Each report examines the following areas:

**What analytics tools are running** — Google Analytics, Adobe Analytics, Amplitude, and others. Reports flag legacy systems that are no longer recording data (Universal Analytics was shut down by Google in July 2024 — several companies are still running it).

**What advertising platforms are active** — Google Ads, Meta/Facebook, LinkedIn, TikTok, Pinterest, Bing, and others. Reports identify duplicate accounts, broken pixels, and platforms that may no longer be needed.

**Privacy and consent compliance** — Whether the site collects visitor consent before activating tracking, and whether that consent is correctly communicated to the advertising platforms. Google required all sites to implement "Consent Mode v2" by March 2024 for EU traffic — many companies in this audit have not done so.

**Data quality issues** — Misconfigured tracking, events firing on the wrong pages, missing ecommerce instrumentation, fragmented reporting across multiple duplicate tools.

**Technical complexity and maintenance risk** — Large, bloated tag containers, duplicate systems running in parallel, legacy code that should have been removed.

---

## Terms you will encounter in the reports

**Tag / Pixel** — A small piece of code embedded in a website that fires a signal to an advertising or analytics platform when a visitor does something (loads a page, clicks a button, makes a purchase).

**Tag Management System (TMS)** — A layer that sits between the website and all those tags. Instead of baking every tag directly into the site code, a TMS lets marketing teams add, change, and remove tags without involving developers. Google Tag Manager and Tealium are the two most common systems — several audited sites use both simultaneously, which creates its own governance risk.

**Server-Side GTM (sGTM)** — A more advanced version of Google Tag Manager where tags are processed on the company's own servers before data is sent to platforms like Google Analytics. This improves data accuracy and first-party cookie longevity. Realtor.com, BMC, and 1Password all use this.

**Google Consent Mode v2** — A Google-required mechanism (mandatory for EU traffic since March 2024) that tells Google's advertising and analytics tools whether a visitor has consented to being tracked. Sites without it lose conversion modeling and risk regulatory exposure.

**Floodlight** — Google's conversion and remarketing tracking system for enterprise advertisers using Campaign Manager 360. Multiple Floodlight "advertiser" accounts at the same company usually indicate account sprawl from agency relationships or acquisitions.

**GA4 / Universal Analytics** — Google Analytics 4 is the current version of Google Analytics. Universal Analytics (UA) was the previous version, shut down permanently in July 2024. Any company still running Universal Analytics tags is running dead code that collects nothing.

**Enhanced Conversions / CAPI** — A privacy-preserving method of sending hashed customer data (email addresses, etc.) to ad platforms to improve offline conversion matching. Mentioned in several audits as either active or recommended.

**GDPR / CCPA** — Major privacy regulations. GDPR covers EU visitors; CCPA covers California residents. Both impose requirements around consent before tracking and penalties for violations. Consent-related findings in these reports carry legal weight, not just technical weight.

---

## Audit methodology and limitations

Audits were conducted by loading each company's homepage in a real Chrome browser and recording all background network requests — the same signals visible to any technical observer watching network traffic during a normal visit. Where possible, the full tag management container file was also fetched and analyzed.

**What this means for client conversations:**
- Findings reflect the homepage only. Checkout flows, account pages, and campaign landing pages may have additional tags or issues not captured here.
- For sites using server-side tag management (Realtor.com, BMC, 1Password, LoopNet), the full tag configuration is not visible from the outside — the reports note what is observable and flag what requires internal access to verify.
- The Nature Conservancy and Living Spaces use Tealium rather than Google Tag Manager — those reports reflect network-level observation of the Tealium-deployed tags rather than a Tealium container export.
- Living Spaces was protected by a Cloudflare security layer that blocked automated analysis — the audit was completed via a manual browser session.

---

*Audits conducted April 23, 2026.*

# GTM Audit: BMC Software — Server-Side GTM + Full Martech Stack Analysis

**Audit Date:** April 23, 2026
**URL Audited:** https://www.bmc.com
**GTM Setup:** Server-side GTM (sGTM) — client-side JS not served from `googletagmanager.com`
**Audit Method:** Playwright full-page network interception

---

## 1. Executive Summary

BMC Software operates a **comprehensive enterprise B2B martech stack** anchored by a **server-side Google Tag Manager (sGTM)** deployment and complemented by **Adobe Launch** (Adobe Experience Platform). The stack spans Google measurement/advertising, LinkedIn CAPI, Microsoft Clarity, Bing Ads, Twitter/X Ads, Crazy Egg, and multiple Floodlight advertisers — a setup typical of a large global enterprise software company running paid campaigns across multiple channels.

Key identifiers: Floodlight/CM accounts `DC-5109118` and `DC-12489098`, Google Ads `AW-1007029649`, Adobe Launch property `26bc0d698f39`, Crazy Egg account `0111/6375`, Microsoft Clarity tag `97221951`, LinkedIn PIDs `2368` + `4383188`, Bing UET tag `97221951`, and Twitter/X Pixel via `oct.js`.

Critical finding: **Google Consent Mode v2 is not implemented**. BMC has enterprise customers across the EU — GDPR and ePrivacy compliance requires consent gating for all marketing and analytics tags firing on european-origin traffic.

---

## 2. Tag Management Infrastructure

| Attribute | Value |
|-----------|-------|
| Primary TMS | Server-side GTM (sGTM) |
| Secondary TMS | Adobe Launch (Adobe Experience Platform) |
| Client-Side GTM | Not loaded from `googletagmanager.com` |
| GTM Container Fingerprints | 3 distinct `gtm=` prefixes (multi-container) |

### GTM Container Fingerprints

| `gtm=` Prefix | Associated Tag IDs |
|---|---|
| `45fe64m2v9189944596` | `DC-5109118` |
| `45fe64m2v9138207152` | `DC-12489098` |
| `45be64m2` | `AW-1007029649` (Ads Remarketing) |

Three distinct container versions indicate either multiple web containers or a web + sGTM pairing. Without GTM interface access, exact container IDs cannot be confirmed.

---

## 3. Full Platform Inventory

### 3.1 Analytics & Measurement

| Platform | ID / Endpoint | Notes |
|----------|---------------|-------|
| GA4 | Not directly observed in homepage traffic | Likely deployed via sGTM |
| Microsoft Clarity | `clarity.ms`, tag `97221951` | Session recording, heatmaps, and rage-click detection |
| Crazy Egg | `script.crazyegg.com/pages/scripts/0111/6375.js` | Account `0111/6375` — heatmap and session recording |

### 3.2 Tag Management

| Platform | Property / Endpoint | Notes |
|----------|---------------------|-------|
| Server-Side GTM | First-party proxy (multiple containers) | Not loaded from `googletagmanager.com` |
| Adobe Launch | `assets.adobedtm.com/26bc0d698f39/acfed7179c9d/launch-20080aa1ed0e.min.js` | Adobe Experience Platform; property `26bc0d698f39`; 20+ RC component scripts deployed |

### 3.3 Google Advertising & Conversion

| Platform | ID / Endpoint | Notes |
|----------|---------------|-------|
| Floodlight (primary) | `ad.doubleclick.net/activity`, `DC-5109118` | src=5109118; `type=lp, cat=mi_al000`; custom vars u4–u9 |
| Floodlight (secondary) | `ad.doubleclick.net/activity`, `DC-12489098` | src=12489098; `type=pagev0, cat=gcm_b0`; path variable u1 |
| Google Ads Remarketing | `www.google.com/rmkt/collect/1007029649/` | `AW-1007029649` — gtag.config event |
| Google Ads Conversion | `www.google.com/ccm/collect` | tids=`AW-1007029649` |

### 3.4 LinkedIn

| Platform | ID / Endpoint | Notes |
|----------|---------------|-------|
| LinkedIn Insight Tag (primary) | `px.ads.linkedin.com`, Partner ID `2368` | B2B audience retargeting and conversion |
| LinkedIn Insight Tag (secondary) | `px.ads.linkedin.com`, Partner ID `4383188` | Second LinkedIn account — confirm ownership |
| LinkedIn CAPI | `px.ads.linkedin.com/wa/` | Conversions API — hashed first-party data for offline conversion matching |

### 3.5 Search & Display Advertising

| Platform | ID / Endpoint | Notes |
|----------|---------------|-------|
| Bing Ads (Microsoft Ads) | `bat.bing.com`, UET tag `97221951` | Universal Event Tracking |
| Twitter / X Ads | `static.ads-twitter.com/oct.js` | X Pixel (formerly Twitter Pixel) — audience building + conversion |

### 3.6 Adobe Experience Cloud

| Component | Endpoint | Notes |
|-----------|----------|-------|
| Adobe Launch Core | `assets.adobedtm.com/26bc0d698f39/acfed7179c9d/launch-20080aa1ed0e.min.js` | Core Launch library |
| Adobe RC Components | `assets.adobedtm.com/...rc.*.js` | 20+ rule component scripts (tag trigger/action implementations) |

---

## 4. Conversion Tracking

| Account | ID | Activity |
|---|---|---|
| Floodlight / CM (primary) | `DC-5109118` (src=5109118) | Landing page activity (`lp / mi_al000`); custom variables u4–u9 |
| Floodlight / CM (secondary) | `DC-12489098` (src=12489098) | Page-view activity (`pagev0 / gcm_b0`); URL path in u1 |
| Google Ads | `AW-1007029649` | Remarketing + conversion tags both present |
| Bing Ads UET | `97221951` | Universal Event Tracking |
| LinkedIn CAPI | `px.ads.linkedin.com/wa/` | Hashed first-party conversion data |
| Twitter/X Pixel | `static.ads-twitter.com/oct.js` | Audience + conversion |

BMC operates an enterprise B2B model — lead generation and demo/contact conversion events are the primary KPIs. The presence of LinkedIn CAPI indicates enhanced offline conversion matching for enterprise sales cycles where leads may close weeks or months after initial web contact.

---

## 5. DataLayer Events

Not directly observable without sGTM container access. Adobe Launch (`launch-20080aa1ed0e.min.js` + 20 RC component scripts) handles client-side event orchestration — this likely feeds into Adobe Experience Platform (AEP) or Adobe Analytics in addition to the Google stack. Page-level Floodlight and Ads signals confirm page_view-equivalent events are firing correctly.

### Floodlight Custom Variables (Observed)

| Variable | Value on Homepage | Notes |
|----------|-------------------|-------|
| `u4` | Empty | Likely populated on content pages |
| `u5` | Empty | Likely populated on content pages |
| `u6` | Empty | Likely populated on content pages |
| `u7` | `9351604a-3b86-4661-aa6d-6f71204ae021` | Page template GUID |
| `u8` | `generic-layout-template` | Page template name |
| `u9` | `Contact Me` | CTA label on page |

---

## 6. Variables & Macros

| Category | Detected Values |
|----------|-----------------|
| UA Property IDs | — |
| GA4 Measurement IDs | Not directly observed (likely via sGTM) |
| Google Ads IDs | `AW-1007029649` |
| Floodlight / CM IDs | `DC-5109118`, `DC-12489098` |
| LinkedIn Partner IDs | `2368`, `4383188` |
| Bing UET Tag | `97221951` |
| Crazy Egg Account | `0111/6375` |
| Adobe Launch Property | `26bc0d698f39` |

---

## 7. Ecommerce Tracking

Not applicable — BMC Software is a B2B enterprise software company. Lead generation, demo requests, and contact-form submissions are the primary conversion events. The Floodlight activity taxonomy (`lp`, `pagev0`, `mi_al000`, `gcm_b0`) and LinkedIn CAPI implementation suggest sophisticated pipeline attribution capabilities.

---

## 8. Consent & Privacy

No consent management platform was observed. All tags fire unconditionally on page load. The `npa=0` parameter in Floodlight requests confirms personalized advertising is active for all visitors, including EU-based enterprise customers.

| Signal | Detected |
|--------|----------|
| `ad_storage` | ❌ |
| `analytics_storage` | ❌ |
| `ad_user_data` | ❌ |
| `ad_personalization` | ❌ |
| `functionality_storage` | ❌ |
| `personalization_storage` | ❌ |
| `security_storage` | ❌ |

**Google Consent Mode v2 is not implemented.** For a global enterprise company with EU customers, this is a significant GDPR and ePrivacy compliance risk. All advertising pixels — LinkedIn, Bing, Twitter/X, Google Ads, Floodlight — fire unconditionally.

---

## 9. Cross-Domain Tracking

No explicit cross-domain linker observed from the homepage. BMC Software may use separate domains for their customer portal (`documents.bmc.com`, `communities.bmc.com`, `support.bmc.com`) — cross-domain session continuity should be audited across these properties.

---

## 10. Anomalies & Issues

### 10.1. [HIGH] Google Consent Mode v2 Not Implemented

All advertising and analytics tags fire unconditionally. BMC has enterprise customers across the EU — GDPR and ePrivacy Directive compliance requires consent gating for non-essential tracking. LinkedIn CAPI, Twitter/X Pixel, Bing UET, Floodlight, and both Crazy Egg and Microsoft Clarity (session recording) all fire without consent.

**Recommendation:** Implement a CMP (OneTrust is common in enterprise B2B) and configure Consent Mode v2 via the sGTM container. Define consent categories for each platform category (analytics, advertising, personalization). Implement default denied state for EU/EEA traffic.

### 10.2. [HIGH] Two Floodlight Advertisers Active — Attribution Risk

`DC-5109118` and `DC-12489098` both fire on every page load from separate Campaign Manager advertisers. Multiple Floodlight advertisers increase CM360 billing, complicate attribution reporting, and likely represent two separate agency or business unit histories. Having two `pageview`-type activities from different advertisers will cause duplicate attribution in any cross-channel reporting.

**Recommendation:** Audit both CM360 accounts with the account owner(s). Confirm which is the authoritative account. Archive the legacy account and consolidate all activities under a single advertiser.

### 10.3. [MEDIUM] Dual LinkedIn Accounts — B2B Attribution Fragmentation

Two LinkedIn Insight Tags are firing from Partner IDs `2368` and `4383188`. These represent either two separate LinkedIn Campaign Manager accounts or a legacy + current account pairing. Dual LinkedIn tags may double-count conversions in LinkedIn reporting and create audience overlap in retargeting campaigns.

**Recommendation:** Confirm both LinkedIn Partner IDs are intentionally active. If one is from a previous agency or legacy setup, remove it. LinkedIn CAPI should route to the active, authoritative account only.

### 10.4. [MEDIUM] Adobe Launch + sGTM — Dual TMS Governance Risk

Running both Adobe Launch and sGTM in parallel creates a dual-TMS environment. Without clear ownership boundaries, tags may be deployed from either system without visibility into the other, increasing the risk of duplicate tracking, conflicting trigger conditions, and audit gaps.

**Recommendation:** Document which platform owns which tag category (e.g., Adobe owns Adobe Analytics/AEP integrations; sGTM owns Google stack). Establish a governance process requiring cross-team sign-off for any new tag deployment across either TMS.

### 10.5. [MEDIUM] Three GTM Container Fingerprints — Multi-Container Setup

Three distinct `gtm=` container signatures appear in collect calls. Multi-container setups increase tag conflict risk, create governance complexity, and can produce duplicate firing of conversion events.

**Recommendation:** Identify all active GTM containers in the GTM interface. Document the purpose of each container and owner. Consolidate where possible.

### 10.6. [MEDIUM] Dual Session Recording Tools — Crazy Egg + Microsoft Clarity

Both Crazy Egg (`script.crazyegg.com`) and Microsoft Clarity (`clarity.ms`) are active simultaneously. These tools both capture session recordings, heatmaps, and user interaction data — running both creates redundant data collection, increases page-load overhead, and requires two separate DPAs.

**Recommendation:** Evaluate which session recording tool is actively used by the UX/analytics team. Remove the unused tool. If both are needed, document the use case for each.

### 10.7. [MEDIUM] sGTM Container Not Auditable Without Server Access

The server-side container configuration, tag inventory, trigger logic, and data transformation rules cannot be determined from client-side network interception.

**Recommendation:** Conduct a full sGTM container audit via GTM Preview mode. Export container JSON for version-controlled backup. Specifically review consent gate sequencing — confirm no tags fire before consent defaults are applied.

### 10.8. [LOW] Floodlight Custom Variables u4–u6 Empty on Homepage

Variables u4, u5, and u6 are empty on the homepage but appear to be expected to carry data on content pages. If these variables are missing on any page where they are required, conversion data will be incomplete in CM360 reporting.

**Recommendation:** Validate u4–u6 population logic across all page templates (homepage, product, blog, contact). Document the expected value for each variable per page type.

---

## 11. Recommendations Summary

### P1 — Immediate Action Required

- **No Consent Mode v2:** Implement CMP + sGTM Consent Mode v2. Required for GDPR compliance with EU enterprise customers. Affects all 8+ active advertising and analytics platforms.

### P2 — Address Within 30 Days

- **Dual Floodlight Advertisers (DC-5109118 + DC-12489098):** Audit both CM360 accounts; archive legacy. Critical for accurate attribution and billing.
- **Dual LinkedIn Accounts:** Confirm both PIDs are intentional; remove legacy to prevent double-counting.
- **Adobe Launch + sGTM Governance:** Document ownership boundaries; establish cross-TMS deployment process.
- **Dual Session Recording (Crazy Egg + Clarity):** Evaluate and consolidate to a single tool.
- **Multi-Container Audit:** Identify and document all active GTM containers.

### P3 — Review / Informational

- **Floodlight Variable u4–u6:** Validate population logic across all page templates.
- **sGTM Container Full Audit:** Complete tag inventory via GTM Preview mode.

---

## 12. File Statistics

| Metric | Value |
|--------|-------|
| GTM Container | sGTM (multiple containers inferred) |
| Adobe Launch Property | `26bc0d698f39` |
| GA4 IDs | Not directly observed (via sGTM) |
| UA IDs | — |
| Google Ads IDs | `AW-1007029649` |
| Floodlight IDs | `DC-5109118`, `DC-12489098` |
| LinkedIn Partner IDs | `2368`, `4383188` |
| Bing UET Tag | `97221951` |
| Twitter/X Pixel | Active (via `oct.js`) |
| Crazy Egg Account | `0111/6375` |
| Microsoft Clarity Tag | `97221951` |
| LinkedIn CAPI | Active |
| Third-Party Vendors | 8+ (Google, LinkedIn, Bing, Twitter/X, Crazy Egg, Clarity, Adobe) |
| Consent Platform | Not detected |
| Consent Mode v2 Signals | 0 / 7 |
| Anomalies Found | 8 |

---

_Audit generated April 23, 2026. Based on Playwright network interception. sGTM proxy prevents client-side container capture. All findings derived from observable outbound network requests._

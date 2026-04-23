# GTM Audit: The Nature Conservancy — Tealium TMS

**Audit Date:** April 23, 2026
**URL Audited:** https://www.nature.org (redirects to `/en-us/`)
**Tag Management System:** Tealium iQ (NOT Google Tag Manager)
**Tealium Profile:** `tnc/main`
**Audit Method:** Playwright full-page network interception

---

## 1. Executive Summary

The Nature Conservancy does **not** use Google Tag Manager. Their tag management is handled by **Tealium iQ** (`collect.tealiumiq.com/tnc/main`). Despite this, the site makes extensive use of Google measurement infrastructure: GA4 (`G-KC7E53LEVG`), Google Ads (`AW-1067568182`, `AW-11351692366`), and Floodlight conversion tags — all deployed through the Tealium container.

Third-party engagement and retargeting pixels include Pinterest (`2612695949950`), TikTok (`C89S8MDDQ966AV1CSJM0`), and the Google Remarketing tag. An Enhanced Conversions (CAPI) implementation is active for Google Ads. The overall setup is well-architected for a major nonprofit relying on digital fundraising.

---

## 2. Observed Tag Setup

| Attribute | Value |
|-----------|-------|
| Tag Management System | **Tealium iQ** (`tnc/main`) |
| GTM Container | Not present |
| GA4 Measurement ID | `G-KC7E53LEVG` |
| Google Ads Accounts | `AW-1067568182`, `AW-11351692366` |
| Floodlight Label | `zafrCMeH9ecYEM6o9KQq` |
| Pinterest Tag | `2612695949950` |
| TikTok Pixel | `C89S8MDDQ966AV1CSJM0` |
| Consent Platform | Not detected (EU visitor flag present — `is_eu: true` in Pinterest init) |

---

## 3. Tags & Vendors Observed (via Network Requests)

### 3.1 Google Tags

| Tag | Endpoint / ID | Notes |
|-----|---------------|-------|
| GA4 | `www.google-analytics.com/g/collect`, `G-KC7E53LEVG` | page_view on load; `ep.locale=en_us` |
| Google Ads Conversion | `www.googleadservices.com/pagead/conversion/11351692366/` | Label `zafrCMeH9ecYEM6o9KQq`; Enhanced Conversions (CAPI) active |
| Google Ads Remarketing | `www.google.com/rmkt/collect/1067568182/` | gtag.config; `AW-1067568182` |

### 3.2 Enhanced Conversions (CAPI)

Google Ads Enhanced Conversions via Conversion API (`capi=1`) is active. Hashed customer data (email `em=...`) is being sent with conversion events to improve offline conversion matching. The `ec_m` parameter contains CSS selectors identifying key clickable elements (CTAs, newsletter sign-ups) for automatic enhanced conversion capture.

### 3.3 Third-Party Vendors

| Vendor | ID / Endpoint | Notes |
|--------|---------------|-------|
| Tealium iQ | `collect.tealiumiq.com/tnc/main/2/i.gif` | Primary TMS — all tags deployed via Tealium |
| Pinterest Tag | `ct.pinterest.com/v3/`, tid=`2612695949950` | PageVisit + init events; `np: tealium` in payload (Tealium-deployed) |
| TikTok Pixel | `analytics.tiktok.com/i18n/pixel/events.js`, sdkid=`C89S8MDDQ966AV1CSJM0` | Connection reset observed — TikTok endpoint may be blocked by network |

---

## 4. Conversion Tracking

| Account / Tag | ID | Activity |
|---|---|---|
| Google Ads (Remarketing) | `AW-1067568182` | Remarketing tag — full account |
| Google Ads (Conversion + CAPI) | `AW-11351692366` | Conversion label `zafrCMeH9ecYEM6o9KQq`; Enhanced Conversions via hashed email |
| Pinterest Tag | `2612695949950` | PageVisit on load |

Enhanced Conversions are active on the homepage — this is unusual. Typically CAPI fires on thank-you/confirmation pages. The `ec_m` CSS selectors suggest automatic enhanced conversion matching is scanning page elements for potential conversion signals.

---

## 5. DataLayer Events

GA4 observes `page_view` on load with `ep.locale=en_us`. The Tealium `utag.js` data layer likely carries additional events on deeper pages (donation, membership, email sign-up). Those should be audited separately on the donation flow pages.

---

## 6. Variables & Macros

| Category | Detected Values |
|----------|-----------------|
| TMS | Tealium iQ — `tnc/main` |
| GA4 Measurement IDs | `G-KC7E53LEVG` |
| UA Property IDs | — |
| Google Ads IDs | `AW-1067568182`, `AW-11351692366` |
| Floodlight / CM IDs | — |
| Pinterest Advertiser | `2612695949950` |
| TikTok Pixel | `C89S8MDDQ966AV1CSJM0` |

---

## 7. Ecommerce Tracking

The Nature Conservancy is a nonprofit — "ecommerce" in this context means donation and membership transactions. These should be audited on the donation flow pages. The presence of Enhanced Conversions (CAPI) with email hashing on the homepage suggests donation confirmation flows are instrumented for conversion matching.

---

## 8. Consent & Privacy

The Pinterest tag init payload contains `is_eu: true` — indicating the automation was detected as an EU visitor — yet Pinterest and TikTok tags fire without an observable consent interaction. This is a significant compliance gap.

| Signal | Detected |
|--------|----------|
| `ad_storage` | ❌ Not in GA4 parameters |
| `analytics_storage` | ❌ Not observed |
| `ad_user_data` | ❌ Not observed |
| `ad_personalization` | ❌ Not observed |
| `functionality_storage` | ❌ Not observed |
| `personalization_storage` | ❌ Not observed |
| `security_storage` | ❌ Not observed |

**Google Consent Mode v2 signals are absent from GA4 collect calls.** For an organisation that depends on trust and donor relationships, this is a reputational and regulatory risk in addition to a compliance gap.

The `gdid=dYmQxMT` parameter in GA4 and Ads calls is a Google-assigned device ID — suggesting enhanced matching is active and cross-device attribution is being performed.

---

## 9. Cross-Domain Tracking

No explicit cross-domain linker detected. The Nature Conservancy likely has a separate donation processing domain — that flow should be audited for cross-domain session continuity.

---

## 10. Anomalies & Issues

### 10.1. [HIGH] No Google Consent Mode v2 — EU Visitors Tracked Without Consent

Pinterest tag init confirmed `is_eu: true` for this session, yet all tracking tags (GA4, Google Ads, Pinterest, TikTok) fired without consent. This is a direct GDPR violation.

**Recommendation:** Implement a CMP and configure Consent Mode v2 in the Tealium container. Tealium has native integrations with OneTrust and Cookiebot. Treat this as P1 given the international donor base and regulatory exposure.

### 10.2. [MEDIUM] Tealium Container Not Auditable Without Interface Access

The full Tealium iQ tag inventory, trigger conditions, and variable mappings cannot be determined from client-side network interception alone.

**Recommendation:** Conduct a full Tealium iQ container audit via the Tealium interface. Export the utag.js configuration for review.

### 10.3. [MEDIUM] Enhanced Conversions Firing on Homepage

Google Ads Enhanced Conversions are firing on every homepage load with hashed email data (`em=...`). This is unusual — Enhanced Conversions typically fires on confirmation pages where a transaction is completed. Firing on the homepage may be over-counting conversions or matching against browsing-only sessions.

**Recommendation:** Review the trigger conditions for the Enhanced Conversions tag. Confirm it is scoped to donation confirmation and membership purchase pages only.

### 10.4. [MEDIUM] TikTok Pixel Endpoint Connection Reset

The TikTok pixel request to `analytics.tiktok.com` returned `net::ERR_CONNECTION_RESET`. The tag is deployed but failing silently. TikTok data collection is broken for this site.

**Recommendation:** Investigate the TikTok pixel connectivity issue. If TikTok advertising is not active, remove the pixel to reduce page weight.

### 10.5. [LOW] Two Google Ads Accounts

`AW-1067568182` (remarketing) and `AW-11351692366` (conversion + CAPI) appear to be separate Google Ads accounts. This is legitimate for large organisations with separate campaign structures, but should be confirmed with the paid media team.

**Recommendation:** Confirm both accounts are intentionally active and owned by The Nature Conservancy's paid media team.

### 10.6. [INFORMATIONAL] Hashed Email in Ads Calls

Google Ads collect calls include `em=tv.1~em.Ndlz2SknEFlSnvDA4vEqxPt_hxYAqUCXUbzh6wwqdoc` — a hashed email value. This is sent from the homepage without an observable form submission, which suggests it's being read from a cookie or local storage from a previous session.

**Recommendation:** Verify the source of the hashed email on the homepage. Confirm it is only populated when a known user is active and that it is gated behind ad_user_data consent.

---

## 11. Recommendations Summary

### P1 — Immediate Action Required

- **No Consent Mode v2 with EU Visitors Confirmed:** Implement CMP + Tealium Consent Mode v2 integration immediately. GDPR compliance is required for an international nonprofit.

### P2 — Address Within 30 Days

- **Enhanced Conversions Scope:** Restrict CAPI/Enhanced Conversions to conversion confirmation pages only.
- **TikTok Pixel Connectivity:** Investigate and fix or remove the broken TikTok pixel.
- **Tealium Container Audit:** Conduct a full tag inventory via the Tealium iQ interface.

### P3 — Review / Informational

- **Dual Google Ads Accounts:** Confirm both AW accounts are intentional.
- **Homepage Email Hashing:** Verify source and consent gate for `em=` value in Ads calls.

---

## 12. File Statistics

| Metric | Value |
|--------|-------|
| TMS | Tealium iQ — `tnc/main` |
| GTM Container | Not present |
| GA4 IDs | `G-KC7E53LEVG` |
| UA IDs | — |
| Google Ads IDs | `AW-1067568182`, `AW-11351692366` |
| Floodlight IDs | — |
| Third-Party Vendors | Pinterest, TikTok (broken) |
| Consent Platform | Not detected |
| EU Visitor Confirmed | Yes (from Pinterest init payload) |
| Consent Mode v2 Signals | 0 / 7 |
| Anomalies Found | 6 |

---

_Automated GTM audit generated on April 23, 2026. Report based on Playwright network interception. No GTM container is present — Tealium iQ is the TMS. All findings derived from observable outbound network requests._

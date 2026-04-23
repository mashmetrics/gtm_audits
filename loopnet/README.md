# GTM Audit: LoopNet — GTM-WC9LBB + Broader Platform Analysis

**Audit Date:** April 23, 2026
**URL Audited:** https://www.loopnet.com
**GTM Container:** `GTM-WC9LBB` (client-side) + sGTM server container (first-party proxy)
**Container Version:** 471
**Audit Method:** Playwright network interception + direct GTM container fetch

---

## 1. Executive Summary

LoopNet (a CoStar Group property) operates a **dual-layer GTM setup**: a client-side container (`GTM-WC9LBB`, fetched directly) and a server-side GTM (sGTM) server container inferred from multiple distinct `gtm=` fingerprints in network collect calls. The `GTM-WC9LBB` container is large at **700.1 KB** (version 471) and carries **254 unique tag IDs**, making it one of the heaviest containers audited in this set.

Two critical issues require immediate attention: (1) **PII is being sent to GA4** — every page-view collect call includes `up.client_ip` (raw visitor IP address) and `up.latitude`/`up.longitude` (precise GPS coordinates), a direct violation of Google's Terms of Service and CCPA/GDPR; and (2) **Universal Analytics `UA-31346-1` remains in the container** despite the platform being sunset on July 1, 2024.

The container is well-instrumented for ecommerce with all 13 GA4 Enhanced Ecommerce events present, a cross-domain linker active, and partial Consent Mode v2 coverage (4 of 7 signals). However, 85 paused tags represent significant technical debt and 75 Custom HTML tags create an elevated XSS attack surface.

---

## 2. GTM Container Overview

| Attribute | Value |
|-----------|-------|
| Container ID | `GTM-WC9LBB` |
| Container Version | 471 |
| File Size | 700.1 KB |
| Line Count | 1,125 |
| Unique Tag IDs (approx) | 254 |
| Tag Function Types | 10 |
| Paused Tags | 85 |
| Custom HTML Tags | 75 |
| Custom Templates | 0 |
| Third-Party Vendors (in container) | Crazy Egg |
| Ecommerce Tracking | Yes — 13 GA4 events |
| Consent Platform | IAB TCF (CMP unidentified) |
| Consent Mode Signals Present | 4 / 7 |
| Cross-Domain Linker | Active |

---

## 3. Tags & Vendors Inventory

### 3.1 Google Tags

| Tag Type | Count | Notes |
|----------|-------|-------|
| Floodlight Counter | 14 | `DC-10606295` |
| GCLID Writer | 8 | Click ID persistence |
| Google Ads Conversion Tracking | 8 | `AW-1071941806` |
| Google Tag (GA4 / Ads Config) | 5 | `G-2DVXTE8M0Q` |

### 3.2 Trigger / Detection Tags

| Tag Type | Count |
|----------|-------|
| Click Listener | 56 |
| Form Submit Listener | 4 |
| Link Click Trigger | 5 |

### 3.3 Utility & Misc Tags

| Tag Type | Count | Notes |
|----------|-------|-------|
| Custom HTML | 75 | Elevated XSS surface — see §10.3 |
| Custom Image Pixel | 10 | |
| Paused Tags | 85 | Dead weight — see §10.4 |

### 3.4 Custom Vendor Templates

None detected.

### 3.5 Third-Party Vendors (in-container)

| Vendor | Endpoint | Notes |
|--------|----------|-------|
| Crazy Egg | `script.crazyegg.com/pages/scripts/` | Heatmap/session recording |

---

## 4. Broader Platform Analysis

Beyond the GTM container, the following platforms were observed in outbound network traffic during a full-page session.

### 4.1 Analytics & Measurement

| Platform | ID / Endpoint | Notes |
|----------|---------------|-------|
| GA4 | `analytics.google.com/g/collect`, `G-2DVXTE8M0Q` | Custom user properties incl. PII — see §10.1 |
| Universal Analytics | `UA-31346-1` (in container) | Sunset July 1, 2024 — no data recorded |
| Crazy Egg | `script.crazyegg.com/pages/scripts/` | Heatmap and session recording |

### 4.2 Advertising & Conversion

| Platform | ID / Endpoint | Notes |
|----------|---------------|-------|
| Floodlight / Campaign Manager | `ad.doubleclick.net/activity`, `DC-10606295` | `type=landi0, cat=landi0` — landing page activity |
| Google Ads | `AW-1071941806` | Conversion + remarketing via GTM |

### 4.3 Server-Side Infrastructure

Three distinct GTM container fingerprints were observed in outbound collect call `gtm=` parameters:

| `gtm=` Pattern | Associated Collection Path |
|---|---|
| `45He64n0h2v71881277` | `ccm/collect` (GA4 Ads signals) |
| `45fe64m2v9190156625` | `ccm/collect` (Floodlight `DC-10606295`) |
| `45je64n0h2v878550155` | `analytics.google.com/g/collect` (GA4 direct) |

This indicates a web container (`GTM-WC9LBB`) working in tandem with at least one sGTM server container. The server-side container handles data transformation and tag routing before forwarding to downstream endpoints.

---

## 5. Conversion Tracking

| Account / Tag | ID | Activity |
|---|---|---|
| Google Ads | `AW-1071941806` | 8 conversion tags in container |
| Floodlight / Campaign Manager | `DC-10606295` | 14 counter tags; `landi0/landi0` on homepage |

---

## 6. DataLayer Events

GA4 `page_view` fires on load. Additional ecommerce events observed in container but not fired on homepage load. Custom GA4 user properties populated on every collect call include PII fields:

| Parameter | Value Observed | Risk |
|-----------|---------------|------|
| `up.unique_visitor_id` | Hashed visitor token | Low |
| `up.client_ip` | Raw client IP address | **HIGH — PII violation** |
| `up.latitude` | Precise GPS latitude | **HIGH — PII violation** |
| `up.longitude` | Precise GPS longitude | **HIGH — PII violation** |
| `up.contact_id` | Empty (homepage) | Review post-login |
| `up.userId` | Empty (homepage) | Review post-login |
| `up.locationId` | Empty (homepage) | Review post-login |
| `ep.virtual_url` | Virtual URL path | Low |
| `ep.site_id` | Site identifier | Low |

---

## 7. Variables & Macros

| Category | Detected Values |
|----------|-----------------|
| UA Property IDs | `UA-31346-1` ⚠️ Sunset |
| GA4 Measurement IDs | `G-2DVXTE8M0Q` |
| Google Ads IDs | `AW-1071941806` |
| Floodlight / CM IDs | `DC-10606295` |

---

## 8. Ecommerce Tracking

Full GA4 Enhanced Ecommerce event suite present in container. LoopNet's ecommerce model covers property listing subscriptions and lead generation.

| Event | Status |
|-------|--------|
| `view_item_list` | ✅ Present |
| `select_item` | ✅ Present |
| `view_item` | ✅ Present |
| `add_to_cart` | ✅ Present |
| `remove_from_cart` | ✅ Present |
| `view_cart` | ✅ Present |
| `begin_checkout` | ✅ Present |
| `add_payment_info` | ✅ Present |
| `add_shipping_info` | ✅ Present |
| `purchase` | ✅ Present |
| `refund` | ✅ Present |
| `view_promotion` | ✅ Present |
| `select_promotion` | ✅ Present |

---

## 9. Consent & Privacy

**Consent Management Platform:** IAB TCF framework detected in container; specific CMP vendor not identified. Partial Consent Mode v2 implementation.

| Signal | Detected |
|--------|----------|
| `ad_storage` | ✅ |
| `analytics_storage` | ✅ |
| `ad_user_data` | ✅ |
| `ad_personalization` | ✅ |
| `functionality_storage` | ❌ |
| `personalization_storage` | ❌ |
| `security_storage` | ❌ |

Consent Mode v2 is partially implemented (4/7 signals). However, the presence of PII in GA4 user properties (IP, coordinates) fires **before** any consent interaction — this creates a compliance gap regardless of the CMP configuration.

---

## 10. Cross-Domain Tracking

Cross-domain linker is active in the container. LoopNet is part of CoStar Group alongside CoStar, Apartments.com, BizBuySell, and other properties. Cross-domain attribution across the CoStar Group portfolio should be audited separately.

---

## 11. Anomalies & Issues

### 11.1. [HIGH] PII Sent to GA4 — Raw IP Address and Precise GPS Coordinates

Every GA4 collect call includes `up.client_ip` (raw visitor IP) and `up.latitude`/`up.longitude` (precise geolocation to 2 decimal places) as GA4 user properties. This is a direct violation of Google Analytics Terms of Service, which explicitly prohibit sending personally identifiable information. It is also a CCPA and GDPR compliance risk — precise geolocation combined with IP address constitutes personal data under both frameworks.

**Recommendation:** Remove `up.client_ip`, `up.latitude`, and `up.longitude` from GA4 user property population immediately. If geolocation is needed for analytics, use coarser city/state approximations stored server-side, not forwarded to GA4.

### 11.2. [HIGH] Universal Analytics UA-31346-1 Still in Container

`UA-31346-1` is present in the GTM container. Universal Analytics was permanently sunset on July 1, 2024. All collect calls are silently discarded by Google. The tag occupies container weight, adds page-load overhead, and creates maintenance confusion with no benefit.

**Recommendation:** Remove all UA tags, triggers, and variables from the container immediately. Archive the UA property in Google Analytics.

### 11.3. [MEDIUM] Partial Consent Mode v2 — 3 Signals Missing

`functionality_storage`, `personalization_storage`, and `security_storage` signals are absent. These cover cookie preference persistence and core session security signals. Without them, the consent mode implementation is incomplete.

**Recommendation:** Add the three missing consent signals to the CMP-to-GTM integration. Review Google's Consent Mode v2 specification for the complete required signal set.

### 11.4. [MEDIUM] 85 Paused Tags — Container Bloat

85 tags are in a paused state. Paused tags still contribute to container payload size (each paused tag's definition is included in the published container). At 700 KB, this container is already among the heaviest observed in this audit set.

**Recommendation:** Review all paused tags. Delete any that have been inactive for 90+ days or that are confirmed as deprecated. This will reduce container size and maintenance complexity.

### 11.5. [MEDIUM] 75 Custom HTML Tags — Elevated XSS Surface

Custom HTML tags execute arbitrary JavaScript in the page context. 75 instances significantly expand the attack surface for cross-site scripting. Any compromise of the GTM container would allow execution of arbitrary JS on the LoopNet domain.

**Recommendation:** Audit all Custom HTML tags. Migrate tags with available vendor templates to first-party templates. Require security review for any new Custom HTML additions. Implement a GTM container CSP to restrict what scripts can execute.

### 11.6. [MEDIUM] sGTM Container Not Fully Auditable

The sGTM server container configuration is not visible from client-side network interception. Given that PII (IP addresses, coordinates) is already observed in GA4 collect calls, it is possible that additional PII transformation is occurring server-side before forwarding.

**Recommendation:** Conduct a full sGTM container audit. Specifically review all data transformation logic for PII handling, and audit what data is forwarded to which downstream endpoints.

### 11.7. [MEDIUM] 254 Unique Tag IDs — Excessive Volume

Containers exceeding 150 tags introduce measurable parse/execute overhead, increase governance complexity, and raise the risk of tag conflicts and race conditions.

**Recommendation:** Conduct a full tag lifecycle audit. Archive inactive tags. Evaluate whether low-volume conversion tags could be migrated to server-side event forwarding via sGTM.

### 11.8. [INFORMATIONAL] Contact ID and User ID Parameters

`up.contact_id` and `up.userId` are empty on the homepage but are likely populated post-login. These represent cross-session user identifiers sent to GA4. Confirm these values are hashed/anonymised before transmission and that they are gated behind appropriate consent.

### 11.9. [INFORMATIONAL] CoStar Group Cross-Domain Attribution

LoopNet is one of several CoStar Group properties. The active cross-domain linker should be audited to confirm it covers all intended CoStar properties (CoStar.com, Apartments.com, BizBuySell.com, etc.) and does not inadvertently pass session tokens to third-party domains.

---

## 12. Recommendations Summary

### P1 — Immediate Action Required

- **PII in GA4:** Remove `up.client_ip` and precise GPS coordinates from GA4 user properties. This violates Google ToS and CCPA/GDPR — stop-gap is a GTM variable modification; permanent fix is server-side filtering in sGTM.
- **UA-31346-1 Still Active:** Remove all Universal Analytics tags from the container. UA has been recording nothing since July 2024.

### P2 — Address Within 30 Days

- **Complete Consent Mode v2:** Add missing `functionality_storage`, `personalization_storage`, `security_storage` signals.
- **85 Paused Tags:** Audit and delete deprecated paused tags to reduce container weight.
- **75 Custom HTML Tags:** Migrate to first-party templates where available; security-review remaining instances.
- **sGTM Container Audit:** Conduct full server-side container audit with focus on PII handling.
- **Tag Volume:** Reduce 254-tag container through lifecycle audit and archival.

### P3 — Review / Informational

- **User ID Hashing:** Verify `up.contact_id` and `up.userId` are hashed before GA4 transmission.
- **CoStar Cross-Domain:** Confirm linker domain list covers all intended CoStar properties.

---

## 13. File Statistics

| Metric | Value |
|--------|-------|
| Container ID | `GTM-WC9LBB` |
| Container Version | 471 |
| File Size | 700.1 KB |
| Unique Tag IDs | 254 |
| Paused Tags | 85 |
| Custom HTML Tags | 75 |
| GA4 IDs | `G-2DVXTE8M0Q` |
| UA IDs | `UA-31346-1` ⚠️ |
| Google Ads IDs | `AW-1071941806` |
| Floodlight IDs | `DC-10606295` |
| Third-Party Vendors | Crazy Egg |
| Ecommerce Events | 13 |
| Consent Signals Present | 4 / 7 |
| PII in GA4 | ❌ Yes — IP + coordinates |
| Anomalies Found | 9 |

---

_Audit generated April 23, 2026. GTM container fetched directly from `googletagmanager.com/gtm.js?id=GTM-WC9LBB`. Broader platform findings derived from Playwright network interception. sGTM server container configuration not accessible from client-side interception._

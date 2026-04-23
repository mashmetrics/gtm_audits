# GTM Audit: Ascentium Capital — GTM-PRCFMT5K

**Audit Date:** April 23, 2026  
**URL Audited:** https://www.ascentiumcapital.com  
**GTM Container:** `GTM-PRCFMT5K`  
**Container Version:** 14  

---

## 1. Executive Summary

`GTM-PRCFMT5K` is a large GTM container (**531.3 KB**, 1,008 lines) deployed on **Ascentium Capital**. The container exposes **7 distinct tag function type(s)** (89 total function references), **1 third-party vendor(s)**, and **0 unique dataLayer event name(s)**.

GA4 measurement ID(s) detected: G-N6LKEPKYEQ.
Google Ads conversion account(s): AW-996376997.
Consent is managed via **IAB TCF (CMP unidentified)**.
Ecommerce tracking is active with 13 GA4 ecommerce event(s) present.

---

## 2. Container Overview

| Attribute | Value |
|-----------|-------|
| Container ID | `GTM-PRCFMT5K` |
| Container Version | 14 |
| File Size | 531.3 KB |
| Line Count | 1,008 |
| Unique Tag IDs (approx) | 268 |
| Tag Function Types | 7 |
| Custom Templates | 0 |
| Third-Party Vendors | 1 |
| Ecommerce Tracking | Yes — 13 event(s) |
| Consent Platform | IAB TCF (CMP unidentified) |
| Consent Mode Signals | 4 / 7 |
| Cross-Domain Linker | Yes |

---

## 3. Tags & Vendors Inventory

### 3.1 Google Tags

| Tag Type | Count |
|----------|-------|
| GCLID Writer | 7 |
| Google Ads Conversion Tracking | 9 |
| Google Tag (GA4 / Ads Config) | 6 |

### 3.2 Trigger / Detection Tags

| Tag Type | Count |
|----------|-------|
| Click Listener | 21 |
| Link Click Trigger | 35 |

### 3.3 Utility & Misc Tags

| Tag Type | Count |
|----------|-------|
| Custom HTML | 10 |
| Google Tag (GA4 / Ads Config) | 6 |
| Paused Tag | 1 |

### 3.4 Custom Vendor Templates

_No custom vendor templates detected._

### 3.5 Third-Party Vendors

| Vendor | Sample Endpoint |
|--------|-----------------|
| LinkedIn Insight Tag | `https://snap.licdn.com/li.lms-analytics/insight.min.js` |

---

## 4. Conversion Tracking

**Google Ads Accounts:**

- `AW-996376997`

| Metric | Value |
|--------|-------|
| Ads Conversion Tags | 9 |
| Floodlight Tags | 0 |

---

## 5. DataLayer Events

_No explicit `event` keys detected in container source._

---

## 6. Variables & Macros

_Full variable extraction requires decompiling the GTM resource block. Key identifiers extracted via pattern matching:_

| Category | Detected Values |
|----------|-----------------|
| UA Property IDs | — |
| GA4 Measurement IDs | G-N6LKEPKYEQ |
| Google Ads IDs | AW-996376997 |
| Floodlight / CM IDs | — |

---

## 7. Ecommerce Tracking

GA4 Enhanced Ecommerce events are present in the container.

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

## 8. Consent & Privacy

**Consent Management Platform:** IAB TCF (CMP unidentified)

**Google Consent Mode v2 signal coverage:**

| Signal | Detected |
|--------|----------|
| `ad_storage` | ✅ |
| `analytics_storage` | ✅ |
| `ad_user_data` | ✅ |
| `ad_personalization` | ✅ |
| `functionality_storage` | ❌ |
| `personalization_storage` | ❌ |
| `security_storage` | ❌ |

---

## 9. Cross-Domain Tracking

**Cross-domain linker is active.**

_Domain list could not be extracted from minified source. Verify domain list in the GTM container UI._

---

## 10. Anomalies & Issues

### 10.1. [MEDIUM] High Tag Volume — 268 Unique Tag IDs

Containers exceeding 150 tags are associated with slower page-load performance (additional JS parse/execute time), higher maintenance burden, and increased risk of tag conflicts or race conditions.

**Recommendation:** Conduct a tag audit. Archive any tag inactive for 90+ days. Evaluate whether low-volume tags could be managed server-side.

### 10.2. [LOW-MEDIUM] High Custom HTML Tag Count (10 tags)

Custom HTML tags execute arbitrary JavaScript in the page context, expanding the XSS attack surface and making auditing difficult. 10 instances were detected.

**Recommendation:** Replace Custom HTML tags with first-party tag templates where available. Any remaining Custom HTML should be reviewed for injection risks and submitted to a security review process.

---

## 11. Recommendations Summary

### P2 — Address Within 30 Days

- **High Tag Volume — 268 Unique Tag IDs:** Conduct a tag audit. Archive any tag inactive for 90+ days. Evaluate whether low-volume tags could be managed server-side.
- **High Custom HTML Tag Count (10 tags):** Replace Custom HTML tags with first-party tag templates where available. Any remaining Custom HTML should be reviewed for injection risks and submitted to a security review process.

### P3 — Review / Informational

- **High Custom HTML Tag Count (10 tags):** Replace Custom HTML tags with first-party tag templates where available. Any remaining Custom HTML should be reviewed for injection risks and submitted to a security review process.

---

## 12. File Statistics

| Metric | Value |
|--------|-------|
| Container ID | `GTM-PRCFMT5K` |
| Container Version | 14 |
| File Size | 531.3 KB |
| Line Count | 1,008 |
| Unique Tag IDs (approx) | 268 |
| Tag Function Types | 7 |
| Custom Templates | 0 |
| GA4 IDs | G-N6LKEPKYEQ |
| UA IDs | — |
| Google Ads IDs | AW-996376997 |
| Floodlight IDs | — |
| Third-Party Vendors | 1 |
| DataLayer Events | 0 |
| Ecommerce Events | 13 |
| Consent Signals Present | 4 / 7 |
| Anomalies Found | 2 |

---

_Automated GTM audit generated on April 23, 2026._
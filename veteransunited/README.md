# GTM Audit: Veterans United Home Loans — GTM-4F6V

**Audit Date:** April 23, 2026  
**URL Audited:** https://www.veteransunited.com  
**GTM Container:** `GTM-4F6V`  
**Container Version:** 879  

---

## 1. Executive Summary

`GTM-4F6V` is a large GTM container (**750.0 KB**, 1,175 lines) deployed on **Veterans United Home Loans**. The container exposes **11 distinct tag function type(s)** (269 total function references), **1 third-party vendor(s)**, and **3 unique dataLayer event name(s)**.

Universal Analytics properties (UA-19851811-1, UA-30102-16) are still present and should be removed — UA stopped recording hits on July 1, 2024.
GA4 measurement ID(s) detected: G-PX3CZHRN7B.
Google Ads conversion account(s): AW-1027362196, AW-793265828, AW-795779407, AW-809938174, AW-860860373.
Consent is managed via **IAB TCF (CMP unidentified)**.
Ecommerce tracking is active with 13 GA4 ecommerce event(s) present.

---

## 2. Container Overview

| Attribute | Value |
|-----------|-------|
| Container ID | `GTM-4F6V` |
| Container Version | 879 |
| File Size | 750.0 KB |
| Line Count | 1,175 |
| Unique Tag IDs (approx) | 297 |
| Tag Function Types | 11 |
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
| Bounce Rate Alteration | 7 |
| Floodlight Counter | 8 |
| GCLID Writer | 7 |
| Google Ads Conversion Tracking | 23 |
| Google Tag (GA4 / Ads Config) | 5 |

### 3.2 Trigger / Detection Tags

| Tag Type | Count |
|----------|-------|
| Click Listener | 24 |
| Link Click Trigger | 8 |
| Scroll Depth Trigger | 11 |

### 3.3 Utility & Misc Tags

| Tag Type | Count |
|----------|-------|
| Custom HTML | 81 |
| Custom Image Pixel | 16 |
| Google Tag (GA4 / Ads Config) | 5 |
| Paused Tag | 79 |

### 3.4 Custom Vendor Templates

_No custom vendor templates detected._

### 3.5 Third-Party Vendors

| Vendor | Sample Endpoint |
|--------|-----------------|
| Microsoft / Bing Ads | `https://bat.bing.com/bat.js` |

---

## 4. Conversion Tracking

**Google Ads Accounts:**

- `AW-1027362196`
- `AW-793265828`
- `AW-795779407`
- `AW-809938174`
- `AW-860860373`

| Metric | Value |
|--------|-------|
| Ads Conversion Tags | 23 |
| Floodlight Tags | 8 |

---

## 5. DataLayer Events

| Event Name |
|------------|
| `DOMContentLoaded` |
| `load` |
| `readystatechange` |

---

## 6. Variables & Macros

_Full variable extraction requires decompiling the GTM resource block. Key identifiers extracted via pattern matching:_

| Category | Detected Values |
|----------|-----------------|
| UA Property IDs | UA-19851811-1, UA-30102-16 |
| GA4 Measurement IDs | G-PX3CZHRN7B |
| Google Ads IDs | AW-1027362196, AW-793265828, AW-795779407, AW-809938174, AW-860860373 |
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

### 10.1. [MEDIUM] Multiple Google Ads Accounts Detected (5)

Accounts: AW-1027362196, AW-793265828, AW-795779407, AW-809938174, AW-860860373. Multiple accounts in a single container can lead to duplicate conversion reporting and inflated bid signals.

**Recommendation:** Confirm each account is intentional. Remove any accounts that are legacy, test, or belong to former agencies.

### 10.2. [MEDIUM] High Tag Volume — 297 Unique Tag IDs

Containers exceeding 150 tags are associated with slower page-load performance (additional JS parse/execute time), higher maintenance burden, and increased risk of tag conflicts or race conditions.

**Recommendation:** Conduct a tag audit. Archive any tag inactive for 90+ days. Evaluate whether low-volume tags could be managed server-side.

### 10.3. [LOW-MEDIUM] High Custom HTML Tag Count (81 tags)

Custom HTML tags execute arbitrary JavaScript in the page context, expanding the XSS attack surface and making auditing difficult. 81 instances were detected.

**Recommendation:** Replace Custom HTML tags with first-party tag templates where available. Any remaining Custom HTML should be reviewed for injection risks and submitted to a security review process.

---

## 11. Recommendations Summary

### P2 — Address Within 30 Days

- **Multiple Google Ads Accounts Detected (5):** Confirm each account is intentional. Remove any accounts that are legacy, test, or belong to former agencies.
- **High Tag Volume — 297 Unique Tag IDs:** Conduct a tag audit. Archive any tag inactive for 90+ days. Evaluate whether low-volume tags could be managed server-side.
- **High Custom HTML Tag Count (81 tags):** Replace Custom HTML tags with first-party tag templates where available. Any remaining Custom HTML should be reviewed for injection risks and submitted to a security review process.

### P3 — Review / Informational

- **High Custom HTML Tag Count (81 tags):** Replace Custom HTML tags with first-party tag templates where available. Any remaining Custom HTML should be reviewed for injection risks and submitted to a security review process.

---

## 12. File Statistics

| Metric | Value |
|--------|-------|
| Container ID | `GTM-4F6V` |
| Container Version | 879 |
| File Size | 750.0 KB |
| Line Count | 1,175 |
| Unique Tag IDs (approx) | 297 |
| Tag Function Types | 11 |
| Custom Templates | 0 |
| GA4 IDs | G-PX3CZHRN7B |
| UA IDs | UA-19851811-1, UA-30102-16 |
| Google Ads IDs | AW-1027362196, AW-793265828, AW-795779407, AW-809938174, AW-860860373 |
| Floodlight IDs | — |
| Third-Party Vendors | 1 |
| DataLayer Events | 3 |
| Ecommerce Events | 13 |
| Consent Signals Present | 4 / 7 |
| Anomalies Found | 3 |

---

_Automated GTM audit generated on April 23, 2026._
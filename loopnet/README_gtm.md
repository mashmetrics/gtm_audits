# GTM Audit: LoopNet — GTM-WC9LBB

**Audit Date:** April 24, 2026  
**URL Audited:** https://www.loopnet.com  
**GTM Container:** `GTM-WC9LBB`  
**Container Version:** 471  

---

## 1. Executive Summary

`GTM-WC9LBB` is a large GTM container (**700.1 KB**, 1,125 lines) deployed on **LoopNet**. The container exposes **10 distinct tag function type(s)** (270 total function references), **1 third-party vendor(s)**, and **1 unique dataLayer event name(s)**.

Universal Analytics properties (UA-31346-1) are still present and should be removed — UA stopped recording hits on July 1, 2024.
GA4 measurement ID(s) detected: G-2DVXTE8M0Q.
Google Ads conversion account(s): AW-1071941806.
Consent is managed via **IAB TCF (CMP unidentified)**.
Ecommerce tracking is active with 13 GA4 ecommerce event(s) present.

---

## 2. Container Overview

| Attribute | Value |
|-----------|-------|
| Container ID | `GTM-WC9LBB` |
| Container Version | 471 |
| File Size | 700.1 KB |
| Line Count | 1,125 |
| Unique Tag IDs (approx) | 254 |
| Tag Function Types | 10 |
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
| Floodlight Counter | 14 |
| GCLID Writer | 8 |
| Google Ads Conversion Tracking | 8 |
| Google Tag (GA4 / Ads Config) | 5 |

### 3.2 Trigger / Detection Tags

| Tag Type | Count |
|----------|-------|
| Click Listener | 56 |
| Form Submit Listener | 4 |
| Link Click Trigger | 5 |

### 3.3 Utility & Misc Tags

| Tag Type | Count |
|----------|-------|
| Custom HTML | 75 |
| Custom Image Pixel | 10 |
| Google Tag (GA4 / Ads Config) | 5 |
| Paused Tag | 85 |

### 3.4 Custom Vendor Templates

_No custom vendor templates detected._

### 3.5 Third-Party Vendors

| Vendor | Sample Endpoint |
|--------|-----------------|
| Crazy Egg | `https://script.crazyegg.com/pages/scripts/` |

---

## 4. Conversion Tracking

**Google Ads Accounts:**

- `AW-1071941806`

**Floodlight / Campaign Manager IDs:**

- `DC-10606295`

| Metric | Value |
|--------|-------|
| Ads Conversion Tags | 8 |
| Floodlight Tags | 14 |

---

## 5. DataLayer Events

| Event Name |
|------------|
| `load` |

---

## 6. Variables & Macros

_Full variable extraction requires decompiling the GTM resource block. Key identifiers extracted via pattern matching:_

| Category | Detected Values |
|----------|-----------------|
| UA Property IDs | UA-31346-1 |
| GA4 Measurement IDs | G-2DVXTE8M0Q |
| Google Ads IDs | AW-1071941806 |
| Floodlight / CM IDs | DC-10606295 |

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

### 10.1. [MEDIUM] High Tag Volume — 254 Unique Tag IDs

Containers exceeding 150 tags are associated with slower page-load performance (additional JS parse/execute time), higher maintenance burden, and increased risk of tag conflicts or race conditions.

**Recommendation:** Conduct a tag audit. Archive any tag inactive for 90+ days. Evaluate whether low-volume tags could be managed server-side.

### 10.2. [LOW-MEDIUM] High Custom HTML Tag Count (75 tags)

Custom HTML tags execute arbitrary JavaScript in the page context, expanding the XSS attack surface and making auditing difficult. 75 instances were detected.

**Recommendation:** Replace Custom HTML tags with first-party tag templates where available. Any remaining Custom HTML should be reviewed for injection risks and submitted to a security review process.

---

## 11. Recommendations Summary

### P2 — Address Within 30 Days

- **High Tag Volume — 254 Unique Tag IDs:** Conduct a tag audit. Archive any tag inactive for 90+ days. Evaluate whether low-volume tags could be managed server-side.
- **High Custom HTML Tag Count (75 tags):** Replace Custom HTML tags with first-party tag templates where available. Any remaining Custom HTML should be reviewed for injection risks and submitted to a security review process.

### P3 — Review / Informational

- **High Custom HTML Tag Count (75 tags):** Replace Custom HTML tags with first-party tag templates where available. Any remaining Custom HTML should be reviewed for injection risks and submitted to a security review process.

---

## 12. File Statistics

| Metric | Value |
|--------|-------|
| Container ID | `GTM-WC9LBB` |
| Container Version | 471 |
| File Size | 700.1 KB |
| Line Count | 1,125 |
| Unique Tag IDs (approx) | 254 |
| Tag Function Types | 10 |
| Custom Templates | 0 |
| GA4 IDs | G-2DVXTE8M0Q |
| UA IDs | UA-31346-1 |
| Google Ads IDs | AW-1071941806 |
| Floodlight IDs | DC-10606295 |
| Third-Party Vendors | 1 |
| DataLayer Events | 1 |
| Ecommerce Events | 13 |
| Consent Signals Present | 4 / 7 |
| Anomalies Found | 2 |

---

_Automated GTM audit generated on April 24, 2026._
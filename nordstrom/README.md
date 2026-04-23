# GTM Audit: Nordstrom — GTM-NQTMX3D

**Audit Date:** April 23, 2026  
**URL Audited:** https://www.nordstrom.com  
**GTM Container:** `GTM-NQTMX3D`  
**Container Version:** 539  

---

## 1. Executive Summary

`GTM-NQTMX3D` is a large GTM container (**658.5 KB**, 1,102 lines) deployed on **Nordstrom**. The container exposes **8 distinct tag function type(s)** (111 total function references), **2 third-party vendor(s)**, and **0 unique dataLayer event name(s)**.

GA4 measurement ID(s) detected: G-11111111, G-BTFC0QT35K, G-FFQMSLD0QC, G-XWLT9WQ1YB.
Google Ads conversion account(s): AW-058930761, AW-1058930761, AW-962070027.
Consent is managed via **IAB TCF (CMP unidentified)**.
Ecommerce tracking is active with 13 GA4 ecommerce event(s) present.

---

## 2. Container Overview

| Attribute | Value |
|-----------|-------|
| Container ID | `GTM-NQTMX3D` |
| Container Version | 539 |
| File Size | 658.5 KB |
| Line Count | 1,102 |
| Unique Tag IDs (approx) | 167 |
| Tag Function Types | 8 |
| Custom Templates | 0 |
| Third-Party Vendors | 2 |
| Ecommerce Tracking | Yes — 13 event(s) |
| Consent Platform | IAB TCF (CMP unidentified) |
| Consent Mode Signals | 4 / 7 |
| Cross-Domain Linker | Yes |

---

## 3. Tags & Vendors Inventory

### 3.1 Google Tags

| Tag Type | Count |
|----------|-------|
| Bounce Rate Alteration | 8 |
| GCLID Writer | 7 |
| Google Ads Conversion Tracking | 7 |
| Google Tag (GA4 / Ads Config) | 10 |

### 3.2 Trigger / Detection Tags

| Tag Type | Count |
|----------|-------|
| Click Listener | 24 |
| Link Click Trigger | 1 |

### 3.3 Utility & Misc Tags

| Tag Type | Count |
|----------|-------|
| Custom HTML | 43 |
| Google Tag (GA4 / Ads Config) | 10 |
| Paused Tag | 11 |

### 3.4 Custom Vendor Templates

_No custom vendor templates detected._

### 3.5 Third-Party Vendors

| Vendor | Sample Endpoint |
|--------|-----------------|
| Microsoft / Bing Ads | `https://bat.bing.com/bat.js` |
| Pinterest Tag | `https://s.pinimg.com/ct/core.js` |

---

## 4. Conversion Tracking

**Google Ads Accounts:**

- `AW-058930761`
- `AW-1058930761`
- `AW-962070027`

**Floodlight / Campaign Manager IDs:**

- `DC-13888066`
- `DC-3573732`

| Metric | Value |
|--------|-------|
| Ads Conversion Tags | 7 |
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
| GA4 Measurement IDs | G-11111111, G-BTFC0QT35K, G-FFQMSLD0QC, G-XWLT9WQ1YB |
| Google Ads IDs | AW-058930761, AW-1058930761, AW-962070027 |
| Floodlight / CM IDs | DC-13888066, DC-3573732 |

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

### 10.1. [MEDIUM] Multiple Google Ads Accounts Detected (3)

Accounts: AW-058930761, AW-1058930761, AW-962070027. Multiple accounts in a single container can lead to duplicate conversion reporting and inflated bid signals.

**Recommendation:** Confirm each account is intentional. Remove any accounts that are legacy, test, or belong to former agencies.

### 10.2. [MEDIUM] High Tag Volume — 167 Unique Tag IDs

Containers exceeding 150 tags are associated with slower page-load performance (additional JS parse/execute time), higher maintenance burden, and increased risk of tag conflicts or race conditions.

**Recommendation:** Conduct a tag audit. Archive any tag inactive for 90+ days. Evaluate whether low-volume tags could be managed server-side.

### 10.3. [LOW-MEDIUM] High Custom HTML Tag Count (43 tags)

Custom HTML tags execute arbitrary JavaScript in the page context, expanding the XSS attack surface and making auditing difficult. 43 instances were detected.

**Recommendation:** Replace Custom HTML tags with first-party tag templates where available. Any remaining Custom HTML should be reviewed for injection risks and submitted to a security review process.

---

## 11. Recommendations Summary

### P2 — Address Within 30 Days

- **Multiple Google Ads Accounts Detected (3):** Confirm each account is intentional. Remove any accounts that are legacy, test, or belong to former agencies.
- **High Tag Volume — 167 Unique Tag IDs:** Conduct a tag audit. Archive any tag inactive for 90+ days. Evaluate whether low-volume tags could be managed server-side.
- **High Custom HTML Tag Count (43 tags):** Replace Custom HTML tags with first-party tag templates where available. Any remaining Custom HTML should be reviewed for injection risks and submitted to a security review process.

### P3 — Review / Informational

- **High Custom HTML Tag Count (43 tags):** Replace Custom HTML tags with first-party tag templates where available. Any remaining Custom HTML should be reviewed for injection risks and submitted to a security review process.

---

## 12. File Statistics

| Metric | Value |
|--------|-------|
| Container ID | `GTM-NQTMX3D` |
| Container Version | 539 |
| File Size | 658.5 KB |
| Line Count | 1,102 |
| Unique Tag IDs (approx) | 167 |
| Tag Function Types | 8 |
| Custom Templates | 0 |
| GA4 IDs | G-11111111, G-BTFC0QT35K, G-FFQMSLD0QC, G-XWLT9WQ1YB |
| UA IDs | — |
| Google Ads IDs | AW-058930761, AW-1058930761, AW-962070027 |
| Floodlight IDs | DC-13888066, DC-3573732 |
| Third-Party Vendors | 2 |
| DataLayer Events | 0 |
| Ecommerce Events | 13 |
| Consent Signals Present | 4 / 7 |
| Anomalies Found | 3 |

---

_Automated GTM audit generated on April 23, 2026._
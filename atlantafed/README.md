# GTM Audit: Federal Reserve Bank of Atlanta — GTM-MF9TJ9F

**Audit Date:** April 23, 2026  
**URL Audited:** https://www.atlantafed.org  
**GTM Container:** `GTM-MF9TJ9F`  
**Container Version:** 108  

---

## 1. Executive Summary

`GTM-MF9TJ9F` is a large GTM container (**402.1 KB**, 895 lines) deployed on **Federal Reserve Bank of Atlanta**. The container exposes **5 distinct tag function type(s)** (39 total function references), **0 third-party vendor(s)**, and **1 unique dataLayer event name(s)**.

Universal Analytics properties (UA-3353208-1, UA-3353208-14) are still present and should be removed — UA stopped recording hits on July 1, 2024.
GA4 measurement ID(s) detected: G-VWW6JK0891.
Consent is managed via **IAB TCF (CMP unidentified)**.
Ecommerce tracking is active with 13 GA4 ecommerce event(s) present.

---

## 2. Container Overview

| Attribute | Value |
|-----------|-------|
| Container ID | `GTM-MF9TJ9F` |
| Container Version | 108 |
| File Size | 402.1 KB |
| Line Count | 895 |
| Unique Tag IDs (approx) | 42 |
| Tag Function Types | 5 |
| Custom Templates | 0 |
| Third-Party Vendors | 0 |
| Ecommerce Tracking | Yes — 13 event(s) |
| Consent Platform | IAB TCF (CMP unidentified) |
| Consent Mode Signals | 4 / 7 |
| Cross-Domain Linker | Yes |

---

## 3. Tags & Vendors Inventory

### 3.1 Google Tags

| Tag Type | Count |
|----------|-------|
| Google Tag (GA4 / Ads Config) | 5 |

### 3.2 Trigger / Detection Tags

| Tag Type | Count |
|----------|-------|
| Click Listener | 13 |
| Link Click Trigger | 12 |

### 3.3 Utility & Misc Tags

| Tag Type | Count |
|----------|-------|
| Custom HTML | 4 |
| Google Tag (GA4 / Ads Config) | 5 |
| Paused Tag | 5 |

### 3.4 Custom Vendor Templates

_No custom vendor templates detected._

### 3.5 Third-Party Vendors

_No third-party vendor scripts detected._

---

## 4. Conversion Tracking

_No Google Ads or Floodlight conversion IDs detected._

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
| UA Property IDs | UA-3353208-1, UA-3353208-14 |
| GA4 Measurement IDs | G-VWW6JK0891 |
| Google Ads IDs | — |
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

_No significant anomalies detected._

---

## 11. Recommendations Summary

_No recommendations at this time._

---

## 12. File Statistics

| Metric | Value |
|--------|-------|
| Container ID | `GTM-MF9TJ9F` |
| Container Version | 108 |
| File Size | 402.1 KB |
| Line Count | 895 |
| Unique Tag IDs (approx) | 42 |
| Tag Function Types | 5 |
| Custom Templates | 0 |
| GA4 IDs | G-VWW6JK0891 |
| UA IDs | UA-3353208-1, UA-3353208-14 |
| Google Ads IDs | — |
| Floodlight IDs | — |
| Third-Party Vendors | 0 |
| DataLayer Events | 1 |
| Ecommerce Events | 13 |
| Consent Signals Present | 4 / 7 |
| Anomalies Found | 0 |

---

_Automated GTM audit generated on April 23, 2026._
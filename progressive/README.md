# GTM Audit: Progressive Insurance — GTM-LFD5

**Audit Date:** April 23, 2026  
**URL Audited:** https://www.progressive.com  
**GTM Container:** `GTM-LFD5`  
**Container Version:** 108  

---

## 1. Executive Summary

`GTM-LFD5` is a large GTM container (**466.5 KB**, 998 lines) deployed on **Progressive Insurance**. The container exposes **7 distinct tag function type(s)** (64 total function references), **1 third-party vendor(s)**, and **0 unique dataLayer event name(s)**.

Universal Analytics properties (UA-2108837-37) are still present and should be removed — UA stopped recording hits on July 1, 2024.
GA4 measurement ID(s) detected: G-BSSW9FSKK8, G-LJ816QEX45.
Google Ads conversion account(s): AW-1012512407, AW-1015129364, AW-1069165987.
Consent is managed via **OneTrust**.
Ecommerce tracking is active with 13 GA4 ecommerce event(s) present.

---

## 2. Container Overview

| Attribute | Value |
|-----------|-------|
| Container ID | `GTM-LFD5` |
| Container Version | 108 |
| File Size | 466.5 KB |
| Line Count | 998 |
| Unique Tag IDs (approx) | 46 |
| Tag Function Types | 7 |
| Custom Templates | 0 |
| Third-Party Vendors | 1 |
| Ecommerce Tracking | Yes — 13 event(s) |
| Consent Platform | OneTrust |
| Consent Mode Signals | 4 / 7 |
| Cross-Domain Linker | Yes |

---

## 3. Tags & Vendors Inventory

### 3.1 Google Tags

| Tag Type | Count |
|----------|-------|
| Floodlight Counter | 13 |
| GCLID Writer | 7 |
| Google Ads Conversion Tracking | 7 |
| Google Tag (GA4 / Ads Config) | 8 |

### 3.2 Trigger / Detection Tags

| Tag Type | Count |
|----------|-------|
| Click Listener | 5 |
| Link Click Trigger | 5 |

### 3.3 Utility & Misc Tags

| Tag Type | Count |
|----------|-------|
| Google Tag (GA4 / Ads Config) | 8 |
| Paused Tag | 19 |

### 3.4 Custom Vendor Templates

_No custom vendor templates detected._

### 3.5 Third-Party Vendors

| Vendor | Sample Endpoint |
|--------|-----------------|
| Amazon DSP | `https://c.amazon-adsystem.com/aat/amzn.js` |

---

## 4. Conversion Tracking

**Google Ads Accounts:**

- `AW-1012512407`
- `AW-1015129364`
- `AW-1069165987`

**Floodlight / Campaign Manager IDs:**

- `DC-12462359`
- `DC-1384245`

| Metric | Value |
|--------|-------|
| Ads Conversion Tags | 7 |
| Floodlight Tags | 13 |

---

## 5. DataLayer Events

_No explicit `event` keys detected in container source._

---

## 6. Variables & Macros

_Full variable extraction requires decompiling the GTM resource block. Key identifiers extracted via pattern matching:_

| Category | Detected Values |
|----------|-----------------|
| UA Property IDs | UA-2108837-37 |
| GA4 Measurement IDs | G-BSSW9FSKK8, G-LJ816QEX45 |
| Google Ads IDs | AW-1012512407, AW-1015129364, AW-1069165987 |
| Floodlight / CM IDs | DC-12462359, DC-1384245 |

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

**Consent Management Platform:** OneTrust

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

Accounts: AW-1012512407, AW-1015129364, AW-1069165987. Multiple accounts in a single container can lead to duplicate conversion reporting and inflated bid signals.

**Recommendation:** Confirm each account is intentional. Remove any accounts that are legacy, test, or belong to former agencies.

---

## 11. Recommendations Summary

### P2 — Address Within 30 Days

- **Multiple Google Ads Accounts Detected (3):** Confirm each account is intentional. Remove any accounts that are legacy, test, or belong to former agencies.

---

## 12. File Statistics

| Metric | Value |
|--------|-------|
| Container ID | `GTM-LFD5` |
| Container Version | 108 |
| File Size | 466.5 KB |
| Line Count | 998 |
| Unique Tag IDs (approx) | 46 |
| Tag Function Types | 7 |
| Custom Templates | 0 |
| GA4 IDs | G-BSSW9FSKK8, G-LJ816QEX45 |
| UA IDs | UA-2108837-37 |
| Google Ads IDs | AW-1012512407, AW-1015129364, AW-1069165987 |
| Floodlight IDs | DC-12462359, DC-1384245 |
| Third-Party Vendors | 1 |
| DataLayer Events | 0 |
| Ecommerce Events | 13 |
| Consent Signals Present | 4 / 7 |
| Anomalies Found | 1 |

---

_Automated GTM audit generated on April 23, 2026._
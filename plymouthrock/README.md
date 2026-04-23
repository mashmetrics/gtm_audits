# GTM Audit: Plymouth Rock Assurance — GTM-526L3P9

**Audit Date:** April 23, 2026  
**URL Audited:** https://www.plymouthrock.com  
**GTM Container:** `GTM-526L3P9`  
**Container Version:** 162  

---

## 1. Executive Summary

`GTM-526L3P9` is a large GTM container (**480.3 KB**, 1,050 lines) deployed on **Plymouth Rock Assurance**. The container exposes **11 distinct tag function type(s)** (70 total function references), **1 third-party vendor(s)**, and **0 unique dataLayer event name(s)**.

Universal Analytics properties (UA-106731974-1, UA-109812707-1, UA-177745106-1) are still present and should be removed — UA stopped recording hits on July 1, 2024.
Google Ads conversion account(s): AW-1042545990, AW-970627862.
Consent is managed via **IAB TCF (CMP unidentified)**.
Ecommerce tracking is active with 13 GA4 ecommerce event(s) present.

---

## 2. Container Overview

| Attribute | Value |
|-----------|-------|
| Container ID | `GTM-526L3P9` |
| Container Version | 162 |
| File Size | 480.3 KB |
| Line Count | 1,050 |
| Unique Tag IDs (approx) | 24 |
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
| Bounce Rate Alteration | 4 |
| Floodlight Counter | 6 |
| GCLID Writer | 7 |
| Google Ads Conversion Tracking | 9 |
| Google Tag (GA4 / Ads Config) | 6 |
| Universal Analytics (UA) | 8 |

### 3.2 Trigger / Detection Tags

| Tag Type | Count |
|----------|-------|
| Click Listener | 7 |
| Link Click Trigger | 1 |

### 3.3 Utility & Misc Tags

| Tag Type | Count |
|----------|-------|
| Custom HTML | 9 |
| Custom Image Pixel | 7 |
| Google Tag (GA4 / Ads Config) | 6 |
| Paused Tag | 6 |

### 3.4 Custom Vendor Templates

_No custom vendor templates detected._

### 3.5 Third-Party Vendors

| Vendor | Sample Endpoint |
|--------|-----------------|
| Microsoft / Bing Ads | `https://bat.bing.com/bat.js` |

---

## 4. Conversion Tracking

**Google Ads Accounts:**

- `AW-1042545990`
- `AW-970627862`

| Metric | Value |
|--------|-------|
| Ads Conversion Tags | 9 |
| Floodlight Tags | 6 |

---

## 5. DataLayer Events

_No explicit `event` keys detected in container source._

---

## 6. Variables & Macros

_Full variable extraction requires decompiling the GTM resource block. Key identifiers extracted via pattern matching:_

| Category | Detected Values |
|----------|-----------------|
| UA Property IDs | UA-106731974-1, UA-109812707-1, UA-177745106-1 |
| GA4 Measurement IDs | — |
| Google Ads IDs | AW-1042545990, AW-970627862 |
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

### 10.1. [HIGH] Universal Analytics (UA) Tags Still Active

Detected 8 UA tag(s); property IDs: UA-106731974-1, UA-109812707-1, UA-177745106-1. Google sunset UA on July 1, 2024 — these tags no longer record hits. They add dead weight and can confuse analytics consumers.

**Recommendation:** Remove all UA tags, UA-scoped variables, and UA-specific triggers. Validate GA4 coverage before removal.

### 10.2. [MEDIUM] Incomplete GA4 Migration — Dual UA + GA4 Configuration

Both UA and GA4 tag types are present, indicating the GA4 migration is either in progress or stalled. Historical UA data and GA4 data will diverge.

**Recommendation:** Complete the GA4 migration: implement all equivalent GA4 events, validate conversion actions, then decommission all UA tags.

### 10.3. [MEDIUM] Multiple Google Ads Accounts Detected (2)

Accounts: AW-1042545990, AW-970627862. Multiple accounts in a single container can lead to duplicate conversion reporting and inflated bid signals.

**Recommendation:** Confirm each account is intentional. Remove any accounts that are legacy, test, or belong to former agencies.

### 10.4. [LOW-MEDIUM] High Custom HTML Tag Count (9 tags)

Custom HTML tags execute arbitrary JavaScript in the page context, expanding the XSS attack surface and making auditing difficult. 9 instances were detected.

**Recommendation:** Replace Custom HTML tags with first-party tag templates where available. Any remaining Custom HTML should be reviewed for injection risks and submitted to a security review process.

---

## 11. Recommendations Summary

### P1 — Immediate Action Required

- **Universal Analytics (UA) Tags Still Active:** Remove all UA tags, UA-scoped variables, and UA-specific triggers. Validate GA4 coverage before removal.

### P2 — Address Within 30 Days

- **Incomplete GA4 Migration — Dual UA + GA4 Configuration:** Complete the GA4 migration: implement all equivalent GA4 events, validate conversion actions, then decommission all UA tags.
- **Multiple Google Ads Accounts Detected (2):** Confirm each account is intentional. Remove any accounts that are legacy, test, or belong to former agencies.
- **High Custom HTML Tag Count (9 tags):** Replace Custom HTML tags with first-party tag templates where available. Any remaining Custom HTML should be reviewed for injection risks and submitted to a security review process.

### P3 — Review / Informational

- **High Custom HTML Tag Count (9 tags):** Replace Custom HTML tags with first-party tag templates where available. Any remaining Custom HTML should be reviewed for injection risks and submitted to a security review process.

---

## 12. File Statistics

| Metric | Value |
|--------|-------|
| Container ID | `GTM-526L3P9` |
| Container Version | 162 |
| File Size | 480.3 KB |
| Line Count | 1,050 |
| Unique Tag IDs (approx) | 24 |
| Tag Function Types | 11 |
| Custom Templates | 0 |
| GA4 IDs | — |
| UA IDs | UA-106731974-1, UA-109812707-1, UA-177745106-1 |
| Google Ads IDs | AW-1042545990, AW-970627862 |
| Floodlight IDs | — |
| Third-Party Vendors | 1 |
| DataLayer Events | 0 |
| Ecommerce Events | 13 |
| Consent Signals Present | 4 / 7 |
| Anomalies Found | 4 |

---

_Automated GTM audit generated on April 23, 2026._
# GTM Audit: University of Georgia — GTM-TFFQL3Q

**Audit Date:** April 23, 2026  
**URL Audited:** https://www.uga.edu  
**GTM Container:** `GTM-TFFQL3Q`  
**Container Version:** 7  

---

## 1. Executive Summary

`GTM-TFFQL3Q` is a large GTM container (**602.3 KB**, 1,144 lines) deployed on **University of Georgia**. The container exposes **11 distinct tag function type(s)** (229 total function references), **5 third-party vendor(s)**, and **3 unique dataLayer event name(s)**.

Universal Analytics properties (UA-2622296-32, UA-2622296-54) are still present and should be removed — UA stopped recording hits on July 1, 2024.
GA4 measurement ID(s) detected: G-3EL9X6BY4P, G-60FWSR3PHL, G-6H213MG7X1, G-BE0QGWPYWY, G-LPVV81QDWC.
Google Ads conversion account(s): AW-814706991.
Consent is managed via **IAB TCF (CMP unidentified)**.
Ecommerce tracking is active with 13 GA4 ecommerce event(s) present.

---

## 2. Container Overview

| Attribute | Value |
|-----------|-------|
| Container ID | `GTM-TFFQL3Q` |
| Container Version | 7 |
| File Size | 602.3 KB |
| Line Count | 1,144 |
| Unique Tag IDs (approx) | 253 |
| Tag Function Types | 11 |
| Custom Templates | 0 |
| Third-Party Vendors | 5 |
| Ecommerce Tracking | Yes — 13 event(s) |
| Consent Platform | IAB TCF (CMP unidentified) |
| Consent Mode Signals | 4 / 7 |
| Cross-Domain Linker | Yes |

---

## 3. Tags & Vendors Inventory

### 3.1 Google Tags

| Tag Type | Count |
|----------|-------|
| Floodlight Counter | 36 |
| GCLID Writer | 7 |
| Google Ads Conversion Tracking | 15 |
| Google Tag (GA4 / Ads Config) | 6 |
| Universal Analytics (UA) | 7 |

### 3.2 Trigger / Detection Tags

| Tag Type | Count |
|----------|-------|
| Click Listener | 24 |
| Link Click Trigger | 51 |
| Scroll Depth Trigger | 10 |

### 3.3 Utility & Misc Tags

| Tag Type | Count |
|----------|-------|
| Custom HTML | 34 |
| Custom Image Pixel | 19 |
| Google Tag (GA4 / Ads Config) | 6 |
| Paused Tag | 20 |

### 3.4 Custom Vendor Templates

_No custom vendor templates detected._

### 3.5 Third-Party Vendors

| Vendor | Sample Endpoint |
|--------|-----------------|
| Hotjar | `https://static.hotjar.com/c/hotjar-` |
| LinkedIn Insight Tag | `https://snap.licdn.com/li.lms-analytics/insight.min.js` |
| Meta / Facebook Pixel | `https://connect.facebook.net/en_US/fbevents.js` |
| Meta / Facebook Pixel (img) | `https://www.facebook.com/tr/` |
| Microsoft Clarity | `https://www.clarity.ms` |

---

## 4. Conversion Tracking

**Google Ads Accounts:**

- `AW-814706991`

| Metric | Value |
|--------|-------|
| Ads Conversion Tags | 15 |
| Floodlight Tags | 36 |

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
| UA Property IDs | UA-2622296-32, UA-2622296-54 |
| GA4 Measurement IDs | G-3EL9X6BY4P, G-60FWSR3PHL, G-6H213MG7X1, G-BE0QGWPYWY, G-LPVV81QDWC |
| Google Ads IDs | AW-814706991 |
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

Detected 7 UA tag(s); property IDs: UA-2622296-32, UA-2622296-54. Google sunset UA on July 1, 2024 — these tags no longer record hits. They add dead weight and can confuse analytics consumers.

**Recommendation:** Remove all UA tags, UA-scoped variables, and UA-specific triggers. Validate GA4 coverage before removal.

### 10.2. [MEDIUM] Incomplete GA4 Migration — Dual UA + GA4 Configuration

Both UA and GA4 tag types are present, indicating the GA4 migration is either in progress or stalled. Historical UA data and GA4 data will diverge.

**Recommendation:** Complete the GA4 migration: implement all equivalent GA4 events, validate conversion actions, then decommission all UA tags.

### 10.3. [MEDIUM] High Tag Volume — 253 Unique Tag IDs

Containers exceeding 150 tags are associated with slower page-load performance (additional JS parse/execute time), higher maintenance burden, and increased risk of tag conflicts or race conditions.

**Recommendation:** Conduct a tag audit. Archive any tag inactive for 90+ days. Evaluate whether low-volume tags could be managed server-side.

### 10.4. [LOW-MEDIUM] High Custom HTML Tag Count (34 tags)

Custom HTML tags execute arbitrary JavaScript in the page context, expanding the XSS attack surface and making auditing difficult. 34 instances were detected.

**Recommendation:** Replace Custom HTML tags with first-party tag templates where available. Any remaining Custom HTML should be reviewed for injection risks and submitted to a security review process.

---

## 11. Recommendations Summary

### P1 — Immediate Action Required

- **Universal Analytics (UA) Tags Still Active:** Remove all UA tags, UA-scoped variables, and UA-specific triggers. Validate GA4 coverage before removal.

### P2 — Address Within 30 Days

- **Incomplete GA4 Migration — Dual UA + GA4 Configuration:** Complete the GA4 migration: implement all equivalent GA4 events, validate conversion actions, then decommission all UA tags.
- **High Tag Volume — 253 Unique Tag IDs:** Conduct a tag audit. Archive any tag inactive for 90+ days. Evaluate whether low-volume tags could be managed server-side.
- **High Custom HTML Tag Count (34 tags):** Replace Custom HTML tags with first-party tag templates where available. Any remaining Custom HTML should be reviewed for injection risks and submitted to a security review process.

### P3 — Review / Informational

- **High Custom HTML Tag Count (34 tags):** Replace Custom HTML tags with first-party tag templates where available. Any remaining Custom HTML should be reviewed for injection risks and submitted to a security review process.

---

## 12. File Statistics

| Metric | Value |
|--------|-------|
| Container ID | `GTM-TFFQL3Q` |
| Container Version | 7 |
| File Size | 602.3 KB |
| Line Count | 1,144 |
| Unique Tag IDs (approx) | 253 |
| Tag Function Types | 11 |
| Custom Templates | 0 |
| GA4 IDs | G-3EL9X6BY4P, G-60FWSR3PHL, G-6H213MG7X1, G-BE0QGWPYWY, G-LPVV81QDWC |
| UA IDs | UA-2622296-32, UA-2622296-54 |
| Google Ads IDs | AW-814706991 |
| Floodlight IDs | — |
| Third-Party Vendors | 5 |
| DataLayer Events | 3 |
| Ecommerce Events | 13 |
| Consent Signals Present | 4 / 7 |
| Anomalies Found | 4 |

---

_Automated GTM audit generated on April 23, 2026._
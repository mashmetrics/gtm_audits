# GTM Audit: Hermès — GTM-W39B2P

**Audit Date:** April 23, 2026  
**URL Audited:** https://www.hermes.com  
**GTM Container:** `GTM-W39B2P`  
**Container Version:** 1171  

---

## 1. Executive Summary

`GTM-W39B2P` is a large GTM container (**750.2 KB**, 1,089 lines) deployed on **Hermès**. The container exposes **12 distinct tag function type(s)** (154 total function references), **1 third-party vendor(s)**, and **0 unique dataLayer event name(s)**.

Universal Analytics properties (UA-42584925-1, UA-64545050-1, UA-64545050-2, UA-64545050-3, UA-72839523-1, UA-72839523-2, UA-72839523-3) are still present and should be removed — UA stopped recording hits on July 1, 2024.
GA4 measurement ID(s) detected: G-S779TY8CEZ, G-XXXXXXXXXX, G-Y862HCHCQ7.
Google Ads conversion account(s): AW-925959929.
Consent is managed via **OneTrust**.
Ecommerce tracking is active with 13 GA4 ecommerce event(s) present.

---

## 2. Container Overview

| Attribute | Value |
|-----------|-------|
| Container ID | `GTM-W39B2P` |
| Container Version | 1171 |
| File Size | 750.2 KB |
| Line Count | 1,089 |
| Unique Tag IDs (approx) | 251 |
| Tag Function Types | 12 |
| Custom Templates | 0 |
| Third-Party Vendors | 1 |
| Ecommerce Tracking | Yes — 13 event(s) |
| Consent Platform | OneTrust |
| Consent Mode Signals | 7 / 7 |
| Cross-Domain Linker | Yes |

---

## 3. Tags & Vendors Inventory

### 3.1 Google Tags

| Tag Type | Count |
|----------|-------|
| Bounce Rate Alteration | 4 |
| Floodlight Counter | 15 |
| Floodlight Sales | 8 |
| GCLID Writer | 7 |
| Google Ads Conversion Tracking | 13 |
| Google Tag (GA4 / Ads Config) | 5 |

### 3.2 Trigger / Detection Tags

| Tag Type | Count |
|----------|-------|
| Click Listener | 7 |
| History Change Trigger | 6 |
| Link Click Trigger | 1 |
| Scroll Depth Trigger | 8 |

### 3.3 Utility & Misc Tags

| Tag Type | Count |
|----------|-------|
| Custom HTML | 70 |
| Google Tag (GA4 / Ads Config) | 5 |
| Paused Tag | 10 |

### 3.4 Custom Vendor Templates

_No custom vendor templates detected._

### 3.5 Third-Party Vendors

| Vendor | Sample Endpoint |
|--------|-----------------|
| Microsoft / Bing Ads | `https://bat.bing.com/bat.js` |

---

## 4. Conversion Tracking

**Google Ads Accounts:**

- `AW-925959929`

| Metric | Value |
|--------|-------|
| Ads Conversion Tags | 13 |
| Floodlight Tags | 23 |

---

## 5. DataLayer Events

_No explicit `event` keys detected in container source._

---

## 6. Variables & Macros

_Full variable extraction requires decompiling the GTM resource block. Key identifiers extracted via pattern matching:_

| Category | Detected Values |
|----------|-----------------|
| UA Property IDs | UA-42584925-1, UA-64545050-1, UA-64545050-2, UA-64545050-3, UA-72839523-1, UA-72839523-2, UA-72839523-3 |
| GA4 Measurement IDs | G-S779TY8CEZ, G-XXXXXXXXXX, G-Y862HCHCQ7 |
| Google Ads IDs | AW-925959929 |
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

**Consent Management Platform:** OneTrust

**Google Consent Mode v2 signal coverage:**

| Signal | Detected |
|--------|----------|
| `ad_storage` | ✅ |
| `analytics_storage` | ✅ |
| `ad_user_data` | ✅ |
| `ad_personalization` | ✅ |
| `functionality_storage` | ✅ |
| `personalization_storage` | ✅ |
| `security_storage` | ✅ |

---

## 9. Cross-Domain Tracking

**Cross-domain linker is active.**

_Domain list could not be extracted from minified source. Verify domain list in the GTM container UI._

---

## 10. Anomalies & Issues

### 10.1. [MEDIUM] High Tag Volume — 251 Unique Tag IDs

Containers exceeding 150 tags are associated with slower page-load performance (additional JS parse/execute time), higher maintenance burden, and increased risk of tag conflicts or race conditions.

**Recommendation:** Conduct a tag audit. Archive any tag inactive for 90+ days. Evaluate whether low-volume tags could be managed server-side.

### 10.2. [LOW-MEDIUM] High Custom HTML Tag Count (70 tags)

Custom HTML tags execute arbitrary JavaScript in the page context, expanding the XSS attack surface and making auditing difficult. 70 instances were detected.

**Recommendation:** Replace Custom HTML tags with first-party tag templates where available. Any remaining Custom HTML should be reviewed for injection risks and submitted to a security review process.

---

## 11. Recommendations Summary

### P2 — Address Within 30 Days

- **High Tag Volume — 251 Unique Tag IDs:** Conduct a tag audit. Archive any tag inactive for 90+ days. Evaluate whether low-volume tags could be managed server-side.
- **High Custom HTML Tag Count (70 tags):** Replace Custom HTML tags with first-party tag templates where available. Any remaining Custom HTML should be reviewed for injection risks and submitted to a security review process.

### P3 — Review / Informational

- **High Custom HTML Tag Count (70 tags):** Replace Custom HTML tags with first-party tag templates where available. Any remaining Custom HTML should be reviewed for injection risks and submitted to a security review process.

---

## 12. File Statistics

| Metric | Value |
|--------|-------|
| Container ID | `GTM-W39B2P` |
| Container Version | 1171 |
| File Size | 750.2 KB |
| Line Count | 1,089 |
| Unique Tag IDs (approx) | 251 |
| Tag Function Types | 12 |
| Custom Templates | 0 |
| GA4 IDs | G-S779TY8CEZ, G-XXXXXXXXXX, G-Y862HCHCQ7 |
| UA IDs | UA-42584925-1, UA-64545050-1, UA-64545050-2, UA-64545050-3, UA-72839523-1, UA-72839523-2, UA-72839523-3 |
| Google Ads IDs | AW-925959929 |
| Floodlight IDs | — |
| Third-Party Vendors | 1 |
| DataLayer Events | 0 |
| Ecommerce Events | 13 |
| Consent Signals Present | 7 / 7 |
| Anomalies Found | 2 |

---

_Automated GTM audit generated on April 23, 2026._
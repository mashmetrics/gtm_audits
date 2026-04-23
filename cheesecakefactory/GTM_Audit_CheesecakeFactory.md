# GTM Audit — The Cheesecake Factory
**File:** `gtm.js`  
**Audit Date:** 2026-04-23  
**Prepared by:** MashMetrics  

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Container Overview](#2-container-overview)
3. [Tags & Vendors Inventory](#3-tags--vendors-inventory)
4. [Conversion Tracking](#4-conversion-tracking)
5. [DataLayer Events](#5-datalayer-events)
6. [Variables & Macros](#6-variables--macros)
7. [Ecommerce Tracking](#7-ecommerce-tracking)
8. [Consent & Privacy Management](#8-consent--privacy-management)
9. [Cross-Domain Tracking](#9-cross-domain-tracking)
10. [Anomalies & Issues](#10-anomalies--issues)
11. [Recommendations Summary](#11-recommendations-summary)
12. [File Statistics](#12-file-statistics)

---

## 1. Executive Summary

The Cheesecake Factory GTM implementation (`GTM-NKGWSQ7`) is a large-scale, multi-vendor tracking setup spanning advertising, analytics, ecommerce, and consent management. The container contains an estimated **200+ tags** across **42+ tag types** and **564 unique tag IDs**, making it one of the more complex GTM deployments from a volume standpoint.

Key strengths include robust ecommerce tracking, structured consent management via OneTrust, and cross-domain session continuity across owned properties. Key concerns center on **deprecated Universal Analytics tags still firing**, **two active Google Ads conversion accounts** that may indicate an unfinished migration, a **high tag volume creating performance risk**, and **potential consent race conditions** from duplicate consent handlers.

| Area | Status |
|---|---|
| GA4 Implementation | Partially complete — UA still present |
| Google Ads Conversion Tracking | Active — 2 accounts, verify intent |
| Ecommerce Tracking | Fully configured |
| Consent Management | Configured — needs deduplication |
| Cross-Domain Tracking | Active across 3 domains |
| Tag Volume / Performance | High risk — 564 tag IDs |
| Security / Privacy | Moderate concerns — see Section 10 |

---

## 2. Container Overview

| Property | Value |
|---|---|
| **Primary GTM Container ID** | `GTM-NKGWSQ7` |
| **Secondary Container Reference** | `GTM-W` (partial — likely a destination container) |
| **File Size** | 702 KB (minified) |
| **Total Lines** | 1,149 |
| **Unique Tag IDs** | 564 |
| **Unique Tag Functions** | 42+ |
| **Custom Vendor Templates** | 9 |

---

## 3. Tags & Vendors Inventory

### 3.1 Google Tags

| Tag Type | Internal ID | Purpose |
|---|---|---|
| Universal Analytics (Legacy) | `__ua` | GA v3 ecommerce purchase tracking (Tag ID: 73) |
| Google Analytics Settings | `__gas` | Shared GA configuration object |
| Google Analytics Events | `__gaawe` | GA4 event firing |
| Google Tag (gtag.js) | `__googtag` | GA4 base configuration |
| Google Floodlight Counter | `__flc` | Counter tag (Tag ID: 5) |
| Google Floodlight Sales | `__fls` | Sales conversion tag |
| Google Ads Conversion Tracking | `__awct` | Ads conversion recording |
| Google Ads Event Creation | `__awec` | Ads event creation |
| Google GCLID Write | `__gclidw` | Cross-domain GCLID persistence |

### 3.2 Trigger / Detection Tags

| Tag Type | Internal ID | Purpose |
|---|---|---|
| Auto Click Detection | `__cl` | Fires on element clicks |
| Link Click Detection | `__lcl` | Fires on anchor tag clicks |
| History Change Detection | `__hl` | SPA route change detection |
| Event Detection | `__e` | Generic event listener |
| Advanced Event Detection | `__aev` | Extended event detection |
| DOM Element Detection | `__d` | Watches for DOM presence |
| Form Detection | `__f` | Form submission detection |

### 3.3 Utility Tags

| Tag Type | Internal ID | Purpose |
|---|---|---|
| URL Tracking | `__u` | URL variable extraction |
| Referrer Tracking | `__r` | Referrer capture |
| DataLayer Variable | `__v` | Reads values from dataLayer |
| Custom JavaScript | `__jsm` | Arbitrary JS macro execution |
| HTML Injection | `__html` | Custom HTML tag injection |
| Tag Pause | `__paused` | Pauses tag execution |
| Consent Access | `__access_consent` | Read/write consent state |
| LocalStorage Access | `__access_local_storage` | Access browser localStorage |
| Cookie Set | `__set_cookies` | Sets cookies with consent check |
| Cookie Get | `__get_cookies` | Reads cookies with consent check |
| User-Provided Data Detection | `__detect_user_provided_data` | PII/sensitive data detection |

### 3.4 Custom Vendor Templates

| Template ID | Purpose / Notes |
|---|---|
| `__cvt_54143237_248` | Ecommerce variable handler |
| `__cvt_54143237_349` | Consent management — reads `OptanonConsent`, `OnetrustActiveGroups` |
| `__cvt_54143237_405` | Custom integration (purpose unclear from minification) |
| `__cvt_K4VXG` | Custom integration |
| `__cvt_M63B8` | GTM Page Load ID & Browser ID tracking |
| `__cvt_MBTSV` | Custom integration |
| `__cvt_PBGZL` | Custom integration |
| `__cvt_PZ64R` | Consent configuration — maps `ad_storage`, `analytics_storage`, `personalization_storage` |
| `__cvt_T5P92` | The Trade Desk RDT conversion tracking — injects `js.adsrvr.org/conversionEvents-v1.min.js` |

### 3.5 Third-Party Vendors

| Vendor | Domain / Script | Purpose |
|---|---|---|
| Meta / Facebook | `connect.facebook.net/en_US/fbevents.js` | Facebook pixel events |
| The Trade Desk | `js.adsrvr.org/conversionEvents-v1.min.js` | RDT conversion tracking |
| Google Ads | `pagead2.googlesyndication.com/pagead/conversion` | Ads conversion beacon |
| Google Ads | `pagead2.googlesyndication.com/ccm/collect` | CCM measurement |
| Google Ads | `adservice.google.com/pagead/regclk` | Click registration |
| DoubleClick | `ad.doubleclick.net/activity` | Floodlight activity |
| DoubleClick | `ad.doubleclick.net/ccm/s/collect` | Floodlight CCM |
| Google Analytics | `www.google-analytics.com/analytics.js` | UA legacy script |
| Stape | `stapecdn.com/dtag/` | Data tag management |
| Reddit (likely) | `sc-static.net/scevent.min.js` | Reddit pixel events |
| YouTube | `m.youtube.com` | YouTube embed tracking |

---

## 4. Conversion Tracking

### 4.1 Google Ads Conversion Accounts

**Account 1 — Conversion ID: `827926136`**

| Label | Purpose |
|---|---|
| `3aoGCLGI8-IYEPjM5IoD` | Primary conversion label |
| `ggn7CKuI8-IYEPjM5IoD` | Secondary conversion label |
| `r6HSCK6I8-IYEPjM5IoD` | Tertiary conversion label |

**Account 2 — Conversion ID: `861631966`**
- Full label not extractable due to minification
- Existence of two accounts suggests either a migration in progress, separate campaign management, or multiple business units

### 4.2 Google Floodlight

| Property | Value |
|---|---|
| Advertiser ID | `6469913` |
| Group Tag | `ccfrewar` |
| Activity Tag | `ccfrwd21` |
| Ordinal Type | STANDARD |
| Cookie Prefix | `_gcl` |

> **Note:** The `ccfrewar` / `ccfrwd21` naming convention strongly suggests this tag is tied to the **Rewards program** (forward/rewards). Verify this is still an active program with active DV360 line items.

### 4.3 Google Ads Conversion Endpoints

| Endpoint Path | ID |
|---|---|
| `/as/d/pagead/conversion` | 5, 63 |
| `/gs/pagead/conversion` | 6 |
| `/g/d/pagead/1p-conversion` | 8, 65 |

---

## 5. DataLayer Events

### 5.1 Standard GA4 / Enhanced Ecommerce Events

| Event Name | Description |
|---|---|
| `page_view` | Page load / virtual pageview |
| `view_item` | Product detail page view |
| `add_to_cart` | Item added to cart |
| `remove_from_cart` | Item removed from cart |
| `checkout` | Checkout initiation |
| `purchase` | Completed transaction |
| `refund` | Order refund |
| `click` | Generic click event |

### 5.2 GTM System Events

| Event Name | Description |
|---|---|
| `gtm.js` | GTM JavaScript loaded |
| `gtm.load` | Container fully loaded |
| `gtm.sync` | Synchronous tag sync |
| `gtm.formSubmit` | Form submission detected |
| `gtm.linkClick` | Link click detected |
| `gtm.historyChange` | SPA route changed |

### 5.3 Custom Events

- Custom `eventName` parameters are supported throughout
- Conversion events mapped through The Trade Desk RDT layer (`ttdConversionEventsLayer`)
- Purchase events route to all active conversion tags (Google Ads, Floodlight, Meta, Trade Desk)

---

## 6. Variables & Macros

### 6.1 DataLayer Variables

| Variable | Maps To |
|---|---|
| `gtm.newUrl` | New page URL on navigation |
| `gtm.element` | Clicked DOM element |
| `gtm.triggers` | Fired trigger IDs |
| `gtm.uniqueEventId` | Unique ID per event firing |
| `event` | Event name string |
| `value` | Transaction / event value |
| `category` | Event category |
| `_url` | Custom URL override |
| `title` | Page or element title |
| `name` | Entity name |
| `extref` | External referrer |

### 6.2 Ecommerce DataLayer Variables

| Variable | Purpose |
|---|---|
| `ecommerce.transaction_id` | Order ID |
| `ecommerce.value` | Revenue |
| `ecommerce.currency` | Currency code |
| `ecommerce.tax` | Tax amount |
| `ecommerce.shipping` | Shipping cost |
| `ecommerce.coupon` | Coupon code applied |
| `ecommerce.affiliation` | Store / location affiliation |
| `ecommerce.items` | Product items array |
| `items[].item_id` | Product SKU/ID |
| `items[].item_name` | Product name |
| `items[].item_category` | Product category |
| `items[].quantity` | Quantity |
| `items[].price` | Unit price |

### 6.3 Custom Dimensions / Metrics

- Custom dimensions 1–23+ are mapped (exact names obfuscated by minification)
- `_clientId` stored in `localStorage` for cross-session persistence
- User ID tracking configured
- GCLID auto-collection for paid search attribution

---

## 7. Ecommerce Tracking

The ecommerce tracking implementation follows the **GA4 Enhanced Ecommerce schema** and covers the full purchase funnel:

| Funnel Stage | Event | Status |
|---|---|---|
| Product Discovery | `view_item_list` | Configured |
| Product Detail | `view_item` | Configured |
| Add to Cart | `add_to_cart` | Configured |
| Remove from Cart | `remove_from_cart` | Configured |
| Checkout Start | `begin_checkout` / `checkout` | Configured |
| Purchase Complete | `purchase` | Configured |
| Refund | `refund` | Configured |

**Purchase event data includes:**
- `transaction_id` (Order ID)
- `value` (Revenue)
- `currency`
- `tax`
- `shipping`
- `coupon`
- `affiliation` (store/location)
- Full `items[]` array with `item_id`, `item_name`, `item_category`, `quantity`, `price`

The purchase event routes to **all active conversion destinations**: Google Ads (both accounts), Floodlight, Meta Pixel, and The Trade Desk.

---

## 8. Consent & Privacy Management

### 8.1 Consent Signal Mapping

| Consent Signal | Controls |
|---|---|
| `ad_storage` | Advertising cookie writes (Google Ads, Floodlight) |
| `analytics_storage` | Analytics cookie writes (GA4, UA) |
| `ad_user_data` | Sending user data to ad platforms |
| `ad_personalization` | Personalized advertising |
| `functionality_storage` | Functional/preference cookies |
| `personalization_storage` | Personalization features |

### 8.2 OneTrust Integration

- **OptanonConsent** cookie is read to determine user consent choices
- **OnetrustActiveGroups** variable drives consent signal mapping
- Consent is consumed by `__cvt_54143237_349` and mapped through `__cvt_PZ64R`

### 8.3 TCF (IAB Transparency & Consent Framework)

- TCF integration is present, indicating IAB-compliant consent signaling
- This is used for partners like The Trade Desk and Meta that participate in TCF

### 8.4 Privacy Concerns

| Concern | Detail |
|---|---|
| localStorage Client ID | `_clientId` key written without clear consent-gating check |
| Cross-Domain GCLID | Auto-linker decorates URLs across domains — may propagate identifiers without user awareness |
| Multiple External Script Injections | Trade Desk and Meta scripts are injected at runtime from external domains |

---

## 9. Cross-Domain Tracking

The GCLID auto-linker is configured to maintain session and attribution continuity across the following owned domains:

| Domain | Purpose |
|---|---|
| `thecheesecakefactory.com` | Primary website |
| `locations.thecheesecakefactory.com` | Location finder subdomain |
| `thecheesecakefactory.cashstar.com` | Gift card / payment system (CashStar) |

**Form decoration** is enabled, meaning form submissions to cross-domain URLs will also carry tracking parameters.

> **Note:** The presence of `cashstar.com` confirms integration with a third-party gift card platform. Confirm with the client that PII is not inadvertently passed via URL parameters to CashStar.

---

## 10. Anomalies & Issues

### Issue 1 — Universal Analytics (GA v3) Still Active
**Severity: High**

`__ua` tags with `ga.getAll()` references remain in the container. Google sunset Universal Analytics on **July 1, 2023**. UA is no longer processing data. These tags are dead weight firing on every page.

- **Risk:** Performance overhead, potential JavaScript errors if the UA library fails to load
- **Action:** Remove all `__ua` tags and the UA settings variable

---

### Issue 2 — Two Active Google Ads Conversion Accounts
**Severity: Medium**

Conversion ID `827926136` and `861631966` are both present. This may indicate:
- An account migration that was never fully cut over
- A legacy agency account alongside a new in-house account
- Intentional multi-account structure (e.g., brand vs. franchise campaigns)

- **Risk:** Double-counting conversions in reporting; inflated ROAS
- **Action:** Confirm with Google Ads team which account(s) are active and which should be removed

---

### Issue 3 — Duplicate / Conflicting Consent Handlers
**Severity: Medium**

Two separate consent templates (`__cvt_54143237_349` and `__cvt_PZ64R`) both handle consent signal mapping. If these fire in a non-deterministic order, one may overwrite the other's consent state.

- **Risk:** Tags may fire before consent is applied, or consent may be applied incorrectly
- **Action:** Consolidate into a single consent initialization tag; use trigger sequencing (tag sequencing) to guarantee order

---

### Issue 4 — Extremely High Tag Volume (564 Tag IDs)
**Severity: Medium**

564 unique tag IDs in a single container is abnormally large. This volume can cause:
- Increased page load latency
- Harder-to-maintain configuration
- Higher probability of conflicting tags
- GTM's own JavaScript payload becoming a performance bottleneck

- **Action:** Audit for deprecated, unused, or redundant tags; consider splitting into multiple containers (e.g., marketing vs. analytics) if warranted

---

### Issue 5 — Incomplete GA4 Migration
**Severity: Medium**

Both `__googtag` (GA4) and `__ua` (Universal Analytics) are present. The implementation is mid-migration with no apparent cutover date enforced.

- **Risk:** Inconsistent data in both properties during the overlap period
- **Action:** Confirm GA4 is fully validated, then remove all UA tags in a single container version publish

---

### Issue 6 — External Script Injection (Trade Desk, Meta)
**Severity: Low–Medium**

`__cvt_T5P92` injects `https://js.adsrvr.org/conversionEvents-v1.min.js` at runtime. Meta's `fbevents.js` is similarly injected. These external scripts execute with full page context.

- **Risk:** If these CDN URLs are ever compromised or change behavior, the scripts will run on production pages before any GTM review
- **Action:** Ensure Subresource Integrity (SRI) hashes or CSP headers are in place; review vendor security posture annually

---

### Issue 7 — LocalStorage Client ID Without Clear Consent Gate
**Severity: Low–Medium**

`_clientId` is written to `localStorage` for cross-session tracking. localStorage persistence does not expire and is not cleared by standard cookie consent banners unless explicitly coded.

- **Risk:** Non-compliant with CCPA/GDPR if firing before or without explicit analytics consent
- **Action:** Verify `_clientId` writes are gated behind `analytics_storage: granted`

---

### Issue 8 — Floodlight Activity Verification
**Severity: Low**

The Floodlight activity `ccfrwd21` under group `ccfrewar` appears to target the **Rewards program**. If the Cheesecake Factory Rewards program has changed platforms or been deprecated, this activity may be orphaned.

- **Action:** Confirm with DV360/Display & Video 360 team that this activity is still mapped to an active campaign

---

### Issue 9 — Reddit Pixel (`sc-static.net`)
**Severity: Informational**

A script loaded from `sc-static.net/scevent.min.js` is present. This domain hosts the Reddit Ads pixel. This is legitimate but should be documented in the vendor inventory and tagged in the consent framework under `ad_storage`.

- **Action:** Confirm Reddit is an active paid channel and ensure the pixel is consent-gated

---

### Issue 10 — CashStar Cross-Domain URL Decoration
**Severity: Informational**

The auto-linker decorates links to `thecheesecakefactory.cashstar.com`. CashStar is a third-party gift card platform (not owned infrastructure). URL decoration may pass `_gl` linker parameters containing a hashed Client ID to a third-party domain.

- **Risk:** Potential PII leakage or data sharing obligations under CCPA/GDPR depending on data processing agreement with CashStar
- **Action:** Review DPA with CashStar; confirm `_gl` parameter handling on their end

---

## 11. Recommendations Summary

| Priority | Recommendation |
|---|---|
| **P1 — High** | Remove all Universal Analytics (`__ua`) tags — UA is sunset and non-functional |
| **P1 — High** | Resolve dual Google Ads conversion accounts — confirm which are active to prevent double-counting |
| **P2 — Medium** | Consolidate duplicate consent handlers into a single tag with sequencing |
| **P2 — Medium** | Conduct full tag audit to reduce the 564-tag payload — archive or delete unused tags |
| **P2 — Medium** | Complete GA4 migration formally; publish a container version that removes all UA remnants |
| **P3 — Low** | Gate `_clientId` localStorage writes behind `analytics_storage: granted` |
| **P3 — Low** | Validate Floodlight activity `ccfrwd21` is still mapped to an active DV360 campaign |
| **P3 — Low** | Add Reddit pixel (`sc-static.net`) to the formal vendor/consent inventory |
| **P3 — Low** | Review CashStar DPA regarding `_gl` URL parameter decoration |
| **P3 — Low** | Consider CSP headers and/or SRI for externally injected vendor scripts |

---

## 12. File Statistics

| Metric | Value |
|---|---|
| File Size | 702 KB |
| Total Lines | 1,149 |
| Unique Tag IDs | 564 |
| Unique Tag Function Types | 42+ |
| Custom Vendor Templates | 9 |
| Estimated Total Tags | 200+ |
| Third-Party Vendor Scripts | 10+ |
| Consent Signal Types | 6 |
| Cross-Domain Linked Domains | 3 |
| Google Ads Conversion Accounts | 2 |

---

*Audit prepared by MashMetrics — 2026-04-23*

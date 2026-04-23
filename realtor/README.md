# GTM Audit: Realtor.com — Server-Side GTM + Full Martech Stack Analysis

**Audit Date:** April 23, 2026
**URL Audited:** https://www.realtor.com
**GTM Setup:** Server-side GTM (sGTM) via first-party proxy
**sGTM Proxy Domain:** `api.frontdoor.realtor.com/gtm-tagging/`
**Audit Method:** Playwright full-page network interception

---

## 1. Executive Summary

Realtor.com operates a **sophisticated, multi-layer martech stack** anchored by a **server-side Google Tag Manager (sGTM)** deployment with a first-party proxy domain at `api.frontdoor.realtor.com/gtm-tagging/`. The sGTM architecture is complemented by **Adobe Launch** (Adobe Experience Platform tag management), **Amplitude** with Session Replay, and a **Segment CDP**.

The deployment demonstrates significant sophistication: two GA4 measurement IDs (`G-07XBH6XBNS` via sGTM, `G-MS5EHT6J6V` direct), Floodlight/Campaign Manager (`DC-10291144`), Adobe Launch (`property 6809d1ba6f0c`), Amplitude Session Replay (API key `c07a79acf5384d28a4bf5b6e040d2946`), Segment CDP, Permutive audience segmentation, and Bing Ads. The use of sGTM alongside Adobe Launch and Segment CDP is an enterprise-grade architecture typical of large media/real estate portals.

The critical gap is the absence of Google Consent Mode v2 — all tags fire unconditionally despite the multi-TMS complexity.

---

## 2. Tag Management Infrastructure

| Attribute | Value |
|-----------|-------|
| Primary TMS | Server-side GTM (sGTM) |
| sGTM Proxy Domain | `api.frontdoor.realtor.com/gtm-tagging/` |
| Secondary TMS | Adobe Launch (Adobe Experience Platform) |
| CDP | Segment |
| Client-Side GTM | Not loaded from `googletagmanager.com` |

---

## 3. Full Platform Inventory

### 3.1 Analytics & Measurement

| Platform | ID / Endpoint | Notes |
|----------|---------------|-------|
| GA4 (via sGTM) | `api.frontdoor.realtor.com/gtm-tagging/g/collect`, `G-07XBH6XBNS` | First-party collection path; improved data quality |
| GA4 (direct) | `www.google-analytics.com/g/collect`, `G-MS5EHT6J6V` | Client-side direct — dual collection (see §10.2) |
| Amplitude Analytics | `api2.amplitude.com/2/httpapi` | API key `c07a79acf5384d28a4bf5b6e040d2946`; product analytics platform |
| Amplitude Session Replay | `sr-client-cfg.amplitude.com` | Session recording + funnel replay |
| Amplitude Experiment Flags | `api.lab.amplitude.com` | Feature flags + A/B test assignment |

### 3.2 Tag Management

| Platform | Property / Endpoint | Notes |
|----------|---------------------|-------|
| Adobe Launch | `assets.adobedtm.com/6809d1ba6f0c/c4bef609fe0d/launch-b1aeef4798eb.min.js` | Adobe Experience Platform tag manager; property `6809d1ba6f0c` |
| Server-Side GTM | `api.frontdoor.realtor.com/gtm-tagging/` | First-party sGTM proxy + service worker |

### 3.3 Customer Data Platform

| Platform | ID / Endpoint | Notes |
|----------|---------------|-------|
| Segment CDP | `cdn.segment.com`, `api.segment.io` | Project key `AQDwyFATlYKIsir9uod3ma82uVwkfkGN` — central event routing hub |

### 3.4 Audience & Personalization

| Platform | Endpoint | Notes |
|----------|----------|-------|
| Permutive | `api.permutive.com/adv/v4/segment` | Audience segmentation for programmatic advertising |

### 3.5 Google Advertising & Conversion

| Platform | ID / Endpoint | Notes |
|----------|---------------|-------|
| Floodlight / Campaign Manager | `ad.doubleclick.net/activity`, `DC-10291144` | src=10291144; `leads/pageview`, `convert/visit`, `retarget/wholesit` |
| Google Ads | Via `scrsrc=www.googletagmanager.com` in ccm/collect | Conversion signals present via sGTM |

### 3.6 Search Advertising

| Platform | Endpoint | Notes |
|----------|----------|-------|
| Bing Ads (Microsoft Ads) | `bat.bing.com` | UET universal event tracking |

### 3.7 sGTM Service Worker

A service worker iframe is registered at `api.frontdoor.realtor.com/gtm-tagging/_/service_worker/63b0/sw_iframe.html`. This enables enhanced measurement persistence — first-party cookies written by the sGTM server context survive ITP/browser restrictions and persist across sessions.

---

## 4. Conversion Tracking

| Account / Tag | ID | Type |
|---|---|---|
| Floodlight / Campaign Manager | `DC-10291144` (src=10291144) | `leads/pageview`, `convert/visit`, `retarget/wholesit` |
| Google Ads | Not directly extracted (via sGTM) | Conversion signals confirmed present |
| Bing Ads UET | `bat.bing.com` | Universal event tracking |

Multiple Floodlight activity types on the homepage indicate a well-structured conversion taxonomy (lead, visit, retargeting signals). The `retarget/wholesit` activity suggests site-wide remarketing is active.

---

## 5. DataLayer Events

Not directly observable without sGTM container access. Segment CDP (`api.segment.io`) likely serves as the canonical event bus — events fired into Segment are routed to GA4, Amplitude, Floodlight, and other downstream destinations. This architecture (Segment as event hub with multiple downstream connectors) explains the presence of both Adobe Launch and sGTM for different tag categories.

GA4 `page_view` confirmed on load via both sGTM and direct collection paths.

---

## 6. Variables & Macros

| Category | Detected Values |
|----------|-----------------|
| UA Property IDs | — |
| GA4 Measurement IDs | `G-07XBH6XBNS`, `G-MS5EHT6J6V` |
| Google Ads IDs | Present via sGTM (not directly extracted) |
| Floodlight / CM IDs | `DC-10291144` |
| Amplitude API Key | `c07a79acf5384d28a4bf5b6e040d2946` |
| Segment Write Key | `AQDwyFATlYKIsir9uod3ma82uVwkfkGN` |
| Adobe Launch Property | `6809d1ba6f0c` |

---

## 7. Ecommerce Tracking

Realtor.com's ecommerce model involves lead generation and property inquiries. Amplitude's product analytics platform (with Session Replay and Experiment) is particularly well-suited to funnel analysis for real estate — user journeys from search to inquiry can be tracked across the full session. Ecommerce events should be audited on property listing pages and inquiry/contact forms.

---

## 8. Consent & Privacy

No explicit CMP was detected during the homepage session. Floodlight, Segment, Permutive, Bing Ads, and Amplitude all fire on page load without an observable consent interaction. The `npa=0` parameter in Floodlight requests confirms personalized advertising is active by default.

| Signal | Detected |
|--------|----------|
| `ad_storage` | ❌ Not observed |
| `analytics_storage` | ❌ Not observed |
| `ad_user_data` | ❌ Not observed |
| `ad_personalization` | ❌ Not observed |
| `functionality_storage` | ❌ Not observed |
| `personalization_storage` | ❌ Not observed |
| `security_storage` | ❌ Not observed |

**Google Consent Mode v2 signals were not observed.** This is a gap even with sGTM — consent signals must be passed through the data layer regardless of tag delivery architecture.

---

## 9. Cross-Domain Tracking

No explicit cross-domain linker observed. The sGTM service worker handles first-party cookie persistence across sessions. Realtor.com is part of News Corp's real estate portfolio — cross-domain attribution between `realtor.com`, `move.com`, and other News Corp properties should be audited.

---

## 10. Anomalies & Issues

### 10.1. [HIGH] Google Consent Mode v2 Not Observed

No consent signals detected. All tags — GA4 (both paths), Floodlight, Amplitude, Segment, Permutive, Bing Ads — fire unconditionally. With `npa=0` in Floodlight requests, personalised advertising is active for all visitors. Segment CDP likely fans out events to additional downstream destinations not visible from homepage inspection.

**Recommendation:** Implement a CMP and integrate Consent Mode v2 with the sGTM container. Configure default consent state before any tag fires. All Segment destinations should be mapped to consent categories so the CDP respects user preferences downstream.

### 10.2. [MEDIUM] Dual GA4 Collection Paths — Fragmented Analytics

Two GA4 measurement IDs are active simultaneously: `G-07XBH6XBNS` via sGTM and `G-MS5EHT6J6V` via direct `google-analytics.com` collect. This creates two separate GA4 properties receiving data, fragmenting the analytics view and inflating session counts in aggregate reporting.

**Recommendation:** Determine which property is authoritative. Decommission the legacy property or consolidate to a single sGTM-routed path for consistent first-party data quality.

### 10.3. [MEDIUM] Adobe Launch + sGTM — Dual TMS Governance Risk

Running both Adobe Launch and sGTM in parallel creates a dual-TMS environment. Tags can be deployed from either system without visibility into the other, increasing the risk of duplicate tracking, conflicting tag firing conditions, and governance gaps.

**Recommendation:** Document the ownership boundary between Adobe Launch and sGTM — which platform owns which tag categories. Ideally, consolidate to a single TMS over time to reduce governance complexity.

### 10.4. [MEDIUM] sGTM Container Not Auditable Without Server Access

The sGTM container configuration cannot be inspected from client-side network interception. Tag inventory, trigger logic, Segment destination routing, and variable configuration are only visible in the GTM and Segment interfaces.

**Recommendation:** Conduct a full sGTM audit via GTM Preview mode. Export container and document all server-side transformations. Also review Segment workspace for destination configurations and event schema documentation.

### 10.5. [MEDIUM] Amplitude Session Replay — Privacy Implications

Amplitude Session Replay (`sr-client-cfg.amplitude.com`) records user interactions and screen captures. This involves capturing potentially sensitive content for users browsing property listings, prices, and financial information. Session replay data requires explicit consent and appropriate data retention limits.

**Recommendation:** Confirm Amplitude Session Replay is gated behind consent. Review Amplitude's data retention settings. Mask sensitive fields (contact forms, financial details) in the Session Replay configuration.

### 10.6. [LOW-MEDIUM] Permutive Audience Segmentation — Consent Gating

Permutive (`api.permutive.com`) fires on page load collecting audience segmentation data. This third-party data processor enables programmatic advertising targeting.

**Recommendation:** Gate Permutive behind `analytics_storage` or advertising consent. Review Permutive DPA and confirm CCPA/GDPR compliance for US and international traffic.

### 10.7. [INFORMATIONAL] sGTM Service Worker Active

The GTM service worker extends first-party cookie lifetime, improving cross-session attribution beyond ITP limits. This is a deliberate, privacy-enhancing architecture choice — not a concern in itself, but should be documented for future maintainers and disclosed in the privacy policy.

---

## 11. Recommendations Summary

### P1 — Immediate Action Required

- **No Consent Mode v2:** Implement CMP integration with sGTM and configure default consent state before tags fire. Ensure Segment CDP respects consent signals across all destinations.

### P2 — Address Within 30 Days

- **Dual GA4 Properties:** Consolidate to a single measurement ID. Audit both properties to identify historical data continuity.
- **Adobe Launch + sGTM Governance:** Document ownership boundary and consolidation roadmap.
- **sGTM + Segment Container Audit:** Full inventory via GTM Preview mode + Segment workspace review.
- **Amplitude Session Replay Consent:** Confirm replay is gated behind consent; configure field masking for sensitive content.

### P3 — Review / Informational

- **Permutive Consent Gate:** Verify consent category mapping and DPA alignment.
- **sGTM Service Worker:** Document architecture for privacy policy disclosure and future maintainers.

---

## 12. File Statistics

| Metric | Value |
|--------|-------|
| GTM Container | sGTM (server-side, not capturable) |
| sGTM Proxy Domain | `api.frontdoor.realtor.com/gtm-tagging/` |
| Adobe Launch Property | `6809d1ba6f0c` |
| GA4 IDs | `G-07XBH6XBNS`, `G-MS5EHT6J6V` |
| UA IDs | — |
| Google Ads IDs | Via sGTM (not directly extracted) |
| Floodlight IDs | `DC-10291144` |
| CDP | Segment (`AQDwyFATlYKIsir9uod3ma82uVwkfkGN`) |
| Analytics Platform | Amplitude (API `c07a79acf5384d28a4bf5b6e040d2946`) |
| Session Replay | Amplitude Session Replay |
| Audience Platform | Permutive |
| Search Ads | Bing Ads (UET) |
| Consent Platform | Not detected |
| Consent Mode v2 Signals | 0 / 7 |
| Anomalies Found | 7 |

---

_Audit generated April 23, 2026. Based on Playwright network interception. sGTM proxy prevents client-side container capture. All findings derived from observable outbound network requests._

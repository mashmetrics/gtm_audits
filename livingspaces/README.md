# GTM Audit: Living Spaces — Tealium iQ + Full Martech Stack Analysis

**Audit Date:** April 23, 2026
**URL Audited:** https://www.livingspaces.com
**Tag Management System:** Tealium iQ (`livingspaces/main`)
**Audit Method:** MCP browser session (user bypass of Cloudflare challenge) + Playwright network interception

---

## 1. Executive Summary

Living Spaces does **not** use Google Tag Manager. Their tag management is handled by **Tealium iQ** (`tags.tiqcdn.com/utag/livingspaces/main/prod/utag.js`) with **26+ individual tag files** loaded from the Tealium CDN. The site operates a well-instrumented ecommerce stack appropriate for a mid-size furniture retailer.

Key identifiers: Google Analytics `UA-463007-1` + GA4 `G-90SDY29WWD`, two Google Ads accounts (`AW-808649814`, `AW-1068188947`), Floodlight/CM `DC-8963401`, Meta/Facebook Pixel `851499071559205`, Pinterest `2618150064242`, Optimizely experimentation, BazaarVoice reviews analytics, and Yahoo/Verizon Ads.

Critical findings: (1) **Universal Analytics `UA-463007-1` is still active** — UA was sunset July 1, 2024, and is recording nothing; (2) **Google Consent Mode v2 is not implemented** — all 26+ vendor tags fire unconditionally; (3) **TikTok Pixel is deployed but broken** — `ERR_CONNECTION_RESET` on every request.

The initial audit session was blocked by **Cloudflare bot management** (JS challenge interstitial). Data collection required a manual browser session after the user clicked through the challenge.

---

## 2. Tag Management System

| Attribute | Value |
|-----------|-------|
| Tag Management System | Tealium iQ (`livingspaces/main`) |
| Tealium Profile | `livingspaces/main` (production) |
| Tealium CDN | `tags.tiqcdn.com/utag/livingspaces/main/prod/` |
| GTM Container | Not present |
| Tag Files Loaded | 26+ utag tag files |

### Tealium Tag Files Observed

`utag.js` (core loader) + individual tag files: `utag.2`, `utag.3`, `utag.7`, `utag.22`, `utag.53`, `utag.59`, `utag.60`, `utag.74`, `utag.86`, `utag.92`, `utag.93`, `utag.104`, `utag.105`, `utag.115`, `utag.126`, `utag.133`, `utag.148`, `utag.165`, `utag.169`, `utag.179`, `utag.180`, `utag.181`, `utag.185`, `utag.194`, `utag.202`, `utag.204`

---

## 3. Full Platform Inventory

### 3.1 Google Analytics

| Platform | ID | Notes |
|----------|----|-------|
| Universal Analytics | `UA-463007-1` | ⚠️ Sunset July 1, 2024 — no data recorded. Custom dimensions cd4, cd5, cd17, cd22, cd24, cd26 detected |
| GA4 | `G-90SDY29WWD` | Active — primary analytics property |

### 3.2 Google Advertising & Conversion

| Platform | ID | Notes |
|----------|----|-------|
| Google Ads (Remarketing) | `AW-808649814` | Remarketing tag + Enhanced Conversions label `TvL_CLuYi8gCENaIzIED` |
| Google Ads (Conversion) | `AW-1068188947` | Secondary conversion account |
| Floodlight / Campaign Manager | `DC-8963401` | src=8963401; activity types `brows0/livs-0` and `brows0/unive0`; custom variables u1–u3, u19 |

### 3.3 Social & Retargeting

| Platform | ID | Notes |
|----------|----|-------|
| Meta / Facebook Pixel | `851499071559205` | Hashed email present; deployed via Tealium (`a=tmtealium` in payload) |
| Pinterest Tag | `2618150064242` | Hashed external_id in payload; Tealium-deployed |
| TikTok Pixel | `CAH7GURC77U8NB8SJ6FG` | `ERR_CONNECTION_RESET` — deployed but broken |

### 3.4 Search Advertising

| Platform | ID / Endpoint | Notes |
|----------|---------------|-------|
| Bing Ads (Microsoft Ads) | Tag `5035944` | `bat.bing.com` — UET tracking |
| Yahoo / Verizon Ads | `sp.analytics.yahoo.com` | Yahoo DSP / Verizon Media analytics |

### 3.5 Experimentation & Personalization

| Platform | Endpoint | Notes |
|----------|----------|-------|
| Optimizely Experimentation | `optimizely.com` | A/B testing and feature flags |
| Optimizely Product Recommendations | `livingspaceprod.eu1.productrecs.optimizely.com` | ML-driven product recommendation engine |

### 3.6 Reviews & UGC

| Platform | Endpoint | Notes |
|----------|----------|-------|
| BazaarVoice | `apps.bazaarvoice.com/analytics` | Reviews analytics and UGC engagement tracking |

---

## 4. Conversion Tracking

| Account | ID | Activity |
|---|---|---|
| Google Ads (Remarketing + EC) | `AW-808649814` | Remarketing tag + Enhanced Conversions (`TvL_CLuYi8gCENaIzIED`) |
| Google Ads (Conversion) | `AW-1068188947` | Secondary account — confirm purpose with paid team |
| Floodlight / CM | `DC-8963401` | `brows0/livs-0` (browse/Living Spaces activity) + `brows0/unive0` (universal browse); custom vars u1–u3, u19 |
| Meta Pixel | `851499071559205` | Page view + likely purchase events on confirmation |
| Pinterest | `2618150064242` | Page view; likely purchase events on confirmation |
| Bing UET | `5035944` | Universal Event Tracking |

Enhanced Conversions are active via `AW-808649814` with hashed email data (`TvL_CLuYi8gCENaIzIED` label). This is appropriate for ecommerce purchase confirmation pages but should be verified it is scoped correctly and not firing on browse-only sessions.

---

## 5. DataLayer Events

Living Spaces uses Tealium's `utag.data` and `utag.link` data layer pattern. Custom dimensions observed in UA calls:

| Dimension | Likely Purpose |
|-----------|---------------|
| `cd4` | Product category or page type |
| `cd5` | Content group or section |
| `cd17` | Custom user segment |
| `cd22` | Campaign or source parameter |
| `cd24` | Store / location identifier |
| `cd26` | Product variant or attribute |

Full event taxonomy (add-to-cart, checkout steps, purchase) requires Tealium iQ interface access to verify — the 26 loaded tag files suggest a comprehensive ecommerce event implementation.

---

## 6. Variables & Macros

| Category | Detected Values |
|----------|-----------------|
| UA Property IDs | `UA-463007-1` ⚠️ Sunset |
| GA4 Measurement IDs | `G-90SDY29WWD` |
| Google Ads IDs | `AW-808649814`, `AW-1068188947` |
| Floodlight / CM IDs | `DC-8963401` |
| Meta Pixel | `851499071559205` |
| Pinterest Advertiser | `2618150064242` |
| TikTok Pixel | `CAH7GURC77U8NB8SJ6FG` |
| Bing Ads Tag | `5035944` |

---

## 7. Ecommerce Tracking

Living Spaces is an ecommerce retailer — product browsing, cart, and purchase tracking are core to measurement. The Tealium tag file count (26+) and the presence of Floodlight counter activities (`brows0/livs-0`), Enhanced Conversions, and Pinterest/Meta pixels with hashed email all indicate a reasonably complete ecommerce instrumentation.

Areas to audit further:
- GA4 purchase event on order confirmation page
- Cart abandonment event coverage
- Optimizely product recommendation click attribution
- BazaarVoice review interaction events

---

## 8. Consent & Privacy

No consent management platform was observed during the session. All 26+ Tealium tag files loaded unconditionally on page load, including Meta, Pinterest, TikTok, and advertising pixels. Google Consent Mode v2 signals were not present in any Google tag collect calls.

| Signal | Detected |
|--------|----------|
| `ad_storage` | ❌ Not observed |
| `analytics_storage` | ❌ Not observed |
| `ad_user_data` | ❌ Not observed |
| `ad_personalization` | ❌ Not observed |
| `functionality_storage` | ❌ Not observed |
| `personalization_storage` | ❌ Not observed |
| `security_storage` | ❌ Not observed |

Living Spaces sells to US consumers and likely has California-based customers, triggering CCPA obligations. The absence of consent management for third-party advertising pixels (Meta, Pinterest, TikTok, Bing) is a compliance gap. Tealium iQ has native integrations with OneTrust, TrustArc, and Cookiebot — implementing a CMP through the existing Tealium infrastructure is achievable without a re-architecture.

---

## 9. Cross-Domain Tracking

No explicit cross-domain linker detected on the homepage. Living Spaces may use a separate checkout or cart subdomain — cross-domain session continuity should be audited on the cart and checkout flows to ensure GA4 sessions persist across domain boundaries.

---

## 10. Anomalies & Issues

### 10.1. [HIGH] Universal Analytics UA-463007-1 Still Active

`UA-463007-1` is still loading and sending collect calls. Universal Analytics was permanently sunset on July 1, 2024. All hits are silently discarded by Google — the tag is dead code that adds page-load overhead and Tealium container weight. Custom dimensions cd4/cd5/cd17/cd22/cd24/cd26 are configured but collecting nothing.

**Recommendation:** Remove the UA tag from the Tealium iQ container. Archive the UA property in Google Analytics Admin. Migrate any custom dimension logic to GA4 custom dimensions.

### 10.2. [HIGH] Google Consent Mode v2 Not Implemented

No consent signals (ad_storage, analytics_storage, etc.) were detected. All vendor tags — Google, Meta, Pinterest, Bing, Yahoo, TikTok — fire unconditionally for all visitors. For a retailer with California customers, the absence of consent controls for third-party advertising pixels (Meta, Pinterest, TikTok) is a CCPA compliance risk.

**Recommendation:** Implement a CMP and configure Consent Mode v2 via the Tealium iQ container. Tealium has pre-built integrations with OneTrust, TrustArc, and Cookiebot. All advertising and analytics tags should be gated behind the appropriate consent category in the Tealium Audience Stream.

### 10.3. [HIGH] TikTok Pixel Broken — ERR_CONNECTION_RESET

TikTok Pixel `CAH7GURC77U8NB8SJ6FG` is deployed in the Tealium container but returns `ERR_CONNECTION_RESET` on every request. TikTok data collection is completely broken — no pageviews, events, or conversions are reaching TikTok.

**Recommendation:** Investigate the TikTok pixel connectivity issue. Check if network-level blocking (ISP, CDN, or corporate firewall) is affecting the endpoint. If TikTok advertising is active, fix the pixel; if not, remove it to reduce container weight and eliminate failed network requests.

### 10.4. [MEDIUM] Two Google Ads Accounts Active

`AW-808649814` (remarketing + Enhanced Conversions) and `AW-1068188947` (conversion) are both present. Dual Ads accounts create attribution ambiguity and may result in conversion double-counting if both accounts track the same events.

**Recommendation:** Confirm both accounts are intentionally active and owned by Living Spaces' paid search team. If one account is a legacy or agency-owned account, consolidate to a single Google Ads account.

### 10.5. [MEDIUM] Tealium Container Not Auditable Without Interface Access

The full Tealium iQ tag configuration, load rules, variable mappings, and Audience Stream configuration cannot be determined from client-side network interception. The 26 tag files loaded suggest a comprehensive implementation but the trigger conditions and data layer variable bindings are not visible.

**Recommendation:** Conduct a full Tealium iQ container audit via the Tealium interface. Export the `utag.sync.js` and individual tag files for review. Document load rule conditions for all tags.

### 10.6. [MEDIUM] Floodlight Custom Variables u1–u3, u19 — Data Quality

Floodlight custom variables u1–u3 and u19 are present in activity calls. The specific values these carry on the homepage were not captured — if they are expected to contain product/campaign data, empty values on some page types may indicate incomplete population logic.

**Recommendation:** Verify the intended population for u1–u3 and u19 across all page templates (homepage, category, PDP, cart, confirmation). Document the expected value for each variable per page type.

### 10.7. [LOW] Yahoo/Verizon Ads — Confirm Active Campaigns

`sp.analytics.yahoo.com` requests were observed. Yahoo DSP / Verizon Media is a less common platform for furniture retail. Confirm this is an active media channel and not a legacy tag from a previous agency or campaign.

**Recommendation:** Confirm with the paid media team that Yahoo/Verizon campaigns are actively running. Remove the tag if the channel is no longer active.

---

## 11. Recommendations Summary

### P1 — Immediate Action Required

- **UA-463007-1 Still Active:** Remove from Tealium iQ — records nothing since July 2024. Migrate custom dimension logic to GA4.
- **No Consent Mode v2:** Implement CMP + Consent Mode v2 via Tealium. Gate all advertising and analytics tags behind appropriate consent categories. Required for CCPA compliance with California customers.
- **TikTok Pixel Broken:** Fix or remove `CAH7GURC77U8NB8SJ6FG` — every request fails silently.

### P2 — Address Within 30 Days

- **Dual Google Ads Accounts:** Confirm both AW accounts are intentionally active. Audit for conversion double-counting.
- **Tealium Container Audit:** Full tag inventory, load rule review, and variable mapping documentation via Tealium iQ interface.
- **Floodlight Variable Verification:** Confirm u1–u3 and u19 are populated correctly across all page types.

### P3 — Review / Informational

- **Yahoo/Verizon Ads:** Confirm channel is active; remove if not.
- **Cross-Domain Checkout:** Audit GA4 session continuity across cart/checkout subdomain boundaries.
- **BazaarVoice Integration:** Verify review event data is flowing to GA4 via Tealium.

---

## 12. File Statistics

| Metric | Value |
|--------|-------|
| Tag Management System | Tealium iQ (`livingspaces/main`) |
| Tealium Tag Files | 26+ utag files |
| GTM Container | Not present |
| UA IDs | `UA-463007-1` ⚠️ |
| GA4 IDs | `G-90SDY29WWD` |
| Google Ads IDs | `AW-808649814`, `AW-1068188947` |
| Floodlight IDs | `DC-8963401` |
| Meta Pixel | `851499071559205` |
| Pinterest | `2618150064242` |
| TikTok Pixel | `CAH7GURC77U8NB8SJ6FG` (broken) |
| Bing Ads | `5035944` |
| Experimentation | Optimizely |
| Product Recommendations | Optimizely |
| Reviews | BazaarVoice |
| Consent Platform | Not detected |
| Consent Mode v2 Signals | 0 / 7 |
| Anomalies Found | 7 |
| Audit Blocker | Cloudflare bot challenge (bypassed manually) |

---

_Audit generated April 23, 2026. Initial automated Playwright session was blocked by Cloudflare bot management. Data captured via manual MCP browser session after user bypassed the challenge. All findings derived from observable outbound network requests. Tealium iQ container configuration (load rules, variable mappings) requires interface access for full audit._

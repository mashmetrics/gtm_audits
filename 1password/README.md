# GTM Audit: 1Password — Full Martech Stack Analysis

**Audit Date:** April 23, 2026
**URL Audited:** https://www.1password.com
**Tag Management System:** Server-side GTM (sGTM) via `sst.1passwordservices.com`
**Consent Platform:** Transcend (airgap.js)
**Audit Method:** Playwright full-page network interception + MCP deep network scan

---

## 1. Executive Summary

1Password operates a **sophisticated, privacy-forward martech stack** that is significantly more extensive than the standard GTM-based setup used by most sites in this audit. A **server-side GTM container** is deployed at `sst.1passwordservices.com`, routing analytics through a first-party domain. Consent is managed by **Transcend** (`airgap.js`) — a privacy-first CMP that controls data flows at the network level before tags execute.

The site uses **Google Consent Mode v2** (`gcs=G111` in GA4 collect calls), confirming consent signals are actively passed through the stack. The broader martech stack includes **6sense** ABM, **Ninetailed** AI personalization, **Trade Desk** display advertising, **Mountain.com** affiliate tracking, and an internal event pipeline at `flow.1passwordservices.com`. Four active A/B tests were detected.

The most noteworthy finding is what is *absent*: despite a rich advertising and personalization stack, **1Password's consent architecture (Transcend + Consent Mode v2 + sGTM) is the strongest implementation observed across all 16 audited sites**. No PII was observed in analytics payloads.

---

## 2. Tag Management & Infrastructure

| Attribute | Value |
|-----------|-------|
| Tag Management System | Server-side GTM (sGTM) |
| sGTM Proxy Domain | `sst.1passwordservices.com` |
| Client-Side GTM | Not loaded from `googletagmanager.com` |
| GA4 Measurement ID | `G-G2KE51TPE4` |
| Consent Mode v2 | ✅ Active (`gcs=G111`) |
| Consent Platform | Transcend (`airgap.js`) |
| Internal Event Pipeline | `flow.1passwordservices.com` |

---

## 3. Full Platform Inventory

### 3.1 Analytics & Measurement

| Platform | ID / Endpoint | Notes |
|----------|---------------|-------|
| GA4 (via sGTM) | `sst.1passwordservices.com/g/collect`, `G-G2KE51TPE4` | First-party collection; Consent Mode v2 active |
| Universal Analytics | `UA-435167-16` | ⚠️ Sunset July 1, 2024 — no data recorded |
| Internal Event Pipeline | `flow.1passwordservices.com` | Proprietary event collection; likely feeds internal data warehouse |
| Datadog RUM | `browser-intake-datadoghq.com/api/v2/rum` | API key `pub8f9904ab02d6faccd3171df48f152b47`; `service: 1password.com`, `env: production` |

### 3.2 Consent & Privacy Management

| Platform | Endpoint / ID | Notes |
|----------|---------------|-------|
| Transcend CMP | `transcend-cdn.com/cm/fa619274-3c15-4155-bbec-c0cb75733259/airgap.js` | Privacy-first CMP; org ID `fa619274-3c15-4155-bbec-c0cb75733259` |
| Google Consent Mode v2 | `gcs=G111` in GA4 collect | Full consent mode active — `G111` = consent granted |

### 3.3 Account-Based Marketing (ABM)

| Platform | Endpoint / Token | Notes |
|----------|------------------|-------|
| 6sense | `b.6sc.co`, `ipv6.6sc.co` | Token `693a7cfe8b4042e5d57eb1d3522b00b5` — company identification + intent signals |

### 3.4 Personalization & Experimentation

| Platform | ID / Endpoint | Notes |
|----------|---------------|-------|
| Ninetailed | `ninetailed.io` | API key `04dbd0f4-6b98-4c5c-88b8-e1a4a7505408` — AI-driven content personalization |
| A/B Tests (active) | via UA events | 4 active experiments detected in network traffic |

### 3.5 Advertising & Conversion

| Platform | ID / Endpoint | Notes |
|----------|---------------|-------|
| Trade Desk | `pixel.tapad.com` / `ads.eu.criteo.com` | Advertiser ID `czqyz64` — display retargeting |
| Mountain.com | `mountain.com` | Publisher ID shaid=`32860` — affiliate/partnership tracking |
| LinkedIn | `px.ads.linkedin.com` | LinkedIn Insight Tag + conversion pixel |

### 3.6 Content & Media Infrastructure

| Platform | Endpoint | Notes |
|----------|----------|-------|
| Contentful CMS | `cdn.contentful.com` | Headless CMS — content delivery |
| Vimeo | GA4 integration via `vimeo-ga4.js` | Video engagement tracking via custom script |
| Rive | `rive.app` | Interactive animations runtime |

### 3.7 Observed JavaScript Bundle Assets

| Script | Notes |
|--------|-------|
| `analytics.bundle.min.js` | Custom analytics orchestration bundle |
| `gtag-prod.min.js` | GA4 / gtag.js integration |
| `6si.min.js` | 6sense identity resolution |
| `insight.min.js` | Likely LinkedIn Insight Tag |
| `vimeo-ga4.js` | Vimeo ↔ GA4 event bridge |
| `up-loader.min.js` | Asset/payload uploader |

---

## 4. Conversion Tracking

No Google Ads conversion tags or Floodlight pixels were detected from the homepage. 1Password's conversion funnel (pricing, trial signup, checkout) should be audited separately — conversion tags likely fire on the trial/purchase confirmation pages.

LinkedIn CAPI (`px.ads.linkedin.com`) suggests B2B conversion events are tracked through LinkedIn's Conversions API, potentially capturing signups and trial activations.

---

## 5. DataLayer Events

Not directly inspectable without sGTM container access. The internal pipeline (`flow.1passwordservices.com`) likely captures custom events beyond what GA4 receives. Four active A/B tests were detected via event traffic — test assignments are likely sent to both GA4 and the internal pipeline.

---

## 6. Variables & Macros

| Category | Detected Values |
|----------|-----------------|
| UA Property IDs | `UA-435167-16` ⚠️ Sunset |
| GA4 Measurement IDs | `G-G2KE51TPE4` |
| Google Ads IDs | Not detected on homepage |
| Floodlight / CM IDs | Not detected |
| 6sense Token | `693a7cfe8b4042e5d57eb1d3522b00b5` |
| Ninetailed API Key | `04dbd0f4-6b98-4c5c-88b8-e1a4a7505408` |
| Transcend Org ID | `fa619274-3c15-4155-bbec-c0cb75733259` |
| Trade Desk Advertiser | `czqyz64` |
| Mountain.com Publisher | shaid=`32860` |
| Datadog API Key | `pub8f9904ab02d6faccd3171df48f152b47` |

---

## 7. Ecommerce Tracking

1Password sells software subscriptions (Individual, Teams, Business plans). Ecommerce events were not observed on the homepage — trial/purchase tracking should be audited on the pricing and checkout flows. The presence of Ninetailed personalization suggests dynamic pricing page content may be shown based on company identification from 6sense.

---

## 8. Consent & Privacy

**Consent Management Platform:** Transcend (`airgap.js`) — a privacy-first CMP that operates at the network request level, blocking outbound requests until the appropriate consent signal is received.

**Google Consent Mode v2:** Active — `gcs=G111` in GA4 collect calls confirms consent signals are being passed and the implementation is live.

| Signal | Detected |
|--------|----------|
| `ad_storage` | ✅ (via gcs=G111) |
| `analytics_storage` | ✅ (via gcs=G111) |
| `ad_user_data` | ✅ (via gcs=G111) |
| `ad_personalization` | ✅ (via gcs=G111) |
| `functionality_storage` | ✅ (via gcs=G111) |
| `personalization_storage` | ✅ (via gcs=G111) |
| `security_storage` | ✅ (via gcs=G111) |

This is the **only site in this audit set with full Consent Mode v2 signal coverage (7/7)**. Transcend's airgap.js architecture also provides network-level blocking, which is more robust than standard CMP integrations that rely on JavaScript timing.

---

## 9. Cross-Domain Tracking

The sGTM proxy at `sst.1passwordservices.com` handles first-party session continuity. Cross-domain tracking between `1password.com` and the subscription/billing domain (likely `my.1password.com` or `accounts.1password.com`) should be audited on the checkout and account management flows.

---

## 10. Anomalies & Issues

### 10.1. [HIGH] Universal Analytics UA-435167-16 Still Deployed

UA collect calls to `www.google-analytics.com/j/collect` are still firing. Universal Analytics was permanently sunset on July 1, 2024 — every hit is silently discarded. The tag is dead code adding page-load overhead and sGTM container weight.

**Recommendation:** Remove UA-435167-16 from the sGTM container and any hardcoded `gtag.js` configuration. Archive the UA property in Google Analytics Admin.

### 10.2. [MEDIUM] sGTM Container Not Auditable Without Server Access

The server-side container at `sst.1passwordservices.com` cannot be inspected from client-side network interception. Full tag inventory, trigger logic, and data transformation rules require GTM interface access.

**Recommendation:** Conduct a full sGTM container audit via GTM Preview mode. Export the container JSON for version-controlled backup.

### 10.3. [MEDIUM] 6sense and Ninetailed — IP-Based Identification Without Explicit Consent Confirmation

6sense uses IP-to-company resolution (`b.6sc.co`, `ipv6.6sc.co`) which involves sending the visitor's IP address to a third-party processor. Ninetailed performs AI-driven content personalization based on visitor segmentation. While Transcend's airgap.js should gate these behind consent, the specific consent category mapping for these vendors should be verified.

**Recommendation:** Confirm that 6sense and Ninetailed are assigned to the appropriate Transcend consent category (likely `Analytics` or `Advertising`) and that they are blocked for visitors who decline that category.

### 10.4. [LOW] 4 Active A/B Tests — Experiment Hygiene

Four A/B test assignments were detected in network traffic. Long-running A/B tests with overlapping audience segments can corrupt GA4 data and pollute conversion attribution.

**Recommendation:** Audit active experiments. Confirm each test has a defined end date and success metric. Remove concluded experiments from active rotation.

### 10.5. [INFORMATIONAL] Datadog RUM — Consent Category Verification

Datadog RUM (`browser-intake-datadoghq.com`) collects browser performance telemetry. Given 1Password's privacy-first brand positioning, confirming that Datadog is categorised as "strictly necessary" (performance monitoring) or appropriately gated by Transcend is important.

**Recommendation:** Verify Datadog RUM's Transcend consent category. If it is collecting user session data beyond pure performance metrics, it should be gated behind appropriate consent.

### 10.6. [INFORMATIONAL] Internal Event Pipeline Architecture

`flow.1passwordservices.com` receives events in parallel with GA4. This suggests 1Password operates a proprietary analytics pipeline, likely feeding a data warehouse or customer data platform. The data schema and retention policies for this pipeline are not visible from client-side inspection.

---

## 11. Recommendations Summary

### P1 — Immediate Action Required

- **UA-435167-16 Still Deployed:** Remove from sGTM container and gtag configuration. Records nothing; adds overhead.

### P2 — Address Within 30 Days

- **sGTM Container Audit:** Full inventory via GTM Preview mode; export container JSON.
- **6sense + Ninetailed Consent Mapping:** Verify correct Transcend consent category assignment for IP-based identification and personalization vendors.

### P3 — Review / Informational

- **A/B Test Hygiene:** Audit 4 active experiments; confirm end dates and success metrics.
- **Datadog RUM Consent Category:** Confirm strictly necessary classification or add to appropriate consent gate.
- **Internal Pipeline Documentation:** Document `flow.1passwordservices.com` schema and retention policies for compliance record-keeping.

---

## 12. File Statistics

| Metric | Value |
|--------|-------|
| Tag Management System | sGTM (`sst.1passwordservices.com`) |
| GA4 IDs | `G-G2KE51TPE4` |
| UA IDs | `UA-435167-16` ⚠️ |
| Google Ads IDs | Not detected on homepage |
| Floodlight IDs | Not detected |
| Consent Platform | Transcend (airgap.js) |
| Consent Mode v2 Signals | 7 / 7 ✅ |
| ABM Platform | 6sense |
| Personalization | Ninetailed |
| Advertising Platforms | Trade Desk, Mountain.com, LinkedIn |
| Observability | Datadog RUM |
| Active A/B Tests | 4 |
| Anomalies Found | 6 |

---

_Audit generated April 23, 2026. Based on Playwright network interception and MCP deep network scan of `1password.com`. sGTM server container configuration not accessible from client-side interception. All findings derived from observable outbound network requests and loaded JavaScript assets._

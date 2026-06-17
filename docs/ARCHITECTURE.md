# SERTOR_kV — Architecture

This document describes the technical architecture of SERTOR_kV. It is intended for reviewers, developers and physicists who want to understand how the tool works internally.

---

## High-level overview

SERTOR_kV is a **local-first** application built on three layers:

1. **UI layer** — HTML5 + JavaScript ES2020 + CSS3, served as a single self-executable document.
2. **Radiobiological engine** — pure JavaScript implementation of the linear-quadratic (LQ) model with Fowler time-correction.
3. **Optional Python proxy** — local HTTP server (~200 lines) that mediates calls to LLM APIs for the dermatoscopic image-analysis module.

There is no build step, no transpilation, no bundling. The application source code and the executable are the same file: a browser interprets the HTML document and its embedded JavaScript directly.

---

## System flow diagram

![Flow diagram](flow_diagram.png)

The diagram represents the seven main stages:

1. **Input** — Clinical data (histology, location, diameter, depth, age, intent) are entered via the left sidebar.
2. **Radiobiological engine** — computes BED, EQD2, TCP and skin late NTCP in real time.
3. **Evidence-weighted recommender** — filters and ranks the 36 indexed schedules.
4. **GEC-ESTRO compliance checker** — verifies constraints and emits colour-coded badges.
5. **Optional AI module** — sends the dermatoscopic image through the local Python proxy to an LLM with few-shot examples from the local library.
6. **Presentation** — recommendation + alternatives + literature traceability rendered in the central panel.
7. **Persistence** — case stored in browser localStorage.

---

## Component details

### Radiobiological engine

The engine implements the linear-quadratic formula with the Fowler time-correction term:

```
BED = n · d · [1 + d/(α/β)]  −  ln(2) · (T − Tk) / (α · Tp)
```

where:
- `n` is the number of fractions
- `d` is the dose per fraction (Gy)
- `T` is the overall treatment time (days)
- `Tk` is the lag period before accelerated repopulation (default 21 d)
- `Tp` is the doubling time of repopulating cells (default 3 d)
- `α` is the linear coefficient (default 0.35 Gy⁻¹)
- `α/β` is the tissue-specific LQ ratio (10 Gy tumour, 3 Gy late skin)

EQD2 is derived directly from BED. TCP follows a logistic dose-response whose parameters were re-derived from the pooled NMSC dose-response of Prior et al. (2021), stratified by histology and lesion size. Skin late NTCP follows a Lyman-Kutcher-Burman parameterisation with TD₅₀ = 130 Gy (BED₃) and m = 0.15.

The legacy TDF/NSD figure is computed only for backward compatibility and is explicitly labelled "obsoleto / obsolete" in the user interface, following Fowler's (2010) position that NSD overestimates the role of overall treatment time at modern fractionations.

### Evidence-weighted recommender

The recommender ranks candidate schedules using:

```
score = w₁·RC + w₂·log(n) + w₃·recency + w₄·αβ_match + w₅·loc_match − w₆·tox_pen
```

Default weights: `w₁=0.40, w₂=0.20, w₃=0.20, w₄=0.10, w₅=0.10, w₆=0.10`.

The `recency` factor is piecewise:
- 1.00 for publications since 2020
- 0.85 for 2015–2019
- 0.70 for 2010–2014
- 0.55 before 2010

Off-protocol candidates (those violating ESTRO/ESMO or GEC-ESTRO constraints) are flagged but never silently filtered out, in keeping with the principle of transparent decision support.

### GEC-ESTRO / ESMO compliance checks

Four constraints visualised as colour-coded badges:

1. EQD2 tumour ≥ 50 Gy (curative intent)
2. BED₃ late skin < 130 Gy
3. Fraction size ≤ 4 Gy/fx for periocular lesions, with mandatory mention of internal lead eye-shielding
4. Cartilage-overlying sites flagged with separate caveat (McPartlin 2014)

### Optional AI image-analysis module

When the user enables this module:

1. The dermatoscopic image is loaded into the browser as a base64-encoded blob.
2. Up to 10 most similar confirmed cases from the local library are selected by cosine similarity over a clinical-feature vector.
3. The image and few-shot examples are POSTed to the local Python proxy.
4. The proxy forwards the request to the chosen LLM provider (Anthropic Claude or OpenAI GPT-4o) with the API key held only on the local machine.
5. The structured JSON response is returned to the browser and parsed.
6. The output is presented strictly as a hypothesis to be confirmed by the responsible clinician.

The API key is never transmitted to the browser; only the local Python process holds it.

---

## Persistence and privacy

All clinical data are persisted in the browser's `localStorage`:

- `kv_es_lib_v1` — Spanish edition case library
- `kv_en_lib_v1` — English edition case library
- `kv_es_outcomes_v1` — outcome registry (Spanish)
- `kv_en_outcomes_v1` — outcome registry (English)

These keys are scoped to the browser profile; clearing the browser data erases the local library.

No telemetry is collected. No analytics scripts are loaded. The application makes one external network call (Chart.js CDN) at load time, and one optional call per AI analysis (to the LLM provider, routed through the local proxy).

---

## File listing

```
src/es/kv_rt_planner_v5.html       ~348 KB   Spanish edition (5,939 JS lines)
src/en/kv_rt_planner_v5_EN.html    ~345 KB   English edition (5,821 JS lines)
src/server.py                        ~11 KB   Python local proxy (201 lines)
scripts/INICIAR_SERTOR_kV.bat        ~1 KB    Windows launcher
```

Total ~712 KB on disk, ~12,000 lines of code, 513 JavaScript functions, only Chart.js as runtime dependency.

---

## Validation

The radiobiological engine has been validated against five reference cohorts. All reported BED₁₀ values are reproduced within ±0%:

| Reference | Schedule | Reported BED₁₀ | SERTOR_kV BED₁₀ |
|---|---|---|---|
| Cognetta 2012 | 54 Gy / 3 Gy × 18 fx | 70.2 Gy | 70.2 Gy |
| Abbatucci 1989 | 24 Gy / 8 Gy × 3 fx | 43.2 Gy | 43.2 Gy |
| Locke 2001 | 44 Gy / 4 Gy × 11 fx | 61.6 Gy | 61.6 Gy |
| Chan 2007 | 18 Gy / 18 Gy × 1 fx | 50.4 Gy | 50.4 Gy |
| Mendenhall 2007 | 60 Gy / 3 Gy × 20 fx | 78.0 Gy | 78.0 Gy |

The recommender independently selects each cohort's schedule as one of its top-three suggestions for the corresponding clinical scenario.

---

## Design principles

- **Local-first**: no patient data leaves the device.
- **Transparency**: every recommendation is traceable to a citable publication.
- **No vendor lock-in**: pure HTML5/JS, no proprietary frameworks.
- **Reproducibility**: source code and executable are the same file.
- **Auditability**: 100% of the logic is visible to the user with View Source.
- **Compliance by design**: GDPR, LOPDGDD, no telemetry, no analytics.

---

## Extension points

The architecture is designed to be extended in three directions:

1. **New clinical sites** — add entries to the location dropdown and to the literature database.
2. **New schedules** — append entries to the `LITERATURE` array (45 entries currently).
3. **New languages** — fork the Spanish edition and reformulate the clinical strings.

A companion brachytherapy edition (SERTOR_BT, Ir-192 HDR/PDR/LDR) is in advanced development and shares the same engine and recommender pattern.

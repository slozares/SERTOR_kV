# SERTOR_kV

**Skin Evaluation tool for RadioTherapy Optimisation and Research — kilovoltage edition**

An open-source clinical decision support tool for kilovoltage (kV) radiotherapy of non-melanoma skin cancer.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.XXXXXXX.svg)](https://doi.org/10.5281/zenodo.XXXXXXX)
[![Status](https://img.shields.io/badge/status-stable-green.svg)]()
[![JACMP](https://img.shields.io/badge/manuscript-submitted-orange.svg)](https://aapm.onlinelibrary.wiley.com/journal/15269914)

---

## 📖 Overview

SERTOR_kV is a self-executable HTML5/JavaScript clinical decision support tool that integrates four capabilities into a single, point-of-care interface for kilovoltage radiotherapy planning in non-melanoma skin cancer (NMSC):

1. **Real-time radiobiological engine** — BED, EQD2, TCP and skin late NTCP via the linear-quadratic model with Fowler time-correction.
2. **Evidence-weighted recommender** — ranks 36 indexed clinical fractionation schedules (48 references, 1985–2024) by local control rate, cohort size, recency, α/β consistency, anatomical site and toxicity.
3. **Automated GEC-ESTRO/ESMO compliance checks** — colour-coded badges flag constraint violations and periocular/cartilage caveats.
4. **Optional dermatoscopic AI analysis** — multimodal LLM (Anthropic Claude / OpenAI GPT-4o) with few-shot learning over the local case library.

The application runs in any modern browser without installation, transpilation or build steps. All patient data are persisted exclusively in the browser's `localStorage`; no information leaves the user's device in routine use.

---

## 🚀 Quick start

### Run locally (no installation)

1. Download or clone this repository.
2. Open `src/es/kv_rt_planner_v5.html` (Spanish edition) or `src/en/kv_rt_planner_v5_EN.html` (English edition) in any modern browser. Double-click works on Windows, macOS and Linux.
3. The application opens immediately. No internet connection is required for core functionality.

### Optional AI image-analysis module

The AI module requires a local Python proxy and an API key (Anthropic Claude or OpenAI GPT-4o).

1. Install **Python 3.7+** (any platform).
2. On Windows: double-click `scripts/INICIAR_SERTOR_kV.bat`. The launcher starts the server on port 8001 and opens the browser automatically.
3. On macOS/Linux: open a terminal in the project root and run:
   ```bash
   python src/server.py
   ```
4. Open the application in the browser and enter your API key in the Admin tab (the key stays on the local machine).

---

## ✅ Validation

The radiobiological engine has been validated against five reference cohorts:

| Reference | Schedule | Reported BED₁₀ | SERTOR_kV BED₁₀ | Δ |
|---|---|---|---|---|
| Cognetta 2012 | 54 Gy / 3 Gy × 18 fx | 70.2 Gy | 70.2 Gy | 0.0 % |
| Abbatucci 1989 | 24 Gy / 8 Gy × 3 fx | 43.2 Gy | 43.2 Gy | 0.0 % |
| Locke 2001 | 44 Gy / 4 Gy × 11 fx | 61.6 Gy | 61.6 Gy | 0.0 % |
| Chan 2007 | 18 Gy / 18 Gy × 1 fx | 50.4 Gy | 50.4 Gy | 0.0 % |
| Mendenhall 2007 | 60 Gy / 3 Gy × 20 fx | 78.0 Gy | 78.0 Gy | 0.0 % |

Test data containing 20 fictitious patients is provided in `examples/` for reproducing the user-facing workflow.

---

## 📚 Technical specifications

| Specification | Value |
|---|---|
| Front-end | HTML5 + JavaScript ES2020 + CSS3 (no build step) |
| Server (optional) | Python 3 standard library, ~200 lines |
| Visualisation | Chart.js (loaded inline via CDN) |
| Total source size | ~1.21 MB |
| Lines of code | ~12,000 (JavaScript + Python) |
| Runtime dependencies | Chart.js only |
| Languages | Spanish + English (parallel implementations) |
| Persistence | Browser localStorage (client-side) |
| Mean cold-start time | 0.9 s |
| Mean full-calculation time | 1.4 s |

For the architecture diagram and a deeper technical description, see [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

---

## 📂 Repository layout

```
SERTOR_kV/
├── README.md              ← you are here
├── LICENSE                ← MIT License
├── CITATION.cff           ← Academic citation metadata
├── CHANGELOG.md           ← Version history
├── .zenodo.json           ← Zenodo deposit metadata
├── src/
│   ├── es/                ← Spanish edition (kv_rt_planner_v5.html)
│   ├── en/                ← English edition (kv_rt_planner_v5_EN.html)
│   └── server.py          ← Local proxy server (optional AI module)
├── docs/
│   ├── ARCHITECTURE.md    ← Technical architecture
│   ├── INSTALL.md         ← Installation guide
│   ├── USER_GUIDE.md      ← Clinical workflow guide
│   └── flow_diagram.png   ← System flow diagram
├── examples/
│   ├── 20_test_patients.csv  ← Test data for verification
│   └── README.md          ← How to use the test data
├── scripts/
│   └── INICIAR_SERTOR_kV.bat  ← Windows launcher
└── publication/
    └── ...                 ← Manuscript and figures (post-acceptance)
```

---

## 📝 Citation

If you use SERTOR_kV in research, please cite both the software and the accompanying manuscript:

### Software (Zenodo)

```bibtex
@software{lozares2026sertorkv_software,
  author       = {Lozares-Cordero, Sergio},
  title        = {SERTOR\_kV: an open-source clinical decision support tool
                   for kilovoltage radiotherapy of non-melanoma skin cancer},
  year         = {2026},
  publisher    = {Zenodo},
  version      = {v1.0.0},
  doi          = {10.5281/zenodo.XXXXXXX},
  url          = {https://doi.org/10.5281/zenodo.XXXXXXX}
}
```

### Manuscript (JACMP)

```bibtex
@article{lozares2026sertorkv_jacmp,
  author       = {Lozares-Cordero, Sergio},
  title        = {SERTOR\_kV: an open-source clinical decision support tool
                   for kilovoltage radiotherapy of non-melanoma skin cancer},
  journal      = {Journal of Applied Clinical Medical Physics},
  year         = {2026},
  note         = {Submitted}
}
```

A machine-readable citation is also available in [`CITATION.cff`](CITATION.cff).

---

## 🛡️ Disclaimer

SERTOR_kV is a clinical decision support tool. **It does not replace clinical judgement, the treatment planning system of the institution, or independent dosimetric quality assurance.** Final responsibility for treatment decisions rests entirely with the treating clinician. The optional AI module is presented strictly as a hypothesis-generation aid and never as a diagnostic instrument.

---

## 🔒 Privacy

- Patient data are stored exclusively in the browser's `localStorage` on the user's device.
- No data are transmitted to external servers during routine use.
- When the optional AI module is enabled, dermatoscopic images are forwarded to the chosen LLM provider only after the user explicitly authorises the call; the API key remains on the local machine.
- The architecture is compliant by design with the EU General Data Protection Regulation (Regulation 2016/679) and Spain's Organic Law 3/2018 on Personal Data Protection.

---

## 👤 Author

**Sergio Lozares-Cordero, PhD**
Department of Medical Physics, Hospital Universitario Miguel Servet, Zaragoza, Spain
Department of Radiology and Public Health, University of Zaragoza, Spain

📧 sergio.lozares@salud.aragon.es
🆔 ORCID: [0000-0002-1530-5662](https://orcid.org/0000-0002-1530-5662)

---

## 📄 License

This project is licensed under the MIT License — see [`LICENSE`](LICENSE) for details.

The software is registered in the Spanish General Registry of Intellectual Property (RGPI).

---

## 🤝 Contributing

This repository accompanies a peer-reviewed publication and is maintained in stable form. Issues and pull requests are welcome for:

- Bug reports with reproducible test cases
- Suggestions for additional indexed publications
- Translations into additional languages
- Validation against independent cohorts

Please open an issue before submitting major changes.

---

## 📋 Acknowledgements

The author thanks the Department of Radiation Oncology of the Hospital Universitario Miguel Servet for clinical input during prototyping, and the Spanish Society of Medical Physics (SEFM) and the Brachytherapy Group of the Spanish Society of Radiation Oncology (GEB-SEOR) for methodological discussions.

---

## 🇪🇸 Resumen en español

SERTOR_kV es una herramienta de soporte a la decisión clínica de código abierto para radioterapia kilovoltaje en cáncer cutáneo no melanoma. Integra cálculo radiobiológico en tiempo real, recomendador ponderado sobre 45 referencias indexadas, comprobación automática de cumplimiento GEC-ESTRO/ESMO y análisis dermatoscópico opcional con IA multimodal.

Se ejecuta en cualquier navegador moderno sin instalación. Los datos del paciente nunca salen del dispositivo del usuario. El código fuente y el ejecutable coinciden (HTML5 + JavaScript ES2020 autoejecutable).

Para empezar: abre `src/es/kv_rt_planner_v5.html` con doble clic en tu navegador.

Contacto: sergio.lozares@salud.aragon.es

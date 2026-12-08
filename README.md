# Subvention Academy — Kennisbot (Concept Pilot 2026)

Interne **AI-video Context Learning leeromgeving** voor Nederlandse subsidie- en fiscale regelingen (Route B-architectuur: Microsoft 365 / SharePoint / Entra ID / Microsoft Teams + Azure West Europe), met **140 modules (840 scènes · 840 casusvragen · 280 praktijkcases)** verdeeld over **9 Nederlandse regelingen** en gepresenteerd door virtuele trainer **Eva** (60fps 13-frame lip-sync + Nederlandse Web Speech stemselectie + `.webm`-export).

---

## Direct openen in browser of GitHub Pages

- **Interactieve Leeromgeving (140 modules):** [`index.html`](./index.html) *(lokaal te openen in Microsoft Edge / Google Chrome, of direct te hosten via GitHub Pages)*
- **MT Management Pitchdeck (10 slides + ROI-calculator):** [`pitch.html`](./pitch.html)
- **Documentatie & Concept Pilot-startpakket:**
  - Uitvoeringsplan & Technisch Ontwerp (Route B): [`docs/plan_ai_video_leeromgeving_subvention.md`](./docs/plan_ai_video_leeromgeving_subvention.md)
  - 2-Weeks Concept Pilot-Draaiboek & Communicatietemplates: [`docs/concept_pilot_draaiboek_subvention.md`](./docs/concept_pilot_draaiboek_subvention.md)
  - 4-Ogen Vakreviewchecklist (3 Domeinen): [`docs/vakreview_checklist_9_regelingen_2026.md`](./docs/vakreview_checklist_9_regelingen_2026.md)

---

## Curriculumoverzicht (9 Regelingen · 140 Modules · 2026)

| Regeling | Domein | Module-ID's | Aantal | Kernfocus & Context Learning |
| :--- | :--- | :---: | :---: | :--- |
| **EIA 2026** | Fiscaal | `M1 – M30` | 30 | 40% aftrek, €460 mln budget, samentelbepaling VOF/BV, `[W]` vs. generieke codes, `210000` (€85/m² + EP-U MWA), Cat. B (kassen/datacenters), `251118`/`260101`, RVO-portaal & audit |
| **MIA\Vamil 2026** | Fiscaal | `M31 – M48` | 18 | 27/36/45% MIA (€135 mln) + 75% Vamil (€20 mln), 27 geschrapte technieken, BREEAM/GPR/MDV, emissieloos bouwen & logistiek |
| **WBSO 2026** | Fiscaal | `M49 – M66` | 18 | 36% (starters 50%) tot €391.020 (2027: €401.187), 20 dec grens, 10-werkdagen S&O-administratie, 31 mrt realisatie, 9% Innovatiebox |
| **VEKI 2026** | Innovatie & Industrie | `M67 – M80` | 14 | €123,2 mln, bewezen techniek met TVT > 5 jaar zonder subsidie, meerkosten, EML-uitsluiting & 5 verplichte RVO-modellen |
| **DEI+ 2026** | Innovatie & Industrie | `M81 – M94` | 14 | Pilots (TRL 6–7) & demo's (TRL 7–8), 25–80% steun, CE-budgetstatus & keten-CO₂ buiten NL, AGVV & TRL-ladder |
| **MIT Haalbaarheid** | Innovatie & Industrie | `M95 – M104` | 10 | Individueel MKB (TRL 3–4), 40% tot €20.000, ≥60% haalbaarheidsstudie, Topsector/KIA & april dag-1 race |
| **MIT R&D** | Innovatie & Industrie | `M105 – M116` | 12 | Consortium ≥2 onafhankelijke MKB'ers (TRL 4–7), 35% tender (€50k–€350k) + AI-tender, 70%-grens & WBSO-stapeling |
| **ISDE Zakelijk** | Vastgoed & Energie | `M117 – M128` | 12 | Warmtepompen, zonneboilers/PVT, kleine windturbines (≤15m, €5 mln windbudget); **altijd VOORAF aanvragen**; afbakening met EIA |
| **DUMAVA 2026** | Vastgoed & Energie | `M129 – M140` | 12 | Maatschappelijk vastgoed (€405 mln), 20% los (≥€2.500), 30–40% integraal, 100% niet-Rijkssubsidie stapelen & 70% voorschot jan '27 |

Elke module is 2× verdiept en bevat:
- **6 synchrone videoscènes** (~433 woorden gemiddeld) met lip-sync en `56` SSML-uitspraakregels;
- **Context & Achtergrond:** beleidsdoel, **6 klantsignalen**, **2 doorgerekende NL-praktijkcases**, **top 3 valkuilen met herstelroute**, **4-stappen adviesproces** en **3 samenlooplinks**;
- **6 praktijk-casusvragen** (`840` totaal, slaaggrens `≥ 67%`), **8 spiekbriefkaarten** (`1-Pager`) en een **AI-Vraagbaak** (`47` RAG-bronnen + live doorzoeking over alle `140` modules);
- **Concept Pilot Evaluatie:** Kirkpatrick Level 1 micro-waardering (1–5 ★) & Level 2 quizscores met directe export naar puntkomma-gescheiden (`;`) NL-Excel `.csv` en `.json`.

---

## GitHub Pages Publicatie & Lokaal Gebruik

1. **GitHub Pages activeren:** Ga naar **Settings → Pages → Build and deployment**, kies **Deploy from a branch** → branch `main` en map `/ (root)`. Binnen 1–2 minuten zijn zowel de Academy (`index.html`) als het MT-pitchdeck (`pitch.html`) direct via HTTPS bereikbaar.
2. **Aanbevolen browser:** Gebruik **Microsoft Edge** of **Google Chrome** (desktop) voor de beste Nederlandse Neural-stemmen (*Microsoft Fenna / Colette Natural*) en directe `.webm`-video-opname via `MediaRecorder`.

## Curriculum-validatie uitvoeren

De gestructureerde Python-bronmodules voor alle 140 modules staan in `curriculum/`. Valideer ze op elk moment met:

```bash
python3 -W error -c "
import sys; sys.path.insert(0, 'curriculum')
import schema_check
mods = []
for name in ['01_eia_a','02_eia_b','03_mia_vamil','04_wbso','05_veki','06_dei_plus','07_mit','08_isde','09_dumava']:
    mods.extend(__import__(name).MODULES)
schema_check.validate_pack(mods, range(1, 141))
"
```

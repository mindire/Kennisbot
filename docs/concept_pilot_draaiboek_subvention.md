# Concept Pilot-Draaiboek (2 Weken): Subvention Academy

> [!NOTE]
> **Direct startklaar zonder IT-uitrol:** Deze Concept Pilot draait direct op het zelfstandige prototype [subvention_academy_prototype.html](../index.html) naast ons goedgekeurde Route B-plan [plan_ai_video_leeromgeving_subvention.md](./plan_ai_video_leeromgeving_subvention.md). Zo toetsen we binnen **2 weken** inhoud, **Context Learning**-waarde en acceptatie bij **10–15 collega's** vóórdat we Azure/Teams-bouwkosten maken.

---

## 1. Pilotdoel, Scope & Rollen

- **Doel:** Valideren of verdiepte AI-video micro-lessen (6 scènes, ~6–7 min) met **Context Learning** en virtuele trainer **Eva** aantoonbaar sneller en beter toepasbaar zijn dan losse RVO-handleidingen en wetteksten (over **9 regelingen / 140 modules**, met 14 pilot-startmodules als snelle instap).
- **Omvang:** **10–15 pilotdeelnemers** verdeeld over alle 6 Subvention-teams, gedurende **10 werkdagen (2 weken)** (~20–25 minuten tijdsinvestering per week per deelnemer).
- **Evaluatiekader:** Nederlandse L&D best practice o.b.v. **Kirkpatrick Level 1** (directe micro-waardering 1–5 ★ + toepasbaarheid) en **Level 2** (6 casusvragen per module) met centrale export naar NL-Excel (puntkomma-gescheiden `.csv`).

| Rol in de Pilot | Wie | Verantwoordelijkheid | Tijdsinvestering |
| :--- | :--- | :--- | :--- |
| **Pilot-eigenaar / Kennisbeheerder** | Projectleider Academy | Coördinatie, uitzetten Teams-berichten, verzamelen & samenvoegen `.csv`-rapportages, leiden Dag 10 retrospectief & MT Go/No-Go voorstel. | ~4 uur totaal |
| **3 Domein-reviewers (4-ogen check)** | 1× Fiscaal, 1× Innovatie/Industrie, 1× Vastgoed/Energie | Afvinken [vakreview_checklist_9_regelingen_2026.md](./vakreview_checklist_9_regelingen_2026.md) vóór Dag 1 kick-off. | ~25 min per reviewer |
| **IT / M365-contactpersoon** | Intern IT-beheer | Plaatsen HTML-prototype in gedeelde SharePoint-map `Pilot Subvention Academy` + optionele link in Teams-kanaal `#Kennis-Subsidies`. | ~20 min eenmalig |
| **Pilotdeelnemers (10–15 pers.)** | Adviseurs & Backoffice over 6 teams | Minimaal **3 team-relevante modules** afronden (video/context + 6 casusvragen + 1–5 ★ micro-feedback) en op Dag 9 `.csv` aanleveren. | ~35–45 min over 2 weken |

---

## 2. Deelnemers- & Modulematrix per Sectorteam

Selecteer idealiter een **mix van junior/medior (ca. 60%) en senior adviseurs (ca. 40%)** zodat zowel onboarding-waarde als vakinhoudelijke diepgang wordt getoetst.

| Sectorteam | Aantal deelnemers | Verplichte 3 startmodules (Prototype ID 1–140) | Optionele cross-over module | Focus voor praktijktoetsing |
| :--- | :---: | :--- | :--- | :--- |
| **Vastgoed** | 2–3 | **M1** (EIA Basis), **M6** (EIA `210000`), **M129** (DUMAVA 2026) | **M31** (MIA\Vamil) of **M117** (ISDE) | EP-U MWA vóór verplichting, BREEAM/MIA vs. `210000`, DUMAVA niet-Rijkssubsidie 100% |
| **Wonen** | 2 | **M1** (EIA Basis), **M6** (EIA Cat. A & G), **M117** (ISDE Zakelijk) | **M129** (DUMAVA Maatsch. Vastgoed) | Zakelijke ISDE vóór koopovereenkomst vs. particulier achteraf; labelsprong `210000` |
| **Industrie** | 2–3 | **M1** (EIA Basis), **M12** (EIA Processen), **M67** (VEKI 2026) | **M23** (Opslag `260101`) of **M81** (DEI+) | TVT > 5 jaar VEKI vs. EIA; procescodes vs. gebouwcodes; EML-uitsluiting |
| **Agrarisch** | 2 | **M15** (Kassen onder Cat. B), **M31** (MIA\Vamil), **M117** (ISDE Wind/Warmtepomp) | **M67** (VEKI) of **M5** (Samentelbepaling VOF) | Kassen onder Cat. B; VOF + eigen bedrijf samentelbepaling 2026; erfwindmolen ≤15m |
| **IT** | 2 | **M49** (WBSO 2026), **M95** (MIT Haalbaarheid), **M105** (MIT R&D AI-tender) | **M16** (Datacenters Cat. B) | 10-werkdagen S&O-administratie; dag-1 race MIT; 70%-grens & onafhankelijke partners |
| **Secretariaat / Backoffice** | 2 | **M1** (3-mnd termijn), **M26** (RVO-portaal & eH3), **M49** (WBSO 20 dec & 31 mrt) | **M118** (ISDE vóór opdracht) | Besteljaar kiezen bij dec/jan-melding; ketenmachtiging; harde crm-alerts week 6/10 |
| **Totaal** | **12–14** *(bandbreedte 10–15)* | Alle 9 regelingen afgedekt (uit 140 modules) | Cross-over check samenloop | Volledige dekking van alle 6 teams |

---

## 3. Tijdlijn & Dag-voor-dag Draaiboek

```mermaid
flowchart LR
    V["Dag -5 t/m -1: 4-Ogen Vakreview (3 Domeinen) en SharePoint-setup"] --> D1["Dag 1: Kick-off Mail en Teams-post"]
    D1 --> W1["Dag 2 t/m 4: Eerste 1-2 Modules en Contextkaarten"]
    W1 --> D5["Dag 5: Mid-pilot Teams Nudge"]
    D5 --> W2["Dag 6 t/m 8: Module 3 plus Samenloop en RAG-check"]
    W2 --> D9["Dag 9: CSV-rapport Inleveren in SharePoint"]
    D9 --> D10["Dag 10: 30-min Focusgroep en MT Go-of-No-Go"]
```

| Moment | Actie | Eigenaar | Gereed-criterium |
| :--- | :--- | :--- | :--- |
| **Dag -5 t/m -2** | 3 senior domeinreviewers lopen [vakreview_checklist_9_regelingen_2026.md](./vakreview_checklist_9_regelingen_2026.md) door. | 3 Senior Adviseurs | Alle 3 afgetekende checklists retour bij Pilot-eigenaar. |
| **Dag -1** | IT/Pilot-eigenaar plaatst `subvention_academy_prototype.html` + submap `Pilot Evaluatie` in SharePoint; nodigt 10–15 deelnemers uit. | Pilot-eigenaar & IT | Link en bestand getest in Microsoft Edge / Chrome. |
| **Dag 1 (ma)** | Kick-off via e-mail (Template A) en Teams-kanaal `#Kennis-Subsidies` (Template B). | Pilot-eigenaar | Alle deelnemers hebben toegang en kennen hun 3 startmodules. |
| **Dag 2–4 (di–do)** | Deelnemers ronden minimaal de eerste 1–2 toegewezen modules af (incl. quiz + ★-beoordeling). | Pilotdeelnemers | Eerste meldingen / vragen in Teams opgehaald. |
| **Dag 5 (vr)** | Mid-pilot reminder in Teams (Template C deel 1) + ophalen snelle bug/jargon-signalen. | Pilot-eigenaar | Eventuele technische vragen of browserissues opgelost. |
| **Dag 6–8 (ma–wo)** | Deelnemers ronden Module 3 af en testen `Samenloop & Keuzehulp` + `AI-Vraagbaak (140 Modules)`. | Pilotdeelnemers | Minimaal 3 modules per deelnemer voltooid. |
| **Dag 9 (do)** | Herinnering om vóór 16:00 de eigen CSV te downloaden (`Exporteer Pilot-rapport (.csv)`) en te uploaden in SharePoint. | Pilot-eigenaar & Deelnemers | ≥ 85% van de CSV-bestanden binnen in `Pilot Evaluatie`. |
| **Dag 10 (vr)** | CSV's samenvoegen in Excel, **30-minuten retrospectief** (Template D) en MT-presentatie o.b.v. Scorecard & [management_pitch_subvention_academy.html](../pitch.html). | Pilot-eigenaar + Stuurgroep | Formeel **Go / Conditional Go / No-Go** besluit vastgelegd. |

---

## 4. Praktische Werkinstructie (Prototype + NL-Excel Samenvoeging)

### A. Voor Deelnemers (in het prototype)
1. **Browserkeuze:** Open `subvention_academy_prototype.html` bij voorkeur in **Microsoft Edge** of **Google Chrome** op Windows/macOS (hierdoor werken de Nederlandse Neural-stemmen zoals *Microsoft Fenna / Colette Natural* en de `.webm`-video-export het best; bewaar voortgang steeds in **dezelfde browser** omdat gegevens lokaal in `localStorage` worden opgeslagen).
2. **Profiel instellen (10 sec):** Ga bovenaan naar tab **Concept Pilot Kit & Evaluatie**, vul **Naam deelnemer** in en kies je **Team** (*Vastgoed / Wonen / Industrie / Agrarisch / IT / Secretariaat*).
3. **3 Modules doorlopen (`Leeromgeving`):**
   - Selecteer je eerste toegewezen module (via de 9 regelingenfilters, teamfilters, niveaufilters of zoekbalk).
   - Start **Eva** (`▶ Afspelen`), bekijk de verdiepte **Context & Achtergrond**-kaart (beleidsdoel, 6 klantsignalen, 2 rekenvoorbeelden, top 3 valkuilen + herstel en 4-stappen adviesproces), beantwoord de **6 casusvragen** (`Kennistoets`) en check de **8 spiekbriefkaarten** (`1-Pager Spiekbrief`).
   - Geef direct onder de speler je **1–5 ★ micro-waardering** + optionele korte opmerking (*Kirkpatrick Level 1*).
4. **Samenloop testen:** Open bij een echte/lopende klantvraag even **Samenloop & Keuzehulp** en test de **AI-Vraagbaak (140 Modules)**.
5. **CSV aanleveren (Dag 9):** Klik in tab **Concept Pilot Kit & Evaluatie** op **`⬇ Exporteer Pilot-rapport (.csv)`** en upload het gedownloade `.csv`-bestand naar de gedeelde SharePoint-map `Pilot Evaluatie` (hernoem zo nodig naar `pilot_<team>_<naam>.csv`).

### B. Voor de Pilot-eigenaar: CSV-bestanden samenvoegen in NL-Excel
De export uit het prototype gebruikt **puntkomma (`;`) als scheidingsteken** zodat Nederlandse Excel-versies kolommen automatisch splitsen zonder handmatig omzetten:
1. Zet alle ontvangen `.csv`-bestanden in één lokale of gesynchroniseerde map (bijv. `SharePoint\Pilot Evaluatie`).
2. Open Excel → ga naar **Gegevens** → **Gegevens ophalen** → **Uit bestand** → **Uit map**.
3. Selecteer de map → kies **Combineren** → **Combineren en laden** (controleer in Power Query dat *Scheidingsteken* op **`Puntkomma (;)`** en *Bestandsoorsprong* op **`65001: Unicode (UTF-8)`** staat).
4. Maak in één tabblad 4 eenvoudige draaitabel-/formulecellen voor het MT:
   - **Adoptie:** Aantal unieke deelnemers met `Voltooide modules >= 3` gedeeld door totaal aantal genodigden.
   - **Gemiddelde quizscore (L2):** `=GEMIDDELDE(...)` over alle ingevulde module-quizscores (`%`).
   - **Gemiddelde waardering (L1):** `=GEMIDDELDE(...)` over alle 1–5 ★ beoordelingen.
   - **Gemiddelde tijdswinst:** `=SOM(...)` van de bespaarde leestijd in minuten en kwalitatieve toetsing in het Dag-10 gesprek.

---

## 5. Copy-Paste Communicatie-templates

### Template A — Uitnodigingsmail Pilotgroep (Dag 1)
**Onderwerp:** Uitnodiging 2-weeks proefdraaien: Subvention Academy (140 modules · 9 regelingen)

> Beste collega's,
>
> Niemand leest graag 150+ pagina's RVO-brochures of Staatscourant-teksten voordat je een klantgesprek ingaat. Daarom starten we vandaag een korte **Concept Pilot (2 weken)** met **Subvention Academy**: verdiepte micro-lessen (6 scènes) met onze virtuele trainer **Eva**, **Context Learning** (beleidswaarde, 6 klantsignalen, 2 rekenvoorbeelden en top 3 valkuilen) en 6 directe casusvragen.
>
> **Wat vragen we van jou (ca. 20–25 min per week)?**
> 1. Open het prototype in **Microsoft Edge of Google Chrome**: `[LINK OF BIJLAGE: subvention_academy_prototype.html]`
> 2. Vul in de tab *Concept Pilot Kit & Evaluatie* één keer je naam en team in.
> 3. Doorloop vóór **[DATUM DAG 9]** minimaal **3 modules die bij jouw team passen** (zie overzicht in `#Kennis-Subsidies`), maak de 6 casusvragen en klik onderaan op jouw **1–5 ★ waardering**.
> 4. Klik op **[DATUM DAG 9]** op **`Exporteer Pilot-rapport (.csv)`** en sleep je bestand naar `[LINK NAAR SHAREPOINT-MAP Pilot Evaluatie]`.
>
> Op **[DATUM DAG 10]** bespreken we in 30 minuten wat werkt, wat beter moet en of we dit uitrollen in Microsoft Teams voor heel Subvention. Veel plezier en alvast bedankt voor jullie scherpe blik!
>
> Groet,  
> **[Naam Pilot-eigenaar]**

---

### Template B — Microsoft Teams Kick-off Bericht (`#Kennis-Subsidies`, Dag 1)
> 🚀 **Vandaag live: 2-weken Concept Pilot — Subvention Academy (9 Regelingen · 140 Verdiepte Modules)**
>
> We testen de komende twee weken met **[X]** collega's uit alle 6 teams onze nieuwe AI-videoleeromgeving met virtuele trainer **Eva**:
> - **Bereik (140 modules):** EIA 2026 (M1–M30), MIA\Vamil (M31–M48), WBSO (M49–M66), VEKI (M67–M80), DEI+ (M81–M94), MIT Haalbaarheid (M95–M104), MIT R&D (M105–M116), ISDE Zakelijk (M117–M128) en DUMAVA (M129–M140).
> - **Jouw 3 pilot-startmodules:**
>   - **Vastgoed:** M1, M6, M129 *(+ optioneel M31/M117)*
>   - **Wonen:** M1, M6, M117 *(+ optioneel M129)*
>   - **Industrie:** M1, M12, M67 *(+ optioneel M23/M81)*
>   - **Agrarisch:** M15, M31, M117 *(+ optioneel M67/M5)*
>   - **IT:** M49, M95, M105 *(+ optioneel M16)*
>   - **Secretariaat / Backoffice:** M1, M26, M49 *(+ optioneel M118)*
>
> 🔗 **Start in Edge/Chrome:** `[SharePoint-link naar subvention_academy_prototype.html]`  
> 💬 Loop je ergens tegenaan qua uitspraak, casus of inhoud? Reageer direct in dit draadje!

---

### Template C — Mid-Pilot Nudge (Dag 5) & CSV-Herinnering (Dag 9)

**Dag 5 (vrijdagochtend) — Mid-pilot check-in:**
> ⏱ **Halverwege de Subvention Academy Concept Pilot!**  
> Heb je jouw eerste 1–2 modules met Eva al bekeken en de casusvragen ingevuld? Check ook zeker de tab **`Samenloop & Keuzehulp`** en de **`AI-Vraagbaak`** aan de rechterkant. Mis je een valkuil of klinkt een vakterm gek in de spraak? Zet het onder dit bericht — we nemen alles mee voor het definitieve SSML-uitspraakwoordenboek!

**Dag 9 (donderdagochtend) — CSV-export opvragen:**
> 📥 **Laatste stap Concept Pilot (2 min werk, vóór 16:00):**  
> 1. Zorg dat je minimaal 3 modules hebt afgerond + een 1–5 ★ beoordeling hebt opgeslagen.  
> 2. Ga naar tab **`Concept Pilot Kit & Evaluatie`** → klik op **`Exporteer Pilot-rapport (.csv)`**.  
> 3. Upload je `.csv` in **`[SharePoint-map Pilot Evaluatie]`**.  
> Morgen tijdens de 30-minuten retrospectief bespreken we samen de resultaten voor het MT-besluit!

---

### Template D — Retrospectief / Focusgroep-agenda (Dag 10 · 30 minuten)
1. **0:00 – 0:05 · Aftrap & Live Cijfers:** Korte terugblik op verzamelde CSV-cijfers (adoptie, gemiddelde quizscore, sterrenscore).
2. **0:05 – 0:15 · Inhoud & Context Learning (Level 2 & 3):**
   - *Vraag 1:* Welk Context-onderdeel hielp het meest in het voorbereiden van een echt klantgesprek (Klantsignalen, Rekenvoorbeeld, #1 Valkuil of Samenloop)?
   - *Vraag 2:* Hoeveel sneller kreeg je overzicht op een onbekende regeling t.o.v. de officiële RVO-handleiding (>50% sneller of niet)?
3. **0:15 – 0:23 · Beeld, Stem & Ervaring met Eva (Level 1):**
   - *Vraag 3:* Was de 3–4 minuten video met virtuele trainer Eva prettiger en scanbaarder dan tekst/PDF?
   - *Vraag 4:* Welke vaktermen of bedragen sprak Eva nog onnatuurlijk uit (direct aanvullen in het SSML-lexicon)?
4. **0:23 – 0:30 · Gaten, 2027-wensen & MT-advies:**
   - *Vraag 5:* Welke ontbrekende regelingen (bijv. **SDE++**, **EIP/CE-regelingen**, **SLIM** of regionale fondsen) moeten als eerste in de 2027-golf na Go-live?
   - *Vraag 6:* Geven we als pilotgroep een volmondig **Go** voor de Route B-uitrol in Microsoft Teams?

---

## 6. Go/No-Go Beslismodel & Evaluatiescorecard (Stuurgroep)

| Criterium (Bron) | Doelnorm **Go** | Conditional Go (Bijsturen) | No-Go (Herontwerpen) | Behaald *(in te vullen)* |
| :--- | :--- | :--- | :--- | :--- |
| **1. Adoptie pilotgroep** *(CSV)* | **≥ 85%** rondt ≥ 3 modules af binnen 2 weken | 65% – 84% afronding | < 65% afronding | `___ %` |
| **2. Kennisretentie (Kirkpatrick L2)** *(CSV)* | Gemiddelde quizscore **≥ 85%** over afgeronde toetsen | 70% – 84% gemiddeld | < 70% gemiddeld | `___ %` |
| **3. Waardering (Kirkpatrick L1)** *(CSV)* | Gemiddeld **≥ 4,0 / 5,0 ★** over micro-beoordelingen | 3,4 – 3,9 / 5,0 ★ | < 3,4 / 5,0 ★ | `___ / 5 ★` |
| **4. Ervaren tijdswinst** *(Focusgroep + CSV)* | **≥ 50% sneller** regelingoverzicht dan via RVO-PDF | 30% – 49% tijdswinst | < 30% tijdswinst | `___ %` |
| **5. Vaktechnische accuraatheid & AI Act** *(Checklist)* | **0** onopgeloste inhoudsfouten + volledige art. 50 disclosure | Kleine script/SSML-correcties nodig | Structurele inhoudelijke onjuistheden | `___ fouten` |

**Beslisregel:**
- **GO → Start Route B MVP (Sprint 0–2 op Azure West Europe + Teams Tab):** Alle 5 normen halen **Go**.
- **CONDITIONAL GO → Eerst 1 week inhouds-/UX-bijsturing:** 1 of 2 criteria in *Conditional Go* en 0 in *No-Go* (bijv. extra SSML-regels of andere stemselectie).
- **NO-GO:** Eén of meer criteria in *No-Go* — eerst format/scope aanpassen vóórdat ontwikkelbudget op Azure wordt vrijgegeven.

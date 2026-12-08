# Uitvoeringsplan & Technisch Ontwerp (v2.0): Subvention Academy — AI-Video Leeromgeving

> [!IMPORTANT]
> **Vastgestelde keuzes voor dit plan:**
> - **Architectuur:** **Route B** — eigen hybride interne leeromgeving (*Subvention Academy*) met geautomatiseerde AI-script- en videopipeline.
> - **IT-landschap:** Volledige integratie met **Microsoft 365** (**Entra ID SSO**, **SharePoint** als brondocument-hub, **Microsoft Teams** als directe toegang & notificatiekanaal) en hosting in **Microsoft Azure (West Europe)**.
> - **Presentator:** **Standaard / licentievrije Virtuele Trainer** (geen custom medewerker-avatar → €0 trainingskosten, geen portretrecht- of uitdiensttredingsrisico).
> - **Concept Pilotdomein (9 regelingen, 140 modules · 2× verdiept — Context Learning):** **EIA 2026** (M1–30), **MIA\Vamil 2026** (M31–48), **WBSO 2026** (M49–66), **VEKI 2026** (M67–80), **DEI+ 2026** (M81–94), **MIT Haalbaarheid 2026** (M95–104), **MIT R&D 2026** (M105–116), **ISDE Zakelijk 2026** (M117–128) en **DUMAVA 2026** (M129–140) (RVO / Belastingdienst).

---

## 1. Doelstelling & Waarom de EIA 2026 de Ideale Pilot is

De **Brochure EIA – Energielijst 2026** telt ruim 150 pagina's aan fiscale spelregels, technische voorwaarden, specifieke `[W]`-codes, generieke codes en uitzonderingen over zeven categorieën (A t/m G). Bovendien wijzigt de Energielijst **elk jaar eind december** via de Staatscourant (*Uitvoeringsregeling energie-investeringsaftrek 2001*) en raken de regels **alle vijf sectorteams van Subvention** (Vastgoed, Industrie, Wonen, Agrarisch en IT) én het secretariaat/backoffice.

Met de AI-video leeromgeving vertaalt Subvention deze dikke handleiding naar **korte, scanbare micro-learning modules van 3–4 minuten** met:
- een vaste virtuele Subvention-trainer + visuele slides, beslisbomen en rekenvoorbeelden;
- 100% juridisch gecontroleerde spreektekst (**Human-in-the-Loop** vóór rendering);
- een directe 1-pager spiekbrief, 3 praktijk-quizvragen en klikbare bronverwijzing naar de exacte code/pagina in SharePoint;
- **herbruikbaarheid voor EIA 2027:** zodra RVO eind december de nieuwe Energielijst publiceert, hoeft alleen het gewijzigde scriptblok te worden aangepast en met één klik opnieuw te worden gerenderd.

### Meetbare Pilot-KPI's (na 6 weken)
| KPI | Doelwaarde Pilot EIA 2026 |
| :--- | :--- |
| **Adoptie pilotgroep** | ≥ 85% van de 10–15 testgebruikers rondt minimaal 3 EIA-modules af binnen 2 weken. |
| **Tijdswinst t.o.v. handleiding** | Adviseurs ervaren ≥ 50% sneller overzicht op de EIA 2026-kernregels dan via de PDF. |
| **Kennisretentie** | Gemiddelde score ≥ 85% op de 3 praktijk-quizvragen per module. |
| **Review- & rendertijd** | Senior adviseur reviewt een AI-script in < 15 minuten; definitieve video staat binnen 10 minuten live. |
| **Juridische accuraatheid** | 0 inhoudelijke fouten in gepubliceerde modules (verplichte 4-ogen goedkeuring). |

---

## 2. Microsoft 365 & Azure Referentie-architectuur (Route B)

Omdat Subvention al op **Microsoft 365, SharePoint en Teams** werkt, bouwen we **geen losstaand eiland**, maar verankeren we *Subvention Academy* rechtstreeks in de bestaande Microsoft-tenant. Dat vereenvoudigt zowel adoptie (medewerkers blijven in Teams) als AVG-compliance (data blijft binnen Azure West Europe).

```mermaid
flowchart TD
    subgraph M365["Microsoft 365 Werkomgeving (Bestaand)"]
        SP["SharePoint Bibliotheek (Brondocumenten: o.a. Energielijst 2026 PDF)"]
        TEAMS["Microsoft Teams (Gepinde Academy Tab + Adaptive Card Meldingen)"]
        ENTRA["Microsoft Entra ID (SSO + Teamgroepen: Vastgoed, Industrie, Wonen, Agrarisch, IT)"]
    end

    subgraph AZURE["Subvention Academy Platform (Azure West Europe)"]
        WEB["Webapplicatie & Teams Tab (Next.js / React + Videoplayer + Quiz + RAG Q&A)"]
        STUDIO["Redactie- & Reviewportaal (Script-editor, Audio Draft Preview, 4-ogen Akkoord)"]
        API["Backend Orchestrator (Node.js / TypeScript API + Job Queue)"]
        DB[("Azure PostgreSQL + pgvector (Metadata, Scripts, Lexicon, Voortgang, Embeddings)")]
        BLOB[("Azure Blob Storage + Front Door (MP4/HLS, VTT Ondertitels, Slides, 1-Pager PDF)")]
    end

    subgraph AI["AI & Video Pipeline (Zero Data Retention)"]
        LLM["Azure OpenAI Service EU (GPT-4o / GPT-4.1: Script, Slides, Quiz, RAG Q&A)"]
        AUDIO["Azure AI Speech TTS (NL Neural Voices + SSML Uitspraaklexicon)"]
        ADAPTER{"VideoRenderAdapter (Provider-agnostisch)"}
        AZAV["Optie 1: Azure Speech Standard Avatar (Batch API - West Europe)"]
        HEY["Optie 2: HeyGen API (Standard Stock Avatar - Pay-as-you-go)"]
        COMP["Slide & Video Compositor (Remotion / FFmpeg: Huisstijl Slides + Avatar PiP)"]
    end

    SP -- "Graph API / Power Automate (Nieuwe versie PDF)" --> API
    ENTRA --> WEB
    ENTRA --> STUDIO
    TEAMS --> WEB
    API -- "Adaptive Cards (Review / Update / Nieuw)" --> TEAMS
    WEB --> API
    STUDIO --> API
    API --> DB
    API --> BLOB
    API --> LLM
    API --> AUDIO
    AUDIO -- "Gratis Audio Draft Preview" --> STUDIO
    API --> ADAPTER
    ADAPTER --> AZAV
    ADAPTER --> HEY
    AZAV --> COMP
    HEY --> COMP
    COMP --> BLOB
```

### Waarom deze M365-architectuur sterk is
1. **SharePoint is Single Source of Truth:** De kennisbeheerder plaatst `Brochure-EIA-Energielijst-2026.pdf` in de vertrouwde SharePoint-map (`Kennisbank / Subsidieregelingen / EIA`). Via **Microsoft Graph API** (of een simpele Power Automate flow) importeert het platform de PDF automatisch en detecteert direct zodra er een nieuwe versie (bijv. een tussentijdse RVO-herziening of de *Energielijst 2027*) wordt geüpload.
2. **Direct in Microsoft Teams (maximale adoptie):** Via het Microsoft Teams App Manifest wordt *Subvention Academy* als vaste **Teams-tab** beschikbaar gemaakt (met silent SSO via Entra ID). Medewerkers hoeven geen aparte URL of wachtwoord te onthouden.
3. **Teams Adaptive Cards voor workflow & actualiteit:**
   - *Review-verzoek:* Zodra een AI-script klaarstaat, krijgt de vakinhoudelijk eigenaar een Teams-bericht met één knop: *"Controleer EIA-script (ca. 10 min)"*.
   - *Nieuwe module:* Team Vastgoed krijgt automatisch een melding zodra *Module 3 (Code 210000 Bedrijfsgebouwen)* live staat.
   - *Verloop-alert:* Op 1 december stuurt het platform automatisch een kaart: *"EIA 2026-modules verlopen op 31-12-2026 — upload Energielijst 2027 om bij te werken."*
4. **Slimme Slide-compositie (Remotion / FFmpeg) i.p.v. handmatig monteren:** De virtuele trainer wordt gerenderd met transparante of groene achtergrond en automatisch gecombineerd met strakke, in Subvention-huisstijl gegenereerde HTML/React-slides (tabellen, beslisbomen, kerncijfers). Zo ziet elke video er uniform, modern en informatief uit zonder video-editor.

---

## 3. Keuze Virtuele Trainer: "Free / Standard" zonder Verborgen Kosten

Een *free/standard virtual trainer* betekent dat Subvention **geen eigen medewerker hoeft te filmen of te trainen** (€0 studio-, portretrecht- en custom-model hostingkosten). We gebruiken een **standaard inbegrepen virtuele presentator** via een **provider-agnostische `VideoRenderAdapter`**, zodat we in Sprint 0 twee varianten direct naast elkaar kunnen testen op Module 1:

| Criterium | **Primair: Azure AI Speech Standard Avatar** *(Batch API)* | **Alternatief: HeyGen API** *(Standard Stock Avatar)* |
| :--- | :--- | :--- |
| **Licentie / Vast bedrag** | **€0 vast abonnement** (draait in bestaande Azure-omgeving, puur pay-as-you-go). | **€0 vast abonnement** (standalone prepaid API-credits). |
| **Avatar-keuze** | Inbegrepen Microsoft Standard Avatars (zakelijke uitstraling, diverse houdingen/outfits). | Ruime bibliotheek standaard zakelijke stock-avatars. |
| **Nederlandse stem & SSML** | Native **Azure Neural TTS NL** (`nl-NL-MaartenNeural`, `nl-NL-FennaNeural`, `nl-NL-ColetteNeural`) met volledige **SSML + Custom Lexicon** ondersteuning! | Eigen NL-stemmen óf koppeling met externe audio (Azure TTS / ElevenLabs) voor exacte jargon-uitspraak. |
| **Gratis Audio Draft Preview** | **Ja!** Azure Speech Free Tier (`F0`) biedt **500.000 gratis tekens/maand** (~500 minuten spraak!) voor ongelimiteerde audio-reviews vóór videorendering. | Audio preview kan via Azure `F0` (gratis) draaien voordat HeyGen wordt aangeroepen. |
| **AVG & Data Residency** | **100% binnen Azure West Europe** onder de bestaande Microsoft-verwerkersovereenkomst (grootste compliance-voordeel!). | Vereist aparte DPA met HeyGen (US-entiteit); alleen geanonimiseerde, openbare scripts versturen. |
| **Visueel realisme** | Zeer zakelijk en stabiel, iets formeler qua gebaren. | Net iets expressiever en natuurlijker qua gezichtsmimiek. |
| **Kosten voor héle EIA-pilot (6 modules ≈ 21 min)** | Ca. **€10 – €20** eenmalig aan renderkosten (plus €0 audio previews). | Ca. **€15 – €45** eenmalig aan API-credits. |

> [!TIP]
> **Aanbeveling voor Subvention:** Kies **Azure AI Speech Standard Avatar (West Europe)** als standaard voor maximale Microsoft-synergie, 100% EU-hosting en €0 vaste SaaS-kosten, en test in Week 1 ter vergelijking 1 minuut van Module 1 in **HeyGen API**. Dankzij de `VideoRenderAdapter` is overstappen of combineren slechts één configuratie-instelling.

---

## 4. Technisch Ontwerp: Datamodel & Statusmachine

### Datamodel (Azure PostgreSQL + `pgvector`)
```mermaid
erDiagram
    SOURCE_DOCUMENT ||--o{ LEARNING_MODULE : "voedt"
    SOURCE_DOCUMENT ||--o{ DOCUMENT_CHUNK : "bevat_rag_chunks"
    LEARNING_MODULE ||--o{ SCRIPT_VERSION : "heeft_versies"
    SCRIPT_VERSION ||--o{ SCENE : "bestaat_uit"
    SCRIPT_VERSION ||--o{ APPROVAL_LOG : "gecontroleerd_via"
    LEARNING_MODULE ||--o{ QUIZ_QUESTION : "toetst"
    LEARNING_MODULE ||--o{ USER_PROGRESS : "geregistreerd_voor"

    SOURCE_DOCUMENT {
        uuid id PK
        string sharepoint_item_id
        string title
        string scheme_code
        string source_version
        datetime effective_from
        datetime expires_at
        string file_hash
    }

    LEARNING_MODULE {
        uuid id PK
        uuid source_document_id FK
        string title
        string target_teams
        string status
        string owner_entra_oid
        datetime next_review_date
        string published_video_url
        string captions_vtt_url
        string onepager_pdf_url
    }

    SCRIPT_VERSION {
        uuid id PK
        uuid module_id FK
        int version_number
        string status
        string avatar_provider
        string avatar_character_id
        string voice_id
        string draft_audio_url
        datetime locked_at
    }

    SCENE {
        uuid id PK
        uuid script_version_id FK
        int order_index
        string spoken_text
        string ssml_override
        string slide_template
        jsonb slide_data_json
        string source_citation
        int estimated_seconds
    }

    APPROVAL_LOG {
        uuid id PK
        uuid script_version_id FK
        string reviewer_entra_oid
        string decision
        string comment
        datetime decided_at
    }

    QUIZ_QUESTION {
        uuid id PK
        uuid module_id FK
        string question_text
        jsonb options_json
        int correct_index
        string explanation
        string source_citation
    }

    USER_PROGRESS {
        uuid id PK
        uuid module_id FK
        string user_entra_oid
        int watched_percent
        int quiz_score
        datetime completed_at
    }

    DOCUMENT_CHUNK {
        uuid id PK
        uuid source_document_id FK
        int page_number
        string section_code
        string content
        vector embedding
    }
```

### Statusmachine van een Module (Governance in de code afgedwongen)
Een video kan technisch **niet** naar de Avatar-API worden gestuurd zolang de status geen `Approved_Locked` heeft:

```mermaid
stateDiagram-v2
    [*] --> Draft_AI : "Upload Energielijst PDF uit SharePoint"
    Draft_AI --> In_Review : "Kennisbeheerder vraagt vakreview aan (Teams Alert)"
    In_Review --> Draft_AI : "Reviewer vraagt inhoudelijke aanpassing"
    In_Review --> Audio_Preview : "Genereer gratis Audio + Slide Preview"
    Audio_Preview --> In_Review : "Jargon/uitspraak bijstellen in Lexicon"
    Audio_Preview --> Approved_Locked : "Senior Adviseur geeft akkoord (4-ogen)"
    Approved_Locked --> Rendering : "Roep VideoRenderAdapter + Slide Compositor aan"
    Rendering --> Published : "Upload naar Azure Blob + Teams aankondiging"
    Published --> Review_Required : "Verloopdatum bereikt of nieuwe SP-versie"
    Review_Required --> Draft_AI : "Start diff-update voor nieuw jaar (bijv. EIA 2027)"
    Published --> Archived : "Regeling vervallen"
```

---

## 5. Pilot-Blauwdruk: Energielijst / EIA 2026 in 6 Micro-learning Modules

In plaats van één lange uitleg knippen we de **Brochure EIA – Energielijst 2026** (RVO-versie maart 2026, categorieën A t/m G) op in **6 korte, doelgroepgerichte modules** (~21 minuten totaal). Elke Subvention-medewerker kijkt eerst Module 1 & 2, en daarna alleen de module(s) die bij zijn of haar team horen.

| # | Moduletitel | Doelgroep (Teams) | Duur | Kerninhoud & Valkuilen uit Energielijst 2026 |
| :-: | :--- | :--- | :-: | :--- |
| **1** | **EIA 2026: Spelregels, Cijfers & Fatale Termijnen** | Alle teams + Onboarding | 3,5 min | 40% aftrek (~10,3% netto Vpb-voordeel), budget €460 mln, min. €2.500 / max. €153 mln, **nieuwe 2026 samentelbepaling** (eigen bedrijf + VOF/maatschap), fatale 3-maanden termijn (besteldatum vs. voortbrengingskosten), samenloop (KIA wel, MIA/SCE niet). |
| **2** | **Zo lees je de Energielijst: `[W]`-codes vs. Generieke codes** | Alle adviseurs | 3 min | Opbouw categorieën A t/m G, verschil specifieke code (met `[W]`) vs. generieke maatwerkcodes (`310000`, `410000`, `320000`, `420000`, `340000`, `440000`, `450000`), regel: nooit een `[W]`-middel generiek melden, besparingsnorm & bewijslast. |
| **3** | **Categorie A & G: Bedrijfsgebouwen & Code `210000`** | Team Vastgoed & Wonen | 4 min | Pakketmelding bestaande gebouwen (`210000`/`210001`), max. €85/m² per labelsprong (ook A → A+), **fatale volgorde:** EP-U MWA-advies moet *vóór* de eerste investeringsverplichting zijn opgesteld, geen dubbelmelding specifieke code + `210000`, blowerdoortest onder Categorie G. |
| **4** | **Categorie B: Processen (incl. Kassen & Datacenters)** | Team Industrie, Agrarisch & IT | 4 min | **Klassieke valkuil:** tuinbouwkassen, daglichtloze teeltruimten, datacenters en serverruimten vallen onder Categorie B (*Processen*), níet A (*Gebouwen*)! Plus belangrijkste procestechnieken, warmteterugwinning en restwarmte. |
| **5** | **Categorie C, D, E & F: Netcongestie, Opslag & Transitie** | Industrie, Vastgoed, Agrarisch | 3,5 min | Verschil opslag duurzaam opgewekte stroom (`251118`, Cat. D) vs. algemene elektrische energieopslag bij netcongestie (`260101`, Cat. E), afbakening transportmiddelen (Cat. C: A naar B vs. Cat. B productiemiddel), uitsluiting SCE. |
| **6** | **Foutloos melden in het RVO-portaal (Praktijk & Bewijs)** | Secretariaat, Backoffice & Adviseurs | 3 min | Uitsluitend digitaal via RVO-portaal met eHerkenning of machtiging, altijd formulier van het **besteljaar** kiezen, vereiste dossierstukken (opdrachtbevestiging/getekende koopovereenkomst), beslistermijn ca. 8 weken, omgaan met wijzigingen/meerwerk. |

---

## 6. Direct Bruikbaar Voorbeeldscript: Pilot Module 1 (EIA 2026 Basis)

Onderstaand script is direct klaar voor de **Tool-PoC in Week 1** (geschatte lengte: **~3 min 20 sec** bij 145 woorden/minuut).

### Storyboard & Scènes (Module 1)

| Scène | Tijd | Slide-template & Visuals (Subvention Huisstijl) | Spreektekst Virtuele Trainer *(Verbatim na akkoord)* | Bronverwijzing |
| :-: | :-: | :--- | :--- | :--- |
| **1. Intro & Kernvoordeel** | 0:00 – 0:40 | **Titelkaart + Kerncijfer-tegels:** `40% Aftrek` · `~10,3% Netto voordeel` · `Budget 2026: €460 mln`. Subtiele AI Act badge onderin. | *"Welkom bij deze Subvention Academy-module over de Energie-investeringsaftrek, kortweg EIA, voor 2026. Met de EIA mogen ondernemers die inkomsten- of vennootschapsbelasting betalen, maar liefst veertig procent van een energiebesparende investering extra aftrekken van hun fiscale winst — bovenop de gewone afschrijving. Bij vennootschapsbelasting levert dat gemiddeld zo'n tien komma drie procent netto voordeel op. Voor 2026 heeft de overheid het budget verhoogd naar vierhonderdzestig miljoen euro."* | Brochure EIA 2026, §1.1; RVO.nl |
| **2. Drempels & Nieuw in 2026** | 0:40 – 1:25 | **Drempel-balk + Highlight-badge 'NIEUW 2026':** Min. `€2.500` per bedrijfsmiddel · Max. `€153 mln` per jaar · Iconen: *Eigen BV + VOF = samengeteld*. | *"Wanneer komt een investering in aanmerking? Allereerst moet het gaan om een nieuw, niet eerder gebruikt bedrijfsmiddel dat op de Energielijst 2026 staat, met een minimaal investeringsbedrag van tweeduizend vijfhonderd euro per bedrijfsmiddel. Het maximum voor 2026 ligt op honderddrieënvijftig miljoen euro per onderneming. Let op een belangrijke aanscherping per één januari 2026: de nieuwe samentelbepaling. Investeert een klant zowel via een eigen onderneming als via een gezamenlijk bedrijf zoals een VOF of maatschap, dan worden die bedragen voortaan bij elkaar opgeteld voor het maximum."* | Belastingdienst EIA 2026; Brochure EIA 2026 (versie 5 mrt 2026) |
| **3. De Fatale 3-Maanden Termijn** | 1:25 – 2:15 | **Tijdlijn met Rode Waarschuwing:** Offerte ❌ → **Bestelling / Koopovereenkomst ✅ (START KLOK: 3 mnd)** → Levering ❌ → Factuur ❌. Onderbalk: *Voortbrengingskosten = 3 mnd na kwartaal*. | *"De meest gemaakte — en duurste — fout bij de EIA is te laat melden bij RVO. Maak altijd scherp onderscheid tussen twee kostensoorten. Voor aanschafkosten moet de melding digitaal binnen zijn binnen drie maanden ná de besteldatum of het tekenen van de koopovereenkomst. Ga dus nooit uit van de offerte-, installatie-, factuur- of betaaldatum! Maakt een klant zelf een installatie, de zogeheten voortbrengingskosten? Dan geldt drie maanden ná afloop van het kalenderkwartaal waarin de kosten zijn gemaakt. En kies in het portaal altijd het formulier van het jaar waarin is besteld."* | RVO.nl/eia/ondernemers; Brochure §2.1 |
| **4. Combinaties & Samenloop** | 2:15 – 2:55 | **Groen/Rood Matrix:** ✅ `EIA + KIA` · ❌ `EIA + MIA` · ❌ `EIA + SCE` *(bij stroomopwek)*. | *"Nog even over het stapelen van regelingen, want daar krijgen wij als adviseurs vaak vragen over. De EIA mag wél worden gecombineerd met de Kleinschaligheidsinvesteringsaftrek, de KIA. Maar combineren met de Milieu-investeringsaftrek, de MIA, is voor hetzelfde bedrijfsmiddel uitgesloten — je moet dus vooraf rekenen wat het gunstigst is. En let op bij duurzame elektriciteitsopwekking: gebruik je EIA voor een opwekinstallatie, dan vervalt het recht op de SCE-subsidie."* | Belastingdienst EIA 2026; Brochure EIA 2026 |
| **5. Samenvatting & Actie** | 2:55 – 3:20 | **Checklist 4 punten + Call-to-Action:** *1-Pager download · Quiz starten · Bron-PDF openen*. | *"Kort samengevat: veertig procent aftrek, minimaal tweeduizend vijfhonderd euro, let op de samentelbepaling van 2026, en bewaak die harde drie-maanden termijn vanaf besteldatum. Test nu direct je kennis met de drie praktijkvragen hieronder, of open de spiekbrief en de officiële Energielijst 2026 voor de exacte wettekst."* | — |

> [!NOTE]
> **Transparantie-badge (EU AI Act art. 50 — van kracht sinds 2 aug 2026):** In de videoplayer én kort op Slide 1 staat zichtbaar: *"AI-presentator | Script gecontroleerd door [Naam Senior Adviseur] op [Datum] | Bron: RVO Energielijst 2026 (versie 05-03-2026)"*.

### Kennistoets Module 1 (3 Praktijkvragen)
1. **Casus Besteldatum:** *Een industriële klant tekent op 10 februari 2026 de opdrachtbevestiging voor een warmtepomp (€80.000). De installatie vindt plaats op 15 mei 2026 en de factuur volgt op 1 juni 2026. Wat is de uiterste melddatum bij RVO?*
   - A) 15 augustus 2026
   - B) **10 mei 2026** *(Juist — 3 maanden na de bestel-/opdrachtdatum; installatie- en factuurdatum tellen niet)*
   - C) 1 september 2026
2. **Casus Samenloop:** *Een mkb-klant wil een energiezuinige installatie zowel onder de EIA als onder de MIA aanmelden, én daarnaast de KIA toepassen. Wat is fiscaal toegestaan?*
   - A) Alle drie combineren
   - B) **EIA combineren met KIA, maar níet met MIA voor hetzelfde bedrijfsmiddel** *(Juist)*
   - C) Geen enkele combinatie is toegestaan
3. **Casus Nieuw in 2026:** *Een ondernemer investeert via zijn eenmanszaak én via een VOF in energiebesparende bedrijfsmiddelen. Wat verandert er per 1 januari 2026 voor het investeringsmaximum (€153 mln)?*
   - A) Elk bedrijf houdt een volledig eigen maximum
   - B) **De investeringen van het eigen bedrijf en de VOF worden bij elkaar opgeteld (samentelbepaling)** *(Juist)*
   - C) Een VOF komt niet meer in aanmerking voor EIA

### Startset Subvention Uitspraakwoordenboek (SSML / Lexicon voor EIA 2026)
Deze regels worden automatisch toegepast op de spreektekst voordat de audio-preview of avatar-video wordt gegenereerd:

| Term in brontekst | SSML / Fonetische vervanging (NL) | Reden |
| :--- | :--- | :--- |
| `EIA` | `ee-ie-aa` *(of `<say-as interpret-as="characters">EIA</say-as>`)* | Voorkomt uitspraak als "eia" |
| `RVO` | `er-vee-oo` | Consistente afkorting |
| `KIA` / `MIA` | `kie-aa` / `mie-aa` | Standaard spreektaal adviseurs |
| `MIA\Vamil` | `mie-aa en vamil` | Voorkomt uitspreken van backslash |
| `SCE` | `es-cee-ee` | Geen Engelse klank |
| `VOF` | `vee-oo-ef` | Niet als "vof" uitspreken |
| `EP-U MWA` | `ee-pee-uu maatwerkadvies` *(of `ee-pee-uu em-wee-aa`)* | Voorkomt stotteren op koppelteken |
| `eHerkenning` | `ee-herkenning` | Natuurlijke NL nadruk |
| `CO₂` / `CO2` | `cee-oo-twee` | Voorkomt "ko-twee" |
| `210000` | `code tweehonderdtienduizend` *(of `twee-één-nul-nul-nul-nul` — teamvoorkeur)* | Duidelijke code-uitspraak |
| `260101` | `code twee-zes-nul-één-nul-één` | Voorkomt onleesbaar groot getal |
| `€ 85/m²` | `vijfentachtig euro per vierkante meter` | Voorkomt "m twee" |
| `kWth` / `kWh` | `kilowatt thermisch` / `kilowattuur` | Vakcorrect Nederlands |
| `SCOP` | `es-kop` | Warmtepomp-jargon |
| `art. 3.42 Wet IB 2001` | `artikel drie punt tweeënveertig van de Wet inkomstenbelasting tweeduizend één` | Juridisch vloeiend |

---

## 7. 6-Weken MVP Sprintplan (Route B naar Live Pilot in Teams)

Uitgaande van 1 full-stack developer (intern of extern) + 1 Product Owner (ca. 4 uur/week) + 2 senior EIA-adviseurs (ca. 3 uur totaal in week 5–6):

```mermaid
flowchart LR
    S0["Sprint 0: Week 1 (Azure/Entra Setup & Avatar PoC)"] --> S1["Sprint 1: Week 2-3 (SharePoint Sync, Script AI & Review UI)"]
    S1 --> S2["Sprint 2: Week 4-5 (Video Pipeline, Slide Compositor & Teams App)"]
    S2 --> S3["Sprint 3: Week 6 (6 EIA 2026 Modules & Live Pilot 10-15 Adviseurs)"]
```

### Concrete oplevering per sprint
- **Sprint 0 — Fundament & Avatar-test (Week 1):**
  - Azure Resource Group aanmaken (`West Europe`): App Service/Container Apps, Azure PostgreSQL (`pgvector`), Blob Storage, Azure OpenAI & Azure AI Speech.
  - Entra ID App Registration voor SSO + lezen van SharePoint-documentbibliotheek.
  - **Live Avatar-benchmark:** Render 60 sec van **Module 1 (EIA 2026)** via **Azure Speech Standard Avatar** én **HeyGen API Standard Avatar**; beslis met 3 adviseurs welke standaard virtuele trainer de beste NL-ervaring geeft.
- **Sprint 1 — AI Script-Pipeline & Reviewportaal (Week 2–3):**
  - SharePoint PDF-import + chunking/indexering van `Brochure EIA - Energielijst 2026.pdf` in `pgvector`.
  - AI Script-Assistent (Azure OpenAI): genereert per onderwerp automatisch 5 scènes, slide-JSON, broncitaten, 1-pager en 3 quizvragen.
  - Redactie- & Reviewportaal met SSML-uitspraakwoordenboek, gratis **Audio + Slide Draft Preview** (via Azure Speech `F0`) en verplichte `Approved_Locked` knop.
- **Sprint 2 — Video Rendering, Leeromgeving & Teams-integratie (Week 4–5):**
  - Implementatie `VideoRenderAdapter` + geautomatiseerde slide-compositie (Subvention-huisstijl, PiP virtuele trainer, automatische `.vtt` ondertiteling en EU AI Act transparantielabel).
  - Leeromgeving frontend: overzicht per sector/regeling, interactieve videoplayer met klikbare hoofdstukken, afspeelsnelheid, quiz, 1-pager download en **brongebonden EIA-2026 RAG-chat** naast de video.
  - Packaging als **Microsoft Teams Tab** + Teams Adaptive Cards (review-alerts en publicatiemeldingen).
- **Sprint 3 — Productie 9 Regelingen (14 Modules) & Concept Pilot (Week 6):**
  - **Stap 1 — Voorbereiding & Inrichting (Week 6, dag 1–2):** Genereren, 4-ogen reviewen en publiceren van het volledige **140-module curriculum verspreid over 9 kernregelingen** (**EIA 2026** M1–30, **MIA\Vamil 2026** M31–48, **WBSO 2026** M49–66, **VEKI 2026** M67–80, **DEI+ 2026** M81–94, **MIT Haalbaarheid 2026** M95–104, **MIT R&D 2026** M105–116, **ISDE Zakelijk 2026** M117–128 en **DUMAVA 2026** M129–140), 2× verdiept met **6 scènes, 6 casusvragen, 2 rekenvoorbeelden en 3 valkuilen per module** en 14 pilot-startmodules als snelle instap.
  - **Stap 2 — Livegang Concept Pilot (2 weken, 10–15 collega's):** Pilotgroep verdeeld over Vastgoed, Industrie, Wonen, Agrarisch, IT en Secretariaat volgt micro-lessen (3–5 min) in MS Teams, toetst casussen (**Kirkpatrick Level 2**) en geeft directe micro-feedback (**Kirkpatrick Level 1**).
  - **Stap 3 — Evaluatie & Go/No-Go (einde Week 8):** Besluit op basis van Nederlandse L&D-criteria (o.a. afrondingspercentage, gemiddelde quizscore, directe toepasbaarheid in klantgesprekken en foutpreventie-vertrouwen), direct exporteerbaar als puntkomma-gescheiden (`;`) Excel-CSV / JSON voor de stuurgroep en als basis voor de jaarlijkse **2027-wetswijzigingen diff**.

---

## 8. Aangescherpte Kostenraming (Route B · Azure/M365 · Free Virtual Trainer)

Door te kiezen voor de bestaande **Microsoft 365 / Azure-omgeving** en een **standaard/inbegrepen virtuele trainer** (geen custom avatar, geen duur SaaS-abonnement per seat) blijven de structurele kosten uitzonderlijk laag:

| Kostenpost | Pilot (Week 1–6, 6 EIA-modules ≈ 21 min) | Structureel na uitrol (ca. 15–25 videomin/mnd) |
| :--- | :--- | :--- |
| **Eenmalige bouw MVP (Route B)** | €15.000 – €30.000 *(extern)* of ~4–5 weken eigen dev | Doorontwikkeling naar behoefte (~4–8 uur/mnd beheer) |
| **Azure Hosting (Webapp, PostgreSQL, Blob/CDN)** | ~€100 – €150 / mnd | ~€120 – €220 / mnd |
| **Azure OpenAI EU (Scripts + RAG Q&A)** | ~€25 – €50 / mnd | ~€40 – €100 / mnd |
| **Azure Speech TTS (Audio Draft Previews)** | **€0** *(Free Tier F0: 500k tekens/mnd)* | **€0 – €15 / mnd** |
| **Virtuele Trainer Rendering (Standard Avatar API)** | **€15 – €45 eenmalig** *(Azure Batch / HeyGen pay-as-you-go)* | **€20 – €75 / mnd** *(alleen bij nieuwe/gewijzigde video's!)* |
| **Microsoft 365 / Entra ID / SharePoint / Teams** | **€0 extra** *(reeds aanwezig bij Subvention)* | **€0 extra** |
| **Totaal structurele platformkosten** | **~€150 – €250 / mnd** | **~€180 – €410 / mnd** |

> [!TIP]
> **Waarom de kosten zo laag blijven:** Omdat het platform alleen per gerenderde minuut betaalt en reviewers eerst met de **gratis Azure F0 audio-preview** werken, kost het volledig vernieuwen van alle 6 EIA-modules voor de **Energielijst 2027** volgend jaar minder dan **€30 aan renderkosten** en slechts ca. 1–2 uur reviewtijd!

---

## 9. Compliance-checklist (Direct klaar voor IT & Privacy)

- **EU AI Act (Artikel 50 — van kracht sinds 2 augustus 2026):**
  - Elke video toont zichtbaar het label dat de presentator een AI-avatar is en vermeldt reviewer + peildatum (*art. 50(4)*).
  - De RAG Q&A-chat naast de video vermeldt expliciet dat antwoorden door een AI-assistent o.b.v. de brontekst worden gegenereerd (*art. 50(1)*).
  - Machine-leesbare herkomstmarkering/metadata blijft behouden via Azure/provider-output (*art. 50(2)*).
- **AVG & Microsoft Tenant Security:**
  - Authenticatie en autorisatie lopen 100% via **Microsoft Entra ID** (MFA en Conditional Access van Subvention blijven direct gelden).
  - Alle data (brondocumenten, vector-index, scripts, video's, voortgang) staat in **Azure West Europe**.
  - Alleen openbare regelingen en geanonimiseerde interne werkinstructies worden ingevoerd — nooit klantgegevens (PII).
  - Met een **standaard virtuele trainer** is er géén biometrische verwerking van medewerkers en géén portretrecht-overeenkomst nodig.

---

## 10. Status & Concrete Vervolgstappen Concept Pilot

Het **klikbare Concept Pilot-prototype** ([subvention_academy_prototype.html](../index.html)) is gereed met alle **9 kernregelingen in 140 modules (840 scènes · 840 casusvragen)**, **2× verdiept Context Learning** per module (met 14 pilot-startmodules als snelle instap), de **Samenloop & Keuzehulp**, virtuele trainer **Eva** (13-frame 60fps lipsync + Nederlandse vrouwenstem + `.webm` export), het redactie-/reviewportaal, het SharePoint 2027-lifecycle dashboard en de **Concept Pilot Kit & Evaluatie** (incl. Excel `;`-CSV/JSON export).

Aanbevolen vervolgstappen om direct live te gaan met de pilot:
1. **Pilotgroep uitnodigen & Teams-sessie plannen (Week 6):** Gebruik de kant-en-klare uitnodigingsmail en het Teams-bericht uit de *Concept Pilot Kit*-tab voor 10–15 collega's uit alle sectorteams en start met 2–3 verplichte micro-lessen per week.
2. **Interne vaktechnische toetsing (4-ogen check):** Laat één senior adviseur per domein (Fiscaal: EIA/MIA\Vamil/WBSO; Project/Innovatie: VEKI/DEI+/MIT; Vastgoed/Energie: ISDE/DUMAVA) de Context Learning-kaarten, valkuilen en casusvragen fiatteren.
3. **Codebase / MVP-scaffold opzetten:** Next.js + Entra ID SSO + PostgreSQL/Prisma schema + Azure OpenAI script-generator + `VideoRenderAdapter` (Azure Speech Avatar / HeyGen) uitrollen op Azure West Europe voor automatische Teams-productie.

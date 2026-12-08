"""Curriculum Pack 3: MIA\\Vamil 2026 (Modules 31..48) for Subvention Academy."""

MODULES = []

MODULES.extend([
    {
        "id": 31,
        "code": "Module 31",
        "scheme": "MIA\\Vamil",
        "track": "Basis, Lijstwijzigingen & Fiscale Keuze",
        "level": "Basis",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "MIA\\Vamil 2026 Basis: 27/36/45% MIA + 75% Vamil (€135 mln / €20 mln) & >14% Netto Voordeel",
        "durationSec": 450,
        "durationLabel": "7:30",
        "estManualReadMin": 55,
        "teams": ["Alle teams", "Vastgoed", "Industrie", "Wonen", "Agrarisch", "IT"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Brochure MIA\\Vamil – Milieulijst 2026 & Belastingdienst MIA\\Vamil 2026",
        "legalBasis": "Wet IB 2001 art. 3.42a (MIA) en art. 3.31 (Vamil); Wet Vpb 1969 art. 8; Aanwijzingsregeling willekeurige afschrijving en investeringsaftrek milieu-investeringen 2009 (Milieulijst 2026)",
        "context": {
            "policyWhy": "Waar de EIA uitsluitend stuurt op energiebesparing en hernieuwbare energie, richt de MIA\\Vamil zich op bredere milieukwaliteit: grondstoffenbesparing, circulaire bouw, emissiereductie, klimaatadaptatie en biodiversiteit. De overheid wil onrendabele toppen bij niet-gangbare milieutechnieken verlagen via 27%, 36% of 45% extra winstaftrek (MIA, budget €135 mln in 2026) én 75% willekeurige afschrijving (Vamil, budget €20 mln). Omdat het MIA-budget in 2026 met €54 mln is verlaagd ten opzichte van 2025 (€189 mln), is de Milieulijst inhoudelijk aangescherpt.",
            "clientSignals": [
                "\"We kopen een elektrisch mobiel werktuig of bouwen circulair met hout\" → Check direct de Milieulijst 2026 op de juiste lettercode (A t/m G) en meld binnen 3 maanden.",
                "\"Onze adviseur zei dat elke code op de Milieulijst automatisch 45% én Vamil geeft\" → Corrigeer direct: alleen code F geeft 45% MIA + 75% Vamil; letter G geeft bijvoorbeeld alleen 45% MIA zonder Vamil.",
                "\"We maken dit jaar nog nauwelijks winst, dus MIA\\Vamil heeft geen zin\" → Leg uit dat MIA de winst verder mag drukken en verliezen via carry-back/forward verrekend worden, terwijl Vamil naar wens getemporiseerd wordt.",
                "\"We hebben de offerte gisteren getekend, maar de levering is pas over vijf maanden\" → Direct waarschuwen: de 3-maanden meldingstermijn loopt vanaf de bestel- of koopovereenkomstdatum, nooit vanaf levering!",
                "\"Kunnen we eerst een tweedehands machine kopen en opknappen voor de MIA?\" → Nee voor de aanschafprijs van het gebruikte middel zelf; alleen aanpassingskosten om aan de Milieulijst-eisen te voldoen kunnen onder voorwaarden mee.",
                "\"We investeren via onze besloten vennootschap van 25,8% Vpb en willen weten wat het netto oplevert\" → Reken voor: bij een F-code (45% MIA + 75% Vamil + liquiditeitsvoordeel) loopt het netto voordeel op tot ruim 14%."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — F-code (45% MIA + 75% Vamil)",
                    "title": "F-code retentiedak en biodiversiteit bij een logistieke BV",
                    "sector": "Vastgoed / Logistiek (Vpb-tarief 25,8%)",
                    "investment": "€160.000 besteld op 18-03-2026 onder codes F 5344 en F 5102",
                    "calculation": "45% MIA = €72.000 extra aftrek (€18.576 Vpb-besparing). Daarnaast 75% Vamil (€120.000) direct in jaar 1 afschrijven i.p.v. €16.000 regulier (10 jr), wat €104.000 vervroegde afschrijving oplevert (€26.832 uitgestelde belasting × ~15% NCW-rentevoordeel over looptijd = ca. €4.100 contant voordeel).",
                    "outcome": "Circa €22.676 gecombineerd belasting- en liquiditeitsvoordeel (~14,2% netto op investering), bovenop eventuele KIA-combinatie."
                },
                {
                    "label": "Casus B — A-code vs. G-code bij IB-ondernemer",
                    "title": "Biobased bedrijfshal (G-code) versus hoogspannings-onkruidmachine (A-code)",
                    "sector": "Agrarisch / Groenbeheer (IB-tarief 49,5% na MKB-winstvrijstelling effectief ~43,2%)",
                    "investment": "€80.000 voor hoogspanningsmachine code A 5151 (36% MIA + 75% Vamil)",
                    "calculation": "36% MIA = €28.800 extra winstaftrek. Na toepassing van 12,7% MKB-winstvrijstelling resteert €25.142 grondslagverlaging × 49,5% = €12.445 directe IB-besparing (15,6% netto), plus €60.000 Vamil-afschrijving in jaar 1.",
                    "outcome": "Inclusief ~€2.100 rentevoordeel uit 75% Vamil bedraagt het totale fiscale voordeel ruim €14.545 (18,2% netto), nog vóór KIA-optimalisatie."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 (Kritiek)",
                    "title": "Lettercodes A t/m G verkeerd interpreteren",
                    "risk": "Adviseurs nemen vaak aan dat elke MIA-code ook 75% Vamil biedt of 45% oplevert. In werkelijkheid geeft G alleen 45% MIA (zonder Vamil), D alleen 36% MIA, E alleen 27% MIA en C alleen 75% Vamil.",
                    "recovery": "Controleer vóór de businesscase altijd de exacte voorletter van de RVO-code in de Milieulijst 2026 en pas je NCW-model hierop aan."
                },
                {
                    "rank": "#2 (Hoog)",
                    "title": "Middelvoorschrift en doelvoorschrift door elkaar halen",
                    "risk": "Een middelvoorschrift vereist dat de techniek letterlijk voldoet aan elke technische parameter in de omschrijving. Wie een generiek doelvoorschrift kiest terwijl een specifiek middelvoorschrift bestaat, wordt door RVO afgewezen.",
                    "recovery": "Doorloop altijd eerst de specifieke technische codes in alle vijf hoofdstukken en toets of een doelvoorschrift expliciet openstaat voor maatwerk."
                },
                {
                    "rank": "#3 (Financieel)",
                    "title": "Budgetkrapte (€135 mln MIA) onderschatten bij jaarplanning",
                    "risk": "Door de budgetverlaging van €189 mln naar €135 mln in 2026 is de kans op eerdere aanscherping of budgetuitputting later in het jaar groter dan voorgaande jaren.",
                    "recovery": "Plan grote milieu-investeringen vroeg in het kalenderjaar, leg offertes tijdig vast en dien RVO-meldingen direct na opdrachtverstrekking in."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1: Techniek & Hoofdstukcheck",
                    "detail": "Toets het bedrijfsmiddel in de RVO-zoektool Milieulijst 2026 over de vijf hoofdstukken en noteer de lettercode (A t/m G) en eventuele maxima."
                },
                {
                    "step": "Stap 2: Fiscale Voordeelberekening",
                    "detail": "Bereken zowel het permanente MIA-voordeel (27/36/45% × Vpb- of effectief IB-tarief) als het rente-/liquiditeitsvoordeel uit 75% Vamil en check KIA-stapeling."
                },
                {
                    "step": "Stap 3: Verplichtingendatum Vastleggen",
                    "detail": "Markeer de datum van de getekende opdrachtbevestiging of koopovereenkomst in het CRM en borg de fatale 3-maanden meldingstermijn."
                },
                {
                    "step": "Stap 4: RVO-Melding & Aangiftedossier",
                    "detail": "Dien de melding digitaal via Mijn RVO in met eHerkenning, archiveer de RVO-ontvangstbevestiging en geef het meldingsnummer door aan de fiscalist."
                }
            ],
            "nlBestPractice": "Gebruik bij elk klantgesprek een vast MIA\\Vamil-intakeformulier waarop direct staat: besteldatum, entiteit (BV of IB/VOF), Milieulijst-code A–G, maximale grondslag (bijv. 90% of m²-plafond) en of er andere subsidies (SSEB, SWIM, SPRILA, AanZET) in beeld zijn.",
            "stackingLinks": [
                {
                    "label": "Check welke 27 technieken in 2026 van de Milieulijst zijn geschrapt",
                    "relation": "Vervolgstap",
                    "targetModuleId": 32
                },
                {
                    "label": "Vergelijk MIA\\Vamil (27–45%) met EIA 2026 (40% aftrek)",
                    "relation": "Alternatief",
                    "targetModuleId": 33
                },
                {
                    "label": "Duik in de spelregels van EIA 2026 (€460 mln budget)",
                    "relation": "Alternatief",
                    "targetModuleId": 1
                }
            ]
        },
        "scenes": [
            {
                "title": "1. Doel en budget van MIA\\Vamil 2026",
                "durationSec": 75,
                "citation": "RVO Milieulijst 2026; Rijksbegroting IenW 2026",
                "spokenText": "Welkom bij de basismodule over de MIA en Vamil voor tweeduizend zesentwintig. Waar de EIA uitsluitend stuurt op energiebesparing, beloont de MIA-Vamil investeringen in bredere milieukwaliteit: circulaire grondstoffen, minder stikstof, klimaatadaptatie en natuurinclusief bouwen. Voor tweeduizend zesentwintig bedraagt het MIA-budget honderdvijfendertig miljoen euro, een flinke verlaging ten opzichte van honderdnegenentachtig miljoen in tweeduizend vijfentwintig. Voor de Vamil blijft twintig miljoen euro beschikbaar.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "MIA\\Vamil 2026: Budgetten & Kernbelofte",
                    "subheading": "Fiscale stimulering voor >200 niet-gangbare milieutechnieken",
                    "items": [
                        {"label": "Budget MIA 2026", "value": "€135 mln", "note": "€54 mln lager dan in 2025 (€189 mln)", "tone": "warning"},
                        {"label": "Budget Vamil 2026", "value": "€20 mln", "note": "Ongewijzigd t.o.v. 2025", "tone": "primary"},
                        {"label": "MIA-schijven", "value": "27% / 36% / 45%", "note": "Extra fiscale winstaftrek bovenop afschrijving", "tone": "success"},
                        {"label": "Vamil-afschrijving", "value": "75% vrij", "note": "Gecombineerd netto voordeel tot >14% (Vpb)", "tone": "success"}
                    ],
                    "callout": "Lager budget in 2026 betekent scherpere lijstcontrole en vroeg melden in het jaar."
                }
            },
            {
                "title": "2. De zeven lettercodes A tot en met G",
                "durationSec": 80,
                "citation": "RVO.nl/mia-vamil/milieulijst (Uitleg codes A t/m G)",
                "spokenText": "Elke code op de Milieulijst begint met een letter van A tot en met G, en die letter bepaalt direct je belastingvoordeel. Code F is de koningsklasse met vijfenveertig procent MIA én vijfenzeventig procent Vamil. Code A biedt zesendertig procent MIA plus Vamil, en code B zevenentwintig procent plus Vamil. Let scherp op bij codes D, E en G: die geven respectievelijk zesendertig, zevenentwintig of vijfenveertig procent MIA, maar zónder Vamil!",
                "slide": {
                    "type": "rules-list",
                    "heading": "Lettercodering A t/m G in de Milieulijst 2026",
                    "subheading": "Niet elke code combineert MIA en Vamil automatisch",
                    "items": [
                        {"label": "Code F & Code G (45% MIA)", "value": "F = +75% Vamil | G = alleen MIA", "note": "Hoogste innovatieklasse; G vaak bij circulaire gebouwen", "tone": "success"},
                        {"label": "Code A & Code D (36% MIA)", "value": "A = +75% Vamil | D = alleen MIA", "note": "Veel voorkomend bij water, klimaat en agrarisch", "tone": "primary"},
                        {"label": "Code B & Code E (27% MIA)", "value": "B = +75% Vamil | E = alleen MIA", "note": "Basis-milieuklasse zoals e-werktuigen (E 3413)", "tone": "neutral"},
                        {"label": "Code C (alleen Vamil)", "value": "0% MIA + 75% Vamil", "note": "Uitsluitend willekeurige afschrijving (liquiditeit)", "tone": "warning"}
                    ],
                    "callout": "Controleer altijd de beginletter voordat je 14% netto voordeel belooft aan de klant."
                }
            },
            {
                "title": "3. De vijf hoofdstukken & doel- vs. middelvoorschrift",
                "durationSec": 75,
                "citation": "RVO Brochure en Milieulijst 2026, Hfdst. 1–5",
                "spokenText": "De Milieulijst tweeduizend zesentwintig is opgebouwd uit vijf thematische hoofdstukken: Grondstoffen- en watergebruik, Voedselvoorziening en landbouwproductie, Mobiliteit, Klimaat en lucht, en Gebouwde omgeving en klimaatadaptatie. Binnen die hoofdstukken kennen we middelvoorschriften met exacte technische specificaties én doelvoorschriften die sturen op aantoonbare milieuprestatie. Heeft jouw bedrijfsmiddel een specifiek middelvoorschrift? Dan moet elk detail kloppen, anders volgt afwijzing door RVO.",
                "slide": {
                    "type": "signals",
                    "heading": "Structuur Milieulijst 2026: 5 Hoofdstukken & Voorschriften",
                    "subheading": "Waar zoek je welke investering van je klant?",
                    "items": [
                        {"label": "Hfdst. 1 & 4 (1xxx / 4xxx)", "value": "Grondstoffen, Water & Lucht", "note": "Recycling (CMP), waterhergebruik, SCR, biopropaan", "tone": "primary"},
                        {"label": "Hfdst. 2 (2xxx)", "value": "Landbouw & Voedsel", "note": "MDV 16 stallen, emissiereductie, glastuinbouw", "tone": "success"},
                        {"label": "Hfdst. 3 (3xxx)", "value": "Mobiliteit & Bouwmachines", "note": "Emissieloze werktuigen (E 3413), H2-voertuigen, trucks", "tone": "primary"},
                        {"label": "Hfdst. 5 (5xxx)", "value": "Gebouwde Omgeving", "note": "Circulaire bouw (G 5200), BREEAM/GPR, groendak, wadi", "tone": "success"}
                    ],
                    "callout": "Middelvoorschrift = exacte techniek; Doelvoorschrift = aantoonbare milieuwinst + meerprijs."
                }
            },
            {
                "title": "4. Rekenvoorbeeld: >14% netto voordeel doorrekenen",
                "durationSec": 80,
                "citation": "Subvention Fiscale Rekenmodellen 2026; Wet IB 2001 art. 3.42a",
                "spokenText": "Hoe komen we aan dat bekende getal van ruim veertien procent netto voordeel? Stel een BV met vijfentwintig komma acht procent vennootschapsbelasting investeert tweehonderdduizend euro in een code F-middel. Vijfenveertig procent MIA geeft negentigduizend euro extra aftrek, ofwel drieëntwintigduizend tweehonderdtwintig euro permanente belastingbesparing, ruim elf komma zes procent netto. Door vijfenzeventig procent direct af te schrijven via Vamil bespaar je nog eens zo'n vijfduizend euro aan rente- en liquiditeitswaarde, ruim veertien procent totaal.",
                "slide": {
                    "type": "case-math",
                    "heading": "Rekenvoorbeeld F-code: €200.000 bij 25,8% Vpb",
                    "subheading": "Waarom MIA + Vamil samen meer dan 14% netto oplevert",
                    "items": [
                        {"label": "45% MIA (permanent)", "value": "€23.220 (11,61%)", "note": "€90.000 extra winstaftrek × 25,8% Vpb-tarief", "tone": "success"},
                        {"label": "75% Vamil (tijdelijk)", "value": "~€5.100 (2,55%)", "note": "€150.000 afschrijven jaar 1; contante waarde rentevoordeel", "tone": "primary"},
                        {"label": "Totaal netto MIA\\Vamil", "value": "~€28.320 (14,16%)", "note": "Bij IB 49,5% loopt alleen MIA al op tot 22,28% bruto", "tone": "success"},
                        {"label": "Extra: KIA-stapeling", "value": "Tot +28% aftrek", "note": "KIA is cumuleerbaar mits binnen MKB-investeringsstaffel", "tone": "neutral"}
                    ],
                    "callout": "Bij 19% MKB-Vpb (eerste €200k winst) ligt het MIA-nettovoordeel op 5,13% / 6,84% / 8,55%."
                }
            },
            {
                "title": "5. Kernvoorwaarden & veelgemaakte fouten",
                "durationSec": 70,
                "citation": "RVO Voorwaarden MIA\\Vamil 2026; Wet IB 2001 art. 3.42a",
                "spokenText": "Voor MIA en Vamil gelden strikte poortwachters. Het bedrijfsmiddel moet nieuw zijn, minimaal tweeduizend vijfhonderd euro kosten per melding, en de jaarlijkse grens van vijfentwintig miljoen euro per belastingplichtige niet overschrijden. De melding moet uiterlijk drie maanden na het aangaan van de investeringsverplichting bij RVO binnen zijn. Let op de besteldatum of getekende koopovereenkomst: wachten op de factuur of aflevering is een fatale fout die nooit wordt hersteld.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Basisvoorwaarden & Fatale Valkuilen 2026",
                    "subheading": "Deze poortwachters toets je vóór iedere aanvraag",
                    "items": [
                        {"label": "3-Maanden termijn", "value": "Vanaf besteldatum", "note": "Factuur- of leverdatum telt niet; 1 dag te laat = afwijzing", "tone": "danger"},
                        {"label": "Nieuw bedrijfsmiddel", "value": "Min. €2.500", "note": "Tweedehands/refurbished uitgesloten (tenzij aanpassingskosten)", "tone": "warning"},
                        {"label": "Geen EIA/SSEB/SWIM", "value": "Kies vooraf", "note": "Samenloop op dezelfde kosten leidt tot intrekking voordeel", "tone": "danger"}
                    ],
                    "callout": "Eén verkeerde datum of dubbele subsidieaanvraag zet het volledige fiscale voordeel op nul."
                }
            },
            {
                "title": "6. Adviesworkflow van klantsignaal naar aangifte",
                "durationSec": 70,
                "citation": "Subvention Advieshandboek MIA\\Vamil 2026",
                "spokenText": "Hoe borg je als Subvention-adviseur een vlekkeloos dossier? Zodra een klant een duurzame bouw-, voertuig- of machine-investering noemt, controleer je eerst de Milieulijst tweeduizend zesentwintig, inclusief eventuele maximumbedragen en verplichte certificaten. Vervolgens leg je de opdrachtdatum vast, reken je de combinatie met Vamil en KIA door en dien je ruim binnen de drie maanden digitaal via Mijn RVO in. Het meldingsnummer stuur je direct naar de accountant.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Subvention 4-Stappenplan MIA\\Vamil",
                    "subheading": "Van eerste investeringssignaal tot verwerking in IB/Vpb",
                    "items": [
                        {"label": "1. Lijst- & Codecheck", "value": "Milieulijst 2026", "note": "Check code A–G, drempel €2.500 en uitsluitingen (SSEB/SWIM)", "tone": "primary"},
                        {"label": "2. Fiscale Modellering", "value": "NCW & Vamil-timing", "note": "Vergelijk met EIA en plan Vamil in hoogste belastingschijf", "tone": "success"},
                        {"label": "3. RVO-Melding", "value": "< 3 mnd na opdracht", "note": "Indienen via eHerkenning met getekende offerte/koopcontract", "tone": "warning"},
                        {"label": "4. Dossier & Aangifte", "value": "Accountantsoverdracht", "note": "Lever meldingsnummer, facturen en evt. certificaten (BREEAM/MDV)", "tone": "neutral"}
                    ],
                    "callout": "RVO verwerkt de aanvraag; de Belastingdienst toetst definitief bij de aanslag."
                }
            }
        ],
        "quiz": [
            {
                "question": "Hoeveel budget heeft de Nederlandse overheid in 2026 beschikbaar gesteld voor respectievelijk de MIA en de Vamil?",
                "options": [
                    "€189 miljoen voor MIA en €20 miljoen voor Vamil",
                    "€135 miljoen voor MIA en €20 miljoen voor Vamil",
                    "€155 miljoen voor MIA en €40 miljoen voor Vamil",
                    "€460 miljoen voor MIA en €20 miljoen voor Vamil"
                ],
                "correct": 1,
                "explanation": "Voor 2026 is het MIA-budget verlaagd naar €135 miljoen (was €189 miljoen in 2025) en blijft het Vamil-budget €20 miljoen (samen €155 miljoen).",
                "citation": "Rijksbegroting IenW 2026; RVO MIA\\Vamil 2026"
            },
            {
                "question": "Welke lettercode op de Milieulijst 2026 geeft recht op 45% MIA maar géén 75% Vamil?",
                "options": [
                    "Code F",
                    "Code A",
                    "Code G",
                    "Code D"
                ],
                "correct": 2,
                "explanation": "In de RVO-codering geldt: F = 45% MIA + 75% Vamil, terwijl G uitsluitend 45% MIA biedt zonder Vamil. Code A geeft 36% MIA + 75% Vamil en code D alleen 36% MIA.",
                "citation": "RVO.nl/subsidies-financiering/mia-vamil/milieulijst"
            },
            {
                "question": "Een ondernemer met een BV (Vpb-tarief 25,8%) investeert €100.000 in een bedrijfsmiddel onder code F. Hoeveel bedraagt het permanente Vpb-voordeel puur uit de MIA (zonder Vamil en KIA)?",
                "options": [
                    "€6.966",
                    "€9.288",
                    "€11.610",
                    "€14.200"
                ],
                "correct": 2,
                "explanation": "Code F geeft 45% MIA = €45.000 extra winstaftrek. Bij 25,8% Vpb bespaart dit €45.000 × 25,8% = €11.610 (11,61%). Samen met het liquiditeitsvoordeel van 75% Vamil loopt het voordeel op tot >14%.",
                "citation": "Subvention MIA-tabel 2026; Wet Vpb 1969"
            },
            {
                "question": "Op welke datum begint de wettelijke 3-maanden meldingstermijn voor een aangeschaft bedrijfsmiddel onder de MIA\\Vamil?",
                "options": [
                    "De datum waarop de leverancier de installatie oplevert en test",
                    "De factuurdatum van de eindafrekening",
                    "De datum waarop de investeringsverplichting wordt aangegaan (getekende koopovereenkomst of bestelling)",
                    "De datum van de eerste aanbetaling via de bank"
                ],
                "correct": 2,
                "explanation": "De 3-maanden termijn start onherroepelijk op de datum waarop de verplichting wordt aangegaan (bestel- of opdrachtdatum), niet op de factuur-, lever- of betaaldatum.",
                "citation": "RVO Voorwaarden MIA\\Vamil 2026; Wet IB 2001 art. 3.42a"
            },
            {
                "question": "Welke combinatie van regelingen op precies hetzelfde bedrijfsmiddel is in 2026 wél toegestaan volgens de fiscale wetgeving?",
                "options": [
                    "MIA combineren met EIA op dezelfde investeringskosten",
                    "MIA\\Vamil combineren met de Kleinschaligheidsinvesteringsaftrek (KIA)",
                    "MIA\\Vamil combineren met de SSEB-subsidie voor elektrisch bouwmaterieel",
                    "MIA\\Vamil combineren met SWIM-subsidie voor waterstofvoertuigen"
                ],
                "correct": 1,
                "explanation": "MIA\\Vamil mag op hetzelfde bedrijfsmiddel gestapeld worden met de KIA. Samenloop van MIA met EIA, SSEB of SWIM op dezelfde investeringskosten is uitgesloten.",
                "citation": "Aanwijzingsregeling 2009 art. 2a; Belastingdienst KIA/MIA"
            },
            {
                "question": "Hoeveel bedraagt het minimale investeringsbedrag per MIA\\Vamil-melding en welk jaarplafond geldt er in 2026 per belastingplichtige?",
                "options": [
                    "Minimaal €450 en maximaal €153 miljoen per jaar",
                    "Minimaal €2.500 per melding en maximaal €25 miljoen per jaar",
                    "Minimaal €5.000 per melding en maximaal €50 miljoen per jaar",
                    "Minimaal €2.500 per melding en geen jaarmaximum"
                ],
                "correct": 1,
                "explanation": "Voor MIA\\Vamil geldt een minimum van €2.500 per aanvraag/bedrijfsmiddel en een plafond van €25 miljoen per belastingplichtige per kalenderjaar.",
                "citation": "RVO Voorwaarden MIA\\Vamil 2026"
            }
        ],
        "onePager": [
            {"title": "Budgetten & Percentages 2026", "body": "MIA: €135 mln budget (-€54 mln t.o.v. 2025) met 27%, 36% of 45% extra winstaftrek. Vamil: €20 mln budget met 75% willekeurige afschrijving."},
            {"title": "Netto Voordeel Matrix (25,8% Vpb)", "body": "Alleen MIA levert 6,97% (27%), 9,29% (36%) of 11,61% (45%) netto belastingvoordeel op. Met 75% Vamil en rente-effect loopt dit op tot >14%."},
            {"title": "Lettercodes A t/m G", "body": "A=36%+Vamil | B=27%+Vamil | C=alleen Vamil | D=36% MIA | E=27% MIA | F=45%+Vamil | G=45% MIA."},
            {"title": "Drempels & Plafonds", "body": "Minimaal €2.500 per bedrijfsmiddel/melding; maximaal €25 mln investering per belastingplichtige per jaar (aangescherpt bij samenwerkingsverbanden)."},
            {"title": "Fatale 3-Maanden Termijn", "body": "Digitaal melden via Mijn RVO binnen 3 maanden na de bestel- of koopovereenkomstdatum. Offerte-, lever- en factuurdatum zijn niet leidend."},
            {"title": "Vijf Hoofdstukken Milieulijst", "body": "1: Grondstoffen & water | 2: Landbouw | 3: Mobiliteit | 4: Klimaat & lucht | 5: Gebouwde omgeving & klimaatadaptatie."},
            {"title": "Uitsluitingen & Samenloop", "body": "Cumuleerbaar met KIA. Niet combineerbaar op dezelfde kosten met EIA, SSEB (bouwmaterieel), SWIM (waterstof) of Regeling Groenprojecten."},
            {"title": "Checklist Intake Klant", "body": "Leg direct vast: (1) opdrachtdatum, (2) entiteit/KvK, (3) nieuwe staat, (4) exacte Milieulijst-code 2026, (5) vereiste certificaten/beperkingen."}
        ]
    },
    {
        "id": 32,
        "code": "Module 32",
        "scheme": "MIA\\Vamil",
        "track": "Basis, Lijstwijzigingen & Fiscale Keuze",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "De 27 Geschrapte Technieken in Milieulijst 2026 & Overgangsregels",
        "durationSec": 435,
        "durationLabel": "7:15",
        "estManualReadMin": 62,
        "teams": ["Alle teams", "Vastgoed", "Industrie", "Agrarisch", "Wonen"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Staatscourant Milieulijst 2026; RVO Wijzigingen Milieulijst 2026; Subvention Praktijkanalyse 2026",
        "legalBasis": "Aanwijzingsregeling willekeurige afschrijving en investeringsaftrek milieu-investeringen 2009 (wijzigingsregeling per 1 januari 2026); Wet IB 2001 art. 3.42a lid 4",
        "context": {
            "policyWhy": "De Milieulijst is nadrukkelijk bedoeld voor koploperstechnieken die nog niet gangbaar zijn op de Nederlandse markt. Zodra een bedrijfsmiddel voldoende marktpenetratie heeft bereikt, wettelijk verplicht wordt (zoals walstroom), al elders direct wordt gesubsidieerd (zoals laadinfrastructuur via SPRILA) of nauwelijks nog wordt gemeld, haalt het ministerie van IenW in samenspraak met RVO de code van de lijst. Per 1 januari 2026 zijn maar liefst 27 bedrijfsmiddelen uit 2025 geschrapt (tegenover 12 nieuwe toevoegingen), mede om het lagere MIA-budget van €135 mln te bewaken.",
            "clientSignals": [
                "\"Vorig jaar kregen we op onze zware laadpalen voor elektrische trucks nog MIA onder D 3721\" → Waarschuw direct: D 3721 is per 2026 geschrapt; verwijs de klant nu naar SPRILA-subsidie (€87,5 mln).",
                "\"We bouwen een nieuw kantoor volgens DGNB International, net als ons project uit 2024\" → Stop! Codes D 5227 en E 5228 (DGNB) zijn per 2026 vervallen; stuur bij naar BREEAM-NL, GPR Gebouw 4.5 of Circulair gebouw G 5200.",
                "\"Onze melkveehouder wil in 2026 een autonome mestverzamelrobot bestellen voor MIA\" → Leg de nuance uit: losse B 2213 is geschrapt, maar als onderdeel van huisvestingssysteem HA 1.38 (zoals Lely Sphere) kan hij wél onder F 2206!",
                "\"De koopovereenkomst voor onze asfaltcentrale of mechanische onkruidtrekker is al getekend op 19 december 2025\" → Goed nieuws! De besteldatum 2025 is leidend: dien nog vóór 19 maart 2026 in op het formulier Milieulijst 2025.",
                "\"We investeren in 2026 in precisiebemesting of een detectie-spuitmachine inclusief nieuwe trekker en tank\" → Let op de 2026-aanscherping op E 2322 en B 2324: de tank en het trekkende voertuig zijn uitgesloten, alleen de precisie-apparatuur telt mee.",
                "\"In 2024 hebben we fase 1 van ons duurzame gebouw onder de oude lijst gemeld en nu bestellen we fase 2\" → Gebruik overgangscode 5230 voor vervolginvesteringen uit 2023, 2024 of 2025, binnen het oude totaalplafond."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Overgangsregel Q4 2025 / Q1 2026",
                    "title": "Laatste kans op D 3721 en B 2213 bij december-orders",
                    "sector": "Transport & Agrarisch (25,8% Vpb)",
                    "investment": "€180.000 zware DC-laadinfra besteld op 22-12-2025 (oude code D 3721)",
                    "calculation": "Hoewel D 3721 per 01-01-2026 is vervallen, gold op de verplichtingendatum (22-12-2025) de Milieulijst 2025. Melding op 10-03-2026 (binnen 3 maanden) via het formulier 2025 geeft 36% MIA = €64.800 aftrek.",
                    "outcome": "€16.718 netto Vpb-voordeel veiliggesteld dankzij juiste toepassing van het jaarovergangsrecht, waar een 2026-order €0 MIA had opgeleverd."
                },
                {
                    "label": "Casus B — Herontwerp na schrapping & alternatief",
                    "title": "DGNB-kantoor en asfaltcentrale omzetten naar 2026-routes",
                    "sector": "Industrie / GWW (Vpb 25,8%)",
                    "investment": "€1.400.000 asfaltcentrale met 70% recyclaat (oude code F 1570 geschrapt)",
                    "calculation": "F 1570 verviel in 2026 door twijfel over standaard-meerkosten. Door een technische meerkosten- en milieuwinstrapportage op te stellen voor een generiek grondstofbesparend doelvoorschrift (of circulair verwerkingsmiddel uit Hfdst. 1) wordt alsnog een individuele toets aangevraagd op €450.000 meerkosten.",
                    "outcome": "Door tijdig om te schakelen vóór bestelling voorkomt het bedrijf een volledig gemiste claim en behoudt het kans op fiscale aftrek of DEI+ CE."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 (Kritiek)",
                    "title": "Blind werken met de 2025-brochure of oude offertesjablonen",
                    "risk": "Adviseurs die in januari–maart 2026 een oud offertesjabloon of 2025-lijst gebruiken, adviseren geschrapte codes zoals D 3721 (laadpalen), A 2375 (mulch) of A 2630 (horeca-bevochtiging) met 100% afwijzingsrisico.",
                    "recovery": "Check voor elke besteldatum in 2026 verplicht het actuele RVO-register en vergelijk tegen de lijst van 27 vervallen codes."
                },
                {
                    "rank": "#2 (Hoog)",
                    "title": "Verkeerd jaarformulier kiezen bij jaarwisseling-orders",
                    "risk": "Een investering besteld in november of december 2025 die in januari of februari 2026 wordt gemeld op het 2026-formulier wordt beoordeeld op basis van de 2026-eisen (en mogelijk afgewezen omdat de code verviel).",
                    "recovery": "Selecteer in Mijn RVO altijd het meldingsformulier dat hoort bij het kalenderjaar van de getekende koopovereenkomst."
                },
                {
                    "rank": "#3 (Operationeel)",
                    "title": "Vergeten dat verbonden alternatieve subsidies (SPRILA / AanZET) anders timen",
                    "risk": "Waar MIA achteraf binnen 3 maanden na opdracht gemeld wordt, eisen vervangende cashsubsidies zoals SPRILA of AanZET dat er vóór opdrachtverstrekking een aanvraag wordt ingediend!",
                    "recovery": "Zodra een techniek van de Milieulijst is afgevoerd richting een directe subsidie (zoals D 3721 naar SPRILA), moet de klant stoppen met bestellen tot de subsidieaanvraag is ingediend."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1: Peildatum Verplichting Bepalen",
                    "detail": "Controleer of de getekende opdracht in 2025 of in 2026 ligt; dit bepaalt onherroepelijk welke Milieulijst (2025 of 2026) van toepassing is."
                },
                {
                    "step": "Stap 2: Schrapping & Aanscherpingsscan",
                    "detail": "Toets of de gewenste code tot de 27 geschrapte middelen behoort of dat onderdelen (zoals trekker/tank bij E 2322/B 2324) zijn uitgesloten."
                },
                {
                    "step": "Stap 3: Alternatieve Route Kiezen",
                    "detail": "Wijs bij schrapping direct de juiste uitwijkmogelijkheid aan: SPRILA (laadinfra), F 2206 (mestrobot binnen HA 1.38), BREEAM/GPR 4.5 (i.p.v. DGNB) of generiek doelvoorschrift."
                },
                {
                    "step": "Stap 4: Vervolginvesteringen Borgen",
                    "detail": "Controleer bij meerjarige bouwprojecten of fase-investeringen onder code 5230 vallen en bewaak de 3-maanden meldingstermijn per nieuwe opdracht."
                }
            ],
            "nlBestPractice": "Stuur in december en januari proactief een 'Milieulijst-vervalalert' naar actieve klanten in vastgoed, transport en agro. Vaak levert het naar voren halen van één besteldatum vóór 31 december tienduizenden euro's aan MIA-voordeel op dat per 1 januari definitief verdwijnt.",
            "stackingLinks": [
                {
                    "label": "Herzie de basisregels en lettercodes A–G van MIA\\Vamil 2026",
                    "relation": "Vervolgstap",
                    "targetModuleId": 31
                },
                {
                    "label": "Bekijk vervangende route voor geschrapte laadpalen (D 3721 -> SPRILA)",
                    "relation": "Alternatief",
                    "targetModuleId": 38
                },
                {
                    "label": "Check welke agro-codes in 2026 wél zijn toegevoegd (MDV16 / E 2207)",
                    "relation": "Alternatief",
                    "targetModuleId": 42
                }
            ]
        },
        "scenes": [
            {
                "title": "1. Waarom verdwijnen 27 technieken in 2026?",
                "durationSec": 70,
                "citation": "Staatscourant Milieulijst 2026; RVO Wijzigingenoverzicht",
                "spokenText": "De Milieulijst wordt jaarlijks opgeschoond door het ministerie van Infrastructuur en Waterstaat. Per een januari tweeduizend zesentwintig zijn zevenentwintig bedrijfsmiddelen geschrapt, terwijl er slechts twaalf nieuwe technieken zijn bijgekomen. Dat heeft vier redenen: een techniek is inmiddels gangbaar op de markt, er is twijfel over voldoende meerkosten en milieuwinst, het gebruik is wettelijk verplicht geworden zoals walstroom, of een andere subsidie zoals SPRILA neemt de taak over.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Milieulijst 2026 in Cijfers: Schrappen vs. Vernieuwen",
                    "subheading": "Waarom 27 codes uit 2025 het veld ruimen per 1 januari 2026",
                    "items": [
                        {"label": "Vervallen codes", "value": "27 technieken", "note": "O.a. laadinfra, walstroom, DGNB, 11 agro-codes", "tone": "danger"},
                        {"label": "Nieuwe codes", "value": "12 technieken", "note": "O.a. e-funderingsmachine, biopropaan, A 5151", "tone": "success"},
                        {"label": "Hoofdreden 1", "value": "Gangbaar / Verplicht", "note": "Mestrobots, mechanisch onkruid, walstroom", "tone": "warning"},
                        {"label": "Hoofdreden 2", "value": "Overname regeling", "note": "D 3721 (zware laadpalen) verplaatst naar SPRILA", "tone": "primary"}
                    ],
                    "callout": "Minder budget (€135 mln) vertaalt zich direct in strengere schifting op innovatie."
                }
            },
            {
                "title": "2. Geschrapt in Mobiliteit, Maritiem & Gebouwde Omgeving",
                "durationSec": 75,
                "citation": "RVO Milieulijst 2026; Subvention Overzicht 27 vervallen codes",
                "spokenText": "De meest spraakmakende schrapping voor vastgoed en transport is code D drieduizend zevenhonderdeenentwintig: oplaadpunten voor elektrische zware voertuigen en mobiele werktuigen. RVO verwijst ondernemers hiervoor voortaan naar de cashsubsidie SPRILA. In de scheepvaart verdwijnen walstroomaansluitingen G drieduizend driehonderdnegentig en D drieduizend driehonderdvijfennegentig én fouling release systemen B drieduizend driehonderdtweeëndertig. In de utiliteitsbouw zijn de verouderde DGNB International-codes D vijfduizend tweehonderdzevenentwintig en E vijfduizend tweehonderdachtentwintig geschrapt.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Vervallen Codes Mobiliteit, Scheepvaart & Gebouwen",
                    "subheading": "Direct schakelen naar de juiste alternatieve regeling",
                    "items": [
                        {"label": "D 3721 Oplaadpunt zwaar", "value": "Vervallen per 2026", "note": "Uitwijk: SPRILA-subsidie (€87,5 mln) — let op: aanvragen vóór opdracht!", "tone": "danger"},
                        {"label": "G 3390 / D 3395 Walstroom", "value": "Vervallen per 2026", "note": "Gebruik van walstroom wordt veelal wettelijke norm", "tone": "warning"},
                        {"label": "B 3332 Fouling release", "value": "Vervallen per 2026", "note": "Te veel toepassing in particuliere pleziervaart", "tone": "neutral"},
                        {"label": "D 5227 / E 5228 DGNB Int.", "value": "Vervallen per 2026", "note": "Uitwijk: BREEAM-NL, GPR Gebouw 4.5 of G 5200 Circulair", "tone": "danger"}
                    ],
                    "callout": "Let op: bij verhuizing van MIA naar SPRILA verandert de volgorde (eerst aanvragen, dan bestellen)!"
                }
            },
            {
                "title": "3. Golf aan schrappingen in Landbouw, Industrie & Horeca",
                "durationSec": 75,
                "citation": "RVO Milieulijst 2026, Hfdst. 1, 2 & 4",
                "spokenText": "De grootste klap valt in de agrarische sector met elf geschrapte codes. Onder meer de autonome mestverzamelrobot B tweeduizend tweehonderddertien, het ruwvoermengsysteem A tweeduizend tweehonderdachttien, mulch-apparatuur, mechanische onkruidtrekkers en sojaboon-techniek verdwijnen als losse codes. Ook de asfaltcentrale F duizend vijfhonderdzeventig, de laserreiniger F duizend tweehonderdtwaalf, ozon-uv-luchtreiniging E vierduizend zeshonderdeenentachtig, magnetische koppelingen G vierduizend vijfhonderdtwintig en bevochtiging voor verswaren in de horeca A tweeduizend zeshonderddertig vervallen.",
                "slide": {
                    "type": "signals",
                    "heading": "Vervallen Agro-, Industrie- & Horecacodes 2026",
                    "subheading": "Welke 2025-investeringen staan niet meer op de lijst?",
                    "items": [
                        {"label": "Agro-schrappingen (11x)", "value": "B 2213, A 2218, B 2352, A 2375", "note": "Plus B 2209, F 2317, A 2353, A 2354, A 2360, B 2391, E 2832, A 2145", "tone": "warning"},
                        {"label": "Industrie & Grondstof", "value": "F 1570, F 1212, A 1281, F 1561", "note": "Plus F 1310 (uitvaartkist), F 1315 (absorptiekorrels)", "tone": "danger"},
                        {"label": "Klimaat, Lucht & Horeca", "value": "G 4520, E 4681, A 2630", "note": "Magnetische koppeling, ozon/uv-lucht, horeca-bevochtiging", "tone": "neutral"},
                        {"label": "Uitzondering mestrobot", "value": "F 2206 (HA 1.38)", "note": "Mestrobot blijft subsidiabel als onderdeel van gescheiden mest/urine", "tone": "success"}
                    ],
                    "callout": "Asfaltcentrale (F 1570) kan soms nog individueel via generiek doelvoorschrift (meerkosten aantonen)."
                }
            },
            {
                "title": "4. De overgangsregeling rond de jaarwisseling",
                "durationSec": 75,
                "citation": "Wet IB 2001 art. 3.42a; RVO Veelgestelde vragen MIA\\Vamil",
                "spokenText": "Wanneer mag je in tweeduizend zesentwintig toch nog een geschrapte code uit tweeduizend vijfentwintig melden? Het antwoord zit volledig in de verplichtingendatum. Tekende de ondernemer de koopovereenkomst uiterlijk op eenendertig december tweeduizend vijfentwintig, dan geldt de Milieulijst tweeduizend vijfentwintig, zelfs als de melding pas in januari, februari of maart tweeduizend zesentwintig bij RVO binnenkomt. Belangrijk: kies in Mijn RVO wél het aanvraagformulier van het besteljaar!",
                "slide": {
                    "type": "case-math",
                    "heading": "Jaarovergangsrecht: Besteldatum Bepaalt de Lijst",
                    "subheading": "Hoe een order in Q4 2025 toch in Q1 2026 goedgekeurd wordt",
                    "items": [
                        {"label": "Order t/m 31-12-2025", "value": "Milieulijst 2025", "note": "Binnen 3 mnd melden in 2026 via formulier 2025", "tone": "success"},
                        {"label": "Order vanaf 01-01-2026", "value": "Milieulijst 2026", "note": "Geschrapte 2025-codes zijn definitief uitgesloten", "tone": "danger"},
                        {"label": "Vervolginvestering bouw", "value": "Code 5230", "note": "Voor gebouwen gestart in 2023, 2024 of 2025 (eigen lijstregels)", "tone": "primary"},
                        {"label": "Voortbrengingskosten", "value": "Einde kalenderkwartaal", "note": "Zelf gemaakte uren/materialen uit Q4 2025 vóór 31-03-2026 melden", "tone": "warning"}
                    ],
                    "callout": "Offerte- of leveringsdatum telt nooit voor de jaarwisseling — alleen de getekende opdracht."
                }
            },
            {
                "title": "5. Verborgen valkuil: uitgeklede codes & uitsluitingen",
                "durationSec": 70,
                "citation": "RVO Milieulijst 2026 (E 2322, B 2324, D 2235)",
                "spokenText": "Sommige codes zijn niet volledig geschrapt, maar wel flink uitgekleed. Een klassieke valkuil in tweeduizend zesentwintig zijn de precisielandbouwcodes E tweeduizend driehonderdtweeëntwintig en B tweeduizend driehonderdvierentwintig. Voortaan zijn de tanks, trekkende en dragende voertuigen uitgesloten; alleen de sensoren en spuit- of bemestingsapparatuur zelf tellen mee. Bij pluimveestallen onder D tweeduizend tweehonderdvijfendertig stijgt de stofreductie-eis naar vijftig procent en vallen IPPC-bedrijven erbuiten.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Sluipende Valkuilen: Aangescherpte 2026-Codes",
                    "subheading": "Codes die op de lijst bleven maar flink zijn ingeperkt",
                    "items": [
                        {"label": "E 2322 & B 2324 Precisie", "value": "Trekker/tank eruit", "note": "Alleen sensor-/doseerapparatuur; chassis komt niet meer in aanmerking", "tone": "danger"},
                        {"label": "D 2235 Pluimvee stof", "value": "≥50% reductie + geen IPPC", "note": "Warmtewisselaars, luchtwassers en biofilters nu uitgesloten", "tone": "warning"},
                        {"label": "A 4210 Hoogspanning", "value": "Vanaf ≥146 kV", "note": "Laag-GWP schakelsystemen onder 146 kV vallen buiten de boot", "tone": "warning"}
                    ],
                    "callout": "Lees bij elke bestaande code altijd het kopje 'Gewijzigd ten opzichte van 2025' in RVO."
                }
            },
            {
                "title": "6. Adviesstrategie bij een geschrapte techniek",
                "durationSec": 70,
                "citation": "Subvention Adviesprotocol 2026",
                "spokenText": "Zie je als adviseur dat de beoogde techniek van je klant tussen de zevenentwintig schrappingen staat? Zeg dan niet zomaar dat er geen subsidie is, maar schakel direct door naar de vervangende route. Voor laadpalen is dat SPRILA, voor mechanische onkruidbestrijding op verharding check je het nieuwe hoogspanningsalternatief A vijfduizend honderdeenenvijftig, en voor circulaire installaties onderzoek je een doelvoorschrift of de DEI-plus regeling.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Beslisboom na Schrapping uit de Milieulijst",
                    "subheading": "Vier directe uitwijkroutes voor de Subvention-adviseur",
                    "items": [
                        {"label": "Route 1: Directe subsidie", "value": "SPRILA / AanZET / SSEB", "note": "Aanvragen vóór tekenen koopcontract i.p.v. achteraf melden", "tone": "primary"},
                        {"label": "Route 2: Nieuwe 2026-code", "value": "F 2206 / A 5151 / E 3422", "note": "Check of een modernere techniek op de 2026-lijst wél past", "tone": "success"},
                        {"label": "Route 3: Doelvoorschrift", "value": "Individuele toets", "note": "Onderbouw meerkosten + milieuwinst (o.a. na verval F 1570)", "tone": "warning"},
                        {"label": "Route 4: KIA of EIA", "value": "Fiscale fallback", "note": "Toets of Energie-investeringsaftrek (40%) of KIA (28%) toepasbaar is", "tone": "neutral"}
                    ],
                    "callout": "Een vervallen code is vaak het startpunt van een betere subsidieroute als je vóór bestelling checkt."
                }
            }
        ],
        "quiz": [
            {
                "question": "Hoeveel technieken zijn er per 1 januari 2026 van de Milieulijst geschrapt en hoeveel nieuwe bedrijfsmiddelen zijn toegevoegd?",
                "options": [
                    "12 technieken geschrapt en 27 nieuwe toegevoegd",
                    "27 technieken geschrapt en 12 nieuwe toegevoegd",
                    "20 technieken geschrapt en 20 nieuwe toegevoegd",
                    "35 technieken geschrapt en 5 nieuwe toegevoegd"
                ],
                "correct": 1,
                "explanation": "In 2026 zijn 27 bedrijfsmiddelen uit de Milieulijst 2025 vervallen en zijn er 12 nieuwe innovatieve technieken aan de Milieulijst 2026 toegevoegd.",
                "citation": "RVO Wijzigingen Milieulijst 2026; Subvention Analyse 2026"
            },
            {
                "question": "Waarom is code D 3721 (oplaadpunt voor elektrische zware voertuigen en mobiele werktuigen) per 2026 vervallen van de Milieulijst?",
                "options": [
                    "Omdat elektrische vrachtwagens niet langer worden gestimuleerd",
                    "Omdat de investering nu verplicht onder de EIA valt",
                    "Omdat de directe subsidieregeling SPRILA steun vanuit de MIA overbodig maakt",
                    "Omdat laadpunten voortaan alleen nog via gemeenten worden gefinancierd"
                ],
                "correct": 2,
                "explanation": "Code D 3721 is in 2026 geschrapt omdat bedrijven voor private laadinfrastructuur voor zware voertuigen en werktuigen gebruik kunnen maken van de SPRILA-subsidie.",
                "citation": "RVO Milieulijst 2026; Nextens Mobiliteit 2026"
            },
            {
                "question": "Een aannemer tekent op 28 december 2025 een koopovereenkomst voor een bedrijfsmiddel dat per 1 januari 2026 is geschrapt. De factuur volgt op 15 februari 2026. Wat moet je adviseren?",
                "options": [
                    "Geen MIA aanvragen, want de factuurdatum ligt in 2026",
                    "Wel aanvragen uiterlijk 28 maart 2026, maar gebruik het meldingsformulier en de eisen van Milieulijst 2025",
                    "Alleen Vamil toepassen omdat MIA bij een jaarwisseling vervalt",
                    "Een nieuwe koopovereenkomst tekenen in 2026 onder een andere omschrijving"
                ],
                "correct": 1,
                "explanation": "De bestel- of opdrachtdatum (28-12-2025) bepaalt welke Milieulijst geldt. Binnen 3 maanden na 28 december mag in 2026 nog gemeld worden op het 2025-formulier.",
                "citation": "RVO.nl/mia-vamil/milieulijst; Wet IB 2001 art. 3.42a"
            },
            {
                "question": "Welke bekende gebouwcertificering is per 2026 volledig van de Milieulijst verdwenen (codes D 5227 en E 5228)?",
                "options": [
                    "BREEAM-NL",
                    "GPR Gebouw 4.5",
                    "DGNB International",
                    "MPG / A2-methodiek"
                ],
                "correct": 2,
                "explanation": "De codes D 5227 en E 5228 voor gebouwen volgens DGNB International zijn per 2026 geschrapt wegens nul meldingen en verouderde systematiek. BREEAM-NL en GPR Gebouw 4.5 blijven wel bestaan.",
                "citation": "RVO Brochure Milieulijst 2026"
            },
            {
                "question": "Een melkveehouder wil in 2026 een autonome mestverzamelrobot aanschaffen. De losse code B 2213 is geschrapt. Wanneer kan hij toch nog MIA krijgen?",
                "options": [
                    "Nooit, alle mestrobots zijn verboden op de Milieulijst 2026",
                    "Als hij de robot bestelt via de EIA in plaats van MIA\\Vamil",
                    "Wanneer de robot aantoonbaar onderdeel is van een erkend systeem voor gescheiden opvang van mest en urine (HA 1.38) onder code F 2206",
                    "Alleen als hij minder dan 100 melkkoeien heeft"
                ],
                "correct": 2,
                "explanation": "Hoewel B 2213 als losse code verviel, blijven mestverzamelrobots die functioneren binnen het emissiearme huisvestingssysteem HA 1.38 (zoals Lely Sphere) meldbaar onder F 2206.",
                "citation": "RVO Milieulijst 2026 (B 2213 / F 2206)"
            },
            {
                "question": "Wat is in 2026 gewijzigd aan de agrarische precisiecodes E 2322 (bemesting) en B 2324 (detectiespuitmachine)?",
                "options": [
                    "De aftrekpercentages zijn verhoogd naar 45% MIA",
                    "Tanks, trekkende en dragende voertuigen zijn voortaan uitgesloten; alleen de precisie-apparatuur komt nog in aanmerking",
                    "Beide codes zijn alleen nog open voor biologische akkerbouwers",
                    "De 3-maanden termijn is verlengd naar 6 maanden"
                ],
                "correct": 1,
                "explanation": "In de Milieulijst 2026 zijn bij E 2322 en B 2324 tanks, trekkers en dragende voertuigen expliciet uitgesloten van het meldbare investeringsbedrag.",
                "citation": "RVO Milieulijst 2026, Hfdst. 2 (E 2322 / B 2324)"
            }
        ],
        "onePager": [
            {"title": "De 27-op-12 Schifting", "body": "Per 01-01-2026 zijn 27 oude codes vervallen (gangbaar, verplicht of dubbele subsidie) en 12 nieuwe innovaties toegevoegd."},
            {"title": "Overgangsregel Besteldatum", "body": "Tekende de klant uiterlijk 31-12-2025? Dan geldt Milieulijst 2025 (melden in Q1 2026 binnen 3 mnd via formulier 2025)."},
            {"title": "Mobiliteit & Infra Schrapping", "body": "D 3721 (zware laadinfra -> SPRILA), G 3390 & D 3395 (walstroom -> wettelijke norm) en B 3332 (fouling release) vervallen."},
            {"title": "Gebouwen: DGNB Eruit", "body": "D 5227 en E 5228 (DGNB International) verdwijnen. Focus op BREEAM-NL, GPR Gebouw (strikt versie 4.5) en Circulair G 5200/5202."},
            {"title": "Agro: 11 Codes Vervallen", "body": "O.a. B 2213 (losse mestrobot -> zie F 2206 bij HA 1.38), A 2218 (ruwvoermengwagen), B 2352 (onkruidtrekker) en A 2375 (mulch)."},
            {"title": "Industrie & Horeca Schrapping", "body": "F 1570 (asfaltcentrale), F 1212 (laser), A 1281 (ontinkten), G 4520 (koppeling), E 4681 (ozon/uv) en A 2630 (bevochtiging) vervallen."},
            {"title": "Uitgeklede Codes 2026", "body": "E 2322/B 2324 (geen trekker/tank meer), D 2235 (≥50% stofreductie, geen IPPC), A 4210 (laag-GWP nu pas vanaf ≥146 kV)."},
            {"title": "Nieuwe Kansen in 2026", "body": "Kijk naar E 3422 (e-funderingsmachine), F 4317 (biopropaan-aggregaat), A 5151 (hoogspanning onkruid) en D 2654 (CO2-vervloeiing)."}
        ]
    },
    {
        "id": 33,
        "code": "Module 33",
        "scheme": "MIA\\Vamil",
        "track": "Basis, Lijstwijzigingen & Fiscale Keuze",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Keuzemodel EIA vs. MIA\\Vamil: Netto Contante Waarde & Liquiditeit Vergelijken",
        "durationSec": 465,
        "durationLabel": "7:45",
        "estManualReadMin": 68,
        "teams": ["Alle teams", "Vastgoed", "Industrie", "Agrarisch", "IT"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Samenloopregels EIA / MIA\\Vamil 2026; Wet IB 2001 art. 3.42 & 3.42a; Belastingdienst 2026",
        "legalBasis": "Wet IB 2001 art. 3.42 (EIA) en art. 3.42a (MIA) en art. 3.31 (Vamil); Aanwijzingsregeling willekeurige afschrijving en investeringsaftrek milieu-investeringen 2009 art. 2a",
        "context": {
            "policyWhy": "Steeds meer duurzame investeringen — zoals duurzame gebouwen, warmte-installaties of mobiele accu's — raken zowel aan energiebesparing (EIA, 40% aftrek) als aan bredere milieukwaliteit of circulariteit (MIA 27%/36%/45% + eventueel 75% Vamil). De wetgever verbiedt dubbele investeringsaftrek over dezelfde kosten (Wet IB 2001 art. 3.42a). Omdat een eenmaal ingediende RVO-melding de keuze definitief vastlegt, is een zuivere Netto Contante Waarde (NCW)-vergelijking vóór melding cruciaal om tienduizenden euro's verschil niet te laten liggen.",
            "clientSignals": [
                "\"Laten we dit gebouw zowel voor 40% EIA als voor 36% MIA aanmelden, dan hebben we 76% aftrek!\" → Blokkeer direct: EIA en MIA zijn op dezelfde investeringskosten wettelijk uitgesloten.",
                "\"We hebben gisteren al een MIA-melding van 27% ingediend, maar EIA 40% is achteraf gunstiger\" → Waarschuw: na een RVO-melding is wisselen tussen MIA en EIA voor hetzelfde bedrijfsmiddel in principe uitgesloten; toets alleen intrekking zolang de 3-maanden termijn niet verlopen is of advies RVO.",
                "\"EIA is 40% en MIA op deze techniek is 36%, dus EIA wint altijd\" → Foutief zonder Vamil-check! Een A-code (36% MIA + 75% Vamil) verslaat bij een hoge financieringsrente (6%) vaak de 40% EIA op Netto Contante Waarde.",
                "\"Onze klant maakt pas over twee jaar winst of heeft een liquiditeitstekort bij hoge rente\" → Toon de kracht van 75% Vamil vs. geen Vamil bij EIA: rentebesparing + kasstroomversnelling.",
                "\"Kunnen we de zonnepanelen of warmtepomp apart in de EIA zetten naast een BREEAM-gebouw in de MIA?\" → Ja! Duurzame energieopwekking/procesinstallaties kunnen als aparte bedrijfsmiddelen buiten de MIA-grondslag worden gelaten en in EIA/ISDE/SDE++ gaan.",
                "\"De akkerbouwer heeft een mobiele batterijcontainer van 45 kVA besteld en denkt aan MIA 4316\" → Let op de vermogensgrens: t/m 30 kVA geldt MIA 4316, maar >30 kVA valt onder EIA 270406 (40% aftrek)!"
            ],
            "practiceCases": [
                {
                    "label": "Casus A — A-code (36% MIA + 75% Vamil) vs. 40% EIA",
                    "title": "NCW-duel bij een investering van €500.000 (10 jaar afschrijving, 6% WACC)",
                    "sector": "Industrie (Vpb-tarief 25,8%)",
                    "investment": "€500.000 voor procesinstallatie die zowel onder EIA (40%) als code A (36% MIA + 75% Vamil) te kwalificeren valt",
                    "calculation": "Route EIA: 40% × €500.000 × 25,8% = €51.600 (10,32%) permanent Vpb-voordeel; afschrijving blijft €50.000/jr. Route MIA A-code: 36% × €500.000 × 25,8% = €46.440 (9,29%) permanent + 75% Vamil (€375.000 in jaar 1 i.p.v. €50.000) geeft €83.850 uitgestelde Vpb in jaar 1 die geleidelijk in jaren 2–8 terugkomt; bij 6% discontovoet is de NCW van het Vamil-uitstel ca. €14.200.",
                    "outcome": "EIA NCW = €51.600 vs. MIA\\Vamil A-code NCW = €60.640. Ondanks het lagere aftrekpercentage (36% vs. 40%) wint MIA\\Vamil met +€9.040 netto contant voordeel!"
                },
                {
                    "label": "Casus B — Legale splitsing op één bedrijfsgebouw",
                    "title": "Utiliteitsbouw: €3,2 mln MIA-schil + €800k EIA-installaties",
                    "sector": "Vastgoedontwikkeling (Vpb-tarief 25,8%)",
                    "investment": "€4.000.000 totaal (excl. grond), waarvan €800.000 specifieke energiebesparende installaties op Energielijst",
                    "calculation": "Zonder splitsing onder D-code (36% MIA op het hele pand, vaak gemaximeerd/verrekend) vs. gesplitst: €3.200.000 bouwkundige/gebouwgebonden MIA-kosten (bijv. 27% BREEAM E-code = €864.000 aftrek -> €222.912 Vpb) + €800.000 aparte energie-opwekkers/-opslag onder EIA 40% (€320.000 aftrek -> €82.560 Vpb).",
                    "outcome": "Gecombineerd €305.472 Vpb-voordeel (€30.960 meer dan alles in de 27% MIA zetten), mits de EIA-onderdelen strikt buiten de MIA-meldingsgrondslag blijven!"
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 (Kritiek)",
                    "title": "Dezelfde investeringskosten dubbel melden voor EIA en MIA",
                    "risk": "Wie dezelfde factuur of hetzelfde bedrijfsmiddel zowel onder een EIA-code als onder een MIA-code indient, overtreedt art. 3.42a Wet IB 2001. RVO en Belastingdienst corrigeren beide of trekken de verklaring in.",
                    "recovery": "Maak vóór elke melding een harde kostensplitsing op factuur- en contractregel-niveau en documenteer waarom geen overlap bestaat."
                },
                {
                    "rank": "#2 (Hoog)",
                    "title": "Alleen op het hoogste aftrekpercentage kiezen (40% vs. 36%)",
                    "risk": "Adviseurs kiezen blind voor 40% EIA boven 36% MIA (A-code) en negeren de waarde van 75% Vamil bij een hoge rentevoet (5%–7%) of een lange fiscale afschrijvingsduur (10–20 jaar).",
                    "recovery": "Draai bij elke keuze tussen EIA en MIA een NCW-model met de daadwerkelijke WACC/financieringsrente en fiscale afschrijvingstermijn van de klant."
                },
                {
                    "rank": "#3 (Fiscaal)",
                    "title": "Wisselen tussen EIA en MIA na een RVO-melding proberen",
                    "risk": "Na het indienen van de melding ligt de keuze fiscaal in beginsel vast; een verzoek om achteraf over te stappen wordt door RVO vrijwel altijd afgewezen als de termijn verstreken is of de beoordeling is afgerond.",
                    "recovery": "Rond de volledige NCW- en splitsingsanalyse altijd af voordat de knop 'Indienen' in Mijn RVO wordt ingedrukt."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1: Kwalificatie Beide Lijsten",
                    "detail": "Toets het bedrijfsmiddel gelijktijdig tegen de Energielijst 2026 (EIA 40%) en Milieulijst 2026 (MIA 27/36/45% + evt. Vamil) inclusief mogelijke m²- of kVA-grenzen."
                },
                {
                    "step": "Stap 2: Splitsingspotentieel Onderzoeken",
                    "detail": "Bepaal of het project één onsplitsbaar bedrijfsmiddel is of bestaat uit aparte functionele middelen (zoals een duurzaam pand naast losse energieopslag/PV)."
                },
                {
                    "step": "Stap 3: NCW- & Liquiditeitssimulatie",
                    "detail": "Reken voor Vpb (19%/25,8%) of IB (tot 49,5%) de netto contante waarde uit inclusief 75% Vamil, de afschrijvingstermijn, financieringsrente en winstprognose."
                },
                {
                    "step": "Stap 4: Onomkeerbare Beslissing Vastleggen",
                    "detail": "Laat de klant of controller schriftelijk tekenen voor de gekozen route (EIA of MIA\\Vamil) voordat de definitieve RVO-melding wordt ingediend."
                }
            ],
            "nlBestPractice": "Stel voor elke klant met een investering >€100.000 die raakt aan zowel energie als milieu een 1-pagina 'EIA vs. MIA\\Vamil Keuzematrix' op waarin directe belastingbesparing, Vamil-liquiditeitswaarde en eventuele EIA/MIA-splitsing naast elkaar staan.",
            "stackingLinks": [
                {
                    "label": "Bekijk de specifieke afweging Circulaire Utiliteitsbouw vs. EIA 210000",
                    "relation": "Vervolgstap",
                    "targetModuleId": 35
                },
                {
                    "label": "Verdiep in Vamil 75% willekeurig afschrijven, schijfplanning & NCW",
                    "relation": "Combineren",
                    "targetModuleId": 45
                },
                {
                    "label": "Check accu-grens tussen MIA 4316 (≤30 kVA) en EIA 260101 / 270406",
                    "relation": "Alternatief",
                    "targetModuleId": 23
                }
            ]
        },
        "scenes": [
            {
                "title": "1. De hoofdregel: één keuze per bedrijfsmiddel",
                "durationSec": 75,
                "citation": "Wet IB 2001 art. 3.42a; RVO Voorwaarden EIA & MIA\\Vamil 2026",
                "spokenText": "Veel ondernemers hopen dat ze een extra schone én energiezuinige investering dubbel kunnen opvoeren: veertig procent EIA plus vijfenveertig procent MIA. Helaas steekt de wet daar een harde stok voor. Op exact dezelfde investeringskosten mag je nooit zowel EIA als MIA toepassen. Omdat je die keuze vastlegt bij de RVO-melding, moet jij als adviseur vóór de aanvraag onomstotelijk bepalen welke regeling financieel wint.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "EIA vs. MIA\\Vamil 2026: De Directe Confrontatie",
                    "subheading": "Waarom vooraf rekenen duizenden euro's verschil maakt",
                    "items": [
                        {"label": "EIA-aftrek 2026", "value": "40% permanent", "note": "10,32% netto (25,8% Vpb); géén Vamil", "tone": "primary"},
                        {"label": "MIA F-code", "value": "45% + 75% Vamil", "note": "Altijd beter dan EIA (>14% netto)", "tone": "success"},
                        {"label": "MIA A-code", "value": "36% + 75% Vamil", "note": "Vaak beter dan EIA bij lange afschrijving/hoge rente", "tone": "warning"},
                        {"label": "MIA D- / E-code", "value": "36% / 27% (geen Vamil)", "note": "EIA (40%) wint bijna altijd qua direct voordeel", "tone": "danger"}
                    ],
                    "callout": "Dubbele aftrek (EIA + MIA) op dezelfde euro's is wettelijk verboden."
                }
            },
            {
                "title": "2. Wanneer verslaat 36% MIA + 75% Vamil de 40% EIA?",
                "durationSec": 85,
                "citation": "Subvention NCW-rekenmethodiek 2026; Wet IB 2001 art. 3.31",
                "spokenText": "Op het eerste gezicht lijkt veertig procent EIA altijd gunstiger dan een A-code met zesendertig procent MIA. Toch verliest EIA dat duel vaak zodra de investering in tien tot vijftien jaar wordt afgeschreven en de ondernemer tegen vijf tot zeven procent rente financiert. De vier procentpunt lagere MIA kost één procentpunt permanent voordeel, maar vijfenzeventig procent Vamil levert onmiddellijk forse liquiditeit op die op netto contante waarde tweeënhalf tot drie procent extra waard is.",
                "slide": {
                    "type": "case-math",
                    "heading": "NCW-Vergelijking: €500.000 over 10 Jaar (6% WACC)",
                    "subheading": "EIA (40%) versus MIA Code A (36% + 75% Vamil) bij 25,8% Vpb",
                    "items": [
                        {"label": "EIA Permanente Besparing", "value": "€51.600 (10,32%)", "note": "€200.000 extra aftrek; standaard €50k/jr afschrijving", "tone": "primary"},
                        {"label": "MIA A-code Permanent", "value": "€46.440 (9,29%)", "note": "€180.000 extra aftrek (-€5.160 t.o.v. EIA)", "tone": "warning"},
                        {"label": "Vamil Rente-/NCW-winst", "value": "+€14.200 (2,84%)", "note": "€325.000 extra afschrijving jaar 1 (6% WACC, 10 jr)", "tone": "success"},
                        {"label": "Eindstand NCW", "value": "+€9.040 voor MIA", "note": "MIA\\Vamil A-code = €60.640 vs. EIA = €51.600", "tone": "success"}
                    ],
                    "callout": "Hoe langer de reguliere afschrijvingsduur en hoe hoger de rente, hoe sterker Vamil wint."
                }
            },
            {
                "title": "3. De uitzondering: EIA + Vamil bij dubbele plaatsing",
                "durationSec": 75,
                "citation": "RVO Voorwaarden MIA\\Vamil (Samenloop EIA)",
                "spokenText": "Een subtiele regel die zelfs ervaren fiscalisten nog weleens missen: RVO staat toe dat je op een bedrijfsmiddel wél vijfenzeventig procent Vamil benut náást de EIA, mits die exacte techniek ook op de Milieulijst staat met een Vamil-code. Wat niet mag is MIA naast EIA. Bovendien geldt vaak een technische grens die bepaalt waar je terechtkomt: een verplaatsbare accu tot dertig kVA hoort in MIA-code vierduizend driehonderdzestien, daarboven moet je naar EIA.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Afbakening & Subtiele Combinatieregels 2026",
                    "subheading": "Waar scheiden de wegen tussen Energielijst en Milieulijst?",
                    "items": [
                        {"label": "MIA + EIA op zelfde euro", "value": "Verboden", "note": "Artikel 3.42a Wet IB sluit cumulatie van EIA en MIA uit", "tone": "danger"},
                        {"label": "EIA + Vamil (zonder MIA)", "value": "Onder voorwaarden", "note": "Alleen als middel ook op Milieulijst staat met Vamil-aanduiding", "tone": "warning"},
                        {"label": "Accu ≤30 kVA vs. >30 kVA", "value": "MIA 4316 vs. EIA 270406", "note": "Kleine verplaatsbare accu = MIA; grote containeraccu = EIA", "tone": "primary"},
                        {"label": "Wisselen na RVO-melding", "value": "Niet toegestaan", "note": "Keuze is in beginsel onomkeerbaar zodra aanvraag is ingediend", "tone": "danger"}
                    ],
                    "callout": "Technische grenswaarden (kVA, kWth, m²) bepalen vaak vanzelf welk loket geldt."
                }
            },
            {
                "title": "4. Legaal splitsen: hoe pak je beide regelingen op één project?",
                "durationSec": 80,
                "citation": "BREEAM-NL Subsidiekansen 2026; RVO Milieulijst Hfdst. 5",
                "spokenText": "Kun je bij een groot vastgoed- of fabrieksproject dan nooit beide regelingen inzetten? Zeker wel, maar niet op dezelfde euro's! Je moet juridisch en administratief splitsen naar afzonderlijke bedrijfsmiddelen. Bij een duurzaam bedrijfspand laat je bijvoorbeeld zonnepanelen, energieopslag of specifieke procesinstallaties expliciet buiten de MIA-melding en meld je die los voor de EIA, terwijl de bouwkundige werken in de MIA gaan. Check wel altijd de uitsluitingen per gebouwcode.",
                "slide": {
                    "type": "signals",
                    "heading": "Strategisch Splitsen over Afzonderlijke Bedrijfsmiddelen",
                    "subheading": "Elke euro mag maar één keer mee, maar een project heeft meerdere componenten",
                    "items": [
                        {"label": "Bouwkundige schil / groen", "value": "MIA (27%–45%)", "note": "BREEAM/GPR of Circulair (exclusief opwek-installaties)", "tone": "success"},
                        {"label": "Losse opwek / opslag", "value": "EIA (40%) of SDE++/ISDE", "note": "Bijv. batterij 260101 of proceswarmtepomp apart factureren", "tone": "primary"},
                        {"label": "Procesmachines vs. Hal", "value": "Aparte RVO-meldingen", "note": "Procesgebonden installaties vallen toch buiten gebouw-MIA", "tone": "success"},
                        {"label": "Dubbeltelling voorkomen", "value": "Exacte factuursplitsing", "note": "Totale grondslag EIA + MIA <= totale investering (excl. grond)", "tone": "warning"}
                    ],
                    "callout": "Procesgebonden installaties mogen toch al niet in de gebouw-MIA: meld ze altijd apart in EIA!"
                }
            },
            {
                "title": "5. Winstpositie, Vpb-schijf en verliesrisico meewegen",
                "durationSec": 75,
                "citation": "Wet Vpb 1969 art. 22; Belastingplan 2026",
                "spokenText": "Een pure NCW-berekening op het toptarief van vijfentwintig komma acht procent kan misleidend zijn voor het MKB. De eerste tweehonderdduizend euro winst in een BV wordt immers belast tegen negentien procent. Als vijfenzeventig procent Vamil in jaar één jouw winst zover drukt dat de aftrek in de negentienprocentsschijf of zelfs in een verliespositie valt, verdampt een deel van je belastingvoordeel. Soms wint directe veertig procent EIA dan alsnog.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Fiscale Keuzevalkuilen in de Praktijk",
                    "subheading": "Wanneer papieren NCW-voordeel in de aangifte verdampt",
                    "items": [
                        {"label": "Schijferosie (25,8% -> 19%)", "value": "-6,8% belastingwaarde", "note": "Overmatige aftrek in één jaar duwt winst onder €200.000-grens", "tone": "warning"},
                        {"label": "Wisseling van gedachten", "value": "Blokkade achteraf", "note": "Na toekenning/melding overstappen van MIA naar EIA lukt vrijwel nooit", "tone": "danger"},
                        {"label": "Te korte afschrijvingsduur", "value": "Vamil-effect daalt", "note": "Bij 5 jaar lineair is 20%/jr al hoog; winst uit 75% Vamil is kleiner", "tone": "neutral"}
                    ],
                    "callout": "Stem je keuze altijd af op de meerjaren-winstprognose van de klantcontroller."
                }
            },
            {
                "title": "6. Beslisprotocol voor de adviseur",
                "durationSec": 75,
                "citation": "Subvention Fiscale Beslisboom 2026",
                "spokenText": "Vat de keuze voor je klant samen in vier heldere stappen. Check allereerst of er een harde afbakening geldt op vermogen of techniek. Reken bij overlap een eerlijke NCW-vergelijking uit met de werkelijke rente, afschrijvingstermijn en belastingschijf. Onderzoek daarna of aparte onderdelen buiten de MIA gelaten kunnen worden voor EIA. Leg het advies tot slot schriftelijk vast vóórdat je de RVO-melding indient.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Beslisprotocol EIA vs. MIA\\Vamil",
                    "subheading": "Nooit meer op buikgevoel kiezen tussen twee fiscale loketten",
                    "items": [
                        {"label": "1. Overlapcheck", "value": "Energielijst + Milieulijst", "note": "Toets op kVA-grenzen, code-eisen en definitie bedrijfsmiddel", "tone": "primary"},
                        {"label": "2. Splitsingstoets", "value": "Componenten scheiden", "note": "Haal losse proces-/energieopwek-assets uit de MIA-grondslag", "tone": "success"},
                        {"label": "3. NCW-model", "value": "Rente × Looptijd × Tarief", "note": "Vergelijk 40% EIA met MIA 27/36/45% + contante waarde 75% Vamil", "tone": "warning"},
                        {"label": "4. Klantakkoord", "value": "Sign-off vóór melding", "note": "Keuze is na indienen onomkeerbaar — eerst akkoord, dan Mijn RVO", "tone": "primary"}
                    ],
                    "callout": "Eén uur rekenen vóór bestelling voorkomt jarenlange spijt over een gemiste aftrekpost."
                }
            }
        ],
        "quiz": [
            {
                "question": "Waarom kan een bedrijfsmiddel onder MIA code A (36% MIA + 75% Vamil) op Netto Contante Waarde voordeliger zijn dan 40% EIA?",
                "options": [
                    "Omdat de Vamil 75% extra aftrek bovenop de winst geeft naast de normale afschrijving",
                    "Omdat het liquiditeits- en rentevoordeel van 75% vervroegd afschrijven bij een lange afschrijfduur en hogere rente groter kan zijn dan de 4 procentpunt lagere aftrek",
                    "Omdat 36% MIA gecombineerd mag worden met 40% EIA op hetzelfde middel",
                    "Omdat MIA niet meetelt in het maximumplafond van de Belastingdienst"
                ],
                "correct": 1,
                "explanation": "Vamil levert geen extra aftrek op over de looptijd, maar haalt 75% afschrijving naar voren. Bij 10+ jaar afschrijving en ca. 5–7% rente is de contante waarde van dit belastinguitstel groter dan het 4%-verschil in permanente aftrek.",
                "citation": "Subvention NCW-analyse 2026; Wet IB 2001 art. 3.31"
            },
            {
                "question": "Een ondernemer meldt een installatie op maandag onder MIA code E (27%) en ziet op vrijdag dat EIA (40%) toch mogelijk was. Wat is de hoofdregel van RVO?",
                "options": [
                    "Hij kan binnen 6 maanden nog gratis switchen naar EIA",
                    "De Belastingdienst kiest automatisch het hoogste percentage bij de aanslag",
                    "De keuze is in beginsel onomkeerbaar zodra een RVO-melding is ingediend; achteraf wisselen tussen MIA en EIA is niet toegestaan",
                    "Hij mag de resterende 13% alsnog bijmelden onder EIA"
                ],
                "correct": 2,
                "explanation": "Eenmaal gemeld bij RVO ligt de keuze tussen EIA en MIA vast. RVO en Belastingdienst staan geen swap achteraf toe.",
                "citation": "RVO Handleiding EIA / MIA\\Vamil 2026"
            },
            {
                "question": "Een bouwbedrijf koopt een verplaatsbare batterij voor de bouwplaats ter vervanging van een dieselaggregaat. Welke grens bepaalt of MIA (code 4316) of EIA (code 270406) van toepassing is?",
                "options": [
                    "Een investeringsbedrag van €50.000",
                    "Een batterijcapaciteit van 100 kWh",
                    "Een vermogen van 30 kVA (tot en met 30 kVA is MIA 4316; daarboven geldt EIA 270406)",
                    "Het gewicht van de container boven 2.500 kg"
                ],
                "correct": 2,
                "explanation": "Milieulijst-code 4316 geldt expliciet voor verplaatsbare accupakketten van 2 tot en met 30 kVA; boven de 30 kVA verwijst RVO naar EIA-code 270406.",
                "citation": "RVO Milieulijst 2026, code 4316 toelichting"
            },
            {
                "question": "Hoe kan een vastgoedinvesteerder bij een nieuw duurzaam bedrijfspand van €4 miljoen legaal zowel MIA als EIA benutten?",
                "options": [
                    "Door het hele gebouw van €4 miljoen voor zowel EIA als MIA aan te melden",
                    "Door de investering administratief en technisch te splitsen: duurzame bouwschil in de MIA en losse, kwalificerende energie-opwekkings-/procesinstallaties buiten de MIA-grondslag onder EIA",
                    "Door eerst MIA te melden en in jaar twee EIA aan te vragen over dezelfde facturen",
                    "Door de helft van de facturen op naam van de werk-BV en de helft op de holding te zetten"
                ],
                "correct": 1,
                "explanation": "Splitsen over afzonderlijke bedrijfsmiddelen (zonder dubbeltelling van dezelfde kosten) is toegestaan; duurzame energieopwekking/procesinstallaties mogen niet mee in de MIA-gebouwaftrek en kunnen apart in EIA/ISDE/SDE++.",
                "citation": "RVO Milieulijst 2026 (5215–5221); BREEAM-NL Subsidiekansen 2026"
            },
            {
                "question": "Wanneer neemt het voordeel van 75% Vamil (en daarmee de aantrekkelijkheid van MIA\\Vamil ten opzichte van EIA) sterk af?",
                "options": [
                    "Wanneer de marktrente hoog is (bijv. 7%)",
                    "Wanneer de reguliere afschrijvingsduur 20 jaar bedraagt",
                    "Wanneer de ondernemer structureel verlies maakt of door Vamil in de lagere 19% Vpb-schijf zakt terwijl later 25,8% Vpb geldt",
                    "Wanneer het een F-code met 45% MIA betreft"
                ],
                "correct": 2,
                "explanation": "Te agressief willekeurig afschrijven in een jaar met weinig winst (19%-schijf of verlies) kan fiscaal tariefnadeel opleveren ten opzichte van jaren waarin het toptarief van 25,8% Vpb wordt betaald.",
                "citation": "Wet Vpb 1969 art. 22; Subvention Fiscale Adviespraktijk"
            },
            {
                "question": "Wat zegt RVO over de combinatie van EIA en Vamil op één en hetzelfde bedrijfsmiddel?",
                "options": [
                    "EIA en Vamil mogen nooit op hetzelfde bedrijfsmiddel worden toegepast",
                    "Wie EIA krijgt mag geen MIA over die kosten toepassen, maar kan onder voorwaarden nog wel Vamil claimen als het middel ook met Vamil op de Milieulijst staat",
                    "EIA geeft automatisch recht op 75% Vamil zonder melding",
                    "Alleen bij zonnepanelen mag EIA + Vamil worden gecombineerd"
                ],
                "correct": 1,
                "explanation": "Volgens RVO sluit EIA wel MIA uit op dezelfde investeringskosten, maar niet per definitie Vamil — mits het bedrijfsmiddel zelfstandig voldoet aan een code met Vamil op de Milieulijst.",
                "citation": "RVO.nl/subsidies-financiering/mia-vamil/ondernemers/voorwaarden"
            }
        ],
        "onePager": [
            {"title": "De Keuzewet (Art. 3.42a)", "body": "Op dezelfde investeringskosten mag je nooit EIA (40%) én MIA (27/36/45%) stapelen. Kies bewust vóór de RVO-melding."},
            {"title": "EIA vs. MIA-Schijven", "body": "F-code (45% + Vamil) verslaat EIA altijd. E-code (27%) verliest altijd van EIA. Bij A-code (36% + Vamil) beslist de NCW."},
            {"title": "De Vamil-Hefboom", "body": "Hoe langer de afschrijfduur (10–20 jr) en hoe hoger de rente (5–7%), hoe meer 75% Vamil het 4%-verschil met EIA goedmaakt."},
            {"title": "Onomkeerbare Melding", "body": "Na het indienen van de RVO-melding is achteraf wisselen tussen EIA en MIA in beginsel geblokkeerd."},
            {"title": "Legaal Splitsen per Project", "body": "Laat losse energieopwekkers of procesinstallaties uit de MIA-gebouwmelding en claim daar apart EIA/ISDE/SDE++ voor."},
            {"title": "Vermogensgrenzen (bijv. Accu)", "body": "Verplaatsbare accu ≤30 kVA hoort bij MIA code 4316; >30 kVA valt onder EIA code 270406."},
            {"title": "Tarief- & Schijfbewaking", "body": "Voorkom dat vervroegde Vamil-afschrijving je winst van de 25,8%-schijf naar de 19%-schijf of in een verlies drukt."},
            {"title": "EIA + Vamil Uitzondering", "body": "MIA naast EIA mag niet, maar als een middel op beide lijsten staat kan naast EIA soms wel Vamil (mits tijdig gemeld)."}
        ]
    }
])

MODULES.extend([
    {
        "id": 34,
        "code": "Module 34",
        "scheme": "MIA\\Vamil",
        "track": "Duurzaam & Circulair Bouwen",
        "level": "Basis",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Circulair & Biobased Bouwen: Gebouwcertificaten (BREEAM-NL, GPR, MPG & Paris Proof)",
        "durationSec": 480,
        "durationLabel": "8:00",
        "estManualReadMin": 58,
        "teams": ["Alle teams", "Vastgoed", "Wonen", "Industrie"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Handreiking Circulaire Gebouwen Milieulijst 2026; RVO codes G 5200, G 5202, D 5215, E 5216, D 5221; DGBC Subsidiekansen 2026",
        "legalBasis": "Wet IB 2001 art. 3.42a; Aanwijzingsregeling 2009 bijlage Milieulijst 2026 Hfdst. 5 (codes 5200–5230); Omgevingsregeling (Bepalingsmethode MPG 1.2 / EN15804:A2); AGVV (EU 651/2014)",
        "context": {
            "policyWhy": "De bouwsector is verantwoordelijk voor circa een derde van het Nederlandse grondstoffenverbruik en CO2-uitstoot. Daarom stuurt Hoofdstuk 5 van de Milieulijst 2026 vastgoedeigenaren en ontwikkelaars richting integrale duurzaamheids- en circulariteitscertificaten: BREEAM-NL, GPR Gebouw (strikt versie 4.5 in 2026) en Circulaire Gebouwen (G 5200 / G 5202). Per 2026 gelden verplichte A2-data voor de MilieuPrestatie Gebouwen (19 milieu-impactcategorieën), is de Losmaakbaarheidsindex (55%) verankerd, is DGNB geschrapt en stijgt het maximale industrie-BVO naar 7.000 m².",
            "clientSignals": [
                "\"We bouwen een nieuwe loods van 6.500 m² in CLT-hout en willen MIA aanvragen\" → Topnieuws 2026! Het maximale BVO voor industriefuncties bij BREEAM/GPR is verhoogd van 5.000 m² naar 7.000 m², én biobased hout scoort sterk op G 5200.",
                "\"Onze architect heeft vorig jaar nog een GPR-berekening in versie 4.3 gemaakt voor dit kantoor\" → Ingrijpen! Voor Milieulijst 2026 is uitsluitend GPR Gebouw versie 4.5 van Stichting W/E geldig.",
                "\"We leveren dit jaar een circulair distributiecentrum op met een MPG van €0,85 op basis van A1-data\" → Check direct! Voor 2026 geldt set-A2 (EN15804:A2) én voor een industriefunctie onder G 5200 is het maximum €0,60/m² bvo/jr!",
                "\"Ons kantoor krijgt BREEAM Very Good — kunnen we de zonnepanelen en groendak ook los melden?\" → Pas op: een groendak (F 5300) of biodivers terrein (F 5102) mag in 2026 niet meer los gemeld worden naast een gebouwmelding 5200–5230, en energieopwekking valt erbuiten.",
                "\"De aannemer is vorige maand gestart met de bouw, dus het BREEAM-ontwerpassessment regelen we bij oplevering wel\" → Fatale fout in wording! Het gevalideerde ontwerpassessment moet binnen 3 maanden na de RVO-meldingsdatum binnen zijn.",
                "\"We overwegen DGNB International voor ons nieuwe logistieke pand\" → Direct bijsturen: codes D 5227 en E 5228 (DGNB) zijn per 2026 geschrapt van de Milieulijst."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Circulair Utiliteitsgebouw (G 5200)",
                    "title": "Houtbouw (CLT) kantoorpand van 2.500 m² BVO met 55% losmaakbaarheid",
                    "sector": "Vastgoed / Zakelijke dienstverlening (Vpb 25,8%)",
                    "investment": "€4.500.000 totale bouwsom (excl. grond), waarvan €3.600.000 referentiegebouw (B) en €450.000 proces-/opwekinstallaties buiten MIA",
                    "calculation": "Onder G 5200 geldt de AGVV-meerkostenformule: in aanmerking komende kosten = A (€4.050.000) - 105% × B (€3.600.000) = €4.050.000 - €3.780.000 = €270.000 meerkosten; max steun middelgroot MKB 40% (€108.000). Alternatief via BREEAM-NL Excellent (D 5215, 36% MIA over m²-plafond op gehele bouwkundige investering): €3.200.000 kwalificerende bouwsom × 36% = €1.152.000 aftrek -> €297.216 Vpb-besparing.",
                    "outcome": "Door G 5200 (AGVV-meerkostenbeperking) en BREEAM-NL D 5215 naast elkaar door te rekenen vóór de opdracht, kiest de belegger voor D 5215 en voorkomt €189.216 minder fiscaal voordeel."
                },
                {
                    "label": "Casus B — GPR Gebouw 4.5 voor Industrie 6.800 m²",
                    "title": "Nieuwe duurzame productiehal profiteert van BVO-verruiming 2026",
                    "sector": "Industrie / MKB-maakbedrijf (Vpb 25,8%)",
                    "investment": "€6.200.000 totale hal (6.800 m² BVO), waarvan €4.800.000 bouwkundig & gebouwgebonden (excl. kraanbanen & grond)",
                    "calculation": "Dankzij de 2026-verhoging van 5.000 m² naar 7.000 m² BVO voor industriefuncties kwalificeert de volledige hal onder GPR Gebouw 4.5 (bijv. 27% MIA onder E-code). Over het geldende m²-maximum (ca. €3.900.000 meldbare kosten) bedraagt de MIA-aftrek €1.053.000.",
                    "outcome": "€271.674 netto Vpb-voordeel, plus aparte EIA-melding op de procesgebonden koel- en luchtdrooginstallaties."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 (Kritiek)",
                    "title": "Ontwerpassessment niet binnen 3 maanden na melding laten valideren",
                    "risk": "Bij G 5200, G 5202, BREEAM-NL en GPR-gebouwen moet niet alleen de RVO-melding binnen 3 maanden na opdracht binnen zijn, maar moet ook het ontwerpassessment binnen 3 maanden na de meldingsdatum zijn gevalideerd door een onafhankelijke assessor.",
                    "recovery": "Contracteer de BREEAM-assessor of W/E-adviseur al in de ontwerpfase voordat de aannemingsovereenkomst getekend wordt."
                },
                {
                    "rank": "#2 (Hoog)",
                    "title": "Oude A1-data of verrekende warmtepomp-NMD-verklaringen gebruiken in MPG",
                    "risk": "In 2026 eist RVO een MPG volgens Bepalingsmethode 1.2+ op basis van A2-data (EN15804:A2), waarbij set-A2-verklaringen voor verrekende warmtepompen (nmd_200006/7/9/10) expliciet verboden zijn voor MIA.",
                    "recovery": "Laat de MPG-berekening verifiëren door een erkend adviseur en filter de vier uitgesloten NMD-warmtepompkaarten handmatig uit de berekening."
                },
                {
                    "rank": "#3 (Financieel)",
                    "title": "Terrein-, groendak- en grondkosten mee opnemen in de gebouwgrondslag",
                    "risk": "Grondaankoop, sloop van oudbouw, interieur, magazijnstellingen, procesgebonden installaties (zoals kraanbanen/industriële keukens) en terreinverharding zijn uitgesloten van de gebouwcodes; bovendien zijn losse groendakmeldingen (F 5300) naast 5200–5230 uitgesloten.",
                    "recovery": "Maak een zuivere bouwkostenbegroting conform de RVO-demarcatielijst en meld procesinstallaties apart onder specifieke EIA/MIA-codes."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1: Gebouwfunctie, BVO & Grootschalige Renovatie Toetsen",
                    "detail": "Check de Bbl-gebruiksfunctie, het BVO (industrie max 7.000 m² in 2026) en bij renovatie of minstens 25% van de uitwendige scheidingsconstructie wordt vernieuwd."
                },
                {
                    "step": "Stap 2: Route Kiezen (G 5200/5202 vs. BREEAM vs. GPR 4.5)",
                    "detail": "Vergelijk de haalbare scores op BENG/Paris Proof, A2-MPG (≤€0,90 of ≤€0,60), Li ≥55% of biobased ≥50% en de netto uitkomst na staatssteun-/m²-plafonds."
                },
                {
                    "step": "Stap 3: Aannemingsovereenkomst & Assessor-Tijdpad Synchroniseren",
                    "detail": "Plan de RVO-melding (<3 mnd na tekenen aanneemcontract) en de onafhankelijke validatie van het ontwerpassessment (<3 mnd na melding) strak achter elkaar."
                },
                {
                    "step": "Stap 4: Materialenpaspoort, Houtcertificaten & Opleverassessment",
                    "detail": "Borg TPAC/FSC-houtcertificaten, een blijvend materialenpaspoort en een EP-U/D BENG-berekening (BRL 9500) voor het opleverassessment binnen 1 jaar na oplevering."
                }
            ],
            "nlBestPractice": "Koppel bij elk utiliteitsbouwproject in de VO/DO-fase direct de BREEAM/GPR-adviseur, de fiscalist en de aannemer in één kick-off. Zo voorkom je dat een aannemer 'even snel' een paalopdracht of voorbereidingscontract tekent dat de onherroepelijke 3-maanden klok te vroeg aanzet.",
            "stackingLinks": [
                {
                    "label": "Reken door wanneer Circulaire Utiliteitsbouw (MIA) wint van EIA Code 210000",
                    "relation": "Alternatief",
                    "targetModuleId": 35
                },
                {
                    "label": "Bekijk DUMAVA-kansen voor maatschappelijk vastgoed naast fiscale routes",
                    "relation": "Alternatief",
                    "targetModuleId": 129
                },
                {
                    "label": "Plan bewijs en deadlines (ontwerp-/opleverassessment) scherp in Module 48",
                    "relation": "Vervolgstap",
                    "targetModuleId": 48
                }
            ]
        },
        "scenes": [
            {
                "title": "1. Gebouwcodes 2026: BREEAM-NL, GPR 4.5 & Circulair",
                "durationSec": 80,
                "citation": "RVO Milieulijst 2026, codes 5200–5230; Subvention Vastgoedupdate 2026",
                "spokenText": "Voor de bouw- en vastgoedpraktijk vormt Hoofdstuk vijf van de Milieulijst het financiële fundament onder duurzaam bouwen. Ondernemers kiezen uit twee hoofdroutes: zeer duurzame gebouwen gecertificeerd via BREEAM-NL of GPR Gebouw met zevenentwintig of zesendertig procent MIA, en circulaire gebouwen onder codes G vijfduizend tweehonderd en G vijfduizend tweehonderdtwee met vijfenveertig procent MIA. Let op twee grote verschuivingen in tweeduizend zesentwintig: DGNB International is geschrapt en voor industriefuncties stijgt het maximale vloeroppervlak naar zevenduizend vierkante meter.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Duurzaam & Circulair Bouwen in Milieulijst 2026",
                    "subheading": "Overzicht van de actuele certificeringsroutes en maxima",
                    "items": [
                        {"label": "Circulair (G 5200 / 5202)", "value": "45% MIA", "note": "Zonder Vamil; AGVV-meerkostenformule & €700/m² woningcap", "tone": "success"},
                        {"label": "BREEAM-NL (5215 / 5216)", "value": "27% / 36% MIA", "note": "Very Good / Excellent / Outstanding; max €/m² per functie", "tone": "primary"},
                        {"label": "GPR Gebouw (5221 e.v.)", "value": "Alleen versie 4.5", "note": "Certificaat verplicht via Stichting W/E; oudere versies ongeldig", "tone": "warning"},
                        {"label": "Industrie BVO-plafond", "value": "7.000 m² (was 5.000)", "note": "Ruimere toegang voor MKB-productie- en logistieke hallen", "tone": "success"}
                    ],
                    "callout": "DGNB International (D 5227 / E 5228) is per 1 januari 2026 volledig vervallen."
                }
            },
            {
                "title": "2. De drie pijlers onder Circulair Bouwen (G 5200 / G 5202)",
                "durationSec": 85,
                "citation": "RVO Handreiking Circulaire Gebouwen Milieulijst 2026",
                "spokenText": "Wie gaat voor vijfenveertig procent MIA via een circulair utiliteitsgebouw of circulaire woning moet drie harde pijlers halen. Ten eerste moet het gebouw aantoonbaar bijdragen aan circulaire ketens via vijftig procent hernieuwbare materialen zoals gecertificeerd hout, vijfentwintig procent hergebruikte producten óf nieuw in tweeduizend zesentwintig een losmaakbaarheidsindex van minimaal vijfenvijftig procent. Ten tweede geldt een strenge MPG op basis van A2-data, plus een materialenpaspoort en gecertificeerde BENG-berekening.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Technische Eisen Circulaire Gebouwen 2026 (G 5200 / G 5202)",
                    "subheading": "Drie cumulatieve eisen uit de RVO Handreiking Circulaire Gebouwen",
                    "items": [
                        {"label": "1. Materialisatie (kies 1)", "value": "≥50% biobased | ≥25% hergebruik | ≥55% Li", "note": "Losmaakbaarheidsindex (Li ≥55%) vervangt 50%-volumeberekening", "tone": "success"},
                        {"label": "2. MPG set-A2 (19 cat.)", "value": "≤€0,90 of ≤€0,60 /m²", "note": "Max €0,60 voor industriefunctie; woningen per m² GO", "tone": "primary"},
                        {"label": "3. Hout & Paspoort", "value": "TPAC-hout + Dataset", "note": "100% duurzaam gecertificeerd hout + blijvend materialenpaspoort", "tone": "neutral"},
                        {"label": "4. BENG & Paris Proof", "value": "EP-U/D (BRL 9500)", "note": "Energieberekening door vakbekwaam gecertificeerd adviseur", "tone": "warning"}
                    ],
                    "callout": "Circulair slopen om herbruikbare componenten te winnen telt wél mee; reguliere sloop niet."
                }
            },
            {
                "title": "3. BREEAM-NL, GPR 4.5 en de Paris Proof / WENG-lat",
                "durationSec": 80,
                "citation": "DGBC Subsidiekansen 2026; RVO codes 5215–5221",
                "spokenText": "Naast het pure circulaire pad blijven BREEAM-NL en GPR Gebouw de werkpaarden voor vastgoedbeleggers. Beide sturen op integrale duurzaamheid, waarbij energieprestatie richting Paris Proof-niveaus en lage MPG-scores direct bepaalt of een project op zevenentwintig of zesendertig procent MIA landt. Let op: bij renovatie geldt dat minstens vijfentwintig procent van de uitwendige scheidingsconstructie moet worden vernieuwd. Onder de vijfentwintig procent kom je als grootschalige renovatie niet in aanmerking.",
                "slide": {
                    "type": "signals",
                    "heading": "Kwalificatiecriteria BREEAM-NL & GPR Gebouw 2026",
                    "subheading": "Wanneer haalt een nieuwbouw- of renovatiepand de MIA-drempel?",
                    "items": [
                        {"label": "Grootschalige renovatie", "value": "≥25% schil vernieuwen", "note": "Minder dan 25% uitwendige scheiding? Dan geen gebouw-MIA", "tone": "warning"},
                        {"label": "Energie-ambitie (WENG/BENG)", "value": "Paris Proof-gericht", "note": "Beter dan Bbl-eis en scherpere grens voor zeer duurzaam (36%)", "tone": "success"},
                        {"label": "W/E-validatie GPR 4.5", "value": "Strikt versie 4.5", "note": "Geen oudere GPR-versies of certificaten buiten Stichting W/E", "tone": "primary"},
                        {"label": "Uitgesloten bouwdelen", "value": "Grond, interieur, stellingen", "note": "Ook procesgebonden installaties (kraanbanen) vallen buiten grondslag", "tone": "danger"}
                    ],
                    "callout": "Check bij gemengde functies (kantoor + bedrijfshal) de gecombineerde MPG-berekening."
                }
            },
            {
                "title": "4. Rekenvoorbeeld: staatssteunformule G 5200 vs. m²-plafond BREEAM",
                "durationSec": 85,
                "citation": "RVO Milieulijst 2026 (G 5200 / D 5215); AGVV",
                "spokenText": "Een enorme eye-opener voor vastgoedadviseurs zit in de berekening van de meldbare kosten. Bij een circulair gebouw onder G vijfduizend tweehonderd verplicht de Europese Algemene Groepsvrijstellingsverordening tot de meerkostenformule: investering A min honderdvijf procent van een gangbaar referentiegebouw B. Vaak beperkt dat de grondslag aanzienlijk! Bij BREEAM-NL en GPR geldt daarentegen een vast maximaal investeringsbedrag per vierkante meter bruto vloeroppervlak over de gehele bouwsom, wat netto vaak hoger uitpakt.",
                "slide": {
                    "type": "case-math",
                    "heading": "Meerkostenformule G 5200 vs. Integrale Grondslag D 5215",
                    "subheading": "Waarom 36% BREEAM vaak meer oplevert dan 45% Circulair",
                    "items": [
                        {"label": "G 5200 Staatssteun", "value": "A - (105% × B)", "note": "Max 30% steunintensiteit (+10% middengroot, +20% klein MKB)", "tone": "warning"},
                        {"label": "G 5202 Woningplafond", "value": "Max €700 / m² bvo", "note": "Eveneens gebonden aan AGVV-meerkosten en steunintensiteit", "tone": "neutral"},
                        {"label": "BREEAM / GPR-route", "value": "Volledige bouwsom", "note": "Tot max €/m² BVO op kwalificerende bouwkundige & gebouw-installaties", "tone": "success"},
                        {"label": "Advies-vuistregel", "value": "Maak dubbel model", "note": "Reken beide opties door voordat het eerste ontwerpcertificaat start", "tone": "primary"}
                    ],
                    "callout": "Grote ondernemingen krijgen onder AGVV max 30% steun op meerkosten — dat knijpt G 5200!"
                }
            },
            {
                "title": "5. Valkuilen: NMD-kaarten, 3-maanden validatie & groendak-verbod",
                "durationSec": 75,
                "citation": "RVO.nl/gebouwde-omgeving; Milieulijst 2026 F 5300 / F 5102",
                "spokenText": "Let in tweeduizend zesentwintig op drie verraderlijke bouwvalkuilen. Ten eerste verbiedt RVO om bij set-A2 MPG-berekeningen voor MIA vier specifieke NMD-milieuverklaringen voor verrekende warmtepompen te gebruiken. Ten tweede mag je een groendak of biodiverse terreininrichting niet meer apart melden als het gebouw zelf al onder BREEAM, GPR of Circulair valt. Ten derde moet het ontwerpassessment binnen drie maanden na meldingsdatum zijn gevalideerd.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top 3 Valkuilen bij Gebouwcertificaten in 2026",
                    "subheading": "Deze details kosten in de praktijk de meeste MIA-claims",
                    "items": [
                        {"label": "Verboden NMD-warmtepompen", "value": "nmd_200006/7/9/10", "note": "Set-A2 verklaringen voor verrekende warmtepompen niet gebruiken voor MIA!", "tone": "danger"},
                        {"label": "Geen losse F 5300 / F 5102", "value": "Samenloopverbod", "note": "Groendak en terreininrichting zijn uitgesloten naast 5200–5230 melding", "tone": "warning"},
                        {"label": "3-Maanden assessor-klok", "value": "Na meldingsdatum", "note": "Ontwerpassessment niet op tijd gevalideerd = volledige afwijzing", "tone": "danger"}
                    ],
                    "callout": "Opleverassessment moet binnen 1 jaar na oplevering én binnen 4 jaar na ontwerpvalidatie!"
                }
            },
            {
                "title": "6. Integrale bouwplanning & dossierborging",
                "durationSec": 75,
                "citation": "Subvention Team Vastgoed & Wonen Werkwijze 2026",
                "spokenText": "Een succesvol gebouwtraject draait om regie over het aanbestedingscontract. Bepaal vóór ondertekening van de eerste paal- of aannemingsovereenkomst welke certificering wint, stel de BREEAM- of GPR-assessor aan, splits procesinstallaties en energieopwekking netjes af en dien na opdrachtverstrekking binnen drie maanden bij RVO in. Bewaar daarna alle certificaten, het materialenpaspoort en het opleverassessment strak in het fiscale opleverdossier.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Regieplan voor Vastgoed & Bouwadvies",
                    "subheading": "Synchroniseer ontwerp, aanbesteding en fiscale deadlines",
                    "items": [
                        {"label": "1. VO/DO-Keuze", "value": "G 5200 vs. BREEAM/GPR", "note": "Bereken A2-MPG, Li ≥55%, AGVV-meerkosten en max BVO (7.000 m²)", "tone": "primary"},
                        {"label": "2. Kostenafbakening", "value": "Bouw vs. Proces/Opwek", "note": "Zonder grond/sloop/stellingen; losse installaties naar EIA/SDE++", "tone": "success"},
                        {"label": "3. Dubbele 3-Mnd Klok", "value": "Melding + Ontwerp", "note": "Melding <3 mnd na contract; ontwerpvalidatie <3 mnd na melding", "tone": "danger"},
                        {"label": "4. Oplevering & Fiscus", "value": "<1 jr oplevercertificaat", "note": "Materialenpaspoort + EP-U/D + opleverassessment voor Belastingdienst", "tone": "warning"}
                    ],
                    "callout": "De aanneemovereenkomst zet beide 3-maanden klokken via opdracht en melding onherroepelijk aan."
                }
            }
        ],
        "quiz": [
            {
                "question": "Wat is er per 1 januari 2026 veranderd aan het maximale bruto vloeroppervlak (BVO) voor gebouwen met een industriefunctie onder BREEAM-NL en GPR Gebouw?",
                "options": [
                    "Het maximum is verlaagd van 5.000 m² naar 2.500 m²",
                    "Het maximum is verhoogd van 5.000 m² naar 7.000 m²",
                    "Er geldt geen enkel m²-maximum meer voor industriefuncties",
                    "Alleen datacenters mogen nog boven 5.000 m² uitkomen"
                ],
                "correct": 1,
                "explanation": "In de Milieulijst 2026 is het maximale bruto vloeroppervlak voor duurzame gebouwen met een industriefunctie verhoogd van 5.000 m² naar 7.000 m².",
                "citation": "Subvention / EY Milieulijst 2026; RVO Hfdst. 5"
            },
            {
                "question": "Welke versie van GPR Gebouw mag in 2026 uitsluitend worden gebruikt bij een MIA-aanvraag, en welke instantie geeft het certificaat af?",
                "options": [
                    "GPR Gebouw 4.3 of hoger via iedere erkende EP-adviseur",
                    "Uitsluitend GPR Gebouw versie 4.5, afgegeven door Stichting W/E adviseurs duurzaam bouwen",
                    "GPR Gebouw 4.5 of DGNB International naar keuze",
                    "GPR Gebouw 5.0 via de Dutch Green Building Council (DGBC)"
                ],
                "correct": 1,
                "explanation": "Voor aanvragen onder Milieulijst 2026 is uitsluitend GPR Gebouw versie 4.5 toegestaan met een certificaat van Stichting W/E adviseurs duurzaam bouwen.",
                "citation": "Subvention Milieulijst 2026 (Vastgoed); RVO code 5221"
            },
            {
                "question": "Welke drie alternatieve materialisatie-eisen gelden in 2026 voor het behalen van Circulair Utiliteitsgebouw (G 5200)?",
                "options": [
                    "100% gerecycled beton, of 50% staal, of MPG ≤ €1,20",
                    "Op volumebasis ≥50% hernieuwbare grondstoffen, óf ≥25% hergebruikte bouwproducten, óf een losmaakbaarheidsindex (Li) van ten minste 55%",
                    "Minimaal 75% circulaire sloopmaterialen in de fundering",
                    "Alleen houtbouw (CLT) zonder stalen verbindingen"
                ],
                "correct": 1,
                "explanation": "Code G 5200 en G 5202 eisen dat op volumebasis (excl. fundering en installaties) ≥50% hernieuwbaar, ≥25% hergebruikt of een losmaakbaarheidsindex van ≥55% (Methodiek 2.0) wordt aangetoond.",
                "citation": "RVO Circulair utiliteitsgebouw 2026 (code 5200)"
            },
            {
                "question": "Welke specifieke waarschuwing geeft RVO voor de set-A2 MPG-berekening (EN15804:A2) bij MIA-gebouwaanvragen in 2026?",
                "options": [
                    "Zonnepanelen moeten verplicht dubbel worden meegeteld in de MPG",
                    "De vier NMD-milieuverklaringen voor verrekende warmtepompen (nmd_200006, 200007, 200009, 200010) mogen niet worden gebruikt",
                    "De A1-dataset uit 2023 blijft leidend zolang de BENG maar klopt",
                    "Alleen woningen hoeven een MPG op basis van A2-data aan te leveren"
                ],
                "correct": 1,
                "explanation": "RVO waarschuwt expliciet om voor MIA geen gebruik te maken van de set-A2 milieuverklaringen met verrekende warmtepompen (nmd_200006, 200007, 200009 en 200010).",
                "citation": "RVO.nl/subsidies-financiering/mia-vamil/ondernemers/gebouwde-omgeving"
            },
            {
                "question": "Binnen welke termijn moet het onafhankelijk gevalideerde ontwerpassessment bij een BREEAM-NL, GPR of Circulair gebouw gereed zijn?",
                "options": [
                    "Binnen 1 jaar na oplevering van het gebouw",
                    "Binnen 3 maanden na de RVO-meldingsdatum",
                    "Vóór het indienen van de definitieve Vpb-aangifte over het opleverjaar",
                    "Binnen 6 maanden na het tekenen van de koopovereenkomst van de grond"
                ],
                "correct": 1,
                "explanation": "Voor zowel circulaire gebouwen (5200/5202) als BREEAM/GPR-gebouwen geldt dat het ontwerpassessment binnen 3 maanden na de meldingsdatum moet zijn gevalideerd door een onafhankelijke assessor.",
                "citation": "RVO Milieulijst 2026 (5200/5215/5221)"
            },
            {
                "question": "Een projectontwikkelaar meldt een nieuw kantoor onder BREEAM-NL code D 5215 en laat een sedumdak aanleggen. Mag hij het sedumdak apart onder code F 5300 (45% MIA) melden?",
                "options": [
                    "Ja, mits de dakdekker een afzonderlijke factuur stuurt",
                    "Nee, in de Milieulijst 2026 zijn groendaken en terreinvoorzieningen uitgesloten van aparte melding als zij deel uitmaken van een duurzaam gebouw onder 5200–5230",
                    "Ja, maar alleen voor 75% Vamil zonder MIA",
                    "Alleen als het sedumdak groter is dan 1.000 m²"
                ],
                "correct": 1,
                "explanation": "De Milieulijst 2026 sluit een aparte melding onder F 5300 (groendak) of F 5102 (biodiversiteit) expliciet uit wanneer deze deel uitmaakt van een duurzaam gebouw gemeld onder 5200–5230.",
                "citation": "RVO Milieulijst 2026 (F 5300 / F 5102 uitsluitingsbepaling)"
            }
        ],
        "onePager": [
            {"title": "Twee Hoofdroutes Utiliteit", "body": "1) Duurzaam gebouw (BREEAM-NL of GPR 4.5): 27% of 36% MIA over integrale bouwgrondslag. 2) Circulair gebouw (G 5200): 45% MIA over AGVV-meerkosten."},
            {"title": "2026-Verruiming Industrie", "body": "Maximaal BVO voor gebouwen met een industriefunctie onder BREEAM/GPR verhoogd van 5.000 m² naar 7.000 m²."},
            {"title": "DGNB Vervallen & GPR 4.5", "body": "DGNB International (D 5227/E 5228) is geschrapt. GPR Gebouw mag uitsluitend via versie 4.5 (certificaat Stichting W/E)."},
            {"title": "MPG set-A2 (EN15804:A2)", "body": "Verplicht volgens Bepalingsmethode 1.2+ (19 categorieën): max €0,90/m² bvo/jr (overig) of €0,60 (industrie). Vermijd nmd_200006/7/9/10!"},
            {"title": "Circulaire Materialisatie", "body": "G 5200/5202 vereist ≥50% hernieuwbaar volume, ≥25% hergebruik of ≥55% Losmaakbaarheidsindex (Li) + TPAC-hout + materialenpaspoort."},
            {"title": "Strikte Uitsluitingen", "body": "Geen grond, oudbouwsloop, interieur, stellingen of procesinstallaties. Ook geen losse F 5300 (groendak) of F 5102 naast 5200–5230."},
            {"title": "Renovatie-drempel 25%", "body": "Grootschalige renovatie onder MIA vereist vernieuwing/verandering van minstens 25% van de uitwendige scheidingsconstructie."},
            {"title": "Assessor-Deadlines", "body": "Ontwerpassessment gevalideerd binnen 3 mnd na melding; opleverassessment binnen 1 jr na oplevering én max 4 jr na ontwerpvalidatie."}
        ]
    },
    {
        "id": 35,
        "code": "Module 35",
        "scheme": "MIA\\Vamil",
        "track": "Duurzaam & Circulair Bouwen",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Circulaire Utiliteitsbouw vs. EIA Code 210000: Welke Route Wint?",
        "durationSec": 450,
        "durationLabel": "7:30",
        "estManualReadMin": 70,
        "teams": ["Alle teams", "Vastgoed", "Industrie"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Milieulijst 2026 (5200, 5215, 5221); RVO Energielijst 2026 (code 210000); DGBC Subsidiekansen 2026",
        "legalBasis": "Wet IB 2001 art. 3.42 (EIA) en art. 3.42a (MIA); Aanwijzingsregeling MIA\\Vamil 2009 (Milieulijst 2026 Hfdst. 5); Uitvoeringsregeling EIA 2001 (Energielijst 2026 code 210000)",
        "context": {
            "policyWhy": "Bij nieuwbouw of renovatie van een duurzaam utiliteitsgebouw staan vastgoedeigenaren voor een strategisch kruispunt: kiezen voor de brede gebouwaanpak in de MIA (Circulair G 5200 met 45% of BREEAM-NL/GPR met 27–36%), of kiezen voor de energiegerichte EIA-route via code 210000 (40% aftrek over een zeer energiezuinig gebouw/schil zonder BREEAM- of materialenpaspoortplicht). Omdat een gebouw nooit dubbel mag worden gemeld en de grondslagen (bouwkundige werken vs. energiesysteem of AGVV-meerkosten) fundamenteel verschillen, bepaalt de vooraf gemaakte rekensom het fiscale resultaat.",
            "clientSignals": [
                "\"Ons nieuwe distributiecentrum wordt gasloos en bijna energieneutraal, maar we willen geen duur BREEAM-traject\" → Check EIA code 210000 (of specifieke installatiecodes): geen duur certificaat of materialenpaspoort nodig en toch 40% EIA!",
                "\"We zetten een circulair houten kantoor neer en vragen ons af of G 5200 (45% MIA) automatisch hoger uitkomt dan EIA 210000\" → Reken eerst de AGVV-meerkostenformule A-(105%×B) van G 5200 uit; vaak levert 27%/36% BREEAM/GPR of een gesplitste EIA/MIA-aanpak veel meer op!",
                "\"We renoveren alleen de gevel (18% van de schil) en vervangen de hele klimaatinstallatie\" → Let op: onder de 25% uitwendige schilvernieuwing haalt het gebouw géén grootschalige renovatie in MIA, dus stuur direct naar EIA 210000 of losse Energielijstcodes!",
                "\"We bouwen een datacenter met extreem lage PUE en restwarmtebenutting\" → Kritiek signaal! Datacentra zijn expliciet uitgesloten bij Circulair utiliteitsgebouw G 5200; toets BREEAM of direct EIA!",
                "\"De gemeente of zorginstelling wil geen belastingaftrek omdat ze niet Vpb-plichtig is\" → Schakel direct uit de fiscale routes en stuur door naar DUMAVA (subsidie voor maatschappelijk vastgoed)!",
                "\"Kunnen we de warmtepomp en batterijopslag uit het BREEAM-pand halen om daar 40% EIA (of ISDE) op te pakken?\" → Ja! Energieopwekking en -opslag zijn juist uitgesloten van gebouw-MIA, dus splitsen verhoogt het totaalvoordeel."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Nieuwbouw vs. Beperkte Renovatie",
                    "title": "Transformatie kantoor: <25% schilvernieuwing beslist ten gunste van EIA 210000",
                    "sector": "Vastgoedbelegging (Vpb 25,8%)",
                    "investment": "€2.200.000 energetische renovatie (dakisolatie, triple glas op 20% gevel, warmtepomp, ventilatie-WTW, gebouwbeheer)",
                    "calculation": "MIA-check: minder dan 25% van de uitwendige scheidingsconstructie wordt vernieuwd/vergroot, dus geen grootschalige renovatie onder BREEAM/GPR (€0 MIA). EIA-route (code 210000 / losse Energielijstcodes op kwalificerende maatregelen van €1.650.000): 40% × €1.650.000 = €660.000 extra aftrek.",
                    "outcome": "€170.280 netto Vpb-besparing via EIA, terwijl een focus op alleen MIA tot nul euro fiscaal voordeel had geleid."
                },
                {
                    "label": "Casus B — Combinatie BREEAM (MIA) + Proces/Opslag (EIA)",
                    "title": "Logistieke koelhal (6.000 m²): integrale splitsingsstrategie",
                    "sector": "Industrie / Koel- en vrieslogistiek (Vpb 25,8%)",
                    "investment": "€7.500.000 totaal (excl. grond), waarvan €4.500.000 bouwkundige hal, €1.800.000 proceskoelinstallatie en €1.200.000 batterijopslag + PV",
                    "calculation": "Hal (6.000 m² < 7.000 m² 2026-grens!) onder GPR 4.5 (27% MIA over max €4.000.000 bouwkundige grondslag = €1.080.000 aftrek -> €278.640 Vpb). De proceskoeling (€1.800.000, uitgesloten van gebouw-MIA) en batterij (€600.000, EIA 260101) gaan in 40% EIA = €960.000 aftrek -> €247.680 Vpb (plus SDE++ voor PV).",
                    "outcome": "Totaal €526.320 belastingvoordeel uit MIA + EIA zonder enige dubbeltelling, versus max €278.640 bij een eenzijdige aanvraag."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 (Kritiek)",
                    "title": "G 5200-percentage (45%) vergelijken met EIA (40%) zonder de grondslag te controleren",
                    "risk": "G 5200 past 45% alleen toe over de AGVV-meerkosten A-(105%×B) en max 30%–50% steunintensiteit, terwijl EIA 40% of BREEAM/GPR 27–36% over veel grotere kapitaalkosten rekent.",
                    "recovery": "Zet altijd de absolute euro-uitkomst (grondslag × % × Vpb-tarief) minus certificeringskosten naast elkaar in plaats van ruwe percentages."
                },
                {
                    "rank": "#2 (Hoog)",
                    "title": "Energieopwekkingsinstallaties opnemen in het MIA-gebouwbedrag én in EIA/SDE++",
                    "risk": "Bij zowel BREEAM/GPR als G 5200 zijn installaties voor duurzame energieopwekking en procesgebonden installaties uitgesloten; wie ze laat zitten verliest het recht op EIA of loopt risico op RVO-correctie.",
                    "recovery": "Haal PV, batterijen (260101), laadinfra (SPRILA) en procesinstallaties strikt uit de MIA-kostentabel en beoordeel ze zelfstandig."
                },
                {
                    "rank": "#3 (Juridisch)",
                    "title": "Fiscale regelingen aanbieden aan niet-Vpb-plichtige vastgoedpartijen",
                    "risk": "Scholen, zorgstichtingen zonder Vpb-plicht of gemeenten kunnen noch MIA\\Vamil noch EIA verzilveren, zelfs met het hoogste BREEAM-certificaat.",
                    "recovery": "Check bij vastgoedopdrachtgevers als allereerste de belastingplicht (IB/Vpb) en stuur niet-belastingplichtigen direct naar DUMAVA."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1: Belastingplicht & Gebouwtype Checken",
                    "detail": "Verifieer IB/Vpb-plicht (geen Vpb = DUMAVA), Bbl-gebruiksfunctie (datacentra uitgesloten in G 5200) en BVO-grens (7.000 m² industrie)."
                },
                {
                    "step": "Stap 2: Scenario A (MIA Gebouw) vs. Scenario B (EIA 210000) Modelleren",
                    "detail": "Bereken naast elkaar: G 5200 (AGVV-meerkosten), BREEAM/GPR (integrale m²-cap minus assessorkosten) en EIA 210000 / componenten (40%)."
                },
                {
                    "step": "Stap 3: Splitsings Architectuur Ontwerpen",
                    "detail": "Scheid bouwkundige schil (MIA) van procesinstallaties, warmtepompen (ISDE/EIA), accu's (EIA 260101) en opwek (SDE++) in de begroting."
                },
                {
                    "step": "Stap 4: Gecoördineerd Melden binnen 3 Maanden",
                    "detail": "Bewaak per ondertekende overeenkomst (aannemer, installateur, leverancier) de 3-maanden klok voor de gekozen EIA- en MIA-meldingen."
                }
            ],
            "nlBestPractice": "Bouw een standaard Excel-keuzetool voor Team Vastgoed met vier kolommen: (1) G 5200 Circulair, (2) BREEAM/GPR 4.5, (3) EIA 210000 + losse technieken, en (4) BREEAM/GPR + gesplitste EIA proces/opslag. Trek van kolom 1 en 2 expliciet €15k–€45k advies- en assessorkosten af voor een eerlijk nettorendement.",
            "stackingLinks": [
                {
                    "label": "Bekijk de exacte eisen van EIA Code 210000 voor Utiliteitsbouw",
                    "relation": "Alternatief",
                    "targetModuleId": 6
                },
                {
                    "label": "Check basisregels BREEAM-NL, GPR 4.5 en MPG set-A2",
                    "relation": "Combineren",
                    "targetModuleId": 34
                },
                {
                    "label": "Niet Vpb-plichtig maatschappelijk vastgoed? Kies DUMAVA",
                    "relation": "Alternatief",
                    "targetModuleId": 129
                }
            ]
        },
        "scenes": [
            {
                "title": "1. Het grote vastgoedduel: EIA 210000 versus MIA Gebouw",
                "durationSec": 75,
                "citation": "Energielijst 2026 (210000); Milieulijst 2026 (5200–5221)",
                "spokenText": "Bijna elke commercieel vastgoedontwikkelaar vraagt zich in tweeduizend zesentwintig af: zetten we ons nieuwe of gerenoveerde bedrijfspand in op EIA code tweehonderdtienduizend of op de MIA-route met BREEAM, GPR of Circulair bouwen? Beide regelingen werken via de winstbelasting en sluiten elkaar op dezelfde kosten uit, maar ze belonen volstrekt verschillende dingen. EIA kijkt puur naar energiezuinigheid zonder duur certificaat; MIA eist een integrale milieuscore maar omvat dan wél de hele bouwkundige schil.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "MIA Gebouwroutes vs. EIA Code 210000",
                    "subheading": "Vier fundamentele verschillen op een rij",
                    "items": [
                        {"label": "EIA Code 210000", "value": "40% aftrek", "note": "Stuurt op lage energiebehoefte; geen BREEAM/GPR nodig", "tone": "primary"},
                        {"label": "MIA BREEAM / GPR 4.5", "value": "27% / 36% aftrek", "note": "Hele kwalificerende bouwsom (excl. energieopwekking/proces)", "tone": "success"},
                        {"label": "MIA Circulair (G 5200)", "value": "45% aftrek", "note": "Let op: alleen op AGVV-meerkosten + datacentra uitgesloten", "tone": "warning"},
                        {"label": "Maatschappelijk vastgoed", "value": "DUMAVA", "note": "Geen IB/Vpb-plicht? Fiscale routes vallen af -> directe subsidie", "tone": "neutral"}
                    ],
                    "callout": "Kijk niet alleen naar het percentage (45% vs 40% vs 36%), maar naar grondslag × percentage."
                }
            },
            {
                "title": "2. Wanneer wint EIA Code 210000 van MIA?",
                "durationSec": 75,
                "citation": "RVO Energielijst 2026 (210000); RVO Milieulijst 2026 (5215)",
                "spokenText": "EIA code tweehonderdtienduizend wint verrassend vaak in vier specifieke situaties. Ten eerste bij gedeeltelijke renovaties waarbij minder dan vijfentwintig procent van de uitwendige gevel of het dak wordt aangepakt, want dan is MIA uitgesloten. Ten tweede bij een datacenter of een bedrijfshal groter dan zevenduizend vierkante meter die buiten de MIA-grenzen valt. Ten derde wanneer de kosten en doorlooptijd van een BREEAM- of GPR-assessor niet opwegen tegen het extra MIA-voordeel.",
                "slide": {
                    "type": "signals",
                    "heading": "4 Klantsignalen Waarbij EIA 210000 Wint",
                    "subheading": "Wanneer stuur je een project direct richting Energielijst?",
                    "items": [
                        {"label": "Renovatie <25% schil", "value": "EIA = enige optie", "note": "MIA eist ≥25% vernieuwing van uitwendige scheidingsconstructie", "tone": "primary"},
                        {"label": "Hal >7.000 m² BVO", "value": "Boven MIA-plafond", "note": "Voor grote XXL-hallen biedt EIA soms ruimere dekking op installaties", "tone": "warning"},
                        {"label": "Datacentrum", "value": "Uitgesloten in G 5200", "note": "Circulair utiliteitsgebouw sluit datacenters expliciet uit", "tone": "danger"},
                        {"label": "Kleine/snelle bouw", "value": "Bespaar €20k–€40k advies", "note": "Geen verplicht ontwerp- en opleverassessment via externe assessor", "tone": "success"}
                    ],
                    "callout": "Bij kleinere projecten (<€1 mln) vreten certificeringskosten het MIA-verschil soms op."
                }
            },
            {
                "title": "3. Wanneer wint MIA (BREEAM / GPR / G 5200) juist overtuigend?",
                "durationSec": 75,
                "citation": "RVO Milieulijst 2026; DGBC Subsidiekansen 2026",
                "spokenText": "Andersom wint de MIA-route bij nieuwbouw van duurzame kantoren, bedrijfsgebouwen tot zevenduizend vierkante meter en schone logistiek vrijwel altijd zodra het casco een flink deel van de bouwsom uitmaakt. Onder BREEAM-NL en GPR telt immers niet alleen de warmtepomp of isolatie mee, maar ook het beton, de constructie, gevels en gebouwgebonden installaties tot aan het vierkantemeterplafond. Zesentwintig of zesendertig procent over vier miljoen bouwkundige kosten verslaat veertig procent over één miljoen energie-investering ruimschoots.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Wanneer Wint de MIA-Gebouwroute?",
                    "subheading": "De kracht van een brede bouwkundige grondslag",
                    "items": [
                        {"label": "Grote bouwkundige grondslag", "value": "BREEAM / GPR 4.5", "note": "Bouwkundig casco telt mee, terwijl EIA beperkt is tot energiecomponenten", "tone": "success"},
                        {"label": "Hoge biobased meerkosten", "value": "G 5200 (45% MIA)", "note": "Sterke businesscase bij klein/middengroot MKB (+20% / +10% AGVV)", "tone": "primary"},
                        {"label": "Integrale nieuwbouw ≤7.000 m²", "value": "Optimale hefboom", "note": "Nieuwe 2026-verruiming geeft industrie ruim baan voor GPR/BREEAM", "tone": "success"},
                        {"label": "Huurders/beleggers-ESG", "value": "Dubbele waarde", "note": "BREEAM/GPR levert naast MIA ook betere bancaire financiering op", "tone": "neutral"}
                    ],
                    "callout": "Let op: G 5200 kent een strenge AGVV-meerkostencap — check of BREEAM 36% niet meer euro's geeft!"
                }
            },
            {
                "title": "4. De hybride winnaar: slim splitsen van bouw en installaties",
                "durationSec": 80,
                "citation": "BREEAM-NL Subsidiekansen 2026; RVO Voorwaarden MIA / EIA",
                "spokenText": "De slimste adviseur kiest vaak niet óf MIA óf EIA, maar combineert beide legaal op één projectlocatie door scherp te knippen. Procesgebonden installaties zoals kraanbanen, koel-vrieseilanden of bakovens mogen toch al niet mee in een gebouw-MIA; zet die apart in de EIA. Hetzelfde geldt voor zonnepanelen richting SDE-plus of een stationaire batterij onder EIA tweehonderdzestigduizend honderdeen. Zo pak je dertig tot vijftig procent extra voordeel zonder enige overlap.",
                "slide": {
                    "type": "case-math",
                    "heading": "Rekenvoorbeeld Hybride Strategie (€7,5 mln Koelhal)",
                    "subheading": "Bouwkundig casco in GPR 4.5 + proceskoeling en accu in EIA",
                    "items": [
                        {"label": "Bouwkundig (6.000 m²)", "value": "€4.000.000 × 27% MIA", "note": "€1.080.000 aftrek -> €278.640 Vpb-voordeel (GPR 4.5)", "tone": "success"},
                        {"label": "Proceskoeling + accu", "value": "€2.400.000 × 40% EIA", "note": "€960.000 aftrek -> €247.680 Vpb-voordeel (EIA 260101 + koel)", "tone": "primary"},
                        {"label": "PV-dakinstallatie", "value": "SDE++ / EIA", "note": "Uitgesloten in gebouw-MIA; los subsidieerbaar", "tone": "neutral"},
                        {"label": "Totaal Fiscaal Voordeel", "value": "€526.320 Vpb", "note": "+€247.680 extra winst door proces en opslag af te splitsen!", "tone": "success"}
                    ],
                    "callout": "Leg de factuur- en begrotingssplitsing tussen bouwbedrijf en installateur vóóraf vast."
                }
            },
            {
                "title": "5. Valkuilen bij splitsen en de 2026-NMD-val",
                "durationSec": 70,
                "citation": "RVO Milieulijst 2026 (5200 / 5215); Belastingdienst Toetsing",
                "spokenText": "Gaat dat splitsen altijd goed? Nee, er zitten drie valkuilen aan. Als je een gebouw als één ondeelbaar BREEAM-project meldt inclusief een warmtepomp in de hoofdaanneemsom, mag je die warmtepomp niet óók nog in de EIA of ISDE zetten — dat levert dubbeltelling op. Let daarnaast bij EIA tweedehonderdtienduizend op dat procesgebonden componenten afzonderlijk blijven, en vermijd in MIA-MPG-berekeningen de vier verrekende NMD-warmtepompkaarten.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Kritische Fouten bij Gebouwsplitsing 2026",
                    "subheading": "Voorkom terugvordering door RVO of de Belastingdienst",
                    "items": [
                        {"label": "Dubbeltelling hoofdaannemer", "value": "100% boete/intrekking", "note": "Warmtepomp in MIA-bouwsom én in EIA/ISDE = verboden samenloop", "tone": "danger"},
                        {"label": "Verkeerde verrekende NMD", "value": "MPG-afwijzing", "note": "NMD 200006/7/9/10 uitsluiten bij set-A2 MIA-berekening", "tone": "warning"},
                        {"label": "Contractdatum vergeten", "value": "Twee verschillende klokken", "note": "Hoofdaannemer-datum ≠ installateur-contractdatum: bewaak beide!", "tone": "danger"}
                    ],
                    "callout": "Een aparte offerte/opdracht voor batterij of proceskoeling maakt splitsing audit-proof."
                }
            },
            {
                "title": "6. Beslisprotocol: van begroting naar maximale fiscale mix",
                "durationSec": 70,
                "citation": "Subvention Team Vastgoed Handboek 2026",
                "spokenText": "Breng bij elk vastgoedproject deze vaste volgorde aan. Controleer eerst de Vpb-plicht van de eigenaar. Splits daarna de stichtingskostenbegroting in vier emmers: grond en sloop, bouwkundig casco, proces- en opwekinstallaties, en overige terreinkosten. Reken dan G vijfduizend tweehonderd, BREEAM of GPR vier punt vijf, en EIA tweehonderdtienduizend netto na advieskosten door, en leg de winnende mix vast vóór het eerste contract.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Emmers Stichtingskostenanalyse voor Adviseurs",
                    "subheading": "Maximale fiscale opbrengst bij elke utiliteitsinvestering",
                    "items": [
                        {"label": "Emmer 1: Uitgesloten", "value": "Grond, oudbouwsloop, interieur", "note": "Direct uit elke fiscale grondslag halen", "tone": "neutral"},
                        {"label": "Emmer 2: Bouwkundig", "value": "MIA (BREEAM / GPR / G 5200)", "note": "Vergelijk netto uitkomst met alternatief EIA 210000", "tone": "success"},
                        {"label": "Emmer 3: Energie & Proces", "value": "EIA / ISDE / SDE++", "note": "Accu 260101, proceskoeling, PV en losse warmtepompen", "tone": "primary"},
                        {"label": "Emmer 4: Terrein & Infra", "value": "SPRILA / Buiten 5215", "note": "Laadinfra naar SPRILA; check terreinuitsluiting bij 5215–5230", "tone": "warning"}
                    ],
                    "callout": "De 4-emmers splitsing levert bij grote bedrijfspanden gemiddeld 20–40% meer subsidie op."
                }
            }
        ],
        "quiz": [
            {
                "question": "Een vastgoedeigenaar vervangt bij een kantoorrenovatie 15% van de dakbedekking/kozijnen en investeert €900.000 in energiezuinige klimaatinstallaties. Waarom wint EIA (bijv. 210000) hier van MIA?",
                "options": [
                    "Omdat de renovatie minder dan 25% van de uitwendige scheidingsconstructie vernieuwt, waardoor MIA voor grootschalige gebouwrenovatie is uitgesloten",
                    "Omdat EIA altijd 45% aftrek geeft op kantoorrenovaties",
                    "Omdat BREEAM-NL verboden is bij bestaande gebouwen",
                    "Omdat MIA niet geldt voor investeringen boven €500.000"
                ],
                "correct": 0,
                "explanation": "Voor MIA bij renovatie onder BREEAM/GPR moet minstens 25% van de oppervlakte van de uitwendige scheidingsconstructie worden vernieuwd, veranderd of vergroot. Onder de 25% is EIA de aangewezen route.",
                "citation": "RVO Milieulijst 2026 (5216 / 5221); Energielijst 210000"
            },
            {
                "question": "Waarom levert BREEAM-NL (D 5215, 36% MIA) bij een groot bouwproject in de praktijk vaak meer netto belastingvoordeel op dan Circulair Utiliteitsgebouw (G 5200, 45% MIA)?",
                "options": [
                    "Omdat BREEAM-NL ook grondkosten en oude sloopkosten meeneemt",
                    "Omdat G 5200 gebonden is aan een AGVV-meerkostenformule A-(105%×B) en steunintensiteitsplafond (30%–50%), terwijl BREEAM over kwalificerende bouwkosten tot een m²-cap rekent",
                    "Omdat G 5200 alleen voor woningen geldt en niet voor kantoren",
                    "Omdat BREEAM-NL automatisch wordt gecombineerd met 40% EIA op hetzelfde casco"
                ],
                "correct": 1,
                "explanation": "Code G 5200 valt onder Europese staatssteunregels waarbij de grondslag beperkt is tot de meerkosten A-(105%×B) en de totale steun max 30% (+10%/+20% MKB) bedraagt. Bij BREEAM/GPR telt de kwalificerende bouwsom tot een m²-maximum.",
                "citation": "RVO Milieulijst 2026 (G 5200 / D 5215)"
            },
            {
                "question": "Welke type vastgoed is expliciet uitgesloten van code G 5200 (Circulair utiliteitsgebouw) op de Milieulijst 2026?",
                "options": [
                    "Kantoorgebouwen en onderwijsgebouwen",
                    "Woningen, stallen, kassen en datacentra",
                    "Logistieke distributiecentra tot 7.000 m²",
                    "Winkels en sportaccommodaties"
                ],
                "correct": 1,
                "explanation": "De tekst van G 5200 sluit woningen (aparte code G 5202), stallen, kassen én datacentra expliciet uit.",
                "citation": "RVO Circulair utiliteitsgebouw 2026 (code 5200)"
            },
            {
                "question": "Een bedrijf bouwt een productiehal (6.000 m²) onder GPR Gebouw 4.5 en plaatst daarin tevens zware kraanbanen en een proceskoelinstallatie. Hoe handel je fiscaal optimaal?",
                "options": [
                    "Neem de kraanbanen en proceskoeling mee in de GPR-melding voor MIA",
                    "Houd procesgebonden installaties buiten de MIA-melding (ze zijn daar toch uitgesloten) en meld kwalificerende proces-/energieonderdelen apart onder EIA",
                    "Laat de hele hal maar onder DUMAVA vallen",
                    "Claim op zowel de hal als de kraanbanen 45% MIA onder G 5200"
                ],
                "correct": 1,
                "explanation": "Procesgebonden installaties (zoals kraanbanen, transportlijnen, koel/vries-eilanden) zijn uitgesloten van de gebouw-MIA. Door ze apart te begroten en factureren kunnen energie-efficiënte procescomponenten apart voor EIA worden gemeld.",
                "citation": "RVO Milieulijst 2026 (5216 / 5221); DGBC Subsidiekansen 2026"
            },
            {
                "question": "Wanneer moet je een niet-belastingplichtige zorgstichting of school die een nieuw circulair gebouw plant direct wegleiden van zowel EIA 210000 als MIA\\Vamil?",
                "options": [
                    "Nooit, stichtingen krijgen de MIA als cash-subsidie uitgekeerd van RVO",
                    "Direct, want EIA en MIA\\Vamil vereisen IB- of Vpb-plicht; zonder Vpb-plicht is DUMAVA het aangewezen subsidieloket",
                    "Alleen als de bouwsom lager is dan €2.500",
                    "Alleen als zij kiezen voor GPR Gebouw 4.5 in plaats van BREEAM"
                ],
                "correct": 1,
                "explanation": "EIA en MIA\\Vamil zijn fiscale aftrekposten op de winst (IB/Vpb). Niet-belastingplichtige eigenaren van maatschappelijk vastgoed kunnen daar geen gebruik van maken en moeten worden doorgeleid naar DUMAVA.",
                "citation": "RVO Voorwaarden MIA\\Vamil 2026; DUMAVA-regeling"
            },
            {
                "question": "Wat is de beste voorzorgsmaatregel om te voorkomen dat een installatie per ongeluk in zowel MIA-gebouwgrondslag als EIA wordt opgenomen?",
                "options": [
                    "Pas na oplevering bekijken welke facturen het beste uitkomen",
                    "De stichtingskostenbegroting vóór contractondertekening splitsen in vier emmers en energieopwek-/procesinstallaties op aparte offertes en facturen plaatsen",
                    "Eerst 100% onder MIA melden en daarna een correctieverzoek sturen voor EIA",
                    "Alleen Vamil toepassen op de installaties en EIA op de muren"
                ],
                "correct": 1,
                "explanation": "Een heldere scheiding in de stichtingskostenbegroting, aparte offertes/opdrachtbevestigingen en consistente factuuromschrijvingen voorkomt dubbeltelling en borgt een vlekkeloze RVO- en Belastingdienst-audit.",
                "citation": "Subvention Advieshandboek Vastgoed 2026"
            }
        ],
        "onePager": [
            {"title": "Keuzekruispunt Utiliteit", "body": "EIA 210000 = 40% op energiezuinig gebouw/schil zonder BREEAM/GPR-certificaat. MIA = 27/36% (BREEAM/GPR 4.5) of 45% (G 5200)."},
            {"title": "Wanneer Wint EIA 210000?", "body": "Bij renovatie <25% uitwendige schil, datacenters (uitgesloten in G 5200), XXL-hallen >7.000 m², of wanneer assessorkosten te hoog zijn."},
            {"title": "Wanneer Wint MIA?", "body": "Bij integrale nieuwbouw tot 7.000 m² BVO waar het bouwkundig casco de hoofdmoot vormt en kwalificerende bouwkosten hoog zijn."},
            {"title": "G 5200 Let-Op: AGVV-Cap", "body": "45% MIA klinkt hoger dan 36% BREEAM, maar G 5200 rekent over meerkosten A-(105%×B) met 30–50% steunplafond. Reken beide altijd na!"},
            {"title": "Hybride Splitsing = Winst", "body": "Houd procesgebonden installaties (kraanbanen, koel-eilanden) en batterijen (EIA 260101) buiten de MIA en meld die apart voor 40% EIA."},
            {"title": "Zonnepanelen & Warmtepomp", "body": "Energieopwekking hoort niet in gebouw-MIA; routeer PV via SDE++ en losse warmtepompen via ISDE of EIA (mits geen dubbeltelling)."},
            {"title": "Geen Vpb? Kies DUMAVA", "body": "Scholen, zorg en gemeenten zonder Vpb-plicht hebben niets aan MIA of EIA — adviseer direct de DUMAVA-subsidie."},
            {"title": "Dubbele Termijnbewaking", "body": "Bij een gesplitst project heeft elk los contract (aannemer vs. accu-leverancier) zijn eigen 3-maanden RVO-meldklok."}
        ]
    },
    {
        "id": 36,
        "code": "Module 36",
        "scheme": "MIA\\Vamil",
        "track": "Emissieloze Bouw, Mobiliteit & Logistiek",
        "level": "Basis",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Emissieloze Bouwmachines & Mobiele Werktuigen (Elektrisch / Waterstof)",
        "durationSec": 435,
        "durationLabel": "7:15",
        "estManualReadMin": 55,
        "teams": ["Alle teams", "Industrie", "Vastgoed", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Milieulijst 2026 (E 3413, E 3421, E 3422, E 3351); RVO Samenloop SSEB / MIA\\Vamil 2026",
        "legalBasis": "Wet IB 2001 art. 3.42a; Aanwijzingsregeling 2009 art. 2a (uitsluiting samenloop SSEB) & bijlage Milieulijst 2026 Hfdst. 3 (codes 3351, 3413, 3421, 3422)",
        "context": {
            "policyWhy": "Stikstofbeperkingen rond Natura 2000-gebieden en gemeentelijke zero-emissie-eisen bij aanbestedingen dwingen GWW-, bouw- en groenbedrijven om dieselgraafmachines, shovels en funderingsmachines te vervangen door elektrische of waterstof-aangedreven alternatieven. Om het hoge prijsverschil met dieselmachines te overbruggen biedt de Milieulijst 2026 MIA-codes zoals E 3413 (waarbij de subsidiabele grondslag in 2026 is verhoogd naar 90% van het investeringsbedrag) plus drie nieuwe 2026-codes voor funderingsmachines (E 3422), mobiele rijplatenreinigers (E 3421) en elektrische maaiboten (E 3351).",
            "clientSignals": [
                "\"We kopen een elektrische minigraafmachine en willen én SSEB-subsidie én MIA\\Vamil aanvragen\" → Stop direct! In 2026 is samenloop tussen SSEB en MIA\\Vamil wettelijk uitgesloten (art. 2a Aanwijzingsregeling); kies vóór opdracht voor het voordeligste loket.",
                "\"We hebben voor ons magazijn vijf elektrische heftrucks en reachtrucks besteld voor de MIA\" → Wijs af onder MIA! Code E 3413 sluit heftrucks, reachtrucks en pallettrucks voor intern goederenvervoer expliciet uit; kijk alleen naar KIA.",
                "\"We investeren als funderingsbedrijf in een nieuwe elektrische heimachine/funderingsmachine\" → Topkans 2026! Code E 3422 is nieuw toegevoegd aan de Milieulijst 2026 (of check SSEB-budget vooraf).",
                "\"Ons loonbedrijf koopt een elektrische maaiboot voor waterschapswerk\" → Nieuw in 2026! Controleer code E 3351 (elektrisch aangedreven maaiboot) en meld binnen 3 maanden na opdracht.",
                "\"Hoeveel procent van de aanschafprijs van onze elektrische wiellader mogen we in 2026 meenemen onder E 3413?\" → Goed nieuws: per 2026 is de grondslag voor elektrische mobiele werktuigen verhoogd naar 90% van het investeringsbedrag!",
                "\"We hebben de elektrische kraan vorige week al besteld en willen nu pas naar SSEB kijken\" → Voor SSEB geldt 'eerst aanvragen, dan bestellen'; omdat besteld is, is SSEB verkeken en vormt MIA\\Vamil (binnen 3 mnd!) de directe reddingsboei!"
            ],
            "practiceCases": [
                {
                    "label": "Casus A — SSEB vs. MIA Code E 3413 (90% grondslag)",
                    "title": "Elektrische rupsgraafmachine van €280.000: SSEB-cash vs. MIA-vangnet",
                    "sector": "GWW / Grondverzet (MKB, Vpb 25,8%)",
                    "investment": "€280.000 (excl. btw) voor een 15-tons elektrische graafmachine (referentiediesel €165.000, meerkosten €115.000)",
                    "calculation": "Optie 1 (SSEB vóór opdracht): MKB ontvangt 30% over meerkosten = €34.500 directe cashsubsidie (geen MIA/Vamil toegestaan). Optie 2 (MIA E 3413, indien SSEB gesloten/uitgeput of reeds besteld): 90% van €280.000 = €252.000 grondslag × 27% MIA = €68.040 aftrek -> €17.554 Vpb-voordeel (+ evt. KIA indien totaal investeringen <€398k).",
                    "outcome": "Vóór bestelling wint SSEB (€34.500 cash > €17.554 Vpb), tenzij kleine meerkosten of hoge KIA gelden. Is de machine al besteld of het SSEB-loket dicht, dan redt E 3413 alsnog €17.554!"
                },
                {
                    "label": "Casus B — Nieuwe 2026-code E 3422 (Elektrische funderingsmachine)",
                    "title": "Zware funderingsmachine op batterijpakket in binnenstedelijke bouw",
                    "sector": "Funderingsbouw (Vpb 25,8%)",
                    "investment": "€1.100.000 besteld op 14-04-2026 onder code E 3422 (27% MIA)",
                    "calculation": "Voor E 3422 geldt 27% MIA over de kwalificerende grondslag (bij 90% max = €990.000 × 27% = €267.300 extra winstaftrek; AGVV-toets controleren op daadwerkelijke staatssteunruimte).",
                    "outcome": "€68.963 netto Vpb-besparing via een volledig nieuwe 2026-code, met volledige Vpb-benutting door de meerjarenwinst van het bouwbedrijf."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 (Kritiek)",
                    "title": "SSEB en MIA\\Vamil samen aanvragen voor dezelfde bouwmachine",
                    "risk": "Sinds de aanscherping (verankerd in art. 2a Aanwijzingsregeling 2009) zijn SSEB en MIA\\Vamil op dezelfde machine verboden. Een SSEB-toekenning vernietigt de MIA-aanspraak.",
                    "recovery": "Kies altijd vóór opdrachtverstrekking: is SSEB open en biedt het hogere cashsteun over de meerkosten? Vraag dan SSEB aan en meld géén MIA."
                },
                {
                    "rank": "#2 (Hoog)",
                    "title": "Interne logistiek (heftrucks / reachtrucks) melden onder E 3413",
                    "risk": "Code E 3413 is beperkt tot werken op land in de open lucht/stal of op een vaartuig, niet zijnde personen- of goederenvervoer; pallet-, reach- en heftrucks zijn uitdrukkelijk uitgesloten.",
                    "recovery": "Toets elektrische magazijntrucks uitsluitend op de reguliere KIA en verwijs de klant niet ten onrechte naar E 3413."
                },
                {
                    "rank": "#3 (Operationeel)",
                    "title": "Wisselaccu's of vaste laadinfrastructuur onjuist onder machinecode E 3413 opvoeren",
                    "risk": "Een los oplaadpunt op het depot valt in 2026 niet onder E 3413 en ook D 3721 is geschrapt; opvoeren in de machine-aanschaf leidt tot aftrekcorrectie bij RVO.",
                    "recovery": "Splits laadinfra af naar SPRILA en losse verplaatsbare bouwaccu's naar MIA 4316 (≤30 kVA) of EIA 270406 (>30 kVA)."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1: Bestelstatus & SSEB-Check",
                    "detail": "Vraag direct of de koopovereenkomst al getekend is. Nog niet besteld? Vergelijk SSEB-subsidie (meerkostenbasis) met MIA E 3413/3422 (90% aanschafbasis)."
                },
                {
                    "step": "Stap 2: Inzetprofiel & Uitsluitingen Toetsen",
                    "detail": "Verifieer dat de machine in de open lucht, stal of op een vaartuig werkt (geen heftruck, palletwagen of wegvervoer) en nieuw is."
                },
                {
                    "step": "Stap 3: Randapparatuur Splitsen",
                    "detail": "Scheid het mobiele werktuig (MIA E 3413/3422), losse verwisselbare bouwaccu's (MIA 4316 / EIA 270406) en depot-laadpalen (SPRILA)."
                },
                {
                    "step": "Stap 4: RVO-Melding of SSEB-Aanvraag Uitvoeren",
                    "detail": "Bij keuze voor MIA: dien binnen 3 maanden na opdrachtbevestiging in via Mijn RVO met offerte en technische specificatie."
                }
            ],
            "nlBestPractice": "Stuur bij GWW- en bouwklanten altijd eerst de 'Emissieloos Bouwmaterieel Beslischeck' uit: (1) Al besteld -> alleen MIA mogelijk; (2) Nog niet besteld -> reken SSEB vs. MIA + KIA door; (3) Vergeet de bouwplaats-accu (4316/270406) en SPRILA-lader op de werf niet.",
            "stackingLinks": [
                {
                    "label": "Regel direct stroom op de bouwplaats via Mobiele Accu's (4316 / Biopropaan F 4317)",
                    "relation": "Combineren",
                    "targetModuleId": 37
                },
                {
                    "label": "Bekijk wegtransport, waterstoftrucks en SPRILA-laadpleinen",
                    "relation": "Combineren",
                    "targetModuleId": 38
                },
                {
                    "label": "Bewaak de 3-maanden termijn en verplichtingenbewijs bij machine-orders",
                    "relation": "Vervolgstap",
                    "targetModuleId": 47
                }
            ]
        },
        "scenes": [
            {
                "title": "1. De 2026-impuls voor emissieloze bouwmachines",
                "durationSec": 75,
                "citation": "RVO Milieulijst 2026 (E 3413, E 3421, E 3422, E 3351)",
                "spokenText": "Door de stikstofimpasse en gemeentelijke aanbestedingseisen elektrificeren bouw-, grondverzet- en groenbedrijven in hoog tempo. In tweeduizend zesentwintig geeft de Milieulijst daar twee forse duwen aan. Allereerst is voor elektrische mobiele werktuigen onder code E drieduizend vierhonderddertien de grondslag verhoogd naar negentig procent van het investeringsbedrag. Daarnaast introduceert RVO drie nieuwe codes: de elektrische funderingsmachine, de mobiele rijplatenreiniger op truckchassis en de elektrische maaiboot.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Emissieloos Bouwmaterieel op Milieulijst 2026",
                    "subheading": "Belangrijkste codes en grondslagverruiming per 1 januari 2026",
                    "items": [
                        {"label": "E 3413 Mobiel werktuig", "value": "27% MIA (90% basis)", "note": "Grondslag verhoogd naar 90% van investeringsbedrag in 2026", "tone": "success"},
                        {"label": "E 3422 Funderingsmachine", "value": "Nieuw in 2026 (27%)", "note": "Elektrisch aangedreven zware funderings- en heimachines", "tone": "primary"},
                        {"label": "E 3421 Rijplatenreiniger", "value": "Nieuw in 2026 (27%)", "note": "Mobiele reinigingsinstallatie op elektrisch/schoon truckchassis", "tone": "primary"},
                        {"label": "E 3351 Maaiboot", "value": "Nieuw in 2026 (27%)", "note": "Elektrisch aangedreven maaiboot voor waterbeheer", "tone": "success"}
                    ],
                    "callout": "Let op de E-lettercode: alle vier geven 27% MIA, zonder Vamil."
                }
            },
            {
                "title": "2. Elektrisch vs. Waterstof werktuigen & positieve keuzes",
                "durationSec": 70,
                "citation": "RVO Milieulijst 2026, Hfdst. 3; Schone Lucht Akkoord",
                "spokenText": "Niet voor elke klus op een afgelegen bouwplaats is een batterijmachine haalbaar. Zware kranen of machines die zestien uur per dag draaien kiezen steeds vaker voor waterstof-brandstofcelaandrijving of hybride-elektrische oplossingen met verwisselbare accupakketten. Let goed op bij de aanschaf: alleen de volledig emissieloze elektrische of waterstofaandrijving kwalificeert. Een dieselhybride machine of een Stage V-dieselmachine met roetfilter komt onder E drieduizend vierhonderddertien niet in aanmerking.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Technische Eisen voor Mobiele Werktuigen (E 3413 e.v.)",
                    "subheading": "Wat kwalificeert wél en wat valt erbuiten?",
                    "items": [
                        {"label": "Aandrijving", "value": "100% Elektrisch of H2", "note": "Geen dieselverbrandingsmotor of plug-in dieselhybride", "tone": "success"},
                        {"label": "Werkomgeving", "value": "Open lucht / stal / vaartuig", "note": "Werkzaamheden uitvoeren, niet zijnde goederen-/personenvervoer", "tone": "primary"},
                        {"label": "Uitgesloten intern transport", "value": "Geen hef-/reachtrucks", "note": "Pallet-, reach- en heftrucks vallen expliciet buiten E 3413", "tone": "danger"},
                        {"label": "Staat van de machine", "value": "Fiscaal nieuw", "note": "Ombouw van bestaande dieselmachine kan alleen als aanpassingskosten", "tone": "warning"}
                    ],
                    "callout": "Heftrucks voor het magazijn of erf vallen altijd af voor E 3413 — wijs klanten daar op tijd op."
                }
            },
            {
                "title": "3. De harde 2026-keuze: SSEB versus MIA\\Vamil",
                "durationSec": 80,
                "citation": "Aanwijzingsregeling 2009 art. 2a; EY & RVO Milieulijst 2026",
                "spokenText": "De allerbelangrijkste regel voor tweeduizend zesentwintig is het samenloopverbod met de SSEB, de Subsidieregeling Schoon en Emissieloos Bouwmaterieel. In het verleden probeerden ondernemers beide regelingen te combineren, maar artikel twee-a van de Aanwijzingsregeling sluit dat nu keihard uit. Bovendien verschillen de spelregels totaal: SSEB moet je aanvragen vóór je de koopovereenkomst tekent, terwijl MIA achteraf binnen drie maanden ná de bestelling kan.",
                "slide": {
                    "type": "signals",
                    "heading": "SSEB (Cash) versus MIA (Fiscaal) in 2026",
                    "subheading": "Samenloop is verboden — de bestelstatus bepaalt vaak de route",
                    "items": [
                        {"label": "Timing SSEB", "value": "Vóór bestelling aanvragen", "note": "Al getekend? SSEB onmogelijk -> stap direct over op MIA", "tone": "warning"},
                        {"label": "Grondslag SSEB", "value": "% over meerkosten", "note": "Meestal 30%–40% over prijsverschil t.o.v. dieselmachine", "tone": "primary"},
                        {"label": "Grondslag MIA E 3413", "value": "27% aftrek over 90%", "note": "Circa 6,27% netto Vpb-besparing (25,8%) over hele aanschaf", "tone": "success"},
                        {"label": "Samenloopverbod", "value": "Art. 2a verboden", "note": "Dubbel aanvragen leidt tot intrekking en mogelijke boeterente", "tone": "danger"}
                    ],
                    "callout": "Is het prijsverschil met diesel heel groot? Dan wint SSEB bijna altijd van MIA!"
                }
            },
            {
                "title": "4. Rekenvoorbeeld: €280.000 graafmachine + wisselaccu",
                "durationSec": 75,
                "citation": "Subvention GWW-Rekenmodel 2026",
                "spokenText": "Laten we rekenen aan een elektrische rupsgraafmachine van tweehonderdtachtigduizend euro, waar een dieselvariant honderdvijfenzestigduizend euro kost. De meerkosten zijn honderdvijftienduizend euro. Haalt een MKB-aannemer vóór bestelling dertig procent SSEB, dan krijgt hij vierendertigduizend vijfhonderd euro cash op de rekening. Is het SSEB-budget leeg of is de machine al besteld, dan levert E drieduizend vierhonderddertien bij negentig procent grondslag nog steeds ruim zeventienduizend vijfhonderd euro Vpb-besparing op.",
                "slide": {
                    "type": "case-math",
                    "heading": "Casus E-Graafmachine (€280k vs. €165k Diesel)",
                    "subheading": "Cash-subsidie (SSEB) naast Fiscaal Vangnet (MIA E 3413)",
                    "items": [
                        {"label": "SSEB-route (vóór order)", "value": "€34.500 cash (MKB)", "note": "30% over €115.000 meerkosten; rechtstreeks op bankrekening", "tone": "success"},
                        {"label": "MIA-route (90% basis)", "value": "€17.554 Vpb (25,8%)", "note": "€252.000 × 27% MIA = €68.040 aftrek (indien winst voldoende)", "tone": "primary"},
                        {"label": "Plus KIA (kleine investering)", "value": "Tot +€6.300 extra", "note": "Als totale jaarlijkse investeringen binnen KIA-staffel blijven", "tone": "warning"},
                        {"label": "Conclusie", "value": "SSEB eerst, MIA als 2e", "note": "Check eerst SSEB-budget; gebruik MIA als backup of bij snelle koop", "tone": "neutral"}
                    ],
                    "callout": "Bij lage meerkosten t.o.v. diesel kan MIA (over 90% hele prijs) soms wél winnen van SSEB!"
                }
            },
            {
                "title": "5. Valkuilen bij wisselaccu's, laadinfra en tweedehands chassis",
                "durationSec": 65,
                "citation": "RVO Milieulijst 2026 (E 3413 / D 3721 vervallen)",
                "spokenText": "Let in de bouwpraktijk op twee technische grenzen. Ten eerste mag het depot-laadpunt voor de bouwmachines niet meer in de MIA worden meegemeld omdat code D drieduizend zevenhonderdeenentwintig is vervallen; stuur laadpunten door naar SPRILA. Ten tweede worden losse verwisselbare accupakketten en bouwplaats-accupacks apart getoetst onder vierduizend driehonderdzestien of EIA, niet automatisch onder de machineprijs tenzij ze vast op het werktuig horen.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Praktische Valkuilen bij Elektrisch Bouwmaterieel",
                    "subheading": "Fouten die wekelijks bij RVO-controles opduiken",
                    "items": [
                        {"label": "Laadpaal in de machine-factuur", "value": "D 3721 is vervallen", "note": "Laadinfra niet meeclaimen onder E 3413; haal uit factuur -> SPRILA", "tone": "danger"},
                        {"label": "Ombouw dieselmachine", "value": "Alleen ombouwkosten", "note": "De aanschaf van de oude dieselkraan zelf is nooit subsidiabel", "tone": "warning"},
                        {"label": "Geen 3-mnd marge na order", "value": "Te laat bij levering", "note": "Levertijden voor e-kranen zijn 6–12 mnd; meld direct na tekenen!", "tone": "danger"}
                    ],
                    "callout": "Levertijd e-machines = vaak 9 maanden! Wie wacht op de factuur is altijd 6 maanden te laat."
                }
            },
            {
                "title": "6. Ketenaanpak op de emissieloze bouwplaats",
                "durationSec": 70,
                "citation": "Subvention Ketenaanpak Bouw & Infra 2026",
                "spokenText": "Een emissieloze machine staat nooit op zichzelf op de bouwplaats. Kijk bij elke GWW-klant direct naar het complete ecosysteem: de graafmachine of funderingsmachine onder SSEB of E drieduizend vierhonderddertien, de mobiele bouwaccu of biopropaan-aggregaat voor het bijladen op de bouwplaats, de oplaadkluizen voor accugereedschap en de transportvrachtwagen of SPRILA-laadpaal op de werf. Zo bouw je voor de klant één sluitend financieringsplan.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Bouwplaats-Ecosysteem: De Juiste Regeling per Onderdeel",
                    "subheading": "Maximaliseer alle beschikbare potjes zonder verboden overlap",
                    "items": [
                        {"label": "1. Graaf- / Funderingsmachine", "value": "SSEB óf MIA E 3413/3422", "note": "Kies vóór bestelling; MIA-grondslag nu 90% in 2026", "tone": "success"},
                        {"label": "2. Bouwplaats-stroom", "value": "MIA 4316 / F 4317 / EIA", "note": "Accu ≤30 kVA (4316), >30 kVA (EIA 270406) of biopropaan (F 4317)", "tone": "primary"},
                        {"label": "3. Handgereedschap-kluis", "value": "MIA F 3211 (45% + Vamil)", "note": "Nieuwe 2026-code voor veilige oplaadkluizen op locatie", "tone": "success"},
                        {"label": "4. Werf-laadinfrastructuur", "value": "SPRILA (€87,5 mln)", "note": "Vervangt het vervallen MIA D 3721; aanvragen vóór bestelling!", "tone": "warning"}
                    ],
                    "callout": "Eén geïntegreerde check bespaart bouw- en infrabedrijven al snel €30k–€100k per investeringsronde."
                }
            }
        ],
        "quiz": [
            {
                "question": "Hoe hoog is in 2026 het deel van het investeringsbedrag dat bij een elektrisch aangedreven mobiel werktuig (code E 3413) in aanmerking komt voor MIA?",
                "options": [
                    "50% van het investeringsbedrag",
                    "75% van het investeringsbedrag",
                    "90% van het investeringsbedrag",
                    "100% zonder enige beperking"
                ],
                "correct": 2,
                "explanation": "Per 1 januari 2026 is het bedrag waarvoor ondernemers belastingvoordeel krijgen bij elektrische mobiele werktuigen (E 3413) verhoogd naar 90% van het investeringsbedrag.",
                "citation": "RVO Wijzigingen Milieulijst 2026"
            },
            {
                "question": "Wat geldt in 2026 voor de combinatie van de SSEB-subsidie (Schoon en Emissieloos Bouwmaterieel) en MIA\\Vamil op dezelfde bouwmachine?",
                "options": [
                    "Ze mogen onbeperkt gestapeld worden zolang de KIA niet wordt gebruikt",
                    "Samenloop tussen SSEB en MIA\\Vamil is in 2026 uitgesloten; je moet vóór de bestelling kiezen",
                    "MIA mag wel bovenop SSEB, maar alleen Vamil is uitgesloten",
                    "Je mag beide aanvragen als je de machine least"
                ],
                "correct": 1,
                "explanation": "Op basis van art. 2a van de Aanwijzingsregeling is samenloop tussen SSEB en MIA\\Vamil op hetzelfde bedrijfsmiddel in 2026 uitgesloten.",
                "citation": "EY Milieulijst 2026; Nextens 2026; Aanwijzingsregeling art. 2a"
            },
            {
                "question": "Welke van de volgende voertuigen/machines is expliciet uitgesloten van code E 3413 op de Milieulijst 2026?",
                "options": [
                    "Een elektrische minigraver op rupsbanden",
                    "Een elektrische wiellader op een bouwplaats",
                    "Een elektrische heftruck, reachtruck of pallettruck voor intern goederenvervoer",
                    "Een elektrische sloophamer op rupsonderstel in de open lucht"
                ],
                "correct": 2,
                "explanation": "Code E 3413 sluit werkzaamheden voor goederen- of personenvervoer én expliciet pallet-, reach- en heftrucks uit.",
                "citation": "RVO Milieulijst 2026, code E 3413"
            },
            {
                "question": "Welke drie nieuwe mobiele werktuigen/machines zijn per 2026 nieuw toegevoegd aan Hoofdstuk 3 van de Milieulijst?",
                "options": [
                    "Elektrische bestelauto, elektrische heftruck en diesel-hybride kraan",
                    "Elektrische funderingsmachine (E 3422), mobiele reinigingsinstallatie voor rijplaten (E 3421) en elektrische maaiboot (E 3351)",
                    "Walstroominstallatie op de kade en zware DC-laadpaal",
                    "Elektrische betonmixer (diesel-hybride) en agrarische mestrobot"
                ],
                "correct": 1,
                "explanation": "Per 2026 zijn o.a. de elektrische maaiboot (E 3351), mobiele reinigingsinstallatie voor rijplaten op een truckchassis (E 3421) en elektrische funderingsmachine (E 3422) nieuw op de Milieulijst opgenomen.",
                "citation": "RVO Milieulijst 2026; Subvention Overzicht nieuwe codes 2026"
            },
            {
                "question": "Een aannemer tekende vorige week al een bindende koopovereenkomst voor een elektrische shovel van €240.000 zonder SSEB aan te vragen. Wat is je directe advies?",
                "options": [
                    "Laat de leverancier de koopovereenkomst antidateren na een nieuwe SSEB-aanvraag",
                    "SSEB is definitief niet meer mogelijk na opdrachtverstrekking; dien binnen 3 maanden na de besteldatum een MIA-melding in onder code E 3413",
                    "Wacht tot de shovel over 8 maanden wordt geleverd en meld dan pas MIA",
                    "Vraag 40% EIA aan omdat elektrische shovels op de Energielijst staan"
                ],
                "correct": 1,
                "explanation": "SSEB vereist aanvraag vóór de koopverplichting; antidateren is fraude. Omdat MIA achteraf binnen 3 maanden na besteldatum gemeld wordt, vormt code E 3413 hier de volwaardige fiscale oplossing.",
                "citation": "RVO Voorwaarden SSEB en MIA\\Vamil 2026"
            },
            {
                "question": "Hoeveel permanente Vpb-besparing levert E 3413 (27% MIA over 90% grondslag) bij 25,8% Vpb op bij een elektrische bouwmachine van €200.000?",
                "options": [
                    "€12.539 (circa 6,27% van €200.000)",
                    "€23.220 (circa 11,61% van €200.000)",
                    "€28.320 (circa 14,16% van €200.000)",
                    "€20.640 (circa 10,32% van €200.000)"
                ],
                "correct": 0,
                "explanation": "Grondslag = 90% × €200.000 = €180.000. MIA = 27% × €180.000 = €48.600 aftrek. Bij 25,8% Vpb bespaart dit €48.600 × 25,8% = €12.538,80 (~6,27%). Omdat E geen Vamil biedt, is er geen extra Vamil-voordeel.",
                "citation": "RVO Milieulijst 2026 (E 3413); Subvention Rekenschema"
            }
        ],
        "onePager": [
            {"title": "2026 Grondslag naar 90%", "body": "Voor elektrische mobiele werktuigen (E 3413) geldt in 2026 een verhoogde subsidiabele grondslag van 90% (27% MIA, zonder Vamil)."},
            {"title": "Drie Nieuwe Codes 2026", "body": "E 3422 (elektrische funderingsmachine), E 3421 (mobiele rijplatenreiniger op truckchassis) en E 3351 (elektrische maaiboot)."},
            {"title": "Samenloop SSEB Verboden", "body": "Geen dubbele steun (art. 2a): kies vóór opdracht tussen SSEB (cash vooraf over meerkosten) óf MIA\\Vamil (27% achteraf over 90%)."},
            {"title": "Al Besteld? MIA Redt!", "body": "Heeft de klant al getekend zonder SSEB-aanvraag, dan biedt MIA binnen 3 maanden na de besteldatum direct alsnog ca. 6,3% Vpb-voordeel."},
            {"title": "Heftrucks Uitgesloten", "body": "Pallettrucks, reachtrucks en heftrucks voor intern goederenvervoer vallen expliciet buiten E 3413 (alleen KIA mogelijk)."},
            {"title": "Geen Dieselhybride", "body": "Alleen 100% elektrische of waterstofaangedreven werktuigen komen in aanmerking; Stage V-diesel of dieselhybride niet."},
            {"title": "Depot-laadpalen naar SPRILA", "body": "Oplaadpunten (oude D 3721) zijn vervallen uit de MIA; vraag voor laadpalen op het terrein vooraf SPRILA-subsidie aan."},
            {"title": "Levertijd-waarschuwing", "body": "Bouwmachines kennen vaak 6–12 maanden levertijd. Meld binnen 3 maanden na bestelling, anders is MIA definitief verloren!"}
        ]
    }
])

MODULES.extend([
    {
        "id": 37,
        "code": "Module 37",
        "scheme": "MIA\\Vamil",
        "track": "Emissieloze Bouw, Mobiliteit & Logistiek",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Mobiele Accu's, Bouwplaats-Laadcontainers & Vervanging Dieselaggregaten",
        "durationSec": 435,
        "durationLabel": "7:15",
        "estManualReadMin": 64,
        "teams": ["Alle teams", "Industrie", "Vastgoed", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Milieulijst 2026 (4316, F 4317, F 3211, D 3721 vervallen); RVO Energielijst 2026 (270406, 260101, 251118)",
        "legalBasis": "Wet IB 2001 art. 3.42a en art. 3.31; Aanwijzingsregeling 2009 bijlage Milieulijst 2026 (4316, F 4317, F 3211) en Energielijst 2026 (270406 / 260101)",
        "context": {
            "policyWhy": "Wie op de bouwplaats overstapt op elektrische kranen en gereedschappen loopt vrijwel direct aan tegen netcongestie of het ontbreken van een bouwaansluiting. Traditiegetrouw staan er dan stinkende dieselaggregaten te draaien. De Milieulijst 2026 stimuleert schone alternatieven voor tijdelijke stroomvoorziening scherp afgebakend op vermogen: kleinere verplaatsbare accupakketten (2–30 kVA onder code 4316), nieuwe aggregaten op biopropaan (F 4317, 45% MIA + 75% Vamil) en veilige oplaadkluizen voor handgereedschap (F 3211), terwijl zwaardere mobiele laadcontainers (>30 kVA) en vaste netopslag naar EIA (270406 / 260101) verwijzen.",
            "clientSignals": [
                "\"We kopen drie verplaatsbare accukoffers van 15 kVA voor onze servicebussen in plaats van kleine benzineaggregaten\" → Perfect voor MIA code 4316! Check dat het om lithium/loodvrije accu's gaat en dat de 3-maanden termijn loopt.",
                "\"De aannemer heeft een verplaatsbare accutainer van 180 kVA / 400 kWh besteld als mobiel laadplein\" → Direct omsturen! Alles boven de 30 kVA valt buiten MIA 4316 en moet naar EIA-code 270406 (40% aftrek).",
                "\"Waarom krijgen we in 2026 geen MIA meer op onze mobiele 150 kW snellaadpaal op de werf?\" → Leg uit: code D 3721 (oplaadpunt voor zware voertuigen/werktuigen) is in 2026 geschrapt; vraag voortaan SPRILA aan vóór bestelling!",
                "\"Voor zwaar piekwerk op afgelegen dijken hebben we naast een batterij een nieuw aggregaat op biopropaan nodig\" → Topnieuws 2026! Code F 4317 (aggregaat op biopropaan) is nieuw toegevoegd met 45% MIA + 75% Vamil.",
                "\"We plaatsen brandveilige oplaadkluizen in de bouwkeet om accu's van boormachines en slijptollen veilig op te laden\" → Check de nieuwe 2026-code F 3211 (45% MIA + 75% Vamil)!",
                "\"We willen thuisaccu's op de zaak zetten als buffer voor de elektrische busjes thuis bij monteurs\" → Pas op: code 4316 sluit thuisaccu's en vaste bestuurdersplaats-accu's uit, en stationaire opslag aan het bedrijfsnet vereist EIA 260101 of EIA 251118 (>15 kW PV)."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Bouwplaatspakket ≤30 kVA + Oplaadkluizen + Biopropaan",
                    "title": "MKB-infrabedrijf vervangt 4 dieselaggregaten en keetlaadstations",
                    "sector": "GWW / Infra (Vpb 25,8%)",
                    "investment": "€48.000 voor twee verplaatsbare 20 kVA accu's (code 4316), €32.000 voor een biopropaan-aggregaat (F 4317) en €18.000 voor drie brandveilige oplaadkluizen (F 3211)",
                    "calculation": "F 4317 + F 3211 (€50.000 samen) onder F-code: 45% MIA = €22.500 aftrek (€5.805 Vpb) + 75% Vamil (€37.500 direct in jaar 1 -> ~€1.100 NCW-rente). Code 4316 (€48.000): 36% MIA = €17.280 aftrek (€4.458 Vpb) + Vamil/KIA-effect.",
                    "outcome": "Ruim €11.363 belasting- en liquiditeitsvoordeel (plus ca. €7.100 indien KIA 28% van toepassing is), mits laadinfra boven 30 kVA buiten de MIA-melding blijft."
                },
                {
                    "label": "Casus B — Grensoverschrijding >30 kVA: Foutief MIA vs. EIA 270406",
                    "title": "Zware 120 kVA mobiele batterijcontainer (320 kWh) op de bouwplaats",
                    "sector": "Bouw & Verhuur (Vpb 25,8%)",
                    "investment": "€240.000 besteld op 05-05-2026 voor mobiele laadcontainer van 120 kVA + snellader",
                    "calculation": "Een foutieve melding onder MIA 4316 wordt door RVO 100% afgewezen omdat 120 kVA boven de harde bovengrens van 30 kVA ligt. Tijdig schakelen naar EIA-code 270406 (verplaatsbaar accupakket >30 kVA) geeft 40% × €240.000 = €96.000 extra winstaftrek.",
                    "outcome": "€24.768 netto Vpb-besparing veiliggesteld door vóór de melding op de 30 kVA-knip te toetsen; let op uitsluiting bij SSEB!"
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 (Kritiek)",
                    "title": "De 30 kVA-bovengrens bij code 4316 negeren",
                    "risk": "Code 4316 is strikt afgebakend op 2 t/m 30 kVA. Bouwplaats-laadcontainers van 45, 100 of 300 kVA die foutief onder 4316 worden gemeld, worden afgewezen — en na de 3-maanden termijn kun je niet meer overstappen naar EIA 270406.",
                    "recovery": "Check het kVA-vermogen op het typeplaatje en de offerte: ≤30 kVA = MIA 4316; >30 kVA = EIA 270406 (of 260101 bij stationaire opslag)."
                },
                {
                    "rank": "#2 (Hoog)",
                    "title": "Loodaccu's, thuisaccu's of vervangingsaccu's aanmelden",
                    "risk": "Code 4316 sluit loodhoudende accu's, thuisaccu's, accu's die een bestaand accupakket vervangen en accu's voor werktuigen met een vaste bestuurdersplaats uit.",
                    "recovery": "Verifieer de batterijchemie (LiFePO4/LFP of NMC, loodvrij) en bevestig schriftelijk dat het een verplaatsbare nieuw-investering ter vervanging van een brandstofaggregaat betreft."
                },
                {
                    "rank": "#3 (Samenloop)",
                    "title": "Vaste laadpalen (vervallen D 3721) of SSEB-batterijen dubbel claimen",
                    "risk": "Wie een batterijpakket of snellaadunit al via SSEB subsidieert (bijv. mobiele batterij voor bouwmaterieel) of een geschrapte D 3721-laadpaal onder 4316 probeert te schuiven, riskeert integrale afwijzing.",
                    "recovery": "Scheid vaste laadpalen (SPRILA vooraf!) en SSEB-gefinancierde batterijcontainers streng van zelfstandige 4316/4317/3211-meldingen."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1: Vermogen & Functie Bepalen",
                    "detail": "Noteer het exacte continuvermogen (kVA), opslagcapaciteit (kWh), batterijchemie (loodvrij) en of de unit verplaatsbaar is of vast op een bedrijfsnet staat."
                },
                {
                    "step": "Stap 2: Juiste Code of Regeling Selecteren",
                    "detail": "2–30 kVA verplaatsbaar -> MIA 4316; >30 kVA verplaatsbaar -> EIA 270406; stationair met PV >15 kW -> EIA 251118/260101; biopropaan -> MIA F 4317; laadkluis -> F 3211."
                },
                {
                    "step": "Stap 3: SSEB- & SPRILA-Afbakening Checken",
                    "detail": "Verifieer dat de accu of snellader niet al in een SSEB- of SPRILA-aanvraag zit; laadpalen zelf vallen in 2026 buiten MIA."
                },
                {
                    "step": "Stap 4: Aggregaat-Vervangingsbewijs Vastleggen",
                    "detail": "Documenteer voor MIA 4316 dat het in de betreffende sector gangbaar is om een diesel- of benzineaggregaat te gebruiken en dat geen oud accupakket wordt vervangen."
                }
            ],
            "nlBestPractice": "Vraag bij elke aannemer of installateur die 'een bouwplaatsaccu' noemt als eerste: 'Hoeveel kVA is de omvormer en wordt hij verplaatst tussen projecten?' Met die ene vraag voorkom je de meest gemaakte fout in de bouwsector: MIA 4316 melden waar EIA 270406 of 260101 verplicht is.",
            "stackingLinks": [
                {
                    "label": "Bekijk de regels voor stationaire batterijen onder EIA Code 260101",
                    "relation": "Alternatief",
                    "targetModuleId": 23
                },
                {
                    "label": "Koppel bouwplaats-accu's aan emissieloze bouwmachines (E 3413 / E 3422)",
                    "relation": "Combineren",
                    "targetModuleId": 36
                },
                {
                    "label": "Regel laadpleinen op het eigen depot via SPRILA (ter vervanging van D 3721)",
                    "relation": "Vervolgstap",
                    "targetModuleId": 38
                }
            ]
        },
        "scenes": [
            {
                "title": "1. Van dieselaggregaat naar schone bouwplaatstroom",
                "durationSec": 75,
                "citation": "RVO Milieulijst 2026 (4316, F 4317, F 3211)",
                "spokenText": "Een elektrische graafmachine op de bouwplaats heeft een betrouwbare stroombron nodig, zeker als netcongestie een bouwaansluiting maanden vertraagt. Voor tweeduizend zesentwintig biedt de Milieulijst drie krachtige instrumenten om dieselaggregaten uit te faseren: verplaatsbare accupakketten onder code vierduizend driehonderdzestien, de gloednieuwe code F vierduizend driehonderdzeventien voor aggregaten op biopropaan met vijfenveertig procent MIA plus Vamil, en code F drieduizend tweehonderdelf voor brandveilige oplaadkluizen van elektrisch handgereedschap.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Bouwplaats-Stroomvoorziening op Milieulijst 2026",
                    "subheading": "Drie specifieke MIA\\Vamil-routes als alternatief voor diesel",
                    "items": [
                        {"label": "Code 4316 (2–30 kVA)", "value": "Verplaatsbare accu", "note": "Loodvrij, vervangt dieselaggregaat (incl. evt. snellaadsysteem/PV)", "tone": "primary"},
                        {"label": "Code F 4317 (Nieuw 2026)", "value": "45% MIA + 75% Vamil", "note": "Aggregaat op biopropaan (naast bestaande biogasaggregaten)", "tone": "success"},
                        {"label": "Code F 3211 (Nieuw 2026)", "value": "45% MIA + 75% Vamil", "note": "Oplaadkluizen voor elektrisch (hand-)gereedschap op locatie", "tone": "success"},
                        {"label": "Code D 3721 (Vervallen)", "value": "Naar SPRILA", "note": "Vaste laadpunten zware voertuigen/werktuigen geschrapt uit MIA", "tone": "danger"}
                    ],
                    "callout": "Let op: de grens van 30 kVA bij code 4316 is keihard — daarboven geldt EIA!"
                }
            },
            {
                "title": "2. De harde kVA-grens: MIA 4316 versus EIA 270406 / 260101",
                "durationSec": 80,
                "citation": "RVO Milieulijst 2026 toelichting 4316; Energielijst 2026 (270406 / 260101)",
                "spokenText": "Laten we die vermogensknip kristalhelder maken, want hier gaat het wekelijks mis. Heeft de verplaatsbare accu een vermogen tussen twee en dertig kilovoltampère? Dan hoort hij onder Milieulijst vierduizend driehonderdzestien, eventueel samen met eigen zonnepanelen die uitsluitend het accupakket voeden. Is het vermogen groter dan dertig kVA, zoals bij een grote laadcontainer van honderdvijftig kVA? Dan verwijst RVO jou rechtstreeks naar EIA-code tweehonderdzeventigduizend vierhonderdzes!",
                "slide": {
                    "type": "rules-list",
                    "heading": "De KVA- & Functie-Scheidslijn voor Accu's 2026",
                    "subheading": "Kies het juiste loket op basis van vermogen en opstelling",
                    "items": [
                        {"label": "2 t/m 30 kVA verplaatsbaar", "value": "MIA Code 4316", "note": "Verbod op lood, vervanging oude accu, thuisaccu of machine-accu", "tone": "success"},
                        {"label": ">30 kVA verplaatsbaar", "value": "EIA Code 270406", "note": "40% EIA-aftrek voor zware mobiele bouwplaats-accupakketten", "tone": "primary"},
                        {"label": "Stationair aan eigen PV", "value": "Code 251118 (≥5 kW / ≥15 kWh)", "note": "Gekoppeld aan duurzame opwek >15 kWp op zelfde netaansluiting", "tone": "neutral"},
                        {"label": "Stationair netbalancering", "value": "EIA Code 260101", "note": "Overtollige duurzame stroomopslag (zie Module 23)", "tone": "warning"}
                    ],
                    "callout": "Check vóór melding het typeplaatje van de omvormer: 30 kVA is de exacte grens!"
                }
            },
            {
                "title": "3. Nieuwe 2026-kansen: Biopropaan F 4317 & Laadkluizen F 3211",
                "durationSec": 70,
                "citation": "RVO Wijzigingen Milieulijst 2026 (F 4317, F 3211)",
                "spokenText": "Twee aanwinsten op de Milieulijst tweeduizend zesentwintig verdienen een vaste plek in jouw klantgesprek: F vierduizend driehonderdzeventien en F drieduizend tweehonderdelf. Beide dragen de hoogste lettercode F: vijfenveertig procent MIA plus vijfenzeventig procent Vamil. Biopropaan-aggregaten bieden bouwbedrijven continu vermogen waar batterijen tekortschieten, zonder fossiele dieseluitstoot. En oplaadkluizen met PGS-37-achtige brandveiligheid voorkomen accubranden op de bouwplaats.",
                "slide": {
                    "type": "signals",
                    "heading": "Nieuwe Bouwplaatsparels met F-Code (45% MIA + 75% Vamil)",
                    "subheading": "Waar herken je F 4317 en F 3211 direct bij bouwklanten?",
                    "items": [
                        {"label": "Biopropaan-aggregaat (F 4317)", "value": ">14% netto voordeel", "note": "Verplicht aantoonbaar biopropaan; ideaal voor hybride bouwplaats", "tone": "success"},
                        {"label": "Oplaadkluizen gereedschap (F 3211)", "value": "45% MIA + 75% Vamil", "note": "Alleen voor elektrisch (hand-)gereedschap, excl. gereedschap zelf", "tone": "primary"},
                        {"label": "Combi met zonnepanelen", "value": "Uitsluitend voor accu", "note": "Bij 4316 mogen PV-panelen mee als ze alléén de accu voeden", "tone": "neutral"},
                        {"label": "Samenloop SSEB let-op", "value": "Geen dubbele steun", "note": "Check of een mobiele accu al via SSEB wordt gesubsidieerd", "tone": "warning"}
                    ],
                    "callout": "Oplaadkluis F 3211 is vaak maar €6.000–€12.000 per stuk, dus bundel ze in één order ≥€2.500!"
                }
            },
            {
                "title": "4. Rekenvoorbeeld: bouwplaatscontainer vs. aggregaatset",
                "durationSec": 75,
                "citation": "Subvention Bouw & Infra Rekenvoorbeelden 2026",
                "spokenText": "Bekijk het financiële verschil bij een typisch infraproject. Koopt een aannemer voor achtenveertigduizend euro twee twintig-kVA-accu's plus vijftigduizend euro aan een biopropaan-aggregaat en oplaadkluizen, dan levert de MIA-Vamil ruim elfduizend driehonderd euro direct plus Vamil-voordeel op. Koopt dezelfde aannemer daarentegen één honderdtwintig-kVA-batterijcontainer van tweehonderdveertigduizend euro, dan levert juist EIA tweehonderdzeventigduizend vierhonderdzes vierentwintigduizend zevenhonderdachtenzeventig euro belastingvoordeel op.",
                "slide": {
                    "type": "case-math",
                    "heading": "Rekencasus: Klein Pakket (MIA) vs. Zware Container (EIA)",
                    "subheading": "Netto Vpb-effect bij 25,8% winstbelasting",
                    "items": [
                        {"label": "2× 20 kVA accu (4316)", "value": "€48.000 investering", "note": "36% MIA = €17.280 aftrek -> €4.458 Vpb (plus Vamil/KIA)", "tone": "primary"},
                        {"label": "F 4317 + F 3211 (F-code)", "value": "€50.000 investering", "note": "45% MIA + 75% Vamil -> ~€6.905 gecombineerd NCW-voordeel", "tone": "success"},
                        {"label": "120 kVA container (270406)", "value": "€240.000 investering", "note": ">30 kVA valt in 40% EIA = €96.000 aftrek -> €24.768 Vpb", "tone": "primary"},
                        {"label": "KIA-bonus MKB", "value": "Tot +28% aftrek", "note": "Zowel MIA als EIA stapelen volledig met de KIA-staffel", "tone": "neutral"}
                    ],
                    "callout": "Een mobiel snellaadsysteem bij 4316 telt mee zolang de accu zelf tussen 2 en 30 kVA blijft."
                }
            },
            {
                "title": "5. Valkuilen: thuisaccu's, vervangen & vaste laadpalen",
                "durationSec": 70,
                "citation": "RVO Milieulijst 2026 (4316 toelichting & D 3721 vervallen)",
                "spokenText": "Vier afwijzingsgronden komen bij bouwplaatsaccu's herhaaldelijk voor. Ten eerste: thuisaccu's bij een directeur of monteur thuis zijn expliciet uitgesloten van vierduizend driehonderdzestien. Ten tweede: vervanging van een versleten accupakket komt niet in aanmerking. Ten derde: accu's die vast op een werktuig met bestuurdersplaats zitten vallen onder machinecodes, niet onder vierduizend driehonderdzestien. En ten vierde: vaste snelladers voor voertuigen horen sinds tweeduizend zesentwintig in de SPRILA.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top 4 Afwijzingen bij Accu's & Tijdelijke Stroom",
                    "subheading": "Waar RVO-beoordelaars bij controle direct een streep door zetten",
                    "items": [
                        {"label": "Thuisaccu of vervanging", "value": "Uitgesloten in 4316", "note": "Mag geen oud accupakket vervangen en niet voor thuisopslag dienen", "tone": "danger"},
                        {"label": "Vaste laadpaal in MIA", "value": "D 3721 geschrapt", "note": "Vaste laadpunten gaan naar SPRILA (aanvragen vóór bestelling!)", "tone": "danger"},
                        {"label": "Lood-zuur batterij", "value": "Verboden", "note": "Zowel 4316 als 251118/260101 sluiten vloeibare loodaccu's uit", "tone": "warning"}
                    ],
                    "callout": "Let bij losse laders: een snellaadsysteem mag onder 4316 alleen als integraal onderdeel van het 2–30 kVA pakket."
                }
            },
            {
                "title": "6. Advieschecklist voor elke emissieloze werf",
                "durationSec": 65,
                "citation": "Subvention Bouwplaats-Adviescheck 2026",
                "spokenText": "Vraag bij ieder bouw-, infra- of verhuurbedrijf door naar de complete energieketen op de werf en de bouwplaats. Controleer het kVA-vermogen, splits vaste werfladers richting SPRILA vóór opdrachtverstrekking, zet mobiele containers boven dertig kVA op de EIA-kalender en meld compacte accu's, biopropaan-aggregaten en oplaadkluizen tijdig via Mijn RVO.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Checklist Stroom & Laden op Bouwplaats en Werf",
                    "subheading": "Alle regelingen 2026 zuiver gepositioneerd",
                    "items": [
                        {"label": "1. Werf-laadplein (vast)", "value": "SPRILA vóór opdracht", "note": "MIA D 3721 is weg; check €87,5 mln SPRILA-budget", "tone": "warning"},
                        {"label": "2. Zware accu (>30 kVA)", "value": "EIA 270406 / 260101", "note": "40% EIA binnen 3 mnd na order; check SSEB-uitsluiting", "tone": "primary"},
                        {"label": "3. Compacte accu (2–30 kVA)", "value": "MIA 4316", "note": "Loodvrij, ter vervanging dieselaggregaat, geen thuisaccu", "tone": "success"},
                        {"label": "4. Biopropaan & Kluizen", "value": "MIA F 4317 & F 3211", "note": "45% MIA + 75% Vamil -> combineer met KIA in de aangifte", "tone": "success"}
                    ],
                    "callout": "Vraag altijd eerst naar alle laad- en energiecomponenten op de offerte voordat één handtekening staat."
                }
            }
        ],
        "quiz": [
            {
                "question": "Binnen welk vermogensbereik moet een verplaatsbaar accupakket vallen om in 2026 onder Milieulijst-code 4316 te kwalificeren?",
                "options": [
                    "Minimaal 10 kVA en onbeperkt naar boven",
                    "Ten minste 2 kVA en ten hoogste 30 kVA",
                    "Minimaal 30 kVA en ten hoogste 500 kVA",
                    "Uitsluitend boven 100 kWh batterijcapaciteit"
                ],
                "correct": 1,
                "explanation": "Code 4316 geldt voor verplaatsbare, loodvrije accupakketten met een vermogen van ten minste 2 kVA en ten hoogste 30 kVA; daarboven geldt EIA-code 270406.",
                "citation": "RVO Milieulijst 2026, code 4316"
            },
            {
                "question": "Een wegenbouwer koopt een mobiele batterijcontainer van 120 kVA (300 kWh) om kranen op de bouwplaats te laden. Welke fiscale regeling is van toepassing?",
                "options": [
                    "MIA code 4316",
                    "EIA code 270406 (verplaatsbaar accupakket >30 kVA)",
                    "MIA code D 3721",
                    "Alleen KIA, omdat mobiele batterijen boven 30 kVA nergens op een lijst staan"
                ],
                "correct": 1,
                "explanation": "Boven de 30 kVA valt een verplaatsbaar accupakket buiten MIA 4316; RVO verwijst in de toelichting van 4316 rechtstreeks naar EIA-code 270406.",
                "citation": "RVO Milieulijst 2026, toelichting code 4316"
            },
            {
                "question": "Welke twee nieuwe codes met F-status (45% MIA + 75% Vamil) zijn per 2026 toegevoegd voor bouwplaatsstroom en elektrisch gereedschap?",
                "options": [
                    "Dieselaggregaten met AdBlue (F 4310) en vaste snelladers (F 3721)",
                    "Aggregaten op biopropaan (F 4317) en oplaadkluizen voor elektrisch (hand-)gereedschap (F 3211)",
                    "Thuisaccu's voor ZZP'ers (F 4318) en loodzuur-accucontainers (F 3215)",
                    "Walstroomaggregaten (F 3395) en waterstof-snelladers (F 3722)"
                ],
                "correct": 1,
                "explanation": "In 2026 zijn zowel aggregaten op biopropaan (F 4317) als oplaadkluizen voor elektrisch (hand-)gereedschap (F 3211) nieuw aan de Milieulijst toegevoegd.",
                "citation": "RVO Wijzigingen Milieulijst 2026 (F 4317 / F 3211)"
            },
            {
                "question": "Welke van de volgende toepassingen is expliciet uitgesloten onder MIA code 4316?",
                "options": [
                    "Een verplaatsbare LFP-accu van 15 kVA inclusief zonnepanelen die uitsluitend voor het accupakket dienen",
                    "Een 20 kVA verplaatsbaar accupakket ter vervanging van een benzineaggregaat bij groenwerk",
                    "Een thuisaccu bij de woning van de ondernemer of een accu voor een werktuig met vaste bestuurdersplaats",
                    "Een loodvrij accupakket van 25 kVA inclusief eigen snellaadsysteem"
                ],
                "correct": 2,
                "explanation": "De toelichting bij 4316 sluit thuisaccu's, vervanging van bestaande accupakketten, loodaccu's en accu's voor werktuigen met vaste bestuurdersplaats uit.",
                "citation": "RVO Milieulijst 2026, toelichting 4316"
            },
            {
                "question": "Waar moet een transport- of bouwbedrijf in 2026 terecht voor subsidie op een vast DC-laadpunt op de eigen bedrijfswerf ter vervanging van het geschrapte D 3721?",
                "options": [
                    "Onder EIA code 210000",
                    "Onder de Subsidieregeling Private Laadinfrastructuur bij bedrijven (SPRILA), aan te vragen vóór opdrachtverstrekking",
                    "Onder MIA code E 3413 als onderdeel van de graafmachine",
                    "Onder de Vamil-restcategorie C 3700"
                ],
                "correct": 1,
                "explanation": "Code D 3721 is per 2026 geschrapt omdat bedrijven voor private laadinfrastructuur voor zware voertuigen en mobiele werktuigen de SPRILA kunnen benutten.",
                "citation": "RVO Milieulijst 2026; Nextens 2026"
            },
            {
                "question": "Een bedrijf wil bij code 4316 ook zonnepanelen op de container meefinancieren in de MIA-aanvraag. Wanneer mag dat?",
                "options": [
                    "Altijd, ongeacht waar de zonne-energie naartoe gaat",
                    "Alleen als de zonnepanelen uitsluitend worden gebruikt voor het opladen van dat accupakket",
                    "Nooit, zonnepanelen zijn altijd uitgesloten van de Milieulijst",
                    "Alleen als het vermogen groter is dan 50 kWp"
                ],
                "correct": 1,
                "explanation": "Code 4316 noemt bij onderdeel b expliciet 'al dan niet zonnepanelen die uitsluitend voor het accupakket worden gebruikt'.",
                "citation": "RVO Milieulijst 2026, code 4316 onderdeel b"
            }
        ],
        "onePager": [
            {"title": "De 30 kVA-Grens (4316)", "body": "Verplaatsbare loodvrije accu 2–30 kVA ter vervanging van diesel-/benzineaggregaat = MIA 4316. Boven 30 kVA = EIA 270406!"},
            {"title": "Uitsluitingen Code 4316", "body": "Geen loodaccu's, geen thuisaccu's, geen vervanging van bestaande accu's en geen accu's voor werktuigen met vaste bestuurdersplaats."},
            {"title": "Nieuw: Biopropaan F 4317", "body": "Aggregaten op biopropaan komen in 2026 in aanmerking met 45% MIA + 75% Vamil (naast biogasaggregaten)."},
            {"title": "Nieuw: Laadkluizen F 3211", "body": "Veilige oplaadkluizen voor elektrisch handgereedschap krijgen in 2026 45% MIA + 75% Vamil (drempel €2.500 per melding)."},
            {"title": "Stationaire Opslag", "body": "Vaste bedrijfsopslag aan eigen PV (>15 kW) = code 251118 (≥5 kW / ≥15 kWh); algemene opslag = EIA 260101."},
            {"title": "Vaste Laadinfra -> SPRILA", "body": "Oplaadpunten zware voertuigen/werktuigen (D 3721) zijn vervallen; vraag vóór bestelling SPRILA aan (€87,5 mln budget)."},
            {"title": "PV bij Mobiele Accu", "body": "Zonnepanelen op de accukist/container mogen mee in MIA 4316 mits ze uitsluitend voor dat accupakket worden gebruikt."},
            {"title": "Check SSEB-Samenloop", "body": "Wordt een bouwaccu gesubsidieerd via SSEB? Dan mag je daarop geen MIA of EIA meer stapelen."}
        ]
    },
    {
        "id": 38,
        "code": "Module 38",
        "scheme": "MIA\\Vamil",
        "track": "Emissieloze Bouw, Mobiliteit & Logistiek",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Zero-Emissie Mobiliteit & Logistiek: Bestel-/Vrachtwagens, Laadpleinen & Waterstof",
        "durationSec": 450,
        "durationLabel": "7:30",
        "estManualReadMin": 65,
        "teams": ["Alle teams", "Industrie", "Vastgoed", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Milieulijst 2026 (G 3104, F 3109, F 3112, 3116, 3117, D 3119, F 3120); MAN / Nextens Mobiliteit 2026 (AanZET, SPRILA, SPULA, SWIM)",
        "legalBasis": "Wet IB 2001 art. 3.42a; Aanwijzingsregeling 2009 art. 2a lid f (uitsluiting SWIM) & bijlage Milieulijst 2026 Hfdst. 3; Regeling AanZET / SPRILA / SPULA",
        "context": {
            "policyWhy": "Met de invoering van gemeentelijke zero-emissiezones voor stadslogistiek en de naderende vrachtwagenheffing versnelt de vergroening van bestel- en vrachtwagenparken. De overheid heeft de stimuleringsinstrumenten in 2026 scherp verdeeld: reguliere elektrische personen- en bestelauto's én private zware laadpleinen zijn geschrapt van de Milieulijst (laadpleinen schuiven naar SPRILA/SPULA), terwijl MIA\\Vamil zich in Hoofdstuk 3 concentreert op waterstofauto's en -bestelwagens (G 3104 / F 3109), zero-emissie vrachtwagens/truckmixers (3116 / 3117 als alternatief voor AanZET) en elektrische bakfietsen (D 3119 / F 3120).",
            "clientSignals": [
                "\"We kopen tien elektrische bestelauto's voor onze servicemonteurs — die melden we wel even voor MIA\" → Direct bijsturen! Elektrische bestel- en personenauto's zijn van de Milieulijst verdwenen; check wél waterstof bestelauto's (G 3104) of reguliere KIA!",
                "\"We bestellen drie elektrische 42-tons trekkers en willen zowel AanZET-subsidie als MIA\\Vamil benutten\" → Stop! Voor dezelfde elektrische vrachtwagen zijn AanZET en MIA wettelijk niet combineerbaar; check of AanZET (€78 mln ronde) open is, en houd MIA (code 3116) als vangnet.",
                "\"Ons logistieke bedrijf investeert €400.000 in een privaat DC-laadplein met batterij voor e-trucks\" → D 3721 is per 2026 geschrapt! Verwijs vóór opdracht naar SPRILA (€87,5 mln) of SPULA (publiek ≥550 kW), en EIA 260101 waar batterij zelfstandig past.",
                "\"We willen een waterstofbestelauto of Toyota Hilux H2 kopen onder code G 3104 én SWIM-subsidie aanvragen\" → Verboden samenloop (art. 2a lid f)! Kies vóór aankoop tussen SWIM-subsidie of MIA G 3104 (45% MIA over positieve lijst).",
                "\"We overwegen een vrachtwagen met een waterstofverbrandingsmotor (H2-ICE) in plaats van een brandstofcel\" → Check de nieuwe 2026-norm onder code 3116: een H2-verbrandingsmotor komt alleen in aanmerking bij aantoonbare uitstoot ≤20 g CO2/tonkilometer!",
                "\"We kopen drie elektrische cargobikes voor stadsdistributie en een dierentransport-bakfiets\" → Kijk op de RVO Positieve Lijst voor D 3119 / F 3120 (in 2026 uitgebreid naar bakfietsen voor dierentransport)!"
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Elektrische Trekker: AanZET vs. MIA Code 3116",
                    "title": "Zware e-truck van €380.000 bij uitputting of buiten het AanZET-tijdvak",
                    "sector": "Transport & Logistiek (Vpb 25,8%)",
                    "investment": "€380.000 elektrisch bakwagenchassis (excl. oplaadpunt en excl. losse laadinfra), besteld 10-06-2026",
                    "calculation": "Omdat de AanZET-ronde reeds overtekend is op moment van bestellen, kiest de vervoerder binnen 3 maanden voor MIA code 3116 (grondslag max 90% = €342.000). Bij 27% MIA geeft dit €92.340 extra aftrek -> €23.824 netto Vpb-besparing (zonder AanZET-risico, en plus evt. KIA-combinatie bij kleiner wagenpark).",
                    "outcome": "€23.824 gegarandeerd fiscaal voordeel via het open loket van MIA\\Vamil wanneer AanZET dicht zit of de vrachtwagen reeds besteld is."
                },
                {
                    "label": "Casus B — Waterstof Bestelauto (G 3104) & Laadplein-Splitsing",
                    "title": "Vlootvernieuwing met 2× H2-bestelauto + aparte SPRILA-laadvoorziening",
                    "sector": "Installatietechniek / Bouwlogistiek (Vpb 25,8%)",
                    "investment": "€190.000 voor twee Renault Master H2-Tech (code G 3104, positieve lijst) + €95.000 voor depot-laadplein voor overige e-bussen",
                    "calculation": "H2-bestelauto's zonder SWIM onder G 3104 (45% MIA over kwalificerende grondslag, bij 100%/90% = ca. €76.950–€85.500 aftrek -> €19.853–€22.059 Vpb-voordeel). Het depot-laadplein (€95.000) wordt vóór bestelling separaat aangevraagd onder SPRILA.",
                    "outcome": "Optimale regelingmix zonder dubbele steun: MIA voor waterstofvoertuigen + SPRILA voor private laadinfrastructuur."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 (Kritiek)",
                    "title": "AanZET of SWIM stapelen met MIA\\Vamil op hetzelfde voertuig",
                    "risk": "Zowel voor elektrische trucks (AanZET) als voor waterstofvoertuigen (SWIM, expliciet uitgesloten in art. 2a lid f) geldt dat samenloop met MIA\\Vamil niet is toegestaan.",
                    "recovery": "Leg vóór de koopovereenkomst vast welk traject wordt gevolgd: bij open en kansrijke cashsubsidie kies je AanZET/SWIM (vóór bestelling!); anders gebruik je MIA\\Vamil."
                },
                {
                    "rank": "#2 (Hoog)",
                    "title": "Demo-voertuig aanschaffen dat ouder is dan 6 maanden of >6.000 km heeft gereden",
                    "risk": "Voor MIA\\Vamil is een voertuig alleen 'fiscaal nieuw' als het korter dan 6 maanden in gebruik is geweest én maximaal 6.000 km op de teller heeft. Een demomodel met 7.500 km wordt 100% afgewezen.",
                    "recovery": "Check het kentekenregistratie-rapport (RDW datum eerste toelating) en de exacte kilometerstand op de koopovereenkomst voordat je tekent."
                },
                {
                    "rank": "#3 (Operationeel)",
                    "title": "Voertuig bestellen dat niet op de RVO Positieve Lijst 2026 staat of oplaadpunt meefactureren",
                    "risk": "Voor G 3104 (H2-bestelauto), F 3109 (H2-personenauto) en elektrische bakfietsen hanteert RVO bindende Positieve Lijsten op merk/type-niveau; bovendien sluit 3116 oplaadpunten op de truckfactuur uit.",
                    "recovery": "Download altijd de actuele Positieve Lijst 2026 op rvo.nl/miavamil/mobiliteit en haal laadpalen/wallboxes strikt uit de voertuigmelding."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1: Voertuigcategorie & Aandrijflijn Toetsen",
                    "detail": "Scheid elektrische personen-/bestelwagens (geen MIA -> alleen KIA) van H2-auto's (F 3109/G 3104), zware e-/H2-trucks (3116/3117) en bakfietsen (D 3119/F 3120)."
                },
                {
                    "step": "Stap 2: Subsidie-First Check (AanZET / SWIM / STour / SPRILA)",
                    "detail": "Check vóór ondertekening of AanZET (trucks €78 mln), SWIM (H2), STour (touringcars €12,3 mln) of SPRILA (laadplein €87,5 mln) open is en hoger uitvalt."
                },
                {
                    "step": "Stap 3: Positieve Lijst & Fiscaal Nieuw Verifiëren",
                    "detail": "Controleer merk/type op de RVO Positieve Lijst, check H2-ICE grens (≤20 g CO2/tkm), demo-grens (<6 mnd / ≤6.000 km) en haal laadinfra van de factuur."
                },
                {
                    "step": "Stap 4: Melding binnen 3 Maanden & Opbouw Meenemen",
                    "detail": "Meld binnen 3 mnd na getekende kooporder; voor 3116 mogen noodzakelijke elektrische aanpassingen aan de opbouw (bijv. koelopbouw/kraan) mee."
                }
            ],
            "nlBestPractice": "Combineer bij transporteurs de aankoopplanning van trucks altijd met een laadpleincheck: omdat D 3721 in 2026 is vervallen, moeten transporteurs de SPRILA-aanvraag voor het laadplein indienen vóór de installateur start, terwijl ze voor de truck na order snel schakelen tussen AanZET (indien toegekend) of MIA 3116 (vangnet).",
            "stackingLinks": [
                {
                    "label": "Koppel wagenparkelektrificatie aan Bouwplaats-accu's & SPRILA-laadpleinen",
                    "relation": "Combineren",
                    "targetModuleId": 37
                },
                {
                    "label": "Check welke 27 codes (zoals D 3721 en walstroom) per 2026 zijn geschrapt",
                    "relation": "Vervolgstap",
                    "targetModuleId": 32
                },
                {
                    "label": "Plan de RVO-melding scherp binnen 3 maanden na tekenen koopcontract",
                    "relation": "Vervolgstap",
                    "targetModuleId": 47
                }
            ]
        },
        "scenes": [
            {
                "title": "1. Het 2026-landschap voor zero-emissie mobiliteit",
                "durationSec": 75,
                "citation": "RVO Milieulijst 2026 Hfdst. 3; Nextens Mobiliteitssubsidies 2026",
                "spokenText": "Voor wagenparkbeheerders en transporteurs is tweeduizend zesentwintig een jaar van scherpe keuzes. Gewone elektrische personen- en bestelauto's staan niet langer op de Milieulijst, en ook oplaadpunten onder D drieduizend zevenhonderdeenentwintig zijn verdwenen ten gunste van SPRILA en SPULA. Waar wél hoge MIA- en Vamil-kansen liggen, zijn waterstofvoertuigen, zware elektrische en waterstofvrachtwagens wanneer AanZET niet benut wordt, truckmixers en elektrische bakfietsen voor stadsdistributie.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Mobiliteit op de Milieulijst 2026: Wat Geldt Nog Wél?",
                    "subheading": "Overzicht van actieve MIA-codes versus geschrapte segmenten",
                    "items": [
                        {"label": "E-auto / E-bestelauto", "value": "Geen MIA meer", "note": "Vervallen op Milieulijst; toets eventueel reguliere KIA (bestel)", "tone": "danger"},
                        {"label": "H2-bestel / personen", "value": "G 3104 & F 3109", "note": "45% MIA (+ Vamil bij F 3109, max €75k grondslag); positieve lijst", "tone": "success"},
                        {"label": "Zware E/H2-vrachtwagen", "value": "Code 3116 & 3117", "note": "Max 90% grondslag; H2-ICE nu ≤20 g CO2/tonkm; excl. AanZET", "tone": "primary"},
                        {"label": "Cargobike / Bakfiets", "value": "D 3119 / F 3120", "note": "Uitgebreid in 2026 voor dierentransport; positieve lijst", "tone": "success"}
                    ],
                    "callout": "Laadinfra voor zware voertuigen verhuist volledig van MIA naar SPRILA (€87,5 mln) en SPULA (€14,5 mln)."
                }
            },
            {
                "title": "2. Vrachtwagens (3116) & Truckmixers (3117): AanZET vs. MIA",
                "durationSec": 80,
                "citation": "MAN Nederland MIA 2026; RVO Milieulijst 2026 (3116 / 3117)",
                "spokenText": "Bij zware elektrische of waterstofvrachtwagens draait alles om het juiste tijdspad tussen AanZET en MIA code drieduizend honderdzestien. De directe aanschafsubsidie AanZET keert een vast cashbedrag uit, maar kent rondes met een beperkt budget van achtenzeventig miljoen euro en vereist aanvraag vóór de koop. Is AanZET dicht of het budget op, of is de truck al besteld? Dan biedt MIA over negentig procent van het chassis plus elektrische opbouwaanpassingen een betrouwbaar vangnet.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Zware Zero-Emissie Trucks: AanZET versus MIA 3116",
                    "subheading": "Samenloopverbod en de nieuwe 2026 CO2-grens voor H2-verbranding",
                    "items": [
                        {"label": "Geen samenloop AanZET", "value": "Of AanZET, of MIA", "note": "Voor dezelfde truck zijn AanZET en MIA wederzijds uitgesloten", "tone": "danger"},
                        {"label": "Grondslag 3116 / 3117", "value": "90% van investering", "note": "Chassis/trekker + noodzakelijke elektrische aanpassing opbouw", "tone": "primary"},
                        {"label": "H2-verbrandingsmotor", "value": "≤20 g CO2/tonkm (2026)", "note": "Nieuwe expliciete grenswaarde in Milieulijst 2026 voor H2-ICE", "tone": "warning"},
                        {"label": "Exclusief laadpunt", "value": "Apart melden in SPRILA", "note": "Een meegeleverde lader of wallbox mag nooit in de truck-MIA", "tone": "neutral"}
                    ],
                    "callout": "Meld binnen 3 maanden na ondertekening van de kooporder — niet pas bij kentekenafgifte!"
                }
            },
            {
                "title": "3. Waterstofbestelauto's (G 3104) & Personenauto's (F 3109): Let op SWIM!",
                "durationSec": 75,
                "citation": "RVO Milieulijst 2026 (G 3104, F 3109); Aanwijzingsregeling art. 2a lid f",
                "spokenText": "Waterstof blijft sterk ondersteund op de Milieulijst. Voor N1-bestelwagens op waterstof zoals de Renault Master H2-Tech, Opel Vivaro Hydrogen of Toyota Hilux H2 geldt code G drieduizend honderdvier met vijfenveertig procent MIA. Personenauto's op waterstof vallen onder F drieduizend honderdnegen over negentig procent tot maximaal vijfenzeventigduizend euro. Let echter scherp op: artikel twee-a lid f van de Aanwijzingsregeling verbiedt expliciet elke combinatie met de waterstofsubsidie SWIM!",
                "slide": {
                    "type": "signals",
                    "heading": "Waterstof-Mobiliteit: Positieve Lijsten & SWIM-Grens",
                    "subheading": "Hoogste MIA-schijf (45%), mits het voertuig op de lijst staat",
                    "items": [
                        {"label": "G 3104 H2-bestelauto", "value": "45% MIA (geen Vamil)", "note": "Alleen erkende N1-types op RVO Positieve Lijst 2026", "tone": "success"},
                        {"label": "F 3109 H2-personenauto", "value": "45% + Vamil (max €75k)", "note": "Over 90% van aanschaf, max €75.000; taxi apart onder F 3112", "tone": "primary"},
                        {"label": "SWIM-uitsluiting", "value": "Art. 2a lid f", "note": "Nooit MIA\\Vamil bij ontvangst SWIM-subsidie voor zelfde voertuig", "tone": "danger"},
                        {"label": "Demo-voertuig grens", "value": "<6 mnd & ≤6.000 km", "note": "Ouder of meer kilometers = fiscaal gebruikt -> €0 MIA!", "tone": "warning"}
                    ],
                    "callout": "Check altijd het exacte merk, model en N1/M1-categorie op rvo.nl/miavamil onder Positieve lijsten."
                }
            },
            {
                "title": "4. Rekenvoorbeeld: E-vrachtwagen & Bakfietsenstadslogistiek",
                "durationSec": 75,
                "citation": "Subvention Transport & Logistiek Rekencasus 2026",
                "spokenText": "Hoeveel scheelt het financieel voor een vervoerder? Op een elektrische bakwagen van driehonderdtachtigduizend euro geeft AanZET als directe subsidie vaak meer voordeel als de pot open is, maar bij dichte loketten redt MIA driehonderdzestien over negentig procent alsnog bijna vierentwintigduizend euro vennootschapsbelasting. Combineert een stadsvervoerder dat met drie elektrische bakfietsen van vijftienduizend euro per stuk onder F drieduizend honderdtwintig, dan komt daar ruim zesduizend driehonderd euro netto voordeel bovenop.",
                "slide": {
                    "type": "case-math",
                    "heading": "Rekenvoorbeeld Transportvloot 2026 (25,8% Vpb)",
                    "subheading": "E-truck via MIA 3116 + elektrische cargobikes onder F 3120",
                    "items": [
                        {"label": "E-truck (€380k, 90% basis)", "value": "€342.000 grondslag", "note": "27% MIA = €92.340 aftrek -> €23.824 permanente Vpb-besparing", "tone": "primary"},
                        {"label": "3× E-bakfiets (€45.000)", "value": "Code F 3120 (45%+Vamil)", "note": "€20.250 aftrek (€5.225 Vpb) + ~€1.150 Vamil-NCW = €6.375 voordeel", "tone": "success"},
                        {"label": "Depot-laadplein (€120k)", "value": "SPRILA (geen MIA)", "note": "Vóór bestelling indienen bij RVO (€87,5 mln budget 2026)", "tone": "warning"},
                        {"label": "KIA-combinatie", "value": "Stapelbaar op F 3120", "note": "Cargobikes tellen volledig mee in de MKB-KIA-staffel", "tone": "neutral"}
                    ],
                    "callout": "Vergeet bij bestel-/vrachtwagens met koelopbouw of laadklep de elektrische opbouw-aanpassingen niet!"
                }
            },
            {
                "title": "5. Valkuilen: SPRILA-volgorde, levertijd en leaseconstructies",
                "durationSec": 75,
                "citation": "RVO Voorwaarden Mobiliteit 2026; Belastingdienst Lease-regels",
                "spokenText": "Drie praktische valkuilen duiken constant op in transportdossiers. Ten eerste: door de wissel van MIA D drieduizend zevenhonderdeenentwintig naar SPRILA voor laadpleinen vergeten klanten dat SPRILA vóór de opdracht aangevraagd moet worden! Ten tweede: bij operationele lease ligt het economisch eigendom — en dus het recht op MIA — bij de leasemaatschappij, niet bij de vervoerder; alleen bij financial lease meldt de ondernemer zelf. Ten derde: door lange levertijden verloopt de drie-maanden termijn vaak ruim vóór aflevering.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top 3 Mobiliteitsvalkuilen in 2026",
                    "subheading": "Fouten rondom leasevorm, levertijd en laadinfrastructuur",
                    "items": [
                        {"label": "Operational vs. Financial lease", "value": "Economisch eigenaar telt", "note": "Bij operational lease meldt de leasemaatschappij (doorrekenen in tarief!)", "tone": "warning"},
                        {"label": "Laadplein al besteld", "value": "D 3721 weg & SPRILA te laat", "note": "SPRILA moet vóór opdracht; na bestelling verlies je laadinfra-steun", "tone": "danger"},
                        {"label": "Melden bij kentekenafgifte", "value": "Levertijd 8–14 mnd", "note": "Orderdatum op koopcontract triggert de 3-maanden klok direct", "tone": "danger"}
                    ],
                    "callout": "Onderhandel bij operational lease dat de leasemaatschappij het MIA-voordeel verrekent in het maandbedrag!"
                }
            },
            {
                "title": "6. Vloot- en laadstrategie geïntegreerd adviseren",
                "durationSec": 70,
                "citation": "Subvention Mobiliteit & Logistiek Advieskaart 2026",
                "spokenText": "Zie een investering in schone logistiek altijd als één totaalplaatje van voertuig, laadinfrastructuur, energieopslag en financiering. Bepaal eerst of AanZET, STour of SWIM openstaan. Is dat niet zo, of staat de bestelling al? Schakel dan direct naar MIA code drieduizend honderdzestien of G drieduizend honderdvier. Vraag daarnaast vóór plaatsing van laadpalen SPRILA of SPULA aan en check EIA tweehonderdzestigduizend honderdeen voor eventuele bufferbatterijen.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Integrale Mobiliteits- & Laadkaart 2026",
                    "subheading": "Van offerte tot fiscale en cash-subsidiemaximalisatie",
                    "items": [
                        {"label": "1. Voertuigen checken", "value": "AanZET/SWIM/STour vs. MIA", "note": "Check Positieve Lijst, <6mnd/≤6.000km en ≤20 g CO2/tkm (H2-ICE)", "tone": "primary"},
                        {"label": "2. Leasevorm checken", "value": "Financial vs. Operational", "note": "Zorg dat de economisch eigenaar tijdig binnen 3 maanden meldt", "tone": "neutral"},
                        {"label": "3. Laadplein scheiden", "value": "SPRILA / SPULA (vooraf!)", "note": "Haal laadpunten uit voertuigfacturen; vraag vóór opdracht aan", "tone": "warning"},
                        {"label": "4. Depotbatterij erbij", "value": "EIA 260101 / SPRILA-bat", "note": "Toets netcongestie-batterij apart tegen EIA of SPRILA-batterij", "tone": "success"}
                    ],
                    "callout": "Goede vlootplanning koppelt bestelmoment, subsidieloket en laadplein in één tijdslijn."
                }
            }
        ],
        "quiz": [
            {
                "question": "Wat geldt in 2026 voor elektrische bestelauto's en personenauto's op de Milieulijst?",
                "options": [
                    "Ze staan allemaal onder code F 3101 met 45% MIA",
                    "Reguliere batterij-elektrische personen- en bestelauto's zijn van de Milieulijst verdwenen; waterstof-bestelauto's (G 3104) en waterstof-personenauto's (F 3109) staan er nog wél op",
                    "Elektrische bestelauto's krijgen in 2026 36% MIA en 75% Vamil",
                    "Alleen elektrische bestelauto's boven €100.000 komen nog in aanmerking"
                ],
                "correct": 1,
                "explanation": "Elektrische bestel- en personenauto's staan niet meer op de Milieulijst 2026; voor waterstof-aangedreven bestelauto's (G 3104) en personenauto's (F 3109) geldt nog wel MIA-steun.",
                "citation": "RVO Wijzigingen Milieulijst 2026; RVO Positieve lijsten"
            },
            {
                "question": "Welke nieuwe technische eis geldt vanaf 2026 onder code 3116 expliciet voor vrachtwagens met een waterstofverbrandingsmotor (H2-ICE)?",
                "options": [
                    "De vrachtwagen moet minimaal 60 ton wegen",
                    "Er geldt een expliciete CO2-grenswaarde van ten hoogste 20 gram CO2 per tonkilometer (≤ 20 g CO2/tonkm)",
                    "De vrachtwagen moet uitsluitend in stedelijke zero-emissiezones rijden",
                    "De motor mag ook op diesel rijden als bijstook"
                ],
                "correct": 1,
                "explanation": "Voor vrachtwagens met een waterstofverbrandingsmotor onder code 3116 is per 2026 een expliciete grenswaarde van ≤ 20 g CO2/tonkilometer opgenomen.",
                "citation": "Subvention / RVO Milieulijst 2026 (code 3116)"
            },
            {
                "question": "Wanneer komt een tweedehands of showroom-/demovoertuig alsnog in aanmerking voor MIA\\Vamil als 'fiscaal nieuw'?",
                "options": [
                    "Nooit, een op kenteken gezet voertuig is altijd uitgesloten",
                    "Alleen als het korter dan 6 maanden is gebruikt én maximaal 6.000 kilometer heeft gereden",
                    "Als het voertuig minder dan 25.000 kilometer heeft gereden",
                    "Als de dealer een garantie van 5 jaar afgeeft"
                ],
                "correct": 1,
                "explanation": "Volgens Belastingdienst en RVO geldt een (land)voertuig voor MIA\\Vamil alleen als nieuw wanneer het korter dan 6 maanden in gebruik is én maximaal 6.000 kilometer heeft gereden.",
                "citation": "RVO Voorwaarden MIA\\Vamil 2026"
            },
            {
                "question": "Een transportbedrijf ontvangt SWIM-subsidie voor een nieuwe waterstofbestelauto. Mag het bedrijf daarnaast ook MIA onder code G 3104 aanvragen?",
                "options": [
                    "Ja, waterstof wordt dubbel gestimuleerd zonder beperking",
                    "Nee, artikel 2a lid f van de Aanwijzingsregeling sluit samenloop tussen SWIM en MIA\\Vamil expliciet uit",
                    "Ja, maar alleen voor 27% MIA",
                    "Alleen als het voertuig wordt geleased via operational lease"
                ],
                "correct": 1,
                "explanation": "Samenloop tussen SWIM en MIA\\Vamil is in artikel 2a lid f van de Aanwijzingsregeling 2009 uitgesloten: ondernemers moeten kiezen tussen SWIM of MIA\\Vamil.",
                "citation": "RVO Milieulijst 2026, code 3109 / art. 2a lid f"
            },
            {
                "question": "Wie moet de MIA\\Vamil-melding bij RVO indienen wanneer een vrachtwagen via operational lease wordt aangeschaft?",
                "options": [
                    "De transportondernemer (lessee) omdat hij de kilometers maakt",
                    "De leasemaatschappij (lessor), omdat die juridisch en economisch eigenaar is van het bedrijfsmiddel",
                    "De truckdealer namens beide partijen",
                    "Niemand, want geleasede voertuigen zijn uitgesloten van MIA"
                ],
                "correct": 1,
                "explanation": "Alleen de ondernemer die economisch eigenaar is en op wiens balans het bedrijfsmiddel wordt geactiveerd kan investeringsaftrek claimen. Bij operational lease is dat de leasemaatschappij; bij financial lease de ondernemer zelf.",
                "citation": "Wet IB 2001 art. 3.42a; Belastingdienst Lease"
            },
            {
                "question": "Welke nieuwe doelgroep is per 2026 expliciet toegevoegd aan de MIA-regeling voor elektrische bakfietsen (D 3119 en F 3120)?",
                "options": [
                    "Elektrische snorfietsen voor maaltijdbezorging",
                    "Elektrische bakfietsen die worden gebruikt voor het vervoer van dieren",
                    "Privébakfietsen voor woon-werkverkeer van werknemers",
                    "Elektrische stepjes voor luchthavens"
                ],
                "correct": 1,
                "explanation": "In 2026 zijn elektrische bakfietsen onder D 3119 en F 3120 uitgebreid zodat ook modellen voor het vervoer van dieren in aanmerking komen (mits op de Positieve Lijst).",
                "citation": "RVO Wijzigingen Milieulijst 2026 (D 3119 / F 3120)"
            }
        ],
        "onePager": [
            {"title": "E-Bestel-/Personenauto Eruit", "body": "Reguliere batterij-elektrische auto's en bestelauto's staan niet meer op de Milieulijst 2026. Toets bestelauto's alleen op KIA."},
            {"title": "Waterstof (G 3104 / F 3109)", "body": "H2-bestelauto (G 3104: 45% MIA) en H2-personenauto (F 3109: 45%+Vamil over 90%, max €75k) via Positieve Lijst. Geen SWIM-samenloop!"},
            {"title": "Zware Trucks (3116 / 3117)", "body": "E- en H2-vrachtwagens/truckmixers over max 90% (incl. e-opbouwaanpassing, excl. laadpunt). H2-ICE nu max ≤20 g CO2/tonkm."},
            {"title": "AanZET vs. MIA Keuze", "body": "Voor dezelfde e-truck zijn AanZET (€78 mln) en MIA verboden te stapelen. Kies AanZET vóór opdracht, of MIA als vangnet."},
            {"title": "Laadpleinen -> SPRILA / SPULA", "body": "D 3721 is vervallen! Vraag private werfladers aan via SPRILA (€87,5 mln) of publieke hubs (≥550 kW) via SPULA, vóór opdracht."},
            {"title": "Cargobikes (D 3119 / F 3120)", "body": "Elektrische bakfietsen op de Positieve Lijst blijven subsidiabel en zijn in 2026 uitgebreid naar bakfietsen voor dierentransport."},
            {"title": "Fiscaal Nieuw & Lease", "body": "Voertuig geldt als nieuw bij <6 mnd gebruik en ≤6.000 km. Financial lease = ondernemer meldt; operational lease = leasemaatschappij meldt."},
            {"title": "Melden Vóór Aflevering", "body": "Wacht nooit op kenteken of factuur: bij 8–14 mnd levertijd moet de melding binnen 3 mnd na tekenen van het koopcontract!"}
        ]
    },
    {
        "id": 39,
        "code": "Module 39",
        "scheme": "MIA\\Vamil",
        "track": "Circulaire Economie, Water & Natuur",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Circulaire Grondstoffen, Recyclinginstallaties & Secundaire Materialen (Hfdst. A)",
        "durationSec": 450,
        "durationLabel": "7:30",
        "estManualReadMin": 65,
        "teams": ["Alle teams", "Industrie", "Vastgoed", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Milieulijst 2026 Hfdst. 1 (Grondstoffen- en watergebruik); Circulair Materialenplan (CMP); RVO codes A 1222, D 1265, 1409, F 1703",
        "legalBasis": "Wet IB 2001 art. 3.42a; Aanwijzingsregeling 2009 bijlage Milieulijst 2026 Hfdst. 1; Circulair Materialenplan (CMP per 01-01-2026); Wet milieubeheer art. 1.1",
        "context": {
            "policyWhy": "Nederland streeft naar 50% minder primair grondstoffengebruik in 2030 en volledig circulair in 2050. Hoofdstuk 1 (traditioneel aangeduid met code-groepen 1xxx en hergebruik/grondstoffen) vormt de industriële motor van de Milieulijst voor recyclinginstallaties, verwerking van secundaire materialen, herbruikbare logistieke dragers en hoogwaardige ketensluiting. Per 1 januari 2026 vervangt het nieuwe Circulair Materialenplan (CMP) het oude Landelijk Afvalbeheerplan (LAP3), waardoor recyclingtechnieken strenger getoetst worden op de minimale verwerkingsstandaard en energieterugwinning nadrukkelijk wordt uitgesloten.",
            "clientSignals": [
                "\"We bouwen een installatie om gemengd kunststofafval via pyrolyse of solvolyse weer tot nieuwe grondstof te verwerken\" → Topkans! Check code 1409 (chemische recycling kunststof afvalstoffen) én bekijk DEI+ Circulaire Economie voor pilot- of opschalingssteun.",
                "\"Ons distributiecentrum wil €150.000 investeren in herbruikbare afdekhoezen voor pallets ter vervanging van plastic rekfolie\" → Nieuw in 2026! Code D 1265 (36% MIA) is speciaal toegevoegd voor herbruikbare afdekhoezen voor pallets en rolcontainers.",
                "\"We kopen een shredder om plastic afval te verbranden met warmteopwekking voor onze oven\" → Pas op! Onder de Milieulijst-definitie van recycling en CMP is energieterugwinning, brandstofproductie of opvulmateriaal expliciet uitgesloten!",
                "\"We willen als wegenbouwer een asfaltcentrale bestellen voor 70% PAK-arm recyclaat net als onder code F 1570\" → Waarschuw direct: code F 1570 is in 2026 vervallen! Je moet nu aantonen dat er via een generiek doelvoorschrift sprake is van echte meerkosten en bovenwettelijke milieuwinst.",
                "\"Onze drukkerij of schilderwerkplaats investeert in een gesloten inzamel- en reinigingssysteem voor verfresten en spoelwater\" → Check de nieuwe 2026-code F 1703 (45% MIA + 75% Vamil)!",
                "\"De installatie verwerkt afval dat nog onder oude LAP3-normen viel — voldoet hij nog in 2026?\" → Let op de 2026-overgang naar het CMP: haalt de verwerking de nieuwe minimale verwerkingsstandaard in het CMP niet, dan vervalt het MIA-recht!"
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Nieuwe 2026-code D 1265 + F 1703",
                    "title": "Verpakkingsreductie en spoelwaterkringloop bij voedsel- en verfindustrie",
                    "sector": "Industrie & Logistiek (Vpb 25,8%)",
                    "investment": "€120.000 voor herbruikbare pallet-afdekhoezen (D 1265) + €90.000 voor inzamel-/reinigingsunit spoelwater & verfresten (F 1703)",
                    "calculation": "D 1265 (36% MIA): €120.000 × 36% = €43.200 aftrek (€11.146 Vpb). F 1703 (45% MIA + 75% Vamil): €90.000 × 45% = €40.500 aftrek (€10.449 Vpb) + ~€2.250 NCW-voordeel uit 75% Vamil.",
                    "outcome": "€23.845 netto belasting- en liquiditeitsvoordeel over twee gloednieuwe 2026-codes, én duizenden euro's minder folie- en afvalkosten."
                },
                {
                    "label": "Casus B — Chemische & Mechanische Recycling (Code 1409 + DEI+ CE)",
                    "title": "Hoogwaardige kunststof-recyclaatlijn (CMP-compliant) als vervanger van virgin granulaat",
                    "sector": "Afvalverwerking / Kunststofindustrie (Vpb 25,8%)",
                    "investment": "€1.800.000 complete opwerkings- en depolymerisatie-unit (bestaand productieproces omzetten naar recyclaat)",
                    "calculation": "Indien niet via DEI+ gesubsidieerd (of voor separate investeringsfasen binnen staatssteungrenzen): onder doelvoorschrift/code 1409 (36% of 45% MIA afhankelijk van exacte deelcode, bijv. 36% × €1.800.000 = €648.000 aftrek -> €167.184 Vpb). Bij te lange terugverdientijd >5 jr of innovatief demonstratiekarakter vooraf toetsen of DEI+ CE (45% cashsubsidie) hoger uitvalt!",
                    "outcome": "€167.184 fiscale Vpb-besparing bij commerciële uitrol onder MIA, of ruim €600k+ cashsubsidie via DEI+ CE als het een demonstratieproject is (let op AGVV-staatssteuncumulatie)."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 (Kritiek)",
                    "title": "Energieterugwinning of brandstofproductie als 'recycling' melden",
                    "risk": "De Milieulijst 2026 en het CMP sluiten energieterugwinning (zoals RDF/SRF-pellets voor verbranding), omzetting tot brandstof en laagwaardig opvulmateriaal expliciet uit van recycling-codes.",
                    "recovery": "Toon met massabalansen aan dat het bewerkte materiaal als volwaardig recyclaat of eindproduct hoogwaardig nieuwe primaire grondstoffen vervangt."
                },
                {
                    "rank": "#2 (Hoog)",
                    "title": "Minimale verwerkingsstandaard van het nieuwe CMP (2026) negeren",
                    "risk": "Per 1 januari 2026 vervangt het Circulair Materialenplan (CMP) LAP3. Een recyclingtechniek die slechts voldoet aan de verplichte CMP-minimumstandaard geldt niet als bovenwettelijk koploper en wordt afgewezen.",
                    "recovery": "Raadpleeg het CMP-sectorplan voor de betreffende afvalstroom en bewijs dat jouw techniek aantoonbaar een hogere trede op de R-ladder bereikt."
                },
                {
                    "rank": "#3 (Financieel)",
                    "title": "Losse transportbanden, heftrucks of gebouwkosten meenemen in de recyclinginstallatie",
                    "risk": "Onderdelen die geen technisch noodzakelijk deel zijn van het scheidings-, reinigings- of recyclingproces (zoals intern transport, laaddocks of loods) worden door RVO uit de grondslag geschrapt.",
                    "recovery": "Begrens de MIA-offerte strikt tot de sorteer-, was-, maal-, extrusie- of chemische omzettingsapparatuur met bijbehorende besturing."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1: Afvalstroom & CMP-Minimumstandaard Toetsen",
                    "detail": "Identificeer de inputstroom (kunststof, bouw/sloop, textiel, spoelwater) en verifieer in het CMP 2026 dat de techniek bovenwettelijk recyclet (geen verbranding/opvulling)."
                },
                {
                    "step": "Stap 2: Middelvoorschrift vs. Generiek Doelvoorschrift Checken",
                    "detail": "Zoek eerst een exact middelvoorschrift (zoals 1409, D 1265, F 1703, A 1222); is een code geschrapt (zoals F 1570 asfalt), toets dan het generieke grondstofbesparende doelvoorschrift."
                },
                {
                    "step": "Stap 3: DEI+ CE / VEKI vs. MIA\\Vamil Afwegen",
                    "detail": "Vergelijk bij grote industriële recyclinginstallaties (>€500k) of een pilot- of opschalingssubsidie (DEI+ Circulaire Economie / VEKI) of directe MIA (36%–45%) netto meer oplevert."
                },
                {
                    "step": "Stap 4: Massabalans & Recyclaatkwaliteit Documenteren",
                    "detail": "Voeg bij de RVO-melding een procesbeschrijving, input/output-massabalans en verklaring van einde-afvalstatus of primaire grondstofbesparing toe."
                }
            ],
            "nlBestPractice": "Vraag bij elke circulaire productie- of recyclingklant om een eenvoudig 'Input-Output Schema': wat gaat erin (afvalstof of secundair materiaal), welke vervuiling gaat eruit, en welk virgin materiaal wordt in kilo's bespaard? Dat ene A4'tje vormt zowel de basis voor het MIA-doelvoorschrift als voor een eventuele DEI+ CE-aanvraag.",
            "stackingLinks": [
                {
                    "label": "Toets grootschalige circulaire pilots tegen DEI+ Circulaire Economie",
                    "relation": "Alternatief",
                    "targetModuleId": 83
                },
                {
                    "label": "Bekijk VEKI voor industriële CO2- en grondstofinvesteringen met >5 jr TVT",
                    "relation": "Alternatief",
                    "targetModuleId": 67
                },
                {
                    "label": "Combineer grondstofrecycling met waterbesparing & zuivering (Module 40)",
                    "relation": "Combineren",
                    "targetModuleId": 40
                }
            ]
        },
        "scenes": [
            {
                "title": "1. Van LAP3 naar Circulair Materialenplan (CMP) in 2026",
                "durationSec": 75,
                "citation": "RVO Milieulijst 2026 Hfdst. 1; Circulair Materialenplan 2026",
                "spokenText": "Voor de industrie en afvalverwerking brengt één januari tweeduizend zesentwintig een fundamentele beleidswissel. Het bekende Landelijk Afvalbeheerplan, LAP-drie, wordt vervangen door het Circulair Materialenplan, het CMP. RVO toetst alle recycling- en grondstofcodes in Hoofdstuk één voortaan tegen de scherpere minimale verwerkingsstandaard uit dat CMP. Alleen technieken die verder gaan dan de verplichte ondergrens en aantoonbaar hoogwaardig recyclaat produceren, behouden recht op zesendertig of vijfenveertig procent MIA.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Hoofdstuk 1 in 2026: Impact van het Circulair Materialenplan",
                    "subheading": "Strengere toetsing van afvalstromen, bijproducten en recyclaat",
                    "items": [
                        {"label": "Beleidskader 2026", "value": "CMP vervangt LAP3", "note": "Alle Hfdst. 1 codes getoetst aan nieuwe minimumstandaarden", "tone": "primary"},
                        {"label": "Recyclaat-eis", "value": "Direct als grondstof", "note": "Zonder verdere bewerking inzetbaar (afvalstof of einde-afval)", "tone": "success"},
                        {"label": "Hard uitgesloten", "value": "Energie / Brandstof / Opvul", "note": "Verbranding met warmteterugwinning geldt niet als recycling", "tone": "danger"},
                        {"label": "6 Codes geschrapt", "value": "F 1570, F 1561 e.a.", "note": "O.a. asfaltcentrale F 1570 en plastic-zwerfafval F 1561 vervallen", "tone": "warning"}
                    ],
                    "callout": "Check bij elke afvalverwerker het CMP-sectorplan voordat je een circulaire code toezegt."
                }
            },
            {
                "title": "2. Nieuwe circulaire koplopers: D 1265, F 1703, A 1222 & D 2654",
                "durationSec": 80,
                "citation": "RVO Wijzigingen Milieulijst 2026; Subvention Industrie-update",
                "spokenText": "Ondanks de schrapping van zes oudere codes komen er in tweeduizend zesentwintig verrassend brede circulaire kansen bij. Code D duizend tweehonderdvijfenzestig stimuleert herbruikbare afdekhoezen voor pallets en rolcontainers die eenmalige plastic rekfolie uitbannen. Code F duizend zevenhonderddrie beloont inzamel- en reinigingssystemen voor verfresten en spoelwater met vijfenveertig procent MIA plus Vamil. En ook ultrasone toiletreiniging zonder chemie onder A duizend tweehonderdtweeëntwintig en CO2-vervloeiing zijn nieuw.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Nieuwe Circulaire & Grondstofbesparende Codes 2026",
                    "subheading": "Direct toepasbaar in logistiek, voeding, chemie en facilitair",
                    "items": [
                        {"label": "D 1265 Afdekhoezen", "value": "36% MIA", "note": "Herbruikbare hoezen voor pallets/rolcontainers i.p.v. wikkelfolie", "tone": "success"},
                        {"label": "F 1703 Verf & Spoelwater", "value": "45% MIA + 75% Vamil", "note": "Gecontroleerd inzamelen & reinigen (ook zuivel-/voedingsindustrie)", "tone": "success"},
                        {"label": "A 1222 Ultrasoon sanitair", "value": "36% MIA + 75% Vamil", "note": "Toiletreinigingssysteem zonder agressieve schoonmaakmiddelen", "tone": "primary"},
                        {"label": "D 2654 CO2-vervloeiing", "value": "36% MIA", "note": "Vloeibaar maken CO2 (bijv. biogasopwerking) voor nuttige toepassing", "tone": "primary"}
                    ],
                    "callout": "Let bij D 1265 op de €2.500 drempel per bestelling: bundel een volledige batch afdekhoezen!"
                }
            },
            {
                "title": "3. Chemische recycling (1409) & generieke doelvoorschriften",
                "durationSec": 75,
                "citation": "RVO Milieulijst 2026 (code 1409, doelvoorschriften Hfdst. 1)",
                "spokenText": "Voor hoogwaardige kunststof- en materiaalrecycling biedt code duizend vierhonderdnegen ruimte aan chemische recyclinginstallaties die complexe kunststofafvalstromen weer afbreken tot monomeren of nieuwe grondstof. En staat een specifieke techniek niet meer letterlijk benoemd, zoals na het schrappen van asfaltcentrale F duizend vijfhonderdzeventig? Dan biedt het generieke grondstof- of milieudoelvoorschrift uitkomst, mits jij met technische onderbouwing de meerkosten en bovenwettelijke grondstofbesparing bewijst.",
                "slide": {
                    "type": "signals",
                    "heading": "Middelvoorschrift vs. Doelvoorschrift in de Recycling",
                    "subheading": "Zo kwalificeren zowel standaard- als maatwerklijnen",
                    "items": [
                        {"label": "Chemische recycling (1409)", "value": "Kunststofafval -> grondstof", "note": "Eisen aangescherpt aan zuiverheid output en geen brandstofproductie", "tone": "primary"},
                        {"label": "Asfaltcentrale (ex-F 1570)", "value": "Alleen via maatwerk-toets", "note": "F 1570 geschrapt; generiek melden vereist individueel meerkostenbewijs", "tone": "warning"},
                        {"label": "Secundaire grondstoffen", "value": "Vervangt virgin input", "note": "Apparatuur voor reinigen, scheiden of opwerken tot direct recyclaat", "tone": "success"},
                        {"label": "Doelvoorschrift-bewijs", "value": "Massabalans + LCA/meerkosten", "note": "Bewijs vooraf aanleveren waarom techniek niet gangbaar is", "tone": "neutral"}
                    ],
                    "callout": "Overleg bij een generiek doelvoorschrift vooraf met RVO (contactformulier Milieulijst-adviseur)!"
                }
            },
            {
                "title": "4. Rekenvoorbeeld: Wikkelfoliereductie & Spoelwater-inzameling",
                "durationSec": 75,
                "citation": "Subvention Circulaire Industrie Rekenmodellen 2026",
                "spokenText": "Kijk hoe snel een relatief eenvoudige circulaire investering rendeert. Een logistiek voedingsbedrijf vervangt eenmalige rekfolie op intern palletvervoer door herbruikbare afdekhoezen van honderdtwintigduizend euro onder D duizend tweehonderdvijfenzestig, en investeert negentigduizend euro in een gesloten spoelwaterreinigingsunit onder F duizend zevenhonderddrie. Samen levert dat bijna vierentwintigduizend euro aan permanente belastingbesparing en Vamil-voordeel op, terwijl de foliekosten direct naar nul dalen.",
                "slide": {
                    "type": "case-math",
                    "heading": "Rekencasus Voedings- & Verfindustrie (€210.000 Totaal)",
                    "subheading": "Netto Vpb-besparing (25,8%) over twee nieuwe 2026-codes",
                    "items": [
                        {"label": "D 1265 (€120.000)", "value": "36% MIA = €43.200", "note": "€11.146 Vpb-besparing op herbruikbare pallet-afdekhoezen", "tone": "primary"},
                        {"label": "F 1703 (€90.000)", "value": "45% MIA + 75% Vamil", "note": "€10.449 Vpb-besparing + ~€2.250 NCW-rente = €12.699 voordeel", "tone": "success"},
                        {"label": "Totaal Fiscaal", "value": "€23.845 netto (11,4%)", "note": "Exclusief eventuele KIA-stapeling (tot 28% voor MKB)", "tone": "success"},
                        {"label": "DEI+ CE Check", "value": "Alleen bij pilot/demo", "note": "Bewezen techniek (TRL 9) hoort in MIA; R&D/pilot hoort in DEI+ CE", "tone": "neutral"}
                    ],
                    "callout": "Bij circulaire investeringen onder de €250k verslaat MIA\\Vamil + KIA de zware DEI+-aanvraag op snelheid."
                }
            },
            {
                "title": "5. Valkuilen: Afval-status, terugverdientijd & verkeerde grondslag",
                "durationSec": 75,
                "citation": "RVO Milieulijst 2026; Staatssteunkader AGVV",
                "spokenText": "Waar gaan recyclingaanvragen in de praktijk mis? Ten eerste bij de terugverdientijd: als RVO inschat dat een techniek door grondstofbesparing zichzelf binnen twee jaar terugverdient — zoals bij lasers of ontinktsystemen die in tweeduizend zesentwintig geschrapt zijn — krijgt het geen steun. Ten tweede worden losse gebouwaanpassingen, laadshovels of magazijnstellingen ten onrechte meegeclaimd. Ten derde moet bij staatssteunmeldingen onder een doelvoorschrift de netto-meerkostenberekening sluitend zijn.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top 3 Valkuilen bij Circulaire Installaties",
                    "subheading": "Zo houd je je Hoofdstuk 1-dossier overeind bij RVO-controle",
                    "items": [
                        {"label": "Energie/brandstof als output", "value": "Geen recycling!", "note": "Afval verwerken tot brandstof of warmte valt buiten recyclingcodes", "tone": "danger"},
                        {"label": "Laadshovels & hal meesturen", "value": "Onjuiste grondslag", "note": "Alleen kernapparatuur voor reinigen, scheiden of opwerken telt mee", "tone": "warning"},
                        {"label": "DEI+ / VEKI dubbele steun", "value": "Staatssteunplafond", "note": "Samenloop met cashsubsidies wordt getoetst op AGVV-steunmaxima", "tone": "danger"}
                    ],
                    "callout": "Documenteer in kilo's per jaar hoeveel primair materiaal aantoonbaar wordt uitgespaard."
                }
            },
            {
                "title": "6. Adviesstrategie: Van TRL-fase naar optimale mix (MIA vs. DEI+)",
                "durationSec": 70,
                "citation": "Subvention Circulaire Industrie Beslisboom 2026",
                "spokenText": "Gebruik een heldere beslisboom bij iedere circulaire grondstofinvestering. Gaat het om een experimentele pilot of eerste demonstratie-installatie met hoge technische risico's? Schakel dan vóór de opdracht naar DEI-plus Circulaire Economie voor veertig tot vijftig procent cashsubsidie. Gaat het om bewezen, commercieel verkrijgbare apparatuur ter vervanging van plastic, verfspoelwater of virgin grondstof? Meld dan snel via Mijn RVO onder MIA\\Vamil.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Beslisboom Circulaire Economie: MIA\\Vamil vs. DEI+ CE / VEKI",
                    "subheading": "Kies het juiste instrument op basis van innovatiegraad en terugverdientijd",
                    "items": [
                        {"label": "TRL 6–8 (Pilot / Demo)", "value": "DEI+ Circulaire Economie", "note": "Hoge cashsubsidie (tot 45–50%), wel aanvragen vóór bestelling", "tone": "primary"},
                        {"label": "TRL 9 (Marktrijp / Commercieel)", "value": "MIA\\Vamil (Hfdst. 1)", "note": "Snelle fiscale route (27–45% + Vamil), binnen 3 mnd na order", "tone": "success"},
                        {"label": "CO2-reductie >5 jr TVT", "value": "VEKI-subsidie", "note": "Check of investering beter past bij VEKI dan bij fiscale aftrek", "tone": "warning"},
                        {"label": "CMP-compliance check", "value": "Bovenwettelijk bewijzen", "note": "Toon met massabalans aan dat resultaat uitstijgt boven CMP-norm", "tone": "neutral"}
                    ],
                    "callout": "Marktrijpe circulaire machines -> MIA\\Vamil; eerste-in-soort demonstratiefabrieken -> DEI+ CE!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Welk nieuw nationaal beleidskader vervangt per 1 januari 2026 het LAP3 en vormt de toetssteen voor afval- en recyclingcodes onder Hoofdstuk 1 van de Milieulijst?",
                "options": [
                    "Het Landelijk Energieplan 2026 (LEP)",
                    "Het Circulair Materialenplan (CMP)",
                    "De Europese Verpakkingsrichtlijn 2030",
                    "De BENG-methode versie 2.0"
                ],
                "correct": 1,
                "explanation": "Per 1 januari 2026 vervangt het Circulair Materialenplan (CMP) het LAP3; RVO toetst Hoofdstuk 1-investeringen sindsdien aan de minimale verwerkingsstandaard van het CMP.",
                "citation": "RVO Milieulijst 2026 (Wijzigingen Hfdst. 1)"
            },
            {
                "question": "Welke nieuw geïntroduceerde code in 2026 vervangt eenmalige plastic rek- en wikkelfolie bij pallettransport in magazijnen?",
                "options": [
                    "Code F 1561 (Plastic zwerfafvalverwerking)",
                    "Code D 1265 (Herbruikbare afdekhoezen voor lading op pallets en rolcontainers)",
                    "Code A 1281 (Ontinktbare inkt)",
                    "Code E 3421 (Mobiele reinigingsinstallatie)"
                ],
                "correct": 1,
                "explanation": "Code D 1265 (36% MIA) is per 2026 nieuw opgenomen voor herbruikbare afdekhoezen die eenmalig plastic wikkelfolie op pallets en rolcontainers vervangen.",
                "citation": "RVO Wijzigingen Milieulijst 2026; Subvention Industrie 2026"
            },
            {
                "question": "Wat valt onder de definitie van 'recycling' in de Milieulijst 2026 nadrukkelijk NIET binnen de regeling?",
                "options": [
                    "Chemische depolymerisatie van kunststofafval tot nieuwe bouwstenen voor kunststof",
                    "Het opnieuw bewerken van organisch afval tot een hoogwaardige grondstof",
                    "Energieterugwinning (verbranding voor stoom/stroom) of bewerking tot brandstof of opvulmateriaal",
                    "Mechanisch wassen en sorteren van kunststofafval tot granulaat"
                ],
                "correct": 2,
                "explanation": "De Milieulijst 2026 definieert recycling expliciet als nuttige toepassing met uitsluiting van energieterugwinning en bewerking tot brandstof of opvulmateriaal.",
                "citation": "RVO Brochure en Milieulijst 2026 (Begrippenlijst)"
            },
            {
                "question": "Voor welke nieuwe investering in spoelwater- en reststofbeheer is in 2026 code F 1703 (45% MIA + 75% Vamil) geïntroduceerd?",
                "options": [
                    "Een standaard vetafscheider in de horeca",
                    "Een inzamelvoorziening voor verfresten en spoelwater (incl. reiniging, ook in bijv. zuivel- en voedingsindustrie)",
                    "Een zoutwaterontziltingsinstallatie in de glastuinbouw",
                    "Een dieselolie-afscheider op een tankstation"
                ],
                "correct": 1,
                "explanation": "Code F 1703 is nieuw in 2026 en ondersteunt voorzieningen om verfresten, spoelwater en verpakkingen gecontroleerd in te zamelen en te reinigen.",
                "citation": "Subvention / RVO Milieulijst 2026 (code F 1703)"
            },
            {
                "question": "Code F 1570 (asfaltcentrale met ≥65% PAK-arm asfaltrecyclaat) is per 2026 vervallen. Hoe kan een unieke, extra-duurzame asfaltinstallatie mogelijk tóch MIA aanvragen?",
                "options": [
                    "Alleen door het als gebouw onder BREEAM-NL te melden",
                    "Via een generiek grondstofbesparend doelvoorschrift, waarbij de ondernemer individueel de meerkosten en bovenwettelijke milieuwinst aantoont",
                    "Door de factuurdatum te verplaatsen naar 2025",
                    "Via code E 3413 als mobiel werktuig"
                ],
                "correct": 1,
                "explanation": "Volgens RVO verviel F 1570 omdat niet elk project voldoende meerkosten en milieuvoordeel heeft, maar kan het onder voorwaarden nog wel generiek worden gemeld met een individuele toets op meerkosten en milieuvoordeel.",
                "citation": "RVO / Subvention Tabel Vervallen Bedrijfsmiddelen 2026 (F 1570)"
            },
            {
                "question": "Wanneer adviseer je bij een grote circulaire recyclinginstallatie eerder DEI+ Circulaire Economie dan uitsluitend MIA\\Vamil?",
                "options": [
                    "Als het een bewezen standaardmachine is die gisteren al is besteld",
                    "Als het gaat om een innovatief pilot- of demonstratieproject (TRL 6–8) vóór opdrachtverstrekking, waar een cashsubsidie tot 45–50% haalbaar is",
                    "Als de investering kleiner is dan €2.500",
                    "Alleen als het bedrijf geen winstbelasting wil uitstellen"
                ],
                "correct": 1,
                "explanation": "DEI+ Circulaire Economie (vóór opdracht aan te vragen) biedt directe cashsubsidie voor pilots en demonstratieprojecten met innovatierisico, terwijl MIA\\Vamil ideaal is voor marktrijpe circulaire machines (TRL 9) die binnen 3 mnd na order worden gemeld.",
                "citation": "Subvention Advieshandboek Circulaire Economie 2026"
            }
        ],
        "onePager": [
            {"title": "CMP Vervangt LAP3", "body": "Per 01-01-2026 toetst RVO Hoofdstuk 1-investeringen aan het nieuwe Circulair Materialenplan (CMP); bovenwettelijke verwerking is vereist."},
            {"title": "Geen Energie / Opvulling", "body": "Verbranding met energieterugwinning, brandstofproductie of laagwaardige opvulling vallen buiten de MIA-definitie van recycling."},
            {"title": "Nieuw: D 1265 Pallet-hoezen", "body": "Herbruikbare afdekhoezen voor pallets en rolcontainers ter vervanging van plastic wikkelfolie krijgen 36% MIA."},
            {"title": "Nieuw: F 1703 Spoelwater/Verf", "body": "Gecontroleerd inzamelen en reinigen van verfresten en spoelwater (ook zuivel/voeding) krijgt 45% MIA + 75% Vamil."},
            {"title": "Nieuw: A 1222 & D 2654", "body": "Ultrasone toiletreiniging zonder chemie (A 1222: 36%+Vamil) en CO2-vervloeiingsinstallaties (D 2654: 36%) zijn toegevoegd."},
            {"title": "Chemische Recycling (1409)", "body": "Blijft sterk gepositioneerd voor hoogwaardige kunststof-opwerking naar nieuw granulaat/monomeer; let op CMP-eisen."},
            {"title": "Vervallen Hfdst. 1-Codes", "body": "F 1570 (asfaltcentrale -> generiek doelvoorschrift), F 1561, F 1315, F 1310, F 1212 en A 1281 zijn in 2026 geschrapt."},
            {"title": "DEI+ CE vs. MIA\\Vamil", "body": "Pilots/demo's (TRL 6–8) vóór opdracht in DEI+ CE; marktrijpe circulaire installaties (TRL 9) binnen 3 mnd na order in MIA\\Vamil."}
        ]
    }
])

MODULES.extend([
    {
        "id": 40,
        "code": "Module 40",
        "scheme": "MIA\\Vamil",
        "track": "Circulaire Economie, Water & Natuur",
        "level": "Basis",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Waterbesparing, Hemelwateropvang, Grijswatersystemen & Klimaatadaptatie",
        "durationSec": 435,
        "durationLabel": "7:15",
        "estManualReadMin": 55,
        "teams": ["Alle teams", "Vastgoed", "Wonen", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Milieulijst 2026 (D 5342, F 5344, A 5145, 2205); Subvention Klimaatadaptatie & Bedrijfsterreinen 2026",
        "legalBasis": "Wet IB 2001 art. 3.42a; Aanwijzingsregeling 2009 bijlage Milieulijst 2026 Hfdst. 1 en Hfdst. 5 (codes D 5342, F 5344, A 5145); Bbl / NEN 3215",
        "context": {
            "policyWhy": "Extreme hoosbuien en langdurige droogte maken klimaatadaptatie en zoetwaterbesparing urgente prioriteiten op Nederlandse bedrijfsterreinen en in gebouwen. Waar reguliere dakgoten en plastic regenkratten niet langer als milieukoploper gelden, stuurt de Milieulijst 2026 nadrukkelijk op plasticvrij vergroenen, bovengronds of natuurlijk infiltreren (wadi's onder D 5342), dynamisch gestuurde retentiedaken (F 5344), decentrale medicijnrestenzuivering (A 5145) en gesloten grijs- en proceswaterkringen. Tegelijk zijn klassieke druppelbevloeiing (E 2832) en standaard glastuinbouw-ontzouting (A 2145) in 2026 geschrapt.",
            "clientSignals": [
                "\"We leggen bij onze bestaande fabriek een nieuwe parkeerplaats aan met ondergrondse plastic infiltratiekratten\" → Stop! In 2026 zijn plastic infiltratiekratten uitgesloten van MIA\\Vamil; stuur het ontwerp om naar een open wadi of plasticvrije infiltratievoorziening onder D 5342!",
                "\"We breken 2.000 m² dicht asfalt op ons bedrijventerrein open om er een beplante wadi en groene parkeerstroken van te maken\" → Topkans 2026! Let op het vastgestelde maximumbedrag per m² (bijv. max €150/m² voor het vervangen van dichte verharding door vegetatie).",
                "\"De gemeente eist in de omgevingsvergunning dat wij 60 mm regenwater op eigen terrein bergen\" → Alarmbel! Als een infiltratievoorziening een directe verplichting van het bevoegd gezag is, vervalt MIA-code D 5342 (tenzij je aantoonbaar bovenwettelijk meer buffert).",
                "\"We leggen op onze bestaande logistieke loods een slim retentiedak met weersvoorspellende klep aan (F 5344)\" → Uitstekend! F 5344 biedt 45% MIA + 75% Vamil — controleer alleen of de loods niet zelf al onder 5200–5230 wordt gemeld.",
                "\"Onze camping in het buitengebied heeft geen rioolaansluiting en wil microverontreinigingen en medicijnresten uit afvalwater halen\" → Check code A 5145 (36% MIA + 75% Vamil): ideaal voor recreatiebedrijven zonder riool die geen extra brijn lozen.",
                "\"We plaatsen nieuwe regenpijpen en dakgoten om het hemelwater naar de wadi te leiden — mogen die mee in D 5342?\" → Nee! Gebouwriolering zoals dakgoten en hemelwaterafvoeren op of aan het gebouw (NEN 3215) is expliciet uitgesloten."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Plasticvrij Vergroenen & Wadi bij Bestaand Pand",
                    "title": "Ontstenen bedrijventerrein + wadi (D 5342) + retentiedak (F 5344)",
                    "sector": "Vastgoed / Groothandel (Vpb 25,8%)",
                    "investment": "€140.000 voor vervangen 1.000 m² dichte verharding door vegetatie + aanleg wadi (D 5342) en €110.000 voor dynamisch retentiedak (F 5344) op bestaand pand",
                    "calculation": "Wadi & ontharding (binnen €150/m² cap, D 5342 = 36% MIA): €140.000 × 36% = €50.400 aftrek (€13.003 Vpb). Retentiedak F 5344 (45% MIA + 75% Vamil): €110.000 × 45% = €49.500 aftrek (€12.771 Vpb) + ~€2.800 Vamil-NCW.",
                    "outcome": "Ruim €28.574 fiscaal en liquiditeitsvoordeel op klimaatadaptatie van een bestaand terrein, plus gemeentelijke rioolheffingskorting."
                },
                {
                    "label": "Casus B — Recreatiepark Zonder Riool + Waterrecirculatie",
                    "title": "Decentrale zuivering (A 5145) inclusief infiltratievoorziening",
                    "sector": "Recreatie / Toerisme (IB-ondernemer, 49,5% schijf, effectief ~43,2%)",
                    "investment": "€175.000 voor IBA-plus zuiveringsinstallatie die medicijnresten en hormonen verwijdert (A 5145)",
                    "calculation": "Code A 5145 geeft 36% MIA + 75% Vamil: €175.000 × 36% = €63.000 extra aftrek. Na 12,7% MKB-winstvrijstelling (€54.999 grondslag × 49,5%) = €27.225 directe IB-besparing, plus ~€4.800 rente-/timingvoordeel uit €131.250 vervroegde Vamil-afschrijving.",
                    "outcome": "Circa €32.025 netto voordeel (18,3% van de investering), bovenop KIA-optimalisatie."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 (Kritiek)",
                    "title": "Plastic infiltratiekratten of kunststof krattenbuffers melden in 2026",
                    "risk": "De Milieulijst 2026 voert 'plasticvrij vergroenen en water bergen' als harde norm: plastic infiltratiekratten onder het parkeerterrein komen niet langer in aanmerking voor MIA\\Vamil.",
                    "recovery": "Vervang kunststof kratten in het bestek door open wadi's, lavakoffers/natuurlijke grindpakketten of verhoogde vegetatieberging."
                },
                {
                    "rank": "#2 (Hoog)",
                    "title": "Wettelijk verplichte waterberging of gebouwriolering aanmelden",
                    "risk": "D 5342 vereist dat het vergroten van de infiltratiecapaciteit bij een bestaand gebouw plaatsvindt én géén verplichting van het bevoegd gezag is; ook dakgoten en regenpijpen (gebouwriolering) zijn uitgesloten.",
                    "recovery": "Check de omgevingsvergunning en waterschapskeur vooraf en bewijs dat de maatregel vrijwillig boven de bestaande situatie of minimumeis uitgaat."
                },
                {
                    "rank": "#3 (Samenloop)",
                    "title": "Losse waterberging melden naast een duurzaam BREEAM/GPR-nieuwbouwpand",
                    "risk": "Bij nieuwbouw of renovatie die al onder 5200–5230 wordt gemeld, zijn terreinkosten (D 5342 / A 5145) en retentiedaken (F 5344) uitgesloten van afzonderlijke MIA-melding.",
                    "recovery": "Benut D 5342, F 5344 en A 5145 vooral bij bestaande bedrijfspanden en -terreinen die niet in een gebouwcertificaat-melding zitten."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1: Bestaand Pand vs. Nieuwbouw-Gebouwmelding Toetsen",
                    "detail": "Check of het project een aanpassing aan een bestaand terrein/pand is (open voor D 5342 / F 5344) en niet al in gebouwcodes 5200–5230 zit."
                },
                {
                    "step": "Stap 2: Plasticvrij & Bovenwettelijk Verifiëren",
                    "detail": "Controleer het ontwerp op afwezigheid van plastic infiltratiekratten en bevestig met de gemeente/waterschap dat het niet om een verplichte waterberging gaat."
                },
                {
                    "step": "Stap 3: Afbakening & m²-Maxima Berekenen",
                    "detail": "Haal dakgoten en regenpijpen (NEN 3215) uit de offerte, toets verhardingsvervanging op het €150/m²-plafond en check de €2.500-drempel."
                },
                {
                    "step": "Stap 4: Gemeentelijke Subsidies naast MIA Checken",
                    "detail": "Toets of een gemeentelijke/waterschaps-klimaatadaptatiesubsidie samenloopt binnen AGVV of beter verrekend wordt vóór MIA-melding."
                }
            ],
            "nlBestPractice": "Loop bij elke MKB-ondernemer met een verouderd bedrijventerrein een rondje om het pand: verouderd asfalt, wateroverlast op het parkeerterrein en een leeg plat dak zijn in 2026 directe triggers voor D 5342 (wadi) en F 5344 (retentiedak) — mits je de plastic infiltratiekratten direct uit de offerte laat schrappen.",
            "stackingLinks": [
                {
                    "label": "Combineer waterberging met Groene Daken & Biodiversiteit (Module 41)",
                    "relation": "Combineren",
                    "targetModuleId": 41
                },
                {
                    "label": "Check proceswater- en spoelwaterhergebruik (F 1703) in Module 39",
                    "relation": "Combineren",
                    "targetModuleId": 39
                },
                {
                    "label": "Let op: bij BREEAM/GPR-nieuwbouw (Module 34) zijn terreinkosten uitgesloten",
                    "relation": "Alternatief",
                    "targetModuleId": 34
                }
            ]
        },
        "scenes": [
            {
                "title": "1. Plasticvrij vergroenen & waterberging als 2026-prioriteit",
                "durationSec": 75,
                "citation": "RVO Milieulijst 2026 (D 5342, F 5344, A 5145); Subvention Vastgoed 2026",
                "spokenText": "Wateroverlast en hittestress maken klimaatadaptatie op bedrijfsterreinen tot een speerpunt van de Milieulijst tweeduizend zesentwintig. RVO moedigt ondernemers aan om dichte bestrating te vervangen door groen, wadi's en slimme retentiedaken — maar stelt wel een opvallende nieuwe norm: plasticvrij vergroenen. Kunststof infiltratiekratten onder parkeerplaatsen komen in tweeduizend zesentwintig niet meer in aanmerking. Ondernemers moeten kiezen voor natuurlijke wadi's, lavagranulaat of dynamische daken.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Water & Klimaatadaptatie op Milieulijst 2026",
                    "subheading": "Focus op plasticvrij bufferen, infiltreren en decentraal zuiveren",
                    "items": [
                        {"label": "D 5342 Wadi / Infiltratie", "value": "36% MIA", "note": "Bestaande situatie ontstenen/infiltreren; geen plastic kratten!", "tone": "success"},
                        {"label": "F 5344 Retentiedak", "value": "45% MIA + 75% Vamil", "note": "Dakbuffering met dynamisch gestuurde afvoer op weersdata", "tone": "primary"},
                        {"label": "A 5145 Decentrale zuivering", "value": "36% MIA + 75% Vamil", "note": "Verwijdert medicijnresten/hormonen bij panden zonder riool", "tone": "success"},
                        {"label": "Ontharden (vegetatie)", "value": "Max €150 / m²", "note": "Dichte verharding vervangen door groen kent vaste m²-maxima", "tone": "warning"}
                    ],
                    "callout": "Plasticvrij vergroenen is de 2026-norm: schrap kunststof kratten direct uit de begroting!"
                }
            },
            {
                "title": "2. Hemelwaterinfiltratie (D 5342) en dynamisch retentiedak (F 5344)",
                "durationSec": 80,
                "citation": "RVO Milieulijst 2026, codes D 5342 & F 5344",
                "spokenText": "Wanneer kies je D vijfduizend driehonderdtweeënveertig en wanneer F vijfduizend driehonderdvierenveertig? D vijfduizend driehonderdtweeënveertig is uitsluitend voor het aanpassen van de bestaande situatie bij woningen of bedrijfsgebouwen om regenwater lokaal in de bodem te infiltreren, buiten de land- en tuinbouw. Wil je regenwater tijdelijk op het dak vasthouden zonder bodem-infiltratie en vertraagd lozen met slimme sensorkleppen, dan biedt het retentiedak onder F vijfduizend driehonderdvierenveertig maar liefst vijfenveertig procent MIA plus Vamil.",
                "slide": {
                    "type": "rules-list",
                    "heading": "D 5342 (Bodem-infiltratie) vs. F 5344 (Retentiedak)",
                    "subheading": "Belangrijkste afbakening en uitgesloten kostenonderdelen",
                    "items": [
                        {"label": "D 5342 Alleen bestaand", "value": "Infiltratiecapaciteit +", "note": "Capaciteit moet toenemen t.o.v. bestaande situatie (niet voor agro)", "tone": "primary"},
                        {"label": "Geen gebouwriolering", "value": "Bbl / NEN 3215 uitgesloten", "note": "Dakgoten, regenpijpen en hemelwaterstandleidingen vallen erbuiten", "tone": "danger"},
                        {"label": "F 5344 Dynamisch dak", "value": "Bufferen zonder infiltratie", "note": "Sensorgestuurde klep loost gecontroleerd vóór piekbuien", "tone": "success"},
                        {"label": "Geen overheidsplicht", "value": "Bovenwettelijkheidseis", "note": "Verplichte waterberging uit omgevingsvergunning is uitgesloten", "tone": "warning"}
                    ],
                    "callout": "Tip: combineer een F 5344 retentiedak op een bestaand pand met vegetatie als blauw-groen dak!"
                }
            },
            {
                "title": "3. Grijswatersystemen, proceswater en decentrale zuivering (A 5145)",
                "durationSec": 75,
                "citation": "RVO Milieulijst 2026 (A 5145, 2205, F 1703)",
                "spokenText": "Naast regenwater groeit de aandacht voor waterbesparing binnen gebouwen en bedrijven. Denk aan grijswater- en regenwaterhergebruikinstallaties die gezuiverd hemel- of douchewater herinzetten voor toiletspoeling of koeltorens, of aan omgekeerde osmose voor luchtwasser-spuiwater onder code B tweeduizend tweehonderdvijf die het waterverbruik met zestig procent verlaagt. Voor campings en buitengebiedlocaties zonder riool verwijdert A vijfduizend honderdvijfenveertig medicijnresten en hormoonverstorende stoffen uit huishoudelijk afvalwater.",
                "slide": {
                    "type": "signals",
                    "heading": "Grijswater, Hergebruik & Zuiveringskansen 2026",
                    "subheading": "Waar bespaart jouw klant aantoonbaar drinkwater of lozing?",
                    "items": [
                        {"label": "A 5145 Buitengebied-zuivering", "value": "Campings / Recreatie", "note": "Locatie zonder riool; verwijdert medicijnresten & multiresistentie", "tone": "success"},
                        {"label": "Grijswater- & spoelwaterkring", "value": "Drinkwaterbesparing", "note": "Hergebruik gezuiverd grijs-/spoelwater (o.a. F 1703 & doelvoorschriften)", "tone": "primary"},
                        {"label": "B 2205 Spuiwater-osmose", "value": "≥60% minder water", "note": "Hergebruik luchtwasserwater; let op: luchtwasser zelf uitgesloten", "tone": "neutral"},
                        {"label": "Vervallen in agro 2026", "value": "E 2832 & A 2145 weg", "note": "Druppelbevloeiing open teelt & losse drainontzouting geschrapt", "tone": "danger"}
                    ],
                    "callout": "Bij A 5145 mag het bedrijf op bedrijfsniveau niet meer brijn gaan lozen!"
                }
            },
            {
                "title": "4. Rekenvoorbeeld: Bedrijventerrein ontstenen + Retentiedak",
                "durationSec": 70,
                "citation": "Subvention Klimaatadaptatie Casus 2026",
                "spokenText": "Bekijk het effect op een bestaand groothandelspand dat last had van wateroverlast en hitte. Door duizend vierkante meter asfalt te vervangen door open groenstroken en een wadi van honderdveertigduizend euro onder D vijfduizend driehonderdtweeënveertig, en een dynamisch retentiedak van honderdtienduizend euro onder F vijfduizend driehonderdvierenveertig te plaatsen, realiseert de BV ruim achtentwintigduizend vijfhonderd euro aan netto Vpb- en Vamil-voordeel op een investering van tweehonderdvijftigduizend euro.",
                "slide": {
                    "type": "case-math",
                    "heading": "Rekencasus Bestaand Bedrijventerrein (€250.000)",
                    "subheading": "Wadi & ontharding (D 5342) + Retentiedak (F 5344) bij 25,8% Vpb",
                    "items": [
                        {"label": "Ontharding + Wadi (D 5342)", "value": "€140.000 × 36% MIA", "note": "Binnen €150/m² max -> €50.400 aftrek -> €13.003 Vpb", "tone": "primary"},
                        {"label": "Retentiedak (F 5344)", "value": "€110.000 × 45% + Vamil", "note": "€49.500 aftrek (€12.771 Vpb) + ~€2.800 Vamil-NCW", "tone": "success"},
                        {"label": "Totaal Fiscaal Voordeel", "value": "€28.574 netto (11,4%)", "note": "Plus evt. KIA-stapeling en lokale waterschapssubsidie", "tone": "success"},
                        {"label": "Voorwaarde check", "value": "Bestaand pand (geen 5215)", "note": "Geen BREEAM/GPR-nieuwbouwmelding; geen plastic kratten", "tone": "warning"}
                    ],
                    "callout": "Combineer op bestaande bedrijventerreinen eventueel ook met F 5102 (biodiversiteit) mits ecologisch rapport!"
                }
            },
            {
                "title": "5. Valkuilen: vergunningseisen, gebouwmelding & NEN-riolering",
                "durationSec": 70,
                "citation": "RVO Milieulijst 2026 (D 5342, A 5145, 5215–5230)",
                "spokenText": "Vier valkuilen zorgen bij water- en klimaatadaptatie regelmatig voor correcties. Ten eerste: als een gemeente of waterschap de waterberging als eis in de omgevingsvergunning opneemt, ontbreekt de vrijwilligheid voor D vijfduizend driehonderdtweeënveertig. Ten tweede: dakgoten en regenpijpen behoren tot de uitgesloten gebouwriolering. Ten derde: naast een duurzaam gebouw onder vijfduizend tweehonderdvijftien tot en met dertig mag je terreininrichting en retentiedak niet los melden. En tot slot: plastic kratten zijn per tweeduizend zesentwintig uitgesloten.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top 4 Afwijzingsrisico's Water & Klimaatadaptatie",
                    "subheading": "Check deze punten altijd vóór indiening bij RVO",
                    "items": [
                        {"label": "Plastic kratten in offerte", "value": "2026 Uitsluiting", "note": "Kunststof infiltratiekratten zijn geschrapt — bouw plasticvrij", "tone": "danger"},
                        {"label": "Verplicht door gemeente", "value": "Geen vrijwilligheid", "note": "Wettelijke waterbergingseis bij uitbreiding sluit D 5342 uit", "tone": "danger"},
                        {"label": "Gebouwriolering meegeclaimd", "value": "NEN 3215 uitgesloten", "note": "Goten en regenpijpen op/aan het gebouw uit factuur schrappen", "tone": "warning"}
                    ],
                    "callout": "Ook A 5145 en D 5342 mogen niet los worden gemeld bij een duurzaam gebouw (5215–5230)."
                }
            },
            {
                "title": "6. Advieschecklist water- en klimaatadaptatie",
                "durationSec": 65,
                "citation": "Subvention Klimaatadaptatie Stappenplan 2026",
                "spokenText": "Adviseer water- en klimaatadaptatie altijd gestructureerd. Controleer eerst of het een bestaand gebouw of terrein betreft zonder lopende gebouw-MIA. Toets of de maatregel vrijwillig en plasticvrij wordt aangelegd, splits goten en bestrating af, check gemeentelijke subsidies op samenloop binnen de staatssteungrenzen en dien binnen drie maanden na het grond- of dakwerkcontract in bij RVO.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappenplan Klimaatadaptieve Projecten",
                    "subheading": "Van terreininspectie naar RVO-goedgekeurde melding",
                    "items": [
                        {"label": "1. Status- & Samenloopscan", "value": "Bestaand vs. 5215–5230", "note": "Geen parallelle duurzame gebouwmelding? Dan route vrij", "tone": "primary"},
                        {"label": "2. Technische Ontwerptoets", "value": "Plasticvrij + vrijwillig", "note": "Schrap plastic kratten; check dat vergunning het niet verplicht", "tone": "success"},
                        {"label": "3. Begrotingsdemarcatie", "value": "Excl. NEN 3215 / Cap", "note": "Goten/pijpen eruit; verhardingsvervanging toetsen op €150/m²", "tone": "warning"},
                        {"label": "4. Lokale Subsidiecheck", "value": "Waterschap + MIA", "note": "Toets gemeentelijke/waterschapssubsidie op AGVV-ruimte", "tone": "neutral"}
                    ],
                    "callout": "Breng naast MIA altijd waterschapssubsidies in kaart — samen verlagen ze de investering fors."
                }
            }
        ],
        "quiz": [
            {
                "question": "Welke belangrijke beperking geldt sinds 2026 voor klimaatadaptieve waterberging en vergroening op bedrijfsterreinen onder de Milieulijst?",
                "options": [
                    "Alleen asfaltverharding mag nog worden toegepast",
                    "Plastic toepassingen zoals ondergrondse plastic infiltratiekratten komen niet langer in aanmerking; plasticvrij vergroenen is de norm",
                    "Wadi's zijn volledig geschrapt uit de Milieulijst 2026",
                    "Alleen agrarische percelen mogen nog D 5342 gebruiken"
                ],
                "correct": 1,
                "explanation": "In 2026 geldt bij klimaatadaptieve bedrijfsterreinen de norm van plasticvrij vergroenen: plastic infiltratiekratten komen niet langer in aanmerking voor MIA\\Vamil.",
                "citation": "Subvention Milieulijst 2026 (Vastgoed / Klimaatadaptatie)"
            },
            {
                "question": "Welke kostenonderdelen zijn in de toelichting van code D 5342 (infiltratiesysteem of wadi) expliciet uitgesloten als 'gebouwriolering'?",
                "options": [
                    "Het graafwerk voor de wadi zelf",
                    "Dakgoten en regenpijpen op, in of aan het gebouw (conform Bbl / NEN 3215)",
                    "De overloopvoorziening naar het oppervlaktewater",
                    "De vegetatielaag in de wadi"
                ],
                "correct": 1,
                "explanation": "Code D 5342 zondert 'gebouwriolering op, in of aan het gebouw' uit; de toelichting noemt expliciet dakgoten en regenpijpen (NEN 3215).",
                "citation": "RVO Milieulijst 2026, code D 5342"
            },
            {
                "question": "Wanneer komt een bedrijfsterrein in de bebouwde kom NIET in aanmerking voor MIA-code D 5342 (infiltratiesysteem of wadi)?",
                "options": [
                    "Als het regenwater naar een open wadi stroomt",
                    "Als het vergroten van de infiltratiecapaciteit een wettelijke verplichting vanuit het bevoegd gezag is of een landbouwperceel betreft",
                    "Als het gaat om een bestaand bedrijfsgebouw met een parkeerterrein",
                    "Als de investering €35.000 bedraagt"
                ],
                "correct": 1,
                "explanation": "Code D 5342 eist expliciet dat het vergroten van de infiltratiecapaciteit bij een bestaand pand geen verplichting vanuit het bevoegd gezag is en geen infiltratievoorziening voor land-/tuinbouw betreft.",
                "citation": "RVO Milieulijst 2026, code D 5342 onderdeel a"
            },
            {
                "question": "Welk maximum investeringsbedrag geldt in 2026 bij het vervangen van dichte verharding door vegetatie op een bedrijfsterrein of parkeerterrein?",
                "options": [
                    "Maximaal €50 per m²",
                    "Maximaal €150 per m²",
                    "Maximaal €700 per m²",
                    "Geen m²-maximum, alleen €25 miljoen per jaar"
                ],
                "correct": 1,
                "explanation": "Voor het vervangen van dichte verharding door vegetatie geldt in 2026 een vastgesteld maximum meldingsbedrag van €150 per vierkante meter.",
                "citation": "Subvention Milieulijst 2026 (Wonen / Bedrijfsterreinen)"
            },
            {
                "question": "Wat is de specifieke bestemming en voorwaarde van code A 5145 (36% MIA + 75% Vamil)?",
                "options": [
                    "Grootschalige rioolwaterzuivering door waterschappen",
                    "Decentrale zuivering van huishoudelijk afvalwater (bijv. campings zonder rioolaansluiting) die medicijnresten, hormoonverstorende stoffen en multiresistente bacteriën verwijdert zonder meer brijnlozing",
                    "Ontzouten van drainagewater in de glastuinbouw (ex-code A 2145)",
                    "Drinkwaterontharding in kantoorpanden"
                ],
                "correct": 1,
                "explanation": "Code A 5145 is bedoeld voor locaties zonder rioolaansluiting (zoals campings/recreatie) die microverontreinigingen als medicijnresten en hormonen onschadelijk maken, zonder toename van brijnlozing.",
                "citation": "RVO Milieulijst 2026, code A 5145"
            },
            {
                "question": "Waarom is code F 5344 (retentiedak met dynamische afvoer) vaak aantrekkelijk voor een bestaand bedrijfsgebouw, maar niet naast BREEAM-nieuwbouw?",
                "options": [
                    "F 5344 geeft 45% MIA + 75% Vamil over het zelfstandige retentiedak op bestaande panden, maar is uitgesloten als onderdeel van een duurzaam gebouw dat al onder 5200–5230 wordt gemeld",
                    "Omdat nieuwbouwpanden geen regenwater mogen opvangen",
                    "Omdat F 5344 alleen geldt op daken kleiner dan 100 m²",
                    "Omdat BREEAM-NL geen dynamische kleppen toestaat"
                ],
                "correct": 0,
                "explanation": "Net als bij groendaken (F 5300) en wadi's (D 5342) stuurt RVO bij nieuwbouw/renovatie op integrale gebouwmeldingen (5200–5230); losse meldingen van terreinkosten/daken daarnaast zijn uitgesloten.",
                "citation": "RVO Milieulijst 2026 (F 5344 / 5200–5230)"
            }
        ],
        "onePager": [
            {"title": "2026 Norm: Plasticvrij", "body": "Plastic infiltratiekratten komen niet meer in aanmerking; kies voor open wadi's, lavakoffers of natuurlijke waterberging."},
            {"title": "D 5342 Wadi / Infiltratie", "body": "36% MIA voor verhogen infiltratiecapaciteit bij bestaand pand/terrein. Excl. gebouwriolering (dakgoten/pijpen NEN 3215) en agro."},
            {"title": "F 5344 Retentiedak", "body": "45% MIA + 75% Vamil voor gecontroleerde waterbuffering op het dak met dynamische (weersgestuurde) afvoer zonder infiltratie."},
            {"title": "Max €150/m² Ontstenen", "body": "Het vervangen van dichte verharding door vegetatie op parkeer- of bedrijfsterreinen is gemaximeerd op o.a. €150 per m²."},
            {"title": "A 5145 Decentrale Zuivering", "body": "36% MIA + 75% Vamil voor locaties zonder riool (campings) ter verwijdering van medicijnresten, hormonen en bacteriën."},
            {"title": "Bovenwettelijkheidseis", "body": "Maatregelen die verplicht zijn opgelegd door gemeente of waterschap in een vergunning komen niet in aanmerking voor D 5342."},
            {"title": "Vervallen Watercodes 2026", "body": "Druppelbevloeiing open teelten (E 2832) en losse drainwaterontzouting in kassen (A 2145) zijn in 2026 van de Milieulijst geschrapt."},
            {"title": "Samenloop Gebouwcodes", "body": "Meldt de klant het pand zelf onder BREEAM/GPR/Circulair (5200–5230)? Dan zijn losse meldingen voor terreininfiltratie uitgesloten."}
        ]
    },
    {
        "id": 41,
        "code": "Module 41",
        "scheme": "MIA\\Vamil",
        "track": "Circulaire Economie, Water & Natuur",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Natuurinclusief Bouwen, Groene Daken, Biodiversiteit & Stikstofreductie",
        "durationSec": 435,
        "durationLabel": "7:15",
        "estManualReadMin": 64,
        "teams": ["Alle teams", "Vastgoed", "Wonen", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Milieulijst 2026 (F 5300 Groendak, F 5102 Biodiversiteit, Groene gevels); Subvention Natuurinclusief 2026",
        "legalBasis": "Wet IB 2001 art. 3.42a en art. 3.31; Aanwijzingsregeling 2009 bijlage Milieulijst 2026 Hfdst. 5 (codes F 5300, F 5102); Omgevingswet (natuurbescherming)",
        "context": {
            "policyWhy": "In 2026 verschuift de Milieulijst in Hoofdstuk 5 merkbaar richting aantoonbare biodiversiteitswinst, klimaatverkoeling en natuurinclusieve inrichting rondom gebouwen en bedrijfsterreinen. Codes als F 5300 (groendak) en F 5102 (voorzieningen voor het versterken van biodiversiteit) bieden met 45% MIA + 75% Vamil ruim 14% netto belastingvoordeel, maar stellen dit jaar scherpere bewijs- en integratie-eisen: een hoveniersplan volstaat bij F 5102 expliciet niet als ecologisch rapport, verplichte natuurcompensatie blijft uitgesloten en losse melding naast duurzame gebouwcodes (5200–5230) is geblokkeerd.",
            "clientSignals": [
                "\"We leggen op ons bestaande magazijn een groot sedum- en kruidendak aan inclusief nestkastjes en irrigatie\" → Fantastisch! Code F 5300 geeft 45% MIA + 75% Vamil (excl. eventuele nieuwe dakconstructie, bestrating en buitenmeubilair).",
                "\"Onze hovenier heeft een mooi beplantingsplan getekend met inheemse struiken voor F 5102 — dat sturen we mee\" → Alarmbel! RVO vermeldt expliciet in F 5102 dat een plan van een hovenier géén ecologisch rapport of advies van een relevante ecologische adviesorganisatie is!",
                "\"We bouwen een nieuw GPR-kantoor (5221) en zetten er een groen dak (F 5300) en vogelbosjes (F 5102) op die we apart gaan melden\" → Stop! In 2026 zijn zowel F 5300 als F 5102 uitgesloten van aparte melding als ze bij een duurzaam gebouw (5200–5230) horen.",
                "\"Voor onze natuurvergunning (stikstof / Wet natuurbescherming) moeten we verplicht tien vleermuiskasten en een haag aanleggen\" → Pas op: wat wettelijk is voorgeschreven door het bevoegd gezag of als GLB-randvoorwaarde geldt, komt niet in aanmerking voor F 5102!",
                "\"We voorzien de bedrijfshal van een levende groene gevel én impregneren de restgevel zonder PFAS of siliconen\" → Goed getimed! Zowel groene gevels/muren als PFAS-, siliconen-, silaan- en siloxaanvrije gevelimpregnering staan kansrijk op de 2026-lijst.",
                "\"Op ons bedrijventerrein plaatsen we naast de bloemenweide ook picknickbanken, straatverlichting en geprefabriceerde speeltoestellen\" → Filter direct uit de begroting: bestrating, buitenmeubilair en geprefabriceerde speeltoestellen zijn uitgesloten bij F 5300 en F 5102!"
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Biodivers Bedrijventerrein (F 5102) met Ecologisch Advies",
                    "title": "Transformatie van verhard bedrijventerrein naar inheems natuurpark met waterpartij",
                    "sector": "Industrie / Foodbedrijf (Vpb 25,8%)",
                    "investment": "€135.000 voor inheemse beplanting, houtwallen, vleermuisvriendelijke verlichting, bijenhotels, natuurlijke vijver en natuurzuilen (onderbouwd met ecologisch rapport)",
                    "calculation": "F 5102 (45% MIA + 75% Vamil): €135.000 × 45% = €60.750 extra winstaftrek (€15.674 Vpb-besparing). Door 75% Vamil (€101.250) in jaar 1 af te schrijven op de duurzame inrichting komt daar ca. €3.400 NCW-rentevoordeel bij.",
                    "outcome": "Circa €19.074 netto fiscaal voordeel (~14,1%), mits vooraf een erkend ecologisch bureau het rapport heeft opgesteld en het pand zelf niet onder 5215–5230 valt."
                },
                {
                    "label": "Casus B — Groendak Renovatie Bestaand Kantoor (F 5300)",
                    "title": "Versterken bestaand dak + biodivers retentiegroendak van 1.800 m²",
                    "sector": "Zakelijke dienstverlening (Vpb 25,8%)",
                    "investment": "€160.000 totaal: €95.000 vegetatie-, substraat- en drainagelaag + €35.000 constructieve dakversterking en dakbedekking + €15.000 dakterrastegels en meubilair + €15.000 bevloeiing/nestkastjes",
                    "calculation": "Dakterrastegels (€15.000) worden uitgesloten. De €145.000 kwalificerende kosten (bij bestaand dak mogen noodzakelijke constructieve aanpassing, isolatie en dakbedekking mee!) vallen onder F 5300: 45% MIA = €65.250 aftrek (€16.835 Vpb) + ~€3.650 Vamil-NCW.",
                    "outcome": "€20.485 netto voordeel op een bestaand kantoorgebouw; bij nieuwbouw waren de dakconstructiekosten zelf uitgesloten geweest."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 (Kritiek)",
                    "title": "Hoveniersofferte indienen in plaats van een erkend ecologisch rapport bij F 5102",
                    "risk": "RVO stelt in F 5102 dat aantoonbare biodiversiteitswinst onderbouwd moet zijn met een ecologisch rapport of advies van een erkende ecologische organisatie. Een beplantingsplan van een hovenier wordt resoluut afgewezen.",
                    "recovery": "Schakel vóór aanleg een gecertificeerd ecoloog (NGB-lid, LandschappenNL of erkende adviesorganisatie) in voor een formeel biodiversiteitsadvies."
                },
                {
                    "rank": "#2 (Hoog)",
                    "title": "Wettelijk verplichte natuurcompensatie of GLB-randvoorwaarden melden",
                    "risk": "Maatregelen die verplicht zijn opgelegd door het bevoegd gezag (bijv. saldering of vergunningsvoorschrift onder de Omgevingswet) of als GLB-randvoorwaarde gelden, zijn uitgesloten van F 5102.",
                    "recovery": "Documenteer met de omgevingsvergunning dat de gemelde biodiversiteitsvoorzieningen vrijwillig en bovenwettelijk worden gerealiseerd."
                },
                {
                    "rank": "#3 (Financieel)",
                    "title": "Groendak of terreingroen dubbel claimen naast BREEAM/GPR of terrasmeubilair meenemen",
                    "risk": "In 2026 mogen F 5300 en F 5102 niet los worden gemeld naast een gebouw onder 5200–5230; bovendien zijn bestrating, meubilair, speeltoestellen en bij nieuwbouw de dakconstructie uitgesloten.",
                    "recovery": "Splits offertes van hoveniers en dakdekkers scherp: zet tegels, bankjes, bestrating en geprefabriceerde toestellen op een aparte factuurregel."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1: Integrale Gebouwcheck (5200–5230)",
                    "detail": "Verifieer of het aangrenzende pand al in BREEAM, GPR of Circulair Bouwen is gemeld; zo ja, dan vervalt losse melding voor F 5300 en F 5102."
                },
                {
                    "step": "Stap 2: Bovenwettelijkheid & GLB Toetsen",
                    "detail": "Check omgevingsvergunning, ecologische quickscan en bij agrariërs het GLB-bouwplan: alleen vrijwillige maatregelen boven de wettelijke eis kwalificeren."
                },
                {
                    "step": "Stap 3: Erkend Ecologisch Advies Contracteren",
                    "detail": "Laat bij F 5102 vóór uitvoering een officieel ecologisch rapport opstellen (conform richtlijnen van bijv. Checklist Groen Bouwen / Vlinderstichting) — geen hoveniersschets!"
                },
                {
                    "step": "Stap 4: Offerte Opschonen & Melden (<3 mnd)",
                    "detail": "Haal bestrating, meubilair, speeltoestellen en nieuwbouwdakconstructie uit het meldbedrag en dien binnen 3 maanden na opdrachtbevestiging in."
                }
            ],
            "nlBestPractice": "Combineer bij logistieke en industriële klanten met een bestaand pand vaak drie F-codes (allemaal 45% MIA + 75% Vamil): F 5300 (groendak) + F 5344 (retentiedak) + F 5102 (biodivers terrein met ecologisch rapport). Zo financier je een complete groene campus voor netto ruim 14% belastingkorting.",
            "stackingLinks": [
                {
                    "label": "Koppel groene daken en wadi's aan Hemelwateropvang (Module 40)",
                    "relation": "Combineren",
                    "targetModuleId": 40
                },
                {
                    "label": "Check het samenloopverbod met Duurzame Gebouwen 5200–5230 (Module 34)",
                    "relation": "Alternatief",
                    "targetModuleId": 34
                },
                {
                    "label": "Bekijk agroforestry & agrarische stikstofmaatregelen in Module 42",
                    "relation": "Vervolgstap",
                    "targetModuleId": 42
                }
            ]
        },
        "scenes": [
            {
                "title": "1. Biodiversiteit & natuurinclusief bouwen centraal in 2026",
                "durationSec": 75,
                "citation": "RVO Milieulijst 2026 (F 5300, F 5102); Subvention Natuurinclusief 2026",
                "spokenText": "Waar groen vroeger vooral als esthetische bijzaak werd gezien, verankert de Milieulijst tweeduizend zesentwintig biodiversiteit als volwaardig ontwerpthema. Zowel groene daken onder code F vijfduizend driehonderd als voorzieningen voor biodiversiteit onder code F vijfduizend honderdtwee behoren tot de absolute F-topklasse: vijfenveertig procent MIA plus vijfenzeventig procent Vamil. Tegelijk eist RVO in tweeduizend zesentwintig integrale gebouwplannen én een serieus ecologisch rapport als bewijs.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Natuurinclusief Bouwen & Groen op Milieulijst 2026",
                    "subheading": "Hoogste fiscale stimulering (F-codes) mits aan strenge eisen voldaan",
                    "items": [
                        {"label": "F 5300 Groendak", "value": "45% MIA + 75% Vamil", "note": "Vegetatie-, substraat- & drainagelaag + nesteling/bevloeiing", "tone": "success"},
                        {"label": "F 5102 Biodiversiteit", "value": "45% MIA + 75% Vamil", "note": "Inheems groen, nestkasten, natuurvijvers, vleermuisverlichting", "tone": "success"},
                        {"label": "Groene gevel & PFAS-vrij", "value": "Gevelvergroening / impregneren", "note": "Gevelimpregnering zonder PFAS, siliconen, silanen en siloxanen", "tone": "primary"},
                        {"label": "Strengere 2026-eis", "value": "Ecologisch rapport", "note": "Hoveniersplan bij F 5102 is expliciet afgewezen door RVO!", "tone": "danger"}
                    ],
                    "callout": "Beide F-codes leveren bij 25,8% Vpb ruim 14% netto belasting- en liquiditeitsvoordeel op."
                }
            },
            {
                "title": "2. Groendak (F 5300): bestaande bouw vs. nieuwbouw",
                "durationSec": 75,
                "citation": "RVO Milieulijst 2026, code F 5300",
                "spokenText": "Bij een groendak onder F vijfduizend driehonderd maakt het financieel een groot verschil of je werkt op een bestaand dak of op nieuwbouw. Naast de vegetatie-, substraat- en drainagelaag mogen dakisolatie, dakbedekking, bevloeiing, nestelvoorzieningen en bij bestaande daken ook de noodzakelijke constructieve dakversterking mee in de MIA. Bij nieuwbouw zijn de kosten van de dakconstructie zelf altijd uitgesloten, net als bestrating, speeltoestellen en dakterrasmeubilair.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Wat Mag Wél en Niet Mee onder Groendak F 5300?",
                    "subheading": "Exacte kostenafbaking uit de RVO-codeomschrijving 2026",
                    "items": [
                        {"label": "Altijd subsidiabel", "value": "Groen-, substraat- & drainagelaag", "note": "Plus kunstmatige bevloeiing, verankering en nestelvoorzieningen", "tone": "success"},
                        {"label": "Extra bij bestaand dak", "value": "Constructieve aanpassing + dakbedekking", "note": "Ook dakisolatie (en versteviging bestaand dak voor draagkracht)", "tone": "primary"},
                        {"label": "Uitgesloten bij nieuwbouw", "value": "Dakconstructie + gebouw 5200–5230", "note": "Geen draagconstructie nieuwbouw; verbod naast duurzame gebouwmelding", "tone": "danger"},
                        {"label": "Dakterras-inrichting", "value": "Bestrating & meubilair eruit", "note": "Tegels, loungebanken en speeltoestellen strikt buiten F 5300 houden", "tone": "warning"}
                    ],
                    "callout": "In 2026 vervalt losse melding F 5300 zodra het gebouw zelf al onder 5200–5230 wordt gemeld."
                }
            },
            {
                "title": "3. Biodiversiteit (F 5102), ecologisch rapport & stikstofkoppeling",
                "durationSec": 80,
                "citation": "RVO Milieulijst 2026, code F 5102; Checklist Groen Bouwen",
                "spokenText": "Code F vijfduizend honderdtwee biedt fantastische kansen voor bedrijventerreinen en campussen: inheemse beplanting, houtwallen, luwtehagen, veedrinkpoelen, natuurzwemvijvers, kweekkasten voor sluipwespen en vleermuisvriendelijke verlichting. Maar twee poortwachters zijn streng. Ten eerste mag het geen wettelijke vergunningseis of GLB-randvoorwaarde zijn, zoals verplichte stikstof- of soortencompensatie. Ten tweede moet een onafhankelijke ecoloog de biodiversiteitswinst onderbouwen — een hovenierstekening accepteert RVO niet.",
                "slide": {
                    "type": "signals",
                    "heading": "Eisenpakket Biodiversiteit (F 5102) & Stikstofkader",
                    "subheading": "Waar RVO in 2026 scherp op controleert",
                    "items": [
                        {"label": "Erkend ecologisch rapport", "value": "Verplicht bewijsstuk", "note": "Hoveniersplan is ongeldig; gebruik erkend ecologisch adviesbureau", "tone": "danger"},
                        {"label": "Toegestane elementen", "value": "Inheems + nesten + wadi", "note": "Ook vleermuisvriendelijke verlichting, hagen, houtwallen, natuurvijver", "tone": "success"},
                        {"label": "Vrijwilligheid & Stikstof", "value": "Geen wettelijke plicht", "note": "Opgelegde natuurcompensatie of GLB-voorwaarde krijgt €0 MIA", "tone": "warning"},
                        {"label": "Agroforestry uitzondering", "value": "Zie code A 2300", "note": "Landbouw-agroforestry kent in Hfdst. 2 zijn eigen code A 2300", "tone": "neutral"}
                    ],
                    "callout": "Combineer biodiversiteit op het terrein met elektrische bouwmachines (E 3413) voor integrale stikstofwinst."
                }
            },
            {
                "title": "4. Rekenvoorbeeld: Bestaand terrein + sedum-/biodiversiteitsdak",
                "durationSec": 70,
                "citation": "Subvention Natuurinclusief Rekenmodel 2026",
                "spokenText": "Laten we rekenen aan een voedselverwerker met een bestaand pand en een kaal bedrijfsterrein. De ondernemer investeert honderdvijfendertigduizend euro in inheemse beplanting, houtwallen en vleermuisverlichting onder F vijfduizend honderdtwee, én honderdvijfenveertigduizend euro netto aan een verstevigd biodivers groendak onder F vijfduizend driehonderd. Op tweehonderdtachtigduizend euro geeft dat ruim negenendertigduizend vijfhonderd euro netto belasting- en liquiditeitsvoordeel.",
                "slide": {
                    "type": "case-math",
                    "heading": "Casus Natuurinclusieve Campus (€280.000 netto grondslag)",
                    "subheading": "Combinatie F 5102 (terrein) + F 5300 (bestaand dak) bij 25,8% Vpb",
                    "items": [
                        {"label": "F 5102 Terrein (€135.000)", "value": "€60.750 MIA + Vamil", "note": "€15.674 Vpb-besparing + ~€3.400 Vamil-NCW (met ecoloograpport)", "tone": "success"},
                        {"label": "F 5300 Dak (€145.000)", "value": "€65.250 MIA + Vamil", "note": "€16.835 Vpb-besparing + ~€3.650 Vamil-NCW (excl. €15k terrastegels)", "tone": "primary"},
                        {"label": "Totaal Voordeel", "value": "~€39.559 (14,1%)", "note": "Bovenop eventuele KIA-combinatie in het MKB", "tone": "success"},
                        {"label": "Ecologische toets", "value": "€2.500–€4.000 advies", "note": "Klein investeringsbedrag in erkend ecoloog borgt €19k+ bij F 5102", "tone": "neutral"}
                    ],
                    "callout": "Een erkend ecologisch advies verdient zichzelf bij F 5102 vrijwel altijd vijf- tot tienvoudig terug."
                }
            },
            {
                "title": "5. Valkuilen: hoveniersplan, terrasmeubilair & gebouwoverlap",
                "durationSec": 70,
                "citation": "RVO Milieulijst 2026 (F 5300 / F 5102 toelichting)",
                "spokenText": "Vier valkuilen moeten in jouw adviesgesprek standaard worden afgevangen. Eén: vertrouw nooit op een hovenierstekening voor code F vijfduizend honderdtwee, eis vooraf een echt ecologisch advies. Twee: claim F vijfduizend driehonderd of F vijfduizend honderdtwee nooit afzonderlijk als het pand zelf al onder BREEAM, GPR of Circulair Bouwen gaat. Drie: haal terrastegels, buitenmeubels en prefab-speeltoestellen van de offerte. En vier: toets altijd op vergunningsplichten.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top 4 Valkuilen Natuurinclusief Bouwen 2026",
                    "subheading": "Waarom RVO groenaanvragen schrapt of corrigeert",
                    "items": [
                        {"label": "Alleen hoveniersplan", "value": "Direct afgewezen", "note": "RVO eist onafhankelijk ecologisch advies/rapport bij F 5102", "tone": "danger"},
                        {"label": "Los naast BREEAM/GPR", "value": "Verboden in 2026", "note": "Geen aparte F 5300 / F 5102 bij duurzaam gebouw onder 5200–5230", "tone": "danger"},
                        {"label": "Meubilair & bestrating", "value": "Niet subsidiabel", "note": "Terras, bankjes en geprefabriceerde speeltoestellen weglaten", "tone": "warning"}
                    ],
                    "callout": "Ook een natuurzwemvijver en natuurlijke speelelementen (onbewerkt hout/keien) mogen onder F 5102 wél."
                }
            },
            {
                "title": "6. Adviesworkflow voor vergroening & biodiversiteit",
                "durationSec": 65,
                "citation": "Subvention Team Vastgoed & Wonen 2026",
                "spokenText": "Neem in elke duurzaamheidssessie bij bestaande gebouwen of nieuwe bedrijventerreinen een vaste natuurinclusieve check op. Vraag of er een nieuwbouw-MIA loopt, laat tijdig een erkend ecologisch advies opstellen via bijvoorbeeld Checklist Groen Bouwen, splitst dakterrastegels en meubilair strikt af en meld de kwalificerende groendak- en biodiversiteitsopdrachten binnen drie maanden na ondertekening van de aannemers- of hoveniersofferte.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappenplan F 5300 & F 5102",
                    "subheading": "Audit-proof dossier voor groene daken en natuurinclusieve terreinen",
                    "items": [
                        {"label": "1. Samenloop- & Plichtcheck", "value": "Geen 5200–5230 / Geen plicht", "note": "Bevestig dat geen gebouw-MIA loopt en vergunning het niet eist", "tone": "primary"},
                        {"label": "2. Ecoloog Inschakelen", "value": "Vóór opdracht F 5102", "note": "Gebruik Checklist Groen Bouwen / Vlinderstichting / NL Terreinlabel", "tone": "success"},
                        {"label": "3. Offerte-Splitsing", "value": "Alleen groenkosten", "note": "Scheid tegels, buitenmeubels en prefab-speeltoestellen op offerte", "tone": "warning"},
                        {"label": "4. Binnen 3 Mnd Melden", "value": "Mijn RVO + Bewijs", "note": "Upload opdracht + ecologisch rapport; benut 45% MIA + 75% Vamil", "tone": "neutral"}
                    ],
                    "callout": "Gebruik NL Terreinlabel of BREEAM-gebied als leidraad voor een waterdicht ecologisch rapport."
                }
            }
        ],
        "quiz": [
            {
                "question": "Wat zegt RVO expliciet over het vereiste bewijsstuk voor biodiversiteitswinst bij code F 5102?",
                "options": [
                    "Een handgeschreven offerte van een stratenmaker is voldoende",
                    "Een plan van een hovenier volstaat; een ecoloog is niet nodig",
                    "Een plan van een hovenier is géén ecologisch rapport; vereist is een ecologisch rapport of advies van een relevante ecologische onderzoeks- of adviesorganisatie",
                    "Foto's achteraf van bloeiende planten zijn voldoende"
                ],
                "correct": 2,
                "explanation": "De toelichting bij code F 5102 vermeldt letterlijk: 'Een plan van een hovenier is geen ecologisch rapport en ook geen advies van een relevante onderzoeks- of adviesorganisatie.'",
                "citation": "RVO Milieulijst 2026, code F 5102"
            },
            {
                "question": "Welke kosten mogen bij code F 5300 (Groendak) wél bij een bestaand dak worden meegeclaimd, maar zijn bij nieuwbouw expliciet uitgesloten?",
                "options": [
                    "De vegetatielaag en substraatlaag",
                    "Constructieve aanpassingen aan het dak (om het gewicht van het groendak te dragen)",
                    "De nestelvoorzieningen voor vogels",
                    "De kunstmatige bevloeiing"
                ],
                "correct": 1,
                "explanation": "Code F 5300 noemt bij bestaande daken wel 'constructieve aanpassingen bij bestaande daken', maar sluit de kosten voor de dakconstructie in geval van nieuwbouw expliciet uit.",
                "citation": "RVO Milieulijst 2026, code F 5300 onderdeel b"
            },
            {
                "question": "Welke onderdelen moet je altijd uit een groendak- (F 5300) of biodiversiteitsofferte (F 5102) schrappen voordat je meldt?",
                "options": [
                    "Inheemse bomen en vleermuisvriendelijke verlichting",
                    "Bestrating, buitenmeubilair/-inrichting en geprefabriceerde speeltoestellen",
                    "Substraatlaag en drainagematten",
                    "Kweekkasten voor sluipwespen en houtwallen"
                ],
                "correct": 1,
                "explanation": "Bestrating, (buiten)meubilair/-inrichting en (geprefabriceerde) speeltoestellen worden in zowel F 5300 als F 5102 expliciet uitgezonderd.",
                "citation": "RVO Milieulijst 2026, codes F 5300 & F 5102"
            },
            {
                "question": "Een vastgoedbelegger ontwikkelt een nieuw distributiecentrum onder BREEAM-NL code D 5215 en laat een biodiverse bedrijfscampus aanleggen. Mag hij voor de campus ook nog los F 5102 aanvragen?",
                "options": [
                    "Ja, terrein en gebouw zijn altijd aparte aanvragen",
                    "Nee, investeringen in de inrichting van een bedrijfsterrein bij een duurzaam gebouw dat is gemeld onder D 5215–D 5230 komen niet in aanmerking onder F 5102",
                    "Ja, maar alleen als het terrein groter is dan 1 hectare",
                    "Alleen als de hovenier een aparte BV is"
                ],
                "correct": 1,
                "explanation": "Code F 5102 sluit inrichting van een bedrijfsterrein bij een duurzaam gebouw gemeld onder 5215–5230 (en 2023/2024-codes 6115–6130) uit van afzonderlijke melding.",
                "citation": "RVO Milieulijst 2026, code F 5102"
            },
            {
                "question": "Wanneer valt een natuurmaatregel op een bedrijfsterrein of erf buiten code F 5102 wegens het ontbreken van vrijwilligheid?",
                "options": [
                    "Als het bedrijf extra inheemse bloemen zaait vanuit ESG-beleid",
                    "Als de voorziening verplicht is voorgeschreven door het bevoegd gezag (bijv. in een natuur- of omgevingsvergunning) of als randvoorwaarde geldt vanuit het GLB",
                    "Als het gaat om een natuurzwemvijver zonder chloor",
                    "Als de aanleg meer dan €50.000 kost"
                ],
                "correct": 1,
                "explanation": "F 5102 vereist dat de investering niet als randvoorwaarde vanuit het Gemeenschappelijk Landbouwbeleid wordt gesteld en niet is voorgeschreven door het bevoegd gezag.",
                "citation": "RVO Milieulijst 2026, code F 5102 onderdeel a"
            },
            {
                "question": "Welke nieuwere gevelbehandeling komt naast groene gevels in 2026 in aanmerking voor fiscaal voordeel in de gebouwde omgeving?",
                "options": [
                    "Gevelimpregnering op basis van hoogwaardige PFAS-coatings",
                    "Gevelimpregnering zonder PFAS, siliconen, silanen en siloxanen",
                    "Kunststof gevelpanelen van nieuw PVC",
                    "Loodhoudende gevelverf voor monumenten"
                ],
                "correct": 1,
                "explanation": "De Milieulijst 2026 blijft kansen bieden voor groene gevels/muren en milieuvriendelijke gevelimpregnering zonder PFAS, siliconen, silanen en siloxanen.",
                "citation": "Subvention Milieulijst 2026 (Wonen & Gebouwde omgeving)"
            }
        ],
        "onePager": [
            {"title": "Topklasse F-Codes", "body": "Zowel F 5300 (Groendak) als F 5102 (Biodiversiteit) geven 45% MIA + 75% Vamil (>14% netto voordeel bij 25,8% Vpb)."},
            {"title": "Eis F 5102: Echt Rapport!", "body": "Een hoveniersplan is ongeldig! RVO eist een ecologisch rapport of advies van een relevante ecologische advies-/onderzoeksorganisatie."},
            {"title": "Bestaand Dak vs. Nieuwbouw", "body": "Onder F 5300 mogen bij bestaande daken constructieve aanpassingen mee; bij nieuwbouw is de dakconstructie zelf uitgesloten."},
            {"title": "Geen Luxe Tuininrichting", "body": "Schrap bestrating, tegels, buitenmeubilair en geprefabriceerde speeltoestellen altijd uit F 5300 en F 5102 offertes."},
            {"title": "Verbod naast 5200–5230", "body": "Geen aparte melding voor groendak (F 5300) of biodiverse terreininrichting (F 5102) wanneer het gebouw zelf onder BREEAM/GPR/Circulair gaat."},
            {"title": "Geen Vergunningsplicht / GLB", "body": "Verplichte natuurcompensatie (stikstof/Omgevingswet) of GLB-randvoorwaarden zijn uitgesloten van F 5102."},
            {"title": "Groene Gevels & PFAS-vrij", "body": "Ook groene gevels en gevelimpregnering zonder PFAS, siliconen, silanen en siloxanen kwalificeren op de 2026-lijst."},
            {"title": "Agroforestry = A 2300", "body": "Voor agrarische landschapselementen in het kader van agroforestry wijst RVO door naar specifieke landbouwcode A 2300."}
        ]
    },
    {
        "id": 42,
        "code": "Module 42",
        "scheme": "MIA\\Vamil",
        "track": "Agrarisch & Industrie Milieutechnieken",
        "level": "Basis",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Agrarisch & Veehouderij: Emissiearme Stallen, MDV & Mestverwerking",
        "durationSec": 465,
        "durationLabel": "7:45",
        "estManualReadMin": 60,
        "teams": ["Alle teams", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Milieulijst 2026 Hfdst. 2 (MDV 16, B 2200, B 2201, F 2206, E 2207, D 2235, B 2205); Epiic & Sterke Erven MDV16 Update 2026",
        "legalBasis": "Wet IB 2001 art. 3.42a; Aanwijzingsregeling 2009 bijlage Milieulijst 2026 Hfdst. 2 (Voedselvoorziening en landbouwproductie); Maatlat Duurzame Veehouderij (MDV 16)",
        "context": {
            "policyWhy": "De Nederlandse veehouderij staat voor de historische opgave om ammoniak-, methaan- en fijnstofemissies drastisch te verlagen. De Milieulijst 2026 koppelt fiscaal stalvoordeel per 1 januari 2026 aan de nieuwe Maatlat Duurzame Veehouderij versie 16 (MDV 16). Waar enerzijds beperkende eisen rondom grondgebondenheid en het maximumaantal dierplaatsen zijn geschrapt, eist MDV 16 scherpere ammoniakreductie via erkende huisvestingssystemen (zoals HA 1.35 of HA 1.38) en verplicht dit jaar zelfs bij biologische stallen (B 2201) bewezen emissiereductie. Nieuwe troeven zijn het continue ammoniakmeetsysteem (E 2207) en mest/urine-scheiding (F 2206).",
            "clientSignals": [
                "\"We willen een nieuwe biologische melkveestal bouwen en denken automatisch MIA onder B 2201 te krijgen\" → Let op de 2026-aanscherping! Alleen biologische stallen met een erkend huisvestingssysteem met bewezen emissiereductie komen onder B 2201 in aanmerking.",
                "\"We zetten een losse autonome mestverzamelrobot in de bestaande ligboxenstal en melden die onder B 2213\" → Stop! Losse code B 2213 is in 2026 geschrapt; alléén mestrobots die onderdeel zijn van systeem HA 1.38 (zoals Lely Sphere) kunnen onder F 2206!",
                "\"We bouwen in 2026 een grotere MDV-stal voor melkvee, maar we hebben iets minder grond per koe dan vroeger\" → Goed nieuws uit MDV 16: de extra voorwaarden voor grondgebondenheid en het maximumaantal dierplaatsen zijn per 2026 vervallen!",
                "\"We installeren sensoren die in onze stal continu de ammoniakuitstoot meten voor de vergunning\" → Nieuw in 2026! Check code E 2207 (automatisch meetsysteem voor continue ammoniakemissie in een stal)!",
                "\"Als grote pluimveehouder (IPPC-bedrijf) willen we D 2235 gebruiken voor een fijnstofreducerende warmtewisselaar\" → Dubbele afwijzing! In 2026 eist D 2235 ≥50% stofreductie, zijn warmtewisselaars en luchtwassers uitgesloten, én zijn IPPC-bedrijven buitengesloten!",
                "\"Onze varkenshouder koopt een omgekeerde osmose-installatie om spuiwater van de biologische luchtwasser te hergebruiken\" → Topkans onder code 2205: vermindert waterverbruik met ≥60% en maakt concentraat nuttig toepasbaar (excl. luchtwasser zelf)!"
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Rundveestal HA 1.38 + Continue Ammoniakmeting",
                    "title": "Gescheiden mest-/urineopvang (F 2206) + continue NH3-sensor (E 2207)",
                    "sector": "Melkveehouderij (VOF / IB-onderneming, effectief ~43,2% IB-tarief)",
                    "investment": "€220.000 voor emissiearme vloer & Lely Sphere-scheidingssysteem (HA 1.38 onder F 2206) + €28.000 voor continu NH3-meetsysteem (E 2207)",
                    "calculation": "F 2206 (45% MIA + 75% Vamil): €220.000 × 45% = €99.000 aftrek. E 2207 (27% MIA): €28.000 × 27% = €7.560 aftrek. Samen €106.560 extra winstaftrek -> na 12,7% MKB-winstvrijstelling (€93.027 × 49,5%) = €46.048 directe IB-besparing + ~€6.900 NCW uit 75% Vamil op F 2206.",
                    "outcome": "Circa €52.948 totaal fiscaal voordeel, waarbij de vervallen mestrobot dankzij de koppeling aan HA 1.38 in F 2206 volledig behouden blijft!"
                },
                {
                    "label": "Casus B — Spuiwater-Omgekeerde Osmose (Code 2205) bij Varkenshouder",
                    "title": "Waterkringloop luchtwasser & concentraatbenutting",
                    "sector": "Varkenshouderij (Vpb 25,8%)",
                    "investment": "€95.000 voor omgekeerde osmose-eenheid + concentraatopslag + recirculatietank (excl. biologische luchtwasser)",
                    "calculation": "Onder code 2205 (27% MIA + 75% Vamil indien B-code): €95.000 × 27% = €25.650 aftrek (€6.618 Vpb) + ~€2.200 Vamil-NCW, plus forse besparing op spuiwaterafvoerkosten en leidingwater.",
                    "outcome": "€8.818 netto belasting- en liquiditeitsvoordeel + operationele mestafzetbesparing (check of geen landbouwstaatssteunplafond wordt geraakt)."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 (Kritiek)",
                    "title": "Verouderde stalsystemen of biologische stallen zonder bewezen emissiereductie melden",
                    "risk": "Onder MDV 16 (per 2026) zijn diverse oudere stalsystemen geschrapt en moeten ook biologische melkvee-/pluimveestallen (B 2201) beschikken over een systeem met bewezen emissiereductie.",
                    "recovery": "Controleer altijd de officiële MDV 16-lijst en de erkende Rav-/HA-codes (zoals HA 1.35 / HA 1.38) voordat de bouwvergunning of stalorder wordt getekend."
                },
                {
                    "rank": "#2 (Hoog)",
                    "title": "Het verplichte RVO-Kostenoverzicht MDV-stallen en oplevercertificaat onderschatten",
                    "risk": "Voor MDV-stallen geldt een specifiek RVO-kostenoverzicht (wat hoort bij de stal versus erfverharding/melkput/silo's), én na oplevering moet het definitieve MDV-stalcertificaat behaald zijn voor de Belastingdienst.",
                    "recovery": "Werk altijd met het officiële Excel-Kostenoverzicht MDV-stallen van rvo.nl en plan de MDV-oplevercertificering strak in bij de bouwbegeleiding."
                },
                {
                    "rank": "#3 (Samenloop)",
                    "title": "Vervallen agro-technieken of uitgesloten IPPC-stofmaatregelen (D 2235) indienen",
                    "risk": "In 2026 vervielen o.a. losse mestrobots (B 2213), luchtbellen-mixers (B 2209) en ruwvoermengwagens (A 2218). Daarnaast zijn bij D 2235 alle IPPC-pluimveebedrijven uitgesloten wegens BBT-verplichtingen.",
                    "recovery": "Toets het bedrijf eerst op IPPC-status (grote intensieve veehouderij) en vervang geschrapte codes door geïntegreerde HA 1.38-systemen (F 2206) of E 2207."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1: MDV 16 & Rav/HA-Code Toetsen",
                    "detail": "Check of het stalontwerp voldoet aan MDV versie 16 (per 01-01-2026) en welk erkend ammoniakreducerend systeem (bijv. HA 1.35 / HA 1.38) wordt toegepast."
                },
                {
                    "step": "Stap 2: IPPC- & Landbouw-Staatssteun Check",
                    "detail": "Verifieer of het bedrijf onder de IPPC-richtlijn valt (uitsluiting D 2235) en check de Landbouwgroepsvrijstellingsverordening (LVV)-maxima."
                },
                {
                    "step": "Stap 3: Kostenoverzicht MDV-Stallen Invullen",
                    "detail": "Splits de stichtingskosten via het RVO-kostenoverzicht: haal niet-subsidiabele voersilo's, erfverharding of woonhuisdelen uit de grondslag."
                },
                {
                    "step": "Stap 4: Melden (<3 mnd) & Definitief Stalcertificaat Bewaren",
                    "detail": "Meld binnen 3 mnd na tekenen aannemings-/stalorder; behaal tijdig het definitieve MDV16-ontwerp- en oplevercertificaat voor eventuele Belastingdienst-controle."
                }
            ],
            "nlBestPractice": "Combineer in elk staltraject de bouwadviseur (MDV 16-punten), de erfbetreder (stalsysteem HA 1.38 / luchtwasser) en de fiscalist vóórdat het eerste heipalen- of aannemingscontract getekend wordt. Let ook op Vamil-spreiding bij IB-veehouders die in wisselende agrarische prijsjaren pieken kunnen afvlakken.",
            "stackingLinks": [
                {
                    "label": "Bekijk precisielandbouw, gewasbescherming & hoogspanning (Module 43)",
                    "relation": "Combineren",
                    "targetModuleId": 43
                },
                {
                    "label": "Check het volledige overzicht geschrapte agro-codes (B 2213, A 2218 e.a.)",
                    "relation": "Vervolgstap",
                    "targetModuleId": 32
                },
                {
                    "label": "Bewaak certificaten-deadlines (MDV16) en bezwaar bij Belastingdienst (Module 48)",
                    "relation": "Vervolgstap",
                    "targetModuleId": 48
                }
            ]
        },
        "scenes": [
            {
                "title": "1. MDV 16 in 2026: meer bouwruimte, scherpere emissie-eis",
                "durationSec": 80,
                "citation": "RVO Milieulijst 2026 (MDV 16, B 2200, B 2201); Epiic MDV16 Update",
                "spokenText": "Per één januari tweeduizend zesentwintig stapt de gehele veehouderij over op de vernieuwde Maatlat Duurzame Veehouderij, versie zestien. Voor boeren biedt dat twee gezichten. Enerzijds zijn beperkende regels geschrapt: het maximumaantal dierplaatsen en de verplichte grondgebondenheid voor melkvee vervallen, en nieuwbouw hoeft geen verplaatsing meer te zijn. Anderzijds eist RVO voortaan strengere ammoniakreductie via erkende stalsystemen — ook voor biologische stallen onder code B tweeduizend tweehonderdéén!",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "MDV 16 & Veehouderij op de Milieulijst 2026",
                    "subheading": "Balans tussen minder ruimtelijke beperkingen en strengere emissienorm",
                    "items": [
                        {"label": "MDV-versie 2026", "value": "MDV 16 verplicht", "note": "Alle diercategorieën stappen over naar MDV 16-certificering", "tone": "primary"},
                        {"label": "Verruiming 2026", "value": "Geen grond-/dierplafond", "note": "Max dierplaatsen en grondgebondenheidseis melkvee geschrapt", "tone": "success"},
                        {"label": "Strengere emissie-eis", "value": "Erkend HA-systeem", "note": "Verplicht bewezen emissiereductie (o.a. HA 1.35 / HA 1.38)", "tone": "warning"},
                        {"label": "Biologische stal (B 2201)", "value": "27% MIA + 75% Vamil", "note": "Ook bio-stallen moeten nu bewezen emissie reduceren!", "tone": "warning"}
                    ],
                    "callout": "Oudere stalsystemen zijn uit MDV 16 geschrapt — check altijd de nieuwe systemenlijst!"
                }
            },
            {
                "title": "2. Mest-/urinescheiding (F 2206), NH3-meting (E 2207) & spuiwater (2205)",
                "durationSec": 80,
                "citation": "RVO Milieulijst 2026 (F 2206, E 2207, 2205, B 2200)",
                "spokenText": "Wie in de veehouderij naar het hoogste belastingvoordeel zoekt, kijkt naar bronaanpak van mest en ammoniak. Code F tweeduizend tweehonderdzes geeft vijfenveertig procent MIA plus Vamil voor gescheiden opvang van mest en urine in rundveestallen — en hier past in tweeduizend zesentwintig ook nog steeds de mestrobot binnen systeem HA één-punt-achtendertig, zoals de Lely Sphere! Nieuw is E tweeduizend tweehonderdzeven voor continue ammoniakmeting in de stal, plus code tweeduizend tweehonderdvijf voor spuiwater-osmose bij luchtwassers.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Koploperstechnieken Veehouderij & Mestverwerking 2026",
                    "subheading": "Specifieke codes buiten de integrale MDV-stal om",
                    "items": [
                        {"label": "F 2206 Mest/urinescheiding", "value": "45% MIA + 75% Vamil", "note": "Rundvee: bronaanpak incl. mestrobot binnen HA 1.38 (Lely Sphere)", "tone": "success"},
                        {"label": "E 2207 NH3-meetsysteem", "value": "Nieuw 2026 (27% MIA)", "note": "Automatisch systeem voor continu meten van ammoniakemissie", "tone": "primary"},
                        {"label": "2205 Spuiwater-osmose", "value": "≥60% minder water", "note": "Zuivert spuiwater van biologische luchtwasser (excl. wasser zelf)", "tone": "success"},
                        {"label": "B 2200 Innovatieve stal", "value": "27% MIA + 75% Vamil", "note": "Innovatieve diervriendelijke/emissiearme stalsystemen", "tone": "neutral"}
                    ],
                    "callout": "Mestrobots zijn los (B 2213) geschrapt, maar blijven subsidiabel binnen F 2206 (HA 1.38)!"
                }
            },
            {
                "title": "3. Geschrapt & aangescherpt: B 2213, A 2218, B 2209 & D 2235",
                "durationSec": 75,
                "citation": "RVO Milieulijst 2026 (vervallen codes & D 2235)",
                "spokenText": "Een flink deel van de agrarische bezuiniging in tweeduizend zesentwintig raakt vertrouwde stalapparatuur. De losse autonome mestverzamelrobot B tweeduizend tweehonderddertien, de drijfmestmixer met luchtbellen B tweeduizend tweehonderdnegen en het automatische ruwvoermengsysteem A tweeduizend tweehonderdachttien zijn geschrapt als gangbare techniek. Bovendien is bij stofreductie in pluimveestallen onder D tweeduizend tweehonderdvijfendertig de reductie-eis naar vijftig procent opgetrokken en zijn IPPC-bedrijven voortaan uitgesloten.",
                "slide": {
                    "type": "signals",
                    "heading": "Wat Vervalt of Aangescherpt Wordt in de Stal (2026)",
                    "subheading": "Voorkom teleurstelling bij boerenklanten door directe screening",
                    "items": [
                        {"label": "B 2213 Losse mestrobot", "value": "Geschrapt (tenzij F 2206)", "note": "Alleen nog mogelijk binnen erkend systeem HA 1.38 onder F 2206", "tone": "warning"},
                        {"label": "A 2218 Voermengwagen", "value": "Geschrapt per 2026", "note": "Automatisch ruwvoermengsysteem nu gangbaar door arbeidsbesparing", "tone": "danger"},
                        {"label": "B 2209 Luchtbellen-mixer", "value": "Geschrapt per 2026", "note": "Twijfel over daadwerkelijke milieuwinst bij drijfmest mixen", "tone": "danger"},
                        {"label": "D 2235 Pluimvee stof", "value": "≥50% + Geen IPPC", "note": "Excl. warmtewisselaars, strooiselschuiven, wassers en biofilters", "tone": "warning"}
                    ],
                    "callout": "IPPC-veehouderijen moeten via BBT-conclusies al stof reduceren -> geen MIA onder D 2235!"
                }
            },
            {
                "title": "4. Rekenvoorbeeld: Melkveehouderij met HA 1.38 + NH3-sensor",
                "durationSec": 75,
                "citation": "Subvention Team Agrarisch Rekenvoorbeeld 2026",
                "spokenText": "Wat betekent dit financieel op een modern melkveebedrijf dat in tweeduizend zesentwintig investeert? Een melkveehouder koopt voor tweehonderdtwintigduizend euro een gescheiden mest- en urinesysteem volgens HA één-punt-achtendertig onder F tweeduizend tweehonderdzes en plaatst voor achtentwintigduizend euro een continue ammoniaksensor onder E tweeduizend tweehonderdzeven. In de hoogste IB-schijf bespaart dit zesenveertigduizend euro directe belasting plus bijna zevenduizend euro aan Vamil-liquiditeitsvoordeel.",
                "slide": {
                    "type": "case-math",
                    "heading": "Rekencasus Melkveehouderij (IB 49,5% / effectief 43,2%)",
                    "subheading": "HA 1.38 mestscheiding (F 2206) + Continue ammoniakmeting (E 2207)",
                    "items": [
                        {"label": "F 2206 (€220.000)", "value": "45% MIA = €99.000", "note": "€42.782 IB-besparing (na MKB-winstvrijst.) + ~€6.900 Vamil-NCW", "tone": "success"},
                        {"label": "E 2207 (€28.000)", "value": "27% MIA = €7.560", "note": "€3.267 permanente IB-besparing op ammoniaksensoriek", "tone": "primary"},
                        {"label": "Totaal Voordeel", "value": "€52.949 netto (21,4%)", "note": "Bij IB-ondernemers vaak >20% netto voordeel door hoog tarief!", "tone": "success"},
                        {"label": "Let op: VOF / Maatschap", "value": "Plafond 2026 checken", "note": "Check eventuele KIA-ruimte en samentelregels tussen maten", "tone": "warning"}
                    ],
                    "callout": "Bij IB-ondernemers (49,5% toptarief) levert een F-code zelfs na MKB-winstvrijstelling ~19,4% op!"
                }
            },
            {
                "title": "5. Valkuilen: MDV-kostenoverzicht, certificaten & BBT-plicht",
                "durationSec": 75,
                "citation": "RVO Kostenoverzicht MDV-stallen; Belastingdienst MDV-controle",
                "spokenText": "Drie valkuilen maken in agrarische staltrajecten het verschil tussen behoud of terugbetaling van tienduizenden euro's. Ten eerste: stuur bij MDV-stallen altijd het officiële RVO-Kostenoverzicht mee en filter melkrobots, voersilo's of erfverharding die niet kwalificeren netjes uit de stalgrondslag. Ten tweede: na oplevering móét het definitieve MDV-stalcertificaat gehaald worden — de Belastingdienst vraagt dit op bij controle. Ten derde: check landbouwstaatssteunplafonds.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top 3 Valkuilen in Agrarische MIA-Dossiers",
                    "subheading": "Waarom veehouders bij controle achteraf toch worden gekort",
                    "items": [
                        {"label": "Geen definitief MDV-certificaat", "value": "Belastingdienst-correctie", "note": "Definitief certificaat na oplevering is vereist voor behoud MIA", "tone": "danger"},
                        {"label": "Verkeerde stalonderdelen", "value": "Kostenoverzicht volgen", "note": "Erfverharding, silo's of woonhuisdelen nooit in MDV-stalbedrag", "tone": "warning"},
                        {"label": "LVV-staatssteunplafond", "value": "Agrarische AGVV-grens", "note": "Combineer niet blind regionale subsidies met MIA boven max steun", "tone": "warning"}
                    ],
                    "callout": "Het definitieve stalcertificaat stuur je niet naar RVO bij melding, maar moet paraat liggen voor fiscus!"
                }
            },
            {
                "title": "6. Adviesworkflow boerenerf naar fiscale zekerheid",
                "durationSec": 80,
                "citation": "Subvention Team Agrarisch Stalprotocol 2026",
                "spokenText": "Begeleid een agrarisch investeringstraject altijd vanaf de vergunningstafel. Toets eerst welk Rav- of HA-stalsysteem onder MDV zestien kwalificeert, splits via het RVO-kostenoverzicht de stalbouw scherp van losse systemen als F tweeduizend tweehonderdzes of spuiwater-osmose, controleer de landbouwstaatssteungrenzen en dien binnen drie maanden na het tekenen van het eerste bouw- of installatiecontract bij RVO in. Bewaar daarna het definitieve oplevercertificaat zorgvuldig in de boekhouding.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappenplan Stal & Mestverwerking 2026",
                    "subheading": "Vlekkeloos van MDV 16-ontwerp naar Vamil-optimalisatie",
                    "items": [
                        {"label": "1. MDV 16 & Rav-Check", "value": "Erkende reductie", "note": "Verify HA 1.35/1.38 of luchtwasser; check ook IPPC-status", "tone": "primary"},
                        {"label": "2. Kostenoverzicht MDV", "value": "RVO-Excel gebruiken", "note": "Scheid stalbouw van silo's, erf en niet-kwalificerende apparatuur", "tone": "warning"},
                        {"label": "3. Losse Codes Bundelen", "value": "F 2206 + E 2207 + 2205", "note": "Meld aparte emissie- en watertechnieken onder eigen opdrachtdata", "tone": "success"},
                        {"label": "4. Certificaat & Vamil", "value": "Oplevering + IB-timing", "note": "Haal definitief MDV16-certificaat en spreid Vamil tegen 49,5% schijf", "tone": "neutral"}
                    ],
                    "callout": "Veel boeren investeren via een maatschap of VOF: check 2026-plafonds en onderlinge winstverdeling!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Wat is in 2026 veranderd voor agrarische ondernemers door de invoering van MDV versie 16 (Maatlat Duurzame Veehouderij)?",
                "options": [
                    "Melkveebedrijven moeten voortaan verplicht minder dan 50 koeien houden",
                    "Beperkingen rondom grondgebondenheid en het maximumaantal dierplaatsen vervallen, maar er gelden scherpere eisen voor erkende ammoniakreducerende stalsystemen",
                    "Biologische stallen hoeven helemaal geen emissiereductie meer aan te tonen",
                    "MDV 16 geldt alleen nog voor varkenshouderijen"
                ],
                "correct": 1,
                "explanation": "Onder MDV 16 (per 01-01-2026) vervallen eerdere beperkingen zoals grondgebondenheid voor melkvee en het max aantal dierplaatsen, maar worden erkende ammoniakreducerende systemen strikt vereist (ook bij biologische stallen B 2201).",
                "citation": "RVO Milieulijst 2026 (MDV 16); Epiic MDV16"
            },
            {
                "question": "Welke nieuw toegevoegde techniek in Hoofdstuk 2 van de Milieulijst 2026 helpt veehouders om realtime stalemissies aan te tonen?",
                "options": [
                    "Een automatisch ruwvoermengsysteem (A 2218)",
                    "Een automatisch meetsysteem voor het continu meten van ammoniakemissie in een stal (E 2207)",
                    "Een luchtbellen-drijfmestmixer (B 2209)",
                    "Een losse mestverzamelrobot voor iedere ligboxenstal (B 2213)"
                ],
                "correct": 1,
                "explanation": "Code E 2207 (automatisch meetsysteem voor continu meten van ammoniakemissie in een stal) is in 2026 nieuw toegevoegd aan de Milieulijst.",
                "citation": "RVO Wijzigingen Milieulijst 2026 (E 2207)"
            },
            {
                "question": "Wanneer komt een autonome mestverzamelrobot in 2026 tóch nog in aanmerking voor MIA\\Vamil ondanks dat code B 2213 is geschrapt?",
                "options": [
                    "Nooit, alle mestrobots zijn verboden",
                    "Als hij wordt gebruikt binnen huisvestingssysteem HA 1.38 (zoals Lely Sphere) als onderdeel van voorziening F 2206 voor gescheiden opvang van mest en urine",
                    "Alleen als de boer onder de 49,5% IB-schijf valt",
                    "Als hij gekocht wordt als tweedehands robot"
                ],
                "correct": 1,
                "explanation": "RVO staat mestverzamelrobots nog wel toe onder code F 2206 (45% MIA + 75% Vamil) wanneer ze onderdeel zijn van huisvestingssysteem HA 1.38 voor gescheiden opvang van mest en urine.",
                "citation": "RVO Milieulijst 2026 (B 2213 / F 2206)"
            },
            {
                "question": "Welke twee belangrijke aanscherpingen zijn in 2026 ingevoerd bij code D 2235 (stofemissiereducerende techniek voor een pluimveestal)?",
                "options": [
                    "De minimale stofreductie-eis daalt naar 10% en warmtewisselaars zijn verplicht",
                    "De minimale stofemissiereductie is verhoogd naar ≥50%, én IPPC-bedrijven (plus warmtewisselaars/luchtwassers/biofilters) zijn voortaan uitgesloten",
                    "Alleen IPPC-bedrijven mogen nog gebruikmaken van D 2235",
                    "Code D 2235 is verhuisd naar de EIA-Energielijst"
                ],
                "correct": 1,
                "explanation": "In 2026 is bij D 2235 de vereiste stofemissiereductie verhoogd naar ten minste 50%, zijn warmtewisselaars, strooiselschuiven, luchtwassers en biofilters uitgesloten en zijn IPPC-bedrijven uitgesloten vanwege bestaande BBT-verplichtingen.",
                "citation": "Subvention / RVO Milieulijst 2026 (D 2235)"
            },
            {
                "question": "Hoeveel waterbesparing moet een omgekeerde osmose-installatie voor spuiwater van een biologische luchtwasser (code 2205) ten minste realiseren?",
                "options": [
                    "Ten minste 20%",
                    "Ten minste 40%",
                    "Ten minste 60% vermindering van het waterverbruik van de luchtwasser (en nuttige toepassing van het concentraat)",
                    "Ten minste 95%"
                ],
                "correct": 2,
                "explanation": "Code 2205 vereist dat het waterverbruik van biologische luchtwassers met ten minste 60% wordt verminderd door het spuiwater met omgekeerde osmose te zuiveren en het concentraat nuttig toe te passen.",
                "citation": "RVO Milieulijst 2026, code 2205"
            },
            {
                "question": "Welke actie na oplevering van een MDV-stal is essentieel zodat de Belastingdienst het geclaimde MIA\\Vamil-voordeel niet terugneemt?",
                "options": [
                    "Een mailtje van de aannemer sturen dat de stal mooi is geworden",
                    "Het definitieve MDV-stalcertificaat na oplevering behalen en in de administratie bewaren voor eventuele controle door de Belastingdienst",
                    "De stal binnen 1 jaar verkopen aan een andere boer",
                    "Alleen de voorlopige tekening van het erf bewaren"
                ],
                "correct": 1,
                "explanation": "Bij MDV-stallen moet na oplevering het definitieve MDV-stalcertificaat zijn behaald; hoewel het niet direct naar RVO wordt gestuurd bij melding, kan de Belastingdienst of RVO het bij controle opvragen.",
                "citation": "RVO Veelgestelde vragen MIA\\Vamil; Subsidiewijzer MDV"
            }
        ],
        "onePager": [
            {"title": "Overstap naar MDV 16", "body": "Per 01-01-2026 geldt MDV versie 16: minder grond- en dierplafonds, maar strengere eisen voor erkende ammoniakreducerende stalsystemen."},
            {"title": "Biostallen Aangescherpt", "body": "Ook biologische melkvee- en pluimveestallen (B 2201) komen alleen nog in aanmerking bij bewezen of zeer waarschijnlijke emissiereductie."},
            {"title": "F 2206 Mest/Urinescheiding", "body": "45% MIA + 75% Vamil voor rundveestallen met gescheiden opvang; mestrobots binnen HA 1.38 (Lely Sphere) blijven onder F 2206 geldig!"},
            {"title": "Nieuw: E 2207 Ammoniakmeting", "body": "Automatische meetsystemen voor het continu meten van ammoniakemissie in een stal (27% MIA) zijn nieuw in 2026."},
            {"title": "D 2235 Pluimvee Stofreductie", "body": "Eis verhoogd naar ≥50% stofreductie; warmtewisselaars, luchtwassers, biofilters én alle IPPC-bedrijven zijn uitgesloten."},
            {"title": "2205 Spuiwater-Osmose", "body": "Omgekeerde osmose voor spuiwater biologische luchtwassers (≥60% waterbesparing + nuttig concentraat; excl. luchtwasser zelf)."},
            {"title": "Geschrapte Stalcodes 2026", "body": "Losse mestrobot (B 2213), ruwvoermengwagen (A 2218) en luchtbellen-drijfmestmixer (B 2209) zijn van de lijst verwijderd."},
            {"title": "MDV-Kostenoverzicht & Bewijs", "body": "Gebruik altijd het RVO Excel-Kostenoverzicht MDV-stallen en behaal na oplevering tijdig het definitieve MDV16-stalcertificaat."}
        ]
    }
])

MODULES.extend([
    {
        "id": 43,
        "code": "Module 43",
        "scheme": "MIA\\Vamil",
        "track": "Agrarisch & Industrie Milieutechnieken",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Precisielandbouw, Mechanische Onkruidbestrijding & Emissiereductie Gewasbescherming",
        "durationSec": 450,
        "durationLabel": "7:30",
        "estManualReadMin": 65,
        "teams": ["Alle teams", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Milieulijst 2026 Hfdst. 2 (E 2322, B 2324, D 2132, F 2151, B 2337, A 5151); Epiic Landbouw & Tuinbouw 2026",
        "legalBasis": "Wet IB 2001 art. 3.42a en art. 3.31; Aanwijzingsregeling 2009 bijlage Milieulijst 2026 Hfdst. 2 en 5; Besluit activiteiten leefomgeving (Bal) driftreductie",
        "context": {
            "policyWhy": "De akkerbouw, vollegrondsgroenteteelt, bollensector en glastuinbouw staan onder grote druk om het gebruik van chemische gewasbeschermingsmiddelen en kunstmestuitspoeling drastisch terug te dringen. In 2026 maakt de Milieulijst een harde schifting tussen verouderde mechanische basisapparatuur (zoals de geschrapte mechanische onkruidtrekker B 2352, gps-doseerunit A 2360 en mulch-apparatuur A 2375) en hoogwaardige precisie- en alternatieve technieken: spot-spraying met camera's (B 2324 zonder voertuig!), UV-gewasbescherming (D 2132), organische nitraatproductie (F 2151), luisdicht gaas (B 2337) en onkruidbestrijding met hoogspanning (A 5151).",
            "clientSignals": [
                "\"We kopen een mechanische wiedeg / onkruidtrekker voor de akkerbouw en melden die onder B 2352\" → Direct stoppen! Code B 2352 (mechanische onkruidtrekker, -knipper of -snijder) én mulch-apparatuur A 2375 zijn per 2026 vervallen van de Milieulijst.",
                "\"Onze loonwerker bestelt een zelfrijdende spotsprayer met AI-camera's voor €340.000 onder code B 2324\" → Waarschuw direct voor de 2026-aanscherping! Bij B 2324 (en E 2322) zijn tanks, trekkende en dragende voertuigen voortaan uitgesloten; alleen de detectie- en precisiespuitapparatuur telt mee!",
                "\"Als glastuinbouwer investeren we in een UV-C robot tegen meeldauw en in eigen organische nitraatproductie\" → Dubbel nieuw in 2026! Check codes D 2132 (UV-gewasbescherming glastuinbouw, 36% MIA) en F 2151 (organische nitraatproductie, 45% MIA + 75% Vamil).",
                "\"Onze pootaardappelteler investeert €95.000 in fijnmazig luisdicht insectengaas om virusoverdracht zonder insecticiden te stoppen\" → Nieuw in 2026! Meld binnen 3 maanden onder code B 2337 (27% MIA + 75% Vamil).",
                "\"De hovenier of gemeente-aannemer bestelt een elektrische machine die onkruid op straatwerk doodt met hoogspanning\" → Gloednieuwe 2026-code A 5151 (36% MIA + 75% Vamil) voor onkruidbestrijding op verhard oppervlak op basis van hoogspanning!",
                "\"We plaatsen een GPS-afsluiting per spuitsectie of vloeibare kunstmest-doseerunit (A 2360) onder de zaaimachine\" → Pas op: code A 2360 is per 2026 geschrapt omdat GPS-sectieafsluiting inmiddels gangbaar is!"
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Splitsing Spotsprayer (B 2324) in 2026",
                    "title": "Aanschaf getrokken veldspuit met AI-onkruiddetectiecamera's",
                    "sector": "Akkerbouw / Loonwerk (VOF, IB-tarief effectief ~43,2%)",
                    "investment": "€290.000 totaal: €115.000 voor trekker/tank/onderstel + €175.000 voor camera-detectiesysteem, sectie-individuele spuitdoppen en aansturing (B 2324)",
                    "calculation": "In 2026 mogen de trekker, tank en het dragende chassis NIET meer worden opgevoerd onder B 2324. Over de €175.000 precisieapparatuur geldt 27% MIA = €47.250 aftrek -> €20.419 directe IB-besparing + ~€3.900 NCW-voordeel uit 75% Vamil.",
                    "outcome": "€24.319 netto fiscaal voordeel op het detectiepakket; door de leverancier een gesplitste offerte te laten opstellen voor tank/chassis vs. camera-spuittechniek doorstaat de melding moeiteloos RVO-controle."
                },
                {
                    "label": "Casus B — Glastuinbouw 2026: UV-C (D 2132) + Organische Nitraat (F 2151)",
                    "title": "Chemie- en kunstmestreductie in de moderne glastuinbouw",
                    "sector": "Glastuinbouw (Vpb 25,8%)",
                    "investment": "€130.000 voor UV-gewasbeschermingsinstallatie (D 2132) + €180.000 voor installatie organische nitraatproductie (F 2151)",
                    "calculation": "D 2132 (36% MIA): €130.000 × 36% = €46.800 aftrek (€12.074 Vpb). F 2151 (45% MIA + 75% Vamil): €180.000 × 45% = €81.000 aftrek (€20.898 Vpb) + ~€4.500 NCW uit 75% Vamil.",
                    "outcome": "€37.472 gecombineerd belasting- en liquiditeitsvoordeel over twee nieuwe 2026-tuinbouwcodes, terwijl het oude drainwaterontzouten (A 2145) vervallen is."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 (Kritiek)",
                    "title": "De hele spuitmachine of bemester (inclusief tank/chassis) melden onder B 2324 / E 2322",
                    "risk": "Per 2026 heeft RVO tanks, trekkende en dragende voertuigen bij E 2322 en B 2324 expliciet uitgesloten. Een melding op de volledige machinefactuur zonder uitsplitsing wordt gekort of geheel geweigerd.",
                    "recovery": "Eis van de mechanisatiedealer een gespecificeerde offerte en factuur waarop het basisvoertuig/tank strikt gescheiden is van de detectiesensoren en precisie-toedieningsapparatuur."
                },
                {
                    "rank": "#2 (Hoog)",
                    "title": "Geschrapte akkerbouwcodes (B 2352, A 2360, A 2375, A 2353) adviseren",
                    "risk": "Veel telers en dealers kennen nog de oude codes voor mechanische onkruidbestrijders, mulchers, gps-mestdosering en sojamachines, die in 2026 alle geschrapt zijn.",
                    "recovery": "Toets direct of het gaat om hoogspanning op verharding (A 5151), cameragestuurde spot-spraying (B 2324) of een nieuw doelvoorschrift binnen precisielandbouw."
                },
                {
                    "rank": "#3 (Samenloop)",
                    "title": "Wettelijk verplichte driftreductie melden zonder bovenwettelijke precisie-eisen",
                    "risk": "Standaard driftarme doppen die uitsluitend worden aangeschaft om aan het verplichte Besluit activiteiten leefomgeving (Bal) te voldoen, missen bovenwettelijke milieuwinst.",
                    "recovery": "Zorg dat de installatie aantoonbaar plaatsspecifiek werkt via detectiesensoren/camera's of voldoet aan een hogere driftreductieklasse (bijv. gesloten/UV-techniek)."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1: Teeltsector & 2026-Lijststatus Checken",
                    "detail": "Bepaal of het om akkerbouw/vollegrond (B 2324, E 2322, B 2337), glastuinbouw (D 2132, F 2151) of verhardingsbeheer (A 5151) gaat en streep de 7 vervallen teeltcodes weg."
                },
                {
                    "step": "Stap 2: Voertuig-, Tank- & Chassis-Splitsing",
                    "detail": "Laat bij B 2324 en E 2322 de leverancier vooraf de prijs van tank, tractor en onderstel los specificeren van de sensoren, camera's, doseerpompen en spuitboombesturing."
                },
                {
                    "step": "Stap 3: Bovenwettelijkheid & LVV-Staatssteun Toetsen",
                    "detail": "Verifieer dat de techniek verder gaat dan de wettelijke Bal-driftreductienorm en toets landbouwsubsidies (POP3+/GLB-investering) op cumulatie."
                },
                {
                    "step": "Stap 4: Melding binnen 3 Maanden + KIA Check",
                    "detail": "Meld binnen 3 maanden na ondertekening kooporder bij de mechanisatiehandel en combineer met de KIA over het totale jaarlijkse investeringspakket (incl. de losse trekker!)."
                }
            ],
            "nlBestPractice": "Stuur akkerbouw- en loonwerkklanten al bij de offerteaanvraag een 3-regelige 'Splitsingsinstructie voor de Mechanisatiedealer': vraag om een aparte prijsregel voor (1) trekker/chassis/tank (voor KIA) en (2) detectiesensoren/precisieapparatuur (voor MIA B 2324 / E 2322 + KIA).",
            "stackingLinks": [
                {
                    "label": "Bekijk veehouderij-, MDV 16- en mestverwerkingsregels in Module 42",
                    "relation": "Combineren",
                    "targetModuleId": 42
                },
                {
                    "label": "Check welke 11 agrarische codes per 2026 geschrapt zijn (Module 32)",
                    "relation": "Vervolgstap",
                    "targetModuleId": 32
                },
                {
                    "label": "Optimaliseer KIA + onderlinge VOF/maatschap-drempels in Module 46",
                    "relation": "Combineren",
                    "targetModuleId": 46
                }
            ]
        },
        "scenes": [
            {
                "title": "1. Grote verschuiving 2026 in akkerbouw, tuinbouw & groenbeheer",
                "durationSec": 75,
                "citation": "RVO Milieulijst 2026 Hfdst. 2; Subvention & Epiic Landbouwupdate 2026",
                "spokenText": "In tweeduizend zesentwintig trekt RVO een scherpe grens tussen verouderde mechanisatie en echte precisietechnologie. Bekende codes als de mechanische onkruidtrekker B tweeduizend driehonderdtweeënvijftig, mulch-apparatuur, gps-mestdosering A tweeduizend driehonderdzestig en sojaboonmachines verdwijnen definitief. Tegelijk opent RVO vier gloednieuwe koplopers: UV-gewasbescherming en organische nitraatproductie in de glastuinbouw, luisdicht pootaardappelgaas en onkruidbestrijding op verharding met hoogspanning onder code A vijfduizend honderdeenenvijftig.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Nieuwe Precisie- & Teeltcodes in Milieulijst 2026",
                    "subheading": "Vier verse 2026-aanwinsten naast de geschrapte basismachines",
                    "items": [
                        {"label": "D 2132 UV-bescherming", "value": "36% MIA (Nieuw)", "note": "UV-gewasbeschermingsinstallatie in de glastuinbouw", "tone": "primary"},
                        {"label": "F 2151 Organisch nitraat", "value": "45% + Vamil (Nieuw)", "note": "Installatie voor organische nitraatproductie in kas", "tone": "success"},
                        {"label": "B 2337 Insectengaas", "value": "27% + Vamil (Nieuw)", "note": "Luisdicht insectengaas specifiek voor pootaardappelen", "tone": "primary"},
                        {"label": "A 5151 Hoogspanning", "value": "36% + Vamil (Nieuw)", "note": "Onkruidbestrijdingsmachine verhard oppervlak via hoogspanning", "tone": "success"}
                    ],
                    "callout": "Mechanische onkruidtrekkers (B 2352), mulchen (A 2375) en gps-afschakeling (A 2360) zijn vervallen!"
                }
            },
            {
                "title": "2. De harde 2026-knip bij B 2324 & E 2322: géén tank of voertuig!",
                "durationSec": 80,
                "citation": "RVO Milieulijst 2026 (E 2322 & B 2324)",
                "spokenText": "De belangrijkste waarschuwing voor elke agrarisch adviseur in tweeduizend zesentwintig geldt bij precisiebemesting onder E tweeduizend driehonderdtweeëntwintig en detectie-spuitmachines onder B tweeduizend driehonderdvierentwintig. Voortaan zijn tanks, trekkende en dragende voertuigen volledig uitgesloten van MIA en Vamil! Alleen de zuivere precisie-apparatuur — denk aan camera's, nabijheidssensoren, individuele dop- of rij-aansturing en doseerunits — komt nog in aanmerking. Zorg dat de dealer vooraf splitst!",
                "slide": {
                    "type": "rules-list",
                    "heading": "Splitsingsverplichting E 2322 & B 2324 per 2026",
                    "subheading": "Wat blijft wél subsidiabel en wat valt af?",
                    "items": [
                        {"label": "Uitgesloten vanaf 2026", "value": "Tanks, trekkers & chassis", "note": "Dragende/trekkende voertuigen en hoofdtanks krijgen geen MIA", "tone": "danger"},
                        {"label": "Wél subsidiabel (B 2324)", "value": "Detectiesensoren + spuitsturing", "note": "Camera's, AI-herkenning en plaatsspecifieke spuitdop-aansturing", "tone": "success"},
                        {"label": "Wél subsidiabel (E 2322)", "value": "Precisiebemestings-unit", "note": "Sensorgestuurde toedieningsapparatuur excl. tank en trekker", "tone": "primary"},
                        {"label": "KIA op het restbedrag", "value": "Trekker + tank wel in KIA", "note": "Niet-MIA onderdelen tellen als gewone machines mee in de KIA", "tone": "neutral"}
                    ],
                    "callout": "Zonder gespecificeerde offerte/factuur van de dealer wijst RVO het hele spuitbedrag af of kort forser!"
                }
            },
            {
                "title": "3. Glastuinbouw & Hoogspanning (A 5151): nieuwe goudmijnen",
                "durationSec": 75,
                "citation": "RVO Wijzigingen Milieulijst 2026 (D 2132, F 2151, A 5151)",
                "spokenText": "Voor glastuinbouwbedrijven compenseren de nieuwe codes D tweeduizend honderdtweeëndertig en F tweeduizend honderdeenenvijftig het wegvallen van drainwater-ontzouting A tweeduizend honderdvijfenveertig ruimschoots. Vooral F tweeduizend honderdeenenvijftig voor biologische of organische nitraatproductie uit eigen stikstofstromen scoort met vijfenveertig procent MIA plus vijfenzeventig procent Vamil enorm hoog. En buiten de kas biedt A vijfduizend honderdeenenvijftig loonwerkers en groenaannemers een gifvrij alternatief op bestrating.",
                "slide": {
                    "type": "signals",
                    "heading": "Kansen voor Glastuinbouw, Pootgoed & Verhardingsbeheer",
                    "subheading": "Specifieke klantsignalen voor 2026-adviesgesprekken",
                    "items": [
                        {"label": "Nitraat zelf maken (F 2151)", "value": "45% MIA + 75% Vamil", "note": "Organische nitraatproductie vervangt fossiele kunstmest in kas", "tone": "success"},
                        {"label": "UV-licht tegen schimmel (D 2132)", "value": "36% MIA", "note": "Vermindert chemisch spuiten in o.a. aardbeien, rozen en tomaat", "tone": "primary"},
                        {"label": "Luisdicht gaas (B 2337)", "value": "27% + 75% Vamil", "note": "Fysieke barrière voor pootaardappelteelt; verlaagt virusbestrijding", "tone": "primary"},
                        {"label": "Hoogspanning straat (A 5151)", "value": "36% + 75% Vamil", "note": "Elektrische onkruidbestrijding op verharding i.p.v. heetwater/chemie", "tone": "success"}
                    ],
                    "callout": "Let bij D 2132 & F 2151 in de glastuinbouw ook op samenloop met EG-tuinbouwsubsidies (SDE/SIG&F)."
                }
            },
            {
                "title": "4. Rekenvoorbeeld: Spotsprayer €290k (gesplitst) + Glastuinbouw",
                "durationSec": 75,
                "citation": "Subvention Team Agrarisch Rekencasus 2026",
                "spokenText": "Reken mee met een akkerbouwmaatschap die een geavanceerde spotsprayer met AI-camera's bestelt voor tweehonderdnegentigduizend euro. De dealer specificeert honderdvijftienduizend euro voor het onderstel en de tank, en honderdvijfenzeventigduizend euro voor het cameranavigatie- en sectiespuitsysteem. Op die honderdvijfenzeventigduizend euro geeft B tweeduizend driehonderdvierentwintig ruim twintigduizend euro directe IB-besparing plus bijna vierduizend euro Vamil-voordeel — terwijl de volledige machine meetelt in de KIA.",
                "slide": {
                    "type": "case-math",
                    "heading": "Casus B 2324 Splitsing + KIA (€290.000 Spotsprayer)",
                    "subheading": "IB-maatschap in 49,5%-schijf (effectief 43,2% na MKB-winstvrijstelling)",
                    "items": [
                        {"label": "Tank & chassis (€115.000)", "value": "€0 MIA (uitgesloten)", "note": "Apart gefactureerd conform 2026-eis; telt wel mee voor KIA", "tone": "danger"},
                        {"label": "Camera & doppen (€175.000)", "value": "27% MIA = €47.250", "note": "€20.419 permanente IB-besparing + ~€3.900 Vamil-NCW (75%)", "tone": "success"},
                        {"label": "KIA-effect over totaal", "value": "Tot 28% extra aftrek", "note": "Aftrek afhankelijk van totaal investeringsbedrag per ondernemer", "tone": "primary"},
                        {"label": "Totale opbrengst B 2324", "value": "€24.319 MIA\\Vamil", "note": "Zonder splitsing was de gehele melding afgewezen of gekort", "tone": "success"}
                    ],
                    "callout": "Elke maat in een maatschap/VOF toetst eigen aandeel; let op 2026 samenwerkingsverbandregels!"
                }
            },
            {
                "title": "5. Valkuilen: geschrapte mechanische wieders, druppel & drainwater",
                "durationSec": 75,
                "citation": "RVO Milieulijst 2026 (vervallen landbouwmiddelen)",
                "spokenText": "Pas in de praktijk op voor vier vervallen klassiekers die telers nog vaak aanmelden. Behalve mechanische onkruidtrekkers en mulchers zijn in tweeduizend zesentwintig ook precisiezaaimachines en flexibele maaiborden voor soja, meerjarige kweektrays, druppelbevloeiing voor open teelten onder E tweeduizend achthonderdtweeëndertig én installaties voor het ontzouten van drainwater onder A tweeduizend honderdvijfenveertig vervallen. Check dus eerst de actuele code voordat een boer tekent.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top 3 Valkuilen in Akker- en Tuinbouw 2026",
                    "subheading": "Oude gewoontes die nu leiden tot directe RVO-afwijzing",
                    "items": [
                        {"label": "7 Vervallen teeltcodes", "value": "B 2352 / E 2832 / A 2145", "note": "Ook A 2353, A 2354, A 2360, A 2375 en F 2317 zijn geschrapt", "tone": "danger"},
                        {"label": "Ongesplitste spuitofferte", "value": "Chassis meegeclaimd", "note": "Zonder scheiding tank/trekker vs. detectiesensoren volgt afwijzing", "tone": "danger"},
                        {"label": "Standaard Bal-driftdoppen", "value": "Wettelijk verplicht", "note": "Gewone driftarme doppen zonder camera/sensor zijn geen innovatie", "tone": "warning"}
                    ],
                    "callout": "Drainwaterontzouting (ex-A 2145) kan soms wél als onderdeel van een complete nullozingskas."
                }
            },
            {
                "title": "6. Adviesworkflow mechanisatie & precisielandbouw",
                "durationSec": 70,
                "citation": "Subvention Agro-Mechanisatie Check 2026",
                "spokenText": "Werk bij akkerbouwers, loonwerkers en tuinders met een vaste offertecheck vóór de handtekening. Vraag bij spuiten en bemesters direct naar een gesplitste offerte zonder chassis of trekker, scan voor nieuwe technieken als UV-gewasbescherming, organische nitraat of hoogspanning, sluit vervallen mechanische wieders uit en meld binnen drie maanden na ondertekening van de kooporder — nog lang voordat de machine in het voorjaar op het erf rolt.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappenplan Mechanisatie & Tuinbouw 2026",
                    "subheading": "Van offerteaanvraag bij dealer tot MIA + KIA in de aangifte",
                    "items": [
                        {"label": "1. Verval- & Nieuwcheck", "value": "2026-codes toetsen", "note": "Schrap B 2352/A 2360/A 2375; benut D 2132, F 2151, B 2337, A 5151", "tone": "primary"},
                        {"label": "2. Dealer-Splitsing", "value": "Apparatuur vs. Voertuig", "note": "Trekker/tank/chassis uit B 2324 en E 2322 offertes laten knippen", "tone": "danger"},
                        {"label": "3. Bovenwettelijk Bewijs", "value": "Beyond Bal & GLB", "note": "Documenteer detectietechniek, UV-dosering of nul-emissie", "tone": "warning"},
                        {"label": "4. Orderdatum & KIA", "value": "<3 mnd + KIA-mix", "note": "Meld tijdig bij RVO (beursorders in nov/dec kennen eigen klok!)", "tone": "success"}
                    ],
                    "callout": "Let extra op mechanisatiebeurzen: een getekende beursorder start meteen de 3-maanden klok!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Wat is er vanaf 2026 gewijzigd aan code B 2324 (spuitmachine met detectiesensoren/camera's) en code E 2322 (plaatsspecifieke bemestingsapparatuur)?",
                "options": [
                    "Ook tweedehands tractoren komen nu in aanmerking",
                    "Tanks, trekkende en dragende voertuigen zijn voortaan uitgesloten; alleen de precisie- en detectieapparatuur zelf komt nog in aanmerking",
                    "Beide codes zijn verhoogd naar 45% MIA",
                    "De codes zijn volledig geschrapt van de Milieulijst"
                ],
                "correct": 1,
                "explanation": "In de Milieulijst 2026 zijn bij E 2322 en B 2324 tanks, trekkende en dragende voertuigen expliciet uitgesloten. Alleen de apparatuur die precisiebemesting of -bespuiting uitvoert kwalificeert.",
                "citation": "RVO Milieulijst 2026 (E 2322 / B 2324)"
            },
            {
                "question": "Welke nieuwe code in 2026 biedt 45% MIA + 75% Vamil voor de glastuinbouw ter vervanging van fossiele kunstmest?",
                "options": [
                    "Code A 2145 (Ontzouten van drainagewater)",
                    "Code F 2151 (Installatie voor organische nitraatproductie op een glastuinbouwbedrijf)",
                    "Code E 2832 (Druppelbevloeiingssysteem)",
                    "Code B 2352 (Mechanische onkruidtrekker)"
                ],
                "correct": 1,
                "explanation": "Code F 2151 (Installatie voor organische nitraatproductie op een glastuinbouwbedrijf) is per 2026 nieuw toegevoegd met lettercode F (45% MIA + 75% Vamil).",
                "citation": "RVO Wijzigingen Milieulijst 2026 (F 2151)"
            },
            {
                "question": "Een hovenier of loonwerker wil onkruid op bestrating zonder chemie bestrijden. De oude code B 2352 is geschrapt. Welke gloednieuwe 2026-code biedt hiervoor 36% MIA + 75% Vamil?",
                "options": [
                    "Code A 2375 (Mulch-apparatuur)",
                    "Code A 5151 (Onkruidbestrijdingsmachine voor verhard oppervlak op basis van hoogspanning)",
                    "Code E 3421 (Mobiele rijplatenreiniger)",
                    "Code A 2360 (GPS-doseereenheid)"
                ],
                "correct": 1,
                "explanation": "Terwijl mechanische onkruidtrekkers (B 2352) zijn geschrapt, is code A 5151 (onkruidbestrijdingsmachine voor verhard oppervlak op basis van hoogspanning) per 2026 nieuw geïntroduceerd.",
                "citation": "RVO Wijzigingen Milieulijst 2026 (A 5151)"
            },
            {
                "question": "Welke nieuwe gewasbeschermingsmaatregel specifiek voor pootaardappelen staat sinds 2026 op de Milieulijst (code B 2337)?",
                "options": [
                    "Een flessenspoeler voor gewasbeschermingsmiddelen",
                    "Luisdicht insectengaas voor pootaardappelen",
                    "Een flexibel maaibord voor sojabonen",
                    "Een dieselgestookte aardappelbrander"
                ],
                "correct": 1,
                "explanation": "Code B 2337 (Luisdicht insectengaas voor pootaardappelen) is per 2026 nieuw toegevoegd om virusoverdracht door luizen zonder insecticiden te voorkomen.",
                "citation": "RVO Milieulijst 2026 (B 2337)"
            },
            {
                "question": "Welke van de volgende teelttechnieken zijn per 1 januari 2026 allemaal geschrapt van de Milieulijst?",
                "options": [
                    "D 2132 (UV-gewasbescherming) en F 2151 (organische nitraatproductie)",
                    "B 2352 (mechanische onkruidtrekker), A 2360 (gps-doseereenheid vloeibare meststoffen), A 2375 (mulch-apparatuur) en E 2832 (druppelbevloeiing open teelten)",
                    "B 2337 (luisdicht insectengaas) en A 5151 (hoogspanning)",
                    "F 2206 (gescheiden mest/urine) en E 2207 (ammoniakmeting)"
                ],
                "correct": 1,
                "explanation": "Alle vier genoemde codes (B 2352, A 2360, A 2375 en E 2832) behoorden tot de 27 geschrapte bedrijfsmiddelen per 1 januari 2026 omdat ze gangbaar of te snel terugverdiend zijn.",
                "citation": "RVO / Subvention Overzicht 27 vervallen codes 2026"
            },
            {
                "question": "Een pootaardappelteler bestelt op een landbouwbeurs op 15 november een installatie die in mei van het volgende jaar pas wordt geleverd. Wanneer uiterlijk moet de RVO-melding binnen zijn?",
                "options": [
                    "Binnen 3 maanden na aflevering op het erf in augustus",
                    "Uiterlijk 15 februari (binnen 3 maanden na het tekenen van de kooporder op de beurs)",
                    "Uiterlijk 31 december van het leveringsjaar",
                    "Tegelijk met de IB-aangifte twee jaar later"
                ],
                "correct": 1,
                "explanation": "Ook bij beursorders geldt dat een getekende koopovereenkomst de onherroepelijke 3-maanden meldingstermijn direct laat ingaan, ruim vóór aflevering in het voorjaar.",
                "citation": "RVO Voorwaarden MIA\\Vamil 2026"
            }
        ],
        "onePager": [
            {"title": "Nieuw Glastuinbouw (2026)", "body": "D 2132: UV-gewasbeschermingsinstallatie (36% MIA) en F 2151: installatie voor organische nitraatproductie (45% MIA + 75% Vamil)."},
            {"title": "Nieuw Pootaardappelen", "body": "B 2337: Luisdicht insectengaas voor pootaardappelen (27% MIA + 75% Vamil) om insecticiden tegen virusoverdracht te vervangen."},
            {"title": "Nieuw Verharding (A 5151)", "body": "Onkruidbestrijdingsmachine voor verhard oppervlak op basis van hoogspanning (36% MIA + 75% Vamil)."},
            {"title": "E 2322 & B 2324 Splitsing!", "body": "Tanks, trekkers en dragende voertuigen zijn per 2026 uitgesloten! Laat de dealer sensoren, camera's en spuitbesturing los factureren."},
            {"title": "7 Teeltcodes Geschrapt", "body": "Vervallen in 2026: B 2352 (onkruidtrekker), A 2375 (mulch), A 2360 (gps-dosering), A 2353/54 (soja), F 2317 (trays), E 2832 (druppel)."},
            {"title": "Drainwaterontzouting (A 2145)", "body": "Als losse code geschrapt; let op dat dit eventueel nog wel binnen een bredere kas- of nullozingsvoorziening kan passen."},
            {"title": "Bal-Driftreductie Check", "body": "Standaard verplichte driftreductie onder het Besluit activiteiten leefomgeving komt niet in aanmerking zonder bovenwettelijke techniek."},
            {"title": "Beursorders & KIA", "body": "Teken op een vakbeurs? De 3-maanden RVO-klok start meteen! Voertuig/tank telt wél volledig mee in de KIA-investeringsstaffel."}
        ]
    },
    {
        "id": 44,
        "code": "Module 44",
        "scheme": "MIA\\Vamil",
        "track": "Agrarisch & Industrie Milieutechnieken",
        "level": "Specialist",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Lucht-, Bodem- & Geluidsbescherming in Industrie en Afvalverwerking",
        "durationSec": 480,
        "durationLabel": "8:00",
        "estManualReadMin": 74,
        "teams": ["Alle teams", "Industrie", "Vastgoed"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Milieulijst 2026 Hfdst. 1, 4 & 5 (D 4315, D 2654, E 4241, A 4210, F 1703, E 4681/G 4520 vervallen); Schone Lucht Akkoord & IPPC/BBT",
        "legalBasis": "Wet IB 2001 art. 3.42a; Aanwijzingsregeling 2009 bijlage Milieulijst 2026 Hfdst. 4 (Klimaat & Lucht) en Hfdst. 1; Richtlijn Industriële Emissies (RIE/IPPC); Besluit activiteiten leefomgeving (Bal)",
        "context": {
            "policyWhy": "Industrie en afvalverwerkers staan voor aangescherpte omgevingsnormen op het gebied van stikstofoxiden (NOx), fijnstof, F-gassen met hoog aardopwarmingsvermogen (GWP), bodem- en oppervlaktewaterlozingen en industrieel omgevingsgeluid. De Milieulijst 2026 scherpt de bovenwettelijkheidstoets flink aan: maatregelen die onder IPPC-BBT-conclusies of Bal-vergunningsvoorschriften al verplicht zijn worden uitgesloten, oudere codes zoals ozon/uv-oxidatie (E 4681) en magnetische koppelingen (G 4520) vervallen, terwijl geavanceerde oplossingen zoals SCR-deNOx voor installaties >50 MWth (D 4315), CO2-vervloeiing (D 2654), laag-GWP schakelsystemen ≥146 kV (A 4210) en spoelwaterinzameling (F 1703) ruim worden beloond.",
            "clientSignals": [
                "\"Onze chemische fabriek installeert een hoogspanningsschakelsysteem van 50 kV met SF6-vrij laag-GWP isolatiegas onder A 4210\" → Kritieke 2026-aanscherping! Code A 4210 geldt vanaf 2026 uitsluitend nog voor systemen vanaf minimaal 146 kilovolt (kV)!",
                "\"We plaatsen op onze grote ketel (>50 MWth) een selectieve katalytische reductie-installatie (SCR) voor NOx-afbraak\" → Nieuw in 2026! Check code D 4315 (36% MIA) en verifieer dat de NOx-reductie verder gaat dan de wettelijke BBT-grenswaarde!",
                "\"Onze biogasopwerker of procesinstallatie vangt CO2 af en maakt die vloeibaar voor hergebruik in de glastuinbouw\" → Nieuw in 2026 onder code D 2654 (36% MIA)! Check meteen of VEKI-subsidie bij lange TVT (>5 jr) meer oplevert.",
                "\"Ons afvaloverslagbedrijf investeert in geluidsarme elektrische/akoestisch omkaste overslagtechniek voor minder hinder bij omwonenden\" → Toets altijd eerst de vergunningsgrenswaarde: alleen geluidsreductie die aantoonbaar onder de wettelijke/BBT-norm duikt kwalificeert (geen standaard Arbo-oorbescherming).",
                "\"De afvalverwerker koopt een ozon- en UV-oxidatie-installatie voor geur- en luchtreiniging (E 4681) of magnetische koppeling (G 4520)\" → Direct stoppen! Beide codes (E 4681 en G 4520) zijn per 2026 geschrapt van de Milieulijst.",
                "\"We moeten van het bevoegd gezag een standaard vloeistofdichte vloer aanleggen op ons opslagterrein\" → Geen MIA! Wettelijk verplichte bodembescherming (Bal / NRB) is uitgesloten; alleen bovenwettelijke emissiepreventie zoals spoelwateropvang F 1703 of geavanceerde lekpreventie telt."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Grote Stookinstallatie >50 MWth (D 4315) + CO2-Vervloeiing (D 2654)",
                    "title": "Industriële NOx-reductie en biogene CO2-capture in de voedings-/energie-industrie",
                    "sector": "Industrie / Afval- en bio-energie (Vpb 25,8%)",
                    "investment": "€950.000 voor bovenwettelijke SCR-katalysator op 65 MWth-installatie (D 4315) + €650.000 voor CO2-vervloeiingsinstallatie (D 2654)",
                    "calculation": "Vooropgesteld dat SCR uitstijgt boven de verplichte IPPC-BBT-emissiegrens en er geen VEKI/SDE++-overlap op dezelfde kosten zit: €1.600.000 totaal onder D-codes (36% MIA) = €576.000 extra winstaftrek.",
                    "outcome": "€148.608 netto Vpb-voordeel. Let op: bij CO2-capture >5 jr terugverdientijd eerst doorrekenen of VEKI (30–50% cashsubsidie) beter scoort dan 36% MIA!"
                },
                {
                    "label": "Casus B — A 4210 (≥146 kV) & F 1703 Spoelwater/Bodem in de Chemie",
                    "title": "SF6-vrije 150 kV-schakeltuin en gesloten spoelwater-/verfinzameling",
                    "sector": "Zware Chemie / Netinfrastructuur (Vpb 25,8%)",
                    "investment": "€1.200.000 voor 150 kV SF6-vrije gasgeïsoleerde schakelinstallatie (A 4210) + €140.000 voor spoelwater- en verfrestenunit (F 1703)",
                    "calculation": "A 4210 (≥146 kV-eis gehaald!, 36% MIA + 75% Vamil): €432.000 aftrek (€111.456 Vpb) + ~€31.000 NCW uit €900.000 Vamil. F 1703 (45% MIA + 75% Vamil): €63.000 aftrek (€16.254 Vpb) + ~€3.500 NCW.",
                    "outcome": "Ruim €162.210 gecombineerd belasting- en liquiditeitsvoordeel; had de klant voor een 50 kV-systeem gekozen, dan was de €142.456 onder A 4210 volledig verloren gegaan!"
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 (Kritiek)",
                    "title": "Wettelijk verplichte IPPC / BBT- of Arbo-maatregelen melden als bovenwettelijke MIA",
                    "risk": "Grote industriële bedrijven (RIE/IPPC) en afvalverwerkers zijn vaak verplicht om aan BBT-conclusies te voldoen (zoals luchtreiniging, stofafzuiging, vloeistofdichte vloeren of geluidsisolatie voor werknemers). Alles wat wettelijk verplicht is, leidt tot directe RVO-afwijzing.",
                    "recovery": "Leg bij iedere industriële melding vooraf de vigerende omgevingsvergunning en BBT-conclusies naast het ontwerp en toon kwantitatief aan welk deel bovenwettelijk is."
                },
                {
                    "rank": "#2 (Hoog)",
                    "title": "De nieuwe 146 kV-ondergrens van code A 4210 missen",
                    "risk": "Vanaf 2026 ondersteunt code A 4210 (laag-GWP hoogspanningsschakelsysteem ter vervanging van het extreme broeikasgas SF6) uitsluitend nog systemen met een spanning van minimaal 146 kilovolt.",
                    "recovery": "Verifieer de nominale bedrijfsspanning op het enkellijnsschema: 10–110 kV systemen zijn per 2026 uitgesloten van A 4210."
                },
                {
                    "rank": "#3 (Strategisch)",
                    "title": "VEKI of DEI+ laten liggen door automatisch MIA te kiezen bij kapitaalintensieve emissiereductie",
                    "risk": "Bij zware industriële CO2-, lucht- of afvalverwerkingsinvesteringen met een terugverdientijd boven 5 jaar levert MIA (ca. 9–14% netto) vaak minder dan de helft op van wat VEKI (tot 30–50% cash) kan geven.",
                    "recovery": "Draai vóór bestelling bij industriële projecten >€250.000 altijd een dubbele scan: VEKI/DEI+ cash versus MIA\\Vamil fiscaal."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1: Vergunnings- & BBT-Drempeltoets",
                    "detail": "Toets de maatregel (lucht/SCR, bodem/lozing, geluid) tegen de Omgevingswet, het Bal en IPPC-BBT-conclusies om te bewijzen dat de techniek bovenwettelijk is."
                },
                {
                    "step": "Stap 2: Exacte 2026-Code- & Parametercheck",
                    "detail": "Check 2026-grenzen: A 4210 (≥146 kV), D 4315 (>50 MWth SCR), D 2654 (CO2-vervloeiing), E 4241 (dauwpuntkoeling), F 1703 (spoelwater), en schrap E 4681 / G 4520."
                },
                {
                    "step": "Stap 3: VEKI / DEI+ / SDE++ vs. MIA Vergelijken",
                    "detail": "Reken bij investeringen met TVT >5 jaar en >€250k door of VEKI of DEI+ (vóór order aanvragen!) hoger scoort en toets staatssteunplafonds."
                },
                {
                    "step": "Stap 4: Technische Emissie- & Geluidsonderbouwing Vastleggen",
                    "detail": "Voeg bij de melding een technisch dossier met emissiemetingen (mg/Nm3 NOx, dB(A) geluidsreductie of kg bespaard GWP) en een duidelijke kostensplitsing."
                }
            ],
            "nlBestPractice": "Stel bij grote industriële en afvalverwerkende klanten vooraf een 'Bovenwettelijkheidsmemo' op van één A4: zet links de wettelijke grenswaarde uit de Omgevingsvergunning/BBT (bijv. 80 mg/Nm3 NOx of 50 dB(A) terreingrens) en rechts de prestatie van de nieuwe installatie (bijv. 15 mg/Nm3 of 42 dB(A)). RVO-beoordelaars keuren zo'n dossier bijna altijd zonder vragen goed.",
            "stackingLinks": [
                {
                    "label": "Vergelijk industriële verduurzaming >5 jr TVT met de VEKI-subsidie",
                    "relation": "Alternatief",
                    "targetModuleId": 67
                },
                {
                    "label": "Toets pilotprojecten voor emissie- en afvalreductie tegen DEI+",
                    "relation": "Alternatief",
                    "targetModuleId": 83
                },
                {
                    "label": "Combineer luchtemissies met Circulaire Grondstoffen (Hfdst. 1) in Module 39",
                    "relation": "Combineren",
                    "targetModuleId": 39
                }
            ]
        },
        "scenes": [
            {
                "title": "1. Hoofdstuk 4 Klimaat & Lucht 2026: nieuwkomers en schrappingen",
                "durationSec": 80,
                "citation": "RVO Milieulijst 2026 Hfdst. 4 (D 4315, D 2654, E 4241, A 4210, E 4681, G 4520)",
                "spokenText": "In het specialistendomein van industrie en afvalverwerking draait Hoofdstuk vier om het Schone Lucht Akkoord, F-gasvervanging en bovenwettelijke emissiereductie. In tweeduizend zesentwintig voegt RVO daar krachtige opties aan toe: SCR-deNOx-installaties op grote stookinstallaties boven vijftig megawatt thermisch onder D vierduizend driehonderdvijftien, CO2-vervloeiing onder D tweeduizend zeshonderdvierenvijftig en uitgebreide dauwpuntkoeling onder E vierduizend tweehonderdeenenveertig. Tegelijk vervallen ozon-uv-oxidatie E vierduizend zeshonderdeenentachtig en magnetische koppelingen G vierduizend vijfhonderdtwintig, en wordt A vierduizend tweehonderdtien opgetrokken naar honderdzesenveertig kilovolt.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Industrie Lucht & Klimaat op Milieulijst 2026",
                    "subheading": "Belangrijkste wijzigingen voor procesindustrie, chemie en afval",
                    "items": [
                        {"label": "D 4315 SCR >50 MWth", "value": "36% MIA (Nieuw)", "note": "Selectieve katalytische NOx-reductie onder Schone Lucht Akkoord", "tone": "primary"},
                        {"label": "D 2654 CO2-vervloeiing", "value": "36% MIA (Nieuw)", "note": "CO2 vloeibaar maken (bijv. biogasopwerking) voor nuttige inzet", "tone": "success"},
                        {"label": "A 4210 SF6-vrij ≥146 kV", "value": "36% + Vamil (Aangescherpt)", "note": "Laag-GWP schakelsysteem nu pas vanaf minimaal 146 kV!", "tone": "warning"},
                        {"label": "E 4681 & G 4520", "value": "Vervallen in 2026", "note": "Ozon/uv-luchtreiniging & magnetische koppeling geschrapt", "tone": "danger"}
                    ],
                    "callout": "Check bij elke industrie-aanvraag vooraf of de maatregel niet verplicht is onder RIE / IPPC-BBT!"
                }
            },
            {
                "title": "2. Bodem- & waterbescherming: verder dan verplichte vloeistofdichtheid",
                "durationSec": 80,
                "citation": "RVO Milieulijst 2026 (F 1703, Bodem & Lozen); Bal",
                "spokenText": "Adviseurs krijgen in de afvalverwerking en metaalindustrie vaak de vraag of een nieuwe vloeistofdichte vloer onder de MIA valt. Het antwoord is vrijwel altijd nee: een vloeistofdichte vloer of standaard PGS-vijftien opvangbak is verplicht onder het Besluit activiteiten leefomgeving en dus niet bovenwettelijk. Waar liggen wél echte bodem- en waterkansen? Denk aan de nieuwe code F duizend zevenhonderddrie voor gecontroleerde opvang en reiniging van verfresten en spoelwater, of geavanceerde gesloten nullozingssystemen.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Bodem & Emissiepreventie: Wettelijke Grens vs. MIA-Kans",
                    "subheading": "Alleen bovenwettelijke bronaanpak en spoelwaterpreventie scoren",
                    "items": [
                        {"label": "Standaard vloeistofdichte vloer", "value": "Geen MIA (wettelijk)", "note": "Verplicht uit Bal / NRB (Nederlandse Richtlijn Bodembescherming)", "tone": "danger"},
                        {"label": "F 1703 Spoelwater / Verfrest", "value": "45% MIA + 75% Vamil", "note": "Nieuw 2026: gecontroleerde inzameling & reiniging voorkomt lozing", "tone": "success"},
                        {"label": "E 4241 Dauwpuntkoeling", "value": "27% MIA (uitgebreid)", "note": "Energie- en emissiearme proces-/luchtbehandeling (uitgebreid drogen)", "tone": "primary"},
                        {"label": "Chemievrije sanering / proces", "value": "Doelvoorschrift toetsen", "note": "In-situ bodemsanering of gesloten lekkagevrije proceskringen", "tone": "neutral"}
                    ],
                    "callout": "Documenteer altijd het vigerende Bal-/vergunningsvoorschrift om de extra milieuwinst te bewijzen."
                }
            },
            {
                "title": "3. Geluidsbescherming: omgevingsgeluid vs. Arbo-plicht",
                "durationSec": 80,
                "citation": "RVO Milieulijst 2026 (Geluidsarme technieken); Omgevingswet geluid",
                "spokenText": "Bij geluidsreductie in de industrie en op overslagterreinen maakt RVO een messcherp onderscheid tussen drie dingen: wettelijke geluidsnormen uit de omgevingsvergunning, Arbo-regels voor werknemers op de werkvloer, en echte bovenwettelijke omgevingsgeluidsreductie. Een standaard geluidsomkasting die enkel nodig is om op het bedrijventerrein onder de vijftig decibel te blijven of om aan Arbo-wetgeving te voldoen, valt af. Alleen aantoonbaar stillere, niet-gangbare technieken met forse decibelwinst scoren.",
                "slide": {
                    "type": "signals",
                    "heading": "Geluidsbescherming Toetsen: De 3 Filtervragen",
                    "subheading": "Wanneer kwalificeert een stille machine of geluidsvoorziening wél?",
                    "items": [
                        {"label": "Filter 1: Niet louter Arbo", "value": "Omgevingsgeluid centraal", "note": "Gehoorbescherming op werkvloer zonder omgevingswinst is geen milieu", "tone": "warning"},
                        {"label": "Filter 2: Onder vergunningseis", "value": "Aantoonbaar dB(A) winst", "note": "Prestatie moet ruim onder de geldende vergunning- of zonegrens duiken", "tone": "success"},
                        {"label": "Filter 3: Elektrisch als motor", "value": "E-overslag / E-reiniging", "note": "Overstap van diesel naar elektrisch (o.a. E 3413/3421) reduceert geluid sterk", "tone": "primary"},
                        {"label": "Filter 4: Akoestisch rapport", "value": "Bronsterkte Lw meten", "note": "Voeg vergelijkend dB(A)-rapport t.o.v. referentiemachine bij dossier", "tone": "neutral"}
                    ],
                    "callout": "Elektrische mobiele overslag- en reinigingsmachines (Hfdst. 3) geven tegelijk enorme geluidswinst én MIA!"
                }
            },
            {
                "title": "4. Rekenvoorbeeld: 150 kV SF6-vrij + SCR + Spoelwater in Chemie",
                "durationSec": 80,
                "citation": "Subvention Industrie & Chemie Rekenmodel 2026",
                "spokenText": "Bekijk het fiscale effect bij een groot chemisch bedrijf. Het investeert een komma twee miljoen euro in een honderdvijftig kilovolt SF6-vrije schakelinstallatie onder A vierduizend tweehonderdtien — ruim boven de nieuwe grens van honderdzesenveertig kV — én honderdveertigduizend euro in een gesloten verf- en spoelwaterunit onder F duizend zevenhonderddrie. Samen bespaart deze combinatie ruim honderdtweeenzestigduizend euro aan vennootschapsbelasting en Vamil-financieringsrente.",
                "slide": {
                    "type": "case-math",
                    "heading": "Rekencasus Chemiebedrijf (€1.340.000 Totaal, 25,8% Vpb)",
                    "subheading": "A 4210 (≥146 kV) + F 1703 (spoelwater/verf) met 75% Vamil-hefboom",
                    "items": [
                        {"label": "A 4210 (150 kV, €1,2 mln)", "value": "36% MIA + 75% Vamil", "note": "€432.000 aftrek (€111.456 Vpb) + ~€31.000 NCW op €900k Vamil", "tone": "success"},
                        {"label": "F 1703 (€140.000)", "value": "45% MIA + 75% Vamil", "note": "€63.000 aftrek (€16.254 Vpb) + ~€3.500 Vamil-NCW", "tone": "primary"},
                        {"label": "Totaal Voordeel", "value": "€162.210 (12,1% NCW)", "note": "Bij 50 kV-schakeling was de €142.456 onder A 4210 geheel vervallen!", "tone": "success"},
                        {"label": "Let op: VEKI-check", "value": "Bij CO2-project >5 jr TVT", "note": "Toets grote CO2-projecten (zoals D 2654) altijd ook op VEKI (Mod. 67)", "tone": "warning"}
                    ],
                    "callout": "Let bij grote energie-intensieve installaties ook op het €25 mln MIA-jaarplafond per BV!"
                }
            },
            {
                "title": "5. Valkuilen: IPPC/BBT-uitsluiting, geschrapte codes & VEKI-keuze",
                "durationSec": 80,
                "citation": "RVO Milieulijst 2026; Richtlijn Industriële Emissies (IPPC)",
                "spokenText": "Vier specialistische valkuilen beheersen de industriële praktijk. Eén: bij IPPC-installaties sluit Europese BBT-wetgeving veel standaard emissietechnieken uit van MIA; dat zagen we al bij D tweeduizend tweehonderdvijfendertig en geldt net zo hard bij SCR-filters en luchtreiniging. Twee: de spanningseis van honderdzesenveertig kV bij A vierduizend tweehonderdtien wordt vaak over het hoofd gezien. Drie: ozon-uv-luchtreiniging en magnetische koppelingen zijn geschrapt. Vier: check VEKI vóór bestelling!",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top 4 Specialistische Industrie-Valkuilen 2026",
                    "subheading": "Waarom zware industrie-dossiers sneuvelen zonder diepe juridische toets",
                    "items": [
                        {"label": "IPPC / BBT-verplichting", "value": "Niet bovenwettelijk", "note": "Maatregelen nodig om aan wettelijke BBT-emissiegrens te voldoen = €0 MIA", "tone": "danger"},
                        {"label": "A 4210 onder 146 kV", "value": "2026-afwijzing", "note": "Middenspannings- en 50/110 kV-schakelaars uitgesloten vanaf 2026", "tone": "danger"},
                        {"label": "VEKI-kans gemist", "value": "30–50% cash gemist", "note": "Bij terugverdientijd >5 jr wint VEKI vaak ruim van MIA — aanvraag vooraf!", "tone": "warning"}
                    ],
                    "callout": "Check bij CO2- en energieprojecten altijd of VEKI (Mod. 67) of DEI+ (Mod. 83) vóór bestelling past."
                }
            },
            {
                "title": "6. Specialistische roadmap voor industrie & afval",
                "durationSec": 80,
                "citation": "Subvention Team Industrie Advieshandboek 2026",
                "spokenText": "Werk in de industrie met een strikte vierstappen-audit voordat er getekend wordt. Toets eerst de Omgevingsvergunning en BBT-conclusies op bovenwettelijkheid. Vergelijk daarna bij investeringen vanaf tweehonderdvijftigduizend euro altijd VEKI en DEI-plus tegenover MIA-Vamil. Controleer de exacte tweeduizend zesentwintig-drempels zoals honderdzesenveertig kilovolt of vijftig megawatt thermisch, en onderbouw de aanvraag met een technisch meet- en meerkostenrapport.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappenplan Industrie & Afvalverwerking",
                    "subheading": "Waterdichte toetsing van milieu-, vergunnings- en steunkaders",
                    "items": [
                        {"label": "1. BBT & Vergunningsaudit", "value": "Bovenwettelijkheidsmemo", "note": "Leg vergunnings-/BBT-grens naast beoogde emissie-, bodem- of dB-winst", "tone": "primary"},
                        {"label": "2. VEKI / DEI+ vs. MIA", "value": "Cash vs. Fiscaal vóór order", "note": "Bij TVT >5 jr (VEKI) of pilot (DEI+) vooraf aanvragen i.p.v. MIA", "tone": "warning"},
                        {"label": "3. 2026-Drempelcontrole", "value": "≥146 kV / >50 MWth", "note": "Check aangescherpte technische ondergrenzen en vervallen E 4681 / G 4520", "tone": "danger"},
                        {"label": "4. Technische Bijlage RVO", "value": "Meetrapport + Offerte", "note": "Voeg flowschema, emissiegaranties en akkoordverklaring toe binnen 3 mnd", "tone": "success"}
                    ],
                    "callout": "Zet bij twijfel over een groot industrieel maatwerkproject vooraf een RVO-adviesvraag uit."
                }
            }
        ],
        "quiz": [
            {
                "question": "Welke scherpe technische ondergrens geldt per 2026 voor code A 4210 (hoogspanningsschakelsysteem of gasgeïsoleerde leiding met laag-GWP isolatiegas)?",
                "options": [
                    "Minimaal 10 kilovolt (kV)",
                    "Minimaal 50 kilovolt (kV)",
                    "Minimaal 146 kilovolt (kV)",
                    "Er geldt geen spanningsondergrens meer"
                ],
                "correct": 2,
                "explanation": "Per 1 januari 2026 komt code A 4210 uitsluitend nog in aanmerking voor systemen voor het doorschakelen of transporteren van hoogspanning van minimaal 146 kilovolt.",
                "citation": "RVO Wijzigingen Milieulijst 2026 (A 4210)"
            },
            {
                "question": "Voor welk type installatie in de zware industrie is in 2026 de nieuwe code D 4315 (36% MIA) geïntroduceerd in het kader van het Schone Lucht Akkoord?",
                "options": [
                    "Kleine cv-ketels in bedrijfshallen onder 1 MWth",
                    "Een selectieve katalytische reductie-installatie (SCR) voor stookinstallaties met een thermisch vermogen van meer dan 50 MW",
                    "Een ozon- en UV-oxidatie-installatie voor geurbestrijding (E 4681)",
                    "Een hermetisch gesloten magnetische koppeling (G 4520)"
                ],
                "correct": 1,
                "explanation": "Code D 4315 is in 2026 nieuw toegevoegd voor selectieve katalytische reductie-installaties (SCR) op stookinstallaties >50 MWth; E 4681 en G 4520 zijn juist geschrapt.",
                "citation": "RVO Wijzigingen Milieulijst 2026 (D 4315)"
            },
            {
                "question": "Waarom wordt een standaard vloeistofdichte vloer op een nieuw industrieel opslagterrein vrijwel altijd afgewezen voor MIA?",
                "options": [
                    "Omdat betonvloeren duurder zijn dan €2.500",
                    "Omdat vloeistofdichte voorzieningen veelal wettelijk verplicht zijn vanuit het Besluit activiteiten leefomgeving (Bal) en de NRB, en dus niet bovenwettelijk zijn",
                    "Omdat de vloer langer dan 10 jaar meegaat",
                    "Omdat bodemtechnieken onder de EIA vallen"
                ],
                "correct": 1,
                "explanation": "MIA\\Vamil stimuleert alleen bovenwettelijke milieutechnieken; wettelijk verplichte bodembeschermingsmaatregelen uit het Bal/vergunning of IPPC-BBT komen niet in aanmerking.",
                "citation": "RVO Milieulijst 2026; Besluit activiteiten leefomgeving"
            },
            {
                "question": "Welke twee oudere industriële luchtkwaliteit- en emissiecodes zijn per 1 januari 2026 van de Milieulijst geschrapt?",
                "options": [
                    "D 4315 (SCR >50 MWth) en D 2654 (CO2-vervloeiing)",
                    "E 4681 (ozon- en uv-oxidatie-installatie voor luchtreiniging) en G 4520 (hermetisch gesloten magnetische koppeling)",
                    "E 4241 (dauwpuntkoeling) en F 1703 (spoelwaterinzameling)",
                    "A 4210 (≥146 kV) en F 4317 (biopropaan-aggregaat)"
                ],
                "correct": 1,
                "explanation": "Zowel G 4520 (magnetische koppeling) als E 4681 (ozon-/uv-oxidatie luchtreiniging) zijn per 2026 komen te vervallen wegens geen meldingen/beperkte innovatieve meerprijs.",
                "citation": "RVO / Subvention Overzicht 27 vervallen codes 2026"
            },
            {
                "question": "Wanneer moet je een industriële klant met een grote CO2- of luchtemissie-investering van €1,5 miljoen met een terugverdientijd van 8 jaar direct doorsturen naar VEKI in plaats van MIA?",
                "options": [
                    "Wanneer het bedrijf de installatie vorige maand al heeft besteld",
                    "Wanneer de order nog getekend moet worden en de VEKI-cashsubsidie (tot 30–50%) het netto fiscale MIA-voordeel (ca. 9–14%) ruimschoots overtreft",
                    "Wanneer de installatie kleiner is dan €2.500",
                    "Alleen als het bedrijf een winkelketen is"
                ],
                "correct": 1,
                "explanation": "Voor industriële investeringen gericht op CO2-reductie met een terugverdientijd >5 jaar biedt VEKI (mits aangevraagd vóór opdrachtverstrekking) doorgaans een veel hoger cashpercentage dan de MIA.",
                "citation": "Subvention Advieshandboek Industrie 2026 (VEKI vs. MIA)"
            },
            {
                "question": "Wat is vereist om een akoestische of geluidsarme industriële voorziening succesvol te onderbouwen bij RVO?",
                "options": [
                    "Een verklaring dat medewerkers geen oordoppen meer hoeven te dragen",
                    "Een objectieve onderbouwing dat de techniek niet-gangbaar is en het omgevingsgeluid aantoonbaar ver onder de wettelijke vergunnings-/Arbo-eis reduceert",
                    "Een factuur van geluiddempend tapijt in de kantine",
                    "Een schatting van het geluid in percentages zonder meting"
                ],
                "correct": 1,
                "explanation": "Louter Arbo-maatregelen of standaardvoorzieningen om aan de vergunningsgrens te voldoen zijn uitgesloten; RVO toetst op aantoonbare bovenwettelijke omgevingsgeluidreductie.",
                "citation": "RVO Milieulijst 2026; Omgevingswet Geluid"
            }
        ],
        "onePager": [
            {"title": "Nieuw: SCR >50 MWth (D 4315)", "body": "36% MIA voor selectieve katalytische reductie (NOx) op grote stookinstallaties >50 MWth onder het Schone Lucht Akkoord."},
            {"title": "Nieuw: CO2-Vervloeiing (D 2654)", "body": "36% MIA voor installaties die CO2 vloeibaar maken (bijv. na biogasopwerking) voor nuttige toepassing (o.a. tuinbouw)."},
            {"title": "A 4210 Pas Vanaf ≥146 kV", "body": "Laag-GWP hoogspanningsschakelsystemen (SF6-vervanging) kwalificeren vanaf 2026 uitsluitend nog vanaf minimaal 146 kilovolt."},
            {"title": "E 4241 Dauwpuntkoeling", "body": "27% MIA voor klimaatsystemen met dauwpuntkoeling; in 2026 zijn de mogelijkheden om te drogen verder uitgebreid."},
            {"title": "F 1703 Spoelwater & Bodem", "body": "45% MIA + 75% Vamil voor gecontroleerd inzamelen en reinigen van verfresten en spoelwater (voorkomt bodem-/wateremissie)."},
            {"title": "Vervallen Lucht/Emissie 2026", "body": "Ozon- en UV-oxidatie luchtreiniging (E 4681) en hermetisch gesloten magnetische koppeling (G 4520) zijn per 2026 geschrapt."},
            {"title": "IPPC / BBT & Arbo-Grens", "body": "Alles wat verplicht is via RIE/IPPC-BBT, het Bal (vloeistofdichte vloer) of Arbo (werknemersgeluid) krijgt €0 MIA."},
            {"title": "VEKI vs. MIA (>5 jr TVT)", "body": "Reken bij industriële CO2-projecten met lange terugverdientijd vóór order altijd door of VEKI (30–50% cash) MIA verslaat."}
        ]
    },
    {
        "id": 45,
        "code": "Module 45",
        "scheme": "MIA\\Vamil",
        "track": "Vamil, Drempels & RVO-Handhaving",
        "level": "Specialist",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Vamil 75% Willekeurig Afschrijven: Liquiditeit, Vpb-Schijfplanning & Verliesverrekening",
        "durationSec": 480,
        "durationLabel": "8:00",
        "estManualReadMin": 78,
        "teams": ["Alle teams", "Vastgoed", "Industrie", "Agrarisch", "Wonen"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Wet IB 2001 art. 3.31; Uitvoeringsregeling willekeurige afschrijving 2001; Wet Vpb 1969 art. 20 & 22; Belastingdienst Vamil 2026",
        "legalBasis": "Wet IB 2001 art. 3.31 en art. 3.30a (bodemwaarde gebouwen); Uitvoeringsregeling willekeurige afschrijving 2001; Wet Vpb 1969 art. 8, art. 20 (verliesverrekening) en art. 22 (tariefschijven)",
        "context": {
            "policyWhy": "De Vamil (budget €20 mln in 2026) wordt in adviesgesprekken vaak onderschat omdat ze 'slechts' een verschuiving in de tijd biedt: over de hele economische levensduur schrijf je immers nog steeds maximaal 100% (minus restwaarde) af. Toch levert 75% willekeurig afschrijven op drie manieren keiharde euro's op: (1) direct liquiditeits- en rentevoordeel doordat je de Belastingdienst als renteloze financier gebruikt, (2) tariefsarbitrage tussen de 19%- en 25,8%-Vpb-schijf (of 37%/49,5% IB-schijf), en (3) directe verliesverrekening (carry-back) in piek- en daljaren. Verkeerd getimede Vamil daarentegen kan door verliestemporisering of schijferosie juist waarde vernietigen.",
            "clientSignals": [
                "\"Met Vamil (75%) en MIA (45%) mogen we in totaal 120% plus 100% afschrijven, dus 220%!\" → Corrigeer direct! MIA is een extra aftrek (45%), maar Vamil vervroegt alléén 75% van de reguliere 100%-afschrijving — je schrijft nooit meer dan 100% minus restwaarde af.",
                "\"We hebben dit jaar maar €180.000 winst en investeren €400.000 onder code F — gooi die hele €300.000 Vamil maar in jaar 1!\" → Stop! Als je de winst in de 19%-schijf (of in verlies) drukt, verlies je bijna 7% tariefvoordeel t.o.v. bewaren voor de 25,8%-schijf volgend jaar!",
                "\"We hebben de machine in november 2026 besteld en pas €50.000 aanbetaald; levering en ingebruikname zijn in april 2027 — kunnen we al 75% Vamil nemen in 2026?\" → Fiscale valkuil! Vóór ingebruikname mag willekeurige afschrijving nooit hoger zijn dan het in dat jaar betaalde bedrag (€50.000)!",
                "\"Waarom geeft ons circulaire kantoor onder G 5200 (45% MIA) géén 75% Vamil?\" → Leg uit: gebouwen mogen fiscaal niet verder afgeschreven worden dan de WOZ-bodemwaarde (100% WOZ), daarom staan gebouwcodes met letter G/D/E zonder Vamil op de Milieulijst.",
                "\"Vorig jaar had onze BV €450.000 winst (25,8% Vpb), maar in 2026 vallen we terug naar break-even — heeft Vamil dit jaar zin?\" → Slimme fiscale zet! Door nu 75% Vamil in te zetten op in gebruik genomen activa ontstaat een verlies 2026 dat via 1 jaar carry-back direct cash Vpb uit 2025 terughaalt!",
                "\"We verwachten de komende vier jaar boven de €1,5 miljoen winst uit te komen en hebben nog compensabele verliezen\" → Pas op voor de verliestemporisering (>€1 mln verliesverrekening beperkt tot 50%): plan Vamil zó dat geen onbenutte verliesstuwmeren ontstaan!"
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Vpb-Schijfoptimalisatie (25,8% vs. 19%) & Rentevoordeel",
                    "title": "Slim spreiden van €300.000 Vamil over twee belastingjaren bij MKB-BV",
                    "sector": "Industrie (Vpb-schijven 2026: 19% t/m €200k, 25,8% daarboven)",
                    "investment": "€400.000 onder code F (45% MIA = €180.000), in gebruik genomen in 2026; restwaarde €40.000; regulier 10 jaar",
                    "calculation": "Fiscale winst 2026 vóór MIA/Vamil is €480.000 (en in 2027 verwacht €420.000). Na €180.000 MIA resteert €300.000 winst. Foutief alles in 2026 afschrijven (€300k Vamil): €100k bespaart 25,8% (€25.800) en €200k bespaart slechts 19% (€38.000) = €63.800. Optimaal spreiden: schrijf in 2026 precies €100.000 Vamil af (tot grens €200k tegen 25,8% = €25.800) en schrijf in 2027 de resterende €200.000 Vamil af tegen 25,8% (€51.600) = €77.400!",
                    "outcome": "+€13.600 extra permanente Vpb-besparing door Vamil niet klakkeloos in jaar 1 te proppen, bovenop ~€8.500 NCW-rentevoordeel!"
                },
                {
                    "label": "Casus B — Carry-Back Cashinjectie & Betalingscriterium",
                    "title": "Vamil gebruiken om in 2025 betaalde Vpb terug te vorderen bij bestelling 2026",
                    "sector": "Transport / GWW (Vpb 25,8%)",
                    "investment": "€320.000 elektrische truckmixer / apparatuur onder B-code, besteld en aanbetaald €200.000 in 2026, geleverd/in gebruik genomen in maart 2027",
                    "calculation": "Winst 2025 was €500.000 (€115.400 Vpb betaald); winst 2026 is €40.000 (door tegenvallende bouw). Omdat het bedrijfsmiddel in 2026 nog NIET in gebruik is genomen, mag Vamil in 2026 worden genomen tot maximaal het betaalde bedrag (€200.000, met inachtneming restwaarde/max 75% van €320k = €240k). Na €200.000 Vamil in 2026 ontstaat €160.000 verlies (plus evt. MIA pas bij ingebruikname tenzij betaalcriterium MIA).",
                    "outcome": "Via 1 jaar achterwaartse verliesverrekening (carry-back) haalt de BV €41.280 aan reeds betaalde Vpb 2025 direct cash terug voor werkkapitaal!"
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 (Kritiek)",
                    "title": "75% Vamil toepassen vóór ingebruikname zonder dat de betaling heeft plaatsgevonden",
                    "risk": "Op grond van art. 3.31 Wet IB mag willekeurige afschrijving op nog niet in gebruik genomen bedrijfsmiddelen in een kalenderjaar nooit meer bedragen dan het in dat jaar betaalde bedrag. Een order op 20 december zonder aanbetaling geeft €0 Vamil in dat jaar.",
                    "recovery": "Laat klanten die Vamil bewust nog in boekjaar T willen nemen vóór 31 december een reële termijn- of aanbetaling (minimaal ter hoogte van de gewenste Vamil) voldoen — mits commercieel verantwoord."
                },
                {
                    "rank": "#2 (Hoog)",
                    "title": "Winst onder €200.000 (19% Vpb) wegdrukken terwijl volgend jaar 25,8% geldt",
                    "risk": "Omdat Vamil willekeurig te doseren is, kost elke euro Vamil die winst verlaagt in de 19%-schijf in plaats van in de 25,8%-schijf exact 6,8 procentpunt definitief belastingvoordeel.",
                    "recovery": "Reken altijd uit hoeveel winst boven €200.000 (of 49,5% IB) aanwezig is en parkeer het restant van de 75% Vamil voor het volgende winstgevende boekjaar."
                },
                {
                    "rank": "#3 (Fiscaal)",
                    "title": "Restwaarde vergeten bij de overige 25% reguliere afschrijving of verliesverdamping",
                    "risk": "De totale afschrijving (75% Vamil + regulier) blijft begrensd tot aanschafprijs minus restwaarde! Wie eerst 75% Vamil neemt bij een hoge restwaarde (bijv. 30% op een vrachtwagen), mag over de resterende 25% niet meer volledig afschrijven. Ook bij IB-ondernemers kan een te diep verlies tot verlies aan heffingskortingen leiden.",
                    "recovery": "Bereken de maximale afschrijvingsruimte (aanschafwaarde minus geschatte restwaarde) vóór het vaststellen van de Vamil-jaarmutatie."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1: Lettercode & Afschrijvingsbasis Vaststellen",
                    "detail": "Check of de Milieulijst-code recht geeft op Vamil (alleen A, B, C of F!), trek een eventuele directe subsidie/restwaarde van de aanschafwaarde af en check de max 75%."
                },
                {
                    "step": "Stap 2: Moment van Ingebruikname vs. Betaling Checken",
                    "detail": "Nog niet in gebruik genomen op 31-12? Begrens Vamil in jaar T strikt tot het per 31-12 daadwerkelijk betaalde bedrag."
                },
                {
                    "step": "Stap 3: Schijf- & Carry-Back Optimalisatie",
                    "detail": "Stem met de fiscalist af hoeveel winst boven €200k (25,8% Vpb) of in de top-IB-schijf (49,5%) zit, óf of een doelbewust verlies carry-back cash oplevert."
                },
                {
                    "step": "Stap 4: Restwaarde- & Meerjarentabel in de Aangifte",
                    "detail": "Leg in de fiscale activastaat exact vast welk deel (≤75%) via Vamil wordt afgeschreven en hoe het resterende deel (≥25% minus restwaarde) lineair doorloopt."
                }
            ],
            "nlBestPractice": "Geef de accountant bij elke RVO-melding onder code A, B, C of F niet alleen het meldingsnummer mee, maar een korte 'Vamil-Timingnotitie': wat is betaald per 31-12, wat is de beoogde restwaarde, en tot welk winstbedrag (€200k Vpb-knip!) is Vamil-afschrijving in jaar 1 wenselijk.",
            "stackingLinks": [
                {
                    "label": "Gebruik Vamil als hefboom in het Keuzemodel EIA vs. MIA\\Vamil (Module 33)",
                    "relation": "Combineren",
                    "targetModuleId": 33
                },
                {
                    "label": "Toets jaarplafonds (€25 mln) & samenwerkingsverbanden in Module 46",
                    "relation": "Combineren",
                    "targetModuleId": 46
                },
                {
                    "label": "Leer alles over fiscale verwerking, meerwerk en bezwaar (Module 48)",
                    "relation": "Vervolgstap",
                    "targetModuleId": 48
                }
            ]
        },
        "scenes": [
            {
                "title": "1. Wat doet 75% Vamil precies — en wat niet?",
                "durationSec": 80,
                "citation": "Wet IB 2001 art. 3.31; Uitvoeringsregeling willekeurige afschrijving 2001",
                "spokenText": "Veel ondernemers denken dat vijfenzeventig procent Vamil net als de MIA een extra aftrekpost bovenop de honderd procent afschrijving oplevert. Dat is een misverstand. Over de totale levensduur schrijf je altijd maximaal honderd procent minus de restwaarde af. Vamil geeft je wél de vrijheid om vijfenzeventig procent van de investering op een zelfgekozen moment vervroegd af te schrijven. Dat werkt als een renteloze lening van de Belastingdienst én biedt de kans om winst tussen belastingjaren te schuiven.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Vamil 2026: Mechanisme & Kerncijfers",
                    "subheading": "Alleen geldig bij Milieulijst-codes met voorletter A, B, C of F",
                    "items": [
                        {"label": "Vamil-plafond", "value": "Max 75% vrij", "note": "Overige ≥25% minus restwaarde blijft regulier lineair afschrijven", "tone": "primary"},
                        {"label": "Budget Vamil 2026", "value": "€20 mln", "note": "Ongewijzigd budget (RVO toetst en monitort via meldingen)", "tone": "neutral"},
                        {"label": "Hoofdvoordeel 1", "value": "Liquiditeit & Rente", "note": "Uitgestelde Vpb/IB bespaart 5%–7% bankrente over de looptijd", "tone": "success"},
                        {"label": "Hoofdvoordeel 2", "value": "Tariefarbitrage", "note": "Afromen 25,8%-Vpb-schijf (>€200k) of 49,5% IB-piekjaar", "tone": "success"}
                    ],
                    "callout": "Totale afschrijving (Vamil + regulier) is altijd gemaximeerd op aanschafkosten minus restwaarde."
                }
            },
            {
                "title": "2. De 19% / 25,8% Vpb-schijfplanning & IB-piekjaren",
                "durationSec": 85,
                "citation": "Wet Vpb 1969 art. 22; Subvention Fiscale Tariefoptimalisatie 2026",
                "spokenText": "Waarom is klakkeloos vijfenzeventig procent Vamil in jaar één vaak zonde? In tweeduizend zesentwintig betalen BV's negentien procent vennootschapsbelasting over de eerste tweehonderdduizend euro winst en vijfentwintig komma acht procent daarboven. Als jouw Vamil-afschrijving de winst onder de tweehonderdduizend euro duwt terwijl je volgend jaar weer volop in de hoge schijf zit, gooi je op elke euro zes komma acht procentpunt definitief weg! Spreid Vamil dus precies tot aan de schijfgrens.",
                "slide": {
                    "type": "case-math",
                    "heading": "Casus Tariefarbitrage: €300.000 Vamil in Jaar 1 vs. Gespreid",
                    "subheading": "Winst jaar 1 (na MIA) = €300k; verwachting jaar 2 = €420k",
                    "items": [
                        {"label": "Naïef: €300k in jaar 1", "value": "€63.800 besparing", "note": "€100k à 25,8% (€25.800) + €200k à 19% (€38.000) — €13.600 verlies!", "tone": "danger"},
                        {"label": "Slim: €100k jr 1 + €200k jr 2", "value": "€77.400 besparing", "note": "Volledige €300.000 Vamil afgetrokken tegen het toptarief van 25,8%", "tone": "success"},
                        {"label": "Tariefwinst uit timing", "value": "+€13.600 permanent", "note": "Bovenop ~€8.500 NCW-rentevoordeel; geen onbenutte schijf", "tone": "primary"},
                        {"label": "IB-ondernemer", "value": "37% vs. 49,5% schijf", "note": "Zelfde principe: houd IB-winst boven drempel heffingskortingen", "tone": "neutral"}
                    ],
                    "callout": "Vamil is 'willekeurig' — je mag de 75% over meerdere winstgevende jaren uitsmeren!"
                }
            },
            {
                "title": "3. Verliesverrekening (carry-back) & de 50%-temporisering",
                "durationSec": 80,
                "citation": "Wet Vpb 1969 art. 20; Belastingdienst Verliesverrekening",
                "spokenText": "Vamil speelt ook een tactische hoofdrol bij verliezen. Heeft een bedrijf vorig jaar hoge winst gemaakt en dit jaar een dip, dan kan vervroegde Vamil-afschrijving bewust een fiscaal verlies creëren. Via één jaar carry-back krijg je dan meteen betaalde winstbelasting van vorig jaar cash terug! Omgekeerd moet je bij grote winsten boven één miljoen euro oppassen voor de vijftigprocent-temporiseringsregel bij voorwaartse verliesverrekening, zodat geen stuwmeer aan langdurig geblokkeerde verliezen ontstaat.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Vamil bij Verlies: Carry-Back Kans vs. Temporisering",
                    "subheading": "Hoe interageert willekeurige afschrijving met art. 20 Wet Vpb?",
                    "items": [
                        {"label": "1 jaar Carry-Back", "value": "Direct cash terug", "note": "Creëer dit jaar verlies met Vamil om Vpb van vorig jaar terug te halen", "tone": "success"},
                        {"label": "Onbeperkt Carry-Forward", "value": "Maar 50% boven €1 mln", "note": "Verliezen zijn onbeperkt houdbaar, maar max €1 mln + 50% meerwinst/jr", "tone": "warning"},
                        {"label": "Bodemwaarde gebouwen", "value": "100% WOZ-grens", "note": "Gebouwen kennen fiscale bodemwaarde -> reden waarom 5200/5215 geen Vamil zijn", "tone": "neutral"},
                        {"label": "Fiscale eenheid Vpb", "value": "Salderen binnen groep", "note": "Vamil van werk-BV verlaagt geconsolideerde winst van moeder-BV", "tone": "primary"}
                    ],
                    "callout": "Een carry-back door Vamil is een krachtig redmiddel voor de liquiditeit van bouw- en maakbedrijven!"
                }
            },
            {
                "title": "4. De vergeten aanbetalingsgrens vóór ingebruikname",
                "durationSec": 80,
                "citation": "Wet IB 2001 art. 3.31; Uitvoeringsregeling willekeurige afschrijving",
                "spokenText": "Een subtiele wetsregel waar controllers regelmatig over struikelen bij machines met lange levertijden: zolang een bedrijfsmiddel nog niet in gebruik is genomen, is willekeurige afschrijving in dat boekjaar beperkt tot wat in dat jaar daadwerkelijk is betaald. Stel een bedrijf bestelt op tien december een machine van tweehonderdduizend euro zonder aanbetaling en neemt hem pas in april in gebruik. Dan is in december de Vamil nul euro! Een tijdige december-aanbetaling opent wél meteen de deur.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "De 3 Grootste Vamil-Valkuilen in de Aangifte",
                    "subheading": "Technische eisen die het liquiditeitsvoordeel kunnen halveren",
                    "items": [
                        {"label": "Betalingseis vóór ingebruikname", "value": "Max = betaald per 31-12", "note": "Geen aanbetaling & nog niet geleverd in 2026 = €0 Vamil in 2026!", "tone": "danger"},
                        {"label": "Restwaarde negeren", "value": "Max 100% - restwaarde", "note": "Bij 30% restwaarde op een truck is slechts 70% totaal afschrijfbaar", "tone": "warning"},
                        {"label": "Desinvestering binnen 5 jr", "value": "Boekwinst-afrekening", "note": "Bij verkoop binnen 5 jr volgt directe fiscale boekwinst (+ MIA-bijtelling)", "tone": "danger"}
                    ],
                    "callout": "Wil de BV in 2026 nog winst drukken op een 2027-machine? Doe vóór 31-12 een echte deelbetaling!"
                }
            },
            {
                "title": "5. Casus: €200.000 aanbetaling & restwaarde-effect",
                "durationSec": 75,
                "citation": "Subvention Fiscale Aangiftepraktijk 2026",
                "spokenText": "Laten we die betalings- en restwaarderegel direct toetsen aan een voorbeeld. Een aannemer bestelt een elektrische installatie van driehonderdtwintigduizend euro onder een B-code met vijfenzeventig procent Vamil, dus maximaal tweehonderdveertigduizend euro. De levering is pas in maart tweeduizend zevenentwintig, maar in december tweeduizend zesentwintig betaalt hij al tweehonderdduizend euro aan. Daardoor mag hij precies die tweehonderdduizend euro al in tweeduizend zesentwintig afschrijven en via carry-back belasting van vorig jaar terughalen.",
                "slide": {
                    "type": "signals",
                    "heading": "Checkpunten Controller & Fiscalist bij Vamil",
                    "subheading": "Vijf vragen bij het opstellen van de jaarrekening en aangifte",
                    "items": [
                        {"label": "1. Code check (A/B/C/F?)", "value": "Geen Vamil bij D/E/G", "note": "Controleer de RVO-lettercode vóór verwerking in de activastaat", "tone": "primary"},
                        {"label": "2. In gebruik of aanbetaald?", "value": "Peildatum 31-12", "note": "Nog niet geleverd? Max Vamil = facturen betaald t/m 31 december", "tone": "warning"},
                        {"label": "3. Hoe hoog is restwaarde?", "value": "Aanschaf - subsidie - restw.", "note": "De resterende 25%+ wordt regulier afgeschreven tot restwaarde", "tone": "neutral"},
                        {"label": "4. Carry-back uit vorig jaar?", "value": "Vpb-voordeel verzilveren", "note": "Check of winst jaar T-1 ruimte biedt voor cash teruggave", "tone": "success"}
                    ],
                    "callout": "Bij vooruitbetaalde activa start Vamil dus al vóór ingebruikname (terwijl MIA soms wacht of direct loopt)."
                }
            },
            {
                "title": "6. Adviesworkflow voor maximale Vamil-sturing",
                "durationSec": 80,
                "citation": "Subvention Adviesprotocol Vamil & Fiscaliteit 2026",
                "spokenText": "Maak van Vamil geen vinkje achteraf in mei bij de aangifte, maar een actief stuurinstrument in november en december. Overleg voor jaareinde met de accountant over de verwachte winst ten opzichte van de tweehonderdduizend-euro Vpb-grens of de top-IB-schijf. Plan zo nodig nog een deelbetaling op reeds bestelde Vamil-activa, bepaal de optimale afschrijftranche voor het jaar en leg het meerjaren-afschrijfschema vast in het fiscale dossier.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Vamil-Jaareinde Optimalisatie",
                    "subheading": "Samenwerking tussen Subvention-adviseur en fiscalist/accountant",
                    "items": [
                        {"label": "1. Oktober/November Prognose", "value": "Winst vs. €200k-grens", "note": "Schat jaarwinst en vorig jaar (carry-back) in voor A/B/C/F-orders", "tone": "primary"},
                        {"label": "2. December-Betalingssturing", "value": "Aanbetaling vóór 31-12", "note": "Betaal tijdig voor gewenste Vamil-ruimte bij levering in volgend jaar", "tone": "warning"},
                        {"label": "3. Aangifte-Dosering", "value": "Top-schijf afromen", "note": "Schrijf Vamil exact af tot €200k-grens (of hoogste IB-schijf); bewaar rest", "tone": "success"},
                        {"label": "4. Activastaat-Monitoring", "value": "5-Jaars bewaking", "note": "Monitor restwaarde en bewaak boekwinst/desinvestering bij verkoop", "tone": "neutral"}
                    ],
                    "callout": "Een november-check op Vamil en aanbetalingen levert directe rente- en tariefwinst in het voorjaar op."
                }
            }
        ],
        "quiz": [
            {
                "question": "Hoeveel procent mag een ondernemer met een code A, B, C of F op de Milieulijst maximaal in totaal afschrijven over de gehele levensduur van het bedrijfsmiddel (Vamil + regulier)?",
                "options": [
                    "175% (100% regulier plus 75% Vamil)",
                    "100% van de aanschaf-/voortbrengingskosten minus de restwaarde; Vamil versnelt alleen tot 75% van het afschrijvingstijdstip",
                    "75% in totaal, waarna 25% voor altijd onafgeschreven blijft",
                    "100% plus 45% Vamil"
                ],
                "correct": 1,
                "explanation": "Vamil verhoogt de totale afschrijving niet boven 100% minus restwaarde, maar biedt het recht om tot 75% van de investering op een zelfgekozen (vervroegd) moment af te schrijven.",
                "citation": "Wet IB 2001 art. 3.31; RVO / Belastingdienst Vamil 2026"
            },
            {
                "question": "Een BV maakt in 2026 €300.000 fiscale winst (na MIA) en beschikt over €300.000 Vamil-ruimte; in 2027 verwacht zij €450.000 winst. Hoe gebruikt zij Vamil fiscaal het slimst?",
                "options": [
                    "Alle €300.000 Vamil volledig afschrijven in 2026",
                    "In 2026 €100.000 Vamil afschrijven (om precies de 25,8%-schijf boven €200.000 af te romen) en €200.000 bewaren voor de 25,8%-schijf in 2027",
                    "Geen Vamil gebruiken in zowel 2026 als 2027",
                    "De hele €300.000 in 2026 afschrijven zodat €0 belasting wordt betaald"
                ],
                "correct": 1,
                "explanation": "De eerste €200.000 winst wordt in 2026 belast tegen 19% Vpb, daarboven tegen 25,8%. Wie €300k in 2026 afschrijft, verspilt 6,8% belastingwaarde op €200k door in de 19%-schijf af te schrijven.",
                "citation": "Wet Vpb 1969 art. 22; Subvention Fiscale Praktijk"
            },
            {
                "question": "Een bedrijf bestelt op 10 december 2026 een machine (€200.000) onder code F, doet géén aanbetaling en de machine wordt in maart 2027 geleverd en in gebruik genomen. Hoeveel Vamil mag in 2026 al worden afgeschreven?",
                "options": [
                    "€150.000 (75% van €200.000)",
                    "€200.000",
                    "€0, omdat zolang het bedrijfsmiddel niet in gebruik is genomen de willekeurige afschrijving maximaal het in 2026 betaalde bedrag bedraagt",
                    "€90.000 (45% van €200.000)"
                ],
                "correct": 2,
                "explanation": "Zolang een bedrijfsmiddel nog niet in gebruik is genomen, mag op grond van art. 3.31 Wet IB in dat jaar niet meer willekeurig worden afgeschreven dan het bedrag dat in dat jaar ter zake van de verplichting is betaald.",
                "citation": "Wet IB 2001 art. 3.31; Uitvoeringsregeling willekeurige afschrijving"
            },
            {
                "question": "Waarom bevatten de meeste circulaire en duurzame gebouwcodes (zoals G 5200, D 5215 en D 5221) op de Milieulijst geen recht op 75% Vamil?",
                "options": [
                    "Omdat gebouwen altijd binnen 1 jaar worden verkocht",
                    "Omdat de fiscale afschrijving op gebouwen wettelijk beperkt is tot de bodemwaarde (100% van de WOZ-waarde), waardoor versneld afschrijven vaak niet of nauwelijks effect heeft",
                    "Omdat gebouwen uitsluitend onder de EIA vallen",
                    "Omdat het Vamil-budget (€20 mln) uitsluitend voor tractoren bestemd is"
                ],
                "correct": 1,
                "explanation": "In zowel IB als Vpb geldt voor gebouwen een afschrijvingsbodem van 100% van de WOZ-waarde (art. 3.30a Wet IB); daarom verstrekt de Milieulijst op gebouwcodes vrijwel alleen MIA (codes G, D of E).",
                "citation": "Wet IB 2001 art. 3.30a; RVO Milieulijst 2026"
            },
            {
                "question": "Hoe kan een BV in een tegenvallend jaar (bijv. 2026 break-even) toch direct cashvoordeel halen uit 75% Vamil na een zeer winstgevend 2025?",
                "options": [
                    "Door een brief aan RVO te sturen om Vamil contant uit te betalen",
                    "Door via 75% Vamil-afschrijving een fiscaal verlies in 2026 te creëren en dit via 1 jaar carry-back te verrekenen met de betaalde Vpb van 2025",
                    "Door de Vamil-afschrijving als loon uit te keren",
                    "Dat kan niet, bij verlies vervalt de Vamil definitief"
                ],
                "correct": 1,
                "explanation": "Verliezen in de vennootschapsbelasting kunnen 1 jaar achterwaarts worden verrekend (carry-back). Een door Vamil veroorzaakt verlies in 2026 leidt dus tot een directe Vpb-teruggave over 2025.",
                "citation": "Wet Vpb 1969 art. 20 (verliesverrekening)"
            },
            {
                "question": "Waar moet een adviseur op letten bij voorwaartse verliesverrekening (carry-forward) in de Vpb wanneer een grote onderneming enorme Vamil-afschrijvingen inzet?",
                "options": [
                    "Verliezen vervallen na 3 jaar volledig",
                    "Verliezen boven €1 miljoen worden per jaar maar verrekend tot 50% van de winst boven €1 miljoen (temporiseringsregel), wat de liquiditeitswaarde vertraagt",
                    "Carry-forward is afgeschaft per 2026",
                    "Vamil-verliezen mogen nooit worden verrekend met toekomstige winst"
                ],
                "correct": 1,
                "explanation": "Sinds de temporiseringsregel is voorwaartse verliesverrekening onbeperkt in de tijd, maar in een winstjaar boven €1 miljoen beperkt tot €1 miljoen plus 50% van de belastbare winst boven €1 miljoen.",
                "citation": "Wet Vpb 1969 art. 20 lid 2"
            }
        ],
        "onePager": [
            {"title": "Geen Extra Aftrek, Wel Timing", "body": "Vamil (max 75%) versnelt afschrijving, maar totaal blijft begrensd tot 100% minus restwaarde. Alleen bij lettercodes A, B, C en F."},
            {"title": "Renteloze Lening Fiscus", "body": "75% vervroegd afschrijven verlaagt direct je belastingbetaling in jaar 1; bij 5–7% rente is dat 2,5%–3,5% extra NCW-waarde."},
            {"title": "2026 Vpb-Schijfbewaking", "body": "19% Vpb tot €200.000 winst, 25,8% daarboven. Doseren: voorkom dat Vamil de winst onder €200k drukt (-6,8% tariefverlies!)."},
            {"title": "Aanbetalingseis vóór 31-12", "body": "Bedrijfsmiddel nog niet in gebruik genomen op 31-12? Dan is Vamil in dat jaar begrensd tot het daadwerkelijk betaalde bedrag."},
            {"title": "Carry-Back Cashinjectie", "body": "Gebruik Vamil in een matig jaar bewust om fiscaal verlies te creëren en Vpb van vorig jaar (1 jr carry-back) cash terug te halen."},
            {"title": "Temporisering >€1 mln", "body": "Grote verliezen worden bij carry-forward verrekend tot €1 mln + 50% van meerwinst; stem Vamil af op meerjaren-winstprognose."},
            {"title": "Restwaarde & Bodemwaarde", "body": "Let op hoge restwaarden (bijv. 25–30% bij trucks): de overige afschrijving valt weg zodra boekwaarde = restwaarde. Gebouwen = WOZ-bodem."},
            {"title": "Desinvestering Binnen 5 Jr", "body": "Verkoop binnen 5 jaar na het begin van het investeringsjaar leidt tot directe boekwinstafrekening en eventuele MIA-desinvesteringsbijtelling."}
        ]
    }
])

MODULES.extend([
    {
        "id": 46,
        "code": "Module 46",
        "scheme": "MIA\\Vamil",
        "track": "Vamil, Drempels & RVO-Handhaving",
        "level": "Basis",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Drempels & Plafonds MIA\\Vamil: Min €2.500, Max €25 mln/jr, KIA & Samenwerkingsverbanden",
        "durationSec": 405,
        "durationLabel": "6:45",
        "estManualReadMin": 50,
        "teams": ["Alle teams", "Vastgoed", "Industrie", "Agrarisch", "Wonen"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Belastingdienst MIA\\Vamil 2026 & Uitvoeringsregeling MIA/Vamil",
        "legalBasis": "Art. 3.31 & 3.42a Wet IB 2001 · Milieulijst 2026 §1.2",
        "context": {
            "policyWhy": "De drempelbedragen en maxima in de MIA\\Vamil voorkomen administratieve rompslomp voor minuscule aankopen (minimum €2.500 per bedrijfsmiddel) én begrenzen de budgettaire aanspraak door één groot concern (maximum €25 mln per belastingplichtige per jaar). Sinds de fiscale aanscherpingen rond samenwerkingsverbanden moet een adviseur scherp toetsen hoe VOF's, maatschappen en fiscale eenheden voor de Vpb worden geteld.",
            "clientSignals": [
                "\"We kopen zes kleine milieubesparende pompen van elk €1.800 op één factuur\" → Let op de ondergrens van €2.500 per afzonderlijk bedrijfsmiddel (tenzij het functioneel één onlosmakelijk systeem vormt)!",
                "\"Onze vier vennootschappen zitten samen in één fiscale eenheid Vpb\" → Het jaarplafond van €25 mln geldt voor de gehele fiscale eenheid als één belastingplichtige.",
                "\"De ondernemer investeert via zowel zijn eigen bv als een gezamenlijke VOF\" → Check altijd zowel het ondernemingsplafond bij de VOF als de toerekening bij de vennoten.",
                "\"Kunnen we naast 36% MIA ook de KIA nog benutten in de aangifte?\" → Ja! MIA\\Vamil is uitstekend te stapelen met de Kleinschaligheidsinvesteringsaftrek (KIA).",
                "\"Een onderdeel van de machine (€220.000) is ook tweedehands ingekocht\" → Afgekeurd: uitsluitend niet eerder gebruikte (nieuwe) bedrijfsmiddelen komen in aanmerking.",
                "\"De aanneemsom is €100.000 maar we hebben ook €30.000 aan eigen montage-uren\" → Voortbrengingskosten tellen mee zolang ze geactiveerd en onderbouwd kunnen worden."
            ],
            "practiceCases": [
                {
                    "label": "Casus A · MKB-stapeling MIA + Vamil + KIA",
                    "title": "Waterbesparende wasinstallatie met gesloten circuit (€120.000)",
                    "sector": "Industrie / Automotive (Vpb 19%/25,8%)",
                    "investment": "€120.000 nieuwe investering (geen andere KIA-investeringen in 2026)",
                    "calculation": "MIA (36% = €43.200) + KIA (€19.164 schijftabel) + Vamil (75% vrij afschrijven = €90.000 jaar 1)",
                    "outcome": "€62.364 totale winstaftrek + directe cash-uitstel via Vamil: ruim >16% netto voordeel."
                },
                {
                    "label": "Casus B · Grensgeval Drempel & Fiscale Eenheid",
                    "title": "Meerdere laadstations + elektrische verreikers in 3 dochter-bv's",
                    "sector": "Logistiek / Vastgoed (Fiscale eenheid Vpb)",
                    "investment": "€28.500.000 totaal aan Milieulijst-investeringen over 3 dochter-bv's",
                    "calculation": "Fiscale eenheid geldt als één belastingplichtige → max. €25.000.000 per jaar voor MIA",
                    "outcome": "€3.500.000 boven plafond valt buiten MIA (wel Vamil mogelijk binnen voorwaarden of deel doorschuiven naar nieuw besteljaar)."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Drempel €2.500 per bedrijfsmiddel versnipperen",
                    "risk": "Losse kleine middelen onder €2.500 optellen zonder dat ze functioneel één bedrijfsmiddel vormen leidt tot afwijzing bij RVO en Belastingdienst.",
                    "recovery": "Bundel alleen technisch één geheel vormende installaties onder één opdracht en controleer de zelfstandigheidstoets van art. 3.42a Wet IB 2001."
                },
                {
                    "rank": "#2",
                    "title": "Fiscale eenheid Vpb als aparte plafonds tellen",
                    "risk": "Bij grote vastgoed- of recyclingconcerns boven €25 mln verwacht de klant per dochter-bv een eigen €25 mln plafond, terwijl de fiscale eenheid als één lichaam geldt.",
                    "recovery": "Spreid bestellingen (opdrachtdata) bewust over december en januari of ontvoeg desnoods tijdig in overleg met de fiscalist."
                },
                {
                    "rank": "#3",
                    "title": "Tweedehands of demomodellen melden",
                    "risk": "Een demo-machine met draaiuren op factuur of eerder verhuurd materieel wordt als 'reeds gebruikt' geweigerd voor MIA\\Vamil.",
                    "recovery": "Laat de leverancier schriftelijk verklaren dat het materieel fabrieksniew en niet eerder in gebruik is genomen."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Bedrijfsmiddel-toets", "detail": "Toets zelfstandigheid, nieuwheidseis en de €2.500 minimumdrempel per code."},
                {"step": "2. Concern- & FE-check", "detail": "Inventariseer alle 2026-verplichtingen in de fiscale eenheid en eventuele VOF's voor de €25 mln grens."},
                {"step": "3. KIA-stapeling doorrekenen", "detail": "Bereken de gecombineerde aftrek van MIA (27/36/45%), Vamil (75%) en KIA in de Vpb/IB-aangifte."},
                {"step": "4. Jaargrens-planning", "detail": "Time opdrachtbevestigingen rond 31 december om plafonds of MIA-tariefschijven optimaal te benutten."}
            ],
            "nlBestPractice": "Controleer bij iedere MIA\\Vamil-intake meteen de structuurtekening van het concern (fiscale eenheid Vpb, VOF of maatschap) en de volledige 2026-investeringsbegroting. Zo voorkom je dat een klant in het vierde kwartaal ongemerkt over de €25 mln MIA-grens heen gaat of zijn KIA misloopt.",
            "stackingLinks": [
                {"label": "Vergelijk MIA-drempels met EIA 2026 (€153 mln & samentelbepaling)", "relation": "Alternatief", "targetModuleId": 5},
                {"label": "Hoe reken je 75% Vamil door in de Vpb-schijven?", "relation": "Vervolgstap", "targetModuleId": 45},
                {"label": "Fiscale samenloop met EIA, KIA, ISDE & VEKI", "relation": "Combineren", "targetModuleId": 4}
            ]
        },
        "scenes": [
            {
                "title": "1. Ondergrens €2.500 per Bedrijfsmiddel",
                "durationSec": 65,
                "citation": "Art. 3.42a Wet IB 2001; RVO MIA\\Vamil 2026",
                "spokenText": "Welkom bij Module 46 over de drempels, plafonds en samenwerkingsverbanden bij MIA en Vamil. Om in 2026 aan te vragen geldt een vaste ondergrens van tweeduizend vijfhonderd euro per zelfstandig bedrijfsmiddel. Pas op voor het kunstmatig optellen van vijf losse apparaatjes op één factuur: als ze zelfstandig functioneren onder de drempel, wijst de RVO ze af.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Drempels & Plafonds MIA\\Vamil 2026",
                    "subheading": "Minimumdrempel en jaarlijkse plafonds per belastingplichtige",
                    "items": [
                        {"label": "Minimum per middel", "value": "€2.500", "note": "Geldt per zelfstandig bedrijfsmiddel", "tone": "primary"},
                        {"label": "Maximum MIA/jaar", "value": "€25 mln", "note": "Per belastingplichtige (of fiscale eenheid)", "tone": "warning"},
                        {"label": "Nieuwheidseis", "value": "100% nieuw", "note": "Niet eerder gebruikt / geen demo-uren", "tone": "error"}
                    ],
                    "callout": "Check altijd vóór bestelling of het om één zelfstandig bedrijfsmiddel boven €2.500 gaat."
                }
            },
            {
                "title": "2. Het €25 Miljoen Plafond & Fiscale Eenheid",
                "durationSec": 70,
                "citation": "Art. 3.42a lid 2 Wet IB 2001; Stcrt. 2026",
                "spokenText": "Het maximum investeringsbedrag voor MIA bedraagt vijfentwintig miljoen euro per onderneming per kalenderjaar, aanzienlijk lager dan de honderddrieënvijftig miljoen bij de EIA. Belangrijk voor grote vastgoed- en recyclingklanten: een fiscale eenheid voor de vennootschapsbelasting telt voor de fiscus als één enkele belastingplichtige. Meerdere dochter-bv's delen datzelfde plafond dus samen!",
                "slide": {
                    "type": "rules-list",
                    "heading": "Concernstructuur & Plafondtoets",
                    "subheading": "Hoe VOF's, maatschappen en fiscale eenheden worden geteld",
                    "items": [
                        {"label": "Fiscale Eenheid Vpb", "value": "1× €25 mln", "note": "Moeder en gevoegde dochters delen samen één jaarplafond", "tone": "error"},
                        {"label": "Zelfstandige BV (buiten FE)", "value": "Eigen €25 mln", "note": "Elke niet-gevoegde BV behoudt een eigen ondernemingsplafond", "tone": "success"},
                        {"label": "VOF / Maatschap", "value": "Per onderneming", "note": "Let op toerekening en samenloopregels per vennoot", "tone": "warning"}
                    ],
                    "callout": "Spreid grote bestellingen over december en januari als het €25 mln plafond nadert."
                }
            },
            {
                "title": "3. Maximaal Stapelen met de KIA",
                "durationSec": 65,
                "citation": "Belastingdienst KIA & MIA\\Vamil 2026",
                "spokenText": "Een geweldige fiscale troef voor het Nederlandse mkb is dat MIA en Vamil vrij combineren met de Kleinschaligheidsinvesteringsaftrek, de KIA. Daarmee stapel je op een emissieloze kraan of milieubesparende installatie zowel de algemene mkb-investeringsaftrek als tot vijfenveertig procent MIA en vijfenzeventig procent Vamil in jaar één. Alleen met de EIA blijft combinatie op hetzelfde middel verboden.",
                "slide": {
                    "type": "signals",
                    "heading": "Samenloop MIA\\Vamil in de Aangifte",
                    "subheading": "Wat mag wel en niet naast MIA en Vamil op hetzelfde bedrijfsmiddel",
                    "items": [
                        {"label": "MIA + Vamil", "value": "✅ Toegestaan", "note": "Standaard combinatie voor code A, B, C en F", "tone": "success"},
                        {"label": "MIA\\Vamil + KIA", "value": "✅ Stapelen!", "note": "Tot €392k+ totaalpakket pakken MKB-klanten KIA extra", "tone": "success"},
                        {"label": "MIA\\Vamil + EIA", "value": "❌ Uitgesloten", "note": "Kies vooraf; wisselen na melding is verboden", "tone": "error"}
                    ],
                    "callout": "Vergeet nooit de KIA-staffel mee te nemen in het adviestotaal voor het mkb."
                }
            },
            {
                "title": "4. Rekencasus: MKB-Stapeling vs. Fiscale Eenheid",
                "durationSec": 70,
                "citation": "Subvention Adviespraktijk 2026",
                "spokenText": "In onze praktijkcasus investeert een wasserij honderdtwintigduizend euro in een gesloten waterrecyclingsysteem onder MIA-code A. Met zesendertig procent MIA plus de KIA-aftrek ontstaat ruim tweeënzestigduizend euro aan extra fiscale winstaftrek, nog bovenop de zeventig tot vijfenzeventig procent Vamil-afschrijving in jaar één. Netto levert dat ruim zestien procent direct cashvoordeel op!",
                "slide": {
                    "type": "case-math",
                    "heading": "MKB-Stapeling MIA + Vamil + KIA",
                    "subheading": "Gesloten waterrecyclingsysteem van €120.000",
                    "items": [
                        {"label": "MIA (36%)", "value": "€43.200", "note": "Extra fiscale winstaftrek in jaar van bestelling", "tone": "primary"},
                        {"label": "KIA-aftrek", "value": "€19.164", "note": "Aanvullende MKB kleinschaligheidsaftrek", "tone": "success"},
                        {"label": "Vamil (75%)", "value": "€90.000", "note": "Directe vrije afschrijving voor liquiditeitsvoordeel", "tone": "primary"}
                    ],
                    "callout": "Totaal €62.364 extra winstaftrek + €90.000 versnelde afschrijving (>16% netto)."
                }
            },
            {
                "title": "5. Voortbrengingskosten, Aanbetalingen & Valkuilen",
                "durationSec": 65,
                "citation": "Art. 3.42a lid 6 Wet IB 2001",
                "spokenText": "Bouwt een klant een recyclinginstallatie deels zelf, dan gelden de zogeheten voortbrengingskosten als investering — denk aan materiaalinkoop en directe eigen loonkosten van personeel. Pas daar goed op de kwartaaltermijn in plaats van een besteldatum, én let op het aanbetalingsvereiste per eenendertig december als het bedrijfsmiddel op balansdatum nog niet in gebruik is genomen.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top 3 Valkuilen Drempels & Kosten",
                    "subheading": "Voorkom correcties bij de Belastingdienst en RVO",
                    "items": [
                        {"label": "Valkuil #1", "value": "Versnippering", "note": "Losse middelen onder €2.500 worden afgewezen", "tone": "error"},
                        {"label": "Valkuil #2", "value": "FE-plafond", "note": "Dochters binnen FE delen €25 mln gezamenlijk", "tone": "warning"},
                        {"label": "Valkuil #3", "value": "Demo / gebruikt", "note": "Eerdere inzet of proefdraaien diskwalificeert", "tone": "error"}
                    ],
                    "callout": "Check altijd het 'nieuw'-certificaat en het balans-/betalingsoverzicht op 31 december."
                }
            },
            {
                "title": "6. Adviesworkflow & Jaarplanning",
                "durationSec": 70,
                "citation": "Subvention Dossierprotocol MIA\\Vamil 2026",
                "spokenText": "Sluit elk intakegesprek af met vier vaste stappen: toets eerst de tweeduizend vijfhonderd euro en nieuwheidseis per zelfstandig middel, teken de concernstructuur inclusief eventuele fiscale eenheid of VOF uit voor het vijfentwintig miljoen plafond, bereken MIA plus Vamil plus KIA door en plan decemberbestellingen scherp voor het juiste boekjaar. Zo benut je klant elke fiscale euro foutloos.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Controle Drempels & Concern",
                    "subheading": "Van fiscale intake tot optimale aangifte",
                    "items": [
                        {"label": "1. Drempeltoets", "value": "≥ €2.500 & nieuw", "note": "Per zelfstandig bedrijfsmiddel toetsen", "tone": "primary"},
                        {"label": "2. FE & VOF-check", "value": "≤ €25 mln", "note": "Alle verbonden en gevoegde entiteiten optellen", "tone": "warning"},
                        {"label": "3. KIA + Vamil", "value": "Stapelen", "note": "Netto contante waarde incl. Vpb-schijven berekenen", "tone": "success"}
                    ],
                    "callout": "Leg concernstructuur en besteldata standaard vast voordat de offerte getekend wordt."
                }
            }
        ],
        "quiz": [
            {
                "question": "Een bedrijf koopt 4 identieke, zelfstandig functionerende milieubeschermende pompunits van €1.900 per stuk op één factuur van €7.600. Krijgt dit MIA\\Vamil?",
                "options": [
                    "Ja, want de factuur is hoger dan €2.500",
                    "Nee, de ondergrens van €2.500 geldt per zelfstandig bedrijfsmiddel, niet per factuur",
                    "Alleen als de klant een VOF is",
                    "Ja, maar alleen voor 75% Vamil en niet voor MIA"
                ],
                "correct": 1,
                "explanation": "De minimumdrempel van €2.500 geldt per zelfstandig functionerend bedrijfsmiddel; het bundelen op één factuur heft die eis niet op.",
                "citation": "Art. 3.42a Wet IB 2001"
            },
            {
                "question": "Hoeveel MIA-investeringsruimte heeft een fiscale eenheid voor de Vpb bestaande uit een moedermaatschappij en vier dochter-bv's samen in 2026?",
                "options": [
                    "€125 miljoen (€25 mln per BV)",
                    "€153 miljoen, gelijk aan de EIA",
                    "€25 miljoen voor de gehele fiscale eenheid samen",
                    "Onbeperkt zolang elke BV onder €25 miljoen blijft"
                ],
                "correct": 2,
                "explanation": "Een fiscale eenheid voor de Vpb geldt als één belastingplichtige, waardoor het maximum van €25 miljoen per jaar geldt voor de hele eenheid gezamenlijk.",
                "citation": "Belastingdienst MIA\\Vamil 2026"
            },
            {
                "question": "Mag een mkb-klant de MIA (36%) en Vamil (75%) combineren met de Kleinschaligheidsinvesteringsaftrek (KIA)?",
                "options": [
                    "Ja, MIA\\Vamil combineert volledig met KIA, maar niet met EIA op hetzelfde middel",
                    "Nee, MIA sluit zowel EIA als KIA uit",
                    "Alleen Vamil combineert met KIA, MIA niet",
                    "Alleen bij investeringen onder €50.000"
                ],
                "correct": 0,
                "explanation": "MIA\\Vamil mag worden gestapeld met de KIA voor mkb-ondernemers; alleen combinatie met EIA op hetzelfde bedrijfsmiddel is uitgesloten.",
                "citation": "RVO MIA\\Vamil 2026 · Samenloop"
            },
            {
                "question": "Een aannemer koopt een elektrische graafmachine uit de showroom van een dealer die er zelf 180 uur mee heeft gedemonstreerd bij klanten. Wat is het risico?",
                "options": [
                    "Geen risico, zolang hij goedkoper is dan nieuwwaarde",
                    "RVO kan hem afwijzen omdat een gedemonstreerd/gebruikt bedrijfsmiddel niet meer als 'nieuw / niet eerder gebruikt' geldt",
                    "De meldingstermijn wordt 6 maanden in plaats van 3 maanden",
                    "Alleen het MIA-percentage wordt gehalveerd"
                ],
                "correct": 1,
                "explanation": "Alleen niet eerder in gebruik genomen (nieuwe) bedrijfsmiddelen kwalificeren; demo-uren bij derden of eigen inzet kunnen tot afwijzing leiden.",
                "citation": "Art. 3.31 & 3.42a Wet IB 2001"
            },
            {
                "question": "Waarom is Vamil op een milieuvriendelijk bedrijfsmiddel op 31 december begrensd als de machine pas in april wordt geleverd?",
                "options": [
                    "Vamil is vóór ingebruikname in dat boekjaar maximaal beperkt tot het bedrag dat per 31 december daadwerkelijk is betaald",
                    "Vamil mag nooit bij levering in een volgend jaar worden toegepast",
                    "Vamil geldt uitsluitend in het jaar van levering, niet in het jaar van bestellen",
                    "Er geldt geen enkele beperking per 31 december"
                ],
                "correct": 0,
                "explanation": "Zolang het bedrijfsmiddel op balansdatum nog niet in gebruik is genomen, mag je in dat jaar alleen vervroegd (Vamil) afschrijven tot het bedrag dat per 31 december is betaald.",
                "citation": "Art. 3.31 Wet IB 2001 · Aanbetalingsgrens"
            },
            {
                "question": "Hoe kun je het €25 miljoen MIA-plafond legaal optimaliseren als een concern in november al op €24 miljoen zit en nog €5 miljoen wil bestellen?",
                "options": [
                    "Alle €5 miljoen melden onder vier verschillende BV's binnen dezelfde fiscale eenheid",
                    "Het deel boven €1 miljoen — indien projectmatig verantwoord — pas formeel bestellen in januari van het nieuwe jaar of via een buiten-FE entiteit",
                    "De facturen laten dateren in februari terwijl de opdracht in november is getekend",
                    "Het restant tegelijk onder zowel MIA als EIA melden"
                ],
                "correct": 1,
                "explanation": "De bestel-/verplichtingsdatum bepaalt in welk kalenderjaar de investering wordt toegerekend. Door niet-aangegane verplichtingen uit te stellen tot januari benut je het nieuwe jaarplafond.",
                "citation": "Belastingdienst & RVO Jaargrens MIA 2026"
            }
        ],
        "onePager": [
            {"title": "Minimumdrempel", "body": "€2.500 per zelfstandig bedrijfsmiddel (niet per factuur); 100% nieuw en niet eerder gebruikt."},
            {"title": "Jaarplafond MIA", "body": "Max. €25 mln investeringsbedrag per belastingplichtige per jaar (aanzienlijk lager dan €153 mln bij EIA)."},
            {"title": "Fiscale Eenheid Vpb", "body": "Alle BV's binnen één fiscale eenheid tellen samen als één belastingplichtige met één €25 mln plafond."},
            {"title": "VOF & Maatschap", "body": "Toets altijd zowel het ondernemingsplafond als persoonlijke toerekening per vennoot of maat."},
            {"title": "KIA Stapeling", "body": "MIA (27/36/45%) + Vamil (75%) mogen vol worden gestapeld met de Kleinschaligheidsinvesteringsaftrek (KIA)."},
            {"title": "Voortbrengingskosten", "body": "Eigen bouwuren + materialen tellen mee bij activering; 3-mnd klok start na kwartaal van gemaakte kosten."},
            {"title": "31-12 Aanbetaling", "body": "Nog niet in gebruik op 31-12? Vamil is in dat boekjaar gemaximeerd tot het reeds betaalde voorschotbedrag."},
            {"title": "Samenloop-uitzondering", "body": "Nooit combineren met EIA op hetzelfde bedrijfsmiddel; wel losse gebouwinvesteringen vergelijken."}
        ]
    },
    {
        "id": 47,
        "code": "Module 47",
        "scheme": "MIA\\Vamil",
        "track": "Vamil, Drempels & RVO-Handhaving",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "RVO-Melding MIA\\Vamil: 3-Maanden Termijn, Verplichtingenbewijs & Afwijzingsgronden",
        "durationSec": 415,
        "durationLabel": "6:55",
        "estManualReadMin": 55,
        "teams": ["Alle teams", "Secretariaat", "Vastgoed", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Aanvraagportaal MIA\\Vamil 2026 & Uitvoeringsregeling MIA/Vamil",
        "legalBasis": "Art. 3.42a lid 7 Wet IB 2001 · eHerkenning eH3",
        "context": {
            "policyWhy": "Net als bij de EIA is het RVO-portaal voor MIA\\Vamil onverbiddelijk over de wettelijke aanmeldtermijn van drie maanden. Omdat veel klanten en leveranciers werken met getekende offertes, voorbehouden of raamcontracten, ontstaat in de praktijk vaak discussie op welk juridisch moment de investeringsverplichting precies is aangegaan. Een foutieve beoordeling van dat moment is de #1 reden voor een fatale te-laat-afwijzing.",
            "clientSignals": [
                "\"We hebben twee maanden geleden getekend onder financieringsvoorbehoud; dat telt toch nog niet?\" → Pas op! Een ontbindende voorwaarde (financiering/vergunning) schort de 3-maanden klok NIET op — een opschortende voorwaarde meestal wél!",
                "\"De vrachtwagen wordt pas over negen maanden geleverd, dus ik meld hem wel als hij op kenteken staat\" → Fataal! Altijd melden binnen 3 maanden na ondertekening kooporder!",
                "\"We hebben eerst EIA gemeld, maar MIA met 45% + Vamil blijkt veel voordeliger; kunnen we switchen?\" → Binnen 3 maanden? Alleen intrekken en opnieuw melden zolang nog geen definitieve verklaring of binnen strikte voorwaarden — wisselen na afgifte verklaring kan niet!",
                "\"De aanbetaling op de bouw is al gedaan maar het contract wordt nog getekend\" → Betalen zonder schriftelijk contract bewijst vaak dat er al mondeling/impliciet opdracht is gegeven; directe spoedmelding vereist!",
                "\"Onze accountant meldt het aan het einde van het jaar in de IB/Vpb-aangifte\" → Zonder RVO-verklaring (melding <3 mnd) weigert de inspecteur de aftrek integraal!",
                "\"Ik doe meerdere investeringen op verschillende data onder dezelfde code\" → Per unieke besteldatum start een eigen 3-maanden klok; niet wachten tot de laatste deelfactuur!"
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Ontbindend vs. Opschortend Voorbehoud",
                    "title": "Emissieloze halbouw (€1.400.000) getekend met omgevingsvergunning-voorbehoud",
                    "sector": "Logistiek Vastgoed (BREEAM / Milieulijst)",
                    "investment": "€1.400.000 aannemingsovereenkomst getekend 10 maart 2026 (ontbindend voorbehoud vergunning)",
                    "calculation": "Ontbindend voorbehoud betekent dat verplichting direct per 10 maart ontstaat → deadline RVO = 10 juni 2026",
                    "outcome": "Door direct in maart te melden i.p.v. wachten op vergunning in juli is >€190.000 netto MIA\\Vamil-voordeel gered."
                },
                {
                    "label": "Casus B · Voortbrengingskosten vs. Aanschafkosten Splitsen",
                    "title": "Zelf gebouwde sorteer- en waslijn voor bouwpuinrecycling (€450.000)",
                    "sector": "Circulaire Industrie",
                    "investment": "€300.000 gekochte brekers/zeven (besteld 15 jan) + €150.000 eigen montage/engineering Q1–Q2",
                    "calculation": "Aanschaf (€300k): melden vóór 15 april · Voortbrenging Q1/Q2: elk kwartaal <3 mnd na kwartaaleinde melden",
                    "outcome": "Volledige €450.000 veiliggesteld zonder verval van aanschafdeel door verkeerde kwartaalinterpretatie."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Ontbindende voorwaarde aanzien voor uitstel",
                    "risk": "Wachten tot het financierings- of vergunningsvoorbehoud verloopt terwijl het contract ontbindend was, leidt onherroepelijk tot afwijzing wegens termijnoverschrijding.",
                    "recovery": "Formuleer overeenkomsten bij voorkeur met een harde opschortende voorwaarde of meld veiligheidshalve binnen 3 maanden na de allereerste handtekening."
                },
                {
                    "rank": "#2",
                    "title": "Factuurdatum verwarren met opdrachtdatum bij MIA",
                    "risk": "Bij lange levertijden (9–14 maanden voor trucks of bouwmachines) zit er al snel een jaar tussen opdracht en factuur, waardoor RVO bij te late melding 0% verleent.",
                    "recovery": "Zet in je CRM-systeem bij elke ondertekende orderbevestiging onmiddellijk de RVO-vervaldatum (opdrachtdatum + 3 maanden minus 3 dagen) vast."
                },
                {
                    "rank": "#3",
                    "title": "Melding zonder eHerkenning eH3 of getekende machtiging",
                    "risk": "Op de laatste dag van de 3-maanden termijn blijken eH3-rechten of ketenmachtiging te ontbreken, waardoor de aanvraag pas een dag te laat binnenkomt.",
                    "recovery": "Activeer ketenmachtiging en eHerkenning niveau 3 al bij het allereerste adviescontact, nog vóórdat de opdracht aan de leverancier gaat."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Verplichtingsdatum vaststellen", "detail": "Check offerte, mailakkoord, aanbetaling en type voorbehoud (opschortend vs. ontbindend)."},
                {"step": "2. Keuze EIA vs. MIA definitief", "detail": "Kies vóór RVO-indiening definitief op code-niveau (beide aanvragen op zelfde middel is uitgesloten)."},
                {"step": "3. Mijn RVO indiening (eH3)", "detail": "Dien binnen 3 maanden in via formulier van het besteljaar, incl. juiste lettercode + eventuele kostenopgave."},
                {"step": "4. Dossieropbouw ontvangstbevestiging", "detail": "Bewaar RVO-ontvangstbevestiging, opdrachtorder en leveranciersspecificaties in SharePoint."}
            ],
            "nlBestPractice": "Controleer bij iedere klant die belt met 'we zijn bijna akkoord met de offerte' letterlijk de status van mailbevestigingen en aanbetalingen. In het Nederlandse recht is een per e-mail akkoord gegeven offerte al een rechtsgeldige verplichting die de 3-maanden MIA\\Vamil-klok direct laat lopen.",
            "stackingLinks": [
                {"label": "EIA 3-maanden termijn en voortbrengingskosten vergelijken", "relation": "Alternatief", "targetModuleId": 2},
                {"label": "RVO-portaal eHerkenning (eH3) & ketenmachtiging", "relation": "Combineren", "targetModuleId": 26},
                {"label": "Bezwaar & certificaat-deadlines (BREEAM / MDV) afhandelen", "relation": "Vervolgstap", "targetModuleId": 48}
            ]
        },
        "scenes": [
            {
                "title": "1. De Harde 3-Maanden Klok van MIA\\Vamil",
                "durationSec": 70,
                "citation": "Art. 3.42a lid 7 Wet IB 2001; RVO.nl/mia-vamil",
                "spokenText": "Welkom bij Module 47 over de melding bij RVO. Net als bij de EIA is de termijn van drie maanden bij MIA en Vamil volstrekt fataal. Zodra je klant een investeringsverplichting aangaat — of dat nu een getekende opdrachtbevestiging is, een akkoord per e-mail of een mondelinge toezegging met aanbetaling — start de klok. Eén dag te laat betekent nul euro belastingvoordeel.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Tijdslijn RVO-Melding MIA\\Vamil",
                    "subheading": "Welke datum telt wel en welke datum is fataal te laat",
                    "items": [
                        {"label": "Start klok", "value": "Besteldatum", "note": "Ondertekening koopcontract, offerte-akkoord of mailopdracht", "tone": "primary"},
                        {"label": "Fout uitgangspunt", "value": "Factuur / Levering", "note": "Bij 9 mnd levertijd ben je dan gegarandeerd te laat", "tone": "error"},
                        {"label": "Eigen bouw", "value": "+3 mnd/kwartaal", "note": "Voortbrengingskosten per kalenderkwartaal melden", "tone": "warning"}
                    ],
                    "callout": "Kies in Mijn RVO altijd het aangifteformulier van het kalenderjaar waarin is besteld."
                }
            },
            {
                "title": "2. Ontbindend vs. Opschortend Voorbehoud",
                "durationSec": 70,
                "citation": "Jurisprudentie Hoge Raad & RVO Handhaving MIA 2026",
                "spokenText": "Een echte klassieker in het vastgoed en bij zware machines is het voorbehoud in de koopovereenkomst. Staat er een ontbindende voorwaarde, bijvoorbeeld onder voorbehoud van financiering? Dan komt de verplichting direct op de tekeningsdatum tot stand en loopt je drie-maanden termijn onmiddellijk. Alleen een zuivere opschortende voorwaarde houdt de juridische verplichting echt tegen.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Juridische Voorbehouden & Klokwerking",
                    "subheading": "Het cruciale verschil bij aannemings- en koopcontracten",
                    "items": [
                        {"label": "Ontbindend voorbehoud", "value": "Klok LOOPT direct", "note": "Melden binnen 3 maanden ná dag van ondertekening", "tone": "error"},
                        {"label": "Opschortend voorbehoud", "value": "Klok start bij vervulling", "note": "Verplichting ontstaat pas zodra voorwaarde (bv. vergunning) valt", "tone": "success"},
                        {"label": "Twijfel over formulering", "value": "Direct melden!", "note": "Een vroege melding binnen 3 mnd na tekenen is altijd veilig", "tone": "primary"}
                    ],
                    "callout": "Bij twijfel altijd uitgaan van de allereerste datum van ondertekening."
                }
            },
            {
                "title": "3. Meerdere Bestellingen & Voortbrengingskosten",
                "durationSec": 70,
                "citation": "RVO Handleiding MIA\\Vamil §3.4",
                "spokenText": "Werkt je klant met deelleveringen of eigen voortbrengingskosten? Let scherp op het verschil! Koop je vijf losse componenten op vijf aparte besteldata om een recyclinglijn op te zetten, dan start voor iedere deelbestelling een eigen drie-maanden termijn. Voor intern gemaakte montage-uren of eigen constructies geldt wel het kwartaalsysteem van voortbrengingskosten.",
                "slide": {
                    "type": "signals",
                    "heading": "Deelopdrachten & Voortbrengingskosten",
                    "subheading": "Hoe adviseurs meerdere datums foutloos bewaken",
                    "items": [
                        {"label": "Meerdere orders", "value": "Per besteldatum", "note": "Wacht nooit tot de laatste machineonderdelen zijn besteld", "tone": "warning"},
                        {"label": "Eigen engineering/montage", "value": "Kwartaal + 3 mnd", "note": "Melden na elk kalenderkwartaal waarin uren gemaakt zijn", "tone": "primary"},
                        {"label": "Meerwerk tijdens bouw", "value": "Apart bijmelden", "note": "Binnen 3 mnd na opdracht van het meerwerk aanvullen", "tone": "success"}
                    ],
                    "callout": "Splits in complexe projecten aanschaforders en eigen voortbrengingsuren strikt per kwartaal."
                }
            },
            {
                "title": "4. Praktijkcasus: Vastgoedcontract & Recyclingslijn",
                "durationSec": 70,
                "citation": "Subvention Praktijkdossiers 2026",
                "spokenText": "Neem onze bouwcasus van één komma vier miljoen euro: de aannemingsovereenkomst werd getekend op tien maart onder ontbindend voorbehoud van vergunning. Door ondanks het voorbehoud al vóór tien juni te melden, stelde de adviseur honderdnegentigduizend euro voordeel veilig. Had de klant gewacht op de vergunning in juli, dan was de hele aanvraag onherroepelijk afgewezen.",
                "slide": {
                    "type": "case-math",
                    "heading": "Casus: €1,4M BREEAM-Hal met Voorbehoud",
                    "subheading": "Waarom vroeg melden een afwijzing van €190.000+ voorkwam",
                    "items": [
                        {"label": "Contractdatum", "value": "10 maart 2026", "note": "Getekend onder ontbindend vergunningvoorbehoud", "tone": "primary"},
                        {"label": "Deadline RVO", "value": "10 juni 2026", "note": "Exact 3 maanden na eerste handtekening", "tone": "error"},
                        {"label": "Veiliggesteld voordeel", "value": "> €190.000", "note": "Netto waarde MIA\\Vamil op gebouw + installaties", "tone": "success"}
                    ],
                    "callout": "Ga bij elk vastgoedcontract uit van de eerste ondertekeningsdatum, tenzij juridisch getoetst opschortend."
                }
            },
            {
                "title": "5. EIA vs. MIA Wisselverbod & eHerkenning eH3",
                "durationSec": 65,
                "citation": "RVO.nl/mia-vamil · Indienen met eH3",
                "spokenText": "Een andere valkuil betreft switchen tussen EIA en MIA. Heb je eenmaal een EIA- of MIA-verklaring of wil je halverwege ruilen op hetzelfde middel? Zodra de keuze vastligt en beoordeeld is, mag je niet meer wisselen. Zorg tenslotte dat eHerkenning niveau drie of een geldige ketenmachtiging ruim op tijd actief is, want RVO accepteert geen aanvragen per e-mail of post bij portastoringen.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top 3 Valkuilen bij RVO-Indiening",
                    "subheading": "De drie duurste indienfouten en hoe je ze voorblijft",
                    "items": [
                        {"label": "Valkuil #1", "value": "Ontbindend ≠ uitstel", "note": "Te laat wachten op vergunning of financiering", "tone": "error"},
                        {"label": "Valkuil #2", "value": "Geen eH3 gereed", "note": "Op dag 89 blijkt de machtiging nog 5 werkdagen te duren", "tone": "warning"},
                        {"label": "Valkuil #3", "value": "Te laat switchen", "note": "Na afgifte EIA-verklaring alsnog naar MIA willen", "tone": "error"}
                    ],
                    "callout": "Regel ketenmachtiging en codevergelijking direct tijdens de offertefase."
                }
            },
            {
                "title": "6. Vast Dossierprotocol & Bewijsbewaring",
                "durationSec": 70,
                "citation": "Subvention Kwaliteitsnorm MIA\\Vamil",
                "spokenText": "Werk bij Subvention altijd volgens ons vaste vier-stappenprotocol: check eerst exact alle mailtjes en contractdatums, kies definitief tussen EIA of MIA vóór indiening, dien digitaal in via het formulier van het besteljaar met eHerkenning drie, en archiveer het RVO-ontvangstbewijs samen met alle datasheets zeven jaar lang voor eventuele belastingcontroles.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Portaal- & Dossiercheck",
                    "subheading": "100% bewijsbare RVO-melding zonder discussie achteraf",
                    "items": [
                        {"label": "1. Verplichting checken", "value": "Mail + Contract", "note": "Eerste datum telt, check type voorbehoud", "tone": "primary"},
                        {"label": "2. Keuze bevriezen", "value": "EIA vs. MIA", "note": "Eerst doorrekenen, dan één loket kiezen", "tone": "warning"},
                        {"label": "3. eH3 & Archivering", "value": "7 jr bewaren", "note": "Ontvangstbewijs + technische datasheets in SharePoint", "tone": "success"}
                    ],
                    "callout": "Gebruik de eHerkenning-checklist (Module 26) direct bij klant-onboarding."
                }
            }
        ],
        "quiz": [
            {
                "question": "Een klant tekent op 10 maart 2026 een koopovereenkomst voor een BREEAM-bedrijfspand onder 'ontbindend voorbehoud van omgevingsvergunning'. De vergunning komt op 18 juli 2026 binnen. Wat was de uiterste MIA-melddatum bij RVO?",
                "options": [
                    "18 oktober 2026 (3 maanden na binnenkomst vergunning)",
                    "10 juni 2026 (3 maanden na ondertekening van de overeenkomst)",
                    "31 december 2026 (einde van het boekjaar)",
                    "Er geldt geen meldtermijn bij ontbindende voorwaarden"
                ],
                "correct": 1,
                "explanation": "Een ontbindend voorbehoud schort de verplichting niet op: de investeringsverplichting ontstaat direct op 10 maart, waardoor uiterlijk 10 juni 2026 gemeld moest worden.",
                "citation": "Jurisprudentie & RVO Handhaving MIA 2026"
            },
            {
                "question": "Wanneer begint de 3-maanden meldtermijn te lopen als een leverancier een offerte stuurt die de ondernemer per e-mail met 'Akkoord, graag bestellen' beantwoordt?",
                "options": [
                    "Op de datum van dat akkoord per e-mail (dat geldt als bindende verplichting)",
                    "Pas zodra het papieren contract met natte handtekening binnen is",
                    "Pas na levering en controle van de installatie",
                    "Op de datum van de eerste termijnfactuur"
                ],
                "correct": 0,
                "explanation": "Een schriftelijk akkoord per e-mail op een bindende offerte doet in Nederland de koopovereenkomst ontstaan en start dus direct de RVO-termijn van 3 maanden.",
                "citation": "RVO.nl/mia-vamil · Verplichtingendatum"
            },
            {
                "question": "Wat is het minimum eHerkenning-niveau dat nodig is voor een zakelijke MIA\\Vamil-melding via Mijn RVO?",
                "options": [
                    "DigiD",
                    "eHerkenning niveau 1 (eH1)",
                    "eHerkenning niveau 3 (eH3) of geldige ketenmachtiging aan Subvention",
                    "Een PDF per e-mail volstaat"
                ],
                "correct": 2,
                "explanation": "Voor het RVO-portaal MIA\\Vamil en EIA is minimaal eHerkenning niveau 3 (of een correct ingerichte ketenmachtiging) vereist.",
                "citation": "RVO Aanvraagportaal 2026"
            },
            {
                "question": "Een bedrijf bestelt een elektrische vrachtwagen op 18 december 2026 en meldt deze op 20 februari 2027 bij RVO. Welk aangifteformulier moet worden gebruikt?",
                "options": [
                    "Het MIA\\Vamil-formulier 2027, want de melding gebeurt in 2027",
                    "Het MIA\\Vamil-formulier 2026, want de bestelling vond plaats in 2026",
                    "Beide formulieren naar keuze van de klant",
                    "Wachten tot de levering in oktober 2027 en dan 2027 kiezen"
                ],
                "correct": 1,
                "explanation": "Altijd het formulier én de Milieulijst kiezen van het kalenderjaar waarin de investeringsverplichting is aangegaan (2026).",
                "citation": "RVO Milieulijst 2026"
            },
            {
                "question": "Hoe meld je eigen montage- en engineeringuren (voortbrengingskosten) voor een nieuwe circulaire sorteerlijn?",
                "options": [
                    "Binnen 3 maanden na einde van het project",
                    "Per kalenderkwartaal, binnen 3 maanden ná afloop van het kwartaal waarin die kosten zijn gemaakt",
                    "Alle uren wachten tot 31 december",
                    "Eigen uren komen nooit in aanmerking voor MIA\\Vamil"
                ],
                "correct": 1,
                "explanation": "Voor voortbrengingskosten geldt de wettelijke termijn van 3 maanden na afloop van ieder kalenderkwartaal waarin de kosten zijn gemaakt.",
                "citation": "Art. 3.42a Wet IB 2001"
            },
            {
                "question": "Waarom kan een geplande wissel van EIA naar MIA achteraf misgaan als de klant al een definitieve EIA-verklaring heeft ontvangen?",
                "options": [
                    "Omdat je op hetzelfde bedrijfsmiddel wettelijk vooraf moet kiezen en na vaststelling/verklaring niet vrij kunt wisselen",
                    "Alleen omdat het Vamil-budget dan al op is",
                    "Omdat MIA alleen voor particulieren is",
                    "Er zit een boete van €500 op wijzigen, verder mag het onbeperkt"
                ],
                "correct": 0,
                "explanation": "EIA en MIA sluiten elkaar uit voor hetzelfde bedrijfsmiddel; zodra de ene route definitief is gekozen en verklaard, staat de keuze fiscaal vast.",
                "citation": "Belastingdienst & RVO Samenloop EIA/MIA"
            }
        ],
        "onePager": [
            {"title": "3-Maanden Meldklok", "body": "Binnen 3 maanden na datum koopovereenkomst/opdracht; voor voortbrengingskosten 3 maanden na kwartaaleinde."},
            {"title": "Voorbehouden Check", "body": "Ontbindend voorbehoud = klok loopt direct! Alleen zuiver opschortende voorwaarde stelt verplichting uit."},
            {"title": "Akkoord per E-mail", "body": "Een schriftelijke orderbevestiging per e-mail telt juridisch direct als besteldatum voor RVO."},
            {"title": "Formulier van Besteljaar", "body": "Besteld in dec 2026, gemeld in feb 2027? Altijd formulier & Milieulijst 2026 gebruiken."},
            {"title": "eHerkenning eH3", "body": "Regel eH3 of ketenmachtiging vóór ondertekening om dag-89 portaalstress te voorkomen."},
            {"title": "Meerdere Orders", "body": "Bij gescheiden aankopen start voor elke unieke besteldatum een aparte 3-maanden termijn."},
            {"title": "Niet Wisselen Achteraf", "body": "Vergelijk EIA en MIA\\Vamil vooraf; na definitieve RVO-verklaring is switchen onmogelijk."},
            {"title": "CRM Alerting", "body": "Zet in CRM automatisch een waarschuwing op week 6 en week 10 ná opdrachtbevestiging."}
        ]
    },
    {
        "id": 48,
        "code": "Module 48",
        "scheme": "MIA\\Vamil",
        "track": "Vamil, Drempels & RVO-Handhaving",
        "level": "Specialist",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Bezwaar, Nacalculatie, Certificaat-Deadlines (BREEAM/MDV) & Fiscale Verwerking",
        "durationSec": 430,
        "durationLabel": "7:10",
        "estManualReadMin": 65,
        "teams": ["Vastgoed", "Agrarisch", "Industrie", "Secretariaat", "Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Controles MIA\\Vamil 2026 & Awb Bezwaarprocedure",
        "legalBasis": "Art. 3.42a Wet IB 2001 · Awb Bezwaar 6 weken · Stcrt. Milieulijst 2026",
        "context": {
            "policyWhy": "Het ontvangen van een initiële MIA\\Vamil-verklaring is bij gecertificeerde vastgoed- en stalprojecten nog geen garantie op definitief behoud. RVO en Belastingdienst controleren achteraf of ontwerpcertificaten (zoals BREEAM-NL, GPR of Maatlat Duurzame Veehouderij [MDV]) daadwerkelijk zijn omgezet in een definitief oplevercertificaat binnen de gestelde termijn. Daarnaast vereisen kostenoverschrijdingen, minderwerk en afwijzingen een snelle, formele respons binnen strikte Awb-termijnen.",
            "clientSignals": [
                "\"We hebben de BREEAM-ontwerpverklaring gehaald, maar door bezuiniging valt het oplevercertificaat straks lager uit\" → Alarm! Zonder definitief certificaat op vereiste score trekt RVO de volledige MIA\\Vamil-verklaring in!",
                "\"RVO heeft de aanvraag afgewezen of wil slechts 50% van de kosten accepteren; we kijken volgende maand wel\" → Fataal! De wettelijke Awb-bezwaartermijn is slechts 6 weken na dagtekening beschikking!",
                "\"De stalbouw werd €80.000 duurder door meerwerk tijdens de bouw\" → Meld meerwerk dat pas ná de hoofdaanvraag wordt opgedragen tijdig via een aanvullende melding binnen 3 maanden!",
                "\"Onze klant verkoopt het bedrijfspand of de elektrische vrachtwagen na 3,5 jaar door\" → Let op de desinvesteringsbijtelling binnen 5 jaar na het begin van het investeringsjaar!",
                "\"De accountant heeft alleen de Vamil geboekt en niet de MIA in de aangifte Vpb\" → Check jaarlijks of het RVO-verklaringnummer én zowel MIA als Vamil goed in het aangiftepakket zijn verwerkt.",
                "\"Het oplevercertificaat loopt door netcongestie vier maanden vertraging op\" → Vraag vooraf uitstel/afstemming bij RVO aan en documenteer aantoonbare overmacht!"
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Certificaat-deadline bij BREEAM-utiliteitsbouw",
                    "title": "Distributiecentrum (€3.200.000 onder BREEAM-NL Excellent)",
                    "sector": "Vastgoed & Logistiek",
                    "investment": "€3.200.000 (code F 6116 / duurzaam bedrijfsgebouw)",
                    "calculation": "Voorwaardelijke verklaring afgegeven o.b.v. ontwerpcertificaat → oplevercertificaat moet tijdig in mijn.rvo worden geüpload",
                    "outcome": "Door strakke mijlpaalbewaking op as-built bewijs werd ~€380.000 netto MIA\\Vamil-voordeel definitief behouden."
                },
                {
                    "label": "Casus B · Bezwaar na Gedeeltelijke Afwijzing Recyclingsinstallatie",
                    "title": "Afgewezen randapparatuur (€110.000) bij MIA-melding €550.000",
                    "sector": "Industrie / Recycling",
                    "investment": "€550.000 totale sorteermachine incl. stofafzuiging & transportbanden (€110.000)",
                    "calculation": "Bezwaarschrift <6 weken met functioneel-technisch schema dat ondeelbaarheid aantoont",
                    "outcome": "RVO herziet de beslissing en kent alsnog 36% MIA (€39.600 aftrek) toe over de €110.000 aanbouwdelen."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Geen oplevercertificaat (BREEAM/GPR/MDV) tijdig aanleveren",
                    "risk": "Als het verplichte oplevercertificaat ontbreekt of niet voldoet aan de minimumeis, wordt de gehele MIA\\Vamil-verklaring met terugwerkende kracht ingetrokken.",
                    "recovery": "Koppel de betaling van de laatste bouwtermijn contractueel aan de aanlevering van het definitieve oplevercertificaat en monitor het RVO-uploadportaal."
                },
                {
                    "rank": "#2",
                    "title": "6-weken Awb-bezwaartermijn laten verlopen",
                    "risk": "Een te laat bezwaar wordt niet-ontvankelijk verklaard, zelfs als RVO inhoudelijk een aantoonbare beoordelingsfout heeft gemaakt.",
                    "recovery": "Stuur bij krappe tijd binnen 6 weken direct een pro-forma bezwaarschrift en vraag 4 weken voor aanvulling van de technische onderbouwing."
                },
                {
                    "rank": "#3",
                    "title": "Desinvesteringsbijtelling vergeten bij verkoop < 5 jaar",
                    "risk": "Verkoop of verhuur aan een ander binnen 5 jaar na het begin van het investeringsjaar triggert een fiscale desinvesteringsbijtelling in de winst.",
                    "recovery": "Raadpleeg vóór overdracht of sale-and-leaseback altijd een fiscalist om de 5-jaarsperiode exact af te wachten of mee te prijzen."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Verklaringscontrole", "detail": "Check direct de RVO-verklaring: welk bedrag goedgekeurd, welke voorwaarden en welke certificaatdeadline geldt?"},
                {"step": "2. Mijlpaalbewaking certificaat", "detail": "Agendeer BREEAM-, GPR- of MDV-oplevercertificaat ruim vóór vervaldatum en bewaak as-built kwaliteit."},
                {"step": "3. Bezwaar / Meerwerk afhandelen", "detail": "Reageer bij gedeeltelijke afwijzing <6 weken (pro-forma indien nodig) en meld nieuw meerwerk <3 maanden."},
                {"step": "4. Afstemming accountant", "detail": "Lever het definitieve RVO-verklaringnummer + bedragenoverzicht aan voor Vpb/IB-aangifte én controleer 5-jaarstermijn."}
            ],
            "nlBestPractice": "Stuur na iedere ontvangen MIA\\Vamil-verklaring een korte overdrachtsmail naar zowel de klant als zijn accountant met daarin: (1) het RVO-kenmerk, (2) het exacte aangiftetijdvak voor MIA en Vamil, (3) de harde deadline voor het oplevercertificaat en (4) de 5-jaars desinvesteringsgrens.",
            "stackingLinks": [
                {"label": "Hoe de 3-maanden termijn en voorbehouden werken", "relation": "Alternatief", "targetModuleId": 47},
                {"label": "BREEAM / Circulaire utiliteitsbouw versus EIA 210000", "relation": "Vervolgstap", "targetModuleId": 35},
                {"label": "RVO-vragenbrieven & bezwaar binnen EIA vergelijken", "relation": "Combineren", "targetModuleId": 29}
            ]
        },
        "scenes": [
            {
                "title": "1. Waarom de RVO-Verklaring Niet het Eindpunt Is",
                "durationSec": 70,
                "citation": "RVO Milieulijst 2026 §4 · Verklaring & Nazorg",
                "spokenText": "Welkom bij Module 48, de specialistmodule over nazorg, certificaten en bezwaar bij MIA en Vamil. Veel bedrijven denken dat het dossier rond is zodra de RVO-verklaring binnenkomt. Maar zeker bij BREEAM-gebouwen, GPR-projecten of MDV-stallen geeft RVO eerst een voorwaardelijke verklaring af. Zonder tijdig definitief oplevercertificaat wordt het volledige belastingvoordeel alsnog teruggedraaid.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Kritieke Termijnen na Melding (Nazorgfase)",
                    "subheading": "Wat na het verkrijgen van de MIA\\Vamil-verklaring fout kan gaan",
                    "items": [
                        {"label": "Awb-bezwaar", "value": "6 weken", "note": "Harde termijn na dagtekening afwijzingsbeschikking", "tone": "error"},
                        {"label": "Certificaat-upload", "value": "Contractueel", "note": "BREEAM / GPR / MDV-oplevercertificaat tijdig naar RVO", "tone": "warning"},
                        {"label": "Desinvesteringsgrens", "value": "5 jaar", "note": "Gerekend vanaf 1 januari van het investeringsjaar", "tone": "primary"}
                    ],
                    "callout": "Behandel elke afgegeven verklaring als start van de nazorg- en dossierfase."
                }
            },
            {
                "title": "2. Certificaat-Deadlines: BREEAM, GPR & MDV Bewaken",
                "durationSec": 75,
                "citation": "Milieulijst 2026 Codes F 6115–6120 & MDV",
                "spokenText": "Bij een BREEAM-NL gebouw of MDV-stal bewaak je drie mijlpalen: eerst het ontwerpcertificaat, vervolgens tijdens de bouw eventuele bezuinigingswijzigingen die punten kosten, en tenslotte het definitieve oplevercertificaat bij RVO. Loopt de certificering vertraging op door netcongestie of wachttijd bij de assessor, vraag dan altijd ruim vóór de vervaldatum gemotiveerd uitstel aan bij RVO.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Certificaatbewaking Gebouwen & Stallen",
                    "subheading": "Zo voorkom je intrekking achteraf bij gecertificeerde projecten",
                    "items": [
                        {"label": "Ontwerp vs. Oplevering", "value": "As-built gelijk", "note": "Bezuiniging tijdens bouw mag score niet onder drempel duwen", "tone": "error"},
                        {"label": "Uitstel bij vertraging", "value": "Vooraf vragen", "note": "Onderbouw vertraagde oplevering of netaansluiting bij RVO", "tone": "warning"},
                        {"label": "Aannemersprikkel", "value": "Termijn koppelen", "note": "Koppel laatste bouwtermijn aan oplevering certificaat", "tone": "success"}
                    ],
                    "callout": "Laat nooit de eindfactuur betalen voordat de BREEAM/GPR/MDV-beoordelaar definitief goedkeurt."
                }
            },
            {
                "title": "3. Bezwaar & Vragenbrieven: Pro-Forma Strategie",
                "durationSec": 70,
                "citation": "Algemene wet bestuursrecht (Awb) art. 6:7",
                "spokenText": "Krijgt een klant onverwacht een afwijzing of slechts een deelverklaring omdat RVO transportbanden of randapparatuur niet meerekent? Schrijf binnen zes weken direct een pro-forma bezwaarschrift om de termijn te redden. Daarna vraag je vier weken uitstel aan om met een technisch proces-schema aan te tonen dat de componenten onlosmakelijk bij de hoofdinstallatie horen.",
                "slide": {
                    "type": "signals",
                    "heading": "Bezwaar- en Vragenbrief Aanpak",
                    "subheading": "Snelle redding bij afwijzing of gedeeltelijke korting",
                    "items": [
                        {"label": "Pro-forma bezwaar", "value": "< 6 weken", "note": "Redt direct de wettelijke Awb-termijn zonder haastfouten", "tone": "primary"},
                        {"label": "Technisch bewijs", "value": "P&ID / Schema", "note": "Toon functionele ondeelbaarheid met hoofdmachine aan", "tone": "success"},
                        {"label": "Meerwerk melden", "value": "Apport < 3 mnd", "note": "Nieuwe extra opdrachten altijd als aparte melding indienen", "tone": "warning"}
                    ],
                    "callout": "Eén goed onderbouwd bezwaar wint bij randapparatuur geregeld tienduizenden euro's terug."
                }
            },
            {
                "title": "4. Praktijkcasus: BREEAM & Gedeeltelijke Afwijzing",
                "durationSec": 75,
                "citation": "Subvention Dossierpraktijk 2026",
                "spokenText": "Kijk naar twee echte cases. Bij een nieuw distributiecentrum van drie komma twee miljoen euro zorgde strakke mijlpaalbewaking op het as-built BREEAM-certificaat ervoor dat driehonderdtachtigduizend euro netto voordeel behouden bleef. En in een recyclingcase won een tijdig bezwaarschrift met proces-schema zesendertig procent MIA terug op honderdtienduizend euro aan afgekeurde randapparatuur.",
                "slide": {
                    "type": "case-math",
                    "heading": "Casussen: Certificaat & Bezwaarschrift",
                    "subheading": "Hoe specialistische nazorg direct honderdduizenden euro's redt",
                    "items": [
                        {"label": "BREEAM-hal €3,2M", "value": "~€380.000", "note": "Behouden door tijdige upload definitief oplevercertificaat", "tone": "success"},
                        {"label": "Bezwaar €110k randapp.", "value": "€39.600 aftrek", "note": "Alsnog 36% MIA toegekend via P&ID-schema binnen 6 wkn", "tone": "primary"},
                        {"label": "Meerwerk tijdens bouw", "value": "Apart < 3 mnd", "note": "Extra milieu-opdrachten apart bij RVO aangemeld", "tone": "warning"}
                    ],
                    "callout": "Nazorg en technisch bezwaar zijn minstens zo winstgevend als de eerste aanvraag."
                }
            },
            {
                "title": "5. Fiscale Verwerking & 5-Jaars Desinvestering",
                "durationSec": 70,
                "citation": "Art. 3.47 Wet IB 2001 · Desinvesteringsbijtelling",
                "spokenText": "Tot slot de fiscale verwerking richting de accountant en Belastingdienst in de aangifte Vpb of inkomstenbelasting. Let bij verkoop of een sale-and-leaseback binnen vijf jaar ná één januari van het investeringsjaar scherp op de fiscale desinvesteringsbijtelling. Een evenredig deel van de oorspronkelijk genoten MIA wordt dan via de winst teruggenomen, tenzij de overdracht precies na het vijfde jaar plaatsvindt.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top 3 Valkuilen in de Nazorgfase",
                    "subheading": "Wat de meeste adviezen na een RVO-verklaring laten liggen",
                    "items": [
                        {"label": "Valkuil #1", "value": "Certificaat te laat", "note": "Verklaring wordt volledig ingetrokken bij missen score", "tone": "error"},
                        {"label": "Valkuil #2", "value": "6 wkn verlopen", "note": "Te laat bezwaar wordt niet-ontvankelijk verklaard", "tone": "error"},
                        {"label": "Valkuil #3", "value": "Verkoop < 5 jaar", "note": "Desinvesteringsbijtelling en foutieve Vpb-verwerking", "tone": "warning"}
                    ],
                    "callout": "Check bij herstructurering of verkoop altijd eerst de 5-jaars MIA\\Vamil-historie."
                }
            },
            {
                "title": "6. Sluitstuk voor Accountant & SharePoint",
                "durationSec": 70,
                "citation": "Subvention Overdrachtsprotocol",
                "spokenText": "Sluit elk traject professioneel af met onze vier vaste stappen: controleer direct alle voorwaarden op de verklaring, zet certificaatdeadlines zoals BREEAM en MDV scherp vast in de agenda, handel meerwerk en eventueel Awb-bezwaar binnen de harde termijnen af en stuur een heldere overdrachtsmail naar de accountant met het RVO-nummer. Zo vormt het dossier een waterdichte basis voor zeven jaar.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Nazorg & Accountant-Overdracht",
                    "subheading": "Van definitieve verklaring tot veilige fiscale aangifte",
                    "items": [
                        {"label": "1. Verklaringcheck", "value": "Voorwaarden", "note": "Controleer bedrag, code en verplichte vervolgstukken", "tone": "primary"},
                        {"label": "2. Certificaatalert", "value": "Mijlpalen", "note": "Agendeer BREEAM/GPR/MDV en vraag tijdig uitstel bij vertraging", "tone": "warning"},
                        {"label": "3. Accountant & 5-jr", "value": "Vpb / IB klaar", "note": "RVO-kenmerk overdragen + 5-jaars verkoopblokkade markeren", "tone": "success"}
                    ],
                    "callout": "Een strakke overdracht voorkomt vergeten aftrekposten in de definitieve Vpb-aangifte."
                }
            }
        ],
        "quiz": [
            {
                "question": "Hoe lang is de wettelijke bezwaartermijn nadat RVO een MIA\\Vamil-aanvraag (gedeeltelijk) afwijst?",
                "options": [
                    "14 dagen na ontvangst e-mail",
                    "6 weken na de dagtekening van de beschikking",
                    "3 maanden na de besteldatum",
                    "Tot het indienen van de Vpb-aangifte"
                ],
                "correct": 1,
                "explanation": "Op grond van de Algemene wet bestuursrecht (Awb) bedraagt de bezwaartermijn exact 6 weken vanaf de dagtekening van de RVO-beschikking.",
                "citation": "Art. 6:7 Awb · RVO Beschikking"
            },
            {
                "question": "Wat gebeurt er als een vastgoedklant een MIA\\Vamil-verklaring kreeg o.b.v. een BREEAM-ontwerpcertificaat, maar door bezuinigingen haalt het gebouw uiteindelijk geen definitief oplevercertificaat?",
                "options": [
                    "De klant krijgt alsnog de helft van de MIA",
                    "RVO trekt de MIA\\Vamil-verklaring in en de Belastingdienst corrigeert de genoten aftrek en Vamil",
                    "Alleen Vamil vervalt, MIA blijft behouden",
                    "De klant mag gratis overstappen naar EIA 210000"
                ],
                "correct": 1,
                "explanation": "Het definitieve oplevercertificaat is een harde ontbindende/bevestigende voorwaarde; zonder vereiste eindscore wordt de verklaring ingetrokken.",
                "citation": "RVO Milieulijst 2026 Gebouwen"
            },
            {
                "question": "Een bedrijf kocht in mei 2026 een elektrische graafmachine met 45% MIA en wil deze in juli 2029 (na 3 jaar en 2 maanden) verkopen. Wat is het fiscale gevolg?",
                "options": [
                    "Geen gevolg, want de machine is ouder dan 3 jaar",
                    "Desinvesteringsbijtelling (winstbijtelling), omdat verkoop binnen 5 jaar na het begin van het kalenderjaar van investering plaatsvindt",
                    "Alleen terugbetaling van Vamil-rente",
                    "De koper neemt automatisch de MIA-claim over"
                ],
                "correct": 1,
                "explanation": "Bij vervreemding binnen 5 jaar na het begin van het kalenderjaar van investeren (hier 1 jan 2026 t/m 31 dec 2030) treedt een fiscale desinvesteringsbijtelling op.",
                "citation": "Art. 3.47 Wet IB 2001"
            },
            {
                "question": "Wat is de beste aanpak als je merkt dat het definitieve BREEAM- of MDV-oplevercertificaat door een vertraagde netaansluiting 3 maanden later komt dan gepland?",
                "options": [
                    "Afwachten tot RVO zelf vragen stelt",
                    "Vóór het verstrijken van de termijn gemotiveerd uitstel aanvragen bij RVO met onderbouwing van de overmacht",
                    "Een eigen ondertekende brief van de aannemer uploaden als vervanging",
                    "De melding intrekken"
                ],
                "correct": 1,
                "explanation": "Vroegtijdig gemotiveerd uitstel aanvragen vóórdat de termijn afloopt voorkomt automatische intrekking van de voorwaardelijke verklaring.",
                "citation": "RVO Uitvoeringspraktijk MIA\\Vamil 2026"
            },
            {
                "question": "Tijdens de bouw van een recyclinginstallatie geeft de klant een extra opdracht voor een verbeterde stofafzuiging van €45.000. Hoe meld je dat?",
                "options": [
                    "Binnen 3 maanden ná de opdrachtdatum van het meerwerk als aanvullende/nieuwe melding in Mijn RVO",
                    "Wachten tot na oplevering en dan de eindfactuur mailen",
                    "Het mag nooit gemeld worden als meerwerk",
                    "Alleen verwerken in de Vpb-aangifte zonder RVO"
                ],
                "correct": 0,
                "explanation": "Aanvullende investeringen/meerwerk vormen een nieuwe verplichting waarvoor opnieuw de 3-maanden meldingstermijn geldt.",
                "citation": "RVO Handleiding MIA\\Vamil 2026"
            },
            {
                "question": "Waarom is een pro-forma bezwaarschrift nuttig binnen 6 weken na een (gedeeltelijke) afwijzing?",
                "options": [
                    "Het verlengt de 3-maanden meldtermijn automatisch naar 1 jaar",
                    "Het stelt de 6-weken bezwaartermijn veilig zodat er tijd ontstaat voor een grondig technisch P&ID-schema als onderbouwing",
                    "Het dwingt de Belastingdienst tot voorschotbetaling",
                    "Het voorkomt elke desinvesteringsbijtelling"
                ],
                "correct": 1,
                "explanation": "Met een pro-forma bezwaarschrift voorkom je niet-ontvankelijkheid wegens termijnoverschrijding en krijg je gelegenheid om technische bewijsstukken aan te vullen.",
                "citation": "Algemene wet bestuursrecht"
            }
        ],
        "onePager": [
            {"title": "6-Weken Awb-Bezwaar", "body": "Harde bezwaartermijn vanaf dagtekening beschikking; bij tijdgebrek direct pro-forma indienen."},
            {"title": "BREEAM / GPR / MDV", "body": "Voorwaardelijke verklaring eist definitief oplevercertificaat; bij bezuiniging of vertraging tijdig schakelen."},
            {"title": "5-Jaars Desinvestering", "body": "Verkoop of verhuur binnen 5 jaar na 1 jan van het besteljaar veroorzaakt desinvesteringsbijtelling."},
            {"title": "Meerwerk < 3 Maanden", "body": "Nieuwe meerwerkopdrachten tijdig apart melden in Mijn RVO vanaf de nieuwe opdrachtdatum."},
            {"title": "Technisch Bewijs (P&ID)", "body": "Onderbouw randapparatuur met proces-schema's die functionele ondeelbaarheid met hoofdmachine tonen."},
            {"title": "Uitstel Aanvragen", "body": "Dreigt vertraging bij oplevering of netaansluiting? Vraag gemotiveerd uitstel aan vóór de deadline."},
            {"title": "Overdracht Accountant", "body": "Stuur RVO-kenmerk, MIA-schijf (27/36/45%) en Vamil-keuze actief door voor verwerking in Vpb/IB."},
            {"title": "7 Jaar Bewaarplicht", "body": "Bewaar opdrachtorders, datasheets, certificaten en verklaringen minimaal 7 jaar voor fiscus en RVO."}
        ]
    }
])

"""Subvention Academy — Curriculum Pack 6: DEI+ (Modules 81–94)."""

MODULES = []

MODULES.extend([
    {
        "id": 81,
        "code": "Module 81",
        "scheme": "DEI+",
        "track": "DEI+ Piloten, Thema's & CE-Keten",
        "level": "Basis",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst / Themabudget",
        "title": "DEI+ 2026 Basis: Pilots (TRL 6–7) vs. Demonstraties (TRL 7–8), 25–80% Steun & Plafonds (€25 mln / €30 mln)",
        "durationSec": 430,
        "durationLabel": "7:10",
        "estManualReadMin": 55,
        "teams": ["Alle teams", "Industrie", "Vastgoed", "Agrarisch", "IT"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Handleiding Demonstratie Energie- en Klimaatinnovatie 2026 (DEI+, juni 2026), H1 & H4; RVO.nl/dei",
        "legalBasis": "Regeling nationale EZ-, LVVN- en KGG-subsidies § 4.2.10; Verordening (EU) nr. 651/2014 (AGVV)",
        "context": {
            "policyWhy": (
                "Veel klimaattechnologieën stranden in de zogenoemde 'Valley of Death' tussen laboratoriumsucces en "
                "commerciële marktuitrol. De DEI+ (Demonstratie Energie- en Klimaatinnovatie) overbrugt dat gat met directe "
                "cash-subsidie voor pilot- en demonstratieprojecten die binnen tien jaar substantieel bijdragen aan de "
                "Nederlandse klimaatdoelen en CO₂-reductie."
            ),
            "clientSignals": [
                "\"Ons prototype werkt in het lab of op kleine schaal, nu willen we voor het eerst in de praktijk testen\" → DEI+ Pilotproject (TRL 6–7) onderzoeken!",
                "\"Deze duurzame installatie draait al in het buitenland, maar wij passen hem als eerste in Nederland toe\" → Classic DEI+ Demonstratieproject (TRL 7–8).",
                "\"We hebben de offerte al getekend, kunnen we alsnog DEI+ aanvragen?\" → Direct alarm: verplichtingen vóór indiening zijn bij DEI+ 100% fataal.",
                "\"Het gaat om een bewezen warmtepomp of standaard LED-project met 6 jaar terugverdientijd\" → Geen innovatiegraad voor DEI+, schakel door naar VEKI of EIA.",
                "\"Hoeveel procent krijgen we en wat is het maximum?\" → Reken met 25% tot 80% steun, tot €25 mln voor een pilot en €30 mln voor een demo.",
                "\"Onze bouwplanning duurt drie jaar en start pas over vier maanden\" → Past ruim: start binnen 6 maanden na beschikking, max. 4 jaar looptijd."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Pilotproject (TRL 6 → 7)",
                    "title": "Pilot membraan-elektrolyser voor groene proceswarmte in Zuid-Holland",
                    "sector": "Industrie (klein MKB + TO2-kennisinstelling)",
                    "investment": "€1.400.000 subsidiabele pilotkosten (€900k afschrijving/materialen + €500k eigen R&D-uren à €80/uur; waarvan €300k bij kennisinstelling)",
                    "calculation": "MKB (€1,1 mln × 60% = €660k incl. +15% samenwerkingsbonus) + kennisinstelling (€300k × 80% niet-economisch = €240k)",
                    "outcome": "€900.000 directe cash-subsidie (~64,3% gewogen) voor 36 maanden praktijkvalidatie op industrieterrein."
                },
                {
                    "label": "Casus B — Demonstratieproject (TRL 7 → 8)",
                    "title": "Eerste Nederlandse demonstratie van industriële 160°C-stoomwarmtepomp",
                    "sector": "Voedingsmiddelenindustrie (Middelgroot bedrijf)",
                    "investment": "€3.200.000 totale investering versus €1.200.000 fossiele referentie-ketel = €2.000.000 meerkosten",
                    "calculation": "Basispercentage 35% + 10% middelgroot-MKB opslag = 45% over €2.000.000 meerkosten (art. 36/38 AGVV)",
                    "outcome": "€900.000 cash-subsidie (plus aanvullend EIA-voordeel op resterend eigen aandeel) binnen 4 jaar gerealiseerd."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Valkuil #1",
                    "title": "Onomkeerbare verplichting aangaan vóór indiening",
                    "risk": "Getekende offerte, aanbetaling of bestelling vóór de RVO-indieningsdatum vernietigt het verplichte stimulerend effect en leidt tot 100% afwijzing.",
                    "recovery": "Werk vóór indiening uitsluitend met een vrijblijvende offerte of intentieverklaring met expliciete ontbindende voorwaarde bij afwijzing DEI+."
                },
                {
                    "rank": "Valkuil #2",
                    "title": "Pilot en Demonstratie verwarren bij de apparatuurkosten",
                    "risk": "In een pilotproject (art. 25 AGVV) mag je géén volledige aanschafwaarde van herbruikbare machines opvoeren, alleen de afschrijving tijdens de looptijd.",
                    "recovery": "Toets vóór indiening of het project als pilot of eerste commerciële demonstratie kwalificeert en boek bij pilots correct de afschrijvingslast."
                },
                {
                    "rank": "Valkuil #3",
                    "title": "Te hoge of te lage TRL kiezen zonder benchmark",
                    "risk": "Lab-onderzoek (TRL 3–4) wordt afgewezen als te fundamenteel, terwijl marktrijpe techniek (TRL 9) sneuvelt op gebrek aan Nederlandse/internationale nieuwigheid.",
                    "recovery": "Onderbouw expliciet de TRL-sprong: internationale stand der techniek bij een pilot (TRL 6–7) en Nederlandse stand bij een demonstratie (TRL 7–8)."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 — Check Startverbod & TRL-Positie",
                    "detail": "Verifieer vóór elke offerte-ondertekening dat er nog geen verplichtingen lopen en bepaal of de techniek op TRL 6–7 (pilot) of TRL 7–8 (demo) zit."
                },
                {
                    "step": "Stap 2 — Selecteer Themaloket & Budgetruimte",
                    "detail": "Kies het juiste 2026-themaloket (Energie & Klimaat, Gebouwde Omgeving, Circulair, Waterstof of Biobased) en check live of er budget beschikbaar is."
                },
                {
                    "step": "Stap 3 — Projectidee Toetsen bij RVO",
                    "detail": "Dien uiterlijk 4 weken vóór geplande indiening het vrijblijvende RVO Projectidee-formulier in om thema, innovatiegraad en CO₂-logica vooraf te valideren."
                },
                {
                    "step": "Stap 4 — Dossier Indienen via eLoket",
                    "detail": "Bundel Projectplan, Excel-begroting, CO₂-berekening, OIM-verklaringen met organogram en machtigingen vóór sluiting of uitputting."
                }
            ],
            "nlBestPractice": (
                "Positioneer een DEI+-aanvraag altijd vanuit het verplichte startverbod en de twee kernankers: "
                "technische innovatiegraad (internationaal voor pilots, Nederlands voor demo's) én een realistische "
                "10-jaars CO₂-reductiebusinesscase met directe doorrekening naar marktuitrol."
            ),
            "stackingLinks": [
                {"label": "Techniek al marktrijp (TRL 8–9) in industrie? Schakel naar VEKI", "relation": "Alternatief", "targetModuleId": 67},
                {"label": "Eerst nog MKB R&D nodig op TRL 4–7? Start met MIT R&D", "relation": "Alternatief", "targetModuleId": 105},
                {"label": "Verdiep de staatssteunregels: AGVV art. 25 vs. 36/41/47", "relation": "Vervolgstap", "targetModuleId": 86}
            ]
        },
        "scenes": [
            {
                "title": "1. Waarom DEI+ Bestaat: De Brug in TRL 6–8",
                "durationSec": 70,
                "citation": "Handleiding DEI+ 2026, §1.1",
                "spokenText": (
                    "Welkom bij de basismodule over de DEI+, voluit de Demonstratie Energie- en Klimaatinnovatie. "
                    "Veel Nederlandse ondernemers hebben een veelbelovende klimaatinnovatie die het laboratorium al is "
                    "ontgroeid, maar voor investeerders nog te risicovol is voor grootschalige commerciële uitrol. "
                    "Juist in die technologische tussenfase, ruwweg tussen TRL zes en acht, biedt DEI+ directe "
                    "cash-subsidie om de technische én financiële kinderziektes in de praktijk op te lossen."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "DEI+ 2026 in één oogopslag",
                    "subheading": "Directe cash-subsidie voor energie- en klimaatinnovaties in de praktijk",
                    "items": [
                        {"label": "TRL-domein", "value": "TRL 6 – 8", "note": "Pilots (6–7) en Demonstraties (7–8)", "tone": "primary"},
                        {"label": "Steunpercentage", "value": "25% – 80%", "note": "Afhankelijk van type, MKB & samenwerking", "tone": "success"},
                        {"label": "Max. Pilot / Demo", "value": "€25M / €30M", "note": "Uitzondering Gebouwde Omgeving: €1 mln", "tone": "primary"},
                        {"label": "Projectlooptijd", "value": "Max. 4 jaar", "note": "Start binnen 6 maanden na beschikking", "tone": "neutral"}
                    ],
                    "callout": "DEI+ financiert géén fundamenteel labonderzoek (TRL 1–4) en géén standaard marktrijpe investering (TRL 9)."
                }
            },
            {
                "title": "2. Pilotproject vs. Demonstratieproject",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §1.1 & §3.1",
                "spokenText": (
                    "Als adviseur moet je vanaf dag één scherp kiezen tussen een pilotproject en een demonstratieproject. "
                    "Bij een pilot test de ondernemer een geheel nieuwe techniek op pilotschaal in een representatieve "
                    "omgeving; daarbij toetst RVO de innovatiegraad aan de internationale stand van de technologie. "
                    "Bij een demonstratieproject wordt een techniek op commerciële schaal voor het eerst in Nederland "
                    "toegepast; dan geldt de Nederlandse stand der techniek als maatstaf."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Kernverschil: Pilot vs. Demonstratie",
                    "subheading": "Twee verschillende sporen met eigen nieuwigheids- en kosteneisen",
                    "items": [
                        {"label": "Pilotproject (TRL 6–7)", "value": "Internationale stand", "note": "Techniek is wereldwijd nog niet bewezen; gericht op testen & valideren", "tone": "primary"},
                        {"label": "Pilot-apparatuur", "value": "Alleen afschrijving", "note": "Uitsluitend afschrijvingskosten tijdens projectduur zijn subsidiabel (tenzij nul restwaarde)", "tone": "warning"},
                        {"label": "Demonstratie (TRL 7–8)", "value": "Nederlandse stand", "note": "Eerste toepassing op praktijkschaal in NL; focus op duurzame investeringsmeerkosten", "tone": "success"},
                        {"label": "Testinfrastructuur", "value": "Max. €25 mln (25%)", "note": "Openbare test- en experimenteerinfrastructuur voor meerdere gebruikers", "tone": "neutral"}
                    ],
                    "callout": "Mag een techniek al elders in Europa draaien? Voor een pilot is dat vaak dodelijk, voor een demonstratie in NL vaak juist kansrijk!"
                }
            },
            {
                "title": "3. Steunpercentages (25–80%) en Plafonds",
                "durationSec": 70,
                "citation": "Handleiding DEI+ 2026, §4.1 & §4.2",
                "spokenText": (
                    "De bandbreedte van vijfentwintig tot tachtig procent subsidie klinkt breed, maar zit strak vast in "
                    "Europese staatssteunregels. Grote bedrijven starten bij pilots op vijfentwintig procent en kunnen "
                    "via samenwerking of kennisverspreiding groeien naar veertig procent. Middelgrote en kleine "
                    "ondernemingen krijgen daarbovenop MKB-opslagen tot zestig procent, terwijl niet-economische "
                    "onderzoeksorganisaties in het consortium tot tachtig procent kunnen ontvangen. Reguliere maxima "
                    "zijn vijfentwintig en dertig miljoen euro."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Subsidiepercentages & Projectplafonds",
                    "subheading": "Bandbreedte per type deelnemer en maximumbedragen per 2026-project",
                    "items": [
                        {"label": "Grote onderneming", "value": "25% – 40%", "note": "Basis 25% bij pilot + max 15% samenwerkingsopslag", "tone": "neutral"},
                        {"label": "Middelgroot / Klein MKB", "value": "35% – 60%", "note": "Inclusief MKB-opslag en eventuele samenwerkingsbonus", "tone": "primary"},
                        {"label": "Kennisinstelling (niet-econ.)", "value": "Max. 80%", "note": "Uitsluitend voor niet-economische R&D-activiteiten in consortium", "tone": "success"},
                        {"label": "Uitzondering Gebouwde Omg.", "value": "Max. €1 mln", "note": "Zowel voor pilots als demonstraties in thema 2.7", "tone": "warning"}
                    ],
                    "callout": "Rekentip: bereken het gewogen gemiddelde per partner op basis van bedrijfsgrootte en AGVV-grondslag."
                }
            },
            {
                "title": "4. Klantsignalen in het Intakegesprek",
                "durationSec": 70,
                "citation": "RVO.nl/dei/aanvragen & Intakepraktijk 2026",
                "spokenText": (
                    "Hoe herken je een DEI+-kans aan tafel bij de klant? Zodra een technisch directeur zegt dat een "
                    "buitenlandse installatie nog nergens in Nederland draait, of dat een eigen vinding nu voor het "
                    "eerst buiten de proefhal getest moet worden, gaan jouw DEI+-sensoren aan. Andersom moet je "
                    "direct ingrijpen als een klant zegt dat de machine al besteld is of dat het slechts om een "
                    "bewezen standaardinstallatie gaat."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "6 Klantsignalen voor directe triage",
                    "subheading": "Wat de ondernemer zegt versus jouw adviesactie",
                    "items": [
                        {"label": "\"Eerste keer in Nederland\"", "value": "DEI+ Demonstratie", "note": "Check Nederlandse stand der techniek en 10-jaars CO₂-reductie", "tone": "success"},
                        {"label": "\"Nieuwe vinding uit lab opschalen\"", "value": "DEI+ Pilot", "note": "Toets internationale nieuwheid en 4 O&O-criteria", "tone": "primary"},
                        {"label": "\"Offerte gisteren getekend\"", "value": "Stop DEI+", "note": "Verplichtingen vóór indiening blokkeren DEI+; kijk naar EIA binnen 3 mnd", "tone": "error"},
                        {"label": "\"Al bewezen, wel lange TVT\"", "value": "VEKI i.p.v. DEI+", "note": "Industriële bewezen techniek met TVT > 5 jaar hoort bij VEKI", "tone": "warning"}
                    ],
                    "callout": "Vraag in het eerste gesprek altijd direct naar getekende offertes, aanbetalingen en geplande besteldata."
                }
            },
            {
                "title": "5. Twee Praktijkcases Doorgerekend",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §4.2 & §4.3",
                "spokenText": (
                    "Kijk mee naar twee praktijkvoorbeelden. In casus A test een klein MKB-bedrijf samen met een "
                    "kennisinstelling een nieuwe membraan-elektrolyser als pilot van één komma vier miljoen euro. "
                    "Door de zestig procent MKB-samenwerkingssteun en tachtig procent kennisinstellingssteun stijgt "
                    "de bijdrage naar negenhonderdduizend euro. In casus B kiest een middelgroot zuivelbedrijf voor "
                    "een demonstratie van een hogetemperatuurwarmtepomp op basis van twee miljoen euro meerkosten, "
                    "goed voor vijfenveertig procent subsidie."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekenvoorbeelden Pilot vs. Demo",
                    "subheading": "Effect van grondslagkeuze en samenwerkingsopslag in de praktijk",
                    "items": [
                        {"label": "Casus A: Pilot (MKB + TO2)", "value": "€900.000 subsidie", "note": "€1,1M × 60% (€660k) + €300k kennisinstelling × 80% (€240k)", "tone": "success"},
                        {"label": "Eigen uren Pilot", "value": "€80 / uur", "note": "Forfaitair RVO-uurtarief voorkomt zware integrale loonkostenadministratie", "tone": "primary"},
                        {"label": "Casus B: Demo (Middelgroot)", "value": "€900.000 subsidie", "note": "45% (35% basis + 10% MKB) over €2,0M meerkosten t.o.v. fossiele ketel", "tone": "primary"},
                        {"label": "Netto kasstroom", "value": "90% voorschot", "note": "Uitbetaling in tranches binnen max. 4 jaar looptijd; 10% bij vaststelling", "tone": "neutral"}
                    ],
                    "callout": "Let op: bij demo's tellen de meerkosten t.o.v. het gangbare alternatief én de eventuele operationele winst."
                }
            },
            {
                "title": "6. Drie Kritieke Valkuilen & Adviesworkflow",
                "durationSec": 70,
                "citation": "RVO Afwijzingsgronden DEI+ 2026",
                "spokenText": (
                    "Tot slot de drie grootste valkuilen. Ten eerste: te vroeg bestellen of bouwen vóór indiening. "
                    "Ten tweede: in een pilotbegroting complete machines opnemen in plaats van de afschrijvingskosten. "
                    "Ten derde: het project indienen zonder de onderneming-in-moeilijkheden-toets voor elke "
                    "consortiumdeelnemer. Loop daarom altijd onze vierstaps-workflow af en schiet bij twijfel "
                    "minimaal vier weken vooraf een vrijblijvend Projectidee bij RVO in."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Adviesworkflow & Fatale Valkuilen",
                    "subheading": "Van startcheck tot eLoket-indiening zonder verrassingen",
                    "items": [
                        {"label": "1. Startverbod borgen", "value": "Vóór opdracht", "note": "Uitsluitend vrijblijvende offertes of opschortende voorwaarde tekenen", "tone": "error"},
                        {"label": "2. TRL & Themaloket", "value": "TRL 6–8 check", "note": "Kies pilot (int. nieuw) of demo (NL nieuw) en check actueel budget", "tone": "primary"},
                        {"label": "3. RVO Projectidee", "value": "±3 weken doorloop", "note": "Kosteloze voorcheck op thema-fit, innovatie en CO₂-reductie", "tone": "success"},
                        {"label": "4. Volledig dossier", "value": "OIM + Begroting", "note": "Stuur plan, begroting, CO₂-sheet, OIM-organogram en machtigingen mee", "tone": "neutral"}
                    ],
                    "callout": "Volgorde van binnenkomst: een onvolledige aanvraag verliest kostbare wachtrijpositie!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Aan welke technologische maatstaf toetst RVO de innovatiegraad van een DEI+ pilotproject versus een DEI+ demonstratieproject?",
                "options": [
                    "Voor beide projecttypes geldt uitsluitend de provinciale stand van de technologie.",
                    "Voor een pilotproject geldt de internationale stand van de technologie; voor een demonstratieproject de Nederlandse stand.",
                    "Voor een pilotproject geldt de Nederlandse stand; voor een demonstratieproject de wereldwijde patentstand.",
                    "RVO toetst alleen de terugverdientijd en kijkt niet naar de stand der techniek."
                ],
                "correct": 1,
                "explanation": "Een DEI+ pilotproject (TRL 6–7) moet vernieuwend zijn ten opzichte van de internationale stand van de technologie; een demonstratieproject (TRL 7–8) mag al in het buitenland zijn toegepast maar moet nieuw zijn voor Nederland.",
                "citation": "Handleiding DEI+ 2026, §1.1 & RVO.nl/dei"
            },
            {
                "question": "Wat zijn de reguliere maximale subsidiebedragen per project in DEI+ 2026 (buiten het thema Verduurzaming gebouwde omgeving)?",
                "options": [
                    "€1 miljoen voor een pilot en €5 miljoen voor een demonstratie.",
                    "€15 miljoen voor beide projecttypen.",
                    "€25 miljoen voor een pilotproject en €30 miljoen voor een demonstratieproject.",
                    "€350.000 voor MKB en €2 miljoen voor grootbedrijf."
                ],
                "correct": 2,
                "explanation": "Reguliere DEI+-aanvragen kennen een maximum van €25 mln voor pilotprojecten (en testinfrastructuur) en €30 mln voor demonstratieprojecten. Alleen Verduurzaming gebouwde omgeving kent €1 mln als plafond.",
                "citation": "Handleiding DEI+ 2026, §4.1"
            },
            {
                "question": "Een klant wil DEI+ aanvragen voor een pilotproject van 2 jaar en koopt daarvoor een testreactor van €500.000 die na afloop nog 8 jaar bruikbaar is. Wat is subsidiabel in de pilotbegroting?",
                "options": [
                    "De volledige €500.000 aanschafwaarde omdat het om een nieuwe testreactor gaat.",
                    "Alleen de afschrijvingskosten van de testreactor gedurende de 2-jarige projectlooptijd.",
                    "Niets, apparatuur is bij pilotprojecten volledig uitgesloten.",
                    "Maximaal €80 per draaiuur ongeacht de afschrijving."
                ],
                "correct": 1,
                "explanation": "Bij pilotprojecten (art. 25 AGVV) zijn voor duurzame apparatuur uitsluitend de afschrijvingskosten gedurende de projectlooptijd subsidiabel, tenzij de apparatuur direct in de W&V wordt geboekt en aantoonbaar geen restwaarde meer heeft.",
                "citation": "Handleiding DEI+ 2026, §4.3.1"
            },
            {
                "question": "Welke start- en looptijdregels gelden na ontvangst van een positieve DEI+-verleningsbeschikking?",
                "options": [
                    "Starten binnen 6 maanden na beschikking; maximale projectlooptijd 4 jaar.",
                    "Direct starten op de dag van indiening; maximale looptijd 2 jaar.",
                    "Starten binnen 18 maanden na beschikking; maximale looptijd 6 jaar.",
                    "Geen verplichte starttermijn, zolang de eindfactuur binnen 5 jaar komt."
                ],
                "correct": 0,
                "explanation": "Na indiening mag het project op eigen risico al starten, maar na beschikking moet de start uiterlijk binnen 6 maanden plaatsvinden en mag het project maximaal 4 jaar duren.",
                "citation": "Handleiding DEI+ 2026, §3.1"
            },
            {
                "question": "Een industrieel bedrijf heeft vorige week een onherroepelijke koopovereenkomst getekend voor een innovatieve installatie en wil vandaag alsnog DEI+ aanvragen. Wat adviseer je?",
                "options": [
                    "Indienen binnen 3 maanden na opdrachtbevestiging, net als bij EIA.",
                    "De offerte op een latere datum laten zetten door de leverancier.",
                    "DEI+ is uitgesloten omdat al verplichtingen zijn aangegaan; onderzoek direct of EIA of MIA\\Vamil nog binnen 3 maanden na besteldatum mogelijk is.",
                    "Alleen het tweede deel van de installatie weglaten uit de factuur."
                ],
                "correct": 2,
                "explanation": "Bij DEI+ vernietigt elke onomkeerbare verplichting vóór indiening het stimulerend effect. De adviseur moet dan direct de 3-maandenklok voor fiscale aftrek (EIA of MIA\\Vamil) controleren als het bedrijfsmiddel op de Energielijst of Milieulijst staat.",
                "citation": "Handleiding DEI+ 2026, §3.1 & EIA-samenloop"
            },
            {
                "question": "Welk percentage kan een niet-economisch actieve kennisinstelling maximaal ontvangen binnen een DEI+ pilotconsortium?",
                "options": [
                    "45%",
                    "60%",
                    "80%",
                    "100%"
                ],
                "correct": 2,
                "explanation": "Ondernemingen in een pilot kunnen tot max. 60% komen (klein bedrijf incl. +15% samenwerkingsbonus), terwijl onderzoeksorganisaties voor niet-economische activiteiten tot 80% subsidie ontvangen.",
                "citation": "Handleiding DEI+ 2026, §4.2"
            }
        ],
        "onePager": [
            {"title": "Regeling & Doel", "body": "DEI+ (par. 4.2.10 Regeling nationale EZ-, LVVN- en KGG-subsidies) financiert praktijkpilots en demonstraties met CO₂-reductie binnen 10 jaar."},
            {"title": "TRL-Positionering", "body": "Pilots op TRL 6–7 (internationaal nieuw) en Demonstraties op TRL 7–8 (nieuw voor Nederland)."},
            {"title": "Steunpercentages", "body": "25%–80%: grote bedrijven 25–40%, MKB tot 50–60% (incl. samenwerkingsbonus), kennisinstellingen (niet-econ.) tot 80%."},
            {"title": "Subsidieplafonds", "body": "Max. €25 mln per pilotproject of testinfrastructuur en €30 mln per demonstratieproject (€1 mln bij Gebouwde Omgeving)."},
            {"title": "Harde Termijnen", "body": "Niet starten of bestellen vóór indiening! Na beschikking starten binnen 6 maanden; maximale looptijd 4 jaar."},
            {"title": "Eigen Uren & Apparatuur", "body": "Keuze voor forfaitair vast uurtarief van €80/uur; bij pilots alleen afschrijvingskosten op apparatuur subsidiabel."},
            {"title": "Verplichte Bijlagen", "body": "Projectplan, Excel-begroting, CO₂-berekening, OIM-verklaring + beslisschema + jaarrapport + organogram en machtigingen."},
            {"title": "Voorcheck RVO", "body": "Gebruik minimaal 3–4 weken voor indiening het vrijblijvende RVO Projectidee-formulier voor directe thema- en innovatietoets."}
        ]
    },
    {
        "id": 82,
        "code": "Module 82",
        "scheme": "DEI+",
        "track": "DEI+ Piloten, Thema's & CE-Keten",
        "level": "Basis",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst / Themabudget",
        "title": "DEI+ Thema-Overzicht 2026: Energie-efficiëntie, Hernieuwbaar, Flexibilisering & Gebouwde Omgeving",
        "durationSec": 440,
        "durationLabel": "7:20",
        "estManualReadMin": 60,
        "teams": ["Alle teams", "Industrie", "Vastgoed", "Wonen", "IT", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Handleiding DEI+ 2026, H1.2 & H2 (2.1 t/m 2.9); RVO Thema-overzicht 2026",
        "legalBasis": "Regeling nationale EZ-, LVVN- en KGG-subsidies § 4.2.10; Staatscourant 2025 nr. 43110",
        "context": {
            "policyWhy": (
                "DEI+ werkt niet met één algemene pot, maar met afzonderlijke themaloketten en deelbudgetten die "
                "elk eigen AGVV-artikelen, openstellingsdata en uitsluitingen kennen. In 2026 verdeelt het rijk ruim "
                "€260 miljoen over onder meer Energie- en klimaatinnovaties (€134 mln), Circulaire economie (€60 mln), "
                "Waterstof en groene chemie (€38 mln), Biobased Circular (€22 mln) en Gebouwde omgeving (€6 mln)."
            ),
            "clientSignals": [
                "\"We ontwikkelen een energiebesparend proces in een fabriekshal, niet in het kantoor\" → Thema 2.1 Energie-efficiëntie anders dan in gebouwen.",
                "\"Onze klant plaatst een batterij van 4 MWh om zonnestroompieken op te vangen\" → Thema 2.3 Flexibilisering (check ≥75% hernieuwbaar-eis bij demo!).",
                "\"We bouwen een nieuwe warmte-installatie speciaal voor één glastuinbouwbedrijf\" → Let op: primaire glastuinbouw en mobiliteit zijn uitgesloten van DEI+!",
                "\"Een logistieke hub wil elektrische vrachtwagens snelladen via een lokaal DC-microgrid\" → Mobiliteit op zich is uitgesloten, maar netflexibilisering (2.3) kan wél.",
                "\"We willen met meerdere bedrijven een gedeelde elektrolyse-testfaciliteit bouwen\" → Thema 2.4 Test- en experimenteerinfrastructuur (25% / max €25 mln).",
                "\"Onze wijkbatterij en slimme gevelmodule verlagen het gasverbruik in portiekwoningen\" → Apart loket 2.7 Verduurzaming gebouwde omgeving (€6 mln / max €1 mln)."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Flexibilisering Energiesysteem (Thema 2.3)",
                    "title": "Hybride zout-batterij met AI-congestiesturing op bedrijventerrein in Gelderland",
                    "sector": "Industrie / Energiesysteem (Middelgroot MKB)",
                    "investment": "€1.800.000 pilotkosten voor eerste veldopstelling met directe koppeling aan 3 MWp zonnepark",
                    "calculation": "Pilot art. 25 AGVV: 35% basis + 15% samenwerking met netbeheerder/kennispartner = 50% over €1.800.000",
                    "outcome": "€900.000 subsidie; project mag als pilot ook indirecte CO₂-reductie door vermeden netverzwaring en zon-curtailment onderbouwen."
                },
                {
                    "label": "Casus B — Energie-efficiëntie buiten gebouwen (Thema 2.1)",
                    "title": "Superkritische CO₂-drooginstallatie voor industriële papierverwerking in Limburg",
                    "sector": "Industrie (Grote onderneming)",
                    "investment": "€4.500.000 meerkosten ten opzichte van gasgestookte droogtrommel",
                    "calculation": "Demonstratie onder art. 38 AGVV: 30% basis voor grote onderneming op meerkosten bij directe besparing binnen eigen poort",
                    "outcome": "€1.350.000 cash-subsidie mits 100% aantoonbare directe energiebesparing op ondernemingsniveau (niet alleen bij afnemers)."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Valkuil #1",
                    "title": "Indienen onder een uitgesloten Klimaatakkoord-sector",
                    "risk": "Projecten primair gericht op glastuinbouw of mobiliteit worden afgewezen, tenzij ze onder expliciete uitzonderingen vallen (zoals flexibilisering of synthetische brandstoffen).",
                    "recovery": "Toets vóór dossieropbouw Hoofdstuk 1.2 van de DEI+ Handleiding en herrouteer glastuinbouw naar EG/Kas als Energiebron of mobiliteit naar SSEB/SPULA."
                },
                {
                    "rank": "Valkuil #2",
                    "title": "Batterij-demonstratie zonder 75%-hernieuwbaar-koppeling",
                    "risk": "In Thema 2.3 wordt een demonstratieproject voor energieopslag afgewezen als jaarlijks minder dan 75% van de opgeslagen energie direct uit hernieuwbare bronnen komt.",
                    "recovery": "Positioneer vroege opslagtechniek als pilotproject (waar de 75%-demo-eis niet zo geldt) of contracteer aantoonbare directe BTM-opwek van ≥75%."
                },
                {
                    "rank": "Valkuil #3",
                    "title": "Verkeerd loket kiezen in eLoket bij overlappende doelen",
                    "risk": "Een aanvraag voor biomassa-vergassing of gebouwverduurzaming indienen in het reguliere €134 mln-loket leidt tot afwijzing als er een apart themaloket bestaat.",
                    "recovery": "Bepaal welk thema de grootste CO₂-reductie oplevert en check altijd of er een apart eLoket-portaal met eigen budget (zoals 2.7 of Vergassing) verplicht is."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 — Sector- & Uitsluitingstoets",
                    "detail": "Controleer of het project niet onder de uitsluitingen valt (fossiele apparatuur, WKK, niet-industriële biomassa, reguliere glastuinbouw of mobiliteit)."
                },
                {
                    "step": "Stap 2 — Thema- en Loketkeuze",
                    "detail": "Bepaal welk van de 2026-thema's (2.1 t/m 2.9) de hoogste CO₂-reductie draagt en controleer de specifieke openstellings- en sluitingsdatum."
                },
                {
                    "step": "Stap 3 — Directe vs. Indirecte Reductie Check",
                    "detail": "Verifieer of de energiebesparing/CO₂-reductie binnen de eigen onderneming plaatsvindt (verplicht bij o.a. 2.1 demo's) of dat indirecte reductie is toegestaan."
                },
                {
                    "step": "Stap 4 — Netcongestie & Randvoorwaarden",
                    "detail": "Check vóór indiening de lokale transportcapaciteit bij de netbeheerder en documenteer hoe het project rekening houdt met eventuele netcongestie."
                }
            ],
            "nlBestPractice": (
                "Maak voor elk DEI+-project eerst een tweezijdige themamatrix: check welk apart budgetloket van toepassing is "
                "(regulier €134 mln vs. Waterstof €38 mln, Circulair €60 mln of Gebouwen €6 mln) en bewijs waar de grootste CO₂-reductie valt."
            ),
            "stackingLinks": [
                {"label": "Fiscale versnelling naast DEI+ op bedrijfsmiddel: check EIA", "relation": "Combineren", "targetModuleId": 1},
                {"label": "Dieper in DEI+ Circulaire Economie & CE-budgetstatus", "relation": "Vervolgstap", "targetModuleId": 83},
                {"label": "Specifiek voor woningen, wijken en utiliteit: Gebouwde Omgeving", "relation": "Vervolgstap", "targetModuleId": 84}
            ]
        },
        "scenes": [
            {
                "title": "1. Het DEI+ Budgetlandschap in 2026",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, H2 & RVO Subsidieplafonds 2026",
                "spokenText": (
                    "Veel adviseurs denken bij DEI+ aan één subsidieloket, maar in 2026 bestaat de regeling uit "
                    "meerdere afzonderlijke budgetpotten met elk hun eigen openstelling. De grootste pot is Energie- en "
                    "klimaatinnovaties met honderdvierendertig miljoen euro, geopend van eind januari tot eind juli. "
                    "Daarnaast zijn er aparte loketten voor Circulaire economie en Biobased, Waterstof en groene chemie "
                    "via GroenvermogenNL, Vergassing van reststromen en Verduurzaming gebouwde omgeving."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "DEI+ Deelbudgetten & Loketten 2026",
                    "subheading": "Overzicht van de gescheiden budgetpotten en openstellingsvensters",
                    "items": [
                        {"label": "Energie & Klimaat", "value": "€134 mln", "note": "27 jan – 30 jul 2026 · Thema's 2.1, 2.2, 2.3, 2.4, 2.6, 2.8", "tone": "primary"},
                        {"label": "Circulair & Biobased", "value": "€60 mln", "note": "16 jun – 17 dec 2026 (budget op per 18 nov '26!)", "tone": "warning"},
                        {"label": "Waterstof / Groene Chemie", "value": "€38 mln", "note": "Apart GroenvermogenNL-budget · eigen loketingang", "tone": "success"},
                        {"label": "Gebouwde Omgeving", "value": "€6 mln", "note": "27 jan – 27 aug 2026 · max. €1 mln per project", "tone": "neutral"}
                    ],
                    "callout": "Elk themaloket heeft in het RVO eLoket een eigen ingang en eigen volgorde-van-binnenkomst-teller."
                }
            },
            {
                "title": "2. Energie-efficiëntie (2.1) & Hernieuwbaar (2.2)",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §2.1 & §2.2",
                "spokenText": (
                    "Onder thema twee punt één vallen innovatieve technologieën die energie besparen buiten gebouwen, "
                    "dus vooral in industriële productieprocessen. Let hier scherp op een harde demovoorwaarde: "
                    "de aanvrager moet het energievoordeel direct binnen de eigen onderneming realiseren. "
                    "Maak je alleen een zuinigere machine voor klanten, dan mag een demo niet — alleen een pilot of "
                    "samenwerking met de eindgebruiker. Thema twee punt twee dekt nieuwe opwek uit zon, wind, "
                    "geothermie, aquathermie en synthetische brandstoffen."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Thema 2.1 (Efficiëntie) & 2.2 (Hernieuwbaar)",
                    "subheading": "Strikte begrenzingen op toepassingslocatie en machinebouwers",
                    "items": [
                        {"label": "2.1 Demo binnen eigen poort", "value": "Verplicht", "note": "Direct energievoordeel bij subsidieontvanger zelf; machinebouwers moeten samenwerken met gebruiker", "tone": "warning"},
                        {"label": "Fossiele efficiëntie", "value": "Uitgesloten", "note": "Geen steun voor efficiëntere fossiele installaties of hogere productiecapaciteit op fossiel", "tone": "error"},
                        {"label": "2.2 Hernieuwbare bronnen", "value": "Art. 25 / 41 AGVV", "note": "Zon, wind, geothermie, omgevingsenergie, osmose, biogas & synthetische brandstoffen", "tone": "success"},
                        {"label": "Glastuinbouw & Mobiliteit", "value": "Uitgesloten", "note": "Vallen onder andere Klimaatakkoord-missies (behoudens specifieke uitzonderingen)", "tone": "error"}
                    ],
                    "callout": "Machinebouwer zonder eigen fabriek? Dien de demo in op naam van de eindgebruiker of vorm een consortium."
                }
            },
            {
                "title": "3. Flexibilisering (2.3) & Testinfrastructuur (2.4)",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §2.3 & §2.4",
                "spokenText": (
                    "Door netcongestie is thema twee punt drie, Flexibilisering van het energiesysteem, in 2026 "
                    "razend populair. Denk aan innovatieve batterijopslag, warmtebuffers, slimme netsturing en "
                    "vraagrespons. Maar let op: bij demonstratieprojecten van energieopslag moet jaarlijks minimaal "
                    "vijfenzeventig procent van de opgeslagen energie rechtstreeks uit hernieuwbare bronnen komen. "
                    "Thema twee punt vier financiert gedeelde test- en experimenteerinfrastructuur tegen vijfentwintig "
                    "procent steun, mits marktconform toegankelijk voor derden."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Flexibilisering (2.3) & Testinfrastructuur (2.4)",
                    "subheading": "Cruciale drempels bij energieopslag en open testfaciliteiten",
                    "items": [
                        {"label": "Opslag-pilots (2.3)", "value": "Indirecte CO₂ mag", "note": "Nieuwe opslag- en congestieoplossingen zonder de 75%-demo-beperking", "tone": "success"},
                        {"label": "Opslag-demonstraties (2.3)", "value": "≥ 75% hernieuwbaar", "note": "Jaarlijks min. 75% van opgeslagen energie moet direct uit hernieuwbare bron komen", "tone": "warning"},
                        {"label": "Testinfrastructuur (2.4)", "value": "25% · max €25 mln", "note": "Totale investeringskosten (art. 26bis AGVV); open toegang tegen marktprijs", "tone": "primary"},
                        {"label": "Specifieke infra", "value": "Uitgesloten", "note": "Infra voor één vooraf vastgestelde gebruiker krijgt geen DEI+-steun", "tone": "error"}
                    ],
                    "callout": "Tip 2026: RVO vraagt expliciet om vooraf de lokale netcongestie en aansluitcapaciteit te controleren."
                }
            },
            {
                "title": "4. Verduurzaming Gebouwde Omgeving (2.7) & Overige (2.8)",
                "durationSec": 70,
                "citation": "Staatscourant 2025, 43110 & Handleiding DEI+ 2026, §2.7",
                "spokenText": (
                    "Tot eind 2025 heette thema twee punt zeven nog Aardgasloze gebouwde omgeving; sinds 2026 heet "
                    "het Verduurzaming gebouwde omgeving, met een apart budget van zes miljoen euro en een "
                    "projectplafond van één miljoen euro. Uniek is dat randvoorwaardelijke innovaties hier zelfs "
                    "met indirecte CO₂-reductie mogen meedoen. Thema twee punt acht vangt tot slot overige "
                    "CO₂-reducerende maatregelen op die niet onder efficiëntie of hernieuwbaar passen."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Thema 2.7 (Gebouwd) & Thema 2.8 (Overige CO₂)",
                    "subheading": "Welke aanvraag hoort in welk speciaal of vangnetthema?",
                    "items": [
                        {"label": "Woningen, wijken & utiliteit", "value": "Thema 2.7 (€1 mln max)", "note": "Focus op sneller/goedkoper CO₂-arm renoveren en systeemintegratie in de wijk", "tone": "primary"},
                        {"label": "Indirecte CO₂-bijdrage", "value": "Toegestaan in 2.7", "note": "Ook voor randvoorwaardelijke demo's (bouwproces, digitale regeling, acceptatie)", "tone": "success"},
                        {"label": "Niet-energie CO₂ (bv. lachgas)", "value": "Thema 2.8", "note": "Procesemissies of overige broeikasgasreductie onder art. 25 of 36 AGVV", "tone": "primary"},
                        {"label": "Biomassa-vergassing", "value": "Apart loket", "note": "Demonstraties van reststroomvergassing vallen verplicht in eigen DEI+-onderdeel", "tone": "warning"}
                    ],
                    "callout": "Als een project meerdere thema's raakt, dien je verplicht in onder het thema met de grootste CO₂-reductie."
                }
            },
            {
                "title": "5. Casus-Analyse: Juist Thema Kiest Winst",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §2.1 & §2.3",
                "spokenText": (
                    "In onze twee praktijkcases zie je hoe themakeuze direct het succes bepaalt. Bij het Gelderse "
                    "bedrijventerrein koppelen we een nieuwe zoutbatterij met slimme congestiesturing aan een "
                    "zonnepark als pilot in thema twee punt drie. Dat levert vijftig procent subsidie op, oftewel "
                    "negenhonderdduizend euro, én we mogen indirecte net-CO₂-winst meerekenen. Bij de Limburgse "
                    "papierfabriek in thema twee punt één vraagt de grote ondernemer een demo aan op vier komma vijf "
                    "miljoen meerkosten en behaalt één komma vijfendertig miljoen subsidie."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Thema-Match in Twee Praktijkcases",
                    "subheading": "Hoe een scherpe loketkeuze de haalbaarheid en hoogte van steun bepaalt",
                    "items": [
                        {"label": "Casus A: Zoutbatterij (2.3)", "value": "€900.000 (50%)", "note": "€1,8M pilotkosten · 35% middelgroot + 15% samenwerking; indirecte CO₂ telt mee", "tone": "success"},
                        {"label": "Casus B: Droogoven (2.1)", "value": "€1.350.000 (30%)", "note": "€4,5M meerkosten t.o.v. gasdroger · directe besparing binnen eigen fabriekspoort", "tone": "primary"},
                        {"label": "Afgewezen alternatief", "value": "€0 bij machinebouwer", "note": "Zonder eindgebruiker als aanvrager strandt 2.1-demo op keteneis", "tone": "error"},
                        {"label": "Extra stapeling", "value": "EIA (40% aftrek)", "note": "Bovenop DEI+ op eigen netto-investering mits binnen 3 mnd gemeld", "tone": "neutral"}
                    ],
                    "callout": "Check bij elke aanvraag of de eindgebruiker meedoet zodat energiebesparing binnen de poort landt."
                }
            },
            {
                "title": "6. Checklist: Uitsluitingen en Themamatrix",
                "durationSec": 70,
                "citation": "Handleiding DEI+ 2026, §1.2",
                "spokenText": (
                    "Onthoud tot slot de drie klassieke afwijzingsgronden over alle thema's heen. Ten eerste: elke "
                    "investering in fossiele installaties, inclusief aardgas en hoogrenderende WKK, is uitgesloten. "
                    "Ten tweede: standaard glastuinbouw en verduurzaming van voertuigen vallen buiten DEI+. "
                    "Ten derde: als je energiebesparing of opslag voor een derde partij bouwt zonder de juiste "
                    "thema- of consortiumvorm, verlies je het recht op demonstratiesteun. Loop dus altijd eerst "
                    "de sector- en uitsluitingslijst af."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Rode Vlaggen Across All Themes",
                    "subheading": "Wanneer DEI+ per definitie dichtzit en welk alternatief wel werkt",
                    "items": [
                        {"label": "Fossiel & WKK", "value": "Verboden in DEI+", "note": "Geen verbetering van fossiele ketels, aardgasinstallaties of WKK", "tone": "error"},
                        {"label": "Mobiliteit & Tuinbouw", "value": "Andere missies", "note": "Alleen uitgezonderde stromen (flexibilisering 2.3, biobrandstof, veenvervanging 2.5.1)", "tone": "warning"},
                        {"label": "Netcongestie negeren", "value": "Uitvoeringsrisico", "note": "Toets transportcapaciteit vooraf om 4-jaarslooptijd niet te overschrijden", "tone": "warning"},
                        {"label": "Unienormen voorlopen", "value": "Geen steun", "note": "Investeren om reeds vastgestelde toekomstige EU-norm te halen is niet subsidiabel", "tone": "error"}
                    ],
                    "callout": "Goede triage in week 1 voorkomt maanden vergeefs schrijfwerk aan een uitgesloten sector."
                }
            }
        ],
        "quiz": [
            {
                "question": "Welke strenge voorwaarde geldt in DEI+ 2026 specifiek voor een demonstratieproject van energieopslag onder het thema Flexibilisering van het energiesysteem (2.3)?",
                "options": [
                    "Minimaal 75% van de jaarlijks opgeslagen energie moet rechtstreeks afkomstig zijn uit hernieuwbare bronnen.",
                    "De batterij mag uitsluitend worden opgeladen met netstroom tijdens piekuren.",
                    "Alleen netbeheerders mogen een aanvraag indienen onder Thema 2.3.",
                    "Het maximale subsidiebedrag is verlaagd naar €500.000."
                ],
                "correct": 0,
                "explanation": "In Thema 2.3 geldt voor demonstratieprojecten van energieopslag dat minstens 75% van de opgeslagen energie per jaar direct uit hernieuwbare bronnen moet komen; voor pilotprojecten van nieuwe opslag geldt die demo-eis niet.",
                "citation": "RVO.nl/dei/energie-en-klimaatinnovaties"
            },
            {
                "question": "Een machinebouwer ontwikkelt een innovatieve warmtewisselaar die bij klanten 30% energie bespaart en wil onder Thema 2.1 een demonstratieproject aanvragen. Wat is het risico?",
                "options": [
                    "Geen risico, machinebouwers krijgen automatisch 60% bonus.",
                    "Afwijzing, omdat bij een 2.1-demonstratieproject het energie-efficiëntievoordeel direct op het niveau van de subsidieontvanger zelf moet ontstaan.",
                    "Hij moet verplicht overstappen naar ISDE Zakelijk.",
                    "Demonstraties onder Thema 2.1 duren maximaal 6 maanden."
                ],
                "correct": 1,
                "explanation": "Voor demonstraties onder Thema 2.1 geldt dat de subsidieontvanger direct een energiebesparing binnen de eigen onderneming moet realiseren. De eindgebruiker (of een gezamenlijk project/consortium) moet dus de toepassing dragen.",
                "citation": "Handleiding DEI+ 2026, §2.1"
            },
            {
                "question": "Hoe heet sinds 2026 het voormalige DEI+-thema 'Aardgasloze gebouwde omgeving' en wat is het maximale subsidiebedrag per project?",
                "options": [
                    "DEI+ Warmtenetten, max. €5 miljoen.",
                    "DEI+ Verduurzaming gebouwde omgeving, max. €1 miljoen voor zowel pilot als demonstratie.",
                    "DEI+ Woningbouwversnelling, max. €25 miljoen.",
                    "DEI+ Utiliteit & Infra, max. €350.000."
                ],
                "correct": 1,
                "explanation": "Per Stcrt. 2025 nr. 43110 is het thema hernoemd naar 'Verduurzaming gebouwde omgeving' (Thema 2.7) met een totaalbudget van €6 mln in 2026 en een projectplafond van €1 mln voor zowel pilots als demonstraties.",
                "citation": "Staatscourant 2025, 43110 & RVO.nl/dei/verduurzaming-gebouwde-omgeving"
            },
            {
                "question": "Welke twee sectoren van het Klimaatakkoord zijn in beginsel uitgesloten van het reguliere DEI+-loket, behoudens enkele specifieke uitzonderingen?",
                "options": [
                    "Chemie en staalindustrie.",
                    "Afvalrecycling en circulaire plastics.",
                    "Mobiliteit en landbouw/glastuinbouw.",
                    "Datacenters en koelhuizen."
                ],
                "correct": 2,
                "explanation": "Projecten die primair gericht zijn op de Klimaatakkoord-sectoren mobiliteit en landbouw/glastuinbouw vallen buiten de DEI+-doelstelling, met uitzondering van o.a. flexibilisering (2.3), synthetische/biobrandstoffen, biogas en veenvervanging/voeding in CE.",
                "citation": "Handleiding DEI+ 2026, §1.2"
            },
            {
                "question": "Wat is het maximale subsidiepercentage en -bedrag voor Test- en experimenteerinfrastructuur (Thema 2.4, art. 26bis AGVV) binnen DEI+ 2026?",
                "options": [
                    "25% van de totale investeringskosten, tot maximaal €25 miljoen.",
                    "50% van de afschrijvingskosten, tot maximaal €1 miljoen.",
                    "80% van de loonkosten, tot maximaal €30 miljoen.",
                    "40% van de meerkosten, tot maximaal €10 miljoen."
                ],
                "correct": 0,
                "explanation": "Voor open toegankelijke test- en experimenteerinfrastructuur geldt onder art. 26bis AGVV een standaardpercentage van 25% over de totale investeringskosten tot maximaal €25 miljoen per project.",
                "citation": "Handleiding DEI+ 2026, §2.4 & §4.2"
            },
            {
                "question": "Hoeveel budget stelde RVO in 2026 beschikbaar voor het hoofdloket 'DEI+: Energie- en klimaatinnovaties' (27 jan – 30 jul 2026)?",
                "options": [
                    "€6 miljoen",
                    "€38 miljoen",
                    "€60 miljoen",
                    "€134 miljoen"
                ],
                "correct": 3,
                "explanation": "In 2026 bedroeg het budget voor het hoofdloket Energie- en klimaatinnovaties €134 miljoen (naast aparte budgetten voor o.a. Circulaire economie €60 mln, Waterstof €38 mln en Gebouwde omgeving €6 mln).",
                "citation": "RVO.nl/dei/energie-en-klimaatinnovaties"
            }
        ],
        "onePager": [
            {"title": "Hoofdloket (€134 mln)", "body": "Energie- en klimaatinnovaties (27 jan – 30 jul 2026): dekt 2.1, 2.2, 2.3, 2.4, 2.6 en 2.8."},
            {"title": "Aparte Themaloketten", "body": "Circulair/Biobased (€60 mln), Waterstof/GroenvermogenNL (€38 mln), Biobased Circular (€22 mln), Gebouwde Omgeving (€6 mln) en Vergassing."},
            {"title": "Thema 2.1 Efficiëntie", "body": "Buiten gebouwen; bij demo verplicht directe besparing in de eigen onderneming. Fossiele installaties en WKK uitgesloten."},
            {"title": "Thema 2.2 Hernieuwbaar", "body": "Zon, wind, geothermie, aquathermie, biogas en synthetische brandstoffen (art. 25/41 AGVV). Geen standaard glastuinbouw/mobiliteit."},
            {"title": "Thema 2.3 Flexibilisering", "body": "Batterijen, warmteopslag en slimme netsturing. Let op: opslag-demo vereist ≥75% directe hernieuwbare voeding per jaar."},
            {"title": "Thema 2.4 Testinfra", "body": "25% over totale investering (max. €25 mln); open toegang voor derden tegen marktconforme prijs verplicht."},
            {"title": "Thema 2.7 Gebouwen", "body": "Hernoemd naar Verduurzaming gebouwde omgeving; max. €1 mln per project; ook randvoorwaardelijke indirecte CO₂ toegestaan."},
            {"title": "Prioriteitsregel Thema", "body": "Raakt een project meerdere thema's? Dien in onder het thema waar de grootste CO₂-reductie wordt gerealiseerd."}
        ]
    },
    {
        "id": 83,
        "code": "Module 83",
        "scheme": "DEI+",
        "track": "DEI+ Piloten, Thema's & CE-Keten",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst / Themabudget",
        "title": "DEI+ Circulaire Economie (€60 mln): Budgetuitputting Eind 2026, Keten-CO₂ Buiten NL & 2027-Ronde",
        "durationSec": 435,
        "durationLabel": "7:15",
        "estManualReadMin": 65,
        "teams": ["Alle teams", "Industrie", "Agrarisch", "Vastgoed"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Handleiding DEI+ 2026, §2.5 (2.5.1 t/m 2.5.3); RVO Update 18-11-2026; Stcrt. 2026 nr. 19339",
        "legalBasis": "Regeling nationale EZ-, LVVN- en KGG-subsidies § 4.2.10; AGVV art. 25 & 47; Richtlijn (EU) 2019/904 (SUP)",
        "context": {
            "policyWhy": (
                "Nederland wil in 2050 volledig circulair zijn, maar veel grondstof- en recyclingketens hebben een "
                "internationale voetafdruk waarbij CO₂-winst bij grondstofwinning of productie buiten onze landsgrenzen valt. "
                "Met de 2026-ronde van DEI+ Circulaire Economie (€60 miljoen, incl. Biobased Circular grote projecten) "
                "maakte RVO keten-CO₂ buiten Nederland subsidiabel — een doorbraak voor circulaire industrieën."
            ),
            "clientSignals": [
                "\"De einddatum van DEI+ Circulaire Economie staat toch op 17 december 2026, dus we kunnen begin december nog indienen?\" → Alarm! Sinds 18 november 2026 is het €60 mln-budget volledig uitgeput: direct voorsorteren op de 2027-ronde!",
                "\"Onze recyclingfabriek staat in Rotterdam, maar de grootste CO₂-besparing zit in het vermijden van primaire mijnbouw in Azië\" → Topmatch voor subthema 2.5.1 waar mondiale keten-CO₂ wél meetelt!",
                "\"We ontwikkelen veenvrije potgrond of circulaire eiwitstromen in de voedingsmiddelenindustrie\" → Nieuw in 2026: veenvervanging en voedingsmiddelenindustrie mogen wél onder 2.5.1!",
                "\"We willen plastic afval omzetten in synthetische transportbrandstof (recycled carbon fuel)\" → Uitgesloten onder art. 47 AGVV afvalrecycling: energie/brandstof uit afval mag niet!",
                "\"We maken biobased verpakkingen die na eenmalig gebruik in de natuur afbreken\" → Let op de Single-Use Plastics-richtlijn: DEI+ stimuleert juist herbruikbaar ('multi-use'), geen eenmalige bioplastics.",
                "\"Kan ik ondertussen al wel starten met bestellen terwijl we wachten op de 2027-openstelling?\" → Nee! Wie nu bestelt, verspeelt ook zijn 2027-DEI+-kansen."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Keten-CO₂ buiten NL (2.5.1 Demo)",
                    "title": "Chemische depolymerisatie van gemengd textielafval in Brabant (mondiale voetafdruk)",
                    "sector": "Industrie / Textielrecycling (Middelgroot MKB)",
                    "investment": "€4.000.000 investeringskosten in modulaire depolymerisatie-lijn (afval van derden)",
                    "calculation": "Art. 47 AGVV afvalrecycling: 45% basis + 10% middelgroot-MKB opslag = 55% over €4.000.000 subsidiabele recycling-investering",
                    "outcome": "€2.200.000 subsidiepotentieel voor 2027-openstelling, onderbouwd met LCA van vermeden virgin polyesterproductie in Azië."
                },
                {
                    "label": "Casus B — Noodpivot na Budgetuitputting Nov 2026",
                    "title": "Veenvervangend biobased substraatproces in Noord-Holland (landbouwketen)",
                    "sector": "Agrarisch / Groene Grondstoffen (Klein MKB)",
                    "investment": "€950.000 pilotopstelling voor schimmelvezel-substraat (ter vervanging van Baltisch veen)",
                    "calculation": "Pivotstrategie: (1) WBSO 36% op R&D-uren nu vastleggen, (2) geen koopcontract sluiten vóór DEI+ CE 2027-openstelling (60% pilotsteun)",
                    "outcome": "€570.000 DEI+-subsidie veiliggesteld voor dag-1 indiening 2027 zonder projectverlies door late november-afwijzing."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Valkuil #1",
                    "title": "Indienen na budgetuitputting op 18 november 2026",
                    "risk": "Hoewel het loket formeel t/m 17 december 2026 17:00 uur open staat, wijst RVO nieuwe aanvragen direct af omdat de €60 mln is vergeven.",
                    "recovery": "Dien niet blind in voor 2026; parkeer bestellingen, gebruik de tussentijd voor RVO Projectidee-feedback en sta klaar voor dag 1 van de 2027-ronde."
                },
                {
                    "rank": "Valkuil #2",
                    "title": "Energieopwekking of brandstoffen uit afval indienen",
                    "risk": "Onder art. 47 AGVV is recycling naar hoogwaardige materialen wel subsidiabel, maar afvalverwijdering of omzetting in brandstoffen (recycled carbon fuels) wordt afgewezen.",
                    "recovery": "Richt de businesscase aantoonbaar op materiaalhergebruik in nieuwe producten en toets of er geen extra afvalproductie ontstaat."
                },
                {
                    "rank": "Valkuil #3",
                    "title": "Mondiale keten-CO₂ claimen zonder LCA-referentie",
                    "risk": "Buitenlandse CO₂-winst wordt verworpen als geen eerlijke vergelijking is gemaakt met het gangbare alternatief volgens de huidige stand van de techniek.",
                    "recovery": "Bouw een transparante wieg-tot-poort voetafdrukvergelijking (LCA) op én bewijs dat de daadwerkelijke projectuitvoering in Nederland plaatsvindt."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 — Check Live Budgetteller & 2027-Kalender",
                    "detail": "Controleer de RVO-budgetstatus van DEI+ CE; bij uitputting (zoals sinds 18 nov 2026) direct schakelen naar de 2027-voorbereiding."
                },
                {
                    "step": "Stap 2 — Bepaal Subthema (2.5.1 vs. 2.5.2/2.5.3)",
                    "detail": "Toets of het project in CE algemeen (incl. veenvervanging, voeding & internationale keten-CO₂) of Biobased Circular (koolhydraatrijke polyesters) past."
                },
                {
                    "step": "Stap 3 — Mondiale Voetafdruk & SUP-Check",
                    "detail": "Bereken de internationale CO₂-winst ten opzichte van het gangbare alternatief en toets verpakkingen aan de Single-Use Plastics-richtlijn."
                },
                {
                    "step": "Stap 4 — Overbrugging met WBSO / MIA\\Vamil",
                    "detail": "Benut WBSO voor lopende engineering zonder al onomkeerbare investeringsverplichtingen aan te gaan vóór de 2027-DEI+-indiening."
                }
            ],
            "nlBestPractice": (
                "Laat een circulair investeringstraject bij budgetuitputting nooit toch al bestellen 'omdat het geld op is': "
                "vervangende voorbereiding via RVO Projectidee, LCA-onderbouwing en WBSO houdt het recht op 45–60% DEI+ CE "
                "bij de 2027-openstelling volledig intact."
            ),
            "stackingLinks": [
                {"label": "Circulair bedrijfsmiddel zonder innovatiegraad of na aankoop: MIA\\Vamil", "relation": "Combineren", "targetModuleId": 39},
                {"label": "Hoe monitor je RVO-budgetten en win je op dag 1 in 2027?", "relation": "Vervolgstap", "targetModuleId": 90},
                {"label": "Bewezen industriële recycling zonder R&D-risico: check VEKI", "relation": "Alternatief", "targetModuleId": 67}
            ]
        },
        "scenes": [
            {
                "title": "1. De €60 mln Circulaire Economie-Ronde & Budgetstop Eind 2026",
                "durationSec": 75,
                "citation": "RVO.nl/dei/circulaire-economie-en-grootschalige-biobased-projecten (Update 18-11-2026)",
                "spokenText": (
                    "Eén van de gevaarlijkste valkuilen voor adviseurs eind 2026 zit in de einddatum van DEI+ "
                    "Circulaire Economie. Op papier loopt het loket van zestien juni tot zeventien december 2026 "
                    "met zestig miljoen euro budget. Maar let op de RVO-update van achttien november: het beschikbare "
                    "budget is al volledig op! Nieuwe aanvragen worden afgewezen. Jouw taak als adviseur is dus "
                    "om klanten direct te laten voorsorteren op de verwachte 2027-ronde."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "DEI+ Circulaire Economie 2026: Formeel vs. Realiteit",
                    "subheading": "Waarom 17 december op de website misleidend is voor late indieners",
                    "items": [
                        {"label": "Totaalbudget 2026", "value": "€60 miljoen", "note": "Gezamenlijk voor CE algemeen & Biobased Circular (grote projecten)", "tone": "primary"},
                        {"label": "Formele sluiting", "value": "17 dec 2026", "note": "17:00 uur · Startte op 16 juni 2026 (09:00)", "tone": "neutral"},
                        {"label": "Status per 18 nov 2026", "value": "Budget op!", "note": "Overtekend; nieuwe aanvragen worden door RVO afgewezen", "tone": "error"},
                        {"label": "Adviesstrategie nu", "value": "2027-Ronde", "note": "Bestellingen uitstellen + dossier klaarzetten voor dag 1", "tone": "success"}
                    ],
                    "callout": "Check altijd het RVO-budgetbericht boven de aanvraagpagina: een open loketknop betekent géén vrij budget!"
                }
            },
            {
                "title": "2. Drie Subthema's binnen CE & Biobased Circular",
                "durationSec": 70,
                "citation": "Handleiding DEI+ 2026, §2.5.1 – §2.5.3",
                "spokenText": (
                    "Binnen de circulaire openstelling onderscheidt RVO drie smaken. Subthema twee punt vijf één "
                    "is Circulaire economie algemeen, voor recycling, hergebruik, reparatie en levensduurverlenging. "
                    "Daarnaast zijn er de subthema's twee punt vijf twee en drie voor Biobased Circular, gefinancierd "
                    "vanuit het Nationaal Groeifonds met tweeëntwintig miljoen euro voor biobased polyesters uit "
                    "koolhydraatrijke grondstoffen. Zorg dat je exact weet in welk hokje de klant valt."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "De Drie Subthema's in DEI+ 2.5",
                    "subheading": "Van algemene grondstofkringlopen tot Nationaal Groeifonds Biobased Circular",
                    "items": [
                        {"label": "2.5.1 CE Algemeen", "value": "Art. 25 & 47 AGVV", "note": "Hergebruik, hoogwaardige recycling, circulair ontwerp, veenvervanging & voeding", "tone": "primary"},
                        {"label": "2.5.2 Biobased Circular", "value": "NGF €22 mln pot", "note": "Polyesters en bouwstenen uit biogebaseerde koolhydraatrijke grondstoffen", "tone": "success"},
                        {"label": "2.5.3 Biobased Grote Proj.", "value": "Schaalsprong", "note": "Grootschalige biobased demo's binnen gezamenlijk €60 mln CE-plafond", "tone": "primary"},
                        {"label": "Biobased demo-let-op", "value": "Geen virgin biobased", "note": "Onder art. 47 AGVV (recycling) geen biobased grondstof tenzij biomassa-afval", "tone": "warning"}
                    ],
                    "callout": "Let op: bij overlappende fabriekswinst (energie vs. materiaal) kies je het thema met de hoogste CO₂-reductie."
                }
            },
            {
                "title": "3. Unieke 2026-Doorbraak: Keten-CO₂ Buiten Nederland",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §1.1 & §2.5.1",
                "spokenText": (
                    "Waar alle andere DEI+-thema's keihard eisen dat de CO₂-uitstoot in Nederland daalt, biedt "
                    "subthema twee punt vijf één een enorme kans: voor Circulaire economie algemeen telt ook "
                    "CO₂-reductie buiten Nederland mee! Denk aan het vermijden van primaire mijnbouw, plastic- of "
                    "staalproductie in het buitenland doordat jouw Nederlandse fabriek secundaire grondstoffen terugwint. "
                    "Voorwaarde blijft wel dat het project zelf fysiek in Nederland wordt uitgevoerd."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Internationale Keten-CO₂ & Nieuwe Scope 2026",
                    "subheading": "Wat in 2.5.1 wél meetelt en in andere DEI+-thema's niet",
                    "items": [
                        {"label": "Mondiale voetafdruk", "value": "Buiten NL telt mee!", "note": "Afgezet tegen gangbaar minder milieuvriendelijk alternatief (stand der techniek)", "tone": "success"},
                        {"label": "Uitvoeringslocatie", "value": "Wel in Nederland", "note": "De installatie of pilot zelf draait in Nederland (of BES-eilanden)", "tone": "primary"},
                        {"label": "Veenvervanging (2026)", "value": "Nu toegestaan", "note": "Uitzondering op landbouw/landgebruik-uitsluiting binnen 2.5.1", "tone": "success"},
                        {"label": "Voedingsmiddelen (2026)", "value": "Nu toegestaan", "note": "CO₂-reductie in voedingsketen/landgebruik toegelaten in CE algemeen", "tone": "primary"}
                    ],
                    "callout": "Onderbouw mondiale CO₂-winst altijd met een vergelijkende LCA volgens gangbare emissiefactoren."
                }
            },
            {
                "title": "4. Harde Grenzen: Afval-naar-Brandstof & SUP-Richtlijn",
                "durationSec": 70,
                "citation": "Handleiding DEI+ 2026, §2.5 & Richtlijn (EU) 2019/904",
                "spokenText": (
                    "Niet elk circulair plan mag meedoen. Onder artikel zevenenveertig AGVV voor afvalrecycling "
                    "verbiedt Brussel steun voor afvalverwijdering en verbranding of energiewinning uit afval. "
                    "Kunststofafval omzetten in vloeibare brandstoffen — de zogeheten recycled carbon fuels — "
                    "krijgt dus nul euro onder circulair. Ook verpakkingsoplossingen moeten voldoen aan de "
                    "Single-Use Plastics-richtlijn: focus op meervoudig hergebruik en voorkom zwerfafval."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Wat Niet Mag binnen Circulaire Economie",
                    "subheading": "AGVV art. 47 en EU-verpakkingsregels als harde afwijzingsgronden",
                    "items": [
                        {"label": "Afval → Brandstof", "value": "Uitgesloten (art. 47)", "note": "Geen recycled carbon fuels uit kunststofafval of afvalverbranding voor energie", "tone": "error"},
                        {"label": "Single-Use Plastics", "value": "Richtlijn 2019/904", "note": "Stimuleert meervoudig herbruikbaar ('multi-use'), geen wegwerpoplossing", "tone": "warning"},
                        {"label": "Meer hulpbronnenverbruik", "value": "Verboden", "note": "Steun mag niet aanzetten tot extra afvalproductie of grondstofuitputting", "tone": "error"},
                        {"label": "Eigen vs. derden-afval", "value": "Beide toegestaan", "note": "Zowel intern procesafval als ingezameld afval van derden komt in aanmerking", "tone": "success"}
                    ],
                    "callout": "Chemische recycling naar nieuwe grondstoffen of monomeren mag wél; verbranding of brandstof niet!"
                }
            },
            {
                "title": "5. Praktijkcases: Textielketen & 2027-Pivot",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §2.5.1 & §4.2",
                "spokenText": (
                    "Bekijk onze twee cases. In casus A investeert een middelgroot Brabants bedrijf vier miljoen "
                    "euro in chemische textiel-depolymerisatie. Omdat de grootste CO₂-reductie zit in vermeden "
                    "Aziatische polyesterproductie, pakt dit project dankzij subthema twee punt vijf één vijfenvijftig "
                    "procent steun: twee komma twee miljoen euro. In casus B voorkomen we in november 2026 dat een "
                    "veenvervanger te laat aanvraagt of te vroeg bestelt, en zetten we het dossier klaar voor 2027."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekencase & Overbruggingsstrategie 2026 → 2027",
                    "subheading": "Maximale subsidie bij art. 47 recycling én behoud van startverbod",
                    "items": [
                        {"label": "Casus A: Textielrecycling", "value": "€2.200.000 (55%)", "note": "€4,0M onder art. 47 AGVV (45% basis + 10% middelgroot MKB)", "tone": "success"},
                        {"label": "Ketenwinst-claim", "value": "Azië + NL LCA", "note": "Vermeden virgin grondstofproductie telt volledig mee via 2.5.1", "tone": "primary"},
                        {"label": "Casus B: Veenvervanger", "value": "€570.000 (60%)", "note": "€950k pilot in NH; in nov '26 uitgesteld naar 2027-openstelling", "tone": "warning"},
                        {"label": "Brugfinanciering", "value": "WBSO + MIA\\Vamil", "note": "WBSO voor directe R&D-uren; MIA op andere circulaire assets apart checken", "tone": "neutral"}
                    ],
                    "callout": "Eén getekende machine-order tijdens de december-wachttijd vernietigt het hele €570k-voordeel voor 2027!"
                }
            },
            {
                "title": "6. Adviesworkflow Richting de 2027-Openstelling",
                "durationSec": 70,
                "citation": "RVO.nl/dei & Adviespraktijk Q4 2026",
                "spokenText": (
                    "Wat doe je vandaag met een circulaire klant? Eerst zet je alle inkoopbeslissingen op pauze "
                    "of onder expliciet subsidievoorbehoud. Daarna bouw je tussen december en het voorjaar een "
                    "ijzersterk dossier: laat de internationale keten-CO₂ doorrekenen, toets je plan via het RVO "
                    "Projectidee en regel alle OIM-documenten en machtigingen alvast. Zodra het 2027-loket opengaat, "
                    "druk je op dag één op verzenden."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappenplan naar de 2027-Ronde",
                    "subheading": "Zo benut je de budgetuitputting als voorsprong",
                    "items": [
                        {"label": "1. Parkeer verplichtingen", "value": "Direct borgen", "note": "Geen bindende orders tekenen tot na indiening in 2027", "tone": "error"},
                        {"label": "2. LCA & Keten-CO₂", "value": "Mondiaal model", "note": "Kwantificeer buitenlandse grondstofwinst t.o.v. stand der techniek", "tone": "primary"},
                        {"label": "3. RVO Projectidee", "value": "Q1 voorcheck", "note": "Valideer 2.5.1/2.5.2-fit en art. 47 recyclingcriteria bij RVO", "tone": "success"},
                        {"label": "4. Dag-1 indiening", "value": "Eerste in de rij", "note": "Volledig eLoket-pakket inclusief OIM en organogram direct bij opening", "tone": "neutral"}
                    ],
                    "callout": "Wie pas bij de 2027-persverklaring begint met schrijven, staat al achteraan bij €60 mln."
                }
            }
        ],
        "quiz": [
            {
                "question": "Wat is de actuele budgetstatus van DEI+ Circulaire economie (€60 mln) per eind november / begin december 2026, hoewel het loket formeel t/m 17 december 2026 open staat?",
                "options": [
                    "Het budget is op 18 november 2026 volledig uitgeput; nieuwe aanvragen worden afgewezen en moeten voorsorteren op de 2027-ronde.",
                    "Er is nog €40 miljoen over, dus december-aanvragen maken hoge kans.",
                    "Het budget is verhoogd naar €150 miljoen tot eind januari 2027.",
                    "Alleen grote ondernemingen mogen in december nog indienen."
                ],
                "correct": 0,
                "explanation": "Op 18 november 2026 meldde RVO dat het €60 mln-budget voor DEI+ Circulaire economie en grootschalige biobased projecten volledig is uitgeput; nieuwe 2026-aanvragen worden afgewezen.",
                "citation": "RVO.nl/dei/circulaire-economie (Update 18-11-2026)"
            },
            {
                "question": "Welke unieke regel geldt binnen DEI+ subthema 2.5.1 (Circulaire economie algemeen) voor de locatie van de CO₂-reductie?",
                "options": [
                    "Alleen CO₂-reductie binnen de gemeentegrenzen van de fabriek telt mee.",
                    "CO₂-reductie buiten Nederland (in de mondiale grondstoffen- en productieketen) mag wél meetellen, mits het project in Nederland wordt uitgevoerd.",
                    "Het project moet fysiek buiten Europa plaatsvinden om subsidie te krijgen.",
                    "CO₂-reductie hoeft onder Circulaire economie helemaal niet te worden berekend."
                ],
                "correct": 1,
                "explanation": "Alleen in subthema 2.5.1 mag ook CO₂-reductie buiten Nederland meetellen via een mondiale voetafdrukvergelijking tegen het gangbare alternatief, zolang het project zelf in Nederland wordt uitgevoerd.",
                "citation": "Handleiding DEI+ 2026, §1.1 & §2.5.1"
            },
            {
                "question": "Welk type circulaire innovatie is onder artikel 47 AGVV (afvalrecycling in DEI+ CE) expliciet uitgesloten van demonstratiesubsidie?",
                "options": [
                    "Mechanische en chemische recycling van afval van derden naar nieuwe grondstoffen.",
                    "Hergebruik van industriële reststromen in hoogwaardige bouwmaterialen.",
                    "Het verwerken van kunststofafval tot brandstoffen (recycled carbon fuels) of verbranding voor energieproductie.",
                    "Projecten rondom veenvervanging in de substraatketen."
                ],
                "correct": 2,
                "explanation": "Onder art. 47 AGVV is er geen steun voor afvalverwijdering of nuttige toepassing van afval voor energieproductie, zoals het maken van brandstoffen uit kunststofafval (recycled carbon fuels).",
                "citation": "Handleiding DEI+ 2026, §2.5"
            },
            {
                "question": "Welke twee in 2026 verruimde onderwerpen in de sector 'landbouw en landgebruik' zijn expliciet wél toegelaten binnen subthema 2.5.1 (Circulaire economie algemeen)?",
                "options": [
                    "Standaard trekkervervanging en kunstmeststrooiers.",
                    "Visserijvaartuigen en veevoertransport.",
                    "Glastuinbouw-LED-verlichting en dieselaggregaten.",
                    "Veenvervanging en projecten in de voedingsmiddelenindustrie."
                ],
                "correct": 3,
                "explanation": "In de 2026-openstelling zijn projecten rond veenvervanging en projecten in de voedingsmiddelenindustrie met CO₂-reductie in 'landbouw en landgebruik' wél toegestaan binnen 2.5.1.",
                "citation": "Handleiding DEI+ 2026, §1.2 & §2.5.1"
            },
            {
                "question": "Een klant wil wegens de budgetuitputting van november 2026 alvast de recyclingmachine bestellen en in 2027 alsnog DEI+ CE aanvragen. Wat is je dringende advies?",
                "options": [
                    "Doen, want de drie-maanden-regel van EIA geldt ook bij budgetuitputting van DEI+.",
                    "Wel alvast 50% aanbetalen zodat de factuurdatum in 2027 valt.",
                    "Niet doen: ook bij budgetuitputting vernietigt een bestelling vóór de 2027-indiening het verplichte stimulerend effect.",
                    "Alleen het contract tekenen zonder aanbetaling."
                ],
                "correct": 2,
                "explanation": "Elke onomkeerbare verplichting (getekend contract of bestelling zonder ontbindende voorwaarde) vóór het indienen van de nieuwe 2027-aanvraag maakt het project voor altijd niet-subsidiabel onder DEI+.",
                "citation": "Handleiding DEI+ 2026, §3.1"
            },
            {
                "question": "Met welk Nationaal Groeifondsprogramma deelt DEI+ Circulaire Economie (2.5.2 / 2.5.3) een specifieke €22 mln-financieringslijn?",
                "options": [
                    "GroenvermogenNL (Waterstof)",
                    "Deltaplan Agrarisch Waterbeheer",
                    "Einstein Telescope",
                    "BioBased Circular (biogebaseerde polyesters uit koolhydraatrijke grondstoffen)"
                ],
                "correct": 3,
                "explanation": "Het Nationaal Groeifondsprogramma BioBased Circular financiert €22 miljoen voor projecten gericht op polyesters en bouwstenen uit biogebaseerde koolhydraatrijke grondstoffen binnen subthema's 2.5.2 en 2.5.3.",
                "citation": "RVO.nl/dei/biobased-circular"
            }
        ],
        "onePager": [
            {"title": "Status Eind 2026", "body": "€60 mln budget CE (16 jun – 17 dec 2026) is sinds 18 nov 2026 uitgeput → direct voorsorteren op de 2027-ronde!"},
            {"title": "Keten-CO₂ Buiten NL", "body": "Uniek in 2.5.1: ook internationale CO₂-reductie bij grondstoffen/productie telt mee via mondiale voetafdrukvergelijking."},
            {"title": "Uitvoeringsplaats", "body": "De pilot of demonstratie zelf moet wel aantoonbaar in Nederland (of BES-eilanden) worden uitgevoerd."},
            {"title": "Biobased Circular", "body": "Subthema's 2.5.2 en 2.5.3 richten zich op biobased polyesters uit koolhydraatrijke grondstoffen (NGF €22 mln)."},
            {"title": "2026-Verruiming", "body": "Veenvervanging en voedingsmiddelenindustrie (sector landbouw/landgebruik) zijn in 2026 expliciet toegelaten onder 2.5.1."},
            {"title": "Art. 47 AGVV Grenzen", "body": "Eigen en derden-afval toegestaan; géén steun voor verbranding, afvalverwijdering of brandstoffen uit plastic (RCF)."},
            {"title": "SUP-Richtlijn", "body": "Verpakkingsprojecten moeten voldoen aan EU-richtlijn 2019/904 en stimuleren tot hergebruik (multi-use)."},
            {"title": "Overbrugging 2027", "body": "Houd bestellingen aan (geen onomkeerbare verplichting!), benut WBSO voor R&D-uren en wees dag-1 klaar in 2027."}
        ]
    },
    {
        "id": 84,
        "code": "Module 84",
        "scheme": "DEI+",
        "track": "DEI+ Piloten, Thema's & CE-Keten",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst / Themabudget",
        "title": "DEI+ Aardgasloze Woningen, Wijken & Utiliteitsgebouwen (Plafond €1 mln)",
        "durationSec": 425,
        "durationLabel": "7:05",
        "estManualReadMin": 55,
        "teams": ["Wonen", "Vastgoed", "Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Handleiding DEI+ 2026, §2.7 (Verduurzaming gebouwde omgeving); RVO.nl/dei/verduurzaming-gebouwde-omgeving",
        "legalBasis": "Regeling nationale EZ-, LVVN- en KGG-subsidies § 4.2.10; Stcrt. 2025 nr. 43110; AGVV art. 25, 36, 38bis & 41",
        "context": {
            "policyWhy": (
                "Om vóór 2030 richting 200.000 verduurzaamde woningen per jaar en 15% aardgasvrije utiliteitsbouw te "
                "versnellen, moet renovatie drastisch goedkoper, sneller en met minder overlast voor bewoners. "
                "Het thema Verduurzaming gebouwde omgeving (tot 2026 bekend als Aardgasloze gebouwde omgeving) "
                "stimuleert praktijkpilots en wijk- of gebouwdemonstraties tot €1 miljoen subsidie per project."
            ),
            "clientSignals": [
                "\"We hebben een prefab renovatiesysteem voor jaren-'70 flats dat de bouwtijd halveert\" → Ideale match voor DEI+ Verduurzaming gebouwde omgeving!",
                "\"Onze software helpt bewoners in een wijk om gezamenlijk gaspieken te verlagen, maar bespaart zelf geen directe kWh\" → In 2.7 zijn randvoorwaardelijke innovaties met indirecte CO₂-reductie wél subsidiabel!",
                "\"Een woningcorporatie of vastgoedeigenaar wil als eindgebruiker vijf miljoen subsidie aanvragen voor een wijkdemo\" → Let op het specifieke plafond van €1 miljoen per project!",
                "\"We zoeken subsidie voor het graven van het standaard warmtenet in een nieuwbouwwijk\" → Nieuwbouw zonder bestaand verduurzamingsprobleem of reguliere infra is uitgesloten.",
                "\"De gemeente wil het consortium leiden en zelf 40% van de subsidie ontvangen\" → Gemeenten mogen wel partner zijn, maar ontvangen zelf €0 cash uit DEI+.",
                "\"Waarom staat het loket niet meer als 'Aardgasloze gebouwde omgeving' op RVO?\" → Sinds januari 2026 hernoemd naar 'DEI+: Verduurzaming gebouwde omgeving' (€6 mln budget)."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Pilot in Woningbouw (Randvoorwaardelijk)",
                    "title": "Prefab modulaire energie-gevelmodule met integrale bewonersapp voor 24 portiekwoningen",
                    "sector": "Wonen / Bouwtechnologie (Klein MKB + Installateur)",
                    "investment": "€1.200.000 pilotkosten voor engineering, prototype-modules, praktijkplaatsing in 1 blok en gebruiksdata-validatie",
                    "calculation": "Art. 25 AGVV pilot: 45% klein MKB + 15% samenwerking = 60% over €1.200.000 = €720.000 (binnen €1 mln plafond)",
                    "outcome": "€720.000 cash-subsidie + sociale acceptatie-onderbouwing klaar voor opschaling naar 2.000 corporatiewoningen."
                },
                {
                    "label": "Casus B — Utiliteitsdemonstratie (Plafondcheck €1 mln)",
                    "title": "Aquathermie- en faseovergangsbuffer (PCM) voor aardgasvrije zorgcampus in Utrecht",
                    "sector": "Vastgoed / Zorgvastgoed (Middelgroot MKB + Exploitant)",
                    "investment": "€2.800.000 meerkosten voor innovatief PCM-seizoensbuffersysteem in bestaande utiliteitsgebouwen",
                    "calculation": "45% over €2,8 mln zou €1,26 mln zijn, maar afgetopt op het harde themaplafond van €1.000.000",
                    "outcome": "€1.000.000 maximale DEI+-subsidie; adviseur combineert resterend deel slim met EIA voor het vastgoedbedrijf."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Valkuil #1",
                    "title": "Rekenfout met het reguliere €25/€30 mln plafond",
                    "risk": "Adviseurs begroten miljoenen aan subsidie voor een groot wijkproject, maar thema 2.7 kent een absoluut maximum van €1 miljoen voor zowel pilot als demo.",
                    "recovery": "Begrens de businesscase vooraf op €1 mln cash en onderzoek bij grotere wijkprojecten alternatieven zoals WIS, DUMAVA of MOOI."
                },
                {
                    "rank": "Valkuil #2",
                    "title": "Vergeten van de sociaal-maatschappelijke component",
                    "risk": "Vooral bij woningen en wijken eist RVO uitleg over bewonersacceptatie, ontzorging en hoe opschaling zonder weerstand plaatsvindt.",
                    "recovery": "Neem in het projectplan een apart werkpakket of paragraaf op voor bewonerscommunicatie, gebruiksgedrag en opschaalbaarheid."
                },
                {
                    "rank": "Valkuil #3",
                    "title": "Overheidspartners of standaard renovatie begroten",
                    "risk": "Gemeenten op de loonlijst zetten in de DEI+-begroting of standaard isolatie/HR++-glas zonder innovatiegraad indienen leidt tot afwijzing.",
                    "recovery": "Laat ondernemingen of marktactieve corporaties de subsidiabele kosten dragen en bewijs waarom het concept sneller, goedkoper of integraler is dan de NL-standaard."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 — Check Thema-Naam, Budget & €1 mln Plafond",
                    "detail": "Selecteer DEI+ Verduurzaming gebouwde omgeving (2.7; €6 mln 2026-budget) en toets of het benodigde steunbedrag past binnen het €1 mln-plafond."
                },
                {
                    "step": "Stap 2 — Beoordeel Bestaande Bouw & Innovatiedoel",
                    "detail": "Toon aan dat het project bijdraagt aan lagere kosten, kwaliteitsbehoud/-verbetering of versnelde opschaling naar CO₂-arme woningen, utiliteit of wijken."
                },
                {
                    "step": "Stap 3 — Onderbouw Indirecte CO₂ & Bewonersfactor",
                    "detail": "Kwantificeer bij randvoorwaardelijke innovaties de indirecte 10-jaars CO₂-reductie én adresseer expliciet de sociaal-psychologische adoptiefactor."
                },
                {
                    "step": "Stap 4 — Check Stapeling Vastgoed (EIA / DUMAVA)",
                    "detail": "Toets bij maatschappelijk vastgoed of DUMAVA of EIA naast/in plaats van DEI+ 2.7 financieel en procestechnisch gunstiger uitpakt."
                }
            ],
            "nlBestPractice": (
                "Positioneer een 2.7-aanvraag altijd vanuit opschalingskracht in bestaande bouw — koppel technische "
                "kostenreductie per woning of vierkante meter BVO direct aan bewonersontzorging en valideer het "
                "€1 mln-subsidieplafond vóór het optuigen van een duur wijkconsortium."
            ),
            "stackingLinks": [
                {"label": "Commercieel vastgoed: vul eigen aandeel aan met EIA", "relation": "Combineren", "targetModuleId": 1},
                {"label": "Vergelijk met alle andere DEI+ 2026-thema's (bv. Flexibilisering 2.3)", "relation": "Vervolgstap", "targetModuleId": 82},
                {"label": "Hoe plan je kasstromen en 90%-voorschotten over 4 jaar?", "relation": "Vervolgstap", "targetModuleId": 92}
            ]
        },
        "scenes": [
            {
                "title": "1. Van 'Aardgasloos' naar 'Verduurzaming Gebouwde Omgeving'",
                "durationSec": 70,
                "citation": "Staatscourant 2025, 43110 & RVO.nl/dei/verduurzaming-gebouwde-omgeving",
                "spokenText": (
                    "Wie zoekt op Aardgasloze gebouwde omgeving komt in 2026 uit bij het hernoemde thema: "
                    "DEI+ Verduurzaming gebouwde omgeving, hoofdstuk twee punt zeven. De inhoudelijke kern bleef "
                    "gelijk, maar de spelregels verdienen precisie. Het totaalbudget voor 2026 was zes miljoen euro, "
                    "met als belangrijkste afwijking van de reguliere DEI+: het projectplafond bedraagt maximaal één "
                    "miljoen euro voor zowel pilot- als demonstratieprojecten."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "DEI+ Thema 2.7 Kerncijfers 2026",
                    "subheading": "Specifieke kaders voor woningen, woongebouwen, utiliteitsgebouwen en wijken",
                    "items": [
                        {"label": "Nieuwe naam 2026", "value": "Gebouwde Omgeving", "note": "Voorheen 'Aardgasloze gebouwde omgeving' (Stcrt. 2025, 43110)", "tone": "primary"},
                        {"label": "Plafond Pilot & Demo", "value": "Max. €1 miljoen", "note": "Let op: veel lager dan de reguliere €25M / €30M plafonds!", "tone": "warning"},
                        {"label": "Totaalbudget 2026", "value": "€6 miljoen", "note": "Openstelling 27 januari – 27 augustus 2026", "tone": "neutral"},
                        {"label": "Doelhorizon NL", "value": "200k woningen/jr", "note": "Plus 15% utiliteitsbouw aardgasvrij richting 2030", "tone": "success"}
                    ],
                    "callout": "Past je wijk-warmtenet of grootschalige energieopslag beter in thema 2.2/2.3? Check of het daar (tot €30 mln) past!"
                }
            },
            {
                "title": "2. Drie Inhoudelijke Pijlers & Bestaande Bouw",
                "durationSec": 70,
                "citation": "Handleiding DEI+ 2026, §2.7",
                "spokenText": (
                    "Waarvoor geeft RVO precies subsidie in dit thema? De focus ligt op bestaande woningen, "
                    "woongebouwen, utiliteitsgebouwen zoals kantoren of zorgcomplexen, en hele wijken. Jouw "
                    "innovatie moet aantoonbaar bijdragen aan minimaal één van drie doelen: de overgang naar "
                    "CO₂-arme gebouwen tegen zo laag mogelijke kosten, het behouden of verbeteren van technische "
                    "en esthetische kwaliteit, of het drastisch sneller en grootschaliger verduurzamen."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "De 3 Doelstellingen in Thema 2.7",
                    "subheading": "Innovatie in bestaande woningen, woongebouwen, utiliteit en wijken",
                    "items": [
                        {"label": "1. Kostenreductie", "value": "Laagste kosten", "note": "Doorbraak die aardgasvrije renovatie financieel haalbaarder maakt", "tone": "primary"},
                        {"label": "2. Kwaliteit & Esthetiek", "value": "Behouden/verbeteren", "note": "Technische, bouwfysische, functionele én schoonheidskwaliteit borgen", "tone": "success"},
                        {"label": "3. Snelheid & Schaal", "value": "Industrialisatie", "note": "Bestaande bouw veel sneller en op grotere schaal CO₂-arm maken", "tone": "primary"},
                        {"label": "Representatieve test", "value": "Echte gebouwen", "note": "Prototypes plaatsen en meten in reële woning- of wijkomgeving", "tone": "neutral"}
                    ],
                    "callout": "Standaard verduurzaming (zoals reguliere dakisolatie of gewone warmtepomp) valt buiten DEI+ — kies daarvoor ISDE/DUMAVA."
                }
            },
            {
                "title": "3. Randvoorwaardelijke Innovaties & Sociale Component",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §1.1 & §2.7",
                "spokenText": (
                    "Een enorme troef binnen thema twee punt zeven is dat ook randvoorwaardelijke demonstraties "
                    "met indirecte CO₂-reductie in aanmerking komen. Denk aan digitale inregelsoftware, "
                    "woningscans, slimme ontzorgingsconcepten of nieuwe montage-oplossingen die bewonersoverlast "
                    "wegnemen. RVO vraagt hierbij expliciet om aandacht voor de sociaal-psychologische component: "
                    "waarom zeggen bewoners of gebouwbeheerders straks massaal ja tegen deze aanpak?"
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Uniek in 2.7: Indirecte CO₂ & Bewonersfactor",
                    "subheading": "Ook systeem- en procesinnovaties in de bouwketen maken kans",
                    "items": [
                        {"label": "Randvoorwaardelijke demo", "value": "Toegestaan in 2.7", "note": "Indirecte CO₂-reductie is expliciet toegelaten voor zowel pilots als demo's", "tone": "success"},
                        {"label": "Sociaal / psychologisch", "value": "Verplicht toetsen", "note": "Adresseer bewonersacceptatie, wooncomfort, geluid en keuzeproces", "tone": "primary"},
                        {"label": "Eindgebruikers", "value": "Bedrijven & corporaties", "note": "Ondernemingen in NL/BES; check bij corporaties de marktactiviteit/staatssteun", "tone": "neutral"},
                        {"label": "Gemeente in wijk", "value": "Partner zonder cash", "note": "Gemeenten en provincies mogen meedoen als aanjager, maar ontvangen €0 DEI+", "tone": "warning"}
                    ],
                    "callout": "Een technisch briljant gevelconcept zonder acceptatie- en financieringsplan voor de VvE of bewoner scoort onvoldoende."
                }
            },
            {
                "title": "4. Praktijkcases: Portiekflats vs. Utiliteitscampus",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §2.7 & §4.1",
                "spokenText": (
                    "Laten we twee typische gebouwde-omgeving-cases doorrekenen. In casus A ontwikkelt een klein "
                    "bouwtechnisch MKB-bedrijf samen met een installateur een prefab gevel-energiehub voor "
                    "vierentwintig portiekwoningen. Met zestig procent pilotsteun op één komma twee miljoen euro "
                    "ontvangen zij zevenhonderdtwintigduizend euro. In casus B vraagt een middelgrote zorgcampus "
                    "demonstratiesubsidie aan: vijfenveertig procent op twee komma acht miljoen euro komt uit op "
                    "één komma zesentwintig miljoen, maar wordt afgetopt op het harde één-miljoenplafond."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekenvoorbeelden Woningbouw & Utiliteit",
                    "subheading": "Hoe het €1 miljoen-plafond doorwerkt bij grotere gebouwdemonstraties",
                    "items": [
                        {"label": "Casus A: Prefab Flats", "value": "€720.000 (60%)", "note": "€1,2M pilot (45% klein MKB + 15% samenwerking); past onder €1 mln grens", "tone": "success"},
                        {"label": "Casus B: Zorgcampus Demo", "value": "€1.000.000 (afgetopt)", "note": "45% × €2,8M = €1,26M, maar begrensd door €1,0M themaplafond", "tone": "warning"},
                        {"label": "Gebouw-infra uitsluiting", "value": "Check scheiding", "note": "Reguliere wijk-energie-infrastructuur sec is uitgesloten in DEI+", "tone": "error"},
                        {"label": "Fiscale aanvulling", "value": "EIA (vastgoed-BV)", "note": "Restant-investering van Vpb-plichtige eigenaar toetsen op Energielijst", "tone": "primary"}
                    ],
                    "callout": "Bij zorg- of onderwijsgebouwen (geen Vpb): vergelijk altijd op voorhand met DUMAVA (20–40%)!"
                }
            },
            {
                "title": "5. Afbakening met Energie-Infra, DUMAVA en ISDE",
                "durationSec": 70,
                "citation": "RVO.nl/dei/verduurzaming-gebouwde-omgeving & Handleiding §1.2",
                "spokenText": (
                    "Pas op voor verkeerde loketten in de bouw- en vastgoedsector. Is de techniek voor een school, "
                    "ziekenhuis of gemeentehuis al marktrijp? Dan hoort het thuis in DUMAVA of ISDE Zakelijk, "
                    "niet in DEI+. En let op de afbakening met infrastructuur: het aanleggen van generieke "
                    "elektriciteits-, gas- of warmtenetten voor gebouwverduurzaming is uitgesloten van DEI+. "
                    "Alleen innovatieve gebouw- of wijkgebonden techniek op TRL zes tot acht hoort hier."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Afbakening in de Gebouwde Omgeving",
                    "subheading": "Wanneer kies je DEI+ 2.7 en wanneer juist DUMAVA, ISDE of EIA?",
                    "items": [
                        {"label": "Bewezen maatschappelijk vastgoed", "value": "Kies DUMAVA", "note": "Scholen, zorg, overheid zonder nieuwe techniek horen bij DUMAVA", "tone": "warning"},
                        {"label": "Standaard zakelijke warmtepomp", "value": "ISDE of EIA", "note": "Marktrijpe installaties (TRL 9) vallen buiten DEI+ 2.7", "tone": "warning"},
                        {"label": "Infra voor gebouwen", "value": "Uitgesloten in DEI+", "note": "Puur kabel-, buis- of warmtenetaanleg krijgt geen DEI+-steun", "tone": "error"},
                        {"label": "Nieuw wijk-/bouwconcept", "value": "DEI+ 2.7 (TRL 6–8)", "note": "Bewezen innovatiesprong in kosten, bouwsnelheid of schaalbaarheid", "tone": "success"}
                    ],
                    "callout": "Combineer nooit blind: kijk wie investeert (Vpb-plichtig of maatschappelijk) en op welke TRL het concept zit."
                }
            },
            {
                "title": "6. Adviesworkflow Gebouwde Omgeving",
                "durationSec": 65,
                "citation": "Handleiding DEI+ 2026, §2.7 & §5",
                "spokenText": (
                    "Kortom, hoe begeleid je een bouw-, woning- of vastgoedklant naar DEI+ twee punt zeven? "
                    "Check eerst de TRL en het plafond van één miljoen euro. Zorg vervolgens dat een onderneming "
                    "of commercieel handelende entiteit als penvoerder optreedt en leg de indirecte én "
                    "maatschappelijke impact vast. Vraag bij twijfel tussen thema twee punt zeven en twee punt drie "
                    "altijd eerst een RVO Projectidee aan."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4 Stappen voor DEI+ Gebouwde Omgeving",
                    "subheading": "Van conceptcheck tot kansrijke aanvraag binnen het €6 mln loket",
                    "items": [
                        {"label": "1. Plafond & TRL toetsen", "value": "Max. €1 mln / TRL 6–8", "note": "Bevestig dat €1 mln genoeg hefboom geeft en techniek innovatief is", "tone": "primary"},
                        {"label": "2. Aanvrager structureren", "value": "Onderneming voorop", "note": "Bouwer, installateur of ondernemende vastgoedpartij als penvoerder", "tone": "success"},
                        {"label": "3. Sociale & schaal-paragraaf", "value": "10-jaars uitrol", "note": "Onderbouw kostenreductie per woning/m² én bewonersadoptie", "tone": "primary"},
                        {"label": "4. RVO-projectidee check", "value": "Loketkeuze toetsen", "note": "Voorkom verwarring tussen 2.7 (Gebouwd) en 2.3 (Flexibilisering)", "tone": "neutral"}
                    ],
                    "callout": "Met slechts €6 mln budget voor heel Nederland is snel en foutloos indienen vanaf openstelling essentieel."
                }
            }
        ],
        "quiz": [
            {
                "question": "Wat is het maximale subsidiebedrag per project binnen het thema DEI+ Verduurzaming gebouwde omgeving (2.7) in 2026?",
                "options": [
                    "€1 miljoen voor zowel pilot- als demonstratieprojecten.",
                    "€25 miljoen voor pilots en €30 miljoen voor demonstraties.",
                    "€350.000 per consortium.",
                    "€6 miljoen per project."
                ],
                "correct": 0,
                "explanation": "In tegenstelling tot de reguliere DEI+ (€25M / €30M) geldt voor Verduurzaming gebouwde omgeving een plafond van €1 miljoen per project voor zowel pilots als demonstraties (op een totaal 2026-budget van €6 mln).",
                "citation": "RVO.nl/dei/verduurzaming-gebouwde-omgeving"
            },
            {
                "question": "Welke bijzondere regel geldt binnen DEI+ Thema 2.7 voor de manier waarop de CO₂-reductie wordt gerealiseerd?",
                "options": [
                    "Alleen directe gasbesparing in dezelfde ketel telt mee.",
                    "Zowel voor pilotprojecten als voor demonstratieprojecten van randvoorwaardelijke innovaties is een indirecte bijdrage aan CO₂-reductie toegestaan.",
                    "CO₂-reductie is alleen geldig bij nieuwbouwwoningen zonder energielabel.",
                    "Alleen elektriciteitsbesparing in datacenters komt in aanmerking."
                ],
                "correct": 1,
                "explanation": "Thema 2.7 laat zowel bij pilots als bij demonstraties van randvoorwaardelijke innovaties een indirecte bijdrage aan CO₂-reductie toe, mits waar mogelijk kwantitatief onderbouwd.",
                "citation": "Handleiding DEI+ 2026, §1.1 & §2.7"
            },
            {
                "question": "Een gemeente wil meedoen in een DEI+ 2.7 wijkproject om een innovatieve warmteoplossing bij 50 woningen te testen. Welke rol mag de gemeente vervullen?",
                "options": [
                    "De gemeente mag deelnemen in het samenwerkingsverband als partner, maar ontvangt zelf geen DEI+-subsidie.",
                    "De gemeente moet verplicht penvoerder zijn en ontvangt 80% subsidie.",
                    "Gemeenten zijn volledig verboden als betrokken partij bij DEI+.",
                    "Gemeenten ontvangen alleen subsidie onder het €25 mln testinfrastructuur-loket."
                ],
                "correct": 0,
                "explanation": "Gemeenten en provincies mogen als partner of aanjager deelnemen in een DEI+-consortium, maar ontvangen zelf geen cash-subsidie uit DEI+ (waterschappen vormen onder voorwaarden een uitzondering).",
                "citation": "Handleiding DEI+ 2026, §3.1"
            },
            {
                "question": "Welk onderdeel moet in een DEI+ 2.7-projectplan (Gebouwde Omgeving) verplicht worden geadresseerd naast de techniek en het 10-jaars opschalingspotentieel?",
                "options": [
                    "De maatschappelijke (sociaal-psychologische) component voor bewoners/gebruikers bij opschaling.",
                    "Een verplichte garantie dat alle bewoners binnen 1 maand overstappen op waterstof.",
                    "Een bewijs dat het pand jonger is dan 5 jaar.",
                    "Een accountantsverklaring al vóór het indienen van de aanvraag."
                ],
                "correct": 0,
                "explanation": "RVO vraagt bij Gebouwde Omgeving specifiek om het adresseren van de maatschappelijke (sociaal/psychologische) component, omdat acceptatie door bewoners en gebouweigenaren cruciaal is voor opschaling.",
                "citation": "Handleiding DEI+ 2026, §2.7"
            },
            {
                "question": "Een schoolbestuur wil zonnepanelen, HR++-glas en een standaard luchtwarmtepomp plaatsen om een bestaand schoolgebouw aardgasvrij te maken. Past dit in DEI+ 2.7?",
                "options": [
                    "Ja, mits het project onder €1 miljoen blijft.",
                    "Alleen als de gemeente de volledige factuur betaalt.",
                    "Ja, want scholen vallen automatisch onder pilotprojecten.",
                    "Nee, het gaat om bewezen marktrijpe technieken zonder innovatiegraad; hiervoor is DUMAVA (of ISDE) aangewezen."
                ],
                "correct": 3,
                "explanation": "Bewezen, marktrijpe verduurzamingsmaatregelen aan maatschappelijk vastgoed missen de vereiste innovatiegraad voor DEI+ en horen thuis in regelingen zoals DUMAVA of ISDE.",
                "citation": "Handleiding DEI+ 2026, §1.2 & §2.7"
            },
            {
                "question": "Welke kostenpost in de gebouwde omgeving is in de reguliere DEI+ en Thema 2.7 expliciet uitgesloten van subsidie?",
                "options": [
                    "Prefab renovatiemodules voor bestaande portiekwoningen.",
                    "Pilotprojecten voor thermische energieopslag achter de meter.",
                    "Puur het aanleggen van energie-infrastructuur (zoals gas-, warmte- of elektriciteitsleidingen) voor het verduurzamen van woningen, gebouwen en wijken.",
                    "Digitale sturingssystemen om netcongestie in een utiliteitsgebouw op te lossen."
                ],
                "correct": 2,
                "explanation": "Hoofdstuk 1.2 / RVO-voorwaarden sluiten expliciet energie-infrastructuur voor elektriciteit, gas, CO₂, waterstof en infrastructuur voor het verduurzamen van woningen, gebouwen en wijken uit van DEI+.",
                "citation": "RVO.nl/dei/energie-en-klimaatinnovaties"
            }
        ],
        "onePager": [
            {"title": "Naam & Budget 2026", "body": "DEI+ Verduurzaming gebouwde omgeving (voorheen Aardgasloze gebouwde omgeving): €6 mln budget (27 jan – 27 aug 2026)."},
            {"title": "Hard Plafond: €1 mln", "body": "Zowel pilotprojecten als demonstratieprojecten ontvangen in Thema 2.7 maximaal €1 miljoen subsidie."},
            {"title": "Doelgroep Gebouwen", "body": "Bestaande woningen, woongebouwen, utiliteitsgebouwen en wijken sneller, goedkoper en met kwaliteitsbehoud CO₂-arm maken."},
            {"title": "Indirecte CO₂ Mag", "body": "Pilots én demonstraties van randvoorwaardelijke innovaties mogen indirecte CO₂-reductie kwantitatief onderbouwen."},
            {"title": "Sociale Component", "body": "Adresseer bewonersacceptatie, ontzorging en gedragsaspecten om opschaling richting 200.000 woningen/jaar geloofwaardig te maken."},
            {"title": "Overheden in Consortium", "body": "Gemeenten en provincies mogen deelnemen in een consortium, maar ontvangen zelf €0 subsidie uit DEI+."},
            {"title": "Infra Uitgesloten", "body": "Generieke energie- en wijkwarmtenet-infrastructuur voor verduurzaming van gebouwen komt niet in aanmerking."},
            {"title": "Afbakening Vastgoed", "body": "Marktrijp maatschappelijk vastgoed → DUMAVA; commerciële vastgoed-BV → check aanvullend EIA of ISDE Zakelijk."}
        ]
    }
])

MODULES.extend([
    {
        "id": 85,
        "code": "Module 85",
        "scheme": "DEI+",
        "track": "DEI+ Piloten, Thema's & CE-Keten",
        "level": "Specialist",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst / Themabudget",
        "title": "DEI+ Waterstof, CCUS, Groene Chemie & Negatieve Emissies (Industriële Pilots)",
        "durationSec": 465,
        "durationLabel": "7:45",
        "estManualReadMin": 70,
        "teams": ["Industrie", "Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Handleiding DEI+ 2026, §2.6 (CCUS) & §2.9 (Waterstof en groene chemie); RVO.nl/dei/waterstof-en-groene-chemie",
        "legalBasis": "Regeling nationale EZ-, LVVN- en KGG-subsidies § 4.2.10; GroenvermogenNL; AGVV art. 25, 36, 41 & 47",
        "context": {
            "policyWhy": (
                "Zware energie-intensieve industrie en basischemie kunnen niet volledig direct elektrificeren. "
                "Daarom financiert DEI+ enerzijds via GroenvermogenNL (€38 miljoen apart budget) pilots en demonstraties "
                "voor groene waterstof en duurzame moleculen, en anderzijds binnen CC(U)S zowel CO₂-afvang, -gebruik "
                "(CCU) en -opslag (CCS) als permanente negatieve emissies via directe luchtafvang (DACCS) of biomassa (BECCS)."
            ),
            "clientSignals": [
                "\"We testen een nieuwe AEM-elektrolyser of ammoniak-kraker voor groene waterstofopslag\" → Thema 2.9 Waterstof en groene chemie (GroenvermogenNL €38 mln)!",
                "\"We vangen biogene CO₂ af uit onze vergister en leggen die blijvend vast in circulair beton\" → CCU / negatieve emissies onder Thema 2.6 CC(U)S (art. 36/47 AGVV)!",
                "\"Onze chemische plant wil fossiele nafta vervangen door elektrochemisch geproduceerde e-methanol\" → Groene chemie onder Thema 2.9 (pilots met indirecte CO₂ ook toegestaan!).",
                "\"We willen bewezen blauwe waterstof of standaard CCS-compressoren plaatsen met VEKI\" → Let op: VEKI sluit CCUS en blauwe waterstof uit; kijk voor innovatie naar DEI+ 2.6!",
                "\"We gebruiken afgevangen CO₂ om daarna kunstmest of kortlevende frisdrank mee te maken\" → Pas op: als de CO₂ snel weer vrijkomt, ontbreekt netto CO₂-reductie voor CCU!",
                "\"We leggen een openbaar waterstofpijpleidingnetwerk aan tussen drie fabrieken\" → Pijpleiding-infra sec valt buiten DEI+; verken VEKI waterstof-infra of OWE."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Groene Waterstofpilot (Thema 2.9)",
                    "title": "Modulaire 5 MW AEM-elektrolyser met dynamische windkoppeling in de Eemshaven",
                    "sector": "Industrie / Energie & Chemie (Middelgroot MKB + Kennisinstelling)",
                    "investment": "€4.800.000 pilotkosten (€3,4M MKB-consortium + €1,4M R&D-partner; incl. stack-afschrijving)",
                    "calculation": "Art. 25 AGVV: MKB (€3,4M × 50% incl. +15% samenwerking = €1,70M) + kennisinstelling (€1,4M × 80% = €1,12M)",
                    "outcome": "€2.820.000 cash-subsidie uit GroenvermogenNL-loket (€38 mln); indirecte CO₂-reductie als pilot volledig geaccepteerd."
                },
                {
                    "label": "Casus B — Negatieve Emissies / CCU (Thema 2.6)",
                    "title": "Directe biogene CO₂-afvang en permanente carbonatatie in bouwgranulaat (Zeeland)",
                    "sector": "Industrie / Circulaire Chemie (Grote onderneming + Klein MKB)",
                    "investment": "€6.000.000 meerkosten voor afvangunit en mineralisatiereactor (demo op praktijkschaal)",
                    "calculation": "Art. 36/47 AGVV demo: grootbedrijf €4,0M × 40% (€1,60M) + klein MKB €2,0M × 60% (€1,20M)",
                    "outcome": "€2.800.000 DEI+-subsidie; permanente mineralisatie levert netto negatieve emissies over 100+ jaar aan."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Valkuil #1",
                    "title": "CCU-project zonder permanente of netto CO₂-binding",
                    "risk": "Wanneer afgevangen CO₂ slechts tijdelijk wordt benut (bijv. in koolzuurhoudende dranken of vluchtige brandstof zonder circulaire balans) keurt RVO de netto CO₂-reductie af.",
                    "recovery": "Lever voor elk CCU-project een volledige levenscyclusanalyse (LCA) aan die aantoont dat fossiele grondstoffen worden verdrongen of CO₂ permanent blijft vastgelegd."
                },
                {
                    "rank": "Valkuil #2",
                    "title": "Fossiele waterstof of waterstof-pijpinfra indienen in 2.9",
                    "risk": "GroenvermogenNL (2.9) is uitsluitend voor hernieuwbare/duurzame waterstof en groene chemie; pijpleidinginfrastructuur zelf is in DEI+ uitgesloten.",
                    "recovery": "Scheid de innovatieve elektrochemische/katalytische processtap (DEI+ 2.9) strikt van transportleidingen (die eventueel onder VEKI/H2-netwerken vallen)."
                },
                {
                    "rank": "Valkuil #3",
                    "title": "VEKI en DEI+ verwarren bij industriële CCUS",
                    "risk": "Adviseurs proberen CO₂-afvang en blauwe waterstof via VEKI in te dienen, maar VEKI sluit CCUS-projecten en blauwe waterstof categorisch uit.",
                    "recovery": "Routeer innovatieve CO₂-afvang, -omzetting (CCU), -opslag (CCS) en negatieve emissies naar DEI+ 2.6 of (voor bewezen grootschalige CCS) SDE++."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 — Scheid Moleculen (2.9) van Koolstofketen (2.6)",
                    "detail": "Bepaal of het project draait om hernieuwbare waterstof/groene chemie (apart GroenvermogenNL-loket 2.9) of om de koolstofketen/CCUS/negatieve emissies (2.6)."
                },
                {
                    "step": "Stap 2 — Toets Netto CO₂-Balans & RED-Normen",
                    "detail": "Bewijs bij CCU en e-fuels via een LCA de netto ketenreductie en verifieer bij waterstof de directe koppeling met hernieuwbare elektriciteit."
                },
                {
                    "step": "Stap 3 — Bepaal AGVV-Grondslag in Koolstofketen",
                    "detail": "Koppel afvang (art. 25/36), toepassing als grondstof (art. 25/36/47) en negatieve emissies (art. 36/47) aan het juiste AGVV-regime en percentage."
                },
                {
                    "step": "Stap 4 — Check Samenloop GroenvermogenNL / IPCEI / WBSO",
                    "detail": "Controleer eventuele IPCEI-aanvragen (cumulatieplafonds!) en borg dat eigen chemie-engineering ook onder WBSO draait."
                }
            ],
            "nlBestPractice": (
                "Vraag bij elk CCU- of groene-chemieproject al vóór de RVO-indiening een onafhankelijke massabalans en "
                "keten-LCA op: zonder hard bewijs van netto vermeden CO₂-uitstoot en duurzame elektriciteits- of "
                "biomassa-input sneuvelt het dossier bij de technische beoordeling."
            ),
            "stackingLinks": [
                {"label": "Check het exacte AGVV-artikel (25 vs. 36/47) voor chemie & CCUS", "relation": "Vervolgstap", "targetModuleId": 86},
                {"label": "Onderbouw de 10-jaars CO₂- en LCA-berekening kwantitatief", "relation": "Vervolgstap", "targetModuleId": 88},
                {"label": "Loonkosten chemisch onderzoek verlagen met WBSO", "relation": "Combineren", "targetModuleId": 49}
            ]
        },
        "scenes": [
            {
                "title": "1. Waterstof & Groene Chemie (Thema 2.9 — GroenvermogenNL)",
                "durationSec": 80,
                "citation": "RVO.nl/dei/waterstof-en-groene-chemie & Handleiding DEI+ 2026, §2.9",
                "spokenText": (
                    "De industrie zoekt naar alternatieven voor aardgas en aardolie als grondstof. Binnen thema "
                    "twee punt negen, Waterstof en groene chemie, is in 2026 maar liefst achtendertig miljoen euro "
                    "beschikbaar vanuit het Nationaal Groeifondsprogramma GroenvermogenNL. Subsidiabel zijn pilots "
                    "en demonstraties voor hernieuwbare waterstofproductie, waterstofdragers zoals ammoniak of LOHC, "
                    "en groene chemische bouwstenen. En belangrijk: pilotprojecten in twee punt negen mogen een "
                    "indirecte bijdrage aan CO₂-reductie onderbouwen."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "DEI+ Thema 2.9: Waterstof & Groene Chemie",
                    "subheading": "Gefinancierd uit Nationaal Groeifonds (GroenvermogenNL)",
                    "items": [
                        {"label": "Themabudget 2026", "value": "€38 miljoen", "note": "Eigen budget uit GroenvermogenNL · eigen eLoket-ingang", "tone": "success"},
                        {"label": "Scope Waterstof", "value": "Hernieuwbaar", "note": "Elektrolyse, carriers (NH₃/LOHC), efficiënter gebruik & ombouw", "tone": "primary"},
                        {"label": "Scope Groene Chemie", "value": "Nieuwe bouwstenen", "note": "Elektrochemie, katalyse en groene moleculen ter vervanging van fossiel", "tone": "primary"},
                        {"label": "Indirecte CO₂ (Pilot)", "value": "Toegestaan", "note": "Ook randvoorwaardelijke pilottechniek voor waterstofketen mag meedoen", "tone": "neutral"}
                    ],
                    "callout": "Let op: fossiele of standaard blauwe waterstof hoort niet in Thema 2.9 — die moeten naar 2.6 of reguliere regelingen."
                }
            },
            {
                "title": "2. De Koolstofketen in Thema 2.6: CCS, CCU en Negatieve Emissies",
                "durationSec": 80,
                "citation": "Handleiding DEI+ 2026, §2.6",
                "spokenText": (
                    "Thema twee punt zes dekt de hele innovatieve koolstofketen, oftewel CCUS. RVO splitst dit "
                    "in afvang, transport, opslag, nuttig gebruik als grondstof en negatieve emissies. "
                    "Bij CO₂-afvang gelden artikel vijfentwintig en zesendertig AGVV. Wil je CO₂ benutten voor "
                    "nieuwe materialen of chemicaliën — CCU — dan gelden artikelen vijfentwintig, zesendertig "
                    "en zevenenveertig. En heel strategisch voor 2030 en 2050: ook demonstraties van negatieve "
                    "emissies via directe luchtafvang of biogene CCS krijgen steun."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Thema 2.6 CC(U)S: De Vier Schakels",
                    "subheading": "Welke AGVV-artikelen dragen afvang, benutting en permanente verwijdering?",
                    "items": [
                        {"label": "1. CO₂-afvang", "value": "Art. 25 & 36 AGVV", "note": "Isoleren van CO₂ uit industriële rook- of procesgasstromen", "tone": "primary"},
                        {"label": "2. CO₂-opslag (CCS)", "value": "Innovatieve schakels", "note": "Geologische opslag-innovaties (waar marktrijpe opslag in SDE++ zit)", "tone": "neutral"},
                        {"label": "3. CO₂-toepassing (CCU)", "value": "Art. 25, 36 & 47", "note": "Koolstof als grondstof voor materialen/chemie mits netto CO₂-winst", "tone": "success"},
                        {"label": "4. Negatieve emissies", "value": "DACCS & BECCS", "note": "Permanente opslag uit atmosfeer of biomassa (art. 36 & 47 AGVV)", "tone": "success"}
                    ],
                    "callout": "Uniek verschil met VEKI: VEKI sluit CCUS en blauwe waterstof expliciet uit, DEI+ 2.6 verwelkomt innovatieve CCUS juist!"
                }
            },
            {
                "title": "3. De Strenge Netto-CO₂-Toets bij CCU & E-Fuels",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §1.2 & §2.6",
                "spokenText": (
                    "Een klassieke valkuil bij industriële klanten is denken dat elk hergebruik van afgevangen CO₂ "
                    "subsidiabel is. RVO kijkt echter door de keten heen: leidt het CCU-product tot een echte "
                    "netto CO₂-reductie? Als je rookgas-CO₂ opvangt om het in korte cycli weer te verbranden zonder "
                    "fossiele besparing, telt dat nauwelijks als reductie. Permanente mineralisatie in bouwstoffen "
                    "of verdringing van fossiele kunststoffen scoort juist wél sterk, mits met een solide LCA bewezen."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "CCU en Negatieve Emissies: Waarop Toetst RVO?",
                    "subheading": "Onderscheid tussen schijnbesparing en verifieerbare klimaatwinst",
                    "items": [
                        {"label": "Permanente binding", "value": "Sterke businesscase", "note": "Carbonatatie in beton/mineralen of permanente geologische opslag (BECCS/DACCS)", "tone": "success"},
                        {"label": "Fossiele vervanging", "value": "LCA vereist", "note": "CO₂ als grondstof voor polymeren/e-fuels bewijzen via volledige ketenbalans", "tone": "primary"},
                        {"label": "Kortcyclische uitstoot", "value": "Hoog afwijzingsrisico", "note": "CO₂-afvang voor frisdrank of directe heruitstoot zonder verdringing", "tone": "error"},
                        {"label": "Energie-inputcheck", "value": "Hernieuwbaar vereist", "note": "Hoge stroomvraag voor DACCS of elektrochemie moet klimaatneutraal zijn", "tone": "warning"}
                    ],
                    "callout": "Let bij e-fuels en elektrolyse altijd op of extra stroomverbruik per saldo meer CO₂ bespaart dan kost."
                }
            },
            {
                "title": "4. Praktijkcases: Eemshaven AEM-Pilot & Zeeland CCU-Demo",
                "durationSec": 80,
                "citation": "Handleiding DEI+ 2026, §2.6, §2.9 & §4.2",
                "spokenText": (
                    "In casus A bouwen een middelgroot waterstofbedrijf en een kennisinstelling samen een vijf "
                    "megawatt AEM-elektrolyserpilot in de Eemshaven onder thema twee punt negen. De totale "
                    "pilotkosten zijn vier komma acht miljoen euro; met vijftig procent MKB-samenwerkingssteun "
                    "en tachtig procent voor de onderzoeksorganisatie halen zij twee komma tweeëntachtig miljoen "
                    "binnen. In casus B realiseert een groot chemiebedrijf samen met een klein MKB zes miljoen "
                    "meerkosten voor biogene CO₂-mineralisatie, goed voor twee komma acht miljoen subsidie."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Casusberekeningen Waterstof & Negatieve Emissies",
                    "subheading": "Optimale consortium- en thema-inrichting in de zware industrie",
                    "items": [
                        {"label": "Casus A: AEM-Elektrolyser", "value": "€2.820.000 subsidie", "note": "€3,4M MKB × 50% (€1,70M) + €1,4M kennisinstelling × 80% (€1,12M)", "tone": "success"},
                        {"label": "Casus B: Biogene CCU-Demo", "value": "€2.800.000 subsidie", "note": "€4,0M groot × 40% (€1,60M) + €2,0M klein MKB × 60% (€1,20M)", "tone": "primary"},
                        {"label": "Fiscale stapeling", "value": "WBSO + EIA", "note": "WBSO verlaagt eigen urenlast in pilot; EIA verhoogt netto-rendement na demo", "tone": "neutral"},
                        {"label": "IPCEI-waarschuwing", "value": "Cumulatietoets", "note": "Ontving partner al IPCEI-steun voor dezelfde kosten? Max. AGVV-plafonds bewaken", "tone": "warning"}
                    ],
                    "callout": "Combineren van grootbedrijf met klein MKB en TO2-instelling tilt het totale steunpercentage fors omhoog."
                }
            },
            {
                "title": "5. Afbakening met SDE++, VEKI en Energie-Infra",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §1.2 & RVO VEKI/SDE++",
                "spokenText": (
                    "Industriële projecten raken vaak vier regelingen tegelijk: DEI+, VEKI, SDE++ en IPCEI. "
                    "Houd de grenslijnen haarscherp. Is de waterstof- of CCS-installatie technisch al helemaal "
                    "bewezen en draait het alleen om exploitatietekort per ton CO₂ of megawattuur? Dan hoort het "
                    "in de SDE++. Gaat het om openbare waterstofpijpleidingen? Die zijn in DEI+ uitgesloten, maar "
                    "hebben bij bewezen techniek een eigen loket in VEKI."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Grensconflicten in Zware Industrie Voorkomen",
                    "subheading": "DEI+ 2.6/2.9 versus SDE++, VEKI en infrastructuurregels",
                    "items": [
                        {"label": "Marktrijpe CCS / H₂", "value": "Kies SDE++", "note": "Exploitatiesubsidie per ton CO₂ of MWh voor bewezen techniek (TRL 9)", "tone": "warning"},
                        {"label": "Openbare H₂-pijpleiding", "value": "Geen DEI+", "note": "Infra voor H₂/CO₂ uitgesloten in DEI+; check VEKI H₂-infra (€11M/€25M)", "tone": "error"},
                        {"label": "Blue H₂ / CCUS in VEKI", "value": "Verboden in VEKI", "note": "VEKI sluit CCUS uit → innovatieve CCUS altijd naar DEI+ 2.6 sturen", "tone": "primary"},
                        {"label": "IPCEI-stapeling", "value": "Strikt melden", "note": "Eerder of later verleende IPCEI-staatssteun moet verrekend worden op zelfde kosten", "tone": "warning"}
                    ],
                    "callout": "Een industriële klant die VEKI vraagt voor CO₂-afvang loopt tegen een muur; zet dat direct om in DEI+ 2.6."
                }
            },
            {
                "title": "6. Specialistische Adviesworkflow Chemie & CCUS",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §2.6, §2.9 & §5",
                "spokenText": (
                    "Hoe pak je zo'n complex industrieel traject aan? Begin met het scheiden van molecuulproductie "
                    "in thema twee punt negen en koolstofafvang of -verwijdering in twee punt zes. Laat daarna "
                    "direct een energie- en koolstofbalans maken inclusief hernieuwbare stroomherkomst. Check "
                    "vervolgens mogelijke IPCEI- of Europese Innovation Fund-cumulatie en leg het ontwerp al vroeg "
                    "voor via een RVO Projectidee-gesprek."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappenplan Industriële Pilots (H₂ & CCUS)",
                    "subheading": "Van procesontwerp naar foutloze GroenvermogenNL- of 2.6-aanvraag",
                    "items": [
                        {"label": "1. Route kiezen (2.9 vs 2.6)", "value": "Loket bepalen", "note": "Groene waterstof/chemie in €38M pot; CC(U)S & DACCS/BECCS in 2.6", "tone": "primary"},
                        {"label": "2. Koolstof- & LCA-balans", "value": "Netto-winst bewijs", "note": "Kwantificeer netto CO₂-vermindering incl. elektriciteitsvoetafdruk", "tone": "success"},
                        {"label": "3. Staatssteun & IPCEI-check", "value": "Cumulatie borgen", "note": "Toets AGVV-artikelen (25/36/47) en check andere EU/nationale subsidies", "tone": "warning"},
                        {"label": "4. RVO Technisch Overleg", "value": "Vooroverleg", "note": "Gebruik RVO Projectidee bij complexe off-balance of ketenconstructies", "tone": "neutral"}
                    ],
                    "callout": "Bij miljardenclusters in Rotterdam, Chemelot of Eemshaven loont vroeg vooroverleg met RVO altijd."
                }
            }
        ],
        "quiz": [
            {
                "question": "Uit welk programma en met welk 2026-budget wordt het specifieke DEI+-thema 'Waterstof en groene chemie' (2.9) gefinancierd?",
                "options": [
                    "Nationaal Groeifonds GroenvermogenNL (€38 miljoen).",
                    "Nationaal Groeifonds BioBased Circular (€22 miljoen).",
                    "EU Innovation Fund (€150 miljoen).",
                    "Het reguliere VEKI-budget (€123,2 miljoen)."
                ],
                "correct": 0,
                "explanation": "Het DEI+-thema Waterstof en groene chemie beschikt over een apart budget van €38 miljoen afkomstig uit GroenvermogenNL.",
                "citation": "RVO.nl/dei/waterstof-en-groene-chemie"
            },
            {
                "question": "Waarom is een innovatief CCU-project (Carbon Capture and Utilisation) dat afgevangen CO₂ gebruikt in koolzuurhoudende dranken meestal niet kansrijk onder DEI+ 2.6?",
                "options": [
                    "Omdat drankenproducenten zijn uitgesloten van Europese staatssteun.",
                    "Omdat de CO₂ snel weer vrijkomt en er geen duurzame netto CO₂-reductie of verdringing van fossiele grondstoffen plaatsvindt.",
                    "Omdat CCU uitsluitend onder Thema 2.7 Gebouwde Omgeving valt.",
                    "Omdat alleen geologische opslag onder de Noordzee subsidiabel is."
                ],
                "correct": 1,
                "explanation": "Voor CCU onder DEI+ 2.6 geldt de eis dat het gebruik van CO₂ als grondstof aantoonbaar leidt tot netto CO₂-reductie; vluchtige toepassingen zonder blijvende vastlegging of fossiele verdringing halen die toets niet.",
                "citation": "Handleiding DEI+ 2026, §2.6"
            },
            {
                "question": "Hoe verhouden DEI+ en VEKI zich tot elkaar bij een industrieel project voor CO₂-afvang (CCUS) en blauwe waterstof?",
                "options": [
                    "VEKI is de hoofdregeling voor CCUS en blauwe waterstof; DEI+ sluit ze uit.",
                    "Beide regelingen subsidiëren precies dezelfde marktrijpe CCUS-installaties.",
                    "VEKI sluit CCUS-projecten en blauwe waterstof expliciet uit; innovatieve CCUS- en negatieve-emissieprojecten kunnen wél in DEI+ 2.6.",
                    "Alleen gemeenten mogen CCUS onder VEKI aanvragen."
                ],
                "correct": 2,
                "explanation": "Op RVO.nl/veki staat expliciet dat VEKI geen subsidie geeft voor CO₂-afvang, -opslag en -hergebruik (inclusief blauwe waterstof). Innovatieve CCUS- en negatieve-emissieprojecten (DACCS/BECCS) horen in DEI+ 2.6.",
                "citation": "RVO.nl/veki & Handleiding DEI+ 2026, §2.6"
            },
            {
                "question": "Welke AGVV-artikelen zijn in Thema 2.6 van toepassing op demonstratieprojecten gericht op het realiseren van negatieve emissies (zoals DACCS uit lucht of BECCS uit biomassa)?",
                "options": [
                    "Uitsluitend artikel 38bis (gebouwen).",
                    "Negatieve emissies vallen buiten elke AGVV-vrijstelling.",
                    "Artikel 14 regionale investeringssteun.",
                    "Artikel 36 en artikel 47 AGVV."
                ],
                "correct": 3,
                "explanation": "Demonstratieprojecten gericht op negatieve emissies (permanente opslag uit atmosfeer of biomassa) zijn onder Thema 2.6 toegestaan op grond van artikelen 36 en 47 van de AGVV.",
                "citation": "Handleiding DEI+ 2026, §2.6"
            },
            {
                "question": "Geldt voor een pilotproject onder Thema 2.9 (Waterstof en groene chemie) dat de CO₂-reductie uitsluitend direct door het apparaat zelf moet worden gerealiseerd?",
                "options": [
                    "Nee, voor pilotprojecten binnen Thema 2.9 (net als bij 2.2, 2.3 en 2.7) is ook een indirecte bijdrage aan CO₂-reductie toegestaan.",
                    "Ja, indirecte CO₂-reductie is in de hele DEI+ streng verboden.",
                    "Ja, tenzij het project minder dan €100.000 kost.",
                    "Nee, binnen 2.9 hoeft CO₂-reductie zelfs over 10 jaar niet aannemelijk te worden gemaakt."
                ],
                "correct": 0,
                "explanation": "De Handleiding DEI+ 2026 vermeldt expliciet dat voor pilotprojecten binnen thema's 2.2, 2.3, 2.7 en 2.9 (Waterstof en groene chemie) een indirecte bijdrage aan CO₂-reductie is toegestaan.",
                "citation": "Handleiding DEI+ 2026, §1.1"
            },
            {
                "question": "Wat gebeurt er als een chemisch concern voor dezelfde pilotkosten zowel IPCEI-steun als DEI+ aanvraagt?",
                "options": [
                    "Beide subsidies mogen onbeperkt tot 100% opstapelen.",
                    "IPCEI telt fiscaal als WBSO en hoeft nooit gemeld te worden.",
                    "IPCEI is ook staatssteun, waardoor cumulatie streng wordt getoetst en niet boven de toegestane maximale steunintensiteit mag uitkomen.",
                    "DEI+ wordt automatisch verdubbeld als er een IPCEI-status is."
                ],
                "correct": 2,
                "explanation": "IPCEI-subsidie is eveneens staatssteun; bij overlap op dezelfde subsidiabele kosten moet strikt worden getoetst op staatssteuncumulatie en de maximale AGVV-/kaderintensiteiten.",
                "citation": "Handleiding DEI+ 2026, §4.2 (Samenloop staatssteun)"
            }
        ],
        "onePager": [
            {"title": "Thema 2.9 Budget", "body": "Waterstof & groene chemie heeft een eigen GroenvermogenNL-budget van €38 mln voor pilots en demo's."},
            {"title": "Indirecte CO₂ (2.9)", "body": "Pilotprojecten in Waterstof & groene chemie mogen een indirecte bijdrage aan CO₂-reductie onderbouwen."},
            {"title": "Thema 2.6 Koolstofketen", "body": "Omvat afvang (art. 25/36), transport/opslag, nuttig gebruik CCU (art. 25/36/47) en negatieve emissies."},
            {"title": "Negatieve Emissies", "body": "DACCS (luchtafvang) en BECCS (biogene CO₂ + opslag) zijn toegestaan onder art. 36 en 47 AGVV."},
            {"title": "CCU-Voorwaarde", "body": "Nuttig gebruik van CO₂ moet via een keten-LCA aantoonbaar netto CO₂-reductie opleveren."},
            {"title": "Afbakening VEKI & SDE++", "body": "VEKI sluit CCUS en blauwe waterstof uit; marktrijpe CCS of waterstofproductie hoort in SDE++."},
            {"title": "Infrastructuurgrens", "body": "Openbare waterstof- of CO₂-pijpleidingen sec vallen buiten DEI+ (zie VEKI of specifieke infraregelingen)."},
            {"title": "IPCEI-Samenloop", "body": "Meld eventuele IPCEI-steun of andere subsidies altijd vooraf i.v.m. Europese staatssteuncumulatie."}
        ]
    },
    {
        "id": 86,
        "code": "Module 86",
        "scheme": "DEI+",
        "track": "Staatssteun, CO₂ & Consortium",
        "level": "Specialist",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst / Themabudget",
        "title": "Pilotproject vs. Demonstratieproject: Staatssteunkaders (AGVV art. 25 vs. art. 36/41/47)",
        "durationSec": 470,
        "durationLabel": "7:50",
        "estManualReadMin": 75,
        "teams": ["Industrie", "Vastgoed", "Agrarisch", "Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Handleiding DEI+ 2026, §1.1, §3.1 & §4.2; Verordening (EU) nr. 651/2014 (AGVV, gewijzigd 2023/1315)",
        "legalBasis": "Verordening (EU) nr. 651/2014 (AGVV) art. 1, 2 lid 18 (OIM), 6, 25, 26bis, 36, 38, 38bis, 41 & 47",
        "context": {
            "policyWhy": (
                "Omdat DEI+ directe overheidssubsidie verstrekt aan marktpartijen, kwalificeert de regeling volledig "
                "als Europese staatssteun onder de Algemene Groepsvrijstellingsverordening (AGVV). Elke keuze tussen "
                "pilot (art. 25) en demonstratie (art. 36, 38, 38bis, 41 of 47) bepaalt direct welke kosten überhaupt "
                "subsidiabel zijn, welk percentage geldt en of een onderneming wel steun mag ontvangen."
            ),
            "clientSignals": [
                "\"Onze balans toont een negatief eigen vermogen door opstartverliezen, maar de BV bestaat pas 2 jaar\" → Let op de OIM-toets (art. 2 lid 18 AGVV): MKB jonger dan 3 jaar is vrijgesteld van de OIM-verliestoets!",
                "\"We bouwen een eerste demo-fabriek voor €10 mln; mag ik alle eigen onderzoekersuren van onze R&D-afdeling opvoeren?\" → Check art. 36/41/47: bij investeringssteun zijn de extra investeringskosten subsidiabel, niet zuivere R&D zoals bij art. 25!",
                "\"In Duitsland draait deze installatie al twee jaar, dus we vragen hem als pilot aan\" → Fout! Als de techniek internationaal al bewezen is, valt art. 25 (pilot) af en moet je onder art. 36/41/47 (NL-demonstratie) indienen.",
                "\"Een buitenlandse moedermaatschappij van onze Nederlandse BV leed zware verliezen (>50% geplaatst kapitaal weg)\" → Pas op: de OIM-toets kijkt naar de geconsolideerde groep!",
                "\"De EU heeft een richtlijn vastgesteld die over 2 jaar ingaat; we willen nu vast investeren met DEI+\" → Verboden! Steun mag niet voor het voldoen aan reeds vastgestelde Unienormen.",
                "\"Wat is het voordeel van artikel 25 boven artikel 36/41?\" → Bij art. 25 tellen ontwikkelingsuren en testkosten mee zonder ingewikkelde referentie-investering, al is hardware beperkt tot afschrijving."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Herclassificatie Demo → Pilot (Art. 25 AGVV)",
                    "title": "Pyrolyse-testreactor op Zeeland-chemiesite heringericht onder artikel 25 AGVV",
                    "sector": "Industrie / Chemie (Klein MKB + Grootbedrijf)",
                    "investment": "€1.600.000 testprogramma (€1,1M eigen engineering/testen à €80/u + €300k materialen + €200k afschrijving reactor)",
                    "calculation": "Art. 25 experimentele ontwikkeling: klein MKB €1,0M × 60% (€600k) + grootbedrijf €600k × 40% (€240k)",
                    "outcome": "€840.000 subsidie (waar art. 36 afgewezen zou zijn omdat de hoofdwaarde in arbeidsuren/testen zat en de technologie wereldwijd nog niet werkte)."
                },
                {
                    "label": "Casus B — OIM-Groepscheck bij Scale-Up & Moederholding",
                    "title": "Geconsolideerde OIM-analyse bij aanvraag voor €3,5 mln recycling-demo (Art. 47 AGVV)",
                    "sector": "Industrie / Afvalrecycling (Middelgrote dochter-BV, 5 jaar oud)",
                    "investment": "€3.500.000 investeringskosten zonder fossiel referentie-alternatief (art. 47 totaal/meerkosten)",
                    "calculation": "Dochter-BV (>3 jaar) had 55% verlies op geplaatste kapitaal, maar door tijdige agiostorting vóór indiening zakt verliesratio onder 50%",
                    "outcome": "Geconsolideerde OIM-verklaring positief → €1.925.000 subsidie (55% art. 47) veiliggesteld in plaats van directe formele afwijzing."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Valkuil #1",
                    "title": "OIM-status pas ná indiening ontdekken (op groepsniveau)",
                    "risk": "Een onderneming in moeilijkheden (art. 2 lid 18 AGVV) is absoluut uitgesloten van DEI+. Ook één noodlijdende partner in een consortium of een verlieslatende moederholding blokkeert de aanvraag.",
                    "recovery": "Draai het digitale RVO OIM-beslisschema altijd als eerste stap op basis van het laatste geconsolideerde jaarrapport; herkapitaliseer indien nodig vóór de indieningsdatum."
                },
                {
                    "rank": "Valkuil #2",
                    "title": "Art. 25 O&O-criteria vergeten bij pilotprojecten",
                    "risk": "RVO toetst pilots strikt op vier Frascati-criteria: creatief, onzeker, systematisch en overdraagbaar/reproduceerbaar. Een zuiver commerciële opstelling zonder testplan wordt afgewezen.",
                    "recovery": "Formuleer expliciete onderzoeksvragen, hypotheses, meetparameters en een systematisch testprogramma in het projectplan."
                },
                {
                    "rank": "Valkuil #3",
                    "title": "Foutief AGVV-artikel toepassen op afval- of energie-investering",
                    "risk": "Bij art. 36/38/41 spelen meerkosten ten opzichte van een conventioneel alternatief en Unienormen, terwijl art. 47 specifieke afvalhiërarchie-regels kent.",
                    "recovery": "Check de exacte AGVV-grondslag in Hoofdstuk 2 van de DEI+-handleiding per thema en onderbouw het referentie-investeringsscenario (counterfactual)."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 — Groepsorganogram & OIM-Toets",
                    "detail": "Verzamel het laatste (geconsolideerde) jaarrapport en juridische organogram en doorloop het RVO OIM-beslisschema voor álle betrokken ondernemingen."
                },
                {
                    "step": "Stap 2 — Pilot (Art. 25) vs. Demo (Art. 36/38/41/47) Beslisboom",
                    "detail": "Toets op internationale nieuwigheid + 4 O&O-criteria (pilot) versus eerste Nederlandse toepassing van activa (demonstratie)."
                },
                {
                    "step": "Stap 3 — Unienormen & Referentie-investering",
                    "detail": "Verifieer dat geen reeds vastgestelde Unienorm wordt afgedekt en bereken de correcte subsidiabele kostengrondslag (afschrijving/uren vs. meerkosten)."
                },
                {
                    "step": "Stap 4 — Stimulerend Effect Documentatie",
                    "detail": "Bewijs dat het project zonder steun niet (of niet op deze schaal/snelheid) doorgaat en voorkom elke verplichting vóór indiening."
                }
            ],
            "nlBestPractice": (
                "Laat de accountant of controller van de klant in week 1 direct het geconsolideerde organogram en de "
                "OIM-ratio's (geplaatst kapitaal + agio vs. opgebouwde verliezen) aftekenen — niets is frustrerender "
                "dan na zes weken schrijven stranden op een formeel OIM-vinkje."
            ),
            "stackingLinks": [
                {"label": "Reken exact de percentages, MKB-opslag en eigen uren door", "relation": "Vervolgstap", "targetModuleId": 87},
                {"label": "Hoe bouw je een AGVV-proof consortium met IP-regeling?", "relation": "Vervolgstap", "targetModuleId": 89},
                {"label": "Liever R&D zonder Europese staatsteuntoets? Check MIT R&D / WBSO", "relation": "Alternatief", "targetModuleId": 105}
            ]
        },
        "scenes": [
            {
                "title": "1. Waarom AGVV-Artikelen Alles Bepalen in DEI+",
                "durationSec": 80,
                "citation": "Verordening (EU) nr. 651/2014 (AGVV) & Handleiding DEI+ 2026, §4.2",
                "spokenText": (
                    "Achter elke DEI+-euro zit het Europese staatssteunrecht, vastgelegd in de Algemene "
                    "Groepsvrijstellingsverordening, kortweg AGVV. Omdat een Nederlandse regeling geen ongeoorloofde "
                    "staatssteun mag geven, hangt elk DEI+-project aan een specifiek AGVV-artikel. Pilotprojecten "
                    "vallen onder artikel vijfentwintig voor experimentele ontwikkeling. Demonstratieprojecten vallen "
                    "— afhankelijk van het thema — onder artikel zesendertig milieubescherming, achtendertig "
                    "energie-efficiëntie, eenenveertig hernieuwbare energie of zevenenveertig recycling."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Het AGVV-Bouwwerk onder DEI+ 2026",
                    "subheading": "Welk Europees vrijstellingsartikel stuurt welk type project aan?",
                    "items": [
                        {"label": "Art. 25 AGVV (Pilot)", "value": "Experimentele O&O", "note": "Internationaal nieuw · uren, materialen & afschrijving apparatuur", "tone": "primary"},
                        {"label": "Art. 36 AGVV (Demo)", "value": "Milieubescherming", "note": "Algemene CO₂-reductie & CCUS · meerkosten (of totale kosten) minus baten", "tone": "success"},
                        {"label": "Art. 38 / 38bis (Demo)", "value": "Energie-efficiëntie", "note": "Industrie (38) en gebouwen (38bis, 25% + MKB) · directe besparing", "tone": "neutral"},
                        {"label": "Art. 41 & 47 (Demo)", "value": "Hernieuwbaar & Afval", "note": "Art. 41 opwek/opslag; Art. 47 hoogwaardige recycling & hergebruik", "tone": "primary"}
                    ],
                    "callout": "Eén project onder het verkeerde AGVV-artikel indienen leidt tot onjuiste kostengrondslag en directe afwijzing."
                }
            },
            {
                "title": "2. Artikel 25 AGVV: De Vier Harde O&O-Criteria voor Pilots",
                "durationSec": 80,
                "citation": "Handleiding DEI+ 2026, §4.3.1 (Pilotprojecten)",
                "spokenText": (
                    "Wanneer mag een project onder artikel vijfentwintig AGVV als pilot draaien? RVO hanteert daarvoor "
                    "vier strikte basiscriteria voor onderzoek en ontwikkeling. Het project moet creatief zijn: "
                    "niet met bestaande kennis op te lossen. Het moet onzeker zijn qua technisch resultaat, kosten "
                    "of doorlooptijd. Het moet systematisch worden uitgevoerd via onderzoeksvragen, hypotheses en een "
                    "testprogramma. En de opgedane kennis moet overdraagbaar en reproduceerbaar zijn."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "De 4 Frascati/RVO-Criteria voor Art. 25 Pilots",
                    "subheading": "Zonder deze vier pijlers keurt RVO een pilotproject af als reguliere bouw",
                    "items": [
                        {"label": "1. Creatief", "value": "Knelpunten oplossen", "note": "Oplossing ligt niet voor de hand met bestaande techniek/methoden", "tone": "primary"},
                        {"label": "2. Onzeker", "value": "Technisch & tijd/geld", "note": "Reëel risico of beoogde prestaties, kosten en planning haalbaar zijn", "tone": "warning"},
                        {"label": "3. Systematisch", "value": "Testprogramma", "note": "Werk met onderzoeksvragen, hypotheses, meetparameters en datalogging", "tone": "success"},
                        {"label": "4. Reproduceerbaar", "value": "Kennis delen", "note": "Resultaten vastleggen en overdraagbaar maken (behoudens bedrijfsgeheim)", "tone": "neutral"}
                    ],
                    "callout": "Let op: bij pilots is alleen afschrijving op herbruikbare testapparatuur subsidiabel, géén volledige aanschafprijs!"
                }
            },
            {
                "title": "3. Artikel 36, 38, 41 & 47: Demonstraties & Counterfactual",
                "durationSec": 80,
                "citation": "Verordening (EU) 2023/1315 (herziene AGVV) & Handleiding DEI+ 2026, §4.3.2",
                "spokenText": (
                    "Bij demonstratieprojecten verschuift de blik van uren naar investeringsactiva. Onder de herziene "
                    "AGVV werkt artikel zesendertig meestal met meerkosten ten opzichte van een minder klimaatvriendelijk "
                    "referentie-alternatief — al zijn bij sommige nieuwe installaties zonder alternatief of onder "
                    "artikel eenenveertig en zevenenveertig ruimere kostendefinities mogelijk. Cruciaal blijft "
                    "dat de demonstratie niet mag worden ingezet om simpelweg te voldoen aan al vastgestelde "
                    "toekomstige Europese Unienormen."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Demonstratieregels onder Art. 36 / 38 / 41 / 47",
                    "subheading": "Referentie-investering, Unienormen en kostenfocus",
                    "items": [
                        {"label": "Investeringsfocus", "value": "Tastbare activa", "note": "Installaties, machines, engineering en inbedrijfstelling voor eerste NL-toepassing", "tone": "primary"},
                        {"label": "Meerkostenmethode", "value": "Referentiescenario", "note": "Trek kosten conventioneel alternatief af waar AGVV-artikel dat vereist", "tone": "warning"},
                        {"label": "Unienormen-verbod", "value": "Geen vooruitlopen", "note": "Investeren om te voldoen aan reeds aangenomen toekomstige EU-normen mag niet", "tone": "error"},
                        {"label": "Stimulerend effect", "value": "Art. 6 AGVV", "note": "Aanvraag altijd indienen vóór start werkzaamheden en verplichtingen", "tone": "success"}
                    ],
                    "callout": "Bewijs bij art. 36/38 goed waarom geen standaard fossiele installatie wordt gekocht en wat die zou kosten."
                }
            },
            {
                "title": "4. De Fatale OIM-Toets (Onderneming in Moeilijkheden)",
                "durationSec": 80,
                "citation": "AGVV art. 2 lid 18 & RVO.nl/dei/aanvragen",
                "spokenText": (
                    "Een van de hardste Europese uitsluitingsgronden is de OIM-toets: Onderneming in Moeilijkheden "
                    "volgens artikel twee lid achttien AGVV. Een bedrijf is in moeilijkheden als meer dan de helft "
                    "van het geplaatste kapitaal inclusief agio is verdampt door opgebouwde verliezen — of bij grote "
                    "ondernemingen ook bij een te hoge schuld-eigen-vermogensratio twee jaar op rij. Let op drie "
                    "dingen: MKB jonger dan drie jaar is vrijgesteld, RVO toetst op geconsolideerd groepsniveau, "
                    "én élke partner in het consortium moet slagen."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "OIM-Toets: Checklijst voor Adviseurs",
                    "subheading": "Verplichte bijlage: beslisschema + verklaring + jaarrapport + organogram",
                    "items": [
                        {"label": "Kapitaalverlies-grens", "value": "> 50% verdampt", "note": "Opgebouwde verliezen > helft van geplaatst aandelenkapitaal + agio", "tone": "error"},
                        {"label": "Jong MKB (< 3 jaar)", "value": "Vrijgesteld!", "note": "Startups jonger dan 3 jaar na oprichting niet als OIM aangemerkt (tenzij insolvent)", "tone": "success"},
                        {"label": "Groepsniveau verplicht", "value": "Geconsolideerd", "note": "Verlieslatende buitenlandse moeder of zuster kan Nederlandse BV blokkeren", "tone": "warning"},
                        {"label": "Grootbedrijf extra test", "value": "Schuld/EV > 7,5", "note": "En EBITDA/rentedekking < 1,0 in de laatste twee afgesloten boekjaren", "tone": "warning"}
                    ],
                    "callout": "Herstel vóór indiening: een tijdige kapitaalstorting (agio) of schuldkwijtschelding vóór indiening kan OIM opheffen!"
                }
            },
            {
                "title": "5. Casussen: Herclassificatie & Redden van OIM-Status",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §4.2 & OIM-beslisschema",
                "spokenText": (
                    "Kijk hoe dit in de adviespraktijk werkt. In casus A wilde een klant een pyrolyse-testreactor "
                    "van één komma zes miljoen euro als demonstratie indienen, maar de reactor werkt wereldwijd nog "
                    "niet en driekwart van het budget zit in testuren. Door hem als artikel vijfentwintig pilot in te "
                    "dienen, halen we achthonderdveertigduizend euro op. In casus B verhelpt een vijfjarige dochter-BV "
                    "vóór indiening haar vijfenvijftig procent kapitaalverlies via agiostorting, waardoor bijna twee "
                    "miljoen subsidie behouden blijft."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Staatssteunsturing in Twee Cases",
                    "subheading": "Hoe een adviseur afwijzing ombuigt naar toekenning",
                    "items": [
                        {"label": "Casus A: Pyrolyse → Art. 25", "value": "€840.000 subsidie", "note": "Klein MKB 60% (€600k) + Groot 40% (€240k); testuren & afschrijving gedekt", "tone": "success"},
                        {"label": "Casus B: OIM-Herstel", "value": "€1.925.000 gered", "note": "Agiostorting bracht verliesratio van 55% naar <50% vóór eLoket-indiening", "tone": "primary"},
                        {"label": "Verplicht OIM-pakket", "value": "4 documenten", "note": "Beslisschema + verklaring + laatste geconsolideerd jaarrapport + organogram", "tone": "neutral"},
                        {"label": "Aandeelhouderscheck", "value": "Volledige groep", "note": "Ook participaties en minderheidsbelangen >25%/50% in beeld brengen", "tone": "warning"}
                    ],
                    "callout": "OIM-herstel moet juridisch geëffectueerd zijn vóór het moment van subsidieaanvraag, niet achteraf."
                }
            },
            {
                "title": "6. Adviesworkflow Staatssteun & AGVV-Check",
                "durationSec": 75,
                "citation": "RVO.nl/dei/aanvragen & AGVV Verordening 651/2014",
                "spokenText": (
                    "Zet daarom bij elke nieuwe DEI+-aanvraag staatssteun vooraan in je planning. Stap één: draai "
                    "meteen het OIM-beslisschema met het geconsolideerde organogram van de volledige groep. Stap twee: "
                    "kies de scherpste AGVV-route via pilot artikel vijfentwintig of demo artikel zesendertig, "
                    "achtendertig, eenenveertig of zevenenveertig. Stap drie: toets op Unienormen en onderbouw "
                    "de referentie-investering. Stap vier: borg het stimulerend effect met een keihard bestelverbod."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Staatssteun-Workflow in 4 Stappen",
                    "subheading": "Waterdichte AGVV-onderbouwing vóór de eerste schrijfletter",
                    "items": [
                        {"label": "1. Groeps-OIM-audit", "value": "Week 1", "note": "Geconsolideerd jaarrapport + organogram van alle partners toetsen", "tone": "error"},
                        {"label": "2. Art. 25 vs. 36/41/47", "value": "Projecttype", "note": "Match internationale vs. NL nieuwigheid en uren- vs. CAPEX-profiel", "tone": "primary"},
                        {"label": "3. Normen & Counterfactual", "value": "Kostenbasis", "note": "Sluit vastgestelde EU-normen uit en bereken eerlijke meerkosten", "tone": "warning"},
                        {"label": "4. Stimulerend effect", "value": "Startverbod", "note": "Geen onomkeerbare verplichting vóór ontvangstbevestiging eLoket", "tone": "success"}
                    ],
                    "callout": "Een partner die tijdens beoordeling OIM blijkt, kan alsnog het volledige samenwerkingsverband onderuithalen."
                }
            }
        ],
        "quiz": [
            {
                "question": "Wanneer wordt een MKB-onderneming volgens artikel 2 lid 18 van de AGVV NIET aangemerkt als 'Onderneming in Moeilijkheden' ondanks meer dan 50% verlies op geplaatst kapitaal?",
                "options": [
                    "Wanneer het bedrijf meer dan 500 werknemers heeft.",
                    "Wanneer de onderneming belooft de subsidie binnen 1 jaar terug te betalen.",
                    "Wanneer de aanvraag via een penvoerder wordt ingediend.",
                    "Wanneer de MKB-onderneming korter dan 3 jaar bestaat op het moment van de aanvraag (behoudens insolventieprocedure)."
                ],
                "correct": 3,
                "explanation": "Onder de AGVV geldt voor MKB-ondernemingen jonger dan 3 jaar een uitzondering op de kapitaalverliestoets voor OIM (tenzij sprake is van faillissement/insolventieprocedure).",
                "citation": "Verordening (EU) nr. 651/2014 (AGVV), art. 2 lid 18"
            },
            {
                "question": "Welke vier verplichte documenten moet elke onderneming (ook binnen een consortium) bij de DEI+-aanvraag toevoegen voor de OIM-toets?",
                "options": [
                    "Alleen een KvK-uittreksel en btw-nummer.",
                    "Het ingevulde RVO-beslisschema, de Verklaring 'geen OIM', het laatste (geconsolideerde) jaarrapport en een organogram van de juridische structuur.",
                    "Een accountantsverklaring en drie recente bankafschriften.",
                    "Alleen een ondertekend projectplan door de penvoerder."
                ],
                "correct": 1,
                "explanation": "RVO vereist vier specifieke OIM-stukken: (1) het digitale beslisschema, (2) de Verklaring 'geen onderneming in moeilijkheden', (3) het laatste (geconsolideerde) jaarrapport en (4) het organogram met juridische structuur en aandelenverhoudingen.",
                "citation": "RVO.nl/dei/aanvragen"
            },
            {
                "question": "Onder welk AGVV-artikel vallen DEI+-pilotprojecten en welke vier basiscriteria toetst RVO daarbij?",
                "options": [
                    "Artikel 41; prijs, capaciteit, terugverdientijd en stroomverbruik.",
                    "Artikel 38bis; energielabel A++, isolatiewaarde, bouwjaar en oppervlakte.",
                    "Artikel 25 (experimentele ontwikkeling); creatief, onzeker, systematisch en overdraagbaar/reproduceerbaar.",
                    "Artikel 47; afvalgewicht, stortbelasting, transportafstand en verbrandingswaarde."
                ],
                "correct": 2,
                "explanation": "DEI+ pilotprojecten vallen onder artikel 25 AGVV (experimentele ontwikkeling) en moeten aantoonbaar voldoen aan de vier R&D-basiscriteria: creatief, onzeker, systematisch en overdraagbaar/reproduceerbaar.",
                "citation": "Handleiding DEI+ 2026, §4.3.1"
            },
            {
                "question": "Wat is het gevolg voor de AGVV-toelaatbaarheid als een bedrijf een DEI+-demonstratieproject indient om te voldoen aan een Europese milieunorm die al is vastgesteld maar pas over 18 maanden in werking treedt?",
                "options": [
                    "Het project krijgt een extra 10% koploperbonus.",
                    "Alleen grote ondernemingen worden uitgesloten, MKB niet.",
                    "Het project wordt automatisch omgezet naar een pilotproject.",
                    "Het project is niet subsidiabel; onder de AGVV mag geen investeringssteun worden gegeven om te voldoen aan reeds vastgestelde Unienormen."
                ],
                "correct": 3,
                "explanation": "De Handleiding DEI+ 2026 en de AGVV sluiten investeringsprojecten uit die dienen om te voldoen aan reeds vastgestelde (al dan niet reeds in werking getreden) Unienormen.",
                "citation": "Handleiding DEI+ 2026, §2.1 & AGVV art. 36"
            },
            {
                "question": "Waarom moet het organogram voor de OIM-toets de volledige groep en aandeelhoudersverhoudingen tonen?",
                "options": [
                    "Omdat RVO de OIM-status (en de MKB-status) toetst op geconsolideerd groepsniveau, inclusief moeder- en zustermaatschappijen.",
                    "Om te bepalen hoeveel pagina's het eindrapport moet hebben.",
                    "Om de persoonlijke belastingaangifte van de directeur te controleren.",
                    "Alleen om het juiste postadres van het hoofdkantoor te verifiëren."
                ],
                "correct": 0,
                "explanation": "Zowel de MKB-kwalificatie als de OIM-toets onder het Europese staatssteunrecht kijkt naar verbonden en partnerondernemingen; een financieel noodlijdende groep kan dus een gezonde werk-BV blokkeren.",
                "citation": "RVO.nl/dei/aanvragen & AGVV Bijlage I / art. 2 lid 18"
            },
            {
                "question": "Welke combinatie van AGVV-artikelen hoort bij een demonstratieproject voor hernieuwbare energieopwekking versus hoogwaardige afvalrecycling?",
                "options": [
                    "Artikel 41 (hernieuwbare energie) versus artikel 47 (recycling en hergebruik van afval).",
                    "Artikel 25 (testwerk) versus artikel 14 (regionale steun).",
                    "Artikel 38bis (gebouwen) versus artikel 26bis (testinfra).",
                    "Artikel 6 (stimulerend effect) versus artikel 107 (VWEU)."
                ],
                "correct": 0,
                "explanation": "Demonstratieprojecten voor hernieuwbare energie vallen onder art. 41 AGVV; demonstratieprojecten voor afvalrecycling en hergebruik vallen onder art. 47 AGVV.",
                "citation": "Handleiding DEI+ 2026, §2.2 & §2.5"
            }
        ],
        "onePager": [
            {"title": "Pilot vs. Demo in AGVV", "body": "Pilots vallen onder art. 25 AGVV (experimentele ontwikkeling); Demo's onder art. 36, 38, 38bis, 41 of 47 AGVV."},
            {"title": "4 O&O-Criteria Art. 25", "body": "Elk pilotproject moet aantoonbaar creatief, onzeker, systematisch en overdraagbaar/reproduceerbaar zijn."},
            {"title": "Testinfra (Art. 26bis)", "body": "Open toegankelijke test- en experimenteerinfrastructuur valt onder art. 26bis AGVV (25% op totale investering)."},
            {"title": "Meerkosten vs. Totaal", "body": "Let bij demo's scherp op het verschil tussen meerkosten t.o.v. fossiel alternatief en totale investeringskosten per artikel."},
            {"title": "Unienormen-Grens", "body": "Investeren om te voldoen aan al vastgestelde toekomstige Unienormen is niet subsidiabel onder AGVV-demonstraties."},
            {"title": "Stimulerend Effect", "body": "Art. 6 AGVV verbiedt elke onomkeerbare start of verplichting vóór indiening van de DEI+-aanvraag."},
            {"title": "OIM-Toets (Art. 2 lid 18)", "body": "Geconsolideerde check (>50% geplaatst kapitaal verdampt); MKB <3 jaar uitgezonderd; geldt voor áĺle partners."},
            {"title": "4 OIM-Bijlagen", "body": "Voeg altijd beslisschema, Verklaring geen OIM, laatste (geconsolideerde) jaarrapport en groepsorganogram bij."}
        ]
    },
    {
        "id": 87,
        "code": "Module 87",
        "scheme": "DEI+",
        "track": "Staatssteun, CO₂ & Consortium",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst / Themabudget",
        "title": "Subsidiabele Kosten & Steunpercentages (25–80%): Eigen Uren, MKB-Opslag & Samenwerkingsbonus",
        "durationSec": 445,
        "durationLabel": "7:25",
        "estManualReadMin": 65,
        "teams": ["Alle teams", "Industrie", "IT", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Handleiding DEI+ 2026, §4.2 (Subsidiepercentages) & §4.3 (Projectkosten); RVO Model Begroting 2026",
        "legalBasis": "Regeling nationale EZ-, LVVN- en KGG-subsidies § 4.2.10; Kaderbesluit EZ-subsidies; AGVV art. 25, 36, 41 & 47",
        "context": {
            "policyWhy": (
                "Het netto financiële rendement van een DEI+-aanvraag hangt sterk af van slimme keuzes in de "
                "kostengrondslag en het stapelen van MKB- en samenwerkingsopslagen. Waar een onvoorbereide adviseur "
                "op 25% basis blijft steken of te hoge loonadministratielasten kiest, benut een specialist de 60%–80% "
                "bandbreedte, het forfaitaire €80-uurtarief én toegestane samenloop met WBSO en EIA."
            ),
            "clientSignals": [
                "\"Hoeveel mag ik voor onze eigen engineers rekenen per uur?\" → In DEI+ 2026 heb je o.a. de keuze voor een vast forfaitair uurtarief van €80 per gewerkt uur!",
                "\"We zijn een klein bedrijf (30 fte) maar zitten voor 60% in handen van een groot energieconcern\" → Alarm! Door de 60%-deelneming telt de MKB-status NIET: je valt in de categorie grootbedrijf (geen +20% MKB-opslag!).",
                "\"We doen het pilotproject met twee bedrijven én een hogeschool; krijgen we dan die +15% samenwerkingsbonus?\" → Alleen als min. één MKB meedoet en niemand >70% van de kosten draagt (of kennisinstelling ≥10% + publicatierecht)!",
                "\"Mogen we in een pilotproject een nieuwe testmachine van €1 miljoen volledig als materiaalkosten opvoeren?\" → Alleen de afschrijving tijdens het project, tenzij direct in de W&V geboekt zonder restwaarde na afloop.",
                "\"Kunnen we DEI+ combineren met EIA of WBSO op hetzelfde project?\" → Ja! EIA en WBSO zijn geen staatssteun; check in de handleiding wel de specifieke rekenwijze bij combinatie met EIA/MIA.",
                "\"We huren een externe adviseur in om de DEI+-aanvraag te schrijven; is die factuur subsidiabel?\" → Nee, aanvraag- en legeskosten zijn niet subsidiabel — technische derden wel."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Maximale Samenwerkingsbonus in Pilot",
                    "title": "Smart-grid pilot tussen klein MKB (55% kosten), middelgroot MKB (30%) en TU (15%)",
                    "sector": "IT / Energiesysteem (Consortium)",
                    "investment": "€1.500.000 totale pilotkosten (€825k klein MKB + €450k middelgroot MKB + €225k universiteit niet-economisch)",
                    "calculation": "Art. 25 basis + 15% samenwerkingsopslag: klein MKB 60% (€495k) + middelgroot MKB 50% (€225k) + TU 80% (€180k)",
                    "outcome": "€900.000 totale cash-subsidie (60% gemiddeld), waarbij de TU ≥10% draagt en resultaten openbaar mag publiceren."
                },
                {
                    "label": "Casus B — Vast Uurtarief €80 vs. Integrale Systematiek",
                    "title": "Engineering-intensieve industriële warmteterugwinningspilot (4.500 eigen uren)",
                    "sector": "Industrie (Middelgroot bedrijf, zelfstandig)",
                    "investment": "4.500 eigen engineeringuren + €240.000 testcomponenten/derden = €600.000 bij €80/u",
                    "calculation": "4.500 uur × €80 vast uurtarief = €360.000 + €240.000 derden/materiaal = €600.000; à 35% (solo middelgroot) of 50% (met samenwerking)",
                    "outcome": "€210.000 (solo) tot €300.000 (samenwerking) zonder complexe jaarlijkse accountantsberekening van indirecte opslagen over het uurtarief."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Valkuil #1",
                    "title": "Ten onrechte MKB-opslag claimen bij verbonden ondernemingen",
                    "risk": "Een kleine BV met 15 fte die via een holding, private equity of investeringsmaatschappij voor >25% of >50% verbonden is met een groot concern verliest haar MKB-status.",
                    "recovery": "Toets altijd Bijlage I bij de AGVV (aantallen fte, omzet €50M, balanstotaal €43M inclusief partner- en verbonden ondernemingen) voordat je MKB-percentages belooft."
                },
                {
                    "rank": "Valkuil #2",
                    "title": "De 70%-grens bij de +15% samenwerkingsopslag overtreden",
                    "risk": "Als één bedrijf in een samenwerking tussen uitsluitend ondernemingen meer dan 70% van de subsidiabele kosten draagt, vervalt de +15% samenwerkingsbonus voor iedereen.",
                    "recovery": "Verdeel het budget zodat geen enkele onderneming >70% draagt én minstens één MKB meedoet, óf neem een kennisinstelling op voor ≥10% met publicatierecht."
                },
                {
                    "rank": "Valkuil #3",
                    "title": "Subsidie-advieskosten en verrekenbare btw begroten",
                    "risk": "Kosten voor het schrijven van de subsidieaanvraag en verrekenbare btw worden bij beoordeling én vaststelling direct uit de begroting geschrapt.",
                    "recovery": "Neem alleen directe projectkosten op (loonkosten/€80-tarief, technische derden, materialen, afschrijving) en boek btw uitsluitend als aantoonbaar niet verrekenbaar."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 — Verifieer EU MKB-Status (Bijlage I AGVV)",
                    "detail": "Check fte (<250), jaaromzet (≤€50 mln) en balanstotaal (≤€43 mln) op geconsolideerd niveau voor elke consortiumpartner (klein <50 fte / ≤€10 mln)."
                },
                {
                    "step": "Stap 2 — Optimaliseer Bonusvoorwaarden (+15% / MKB)",
                    "detail": "Toets in pilots of samenwerking (≥1 MKB, max 70% aandeel per onderneming, of kennisinstelling ≥10%) +15% opslag oplevert, en check bij demo's de +10%/+20% MKB-opslag."
                },
                {
                    "step": "Stap 3 — Kies Loonkostensystematiek (€80-tarief vs. Werkelijk)",
                    "detail": "Reken door of het forfaitaire €80-uurtarief gunstiger en eenvoudiger is dan werkelijke directe loonkosten + opslag of integrale kostensystematiek."
                },
                {
                    "step": "Stap 4 — Fiscale Samenloop WBSO & EIA / MIA\\Vamil",
                    "detail": "Stem uren af op WBSO-beschikkingen en reken in het DEI+-model uit wat de combinatie met EIA of MIA\\Vamil netto oplevert binnen staatssteunregels."
                }
            ],
            "nlBestPractice": (
                "Test elke MKB-claim altijd op de volledige aandeelhoudersboom inclusief private equity en buitenlandse "
                "moeders: een onderschatte 26%-investeerder verandert een 'klein MKB' van 60% ineens in een "
                "grote onderneming op 25–40%, wat de hele financiering onderuit kan halen."
            ),
            "stackingLinks": [
                {"label": "Eigen S&O-uren ook via loonheffing verlagen met WBSO", "relation": "Combineren", "targetModuleId": 49},
                {"label": "Fiscaal voordeel EIA stapelen naast DEI+-subsidie", "relation": "Combineren", "targetModuleId": 1},
                {"label": "Hoe zet je dit exact in het RVO Excel-begrotingsmodel en voorschotplan?", "relation": "Vervolgstap", "targetModuleId": 92}
            ]
        },
        "scenes": [
            {
                "title": "1. De Volledige Steuntabel: 25% tot 80%",
                "durationSec": 80,
                "citation": "Handleiding DEI+ 2026, §4.2",
                "spokenText": (
                    "Waar komt de bekende bandbreedte van vijfentwintig tot tachtig procent precies vandaan? "
                    "Bij een pilotproject onder artikel vijfentwintig is de basis vijfentwintig procent voor een grote "
                    "onderneming, vijfendertig voor een middelgroot bedrijf en vijfenveertig voor een klein bedrijf. "
                    "Voldoe je aan de samenwerkings- of verspreidingseis, dan komt daar vijftien procent bovenop: "
                    "veertig, vijftig of zestig procent! Niet-economische kennisinstellingen ontvangen tachtig procent. "
                    "Bij demonstraties gelden eigen basispercentages met tien of twintig procent MKB-opslag."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Steunintensiteiten Pilot (Art. 25) vs. Demo",
                    "subheading": "Basispercentages, MKB-opslagen en samenwerkingsbonus",
                    "items": [
                        {"label": "Pilot Grootbedrijf", "value": "25% → 40%", "note": "25% basis + 15% bij daadwerkelijke samenwerking/kennisverspreiding", "tone": "neutral"},
                        {"label": "Pilot Middelgroot MKB", "value": "35% → 50%", "note": "35% basis (50–249 fte) + 15% samenwerkingsopslag", "tone": "primary"},
                        {"label": "Pilot Klein MKB", "value": "45% → 60%", "note": "45% basis (<50 fte) + 15% samenwerkingsopslag", "tone": "success"},
                        {"label": "Onderzoeksorganisatie", "value": "Max. 80%", "note": "Uitsluitend voor niet-economische activiteiten (universiteit, TO2, hogeschool)", "tone": "success"}
                    ],
                    "callout": "Bij demo's onder art. 36/41/47 geldt géén +15% samenwerkingsbonus voor bedrijven, wél +10% (middelgroot) of +20% (klein) MKB-opslag."
                }
            },
            {
                "title": "2. De Strikte EU MKB-Definitie & Verborgen Moederconcerns",
                "durationSec": 75,
                "citation": "Verordening (EU) nr. 651/2014, Bijlage I",
                "spokenText": (
                    "Een van de duurste fouten in subsidie-advies is uitgaan van de losse werk-BV voor het bepalen "
                    "van de MKB-opslag. Brussel kijkt via Bijlage één van de AGVV naar partner- en verbonden "
                    "ondernemingen. Heeft een kleine engineering-BV van twintig man een investeringsfonds of "
                    "multinational met meer dan vijfentwintig of vijftig procent in de aandelen? Dan tellen die "
                    "aantallen medewerkers, omzet en balanstotaal mee en zakt de subsidie vaak met twintig procentpunt."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "EU MKB-Toets (Bijlage I AGVV)",
                    "subheading": "Drempels op geconsolideerd / verbonden groepsniveau",
                    "items": [
                        {"label": "Klein bedrijf", "value": "< 50 fte", "note": "Én jaaromzet ≤ €10 mln óf balanstotaal ≤ €10 mln (incl. verbonden groep)", "tone": "success"},
                        {"label": "Middelgroot bedrijf", "value": "< 250 fte", "note": "Én jaaromzet ≤ €50 mln óf balanstotaal ≤ €43 mln", "tone": "primary"},
                        {"label": "Partneronderneming", "value": "25% – 50% belang", "note": "Pro-rata meetellen van fte, omzet en balanstotaal (behalve bepaalde VC/business angels)", "tone": "warning"},
                        {"label": "Verbonden onderneming", "value": "> 50% zeggenschap", "note": "100% samentellen met moeder-, dochter- en zustervennootschappen", "tone": "error"}
                    ],
                    "callout": "Let ook op: als 25% of meer in handen is van één of meer overheidslichamen, verliest een bedrijf vaak zijn MKB-status."
                }
            },
            {
                "title": "3. Voorwaarden voor de +15% Samenwerkingsbonus",
                "durationSec": 75,
                "citation": "AGVV art. 25 lid 6 & Handleiding DEI+ 2026, §4.2",
                "spokenText": (
                    "Die extra vijftien procentpunt in een pilotproject krijg je niet automatisch zodra er twee "
                    "logo's op het voorblad staan. Er zijn twee routes. Route één is samenwerking tussen minstens "
                    "twee onafhankelijke ondernemingen, waarbij ten minste één MKB meedoet en geen enkele onderneming "
                    "meer dan zeventig procent van de subsidiabele kosten draagt. Route twee is samenwerken met "
                    "een onderzoeksorganisatie die minimaal tien procent van de kosten draagt en eigen resultaten "
                    "mag publiceren."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Hoe Verdien je de +15% Opslag in Pilots?",
                    "subheading": "Twee formele routes onder art. 25 AGVV (max. 60% voor klein MKB)",
                    "items": [
                        {"label": "Route A: Bedrijven-consortium", "value": "Max. 70% per partij", "note": "Min. 2 onafhankelijke ondernemingen waarvan ≥ 1 MKB (geen onderlinge zeggenschap)", "tone": "primary"},
                        {"label": "Route B: Kennisinstelling", "value": "≥ 10% kosten + IP", "note": "Onderzoeksorganisatie draagt ≥10% en heeft recht eigen resultaten te publiceren", "tone": "success"},
                        {"label": "Brede verspreiding", "value": "Conferenties/Open Source", "note": "Alternatief bij art. 25 mits resultaten openbaar worden verspreid (strenge toets)", "tone": "neutral"},
                        {"label": "Verbonden BV's samen", "value": "Geen bonus!", "note": "Twee zuster-BV's binnen één holding tellen als één entiteit zonder samenwerking", "tone": "error"}
                    ],
                    "callout": "Schuift één begrotingswijziging een bedrijf van 68% naar 72% aandeel? Dan vervalt de +15%-bonus voor álle partners!"
                }
            },
            {
                "title": "4. Eigen Uren (€80/uur), Materialen, Derden & Apparatuur",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §4.3",
                "spokenText": (
                    "Dan de projectkosten zelf. RVO biedt voor personeelskosten een zeer praktische route in het "
                    "begrotingsmodel: een vast forfaitair uurtarief van tachtig euro per gewerkt uur, inclusief "
                    "opslag voor algemene kosten, zonder dat je ingewikkelde loonstroken en overheadsleutels hoeft "
                    "uit te rekenen. Daarnaast zijn materialen, kosten van derden — zolang marktconform ingekocht — "
                    "en bij pilots uitsluitend de afschrijvingskosten van duurzame apparatuur subsidiabel."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Subsidiabele Kostensoorten in DEI+ 2026",
                    "subheading": "Standaard uurtarief versus werkelijke kosten en hardware-regels",
                    "items": [
                        {"label": "Forfaitair vast uurtarief", "value": "€80 / uur", "note": "Dekt direct salaris + vaste opslag; vereenvoudigt controle bij vaststelling", "tone": "success"},
                        {"label": "Integrale / werkelijke loonkosten", "value": "Alternatief", "note": "Direct uurloon + vaste opslag of integraal tarief voor dure specialisten", "tone": "primary"},
                        {"label": "Pilot-apparatuur", "value": "Afschrijving", "note": "Alleen afschrijving gedurende looptijd (100% alleen bij W&V zonder restwaarde)", "tone": "warning"},
                        {"label": "Uitgesloten kosten", "value": "€0 subsidie", "note": "Subsidie-advieskosten, financieringsrente, grond en verrekenbare btw", "tone": "error"}
                    ],
                    "callout": "Let op: factureer je eigen dochter-BV als 'derde' door? Dat ziet RVO als verbonden partij (zonder winstopslag!)."
                }
            },
            {
                "title": "5. Twee Praktijkcases: Bonusoptimalisatie & Uurkeuze",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §4.2 & §4.3",
                "spokenText": (
                    "Laten we de euro's naast elkaar zetten. In casus A ontwerpt een slimme net-consortium met "
                    "een klein MKB, een middelgroot MKB en een technische universiteit een pilot van anderhalf miljoen. "
                    "Doordat de universiteit vijftien procent draagt, tikt iedereen de bonus aan en komt het totaal op "
                    "negenhonderdduizend euro. In casus B draait een engineeringbedrijf vierduizend vijfhonderd eigen "
                    "uren tegen tachtig euro per uur: driehonderdzestigduizend euro aan eigen inbreng zonder papierwerk-hel."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekenwerk: Consortiumbonus & €80-Uurtarief",
                    "subheading": "Hoe begrotingsontwerp het maximale uit de 25–80%-regeling haalt",
                    "items": [
                        {"label": "Casus A: Klein MKB (55%)", "value": "€495.000 (60%)", "note": "€825k × (45% + 15% bonus); binnen 70%-grens gebleven", "tone": "success"},
                        {"label": "Casus A: Middelgroot + TU", "value": "€405.000", "note": "€450k × 50% (€225k) + €225k TU × 80% (€180k) → totaal €900k (60%)", "tone": "primary"},
                        {"label": "Casus B: €80-uurtarief", "value": "€360.000 basis", "note": "4.500 uren × €80 vast tarief + €240k materiaal = €600k grondslag", "tone": "primary"},
                        {"label": "Stapeling WBSO / EIA", "value": "Geen staatssteun", "note": "WBSO & EIA zijn generieke fiscale maatregelen; combineerregels checken in §4.2", "tone": "neutral"}
                    ],
                    "callout": "Check bij gelijktijdig gebruik van DEI+ en EIA op hetzelfde activum of netto-investeringswaarde wordt verlaagd!"
                }
            },
            {
                "title": "6. Stapelen met WBSO, EIA en MIA\\Vamil",
                "durationSec": 65,
                "citation": "Handleiding DEI+ 2026, §4.2 (Combineren met fiscale regelingen)",
                "spokenText": (
                    "Tot slot een veelgestelde vraag: mag je DEI+ stapelen met WBSO, EIA of MIA-Vamil? Ja! Omdat "
                    "WBSO, EIA en MIA generieke fiscale regelingen zijn, tellen ze niet als Europese staatssteun. "
                    "Voor WBSO blijft gelden dat je tijdig je S&O-verklaring regelt en de netto loonheffingskorting "
                    "verlaagt jouw eigen financieringslast. Voor EIA en MIA geldt wel dat RVO in sommige demonstraties "
                    "de fiscale aftrek meeneemt bij de meerkosten- of vaststellingsberekening — reken dat dus vooraf uit."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Cost & Stacking Check",
                    "subheading": "Foutloze begroting met maximaal steunpercentage en fiscale hefboom",
                    "items": [
                        {"label": "1. Groeps-MKB vaststellen", "value": "Bijlage I AGVV", "note": "Check fte/omzet/balans incl. partner- en verbonden vennootschappen", "tone": "error"},
                        {"label": "2. Bonusdrempels bewaken", "value": "≤70% / ≥10% TU", "note": "Zorg voor harde veiligheidsmarge (bv. max 65% per partner)", "tone": "warning"},
                        {"label": "3. Uurtarief kiezen", "value": "€80 vs. Integraal", "note": "Reken €80 forfaitair vs. werkelijke kosten door vóór indiening", "tone": "primary"},
                        {"label": "4. WBSO & EIA koppelen", "value": "Netto hefboom", "note": "Benut WBSO op uren en controleer 3-maandenklok EIA bij bestelling", "tone": "success"}
                    ],
                    "callout": "Eenmaal gekozen uurtariefsystematiek ligt voor de hele 4-jarige looptijd vast — kies direct de juiste!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Hoeveel bedraagt in de DEI+ Handleiding 2026 het vaste forfaitaire uurtarief per gewerkt uur in de vereenvoudigde kostensystematiek?",
                "options": [
                    "€50 per uur",
                    "€65 per uur",
                    "€80 per uur",
                    "€125 per uur"
                ],
                "correct": 2,
                "explanation": "In de vereenvoudigde/vaste uurtarief-systematiek van de DEI+ Handleiding 2026 bedraagt het vaste uurtarief voor eigen gewerkte uren €80 per uur.",
                "citation": "Handleiding DEI+ 2026, §4.3"
            },
            {
                "question": "Een zelfstandig klein MKB-bedrijf (<50 fte) vormt samen met een grote onderneming een pilotconsortium (art. 25 AGVV). Onder welke voorwaarde ontvangen beide bedrijven de +15% samenwerkingsopslag?",
                "options": [
                    "Zodra beide bedrijven hetzelfde factuuradres delen.",
                    "De +15% samenwerkingsopslag geldt alleen bij demonstratieprojecten, nooit bij pilots.",
                    "Alleen als de grote onderneming 90% van de kosten betaalt.",
                    "Beide bedrijven moeten onafhankelijk zijn, er moet minstens één MKB deelnemen en geen enkele onderneming mag meer dan 70% van de subsidiabele kosten voor haar rekening nemen."
                ],
                "correct": 3,
                "explanation": "Voor daadwerkelijke samenwerking tussen ondernemingen onder art. 25 AGVV (pilots) geldt dat zij onafhankelijk zijn, minstens één MKB deelneemt en geen enkele onderneming meer dan 70% van de subsidiabele kosten draagt.",
                "citation": "Verordening (EU) 651/2014 (AGVV), art. 25 lid 6"
            },
            {
                "question": "Een startup met 18 fte heeft een jaaromzet van €2 miljoen, maar een industrieel concern bezit 60% van de aandelen. Welk basispercentage geldt in een DEI+ pilot (art. 25 AGVV)?",
                "options": [
                    "45% (klein MKB), omdat de startup zelf maar 18 fte heeft.",
                    "35% (middelgroot MKB), omdat ze net boven de 25%-grens zitten.",
                    "25% (grote onderneming), omdat door het >50%-belang de cijfers van het moederconcern 100% worden meegeteld.",
                    "80% (kennisinstelling)."
                ],
                "correct": 2,
                "explanation": "Via Bijlage I van de AGVV (>50% stemrecht/zeggenschap) is sprake van een verbonden onderneming; fte, omzet en balanstotaal van het concern tellen volledig mee, waardoor de startup als grote onderneming (25% basis) geldt.",
                "citation": "AGVV Bijlage I & Handleiding DEI+ 2026, §4.2"
            },
            {
                "question": "Welke maximale steunintensiteit bereikt een klein MKB-bedrijf in een DEI+-pilotproject inclusief MKB-status én samenwerkingsopslag?",
                "options": [
                    "45%",
                    "50%",
                    "60%",
                    "80%"
                ],
                "correct": 2,
                "explanation": "Een klein MKB start bij pilots (art. 25 AGVV) op 45% basis en kan met de +15% samenwerkings- of verspreidingsopslag stijgen naar maximaal 60% (de 80% is gereserveerd voor niet-economische activiteiten van onderzoeksorganisaties).",
                "citation": "Handleiding DEI+ 2026, §4.2"
            },
            {
                "question": "Zijn advieskosten voor het opstellen van de DEI+-subsidieaanvraag en verrekenbare btw subsidiabel binnen een DEI+-projectbegroting?",
                "options": [
                    "Beide zijn volledig subsidiabel tot €50.000.",
                    "Nee, subsidieadvieskosten voor het aanvragen en verrekenbare btw zijn niet subsidiabel.",
                    "Alleen advieskosten zijn subsidiabel; btw nooit.",
                    "Alleen verrekenbare btw is subsidiabel."
                ],
                "correct": 1,
                "explanation": "Kosten voor het schrijven of begeleiden van de subsidieaanvraag zijn niet subsidiabel, en btw mag uitsluitend in de begroting worden opgenomen voor zover de onderneming deze aantoonbaar niet kan verrekenen.",
                "citation": "Handleiding DEI+ 2026, §4.3"
            },
            {
                "question": "Waarom kunnen DEI+ en WBSO of EIA wél samen worden benut terwijl dubbele Europese subsidies vaak botsen?",
                "options": [
                    "Omdat de Belastingdienst nooit gegevens uitwisselt met RVO.",
                    "Omdat WBSO alleen voor gebouwen geldt.",
                    "Omdat WBSO en EIA generieke fiscale maatregelen zijn en geen Europese staatssteun vormen in de zin van de AGVV (let wel op specifieke samenloopregels).",
                    "Omdat EIA uitsluitend voor subsidies boven €25 miljoen bestaat."
                ],
                "correct": 2,
                "explanation": "De Handleiding DEI+ 2026 bevestigt expliciet dat EIA (en WBSO/MIA) generieke fiscale regelingen zijn en geen staatssteun; ze mogen onder voorwaarden naast DEI+ worden ingezet.",
                "citation": "Handleiding DEI+ 2026, §4.2"
            }
        ],
        "onePager": [
            {"title": "Pilot Percentages", "body": "Art. 25 AGVV basis: 25% groot, 35% middelgroot, 45% klein; +15% samenwerking/verspreiding → 40% / 50% / 60%."},
            {"title": "Kennisinstellingen", "body": "Onderzoeksorganisaties (niet-economisch) ontvangen tot 80% in consortia; dragen zij ≥10% + publicatierecht → bonus voor bedrijven."},
            {"title": "Demo Opslagen", "body": "Demonstratie-artikelen (36/41/47) geven eigen basis + MKB-opslag (+10% middelgroot, +20% klein), zonder +15% samenwerkingsbonus."},
            {"title": "70%-Consortiumregel", "body": "Bij bedrijfssamenwerking voor +15% bonus mag geen enkel bedrijf >70% kosten dragen en moet ≥1 MKB meedoen."},
            {"title": "EU MKB-Check", "body": "Toets altijd partner- (25–50%) en verbonden (>50%) ondernemingen op fte (<250), omzet (≤€50M) en balans (≤€43M)."},
            {"title": "Eigen Uren (€80/uur)", "body": "Keuze voor forfaitair vast uurtarief van €80/uur (eenvoudige controle) of werkelijke directe kosten + opslag."},
            {"title": "Apparatuur & Btw", "body": "Pilotapparatuur alleen via afschrijving (tenzij nul restwaarde in W&V); verrekenbare btw en aanvraagadvieskosten niet subsidiabel."},
            {"title": "Stapelen Fiscaal", "body": "WBSO en EIA/MIA zijn generieke fiscale regelingen (geen staatssteun); stem projectkosten en meerkosten vooraf af."}
        ]
    },
    {
        "id": 88,
        "code": "Module 88",
        "scheme": "DEI+",
        "track": "Staatssteun, CO₂ & Consortium",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst / Themabudget",
        "title": "10-Jaars CO₂-Reductie & Opschalingspotentieel Kwantitatief Onderbouwen",
        "durationSec": 445,
        "durationLabel": "7:25",
        "estManualReadMin": 65,
        "teams": ["Industrie", "Vastgoed", "Wonen", "Agrarisch", "Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Handleiding DEI+ 2026, §1.1 & §6; RVO DEI+ CO₂-berekening.xlsx 2026",
        "legalBasis": "Regeling nationale EZ-, LVVN- en KGG-subsidies § 4.2.10 (rangschikkings- en afwijzingsgronden)",
        "context": {
            "policyWhy": (
                "DEI+ subsidieert geen techniek om de techniek: de Nederlandse overheid wil aantoonbare "
                "broeikasgasreductie inkopen per bestede belasting-euro. Daarom toetst RVO zowel het directe "
                "klimaateffect van het project zelf als het realistische 10-jaars opschalingspotentieel na de start "
                "van het project — inclusief een verplichte toets of de CO₂-reductie in verhouding staat tot de subsidiekosten."
            ),
            "clientSignals": [
                "\"Onze pilot bespaart maar 80 ton CO₂ per jaar, dus dat zal wel te weinig zijn voor €800.000 subsidie\" → Bij een pilot draait de 10-jaars berekening óók om de opschaling naar de Nederlandse markt ná de pilot!",
                "\"We bouwen een nieuwe warmtepomp die alleen stroom uit het net gebruikt; is elektrificatie automatisch 100% CO₂-vrij?\" → Fout! Gebruik de verplichte RVO-emissiefactoren voor Nederlandse netstroom (niet nul!).",
                "\"Voor onze opschaling claimen we dat alle 8 miljoen Nederlandse huishoudens binnen 5 jaar overstappen\" → RVO prikt meteen door wensdenken heen; bewijs marktklaarheid met concrete afnemers, productiecapaciteit en netruimte.",
                "\"We bouwen slimme sturingssoftware zonder eigen hardware: hoe vullen we het Excel-sheet in?\" → Check of het thema indirecte CO₂ toelaat (zoals pilots in 2.2, 2.3, 2.7, 2.9 of randvoorwaardelijke demo's in 2.7).",
                "\"Hoeveel euro subsidie per vermeden ton CO₂ vindt RVO nog acceptabel?\" → De reductie moet 'in verhouding staan tot de kosten': hoe lager €/ton CO₂ over 10 jaar (project + opschaling), hoe sterker de beoordeling.",
                "\"We willen ook vermeden grondstofemissies in Brazilië meerekenen bij onze fabriek in Thema 2.1\" → Alleen subthema 2.5.1 (Circulaire economie) laat CO₂-winst buiten NL meetellen!"
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Directe + 10-Jaars Opschalingsrekening (Industrie)",
                    "title": "Industriële e-boiler met hoge-temperatuur zandbatterij in Nederlandse papier- & kartonsector",
                    "sector": "Industrie (Thema 2.3 Flexibilisering)",
                    "investment": "€1.500.000 subsidieaanvraag (demo/pilot op eerste productielocatie)",
                    "calculation": "Directe reductie: 2.800 ton CO₂/jr (project 10 jr = 28.000 ton). Opschaling naar 12 NL-fabrieken in jaar 4–10: +182.000 ton → totaal 210.000 ton CO₂ = €7,14 subsidie/ton",
                    "outcome": "Zeer overtuigende kosteneffectiviteit (€7,14/ton) onderbouwd met getekende intentieverklaringen van 3 sectorpartners en netcongestie-analyse."
                },
                {
                    "label": "Casus B — Indirecte CO₂-Onderbouwing (Gebouwde Omgeving 2.7)",
                    "title": "Dynamisch wijk-energiemanagementsysteem (EMS) voor 120 corporatiewoningen in Tilburg",
                    "sector": "Wonen / IT (Thema 2.7 Randvoorwaardelijk)",
                    "investment": "€480.000 subsidie voor demonstratie van het digitale regelplatform op 120 woningen",
                    "calculation": "Direct = 0 (software); indirecte besparing via geoptimaliseerde warmtepomp- en batterijsturing: 0,9 ton/woning/jr × 120 = 108 ton/jr, opschaling 15.000 woningen in 10 jr = 67.500 ton",
                    "outcome": "€7,11 subsidie/ton indirect; RVO keurt goed dankzij transparante meetmethode (nulmeting + referentiegroep zonder EMS)."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Valkuil #1",
                    "title": "Eigen emissiefactoren verzinnen of netstroom op 0 g CO₂ zetten",
                    "risk": "Wie netelektriciteit op nul CO₂ zet zonder aantoonbare additionele hernieuwbare opwek, krijgt de Excel-berekening direct terug als foutief.",
                    "recovery": "Gebruik uitsluitend de voorgeschreven emissiefactoren in RVO's officiële `DEI+ CO2 berekening.xlsx` (aardgas, stoom, elektriciteit per jaar)."
                },
                {
                    "rank": "Valkuil #2",
                    "title": "Onrealistische top-down opschaling ('1% van de wereldmarkt')",
                    "risk": "Een generieke marktgrafiek zonder productieplan, vergunningenpad, grondstofbeschikbaarheid of investeringsbereidheid bij afnemers leidt tot afwijzing op opschalingspotentieel.",
                    "recovery": "Bouw een bottom-up opschalingstabel per jaar (jaar 1 t/m 10): aantal installaties × reductie per stuk, gekoppeld aan leverancierscapaciteit en klant-LOI's."
                },
                {
                    "rank": "Valkuil #3",
                    "title": "Geen rekening houden met extra energieverbruik of grondstofschaarste",
                    "risk": "RVO eist expliciet inzicht in grondstoffenbeschikbaarheid, effecten op milieu/natuur en eventuele negatieve nevenemissies elders in het proces.",
                    "recovery": "Toon de volledige netto-energiebalans (inclusief pomp-, compressie- of koelverliezen) en beschrijf schaarse materialen en milieueffecten bij grootschalige uitrol."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 — Bepaal Scope: Direct vs. Indirect & NL vs. Mondiaal",
                    "detail": "Controleer of het thema directe NL-reductie vereist, indirecte reductie toelaat (pilots 2.2/2.3/2.7/2.9, demo 2.7), of mondiale keten-CO₂ accepteert (CE 2.5.1)."
                },
                {
                    "step": "Stap 2 — Definieer Baseline (Huidige Stand Techniek)",
                    "detail": "Stel eerlijk vast wat het gangbare fossiele of minder duurzame referentieproces uitstoot en leg energie- en massastromen vast."
                },
                {
                    "step": "Stap 3 — Vul `DEI+ CO2 berekening.xlsx` (Horizon 10 Jaar)",
                    "detail": "Reken zowel projecteffect als bottom-up opschaling over 10 jaar na projectstart door met de officiële RVO-emissiefactoren."
                },
                {
                    "step": "Stap 4 — Veranker Opschaling in Markt, Grondstoffen & Net",
                    "detail": "Koppel de tonnen aan een realistisch commercieel uitrolplan, intentieverklaringen (LOI's), netcongestie-toets en grondstoffenbeschikbaarheid."
                }
            ],
            "nlBestPractice": (
                "Splits in het RVO Excel-model altijd glashelder tussen de directe installatie-winst (het referentieproject) "
                "en de uitrolcurve over jaar 4 tot en met 10, ondersteund door getekende Letters of Intent (LOI's) van "
                "potentiële vervolgklanten — dat maakt een 10-jaars claim meteen geloofwaardig."
            ),
            "stackingLinks": [
                {"label": "Hoe werkt mondiale voetafdruk-CO₂ bij Circulaire Economie (2.5.1)?", "relation": "Combineren", "targetModuleId": 83},
                {"label": "Specifieke LCA-regels bij Waterstof, CCUS & negatieve emissies", "relation": "Combineren", "targetModuleId": 85},
                {"label": "Top 3 afwijzingsfouten rond innovatiegraad & opschalingsplan", "relation": "Vervolgstap", "targetModuleId": 94}
            ]
        },
        "scenes": [
            {
                "title": "1. De Twee Horizonnen: Projectreductie én 10-Jaars Opschaling",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §1.1 & §6",
                "spokenText": (
                    "Bij DEI+ vraagt RVO niet één, maar twee CO₂-cijfers: wat bespaart het project zelf, én hoeveel "
                    "CO₂ bespaart grootschalige toepassing van deze innovatie in Nederland binnen tien jaar na de "
                    "start van het project? Zeker bij pilots is de directe besparing tijdens de test nog klein; dan "
                    "leunt de beoordeling zwaar op de vraag of jouw uitrolcurve in jaar vier tot en met tien "
                    "groot genoeg is en in verhouding staat tot het gevraagde subsidiebedrag."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "DEI+ CO₂-Beoordelingskader (10 Jaar)",
                    "subheading": "Verplichte bijlage: RVO DEI+ CO₂-berekening (Excel)",
                    "items": [
                        {"label": "Horizon", "value": "10 jaar na start", "note": "Cumulatieve reductie van project + vervolgopschaling in NL", "tone": "primary"},
                        {"label": "Kosteneffectiviteit", "value": "€ / ton CO₂", "note": "Verhouding gevraagde subsidie tot totale 10-jaars reductie moet kloppen", "tone": "success"},
                        {"label": "Locatie-eis", "value": "Nederland (tenzij CE)", "note": "Alleen subthema 2.5.1 CE algemeen laat buitenlandse keten-CO₂ meetellen", "tone": "warning"},
                        {"label": "Verplichte extra check", "value": "Grondstoffen & natuur", "note": "Beschrijf grondstofbeschikbaarheid en milieueffect bij opschaling", "tone": "neutral"}
                    ],
                    "callout": "Let op: niet de terugverdientijd van de subsidie, maar de geloofwaardigheid van de 10-jaars uitrol maakt het verschil!"
                }
            },
            {
                "title": "2. De Referentiesituatie & RVO Emissiefactoren",
                "durationSec": 75,
                "citation": "RVO DEI+ CO₂-berekening.xlsx & Handleiding §6",
                "spokenText": (
                    "Elke CO₂-berekening begint met een eerlijke baseline: wat is de gangbare techniek volgens de "
                    "huidige stand van de technologie als het project niet doorgaat? Je trekt de uitstoot van de "
                    "nieuwe situatie af van die referentiesituatie. Gebruik in het Excel-format uitsluitend de "
                    "ingebouwde RVO-emissiefactoren. Een veelgemaakte fout bij elektrificatie is netstroom op nul "
                    "zetten: Nederlandse netstroom heeft een afnemende, maar reële emissiefactor per kilowattuur."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Rekenregels in `DEI+ CO2 berekening.xlsx`",
                    "subheading": "Van referentiesituatie naar zuivere netto CO₂-winst",
                    "items": [
                        {"label": "1. Referentie (Baseline)", "value": "Stand der techniek", "note": "Vergelijk tegen het gangbare fossiele/minder duurzame alternatief in NL", "tone": "primary"},
                        {"label": "2. Emissiefactoren", "value": "RVO-tabel verplicht", "note": "Gebruik de standaardfactoren aardgas, elektriciteit (niet 0!) en brandstoffen", "tone": "warning"},
                        {"label": "3. Netto-balans", "value": "Incl. hulpenergie", "note": "Tel extra elektriciteits-, stoom- of transportverbruik van innovatie eerlijk op", "tone": "neutral"},
                        {"label": "4. Buitenlandse keten", "value": "Alleen in 2.5.1 CE", "note": "In andere thema's telt vermeden uitstoot buiten Nederland niet mee", "tone": "error"}
                    ],
                    "callout": "Eigen groene stroom achter de meter? Toon aan dat de opwek additioneel is of gebruik de RVO-netfactor."
                }
            },
            {
                "title": "3. Directe vs. Indirecte CO₂-Reductie per Thema",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §1.1",
                "spokenText": (
                    "Kan software, een sensor of een nieuw gevelmontagesysteem dat zelf geen gas brandt wel DEI+ "
                    "krijgen? Dat hangt af van de combinatie van thema en projecttype. RVO staat indirecte "
                    "CO₂-reductie expliciet toe bij pilotprojecten in vier thema's: energie uit hernieuwbare "
                    "bronnen, flexibilisering, gebouwde omgeving én waterstof en groene chemie. Bij demonstraties "
                    "mag indirecte reductie uitsluitend voor randvoorwaardelijke innovaties in gebouwde omgeving."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Wanneer Mag Indirecte CO₂-Reductie?",
                    "subheading": "Strakke tabel per DEI+-thema en projecttype (2026)",
                    "items": [
                        {"label": "Pilots 2.2, 2.3, 2.7, 2.9", "value": "Indirect toegestaan", "note": "Hernieuwbaar, Flexibilisering, Gebouwde Omgeving & Waterstof/Groene Chemie", "tone": "success"},
                        {"label": "Demo 2.7 (randvoorw.)", "value": "Indirect toegestaan", "note": "Alleen voor randvoorwaardelijke innovaties in Verduurzaming gebouwde omgeving", "tone": "success"},
                        {"label": "Demo 2.1 (Efficiëntie)", "value": "Direct bij aanvrager!", "note": "Besparing moet direct binnen de eigen onderneming neerslaan", "tone": "error"},
                        {"label": "Overige demo's", "value": "Direct aantoonbaar", "note": "Project zelf moet fysiek binnen scope aantoonbare CO₂-reductie leveren", "tone": "warning"}
                    ],
                    "callout": "Ook bij toegestane indirecte CO₂ geldt: kwantificeer de schakel zo concreet mogelijk met meetbare aannames."
                }
            },
            {
                "title": "4. Bottom-up Opschalingsplan Bouwen dat Overtuigt",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §3.2 & §6",
                "spokenText": (
                    "Waar sneuvelen de meeste CO₂-onderbouwingen op? Niet op de techniekformule, maar op een "
                    "zweverig opschalingsverhaal. Zeggen dat Nederland honderd fabrieken heeft en jij er over "
                    "tien jaar vijftig verduurzaamt, overtuigt een RVO-beoordelaar niet. Bouw een bottom-up model: "
                    "welke marktsegmenten zijn technisch geschikt, hoe schaalt jouw productie- en installatiecapaciteit "
                    "op per jaar, welke investeringskosten moet een klant straks betalen en zijn er al intentieverklaringen?"
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Bottom-Up Opschalingsmodel (Casus A & B)",
                    "subheading": "Zo rekenen we in de praktijk naar < €10 subsidie per ton CO₂",
                    "items": [
                        {"label": "Casus A: Direct (10 jr)", "value": "28.000 ton CO₂", "note": "Zandbatterij + e-boiler in papierfabriek (2.800 ton/jr × 10 jaar)", "tone": "primary"},
                        {"label": "Casus A: Uitrol 12 fabrieken", "value": "+182.000 ton CO₂", "note": "Jaar 4–10 in NL-papiersector → totaal 210.000 ton (€7,14/ton subsidie)", "tone": "success"},
                        {"label": "Casus B: EMS Gebouwen", "value": "67.500 ton indirect", "note": "0,9 ton/woning/jr × 15.000 woningen opschaling (€7,11/ton subsidie)", "tone": "success"},
                        {"label": "Bewijskracht bijlagen", "value": "LOI's + Capex-case", "note": "Klant-intentieverklaringen en aantoonbare klant-TVT na marktintroductie", "tone": "neutral"}
                    ],
                    "callout": "Een commercieel opschalingsplan zonder winstgevende businesscase voor de toekomstige koper mislukt bij RVO."
                }
            },
            {
                "title": "5. Grondstoffen, Natuur & Netcongestie in het Rekenwerk",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §2.7 & §6",
                "spokenText": (
                    "RVO kijkt in 2026 breder dan koolstof alleen. In je projectplan moet je onderbouwen hoe bij "
                    "grootschalige uitrol rekening is gehouden met de beschikbaarheid van kritieke grondstoffen — "
                    "denk aan lithium, kobalt, platina of duurzame biomassa — én de effecten op milieu en natuur, "
                    "zoals stikstof of waterverbruik. En check bij elektrische opschaling de netcongestie: een "
                    "prachtige CO₂-tabel voor tien megawatt extra aansluiting die tien jaar op de wachtlijst staat "
                    "verliest meteen geloofwaardigheid."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Drie Realiteitschecks op je CO₂-Claim",
                    "subheading": "Waar RVO-adviseurs kritisch op doorvragen tijdens de beoordeling",
                    "items": [
                        {"label": "Netstroom = 0 fout", "value": "Directe correctie", "note": "Reken altijd met RVO-emissiefactoren voor netelektriciteit tenzij dedicated nieuw", "tone": "error"},
                        {"label": "Grondstoffenschaarste", "value": "Verplichte paragraaf", "note": "Onderbouw beschikbaarheid kritieke materialen en impact op natuur/milieu", "tone": "warning"},
                        {"label": "Netcongestie-negering", "value": "Geloofwaardigheid", "note": "Laat zien hoe opschaling omgaat met beperkte netcapaciteit of flexibele sturing", "tone": "warning"},
                        {"label": "Top-down marktgok", "value": "Te zwak", "note": "Vervang '5% van EU' door concrete pijplijn, productiecapaciteit en klant-TVT", "tone": "error"}
                    ],
                    "callout": "Beschrijf transparant de aannames én onzekerheden in een gevoeligheidsanalyse (+/−20% energieprijs)."
                }
            },
            {
                "title": "6. Adviesworkflow Kwantitatieve CO₂-Onderbouwing",
                "durationSec": 70,
                "citation": "Handleiding DEI+ 2026, §6 & RVO Projectidee",
                "spokenText": (
                    "Pak het Excel-werk dus gestructureerd aan. Kies eerst de toegestane scope van jouw thema: "
                    "direct of indirect, nationaal of in CE mondiaal. Leg vervolgens de baseline en energiebalans "
                    "vast met de officiële RVO-emissiefactoren. Bouw daarna een realistische tienjaars uitrolcurve "
                    "ondersteund door intentieverklaringen en een grondstoffen- en netcheck. Laat het resultaat "
                    "tot slot tegenlezen door een procesingenieur voordat het in eLoket gaat."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4 Stappen naar een Waterdichte CO₂-Case",
                    "subheading": "Van nulsituatie naar overtuigende €/ton en marktuitrol",
                    "items": [
                        {"label": "1. Scope & Referentie", "value": "Baseline bepalen", "note": "Check direct/indirect-regel van thema en zet eerlijke standaardtechniek neer", "tone": "primary"},
                        {"label": "2. RVO CO₂-Excel", "value": "Officiële factoren", "note": "Bereken netto energie-/massastromen jaar 1 t/m 10 zonder 0-stroomfout", "tone": "success"},
                        {"label": "3. Bottom-up opschaling", "value": "Aantal × reductie", "note": "Koppel uitrol aan fabriekscapaciteit, klant-TVT, LOI's en netcongestie", "tone": "primary"},
                        {"label": "4. Milieu- & grondstofcheck", "value": "Duurzame keten", "note": "Adresseer schaarse materialen, vergunningen en mogelijke rebound-effecten", "tone": "neutral"}
                    ],
                    "callout": "Goede CO₂-cijfers zonder onderliggende bronvermelding in het projectplan worden door RVO niet meegewogen."
                }
            }
        ],
        "quiz": [
            {
                "question": "Over welke tijdshorizon moet het opschalingspotentieel voor CO₂-reductie in een DEI+-aanvraag worden onderbouwd?",
                "options": [
                    "Binnen 10 jaar na de start van het project.",
                    "Alleen tijdens het eerste projectjaar.",
                    "Over een periode van precies 25 jaar na eindvaststelling.",
                    "Alleen over de fiscale afschrijvingstermijn van 5 jaar."
                ],
                "correct": 0,
                "explanation": "Naast de directe reductie van het project zelf vraagt RVO in de DEI+ een kwantitatieve onderbouwing van het CO₂-reductie- en opschalingspotentieel in Nederland binnen 10 jaar na de start van het project.",
                "citation": "Handleiding DEI+ 2026, §1.1 & §6"
            },
            {
                "question": "Een klant vervangt een aardgasoven door een elektrische oven op netstroom en rekent bij de CO₂-berekening 0 gram CO₂ per kWh netstroom. Waarom keurt RVO dit af?",
                "options": [
                    "Omdat netelektriciteit in Nederland nog een niet-nul emissiefactor heeft die verplicht via het RVO-berekeningsformat moet worden toegepast.",
                    "Omdat elektrische ovens helemaal geen DEI+-subsidie mogen ontvangen.",
                    "Omdat alleen waterstofovens een emissiefactor hebben.",
                    "Omdat de Belastingdienst een aparte energiefactor vaststelt."
                ],
                "correct": 0,
                "explanation": "In RVO's `DEI+ CO2 berekening.xlsx` gelden vaste voorgeschreven emissiefactoren voor netelektriciteit; wie onterecht met nul uitstoot rekent, overschat de klimaatwinst.",
                "citation": "RVO DEI+ CO₂-berekening 2026"
            },
            {
                "question": "In welke situatie mag een DEI+-demonstratieproject een uitsluitend indirecte bijdrage aan CO₂-reductie onderbouwen (zonder eigen fysieke CO₂-reductie op de locatie)?",
                "options": [
                    "Bij elk thema, zolang het maar om een groot bedrijf gaat.",
                    "Indirecte CO₂-reductie is alleen toegestaan bij VEKI, nooit bij DEI+.",
                    "Bij demonstratieprojecten in Thema 2.1 Energie-efficiëntie.",
                    "Bij demonstratieprojecten van randvoorwaardelijke innovaties binnen het thema Verduurzaming gebouwde omgeving (2.7)."
                ],
                "correct": 3,
                "explanation": "Volgens §1.1 van de DEI+ Handleiding 2026 is indirecte CO₂-reductie toegestaan voor pilotprojecten in 2.2, 2.3, 2.7 en 2.9, én bij demonstraties uitsluitend voor randvoorwaardelijke innovaties in Verduurzaming gebouwde omgeving (2.7).",
                "citation": "Handleiding DEI+ 2026, §1.1"
            },
            {
                "question": "Naast de pure CO₂-cijfers over 10 jaar verplicht RVO bij de opschalingsparagraaf in het DEI+-projectplan ook een toelichting op:",
                "options": [
                    "De beschikbaarheid van benodigde grondstoffen en de effecten van grootschalige toepassing op milieu en natuur.",
                    "Het aantal parkeerplaatsen rondom het laboratorium.",
                    "De exacte verkoopprijs van alle aandelen van de aanvrager over 10 jaar.",
                    "Alleen het aantal buitenlandse beurzen dat bezocht wordt."
                ],
                "correct": 0,
                "explanation": "De Handleiding DEI+ vereist een onderbouwing van de wijze waarop bij grootschalige opschaling rekening wordt gehouden met grondstoffenbeschikbaarheid (zoals schaarse metalen) en effecten op milieu en natuur.",
                "citation": "Handleiding DEI+ 2026, §6"
            },
            {
                "question": "Wat is de beste manier om een 10-jaars opschalingsclaim (bijv. 15 vervolgfabrieken in Nederland) geloofwaardig te maken voor een RVO-beoordelaar?",
                "options": [
                    "Een grove schatting opnemen dat 'de markt 10% per jaar groeit'.",
                    "Een bottom-up uitroltabel per jaar opstellen met aantallen installaties, een economisch haalbare klant-TVT na marktintroductie, netcapaciteitscheck en ondertekende intentieverklaringen (LOI's).",
                    "Het gevraagde subsidiebedrag verdubbelen om groter te lijken.",
                    "Dezelfde installatie tien keer meetellen in het directe tabblad."
                ],
                "correct": 1,
                "explanation": "RVO beoordeelt het realisme van de opschaling: een bottom-up uitrolplan gekoppeld aan economisch perspectief voor toekomstige afnemers, productiecapaciteit en klant-LOI's overtuigt veel sterker dan een top-down percentage.",
                "citation": "Handleiding DEI+ 2026, §3.2 & §6"
            },
            {
                "question": "Een bedrijf wil bij een gasbesparend droogproces (Thema 2.1) ook de bespaarde methaanemissie bij een aardgasveld buiten Europa in de CO₂-tabel optellen. Mag dat?",
                "options": [
                    "Ja, alle buitenlandse ketenemissies tellen in elk DEI+-thema mee.",
                    "Ja, mits de klant een extra accountantscontrole betaalt.",
                    "Nee, alleen subthema 2.5.1 (Circulaire economie algemeen) staat toe om ook CO₂-reductie buiten Nederland mee te tellen.",
                    "Alleen als het aardgasveld in Azië ligt."
                ],
                "correct": 2,
                "explanation": "Buiten subthema 2.5.1 (Circulaire economie algemeen) stuurt DEI+ strikt op CO₂-reductie in Nederland aan de hand van de voorgeschreven nationale emissiefactoren.",
                "citation": "Handleiding DEI+ 2026, §1.1"
            }
        ],
        "onePager": [
            {"title": "Twee CO₂-Pijlers", "body": "Onderbouw zowel het directe projecteffect als de cumulatieve Nederlandse opschaling over 10 jaar na projectstart."},
            {"title": "Kosteneffectiviteit", "body": "De totale CO₂-reductie moet in gezonde verhouding staan tot het gevraagde subsidiebedrag (€/ton CO₂)."},
            {"title": "Baseline & Factoren", "body": "Vergelijk tegen gangbare stand der techniek en gebruik uitsluitend de officiële factoren in `DEI+ CO2 berekening.xlsx`."},
            {"title": "Netto-Energiebalans", "body": "Neem ook extra elektriciteits-, warmte- of hulpenergieverbruik van de nieuwe installatie eerlijk mee."},
            {"title": "Indirecte CO₂-Regels", "body": "Toegestaan voor pilots in 2.2, 2.3, 2.7 & 2.9 en voor randvoorwaardelijke demo's in 2.7 Gebouwde Omgeving."},
            {"title": "Buitenlandse Scope", "body": "Alleen subthema 2.5.1 (Circulaire economie) telt internationale keten-CO₂ mee; overige thema's uitsluitend in Nederland."},
            {"title": "Bottom-Up Opschaling", "body": "Onderbouw aantallen installaties per jaar met klant-businesscase (TVT), productiecapaciteit, netcongestie en LOI's."},
            {"title": "Grondstof & Natuur", "body": "Verplicht in plan: analyseer schaarste van kritieke grondstoffen en milieu-/natuureffecten bij massale uitrol."}
        ]
    }
])

MODULES.extend([
    {
        "id": 89,
        "code": "Module 89",
        "scheme": "DEI+",
        "track": "Staatssteun, CO₂ & Consortium",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst / Themabudget",
        "title": "Consortiumvorming bij DEI+: Penvoerder, Samenwerkingsovereenkomst & IP-Verdeling",
        "durationSec": 440,
        "durationLabel": "7:20",
        "estManualReadMin": 60,
        "teams": ["Alle teams", "Industrie", "IT", "Secretariaat", "Vastgoed"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Handleiding DEI+ 2026, §3.1 & §4.2; RVO.nl/dei/aanvragen (Machtigingen & Samenwerkingsverband)",
        "legalBasis": "Regeling nationale EZ-, LVVN- en KGG-subsidies § 4.2.10; Kaderbesluit EZ-subsidies; AGVV art. 25 & O&O&I-kaderregeling",
        "context": {
            "policyWhy": (
                "Klimaatinnovaties mislukken zelden op één component; vaak zijn een technologieontwikkelaar, een "
                "industriële eindgebruiker en een kennisinstelling samen nodig om de techniek praktijkrijp te maken. "
                "DEI+ stimuleert daarom consortia met een +15% samenwerkingsbonus in pilots, maar stelt strenge eisen "
                "aan penvoerderschap, ondertekende machtigingen, OIM-checks en marktconforme IP-afspraken."
            ),
            "clientSignals": [
                "\"De technische universiteit wil het project trekken en dus penvoerder zijn\" → Let op: de hoofdaanvrager/penvoerder van een DEI+-project moet een in Nederland (of BES) gevestigde onderneming zijn!",
                "\"Eén klein partnerbedrijf staat eigenlijk bijna failliet, maar ze leveren maar 5% van de uren\" → Fatale blokkade: álle ondernemingen in het consortium moeten de OIM-toets doorstaan.",
                "\"De hogeschool draagt haar nieuwe patenten straks gratis over aan ons als MKB-bedrijf\" → Pas op voor verboden indirecte staatssteun! IP-overdracht van een kennisinstelling moet tegen marktconforme vergoeding.",
                "\"Een Duitse of Belgische toeleverancier wil meedoen als volwaardige consortiumpartner\" → Buitenlandse partners mogen in een consortium met het Engelstalige aanmeldings- en machtigingsformulier (check NL-effect).",
                "\"De naam van de penvoerder op de machtiging wijkt iets af van het KvK-uittreksel in eLoket\" → Formeel afwijzingsrisico: projectnaam en penvoerdersnaam op machtigingen moeten 100% gelijk zijn aan het aanvraagformulier!",
                "\"Een waterschap wil als partner investeren in biogasopwerking; krijgen zij subsidie?\" → Gemeenten en provincies krijgen €0 cash, maar waterschappen kunnen onder voorwaarden wél DEI+-subsidie ontvangen."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — MKB + Eindgebruiker + TU (IP & +15% Bonus)",
                    "title": "Consortium voor membraanfiltratie-pilot met universiteit en voedselverwerker",
                    "sector": "Industrie / Agrarisch (Consortium van 4 partijen)",
                    "investment": "€1.600.000 (€700k machinebouwer klein MKB, €450k eindgebruiker middelgroot, €250k TU, €200k gemeente zonder subsidie)",
                    "calculation": "Subsidiabel €1,4M (gemeente €0): machinebouwer 60% (€420k) + eindgebruiker 50% (€225k) + TU 80% (€200k); TU draagt 17,9% (≥10%) en behoudt publicatierecht",
                    "outcome": "€845.000 totale subsidie + waterdichte samenwerkingsovereenkomst met marktconforme optieprijs voor TU-voorgrond-IP."
                },
                {
                    "label": "Casus B — Buitenlandse Partner & Intermediair-Machtiging",
                    "title": "Biogas-upgradingdemonstratie met waterschap en Belgische membraanpartner",
                    "sector": "Industrie / Waterketen",
                    "investment": "€2.500.000 demonstratiekosten met 1 NL-onderneming (penvoerder), 1 waterschap en 1 Belgische partner",
                    "calculation": "Penvoerder verzamelt NL-machtigingen + Engelstalig machtigingsformulier Belgische partner + intermediair-machtiging voor adviseur (eHerkenning)",
                    "outcome": "Volledige formele ontvankelijkheid op dag 1; heldere verdeling van voorschotten en eindverantwoording vastgelegd."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Valkuil #1",
                    "title": "Indirecte staatssteun door gratis IP van kennisinstelling",
                    "risk": "Als een universiteit of TO2-instelling (die 80% niet-economische steun krijgt) automatisch alle uitvindingen om niet overdraagt aan een bedrijf, ontstaat verboden indirecte staatssteun.",
                    "recovery": "Regel in de samenwerkingsovereenkomst dat bedrijven marktconform betalen voor (exclusieve) toegang tot gegenereerd IP, of laat IP pro-rata bij de uitvinder plus gebruikslicentie tegen marktprijs."
                },
                {
                    "rank": "Valkuil #2",
                    "title": "Onvolledige of inconsistente machtigingsformulieren bij indiening",
                    "risk": "Ontbreekt één ondertekend aanmeldings- en machtigingsformulier (of verschilt de project-/penvoerdersnaam van het formulier), dan is de aanvraag formeel onvolledig.",
                    "recovery": "Verzamel uiterlijk 2 weken vóór indiening alle ondertekende machtigingen (NL en Engels voor buitenlandse partners) en controleer KvK-naamgeving letterlijk."
                },
                {
                    "rank": "Valkuil #3",
                    "title": "Eén zwakke partner vertraagt of blokkeert het hele consortium",
                    "risk": "Een consortiumpartner in moeilijkheden (OIM), faillissement tijdens uitvoering of weigering van accountantscontrole raakt alle deelnemers via de penvoerder.",
                    "recovery": "Neem in de samenwerkingsovereenkomst harde governance-clausules op: OIM-garantie, vervangingsrecht voor partners, urenrapportageplicht en verrekening van voorschotten."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 — Wijs Penvoerder & Ondernemingen Aan",
                    "detail": "Selecteer één in NL/BES gevestigde onderneming als penvoerder (geen gemeente/universiteit) en check dat minimaal één onderneming meedoet."
                },
                {
                    "step": "Stap 2 — Verzamel Machtigingen & OIM-Stukken per Partner",
                    "detail": "Laat elke deelnemer het aanmeldings- en machtigingsformulier (eventueel Engelstalig) + 4 OIM-documenten en intermediair-machtiging (eHerkenning) tekenen."
                },
                {
                    "step": "Stap 3 — Stel Samenwerkingsovereenkomst & IP-Regeling Op",
                    "detail": "Leg achtergrond-/voorgrond-IP, publicatierechten (≥10%-eis kennisinstelling), aansprakelijkheid en voorschotverdeling juridisch vast."
                },
                {
                    "step": "Stap 4 — Spelcontrole Namen & Rekenbladen vóór eLoket",
                    "detail": "Controleer dat projecttitel, penvoerder, KvK-nummers en budgetaandelen tussen formulier, machtigingen en begroting 100% identiek zijn."
                }
            ],
            "nlBestPractice": (
                "Zet een getekende concept-samenwerkingsovereenkomst (of minimaal bindende term sheet) en alle "
                "partnermachtigingen minimaal tien werkdagen vóór de geplande indieningsdatum op slot — last-minute "
                "handtekeningen bij buitenlandse partners of besturen van universiteiten zijn de #1 vertrager."
            ),
            "stackingLinks": [
                {"label": "Check het AGVV- en OIM-kader voor alle consortiumpartners", "relation": "Combineren", "targetModuleId": 86},
                {"label": "MKB-samenwerking zonder grootbedrijf op TRL 4–7: vergelijk MIT R&D", "relation": "Alternatief", "targetModuleId": 105},
                {"label": "Wat als een consortiumpartner uitvalt tijdens uitvoering?", "relation": "Vervolgstap", "targetModuleId": 93}
            ]
        },
        "scenes": [
            {
                "title": "1. De Rol van de Penvoerder & Intermediair in eLoket",
                "durationSec": 75,
                "citation": "RVO.nl/dei/aanvragen (Machtig een deelnemer als penvoerder)",
                "spokenText": (
                    "Werk je met meerdere organisaties samen in een DEI+-project, dan wijst het samenwerkingsverband "
                    "één penvoerder aan. Die penvoerder moet een onderneming zijn — dus geen universiteit of "
                    "gemeente — en dient namens het hele consortium de aanvraag in via eLoket. Ook de voorschotten "
                    "en de eindvaststelling lopen via de penvoerder. Schakel je als adviseur zelf als intermediair "
                    "in op eigen eHerkenning, dan teken je bovendien een aparte intermediair-machtiging."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Consortiumrollen bij DEI+ (eLoket)",
                    "subheading": "Penvoerder, deelnemers, intermediair en overheden",
                    "items": [
                        {"label": "Penvoerder", "value": "NL-onderneming", "note": "Dient aanvraag in, is juridisch aanspreekpunt en verdeelt voorschotten", "tone": "primary"},
                        {"label": "Deelnemers (partners)", "value": "Eigen machtiging", "note": "Elke partner tekent aanmeldings- & machtigingsformulier (+ Engelse versie)", "tone": "success"},
                        {"label": "Intermediair (adviseur)", "value": "Eigen eHerkenning", "note": "Penvoerder machtigt intermediair én stuurt alle partnermachtigingen mee", "tone": "neutral"},
                        {"label": "Gemeenten / Provincies", "value": "€0 cash-subsidie", "note": "Mogen partner zijn; alleen waterschappen onder voorwaarden subsidiabel", "tone": "warning"}
                    ],
                    "callout": "Let op: de naam van de penvoerder en de projecttitel moeten op elke machtiging exact gelijk zijn aan het aanvraagformulier!"
                }
            },
            {
                "title": "2. De Samenwerkingsovereenkomst & Bonus-Governance",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §3.1 & §4.2",
                "spokenText": (
                    "Zonder getekende samenwerkingsovereenkomst riskeer je in een consortium ellende bij de verdeling "
                    "van gelden, aansprakelijkheid én de vijftien procent samenwerkingsbonus. In de overeenkomst leg "
                    "je de werkpakketten, het budget per partner, de geheimhouding, een exit-clausule als iemand "
                    "uitvalt en de verdeling van voorschotten vast. Zorg dat de afspraken naadloos aansluiten op de "
                    "zeventig-procentgrens tussen bedrijven of de tien-procentgrens voor een onderzoeksorganisatie."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Essentiële Clausules in de Samenwerkingsovereenkomst",
                    "subheading": "Wat RVO en verstandige consortiumpartners contractueel verankeren",
                    "items": [
                        {"label": "Werkpakketten & Budget", "value": "Aandeel per partner", "note": "Bewaak max. 70% aandeel per onderneming of ≥10% kennisinstelling", "tone": "primary"},
                        {"label": "Voorschot & Terugbetaling", "value": "Doorbetaaltermijn", "note": "Penvoerder stort RVO-voorschotten pro-rata door en regelt terugvordering bij fout", "tone": "warning"},
                        {"label": "OIM & Controleverklaring", "value": "Accountability", "note": "Verplichting voor tijdige urenstaten, OIM-check en eigen accountantsverklaring", "tone": "error"},
                        {"label": "Exit & Vervanging", "value": "Continuïteit", "note": "Afspraken over gebruik achtergrond-IP als een partner halverwege stopt", "tone": "neutral"}
                    ],
                    "callout": "Stuur geen loze intentieverklaring: echte samenwerking vereist gedeeld technisch risico en wederkerige sturing."
                }
            },
            {
                "title": "3. IP-Verdeling & Indirecte Staatssteun met Kennisinstellingen",
                "durationSec": 75,
                "citation": "EU Kaderregeling O&O&I & Handleiding DEI+ 2026, §4.2",
                "spokenText": (
                    "Werk je samen met een universiteit, hogeschool of TO2-instelling zoals TNO? Dan kijkt "
                    "Brussel heel scherp naar intellectueel eigendom. Omdat de kennisinstelling tot tachtig procent "
                    "niet-economische subsidie krijgt, mag ze de resultaten niet gratis cadeau doen aan de bedrijven "
                    "in het consortium — dat zou verboden indirecte staatssteun zijn. Leg vast dat nieuwe "
                    "IP-rechten tegen een marktconforme vergoeding worden overgedragen of in licentie gaan, én dat "
                    "de kennisinstelling mag publiceren."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "IP-Regels bij Kennisinstellingen (Indirecte Staatssteun)",
                    "subheading": "Hoe voorkom je dat 80% kennissteun als verboden bedrijfssteun geldt?",
                    "items": [
                        {"label": "Achtergrond-IP", "value": "Blijft bij eigenaar", "note": "Bestaande kennis wordt uitsluitend voor uitvoering project in bruikleen gegeven", "tone": "neutral"},
                        {"label": "Voorgrond-IP (resultaten)", "value": "Marktconforme prijs", "note": "Overdracht/exclusieve licentie aan bedrijf vereist marktconforme vergoeding", "tone": "warning"},
                        {"label": "Publicatierecht", "value": "Verplicht borgen", "note": "Kennisinstelling moet eigen resultaten (na redelijke octrooi-check) mogen publiceren", "tone": "success"},
                        {"label": "Gratis IP-clausule", "value": "Indirecte staatssteun!", "note": "Automatische overdracht voor €0 aan bedrijven maakt steun onrechtmatig", "tone": "error"}
                    ],
                    "callout": "Gebruik bij twijfel de beproefde RVO/NWO-modelclausules met een tijdelijk geheimhoudingsvenster voor patentering."
                }
            },
            {
                "title": "4. Buitenlandse Partners, Waterschappen & Gemeenten",
                "durationSec": 70,
                "citation": "RVO.nl/dei/aanvragen & Handleiding DEI+ 2026, §3.1",
                "spokenText": (
                    "Wie mag er naast Nederlandse BV's eigenlijk meedoen in een consortium? Buitenlandse bedrijven "
                    "mogen partner zijn — let op het speciale Engelstalige aanmeldings- en machtigingsformulier — "
                    "zolang de hoofdaanvrager in Nederland of op de BES-eilanden zit en de klimaatwinst hier landt. "
                    "Gemeenten en provincies zijn welkome aanjagers zonder subsidiebudget; waterschappen vormen "
                    "een bekende uitzondering en kunnen onder voorwaarden zelf ook subsidie ontvangen."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Speciale Deelnemers in een DEI+-Consortium",
                    "subheading": "Buitenlandse bedrijven, gemeenten, provincies en waterschappen",
                    "items": [
                        {"label": "Buitenlandse partner", "value": "Engels formulier", "note": "Toegestaan in consortium; gebruikt Engelstalig machtigings- & OIM-pakket", "tone": "primary"},
                        {"label": "Gemeente / Provincie", "value": "Partner zonder cash", "note": "Verhoogt draagvlak (bijv. wijkprojecten), maar krijgt zelf €0 DEI+-geld", "tone": "neutral"},
                        {"label": "Waterschappen", "value": "Uitzondering mogelijk", "note": "Kunnen onder voorwaarden wél zelf subsidie ontvangen binnen DEI+", "tone": "success"},
                        {"label": "Dochter-/zusterbedrijf", "value": "Intermediair-check", "note": "Namens dochter-/zusterbedrijf indienen vereist ondertekende machtiging", "tone": "warning"}
                    ],
                    "callout": "Vergeet nooit dat ook buitenlandse partners hun geconsolideerde jaarrapport + organogram voor de OIM-toets moeten leveren!"
                }
            },
            {
                "title": "5. Twee Praktijkcases: Consortiumstructuur & Formulieren",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §4.2 & RVO.nl/dei/aanvragen",
                "spokenText": (
                    "Bekijk hoe beide consortia worden gebouwd. In casus A zetten we een vierpartijenconsortium op "
                    "met een kleine machinebouwer, een middelgrote fabriek, een technische universiteit en een "
                    "gemeente. De gemeente kost geen DEI+-geld; op de overige één komma vier miljoen krijgen de "
                    "bedrijven zestig en vijftig procent plus tweehonderdduizend voor de universiteit, goed voor "
                    "achthonderdvijfenveertigduizend euro. In casus B zorgt een foutloze Belgische machtiging voor "
                    "soepele indiening met een waterschap."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Consortiumberekening & Governance-Aanpak",
                    "subheading": "Hoe verdeling van werk en kosten de subsidieopbrengst bepaalt",
                    "items": [
                        {"label": "Casus A: Klein + Middelgroot", "value": "€645.000", "note": "€700k × 60% (€420k) + €450k × 50% (€225k); binnen 70%-regel", "tone": "primary"},
                        {"label": "Casus A: TU (17,9% aandeel)", "value": "€200.000 (80%)", "note": "€250k × 80%; borgt ≥10%-eis en optie tegen marktconforme IP-vergoeding", "tone": "success"},
                        {"label": "Casus A: Gemeente", "value": "€0 (rol: locaties)", "note": "Faciliteert vergunningen en wijktoegang zonder eigen subsidieclaim", "tone": "neutral"},
                        {"label": "Casus B: België + Waterschap", "value": "100% ontvankelijk", "note": "Engelstalige machtiging + intermediairmachtiging 2 weken vooraf getekend", "tone": "success"}
                    ],
                    "callout": "Eén ontbrekende handtekening van een Belgische bestuurder op dag 1 kost je een plek in de wachtrij."
                }
            },
            {
                "title": "6. Adviesworkflow Consortiumopbouw",
                "durationSec": 70,
                "citation": "RVO.nl/dei/aanvragen",
                "spokenText": (
                    "Gebruik bij elk samenwerkingsproject een strakke vierstappen-checklist. Ten eerste: wijs "
                    "vroeg een Nederlandse onderneming als penvoerder aan en toets de zeggenschapsstructuur. "
                    "Ten tweede: verzamel van alle deelnemers de ondertekende aanmeldings- en machtigingsformulieren "
                    "plus het complete OIM-pakket. Ten derde: leg IP en publicatierechten marktconform vast. "
                    "Ten vierde: doe één dag vóór verzending een letterlijke naam- en KvK-controle."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4 Stappen naar een Foutloos Consortium",
                    "subheading": "Administratieve en juridische zekerheid vóór de klik op Indienen",
                    "items": [
                        {"label": "1. Penvoerder kiezen", "value": "Onderneming NL/BES", "note": "Stel draagkrachtige NL-onderneming aan als penvoerder", "tone": "primary"},
                        {"label": "2. Machtigingen & OIM", "value": "-10 werkdagen", "note": "Alle partnermachtigingen (NL/EN), intermediair-formulier en 4 OIM-stukken", "tone": "error"},
                        {"label": "3. Consortiumcontract & IP", "value": "Marktconform", "note": "Borg background/foreground-IP, publicatierecht en voorschotverdeling", "tone": "warning"},
                        {"label": "4. Exacte naamcontrole", "value": "100% match", "note": "KvK-namen en projectnaam identiek over alle formulieren heen", "tone": "success"}
                    ],
                    "callout": "Leg in de samenwerkingsovereenkomst al vast wie de accountantskosten bij ≥€125k subsidie betaalt."
                }
            }
        ],
        "quiz": [
            {
                "question": "Mag een technische universiteit of een Nederlandse gemeente optreden als penvoerder (hoofdaanvrager) van een DEI+-consortium?",
                "options": [
                    "Ja, gemeenten krijgen bij DEI+ altijd voorrang als penvoerder.",
                    "Ja, mits de subsidie onder €1 miljoen blijft.",
                    "Alleen universiteiten mogen penvoerder zijn, bedrijven nooit.",
                    "Nee, de penvoerder (en minimaal één deelnemer) moet een in Nederland (of BES) gevestigde onderneming zijn."
                ],
                "correct": 3,
                "explanation": "DEI+ is gericht op ondernemingen; binnen een samenwerkingsverband moet een onderneming optreden als penvoerder die de aanvraag via eLoket indient (gemeenten en provincies ontvangen zelf bovendien geen DEI+-subsidie).",
                "citation": "Handleiding DEI+ 2026, §3.1 & RVO.nl/dei/aanvragen"
            },
            {
                "question": "Hoe voorkom je bij samenwerking met een universiteit (die 80% subsidie ontvangt) dat er sprake is van verboden indirecte staatssteun?",
                "options": [
                    "Door de universiteit geen enkele uren te laten schrijven.",
                    "Door in de samenwerkingsovereenkomst vast te leggen dat alle nieuwe IP-rechten gratis en automatisch eigendom worden van de bedrijven.",
                    "Door overdracht of exclusieve licentie van onderzoeksresultaten (voorgrond-IP) tegen een marktconforme vergoeding te regelen én het publicatierecht van de kennisinstelling te borgen.",
                    "Door de universiteit als extern onderaannemer op een andere factuur te zetten zonder dat te melden."
                ],
                "correct": 2,
                "explanation": "Onder de Europese Kaderregeling voor O&O&I mag de niet-economische kennisinstelling haar resultaten niet om niet afstaan aan deelnemende bedrijven; bij exclusieve overdracht/toegang hoort een marktconforme vergoeding en het recht op wetenschappelijke publicatie.",
                "citation": "Handleiding DEI+ 2026, §4.2 & EU Kaderregeling O&O&I"
            },
            {
                "question": "Wat gebeurt er als één kleine partner in een 5-koppig DEI+-consortium volgens het RVO-beslisschema een 'Onderneming in Moeilijkheden' (OIM) blijkt te zijn?",
                "options": [
                    "Alleen dat kleine bedrijf krijgt geen subsidie, de rest automatisch wel.",
                    "De penvoerder kan de OIM-toets negeren als het aandeel onder 10% ligt.",
                    "De hele aanvraag wordt geraakt omdat álle ondernemingen binnen het samenwerkingsverband aantoonbaar geen OIM mogen zijn.",
                    "RVO geeft dat bedrijf juist 10% extra financiële noodsteun."
                ],
                "correct": 2,
                "explanation": "Op RVO.nl/dei/aanvragen staat expliciet dat de voorwaarde 'geen onderneming in moeilijkheden' geldt voor álle ondernemingen binnen een samenwerkingsverband; elke partner levert het beslisschema, de verklaring, het jaarrapport en het organogram.",
                "citation": "RVO.nl/dei/aanvragen"
            },
            {
                "question": "Welke procedure geldt wanneer je als subsidieadviseur (intermediair) via jouw eigen eHerkenning een consortiumaanvraag indient?",
                "options": [
                    "Alleen een mondelinge goedkeuring per e-mail van de penvoerder is voldoende.",
                    "Een intermediair mag geen buitenlandse partners vertegenwoordigen.",
                    "Elke partner moet apart met zijn eigen DigiD inloggen in eLoket.",
                    "De penvoerder tekent een intermediair-machtiging én verzamelt alle aanmeldings- en machtigingsformulieren van de partners, die de intermediair allemaal meestuurt."
                ],
                "correct": 3,
                "explanation": "De penvoerder vult de intermediair-machtiging in en stuurt die samen met alle ondertekende aanmeldings- en machtigingsformulieren van elke deelnemer naar de intermediair, die alle machtigingen bij de aanvraag voegt.",
                "citation": "RVO.nl/dei/aanvragen"
            },
            {
                "question": "Mogen buitenlandse ondernemingen deelnemen in een Nederlands DEI+-samenwerkingsverband?",
                "options": [
                    "Nee, alleen Nederlandse KvK-inschrijvingen mogen meedoen.",
                    "Ja, een buitenlandse partner mag deelnemen in het consortium en vult hiervoor het speciale Engelstalige aanmeldings- en machtigingsformulier in.",
                    "Alleen bedrijven uit Vlaanderen zijn toegestaan.",
                    "Alleen als de hoofdaanvrager zelf ook buiten Europa gevestigd is."
                ],
                "correct": 1,
                "explanation": "Buitenlandse partners zijn toegestaan in een DEI+-consortium (met Nederlandse onderneming als penvoerder en effect in NL/CE); zij gebruiken daarvoor het Engelstalige RVO aanmeldings- en machtigingsformulier.",
                "citation": "RVO.nl/dei/aanvragen"
            },
            {
                "question": "Welk type publiek lichaam vormt binnen DEI+ een uitzondering op de regel dat decentrale overheden zelf geen subsidie ontvangen?",
                "options": [
                    "Gemeenten",
                    "Provincies",
                    "Waterschappen (onder voorwaarden wél subsidiabel)",
                    "Ministeries"
                ],
                "correct": 2,
                "explanation": "Gemeenten en provincies kunnen partner zijn zonder zelf DEI+-cash te ontvangen, maar waterschappen kunnen onder voorwaarden wél zelf DEI+-subsidie ontvangen.",
                "citation": "Handleiding DEI+ 2026, §3.1"
            }
        ],
        "onePager": [
            {"title": "Penvoerder", "body": "Eén NL/BES-onderneming dient namens het consortium in via eLoket en ontvangt en verdeelt de subsidievoorschotten."},
            {"title": "Machtigingen Verplicht", "body": "Elke deelnemer tekent het aanmeldings- & machtigingsformulier (Engelse versie voor buitenlandse partners); namen 100% gelijk!"},
            {"title": "Intermediair-Route", "body": "Adviseur gebruikt eigen eHerkenning met getekende intermediair-machtiging plus alle ondertekende partnermachtigingen."},
            {"title": "Overheden in Consortium", "body": "Gemeenten en provincies ontvangen zelf €0 DEI+-subsidie; waterschappen kunnen onder voorwaarden wél steun krijgen."},
            {"title": "OIM geldt voor Iedereen", "body": "Alle ondernemingen in het consortium moeten de OIM-check (incl. organogram & jaarrapport) doorstaan."},
            {"title": "IP & Indirecte Steun", "body": "Kennisinstelling (80%) mag IP niet gratis weggeven: regel marktconforme vergoeding en behoud publicatierecht."},
            {"title": "70% / 10%-Regels", "body": "Bewaak voor de +15% pilotbonus dat geen bedrijf >70% draagt, of dat de kennisinstelling ≥10% blijft."},
            {"title": "Governance-Contract", "body": "Leg werkpakketten, betaaltermijnen voorschot, partner-exit en controleverklaring-kosten vooraf vast."}
        ]
    },
    {
        "id": 90,
        "code": "Module 90",
        "scheme": "DEI+",
        "track": "Staatssteun, CO₂ & Consortium",
        "level": "Basis",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst / Themabudget",
        "title": "Volgorde van Binnenkomst vs. Tender-Thema's: Budgetmonitoring & Indienstrategie",
        "durationSec": 405,
        "durationLabel": "6:45",
        "estManualReadMin": 50,
        "teams": ["Alle teams", "Secretariaat", "Industrie", "Vastgoed", "IT"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Handleiding DEI+ 2026, §3.2 & §5; RVO Budgetstatus & Projectidee-procedure 2026",
        "legalBasis": "Regeling nationale EZ-, LVVN- en KGG-subsidies § 4.2.10; Kaderbesluit EZ-subsidies (rangschikking en volgorde)",
        "context": {
            "policyWhy": (
                "Zelfs de best geschreven DEI+-aanvraag levert nul euro op als het themabudget al is vergeven of "
                "als een onvolledig dossier achteraan in de rij belandt. Anders dan zuivere kwaliteitstenders (zoals "
                "MOOI of MIT R&D) hanteert DEI+ in beginsel 'volgorde van binnenkomst' per afzonderlijk themaloket: "
                "timing, dag-1-paraatheid en live budgetmonitoring bepalen dus het succes."
            ),
            "clientSignals": [
                "\"DEI+ opent in januari en sluit pas in juli, dus we hebben nog zeeën van tijd om in juni in te dienen\" → Gevaarlijk! Populaire potten (zoals Gebouwde Omgeving €6 mln of CE €60 mln) raken vaak ver vóór de officiële sluitingsdatum uitgeput.",
                "\"Als het een tender is, krijgen de hoogste scores toch voorrang als we als laatste indienen?\" → Niet bij standaard DEI+: DEI+ beoordeelt op volgorde van binnenkomst (mits voldoende kwaliteit)!",
                "\"We dienen vandaag alvast snel zonder het OIM-organogram in om onze plek te reserveren, en sturen dat later wel na\" → Fout! De datum waarop de aanvraag VOLLEDIG is telt voor je plek in de rij!",
                "\"De knop 'Direct aanvragen' in eLoket staat nog aan op de RVO-site, dus er is nog geld\" → Check eerst de update-banner! Bij DEI+ CE stond het loket vanaf 18 nov '26 formeel nog open terwijl het geld al op was.",
                "\"Zullen we ons idee eerst voorleggen via het RVO Projectidee-formulier?\" → Ja! Kosteloos en vrijblijvend, maar reken wel ca. 3 weken verwerkingstijd in je planning.",
                "\"Het budget voor Energie- en klimaatinnovaties is inmiddels gesloten; wat nu?\" → Parkeer bestellingen, gebruik de tussentijd voor Projectidee + dossierrijping en mik op de 2027-openstelling."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Foutloze Dag-1-Indiening (Volgorde van Binnenkomst)",
                    "title": "Snelle plaatsing in €6 mln-loket Verduurzaming gebouwde omgeving op 27 januari 2026",
                    "sector": "Wonen / Bouwtechniek",
                    "investment": "€900.000 gevraagde subsidie voor modulaire renovatiepilot",
                    "calculation": "December: RVO Projectidee positief + OIM/machtigingen getekend → 27 jan 09:08 uur volledig ingediend vóór overtekening",
                    "outcome": "Toekenning binnen 8 weken terwijl latere maart/april-aanvragers in de krappe €6 mln-pot achter het net visten."
                },
                {
                    "label": "Casus B — Pivot bij Budgetuitputting (November 2026)",
                    "title": "€1,8 mln circulaire biobased demonstratie opgevangen na budgetstop 18 november 2026",
                    "sector": "Industrie / Biobased",
                    "investment": "€3.600.000 projectbegroting (geplande indiening 1 december 2026)",
                    "calculation": "Adviseur checkt budgetmonitor op 19 nov → ziet melding 'budget op' → voorkomt zinloze indieningskosten + houdt bestellingen tegen",
                    "outcome": "Volledige herplanning naar dag-1 van 2027-openstelling + directe WBSO-aanvraag voor Q1-engineeringuren."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Valkuil #1",
                    "title": "Onvolledig indienen om 'tijdwinst' te pakken",
                    "risk": "Bij volgorde van binnenkomst telt als indieningsmoment de datum waarop de aanvraag volledig is; wie na een herstelverzoek weken later stukken nastuurt, zakt achter latere complete aanvragers.",
                    "recovery": "Werk met een interne -5-werkdagen dossierfreeze en verzend pas in eLoket als élke verplichte bijlage (incl. alle OIM-stukken en machtigingen) 100% compleet is."
                },
                {
                    "rank": "Valkuil #2",
                    "title": "Vertrouwen op de formele einddatum zonder budgetcheck",
                    "risk": "RVO-loketten zoals Circulaire Economie (formeel t/m 17 dec 2026) of VEKI raken tussentijds overtekend, waardoor late indieners zonder waarschuwing vooraf nul op het rekest krijgen.",
                    "recovery": "Check wekelijks het RVO-budgetdashboard, abonneer je op RVO-nieuwsalerts en schakel bij >85% uitputting direct naar noodprotocol."
                },
                {
                    "rank": "Valkuil #3",
                    "title": "Te laat het RVO Projectidee indienen voor een strakke deadline",
                    "risk": "De beoordeling van het vrijblijvende Projectidee kost gemiddeld ca. 3 weken; wie dat 10 dagen voor sluiting instuurt, mist de aansluiting met het loket.",
                    "recovery": "Plan het Projectidee minimaal 5 tot 6 weken vóór het gewenste indienmoment (bijv. in november/december voor januari-openstellingen)."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 — Verifieer Verdeelmethode & Budgetstatus",
                    "detail": "Check of het thema op volgorde van binnenkomst (DEI+) of als kwalitatieve tender (zoals MOOI) verdeelt en controleer het actuele resterende budget op RVO.nl."
                },
                {
                    "step": "Stap 2 — Plan RVO Projectidee (Week −6)",
                    "detail": "Dien 5–6 weken vóór openstelling of beoogde indiening het 2-pagina Projectidee-formulier in en bespreek de feedback met de RVO-projectadviseur."
                },
                {
                    "step": "Stap 3 — Bouw 100% Compleet Pakket Vóór Release",
                    "detail": "Zet Projectplan, Model Begroting, CO₂-berekening, alle OIM-dossiers en ondertekende machtigingen uiterlijk 5 werkdagen vooraf gereed."
                },
                {
                    "step": "Stap 4 — Dag-1-Verzending of Gecontroleerd Doorschuiven",
                    "detail": "Dien direct bij openstelling volledig in, óf houd bij budgetuitputting alle opdrachten op slot voor het volgende loket."
                }
            ],
            "nlBestPractice": (
                "Stuur bij krappe DEI+-thema's (zoals Gebouwde Omgeving €6 mln of Circulaire Economie) nooit in de "
                "laatste weken op goed geluk in: bereid dossiers in het gesloten tussenseizoen volledig voor en haal "
                "via een december-Projectidee zekerheid vóór de januari-openstelling."
            ),
            "stackingLinks": [
                {"label": "Bekijk de recente CE-budgetuitputting & 2027-voorbereiding", "relation": "Vervolgstap", "targetModuleId": 83},
                {"label": "Vergelijk met een echte dag-1 loting/race: MIT Haalbaarheid", "relation": "Combineren", "targetModuleId": 95},
                {"label": "Voorkom top-3 afwijzingsgronden bij te haastig indienen", "relation": "Vervolgstap", "targetModuleId": 94}
            ]
        },
        "scenes": [
            {
                "title": "1. Volgorde van Binnenkomst vs. Tender-Logica",
                "durationSec": 70,
                "citation": "Handleiding DEI+ 2026, §3.2 & §5",
                "spokenText": (
                    "In het Nederlandse innovatielandschap moet je twee totaal verschillende verdeelmechanismen uit "
                    "elkaar houden. Regelingen zoals MOOI en MIT R&D zijn tenders: alle aanvragen wachten tot de "
                    "sluitingsdatum en worden dan vergeleken op punten. DEI+ werkt anders: alle thema's worden in "
                    "beginsel behandeld op volgorde van binnenkomst! Haalt jouw aanvraag de kwaliteitsdrempel, "
                    "dan krijg je geld zolang de pot nog niet leeg is. Snelheid én kwaliteit bepalen dus samen de winst."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "DEI+ (Volgorde) vs. Tender (MOOI / MIT R&D)",
                    "subheading": "Waarom de indienklok bij DEI+ heel anders tikt",
                    "items": [
                        {"label": "Verdeelmechanisme DEI+", "value": "Volgorde binnenkomst", "note": "Wie eerst volledig indient en voldoende scoort, krijgt als eerste geld", "tone": "primary"},
                        {"label": "Kwaliteitstoets blijft", "value": "Geen blinde haast", "note": "Onvoldoende innovatiegraad of zwakke CO₂-case wordt gewoon afgewezen", "tone": "warning"},
                        {"label": "Tender (zoals MOOI)", "value": "Onderlinge ranking", "note": "Iedereen wacht op sluitingsdag; alleen hoogste scores winnen", "tone": "neutral"},
                        {"label": "Risico herstelverzoek", "value": "Plekverlies!", "note": "Bij ontbrekende stukken verschuift datum van ontvangst naar datum compleet", "tone": "error"}
                    ],
                    "callout": "Een snelle maar halfvolle aanvraag indienen werkt bij DEI+ averechts: datum van compleetheid telt voor de wachtrij!"
                }
            },
            {
                "title": "2. De Vrijval-Val bij Ontbrekende Bijlagen",
                "durationSec": 65,
                "citation": "Algemene wet bestuursrecht & RVO.nl/dei/aanvragen",
                "spokenText": (
                    "Laten we dat even scherp neerzetten. Stel je stuurt op maandag één aanvraag in, maar je vergeet "
                    "het organogram van één dochter-BV of één getekende machtiging. RVO stuurt na twee weken een "
                    "herstelverzoek. Pas op het moment dat jij alle ontbrekende stukken hebt aangeleverd, is jouw "
                    "aanvraag formeel compleet — en dát moment geldt in de volgorde van binnenkomst. Ondertussen "
                    "hebben twintig andere bedrijven het budget al opgesoupeerd!"
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Waarom Compleetheid = Wachtrijpositie",
                    "subheading": "De 5 verplichte poortwachters voor een geldige Dag-1-stempel",
                    "items": [
                        {"label": "1. Model Projectplan", "value": "RVO-format", "note": "Inclusief innovatie-benchmark, werkpakketten en risico-/opschalingsplan", "tone": "primary"},
                        {"label": "2. Model Begroting", "value": "Excel 100% sluitend", "note": "Uren, apparatuurafschrijving, partners en steunpercentages foutloos", "tone": "primary"},
                        {"label": "3. CO₂-Berekening", "value": "RVO Excel-sheet", "note": "Direct + 10-jaars opschaling met RVO-emissiefactoren", "tone": "success"},
                        {"label": "4. OIM + Machtigingen", "value": "Vaak vergeten!", "note": "Beslisschema + verklaring + jaarrapport + organogram + alle handtekeningen", "tone": "error"}
                    ],
                    "callout": "Doe altijd 48 uur vóór indiening een complete eLoket-proefupload met het hele team."
                }
            },
            {
                "title": "3. Live Budgetmonitoring & Openstellingsvensters 2026",
                "durationSec": 70,
                "citation": "RVO.nl/dei & Update 18-11-2026",
                "spokenText": (
                    "Hoe houd je grip op het beschikbare budget? In 2026 zagen we hoe verraderlijk kalenderdata "
                    "kunnen zijn. Energie- en klimaatinnovaties (€134 mln) sloot op 30 juli; Gebouwde Omgeving "
                    "(€6 mln) op 27 augustus. En Circulaire Economie (€60 mln) stond formeel open tot 17 december, "
                    "maar bleek op 18 november al leeg! Monitor daarom niet alleen de sluitingsdatum, maar ook het "
                    "werkelijke resterende budget — net zoals bij overtekende VEKI-rondes."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Budgetsignalen Lezen als een Senior Adviseur",
                    "subheading": "Wat de RVO-statuspagina werkelijk betekent voor jouw klant",
                    "items": [
                        {"label": "Status: 'Open + voldoende'", "value": "Groen licht", "note": "Indienen zodra dossier 100% compleet en Projectidee verwerkt is", "tone": "success"},
                        {"label": "Status: 'Overtekend'", "value": "Oranje (krap)", "note": "Budget kan stijgen als eerdere aanvragen afvallen, maar hoge onzekerheid", "tone": "warning"},
                        {"label": "Status: 'Budget is op'", "value": "Rood! Stop indiening", "note": "Ondanks toekomstige einddatum wijst RVO nieuwe aanvragen direct af", "tone": "error"},
                        {"label": "Status: 'Tijdelijk gesloten'", "value": "2027 voorbereiden", "note": "Houd bestellingen tegen en gebruik tijd voor Projectidee & WBSO", "tone": "neutral"}
                    ],
                    "callout": "Check de budgetstatus minstens wekelijks vanaf 6 weken vóór beoogde indiening."
                }
            },
            {
                "title": "4. Het Gouden Instrument: Het RVO Projectidee (±3 Weken)",
                "durationSec": 65,
                "citation": "RVO.nl/dei & VEKI Projectideeprocedure",
                "spokenText": (
                    "Een van de meest onderschatte wapens bij RVO is het kosteloze, vrijblijvende Projectidee. "
                    "Je vult een beknopt formulier in over je techniek, thema en CO₂-effect, en een RVO-adviseur "
                    "geeft binnen ongeveer drie weken concrete feedback: past dit in DEI+ of moet je naar VEKI, "
                    "klopt het thema en waar zit nog twijfel over de innovatiegraad? Stuur dit minstens vijf tot "
                    "zes weken vóór je geplande indiening in."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Waarom Altijd Eerst een RVO Projectidee?",
                    "subheading": "Kosteloze voorcheck bespaart maanden schrijfwerk en afwijzingsrisico",
                    "items": [
                        {"label": "Doorlooptijd RVO", "value": "± 3 weken", "note": "In piektijd (vlak vóór sluiting) kan het iets langer duren — vroeg sturen!", "tone": "primary"},
                        {"label": "Feedback op thema", "value": "Juiste loket", "note": "Voorkomt fout indienen tussen 2.1, 2.3, 2.7 of VEKI/SDE++", "tone": "success"},
                        {"label": "Innovatietoets vooraf", "value": "TRL & nieuwigheid", "note": "Signaleert direct of RVO de internationale of NL-nieuwheid te zwak vindt", "tone": "warning"},
                        {"label": "Vrijblijvend & veilig", "value": "Geen verplichting", "note": "Telt niet als formele indiening of start werkzaamheden; dossier rijpt door", "tone": "neutral"}
                    ],
                    "callout": "Verwerk ontvangen RVO-opmerkingen punt voor punt in een aparte reactietabel bij je definitieve projectplan."
                }
            },
            {
                "title": "5. Praktijkcases: Dag-1-Succes vs. November-Pivot",
                "durationSec": 70,
                "citation": "RVO DEI+ Praktijk 2026",
                "spokenText": (
                    "Zie het contrast tussen onze twee praktijkcases. In casus A rondden we in december het "
                    "RVO Projectidee en alle machtigingen af voor een negenhonderdduizend-euro gebouwrenovatiepilot. "
                    "Op zevenentwintig januari om negen uur acht zat de aanvraag foutloos in eLoket: directe "
                    "toekenning uit het krappe zes-miljoenloket! In casus B zagen we op negentien november de "
                    "budgetuitputting van Circulaire Economie, bespaarden zinloze haastkosten en schakelden "
                    "direct naar 2027-indiening met WBSO-overbrugging."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Strategische Timing in Twee Cases",
                    "subheading": "Hoe een adviseur wint op dag 1 óf slim herpositioneert bij budgetstop",
                    "items": [
                        {"label": "Casus A: 27 jan 09:08", "value": "€900.000 toegekend", "note": "Projectidee dec '25 + dossierfreeze jan '26 → vooraan in €6M loket", "tone": "success"},
                        {"label": "Casus B: 19 nov check", "value": "€1,8M gered voor '27", "note": "Voorkwam afwijzing na 18 nov-uitputting + hield machinebestelling tegen", "tone": "primary"},
                        {"label": "Wachttijd-overbrugging", "value": "WBSO voor Q1", "note": "Interne R&D-uren lopen fiscaal door terwijl hardware-order wacht op 2027", "tone": "neutral"},
                        {"label": "Herindienings-tip", "value": "Afgewezen = leer", "note": "Bij budgetuitputting niet alsnog bestellen; intacte startdatum is goud waard", "tone": "warning"}
                    ],
                    "callout": "Wie in het najaar aan een voorjaarsloket werkt, wint op dag 1 van degene die in januari pas begint."
                }
            },
            {
                "title": "6. Indienstrategie in 4 Stappen",
                "durationSec": 65,
                "citation": "RVO.nl/dei/aanvragen",
                "spokenText": (
                    "Onze vaste indienstrategie in vier stappen: één, check wekelijks het RVO-budgetdashboard "
                    "en bepaal of het loket open en voldoende gevuld is. Twee, stuur zes weken vooraf een "
                    "Projectidee in. Drie, vries vijf werkdagen vóór verzending alle bijlagen inclusief "
                    "OIM-stukken en handtekeningen in. Vier, verzend op dag één van een openstelling of schakel "
                    "bij uitputting zonder paniek naar de volgende openstellingsronde."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappenplan Budget & Indienstrategie",
                    "subheading": "Nooit meer achter het net vissen door slimme planning",
                    "items": [
                        {"label": "1. Budgetmonitoring", "value": "Wekelijkse scan", "note": "Check beschikbare middelen & afhandeltijd (niet alleen einddatum)", "tone": "primary"},
                        {"label": "2. Projectidee (-6 wkn)", "value": "RVO-voorcheck", "note": "Valideer thema, innovatiegraad en CO₂-methodiek zonder risico", "tone": "success"},
                        {"label": "3. Dossierfreeze (-5 dgn)", "value": "100% compleet", "note": "Alle machtigingen, OIM, begroting en CO₂-sheet klaar voor upload", "tone": "warning"},
                        {"label": "4. Dag-1 of Pivot", "value": "Timing bepaalt", "note": "Direct verzenden bij opening of orders uitstellen bij uitgeput loket", "tone": "neutral"}
                    ],
                    "callout": "Zet al in november/december de Projectideeën klaar voor de verwachte voorjaarsopenstellingen van 2027."
                }
            }
        ],
        "quiz": [
            {
                "question": "Welke verdeelsystematiek hanteert DEI+ in beginsel bij de beoordeling van aanvragen binnen de themaloketten?",
                "options": [
                    "Volgorde van binnenkomst: aanvragen worden behandeld op volgorde van volledige indiening en toegekend zolang ze de kwaliteitsdrempel halen en het budget toereikend is.",
                    "Een onderlinge tender waarbij pas ná de einddatum wordt vergeleken wie de hoogste score heeft.",
                    "Willekeurige loting onder alle indieners op de laatste dag.",
                    "Uitsluitend op basis van bedrijfsomvang van klein naar groot."
                ],
                "correct": 0,
                "explanation": "DEI+ werkt (anders dan tenders zoals MOOI of MIT R&D) met volgorde van binnenkomst per themabudget: volledige aanvragen die voldoen aan de voorwaarden ontvangen subsidie tot het budget is uitgeput.",
                "citation": "Handleiding DEI+ 2026, §3.2 & §5"
            },
            {
                "question": "Wat gebeurt er met jouw plek in de rij bij RVO als je op dag 1 een DEI+-aanvraag indient zonder het organogram en twee machtigingen, en je die stukken 3 weken later na een herstelverzoek aanlevert?",
                "options": [
                    "Je behoudt altijd dag 1 als indieningsdatum.",
                    "Je krijgt automatisch 20% extra budget ter compensatie.",
                    "RVO vult het organogram zelf gratis aan vanuit de KvK.",
                    "De datum waarop de aanvraag volledig is (3 weken later) geldt als datum van binnenkomst, waardoor latere complete aanvragers je kunnen inhalen."
                ],
                "correct": 3,
                "explanation": "Bij subsidieverdeling op volgorde van binnenkomst geldt als indieningsmoment de datum waarop de aanvraag volledig is; een onvolledige dag-1-indiening verliest dus haar vroege positie.",
                "citation": "Handleiding DEI+ 2026, §5 & Awb"
            },
            {
                "question": "Waarom moet je een RVO Projectidee (vrijblijvende voorcheck) idealiter 5 tot 6 weken vóór een geplande DEI+-indiening versturen?",
                "options": [
                    "Omdat RVO pas na 1 jaar op een Projectidee reageert.",
                    "Omdat een Projectidee €5.000 leges kost en via de notaris moet.",
                    "Omdat de reactietijd van RVO circa 3 weken (en bij drukte langer) bedraagt en je daarna nog tijd nodig hebt om de feedback in je definitieve dossier te verwerken.",
                    "Omdat na een Projectidee je bestelling automatisch al mag beginnen."
                ],
                "correct": 2,
                "explanation": "RVO streeft ernaar projectideeën binnen ca. 3 weken te behandelen (langer nabij sluiting); met 5–6 weken doorlooptijd heb je voldoende ruimte om feedback in het projectplan en de CO₂-case te verwerken.",
                "citation": "RVO.nl/dei & RVO Projectidee"
            },
            {
                "question": "Een adviseur ziet op 1 december 2026 op de RVO-site dat DEI+ Circulaire economie formeel tot 17 december open staat, maar er staat ook 'Update 18 november: het beschikbare subsidiebudget is op'. Wat doe je?",
                "options": [
                    "Niet indienen voor het lege 2026-loket, alle bindende machinebestellingen uitstellen en het dossier voorbereiden op de 2027-openstelling.",
                    "Toch snel indienen voor 2026, want de einddatum is nog niet bereikt.",
                    "De klant adviseren om nu al te kopen en in 2027 alsnog DEI+ aan te vragen.",
                    "Het project onder een ander niet-passend thema indienen."
                ],
                "correct": 0,
                "explanation": "Zodra RVO aangeeft dat het beschikbare budget uitgeput is, worden nieuwe aanvragen afgewezen. Klanten moeten opdrachten tegenhouden en voorsorteren op de 2027-openstelling.",
                "citation": "RVO.nl/dei/circulaire-economie (Update 18-11-2026)"
            },
            {
                "question": "Hoe verschilt de indienstrategie bij een zeer krap themaloket zoals Verduurzaming gebouwde omgeving (€6 mln) van het hoofdloket Energie & Klimaat (€134 mln)?",
                "options": [
                    "Bij een €6 mln-loket is dag-1 paraatheid na voorafgaand Projectidee veel kritischer omdat een handvol projecten à €1 mln het budget snel vult.",
                    "Bij een €6 mln-loket wordt nooit op volgorde van binnenkomst gewerkt.",
                    "Het €6 mln-loket is alleen voor projecten boven €25 miljoen.",
                    "Er is geen verschil; beide potten raken nooit vol."
                ],
                "correct": 0,
                "explanation": "Bij een kleiner budget van €6 mln (met een maximum van €1 mln per project) kunnen enkele goed voorbereide dossiers de pot razendsnel vullen, waardoor dag-1 indiening cruciaal is.",
                "citation": "RVO.nl/dei/verduurzaming-gebouwde-omgeving"
            },
            {
                "question": "Geldt het indienen van een vrijblijvend RVO Projectidee-formulier als formele startdatum waarop het startverbod eindigt (mag je daarna al bestellen)?",
                "options": [
                    "Ja, zodra het Projectidee verstuurd is mag je alles bestellen.",
                    "Nee! Alleen het daadwerkelijk volledig indienen van de formele DEI+-subsidieaanvraag in eLoket geldt als ijkmoment; bestellen vóór formele indiening blijft fataal.",
                    "Ja, mits de RVO-adviseur mondeling enthousiast is.",
                    "Alleen voor MKB-bedrijven onder 50 medewerkers."
                ],
                "correct": 1,
                "explanation": "Het Projectidee is puur een vrijblijvende adviestoets en géén formele subsidieaanvraag. Verplichtingen aangaan vóór de formele indiening van de subsidieaanvraag in eLoket blijft altijd verboden.",
                "citation": "Handleiding DEI+ 2026, §3.1 & §5"
            }
        ],
        "onePager": [
            {"title": "Volgorde Binnenkomst", "body": "DEI+ beoordeelt per themabudget op volgorde van binnenkomst (mits voldoende kwaliteit) — niet als een einddatum-tender."},
            {"title": "Compleetheid = Plek", "body": "Alleen een 100% volledige aanvraag (incl. OIM & machtigingen) houdt zijn plek; herstelverzoeken schuiven je naar achteren!"},
            {"title": "Budget vs. Einddatum", "body": "Check altijd de actuele RVO-budgetupdate: een formeel open loket (zoals CE na 18 nov '26) kan al volledig uitgeput zijn."},
            {"title": "RVO Projectidee", "body": "Vraag 5–6 weken vooraf vrijblijvend RVO-advies (±3 wkn doorloop) voor thema-, TRL- en CO₂-check."},
            {"title": "Geen Start op Projectidee", "body": "Een Projectidee is geen aanvraag: bestellingen vóór formele indiening in eLoket blijven 100% verboden."},
            {"title": "Dossierfreeze (-5 dgn)", "body": "Zet Projectplan, Begroting, CO₂-sheet, OIM en alle machtigingen uiterlijk 5 werkdagen voor opening op slot."},
            {"title": "Krappe Potten", "body": "Kleinere themabudgetten (zoals Gebouwde Omgeving €6 mln) vragen om directe dag-1 indiening."},
            {"title": "Pivot naar 2027", "body": "Bij leeg budget direct orders tegenhouden, WBSO voor uren benutten en klaarmaken voor de volgende openstelling."}
        ]
    },
    {
        "id": 91,
        "code": "Module 91",
        "scheme": "DEI+",
        "track": "TRL-Positionering, Realisatie & Valkuilen",
        "level": "Basis",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst / Themabudget",
        "title": "DEI+ vs. VEKI vs. MIT R&D: De TRL-Trap (TRL 3 → 9) voor Nederlandse Adviseurs",
        "durationSec": 435,
        "durationLabel": "7:15",
        "estManualReadMin": 60,
        "teams": ["Alle teams", "Industrie", "IT", "Agrarisch", "Vastgoed"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Handleiding DEI+ 2026, §1.1; RVO.nl/veki; RVO MIT Haalbaarheid & R&D-samenwerking 2026",
        "legalBasis": "Regeling nationale EZ-, LVVN- en KGG-subsidies § 4.2.10 (DEI+), § 4.2.15/VEKI & Titel 3 (MIT); WBSO",
        "context": {
            "policyWhy": (
                "De grootste strategische fout van beginnende adviseurs is het kiezen van het verkeerde instrument op de "
                "Technology Readiness Level (TRL)-ladder. Wie een labidee op TRL 4 in DEI+ indient, sneuvelt omdat "
                "het nog geen pilot is; wie een marktrijpe machine op TRL 9 in DEI+ stopt, wordt afgewezen omdat die "
                "eigenlijk bij VEKI of EIA hoort. De TRL-trap van TRL 3 tot en met TRL 9 verbindt alle regelingen."
            ),
            "clientSignals": [
                "\"We hebben alleen een idee op papier en willen eerst octrooi- en marktstudie doen als enkel MKB\" → TRL 3–4: MIT Haalbaarheid (40%, max €20k, ≥60% studie) + WBSO!",
                "\"Twee kleine engineeringbedrijven bouwen samen aan een eerste functioneel software-/machineprototype in de werkplaats\" → TRL 4–7: MIT R&D-samenwerking (35% tender tot €350k) + WBSO!",
                "\"Ons MKB-consortium is al klaar voor de eerste echte praktijktest bij een fabriek, maar ook grootbedrijf doet mee\" → TRL 6–7: DEI+ Pilotproject (MIT kan niet met grootbedrijf/boven €350k!).",
                "\"Een techniek werkt al in Zweden, wij plaatsen hem als eerste op praktijkschaal in Nederland\" → TRL 7–8: DEI+ Demonstratieproject (max €30 mln)!",
                "\"Deze industriële warmtepomp is in Nederland al gewoon te koop, maar heeft een terugverdientijd van 7 jaar\" → TRL 8–9 bewezen techniek in industrie: VEKI (tot €80/ton CO₂ over 15 jaar) + EIA!",
                "\"We hebben vorige week al getekend voor de bewezen installatie\" → DEI+, MIT én VEKI zijn nu dicht; alleen EIA of MIA\\Vamil biedt nog redding binnen 3 maanden na bestelling!"
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Meerjarige TRL-Escalator (TRL 3 → 9)",
                    "title": "Driejarige subsidieroadmap voor een procestechnologie-scale-up in Eindhoven",
                    "sector": "Industrie / Maakindustrie (Klein → Middelgroot MKB)",
                    "investment": "Fase 1 Haalbaarheid €50k → Fase 2 MIT R&D €800k → Fase 3 DEI+ Pilot €2,4M → Eerste klant VEKI €4M",
                    "calculation": "MIT Haalbaarheid €20k (40%) + MIT R&D €280k (35%) + WBSO (~€140k) + DEI+ Pilot €1,44M (60%) + VEKI bij 1e industriële afnemer",
                    "outcome": "Ruim €1,88 mln aan directe R&D- en pilotsteun vóór marktuitrol, zonder ooit twee keer op dezelfde TRL afgewezen te worden."
                },
                {
                    "label": "Casus B — TRL-Correctie (DEI+ → VEKI + EIA)",
                    "title": "Bewezen hoogrenderende industriële warmtekracht-/indamptechniek in Noord-Brabant",
                    "sector": "Industrie (Grote onderneming)",
                    "investment": "€5.000.000 bewezen elektrische indampinstallatie (meerkosten €3.200.000, TVT = 6,5 jaar, besparing 6.000 ton CO₂/jr)",
                    "calculation": "Afwijzing DEI+ voorkomen (draait al in NL → TRL 9!) en omgezet naar VEKI: max €80/ton × 15 jr × 6.000 ton (binnen meerkosten-/AGVV-plafond) + 40% EIA-aftrek",
                    "outcome": "€1.600.000 cash via VEKI (50% over €3,2M, ruim binnen €7,2M CO₂-cap) + ca. €350k netto Vpb-voordeel uit EIA!"
                }
            ],
            "pitfalls": [
                {
                    "rank": "Valkuil #1",
                    "title": "Marktrijpe installaties (TRL 9) indienen in DEI+",
                    "risk": "Op de eigen VEKI-pagina waarschuwt RVO expliciet: marktrijpe technieken horen in VEKI (of EIA/MIA), niet in DEI+. DEI+ wijst zulke dossiers af op gebrek aan innovatiegraad.",
                    "recovery": "Check vooraf of er in Nederland al referentie-installaties draaien. Zo ja: schakel naar VEKI (mits industrie en TVT > 5 jr) of direct naar EIA/MIA\\Vamil."
                },
                {
                    "rank": "Valkuil #2",
                    "title": "Grootbedrijf of solo-onderneming proberen in te passen in MIT R&D",
                    "risk": "MIT R&D-samenwerking staat uitsluitend open voor consortia van minimaal twee onafhankelijke mkb-ondernemingen; grote bedrijven mogen geen MIT-subsidie ontvangen.",
                    "recovery": "Zodra een groot bedrijf mee-investeert of het project op TRL 6–7 praktijkvalidatie zit, schakel je door naar DEI+ Pilot (en/of WBSO)."
                },
                {
                    "rank": "Valkuil #3",
                    "title": "Geen fasering aanbrengen tussen TRL-aanvragen (dubbele dekking)",
                    "risk": "Wie dezelfde uren of dezelfde prototypekosten zowel in MIT R&D als in DEI+ opvoert, loopt tegen verboden dubbele subsidiëring aan.",
                    "recovery": "Teken een heldere fase- en mijlpaalscheiding in tijd: MIT R&D eindigt bij werkend werkplaatsprototype (TRL 6), DEI+ start pas bij het praktijkpilot-/demoproject daarna."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 — Bepaal Werkelijke TRL-Status (3 t/m 9)",
                    "detail": "Toets objectief: papieren idee (3–4), lab-/werkplaatsprototype (4–6), praktijkpilot (6–7), eerste NL-demo (7–8) of bewezen op de markt (8–9)."
                },
                {
                    "step": "Stap 2 — Check Bedrijfsgrootte, Sector & Samenwerking",
                    "detail": "Alleen MKB (<250 fte) kan MIT Haalbaarheid/R&D krijgen; alleen industrie (eigen risico) kan VEKI krijgen; DEI+ bedient MKB én grootbedrijf."
                },
                {
                    "step": "Stap 3 — Controleer Bestelmoment & WBSO-Basis",
                    "detail": "MIT, DEI+ en VEKI vereisen aanvraag vóór verplichting; leg WBSO als continue onderlegger in voor alle eigen S&O-uren vanaf TRL 3 tot TRL 8."
                },
                {
                    "step": "Stap 4 — Bouw Meerjarige Subsidieroadmap",
                    "detail": "Teken heldere knippen tussen opeenvolgende fases (geen overlap in kosten) en plan vervolgstappen met 6 maanden aanlooptijd."
                }
            ],
            "nlBestPractice": (
                "Leg in het eerste adviesgesprek letterlijk de Nederlandse TRL-ladder op tafel van TRL 3 (MIT Haalbaarheid) "
                "tot TRL 9 (VEKI + EIA): klanten begrijpen dan meteen waarom zij nú de ene regeling gebruiken en "
                "volgend jaar pas de volgende."
            ),
            "stackingLinks": [
                {"label": "Vroeg MKB-idee verkennen (TRL 3–4): check MIT Haalbaarheid", "relation": "Alternatief", "targetModuleId": 95},
                {"label": "MKB-samenwerking in prototypefase (TRL 4–7): check MIT R&D", "relation": "Alternatief", "targetModuleId": 105},
                {"label": "Bewezen industriële klimaatinvestering (TRL 8–9): schakel naar VEKI", "relation": "Vervolgstap", "targetModuleId": 67}
            ]
        },
        "scenes": [
            {
                "title": "1. De Nederlandse TRL-Trap van TRL 3 naar TRL 9",
                "durationSec": 75,
                "citation": "RVO Innovatie-instrumentarium 2026 (MIT, WBSO, DEI+, VEKI, EIA)",
                "spokenText": (
                    "Een topadviseur verkoopt niet één subsidie, maar positioneert elke klant feilloos op de "
                    "Nederlandse TRL-trap van drie naar negen. Op TRL drie tot vier start het MKB met MIT "
                    "Haalbaarheid. Op TRL vier tot zeven ontwikkelen twee mkb-ers samen via MIT R&D. Daarna "
                    "stapt de technologie over naar de praktijk in DEI+ Pilot op TRL zes tot zeven en DEI+ "
                    "Demonstratie op TRL zeven tot acht. En zodra een techniek marktrijp is, nemen VEKI en "
                    "EIA het stokje over."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "De Complete Nederlandse TRL-Ladder (2026)",
                    "subheading": "Welke RVO-regeling past op welk ontwikkelingsniveau?",
                    "items": [
                        {"label": "TRL 3–4 (Studie)", "value": "MIT Haalbaarheid", "note": "Alleen MKB (solo) · 40% tot €20.000 · min. 60% haalbaarheidsstudie", "tone": "neutral"},
                        {"label": "TRL 4–7 (Prototype)", "value": "MIT R&D-Samenw.", "note": "Min. 2 onafh. MKB's · tender 35% tot €350.000 · + WBSO op uren", "tone": "primary"},
                        {"label": "TRL 6–8 (Praktijk)", "value": "DEI+ Pilot / Demo", "note": "MKB & grootbedrijf · 25%–80% · max €25M pilot / €30M demo", "tone": "success"},
                        {"label": "TRL 8–9 (Marktrijp)", "value": "VEKI + EIA / MIA", "note": "VEKI: bewezen industrie (TVT >5 jr, max €80/ton CO₂ 15 jr); EIA binnen 3 mnd", "tone": "warning"}
                    ],
                    "callout": "WBSO (36% / 50% loonheffingskorting) loopt als fiscale rode draad onder álle ontwikkelingsfases van TRL 3 t/m 7–8!"
                }
            },
            {
                "title": "2. MIT R&D vs. DEI+ Pilot: Waar Zit de Knip?",
                "durationSec": 70,
                "citation": "RVO MIT R&D & Handleiding DEI+ 2026, §1.1",
                "spokenText": (
                    "Op TRL zes en zeven raken MIT R&D-samenwerking en DEI+ Pilot elkaar. Hoe kies je hiertussen? "
                    "MIT R&D is uitsluitend voor MKB-consortia van minimaal twee onafhankelijke mkb-bedrijven en "
                    "heeft geen klimaat-CO₂-eis — IT, AI en algemene maakindustrie doen volop mee, met een plafond "
                    "van driehonderdvijftigduizend euro. DEI+ Pilot mag wél met grote bedrijven en kennisinstellingen "
                    "tot vijfentwintig miljoen euro, maar vereist keiharde 10-jaars CO₂-reductie in een thema."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Keuzehulp: MIT R&D vs. DEI+ Pilot (TRL 5–7)",
                    "subheading": "Vier snelle beslissers tussen het MKB-R&D-loket en de klimaatsubsidie",
                    "items": [
                        {"label": "Deelnemers", "value": "Alleen MKB vs. Allen", "note": "MIT R&D: min. 2 onafh. MKB's (0 grootbedrijf); DEI+: MKB, groot én TO2", "tone": "primary"},
                        {"label": "Themadwang", "value": "Topsector vs. CO₂", "note": "MIT R&D past in elke KIA/Topsector; DEI+ eist aantoonbare CO₂-reductie", "tone": "warning"},
                        {"label": "Budgetomvang", "value": "€350k vs. €25 mln", "note": "MIT R&D max. €350k (35% tender); DEI+ Pilot 25–80% tot €25 mln (volgorde)", "tone": "success"},
                        {"label": "Fases scheiden", "value": "Geen dubbeltelling", "note": "Rond eerst prototype af in MIT R&D en start daarna praktijktest in DEI+", "tone": "neutral"}
                    ],
                    "callout": "MKB-bedrijf zonder klimaatinnovatie (bijv. medtech of logistieke AI)? Kies altijd MIT R&D + WBSO, nooit DEI+!"
                }
            },
            {
                "title": "3. DEI+ Demo vs. VEKI: Innovatie vs. Bewezen Industrie",
                "durationSec": 75,
                "citation": "RVO.nl/veki & Handleiding DEI+ 2026",
                "spokenText": (
                    "Aan de bovenkant van de ladder ligt de meest gemaakte grensfout: DEI+ Demonstratie versus "
                    "VEKI (Versnelde Klimaatinvesteringen Industrie). RVO trekt zelf een glasheldere lijn. VEKI is "
                    "voor apparaten, systemen en technieken die bewezen en klaar voor de markt zijn — dus geen "
                    "pilot of eerste demonstratie — specifiek in de industrie met een langere terugverdientijd en "
                    "maximaal tachtig euro per vermeden ton CO₂ over vijftien jaar. En onthoud: VEKI sluit "
                    "hernieuwbare energie onder artikel eenenveertig én CCUS volledig uit!"
                ),
                "slide": {
                    "type": "signals",
                    "heading": "DEI+ Demonstratie (TRL 7–8) vs. VEKI (TRL 8–9)",
                    "subheading": "Vier kritische grenspunten die afwijzing op het verkeerde loket voorkomen",
                    "items": [
                        {"label": "Technologische status", "value": "Nieuw in NL vs. Marktrijp", "note": "DEI+ demo = 1e toepassing in NL; VEKI = bewezen techniek klaar voor markt", "tone": "primary"},
                        {"label": "Sectorbereik", "value": "Breed vs. Alleen Industrie", "note": "VEKI is uitsluitend voor industriële bedrijven op eigen locatie/risico", "tone": "warning"},
                        {"label": "Subsidiegrenzen", "value": "CO₂-cap VEKI €80/ton", "note": "VEKI max €80/ton over 15 jaar (min. €30k MKB / €125k groot; max €30M)", "tone": "neutral"},
                        {"label": "Uitgesloten in VEKI", "value": "Art. 41 & CCUS", "note": "Hernieuwbare opwek (art. 41) en CCUS/blauwe H₂ kunnen niet in VEKI → check DEI+!", "tone": "error"}
                    ],
                    "callout": "Is een installatie al vaker in Nederland verkocht en draait hij in de industrie? Dan is DEI+ dicht en kijk je naar VEKI + EIA!"
                }
            },
            {
                "title": "4. De Reddingsboei na Verplichting: EIA & MIA\\Vamil",
                "durationSec": 70,
                "citation": "Brochure EIA 2026 & RVO MIA\\Vamil",
                "spokenText": (
                    "Wat als de klant al heeft getekend voordat jij aan tafel kwam? Voor MIT, DEI+ en VEKI is het "
                    "spel dan voorbij — allemaal vereisen ze strikt indienen vóór aankoopverplichtingen. Maar "
                    "vergeet nooit onze fiscale reddingsboei: EIA en MIA-Vamil worden ná bestelling gemeld, tot "
                    "uiterlijk drie maanden na de opdrachtdatum! En nog mooier: als je vóór bestelling adviseert, "
                    "mag je VEKI én DEI+ vaak ook slim combineren met EIA of MIA."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Indientiming over de Hele TRL-Trap",
                    "subheading": "Welke klok loopt vóór de handtekening en welke erna?",
                    "items": [
                        {"label": "MIT / DEI+ / VEKI", "value": "Strikt VOORAF", "note": "Elke onomkeerbare opdracht vóór eLoket-indiening blokkeert de subsidie", "tone": "error"},
                        {"label": "WBSO 2026", "value": "Vóór startperiode", "note": "Indienen vóór aanvang kalendermaand (of 20 dec voor 1 jan); 36% / 50%", "tone": "primary"},
                        {"label": "EIA / MIA\\Vamil", "value": "Binnen 3 mnd NA order", "note": "Melden binnen 3 mnd na besteldatum; netto ~10,3% (EIA) tot >14% (MIA\\Vamil)", "tone": "success"},
                        {"label": "EIA + MIA samen", "value": "Uitgesloten!", "note": "Kies vooraf het hoogste fiscale voordeel op hetzelfde bedrijfsmiddel", "tone": "warning"}
                    ],
                    "callout": "Vraag bij élke nieuwe klantvraag altijd binnen 2 minuten: 'Ligt er al een getekende offerte of aanbetaling?'"
                }
            },
            {
                "title": "5. Praktijkcases: 3-Jaars Roadmap & VEKI-Omschakeling",
                "durationSec": 75,
                "citation": "Adviespraktijk Subvention Academy 2026",
                "spokenText": (
                    "Bekijk onze twee cases. In casus A begeleiden we een Eindhovense scale-up van twintigduizend "
                    "euro MIT Haalbaarheid naar tweehonderdtachtigduizend MIT R&D en daarna één komma vierenveertig "
                    "miljoen in DEI+ Pilot, aangevuld met WBSO — ruim één komma achtentachtig miljoen totaal! "
                    "In casus B houden we een Brabants grootbedrijf tegen dat DEI+ wilde voor een bewezen indamper. "
                    "Via VEKI plus EIA leveren we alsnog bijna twee miljoen voordeel op."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Van MIT tot VEKI: Twee Praktijktrajecten",
                    "subheading": "Hoe juiste TRL-plaatsing tonnen aan misgelopen subsidie voorkomt",
                    "items": [
                        {"label": "Casus A: TRL 3 → 7", "value": "€1,88 mln totaal", "note": "MIT Haalb. (€20k) + MIT R&D (€280k) + WBSO (€140k) + DEI+ Pilot (€1,44M)", "tone": "success"},
                        {"label": "Casus A: Knippen", "value": "Schone mijlpalen", "note": "Geen enkel uurtje of onderdeel overlapt tussen MIT R&D en DEI+ Pilot", "tone": "primary"},
                        {"label": "Casus B: TRL 9 Pivot", "value": "€1,95 mln (VEKI+EIA)", "note": "DEI+ vermeden (bewezen!) → €1,60M VEKI (50%) + ~€350k netto EIA", "tone": "success"},
                        {"label": "VEKI CO₂-plafond", "value": "€7,2M ruimte", "note": "6.000 ton/jr × 15 jr × €80/ton = €7,2M max → €1,60M valt ruim binnen cap", "tone": "neutral"}
                    ],
                    "callout": "Een afwijzing in DEI+ vanwege 'te marktrijp' kost vaak 4 maanden — en soms is de VEKI-pot dan ook al leeg!"
                }
            },
            {
                "title": "6. Adviesworkflow: De TRL-Triage in 4 Vragen",
                "durationSec": 70,
                "citation": "Adviesprotocol TRL-Positionering 2026",
                "spokenText": (
                    "Maak deze vier vragen tot je standaard reflex in elke intake. Vraag één: is de techniek "
                    "al ergens op de markt bewezen — dus TRL negen — of nog in ontwikkeling? Vraag twee: "
                    "past het thema bij energie- en klimaatwinst of is het bredere innovatie zonder CO₂-focus? "
                    "Vraag drie: doet er een groot bedrijf mee of blijven het enkel zelfstandige mkb-ers? "
                    "Vraag vier: is er al iets getekend of kunnen we vóór elke verplichting indienen?"
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Vragen TRL-Triage voor Adviseurs",
                    "subheading": "Binnen vijf minuten op de juiste regeling in het Nederlandse landschap",
                    "items": [
                        {"label": "1. Wat is de echte TRL?", "value": "3–4 / 4–7 / 6–8 / 9", "note": "Scheid studie, werkplaatsprototype, praktijkpilot/demo en marktrijp", "tone": "primary"},
                        {"label": "2. Is er klimaat-CO₂?", "value": "Ja → DEI+/VEKI", "note": "Zonder directe/indirecte CO₂-focus kies je MIT & WBSO", "tone": "success"},
                        {"label": "3. MKB of Groot/Industrie?", "value": "Doelgroepcheck", "note": "MIT = alleen MKB; VEKI = alleen industrie; DEI+ = ondernemers breed", "tone": "warning"},
                        {"label": "4. Al getekend of vooraf?", "value": "Timing bepaalt alles", "note": "Vooraf: MIT/DEI+/VEKI; binnen 3 mnd na order: EIA / MIA\\Vamil", "tone": "error"}
                    ],
                    "callout": "Check bij twijfel tussen DEI+ en VEKI altijd eerst een kosteloos RVO Projectidee!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Een industrieel bedrijf wil investeren in een bewezen, in Nederland al vaker toegepaste energiezuinige installatie met een terugverdientijd van 6,5 jaar. Welke subsidieroute past het beste?",
                "options": [
                    "DEI+ Pilotproject, omdat het om veel geld gaat.",
                    "MIT Haalbaarheid, omdat er een installateur wordt ingeschakeld.",
                    "VEKI (en/of EIA), omdat de installatie marktrijp/bewezen is (TRL 9) en daarmee niet innovatief genoeg voor DEI+.",
                    "Geen enkele regeling, want voor een terugverdientijd van 6,5 jaar bestaan geen subsidies."
                ],
                "correct": 2,
                "explanation": "Marktrijpe, al bewezen technieken missen de innovatiegraad die DEI+ eist. Voor bewezen industriële investeringen met een lange terugverdientijd zijn VEKI en/of EIA/MIA\\Vamil de juiste route.",
                "citation": "RVO.nl/veki & Handleiding DEI+ 2026"
            },
            {
                "question": "Waarom kan een consortium van één klein MKB-bedrijf en een grote multinational op TRL 6 beter kiezen voor DEI+ Pilot (plus WBSO) in plaats van MIT R&D-samenwerking?",
                "options": [
                    "Omdat grote ondernemingen uitgesloten zijn van MIT R&D-samenwerking (dat vereist min. 2 onafhankelijke mkb-ers).",
                    "Omdat MIT R&D uitsluitend bedoeld is voor woningcorporaties.",
                    "Omdat DEI+ achteraf na bestelling mag worden aangevraagd.",
                    "Omdat MIT R&D maximaal €5.000 uitkeert."
                ],
                "correct": 0,
                "explanation": "MIT Haalbaarheid en MIT R&D-samenwerking staan uitsluitend open voor mkb-ondernemingen (<250 fte). Zodra een groot bedrijf partner is (of het budget ver boven €350k ligt) en er CO₂-reductie is, biedt DEI+ Pilot wél toegang.",
                "citation": "RVO MIT R&D 2026 & Handleiding DEI+ 2026"
            },
            {
                "question": "Welke fiscale regeling is als doorlopende basis te combineren in vrijwel élke ontwikkelingsfase van TRL 3 (MIT Haalbaarheid) tot en met TRL 7–8 (DEI+ Pilot)?",
                "options": [
                    "ISDE Particulier",
                    "DUMAVA",
                    "Overdrachtsbelastingvrijstelling",
                    "WBSO (loonheffingskorting op S&O-uren)"
                ],
                "correct": 3,
                "explanation": "De WBSO verlaagt continu de S&O-loonkosten (36% of 50% starters in 2026) over technisch-wetenschappelijk onderzoek en ontwikkeling van nieuwe producten/processen, en is als generieke fiscale regeling te combineren met MIT en DEI+.",
                "citation": "Handleiding DEI+ 2026, §4.2 & RVO WBSO 2026"
            },
            {
                "question": "Een technologiebedrijf heeft in MIT R&D een werkend laboratoriumprototype gebouwd en wil nu in DEI+ een eerste praktijkpilot bij een fabriek uitvoeren. Waar moet de adviseur strikt voor waken?",
                "options": [
                    "Dat er een heldere faseknip in tijd en kosten is zodat dezelfde subsidiabele uren en kosten niet dubbel worden opgevoerd, én dat de DEI+-aanvraag wordt ingediend vóór de praktijkpilotstart.",
                    "Dat de aanvraag precies op dezelfde uren en facturen wordt ingediend als de MIT R&D-aanvraag.",
                    "Dat het bedrijf eerst zijn naam verandert bij de KvK.",
                    "Dat de fabriek de installatie eerst koopt vóór de DEI+-aanvraag."
                ],
                "correct": 0,
                "explanation": "Opeenvolgende subsidies langs de TRL-trap vereisen dat activiteiten, uren en kosten per project scherp in tijd en inhoud worden afgebakend (geen dubbele financiering) en de nieuwe aanvraag vóór aanvang van de vervolgfase wordt ingediend.",
                "citation": "Handleiding DEI+ 2026, §3.1 & §4.2"
            },
            {
                "question": "Welke twee onderwerpen zijn uitgesloten van VEKI (zelfs als de techniek bewezen is in de industrie), waardoor je toch naar DEI+ of SDE++ moet kijken?",
                "options": [
                    "Warmtepompen en LED-verlichting.",
                    "Afvalrecycling en energie-efficiëntie.",
                    "Hernieuwbare energieopwekking onder art. 41 AGVV en CO₂-afvang/-opslag/-hergebruik (CCUS, incl. blauwe waterstof).",
                    "Elektrische stoomboilers en restwarmte-infra."
                ],
                "correct": 2,
                "explanation": "Op RVO.nl/veki staat expliciet dat VEKI geen steun geeft voor art. 41 AGVV hernieuwbare energiebronnen en voor CCUS/blauwe waterstof.",
                "citation": "RVO.nl/veki"
            },
            {
                "question": "Een klant heeft gisteren zonder overleg een definitieve koopovereenkomst getekend voor een energiebesparende machine. Welke route op de TRL-trap resteert nog?",
                "options": [
                    "DEI+ Demonstratie (kan tot 6 maanden ná bestelling).",
                    "VEKI (kan tot 3 maanden ná bestelling).",
                    "EIA of MIA\\Vamil, mits gemeld bij RVO binnen 3 maanden na de besteldatum en het bedrijfsmiddel op de Energie- of Milieulijst staat.",
                    "MIT R&D-samenwerking."
                ],
                "correct": 2,
                "explanation": "DEI+, VEKI en MIT eisen strikt indiening vóór bestelling/verplichtingen. Alleen fiscale aftrekregelingen zoals EIA en MIA\\Vamil kunnen ná bestelling binnen de fatale 3-maanden meldtermijn worden aangevraagd.",
                "citation": "Brochure EIA 2026 & Handleiding DEI+ 2026"
            }
        ],
        "onePager": [
            {"title": "TRL 3–4: MIT Haalbaarheid", "body": "Alleen individueel MKB; 40% tot €20.000 (min. 60% studie); race in april via provinciaal/landelijk loket."},
            {"title": "TRL 4–7: MIT R&D", "body": "Min. 2 onafhankelijke MKB-partners; tender 35% tot €350.000; geen CO₂-dwang maar Topsector/KIA-focus."},
            {"title": "TRL 6–7: DEI+ Pilot", "body": "MKB, grootbedrijf & kennisinstellingen; internationaal nieuw; 25–80% tot €25 mln; 10-jaars CO₂-reductie."},
            {"title": "TRL 7–8: DEI+ Demo", "body": "Eerste toepassing op praktijkschaal in NL; focus op investeringsmeerkosten; tot €30 mln (€1 mln Gebouwde Omgeving)."},
            {"title": "TRL 8–9: VEKI", "body": "Alleen industrie & bewezen techniek met lange TVT; max €80/ton CO₂ over 15 jr; geen art. 41 of CCUS."},
            {"title": "Doorlopend: WBSO", "body": "36% (50% starters) loonheffingskorting voor S&O-uren vanaf TRL 3 t/m 8; combineert met MIT en DEI+."},
            {"title": "Achteraf: EIA / MIA\\Vamil", "body": "Fiscale aftrek binnen 3 maanden ná bestelling; onmisbare reddingsboei als vooraf aanvragen is gemist."},
            {"title": "Gouden Regel Roadmap", "body": "Scheid projectfases in tijd en kosten (geen dubbele subsidie) en teken nooit bestellingen vóór de volgende aanvraag."}
        ]
    }
])

MODULES.extend([
    {
        "id": 92,
        "code": "Module 92",
        "scheme": "DEI+",
        "track": "TRL-Positionering, Realisatie & Valkuilen",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst / Themabudget",
        "title": "Projectbegroting, Cashflowplanning, 4-Jaars Looptijd & Voorschotschema DEI+",
        "durationSec": 435,
        "durationLabel": "7:15",
        "estManualReadMin": 60,
        "teams": ["Alle teams", "Industrie", "Secretariaat", "Vastgoed"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Handleiding DEI+ 2026, §3.1, §4.3 & §7.1 (Voorschotten); RVO DEI+ Model Begroting 2026",
        "legalBasis": "Regeling nationale EZ-, LVVN- en KGG-subsidies § 4.2.10; Kaderbesluit EZ-subsidies (voorschotten & termijnen)",
        "context": {
            "policyWhy": (
                "Een DEI+-subsidie van bijvoorbeeld €1,5 miljoen betekent niet dat dat hele bedrag op dag één op de "
                "bankrekening staat. Omdat een project tot 4 jaar mag duren en RVO in totaal maximaal 90% in "
                "voorschottranches uitkeert terwijl 10% wacht op eindvaststelling, raakt slechte cashflowplanning "
                "met name groeiende MKB-bedrijven en consortia keihard tijdens de bouwfase."
            ),
            "clientSignals": [
                "\"Als we de beschikking binnen hebben, krijgen we toch meteen alle subsidie op onze rekening gestort?\" → Nee! RVO betaalt tijdens de looptijd maximaal 90% in termijnvoorschotten volgens het beschikkingschema; 10% blijft staan tot na eindvaststelling.",
                "\"We hebben de toekenning gekregen, maar de bouwvergunning vertraagt onze start met negen maanden\" → Pas op! Je moet binnen 6 maanden na beschikkingsdatum starten — vraag bij vertraging tijdig uitstel bij RVO!",
                "\"Mogen we in de DEI+-begroting 21% btw op alle facturen meerekenen voor extra subsidie?\" → Alleen als jouw organisatie aantoonbaar niet btw-plichtig/verrekenbaar is (voor reguliere BV's altijd excl. btw begroten!).",
                "\"Bij de demonstratie verkopen we de geproduceerde waterstof of gerecyclede korrels al deels tijdens jaar 3 en 4\" → Let op: bij vaststelling kan RVO netto-opbrengsten/exploitatiewinst tijdens de projectperiode verrekenen!",
                "\"Onze planning beslaat precies vier jaar en zes maanden\" → Te lang! Maximale looptijd van een DEI+-project is 4 jaar (behoudens specifieke ontheffing vooraf).",
                "\"Wat moeten we aan eigen bankfinanciering regelen naast de subsidie?\" → Zowel de volledige eigen bijdrage (20–75%) als de voorfinanciering tussen betaalde facturen, voorschottranches en de laatste 10%-retentie."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Cashflow & Voorschotschema (36-Maands Demo)",
                    "title": "Liquiditeitsplanning voor €3,0 mln industriële demonstratie (45% subsidie = €1,35 mln)",
                    "sector": "Industrie (Middelgroot MKB)",
                    "investment": "€3.000.000 netto kosten excl. btw verdeeld over 36 maanden (Jaar 1 €600k, Jaar 2 €1.600k, Jaar 3 €800k)",
                    "calculation": "Totaal subsidie €1.350.000: max. 90% voorschotten (€1.215.000) in tranches over 3 jaar + 10% slotbetaling (€135.000) ca. 4–6 maanden ná oplevering en vaststelling",
                    "outcome": "Klant regelt tijdig €2,1M werkkapitaal/bankfaciliteit voor 55% eigen bijdrage + piek-voorfinanciering in maand 18 vóór jaar-2 voorschot."
                },
                {
                    "label": "Casus B — Btw-, Afschrijvings- & Urencorrectie in Excel-Begroting",
                    "title": "Herstel van €1,1 mln pilotbegroting voor duurzame koeltechniek in Gelderland",
                    "sector": "Agrarisch / Koudetechniek (Klein MKB)",
                    "investment": "Oorspronkelijke conceptbegroting €1.100.000 incl. btw, volledige machine-aankoop en geschatte uurlonen",
                    "calculation": "Gecorrigeerd: btw verwijderd (−€160k), herbruikbare testunit omgezet naar 3-jaars afschrijving (−€240k), uren gezet op forfaitair €80/u (€320k)",
                    "outcome": "Reële subsidiabele grondslag €700.000 → €420.000 (60% pilotsteun) zonder latere afkeuring van €300k bij vaststelling!"
                }
            ],
            "pitfalls": [
                {
                    "rank": "Valkuil #1",
                    "title": "De 10%-retentie en btw-voorfinanciering vergeten in de liquiditeit",
                    "risk": "Bedrijven die strak op kasstroom draaien, komen in het laatste bouwjaar klem te zitten doordat 10% van de subsidie pas maanden ná eindrapport en accountantscontrole wordt uitbetaald.",
                    "recovery": "Bouw een maandelijkse kasstroomprognose inclusief 21% btw-voorfinanciering, trancheritme van 90% en de 13–26 weken doorlooptijd van de eindvaststelling."
                },
                {
                    "rank": "Valkuil #2",
                    "title": "De 6-maanden startplicht na beschikking ongemerkt overschrijden",
                    "risk": "Start een project niet aantoonbaar binnen 6 maanden na verlening (bijv. door lange leveringstijden of vergunningen), dan kan RVO de subsidie intrekken.",
                    "recovery": "Start onmiddellijk na beschikking met aantoonbare voorbereidende projectactiviteiten (uren/engineering binnen werkpakket 1) óf vraag vóór maand 5 formeel uitstel aan."
                },
                {
                    "rank": "Valkuil #3",
                    "title": "Model Begroting sluit niet aan op Projectplan en werkpakketten",
                    "risk": "Als de jaarsommen, werkpakketten of partnerverdeling in het Excel-model afwijken van het Word-projectplan, ontstaan vertragingen, vragenbrieven of kortingen bij vaststelling.",
                    "recovery": "Koppel de exacte werkpakketnummers, start-/einddata per taak en jaartotalen één-op-één tussen `DEI+ Model projectplan` en `DEI+ Model begroting`."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 — Richt `DEI+ Model begroting.xlsx` per Werkpakket In",
                    "detail": "Verdeel uren (€80/u vs. werkelijk), derden, materialen en afschrijvingen per jaar (max. 4 jaar) en partner; strikt excl. verrekenbare btw."
                },
                {
                    "step": "Stap 2 — Bereken Eigen Bijdrage & 90%/10%-Kasstroom",
                    "detail": "Maak met de CFO een kwartaal-cashflowmodel inclusief piekfinanciering, WBSO-voordeel en 10% slotuitbetaling ná eindvaststelling."
                },
                {
                    "step": "Stap 3 — Toets Opbrengsten, Restwaarde & Apparatuurregels",
                    "detail": "Verwerk bij pilotprojecten uitsluitend afschrijvingskosten en breng bij demonstraties eventuele directe netto-opbrengsten transparant in beeld."
                },
                {
                    "step": "Stap 4 — Bewaak 6-Maanden Startdatum & Looptijd-Mijlpalen",
                    "detail": "Plan direct na beschikking de formele startmelding (binnen 6 maanden) en richt uren- en factuuradministratie vanaf dag 1 projectspecifiek in."
                }
            ],
            "nlBestPractice": (
                "Maak vóór indiening samen met de CFO van de penvoerder altijd één kasstroom-stresstest op basis van het "
                "90%-voorschotschema en de 10%-eindretentie: zo weet elke bank of investeerder exact hoeveel "
                "overbruggingskrediet nodig is en voorkom je bouwstop halverwege."
            ),
            "stackingLinks": [
                {"label": "Check het exacte kosten- en uurtariefkader (€80/uur vs. MKB-bonus)", "relation": "Combineren", "targetModuleId": 87},
                {"label": "Wat gebeurt er tijdens uitvoering, wijzigingen en eindvaststelling?", "relation": "Vervolgstap", "targetModuleId": 93},
                {"label": "Versterk liquiditeit tijdens R&D-uren via maandelijkse WBSO-afdracht", "relation": "Combineren", "targetModuleId": 49}
            ]
        },
        "scenes": [
            {
                "title": "1. Looptijdregels: 6-Maanden Start & 4-Jaars Horizon",
                "durationSec": 70,
                "citation": "Handleiding DEI+ 2026, §3.1",
                "spokenText": (
                    "Een DEI+-project kent twee strakke tijdsmuren. Nadat de aanvraag in eLoket is ingediend, "
                    "mag je op eigen risico starten, maar als RVO de subsidie toekent, moet het project uiterlijk "
                    "binnen zes maanden na de beschikkingsdatum aantoonbaar van start gaan. Vanaf die start mag "
                    "de totale projectlooptijd maximaal vier jaar beslaan. Plan dus niet op vijf of zes jaar "
                    "bouwtijd — en houd rekening met lange levertijden van transformatoren of reactoren."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Tijdslijn & Financiële Kerncijfers DEI+ 2026",
                    "subheading": "Harde ankers voor begroting, start en liquiditeitsplanning",
                    "items": [
                        {"label": "Startverplichting", "value": "≤ 6 maanden", "note": "Uiterlijk binnen 6 mnd na datum verleningsbeschikking beginnen", "tone": "warning"},
                        {"label": "Maximale looptijd", "value": "Max. 4 jaar", "note": "Alle subsidiabele activiteiten en testresultaten binnen 48 maanden", "tone": "primary"},
                        {"label": "Totaal voorschot", "value": "90% tijdens project", "note": "Uitgekeerd in vaste termijnvoorschotten volgens beschikking", "tone": "success"},
                        {"label": "Slotbetaling", "value": "10% bij vaststelling", "note": "Volgt pas na eindrapport + goedkeuring (13–26 weken na einde)", "tone": "neutral"}
                    ],
                    "callout": "Wie start op eigen risico ná indiening maar vóór beschikking, krijgt bij afwijzing €0 vergoed!"
                }
            },
            {
                "title": "2. Het `DEI+ Model begroting.xlsx` Correct Opbouwen",
                "durationSec": 75,
                "citation": "RVO.nl/dei/aanvragen & Handleiding DEI+ 2026, §4.3",
                "spokenText": (
                    "RVO verplicht het gebruik van het officiële Excel-format: `DEI+ Model begroting`. Daarin "
                    "kies je één vaste urensystematiek — bijvoorbeeld het forfaitaire tarief van tachtig euro "
                    "per uur — en verdeel je elke euro over duidelijke werkpakketten, kalenderjaren en partners. "
                    "Zorg dat alle bedragen exclusief verrekenbare btw zijn, dat pilot-apparatuur als afschrijving "
                    "staat opgenomen en dat elke werkomschrijving één-op-één terugkomt in het Word-projectplan."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Anatomie van een Foutloze DEI+-Begroting",
                    "subheading": "Waar RVO-financieel beoordelaars als eerste naar kijken",
                    "items": [
                        {"label": "Werkpakket-koppeling", "value": "1-op-1 match", "note": "Werkpakketten, mijlpalen en jaren in Excel exact gelijk aan Projectplan", "tone": "primary"},
                        {"label": "Loonkostenkeuze", "value": "Vast €80/u of eigen", "note": "Gekozen systematiek geldt voor hele looptijd; check €80 vs. integraal tarief", "tone": "success"},
                        {"label": "Btw-behandeling", "value": "Excl. verrekenbare btw", "note": "Btw alleen opnemen bij niet-btw-plichtige entiteit die btw niet terugkrijgt", "tone": "warning"},
                        {"label": "Intercompany / derden", "value": "Kostprijsbasis", "note": "Onderlinge doorbelasting binnen een groep mag geen winstmarge bevatten", "tone": "error"}
                    ],
                    "callout": "Splits offertes van technische leveranciers uit in duidelijke posten en onderbouw grote bedragen met richtoffertes."
                }
            },
            {
                "title": "3. Het 90%-Voorschotschema & Cashflowgaten Dichten",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §7.1 (Voorschotten)",
                "spokenText": (
                    "Veel ondernemers onderschatten de cashflowspanning in de realisatiefase. Bij toekenning legt "
                    "RVO in de beschikking een voorschotschema vast op basis van jouw jaarramingen: in totaal krijg "
                    "je maximaal negentig procent van de verleende subsidie tijdens het project als voorschot "
                    "uitbetaald. De laatste tien procent wordt vastgehouden tot de definitieve vaststelling. "
                    "Als een leverancier vijftig procent aanbetaling bij opdracht vraagt terwijl je voorschotten "
                    "gespreid binnenkomen, ontstaat een flink werkkapitaaltekort."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Cashflowplanning & Bankoverbrugging",
                    "subheading": "Waarom financiële sturing begint vóór de handtekening",
                    "items": [
                        {"label": "Eerste voorschot", "value": "Na start/beschikking", "note": "Volgt ritme van eerste begrote projectjaar volgens RVO-betaalschema", "tone": "primary"},
                        {"label": "Jaarlijkse tranches", "value": "Tot 90% totaal", "note": "Gekoppeld aan voortgang en verwachte kostenverdeling over 1–4 jaar", "tone": "success"},
                        {"label": "10% retentie", "value": "Na eindvaststelling", "note": "Reken 13 tot 26 weken beoordelingstijd ná indiening vaststellingsverzoek", "tone": "warning"},
                        {"label": "Consortium-doorbetaling", "value": "Penvoerder → Partners", "note": "Spreek korte doorstorttermijn (bijv. 14 dagen) af in samenwerkingscontract", "tone": "neutral"}
                    ],
                    "callout": "Verschuif kosten niet naar voren zonder cashflow-check: trage RVO-voorschotten kunnen liquiditeit knellen."
                }
            },
            {
                "title": "4. Opbrengsten & Exploitatiewinst tijdens de Looptijd",
                "durationSec": 70,
                "citation": "Handleiding DEI+ 2026, §4.3.2 & RVO Vaststelling",
                "spokenText": (
                    "Een belangrijk verschil tussen een pilot en een demonstratie zit in opbrengsten tijdens het "
                    "project. Levert een demonstratie-installatie in jaar drie en vier al verkochte groene stroom, "
                    "stoom of gerecycled granulaat op? RVO verrekent bij demonstraties doorgaans de netto "
                    "exploitatiewinst of opbrengsten uit de projectperiode met de subsidiabele kosten. Breng die "
                    "opbrengsten en besparingen dus vooraf realistisch in kaart in het begrotingsmodel."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Opbrengsten, Besparingen & Restwaarde",
                    "subheading": "Hoe voorkom je onverwachte kortingen bij eindvaststelling?",
                    "items": [
                        {"label": "Demo-opbrengsten", "value": "Netto verrekening", "note": "Verkoopopbrengsten of directe baten tijdens demo-periode verlagen grondslag", "tone": "warning"},
                        {"label": "Pilot-hardware", "value": "Afschrijving + restwaarde", "note": "Alleen afschrijvingsdeel over looptijd (restwaarde telt niet als subsidiekosten)", "tone": "primary"},
                        {"label": "Winst uit normale bedrijf", "value": "Transparant ramen", "note": "Zet realistische productiecurves neer i.p.v. opbrengsten te verzwijgen", "tone": "neutral"},
                        {"label": "Krediet-buffer", "value": "Eigen bijdrage + btw", "note": "Reserveer 20–75% eigen financiering + voorfinanciering van btw", "tone": "success"}
                    ],
                    "callout": "Onverwachte verkoop van pilot-batches zonder voorafgaande melding leidt bij eindvaststelling tot terugvordering!"
                }
            },
            {
                "title": "5. Twee Praktijkcases: Kasstroom & Begrotingsschoonmaak",
                "durationSec": 75,
                "citation": "RVO DEI+ Model Begroting 2026",
                "spokenText": (
                    "Kijk mee naar onze twee financiële cases. In casus A plant een middelgroot industrieel "
                    "bedrijf een zesendertig-maands demonstratie van drie miljoen euro met één komma vijfendertig "
                    "miljoen euro subsidie. Door per kwartaal de negentig procent voorschotten af te zetten tegen "
                    "de piekuitgaven in maand achttien, ziet de huisbankier precies dat twee komma één miljoen "
                    "kredietruimte nodig is. In casus B redden we een koudetechniekpilot door foutieve btw en "
                    "machine-aankoop vóór indiening om te zetten naar zuivere afschrijving."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Kasstroom & Begrotingsreconstructie in de Praktijk",
                    "subheading": "Concreet financieel management van aanvraag tot slotbetaling",
                    "items": [
                        {"label": "Casus A: Demo €3,0M", "value": "€1.215.000 voorschot", "note": "90% over jaar 1–3; €135.000 slotbetaling (10%) 4–6 mnd na oplevering", "tone": "primary"},
                        {"label": "Casus A: Werkkapitaal", "value": "€2,1M faciliteit", "note": "Dekt 55% eigen aandeel (€1,65M) + piek-voorfinanciering vóór tranche 2", "tone": "success"},
                        {"label": "Casus B: Btw & Capex-fix", "value": "€420.000 schoon", "note": "Verwijderde −€160k btw en −€240k niet-subsidiabele restwaarde vóór indiening", "tone": "success"},
                        {"label": "Urenkeuze Casus B", "value": "€80/uur forfaitair", "note": "€320k uren zonder risico op afkeuring van hoge opslagpercentages achteraf", "tone": "neutral"}
                    ],
                    "callout": "Een begroting die 100% schoon wordt ingediend bespaart tienduizenden euro's aan pijnlijke correcties achteraf."
                }
            },
            {
                "title": "6. 4-Stappen Workflow Financieel Projectontwerp",
                "durationSec": 70,
                "citation": "Handleiding DEI+ 2026, §4.3 & §7.1",
                "spokenText": (
                    "Vat dit samen in vier strakke acties voor elke DEI+-begroting. Eén: richt het Excel-model "
                    "per werkpakket en jaar in, zonder btw en met juiste afschrijving of meerkosten. Twee: "
                    "bereken met de controller de kwartaalkasstroom inclusief de negentig-tien-verhouding. Drie: "
                    "bepaal opbrengsten en restwaardes eerlijk vooraf. Vier: zet onmiddellijk na toekenning een "
                    "aparte projectadministratie op zodat elke factuur en elk uur direct aantoonbaar is."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4 Stappen Financieel DEI+-Ontwerp",
                    "subheading": "Van gezonde Excel-begroting naar zorgeloze uitvoering",
                    "items": [
                        {"label": "1. Schoon Excel-model", "value": "Excl. btw + WP", "note": "Werkpakket-structuur 1-op-1 met plan; max. 4 jaar looptijd", "tone": "primary"},
                        {"label": "2. 90/10 Cashflowmodel", "value": "CFO + Bankcheck", "note": "Plan voorschottranches, WBSO-kasstroom en 10%-retentie tot vaststelling", "tone": "success"},
                        {"label": "3. Opbrengst- & capexcheck", "value": "Pilot vs. Demo", "note": "Afschrijving bij pilots; exploitatiebaten & meerkosten bij demo's", "tone": "warning"},
                        {"label": "4. Projectadministratie", "value": "Uren & facturen", "note": "Start binnen 6 mnd na beschikking met aparte grootboek- en urencode", "tone": "neutral"}
                    ],
                    "callout": "Een aparte projectcode in de boekhouding vanaf dag 1 halveert straks de accountantskosten bij vaststelling."
                }
            }
        ],
        "quiz": [
            {
                "question": "Welk percentage van het verleende DEI+-subsidiebedrag betaalt RVO tijdens de projectlooptijd maximaal uit via voorschotten, en wanneer volgt het restant?",
                "options": [
                    "100% direct binnen 14 dagen na de verleningsbeschikking.",
                    "Geen voorschotten: alles wordt pas na 4 jaar in één keer betaald.",
                    "50% bij de start en 50% vijf jaar na afronding.",
                    "In totaal maximaal 90% in voorschottranches tijdens de looptijd; de laatste 10% volgt na de definitieve eindvaststelling."
                ],
                "correct": 3,
                "explanation": "Volgens §7.1 van de DEI+ Handleiding ontvangt de subsidieontvanger in totaal 90% van het subsidiebedrag als voorschot binnen de looptijd; de laatste 10% wordt verrekend bij de eindvaststelling.",
                "citation": "Handleiding DEI+ 2026, §7.1"
            },
            {
                "question": "Wat zijn de standaard wettelijke termijnen voor de start en de maximale duur van een DEI+-project?",
                "options": [
                    "Starten binnen 6 maanden na datum verleningsbeschikking; maximale projectlooptijd is 4 jaar.",
                    "Starten binnen 2 jaar na beschikking; maximale looptijd 10 jaar.",
                    "Starten binnen 2 weken; maximale looptijd 18 maanden.",
                    "Geen maximale looptijd zolang jaarlijks een mail wordt gestuurd."
                ],
                "correct": 0,
                "explanation": "Na ontvangst van de subsidiebeschikking moet het project binnen 6 maanden daadwerkelijk starten en bedraagt de maximale looptijd 4 jaar.",
                "citation": "Handleiding DEI+ 2026, §3.1"
            },
            {
                "question": "Wanneer mag een onderneming in het `DEI+ Model begroting.xlsx` btw als subsidiabele projectkosten opvoeren?",
                "options": [
                    "Altijd 21%, als extra liquiditeitsbuffer.",
                    "Uitsluitend voor zover de subsidieontvanger de btw aantoonbaar niet kan verrekenen of terugvorderen.",
                    "Alleen over de eigen uren van medewerkers.",
                    "Nooit, zelfs niet voor vrijgestelde organisaties."
                ],
                "correct": 1,
                "explanation": "Verrekenbare btw is geen subsidiabele kostenpost; alleen partijen die btw aantoonbaar niet kunnen verrekenen mogen de niet-verrekenbare btw begroten.",
                "citation": "Handleiding DEI+ 2026, §4.3 & Kaderbesluit EZ-subsidies"
            },
            {
                "question": "Een machinebouwer maakt voor een zuster-BV in dezelfde fiscale groep een onderdeel voor het DEI+-project en zet 25% commerciële winstmarge op de interne factuur. Hoe beoordeelt RVO dit?",
                "options": [
                    "Volledig subsidiabel tegen commerciële verkoopprijs.",
                    "Alleen toegestaan als het bedrijf in het buitenland zit.",
                    "Niet toegestaan voor de winstopslag: interne leveringen tussen verbonden groepsmaatschappijen worden op werkelijke kostprijs zonder winstmarge afgerekend.",
                    "RVO verdubbelt dan het subsidiepercentage."
                ],
                "correct": 2,
                "explanation": "Bij onderlinge leveringen tussen verbonden groepsondernemingen geldt het kostprijsbeginsel: interne winstopslagen binnen het concern zijn niet subsidiabel.",
                "citation": "Handleiding DEI+ 2026, §4.3"
            },
            {
                "question": "Wat adviseer je een CFO die zegt dat de verleende DEI+-subsidie van €2,0 miljoen ook meteen als volledige investeringskasstroom beschikbaar is bij de start van de bouw?",
                "options": [
                    "Akkoord gaan en geen werkkapitaal reserveren.",
                    "Alleen het projectplan inkorten tot 1 maand.",
                    "De facturen pas 4 jaar later betalen.",
                    "Een realistische kwartaal-cashflow opstellen waarin rekening wordt gehouden met de 20–75% eigen bijdrage, de spreiding van 90% voorschotten over meerdere jaren en de 10%-retentie tot na eindvaststelling."
                ],
                "correct": 3,
                "explanation": "Doordat 90% gespreid wordt bevoorschot, 10% wacht tot vaststelling (13–26 weken na afloop) en btw voorgefinancierd moet worden, is zorgvuldige werkkapitaalplanning onmisbaar.",
                "citation": "Handleiding DEI+ 2026, §7.1 & Adviespraktijk"
            },
            {
                "question": "Waarom moet het `DEI+ Model begroting.xlsx` exact per werkpakket en jaar aansluiten op het `DEI+ Model projectplan`?",
                "options": [
                    "RVO toetst per werkpakket of de begrote uren, investeringen en mijlpalen realistisch en noodzakelijk zijn; tegenstrijdigheden leiden tot vertraging, vragenbrieven of kostenschrapping.",
                    "Anders weigert Microsoft Excel het bestand te openen.",
                    "Alleen om het lettertype identiek te houden.",
                    "Omdat werkpakket 1 automatisch 80% subsidie krijgt."
                ],
                "correct": 0,
                "explanation": "Beoordelaars leggen het tekstuele projectplan naast de werkpakketten en jaarkolommen van het Excel-model om noodzaak, omvang en fasering van kosten te toetsen.",
                "citation": "RVO.nl/dei/aanvragen & Handleiding DEI+ 2026, §6"
            }
        ],
        "onePager": [
            {"title": "Start- & Eindtermijn", "body": "Binnen 6 maanden na beschikkingsdatum starten; maximale projectlooptijd bedraagt 4 jaar."},
            {"title": "Voorschotschema (90/10)", "body": "Maximaal 90% uitbetaald via periodieke voorschotten tijdens de looptijd; laatste 10% pas na definitieve vaststelling."},
            {"title": "Model Begroting", "body": "Gebruik altijd `DEI+ Model begroting.xlsx` en zorg voor 1-op-1 aansluiting per werkpakket met het projectplan."},
            {"title": "Uurtariefkeuze", "body": "Kies vooraf tussen het vaste €80/uurtarief of werkelijke/integrale loonkosten; keuze geldt voor de hele looptijd."},
            {"title": "Btw & Intercompany", "body": "Alleen niet-verrekenbare btw mag meedoen; leveringen binnen een concern uitsluitend op kostprijs zonder winstopslag."},
            {"title": "Pilot vs. Demo Kosten", "body": "Pilots subsidiëren afschrijving van testapparatuur; demo's kijken naar meerkosten minus eventuele projectopbrengsten."},
            {"title": "Cashflow-Stresstest", "body": "Reserveer bank-/werkkapitaal voor eigen bijdrage (20–75%), btw-voorfinanciering en 13–26 weken vaststellingsduur."},
            {"title": "Projectboekhouding", "body": "Open direct na beschikking een aparte grootboek- en urencode voor foutloze controle achteraf."}
        ]
    },
    {
        "id": 93,
        "code": "Module 93",
        "scheme": "DEI+",
        "track": "TRL-Positionering, Realisatie & Valkuilen",
        "level": "Specialist",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst / Themabudget",
        "title": "Tussentijdse Voortgang, Wijzigingen, Publicatieplicht & Eindvaststelling",
        "durationSec": 465,
        "durationLabel": "7:45",
        "estManualReadMin": 75,
        "teams": ["Alle teams", "Secretariaat", "Industrie", "Vastgoed"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Handleiding DEI+ 2026, §7.2 (Verplichtingen); RVO.nl/dei/aanvragen (Na uw aanvraag & Vaststelling)",
        "legalBasis": "Regeling nationale EZ-, LVVN- en KGG-subsidies § 4.2.10; Algemene wet bestuursrecht § 4.2.8; AGVV art. 9 (Publicatieplicht)",
        "context": {
            "policyWhy": (
                "De meeste subsidieverliezen ontstaan niet bij de aanvraag, maar in de vier jaar daarna. Een "
                "verleningsbeschikking geeft nog maar een voorschotrecht: pas na tijdige voortgangsrapportages, "
                "vooraf goedgekeurde wijzigingsverzoeken, naleving van Europese publicatie- en kennisdelingsplichten "
                "en een sluitende eindvaststelling (inclusief accountantscontrole vanaf €125.000) is de cash definitief."
            ),
            "clientSignals": [
                "\"Onze medepartner trekt zich na jaar 1 terug uit het project; we vangen dat intern wel op en melden het pas bij het eindrapport\" → Fataal risico! Belangrijke wijzigingen moet je direct melden en voor sommige vooraf toestemming vragen, anders vervalt mogelijk de hele subsidie!",
                "\"We hebben €200.000 subsidie gekregen; mogen we dat bedrag geheim houden voor concurrenten?\" → Nee: individuele AGVV-steunverleningen boven €100.000 worden verplicht openbaar gepubliceerd in het EU-staatssteunregister én RVO vereist openbare eindrapportage van niet-gevoelige kennis!",
                "\"Bij een subsidie van €110.000 moeten we zeker verplicht een dure accountantscontroleverklaring laten opstellen?\" → Goed nieuws: tussen €25.000 en €125.000 volstaat een RVO-bestuursverklaring; de controleverklaring geldt vanaf €125.000!",
                "\"We halen het project technisch niet binnen 4 jaar door netcongestie; wat nu?\" → Vraag ruim vóór het verstrijken van de einddatum formeel uitstel/wijziging aan via eLoket met onderbouwde oorzaak.",
                "\"We bouwen een installatie voor Vergassing van reststromen; zijn we na de eindvaststelling helemaal klaar?\" → Let op! Bij Vergassing van reststromen geldt tot 5 jaar ná vaststelling elk jaar vóór 1 mei een verplichte CJV-verificateursrapportage!",
                "\"We hebben uiteindelijk minder uren gemaakt dan begroot, maar de doelen zijn wel gehaald; krijgen we toch 100% van de beschikking?\" → Nee, vaststelling gebeurt op werkelijke kosten (tot maximaal het verleende bedrag) minus opbrengsten: te veel ontvangen voorschotten moet je terugbetalen."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Tijdige Wijzigingsaanvraag bij Partnerwissel",
                    "title": "Overname werkpakket na faillissement/exit van penvoerder in jaar 2 van pilot",
                    "sector": "Industrie / Energiesysteem",
                    "investment": "€1.100.000 verleende subsidie aan 3-koppig consortium",
                    "calculation": "Directe melding via RVO-wijzigingsformulier 'Penvoerder wijzigen' + nieuwe OIM-check overnemende partij + akkoord vóór hervatting werkzaamheden",
                    "outcome": "€1.050.000 subsidie gered; zonder voorafgaande toestemming had RVO de verplaatste kosten (€650k) op nul gesteld!"
                },
                {
                    "label": "Casus B — Eindvaststelling €420k met Verkochte Pilotbatch",
                    "title": "Nacalculatie en accountantscontrole bij 3-jarige circulaire pilot (€420.000 subsidie)",
                    "sector": "Industrie / Circulaire Chemie",
                    "investment": "Verleend €420.000 (60% over €700k); werkelijk gerealiseerd €680k kosten + €40k onverwachte verkoop van pilotproduct",
                    "calculation": "Werkelijke subsidiabele kosten €680k − €40k opbrengst = €640k × 60% = €384.000 definitief vastgesteld; reeds €378k voorschot ontvangen → €6.000 slotbetaling",
                    "outcome": "Controleverklaring accountant + `Format Eindrapport` binnen 13 weken goedgekeurd door RVO zonder boete of terugvordering."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Valkuil #1",
                    "title": "Zonder voorafgaande RVO-toestemming de scope, penvoerder of locatie wijzigen",
                    "risk": "Op RVO.nl waarschuwt RVO expliciet: wie belangrijke wijzigingen niet vooraf meldt/laat goedkeuren, riskeert €0 subsidie voor die onderdelen — of zelfs intrekking van het hele project.",
                    "recovery": "Leg elk kwartaal een wijzigingscheck op bij de projectleider (budgetverschuiving, vertraging, partnerexit, techniekwijziging) en dien direct een formeel wijzigingsverzoek in vóór uitvoering."
                },
                {
                    "rank": "Valkuil #2",
                    "title": "Accountantsverklaring of urenregistratie pas na jaar 4 optuigen",
                    "risk": "Bij subsidies van €125.000 of meer eist RVO een officiële controleverklaring. Zonder tijdige urenstaten en factuursporen keurt de accountant kosten af, wat directe terugvordering oplevert.",
                    "recovery": "Schakel de huisaccountant al in bij jaar 1 voor een proefaudit van het RVO-controleprotocol en sluit maandelijkse urenstaten per werkpakket."
                },
                {
                    "rank": "Valkuil #3",
                    "title": "Publicatieplicht en openbare kennisdeling vergeten bij IP-partners",
                    "risk": "Individuele staatssteun >€100.000 wordt openbaar gepubliceerd onder art. 9 AGVV, én RVO publiceert een openbare eindmanagementsamenvatting; bedrijfsgevoelige data per ongeluk meeleveren lekt IP.",
                    "recovery": "Lever het eindrapport altijd in twee strak gescheiden secties: de openbare samenvatting (zonder bedrijfsgeheimen) en de vertrouwelijke technische verantwoording."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 — Jaarlijkse Voortgang & Wijzigingsradar",
                    "detail": "Dien tijdig de jaarlijkse voortgangsrapportage in volgens de beschikking en toets ieder kwartaal of wijzigingen (penvoerder, partner, planning, budget) vooraf melding vereisen."
                },
                {
                    "step": "Stap 2 — Borg Publicatie- & Kennisdelingsplicht",
                    "detail": "Informeer bestuurders vooraf over de EU-staatssteunpublicatie (>€100k) en stel het openbare deel van de kennisverspreiding vrij van octrooi-/bedrijfsgeheimen op."
                },
                {
                    "step": "Stap 3 — Bereid Vaststellingsdossier & Verklaring Voor",
                    "detail": "Verzamel het ingevulde `Format Eindrapport`, kostenspecificatie minus opbrengsten, en regel bestuursverklaring (€25k–€125k) of accountantscontroleverklaring (≥€125k)."
                },
                {
                    "step": "Stap 4 — Dien Vaststelling in & Monitor 13-Wekentermijn",
                    "detail": "Dien het vaststellingsverzoek tijdig na projecteinde in, volg de 13-wekentermijn (+1x 13 wkn) en borg bij Vergassing de 5-jarige CJV-verificatie vóór 1 mei."
                }
            ],
            "nlBestPractice": (
                "Organiseer twaalf maanden na de verleningsbeschikking verplicht een 'Year-1 Compliance Check' met "
                "projectleider en accountant: controleer urenstaten, partnervoortgang, eventuele wijzigingsverzoeken én "
                "behoud van de +15%-samenwerkingsverhouding (≤70%-grens)."
            ),
            "stackingLinks": [
                {"label": "Hoe borg je wijzigingen binnen een consortium & vervang je een penvoerder?", "relation": "Combineren", "targetModuleId": 89},
                {"label": "Terug naar het 90/10-voorschotschema en projectbegroting", "relation": "Combineren", "targetModuleId": 92},
                {"label": "Overzicht van veelgemaakte DEI+-fouten van start tot eind", "relation": "Vervolgstap", "targetModuleId": 94}
            ]
        },
        "scenes": [
            {
                "title": "1. Voortgangsrapportages & De Strikte Wijzigingsplicht",
                "durationSec": 80,
                "citation": "RVO.nl/dei/aanvragen (Als uw project wijzigt) & Handleiding §7.2",
                "spokenText": (
                    "Na de feestelijke beschikking begint de nalevingsfase. Bij een meerjarig DEI+-project moet "
                    "je periodiek tussentijdse voortgangsrapportages insturen die aansluiten bij het voorschotritme. "
                    "Nog belangrijker is de wijzigingsplicht: verandert er iets wezenlijks in techniek, planning, "
                    "partnerverdeling of penvoerderschap? Meld dat onmiddellijk, en vraag bij essentiële wijzigingen "
                    "altijd vóóraf toestemming aan RVO! Zonder voorafgaande toestemming riskeer je nul euro voor de "
                    "gewijzigde onderdelen — of intrekking van de hele subsidie."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Compliance na Toekenning: Wijzigingsregels",
                    "subheading": "Wat altijd vooraf aan RVO gemeld of ter goedkeuring voorgelegd moet worden",
                    "items": [
                        {"label": "Penvoerder / Partnerwissel", "value": "Vooraf melden!", "note": "Gebruik RVO-formulier 'Penvoerder wijzigen'; nieuwe partner doorloopt OIM-check", "tone": "error"},
                        {"label": "Looptijdverlenging", "value": "Voor einddatum", "note": "Vraag ruim vóór verstrijken einddatum uitstel aan met goede motivering", "tone": "warning"},
                        {"label": "Scope / Budgetverschuiving", "value": "70%-grens bewaken", "note": "Grote verschuivingen tussen partners kunnen ook de +15%-bonus breken!", "tone": "warning"},
                        {"label": "Project stopzetten", "value": "Direct melden", "note": "Tussentijds stoppen bij technisch falen goed vastleggen om terugvordering te beperken", "tone": "neutral"}
                    ],
                    "callout": "Gouden regel in uitvoering: éérst RVO-akkoord vragen, dán pas de gewijzigde fase of nieuwe partner uitvoeren."
                }
            },
            {
                "title": "2. Publicatieplicht Staatssteun (>€100k) & Kennisdeling",
                "durationSec": 75,
                "citation": "AGVV art. 9 (Publicatie & Informatie) & Handleiding DEI+ 2026, §4.3.1 / §7.2",
                "spokenText": (
                    "Veel ondernemers schrikken als hun bedrijfsnaam en subsidiebedrag opeens op internet verschijnen. "
                    "Op grond van artikel negen van de Europese AGVV is Nederland verplicht om elke individuele "
                    "staatssteunverlening boven honderdduizend euro openbaar te publiceren in de Europese "
                    "transparantiedatabase. Daarnaast eist RVO bij pilotprojecten en kennisdeling dat "
                    "niet-bedrijfsgevoelige resultaten openbaar worden gemaakt in het eindrapport en via RVO-kanalen."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Transparantie & Publicatieplicht bij DEI+",
                    "subheading": "Wat wordt openbaar gemaakt en hoe bescherm je bedrijfsgeheimen?",
                    "items": [
                        {"label": "EU Staatssteunregister", "value": "> €100.000 steun", "note": "Naam onderneming, regio, sector, datum en subsidiebedrag (AGVV art. 9)", "tone": "warning"},
                        {"label": "Openbare eindrapportage", "value": "Verplicht format", "note": "RVO deelt algemene projectlessen om Nederlandse energietransitie te versnellen", "tone": "primary"},
                        {"label": "IP- & bedrijfsgeheim", "value": "Wel beschermd", "note": "Recepturen, broncode en octrooi-claims horen in vertrouwelijk technisch deel", "tone": "success"},
                        {"label": "Pilot-criterium 4", "value": "Reproduceerbaar", "note": "Voorwaarde voor art. 25 pilotsteun blijft brede overdraagbaarheid van inzichten", "tone": "neutral"}
                    ],
                    "callout": "Laat juristen de openbare projectmanagementsamenvatting vooraf checken voordat octrooi-aanvragen nog lopen."
                }
            },
            {
                "title": "3. Eindvaststelling: Bestuursverklaring vs. Controleverklaring",
                "durationSec": 80,
                "citation": "RVO.nl/dei/aanvragen (U vraagt vaststelling aan)",
                "spokenText": (
                    "Binnen de termijn na projectafronding dien je het verzoek tot vaststelling in. Pas dan berekent "
                    "RVO de definitieve subsidie op basis van werkelijk gemaakte en betaalde kosten, verminderd met "
                    "eventuele projectopbrengsten. RVO heeft daar dertien weken beoordelingstermijn voor, eenmaal "
                    "te verlengen met dertien weken. Let scherp op de drempels voor verantwoording: tussen vijfentwintigduizend "
                    "en honderdvijfentwintigduizend euro volstaat een bestuursverklaring; vanaf honderdvijfentwintigduizend "
                    "euro is een controleverklaring van een accountant verplicht!"
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Eindvaststelling & Verantwoordingsdrempels 2026",
                    "subheading": "Welke verklaring moet er bij het definitieve vaststellingsverzoek?",
                    "items": [
                        {"label": "€25.000 – €125.000", "value": "Bestuursverklaring", "note": "Officieel RVO Model bestuursverklaring + vaststellingsformulier + eindrapport", "tone": "success"},
                        {"label": "Vanaf €125.000", "value": "Controleverklaring", "note": "Verplichte controleverklaring door accountant conform RVO-protocol!", "tone": "error"},
                        {"label": "Beoordelingstermijn", "value": "13 wkn (+13 wkn)", "note": "RVO stelt definitief bedrag vast en verrekent resterende 10% (of te veel voorschot)", "tone": "primary"},
                        {"label": "Inhoudelijk verslag", "value": "Format Eindrapport", "note": "Verplicht RVO Word-format subsidies energie-innovatie + bewijs behaalde doelen", "tone": "neutral"}
                    ],
                    "callout": "Reserveer €5.000 tot €15.000 eigen accountantskosten in de planning (niet subsidiabel, wél verplicht vanaf €125k)!"
                }
            },
            {
                "title": "4. Bijzondere Nazorg: 5-Jaars CJV-Plicht bij Vergassing",
                "durationSec": 70,
                "citation": "RVO.nl/dei/aanvragen & Verificatieprotocol RED 2026",
                "spokenText": (
                    "Een specialistisch maar belangrijk aandachtspunt geldt bij het DEI+-onderdeel Vergassing van "
                    "reststromen. Daar ben je na de eindvaststelling nog vijf jaar niet van RVO af! Tot vijf jaar "
                    "na de subsidievaststelling moet je elk jaar vóór één mei aantonen dat de installatie nog steeds "
                    "voldoet aan de duurzaamheidseisen uit de regeling. Dat gebeurt via een jaarlijkse "
                    "conformiteitsbeoordelingsverklaring, kortweg CJV, opgesteld door een onafhankelijke verificateur "
                    "volgens het Verificatieprotocol RED."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Post-Vaststelling: Speciale Plichten & Nacalculatie",
                    "subheading": "Waar RVO ook ná het eindrapport nog op controleert",
                    "items": [
                        {"label": "Vergassing van reststromen", "value": "5 jaar CJV-plicht", "note": "Jaarlijks vóór 1 mei onafhankelijke CJV-verklaring via Verificatieprotocol RED", "tone": "warning"},
                        {"label": "Werkelijke kosten", "value": "Nooit hoger dan max.", "note": "Meer uitgegeven? Max. verleend bedrag blijft plafond. Minder uitgegeven? Kort naar rato", "tone": "primary"},
                        {"label": "Betaalde facturen", "value": "Kasstroombewijs", "note": "Niet alleen factuurdatum telt: kosten moeten daadwerkelijk zijn betaald vóór vaststelling", "tone": "error"},
                        {"label": "Bewaartermijn", "value": "10 jaar (AGVV)", "note": "Bewaar alle urenstaten, bankafschriften en contracten minimaal 10 jaar voor EU-audit", "tone": "neutral"}
                    ],
                    "callout": "Laat nooit onbetaalde crediteuren openstaan op het moment dat de vaststellingsperiode afloopt."
                }
            },
            {
                "title": "5. Praktijkcases: Wijzigingsredding & Accountantsvaststelling",
                "durationSec": 80,
                "citation": "RVO.nl/dei/aanvragen",
                "spokenText": (
                    "In onze twee cases zie je hoeveel geld goed beheer oplevert. In casus A valt de penvoerder "
                    "in jaar twee uit. Doordat de adviseur onmiddellijk een formeel verzoek tot penvoerderswijziging "
                    "én nieuwe OIM-stukken indient voordat het nieuwe werk start, blijft ruim één miljoen euro "
                    "overeind. In casus B rekent de accountant bij vierhonderdtwintigduizend euro subsidie eerlijk "
                    "veertigduizend euro pilotbatch-opbrengsten van de kosten af; daardoor volgt zesduizend euro "
                    "slotbetaling zonder enige terugvorderingsboete."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Beheer & Eindvaststelling in Twee Cases",
                    "subheading": "Hoe tijdige actie terugvordering voorkomt",
                    "items": [
                        {"label": "Casus A: Partnerwissel", "value": "€1.050.000 gered", "note": "Vooraf formulier 'Penvoerder wijzigen' + OIM-toets voorkwam €650k schrapping", "tone": "success"},
                        {"label": "Casus B: Nacalculatie", "value": "€384.000 vastgesteld", "note": "(€680k kosten − €40k opbrengst) × 60% = €384k; minus €378k voorschot = +€6k", "tone": "primary"},
                        {"label": "Accountantsdrempel", "value": "≥ €125.000", "note": "Controleverklaring verplicht in Casus B; bij <€125k was bestuursverklaring genoeg", "tone": "warning"},
                        {"label": "Doorlooptijd vaststelling", "value": "13 weken gehaald", "note": "Compleet vaststellingspakket voorkwam verlenging met extra 13 weken", "tone": "neutral"}
                    ],
                    "callout": "Wie alle kostenbewijzen jaarlijks ordent, krijgt binnen 13 weken het laatste 10%-saldo uitgekeerd."
                }
            },
            {
                "title": "6. Compliance-Workflow van Beschikking tot Vaststelling",
                "durationSec": 80,
                "citation": "RVO Subsidiespelregels & Handleiding DEI+ 2026, §7.2",
                "spokenText": (
                    "Borg voor elke DEI+-klant vier vaste beheermomenten. Eén: plan jaarlijkse voortgangsrapportages "
                    "en toets elk kwartaal of wijzigingen gemeld en goedgekeurd moeten worden. Twee: prepareer "
                    "op tijd voor de openbare staatssteunregistratie boven honderdduizend euro en scheid geheime "
                    "techniek van het openbare eindrapport. Drie: bereid vanaf drie maanden voor einddatum de "
                    "bestuurs- of accountantscontroleverklaring voor. Vier: bewaak na indiening de dertien weken "
                    "vaststellingstermijn en eventuele meerjarige CJV-verificatie."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4 Stappen Post-Award Compliance",
                    "subheading": "Van verleningsbeschikking tot onherroepelijke slotuitbetaling",
                    "items": [
                        {"label": "1. Voortgang & Wijzigingen", "value": "Vooraf toestemming", "note": "Jaarrapport + directe melding bij scope-, budget- of penvoerderswissel", "tone": "error"},
                        {"label": "2. Publicatie & Rapport", "value": ">€100k transparantie", "note": "EU-registerplicht borgen; bedrijfsgeheimen buiten openbare samenvatting", "tone": "warning"},
                        {"label": "3. Verklaring & Opbrengsten", "value": "<€125k vs. ≥€125k", "note": "Bestuurs- vs. controleverklaring + nacalculatie betaalde kosten minus baten", "tone": "primary"},
                        {"label": "4. Vaststelling & Nazorg", "value": "13 (+13) weken", "note": "Afronden binnen termijn; 10 jaar dossierbewaarplicht (5 jr CJV bij Vergassing)", "tone": "success"}
                    ],
                    "callout": "Subvention Academy tip: zet 90 dagen vóór projecteinde een vaststellingskick-off met controller en accountant in de agenda."
                }
            }
        ],
        "quiz": [
            {
                "question": "Vanaf welk verleend subsidiebedrag is bij de eindvaststelling van DEI+ verplicht een controleverklaring van een accountant vereist in plaats van een bestuursverklaring?",
                "options": [
                    "Vanaf €25.000",
                    "Vanaf €50.000",
                    "Vanaf €125.000 (tussen €25.000 en €125.000 volstaat een bestuursverklaring)",
                    "Vanaf €1.000.000"
                ],
                "correct": 2,
                "explanation": "Op RVO.nl/dei/aanvragen geldt: tussen €25.000 en €125.000 subsidie volstaat het DEI+ Model bestuursverklaring; bij €125.000 of meer subsidie moet verplicht een controleverklaring van een accountant worden meegestuurd.",
                "citation": "RVO.nl/dei/aanvragen & Handleiding DEI+ 2026"
            },
            {
                "question": "Een penvoerder van een 3-jarig DEI+-consortium wil een belangrijk werkpakket overhevelen naar een nieuwe partner en de projectlooptijd met 9 maanden verlengen, maar doet dit zonder voorafgaande RVO-melding. Wat is het risico?",
                "options": [
                    "Geen risico, achteraf melden bij het eindrapport is altijd genoeg.",
                    "De subsidie wordt automatisch met 10% verhoogd.",
                    "Alleen een waarschuwing zonder financiële gevolgen.",
                    "Geen subsidie voor de gewijzigde onderdelen en in ernstige gevallen zelfs intrekking van de subsidie voor het hele project."
                ],
                "correct": 3,
                "explanation": "RVO schrijft expliciet voor dat belangrijke projectwijzigingen direct gemeld moeten worden en sommige wijzigingen vooraf toestemming vereisen; zonder toestemming riskeert de ondernemer verlies van subsidie voor de gewijzigde onderdelen of het hele project.",
                "citation": "RVO.nl/dei/aanvragen (Als uw project wijzigt)"
            },
            {
                "question": "Wat is de reguliere beoordelingstermijn van RVO voor een volledig verzoek tot eindvaststelling van een DEI+-subsidie?",
                "options": [
                    "2 weken zonder verlenging.",
                    "13 weken, één keer te verlengen met nog eens 13 weken.",
                    "52 weken vast.",
                    "6 maanden zonder verlengingsmogelijkheid."
                ],
                "correct": 1,
                "explanation": "De standaard beoordelingstermijn van een DEI+-vaststellingsaanvraag bedraagt 13 weken, met de mogelijkheid voor RVO om die eenmalig te verlengen met nog eens 13 weken.",
                "citation": "RVO.nl/dei/aanvragen"
            },
            {
                "question": "Vanaf welk steunbedrag valt een individuele DEI+-subsidietoekenning onder de Europese AGVV-publicatieplicht in het openbare staatssteunregister?",
                "options": [
                    "Alleen boven €25 miljoen.",
                    "Boven €100.000 (op grond van art. 9 AGVV transparantieverplichting).",
                    "DEI+-verleningen worden nooit openbaar gemaakt.",
                    "Alleen als de onderneming beursgenoteerd is."
                ],
                "correct": 1,
                "explanation": "Onder de herziene AGVV (art. 9) moeten lidstaten individuele steunverleningen boven €100.000 (o.a. naam begunstigde, bedrag, datum en sector) openbaar publiceren in het Europese staatssteunregister.",
                "citation": "Verordening (EU) nr. 651/2014 (AGVV), art. 9"
            },
            {
                "question": "Welke bijzondere jaarlijkse verplichting geldt ná de eindvaststelling nog tot 5 jaar lang voor het specifieke onderdeel 'DEI+: Vergassing van reststromen'?",
                "options": [
                    "Een verplichte terugbetaling van 20% van de subsidie.",
                    "Elke maand nieuwe offertes indienen.",
                    "Elk jaar vóór 1 mei door een onafhankelijke verificateur een conformiteitsbeoordelingsverklaring (CJV) laten opmaken volgens het Verificatieprotocol RED.",
                    "Er gelden geen verplichtingen na vaststelling."
                ],
                "correct": 2,
                "explanation": "Voor DEI+ Vergassing van reststromen moet de ontvanger tot 5 jaar na vaststelling elk jaar vóór 1 mei aantonen dat de installatie aan de regeling voldoet middels een CJV-rapport conform het Verificatieprotocol RED.",
                "citation": "RVO.nl/dei/aanvragen & Verificatieprotocol RED 2026"
            },
            {
                "question": "Hoe gaat RVO bij de eindvaststelling van een DEI+-project om met onverwachte verkoopopbrengsten of als de werkelijke kosten lager uitvallen dan begroot?",
                "options": [
                    "RVO stelt de definitieve subsidie vast op basis van werkelijk gemaakte en betaalde subsidiabele kosten minus netto-opbrengsten, nooit hoger dan het verleende bedrag; te veel ontvangen voorschot wordt teruggevorderd.",
                    "De klant mag het volledige verleende maximum altijd houden als bonus voor efficiënt werken.",
                    "RVO verdubbelt dan het vaststellingsbedrag.",
                    "Kosten onder de begroting mogen worden aangevuld met normale kantoorkosten."
                ],
                "correct": 0,
                "explanation": "De definitieve hoogte wordt bij eindvaststelling berekend op grond van de werkelijke, aantoonbaar betaalde subsidiabele kosten minus relevante opbrengsten (tot max. het verleende bedrag); eventueel te veel ontvangen voorschot moet worden terugbetaald.",
                "citation": "Handleiding DEI+ 2026, §7 & RVO.nl/dei/aanvragen"
            }
        ],
        "onePager": [
            {"title": "Voortgangsrapportage", "body": "Dien periodieke voortgangsrapportages tijdig in volgens het schema in de beschikking om voorschotten vlot vrij te spelen."},
            {"title": "Wijzigingen Vooraf!", "body": "Meld scope-, budget-, looptijd- of penvoerderswijzigingen altijd vooraf (formulier 'Penvoerder wijzigen') ter voorkoming van intrekking."},
            {"title": "Publicatieplicht >€100k", "body": "Individuele staatssteun boven €100.000 wordt onder AGVV art. 9 openbaar gepubliceerd in het EU-staatssteunregister."},
            {"title": "Kennisdeling & Geheimen", "body": "Lever het `Format Eindrapport` in met een openbaar leesbaar deel (kennisdeling) en bescherm octrooigevoelige details."},
            {"title": "Drempel < €125k", "body": "Bij €25.000–€125.000 subsidie volstaat het RVO Model bestuursverklaring naast vaststellingsformulier en eindrapport."},
            {"title": "Drempel ≥ €125k", "body": "Vanaf €125.000 subsidie is een officiële controleverklaring van een accountant bij de eindvaststelling verplicht."},
            {"title": "Termijn & Nacalculatie", "body": "RVO beslist binnen 13 weken (+1x 13 wkn) op werkelijk betaalde kosten minus opbrengsten; bewaar dossiers 10 jaar."},
            {"title": "5 Jr CJV (Vergassing)", "body": "Alleen bij Vergassing van reststromen geldt nog 5 jaar ná vaststelling vóór 1 mei een verplichte CJV-verificatie (RED)."}
        ]
    },
    {
        "id": 94,
        "code": "Module 94",
        "scheme": "DEI+",
        "track": "TRL-Positionering, Realisatie & Valkuilen",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst / Themabudget",
        "title": "Veelgemaakte Fouten bij DEI+: Innovatiegraad, Vroegtijdig Inkopen & Opschalingsplan",
        "durationSec": 450,
        "durationLabel": "7:30",
        "estManualReadMin": 65,
        "teams": ["Alle teams", "Industrie", "Vastgoed", "Wonen", "Agrarisch", "IT", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Handleiding DEI+ 2026, §1.2, §3.1 & §3.3 (Afwijzingsgronden); RVO Redenen voor Afwijzing Energie-innovatie",
        "legalBasis": "Regeling nationale EZ-, LVVN- en KGG-subsidies § 4.2.10; AGVV art. 6 (Stimulerend effect) & art. 2 lid 18",
        "context": {
            "policyWhy": (
                "Hoewel RVO jaarlijks ruim €260 miljoen via DEI+ verdeelt, sneuvelt een aanzienlijk deel van de "
                "aanvragen op steeds dezelfde drie hoofdoorzaken: vroegtijdig inkopen (start werkzaamheden vóór "
                "indiening), een te magere onderbouwing van de innovatiegraad en een luchtkasteel-opschalingsplan. "
                "Wie deze afwijzingsgronden vóór indiening uit het dossier sloopt, verdubbelt de slagingskans."
            ),
            "clientSignals": [
                "\"Onze inkoper heeft vorige week alvast een getekende opdrachtbevestiging gestuurd om de 9-maanden levertijd te halen, maar we hebben nog niks betaald\" → Kritieke fout! Het aangaan van onomkeerbare verplichtingen is óók zonder aanbetaling al start van werkzaamheden!",
                "\"We zetten wel op een half A4'tje dat onze techniek heel innovatief en uniek is in Nederland\" → RVO wijst dit af! Vergelijk expliciet en met bronnen met de internationale (pilot) of Nederlandse (demo) stand der techniek.",
                "\"In ons projectplan staat dat heel Europa dit systeem wel wil kopen zodra het werkt\" → Te vaag! Zonder onderbouwd opschalingsplan met afzetmarkt, kostenvoordeel voor de koper, netruimte en grondstoffen valt het plan door de mand.",
                "\"Onze bouwplaats moet maandag bouwrijp worden gemaakt, kunnen we dinsdag indienen?\" → Bouwwerkzaamheden op de projectlocatie starten vóór indiening blokkeert eveneens het hele project!",
                "\"We gebruiken het DEI+-project eigenlijk om een standaard gasgestookte ketel te upgraden\" → Afwijzingsgrond: apparatuur die fossiele brandstoffen gebruikt is uitgesloten van DEI+!",
                "\"Na een afwijzing op inhoud bestellen we de installatie meteen maar zonder subsidie\" → Stop en check eerst: kun je de tekortkoming herstellen (Projectidee!) en herindienen vóórdat je onomkeerbaar bestelt?"
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Orderstop & Opschortende Voorwaarde (Redding)",
                    "title": "€2,4 mln industriële indampinstallatie nét op tijd gered van bindende opdrachtbevestiging",
                    "sector": "Industrie / Zuivel",
                    "investment": "€4.000.000 investeringskosten (€1,8M subsidiepotentieel in DEI+ Demonstratie)",
                    "calculation": "Leverancier vroeg getekende order om productieslot vast te leggen → adviseur wijzigt order in reservering/intentieverklaring met expliciete ontbindende voorwaarde + vrijblijvendheid tot ná eLoket-indiening",
                    "outcome": "Stimulerend effect 100% behouden → €1.800.000 DEI+-subsidie toegekend in plaats van onherroepelijke €0-afwijzing."
                },
                {
                    "label": "Casus B — Herstel Afgewezen Aanvraag (Innovatie & Opschaling)",
                    "title": "Herindiening warmtebatterij-pilot na eerdere afwijzing op zwakke benchmark en opschaling",
                    "sector": "Industrie / Energiesysteem (Middelgroot MKB)",
                    "investment": "€1.500.000 pilotkosten (€750.000 gevraagde subsidie)",
                    "calculation": "Afwijzingspunten opgelost: (1) tabel met 6 concurrerende patenten/internationale pilots toegevoegd, (2) 4 klant-LOI's + terugverdientijd van 3,8 jaar bij opschaling en (3) netcongestie-toets",
                    "outcome": "Volledig goedgekeurd bij herindiening in volgende openstelling (alleen mogelijk doordat bestellingen tijdens bezwaar/herstel waren uitgesteld!)."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Valkuil #1",
                    "title": "Vroegtijdig inkopen, aanbetalen of bouwrijp maken vóór indiening",
                    "risk": "Onder 'start van de werkzaamheden' valt elke onomkeerbare bestelling, aanneemovereenkomst zonder opschortende voorwaarde of bouwwerkzaamheid vóór eLoket-indiening. Dat is 100% onherstelbaar.",
                    "recovery": "Voer een keiharde 'Subsidie-Vrijgavecheck' in bij de afdeling Inkoop: géén handtekening zonder akkoord van de subsidieadviseur en eLoket-indienbewijs."
                },
                {
                    "rank": "Valkuil #2",
                    "title": "Innovatiegraad claimen zonder literatuur- en concurrentiebenchmark",
                    "risk": "RVO toetst zelfstandig of een techniek wereldwijd (pilot) of in Nederland (demo) al bestaat. Wie beweert 'uniek te zijn' zonder technische knelpunten en alternatieven te benoemen, wordt afgewezen.",
                    "recovery": "Maak in hoofdstuk 2 van het Projectplan een vergelijkingstabel tegen minimaal 3–5 bestaande internationale/NL technologieën met concrete KPI's (rendement, CAPEX, temperatuur, levensduur)."
                },
                {
                    "rank": "Valkuil #3",
                    "title": "Zwak opschalingsplan zonder eindgebruiker, netcongestie of economie",
                    "risk": "Technisch prachtige innovaties sneuvelen omdat het onduidelijk blijft wie ze na het project gaat kopen, waarom dat commercieel rendabel is en hoe opschaling past binnen milieu- en netgrenzen.",
                    "recovery": "Lever concrete bewijsstukken mee: marktaantallen, kostprijsreductie bij serieproductie, getekende klant-intentieverklaringen (LOI's) en netcongestie-strategie."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 — Inkoopblokkade & Stimulerend Effect Audit",
                    "detail": "Laat directie en Inkoop vóór dossierstart schriftelijk bevestigen dat geen onomkeerbare orders of bouwwerkzaamheden worden aangegaan vóór eLoket-ontvangst."
                },
                {
                    "step": "Stap 2 — Benchmark-Matrix voor Innovatiegraad",
                    "detail": "Bouw een kwantitatieve vergelijkingstabel met recente patenten, vooronderzoeken en marktstandaarden (internationaal voor pilot, NL voor demo)."
                },
                {
                    "step": "Stap 3 — Commercieel & Fysiek Opschalingsbewijs",
                    "detail": "Onderbouw marktuitrol in jaar 4–10 met klant-TVT, productiecapaciteit, leveringsketen grondstoffen, milieueffecten, netcapaciteit en 2–4 ondertekende LOI's."
                },
                {
                    "step": "Stap 4 — Red-Team Review & Projectidee-Toets",
                    "detail": "Laat het concept vóór indiening kritisch doorlezen op RVO's afwijzingsgronden (inclusief thema-uitsluitingen en OIM) en gebruik vooraf het RVO Projectidee."
                }
            ],
            "nlBestPractice": (
                "Implementeer bij elke vaste DEI+-klant een één-regelige clausule voor hun Inkoopafdeling: "
                "'Geen enkele orderbevestiging boven €5.000 of opdrachtverstrekking voor verduurzaming wordt getekend "
                "zonder verplichte 48-uurs subsidiecheck vooraf'."
            ),
            "stackingLinks": [
                {"label": "Check live budgetten & de waarde van het RVO Projectidee", "relation": "Combineren", "targetModuleId": 90},
                {"label": "Twijfel over innovatiegraad? Check of VEKI of MIT R&D beter past", "relation": "Alternatief", "targetModuleId": 91},
                {"label": "Zorg dat ook de 10-jaars CO₂-berekening bij het opschalingsplan klopt", "relation": "Combineren", "targetModuleId": 88}
            ]
        },
        "scenes": [
            {
                "title": "1. Fout #1: Vroegtijdig Inkopen & De Inkoopval",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §3.1 & RVO Afwijzingsgronden",
                "spokenText": (
                    "De absolute nummer-één reden waarom tonnen aan DEI+-subsidie worden afgewezen, is te vroeg "
                    "inkopen. Ondernemers denken vaak: we hebben nog niets betaald of de machine staat er nog niet, "
                    "dus we zijn nog niet gestart. Mis! RVO definieert 'start van de werkzaamheden' als het starten "
                    "met bouwwerkzaamheden óf het aangaan van bestellingen of verplichtingen die je niet eenzijdig "
                    "kosteloos ongedaan kunt maken. Eén getekende opdrachtbevestiging vóór eLoket-indiening is "
                    "voor altijd dodelijk."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Startverbod: Wat Telt als 'Start Werkzaamheden'?",
                    "subheading": "Wat wél mag vóór indiening en wat onherroepelijk tot 100% afwijzing leidt",
                    "items": [
                        {"label": "Getekende offerte / order", "value": "FATAAL!", "note": "Ook zonder aanbetaling of levering is het stimulerend effect verbroken", "tone": "error"},
                        {"label": "Start bouwwerkzaamheden", "value": "FATAAL!", "note": "Grondwerk, fundering of installatiewerk vóór indieningsdatum = afwijzing", "tone": "error"},
                        {"label": "Vrijblijvende richtofferte", "value": "Toegestaan", "note": "Vraag gerust offertes en voorbereidende haalbaarheidsstudies op", "tone": "success"},
                        {"label": "Ontbindende voorwaarde", "value": "Strikt toetsen", "note": "Alleen geldig als opdracht vrijblijvend blijft of volledig terugdraaibaar is", "tone": "warning"}
                    ],
                    "callout": "Let op: ook als een zusterbedrijf of partner al vast bestelt voor het project, besmet dat de hele aanvraag!"
                }
            },
            {
                "title": "2. Fout #2: Te Zwakke Innovatiegraad & Stand der Techniek",
                "durationSec": 75,
                "citation": "RVO.nl/dei/energie-en-klimaatinnovaties & Handleiding §3.2",
                "spokenText": (
                    "De tweede grote afwijzer is onvoldoende innovatiegraad. Adviseurs schrijven soms lyrisch dat een "
                    "oplossing 'zeer vernieuwend' is, zonder te vergelijken met de nieuwste technologieën op de markt. "
                    "RVO eist keihard bewijs: bij een pilot moet je aantonen welke technische knelpunten wereldwijd "
                    "nog niet zijn opgelost en wat eerder vooronderzoek opleverde. Bij een demonstratie moet je "
                    "bewijzen dat deze techniek nog niet op praktijkschaal in Nederland draait."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Zo Bewijs je de Innovatiegraad waterdicht",
                    "subheading": "Internationaal (Pilot) vs. Nederlands (Demonstratie) referentiekader",
                    "items": [
                        {"label": "Benchmarktabel (3–5 concurrenten)", "value": "Verplicht opnemen", "note": "Vergelijk rendement, kosten, schaal en levensduur met bestaande alternatieven", "tone": "primary"},
                        {"label": "Eerder vooronderzoek", "value": "Resultaten delen", "note": "Toon opzet en uitkomsten van labtests, octrooionderzoek of MIT-haalbaarheid", "tone": "success"},
                        {"label": "Technische risico's (Pilot)", "value": "Concreet maken", "note": "Benoem exacte fysische/chemische knelpunten en faalmodi in werkpakketten", "tone": "warning"},
                        {"label": "Standaardisatie-val", "value": "Check VEKI", "note": "Is het slechts 'groter of iets zuiniger' van bekende techniek? Schakel naar VEKI!", "tone": "error"}
                    ],
                    "callout": "RVO-beoordelaars zijn zelf technisch specialisten: ze kennen de internationale literatuur en lopende installaties."
                }
            },
            {
                "title": "3. Fout #3: Het Luchtkasteel-Opschalingsplan",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §2.7, §3.2 & §6",
                "spokenText": (
                    "De derde hoofdoorzaak van afwijzing zit in het opschalingsplan voor de periode na het project. "
                    "Een prachtig technisch verhaal faalt als het economisch perspectief van toekomstige kopers "
                    "ontbreekt, als schaarse grondstoffen niet beschikbaar blijken, als er geen rekening is gehouden "
                    "met lokale netcongestie of als een machinebouwer bij Thema twee punt één vergeet dat een "
                    "demonstratie de energiebesparing binnen het eigen bedrijf moet realiseren."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Wat Maakt een Opschalingsplan Sterk vs. Zwak?",
                    "subheading": "Vier kritieke toetspunten uit RVO-afwijzingsbrieven",
                    "items": [
                        {"label": "Zonder koper-businesscase", "value": "Afwijzingsgrond", "note": "Toon aan dat de techniek na pilot/demo een acceptabele TVT voor klanten bereikt", "tone": "error"},
                        {"label": "Zonder marktcommitment", "value": "Zwak dossier", "note": "Voeg 2–4 getekende intentieverklaringen (LOI's) van vervolgafnemers bij", "tone": "warning"},
                        {"label": "Met grondstof- & netcheck", "value": "Hoge kwaliteit", "note": "Adresseer lithium/biomassa-beschikbaarheid, natuurimpact én elektriciteitsnet", "tone": "success"},
                        {"label": "Met productiepad jaar 4–10", "value": "Overtuigend", "note": "Laat zien wie gaat bouwen, servicen en financieren bij opschaling", "tone": "primary"}
                    ],
                    "callout": "Een afwijzing door te zwak opschalingsplan betekent vaak dat er te weinig commerciële realiteit in het plan zat."
                }
            },
            {
                "title": "4. Verborgen Uitsluitingen & Formele Blunders",
                "durationSec": 75,
                "citation": "Handleiding DEI+ 2026, §1.2 & §3.3",
                "spokenText": (
                    "Naast de grote drie zie je in de praktijk nog vier slordigheidsfouten terugkeren. Nummer één: "
                    "toch een fossiele installatie of aardgastoepassing verbeteren, terwijl DEI+ elke toename of "
                    "verlenging van fossiel verbruik uitsluit. Nummer twee: vergeten dat je bij Thema twee punt één "
                    "als machinebouwer een eindgebruiker nodig hebt voor demonstraties. Nummer drie: het project "
                    "indienen op een moment dat één partner in moeilijkheden verkeert. Nummer vier: een "
                    "onvolledig organogram of ontbrekende handtekening."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "4 Verborgen Afwijzingsgronden om te Checken",
                    "subheading": "Kleine missers met een directe formele of inhoudelijke afwijzing als gevolg",
                    "items": [
                        {"label": "Fossiele koppeling", "value": "Uitgesloten", "note": "Verbeteren van fossiele apparatuur of capaciteitsuitbreiding op aardgas mag niet", "tone": "error"},
                        {"label": "Verkeerd loket / thema", "value": "Geen herstel", "note": "Bijv. glastuinbouw, standaard mobiliteit of infra indienen buiten uitzondering", "tone": "error"},
                        {"label": "OIM of foute MKB-status", "value": "Groepsfout", "note": "Moeder/investeerder vergeten mee te tellen in OIM- of MKB-berekening", "tone": "warning"},
                        {"label": "Kwaliteit onvoldoende", "value": "Geen 2e kans in rij", "note": "Bij inhoudelijke afwijzing verlies je plek; orders wel aanhouden voor herindiening!", "tone": "neutral"}
                    ],
                    "callout": "Bij inhoudelijke afwijzing op innovatie of opschaling: stuur niet blind bezwaar, maar check direct of herindienen met Projectidee sneller en beter is!"
                }
            },
            {
                "title": "5. Praktijkcases: Gerede Orderstop & Hersteld Dossier",
                "durationSec": 75,
                "citation": "Adviespraktijk DEI+ 2026",
                "spokenText": (
                    "Kijk hoe deze inzichten in twee cases miljoenen hebben gered. In casus A wilde een zuivelbedrijf "
                    "door lange levertijden vast een bindende order van vier miljoen tekenen vóór indiening. Onze "
                    "adviseur greep in en zette die om in een vrijblijvende reservering met ontbindende voorwaarde, "
                    "wat één komma acht miljoen subsidie veiligstelde. In casus B draaiden we een afgewezen "
                    "warmtebatterij-pilot om door zes concurrerende patenten, vier klant-LOI's en een netcongestieparagraaf "
                    "toe te voegen."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Redding & Herstel in Twee Praktijkcases",
                    "subheading": "Waarom preventie én scherp herstel tonnen verschil maken",
                    "items": [
                        {"label": "Casus A: Inkoop-interventie", "value": "€1.800.000 gered", "note": "Order omgezet in vrijblijvende reservering vóór eLoket-verzending", "tone": "success"},
                        {"label": "Casus B: Benchmark-fix", "value": "6 patenten + 4 LOI's", "note": "Afgewezen pilot hersteld met internationale state-of-the-art en klant-TVT 3,8 jr", "tone": "primary"},
                        {"label": "Waarom Casus B kon", "value": "Geen order geplaatst!", "note": "Doordat klant tijdens afwijzing niet bestelde, bleef herindiening toegestaan", "tone": "success"},
                        {"label": "Doorlooptijd herstel", "value": "+ Projectidee 3 wkn", "note": "Afwijzingsgronden één-op-één getoetst met RVO vóór tweede indiening", "tone": "neutral"}
                    ],
                    "callout": "Wordt een aanvraag onverhoopt afgewezen? Waarschuw de klant meteen: nog steeds NIET bestellen als je wilt herindienen!"
                }
            },
            {
                "title": "6. Eindcheck: De 4-Stappen Pre-Flight Audit",
                "durationSec": 75,
                "citation": "RVO.nl/dei/aanvragen & Red-Team Checklist 2026",
                "spokenText": (
                    "Voer vóór elke verzending in eLoket onze vierstaps pre-flight audit uit als een strenge "
                    "RVO-beoordelaar. Stap één: controleer schriftelijk bij de afdeling Inkoop dat er nog géén "
                    "enkele onomkeerbare verplichting of bouwactiviteit ligt. Stap twee: toets de benchmarktabel "
                    "op echte internationale of Nederlandse nieuwheid. Stap drie: check of het opschalingsplan "
                    "keiharde klant-economie, LOI's en netcongestie bevat. Stap vier: draai de Red-Team review "
                    "op OIM, uitsluitingen en machtigingen."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "De 4-Stappen Pre-Flight Audit vóór Indienen",
                    "subheading": "Laatste poortcontrole tegen de top-afwijzingsgronden in DEI+",
                    "items": [
                        {"label": "1. Inkoopaudit", "value": "0 verplichtingen", "note": "Schriftelijke bevestiging van directie & Inkoop dat niets is getekend/gestart", "tone": "error"},
                        {"label": "2. Innovatiebenchmark", "value": "3–5 referenties", "note": "Kwantitatieve vergelijking met internationale (pilot) of NL (demo) standaard", "tone": "primary"},
                        {"label": "3. Opschalingsbewijs", "value": "LOI's + TVT + Net", "note": "Commerciële uitrol jaar 4–10 incl. grondstoffen, natuur en netcongestie", "tone": "success"},
                        {"label": "4. Red-Team eindcheck", "value": "OIM & Uitsluitingen", "note": "Check 100% op thema-uitsluitingen (§1.2), OIM-stukken en machtigingsnamen", "tone": "warning"}
                    ],
                    "callout": "Met een schone pre-flight audit wordt jouw DEI+-aanvraag een van de topdossiers in de wachtrij."
                }
            }
        ],
        "quiz": [
            {
                "question": "Een bedrijf wil vóór de DEI+-indiening alvast een machine bestellen zonder aanbetaling en zonder levering dit jaar, omdat de levertijd 11 maanden is. Mag dit zonder gevolgen voor DEI+?",
                "options": [
                    "Ja, zolang er maar nog geen euro is betaald.",
                    "Alleen bij demonstratieprojecten is vooraf bestellen toegestaan.",
                    "Ja, mits de machine uit het buitenland komt.",
                    "Nee, het aangaan van onomkeerbare bestellingen of verplichtingen vóór indiening geldt als 'start van de werkzaamheden' en leidt tot volledige afwijzing."
                ],
                "correct": 3,
                "explanation": "Onder 'start van de werkzaamheden' valt niet alleen de feitelijke bouw of betaling, maar elk aangaan van een bestelling of contractuele verplichting die het project onomkeerbaar maakt vóór indiening bij RVO.",
                "citation": "Handleiding DEI+ 2026, §3.1 & AGVV art. 6"
            },
            {
                "question": "Een DEI+-pilotproject is afgewezen omdat RVO de innovatiegraad onvoldoende onderbouwd vond. De ondernemer heeft nog niets besteld en wil 4 maanden later opnieuw indienen. Wat moet hij doen om nu wél te slagen?",
                "options": [
                    "Een grondige technische benchmark met literatuur, patenten en internationale state-of-the-art toevoegen (plus RVO Projectidee vooraf), en bestellingen blijven uitstellen tot ná herindiening.",
                    "Exact hetzelfde bestand nogmaals uploaden in de hoop op een andere beoordelaar.",
                    "De installatie nu vast kopen zodat hij kan bewijzen dat het werkt.",
                    "Het projectplan halveren naar twee pagina's."
                ],
                "correct": 0,
                "explanation": "Herindiening is mogelijk zolang geen onomkeerbare verplichtingen zijn aangegaan! Door de afwijzingsgronden puntsgewijs op te lossen met een diepe benchmark en RVO Projectidee-toets wordt een afgewezen dossier vaak alsnog kansrijk.",
                "citation": "Handleiding DEI+ 2026, §3.2 & §5"
            },
            {
                "question": "Waarop kijkt RVO het meest kritisch bij het beoordelen van het opschalingsplan van een DEI+-aanvraag?",
                "options": [
                    "Alleen het aantal kleurengrafieken in het Word-document.",
                    "Of het economisch perspectief voor toekomstige afnemers, de beschikbaarheid van grondstoffen/netcapaciteit, milieueffecten en concrete marktaantallen (incl. LOI's) realistisch zijn onderbouwd.",
                    "Of het logo van het adviesbureau op elke pagina staat.",
                    "Of de onderneming al vóór het project 100% van de markt in handen heeft."
                ],
                "correct": 1,
                "explanation": "RVO toetst op geloofwaardigheid: de technologie moet technisch én economisch kansrijk zijn voor opschaling in de markt, ondersteund met realiteitschecks voor afnemers, grondstoffen, milieu en netcongestie.",
                "citation": "Handleiding DEI+ 2026, §3.2 & §6"
            },
            {
                "question": "Waarom wordt een aanvraag voor het vervangen van een oude aardgasketel door een 15% zuinigere aardgas-condensatieketel in DEI+ altijd afgewezen?",
                "options": [
                    "Omdat aardgasketels alleen via MIT Haalbaarheid lopen.",
                    "Omdat 15% zuiniger te weinig is; vanaf 16% mag aardgas wel.",
                    "Omdat DEI+ investeringen en apparatuur die gebruikmaken van fossiele brandstoffen (zoals aardgas) expliciet uitsluit.",
                    "Omdat ketels niet in Nederland worden geproduceerd."
                ],
                "correct": 2,
                "explanation": "De Handleiding DEI+ 2026 sluit projecten uit die investeren in apparatuur, machines of installaties die fossiele brandstoffen gebruiken (inclusief aardgas) of het verbeteren van bestaande fossiele installaties.",
                "citation": "RVO.nl/dei/energie-en-klimaatinnovaties & Handleiding §1.2"
            },
            {
                "question": "Wat is de beste contractvorm als een machineleverancier een handtekening eist om productieruimte vrij te houden terwijl de DEI+-aanvraag nog wordt afgerond?",
                "options": [
                    "Gewoon tekenen en de datum later met typex aanpassen.",
                    "De opdracht door een zuster-BV laten tekenen en doorfactureren.",
                    "Alvast 10% voorschot overmaken onder een andere omschrijving.",
                    "Een vrijblijvende reserverings-/intentieverklaring of een overeenkomst die aantoonbaar geen onomkeerbare aankoopverplichting vormt tot ná de datum van DEI+-indiening (met ontbindende/opschortende voorwaarde)."
                ],
                "correct": 3,
                "explanation": "Alleen een vrijblijvende offerte/reservering of volledig omkeerbare optie zonder financiële of juridische koopplicht vóór indiening tast het stimulerend effect niet aan (via een zuster-BV bestellen geldt wél als projectstart!).",
                "citation": "Handleiding DEI+ 2026, §3.1 & Adviespraktijk"
            },
            {
                "question": "Hoe voorkom je dat een goede pilot- of demo-aanvraag alsnog strandt op 'onvoldoende vernieuwend' terwijl je eigenlijk op een hoger TRL zit?",
                "options": [
                    "Door vooraf eerlijk te toetsen tegen de internationale (pilot) en Nederlandse (demo) stand der techniek; blijkt de techniek in NL al bewezen, schakel dan tijdig over naar VEKI of EIA.",
                    "Door in het projectplan niet te vermelden dat de machine al in het buitenland staat.",
                    "Door alle internationale concurrenten uit de literatuurlijst te wissen.",
                    "Door het subsidiebedrag naar €100.000 te verlagen."
                ],
                "correct": 0,
                "explanation": "Eerlijke toetsing vooraf (eventueel via een RVO Projectidee) voorkomt afwijzing na maanden wachten en laat de ondernemer tijdig naar het juiste instrument (VEKI / EIA / MIA) schakelen.",
                "citation": "RVO.nl/dei & RVO.nl/veki"
            }
        ],
        "onePager": [
            {"title": "Fout #1: Te Vroeg Inkopen", "body": "Elke onomkeerbare opdracht, aanbetaling of bouwwerkzaamheid vóór eLoket-indiening verbreekt het stimulerend effect (100% afwijzing)."},
            {"title": "Inkoopblokkade Instellen", "body": "Werk uitsluitend met vrijblijvende richtoffertes of volledig kosteloos terugdraaibare opties tot na het indieningsbewijs."},
            {"title": "Fout #2: Zwakke Innovatie", "body": "Onderbouw met harde data, patenten en vooronderzoek het verschil met internationale (pilot) of NL (demo) techniek."},
            {"title": "Fout #3: Luchtkasteel-Schaal", "body": "Vermijd vage marktpercentages: bewijs jaar-4–10 uitrol met klant-TVT, LOI's, productiecapaciteit en leveranciersketen."},
            {"title": "Grondstof & Netcongestie", "body": "Toon in je opschalingsplan hoe de uitrol rekening houdt met kritieke grondstoffen, natuurimpact en netruimte."},
            {"title": "Fossiele Uitsluiting", "body": "Verbetering of uitbreiding van apparatuur op fossiele brandstoffen (inclusief aardgas) en WKK is uitgesloten in DEI+."},
            {"title": "Herstel na Afwijzing", "body": "Bestel bij een inhoudelijke afwijzing niet direct: schaaf via een RVO Projectidee bij en dien alsnog opnieuw in!"},
            {"title": "Pre-Flight Audit", "body": "Voer 48 uur vóór verzending altijd een finale check uit op Inkoopstop, benchmarktabel, opschalingsbewijs en OIM."}
        ]
    }
])

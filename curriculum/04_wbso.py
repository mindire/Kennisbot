"""Subvention Academy Curriculum Pack 4: WBSO (Modules 49..66)."""

MODULES = []

MODULES.extend([
    {
        "id": 49,
        "code": "Module 49",
        "scheme": "WBSO",
        "track": "Fiscale Schijven & S&O-Kwalificatie",
        "level": "Basis",
        "schemeType": "Fiscaal",
        "allocationType": "Verplichte aanvraag VOORAF",
        "title": "WBSO 2026 Basis: Budget €1.817 mln (2027: €1.959 mln), 36%/50% 1e Schijf (€391.020) & 16% 2e Schijf",
        "durationSec": 420,
        "durationLabel": "7:00",
        "estManualReadMin": 50,
        "teams": ["Alle teams", "IT", "Industrie", "Agrarisch", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Handleiding WBSO 2026 & Kamerbrief Belastingplan 2027 (RVO.nl)",
        "legalBasis": "Wet vermindering afdracht loonbelasting en premie voor de volksverzekeringen (WVA), art. 21–27",
        "context": {
            "policyWhy": (
                "De Wet Bevordering Speur- en Ontwikkelingswerk (WBSO) is het fundament van het Nederlandse R&D-beleid "
                "met een beschikbaar budget van €1.817 miljoen in 2026 en €1.959 miljoen in 2027. Omdat onderzoek en "
                "ontwikkeling hoge aanloopkosten kennen vóórdat een product omzet genereert, verlaagt de overheid via de "
                "loonheffing direct de loon- en ontwikkelkosten van innovatieve bedrijven en opent zij bovendien de toegang "
                "tot de 9% Innovatiebox."
            ),
            "clientSignals": [
                "\"Onze engineers werken intern aan een nieuwe machine of eigen softwareplatform\" → Direct toetsen op technisch nieuwe ontwikkeling en WBSO vóór startdatum indienen.",
                "\"We betalen toch maar weinig loonheffing dit jaar\" → Check de totale loonheffing van alle werknemers binnen de inhoudingsplichtige entiteit; de aftrek wordt verrekend met de gehele loonheffing.",
                "\"Hoeveel levert die WBSO eigenlijk netto op?\" → Reken de S&O-grondslag uit: 36% (starters 50%) tot €391.020 en 16% daarboven.",
                "\"We gebruiken de WBSO voor het eerst, welk uurloon geldt dan?\" → In het eerste jaar zonder historie van twee jaar terug (t-2) geldt het forfaitaire S&O-uurloon van €29 (2027: €33).",
                "\"We ontwikkelen pas in Q3, dus we vragen later wel met terugwerkende kracht aan\" → Direct ingrijpen: WBSO kent géén terugwerkende kracht; uren vóór ingangsdatum zijn definitief verloren.",
                "\"Onze loonkosten zijn veel hoger dan €29 per uur\" → Leg uit dat vanaf jaar drie het gemiddelde werkelijke S&O-uurloon van twee jaar eerder (t-2) wordt toegepast."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Regulier maakbedrijf (boven schijfgrens)",
                    "title": "Speciaalmachinebouwer met eigen S&O-uurloonhistorie (2024 → 2026)",
                    "sector": "Industrie / Machinebouw (reguliere aanvrager)",
                    "investment": "6.500 S&O-uren × €48 gemiddeld t-2 uurloon (€312.000) + €140.000 goedgekeurde werkelijke K&U = €452.000 grondslag",
                    "calculation": "1e schijf: 36% × €391.020 = €140.767 + 2e schijf: 16% × (€452.000 − €391.020 = €60.980) = €9.757",
                    "outcome": "€150.524 directe vermindering op de afdracht loonheffingen over 2026 (effectief 33,3% van de totale S&O-grondslag)."
                },
                {
                    "label": "Casus B — Eerstejaars softwarebedrijf (forfaitair tarief)",
                    "title": "MKB-SaaS-bouwer in eerste WBSO-jaar met forfaitair uurloon €29",
                    "sector": "IT / Softwareontwikkeling (geen starter meer)",
                    "investment": "3.200 S&O-uren × €29 (€92.800) + forfait K&U (1.800 × €10 + 1.400 × €4 = €23.600) = €116.400 grondslag",
                    "calculation": "Volledig in 1e schijf (≤ €391.020): 36% × €116.400",
                    "outcome": "€41.904 directe loonheffingskorting in 2026 (~€13,10 netto kasvoordeel per gerealiseerd S&O-uur)."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Aannemen dat de WBSO een cash-subsidie achteraf is",
                    "risk": "Ondernemers starten alvast met bouwen en melden zich pas na het kwartaal; alle reeds gewerkte uren zijn wettelijk uitgesloten.",
                    "recovery": "Leg direct bij het intakegesprek de strikte vooraf-eis uit en dien voor de resterende maanden zo snel mogelijk vóór de maandgrens in."
                },
                {
                    "rank": "#2",
                    "title": "Onvoldoende loonheffing in de aanvraag-BV (DGA-structuur)",
                    "risk": "Een holding of R&D-BV met weinig verloonde uren kan een toegekende S&O-verklaring niet volledig verrekenen als de totale loonheffing te laag is.",
                    "recovery": "Check vóóraf de loonsomstaat en gebruikelijk-loonregeling of verplaats S&O-uren tijdig naar de werkmaatschappij waar het personeel op de loonlijst staat."
                },
                {
                    "rank": "#3",
                    "title": "Verkeerd uurloon begroten in de cashflowprognose",
                    "risk": "Adviseurs rekenen per ongeluk met het werkelijke huidige uurtarief van €65 in plaats van het RVO-uurloon (€29 forfait of t-2 gemiddelde).",
                    "recovery": "Vraag altijd eerst het officiële S&O-uurloon uit de RVO-beschikking of controleer of de onderneming twee jaar geleden WBSO benutte."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. S&O-potentieel & entiteit checken", "detail": "Controleer welke BV inhoudingsplichtig is voor de S&O-medewerkers, hoeveel loonheffing wordt afgedragen en of het starterstarief (50%) geldt."},
                {"step": "2. Grondslag & uurloon doorrekenen", "detail": "Bepaal het RVO-uurloon (€29 in 2026 bij gebrek aan t-2 historie, anders historisch t-2 uurloon) en kies tussen forfait (€10/€4) of werkelijke K&U."},
                {"step": "3. Technische projecten tijdig indienen", "detail": "Verzamel de technische knelpunten en dien uiterlijk op de laatste dag van de maand vóór aanvang (of 20 december voor 1 januari) in via eH3."},
                {"step": "4. Loonadministratie & mededeling borgen", "detail": "Verwerk de S&O-verklaring in het salarispakket per tijdvak, monitor de 10-werkdagen urenregistratie en stuur aan op 31 maart realisatie."}
            ],
            "nlBestPractice": (
                "Koppel bij het eerste WBSO-advies direct de salarisadministrateur aan het dossier, zodat de maandelijkse "
                "afdrachtvermindering automatisch doorloopt en de loonheffingsruimte over alle tijdvakken van het kalenderjaar "
                "optimaal wordt benut."
            ),
            "stackingLinks": [
                {"label": "Check recht op 50% starterstarief of ZZP S&O-aftrek", "relation": "Vervolgstap", "targetModuleId": 50},
                {"label": "Leer de strikte maandgrens en 20-decemberdeadline", "relation": "Vervolgstap", "targetModuleId": 58},
                {"label": "Combineer WBSO-uren met MIT R&D-samenwerking", "relation": "Combineren", "targetModuleId": 113}
            ]
        },
        "scenes": [
            {
                "title": "1. Macrobeeld 2026–2027: Nederlands Grootste Innovatie-instrument",
                "durationSec": 65,
                "citation": "RVO.nl/wbso; Kamerbrief Belastingplan 2027",
                "spokenText": (
                    "Welkom bij Module 49 over de basis van de WBSO in 2026. De Wet Bevordering Speur- en Ontwikkelingswerk "
                    "is met een budget van achttienhonderdzeventien miljoen euro in 2026 en negentienhonderdnegenenvijftig miljoen "
                    "euro in 2027 veruit het grootste Nederlandse innovatie-instrument. Ruim twintigduizend bedrijven benutten deze "
                    "fiscale regeling jaarlijks om hun interne ontwikkelingskosten direct te verlagen via een korting op de af te "
                    "dragen loonheffing."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "WBSO 2026–2027 in Kerncijfers",
                    "subheading": "Generieke fiscale loonheffingskorting voor eigen S&O-werkzaamheden",
                    "items": [
                        {"label": "Budget 2026", "value": "€1.817 mln", "note": "Circa 20.000 Nederlandse S&O-bedrijven", "tone": "primary"},
                        {"label": "Budget 2027", "value": "€1.959 mln", "note": "Plus €142 mln o.a. hogere schijfgrens", "tone": "success"},
                        {"label": "Rechtsvorm", "value": "Fiscaal (WVA)", "note": "Directe korting in aangifte loonheffingen", "tone": "neutral"},
                        {"label": "Aanvraagmoment", "value": "Strikt vooraf", "note": "Uitsluitend toekomstige S&O-werkzaamheden", "tone": "warning"}
                    ],
                    "callout": "WBSO is een open-loket regeling zonder budgetplafond per bedrijf: elk kwalificerend project krijgt beschikking."
                }
            },
            {
                "title": "2. De Schijven 2026 & Hoe de S&O-Grondslag Ontstaat",
                "durationSec": 75,
                "citation": "Art. 23 WVA; Handleiding WBSO 2026 §1.5",
                "spokenText": (
                    "Hoe rekent RVO het voordeel uit? Eerst bepaal je de S&O-grondslag. Die bestaat uit het aantal S&O-uren "
                    "maal het vastgestelde S&O-uurloon, plus de kosten en uitgaven via het forfait of werkelijke bedragen. "
                    "Over de eerste driehonderdeenennegentigduizend twintig euro aan grondslag in 2026 geldt een tarief van "
                    "zesendertig procent — en voor starters zelfs vijftig procent. Boven die schijfgrens zakt het tarief naar "
                    "zestien procent."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Schijventabel & Grondslagopbouw 2026",
                    "subheading": "S&O-grondslag = (S&O-uren × S&O-uurloon) + Kosten & Uitgaven",
                    "items": [
                        {"label": "1e Schijf Regulier", "value": "36% tot €391.020", "note": "Maximaal €140.767 voordeel binnen 1e schijf", "tone": "primary"},
                        {"label": "1e Schijf Starters", "value": "50% tot €391.020", "note": "Maximaal €195.510 voordeel (max. 3 kalenderjaren)", "tone": "success"},
                        {"label": "2e Schijf (> €391.020)", "value": "16% onbegrensd", "note": "Geldt zowel voor regulier als starters", "tone": "neutral"},
                        {"label": "S&O-uurloon 2026", "value": "€29 of t-2 loon", "note": "€29 forfait bij ontbreken WBSO in 2024; in 2027 €33", "tone": "warning"}
                    ],
                    "callout": "In 2027 stijgt de 1e schijfgrens naar €401.187 en het forfaitaire uurloon van €29 naar €33."
                }
            },
            {
                "title": "3. Klantsignalen Herkennen in het Eerste Adviesgesprek",
                "durationSec": 70,
                "citation": "Subvention Praktijkintake WBSO",
                "spokenText": (
                    "In gesprekken noemen ondernemers zelden het woord WBSO, maar geven ze wel duidelijke signalen af. "
                    "Zodra een klant vertelt dat eigen ontwikkelaars worstelen met een nieuw algoritme, een prototype machine "
                    "of een afwijkend productieproces, moet bij jou direct de WBSO-bel rinkelen. Let scherp op misverstanden "
                    "over de loonheffingsruimte, het verschil tussen uurloon op de loonstrook en het RVO-tarief, en de harde "
                    "vooraf-regel."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Top-4 Klantsignalen bij de WBSO-Intake",
                    "subheading": "Signalen die direct om een snelle WBSO-check vóór de maandgrens vragen",
                    "items": [
                        {"label": "\"Eigen team bouwt nieuw systeem\"", "value": "Direct toetsen", "note": "Alleen eigen uren van loonlijstpersoneel kwalificeren", "tone": "success"},
                        {"label": "\"We starten volgende week al\"", "value": "Spoed vóór maandgrens", "note": "Indienen vóór laatste dag van de maand (20 dec voor 1 jan)", "tone": "warning"},
                        {"label": "\"Vorige kwartaal al ontwikkeld\"", "value": "Niet claimbaar", "note": "Terugwerkende kracht is wettelijk uitgesloten", "tone": "danger"},
                        {"label": "\"We zijn een pas opgerichte BV\"", "value": "Check 50%-status", "note": "Controleer 5-jaarshistorie op recht op starterstarief", "tone": "primary"}
                    ],
                    "callout": "Vraag altijd door: wie staat waar op de loonlijst, en wanneer beginnen de échte programmeer- of bouwuren?"
                }
            },
            {
                "title": "4. Doorrekenen van Twee Praktijkcases",
                "durationSec": 75,
                "citation": "RVO Rekenregels WBSO 2026",
                "spokenText": (
                    "Laten we twee realistische rekenvoorbeelden naast elkaar zetten. Neem een reguliere machinebouwer met "
                    "vijfenzestighonderd S&O-uren tegen achtenveertig euro historisch uurloon en honderdveertigduizend euro "
                    "werkelijke kosten: samen vierhonderdtweeënvijftigduizend euro grondslag. Zesendertig procent over de eerste "
                    "schijf plus zestien procent over het restant geeft ruim honderdvijftigduizend euro loonheffingskorting. "
                    "Een eerstejaars SaaS-bouwer met tweeëndertighonderd uur tegen negenentwintig euro plus forfaitaire kosten "
                    "pakt bijna tweeënveertigduizend euro."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekenmodel: Regulier Boven Schijf vs. Eerstejaars Forfait",
                    "subheading": "Vergelijking netto afdrachtvermindering loonheffingen in 2026",
                    "items": [
                        {"label": "Machinebouw (6.500 u × €48 + €140k K&U)", "value": "€452.000 grondslag", "note": "36% × €391.020 + 16% × €60.980", "tone": "primary"},
                        {"label": "Netto WBSO-voordeel Machinebouw", "value": "€150.524", "note": "Directe korting op afdracht loonheffing", "tone": "success"},
                        {"label": "SaaS 1e jaar (3.200 u × €29 + €23,6k forfait)", "value": "€116.400 grondslag", "note": "Volledig binnen de 36% 1e schijf", "tone": "neutral"},
                        {"label": "Netto WBSO-voordeel SaaS-bouwer", "value": "€41.904", "note": "Zonder aparte kosten-en-uitgavenadministratie", "tone": "success"}
                    ],
                    "callout": "De WBSO verlaagt geen winstbelasting maar loonheffing: ook verlieslatende R&D-bedrijven ontvangen direct cashflow."
                }
            },
            {
                "title": "5. Drie Klassieke Valkuilen bij Starters & MKB",
                "durationSec": 65,
                "citation": "RVO S&O-controlepraktijk & Belastingdienst",
                "spokenText": (
                    "Welke fouten kosten klanten direct duizenden euro's? Op nummer één staat te laat aanvragen na projectstart: "
                    "RVO biedt nul coulance. Op nummer twee zit een te krappe loonheffingsruimte in een lege R&D-BV of holding, "
                    "waardoor het voordeel verdampt. En op nummer drie rekenen ondernemers vaak ten onrechte met hun huidige "
                    "salariskosten in plaats van het verplichte t-min-twee uurloon of het negenentwintig euro forfait."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Basisvalkuilen bij WBSO-Advisering",
                    "subheading": "Fouten die direct tot gemiste steun of teleurstelling bij de klant leiden",
                    "items": [
                        {"label": "#1 Te laat starten", "value": "0% terugwerkende kracht", "note": "Uren vóór 1e dag van volgende maand vervallen", "tone": "danger"},
                        {"label": "#2 Te weinig loonheffing", "value": "Niet verrekenbaar", "note": "Check totale loonheffing van alle werknemers in de BV", "tone": "warning"},
                        {"label": "#3 Verkeerd uurloon", "value": "€29 vs. actueel loon", "note": "RVO rekent met t-2 S&O-loon, niet het huidige salaris", "tone": "warning"}
                    ],
                    "callout": "Is een BV loonheffing-arm? Check of de S&O-medewerkers op de werkmaatschappij staan vóór je de aanvraag indient."
                }
            },
            {
                "title": "6. Adviesworkflow & Strategisch Vervolgpad",
                "durationSec": 70,
                "citation": "Subvention WBSO-Adviesprotocol 2026",
                "spokenText": (
                    "Tot slot jouw vaste adviesworkflow in vier stappen. Check eerst welke inhoudingsplichtige BV ontwikkelt "
                    "en of starterstarief geldt. Reken daarna met het juiste uurloon en de kostenoptie de netto grondslag door. "
                    "Zorg vervolgens dat de aanvraag met eHerkenning niveau drie vóór de maandgrens ingediend wordt. En "
                    "begeleid na toekenning de salarisadministrateur, de urenregistratie en de jaarlijkse realisatiemelding, "
                    "terwijl je de deur openhoudt naar de Innovatiebox en MIT."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Van Intake tot WBSO-Voordeel & Doorstap",
                    "subheading": "Vier stappen voor foutloos eerste advies plus kansrijke koppelingen",
                    "items": [
                        {"label": "Stap 1: Entiteit & Status", "value": "BV + Startersstatus", "note": "Controleer loonheffingsruimte en 5-jaarshistorie", "tone": "primary"},
                        {"label": "Stap 2: Calculatie", "value": "Uurloon + K&U-keuze", "note": "Forfait (€10/€4) of werkelijke S&O-kosten begroten", "tone": "neutral"},
                        {"label": "Stap 3: Tijdige Indiening", "value": "eHerkenning eH3", "note": "Vóór maandgrens (20 dec voor 1 jan) indienen", "tone": "warning"},
                        {"label": "Stap 4: Stapelen", "value": "MIT R&D & Innovatiebox", "note": "WBSO is toegangsticket 9% Vpb en combineert met MIT", "tone": "success"}
                    ],
                    "callout": "Vergeet nooit: een WBSO-beschikking levert niet alleen 36–50% loonheffingskorting, maar ontsluit ook de 9% Innovatiebox."
                }
            }
        ],
        "quiz": [
            {
                "question": "Hoeveel bedraagt het landelijke WBSO-budget in 2026 en wat is de grens van de 1e schijf?",
                "options": [
                    "€1.500 miljoen budget en €350.000 grens 1e schijf",
                    "€1.817 miljoen budget en €391.020 grens 1e schijf",
                    "€1.959 miljoen budget en €401.187 grens 1e schijf",
                    "€2.100 miljoen budget en €450.000 grens 1e schijf"
                ],
                "correct": 1,
                "explanation": "In 2026 bedraagt het WBSO-budget €1.817 miljoen en ligt de bovengrens van de 1e schijf op €391.020 S&O-grondslag (in 2027 stijgen deze naar €1.959 miljoen en €401.187).",
                "citation": "RVO.nl/wbso; Belastingplan 2027"
            },
            {
                "question": "Een bestaand, regulier IT-bedrijf zonder eerdere WBSO-historie in 2024 dient voor 2026 een aanvraag in voor 2.000 S&O-uren met forfaitaire K&U. Hoe hoog is het RVO S&O-uurloon en de totale grondslag?",
                "options": [
                    "€33 per uur; grondslag €84.800",
                    "€29 per uur; grondslag €76.800",
                    "€29 per uur; grondslag €66.000",
                    "Het actuele SV-loon van de programmeurs plus €10/uur"
                ],
                "correct": 1,
                "explanation": "Zonder WBSO-gebruik in t-2 (2024) geldt in 2026 het forfaitaire uurloon van €29 (2.000 × €29 = €58.000). Het K&U-forfait is 1.800 × €10 (€18.000) + 200 × €4 (€800) = €18.800. Totaal: €76.800.",
                "citation": "Handleiding WBSO 2026 §1.5"
            },
            {
                "question": "Wat is het netto WBSO-voordeel voor een regulier (niet-starter) bedrijf met €420.000 S&O-grondslag in 2026?",
                "options": [
                    "€151.200 (36% over de gehele grondslag)",
                    "€145.404 (36% over €391.020 + 16% over €28.980)",
                    "€67.200 (16% over de gehele grondslag)",
                    "€210.000 (50% over €420.000)"
                ],
                "correct": 1,
                "explanation": "36% × €391.020 = €140.767,20 en 16% × (€420.000 − €391.020 = €28.980) = €4.636,80; opgeteld exact €145.404.",
                "citation": "Art. 23 WVA; RVO Parameters 2026"
            },
            {
                "question": "Met welke belastingsoort wordt het WBSO-voordeel voor een B.V. met personeel (S&O-inhoudingsplichtige) verrekend?",
                "options": [
                    "Vennootschapsbelasting (Vpb) bij de jaarrekening",
                    "Omzetbelasting (btw) per kwartaal",
                    "Afdracht loonbelasting en premie volksverzekeringen in de aangifte loonheffingen",
                    "Directe subsidie-uitbetaling per bank door RVO"
                ],
                "correct": 2,
                "explanation": "Een B.V. met personeel brengt de S&O-afdrachtvermindering direct in mindering op de afdracht loonheffingen over de aangiftetijdvakken van dat kalenderjaar.",
                "citation": "Art. 21–24 WVA"
            },
            {
                "question": "Waarom is een aanvraag vanuit een 'lege' IP-holding zonder ander personeel naast één DGA risicovol?",
                "options": [
                    "Een DGA mag nooit S&O-uren schrijven onder de WBSO",
                    "Als de totale af te dragen loonheffing in die entiteit lager is dan het WBSO-voordeel, blijft een deel van de korting onbenut",
                    "Holdings betalen altijd 16% in de eerste schijf",
                    "De WBSO geldt niet voor een B.V."
                ],
                "correct": 1,
                "explanation": "De S&O-afdrachtvermindering kan niet tot een negatieve afdracht loonheffing leiden over het kalenderjaar; onvoldoende loonheffing in de entiteit betekent dat het restant verloren gaat.",
                "citation": "Art. 23 lid 4 WVA; RVO Praktijkwijzer"
            },
            {
                "question": "Welke strategische koppeling maakt de WBSO op lange termijn extra waardevol voor winstgevende B.V.'s?",
                "options": [
                    "Automatische vrijstelling van alle btw op verkopen",
                    "De S&O-verklaring fungeert als toegangsticket tot de Innovatiebox (9% Vpb in plaats van 19%/25,8%)",
                    "Verplichte uitkering van EIA op alle kantoormeubels",
                    "Kwijtschelding van de DGA-gebruikelijkloonregeling"
                ],
                "correct": 1,
                "explanation": "Voor het MKB (kleinere belastingplichtigen) is een S&O-verklaring voldoende toegangsticket voor de 9% Innovatiebox in de vennootschapsbelasting.",
                "citation": "Wet Vpb 1969 art. 12ba; RVO.nl/wbso"
            }
        ],
        "onePager": [
            {"title": "Budget & Schijven 2026", "body": "Budget €1.817 mln (2027: €1.959 mln). 1e schijf: 36% regulier / 50% starter tot €391.020 grondslag (2027: €401.187). 2e schijf: 16%."},
            {"title": "S&O-Grondslag Formule", "body": "(Toegekende S&O-uren × RVO S&O-uurloon) + Kosten & Uitgaven (forfait €10/€4 of werkelijk)."},
            {"title": "S&O-Uurloon Regels", "body": "Heeft bedrijf in t-2 (2024) WBSO gebruikt? Dan geldt dat werkelijke gemiddelde uurloon. Zo niet: €29 forfait in 2026 (€33 in 2027)."},
            {"title": "Verrekening Loonheffing", "body": "Directe korting op aangifte loonheffingen van de gehele inhoudingsplichtige entiteit; niet afhankelijk van fiscale winst."},
            {"title": "Strikt Vooraf Indienen", "body": "Nooit met terugwerkende kracht: uiterlijk laatste dag vóór startmaand aanvragen, en uiterlijk 20 december voor start 1 januari."},
            {"title": "Max. 4 Aanvragen/Jaar", "body": "Werkgevers (inhoudingsplichtigen) mogen maximaal 4 aanvragen per kalenderjaar indienen (eHerkenning niveau 3 vereist)."},
            {"title": "Administratieplicht", "body": "Uren per dag/medewerker/project elke 10 werkdagen bijwerken, bewijs <2 mnd na kwartaal, 7 jaar bewaren, 31 maart realisatiemelding."},
            {"title": "Strategische Stapeling", "body": "Geen staatssteun; combineert met MIT R&D/DEI+ en opent voor B.V.'s de poort naar de 9% Innovatiebox."}
        ]
    },
    {
        "id": 50,
        "code": "Module 50",
        "scheme": "WBSO",
        "track": "Fiscale Schijven & S&O-Kwalificatie",
        "level": "Basis",
        "schemeType": "Fiscaal",
        "allocationType": "Verplichte aanvraag VOORAF",
        "title": "Startersregeling WBSO (50% 1e Schijf) & Zelfstandigenaftrek S&O (IB-Ondernemers)",
        "durationSec": 430,
        "durationLabel": "7:10",
        "estManualReadMin": 52,
        "teams": ["Alle teams", "IT", "Industrie", "Agrarisch", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Handleiding WBSO 2026 §1.6 & §2; RVO.nl/wbso/bereken-wbso-voordeel",
        "legalBasis": "Art. 23 lid 2 WVA (starterstarief); Wet IB 2001 art. 3.77 (S&O-aftrek zelfstandigen)",
        "context": {
            "policyWhy": (
                "Jonge technologiebedrijven en zelfstandige uitvinders dragen in de eerste ontwikkelingsfase de hoogste "
                "liquiditeitsrisico's zonder gevestigde omzetstroom. Daarom biedt de WBSO twee specifieke instrumenten: een "
                "verhoogd 1e-schijftarief van 50% voor startende inhoudingsplichtigen (maximaal drie jaar binnen de eerste vijf "
                "kalenderjaren) en een vaste winstaftrek (S&O-aftrek) in de inkomstenbelasting voor zelfstandige IB-ondernemers."
            ),
            "clientSignals": [
                "\"We hebben net een nieuwe B.V. opgericht om onze software in te bouwen\" → Toets direct de vijfjaarshistorie én of de onderneming een doorstart of omzetting vanuit een eenmanszaak is.",
                "\"Ik werk als zzp'er of in een VOF aan een nieuw product en heb geen personeel\" → Leg de S&O-aftrek uit: €15.979 vast plus €7.996 startersopslag in 2026 bij minimaal 500 S&O-uren.",
                "\"Ik doe dit naast mijn baan in loondienst voor 10 uur per week\" → Waarschuw: zonder het reguliere 1.225-urencriterium én minimaal 500 S&O-uren vervalt de IB S&O-aftrek.",
                "\"Mijn oude eenmanszaak deed al drie jaar WBSO, maar nu richt ik een nieuwe B.V. op voor 50%\" → Stop! Bij voortzetting van dezelfde onderneming telt het verleden van de voorganger mee.",
                "\"Moet ik als zzp'er ook vóór 31 maart realisatie melden bij RVO?\" → Nee, IB-ondernemers doen geen realisatiemelding, maar nemen de aftrek bij minimaal 500 S&O-uren op in de aangifte IB.",
                "\"We hebben dit jaar als startende B.V. pas in september personeel aangenomen\" → Let op: als een starter al eerder loonheffingen betaalde, bepaalt de exacte startdatum van inhoudingsplicht de 5-jaarseis."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Startende DeepTech B.V. (50% eerste schijf)",
                    "title": "Jonge B.V. met eerste S&O-verklaring en 2.800 eigen S&O-uren",
                    "sector": "IT / Robotics (startende B.V., opgericht in 2025)",
                    "investment": "2.800 S&O-uren × €29 forfait (€81.200) + forfait K&U (1.800 × €10 + 1.000 × €4 = €22.000) = €103.200 grondslag",
                    "calculation": "Starterstarief 50% over volledige grondslag (≤ €391.020): 50% × €103.200",
                    "outcome": "€51.600 afdrachtvermindering loonheffing in 2026 (€14.448 extra liquiditeit ten opzichte van 36% regulier)."
                },
                {
                    "label": "Casus B — Zelfstandig ingenieur in eenmanszaak (IB-ondernemer)",
                    "title": "Startende zzp-uitvinder met 680 S&O-uren en 1.650 totaaluren",
                    "sector": "Industrie / Productontwerp (IB-ondernemer, 1e jaar S&O)",
                    "investment": "680 kwalificerende S&O-uren (≥ 500 uur eis) binnen totaal 1.650 ondernemersuren (≥ 1.225 urencriterium)",
                    "calculation": "€15.979 basis S&O-aftrek + €7.996 aanvullende startersaftrek = €23.975 Box 1 aftrek (effectief ~32,8% tarief na 12,7% MKB-winstvrijstelling)",
                    "outcome": "€23.975 verlaging belastbare winst, goed voor circa €7.861 tot €10.360 netto inkomstenbelastingbesparing (afhankelijk van schijf 1 of toptarief 49,5%)."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Ten onrechte 50% claimen na geruisloze/ruisende omzetting naar B.V.",
                    "risk": "RVO merkt een B.V. die een bestaande eenmanszaak of VOF voortzet fiscaal aan als opvolger; oud-S&O-verklaringen blokkeren de startersstatus en leiden tot navordering.",
                    "recovery": "Check vooraf de juridische geschiedenis, het KvK-verleden en eerdere WBSO-beschikkingen van rechtsvoorgangers en aandeelhouders."
                },
                {
                    "rank": "#2",
                    "title": "De 500 S&O-uren als zzp'er niet halen na late aanvraag",
                    "risk": "Wie als IB-ondernemer pas in september of november voor één kwartaal aanvraagt en daardoor onder de 500 goedgekeurde S&O-uren blijft, krijgt €0 S&O-aftrek.",
                    "recovery": "Dien als zelfstandige uiterlijk vóór 30 september (of liefst begin Q1/Q2) aan zodat minimaal 500 eigen S&O-uren binnen de goedgekeurde periode passen."
                },
                {
                    "rank": "#3",
                    "title": "DGA verwarren met IB-zelfstandige of urencriterium vergeten",
                    "risk": "Een DGA in een B.V. valt onder de loonheffing (uren × uurloon), niet onder de €15.979 zelfstandigenaftrek; omgekeerd vergeet de parttime zzp'er het 1.225-urencriterium.",
                    "recovery": "Scheid direct rechtsvormen bij de intake: B.V./N.V. = loonheffing + forfait/K&U; eenmanszaak/VOF-vennoot = vaste S&O-aftrek in IB (mits ≥1.225 totaal- én ≥500 S&O-uren)."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Rechtsvorm & 5-jaarshistorie toetsen", "detail": "Stel vast of het om inhoudingsplichtige (B.V.) of IB-ondernemer gaat en check de 5 voorafgaande kalenderjaren plus rechtsvoorgangers."},
                {"step": "2. Urencriterium & minimumdrempels checken", "detail": "Verifieer bij IB-ondernemers of zowel ≥1.225 totale ondernemersuren als ≥500 S&O-uren realistisch zijn binnen het kalenderjaar."},
                {"step": "3. Vergelijk B.V. vs. IB-rendement", "detail": "Bereken bij groeiplannen of omzetting naar een B.V. (inclusief DGA-loonheffing en K&U) méér WBSO-cash oplevert dan €23.975 winstaftrek."},
                {"step": "4. Dossier voor RVO én Belastingdienst borgen", "detail": "Dien aanvraag vooraf in, bewaar dagelijkse S&O-urenadministratie en koppel de beschikking aan de salaris- of IB-aangifte."}
            ],
            "nlBestPractice": (
                "Maak voor een veelbelovende zzp-uitvinder vroeg in het jaar een omslagpuntberekening: boven circa 1.100 "
                "S&O-uren of hoge prototypekosten levert een B.V. met 50% starterstarief en kostenopslag vaak veel meer netto "
                "liquiditeit op dan de vaste IB S&O-aftrek."
            ),
            "stackingLinks": [
                {"label": "Check basisparameters, schijven en uurloonregels 2026", "relation": "Vervolgstap", "targetModuleId": 49},
                {"label": "Plan harde maanddeadlines en septembergrens voor IB", "relation": "Vervolgstap", "targetModuleId": 58},
                {"label": "Verken haalbaarheidsstudie naast eigen S&O-uren (MIT)", "relation": "Combineren", "targetModuleId": 95}
            ]
        },
        "scenes": [
            {
                "title": "1. Twee Extra Stimuleringsroutes in de WBSO",
                "durationSec": 70,
                "citation": "Art. 23 WVA; Handleiding WBSO 2026 §1.6",
                "spokenText": (
                    "Niet elke ondernemer valt onder het standaardtarief van zesendertig procent. In Module 50 bekijken we "
                    "de twee krachtige extra routes: de startersregeling met vijftig procent in de eerste schijf voor jonge "
                    "werkgevers, en de vaste S&O-aftrek in de inkomstenbelasting voor zelfstandigen zonder personeel of "
                    "vennoten in een VOF. Voor advieskantoren is scherp onderscheid tussen deze rechtsvormen cruciaal om "
                    "niets te laten liggen."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Starters & IB-Ondernemers in 2026",
                    "subheading": "Extra steun voor jonge R&D-werkgevers en zelfstandige uitvinders",
                    "items": [
                        {"label": "Starterstarief B.V.", "value": "50% (1e schijf)", "note": "Tot €391.020 grondslag (max. €195.510 voordeel)", "tone": "success"},
                        {"label": "IB S&O-aftrek Basis", "value": "€15.979", "note": "Vaste Box 1 winstaftrek bij ≥500 S&O-uren", "tone": "primary"},
                        {"label": "IB Startersopslag", "value": "+ €7.996", "note": "Totaal €23.975 aftrek voor startende zzp'er", "tone": "success"},
                        {"label": "Max. Startersjaren", "value": "3 van 5 jaar", "note": "In de eerste 5 kalenderjaren na start", "tone": "neutral"}
                    ],
                    "callout": "Een startende B.V. ontvangt direct €14.000 per €100.000 grondslag méér dan een gevestigd bedrijf."
                }
            },
            {
                "title": "2. De Strenge Voorwaarden voor de 50%-Startersstatus",
                "durationSec": 75,
                "citation": "Art. 23 lid 2 WVA; Handleiding WBSO 2026 §1.6",
                "spokenText": (
                    "Wanneer mag een werkgever vijftig procent claimen? RVO hanteert twee cumulatieve spelregels. Ten eerste "
                    "mag het bedrijf in ten minste één van de vijf voorafgaande kalenderjaren géén inhoudingsplichtige voor "
                    "de loonheffingen zijn geweest. Ten tweede mag in diezelfde vijf jaar niet meer dan twee keer eerder een "
                    "S&O-verklaring zijn toegekend. Pas ook op bij doorstarts of omzettingen vanuit een eenmanszaak: eerdere "
                    "S&O-jaren tellen dan vaak gewoon mee."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Wettelijke Starterstoets & IB-Drempels",
                    "subheading": "Cumulatieve eisen om navorderingen bij controle uit te sluiten",
                    "items": [
                        {"label": "Eis 1 (Inhoudingsplicht)", "value": "≥1 van 5 jr géén", "note": "In minstens 1 van de 5 voorgaande jaren geen loonheffing", "tone": "primary"},
                        {"label": "Eis 2 (Eerdere WBSO)", "value": "≤2 van 5 jr S&O", "note": "Maximaal 2 eerdere S&O-verklaringen in de voorgaande 5 jaar", "tone": "warning"},
                        {"label": "Doorstart / Omzetting", "value": "Historie telt mee", "note": "Voortzetting van bestaande onderneming erft S&O-verleden", "tone": "danger"},
                        {"label": "IB-Ondernemer eisen", "value": "500 S&O + 1.225 u", "note": "Geen K&U-vergoeding en geen realisatiemelding nodig", "tone": "neutral"}
                    ],
                    "callout": "Zelfstandigen mogen onbeperkt aantal aanvragen per jaar indienen, maar uiterlijk in september om 500 uur te halen."
                }
            },
            {
                "title": "3. Klantsignalen: VOF, Zzp'er of Pas Opgerichte B.V.",
                "durationSec": 70,
                "citation": "Subvention Fiscaal-Juridische Praktijk",
                "spokenText": (
                    "Luister bij starters en zzp'ers scherp naar signalen rond rechtsvorm en tijd. Zegt iemand dat hij een "
                    "eenmanszaak wil omzetten naar een B.V. puur om vijftig procent te vangen, dan moet je direct remmen "
                    "vanwege de doorstarttoets. En als een parttime zzp'er naast een baan in loondienst een app ontwikkelt, "
                    "check dan onmiddellijk of het urencriterium van twaalfhonderdvijfentwintig uur haalbaar is."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Signalen rond Startersstatus & Zelfstandigen",
                    "subheading": "Herken kansen en juridische blokkades tijdens de intake",
                    "items": [
                        {"label": "\"Net een nieuwe B.V. gestart\"", "value": "Check rechtsvoorganger", "note": "Was er al een eenmanszaak of VOF met dezelfde activiteiten?", "tone": "warning"},
                        {"label": "\"Ik ontwikkel als zzp'er\"", "value": "500 + 1.225 uur toets", "note": "Vaste aftrek €15.979 (€23.975 starter), mits winst voldoende", "tone": "success"},
                        {"label": "\"Ik werk nog 32 uur in loondienst\"", "value": "Risico urencriterium", "note": "Zonder >50% werktijd / 1.225 u geen IB-ondernemersaftrek", "tone": "danger"},
                        {"label": "\"We zijn met twee vennoten in VOF\"", "value": "Per vennoot 500 S&O", "note": "Iedere vennoot moet afzonderlijk eigen aanvraag & 500 uren halen", "tone": "primary"}
                    ],
                    "callout": "Bij een VOF moeten alle meewerkende vennoten ieder afzonderlijk minimaal 500 eigen S&O-uren aanvragen en maken."
                }
            },
            {
                "title": "4. Rekenvoorbeelden: Startende B.V. vs. Zzp-Uitvinder",
                "durationSec": 75,
                "citation": "RVO.nl/wbso/bereken-wbso-voordeel; Wet IB 2001 art. 3.77",
                "spokenText": (
                    "Bekijk het verschil in opbrengst tussen beide routes. Een startende DeepTech B.V. met achtentwintighonderd "
                    "S&O-uren en forfaitaire kosten komt op honderddrieduizend tweehonderd euro grondslag. Tegen vijftig procent "
                    "levert dat eenenvijftigduizend zeshonderd euro directe korting op de loonheffing op. Een startende "
                    "zzp-ingenieur met zeshonderdtachtig S&O-uren krijgt drieëntwintigduizend negenhonderdvijfenzeventig euro "
                    "winstaftrek, goed voor zo'n acht- tot tienduizend euro netto inkomstenbelastingbesparing."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Vergelijking: 50% Starters-B.V. vs. IB S&O-aftrek",
                    "subheading": "Netto cash-impact bij een startend team vs. een zelfstandig ondernemer",
                    "items": [
                        {"label": "Startende B.V. (2.800 u × €29 + €22k forfait)", "value": "€103.200 grondslag", "note": "Direct belastbaar voordeel via 50% 1e schijf", "tone": "primary"},
                        {"label": "Cashvoordeel Startende B.V.", "value": "€51.600", "note": "€14.448 hoger dan onder regulier 36%-tarief", "tone": "success"},
                        {"label": "Startende IB'er (680 S&O-uren, €60k winst)", "value": "€23.975 aftrek", "note": "€15.979 basis + €7.996 startersopslag Box 1", "tone": "neutral"},
                        {"label": "Netto IB-besparing (na 12,7% MKB-vrijst.)", "value": "ca. €7.861", "note": "Tot ~€10.360 bij toptarief 49,5%; vereist wel fiscale winst", "tone": "success"}
                    ],
                    "callout": "Heeft een zzp'er nog verlies in jaar 1? De verhoogde aftrek verhoogt het fiscaal verrekenbaar verlies, maar geeft niet direct cash."
                }
            },
            {
                "title": "5. Drie Kostbare Misverstanden bij Starters & Zzp'ers",
                "durationSec": 70,
                "citation": "RVO Bezwaar- & Controlepraktijk",
                "spokenText": (
                    "Wat gaat in de praktijk het vaakst mis? Ten eerste de schijnstarter: een ondernemer richt een nieuwe "
                    "B.V. op vanuit een lopend bedrijf en denkt opnieuw drie jaar vijftig procent te ontvangen, wat RVO bij "
                    "controle volledig terugdraait. Ten tweede missen zzp'ers de vijfhonderd-urendrempel doordat ze te laat in "
                    "het jaar aanvragen. Ten derde worden DGA's ten onrechte als zelfstandigen aangemerkt."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Valkuilen Starters & IB-Ondernemers",
                    "subheading": "Juridische en cijfermatige fouten die het voordeel vernietigen",
                    "items": [
                        {"label": "#1 Doorstartclaim 50%", "value": "Correctie naar 36%", "note": "Overname/omzetting uit eenmanszaak blokkeert startersstatus", "tone": "danger"},
                        {"label": "#2 Onder 500 S&O-uren", "value": "€0 IB-aftrek", "note": "Geen pro-rata regeling: 499 uren = nul euro aftrek", "tone": "danger"},
                        {"label": "#3 DGA vs. Zzp-verwarring", "value": "Verkeerde aanvraag", "note": "DGA is werknemer van B.V. (afdrachtvermindering, geen IB)", "tone": "warning"}
                    ],
                    "callout": "Let op: de 500 S&O-uren van een IB-ondernemer zijn all-or-nothing. 495 uren levert letterlijk €0 S&O-aftrek op."
                }
            },
            {
                "title": "6. Adviesstrategie: Van Zzp naar B.V. & Doorontwikkelen",
                "durationSec": 70,
                "citation": "Subvention Groei- & Rechtsvormadvies",
                "spokenText": (
                    "Hoe adviseer je een starter optimaal? Loop eerst vijf jaar historie en alle gelieerde ondernemingen na. "
                    "Toets bij zzp'ers beide urencriteria nog vóór september. En maak bij serieuze R&D-plannen samen met de "
                    "fiscaal adviseur een omslagpuntberekening: zodra een uitvinder meer dan elfhonderd uur bouwt of dure "
                    "prototypes aanschaft, levert een B.V. met vijftig procent starterstarief aanzienlijk meer op dan de vaste "
                    "zelfstandigenaftrek."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Keuzekompas: Zzp-Aftrek of Startende B.V.?",
                    "subheading": "Gestructureerd advies voor maximale netto R&D-liquiditeit",
                    "items": [
                        {"label": "Stap 1: Historiecheck", "value": "5-jaarstoets", "note": "Check KVK-historie, VOF-verleden en verbonden voorgangers", "tone": "primary"},
                        {"label": "Stap 2: Urentoets", "value": "500 + 1.225 uur", "note": "Zekerstellen dat IB-drempels voor 31 dec haalbaar zijn", "tone": "neutral"},
                        {"label": "Stap 3: Omslagpunt", "value": "IB vs. 50%-B.V.", "note": "Bij hoge uren/K&U wint de 50% loonheffingsroute ruimschoots", "tone": "success"},
                        {"label": "Stap 4: Aanvullend", "value": "MIT Haalbaarheid", "note": "Startende MKB'er kan TRL 3–4 valideren met 40% subsidie", "tone": "primary"}
                    ],
                    "callout": "Plan voor een nieuwe B.V. al in december de aanvraag voor 1 januari zodat geen van de 3 startersjaren half benut wordt."
                }
            }
        ],
        "quiz": [
            {
                "question": "Hoeveel bedraagt in 2026 de totale S&O-aftrek in de inkomstenbelasting voor een startende zzp'er die aan alle urenvoorwaarden voldoet?",
                "options": [
                    "€15.979",
                    "€19.850",
                    "€23.975 (€15.979 basis + €7.996 startersopslag)",
                    "50% over het aantal S&O-uren × €29"
                ],
                "correct": 2,
                "explanation": "In 2026 is de reguliere S&O-aftrek €15.979 en de aanvullende startersaftrek €7.996, samen €23.975 aftrek in Box 1.",
                "citation": "RVO.nl/wbso; Handleiding WBSO 2026"
            },
            {
                "question": "Welke twee ureneisen gelden cumulatief voor een zelfstandige IB-ondernemer om de S&O-aftrek te mogen toepassen?",
                "options": [
                    "Minimaal 300 S&O-uren en 1.000 totaaluren",
                    "Minimaal 500 S&O-uren per kalenderjaar én voldoen aan het algemene urencriterium van 1.225 uur",
                    "Minimaal 1.225 S&O-uren per kalenderjaar",
                    "Geen minimumaantal uren, zolang een S&O-verklaring is afgegeven"
                ],
                "correct": 1,
                "explanation": "De IB-ondernemer moet zowel ten minste 500 uren besteden aan goedgekeurd S&O-werk als voldoen aan het reguliere urencriterium van 1.225 uur (Wet IB 2001).",
                "citation": "Wet IB 2001 art. 3.77; RVO.nl/wbso"
            },
            {
                "question": "Wanneer kwalificeert een B.V. als 'starter' voor het verhoogde tarief van 50% in de 1e schijf?",
                "options": [
                    "Zodra de B.V. korter dan 3 jaar geleden is opgericht bij de notaris",
                    "Als in minstens 1 van de 5 voorafgaande jaren géén inhoudingsplicht gold en in maximaal 2 van die 5 jaren een S&O-verklaring is verleend",
                    "Elke B.V. met minder dan 10 werknemers krijgt automatisch 50%",
                    "Alleen als de oprichter jonger is dan 35 jaar"
                ],
                "correct": 1,
                "explanation": "De WVA vereist dat de aanvrager in ten minste één van de vijf voorafgaande kalenderjaren geen inhoudingsplichtige was en in maximaal twee voorafgaande jaren S&O ontving (inclusief getoetste rechtsvoorgangers).",
                "citation": "Art. 23 lid 2 WVA"
            },
            {
                "question": "Een bestaande eenmanszaak (met 3 eerdere jaren WBSO) wordt geruisloos omgezet in een B.V. Krijgt de nieuwe B.V. het 50%-starterstarief?",
                "options": [
                    "Ja, want de B.V. heeft een nieuw KVK- en loonheffingennummer",
                    "Alleen voor het eerste halfjaar",
                    "Nee, bij voortzetting van een bestaande onderneming tellen de eerdere ondernemings- en S&O-jaren mee",
                    "Ja, mits er nieuw personeel wordt aangenomen"
                ],
                "correct": 2,
                "explanation": "Om misbruik te voorkomen rekent de WVA bij juridische voortzetting of overdracht het S&O- en inhoudingsplichtverleden van de voorganger toe aan de nieuwe B.V.",
                "citation": "Handleiding WBSO 2026 §1.6"
            },
            {
                "question": "Moet een zelfstandig ondernemer (IB) zonder personeel uiterlijk 31 maart een realisatiemelding bij RVO indienen?",
                "options": [
                    "Ja, anders volgt een volledige correctiebeschikking en boete",
                    "Nee, zelfstandigen zonder personeel doen geen jaarlijkse realisatiemelding bij RVO; zij toetsen bij de IB-aangifte of ≥500 S&O-uren zijn gehaald",
                    "Alleen als er meer dan €10.000 aan materialen is gebruikt",
                    "Alleen in het eerste startersjaar"
                ],
                "correct": 1,
                "explanation": "De verplichte mededeling van realisatie uiterlijk 31 maart geldt voor S&O-inhoudingsplichtigen (werkgevers), niet voor IB-zelfstandigen; zij bewaren wel hun urenadministratie voor de Belastingdienst/RVO.",
                "citation": "RVO.nl/wbso/na-uw-aanvraag/realisatie-melden"
            },
            {
                "question": "Hoeveel aanvragen mag een zzp'er (S&O-belastingplichtige) zonder personeel per kalenderjaar indienen bij RVO?",
                "options": [
                    "Maximaal 1 aanvraag per jaar",
                    "Maximaal 4 aanvragen per kalenderjaar",
                    "Een onbeperkt aantal aanvragen voor het lopende kalenderjaar (mits tijdig voor ≥500 uren)",
                    "Maximaal 2 aanvragen per halfjaar"
                ],
                "correct": 2,
                "explanation": "Waar werkgevers (inhoudingsplichtigen) maximaal 4 aanvragen per kalenderjaar mogen indienen, mogen zelfstandigen (belastingplichtigen) een onbeperkt aantal aanvragen indienen.",
                "citation": "RVO.nl/wbso/aanvraagproces"
            }
        ],
        "onePager": [
            {"title": "Starterstarief B.V. (50%)", "body": "50% over de eerste €391.020 grondslag (max. €195.510/jr) in maximaal 3 kalenderjaren binnen eerste 5 jaar."},
            {"title": "Starterseisen WVA", "body": "In ≥1 van de 5 voorgaande kalenderjaren géén inhoudingsplichtige en in ≤2 van die 5 jaar een S&O-verklaring gehad."},
            {"title": "Doorstart- & Omzettingsval", "body": "Bij omzetting eenmanszaak/VOF naar B.V. tellen eerdere jaren van de rechtsvoorganger gewoon mee voor starterstoets."},
            {"title": "IB S&O-aftrek 2026", "body": "Vaste Box 1 winstaftrek voor zzp/VOF: €15.979 regulier + €7.996 startersopslag = €23.975 totaal (2026)."},
            {"title": "Harde Urendrempels IB", "body": "Minimaal 500 goedgekeurde S&O-uren per jaar én minimaal 1.225 totale ondernemersuren (urencriterium)."},
            {"title": "Geen K&U bij Zelfstandigen", "body": "Zzp'ers/IB-ondernemers krijgen een vast aftrekbedrag en kunnen géén materiaalkosten of uurloon vermenigvuldigen."},
            {"title": "Aantal Aanvragen & Melding", "body": "IB-ondernemer: onbeperkt aanvragen (vóór okt i.v.m. 500-uurseis) en géén 31-maart realisatiemelding bij RVO."},
            {"title": "Omslagpunt IB → B.V.", "body": "Boven ~1.100 S&O-uren of hoge werkelijke K&U loont een B.V. met 50% loonheffingskorting vaak meer dan €23.975 IB-aftrek."}
        ]
    },
    {
        "id": 51,
        "code": "Module 51",
        "scheme": "WBSO",
        "track": "Fiscale Schijven & S&O-Kwalificatie",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Verplichte aanvraag VOORAF",
        "title": "Technisch-Wetenschappelijk Onderzoek (TWO) vs. Ontwikkelingsprojecten: De RVO-Lat",
        "durationSec": 450,
        "durationLabel": "7:30",
        "estManualReadMin": 60,
        "teams": ["Alle teams", "IT", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Handleiding WBSO 2026 Hoofdstuk 3 & 4 (RVO.nl/wbso)",
        "legalBasis": "Art. 1 lid 1 onderdeel n WVA; Besluit S&O-afdrachtvermindering",
        "context": {
            "policyWhy": (
                "Niet alle innovatie in een bedrijf kwalificeert als Speur- en Ontwikkelingswerk (S&O). RVO bewaakt strikt dat "
                "belastinggeld uitsluitend gaat naar werk dat nieuwe technische kennis oplevert via twee wettelijke sporen: "
                "Technisch-Wetenschappelijk Onderzoek (TWO) en Ontwikkelingsprojecten (fysiek product, fysiek productieproces "
                "of programmatuur). Commerciële, organisatorische of cosmetische innovaties vallen altijd buiten de WBSO."
            ),
            "clientSignals": [
                "\"We testen nieuwe chemische reacties zonder dat er al een concreet product is\" → Mogelijk kwalificerend als Technisch-Wetenschappelijk Onderzoek (TWO) gericht op verklarend inzicht.",
                "\"We ontwikkelen een compleet nieuw verdienmodel en een frisse huisstijl voor onze app\" → Direct bijsturen: bedrijfsmodel, UX/UI-design en marketing zijn uitgesloten van WBSO.",
                "\"Dit bestaat in de VS al, maar voor ons bedrijf in Nederland is het nieuw\" → Let op de RVO-lat: technische nieuwheid voor het eigen bedrijf in het werkingsprincipe is het uitgangspunt, maar het enkel inkopen/configureren van bekende techniek volstaat niet.",
                "\"We bouwen een product na voor een andere doelgroep met een iets andere kleur en behuizing\" → Afwijsrisico: zonder aantoonbaar technisch werkingsprincipe-knelpunt is aanpassen geen ontwikkeling.",
                "\"Ons testlab doet routinematige kwaliteitscontroles volgens ISO-norm\" → Uitsluiten: standaardmetingen, certificering en kwaliteitscontrole zijn nooit S&O.",
                "\"De klant betaalt ons om een bestaand systeem op maat te installeren\" → Let op: klantgebonden assemblage en standaardconfiguratie vallen buiten S&O; alleen generieke nieuwe techniek telt."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Technisch-Wetenschappelijk Onderzoek (TWO)",
                    "title": "Fysisch-chemisch verklarend onderzoek naar bio-polymeerdegradatie",
                    "sector": "Industrie / Materialenlab (regulier)",
                    "investment": "2.200 onderzoeksuren × €52 historisch uurloon (€114.400) + forfait K&U (€18.000 + €1.600 = €19.600) = €134.000 grondslag",
                    "calculation": "Volledig in 1e schijf: 36% × €134.000",
                    "outcome": "€48.240 WBSO-voordeel voor fundamenteel/verkennend TWO zonder dat al één concreet eindproduct op de tekentafel ligt."
                },
                {
                    "label": "Casus B — Ontwikkelingsproject met schone afbakening",
                    "title": "Splitsen van technische kernbouw en uitgesloten marktonderzoek/CE-certificering",
                    "sector": "Industrie / MedTech",
                    "investment": "3.000 technische R&D-uren × €45 (€135.000) + forfait K&U (€22.800) = €157.800 grondslag (650 niet-S&O-uren vooraf geëlimineerd)",
                    "calculation": "1e schijf 36% × €157.800 (voorkomt integrale afwijzing of 40% korting door vervuilde projecttekst)",
                    "outcome": "€56.808 zekergesteld voordeel en een auditproof urenscheiding tussen techniek en certificering."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "TWO verwarren met marktonderzoek of literatuurstudie",
                    "risk": "RVO wijst een 'TWO-project' direct af als de aanvraag marktkansen, businesscases of enkel deskresearch beschrijft in plaats van wetenschappelijke onderzoeksvragen en experimenten.",
                    "recovery": "Formuleer bij TWO expliciete natuur-, schei- of wiskundige hypothesen, experimentele meetopstellingen en ontbrekende technische kennis."
                },
                {
                    "rank": "#2",
                    "title": "Functionele wensen in plaats van technische knelpunten opvoeren",
                    "risk": "Teksten als 'de machine moet sneller' of 'de klant wil een dashboard' tonen geen technisch onopgelost probleem in de onderliggende werking en leiden tot afwijzing.",
                    "recovery": "Vertaal elke functionele wens naar een technisch werkingsprincipe en leg uit waarom standaardoplossingen falen (bijv. resonantie, warmteafvoer, latency)."
                },
                {
                    "rank": "#3",
                    "title": "Uitgesloten activiteiten (CE-keuring, onderhoud, UX) meesmokkelen",
                    "risk": "Wanneer RVO constateert dat routinetesten, bugfixing of reguliere certificering in het projectplan staan, schrapt de beoordelaar fors uren of wijst het hele project af.",
                    "recovery": "Filter voor indiening strikt alle niet-S&O-uren uit de begroting en licht alleen iteratieve R&D-testen tijdens het oplossen van knelpunten toe."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Spoor kiezen: TWO of Ontwikkelingsproject", "detail": "Bepaal of het doel algemene technische kennisvergroting is (TWO) of concreet nieuw product, proces of programmatuur."},
                {"step": "2. De 4 RVO-kernvragen toetsen", "detail": "Check eigen werk (geen uitbesteding), technische nieuwheid, concreet technisch knelpunt en systematische oplossingsaanpak."},
                {"step": "3. Niet-S&O-activiteiten afsplitsen", "detail": "Haal marktonderzoek, styling, standaard engineering, reguliere QA-testen, handleidingen en training uit de urenbegroting."},
                {"step": "4. Terminologie aanpassen aan het RVO-formulier", "detail": "Gebruik bij TWO onderzoekshypothesen en bij ontwikkeling expliciete technische werkingsprincipes in het juiste RVO-projectformulier."}
            ],
            "nlBestPractice": (
                "Zet in de intake een 'knip-en-plak-filter' op de klantbegroting: laat de R&D-lead per fase aanwijzen waar het "
                "technische risico stopt en de reguliere engineering, CE-keuring of marktintroductie begint, en neem alleen de "
                "onzekere kern op in de WBSO."
            ),
            "stackingLinks": [
                {"label": "Verdiep op Software & IT: nieuwe code vs. functionele bouw", "relation": "Vervolgstap", "targetModuleId": 52},
                {"label": "Beheers de 4-stappen RVO-schrijfmethode voor knelpunten", "relation": "Vervolgstap", "targetModuleId": 56},
                {"label": "Check wanneer vroege haalbaarheidsstudies naar MIT gaan", "relation": "Alternatief", "targetModuleId": 95}
            ]
        },
        "scenes": [
            {
                "title": "1. Twee Wettelijke Pijlers van Speur- en Ontwikkelingswerk",
                "durationSec": 75,
                "citation": "Art. 1 lid 1 onderdeel n WVA; Handleiding WBSO 2026 §3",
                "spokenText": (
                    "Wat verstaat de wetgever precies onder Speur- en Ontwikkelingswerk? In Module 51 zoomen we in op de "
                    "RVO-lat. De WBSO kent exact twee smaken: Technisch-Wetenschappelijk Onderzoek — kortweg TWO — en "
                    "Ontwikkelingsprojecten. TWO richt zich op het verkrijgen van nieuwe algemene technische kennis zonder "
                    "direct productdoel, terwijl een ontwikkelingsproject draait om het bouwen van een voor het bedrijf "
                    "technisch nieuw product, productieproces of nieuwe programmatuur."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "TWO vs. Ontwikkelingsprojecten",
                    "subheading": "De twee wettelijke categorieën in het RVO-aanvraagportaal",
                    "items": [
                        {"label": "Spoor 1: TWO", "value": "Kennisvergroting", "note": "Verklarend onderzoek zonder direct eindproduct; eigen vragenlijst", "tone": "primary"},
                        {"label": "Spoor 2: Ontwikkeling", "value": "Product / Proces / IT", "note": "Gericht op technisch nieuw werkingsprincipe in fysiek/code", "tone": "success"},
                        {"label": "Niet-S&O (Uitgesloten)", "value": "Markt & Styling", "note": "Businesscases, UX/design, standaardbouw & onderhoud = 0%", "tone": "danger"},
                        {"label": "Beoordelingslat", "value": "Technisch nieuw", "note": "Nieuw voor de onderneming qua techniek, niet puur functie", "tone": "warning"}
                    ],
                    "callout": "Let op in het portaal: een TWO-project heeft heel andere vragen in het RVO-formulier dan een ontwikkelingsproject!"
                }
            },
            {
                "title": "2. De Vier RVO-Toetsstenen voor Kwalificatie",
                "durationSec": 80,
                "citation": "Handleiding WBSO 2026 §3.2–3.4",
                "spokenText": (
                    "Of je nu TWO of ontwikkeling aanvraagt, RVO legt elk project langs vier vaste meetlatten. Ten eerste "
                    "moet het gaan om eigen technisch werk in Nederland uitgevoerd door eigen werknemers. Ten tweede moet het "
                    "resultaat voor de aanvrager technisch nieuw zijn — niet zomaar gekochte standaardcomponenten assembleren. "
                    "Ten derde moeten er concrete technische knelpunten zitten in het werkingsprincipe. En ten vierde moet "
                    "het onderzoek systematisch en gestructureerd worden uitgevoerd."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "De 4 Wettelijke RVO-Toetsstenen",
                    "subheading": "Alle vier vereisten moeten overtuigend blijken uit het aanvraagformulier",
                    "items": [
                        {"label": "1. Eigen R&D-werk", "value": "Zelf uitvoeren", "note": "Werkzaamheden door eigen werknemers of de IB-ondernemer zelf", "tone": "primary"},
                        {"label": "2. Technische nieuwheid", "value": "Werkingsprincipe", "note": "Nieuw voor bedrijf in de onderliggende techniek, geen kopie", "tone": "success"},
                        {"label": "3. Technisch knelpunt", "value": "Geen standaardkeuze", "note": "Waarom falen bestaande methodes/handboeken/libraries?", "tone": "warning"},
                        {"label": "4. Systematische aanpak", "value": "Hypothese → Test", "note": "Onderzoeksvragen, testen en analyses; géén trial-and-error gokken", "tone": "neutral"}
                    ],
                    "callout": "Is een oplossing al volledig te vinden in vakliteratuur of documentatie van leveranciers? Dan vervalt de WBSO-kwalificatie."
                }
            },
            {
                "title": "3. Klantsignalen: Grensvlak Techniek vs. Uitgesloten Werk",
                "durationSec": 75,
                "citation": "RVO Beoordelingskader WBSO 2026",
                "spokenText": (
                    "In klantgesprekken ligt de grootste kunst bij het scherp trekken van de grens. Zegt een klant dat ze "
                    "nieuwe katalysatoren op moleculair niveau testen zonder concreet product, dan zit je op TWO. Roept een "
                    "startup dat hun nieuwe bezorgplatform uniek is door een slimme abonnementsformule, dan moet je eerlijk "
                    "ingrijpen: commerciële innovatie is geen S&O. En routinematige kwaliteitstesten of CE-keuringen haal je "
                    "er direct tussenuit."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "S&O-Grensvlak in Klanttaal",
                    "subheading": "Snel herkennen wat wél en wat géén S&O vormt",
                    "items": [
                        {"label": "\"Verklarend labonderzoek zonder product\"", "value": "TWO-kwalificatie", "note": "Focus op onderzoeksvraag, methodiek en onbekende variabelen", "tone": "success"},
                        {"label": "\"Nieuw businessmodel of GUI-redesign\"", "value": "Uitgesloten", "note": "Commerciële, organisatorische of visuele innovatie telt niet", "tone": "danger"},
                        {"label": "\"Routinematige ISO- of CE-keuring\"", "value": "Uitsluiten", "note": "Conformiteits- en productietesten na ontwikkeling zijn geen S&O", "tone": "danger"},
                        {"label": "\"Bestaande techniek integreren\"", "value": "Alleen bij knelpunt", "note": "Standaard koppeling = nee; eigen nieuwe protocollen/drivers = ja", "tone": "warning"}
                    ],
                    "callout": "Test bij twijfel altijd: wat weet het bedrijf technisch ná het project dat vóór de start nog onbekend was?"
                }
            },
            {
                "title": "4. Twee Cases: TWO-Labonderzoek & MedTech-Afbakening",
                "durationSec": 75,
                "citation": "RVO Praktijkbeoordeling TWO & Ontwikkeling",
                "spokenText": (
                    "In Casus A onderzoekt een materialenlab met tweeëntwintighonderd onderzoeksuren hoe biopolymeren "
                    "afbreken onder hoge druk, nog voordat een verpakking wordt ontworpen. Als zuiver TWO-project levert dat "
                    "achtenveertigduizend tweehonderdveertig euro op. In Casus B zuiveren we bij een MedTech-klant de "
                    "begroting vooraf door zeshonderdvijftig uur marktvalidatie en CE-keuring te schrappen. De drieduizend "
                    "zuivere R&D-uren leveren dan probleemloos zesenvijftigduizend achthonderdacht euro op."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Praktijkcases: TWO-Spoor & Schone Projectafbakening",
                    "subheading": "Hoe juiste categorisering en urenschoning een beschikking veiligstellen",
                    "items": [
                        {"label": "TWO Polymerenlab (2.200 u × €52 + €19,6k forfait)", "value": "€134.000 grondslag", "note": "Zuiver verklarend materiaalonderzoek", "tone": "primary"},
                        {"label": "Netto WBSO-voordeel TWO", "value": "€48.240", "note": "36% over €134.000 dankzij scherp TWO-ontwerp", "tone": "success"},
                        {"label": "MedTech (3.000 u × €45 + €22,8k; 650 u geschrapt)", "value": "€157.800 grondslag", "note": "CE-keuring & marktonderzoek vooraf geëlimineerd", "tone": "neutral"},
                        {"label": "Veiliggesteld voordeel MedTech", "value": "€56.808", "note": "Geen korting of afwijzing bij RVO-inhoudstoets", "tone": "success"}
                    ],
                    "callout": "Minder maar zuivere uren indienen levert vaak meer op dan een opgeblazen begroting die RVO integraal afwijst."
                }
            },
            {
                "title": "5. Drie Klassieke Valkuilen bij de RVO-Lat",
                "durationSec": 70,
                "citation": "RVO Afwijzingsgronden WBSO",
                "spokenText": (
                    "Waarop stranden de meeste afgewezen WBSO-aanvragen? Nummer één is een TWO-aanvraag vol commerciële "
                    "haast of marktonderzoek zonder natuurwetenschappelijke onderzoeksvraag. Nummer twee is het opvoeren van "
                    "functionele klanteisen — zoals sneller of mooier — zonder uit te leggen welk technisch werkingsprincipe "
                    "botst. En nummer drie is het meesmokkelen van onderhoud, support of certificeringstesten in de urenraming."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Afwijzingsredenen bij RVO-Inhoudstoets",
                    "subheading": "Valkuilen die beoordelaars direct signaleren in projectteksten",
                    "items": [
                        {"label": "#1 TWO = Deskresearch", "value": "Integrale afwijzing", "note": "Literatuur- of marktstudie is géén technisch-wetenschappelijk onderzoek", "tone": "danger"},
                        {"label": "#2 Functionele wens i.p.v. techniek", "value": "Geen S&O aangetoond", "note": "\"Sneller laden\" zonder technisch knelpunt overtuigt RVO niet", "tone": "danger"},
                        {"label": "#3 Vervuiling met QA/CE", "value": "Korting bij controle", "note": "Productie-rijpmaken, handleidingen en certificering horen er niet in", "tone": "warning"}
                    ],
                    "callout": "Vraag je steeds af: zou een ervaren RVO-technoloog na één minuut lezen precies het fysische of code-knelpunt zien?"
                }
            },
            {
                "title": "6. Adviesworkflow: Categorie Kiezen & S&O-Kern Bewaken",
                "durationSec": 75,
                "citation": "Subvention Kwalificatieprotocol 2026",
                "spokenText": (
                    "Pas daarom deze vierstappenworkflow toe bij elk nieuw project. Kies eerst bewust tussen TWO en "
                    "ontwikkeling. Controleer ten tweede alle vier de wettelijke toetsstenen: eigen werk, nieuwheid, "
                    "knelpunt en systematiek. Knip ten derde rigoureus alle commerciële, design- en routinetesturen weg. "
                    "En leg in het laatste stuk de technische bewijslijn al klaar door te sturen op verslagen, prototypes of "
                    "MIT-haalbaarheidsonderzoek als voorloper."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Workflow voor Zuivere S&O-Kwalificatie",
                    "subheading": "Van technisch idee naar waterdichte RVO-categorie",
                    "items": [
                        {"label": "Stap 1: Spoor bepalen", "value": "TWO vs. Ontwikkeling", "note": "Kennisonderzoek = TWO; nieuw product/proces/code = Ontwikkeling", "tone": "primary"},
                        {"label": "Stap 2: 4-Vragen Filter", "value": "Nieuw & Knelpunt", "note": "Geen standaard-assemblage, wel technisch werkingsprincipe", "tone": "neutral"},
                        {"label": "Stap 3: Uren Schonen", "value": "Zonder QA/UX/Markt", "note": "Alleen R&D-kernuren en knelpuntoplossende testen opnemen", "tone": "warning"},
                        {"label": "Stap 4: Verdieping", "value": "Sector- & Schrijfregels", "note": "Werk uit met sectorregels (IT/Maak/Agro) of MIT Haalbaarheid", "tone": "success"}
                    ],
                    "callout": "Een strak afgebakend project van 2.000 echte S&O-uren scoort hoger en veiliger dan een vaag dossier van 4.000 uur."
                }
            }
        ],
        "quiz": [
            {
                "question": "Wat is het wezenlijke verschil tussen Technisch-Wetenschappelijk Onderzoek (TWO) en een ontwikkelingsproject binnen de WBSO?",
                "options": [
                    "TWO krijgt 50% subsidie en ontwikkeling 36%",
                    "TWO is gericht op het vergroten van algemene technische/wetenschappelijke kennis zonder direct productdoel; ontwikkeling bouwt een technisch nieuw product, proces of programmatuur",
                    "TWO geldt alleen voor universiteiten en ontwikkeling alleen voor B.V.'s",
                    "Bij TWO is achteraf aanvragen wel toegestaan"
                ],
                "correct": 1,
                "explanation": "TWO beoogt verklarend/verkennend technisch-wetenschappelijk inzicht (kennisvergroting), terwijl ontwikkelingsprojecten gericht zijn op een concreet nieuw fysiek product, fysiek productieproces of nieuwe programmatuur.",
                "citation": "Handleiding WBSO 2026 §3.2 & §4"
            },
            {
                "question": "Welke van de volgende activiteiten kwalificeert vrijwel nooit als Speur- en Ontwikkelingswerk onder de WBSO?",
                "options": [
                    "Het ontwikkelen van een nieuw wiskundig compressie-algoritme in eigen programmatuur",
                    "Het bouwen en testen van een eerste functioneel mechatronisch prototype met stabiliteitsknelpunten",
                    "Marktonderzoek, bedrijfsmodel-ontwerp, cosmetische vormgeving en routinematige ISO/CE-kwaliteitstesten",
                    "Verkennend onderzoek naar onbekende reactiekinetiek in een proefopstelling"
                ],
                "correct": 2,
                "explanation": "Niet-technische werkzaamheden (markt, UX/styling, bedrijfseconomie) en routinematige conformiteits- of productietesten na ontwikkeling zijn expliciet uitgesloten van WBSO.",
                "citation": "Art. 1 lid 1 onderdeel n WVA; Handleiding WBSO 2026 §3.3"
            },
            {
                "question": "Moet een nieuwe techniek wereldwijd nieuw zijn om binnen een WBSO-ontwikkelingsproject te kwalificeren?",
                "options": [
                    "Ja, er moet altijd een wereldwijd octrooi op rusten",
                    "Nee, het moet technisch nieuw zijn voor de aanragende onderneming in Nederland — al sluit openbaar bekende standaardtechniek die direct toepasbaar is wel een knelpunt uit",
                    "Alleen bij software-projecten is wereldwijde nieuwheid vereist",
                    "Nee, ook het kopiëren van een concurrent zonder enig technisch risico kwalificeert"
                ],
                "correct": 1,
                "explanation": "De lat is 'technisch nieuw voor de eigen onderneming' (werkingsprincipe), maar zodra een probleem met standaardvakkennis of direct beschikbare bouwstenen op te lossen is, ontbreekt het technische knelpunt.",
                "citation": "Handleiding WBSO 2026 §4.1"
            },
            {
                "question": "Een machinebouwer koopt bestaande servo-motoren en standaard PLC-modules en bouwt deze volgens fabriekshandleiding samen tot een klantspecifieke verpakkingslijn. Kwalificeert dit voor WBSO?",
                "options": [
                    "Ja, elke klantspecifieke machine is een nieuw product",
                    "Alleen als de machine meer dan €100.000 kost",
                    "Nee, het samenstellen en configureren van bekende componenten zonder technisch knelpunt in het werkingsprincipe is reguliere engineering, geen S&O",
                    "Ja, onder de categorie TWO"
                ],
                "correct": 2,
                "explanation": "Standaard engineering en assemblage op basis van bestaande techniek zonder aantoonbare technische knelpunten vormen geen Speur- en Ontwikkelingswerk.",
                "citation": "Handleiding WBSO 2026 §4.2"
            },
            {
                "question": "Waarom gebruikt RVO voor TWO-projecten een andere vragenlijst in het aanvraagportaal dan voor ontwikkelingsprojecten?",
                "options": [
                    "Omdat TWO-projecten onder een lager belastingtarief vallen",
                    "Omdat TWO draait om onderzoeksvragen, hypothesen en onderzoeksopzet, terwijl ontwikkeling focust op het technisch werkingsprincipe en concrete technische knelpunten",
                    "Omdat TWO geen urenadministratie vereist",
                    "Omdat TWO door een andere instantie dan RVO wordt beoordeeld"
                ],
                "correct": 1,
                "explanation": "RVO toetst TWO aan wetenschappelijke onderzoeksvragen en methodiek, en ontwikkeling aan de technische nieuwheid en knelpunten van het te bouwen product, proces of programmatuur.",
                "citation": "RVO.nl/wbso/aanvraagproces"
            },
            {
                "question": "Wat is de beste advieshouding wanneer een R&D-project zowel zuivere S&O-uren als 20% voorbereiding op CE-certificering en marktintroductie bevat?",
                "options": [
                    "Alle uren integraal opvoeren onder één projecttitel zodat het maximale bedrag wordt geclaimd",
                    "De CE-certificering en marktintroductie vooraf afsplitsen uit de WBSO-urenraming en alleen de onzekere S&O-kern aanvragen",
                    "De CE-keuring hernoemen naar 'Technisch-Wetenschappelijk Onderzoek'",
                    "De aanvraag pas indienen nadat het CE-certificaat is afgegeven"
                ],
                "correct": 1,
                "explanation": "Door uitgesloten activiteiten vooraf zuiver te scheiden, voorkom je afwijzing of korting bij RVO-beoordeling én bouw je een auditproof urenadministratie.",
                "citation": "Subvention Kwalificatieprotocol; Handleiding WBSO 2026"
            }
        ],
        "onePager": [
            {"title": "Spoor 1: TWO", "body": "Technisch-Wetenschappelijk Onderzoek vergroot algemene technische/wetenschappelijke kennis via hypothesen en experimenten."},
            {"title": "Spoor 2: Ontwikkeling", "body": "Gericht op een voor het bedrijf technisch nieuw fysiek product, fysiek productieproces of nieuwe programmatuur."},
            {"title": "De 4 RVO-Toetsstenen", "body": "1) Eigen Nederlands R&D-werk; 2) Technische nieuwheid (werkingsprincipe); 3) Technische knelpunten; 4) Systematische aanpak."},
            {"title": "Technisch vs. Functioneel", "body": "'Sneller' of 'goedkoper' is functioneel; RVO wil het fysische, chemische of ICT-technische probleem zien."},
            {"title": "Hard Uitgesloten Werk", "body": "Marktstudies, businesscases, design/styling, assemblage met standaarddelen, QA/ISO/CE-keuringen en regulier onderhoud."},
            {"title": "Geen Deskresearch", "body": "Alleen openbare literatuur doornemen of leveranciersdocumentatie toepassen is geen TWO en geen ontwikkeling."},
            {"title": "Schone Begroting", "body": "Splits voor indiening helder waar R&D-onzekerheid eindigt en reguliere engineering of marktuitrol begint."},
            {"title": "Portaalformulier Kiesbewust", "body": "Kies het juiste projecttype (TWO vs. ontwikkeling) in Mijn RVO: verkeerde formulierkeuze veroorzaakt onnodige afwijzing."}
        ]
    },
])

MODULES.extend([
    {
        "id": 52,
        "code": "Module 52",
        "scheme": "WBSO",
        "track": "Sectoren & Technische Knelpunten",
        "level": "Basis",
        "schemeType": "Fiscaal",
        "allocationType": "Verplichte aanvraag VOORAF",
        "title": "WBSO voor Software & IT: Technisch Nieuwe Programmatuur vs. Functionele Bouw",
        "durationSec": 440,
        "durationLabel": "7:20",
        "estManualReadMin": 55,
        "teams": ["IT", "Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Handleiding WBSO 2026 §4.3 (Programmatuur); RVO ICT-beoordelingskader 2026",
        "legalBasis": "Art. 1 lid 1 onderdeel n WVA; Besluit S&O-afdrachtvermindering (programmatuur)",
        "context": {
            "policyWhy": (
                "De Nederlandse IT-sector is grootverbruiker van de WBSO, maar kent ook de hoogste afwijzingspercentages door "
                "verwarring tussen functionele applicatiebouw en technisch nieuwe programmatuur. RVO beloont uitsluitend "
                "het zelf in een formele programmeertaal oplossen van ICT-technische knelpunten rond architectuur, "
                "prestaties, geheugenbeheer, beveiliging of datacommunicatie — niet het configureren van bestaande software."
            ),
            "clientSignals": [
                "\"We bouwen een uniek klantportaal in React met een koppeling naar Exact Online en Stripe\" → Direct remmen: standaard webapps, CRUD-schermen en API-koppelingen zijn geen S&O.",
                "\"Onze developers schrijven een eigen gedistribueerde synchronisatie-engine vanwege extreme latency-eisen\" → Sterke WBSO-kans: focus op concurrency, conflictresolutie en geheugenlimieten.",
                "\"We richten ons hele bedrijf opnieuw in met low-code Mendix of OutSystems\" → Kritisch checken: visueel configureren in low-code/no-code telt niet, tenzij zelfgeschreven custom code een ICT-knelpunt oplost.",
                "\"We zetten onze oude monolithische PHP-code om naar moderne microservices in TypeScript\" → Waarschuwing: migreren of herschrijven naar een andere taal met gelijke werking (refactoring) is geen S&O.",
                "\"We gebruiken dagelijks AI-code-assistenten om sneller code te genereren\" → Let op de 2026/2027 RVO-lijn: gegenereerde boilerplate telt niet; alleen uren waarin het team zelf het ICT-knelpunt oplost tellen.",
                "\"De helft van ons team bestaat uit UX-designers, product owners en testers\" → Splits direct af: alleen programmeer- en technische R&D-testuren van de programmeurs kwalificeren."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — FinTech Real-Time Event Engine",
                    "title": "Eigen gedistribueerde ledger-engine met sub-10ms consistentie in Rust/Go",
                    "sector": "IT / FinTech Scale-up (regulier)",
                    "investment": "4.400 S&O-uren (6 backend-engineers) × €42 t-2 uurloon (€184.800) + forfait K&U (1.800 × €10 + 2.600 × €4 = €28.400) = €213.200 grondslag",
                    "calculation": "Volledig binnen 1e schijf: 36% × €213.200",
                    "outcome": "€76.752 netto afdrachtvermindering loonheffing in 2026 plus S&O-verklaring als toegang voor de Innovatiebox."
                },
                {
                    "label": "Casus B — E-Commerce Platform Opschoning",
                    "title": "Filteren van standaard webshop-API's naar zuivere conflictresolutie-engine",
                    "sector": "IT / E-commerce Bureau (starter 50%)",
                    "investment": "Van 3.000 totale projecturen blijft 900 uur over voor de eigen offline-first voorraadengine × €29 (€26.100) + forfait (900 × €10 = €9.000) = €35.100",
                    "calculation": "Starterstarief 50% × €35.100 (overige 2.100 uur UX/Shopify-koppeling uitgesloten)",
                    "outcome": "€17.550 goedgekeurd WBSO-voordeel zonder dat de hele aanvraag door RVO op API-plakwerk wordt afgewezen."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Functionele features presenteren als technische innovatie",
                    "risk": "Teksten als 'een uniek platform waar kopers en verkopers direct matchen' beschrijven een business-functie; RVO wijst dit direct af bij gebrek aan ICT-technische onzekerheid.",
                    "recovery": "Beschrijf welk onderliggend algoritme, datastructuur, protocol of geheugenprobleem het technisch onmogelijk maakt om bestaande libraries te gebruiken."
                },
                {
                    "rank": "#2",
                    "title": "Low-code, CMS-configuratie, UX/UI of refactoring opvoeren",
                    "risk": "Configuratie van Salesforce/SAP, HTML/CSS-opmaak, standaard API-integraties en 1-op-1 taalporting missen het vereiste 'zelf ontwikkelen in een formele programmeertaal'.",
                    "recovery": "Laat de CTO/lead-architect vóóraf per module aanwijzen welke componenten volledig nieuw in broncode worden gebouwd en schrap configuratie-uren."
                },
                {
                    "rank": "#3",
                    "title": "Product Owners, Scrum Masters en acceptatietesters meerekenen",
                    "risk": "Bij controle schrapt RVO alle uren van niet-technische rollen, stand-ups, sprintplanning, user-acceptance tests en regulier onderhoud/bugfixing.",
                    "recovery": "Voeg uitsluitend software engineers op die code schrijven of knelpuntoplossende stresstests bouwen en richt aparte Jira-projectkeys in voor S&O."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Architectuurgesprek met CTO/Lead Dev", "detail": "Sla de commerciële pitch over en duik direct in de codebasis: welke eigen algoritmen, engines of protocollen moeten nieuw gebouwd worden?"},
                {"step": "2. Scheiding formele code vs. configuratie", "detail": "Streep alle low-code instellingen, standaard API-koppelingen, frontend-styling, DevOps-beheer en cloud-installatie weg uit de WBSO-raming."},
                {"step": "3. ICT-knelpunten kwantificeren", "detail": "Koppel elk knelpunt aan harde ICT-metrieken zoals maximale latency (ms), geheugenfootprint, throughput of cryptografische constraints."},
                {"step": "4. Git/Jira-structuur opzetten", "detail": "Verbind goedgekeurde WBSO-projectnummers vooraf aan specifieke Jira-epics en Git-repositories zodat uren en codebewijs automatisch synchroon lopen."}
            ],
            "nlBestPractice": (
                "Laat een CTO vóór het schrijven van de aanvraag vijf concrete pull-requests of architectuurproblemen uit de "
                "afgelopen maand tonen; als het team de oplossing direct op StackOverflow of in een standaard framework had "
                "kunnen vinden, hoort het werk niet in de WBSO."
            ),
            "stackingLinks": [
                {"label": "Specifieke AI/ML- en data-engineeringregels in WBSO", "relation": "Vervolgstap", "targetModuleId": 53},
                {"label": "Leer de 4-stappen RVO-schrijfmethode voor knelpunten", "relation": "Vervolgstap", "targetModuleId": 56},
                {"label": "Zet Git-commits & Jira waterdicht op voor S&O-bewijs", "relation": "Vervolgstap", "targetModuleId": 60}
            ]
        },
        "scenes": [
            {
                "title": "1. De RVO-Scheidslijn in Software & IT",
                "durationSec": 70,
                "citation": "Handleiding WBSO 2026 §4.3; RVO ICT-kader 2026",
                "spokenText": (
                    "Welkom bij Module 52 over WBSO voor Software en IT. Nederland telt duizenden softwarebedrijven, maar "
                    "juist in deze sector sneuvelen de meeste WBSO-aanvragen. Waarom? Ondernemers kijken naar hoe uniek hun "
                    "product is voor gebruikers, terwijl RVO uitsluitend kijkt naar de code onder de motorkap. Alleen het "
                    "zelf schrijven van technisch nieuwe programmatuur in een formele programmeertaal om eigen ICT-knelpunten "
                    "op te lossen kwalificeert."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "WBSO-Lat voor Programmatuur in 2026",
                    "subheading": "Waarom functionele innovatie ≠ ICT-technische nieuwheid",
                    "items": [
                        {"label": "Verplichte vorm", "value": "Formele code", "note": "Zelf programmeren in Python, Rust, C++, Java, Go e.d.", "tone": "primary"},
                        {"label": "Knelpuntfocus", "value": "ICT-werkingsprincipe", "note": "Algoritmiek, concurrency, latency, security, compilers", "tone": "success"},
                        {"label": "Uitgesloten bouw", "value": "Configuratie / CRUD", "note": "Low-code, CMS-plugins, standaard API's & UI/UX = 0%", "tone": "danger"},
                        {"label": "Code-assistenten", "value": "Eigen oplossing telt", "note": "AI-gegenereerde standaardcode telt niet als eigen S&O", "tone": "warning"}
                    ],
                    "callout": "De vraag van RVO is nooit 'wat kan de app voor de gebruiker?', maar 'welk codeprobleem kon geen standaard framework oplossen?'"
                }
            },
            {
                "title": "2. Wat Telt Wel vs. Niet als Nieuwe Programmatuur?",
                "durationSec": 80,
                "citation": "Handleiding WBSO 2026 §4.3 & §1.6",
                "spokenText": (
                    "Laten we de regels vlijmscherp neerzetten. Wél kwalificeren: zelfgeschreven parsers, nieuwe datastructuren, "
                    "real-time synchronisatie zonder race conditions, edge-compressie en diepgaande cryptografische protocollen. "
                    "Niet kwalificeren: het aan elkaar knopen van bestaande SaaS-API's, low-code bouwen, het porten van oude "
                    "software naar een nieuw framework zonder technisch nieuw werkingsprincipe, UX-design, front-end styling "
                    "en regulier beheer."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Wel vs. Niet Kwalificerend Softwarewerk",
                    "subheading": "Toetsingskader conform RVO Handleiding Programmatuur",
                    "items": [
                        {"label": "Eigen algoritmes & engines", "value": "WBSO-kwalificerend", "note": "Nieuwe indexering, schedulers, protocollen of compilers in code", "tone": "success"},
                        {"label": "Koppelen & Configureren", "value": "Uitgesloten", "note": "REST/GraphQL-koppeling aan ERP, Stripe of Shopify; low-code", "tone": "danger"},
                        {"label": "Refactoring & Taalporting", "value": "Uitgesloten", "note": "Overzetten van PHP naar TypeScript zonder nieuw werkingsprincipe", "tone": "danger"},
                        {"label": "Testen & DevOps", "value": "Alleen R&D-testen", "note": "Geautomatiseerde stresstests op knelpunt ja; CI/CD & QA-test nee", "tone": "warning"}
                    ],
                    "callout": "Een nieuw algoritme op een whiteboard telt pas als S&O zodra het daadwerkelijk wordt uitgeprogrammeerd en getest."
                }
            },
            {
                "title": "3. Klantsignalen in Gesprekken met IT-Directeuren",
                "durationSec": 70,
                "citation": "Subvention IT-Adviespraktijk",
                "spokenText": (
                    "Tijdens een intake met een IT-oprichter hoor je zinnen die direct een filter vragen. Vertelt iemand trots "
                    "over een prachtig dashboard in React en een koppeling met de boekhouding, dan weet je dat dit buiten de "
                    "WBSO valt. Noemt de CTO echter dat hun berichtverwerking vastloopt bij tienduizend gelijktijdige sensoren "
                    "en ze zelf een lock-free ringbuffer schrijven, dan heb je goud in handen."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "IT-Klantsignalen Snel Vertalen",
                    "subheading": "Direct scheiden van ruis en kansrijke S&O-onderdelen",
                    "items": [
                        {"label": "\"Unieke marketplace met koppelingen\"", "value": "Functionele bouw", "note": "Doorvragen op onderliggende code-uitdagingen; anders afwijzen", "tone": "danger"},
                        {"label": "\"Vervangen legacy naar de cloud\"", "value": "Migratie (meestal nee)", "note": "Alleen datagedreven architectuurknelpunten zonder blueprint tellen", "tone": "warning"},
                        {"label": "\"Sub-10ms verwerking met eigen engine\"", "value": "Harde S&O-kans", "note": "Focus op memory safety, concurrency, caching en profiling", "tone": "success"},
                        {"label": "\"Scrum Master + UX + 4 Devs\"", "value": "Team strikt splitsen", "note": "Alleen de programmeeruren op de technische kern opnemen", "tone": "primary"}
                    ],
                    "callout": "Vraag bij elke IT-aanvraag door naar de architectuur én de programmeertaal; praat altijd met de lead developer, niet alleen de CEO."
                }
            },
            {
                "title": "4. Twee IT-Cases: FinTech Engine vs. E-Commerce Filter",
                "durationSec": 75,
                "citation": "Subvention Rekenmodellen IT",
                "spokenText": (
                    "Kijk naar de cijfers in twee IT-cases. In Casus A bouwt een FinTech-bedrijf zelf een event-sourcing "
                    "ledger-engine in Rust met vierenveertighonderd S&O-uren tegen tweeënveertig euro uurloon plus forfait. "
                    "Dat levert zesenzeventigduizend zevenhonderdtweeënvijftig euro loonheffingskorting op. In Casus B "
                    "snoeien we bij een startend e-commercebureau eenentwintighonderd standaard API-uren weg en houden alleen "
                    "negenhonderd zuivere engine-uren over: zeventienduizend vijfhonderdvijftig euro zekergesteld voordeel."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "IT-Rekenmodellen: Zuivere Engine vs. Opschoning",
                    "subheading": "Netto kasvoordeel voor een FinTech scale-up en een startend webbureau",
                    "items": [
                        {"label": "FinTech (4.400 u × €42 + €28,4k forfait)", "value": "€213.200 grondslag", "note": "100% eigen Rust/Go-engine in de 36% 1e schijf", "tone": "primary"},
                        {"label": "Netto WBSO-voordeel FinTech", "value": "€76.752", "note": "Plus directe opbouw richting 9% Innovatiebox", "tone": "success"},
                        {"label": "Webbureau starter (900 u × €29 + €9k forfait)", "value": "€35.100 grondslag", "note": "2.100 uur Shopify/UX-werk vóóraf geschrapt", "tone": "neutral"},
                        {"label": "Veiliggesteld voordeel (50% starter)", "value": "€17.550", "note": "Voorkomt integrale afwijzing wegens API-assemblage", "tone": "success"}
                    ],
                    "callout": "Door een vervuilde IT-aanvraag op te schonen naar de échte codekern red je tienduizenden euro's aan beschikkingen."
                }
            },
            {
                "title": "5. Drie Klassieke Valkuilen bij Software-Aanvragen",
                "durationSec": 70,
                "citation": "RVO Afwijzingsanalyse ICT-Sector",
                "spokenText": (
                    "Drie valkuilen keren in bijna elke afgewezen IT-aanvraag terug. Valkuil één is praten in productfuncties "
                    "en gebruikersgemak in plaats van in codeproblemen. Valkuil twee is het opvoeren van low-code, "
                    "standaardpakketten of herschrijven zonder nieuwe techniek. En valkuil drie is het opvoeren van "
                    "niet-programmeerrollen zoals product owners, designers en reguliere gebruikers-testers."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Fouten in IT WBSO-Aanvragen",
                    "subheading": "Waarom RVO software-aanvragen vaker afwijst of kort dan maakprojecten",
                    "items": [
                        {"label": "#1 Pitchtaal in aanvraag", "value": "Directe afwijzing", "note": "Woorden als 'gebruiksvriendelijk portaal' verraden functionele bouw", "tone": "danger"},
                        {"label": "#2 Low-code / API-integratie", "value": "Geen programmeertaal", "note": "Drag-and-drop en bekende libraries koppelen zijn uitgesloten", "tone": "danger"},
                        {"label": "#3 Verkeerde teamrollen", "value": "Correctie bij audit", "note": "PO's, Scrum Masters, UX-designers en support-uren schrappen", "tone": "warning"}
                    ],
                    "callout": "Gebruik nooit marketingbrochures als input voor de WBSO-tekst; interview altijd de software-architect op code-niveau."
                }
            },
            {
                "title": "6. Adviesworkflow voor Technisch Sterke IT-Dossiers",
                "durationSec": 75,
                "citation": "Subvention IT WBSO-Protocol",
                "spokenText": (
                    "Volg bij IT-klanten deze vaste vierstappen-aanpak. Plan eerst een diepte-interview met de architect of "
                    "lead developer. Filter ten tweede direct alle configuratie, UI en reguliere DevOps uit de urenraming. "
                    "Kwantificeer ten derde elk knelpunt in harde ICT-termen zoals geheugen, throughput of fouttolerantie. En "
                    "veranker ten vierde de administratie meteen in Jira-epics en Git-branches, zodat bewijslast automatisch "
                    "meeloopt."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Protocol voor IT WBSO-Succes",
                    "subheading": "Van technisch architectuurgesprek naar auditproof Git/Jira-dossier",
                    "items": [
                        {"label": "Stap 1: Architectuur-audit", "value": "CTO-interview", "note": "Vind eigen algoritmen, datastructuren of protocolknelpunten", "tone": "primary"},
                        {"label": "Stap 2: Functiefilter", "value": "UX & API's eruit", "note": "Schrap low-code, styling, PO-uren en standaard integraties", "tone": "warning"},
                        {"label": "Stap 3: Metrieken zetten", "value": "Latency / Memory", "note": "Formuleer het codeprobleem en waarom libraries falen", "tone": "neutral"},
                        {"label": "Stap 4: AI & Bewijslijn", "value": "Module 53 + Git/Jira", "note": "Verdiep op AI/ML-eisen en label Git-commits per S&O-project", "tone": "success"}
                    ],
                    "callout": "Een IT-aanvraag staat of valt met het aantonen van technische onzekerheid in eigen geschreven broncode."
                }
            }
        ],
        "quiz": [
            {
                "question": "Aan welke vormvereiste moet programmatuur volgens RVO altijd voldoen om voor WBSO in aanmerking te komen?",
                "options": [
                    "Het moet geschreven zijn als low-code workflow in Mendix of PowerApps",
                    "De nieuwe werking moet door het eigen team in een formele programmeertaal worden vastgelegd om ICT-technische knelpunten op te lossen",
                    "Er moet een grafische gebruikersinterface (UI) bij worden ontworpen",
                    "De broncode moet open-source gepubliceerd worden"
                ],
                "correct": 1,
                "explanation": "RVO eist dat het ontwikkelde werkingsprincipe in een formele programmeertaal door eigen medewerkers wordt geprogrammeerd en dat daarmee ICT-technische knelpunten worden opgelost.",
                "citation": "Handleiding WBSO 2026 §4.3"
            },
            {
                "question": "Een bedrijf zet zijn verouderde ERP-applicatie één-op-één over van oudere PHP-code naar moderne TypeScript-microservices zonder nieuwe onderliggende werking. Kwalificeert dit?",
                "options": [
                    "Ja, want de programmeertaal en cloudarchitectuur zijn nieuw voor het bedrijf",
                    "Ja, mits de ontwikkelaars senior programmeurs zijn",
                    "Nee, het enkel porten of herschrijven van bestaande functionaliteit zonder technisch nieuw werkingsprincipe is uitgesloten",
                    "Alleen als het bedrijf minder dan 50 werknemers heeft"
                ],
                "correct": 2,
                "explanation": "Refactoring, taalporting en migratie met behoud van bestaande werking en bekende cloudpatronen vormen geen technisch nieuwe programmatuur onder de WBSO.",
                "citation": "Handleiding WBSO 2026 §4.3; RVO ICT-kader"
            },
            {
                "question": "Hoe beoordeelt RVO het gebruik van AI-codeerassistenten (zoals GitHub Copilot of Claude Code) binnen een WBSO-project?",
                "options": [
                    "Alle uren waarin een AI-assistent aanstaat worden automatisch gehalveerd",
                    "Code laten genereren door een AI-assistent is op zich geen S&O; alleen uren waarin het eigen team zelf een technisch knelpunt oplost tellen mee",
                    "Zodra een AI-assistent wordt gebruikt vervalt de gehele WBSO-verklaring",
                    "AI-prompts tellen automatisch als Technisch-Wetenschappelijk Onderzoek"
                ],
                "correct": 1,
                "explanation": "Volgens de 2026/2027 RVO-lijn geldt voor code-assistenten hetzelfde principe: standaardcode genereren is geen S&O, maar het eigen teamwerk aan onopgeloste ICT-knelpunten telt wel mee.",
                "citation": "RVO ICT-beoordelingskader 2026/2027"
            },
            {
                "question": "Welke functies of activiteiten in een Scrum-team moet je bij het opstellen van een IT WBSO-begroting uitsluiten?",
                "options": [
                    "Backend-engineers die een nieuwe encryptie-engine programmeren",
                    "Product Owners, Scrum Masters, UX/UI-designers en reguliere functionele acceptatietests",
                    "Engineers die geautomatiseerde stresstests schrijven om geheugenlekken in de nieuwe engine op te sporen",
                    "Systeemarchitecten die tijdens de bouwfase een nieuw netwerkprotocol uitcoderen"
                ],
                "correct": 1,
                "explanation": "Alleen uren van technici die daadwerkelijk bijdragen aan het oplossen van technische knelpunten (programmeren en knelpuntoplossende testen) kwalificeren; PO's, Scrum Masters, UX-designers en QA-acceptatietests niet.",
                "citation": "Handleiding WBSO 2026 §1.6 & §4.3"
            },
            {
                "question": "Wat is het grootste verschil tussen een 'functionele eis' en een 'technisch ICT-knelpunt' in een WBSO-aanvraag?",
                "options": [
                    "Een functionele eis beschrijft wat de gebruiker ziet of wil ('sneller afrekenen'); een technisch knelpunt verklaart welk onderliggend code-, data- of protocolprobleem dat met gangbare techniek blokkeert",
                    "Functionele eisen krijgen 50% en technische knelpunten 36%",
                    "Functionele eisen hoeven alleen in kwartaal 1 gemeld te worden",
                    "Er is geen verschil; RVO gebruikt beide termen door elkaar"
                ],
                "correct": 0,
                "explanation": "RVO wijst functionele wensen direct af; een aanvraag slaagt pas als het onderliggende ICT-technische probleem (bijv. race conditions, geheugen- of schalingslimieten) concreet wordt benoemd.",
                "citation": "Handleiding WBSO 2026 §4.3"
            },
            {
                "question": "Een SaaS-bedrijf koppelt via officiële API's vier bestaande betaal- en boekhoudpakketten aan een zelfgebouwd React-dashboard. Welk deel kwalificeert standaard voor WBSO?",
                "options": [
                    "Alle uren, omdat er vier API's tegelijk worden gekoppeld",
                    "Alleen de React-frontend schermen",
                    "Standaard API-koppelingen en UI-schermen kwalificeren in principe niet; alleen eventuele zelfgeschreven engines voor bijv. complexe asynchrone conflictresolutie kunnen kwalificeren",
                    "100% van de uren onder Technisch-Wetenschappelijk Onderzoek"
                ],
                "correct": 2,
                "explanation": "Software van anderen koppelen via gedocumenteerde API's en het bouwen van standaard interfaces is geen S&O; pas als het team een eigen technisch knelpunt in code oplost (zoals nieuwe conflictresolutie) telt dat specifieke deel.",
                "citation": "Handleiding WBSO 2026 §4.3"
            }
        ],
        "onePager": [
            {"title": "Kernvereiste IT", "body": "Zelf in formele programmeertaal (Python, Rust, C++, Go, Java e.d.) technische knelpunten in nieuwe code oplossen."},
            {"title": "Uitgesloten Configuratie", "body": "Low-code/no-code, CMS-plugins, ERP-inrichting, HTML/CSS-styling en standaard SaaS/API-koppelingen vallen buiten S&O."},
            {"title": "Geen Refactoring/Porting", "body": "Bestaande code naar een nieuw framework of taal overzetten met gelijk werkingsprincipe is geen S&O."},
            {"title": "AI-Codeerassistenten", "body": "Boilerplate laten genereren door AI telt niet; alleen eigen probleemoplossend codewerk voor onopgeloste knelpunten telt."},
            {"title": "Geldige ICT-Knelpunten", "body": "Latency/throughput-limieten, geheugenbeheer, concurrency, eigen query-optimizers, compressie, cryptografie."},
            {"title": "Teamfilter Scrum", "body": "Alleen devs/architecten met code- & knelpunt-testuren. Geen PO's, Scrum Masters, UX-designers of acceptatietesters."},
            {"title": "Afkaderen redt Beschikking", "body": "Splits functionele klantbouw rigoureus af van de technische R&D-kern om integrale afwijzing te voorkomen."},
            {"title": "Bewijslast in Workflow", "body": "Koppel goedgekeurde S&O-projectnummers direct aan Jira-epics, Git-commits en stresstestlogs (<2 mnd na kwartaal)."}
        ]
    },
    {
        "id": 53,
        "code": "Module 53",
        "scheme": "WBSO",
        "track": "Sectoren & Technische Knelpunten",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Verplichte aanvraag VOORAF",
        "title": "WBSO voor AI, Machine Learning & Data Engineering: Wanneer is Modellen Trainen S&O?",
        "durationSec": 465,
        "durationLabel": "7:45",
        "estManualReadMin": 65,
        "teams": ["IT", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Handleiding WBSO 2026; RVO AI/ICT-sessie sept 2026 & Kamerbrief 15-09-2026",
        "legalBasis": "Art. 1 lid 1 onderdeel n WVA (programmatuurkader voor AI/ML)",
        "context": {
            "policyWhy": (
                "Het aantal AI-gerelateerde WBSO-aanvragen groeide volgens RVO met 77% in vijf jaar, maar het afwijzingsrisico "
                "is hoog omdat de wet nog geen aparte AI-categorie kent: RVO toetst AI streng als 'programmatuur'. Hoewel "
                "het coalitieakkoord 2026 een mogelijke verruiming onderzoekt (Kamerbrief 15 september 2026), geldt voor "
                "2026 en 2027 onverkort dat alleen eigen algoritmische code met ICT-knelpunten kwalificeert."
            ),
            "clientSignals": [
                "\"We bouwen een slimme chatbot bovenop de OpenAI- of Claude-API met RAG op onze PDF's\" → Waarschuwing: prompt engineering en standaard vector-RAG zijn toepassen van andermans AI, geen S&O.",
                "\"Ons team annoteeert en labelt tienduizend röntgenbeelden om een bestaand YOLO-model te fine-tunen\" → Stop: handmatig data verzamelen, opschonen en labelen is nooit S&O; ook standaard fine-tunen niet.",
                "\"We ontwikkelen een eigen multimodale compressie-architectuur om computer vision lokaal op een kleine chip te draaien\" → Topkandidaat: eigen netwerklagen, kwantisatie en geheugenknelpunten in code kwalificeren.",
                "\"We geven €80.000 uit aan cloud GPU-tijd bij AWS/Azure om modellen te trainen\" → Check K&U streng: generieke cloud/SaaS-abonnementen of niet-exclusieve huur kunnen bij onjuiste toerekening afvallen.",
                "\"Ik hoorde dat AI per 2027 automatisch helemaal onder de WBSO valt\" → Corrigeer direct: de Kamerbrief van sept 2026 bevestigt dat er eerst onderzoek loopt en de spelregels in 2027 niet verruimd zijn.",
                "\"We schrijven zelf een probabilistisch datakwaliteits- en active-learning algoritme voor sterk vervuilde sensordata\" → Kansrijk: focus op de wiskundig-programmatische pipelinetechniek."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Edge Computer Vision in MedTech/Industrie",
                    "title": "Eigen modelkwantisatie en custom loss-architectuur op embedded NPU",
                    "sector": "IT / Industriële Vision (regulier)",
                    "investment": "3.600 AI-engineeringuren × €46 t-2 uurloon (€165.600) + €25.200 forfait K&U = €190.800 grondslag (1.400 data-labelinguren vooraf uitgesloten)",
                    "calculation": "1e schijf 36% × €190.800",
                    "outcome": "€68.688 loonheffingskorting voor het zelf programmeren van architectuur-, pruning- en inferentie-algoritmen."
                },
                {
                    "label": "Casus B — LLM-Wrapper vs. Eigen Hybride Graph-Retrieval",
                    "title": "Afkeuring voorkómen door prompt-uren te schrappen en alleen eigen reranking-code in te dienen",
                    "sector": "IT / LegalTech (starter 50%)",
                    "investment": "1.200 uur eigen vector/graph-compressie & deterministische verificatie-engine × €29 (€34.800) + €12.000 forfait = €46.800 grondslag",
                    "calculation": "Starterstarief 50% × €46.800 (800 uur prompt engineering & OpenAI API-integratie geëlimineerd)",
                    "outcome": "€23.400 goedgekeurd WBSO-voordeel op de onderliggende eigen algoritmiek rondom het taalmodel."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Data verzamelen, annoteren en labelen als S&O opvoeren",
                    "risk": "RVO schrapt handmatige datapreparatie, labeling en standaard ETL-scripts resoluut tijdens de inhoudstoets én bij bedrijfsbezoeken.",
                    "recovery": "Neem alleen programmeeruren op voor nieuw ontwikkelde algoritmen die bijv. synthetische data of geautomatiseerde anomalie-detectie in code oplossen."
                },
                {
                    "rank": "#2",
                    "title": "Prompt engineering, API-aanroepen en standaard PyTorch-training claimen",
                    "risk": "Het aanroepen van LLM-API's, standaard RAG-chains of hyperparameter-tuning op bestaande open-source modellen ziet RVO als toepassen, niet ontwikkelen.",
                    "recovery": "Isoleer de eigen ontwikkelde wiskundige/ICT-code: custom loss-functies, nieuw geheugenbeheer, eigen tokenizers of nieuwe hardware-abstracties."
                },
                {
                    "rank": "#3",
                    "title": "Anticiperen op nog niet bestaande 'AI-verruiming'",
                    "risk": "Klanten dienen zwakke AI-trajecten in op basis van politieke aankondigingen uit 2026, terwijl de wet in 2026 en 2027 ongewijzigd streng is.",
                    "recovery": "Toets ieder AI-dossier keihard aan de bestaande programmatuurregels en documenteer vooraf voor elke sprint het code-knelpunt."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Model vs. Toepassing scheiden", "detail": "Bepaal of het team een bestaand model aanroept/fine-tunet (geen S&O) of nieuwe algoritmische architectuur in formele code bouwt."},
                {"step": "2. Datapreparatie & labeling strippen", "detail": "Verwijder uren voor handmatig data verzamelen, annoteren en reguliere ETL uit de WBSO-aanvraag."},
                {"step": "3. AI-knelpunten naar ICT-code vertalen", "detail": "Beschrijf het knelpunt in exacte wiskundige of systeemtechnische code-termen: gradient-instabiliteit, modelgrootte op edge-CPU, custom attention."},
                {"step": "4. Cloud- & compute-kosten afwegen", "detail": "Check of werkelijke K&U voor specifieke R&D-servers zinvol is of dat het schone urenforfait (€10/€4) veiliger en eenvoudiger uitpakt."}
            ],
            "nlBestPractice": (
                "Laat AI-engineers bij het voorbereiden van een WBSO-aanvraag niet het resultaat ('95% nauwkeurige voorspelling') "
                "opschrijven, maar de reden waarom standaard PyTorch-, HuggingFace- of scikit-learn-architecturen wiskundig of "
                "qua rekentijd faalden vóór ze hun eigen code schreven."
            ),
            "stackingLinks": [
                {"label": "Basiskader Software & IT: programmatuur vs. configuratie", "relation": "Vervolgstap", "targetModuleId": 52},
                {"label": "K&U vs. Forfait: pas op met cloud-compute in werkelijke K&U", "relation": "Vervolgstap", "targetModuleId": 57},
                {"label": "Check MIT AI / MIT R&D als aanvulling op WBSO-AI-uren", "relation": "Combineren", "targetModuleId": 105}
            ]
        },
        "scenes": [
            {
                "title": "1. AI-Boom in de WBSO & De Stand van Zaken 2026–2027",
                "durationSec": 75,
                "citation": "RVO AI-beoordelingssessie sept 2026; Kamerbrief 15-09-2026",
                "spokenText": (
                    "Welkom bij Module 53 over AI, Machine Learning en Data Engineering. Het aandeel AI-aanvragen binnen "
                    "de WBSO is in vijf jaar met zevenenzeventig procent gestegen. Toch bestaat er een hardnekkig misverstand "
                    "op de markt: de WBSO kent in 2026 en 2027 nog géén aparte, ruimere AI-regeling. Hoewel de politiek een "
                    "mogelijke verruiming onderzoekt, toetst RVO elk AI-project nog steeds keihard langs de bestaande lat voor "
                    "nieuwe programmatuur."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "AI & Machine Learning onder WBSO 2026–2027",
                    "subheading": "Sterke groei in aanvragen, maar onveranderd streng programmatuurkader",
                    "items": [
                        {"label": "Groei AI-aanvragen", "value": "+77% in 5 jr", "note": "Sterke stijging meldt RVO in sectoroverleg sept 2026", "tone": "primary"},
                        {"label": "Beoordelingskader", "value": "Gewoon Programmatuur", "note": "Geen aparte AI-uitzondering in 2026 en 2027", "tone": "warning"},
                        {"label": "Politieke status", "value": "In onderzoek", "note": "Kamerbrief sept 2026: verruiming nog niet doorgevoerd", "tone": "neutral"},
                        {"label": "Kans op succes", "value": "Alleen eigen code", "note": "Nieuwe algoritmiek/architectuur = ja; API-wrappers = nee", "tone": "success"}
                    ],
                    "callout": "Wacht niet op mogelijke wetswijzigingen: onderbouw AI-projecten nu strikt als zelf geprogrammeerde nieuwe techniek."
                }
            },
            {
                "title": "2. Wanneer is Modellen Trainen & Data Engineering Wél S&O?",
                "durationSec": 85,
                "citation": "Handleiding WBSO 2026 §4.3; RVO Beoordelingskader ICT",
                "spokenText": (
                    "Wanneer mag je het bouwen en trainen van een AI-model wél opvoeren? Alleen als het trainen direct gekoppeld "
                    "is aan een door het team zelf geprogrammeerd technisch knelpunt. Denk aan het ontwerpen van een eigen "
                    "netwerkarchitectuur, een nieuwe verliesfunctie, eigen compressie en kwantisatie om vision-modellen op "
                    "kleine edge-hardware te laten draaien, of wiskundige algoritmen voor extreem ruisvolle datastromen. "
                    "Standaard fine-tunen en handmatig data labelen tellen nóóit."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "WBSO-Grens bij AI, LLM's en Data Engineering",
                    "subheading": "Heldere scheiding tussen S&O-algoritmiek en uitgesloten toepassing",
                    "items": [
                        {"label": "Eigen architectuur / Loss", "value": "S&O-kwalificerend", "note": "Zelf ontwikkelde lagen, kwantisatie of hybride algoritmiek", "tone": "success"},
                        {"label": "API-calls & Prompting", "value": "Uitgesloten", "note": "OpenAI/Anthropic aanroepen of standaard RAG-bouw is toepassen", "tone": "danger"},
                        {"label": "Data Labeling & ETL", "value": "Uitgesloten", "note": "Handmatig data verzamelen, opschonen en annoteren telt niet", "tone": "danger"},
                        {"label": "Standard Model Tuning", "value": "Uitgesloten", "note": "Bestaand YOLO/BERT-model hertrainen met standaard hyperparameters", "tone": "warning"}
                    ],
                    "callout": "Bij AI-oplossingen om een externe API heen kan alléén het eigen technisch nieuwe code-onderdeel (zoals eigen verificatie) tellen."
                }
            },
            {
                "title": "3. Klantsignalen in AI- & Data-Science Gesprekken",
                "durationSec": 75,
                "citation": "Subvention AI-Adviespraktijk",
                "spokenText": (
                    "Luister bij AI-bedrijven door de buzzwords heen. Zegt een ondernemer: we bouwen RAG op onze bedrijfsdocumenten "
                    "met GPT, vraag dan meteen wat ze zélf aan nieuwe algoritmen programmeren — meestal is dat nul en voorkom "
                    "je een kansloze aanvraag. Vertelt een computer-visionbedrijf dat ze vijftigduizend beelden handmatig "
                    "labelen, streep die uren direct weg. En check kritisch wat ze met dure AWS GPU-rekeningen doen."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "AI-Klantsignalen Vertalen naar WBSO-Realiteit",
                    "subheading": "Doorzie de hype en vind het echte wiskundig-programmatische werk",
                    "items": [
                        {"label": "\"RAG-chatbot op de OpenAI-API\"", "value": "Standaardtoepassing", "note": "Prompting en vector-DB aansluiten is geen S&O", "tone": "danger"},
                        {"label": "\"Tienduizend beelden annoteren\"", "value": "Uren schrappen", "note": "Data labeling/collectie is uitgesloten; active-learning code evt. wel", "tone": "danger"},
                        {"label": "\"Eigen NPU-kwantisatie in C++/CUDA\"", "value": "Sterk S&O-dossier", "note": "Hardware-nabij programmeren tegen nauwkeurigheidsverlies", "tone": "success"},
                        {"label": "\"€80k aan cloud GPU-facturen\"", "value": "Forfait vs. K&U toets", "note": "SaaS/niet-exclusieve cloudkosten vallen bij K&U vaak af; wees scherp", "tone": "warning"}
                    ],
                    "callout": "Vraag elke AI-lead: 'Welke regels code schrijven jullie die in geen enkel open-source paper of library al bestaan?'"
                }
            },
            {
                "title": "4. Twee AI-Cases: Edge Computer Vision & LegalTech Engine",
                "durationSec": 80,
                "citation": "Subvention Praktijkberekeningen AI",
                "spokenText": (
                    "Bekijk hoe goed de som uitpakt als je AI-dossiers scherp opschoont. In Casus A schrappen we bij een "
                    "industrieel visionbedrijf veertienhonderd labeluren, maar bouwen de engineers wel zesendertighonderd "
                    "uur aan eigen kwantisatie- en verliesfuncties in C++ en CUDA: goed voor achtenzestigduizend "
                    "zeshonderdachtentachtig euro voordeel. In Casus B houdt een LegalTech-starter van tweeduizend uur "
                    "twaalfhonderd uur over voor eigen grafengebaseerde verificatie-code: drieëntwintigduizend vierhonderd euro cash."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "AI-Cases: Vooraf Schonen = Maximaal Succes",
                    "subheading": "Netto opbrengst na het schrappen van data labeling en prompt engineering",
                    "items": [
                        {"label": "Edge Vision (3.600 u × €46 + €25,2k forfait)", "value": "€190.800 grondslag", "note": "1.400 uur annotatie en datasetbouw vooraf verwijderd", "tone": "primary"},
                        {"label": "Voordeel Edge Vision (36%)", "value": "€68.688", "note": "Waterdicht gericht op CUDA/kwantisatie-algoritmiek", "tone": "success"},
                        {"label": "LegalTech starter (1.200 u × €29 + €12k forfait)", "value": "€46.800 grondslag", "note": "800 uur LLM-prompts geschrapt; eigen verificatie over", "tone": "neutral"},
                        {"label": "Voordeel LegalTech (50% starter)", "value": "€23.400", "note": "Geen afwijzing op 'aanroepen van externe AI-API'", "tone": "success"}
                    ],
                    "callout": "Een zuivere AI-aanvraag zonder label- en prompturen overleeft zowel de beoordelaar vooraf als het latere RVO-bedrijfsbezoek."
                }
            },
            {
                "title": "5. Drie Fatale AI-Valkuilen bij RVO",
                "durationSec": 75,
                "citation": "RVO Afwijzingen & S&O-Controles AI",
                "spokenText": (
                    "Wat zien we het vaakst misgaan bij AI-bedrijven? Op nummer één: data verzamelen, opschonen en handmatig "
                    "labelen toch meenemen in de urenregistratie — bij controle een directe correctie. Op nummer twee: een "
                    "aanvraag baseren op het trainen van standaard open-source modellen of prompt engineering rond externe API's. "
                    "En op nummer drie: blind varen op politieke berichten dat AI binnenkort vanzelf onder de WBSO valt."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Valkuilen bij AI & Data Science",
                    "subheading": "Fouten die leiden tot afwijzing vooraf of terugvordering achteraf",
                    "items": [
                        {"label": "#1 Data Labeling in uren", "value": "Directe schrapping", "note": "Annotatie en dataset-schoonmaak zijn routinematige voorbereiding", "tone": "danger"},
                        {"label": "#2 Wrapper / Standard Fit", "value": "Geen technisch nieuw S&O", "note": "OpenAI-API aanroepen of PyTorch fitten zonder eigen code faalt", "tone": "danger"},
                        {"label": "#3 Wachten op AI-versoepeling", "value": "Huidig recht geldt", "note": "In 2026–2027 toetst RVO nog volledig op strikte code-knelpunten", "tone": "warning"}
                    ],
                    "callout": "Check bij cloud-compute (GPU-huur) altijd eerst of het K&U-forfait (€10/€4) niet minder auditrisico oplevert!"
                }
            },
            {
                "title": "6. Adviesworkflow: Van AI-Model naar Auditproof WBSO & MIT",
                "durationSec": 80,
                "citation": "Subvention AI-Subsidiestrategie",
                "spokenText": (
                    "Pas daarom deze vierstappenworkflow toe bij AI-klanten. Scheid eerst het aanroepen van bestaande modellen "
                    "van zelfgeschreven algoritmen. Streep ten tweede alle data-annotatie en handmatige ETL weg. Vertaal ten "
                    "derde de overgebleven problemen naar exacte wiskundige of systeemtechnische code-termen zoals custom "
                    "verliesfuncties of geheugenlimieten. En kijk tot slot of MIT R&D of MIT AI als cash-subsidie naast de "
                    "WBSO past voor de bredere projectkosten."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Adviesworkflow AI- & Data-Dossiers",
                    "subheading": "Maximale WBSO-zekerheid gecombineerd met aanvullende AI-subsidies",
                    "items": [
                        {"label": "Stap 1: Code vs. API", "value": "Eigen algoritme", "note": "Isoleer eigen modelcode, loss-functies of retrieval-engines", "tone": "primary"},
                        {"label": "Stap 2: Datafilter", "value": "Geen labeling-uren", "note": "Sluit handmatige annotatie en standaard ETL consequent uit", "tone": "warning"},
                        {"label": "Stap 3: Code-knelpunt", "value": "CUDA / Latency / Math", "note": "Toon aan waarom standaard libraries (PyTorch/HF) niet voldoen", "tone": "neutral"},
                        {"label": "Stap 4: K&U & Stapeling", "value": "Forfait + MIT R&D", "note": "Combineer WBSO-kern met MIT R&D (Module 105) voor bredere kosten", "tone": "success"}
                    ],
                    "callout": "Let op: de WBSO dekt je programmeer-knelpunt, terwijl een regeling als MIT R&D ook bredere systeemintegratie kan financieren."
                }
            }
        ],
        "quiz": [
            {
                "question": "Hoe beoordeelt RVO in 2026 en 2027 WBSO-aanvragen voor AI- en Machine Learning-projecten?",
                "options": [
                    "Er gelden aparte, soepelere AI-regels waardoor elk AI-model automatisch kwalificeert",
                    "AI valt automatisch onder Technisch-Wetenschappelijk Onderzoek (TWO)",
                    "Er zijn nog geen aparte AI-regels: RVO beoordeelt AI strikt als programmatuur waarbij het team in eigen code een technisch knelpunt moet oplossen",
                    "AI-projecten zijn sinds 2026 volledig uitgesloten van WBSO"
                ],
                "correct": 2,
                "explanation": "Ondanks aangekondigd onderzoek naar verruiming (Kamerbrief 15 sept 2026) kent de WBSO in 2026–2027 geen aparte AI-regels en geldt het strenge programmatuurkader.",
                "citation": "RVO AI-kader 2026/2027; Kamerbrief 15-09-2026"
            },
            {
                "question": "Een bedrijf bouwt een kennisassistent door documenten te vectoriseren en via de API van een extern taalmodel antwoorden te genereren (standaard RAG + prompt engineering). Kwalificeert dit voor WBSO?",
                "options": [
                    "Ja, want de antwoorden voor eindgebruikers zijn nieuw",
                    "Nee, het aanroepen van bestaande AI-API's en toepassen van standaard RAG-pipelines zonder eigen code-knelpunt is software toepassen, geen S&O",
                    "Alleen als het bedrijf meer dan €10.000 aan API-tokens betaalt",
                    "Ja, mits het bedrijf een startende B.V. is"
                ],
                "correct": 1,
                "explanation": "Het aanroepen van een bestaande AI-dienst via een API of prompt engineering is geen eigen programmatuurontwikkeling; hooguit nieuw geprogrammeerde algoritmiek rondom het systeem bij een aantoonbaar ICT-knelpunt kan kwalificeren.",
                "citation": "Handleiding WBSO 2026 §4.3"
            },
            {
                "question": "Welke uren binnen een computer-visionproject worden door RVO tijdens een audit vrijwel altijd direct geschrapt?",
                "options": [
                    "Uren voor het programmeren van een eigen kwantisatie-algoritme voor een edge-NPU",
                    "Uren voor het verzamelen, opschonen en handmatig labelen/annoteren van trainingsbeelden",
                    "Uren voor het schrijven van een eigen custom loss-functie om gradient-explosie op te lossen",
                    "Uren voor het in C++ implementeren van een nieuw ruisfilter voor inferentie"
                ],
                "correct": 1,
                "explanation": "Het verzamelen, opschonen en handmatig labelen van trainingsdata geldt als voorbereidend of routinematig werk en vormt geen Speur- en Ontwikkelingswerk.",
                "citation": "RVO ICT/AI Praktijkkader 2026"
            },
            {
                "question": "Wanneer kan het trainen van een machine learning model wél onderdeel zijn van een goedgekeurd WBSO-project?",
                "options": [
                    "Zodra een bedrijf nieuwe bedrijfsdata in een bestaand scikit-learn of YOLO-model stopt",
                    "Wanneer het trainen onlosmakelijk deel uitmaakt van het oplossen van een zelf geprogrammeerd ICT-knelpunt (zoals nieuwe netwerkarchitectuur, custom loss of stabiliteitsprobleem)",
                    "Alleen wanneer het model op eigen lokale servers en niet in de cloud getraind wordt",
                    "Elke keer als de nauwkeurigheid boven de 90% moet komen"
                ],
                "correct": 1,
                "explanation": "Hertrainen met standaardtechnieken telt niet; pas als het team zelf nieuwe algoritmen of modelarchitecturen codeert omdat bestaande technieken een aantoonbaar technisch knelpunt niet oplossen, telt het bijbehorende R&D-testwerk mee.",
                "citation": "Handleiding WBSO 2026; RVO sept 2026"
            },
            {
                "question": "Met welk percentage nam het aantal AI-gerelateerde projecten in WBSO-aanvragen over vijf jaar toe volgens RVO-cijfers?",
                "options": [
                    "15%",
                    "36%",
                    "77%",
                    "120%"
                ],
                "correct": 2,
                "explanation": "Tijdens het RVO-overleg in september 2026 meldde RVO een stijging van 77% in AI-gerelateerde WBSO-aanvragen ten opzichte van vijf jaar eerder.",
                "citation": "RVO ICT-overleg 22-09-2026"
            },
            {
                "question": "Welke combinatie-aanpak adviseer je als een AI-startup naast een kernalgoritme ook veel uren maakt voor marktvalidatie, data-labeling en gebruikersapplicatiebouw?",
                "options": [
                    "Alle uren onder de WBSO brengen onder een brede omschrijving",
                    "Alleen het zuivere code- en algoritme-knelpunt in de WBSO opnemen, en voor bredere experimentele ontwikkeling/consortiumkosten kijken naar MIT R&D of MIT Haalbaarheid",
                    "De data-labeling als werkelijke kosten en uitgaven in de WBSO opvoeren",
                    "Wachten met aanvragen totdat het kabinet een AI-verruiming invoert"
                ],
                "correct": 1,
                "explanation": "Door de WBSO strikt zuiver te houden op eigen code-knelpunten voorkom je afwijzing, terwijl regelingen als MIT (Haalbaarheid of R&D-samenwerking) wél ruimte bieden voor bredere haalbaarheid of prototypebouw.",
                "citation": "Subvention AI-Subsidiestrategie; RVO.nl"
            }
        ],
        "onePager": [
            {"title": "Geen Aparte AI-Regel", "body": "In 2026 en 2027 toetst RVO AI- en ML-projecten onverkort onder het reguliere programmatuurkader."},
            {"title": "Wrapper & RAG = Uitgesloten", "body": "Externe LLM-API's aanroepen, prompts schrijven of standaard vector-RAG koppelen is toepassen, geen S&O."},
            {"title": "Data Labeling = 0% WBSO", "body": "Handmatig verzamelen, opschonen en annoteren van trainingsdata kwalificeert nooit als S&O-uren."},
            {"title": "Wat Kwalificeert Wel?", "body": "Zelf geprogrammeerde architecturen, custom loss-functies, compressie/kwantisatie voor edge-chips en eigen datapipelines."},
            {"title": "Trainen alleen bij Knelpunt", "body": "Standaard fine-tuning telt niet; wel iteratief testen van nieuw ontwikkelde algoritmiek op wiskundige/ICT-knelpunten."},
            {"title": "Politieke Status (Sept '26)", "body": "Kamerbrief 15-09-2026 onderzoekt afbakening software/AI, maar voor 2027 geldt géén verruiming: bouw dossiers op bestaand recht."},
            {"title": "Cloud GPU Voorzichtigheid", "body": "Toets werkelijke cloud/compute-uitgaven streng aan 'uitsluitend dienstbaar'; vaak is het schone K&U-forfait (€10/€4) veiliger."},
            {"title": "Slim Stapelen met MIT", "body": "Gebruik WBSO voor het harde algoritmische kernwerk en MIT Haalbaarheid / MIT R&D voor bredere validatie en samenwerking."}
        ]
    },
    {
        "id": 54,
        "code": "Module 54",
        "scheme": "WBSO",
        "track": "Sectoren & Technische Knelpunten",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Verplichte aanvraag VOORAF",
        "title": "WBSO in Maakindustrie, Machinebouw & Mechatronica: Prototypes & Fysieke Knelpunten",
        "durationSec": 455,
        "durationLabel": "7:35",
        "estManualReadMin": 62,
        "teams": ["Industrie", "Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Handleiding WBSO 2026 §1.4.1, §4.1–4.2 & Bijlage B; Handleiding 2027 §4.4 (Prototypes)",
        "legalBasis": "Art. 1 lid 1 onderdeel n WVA; Besluit S&O-afdrachtvermindering (fysiek product & productieproces)",
        "context": {
            "policyWhy": (
                "In de Nederlandse maakindustrie en mechatronica vormt de WBSO het financiële smeermiddel voor nieuwe machines, "
                "sensoren, matrijzen en geautomatiseerde productielijnen. Juist hier maken twee afbakeningsregels het "
                "verschil tussen een veilige beschikking en een forse auditcorrectie: het onderscheid tussen klantspecifieke "
                "engineering en technisch nieuwe werking, én de strenge prototyperegel rondom gebruikerswaarde."
            ),
            "clientSignals": [
                "\"We bouwen bij een klant een nieuwe verpakkingsmachine; het eerste exemplaar geldt toch als prototype voor WBSO?\" → Alert! Als de eerste machine verkocht of commercieel ingezet wordt heeft deze 'gebruikerswaarde': de bouwuren zijn uitgesloten, alleen de R&D-testuren en het voorafgaande ontwerp tellen!",
                "\"Onze constructeurs tekenen elke nieuwe klantspecifieke transportband in SolidWorks\" → Let op: maatvoering aanpassen of standaardonderdelen in CAD samenstellen zonder nieuw fysisch werkingsprincipe is reguliere engineering.",
                "\"We ontwikkelen een volledig nieuwe lasergestuurde micro-sorteerunit, maar kampen met thermische drift en trillingen\" → Klassiek WBSO-goud: duidelijke fysieke knelpunten in mechanica, optica en besturing.",
                "\"We willen ons eigen fabriekssysteem automatiseren met een nieuw robot-grijpproces voor slappe producten\" → Sterk productieproces-project: nieuw technisch proces binnen eigen fabriek kwalificeert.",
                "\"De materialen voor onze vernietigende proefopstelling kosten €95.000\" → Check werkelijke K&U: een puur testmodel zonder commerciële gebruikerswaarde komt wél met bouwuren én verbruiksmaterialen in aanmerking!",
                "\"De klant betaalt ons op nacalculatie voor alle R&D-uren aan zijn prototype\" → Let op: dat de opdrachtgever betaalt staat WBSO op zich niet in de weg (mits eigen R&D-werk), maar als het prototype zelf wordt geleverd heeft het wél gebruikerswaarde!"
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Mechatronische Proefopstelling (zonder gebruikerswaarde)",
                    "title": "Nieuw piëzo-actuatorsysteem met destructieve testopstelling in eigen R&D-lab",
                    "sector": "Industrie / Mechatronica (regulier)",
                    "investment": "3.800 S&O-uren × €49 t-2 uurloon (€186.200) + €92.000 werkelijke S&O-materialen (proefopstelling blijft onverkoopbaar testrig) = €278.200 grondslag",
                    "calculation": "1e schijf 36% × €278.200",
                    "outcome": "€100.152 directe loonheffingskorting, inclusief volledige bouw- en materiaalkosten van de testopstelling."
                },
                {
                    "label": "Casus B — Eerste Verkochte Machine ('First-of-a-Kind' met gebruikerswaarde)",
                    "title": "Zuiver scheiden van R&D-ontwerp & testuren versus uitgesloten werkplaatsbouw",
                    "sector": "Industrie / Machinebouw (regulier)",
                    "investment": "1.600 R&D-ontwerp- en testuren × €44 (€70.400) + €16.000 forfait K&U = €86.400 grondslag (1.100 reguliere bouw-/montage-uren vooraf geëlimineerd)",
                    "calculation": "1e schijf 36% × €86.400 (veiliggesteld ondanks verkoop van het eerste exemplaar aan de klant)",
                    "outcome": "€31.104 WBSO-voordeel zonder dat de RVO-controleur de bouwuren van de verkochte machine achteraf terugvordert."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Bouwuren van een verkoopbaar 'prototype' (met gebruikerswaarde) meenemen",
                    "risk": "Zodra een prototype wordt verkocht, als showmodel of productiemachine wordt ingezet — óók gratis — heeft het gebruikerswaarde en schrapt RVO alle bouw- en assemblage-uren.",
                    "recovery": "Splits altijd expliciet tussen ontwerp/calculatie/R&D-testen (wél S&O) en de fysieke productie-/assemblage-uren van de verkoopbare machine (géén S&O), of bouw eerst een puur sloop-/labprototype."
                },
                {
                    "rank": "#2",
                    "title": "Klantgebonden engineering en CAD-tekenwerk als S&O opvoeren",
                    "risk": "Bestaande modules schalen, beugels verplaatsen of standaard PLC-blokken programmeren volgens klantspecificatie kent geen technisch knelpunt en wordt afgewezen.",
                    "recovery": "Focus de aanvraag op één generieke technische blokkade (zoals cavitatie, speling, thermische uitzetting of nieuw spuitgietprincipe) en houd routinematig CAD-werk erbuiten."
                },
                {
                    "rank": "#3",
                    "title": "Productieproces-eisen verwarren met aankoop van een nieuwe machine",
                    "risk": "Alleen een moderne CNC-bank kopen en inregelen is géén eigen ontwikkeld fysiek productieproces; alleen het eigen ontwikkelen van een technisch nieuw procesprincipe telt.",
                    "recovery": "Toon aan welke fysisch-mechanische aanpassingen en eigen besturingstechniek nodig zijn om een nog niet bestaand bewerkingsproces werkend te krijgen."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Fysieke werkingsprincipes inventariseren", "detail": "Loop met de R&D-constructeur door waar mechanica, elektronica, thermodynamica of materiaalkunde elkaar tegenwerken."},
                {"step": "2. Gebruikerswaardetoets op prototypes", "detail": "Vraag keihard: wordt dit prototype ooit verkocht, verhuurd of ingezet in productie? Zo ja: schrap de bouwuren en claim alleen ontwerp + testuren."},
                {"step": "3. Test- & meetprotocollen scheiden", "detail": "Scheid werkplaatsmontage en standaard kwaliteitstesten van iteratieve R&D-metingen die het technische knelpunt bewijzen."},
                {"step": "4. Kosten & Uitgaven slim kiezen", "detail": "Weeg bij dure testmaterialen werkelijke K&U af (mits 100% zonder gebruikerswaarde) of kies bij verkoopbare demo's voor forfait €10/€4."}
            ],
            "nlBestPractice": (
                "Laat machinebouwers bij elke 'first-of-a-kind' klantmachine op de werkorder drie codes aanmaken: Engineering/R&D, "
                "Productie/Montage (geen WBSO) en Technische Test/Validatie (wel WBSO); dat bespaart bij een RVO-bezoek direct "
                "discussie over de prototyperegel."
            ),
            "stackingLinks": [
                {"label": "Check wanneer werkelijke K&U (materialen/testrigs) loont", "relation": "Vervolgstap", "targetModuleId": 57},
                {"label": "Scherpe knelpuntformulering volgens RVO 4-stappenmethode", "relation": "Vervolgstap", "targetModuleId": 56},
                {"label": "Combineer mechanische innovatie met DEI+ pilot of EIA", "relation": "Combineren", "targetModuleId": 81}
            ]
        },
        "scenes": [
            {
                "title": "1. Fysiek Product & Productieproces in de Maakindustrie",
                "durationSec": 75,
                "citation": "Handleiding WBSO 2026 §1.4.1 & §4.1–4.2",
                "spokenText": (
                    "Welkom bij Module 54 over WBSO in de maakindustrie, machinebouw en mechatronica. Dit is de bakermat van de "
                    "WBSO, met twee rijke categorieën: het ontwikkelen van technisch nieuwe fysieke producten of onderdelen, en "
                    "het ontwikkelen van technisch nieuwe fysieke productieprocessen. Maar let op: juist de combinatie van "
                    "ontwerpen, werkplaatsbouw en klantmachines levert in de praktijk een cruciale valkuil rondom prototypes "
                    "en gebruikerswaarde op."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Maakindustrie & Mechatronica onder de WBSO",
                    "subheading": "Productontwikkeling, nieuwe productieprocessen en de prototypelijn",
                    "items": [
                        {"label": "Fysiek product", "value": "Nieuwe werking", "note": "Mechanica, mechatronica, elektronica, matrijzen & sensoren", "tone": "primary"},
                        {"label": "Productieproces", "value": "Eigen procesinnovatie", "note": "Nieuw eigen las-, spuitgiet-, of assemblagetechniek", "tone": "success"},
                        {"label": "Prototype zonder waarde", "value": "Bouw + Testen + Mat.", "note": "Lab/sloopopstelling: uren én verbruiksmaterialen toegestaan", "tone": "success"},
                        {"label": "Prototype met waarde", "value": "Géén bouwuren!", "note": "Verkoopbaar exemplaar: alleen ontwerp & testuren tellen", "tone": "danger"}
                    ],
                    "callout": "De Handleiding WBSO 2027 verduidelijkt (§1.4.1 & §4.4) de uniforme lijn voor prototypes met en zonder gebruikerswaarde."
                }
            },
            {
                "title": "2. De Prototyperegel: Gebruikerswaarde is Doorslaggevend",
                "durationSec": 85,
                "citation": "Handleiding WBSO 2026 §1.4.1 & Bijlage B; Handleiding 2027 §4.4",
                "spokenText": (
                    "Wat betekent 'gebruikerswaarde' precies volgens RVO? Een prototype heeft gebruikerswaarde zodra het een "
                    "commerciële betekenis heeft of als bedrijfsmiddel wordt ingezet — bijvoorbeeld omdat de machine na het "
                    "testen wordt verkocht, verhuurd of voor dienstverlening aan klanten wordt gebruikt, zélfs zonder betaling. "
                    "In dat geval vallen de bouw- en assemblage-uren én aanschafkosten buiten de WBSO! Maar let op: ontwerpuren "
                    "en testuren die bewijzen of het principe werkt, tellen in béide gevallen wél mee."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Prototypes Met vs. Zonder Gebruikerswaarde",
                    "subheading": "Exact onderscheid voor uren en kosten in de werkplaats",
                    "items": [
                        {"label": "Testopstelling (lab/sloop)", "value": "0% gebruikerswaarde", "note": "Ontwerp, bouw, testen én materialen (geen duurzaam middel) = S&O", "tone": "success"},
                        {"label": "First-of-a-kind verkocht", "value": "Wel gebruikerswaarde", "note": "Bouw-/montage-uren uitgesloten; ontwerp & R&D-testen wél S&O", "tone": "warning"},
                        {"label": "Inzet in eigen fabriek", "value": "Bedrijfsmiddel", "note": "Wordt prototype productielijn? Dan vervallen bouwuren als S&O", "tone": "danger"},
                        {"label": "Opbrengstverrekening", "value": "K&U-correctie", "note": "Bij verkoop van restmateriaal opbrengst aftrekken van werkelijke K&U", "tone": "neutral"}
                    ],
                    "callout": "Testuren om het werkingsprincipe aan te tonen kwalificeren altijd — ongeacht of de machine daarna verkocht wordt."
                }
            },
            {
                "title": "3. Klantsignalen in de Machinebouw & Mechatronica",
                "durationSec": 75,
                "citation": "Subvention Industrie-Adviespraktijk",
                "spokenText": (
                    "In de fabriekshal hoor je direct of een project echt S&O is. Zegt een constructeur dat ze iedere "
                    "klantorder net iets langer of breder tekenen in SolidWorks, dan is dat reguliere maatwerk-engineering. "
                    "Maar zodra hij begint over resonantie bij hogere snelheden, onvoorspelbare spuitgietkrimp, vacuümlekkage "
                    "of nieuwe sensorfusie tegen thermische drift, dan heb je glasheldere fysieke knelpunten te pakken."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Signalen op de Tekenafdeling & Werkvloer",
                    "subheading": "Onderscheid standaard engineering van fysiek S&O-werk",
                    "items": [
                        {"label": "\"Klantorders schalen in CAD\"", "value": "Standaard engineering", "note": "Maatvoering en beugels aanpassen zonder nieuw principe = nee", "tone": "danger"},
                        {"label": "\"Resonantie, drift of krimp\"", "value": "Fysiek knelpunt", "note": "Direct vertalen naar mechanisch-thermische onzekerheid", "tone": "success"},
                        {"label": "\"Eerste machine gaat naar klant\"", "value": "Gebruikerswaarde!", "note": "Knip werkplaatsmontage eruit; behoud ontwerp en R&D-testuren", "tone": "warning"},
                        {"label": "\"Proefopstelling van €95k slopen\"", "value": "Check werkelijke K&U", "note": "Zonder gebruikerswaarde zijn proefmaterialen vaak aftrekbaar", "tone": "primary"}
                    ],
                    "callout": "Vraag altijd door: blijft het gebouwde model in het testhok als afval staan, of gaat het ooit draaien bij een klant?"
                }
            },
            {
                "title": "4. Twee Industriële Cases: Lab-Testrig vs. Klantmachine",
                "durationSec": 75,
                "citation": "Subvention Rekenvoorbeelden Industrie",
                "spokenText": (
                    "Laten we het financiële effect vergelijken. In Casus A bouwt een mechatronicabedrijf een puur lab-testrig "
                    "voor een piëzo-actuator dat na destructieve duurtesten onbruikbaar is. Alle achtendertighonderd uren "
                    "plus tweeënnegentigduizend euro aan proefmaterialen mogen mee: honderdduizend honderdtweeënvijftig euro "
                    "voordeel. In Casus B wordt de eerste machine wel verkocht. We knippen elfhonderd montage-uren eruit "
                    "en houden zestienhonderd ontwerp- en testuren over: eenendertigduizend honderdvier euro veilig voordeel."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Maakcases: Destructief Testrig vs. Verkochte Prototype-Machine",
                    "subheading": "Hoe de prototyperegel de aanvraagstrategie én het voordeel bepaalt",
                    "items": [
                        {"label": "Testrig Lab (3.800 u × €49 + €92k K&U)", "value": "€278.200 grondslag", "note": "Geen gebruikerswaarde: bouwuren + materialen toegestaan", "tone": "primary"},
                        {"label": "Netto voordeel Testrig (36%)", "value": "€100.152", "note": "Inclusief materiaalkosten van vernietigde proefopstelling", "tone": "success"},
                        {"label": "Verkochte 1e machine (1.600 u × €44 + €16k)", "value": "€86.400 grondslag", "note": "1.100 montage-uren geschrapt wegens gebruikerswaarde", "tone": "neutral"},
                        {"label": "Veiliggesteld voordeel (36%)", "value": "€31.104", "note": "Ontwerp + testuren staan als een huis bij RVO-controle", "tone": "success"}
                    ],
                    "callout": "Bouw bij twijfel eerst een kale subsysteem-proefopstelling zónder ombouw naar klantmachine: zo kwalificeren ook bouwuren en materialen."
                }
            },
            {
                "title": "5. Drie Kostbare Valkuilen in de Maakindustrie",
                "durationSec": 70,
                "citation": "RVO Bedrijfsbezoeken Machinebouw",
                "spokenText": (
                    "De drie klassieke fouten in de maakindustrie kosten bij controle tienduizenden euro's. Nummer één: "
                    "monteurs die bouwen aan de allereerste klantmachine schrijven doodleuk WBSO-uren, terwijl de machine "
                    "daarna gefactureerd wordt. Nummer twee: regulier SolidWorks-tekenwerk en standaard bedradingsschema's "
                    "opvoeren. En nummer drie: denken dat het kopen en inregelen van een nieuwe machine al een S&O-productieproces is."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Valkuilen in Maakindustrie & Machinebouw",
                    "subheading": "Waar RVO-inspecteurs bij fabriekscontroles direct op inzoomen",
                    "items": [
                        {"label": "#1 Verkochte 'prototypes'", "value": "Bouwuren geschrapt", "note": "Verkoop of inzet bij klant betekent gebruikerswaarde = geen bouwuren", "tone": "danger"},
                        {"label": "#2 Standaard CAD-tekenwerk", "value": "Reguliere engineering", "note": "Maatvoering, standaard frames en klantaanpassingen zijn geen S&O", "tone": "danger"},
                        {"label": "#3 Machine kopen ≠ Proces-S&O", "value": "Alleen nieuw principe", "note": "Inregelen van gekochte CNC/robot is pas S&O bij eigen nieuw proces", "tone": "warning"}
                    ],
                    "callout": "Controleer bij RVO-audits ook de facturatielijst: als serienummer 001 op een verkoopfactuur staat, vraagt de inspecteur direct naar bouw- vs. testuren."
                }
            },
            {
                "title": "6. Adviesworkflow: Werkorders Splitsen & Subsidiestapeling",
                "durationSec": 75,
                "citation": "Subvention Industrie WBSO-Protocol",
                "spokenText": (
                    "Werk bij maakbedrijven met deze vier vaste stappen. Vertaal eerst samen met de hoofdingenieur het "
                    "fysieke probleem naar materiaalkunde, thermodynamica of regeltechniek. Doe ten tweede de harde "
                    "gebruikerswaardecheck per deelproject. Richt ten derde aparte werkordercodes in voor R&D-ontwerp, "
                    "werkplaatsmontage en testvalidatie. En koppel de WBSO ten vierde aan DEI+ voor dure pilotlijnen of aan "
                    "EIA voor energiezuinige productieapparatuur."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Industrie-Workflow: Werkorders & Kapitaalstapeling",
                    "subheading": "Van fysiek knelpunt tot auditproof urenscheiding en investeringssteun",
                    "items": [
                        {"label": "Stap 1: Fysiek Principe", "value": "Mechanica / Thermo", "note": "Benoem het fysische of mechatronische knelpunt scherp", "tone": "primary"},
                        {"label": "Stap 2: Prototypecheck", "value": "Gebruikerswaarde?", "note": "Verkochte machine = knip bouwuren uit; testrig = alles mee", "tone": "warning"},
                        {"label": "Stap 3: ERP-Werkorders", "value": "Ontwerp vs. Montage", "note": "Scheid R&D-ontwerp, bouw en R&D-testen strak in urenregistratie", "tone": "neutral"},
                        {"label": "Stap 4: Hardware-Steun", "value": "K&U + DEI+ / EIA", "note": "Check K&U voor testopstelling, DEI+ voor pilots en EIA voor machines", "tone": "success"}
                    ],
                    "callout": "Let op: de WBSO sluit aanschaf van productiemachines zonder exclusieve S&O uit, maar daarvoor bestaan EIA en DEI+!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Wanneer heeft een prototype volgens RVO 'gebruikerswaarde' en wat is het directe gevolg voor de WBSO?",
                "options": [
                    "Alleen als het prototype meer dan €250.000 kost; dan geldt de 2e schijf",
                    "Als het commerciële betekenis heeft (verkocht, verhuurd of voor dienstverlening aan klanten ingezet) of als bedrijfsmiddel wordt gebruikt; de bouwuren en aanschafkosten vallen dan buiten de WBSO",
                    "Zodra een prototype werkt vervalt automatisch het hele WBSO-project inclusief ontwerpuren",
                    "Gebruikerswaarde geldt alleen voor software en niet voor fysieke machines"
                ],
                "correct": 1,
                "explanation": "Een prototype met (potentiële) gebruikerswaarde sluit bouw- en productie-uren uit; ontwerpuren en testuren die nodig zijn om de technische werking te bewijzen blijven wél subsidiabel.",
                "citation": "Handleiding WBSO 2026 §1.4.1 & Bijlage B; Handleiding 2027 §4.4"
            },
            {
                "question": "Een machinebouwer ontwikkelt een technisch nieuw vulprincipe en bouwt één eerste machine die direct na testen (gratis of betaald) bij een launching customer blijft staan. Welke uren mogen mee in de WBSO?",
                "options": [
                    "Alle ontwerp-, werkplaatsbouw-, montage- en testuren",
                    "Helemaal niets omdat de machine bij een klant wordt geplaatst",
                    "De R&D-ontwerpuren en de testuren om het nieuwe werkingsprincipe aan te tonen — maar niet de werkplaatsbouw- en montage-uren",
                    "Alleen de uren voor het schrijven van de gebruikershandleiding"
                ],
                "correct": 2,
                "explanation": "Ook bij gratis plaatsing bij een klant voor dienstverlening heeft het prototype commerciële gebruikerswaarde; de bouwuren vallen weg, maar ontwerp- en R&D-testuren blijven wel S&O.",
                "citation": "Handleiding WBSO 2026 §1.4.1"
            },
            {
                "question": "Wanneer zijn zowel de bouwuren als de verbruikte materialen van een fysiek testmodel volledig toegestaan onder de WBSO?",
                "options": [
                    "Als het testmodel binnen zes maanden wordt verkocht met korting",
                    "Wanneer het gaat om een puur proefmodel of destructieve testopstelling zonder (potentiële) gebruikerswaarde, dat uitsluitend dienstbaar is aan eigen S&O",
                    "Altijd als de machinebouwer minder dan 50 medewerkers heeft",
                    "Alleen als het materiaal staal of aluminium is"
                ],
                "correct": 1,
                "explanation": "Heeft een proefopstelling geen gebruikerswaarde (niet verkoopbaar en niet als bedrijfsmiddel inzetbaar), dan tellen zowel de bouwuren als de daaraan verbruikte S&O-materialen en -kosten.",
                "citation": "Handleiding WBSO 2026 §1.4.1 & §1.5.2"
            },
            {
                "question": "Welke activiteit op een engineeringafdeling kwalificeert NIET als Speur- en Ontwikkelingswerk?",
                "options": [
                    "Onderzoek naar het onderdrukken van onverwachte hoogfrequente trillingen in een nieuwe spindel",
                    "Het in SolidWorks aanpassen van afmetingen, beugels en standaard componentkeuze voor een nieuwe klantorder",
                    "Het ontwikkelen van een nieuw thermisch regelprincipe in een spuitgietmatrijs om krimp op te lossen",
                    "Het bouwen en testen van een eerste functionele sensorfusie-opstelling zonder gebruikerswaarde"
                ],
                "correct": 1,
                "explanation": "Klantspecifieke engineering waarbij bekende componenten worden geschaald of samengesteld zonder nieuw technisch werkingsprincipe is reguliere engineering, geen S&O.",
                "citation": "Handleiding WBSO 2026 §4.1–4.2"
            },
            {
                "question": "Een fabriek koopt een nieuwe CNC-freesmachine van een leverancier en laat monteurs drie weken testen om de juiste voedingssnelheden volgens het handboek in te stellen. Is dit een S&O-productieproces?",
                "options": [
                    "Ja, elk nieuw apparaat in de fabriek is een nieuw productieproces",
                    "Nee, het in gebruik nemen en instellen van gekochte productiemachines volgens bekende specificaties is geen eigen technisch nieuw productieproces",
                    "Ja, mits de machine via EIA is aangemeld",
                    "Alleen als het om een starter gaat"
                ],
                "correct": 1,
                "explanation": "Voor een WBSO-productieproces moet het bedrijf zelf een technisch nieuw procesprincipe ontwikkelen; reguliere implementatie en inbedrijfstelling van gekochte machines is geen S&O.",
                "citation": "Handleiding WBSO 2026 §4.2"
            },
            {
                "question": "Hoe voorkomt een maakbedrijf bij de urenregistratie van een 'first-of-a-kind' machine problemen tijdens een RVO-bedrijfsbezoek?",
                "options": [
                    "Door alle uren op één algemeen projectnummer te schrijven en pas na verkoop uit te splitsen",
                    "Door in het ERP/urenregistratiesysteem vanaf dag één te splitsen tussen R&D-ontwerp/testen (WBSO) en werkplaatsbouw/montage (geen WBSO)",
                    "Door de factuur van de machine een jaar uit te stellen",
                    "Door alle monteurs als software-engineers in te schrijven"
                ],
                "correct": 1,
                "explanation": "Een directe scheiding op werkorderniveau tussen ontwerp/testuren (S&O) en bouwuren van een verkoopbaar exemplaar (geen S&O) maakt een dossier direct auditproof.",
                "citation": "Subvention Auditprotocol Maakindustrie"
            }
        ],
        "onePager": [
            {"title": "Twee Maak-Categorieën", "body": "Ontwikkeling van technisch nieuwe fysieke producten (onderdelen) óf technisch nieuwe fysieke productieprocessen."},
            {"title": "Gebruikerswaarde-Regel", "body": "Prototype verkocht, verhuurd of ingezet bij klant (ook gratis) = gebruikerswaarde → bouwuren & aanschaf géén S&O!"},
            {"title": "Wat Blijft wél S&O?", "body": "Ontwerpuren én testuren die de technische werking aantonen blijven bij zowel lab-opstelling als verkochte 1e machine S&O."},
            {"title": "Testopstelling Zonder Waarde", "body": "Puur lab- of sloopmodel zonder commerciële waarde mag wél met bouwuren én verbruiksmaterialen in de WBSO."},
            {"title": "Engineering vs. R&D", "body": "CAD-schaling, beugels tekenen en klantspecifiek assembleren zonder technisch werkingsknelpunt zijn uitgesloten."},
            {"title": "Productieproces-Lat", "body": "Een nieuwe machine kopen en inregelen is geen proces-S&O; wel eigen nieuwe procesfysica of sensortechniek."},
            {"title": "ERP-Splitsing Redt Audit", "body": "Maak aparte urencodes aan voor R&D-ontwerp, werkplaatsmontage (uitgesloten bij verkoop) en R&D-testen."},
            {"title": "Slim Combineren", "body": "Combineer WBSO voor interne uren met EIA (energiezuinige machines) of DEI+ (dure pilotopstellingen)."}
        ]
    },
])

MODULES.extend([
    {
        "id": 55,
        "code": "Module 55",
        "scheme": "WBSO",
        "track": "Sectoren & Technische Knelpunten",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Verplichte aanvraag VOORAF",
        "title": "WBSO in Agrarisch, Food & Biobased: Teelt-, Veredelings- & Procesinnovatie",
        "durationSec": 435,
        "durationLabel": "7:15",
        "estManualReadMin": 60,
        "teams": ["Agrarisch", "Industrie"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Handleiding WBSO 2026 §1.4–1.5 & §4; Handleiding WBSO 2027 (opbrengstverrekening)",
        "legalBasis": "Art. 1 lid 1 onderdeel n WVA; Besluit S&O-afdrachtvermindering (fysieke producten & processen)",
        "context": {
            "policyWhy": (
                "De Nederlandse agro-, food- en biobased-sector behoort tot de wereldtop op het gebied van zaadveredeling, "
                "precisieteelt, eiwittransitie en valorisatie van reststromen. Toch blijven duizenden S&O-uren liggen of "
                "leiden controles tot correcties, omdat teeltproeven al snel reguliere bedrijfsvoering lijken en de "
                "verkoopopbrengst van testgewassen, proefdieren of voedselbatches streng moet worden verrekend met K&U."
            ),
            "clientSignals": [
                "\"Onze kwekerij test nieuwe LED-lichtrecepten en biologische gewasbescherming op drie hectare kas\" → Check scherp: alleen het technisch nieuwe teeltproces met meetbare fysiologische knelpunten kwalificeert; de verkoopopbrengst van geoogste tomaten drukt wel de werkelijke K&U!",
                "\"Onze chef-kok ontwikkelt nieuwe sauzen en smaakvarianten voor de supermarkt\" → Stop! Culinair mengen, receptuur aanpassen voor smaak en consumentenpanels zijn géén S&O; pas bij microstructuur-, textuur- of houdbaarheidsknelpunten in de procestechnologie ontstaat WBSO.",
                "\"We veredelen aardappel- of slarassen op resistentie tegen een nieuw virus met merkergestuurde selectie\" → Topkandidaat: genetische veredeling en moleculaire selectieprocessen kwalificeren als nieuw product/proces.",
                "\"We ontwikkelen een bioraffinageproces om uit aardappelschillen en bierbostel hoogwaardig eiwit te winnen\" → Sterk fysiek productieproces-project: focus op scheiding, enzymatische hydrolyse en membraanvervuiling.",
                "\"We zetten onze nieuwe melkrobot en mestscheider in bedrijf om data te verzamelen\" → Alert: het inkopen en testen van bestaande staltechniek zonder eigen mechanische/biologische modificatie telt niet.",
                "\"De proefoogst van onze pilotkas verkopen we gewoon via de veiling\" → Direct opbrengstverrekening toepassen! De netto-opbrengst van testgewassen of proefdieren komt in mindering op werkelijke K&U."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Veredeling & Glastuinbouw (opbrengstverrekening)",
                    "title": "Merkergestuurde schimmelresistentie & gesloten bioponic-teeltsysteem",
                    "sector": "Agrarisch / Tuinbouw & Veredeling (regulier)",
                    "investment": "2.600 S&O-uren × €39 t-2 uurloon (€101.400) + €68.000 netto werkelijke K&U (€80.000 lab/substraat minus €12.000 verkoopopbrengst testproduct) = €169.400",
                    "calculation": "1e schijf 36% × €169.400",
                    "outcome": "€60.984 afdrachtvermindering met correcte opbrengstverrekening conform Handleiding WBSO."
                },
                {
                    "label": "Casus B — Plantaardige Eiwittexturatie (FoodTech)",
                    "title": "Nieuw hoge-vochtextrusieproces zonder smaakpanel- of marketinguren",
                    "sector": "Agrarisch / Food-industrie (regulier)",
                    "investment": "1.900 technische S&O-uren × €35 (€66.500) + forfait K&U (1.800 × €10 + 100 × €4 = €18.400) = €84.900 grondslag (450 smaaktesturen uitgesloten)",
                    "calculation": "1e schijf 36% × €84.900",
                    "outcome": "€30.564 zekergesteld voordeel op eiwitcrosslinking en procestechnologie."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Verkoopopbrengsten van proefgewassen, dieren of foodbatches vergeten af te trekken",
                    "risk": "Wie bij werkelijke K&U €80.000 aan proefzaad, voer of grondstoffen opvoert maar de opbrengst van de verkochte oogst of dieren weglaat, krijgt een directe correctiebeschikking bij controle.",
                    "recovery": "Verreken iedere opbrengst van verkochte S&O-gewassen, vee of restbatches vooraf in de K&U-begroting óf kies voor het schone urenforfait (€10/€4)."
                },
                {
                    "rank": "#2",
                    "title": "Culinaire receptontwikkeling en sensorische smaakpanels opvoeren",
                    "risk": "Kruidencombinaties variëren, verpakkingskleur kiezen en smaaktesten door panels zijn commerciële productontwikkeling zonder technisch knelpunt.",
                    "recovery": "Verleg het project naar de onderliggende procestechniek: eiwitdenaturatie, emulsie-stabiliteit onder sterilisatie, wateractiviteit (aw) of membraanscheiding."
                },
                {
                    "rank": "#3",
                    "title": "Reguliere teelt- en veldproeven verwarren met systematisch onderzoek",
                    "risk": "Zonder controleproeven, reproduceerbare meetprotocollen en duidelijke biochemische/fysische hypothese ziet RVO een proefkas als standaard teeltoptimalisatie.",
                    "recovery": "Leg vooraf per proefveld een wetenschappelijk proefplan (aantal herhalingen, controlegroep, meetvariabelen) vast en scheid reguliere oogsturen strikt."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Technisch mechanisme achter teelt of recept blootleggen", "detail": "Vraag naar plantfysiologie, microbiologie, fermentatiekinetiek of extrusietemperatuur in plaats van 'een lekkerdere tomaat of burger'."},
                {"step": "2. Scheid proefkas/lab van commerciële teelt/productie", "detail": "Bepaal welk deel op de proefbank staat zonder normale teeltopbrengst en sluit reguliere verzorging/oogst van handelsproducten uit."},
                {"step": "3. Opbrengstverrekening & K&U-regime kiezen", "detail": "Worden testbatches of gewassen verkocht? Check of netto K&U na aftrek opbrengsten nog hoger uitkomt dan het forfait (€10/€4)."},
                {"step": "4. Logboeken & biochemische meetdata borgen", "detail": "Bewaar teeltjournalen, kiemtesten, labanalyses en procesgrafieken per kwartaal als bewijs voor RVO."
            }
            ],
            "nlBestPractice": (
                "Laat voedsel- en tuinbouwbedrijven bij een nieuwe teelt- of procestechniek eerst één kleine, afgescheiden "
                "proefopstelling draaien zónder commerciële verkoopstroom; dat voorkomt ingewikkelde discussies over "
                "gebruikerswaarde en opbrengstverrekening."
            ),
            "stackingLinks": [
                {"label": "Check K&U-regels rond proefopstellingen en verkoopopbrengst", "relation": "Vervolgstap", "targetModuleId": 57},
                {"label": "Gebruik de 4-stappen schrijfmethode voor procesknelpunten", "relation": "Vervolgstap", "targetModuleId": 56},
                {"label": "Combineer biobased pilotinstallatie met DEI+ subsidie", "relation": "Combineren", "targetModuleId": 81}
            ]
        },
        "scenes": [
            {
                "title": "1. Waarom Agro, Food & Biobased Sterk Scoren met WBSO",
                "durationSec": 70,
                "citation": "Handleiding WBSO 2026 §1.4–1.5 & §4",
                "spokenText": (
                    "Welkom bij Module 55 over WBSO in de agrarische sector, food en biobased economie. Nederland is wereldleider "
                    "in zaadveredeling, kasautomatisering en circulaire bioraffinage. Al deze sectoren lopen tegen harde "
                    "biologische, chemische en procestechnische knelpunten aan die perfect onder de WBSO passen. Toch zien we "
                    "juist hier twee specifieke valkuilen: reguliere recepturen en het vergeten van opbrengstverrekening."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "WBSO-Kansen in Agro, Food & Biobased",
                    "subheading": "Waarom levende systemen en nieuwe eiwitprocessen sterke S&O-dossiers zijn",
                    "items": [
                        {"label": "Veredeling & Teelt", "value": "Resistentie / Fysiologie", "note": "Merkergestuurde veredeling, substraatchemie & biologische bestrijding", "tone": "success"},
                        {"label": "Food & Eiwittransitie", "value": "Procestechnologie", "note": "Extrusie, fermentatie, emulsie & houdbaarheid zonder conservering", "tone": "primary"},
                        {"label": "Biobased & Valorisatie", "value": "Scheidingstechniek", "note": "Membraanfiltratie en enzymatische extractie uit reststromen", "tone": "primary"},
                        {"label": "K&U-bijzonderheid", "value": "Opbrengst aftrekken", "note": "Verkoopopbrengst van proefoogst/dieren moet van K&U af", "tone": "warning"}
                    ],
                    "callout": "Niet de nieuwe smaak op het etiket kwalificeert, maar de fysisch-chemische doorbraak in textuur, stabiliteit of teelt."
                }
            },
            {
                "title": "2. Specifieke RVO-Regels: Receptuur vs. Procestechniek & Opbrengsten",
                "durationSec": 80,
                "citation": "Handleiding WBSO 2026 §4; Handleiding WBSO 2027 (opbrengstverrekening)",
                "spokenText": (
                    "Laten we twee harde spelregels scherp neerzetten. Ten eerste: culinair mengen van ingrediënten of een "
                    "smaakpanel laten proeven is productmarketing, geen S&O. Pas wanneer het team bijvoorbeeld plantaardige "
                    "eiwitten niet zonder textuurverlies gepasteuriseerd krijgt, ontstaat een technisch knelpunt. Ten tweede: "
                    "verkoop je testgewassen, proefdieren of proefbatches uit een onderzoek? Dan móét de verkoopopbrengst in "
                    "mindering worden gebracht op de werkelijke kosten en uitgaven."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Afbakening Food, Teelt & Opbrengstverrekening",
                    "subheading": "Strenge scheiding tussen culinaire/teeltroutine en S&O-procesontwikkeling",
                    "items": [
                        {"label": "Culinaire recepturen", "value": "Uitgesloten", "note": "Smaakvariaties, kruiden testen en proefkeukenwerk tellen niet", "tone": "danger"},
                        {"label": "Voedingsfysica / -chemie", "value": "Wel S&O", "note": "Reologie, eiwitcrosslinking, wateractiviteit en fermentatiekinetiek", "tone": "success"},
                        {"label": "Verkoop testgewassen/vee", "value": "Verrekenen met K&U", "note": "Netto-opbrengst verplicht aftrekken van werkelijke S&O-kosten", "tone": "warning"},
                        {"label": "Standaard veldproeven", "value": "Controle-opzet nodig", "note": "Zonder nulmeting en reproduceerbaar proefplan wijst RVO af", "tone": "neutral"}
                    ],
                    "callout": "Bij verkoopbare oogst of voedselbatches is het K&U-forfait (€10/€4) vaak veel eenvoudiger én veiliger dan werkelijke K&U!"
                }
            },
            {
                "title": "3. Klantsignalen bij Kwekers, Food-Makers & Biobased Startups",
                "durationSec": 70,
                "citation": "Subvention Agro/Food Adviespraktijk",
                "spokenText": (
                    "Tijdens een bedrijfsbezoek op de kwekerij of in de voedingsfabriek hoor je direct waar kansen zitten. "
                    "Zegt een food-ondernemer dat ze nieuwe sauzen ontwikkelen op smaak, dan stuur je het gesprek direct naar "
                    "de stabiliteit onder sterilisatie of zoutreductie zonder bederf. Vertelt een teler over het verkopen van "
                    "proeftomaten via de veiling, dan sla je meteen alarm op de K&U-verrekening én de scheiding van oogsturen."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Signalen op de Kwekerij & in de Food-Fabriek",
                    "subheading": "Vertaal praktijktaal direct naar RVO-kwalificeerbare procestechniek",
                    "items": [
                        {"label": "\"We maken nieuwe smaakvarianten\"", "value": "Smaak = geen S&O", "note": "Vraag door naar houdbaarheid, viscositeit of vetvervanging", "tone": "danger"},
                        {"label": "\"Veredelen op virusresistentie\"", "value": "Harde S&O-kans", "note": "Moleculaire markers en kruisingsprotocollen zijn kern-S&O", "tone": "success"},
                        {"label": "\"Proefoogst gaat naar de veiling\"", "value": "Opbrengst aftrekken", "note": "Breng verkoopopbrengst in mindering op werkelijke K&U en bouwuren", "tone": "warning"},
                        {"label": "\"Eiwit uit bierbostel winnen\"", "value": "Biobased proces-S&O", "note": "Focus op enzymkinetiek, foulingen van membranen en pH-sturing", "tone": "primary"}
                    ],
                    "callout": "Check bij biologische of agrarische R&D altijd eerst het verschil tussen reguliere gewasverzorging en experimentele meting."
                }
            },
            {
                "title": "4. Twee Praktijkcases: Veredeling & Eiwittexturatie",
                "durationSec": 75,
                "citation": "Subvention Agro/Food Rekenmodellen",
                "spokenText": (
                    "Bekijk deze twee cijfermatige voorbeelden. In Casus A veredelt een tuinbouwbedrijf op schimmelresistentie "
                    "met zesentwintighonderd S&O-uren en tachtigduizend euro aan lab- en substraatkosten, waarop netjes twaalfduizend "
                    "euro verkoopopbrengst in mindering wordt gebracht: goed voor bijna eenenzestigduizend euro voordeel. "
                    "In Casus B houdt een FoodTech-bedrijf negentienhonderd extrusie-uren over na het schrappen van smaakpanels: "
                    "ruim dertigduizend euro veilig voordeel."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Agro & Food Cases: Netto WBSO na Opschoning",
                    "subheading": "Correcte opbrengstverrekening en verwijdering van culinaire testuren",
                    "items": [
                        {"label": "Veredeling (2.600 u × €39 + €68k netto K&U)", "value": "€169.400 grondslag", "note": "€80k lab/substraat minus €12k veilingopbrengst testproduct", "tone": "primary"},
                        {"label": "Netto WBSO-voordeel Veredeling (36%)", "value": "€60.984", "note": "Volledig compliant met RVO-opbrengstverrekening", "tone": "success"},
                        {"label": "FoodTech (1.900 u × €35 + €18,4k forfait)", "value": "€84.900 grondslag", "note": "450 uur smaakpanel & commerciële keukenproeven geschrapt", "tone": "neutral"},
                        {"label": "Veiliggesteld voordeel FoodTech (36%)", "value": "€30.564", "note": "Gericht op hoge-vochtextrusie en eiwitcrosslinking", "tone": "success"}
                    ],
                    "callout": "Een transparante aftrek van testopbrengsten wekt bij RVO direct vertrouwen en voorkomt boetes achteraf."
                }
            },
            {
                "title": "5. Drie Klassieke Valkuilen in Agrarisch & Food",
                "durationSec": 70,
                "citation": "RVO Controles Agrarisch & Food",
                "spokenText": (
                    "Welke fouten leiden in deze sectoren tot de zwaarste correcties? Op nummer één: verkoopopbrengsten van "
                    "geoogste testgewassen, melk of vlees vergeten af te trekken van werkelijke kosten en uitgaven. Op nummer "
                    "twee: proefkeukens en smaaktesten met consumenten als R&D opvoeren. En op nummer drie: reguliere teelt- of "
                    "staluren tussen de experimentele metingen laten meelopen."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Valkuilen in Agro, Food & Biobased",
                    "subheading": "Risico's rond opbrengstverrekening, smaaktesten en gewasverzorging",
                    "items": [
                        {"label": "#1 Opbrengst niet verrekend", "value": "Correctie K&U", "note": "Verkochte proefoogsten of dieren verlagen verplicht de werkelijke K&U", "tone": "danger"},
                        {"label": "#2 Smaak & Receptuur = 0%", "value": "Projectafwijzing", "note": "Culinair mengen zonder fysisch-chemisch knelpunt faalt bij toets", "tone": "danger"},
                        {"label": "#3 Reguliere teelturen", "value": "Urenschrapping", "note": "Algemene kasverzorging en oogsturen zonder R&D-meetplan schrappen", "tone": "warning"}
                    ],
                    "callout": "Gebruik bij testbatches die op de markt komen bij voorkeur een kleine afgesloten proefopstelling zónder verkoop."
                }
            },
            {
                "title": "6. Adviesworkflow: Agro/Food naar WBSO & DEI+",
                "durationSec": 70,
                "citation": "Subvention Agro/Biobased Protocol",
                "spokenText": (
                    "Pas bij agro- en foodklanten deze vier stappen toe. Vertaal eerst elk teelt- of receptprobleem naar "
                    "meetbare biochemische of fysische processen. Richt ten tweede een strikte scheiding in tussen proefvak en "
                    "productiekas. Bereken ten derde of forfait gunstiger is zodra proefbatches verkocht worden. En koppel "
                    "biobased opschaling ten vierde aan DEI+ voor circulaire pilotinstallaties."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Aanpak voor Agro, Food & Biobased",
                    "subheading": "Van biologisch knelpunt tot waterdichte opbrengst- en subsidiemix",
                    "items": [
                        {"label": "Stap 1: Wetenschappelijke lens", "value": "Fysica / Biologie", "note": "Kies eiwitchemie, veredeling of bioraffinage i.p.v. smaak", "tone": "primary"},
                        {"label": "Stap 2: Proefvak afbakenen", "value": "Scheid commerciële oogst", "note": "Aparte urencode voor R&D-metingen vs. reguliere teelt/verzorging", "tone": "neutral"},
                        {"label": "Stap 3: Opbrengsten checken", "value": "Forfait vs. Netto K&U", "note": "Trek verwachte batch- of oogstopbrengst af bij werkelijke K&U", "tone": "warning"},
                        {"label": "Stap 4: Circulair stapelen", "value": "Koppel aan DEI+", "note": "Gebruik DEI+ (Module 81) voor grote biobased pilotinstallaties", "tone": "success"}
                    ],
                    "callout": "Vergeet in de tuinbouw en food niet dat labrapporten, teeltgrafieken en eiwitanalyses het onmisbare kwartaalbewijs zijn."
                }
            }
        ],
        "quiz": [
            {
                "question": "Hoe gaat RVO om met de verkoopopbrengst van testgewassen, proefdieren of voedselbatches die voortkomen uit een WBSO-onderzoek onder werkelijke K&U?",
                "options": [
                    "De opbrengst is belastingvrij en heeft geen invloed op de WBSO",
                    "De verkoopopbrengst moet in mindering worden gebracht op de opgevoerde werkelijke kosten en uitgaven (of duidt bij commerciële batches op gebruikerswaarde)",
                    "De verkoopopbrengst wordt bij het S&O-loon opgeteld",
                    "Alleen als de opbrengst hoger is dan €100.000 wordt er gekort"
                ],
                "correct": 1,
                "explanation": "Handleiding WBSO verduidelijkt dat opbrengsten uit de verkoop van proefproducten, gewassen of dieren die binnen werkelijke K&U vallen in mindering gebracht moeten worden.",
                "citation": "Handleiding WBSO 2026 & 2027 (Opbrengstverrekening)"
            },
            {
                "question": "Een foodbedrijf ontwikkelt vijf nieuwe dressings met een andere kruidenmix en organiseert een smaakpanel met 50 consumenten. Kwalificeert dit voor de WBSO?",
                "options": [
                    "Ja, elke nieuwe receptuur voor de retail is productontwikkeling",
                    "Nee, culinaire receptuuraanpassingen voor smaak en consumentenpanels zijn commerciële ontwikkeling zonder technisch knelpunt",
                    "Ja, onder de categorie Technisch-Wetenschappelijk Onderzoek",
                    "Alleen als de dressings biologisch zijn"
                ],
                "correct": 1,
                "explanation": "Smaakoptimalisatie en consumentenpanels vormen geen technisch S&O-knelpunt; pas wanneer een onderliggend fysisch-chemisch of procestechnisch probleem (zoals emulsie-instabiliteit bij sterilisatie) wordt opgelost kwalificeert dat deel.",
                "citation": "Handleiding WBSO 2026 §4.1"
            },
            {
                "question": "Welke activiteit binnen de agrarische of biobased sector is wél een sterk voorbeeld van WBSO-kwalificerend werk?",
                "options": [
                    "Het volgens handleiding installeren en kalibreren van een nieuwe gekochte melkrobot",
                    "Het ontwikkelen van een nieuw membraanscheidings- en enzymatisch extractieproces om hoogwaardige eiwitten uit bierbostel te winnen, waarbij membraanvervuiling optreedt",
                    "Het bemesten van een akker volgens een nieuw advies van de leverancier",
                    "Het ontwerpen van recyclebare marketingverpakkingen met een frisse bedrukking"
                ],
                "correct": 1,
                "explanation": "Een nieuw eigen extractie- en scheidingsproces met concrete fysisch-chemische en biologische knelpunten kwalificeert uitstekend als fysiek productieproces onder de WBSO.",
                "citation": "Handleiding WBSO 2026 §4.2"
            },
            {
                "question": "Waarom kiest een kwekerij bij gewasveredelingsproeven soms toch beter voor het K&U-forfait (€10/€4) dan voor werkelijke K&U?",
                "options": [
                    "Omdat werkelijke K&U verboden zijn in de tuinbouw",
                    "Omdat het K&U-forfait automatisch 50% starterskorting geeft",
                    "Omdat reguliere teeltopbrengstverrekening en het aantonen van 100% exclusieve S&O-dienstbaarheid bij kasruimte en gewasverzorging administratief zwaar en risicovol zijn",
                    "Omdat bij forfait geen urenadministratie nodig is"
                ],
                "correct": 2,
                "explanation": "Wanneer kassen deels commercieel oogsten of lastig te isoleren kosten kennen, voorkomt het K&U-forfait zware bewijslast rond dienstbaarheid en opbrengstverrekening.",
                "citation": "Subvention Agro Adviespraktijk; Handleiding WBSO 2026 §1.5"
            },
            {
                "question": "Wat is essentieel voor de RVO-goedkeuring van een teeltproef in de glastuinbouw?",
                "options": [
                    "Dat het gewas al minimaal 3 jaar op de markt is",
                    "Een systematisch onderzoeksprotocol met controlegroep, te onderzoeken biologisch/fysisch knelpunt en scheiding van reguliere verzorgings- en oogsturen",
                    "Een ondertekende verklaring van de groenteveiling",
                    "Minimaal 10 hectare proefoppervlak"
                ],
                "correct": 1,
                "explanation": "RVO toetst of sprake is van systematisch S&O-werk (hypothese, proefopzet, metingen) en vereist dat reguliere productie- en oogsturen buiten de S&O-uren blijven.",
                "citation": "Handleiding WBSO 2026 §3.2 & §4"
            },
            {
                "question": "Met welke grote cash-subsidieregeling combineer je WBSO-uren bij een kapitaalintensieve biobased pilotinstallatie (TRL 6–8)?",
                "options": [
                    "ISDE Particulier",
                    "DEI+ (Demonstratie Energie- en Klimaatinnovatie)",
                    "DUMAVA",
                    "Alleen de kleineondernemersregeling (KOR)"
                ],
                "correct": 1,
                "explanation": "DEI+ (Module 81) financiert pilot- en demonstratie-installaties (25–80% steun), terwijl WBSO de interne S&O-uren tijdens ontwikkeling verlaagt.",
                "citation": "RVO.nl/dei; Subvention Stapelingsmatrix"
            }
        ],
        "onePager": [
            {"title": "Kernkansen Agro/Food", "body": "Merkergestuurde veredeling, biologische gewasbescherming, eiwittexturatie, fermentatie en bioraffinage van reststromen."},
            {"title": "Receptuur ≠ S&O", "body": "Culinaire smaaktesten en ingrediënten mengen zijn uitgesloten; focus op voedingsfysica, microstructuur en houdbaarheid."},
            {"title": "Opbrengstverrekening", "body": "Verkoopopbrengst van testgewassen, proefdieren of testbatches moet verplicht in mindering op werkelijke K&U."},
            {"title": "Proefvak vs. Productiekas", "body": "Scheid op urenniveau experimentele metingen strak van reguliere teeltverzorging, voederen en commerciële oogst."},
            {"title": "Systematisch Proefplan", "body": "Leg vooraf controlegroep, herhalingen, hypothesen en meetbare fysiologische knelpunten vast in het projectplan."},
            {"title": "Machine Kopen = Geen S&O", "body": "Een moderne melkrobot of sorteerder installeren zonder eigen technisch nieuw procesprincipe kwalificeert niet."},
            {"title": "K&U Forfait als Veiligheid", "body": "Bij verkoopbare bijvangst of gedeelde kasfaciliteiten voorkomt het €10/€4-forfait discussie over opbrengst en dienstbaarheid."},
            {"title": "Pilot-Stapeling met DEI+", "body": "WBSO voor eigen procesontwikkeling stapelt sterk met DEI+ voor grote circulaire of energie-efficiënte biobased pilots."}
        ]
    },
    {
        "id": 56,
        "code": "Module 56",
        "scheme": "WBSO",
        "track": "Sectoren & Technische Knelpunten",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Verplichte aanvraag VOORAF",
        "title": "Knelpunten Formuleren in de Aanvraag: De 4-Stappen RVO-Schrijfmethode",
        "durationSec": 450,
        "durationLabel": "7:30",
        "estManualReadMin": 64,
        "teams": ["Alle teams", "IT", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Projectformulier WBSO Programmatuur & Fysiek (v1.81/v1.9) & Handleiding WBSO 2026",
        "legalBasis": "Art. 22 WVA; Regeling S&O-afdrachtvermindering (inhoudelijke aanvraagvereisten)",
        "context": {
            "policyWhy": (
                "Meer dan de helft van de voorlopige WBSO-afwijzingen of RVO-vragenbrieven ontstaat niet omdat het bedrijf "
                "geen échte innovatie uitvoert, maar omdat het projectformulier in commercieel jargon is geschreven. De "
                "4-Stappen RVO-Schrijfmethode vertaalt het werk van engineers en onderzoekers één-op-één naar de vier "
                "vaste velden die RVO-beoordelaars op het digitale projectformulier toetsen."
            ),
            "clientSignals": [
                "\"Onze marketingmanager heeft een geweldige tekst over de voordelen voor de klant geschreven voor WBSO\" → Direct herschrijven: RVO wil geen klantvoordelen of marktaanleidingen lezen, maar het technische werkingsprincipe en wat er misgaat in de code of fysica.",
                "\"We hebben 12 grote doelen in één gigantisch project van 8.000 uur gestopt\" → Opsplitsen! Te grote containerprojecten verwateren; knip ze in heldere, samenhangende deelprojecten met specifieke knelpunten.",
                "\"Als knelpunt vullen we in: 'het moet goedkoper, sneller en binnen zes maanden af'\" → Alarm! Tijd-, budget- en functionele randvoorwaarden wijst RVO op het formulier expliciet af als non-knelpunten.",
                "\"RVO heeft een vragenbrief gestuurd over onze aanvraag, krijgen we nu automatisch een afwijzing?\" → Geen paniek: een vragenbrief is juist een herstelkans als je binnen de termijn scherp in technisch detail per knelpunt antwoordt!",
                "\"We verlengen vorig jaar's project gewoon met copy-paste voor 2026\" → Waarschuwing: RVO eist een inhoudelijke voortgangsupdate ('Update project') waarin nieuwe resterende knelpunten en fasering staan!",
                "\"We weten eigenlijk vooraf precies hoe we het bouwen, maar het is gewoon veel werk\" → Eerlijke toets: zonder technische onzekerheid over óf en hoe een knelpunt opgelost wordt is veel werk géén S&O."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Redden van Afgekeurde / Gevraagde IoT-Aanvraag",
                    "title": "Herschrijven van 'Slimme Energiehub' naar LoRaWAN-compressie & signaalruis-knelpunt",
                    "sector": "IT / Smart Energy (regulier)",
                    "investment": "Na vragenbrief op vaag ingediend concept: 2.100 S&O-uren × €41 (€86.100) + forfait €19.200 = €105.300 grondslag",
                    "calculation": "1e schijf 36% × €105.300 (na 1-op-1 koppeling van 3 technische knelpunten aan 3 concrete eigen oplossingen)",
                    "outcome": "€37.908 WBSO-beschikking alsnog volledig toegekend dankzij strikte herformulering zonder functionele ruis."
                },
                {
                    "label": "Casus B — Containerproject Opsplitsen in 3 Zuivere Deelprojecten",
                    "title": "Scheiden van mechanica, besturing en AI-visie over 3 gerichte RVO-projecten",
                    "sector": "Industrie / Automatisering (regulier)",
                    "investment": "4.200 uur verdeeld over 3 projecten × €44 (€184.800) + forfait €27.600 = €212.400 grondslag",
                    "calculation": "1e schijf 36% × €212.400 (voorkomt dat zwakte in één onderdeel de overige twee mee omlaag trekt)",
                    "outcome": "€76.464 toegekend over alle drie de projecten met heldere faseringsregels en aparte urenboeking."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Aanleidingen en functionele eisen invullen bij 'Technische knelpunten'",
                    "risk": "Op het RVO-projectformulier staat expliciet de waarschuwing 'Vermeld geen aanleidingen, algemene randvoorwaarden of functionele eisen'; overtreding leidt direct tot afwijzing.",
                    "recovery": "Schrijf ieder knelpunt volgens de formule: 'Bij [technische methode X] treedt [fysisch/ICT-fenomeen Y] op, waardoor [harde limiet Z] niet gehaald wordt.'"
                },
                {
                    "rank": "#2",
                    "title": "Knelpunten en oplossingsrichtingen niet één-op-één koppelen",
                    "risk": "Als je drie knelpunten noemt maar in de oplossingssectie een algemeen verhaal houdt of externe leveranciers noemt, kan RVO niet vaststellen wat het eigen team precies ontwikkelt.",
                    "recovery": "Nummer knelpunten [K1, K2, K3] en geef per nummer een eigen [O1, O2, O3] aan wat uitsluitend het eigen personeel zelf gaat bouwen of programmeren."
                },
                {
                    "rank": "#3",
                    "title": "Copy-paste vervolgaanvraag zonder nieuwe knelpunten ('Update project')",
                    "risk": "Bij meerjarige projecten herhalen adviseurs soms letterlijk de tekst van vorig jaar; RVO concludeert dan dat er geen nieuw werk of voortgang is en wijst af.",
                    "recovery": "Beschrijf in de update scherp wat vorig jaar al opgelost is, welke onvoorziene nieuwe knelpunten resteerden en waarom de nieuwe fasering (max. 10 regels) uren vraagt."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Stap 1 Schrijfmethode: Technisch Werkingsprincipe", "detail": "Beschrijf in 4–6 feitelijke zinnen het nieuw te ontwikkelen technische mechanisme (code-architectuur, fysica of chemie) zonder marketingtaal."},
                {"step": "2. Stap 2 Schrijfmethode: Technische Nieuwheid", "detail": "Licht toe waarom dit werkingsprincipe voor het bedrijf nieuw is en waarom bestaande handboeken, libraries of componenten het niet oplossen."},
                {"step": "3. Stap 3 Schrijfmethode: Genummerde Knelpunten (K1–K3)", "detail": "Formuleer 2 tot 4 concrete, toetsbare blokkades in oorzaak-gevolg-termen en verwijder alle tijd-, kosten- en functionele wensen."},
                {"step": "4. Stap 4 Schrijfmethode: Eigen Oplossingsrichting & Fasering", "detail": "Koppel per knelpunt [O1–O3] welk experiment, ontwerp of algoritme het eigen team zelf uitvoert en vertaal naar max. 10 faseringsregels met einddatum."}
            ],
            "nlBestPractice": (
                "Gebruik altijd een vaste 'Technisch-Knelpunt-Template' tijdens de call met de engineer: laat hen per knelpunt "
                "eerst uitleggen wat er kapotgaat of vastloopt als je de voor de hand liggende standaardoplossing gebruikt — "
                "dat antwoord is bijna letterlijk de perfecte RVO-tekst."
            ),
            "stackingLinks": [
                {"label": "Check het onderscheid TWO vs. Ontwikkeling vóór je begint", "relation": "Vervolgstap", "targetModuleId": 51},
                {"label": "Zorg voor sluitend projectbewijs per kwartaal bij je teksten", "relation": "Vervolgstap", "targetModuleId": 60},
                {"label": "Voorkom kritische vragen op een RVO-bedrijfsbezoek", "relation": "Vervolgstap", "targetModuleId": 62}
            ]
        },
        "scenes": [
            {
                "title": "1. Waarom Goede R&D-Projecten Toch Afgewezen Worden",
                "durationSec": 70,
                "citation": "RVO Projectformulier WBSO v1.81/v1.9",
                "spokenText": (
                    "Welkom bij Module 56 over het schrijfwerk dat elk WBSO-succes maakt of breekt. Het frustrerendste in "
                    "subsidieadvies is een bedrijf dat keiharde techniek ontwikkelt, maar toch een afwijzing krijgt door "
                    "slordig schrijfwerk. RVO-beoordelaars lezen tientallen aanvragen per week en mogen alleen toetsen wat "
                    "zwart-op-wit op het projectformulier staat. Met de vierstappen RVO-schrijfmethode spreek je direct de "
                    "taal van de beoordelaar."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "De 4-Stappen RVO-Schrijfmethode",
                    "subheading": "Direct aansluitend op de officiële velden van het WBSO-projectformulier",
                    "items": [
                        {"label": "Stap 1: Werkingsprincipe", "value": "Wat bouw je?", "note": "Fysiek, chemisch of code-principe; nul marketing", "tone": "primary"},
                        {"label": "Stap 2: Nieuwheid", "value": "Waarom nieuw?", "note": "Waarom falen gangbare libraries, machines of vakliteratuur?", "tone": "neutral"},
                        {"label": "Stap 3: Knelpunten", "value": "K1, K2, K3...", "note": "Concrete technische blokkades, géén tijd- of kosteneisen", "tone": "warning"},
                        {"label": "Stap 4: Oplossing & Fase", "value": "O1, O2, O3...", "note": "Eigen ontwikkelstappen + max. 10 faseringsregels t/m einddatum", "tone": "success"}
                    ],
                    "callout": "Op het RVO-formulier staat letterlijk: vermeld bij technische knelpunten géén aanleidingen, randvoorwaarden of functionele eisen."
                }
            },
            {
                "title": "2. De Formule per Knelpunt & 1-op-1 Koppeling aan Oplossingen",
                "durationSec": 80,
                "citation": "Projectformulier WBSO Fysiek & Programmatuur (RVO)",
                "spokenText": (
                    "Hoe schrijf je een ijzersterk knelpunt? Gebruik een vaste drietraps-formule: beschrijf eerst welke "
                    "gangbare techniek je overweegt, leg uit welk fysisch of ICT-fenomeen dan botst, en geef aan welke "
                    "technische limiet daardoor onhaalbaar blijft. Nummer elk knelpunt als K-één, K-twee, K-drie en koppel "
                    "in het volgende veld met O-één, O-twee en O-drie exact wat jullie eigen medewerkers zelf bouwen en testen."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Anatomie van een Winnend RVO-Knelpunt",
                    "subheading": "Structuur die RVO-vragenbrieven voorkomt en snelle goedkeuring geeft",
                    "items": [
                        {"label": "Deel A (Oorzaak-gevolg)", "value": "Techniek X botst op Y", "note": "Bijv. 'Bij compressie boven 500 Hz treedt fasevertraging op'", "tone": "primary"},
                        {"label": "Deel B (1-op-1 Mapping)", "value": "K1 → O1 / K2 → O2", "note": "Elk genoemd knelpunt krijgt een eigen interne ontwikkelrichting", "tone": "success"},
                        {"label": "Deel C (Fasering)", "value": "Max. 10 regels", "note": "Beschrijf eigen werkzaamheden + vermoedelijke einddatum project", "tone": "neutral"},
                        {"label": "Deel D (Meerjarig)", "value": "Update project", "note": "Meld voortgang vorig jaar + waarom restknelpunten nu spelen", "tone": "warning"}
                    ],
                    "callout": "Schrijf nooit 'wij hopen door samenwerking met leverancier X...': benadruk strikt wat het eigen personeel zelf doet."
                }
            },
            {
                "title": "3. Klantsignalen: Marketing-Taal Herkennen & Ombuigen",
                "durationSec": 75,
                "citation": "Subvention Schrijf- & Redactiepraktijk",
                "spokenText": (
                    "In klantdocumenten zie je foute zinnen op kilometers afstand. Zodra een directeur opschrijft: 'het "
                    "knelpunt is dat de markt een twintig procent goedkopere en gebruiksvriendelijke app wil binnen vier "
                    "maanden', moet jij direct ingrijpen. Prijs, gebruiksvriendelijkheid en doorlooptijd zijn nooit "
                    "technische knelpunten. En als een klant een vervolgaanvraag blind wil kopiëren van vorig jaar, voorkom "
                    "je met een scherpe projectupdate een afwijzing."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Foute Zinnen in Klant-Input Direct Herkennen",
                    "subheading": "Signalen dat een tekst herschreven moet worden vóór indiening",
                    "items": [
                        {"label": "\"Knelpunt: moet goedkoper & sneller\"", "value": "Randvoorwaarde!", "note": "Zet om in technisch mechanisme dat snelheid/kosten nu beperkt", "tone": "danger"},
                        {"label": "\"1 project van 8.000 uur alles-in-één\"", "value": "Opsplitsen", "note": "Splits naar 2–4 overzichtelijke projecten met eigen uren & focus", "tone": "warning"},
                        {"label": "\"Zelfde tekst als 2025 herindienen\"", "value": "Afwijzingsgevaar", "note": "Verplicht 'Update project' met voortgang en nieuwe tussenstappen", "tone": "danger"},
                        {"label": "\"RVO stelde aanvullende vragen\"", "value": "Herstelkans!", "note": "Beantwoord puntsgewijs per K1–K3 met concrete technische parameters", "tone": "success"}
                    ],
                    "callout": "Een RVO-vragenbrief is geen nederlaag: met strakke 1-op-1 technische onderbouwing binnen termijn volgt alsnog toekenning."
                }
            },
            {
                "title": "4. Twee Schrijfcases: Reddingsactie & Splitsing",
                "durationSec": 75,
                "citation": "Subvention Redactiecases 2026",
                "spokenText": (
                    "Kijk wat goed schrijfwerk oplevert in euro's. In Casus A dreigde een IoT-aanvraag te sneuvelen na een "
                    "kritische vragenbrief over functionele termen. Door drie knelpunten rond LoRaWAN-compressie en "
                    "ruisonderdrukking één-op-één uit te werken, haalde het bedrijf zevenendertigduizend negenhonderdacht euro "
                    "binnen. In Casus B splitsten we één vaag containerproject van tweeënveertighonderd uur in drie scherpe "
                    "deelprojecten en stelden zesenzeventigduizend euro veilig."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Schrijfimpact in Euro's: Herstel & Projectsplitsing",
                    "subheading": "Hoe een gestructureerde tekst het verschil maakt tussen €0 en volledige beschikking",
                    "items": [
                        {"label": "IoT na Vragenbrief (2.100 u × €41 + €19,2k)", "value": "€105.300 grondslag", "note": "3 vage functies omgezet in K1–K3 / O1–O3 signaaltechniek", "tone": "primary"},
                        {"label": "Alsnog toegekend voordeel (36%)", "value": "€37.908", "note": "Redding van een aanvraag die op afwijzing stond", "tone": "success"},
                        {"label": "Containerproject → 3 delen (4.200 u × €44 + €27,6k)", "value": "€212.400 grondslag", "note": "Mechanica, besturing en visie elk met eigen RVO-projectformulier", "tone": "neutral"},
                        {"label": "Veiliggesteld totaalvoordeel (36%)", "value": "€76.464", "note": "Voorkomt algehele korting en vereenvoudigt urenregistratie", "tone": "success"}
                    ],
                    "callout": "Goed schrijfwerk bespaart niet alleen achteraf bezwaarprocedures, maar structureert meteen ook het projectbewijs voor de audit."
                }
            },
            {
                "title": "5. Drie Klassieke Schrijfvalkuilen op het RVO-Formulier",
                "durationSec": 70,
                "citation": "RVO Projectformulier Handleiding 2026",
                "spokenText": (
                    "De drie schrijfvalkuilen op een rij. Valkuil één: functionele klanteisen, tijdslimieten of kostenramingen "
                    "invullen in het knelpuntveld. Valkuil twee: knelpunten en oplossingen los van elkaar schrijven zonder "
                    "duidelijk te maken wat het eigen personeel zélf ontwikkelt. En valkuil drie: bij verlenging van een "
                    "project een verouderde tekst kopiëren zonder voortgangsupdate."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Schrijfvalkuilen bij WBSO-Aanvragen",
                    "subheading": "Fouten die direct tot vragenbrieven of afwijzingsbeschikkingen leiden",
                    "items": [
                        {"label": "#1 Functionele / Tijdseisen", "value": "Formeel verboden", "note": "'Binnen 3 maanden klaar' of 'mooi dashboard' hoort niet in Knelpunten", "tone": "danger"},
                        {"label": "#2 Losse opsomming zonder K→O", "value": "Onduidelijk eigen werk", "note": "RVO ziet niet welk teamlid welk specifiek knelpunt gaat oplossen", "tone": "danger"},
                        {"label": "#3 Copy-paste meerjarenproject", "value": "Afwijzing op update", "note": "Geen voortgang = geen aanneembaar resterend S&O-werk in 2026", "tone": "warning"}
                    ],
                    "callout": "Lees na het schrijven altijd alleen de sectie Knelpunten nog eens terug: kun je zien wélke techniek botst zonder dat je de rest kent?"
                }
            },
            {
                "title": "6. Adviesworkflow: Van Interview tot Vlekkeloos Portaalformulier",
                "durationSec": 80,
                "citation": "Subvention Schrijfprotocol 2026",
                "spokenText": (
                    "Pas tijdens het schrijven altijd deze vierstappen-workflow toe. Bereid vooraf het technische interview "
                    "offline voor op basis van de RVO-Wordtemplates. Formuleer stap één en twee over werkingsprincipe en "
                    "nieuwheid volledig vrij van verkooptaal. Zet stap drie en vier genummerd als K-één tot K-drie en O-één "
                    "tot O-drie met concrete fasering. En check vóór definitieve indiening of alle niet-S&O-uren geschrapt zijn."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Redactieworkflow volgens RVO-Schrijfmethode",
                    "subheading": "Van technisch engineer-interview naar foutloos projectformulier",
                    "items": [
                        {"label": "Stap 1: Werkingsprincipe", "value": "4–6 feitelijke zinnen", "note": "Code, chemie of mechanica centraal; marketing nul", "tone": "primary"},
                        {"label": "Stap 2: Nieuwheidstoets", "value": "Limiet van standaard", "note": "Leg uit waarom handboeken/frameworks tekortschieten", "tone": "neutral"},
                        {"label": "Stap 3: K1–K3 → O1–O3", "value": "1-op-1 genummerd", "note": "Elke blokkade gekoppeld aan eigen onderzoek & testwerk", "tone": "success"},
                        {"label": "Stap 4: Fasering & Bewijs", "value": "Max. 10 regels + einddatum", "note": "Koppel alvast aan Jira/testverslagen (Module 60)", "tone": "primary"}
                    ],
                    "callout": "Werk eerst in het officiële offline RVO-projectformulier (Word) vóórdat je gegevens in Mijn RVO plakt: dat voorkomt sessie-timeouts!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Wat vermeldt het RVO-projectformulier expliciet dat je NIET mag invullen in het vak 'Technische knelpunten'?",
                "options": [
                    "Wiskundige formules of technische grenswaarden",
                    "Aanleidingen, algemene randvoorwaarden (zoals tijd en geld) of functionele eisen van het project",
                    "Verwijzingen naar eigen eerder uitgevoerde testen",
                    "De naam van de gebruikte programmeertaal"
                ],
                "correct": 1,
                "explanation": "Het RVO-projectformulier waarschuwt letterlijk: 'Vermeld geen aanleidingen, algemene randvoorwaarden of functionele eisen van het project.' Alleen concrete technische knelpunten horen hier.",
                "citation": "RVO Projectformulier WBSO v1.81/v1.9"
            },
            {
                "question": "Waarom is een 1-op-1 genummerde koppeling tussen knelpunten (K1, K2) en oplossingsrichtingen (O1, O2) zo effectief?",
                "options": [
                    "Omdat het WBSO-tarief dan automatisch met 5% stijgt",
                    "Omdat de RVO-beoordelaar direct ziet welk specifiek eigen ontwikkelwerk bij welk technisch knelpunt hoort en of dit door eigen personeel wordt uitgevoerd",
                    "Omdat er dan geen urenadministratie meer nodig is",
                    "Omdat RVO aanvragen zonder nummers wettelijk niet in behandeling neemt"
                ],
                "correct": 1,
                "explanation": "Een 1-op-1 koppeling sluit vaagheid uit en beantwoordt meteen de RVO-hoofdvraag: wat gaat het bedrijf specifiek zélf ontwikkelen voor elk benoemd knelpunt.",
                "citation": "RVO Projectformulier WBSO (Oplossingsrichtingen)"
            },
            {
                "question": "Wat moet een bedrijf bij een doorlopend meerjarig S&O-project verplicht invullen in het blok 'Update project'?",
                "options": [
                    "Alleen het totale aantal verkochte producten van vorig jaar",
                    "Dezelfde projecttekst van het voorgaande jaar ongewijzigd kopiëren",
                    "De voortgang van het werk tot nu toe, eventuele wijzigingen in opzet/planning én welke nieuwe of resterende knelpunten nog opgelost moeten worden",
                    "De BSN-nummers van alle nieuwe klanten"
                ],
                "correct": 2,
                "explanation": "RVO eist bij doorlopende projecten inzicht in de gerealiseerde voortgang en planningwijzigingen; blind copy-pasten leidt tot vragenbrieven of afwijzing.",
                "citation": "RVO Projectformulier WBSO (Update project)"
            },
            {
                "question": "Hoeveel faseringsregels kun je maximaal invoeren bij 'Fasering werkzaamheden' op het WBSO-projectformulier en wat moet daar verplicht uit blijken?",
                "options": [
                    "Maximaal 3 regels; alleen het uurtarief",
                    "Maximaal 10 regels; de eigen projectwerkzaamheden per fase én de vermoedelijke einddatum van het S&O-project",
                    "Onbeperkt aantal regels; de verkoopprijs van het eindproduct",
                    "Maximaal 5 regels; alleen de namen van de leveranciers"
                ],
                "correct": 1,
                "explanation": "Op het RVO-projectformulier kunnen maximaal 10 faseringsregels worden ingevoerd voor de eigen werkzaamheden, waaruit tevens de vermoedelijke einddatum moet blijken.",
                "citation": "RVO Projectformulier WBSO (Fasering werkzaamheden)"
            },
            {
                "question": "Welke herschrijving maakt van de foute klantzin 'We moeten een veel snellere batterijlader bouwen voor de markt' een sterk WBSO-knelpunt?",
                "options": [
                    "'De concurrent biedt al een snellere lader aan voor een lagere prijs'",
                    "'Bij laadstromen boven 150 A ontstaat ongecontroleerde thermische runaway en lithium-plating aan de anode, waardoor bestaande CC-CV laadalgoritmen falen'",
                    "'We hebben nog maar vier maanden voor de vakbeurs begint'",
                    "'De klant eist een laadduur van maximaal tien minuten'"
                ],
                "correct": 1,
                "explanation": "Deze zin benoemt het fysisch-chemische fenomeen (thermische runaway, lithium-plating) dat optreedt bij bestaande laadalgoritmen, en verklaart zo exact waarom eigen R&D nodig is.",
                "citation": "Subvention Schrijfprotocol; Handleiding WBSO 2026"
            },
            {
                "question": "Wat is het juiste advies wanneer RVO na indiening een vragenbrief stuurt over onduidelijke technische knelpunten?",
                "options": [
                    "De aanvraag direct intrekken omdat het project kansloos is",
                    "Binnen de gestelde reactietermijn per benoemd knelpunt concreet, technisch en met meetbare parameters toelichten waarom bestaande techniek faalt en wat eigen engineers zelf ontwikkelen",
                    "Een juridisch bezwaarschrift indienen voordat een besluit is genomen",
                    "De commerciële marketingbrochure als bijlage uploaden"
                ],
                "correct": 1,
                "explanation": "Een vragenbrief is een verzoek om aanvullende technische duiding vóór besluitvorming; een strak, technisch gedetailleerd antwoord redt regelmatig de volledige beschikking.",
                "citation": "Handleiding WBSO 2026 (Stap 5: Inhoudelijke beoordeling)"
            }
        ],
        "onePager": [
            {"title": "Stap 1: Werkingsprincipe", "body": "Beschrijf nuchter de onderliggende fysica, chemie of code-architectuur; schrap elke commerciële pitchtaal."},
            {"title": "Stap 2: Technische Nieuwheid", "body": "Onderbouw wat er technisch nieuw is voor de onderneming en waarom standaard libraries/componenten niet voldoen."},
            {"title": "Stap 3: Knelpunten K1–K3", "body": "Gebruik oorzaak-gevolg: welke techniek botst op welk fysisch/ICT-fenomeen? Geen tijd-, prijs- of functiewensen!"},
            {"title": "Stap 4: Oplossingen O1–O3", "body": "Koppel 1-op-1 wat uitsluitend eigen werknemers gaan ontwikkelen + max. 10 faseringsregels met einddatum."},
            {"title": "Update Project (Verlenging)", "body": "Nooit copy-paste: beschrijf vorderingen uit vorig jaar, gewijzigde inzichten en resterende knelpunten."},
            {"title": "Splits Containerprojecten", "body": "Voorkom één log project van 6.000+ uur; breek op in 2–4 overzichtelijke projecten met scherpe focus."},
            {"title": "Vragenbrief = Herstelkans", "body": "Panikeer niet bij vragen van RVO: reageer op tijd met harde technische parameters en engineer-input."},
            {"title": "Offline Voorbereiden", "body": "Werk teksten eerst uit in de officiële RVO-Wordtemplates en voorkom dataverlies of haastfouten in het portaal."}
        ]
    },
    {
        "id": 57,
        "code": "Module 57",
        "scheme": "WBSO",
        "track": "Sectoren & Technische Knelpunten",
        "level": "Specialist",
        "schemeType": "Fiscaal",
        "allocationType": "Verplichte aanvraag VOORAF",
        "title": "Kosten & Uitgaven (K&U) vs. Forfaitair Tarief: Wanneer Loont Werkelijke K&U?",
        "durationSec": 480,
        "durationLabel": "8:00",
        "estManualReadMin": 72,
        "teams": ["Alle teams", "Industrie", "Agrarisch", "IT"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Handleiding WBSO 2026 §1.5 & Bijlage C; RVO Invoermodel Kosten en Uitgaven",
        "legalBasis": "Art. 23 lid 1 & Art. 24 WVA; Uitvoeringsregeling S&O-afdrachtvermindering (K&U)",
        "context": {
            "policyWhy": (
                "Naast S&O-loonkosten verhoogt de WBSO de grondslag met overige kosten en uitgaven (K&U). Bij de allereerste "
                "aanvraag voor een kalenderjaar maakt de ondernemer een onherroepelijke jaarlijkse keuze: óf het zorgeloze "
                "urenforfait (€10/uur tot 1.800 uur en €4/uur daarboven), óf de werkelijke K&U. Juist bij werkelijke K&U "
                "bepalen strikte dienstbaarheids-, betalings- en uitsluitingsregels of de extra kasstroom opweegt tegen het auditrisico."
            ),
            "clientSignals": [
                "\"We hebben 3.000 uur softwareontwikkeling en kopen vijf nieuwe MacBooks voor onze developers\" → Kies het forfait! Algemeen inzetbare ICT-middelen zoals laptops en kantoorlicenties zijn bij werkelijke K&U volledig uitgesloten (€0).",
                "\"We bouwen een nieuwe testopstelling van €140.000 aan eigen componenten naast 3.000 S&O-uren\" → Bereken het omslagpunt: het forfait levert €22.800 op; €140.000 werkelijke K&U verhoogt de grondslag met €117.200 extra (~€42.192 extra kas in 1e schijf)!",
                "\"We besteden €90.000 onderzoek uit aan een universiteit of ingenieursbureau\" → Stop! Uitbesteed onderzoek aan derden en ingehuurde arbeid komen níet in aanmerking voor WBSO K&U.",
                "\"In augustus besluiten we toch een dure spectrometer van €200.000 te kopen; kunnen we switchen van forfait naar werkelijk?\" → Onmogelijk! De keuze forfait vs. werkelijk bij de 1e aanvraag voor het kalenderjaar ligt onherroepelijk vast voor het hele jaar.",
                "\"We zetten een gebruikte CNC-frees uit onze andere hal om naar een R&D-testbank\" → Uitgesloten! Tweedehands bedrijfsmiddelen of machines die intern een andere bestemming krijgen kwalificeren niet als nieuwe S&O-uitgave.",
                "\"We schaffen een R&D-installatie van €1.500.000 aan én willen er ook EIA op aanvragen\" → Verboden samenloop! Bedrijfsmiddelen waarop EIA of MIA is verkregen mogen niet in de WBSO-K&U, én uitgaven ≥ €1 mln worden over 5 jaar (max. 20%/jaar) gespreid."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Omslagpunt & Werkelijke K&U Winnen Ruimschoots",
                    "title": "Lab- en machine-ontwikkelaar met 4.000 S&O-uren en €115.000 verbruiksmaterialen",
                    "sector": "Industrie / R&D-Lab (regulier, binnen 1e schijf ruimte)",
                    "investment": "Forfait zou zijn: 1.800 × €10 + 2.200 × €4 = €26.800. Werkelijke K&U: €115.000 aan 100% dienstbare materialen en testopstelling (geen EIA/MIA, betaald in 2026)",
                    "calculation": "Extra grondslag = €115.000 − €26.800 = €88.200 × 36% (1e schijf)",
                    "outcome": "€31.752 extra WBSO-voordeel bovenop het forfait (na ~€3.500 advies/adminlast ruim €28.250 nettowinst)."
                },
                {
                    "label": "Casus B — Uitgave ≥ €1.000.000 & EIA-Samenloopafweging",
                    "title": "Testinstallatie van €1.500.000 (80% S&O-inzetbaar): WBSO-K&U vs. 40% EIA",
                    "sector": "Industrie / Chemie (bedrijf al boven €391.020 grondslag = 16% 2e schijf; 25,8% Vpb)",
                    "investment": "Uitgave €1.500.000 × 80% S&O-dienstbaar = €1.200.000; 20%-regel = max. €240.000/jaar gedurende 5 jaar",
                    "calculation": "WBSO (2e schijf 16% × €240.000 = €38.400/jr × 5 jr mits 5 jr 80% S&O) = €192.000 vs. EIA (40% × €1.500.000 × 25,8% Vpb) = €154.800 direct (combinatie op zelfde middel verboden!)",
                    "outcome": "WBSO levert €37.200 meer op over 5 jaar, maar vereist 5 jaar lang 80% S&O-inzetbaarheid en voldoende 2e-schijfloondruk; EIA geeft €154.800 direct liquiditeitsvoordeel zónder 5-jaarseis — strategische keuze voor directie."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "EIA of MIA claimen op hetzelfde bedrijfsmiddel als WBSO-uitgaven",
                    "risk": "De wet sluit combinatie van WBSO-uitgaven en EIA/MIA op één bedrijfsmiddel strikt uit; dubbelop melden leidt tot integrale correctie en mogelijke boete.",
                    "recovery": "Maak vóór bestelling van dure testapparatuur (en zeker binnen de 3-maanden EIA-klok!) een keiharde vergelijking tussen WBSO (16–36% gespreid/pro-rata) en EIA (40% × Vpb ineens)."
                },
                {
                    "rank": "#2",
                    "title": "Factuurdatum vs. daadwerkelijke betaaldatum en post-indeling negeren",
                    "risk": "Voor werkelijke K&U geldt het kasstelsel: facturen van december die pas in januari betaald worden tellen NIET mee in dat S&O-jaar! Bovendien mag je niet achteraf met volledig nieuwe kostencategorieën schuiven.",
                    "recovery": "Zorg dat alle opgevoerde S&O-facturen uiterlijk 31 december daadwerkelijk vanaf de bank betaald zijn en gebruik het officiële RVO Invoermodel Kosten & Uitgaven."
                },
                {
                    "rank": "#3",
                    "title": "Tweedehands machines, uitbesteding of algemene laptops opvoeren",
                    "risk": "Gebruikte bedrijfsmiddelen (inclusief intern herbestemde machines), ingehuurde arbeid/advies en algemene ICT-hardware of Office-licenties worden bij RVO-controle direct afgekeurd.",
                    "recovery": "Toets elke post streng op vier criteria: 1) uitsluitend dienstbaar aan eigen S&O, 2) niet eerder gebruikt (bij uitgaven), 3) geen uitbesteding/inhuur, 4) betaald tijdens toegekende S&O-periode."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Bereken het persoonlijke K&U-forfait eerst", "detail": "Reken (min(uren, 1800) × €10) + (max(0, uren - 1800) × €4) uit als harde ondergrens waar werkelijke K&U ruimschoots boven moet zitten."},
                {"step": "2. Kwalificeer elke kosten- en uitgavenpost streng", "detail": "Filter tweedehands spullen, algemene ICT, uitbesteding, afschrijvingen, grond, verzekeringen en EIA/MIA-investeringen er direct uit."},
                {"step": "3. Toets gebruikerswaarde, 20%-regel & kasstelsel", "detail": "Check 100% exclusieve dienstbaarheid (of objectieve toerekening bij uitgaven), de 20%-spreiding bij ≥€1 mln én betaling binnen het kalenderjaar."},
                {"step": "4. Leg de jaarlijkse keuze onherroepelijk vast vóór aanvraag 1", "detail": "Dien pas in nadat de directie bewust kiest voor forfait of werkelijk, en koppel bij werkelijk meteen het RVO Invoermodel Excel aan de boekhouding."}
            ],
            "nlBestPractice": (
                "Hanteer als vuistregel een drempel van minimaal €15.000 à €20.000 aan netto extra WBSO-voordeel (dus circa "
                "€50.000+ boven het forfait in de 1e schijf) voordat je voor werkelijke K&U kiest; bij softwarebedrijven is "
                "het forfait in 95% van de gevallen financieel én qua auditrisico superieur."
            ),
            "stackingLinks": [
                {"label": "Check 3-maanden EIA-regels bij samenloopkeuze apparatuur", "relation": "Alternatief", "targetModuleId": 1},
                {"label": "Beheers schuifregels voor K&U-bedragen in realisatiemelding", "relation": "Vervolgstap", "targetModuleId": 61},
                {"label": "Bereid het RVO-Invoermodel voor op een S&O-audit", "relation": "Vervolgstap", "targetModuleId": 62}
            ]
        },
        "scenes": [
            {
                "title": "1. Forfait vs. Werkelijke K&U: De Onherroepelijke Jaarkeuze",
                "durationSec": 75,
                "citation": "Handleiding WBSO 2026 §1.5",
                "spokenText": (
                    "Welkom bij Module 57, een echte specialistenmodule over Kosten en Uitgaven. Naast de S&O-uren verhoogt "
                    "de WBSO je grondslag voor materialen, proefopstellingen en specifieke apparatuur. Bij je allereerste "
                    "aanvraag voor een kalenderjaar maak je een onherroepelijke keuze tussen twee regimes: het vaste forfait "
                    "zonder extra bonnetjes, óf het opvoeren van werkelijke kosten en uitgaven. Later in het jaar wisselen "
                    "is wettelijk verboden!"
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Keuzeregime Kosten & Uitgaven (K&U) 2026",
                    "subheading": "Onherroepelijk vastgelegd bij de 1e WBSO-aanvraag van het kalenderjaar",
                    "items": [
                        {"label": "Forfait (≤1.800 uren)", "value": "€10 / S&O-uur", "note": "Maximaal €18.000 zonder enige K&U-administratie", "tone": "success"},
                        {"label": "Forfait (>1.800 uren)", "value": "€4 / S&O-uur", "note": "Bijv. 4.000 uren = €18.000 + €8.800 = €26.800 forfait", "tone": "primary"},
                        {"label": "Werkelijke K&U", "value": "Kasstelsel (betaald)", "note": "Alleen eigen S&O-consumables & nieuwe apparatuur; zware auditlast", "tone": "warning"},
                        {"label": "Regimewissel in zelfde jaar", "value": "Niet toegestaan", "note": "Keuze bij 1e aanvraag geldt verplicht voor alle 4 aanvragen/jaar", "tone": "danger"}
                    ],
                    "callout": "Weet je vooraf dat in Q3 een dure testmachine gekocht wordt? Kies dan al bij de december-aanvraag voor werkelijke K&U!"
                }
            },
            {
                "title": "2. Strenge Regels voor Kosten, Uitgaven & Uitsluitingen",
                "durationSec": 85,
                "citation": "Handleiding WBSO 2026 §1.5.2 & Bijlage C",
                "spokenText": (
                    "Wat mag wél en niet onder werkelijke K&U? 'Kosten' zijn verbruiksgoederen, energie of specifieke huur "
                    "die honderd procent uitsluitend dienstbaar zijn aan je eigen S&O. 'Uitgaven' zijn nieuwe, niet eerder "
                    "gebruikte apparatuur en instrumenten, waarbij uitgaven vanaf één miljoen euro maximaal voor twintig "
                    "procent per jaar over vijf jaar meetellen. Hard uitgesloten zijn: uitbesteed werk, tweedehands spullen, "
                    "algemene ICT, afschrijvingen, en elk bedrijfsmiddel met EIA of MIA."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Wettelijke Spelregels Werkelijke Kosten & Uitgaven",
                    "subheading": "Vier strenge filters voordat een euro op het RVO Invoermodel mag",
                    "items": [
                        {"label": "Dienstbaarheid", "value": "Exclusief S&O", "note": "Kosten 100% voor S&O; uitgaven pro-rata S&O-gebruik vanaf ingebruikname", "tone": "primary"},
                        {"label": "Uitgaven ≥ €1 mln", "value": "Max. 20% / jaar", "note": "Gespreid over 5 jaar, mits in alle 5 jaren dienstbaar aan S&O", "tone": "warning"},
                        {"label": "Kasstelsel-eis", "value": "Betaald in kalenderjaar", "note": "Factuur in december betaald in januari = volgend kalenderjaar (of niet)", "tone": "neutral"},
                        {"label": "Harde uitsluitingen", "value": "0% aftrekbaar", "note": "Uitbesteding, inhuur, tweedehands, algemene ICT, grond & EIA/MIA", "tone": "danger"}
                    ],
                    "callout": "Let op: je mag later bij realisatie wel schuiven met bedragen binnen goedgekeurde K&U, maar nooit totaal nieuwe posten toevoegen!"
                }
            },
            {
                "title": "3. Klantsignalen: Wanneer Adviserend Ingrijpen op K&U?",
                "durationSec": 75,
                "citation": "Subvention Fiscale K&U-Praktijk",
                "spokenText": (
                    "In klantgesprekken hoor je meteen wanneer een ondernemer zich rijk rekent op K&U. Zegt een ICT-bedrijf dat "
                    "ze vijf nieuwe laptops en Microsoft-licenties willen opvoeren, dan haal je er meteen het rode potlood "
                    "doorheen: algemeen inzetbare ICT is uitgesloten. Meldt een chemiebedrijf een testinstallatie van "
                    "anderhalf miljoen, dan moet je direct samen met de EIA-specialist rekenen omdat EIA en WBSO op hetzelfde "
                    "apparaat elkaar uitsluiten."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "K&U-Signalen die Direct om Toetsing Vragen",
                    "subheading": "Herken kansrijke materiaaldossiers en verboden kostenposten",
                    "items": [
                        {"label": "\"Laptops & cloud-licenties voor devs\"", "value": "Kies Forfait!", "note": "Algemene ICT en kantoorsoftware vallen volledig buiten werkelijke K&U", "tone": "danger"},
                        {"label": "\"€90k uitbesteed aan onderzoeksbureau\"", "value": "Uitgesloten", "note": "Uitbesteed R&D en ingehuurde ZZP'ers tellen nooit als K&U", "tone": "danger"},
                        {"label": "\"€140k eigen testopstelling zonder verkoop\"", "value": "Werkelijke K&U loont", "note": "Verslaat het forfait ruimschoots mits alles nieuw en betaald in jaar", "tone": "success"},
                        {"label": "\"Machine €1,5M + ook EIA aanvragen\"", "value": "EIA vs. WBSO kiezen!", "note": "Samenloop op één bedrijfsmiddel is verboden; reken netto kasstroom", "tone": "warning"}
                    ],
                    "callout": "Check bij dure R&D-apparatuur vóór bestelling altijd of EIA (40% ineens) of WBSO-K&U over 5 jaar meer oplevert."
                }
            },
            {
                "title": "4. Rekenmodellen: Break-even & €1,5 Mln Testinstallatie",
                "durationSec": 85,
                "citation": "Handleiding WBSO 2026 Bijlage C; Belastingdienst EIA 2026",
                "spokenText": (
                    "Laten we twee specialistische cases doorrekenen. In Casus A heeft een lab vierduizend S&O-uren; het "
                    "forfait bedraagt zesentwintigduizend achthonderd euro. Met honderdvijftienduizend euro aan echte "
                    "verbruiksmaterialen levert werkelijke K&U eenendertigduizend zevenhonderdtweeënvijftig euro extra "
                    "voordeel op in de eerste schijf. In Casus B wegen we bij een apparaat van anderhalf miljoen af: "
                    "WBSO over vijf jaar in de tweede schijf geeft honderdtweeënnegentigduizend euro, tegen honderdvierenvijftigduizend "
                    "achthonderd euro directe EIA."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Specialistische K&U-Calculaties & EIA-Afweging",
                    "subheading": "Break-even ten opzichte van forfait en de 20%-regel bij ≥€1 mln",
                    "items": [
                        {"label": "Lab 4.000 u: Forfait vs. €115k K&U", "value": "+€88.200 grondslag", "note": "€115.000 − (€18.000 + €8.800) = €88.200 extra in 36% 1e schijf", "tone": "primary"},
                        {"label": "Netto extra WBSO-cash door K&U", "value": "+€31.752", "note": "Ruimschoots rendabel na aftrek van ca. €3.500 dossierkosten", "tone": "success"},
                        {"label": "€1,5 mln apparaat (80% S&O; 20%/jr; 2e schijf)", "value": "€192.000 (5 jr)", "note": "€240k/jr × 16% = €38.400/jr (eist 5 jaar 80% S&O-inzet!)", "tone": "neutral"},
                        {"label": "Alternatief: 40% EIA ineens (25,8% Vpb)", "value": "€154.800 direct", "note": "Direct voordeel in jaar 1 zonder 5-jaarseis (combineren verboden)", "tone": "warning"}
                    ],
                    "callout": "De 20%-regel maakt werkelijke K&U op papier soms hoger over 5 jaar, maar verliest bij lagere toekomstige S&O-inzet of acute cashbehoefte van EIA."
                }
            },
            {
                "title": "5. Drie Kostbare Valkuilen bij Werkelijke K&U",
                "durationSec": 80,
                "citation": "RVO Controles Werkelijke Kosten en Uitgaven",
                "spokenText": (
                    "Bijna elke zware RVO-correctie in de maak- en chemiesector draait om K&U. Op nummer één staat verboden "
                    "samenloop met EIA of MIA op dezelfde investering. Op nummer twee staat het kasstelsel en verlate "
                    "betaling: een factuur uit december die in januari van de bank gaat telt niet meer mee voor dat jaar, "
                    "net als vergeten posten die je tijdens het jaar niet hebt aangevraagd. Op nummer drie staan tweedehands "
                    "of intern doorgeschoven machines."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Valkuilen bij Werkelijke Kosten & Uitgaven",
                    "subheading": "Fouten die tot directe terugvordering via correctiebeschikking leiden",
                    "items": [
                        {"label": "#1 Samenloop met EIA / MIA", "value": "Verboden dubbelclaim", "note": "EIA/MIA-bedrijfsmiddel mag nooit in WBSO-uitgaven worden opgenomen", "tone": "danger"},
                        {"label": "#2 Kasstelsel & Late Betaling", "value": "€0 in S&O-jaar", "note": "Alleen daadwerkelijk in de periode betaalde facturen tellen mee", "tone": "danger"},
                        {"label": "#3 Tweedehands / Uitbesteed", "value": "Direct afgekeurd", "note": "Gebruikte machines, inhuur, algemene ICT & BTW-verrekenbaar eruit", "tone": "warning"}
                    ],
                    "callout": "Houd per K&U-item in het RVO Invoermodel direct naast elkaar: offerte, opdrachtbevestiging, factuur én bankafschrift!"
                }
            },
            {
                "title": "6. Adviesworkflow: Omslagpunttoets & RVO Invoermodel",
                "durationSec": 80,
                "citation": "Subvention Specialistische K&U-Workflow",
                "spokenText": (
                    "Pas als specialist daarom altijd deze vierstappen-check toe vóór de eerste aanvraag van het jaar. "
                    "Bereken eerst het exacte forfait op basis van de urenraming. Filter vervolgens alle uitgesloten posten "
                    "zoals algemene ICT, uitbesteding, tweedehands en EIA/MIA-apparatuur weg. Check daarna of alle facturen "
                    "vóór eenendertig december betaald zijn én houd voldoende buffer boven het forfait. Zo verlies je geen euro "
                    "en sta je ijzersterk bij elke RVO-audit."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "K&U-Beslisprotocol vóór Aanvraag 1",
                    "subheading": "Van break-even berekening naar sluitend RVO Invoermodel",
                    "items": [
                        {"label": "Stap 1: Forfait berekenen", "value": "€10 / €4 benchmark", "note": "Bereken de zekere, administratievrije forfaitaire K&U-grondslag", "tone": "primary"},
                        {"label": "Stap 2: Harde Postenfilter", "value": "Uitsluitingen weg", "note": "Geen tweedehands, uitbesteding, laptops, grond of EIA/MIA-middelen", "tone": "danger"},
                        {"label": "Stap 3: Kas- & 20%-toets", "value": "Betaling ≤ 31 dec", "note": "Check levering, ingebruikname, 20%-plafond ≥€1M en betalingsbewijs", "tone": "warning"},
                        {"label": "Stap 4: Drempelbesluit", "value": "≥ €15k netto extra?", "note": "Alleen bij ruime netto meerwaarde werkelijk K&U kiezen + Invoermodel", "tone": "success"}
                    ],
                    "callout": "Vergeet nooit: een WBSO-aanvraag met werkelijke K&U heeft een langere behandeltermijn (doorgaans ~8 weken) dan uren+forfait."
                }
            }
        ],
        "quiz": [
            {
                "question": "Hoe hoog is het forfait voor kosten en uitgaven (K&U) voor een werkgever met 3.000 gerealiseerde S&O-uren in 2026?",
                "options": [
                    "€12.000 (3.000 × €4)",
                    "€22.800 (1.800 × €10 + 1.200 × €4)",
                    "€30.000 (3.000 × €10)",
                    "€18.000 (het forfait is altijd afgetopt op 1.800 uur)"
                ],
                "correct": 1,
                "explanation": "De eerste 1.800 S&O-uren geven €10 per uur (€18.000) en alle uren daarboven €4 per uur (1.200 × €4 = €4.800), totaal €22.800 grondslag.",
                "citation": "Handleiding WBSO 2026 §1.5.1"
            },
            {
                "question": "Een bedrijf kiest in december voor de eerste 2026-aanvraag voor het K&U-forfait. In juli koopt men alsnog een nieuw exclusief R&D-meetapparaat van €120.000. Kan men in aanvraag 3 switchen naar werkelijke K&U?",
                "options": [
                    "Ja, voor elke nieuwe aanvraag mag je opnieuw kiezen",
                    "Ja, mits de aankoop boven €50.000 ligt",
                    "Nee, de keuze tussen forfait en werkelijke K&U bij de eerste aanvraag van het kalenderjaar geldt onherroepelijk voor dat hele kalenderjaar",
                    "Alleen met schriftelijke toestemming van de Belastingdienst"
                ],
                "correct": 2,
                "explanation": "De keuze voor forfait of werkelijke K&U wordt bij de eerste WBSO-aanvraag voor het kalenderjaar definitief gemaakt en kan in datzelfde kalenderjaar niet worden gewijzigd.",
                "citation": "Art. 23 WVA; Handleiding WBSO 2026 §1.5"
            },
            {
                "question": "Welke kosten- of uitgavenpost komt NIET in aanmerking onder werkelijke K&U in de WBSO?",
                "options": [
                    "Verbruiksmaterialen die uitsluitend worden gebruikt in een destructieve S&O-proefopstelling",
                    "De aanschaf van een nieuw, niet eerder gebruikt laboratoriuminstrument voor eigen S&O zonder EIA/MIA",
                    "Tweedehands machines, uitbesteed onderzoek aan derden, algemene laptops/licenties en investeringen waarop EIA of MIA wordt geclaimd",
                    "De huur van specifieke testapparatuur die uitsluitend voor het eigen S&O wordt ingezet"
                ],
                "correct": 2,
                "explanation": "Tweedehands bedrijfsmiddelen, uitbesteed R&D-werk, algemeen inzetbare ICT-middelen en bedrijfsmiddelen met EIA of MIA zijn expliciet uitgesloten van WBSO K&U.",
                "citation": "Handleiding WBSO 2026 §1.5.2 & §1.6"
            },
            {
                "question": "Hoe behandelt de WBSO een nieuw aangeschaft S&O-bedrijfsmiddel van €1.200.000 dat voor 100% exclusief voor eigen S&O wordt gebruikt?",
                "options": [
                    "De volledige €1.200.000 telt in het jaar van aankoop ineens mee als WBSO-uitgave",
                    "Er geldt geen maximum; alleen de jaarlijkse fiscale afschrijving telt mee",
                    "Bij uitgaven ≥ €1.000.000 komt per kalenderjaar maximaal 20% van de aanschafwaarde (€240.000) in aanmerking, mits het in alle 5 jaren dienstbaar blijft aan S&O",
                    "Apparatuur boven €1.000.000 is volledig uitgesloten van de WBSO"
                ],
                "correct": 2,
                "explanation": "Voor S&O-bedrijfsmiddelen van €1 miljoen of meer wordt de uitgave verplicht gespreid: maximaal 20% per kalenderjaar over 5 jaar, pro-rata S&O-dienstbaarheid.",
                "citation": "Handleiding WBSO 2026 §1.5.2 & Bijlage C"
            },
            {
                "question": "Op 18 december 2026 wordt een goedgekeurde S&O-materiaalpartij van €40.000 geleverd en gefactureerd, maar de bankbetaling vindt pas plaats op 8 januari 2027. Mag de €40.000 mee in de 2026-realisatiemelding?",
                "options": [
                    "Ja, want de factuurdatum en levering liggen in 2026",
                    "Nee, voor werkelijke K&U in de WBSO geldt het kasstelsel: zowel de kosten/uitgaven als de daadwerkelijke betaling moeten in 2026 hebben plaatsgevonden",
                    "Ja, voor 50% in 2026 en 50% in 2027",
                    "Alleen als het om een starter gaat"
                ],
                "correct": 1,
                "explanation": "Werkelijke K&U volgen het kasstelsel (gemaakt én betaald); een betaling op 8 januari 2027 telt niet mee als gerealiseerde 2026-kosten en moet voor 2026 uit de mededeling blijven.",
                "citation": "Handleiding WBSO 2026 §1.5.2"
            },
            {
                "question": "Waarom kies je bij de aanschaf van een nieuw energiezuinig testapparaat van €500.000 vooraf bewust tussen EIA (Module 1) en WBSO werkelijke K&U?",
                "options": [
                    "Omdat de belastingdienst alle WBSO-aanvragen doorstuurt naar de EIA-commissie",
                    "Omdat je op hetzelfde bedrijfsmiddel wettelijk niet zowel EIA/MIA als WBSO-uitgaven mag claimen",
                    "Omdat EIA alleen voor software geldt",
                    "Omdat een apparaat van €500.000 onder de €1 miljoen-grens valt en dus 0% WBSO krijgt"
                ],
                "correct": 1,
                "explanation": "De WVA sluit bedrijfsmiddelen waarvoor EIA of MIA is verkregen uit van WBSO-uitgaven; je moet dus vooraf rekenen welke fiscale regeling (40% EIA-winstaftrek vs. 16–36% WBSO-grondslag) netto het meest oplevert.",
                "citation": "Handleiding WBSO 2026 §1.6; RVO.nl/eia"
            }
        ],
        "onePager": [
            {"title": "Forfait-Formule 2026", "body": "€10 per S&O-uur voor de eerste 1.800 uren (€18.000) + €4 per S&O-uur voor alle uren daarboven."},
            {"title": "Onherroepelijke Keuze", "body": "Keuze bij 1e aanvraag van het kalenderjaar geldt onherroepelijk voor dat gehele jaar; later switchen kan niet."},
            {"title": "Voorwaarden Werkelijke K&U", "body": "Uitsluitend dienstbaar aan eigen S&O, vooraf per project begroot, niet eerder gebruikt (uitgaven) en betaald in het jaar."},
            {"title": "Kasstelsel (Betaaldatum!)", "body": "Niet factuurdatum maar daadwerkelijke bankbetaling uiterlijk 31 december bepaalt of de post in dat kalenderjaar telt."},
            {"title": "De 20%-Regel (≥ €1 mln)", "body": "Bedrijfsmiddelen vanaf €1.000.000 tellen max. 20% per kalenderjaar mee (5 jaar lang pro-rata S&O-inzet)."},
            {"title": "Harde Uitsluitingen", "body": "Uitbesteed R&D, inhuur, tweedehands spullen, algemene ICT/laptops, afschrijvingen, grond en verrekenbare btw."},
            {"title": "EIA / MIA Sluipmoordenaar", "body": "Bedrijfsmiddelen met EIA of MIA zijn verboden in WBSO-uitgaven: vergelijk vooraf welke optie netto wint."},
            {"title": "Break-even Vuistregel", "body": "Pas kiezen voor werkelijke K&U als dit minimaal ~€50.000+ (1e schijf) boven het forfait uitkomt i.v.m. auditlast."}
        ]
    },
])

MODULES.extend([
    {
        "id": 58,
        "code": "Module 58",
        "scheme": "WBSO",
        "track": "Deadlines, S&O-Administratie & Audit",
        "level": "Basis",
        "schemeType": "Fiscaal",
        "allocationType": "Verplichte aanvraag VOORAF",
        "title": "Fatale Deadlines WBSO: Maandgrens, 20 December voor 1 Januari & Vormvrije Aanvraag",
        "durationSec": 430,
        "durationLabel": "7:10",
        "estManualReadMin": 52,
        "teams": ["Alle teams", "Secretariaat", "IT", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Handleiding WBSO 2026 §1.2 & §2; RVO.nl/wbso/aanvraagproces",
        "legalBasis": "Art. 22 lid 1–3 WVA (fatale indieningstermijnen & minimumduur)",
        "context": {
            "policyWhy": (
                "De WBSO is strikt toekomstgericht: iedere euro belastingkorting moet vooraf worden aangevraagd voordat de "
                "werkzaamheden aanvangen. De wet kent harde maandgrenzen, een vervroegde decemberdeadline op 20 december "
                "voor een jaarstart per 1 januari, een minimumduur van drie maanden en een maximum van vier aanvragen per "
                "kalenderjaar voor werkgevers. Wie één dag mist, verliest onherroepelijk hele projectmaanden."
            ),
            "clientSignals": [
                "\"We willen per 1 januari doorontwikkelen; 20 december valt dit jaar op zondag dus maandag 21 december kan vast nog?\" → Direct alarm! Voor elektronische indiening via Mijn RVO geldt 20 december 23:59 uur keihard zonder weekendverlenging; 21 december betekent vroegste startdatum 1 februari!",
                "\"Het is al 29 september, kunnen we dit kalenderjaar helemaal geen WBSO meer aanvragen?\" → Snel handelen: 30 september is de allerlaatste dag om per 1 oktober voor precies 3 maanden (okt-dec) aan te vragen voor dat jaar!",
                "\"We krijgen onze technische teksten vóór 20 december niet meer af én onze eHerkenning-ketenmachtiging duurt nog twee weken\" → Reddingsboei: dien als intermediair (op tijd!) een vormvrije aanvraag in en vul die zodra de machtiging binnen is één keer volledig aan!",
                "\"We hebben dit jaar al vier losse aanvragen gedaan en willen in september nog een vijfde indienen\" → Blokkade! S&O-inhoudingsplichtigen (werkgevers) mogen maximaal 4 aanvragen per kalenderjaar indienen (IB-ondernemers onbeperkt).",
                "\"We beginnen 15 april met ons nieuwe team, dus we dienen op 10 april nog even in\" → Te laat voor april! Start is altijd de 1e van de kalendermaand volgend op indiening: 10 april betekent startdatum 1 mei.",
                "\"We hebben op 19 december een vormvrije aanvraag ingediend maar besluiten het project toch niet uit te voeren\" → Belangrijk: trek een overbodige vormvrije aanvraag tijdig in Mijn RVO in, zodat geen zinloze aanvraag blijft tellen in het max-4 quotum."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Schade van 1 Dag te Laat (21 dec i.p.v. 20 dec)",
                    "title": "Softwarebedrijf mist 20 decemberdeadline en start pas op 1 februari",
                    "sector": "IT / Productontwikkeling (regulier, 500 S&O-uren/maand)",
                    "investment": "Jaarplan 6.000 uur × €40 = €240.000 + €34.800 forfait (€274.800 grondslag). Start per 1 feb (11 mnd) geeft 5.500 u × €40 + €32.800 forfait = €252.800",
                    "calculation": "Start 1 jan: 36% × €274.800 = €98.928 vs. Start 1 feb: 36% × €252.800 = €91.008",
                    "outcome": "€7.920 netto kasverlies door slechts één dag vertraging rondom 20 december (1 volle maand S&O definitief verloren)."
                },
                {
                    "label": "Casus B — Noodredding op 29 September + Vormvrije Aanvraag",
                    "title": "Laatste 3-maandsvenster van het lopende jaar redden vóór 30 september",
                    "sector": "Industrie / Automatisering (regulier)",
                    "investment": "Vormvrije aanvraag ingediend op 30 september voor okt–dec (exact 3 maanden minimumduur): 1.050 u × €29 (€30.450) + €10.500 forfait = €40.950",
                    "calculation": "36% × €40.950 (1 oktober indienen had start opgeschoven naar 1 januari volgend jaar = €0 in lopend jaar)",
                    "outcome": "€14.742 WBSO-voordeel voor Q4 zekergesteld dankzij tijdige vormvrije indiening vóór 23:59 uur op 30 september."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "20 december laten schieten of denken dat weekenden uitstel geven",
                    "risk": "Wanneer 20 december op een zaterdag of zondag valt blijft 20 december 23:59 uur fataal; indienen op 21 december verschuift de startdatum naar 1 februari.",
                    "recovery": "Zet voor alle doorlopende én nieuwe WBSO-klanten 1 december als interne kantoor-deadline en dien uiterlijk 18 december volledig of vormvrij in."
                },
                {
                    "rank": "#2",
                    "title": "eHerkenning eH3 en ketenmachtiging te laat aanvragen",
                    "risk": "Zonder eHerkenning niveau 3 (met machtiging 'RVO diensten op niveau eH3') kom je Mijn RVO niet in; de levertijd van een leverancier bedraagt vaak enkele weken.",
                    "recovery": "Check bij de allereerste klant-intake direct de eH3-status en gebruik bij tijdnood tijdig een vormvrije aanvraag terwijl de ketenmachtiging loopt."
                },
                {
                    "rank": "#3",
                    "title": "Na 30 september nog voor het lopende jaar proberen in te dienen of 4-limiet breken",
                    "risk": "Door de minimale aanvraagperiode van 3 maanden kan een werkgever na 30 september niet meer aanvragen voor het lopende jaar; ook een 5e aanvraag wordt geweigerd.",
                    "recovery": "Plan Q4-projecten vóór 30 september, bundel tussentijdse projecten om binnen maximaal 4 aanvragen per jaar te blijven en let op de 3-maanden regel."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. eHerkenning eH3 & quotum checken", "detail": "Verifieer meteen of de klant eHerkenning eH3 heeft, de ketenmachtiging actief is en hoeveel van de max. 4 aanvragen dit jaar nog over zijn."},
                {"step": "2. Startdatum terugrekenen vanaf maandgrens", "detail": "Start is altijd de 1e van de volgende maand (aanvraag ≤ laatste dag voorgaande maand), minimaal 3 maanden lang en uiterlijk 30 september voor Q4."},
                {"step": "3. 20 december als harde jaargrens borgen", "detail": "Plan voor start per 1 januari alle intakegesprekken in november, zodat uiterlijk 20 december 23:59 uur wordt ingediend."},
                {"step": "4. Vormvrije aanvraag als noodrem benutten", "detail": "Red het starttijdstip bij tijdnood met een vormvrije aanvraag met basisgegevens en vul die later één keer volledig aan (of trek in als hij vervalt)."}
            ],
            "nlBestPractice": (
                "Stel in het CRM van het advieskantoor drie harde kalenderblokken in: 15 november (voorbereiden 20 december), "
                "15 maart/juni/september (kwartaalstart + uiterste Q4-deadline 30 september) en controleer eH3-machtigingen al "
                "tijdens de kennismaking."
            ),
            "stackingLinks": [
                {"label": "Check hoeveel uren na aanvraag vastgelegd moeten worden (10 werkdagen)", "relation": "Vervolgstap", "targetModuleId": 59},
                {"label": "Plan tijdig voor nieuwe 2027-schijfgrens vóór 20 dec 2026", "relation": "Vervolgstap", "targetModuleId": 66},
                {"label": "Vergelijk WBSO-voorafdeadline met 3-mnd achteraftermijn EIA", "relation": "Alternatief", "targetModuleId": 1}
            ]
        },
        "scenes": [
            {
                "title": "1. Waarom WBSO-Deadlines Onverbiddelijk Fataal Zijn",
                "durationSec": 70,
                "citation": "Art. 22 WVA; Handleiding WBSO 2026 §1.2 & §2",
                "spokenText": (
                    "Welkom bij Module 58 over de fatale deadlines van de WBSO. Anders dan bij EIA of MIA\\Vamil, waar je "
                    "tot drie maanden ná een bestelling mag melden, kent de WBSO nul terugwerkende kracht. Iedere minuut "
                    "S&O-werk moet in de toekomst liggen op het moment dat de digitale verzendknop in Mijn RVO is ingedrukt. "
                    "Eén dag te laat betekent direct een volle kalendermaand aan belastingkorting verliezen."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "WBSO Deadlinekalender & Limieten 2026",
                    "subheading": "Alle harde tijdsloten die elke adviseur en secretaresse uit het hoofd kent",
                    "items": [
                        {"label": "Reguliere maandgrens", "value": "Laatste dag maand", "note": "Start altijd op de 1e van de kalendermaand ná indiening", "tone": "primary"},
                        {"label": "Start per 1 januari", "value": "Uiterlijk 20 dec", "note": "Ook als 20 december op een zaterdag of zondag valt!", "tone": "danger"},
                        {"label": "Laatste kans lopend jaar", "value": "30 september", "note": "Minimale aanvraagperiode voor werkgevers is 3 maanden (okt-dec)", "tone": "warning"},
                        {"label": "Aanvraagquotum B.V.", "value": "Max. 4 / jaar", "note": "IB-ondernemers onbeperkt; werkgevers max. 4 aanvragen per jaar", "tone": "neutral"}
                    ],
                    "callout": "De startdatum is altijd de 1e dag van de volgende maand: aanvragen op 2 mei betekent start op 1 juni (en niet 2 mei)."
                }
            },
            {
                "title": "2. De 20-Decemberregel, 3-Maandeneis & eHerkenning eH3",
                "durationSec": 75,
                "citation": "RVO.nl/wbso/aanvraagproces; Handleiding WBSO 2026",
                "spokenText": (
                    "Waarom ligt de deadline voor één januari niet op eenendertig december maar op twintig december? Omdat de "
                    "wetgever RVO en ondernemers vóór de feestdagen duidelijkheid geeft. Belangrijk detail: valt twintig "
                    "december in het weekend — zoals zondag twintig december tweeduizendzesentwintig — dan schuift de "
                    "indieningsdatum niét door naar maandag! Ook belangrijk: iedere aanvraag beslaat minimaal drie maanden en "
                    "vereist eHerkenning niveau drie."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Vier Harde Formele Spelregels Rondom Indiening",
                    "subheading": "Geen uitstel bij feestdagen en strakke toegangseisen in Mijn RVO",
                    "items": [
                        {"label": "20 december (23:59 u)", "value": "Geen weekend-uitstel", "note": "Indienen op 21 dec = vroegste startdatum 1 februari", "tone": "danger"},
                        {"label": "Minimumperiode", "value": "Minimaal 3 maanden", "note": "Daarom is 30 sept laatste kans voor kalenderjaar (1 okt–31 dec)", "tone": "warning"},
                        {"label": "eHerkenning eH3", "value": "Niveau 3 + machtiging", "note": "'RVO diensten op niveau eH3'; levertijd vaak 2 tot 4 weken", "tone": "primary"},
                        {"label": "Vormvrije aanvraag", "value": "1× volledig aanvullen", "note": "Slaat datum vast; adviseur kan daarna met ketenmachtiging aanvullen", "tone": "success"}
                    ],
                    "callout": "Een volledige WBSO-aanvraag kost 8 tot 12 weken beoordeling; een vormvrije aanvraag verlengt die termijn met het aantal dagen tot aanvulling."
                }
            },
            {
                "title": "3. Klantsignalen: Spoedklussen, Ketenmachtigingen & Quotum",
                "durationSec": 70,
                "citation": "Subvention Secretariaat & Intakeprotocol",
                "spokenText": (
                    "Op een advieskantoor zie je noodsituaties vaak vlak voor de maandgrens binnenkomen. Een klant belt "
                    "op zeventien december en zegt: onze eHerkenning is verlopen, of onze CTO is nog op wintersport. Op "
                    "dat moment is de vormvrije aanvraag jouw reddingsboei: vul de basisgegevens in om twintig december "
                    "te halen en werk de technische tekst direct begin januari uit."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Tijdskritische Klantsignalen & Noodacties",
                    "subheading": "Direct schakelen vóórdat 23:59 uur op de maandgrens voorbij is",
                    "items": [
                        {"label": "\"eH3 duurt nog 2 weken\"", "value": "Vormvrij indieningspad", "note": "Intermediair kan zonder ketenmachtiging soms vormvrij redden of klant eH3", "tone": "warning"},
                        {"label": "\"Het is al 28 september!\"", "value": "Q4-redding ≤30 sept", "note": "Laatste venster voor lopende jaar; anders vervalt het hele jaar", "tone": "danger"},
                        {"label": "\"We willen een 5e aanvraag doen\"", "value": "Quotum vol (max 4)", "note": "Niet mogelijk voor B.V.'s; bundel nieuwe projecten vóór indiening", "tone": "danger"},
                        {"label": "\"Vormvrij niet meer nodig\"", "value": "Direct intrekken", "note": "Trek ongebruikte vormvrije aanvraag in via Mijn RVO → Taken", "tone": "primary"}
                    ],
                    "callout": "Let op: bij het later aanvullen van een vormvrije aanvraag als intermediair heb je wél de definitieve ketenmachtiging nodig!"
                }
            },
            {
                "title": "4. Rekenmodellen: Kosten van 1 Dag Te Laat & Q4-Redding",
                "durationSec": 75,
                "citation": "Subvention Deadline-Rekenvoorbeelden",
                "spokenText": (
                    "Wat kost één dag uitstel rond kerst nu concreet? Kijk naar Casus A: een IT-bedrijf met zeshonderd "
                    "S&O-uren per maand — pardon, vijfhonderd uur per maand tegen veertig euro uurloon — zou bij start "
                    "op één januari bijna negenennegentigduizend euro voordeel ontvangen. Eén dag te laat op eenentwintig "
                    "december kost direct zevenduizend negenhonderdtwintig euro aan onherroepelijk verdampte loonheffingskorting. "
                    "In Casus B redt een vormvrije aanvraag op dertig september alsnog veertienduizend zevenhonderdtweeënveertig euro voor Q4."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Euro-Impact van Deadlines & Vormvrije Noodrem",
                    "subheading": "Wat 1 dag te laat rond 20 december of 30 september direct kost of oplevert",
                    "items": [
                        {"label": "Start 1 jan (6.000 u × €40 + €34,8k forfait)", "value": "€98.928 voordeel", "note": "Volle 12 maanden dekking in 36% 1e schijf", "tone": "success"},
                        {"label": "Start 1 feb door 21 dec (5.500 u × €40 + €32,8k)", "value": "€91.008 voordeel", "note": "Direct kasverlies: -€7.920 voor 1 dag vertraging!", "tone": "danger"},
                        {"label": "Vormvrij 30 sept voor Q4 (1.050 u × €29 + €10,5k)", "value": "€40.950 grondslag", "note": "Laatste 3-maandsperiode okt–dec binnen het kalenderjaar", "tone": "primary"},
                        {"label": "Gered Q4-voordeel (36%)", "value": "€14.742", "note": "Op 1 oktober indienen had €0 voor dat kalenderjaar opgeleverd", "tone": "success"}
                    ],
                    "callout": "Hoe groter het S&O-team, hoe duurder een gemiste maandgrens: bij 10 engineers kost één dag te laat vaak €15.000+."
                }
            },
            {
                "title": "5. Drie Fatale Deadline-Valkuilen in de Adviespraktijk",
                "durationSec": 70,
                "citation": "RVO Bezwaar- & Portaalpraktijk",
                "spokenText": (
                    "De drie klassieke deadlinevalkuilen zorgen jaarlijks voor grote frustratie. Op nummer één staat het "
                    "onderschatten van twintig december als keiharde bovengrens zonder weekenduitstel. Op nummer twee staat "
                    "het pas in december ontdekken dat eHerkenning niveau drie verlopen is of de ketenmachtiging ontbreekt. "
                    "En op nummer drie: denken dat je na dertig september nog een aanvraag voor het laatste kwartaal kunt indienen."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Deadline-Valkuilen bij WBSO",
                    "subheading": "Waarom RVO onverbiddelijk blijft en hoe je dit organisatorisch voorkomt",
                    "items": [
                        {"label": "#1 Weekend-mythe 20 dec", "value": "Start schuift 1 feb", "note": "Elektronische poort sluit op 20 dec 23:59 ongeacht weekenddag", "tone": "danger"},
                        {"label": "#2 Verlopen eHerkenning eH3", "value": "Portaal geblokkeerd", "note": "Levertijd 2–4 weken; vraag eH3 al bij onboarding aan", "tone": "danger"},
                        {"label": "#3 Na 30 sept indienen", "value": "Te korte periode (<3 mnd)", "note": "Start verschuift automatisch naar 1 jan van volgend kalenderjaar", "tone": "warning"}
                    ],
                    "callout": "Zorg dat het kantoorsecretariaat vóór iedere maandgrens een geautomatiseerde checklist draait op openstaande concepten."
                }
            },
            {
                "title": "6. Adviesworkflow: Deadlines & Secretariaatsbewaking",
                "durationSec": 70,
                "citation": "Subvention Proces- & Deadlineschema",
                "spokenText": (
                    "Borg deadlines daarom strak in de kantoororganisatie met vier stappen. Check bij elke intake meteen "
                    "eHerkenning niveau drie en het resterende jaarquotum van vier aanvragen. Reken direct terug naar de "
                    "eerstvolgende maandgrens of twintig december. Zet interne deadlines altijd twee weken eerder, rond "
                    "begin december. En houd de vormvrije aanvraag paraat als laatste redmiddel vóór middernacht."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Secretariaats- & Adviesprotocol Deadlines",
                    "subheading": "Zero missed deadlines in 4 vaste controle-stappen",
                    "items": [
                        {"label": "Stap 1: Toegang & Quotum", "value": "eH3 + Max. 4 check", "note": "Controleer eHerkenning eH3, machtiging en aantal aanvragen", "tone": "primary"},
                        {"label": "Stap 2: Jaarplanning", "value": "20 dec & 30 sept", "note": "Zet 1 dec en 15 sept als harde interne productie-deadlines", "tone": "warning"},
                        {"label": "Stap 3: Vormvrije Redboei", "value": "Basisdata ≤ 23:59 u", "note": "Zeker de startdatum als tekst of machtiging nog onderweg is", "tone": "success"},
                        {"label": "Stap 4: Direct Opvolgen", "value": "10-Werkdagen Uren", "note": "Start urenregistratie meteen op dag 1 van de goedgekeurde periode", "tone": "neutral"}
                    ],
                    "callout": "Wacht bij een vormvrije aanvraag nooit te lang met aanvullen: RVO wacht met beoordelen én beschikken tot het dossier compleet is."
                }
            }
        ],
        "quiz": [
            {
                "question": "Wat is de uiterste indieningsdatum om als werkgever (inhoudingsplichtige) WBSO per 1 januari 2027 te laten ingaan — óók als die datum in een weekend valt?",
                "options": [
                    "31 december 2026 om 23:59 uur",
                    "20 december 2026 om 23:59 uur (zonder uitstel bij een weekenddag)",
                    "Maandag 21 december 2026 omdat 20 december een zondag is",
                    "1 januari 2027 vóór 09:00 uur"
                ],
                "correct": 1,
                "explanation": "Voor een start op 1 januari geldt altijd 20 december als harde indieningsdeadline zonder verlenging bij zaterdag of zondag; één dag later betekent vroegste startdatum 1 februari.",
                "citation": "Art. 22 WVA; Handleiding WBSO 2026"
            },
            {
                "question": "Een bedrijf dient op 2 oktober 2026 een volledige WBSO-aanvraag in. Wat is de vroegste ingangsdatum van deze aanvraag?",
                "options": [
                    "1 oktober 2026",
                    "1 november 2026",
                    "1 januari 2027 (omdat een aanvraag minimaal 3 maanden moet beslaan en er na 30 september geen 3 volle maanden meer resten in 2026)",
                    "2 oktober 2026"
                ],
                "correct": 2,
                "explanation": "Omdat voor werkgevers een minimum aanvraagperiode van 3 kalendermaanden geldt, is 30 september de laatste dag voor start in dat jaar (okt–dec); indienen in oktober schuift door naar 1 januari.",
                "citation": "Art. 22 WVA; Handleiding WBSO 2026 §1.2"
            },
            {
                "question": "Hoeveel reguliere WBSO-aanvragen mag een werkgever (S&O-inhoudingsplichtige) maximaal per kalenderjaar indienen?",
                "options": [
                    "Maximaal 1 aanvraag per jaar",
                    "Maximaal 2 aanvragen per jaar",
                    "Maximaal 4 aanvragen per kalenderjaar",
                    "Onbeperkt aantal aanvragen"
                ],
                "correct": 2,
                "explanation": "S&O-inhoudingsplichtigen (werkgevers) mogen maximaal 4 aanvragen voor het lopende kalenderjaar indienen (IB-zelfstandigen mogen er onbeperkt indienen).",
                "citation": "RVO.nl/wbso/aanvraagproces"
            },
            {
                "question": "Wanneer zet je een 'vormvrije aanvraag' in en waar moet je daarbij op letten?",
                "options": [
                    "Na afloop van een kwartaal om gemiste uren alsnog te melden",
                    "Vóór de maandgrens of 20 december om de startdatum vast te leggen als projectteksten of ketenmachtiging nog niet rond zijn; daarna vul je de aanvraag eenmalig volledig aan",
                    "Alleen voor IB-ondernemers zonder eHerkenning",
                    "Een vormvrije aanvraag vervangt de 31-maart realisatiemelding"
                ],
                "correct": 1,
                "explanation": "De vormvrije aanvraag met basisgegevens legt tijdig de startdatum vast vóór de fatale deadline en wordt later eenmalig volledig aangevuld (of tijdig ingetrokken indien niet doorgezet).",
                "citation": "RVO.nl/wbso/aanvraagproces; Handleiding WBSO 2026"
            },
            {
                "question": "Welk digitaal inlogmiddel is minimaal verplicht voor het indienen van een WBSO-aanvraag in Mijn RVO?",
                "options": [
                    "DigiD",
                    "eHerkenning niveau 1 (eH1)",
                    "eHerkenning niveau 3 (eH3) met machtiging 'RVO diensten op niveau eH3'",
                    "Een KVK-uittreksel per e-mail naar wbso@rvo.nl"
                ],
                "correct": 2,
                "explanation": "Voor het aanvragen en beheren van WBSO als onderneming of intermediair is minimaal eHerkenning niveau 3 (eH3) met RVO-machtiging vereist.",
                "citation": "RVO.nl/wbso/aanvraagproces"
            },
            {
                "question": "Een bedrijf heeft op 19 december een vormvrije aanvraag ingediend, maar besluit in januari het project te annuleren. Wat moet er gebeuren?",
                "options": [
                    "Niets; de aanvraag vervalt vanzelf zonder gevolgen",
                    "De aanvraag direct intrekken via Mijn RVO ('Taken → Aanvraag intrekken') zodat er geen onnodige aanvraag of realisatieverplichting open blijft staan",
                    "Alsnog 0 uren doorgeven op 31 maart van het jaar ervoor",
                    "De kosten als EIA aftrekken"
                ],
                "correct": 1,
                "explanation": "Een niet doorgezette vormvrije aanvraag moet netjes worden ingetrokken in Mijn RVO, zodat het quotum niet onnodig bezet blijft en er geen verwarrende beschikking of administratie ontstaat.",
                "citation": "RVO.nl/wbso/aanvraagproces"
            }
        ],
        "onePager": [
            {"title": "Geen Terugwerkende Kraft", "body": "Ieder uur vóór ingangsdatum (1e van de maand ná indiening) is definitief uitgesloten."},
            {"title": "20 December = Fataal", "body": "Start per 1 januari vereist indiening uiterlijk 20 dec 23:59 u — geen verlenging in weekenden!"},
            {"title": "30 September = Q4-Grens", "body": "Minimumperiode voor werkgevers is 3 maanden: na 30 september geen aanvraag meer voor het lopende jaar."},
            {"title": "Max. 4 Aanvragen/Jaar", "body": "Inhoudingsplichtigen (B.V.) mogen max. 4 aanvragen per kalenderjaar indienen; ZZP/IB onbeperkt."},
            {"title": "Vormvrije Reddingsboei", "body": "Leg bij haast tijdig basisgegevens vast vóór 23:59 u; vul later 1× volledig aan (of trek in bij annulering)."},
            {"title": "eHerkenning eH3 + Keten", "body": "Minimaal eH3 vereist ('RVO diensten op niveau eH3'); rekening houden met 2–4 weken levertijd bij onboarding."},
            {"title": "Schade 1 Dag Te Laat", "body": "Indienen op 21 december i.p.v. 20 dec schuift start naar 1 februari (1/12 van jaarvoordeel weg)."},
            {"title": "Beoordelingstermijn RVO", "body": "RVO streeft naar besluit binnen 8–12 weken na volledige indiening; verlengt bij verlate aanvulling vormvrij."}
        ]
    },
    {
        "id": 59,
        "code": "Module 59",
        "scheme": "WBSO",
        "track": "Deadlines, S&O-Administratie & Audit",
        "level": "Basis",
        "schemeType": "Fiscaal",
        "allocationType": "Verplichte aanvraag VOORAF",
        "title": "S&O-Urenadministratie (#1 Auditvalkuil): 10-Werkdagen Eis, Geen Ziekte-/Verlofuren",
        "durationSec": 435,
        "durationLabel": "7:15",
        "estManualReadMin": 54,
        "teams": ["Alle teams", "Secretariaat", "IT", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Art. 24 WVA; Uitvoeringsregeling S&O-afdrachtvermindering; RVO.nl/wbso/so-administratie",
        "legalBasis": "Art. 24 lid 1–2 WVA; Uitvoeringsregeling S&O-afdrachtvermindering (urenadministratie)",
        "context": {
            "policyWhy": (
                "Meer dan driekwart van alle correctiebeschikkingen bij RVO-bedrijfsbezoeken ontstaat niet door een slecht "
                "technisch verhaal, maar door een ondeugdelijke S&O-urenadministratie. Omdat het fiscale voordeel direct "
                "afhangt van gewerkte uren, eist de wet een controleerbare registratie per dag, per medewerker en per "
                "project binnen 10 werkdagen — zonder enige koppeling aan ziekte, verlof of achteraf verzonnen schattingen."
            ),
            "clientSignals": [
                "\"Onze engineers vullen aan het eind van het kwartaal of eind van het jaar in één keer een Excel-sheet in\" → Code rood (#1 auditvalkuil)! De wet eist bijwerken uiterlijk binnen 10 werkdagen; Excel zonder tijdstempels of kwartaal-invulling valt door de mand.",
                "\"We zetten elke werknemer voor het gemak standaard op 50% (4 uur per dag) S&O in het rooster\" → Levensgevaarlijk! RVO prikt bij controle dwars door vlakke standaardpercentages heen en koppelt direct de verzuim- en verlofadministratie.",
                "\"Medewerker X was twee weken ziek in juli, maar hij stond wel in onze vaste WBSO-spreadsheet\" → Direct opschonen! Eén dag WBSO boeken tijdens ziekte, vakantie of op feestdagen ondermijnt de betrouwbaarheid van de héle administratie.",
                "\"Onze externe ZZP-programmeur werkt 40 uur per week mee aan het project, zijn uren schrijven we gewoon bij\" → Stop! Alleen werknemers op de eigen Nederlandse loonlijst (of de IB-ondernemer zelf in zijn eigen aangifte) mogen S&O-uren schrijven.",
                "\"De DGA werkt onbezoldigd of 70 uur per week op zijn eigen project en schrijft 3.000 uur per jaar\" → Alert! Uren moeten plausibel zijn naast gebruikelijke arbeidsduur, managementtaken en loonheffingsaangiftes.",
                "\"Tellen het wekelijkse teamoverleg, klantdemo's en reistijd naar een leverancier als S&O-uren?\" → Nee, overleggen buiten de concrete technische knelpuntdiscussie, acquisitie, administratie en reistijd horen niet op WBSO."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Schade van Ziekte-/Feestdagen & Achteraf Invullen",
                    "title": "Forse RVO-correctiebeschikking door standaard 8-uurs Excel zonder 10-werkdagencontrole",
                    "sector": "Industrie / Engineering (regulier)",
                    "investment": "Toegekend: 3.000 uur × €45 (€135.000) + €22.800 forfait = €157.800 grondslag (€56.808 voordeel). Controle toont 96 uren op ziekte-/verlofdagen, 24 uren op feestdagen én kwartaalgewijs ingevuld Excel zonder audittrail",
                    "calculation": "Bij integrale verwerping betrouwbaarheid urenstaat: 50% tot 100% correctie (€28.404 – €56.808 terugbetalen via loonheffing)",
                    "outcome": "€28.404 tot €56.808 liquiditeitsschade + risico op bestuurlijke boete door simpele registratiegemakzucht."
                },
                {
                    "label": "Casus B — Auditproof Weekritme voor 5 Developers",
                    "title": "Realistische netto S&O-capaciteitsplanning op loonlijst met 10-werkdagen sluiting",
                    "sector": "IT / SaaS (regulier)",
                    "investment": "5 devs × (2.080 contracturen − 200 vakantie − 64 feestdagen − 96 ziekte/verlof = 1.720 netto werkuren) × ~65% technisch werk = 5.590 werkelijke S&O-uren × €42 (€234.780) + €33.160 forfait = €267.940",
                    "calculation": "1e schijf 36% × €267.940 (geboekt per dag/project in tijdsysteem met tijdstempel ≤10 werkdagen)",
                    "outcome": "€96.458 rotsvaste afdrachtvermindering die elke kruiscontrole met HR-verlof en salarisadministratie glansrijk doorstaat."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Uren achteraf reconstrueren (>10 werkdagen) in een bewerkbare Excel",
                    "risk": "RVO vraagt tijdens een controle om loggegevens/tijdstempels waaruit blijkt dat uren uiterlijk binnen 10 werkdagen zijn geregistreerd; een los Excel-bestand zonder auditlog is onhoudbaar.",
                    "recovery": "Gebruik een urenregistratietool met automatische aanmaak-/wijzigingsdatum en een tweewekelijkse reminder op donderdagmiddag (max. 10 werkdagen)."
                },
                {
                    "rank": "#2",
                    "title": "S&O-uren boeken op ziekte-, verlof-, ADV- of nationale feestdagen",
                    "risk": "RVO legt standaard de HR-verlofkaart, ziekmeldingen en feestdagenkalender naast de WBSO-staat; elke overlap leidt tot wantrouwen en vaak volledige correctie.",
                    "recovery": "Koppel de verlof- en ziektesynchronisatie verplicht aan het tijdregistratiesysteem óf draai maandelijks een automatische kruischeck vóór de loonrun."
                },
                {
                    "rank": "#3",
                    "title": "Externe ZZP'ers, uitzendkrachten of niet-S&O-uren meeschrijven",
                    "risk": "Ingehuurde krachten staan niet op de eigen loonlijst (geen afdracht loonheffing door aanvrager) en reistijd, offertes maken en regulier overleg zijn uitgesloten activiteiten.",
                    "recovery": "Zet uitsluitend eigen loonlijstmedewerkers met BSN in de S&O-selectie en instrueer medewerkers scherp wat wél en níet onder een S&O-projectcode mag."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Juiste tijdsysteem met audittrail inrichten", "detail": "Verban losse spreadsheets en richt per toegekend WBSO-projectnummer aparte boekingscodes in met tijdstempels en gebruikerslogs."},
                {"step": "2. HR-koppeling (Verlof, Ziekte & Feestdagen)", "detail": "Blokkeer in het urensysteem direct nationale feestdagen en synchroniseer verlof/verzuim zodat nul S&O-uren op afwezigheidsdagen belanden."},
                {"step": "3. Tweewekelijks (≤10 werkdagen) sluitritme", "detail": "Stel een verplichte interne herinnering in zodat iedere engineer uiterlijk eens per twee weken alle S&O-uren per dag en project accordeert."},
                {"step": "4. Maandelijkse kruiscontrole met loonadministratie", "detail": "Vergelijk vóór indiening van de loonheffingsaangifte de gerealiseerde S&O-uren met het beschikbare budget en de werkbare uren per persoon."}
            ],
            "nlBestPractice": (
                "Draai voor elke WBSO-klant elk kwartaal een automatische 'Rode-Vlaggen-Scan' op de urenexport: check nul uren "
                "op Koningsdag/Hemelvaart/ziekte, controleer variatie tussen dagen (geen vlakke 4-4-4-4-reeksen) en verifieer "
                "tijdstempels binnen 10 werkdagen."
            ),
            "stackingLinks": [
                {"label": "Koppel tijdige uren direct aan projectbewijs (<2 mnd na kwartaal)", "relation": "Vervolgstap", "targetModuleId": 60},
                {"label": "Verwerk gerealiseerde uren juist vóór 31 maart", "relation": "Vervolgstap", "targetModuleId": 61},
                {"label": "Bereid het team voor op RVO-audit & vragenlijst", "relation": "Vervolgstap", "targetModuleId": 62}
            ]
        },
        "scenes": [
            {
                "title": "1. De #1 Auditvalkuil: De Strenge WBSO-Urenadministratie",
                "durationSec": 70,
                "citation": "Art. 24 WVA; RVO.nl/wbso/so-administratie",
                "spokenText": (
                    "Welkom bij Module 59 over de absolute nummer één auditvalkuil van de WBSO: de S&O-urenadministratie. "
                    "Je kunt het allersterkste technische projectplan hebben, maar als de urenadministratie niet aan de "
                    "wettelijke vormvereisten voldoet, mag RVO de gehele beschikking terugvorderen. De wet vereist dat uren "
                    "per dag, per medewerker én per goedgekeurd project worden vastgelegd, uiterlijk binnen tien werkdagen."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Wettelijke Eisen S&O-Urenadministratie",
                    "subheading": "Drie keiharde pijlers die iedere RVO-inspecteur als eerste controleert",
                    "items": [
                        {"label": "Detailniveau", "value": "Dag / Collega / Project", "note": "Per individu, per kalenderdag en per toegekend projectnummer", "tone": "primary"},
                        {"label": "Bijwerktermijn", "value": "≤ 10 werkdagen", "note": "Vastgelegd met audittrail uiterlijk 10 werkdagen na uitvoering", "tone": "danger"},
                        {"label": "Verlof / Ziekte", "value": "Strikt 0 uur", "note": "Nooit uren boeken op ziekte-, vakantie-, ADV- of feestdagen", "tone": "warning"},
                        {"label": "Bewijskrachtige tool", "value": "Audittrail verplicht", "note": "Tijdstempels bij aanmaak/wijziging; geen achteraf getikte Excel", "tone": "success"}
                    ],
                    "callout": "De 10-werkdagen eis is geen vrijblijvend advies: achteraf invullen maakt de hele urenstaat juridisch ongeloofwaardig."
                }
            },
            {
                "title": "2. Wie Mag Schrijven & Welke Uren Tellen Niet Mee?",
                "durationSec": 80,
                "citation": "Uitvoeringsregeling S&O-afdrachtvermindering; Handleiding WBSO 2026",
                "spokenText": (
                    "Wie mag er S&O-uren schrijven en wat blijft erbuiten? Alleen werknemers die daadwerkelijk bij de "
                    "aanragende B.V. op de Nederlandse loonlijst staan en waarover loonheffing wordt afgedragen. Externe "
                    "ZZP'ers, uitzendkrachten of gedetacheerden die bij een ander bedrijf op de loonlijst staan tellen "
                    "niet mee! Daarnaast vallen ziektedagen, vakantiedagen, nationale feestdagen, reistijd, acquisitie en "
                    "algemene bedrijfsvergaderingen volledig buiten de urenstaat."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Toegestane Uren vs. Verboden Boekingen",
                    "subheading": "Waarom contracturen, HR-verzuim en de loonlijst altijd moeten kloppen",
                    "items": [
                        {"label": "Alleen eigen loonlijst", "value": "BSN in loonaangifte", "note": "Geen inhuur, ZZP'ers of medewerkers van zuster-BV zonder loonlijst", "tone": "primary"},
                        {"label": "Ziekte, Verlof & Feest", "value": "Verboden dagen", "note": "Koningsdag, Hemelvaart, ouderschapsverlof en ziektedagen = 0 uur", "tone": "danger"},
                        {"label": "Geen vlakke 8u-reeksen", "value": "Werkelijke besteding", "note": "Vaste percentages (bijv. elke dag exact 4,0 u) zijn een rood vlaggetje", "tone": "warning"},
                        {"label": "Indirecte uren eruit", "value": "Alleen technisch werk", "note": "Reistijd, HR-gesprekken, sales en algemene teammeetings uitsluiten", "tone": "neutral"}
                    ],
                    "callout": "Schrijf nooit uren voorafgaand aan de ingangsdatum van een project of op projecten die in de beschikking zijn afgewezen."
                }
            },
            {
                "title": "3. Klantsignalen: Vlakke Spreadsheets & Vergeten Ziekteverzuim",
                "durationSec": 70,
                "citation": "Subvention Audit- & Compliancepraktijk",
                "spokenText": (
                    "Hoe herken je bij een klant binnen twee minuten dat de administratie kraakt? Vraag simpelweg: hoe "
                    "houden de engineers hun uren bij? Zegt de controller: we vullen elk kwartaal een Excel-tabel in of "
                    "rekenen standaard vijftig procent van ieders werkweek toe, dan weet je dat het misgaat bij controle. "
                    "Check meteen ook of ziekte- en vakantiedagen automatisch uit de S&O-staat gefilterd worden."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Alarmsignalen in de Urenadministratie van Klanten",
                    "subheading": "Vijf uitspraken waarbij je onmiddellijk de urenflow moet herinrichten",
                    "items": [
                        {"label": "\"Excel aan eind van kwartaal\"", "value": "Breekt 10-dageneis", "note": "Zet per direct over op tool met automatische logging ≤10 werkdagen", "tone": "danger"},
                        {"label": "\"Iedereen vast op 50% S&O\"", "value": "Ongeloofwaardig", "note": "RVO prikt direct door identieke dagreeksen heen zonder variatie", "tone": "danger"},
                        {"label": "\"ZZP'er draait 40 uur op WBSO\"", "value": "Verboden", "note": "Alleen eigen loonlijstpersoneel telt (tenzij eigen ZZP IB-aangifte)", "tone": "warning"},
                        {"label": "\"DGA boekt 65 uur per week\"", "value": "Plausibiliteitstoets", "note": "Onderbouw naast directietaken en gebruikelijk-looncontracturen", "tone": "primary"}
                    ],
                    "callout": "Vraag een nieuwe klant altijd om een uitdraai van de afgelopen maand: één blik op de feestdagen en variatie zegt alles."
                }
            },
            {
                "title": "4. Twee Cases: Auditcorrectie vs. Realistisch Capaciteitsmodel",
                "durationSec": 75,
                "citation": "RVO Controlepraktijk & Subvention Capaciteitsmodel",
                "spokenText": (
                    "Bekijk het verschil tussen slordig gemak en vakmanschap. In Casus A had een maakbedrijf ruim "
                    "zesenvijftigduizend euro toegekend gekregen, maar door vierennegentig uren op ziekte- en feestdagen "
                    "én een kwartaalgewijs ingevuld Excel-bestand legt RVO een forse correctiebeschikking op van de helft "
                    "tot honderd procent. In Casus B bouwt een IT-team op netto werkbare uren een waterdicht dossier van "
                    "bijna zesennegentigduizend vijfhonderd euro."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Auditrisico vs. Realistisch Netto Capaciteitsmodel",
                    "subheading": "Waarom 96 verkeerde ziekte-uren een beschikking van €56.808 kunnen slopen",
                    "items": [
                        {"label": "Casus A: 3.000 u × €45 + €22,8k (met verzuim/Excel-fout)", "value": "€56.808 beschikking", "note": "96 u ziekte/verlof + 24 u feestdag + >10 werkdagen te laat", "tone": "warning"},
                        {"label": "Risico bij RVO-controle (50–100% correctie)", "value": "-€28.404 tot -€56.808", "note": "Integrale wantrouwenstoets plus eventuele bestuurlijke boete", "tone": "danger"},
                        {"label": "Casus B: 5 devs × 1.720 netto u × 65% = 5.590 u", "value": "€267.940 grondslag", "note": "Verlof/ziekte/feestdagen vooraf afgetrokken; ≤10 wd gelogd", "tone": "primary"},
                        {"label": "Auditproof netto WBSO-voordeel (36%)", "value": "€96.458", "note": "Sluit naadloos aan op HR-verzuim en salarisadministratie", "tone": "success"}
                    ],
                    "callout": "RVO straft niet één vergeten uurtje af, maar zodra een patroon van ziekte-, feestdag- of kwartaalboeking blijkt gaat het hele project eraan."
                }
            },
            {
                "title": "5. Drie Klassieke Audit-Valkuilen in de Urenstaat",
                "durationSec": 70,
                "citation": "RVO Handhavingsrapportages WBSO",
                "spokenText": (
                    "De drie fatale fouten op een rij. Nummer één: te laat bijwerken na tien werkdagen in een bewerkbare "
                    "spreadsheet zonder loghistorie. Nummer twee: S&O-uren noteren op dagen waarop de medewerker in het "
                    "verzuim- of verlofsysteem ziek of op vakantie was, of op Tweede Paasdag en Koningsdag. Nummer drie: "
                    "uren schrijven van ZZP'ers of voor niet-technisch werk zoals sales en klantimplementaties."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Fouten bij S&O-Urenregistratie",
                    "subheading": "De directe aanleiding voor merendeel van de RVO-correctiebeschikkingen",
                    "items": [
                        {"label": "#1 >10 werkdagen achteraf", "value": "Geen geloofwaardig bewijs", "note": "Kwartaal- of jaarexcel achteraf invullen breekt art. 24 WVA", "tone": "danger"},
                        {"label": "#2 Ziekte / Verlof / Feestdag", "value": "Directe rode vlag", "note": "Eén kruischeck met HR en feestdagen legt de fout direct bloot", "tone": "danger"},
                        {"label": "#3 Externe krachten / Niet-S&O", "value": "Onrechtmatige uren", "note": "ZZP'ers, sales, reistijd en reguliere support mogen nooit op WBSO", "tone": "warning"}
                    ],
                    "callout": "Controleer altijd of een medewerker op de aanvraagdatum echt in dienst was bij die specifieke B.V. en niet bij een zusterbedrijf."
                }
            },
            {
                "title": "6. Adviesworkflow: Tweewekelijkse Compliance-Machine",
                "durationSec": 70,
                "citation": "Subvention Compliance Workflow",
                "spokenText": (
                    "Maak voor klanten een moeiteloze gewoonte van urencompliance in vier stappen. Zet allereerst alle "
                    "goedgekeurde projectnummers in een tool met tijdstempel en audittrail. Koppel ten tweede de HR-verlof- "
                    "en feestdagenkalender zodat verlofdagen technisch geblokkeerd zijn. Stel ten derde een vast "
                    "tweewekelijks herinneringsritme in zodat niemand de tien werkdagen mist. En draai voor elke "
                    "loonrun een korte kruischeck."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Waterdichte Urenworkflow",
                    "subheading": "Automatiseer compliance zodat een RVO-bezoek een formaliteit wordt",
                    "items": [
                        {"label": "Stap 1: Tool met Audittrail", "value": "Geen los Excel", "note": "TimeChimp, Simplicate, Jira/Tempo of ERP met vaste tijdstempels", "tone": "primary"},
                        {"label": "Stap 2: HR-Blokkade", "value": "0 u op verlof/ziek", "note": "Synchroniseer ziekte, vakantie en feestdagen automatisch", "tone": "danger"},
                        {"label": "Stap 3: 10-Werkdagen Ritme", "value": "Vrijdag-lock", "note": "Iedere week of max. 2 weken verplicht aftekenen per dag & project", "tone": "warning"},
                        {"label": "Stap 4: Bewijs koppelen", "value": "Module 60 & 61", "note": "Hang Git/testverslagen aan de uren en stuur op 31-maart realisatie", "tone": "success"}
                    ],
                    "callout": "Tip: koppel het goedkeuren van S&O-uren aan de wekelijkse sprint-review of vrijdagmiddagborrel-reminder!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Binnen welke maximale termijn na uitvoering van S&O-werkzaamheden moeten S&O-uren verplicht in de administratie worden bijgewerkt?",
                "options": [
                    "Binnen 2 maanden na afloop van het kwartaal",
                    "Uiterlijk op 31 maart van het volgende jaar",
                    "Binnen 10 werkdagen (per dag, per medewerker en per project)",
                    "Eens per maand voorafgaand aan de salarisbetaling"
                ],
                "correct": 2,
                "explanation": "De S&O-urenadministratie moet per dag, per medewerker en per toegekend project uiterlijk binnen 10 werkdagen worden bijgewerkt (de 2-maanden termijn geldt voor het inhoudelijke projectbewijs).",
                "citation": "Uitvoeringsregeling S&O-afdrachtvermindering; RVO.nl/wbso"
            },
            {
                "question": "Wat gebeurt er bij een RVO-controle als uit de vergelijking met de HR-administratie blijkt dat er S&O-uren zijn geschreven op ziektedagen, vakantiedagen of nationale feestdagen?",
                "options": [
                    "Alleen die paar uren worden verrekend met het volgend jaar",
                    "Het geldt als zware rode vlag die de betrouwbaarheid van de gehele urenadministratie aantast en kan leiden tot forse correctiebeschikkingen en boetes",
                    "RVO accepteert dat als het totaal per jaar maar klopt",
                    "Ziekte-uren tellen voor 50% mee als de medewerker vanuit huis nadacht"
                ],
                "correct": 1,
                "explanation": "Het boeken van S&O-uren tijdens ziekte, verlof of op feestdagen bewijst dat niet werkelijk bestede uren binnen 10 werkdagen zijn geregistreerd, wat leidt tot vergaande correcties.",
                "citation": "RVO Controlepraktijk WBSO"
            },
            {
                "question": "Een B.V. huurt een gespecialiseerde freelance ZZP-programmeur in voor €95/uur die 35 uur per week meebouwt aan het goedgekeurde WBSO-project. Mag de B.V. zijn uren in haar S&O-urenadministratie opnemen?",
                "options": [
                    "Ja, mits hij facturen met een duidelijke projectomschrijving stuurt",
                    "Ja, tegen het forfaitaire uurloon van €29",
                    "Nee, een B.V. mag uitsluitend S&O-uren registreren van eigen werknemers op de eigen loonlijst (waarboven loonheffing wordt afgedragen); ingehuurde ZZP'ers tellen niet mee",
                    "Alleen als de ZZP'er zelf geen WBSO aanvraagt"
                ],
                "correct": 2,
                "explanation": "Een S&O-inhoudingsplichtige kan alleen WBSO toepassen voor eigen S&O-werk uitgevoerd door eigen werknemers in dienstbetrekking; ingehuurde derden of freelancers kwalificeren niet.",
                "citation": "Art. 1 & Art. 24 WVA; Handleiding WBSO 2026"
            },
            {
                "question": "Waarom is het automatisch elke werkdag invullen van exact 4,0 uur S&O (50% standaardverdeelsleutel) in de WBSO-administratie risicovol?",
                "options": [
                    "Omdat de wet vereist dat iemand minimaal 6 uur per dag aan S&O werkt",
                    "Omdat een vlak, onveranderlijk percentage zonder variatie of projectnuance duidt op achteraf of forfaitair schatten in plaats van werkelijke dagregistratie",
                    "Omdat halve dagen niet toegestaan zijn in de WBSO",
                    "Omdat dit alleen in de tweede schijf mag"
                ],
                "correct": 1,
                "explanation": "Werkelijk R&D-werk varieert van dag tot dag en tussen sprints; identieke standaarduren per dag duiden voor een RVO-controleur op schattingen achteraf.",
                "citation": "RVO Richtlijnen S&O-administratie"
            },
            {
                "question": "Welke van de volgende activiteiten mag een eigen engineer in loondienst WEL als S&O-uur registreren?",
                "options": [
                    "Het bijwonen van een commerciële verkoopdemonstratie bij een nieuwe prospect",
                    "Reistijd naar een internationale vakbeurs en de algemene maandagochtend-HR-update",
                    "Het oplossen en benchmarken van een geheugenlek in het nieuw ontwikkelde algoritme binnen het goedgekeurde project",
                    "Het installeren en configureren van een standaard printer voor de afdeling"
                ],
                "correct": 2,
                "explanation": "Alleen uren rechtstreeks besteed aan het uitvoeren en technisch testen van de goedgekeurde S&O-werkzaamheden kwalificeren; sales, reistijd en algemene overleggen zijn uitgesloten.",
                "citation": "Handleiding WBSO 2026 §1.6"
            },
            {
                "question": "Hoe bereken je voor een WBSO-begroting realistisch het maximaal beschikbare S&O-potentieel van een fulltime engineer (40 uur/week, 2.080 contracturen)?",
                "options": [
                    "Altijd rekenen met 2.080 S&O-uren per jaar per engineer",
                    "Eerst contracturen verminderen met gemiddelde vakantie-, feest- en ziektedagen (~1.700–1.750 werkbare uren) en daarop alleen het reële percentage technisch R&D-werk toepassen",
                    "Minimaal 2.400 uur inclusief onbetaald overwerk aannemen",
                    "Standaard precies 500 uur per medewerker aannemen"
                ],
                "correct": 1,
                "explanation": "Door verlof, feestdagen en gemiddeld verzuim vooraf af te trekken en niet-S&O-taken (meetings, onderhoud, support) vrij te houden blijft de raming realistisch en veilig.",
                "citation": "Subvention Capaciteitsprotocol WBSO"
            }
        ],
        "onePager": [
            {"title": "De 10-Werkdagen Eis", "body": "S&O-uren per dag, per medewerker én per goedgekeurd project uiterlijk binnen 10 werkdagen vastleggen."},
            {"title": "Audittrail Verplicht", "body": "Gebruik software met tijdstempels/logs; losse Excel-sheets die per kwartaal worden gevuld sneuvelen bij RVO."},
            {"title": "Verboden Dagen = 0 Uur", "body": "Nooit S&O-uren schrijven op ziektedagen, vakantie-/ADV-dagen of nationale feestdagen (HR-kruischeck!)."},
            {"title": "Alleen Eigen Loonlijst", "body": "Uitsluitend werknemers met loonheffing bij de aanvragende B.V.; geen freelancers, ZZP'ers of uitzendkrachten."},
            {"title": "Werkelijke Uren ≠ Vast %", "body": "Geen vlakke 4-4-4-4 reeksen; uren moeten de werkelijke voortgang en variatie van R&D weerspiegelen."},
            {"title": "Uitgesloten Uren Filteren", "body": "Geen reistijd, acquisitie, klantdemo's, reguliere teamoverleggen, bugfixing of projectmanagement."},
            {"title": "Geen Uren Vóór Startdatum", "body": "Alleen uren boeken binnen de toegekende projectperiode én uitsluitend op goedgekeurde projectnummers."},
            {"title": "Maandelijkse Plausibiliteit", "body": "Check elke maand vóór de loonrun de S&O-uren tegen verzuim, contracturen en resterende beschikking."}
        ]
    },
    {
        "id": 60,
        "code": "Module 60",
        "scheme": "WBSO",
        "track": "Deadlines, S&O-Administratie & Audit",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Verplichte aanvraag VOORAF",
        "title": "Projectadministratie & Bewijslast: 2-Maanden Kwartaalregel, Git/Jira & 7 Jaar Bewaarplicht",
        "durationSec": 460,
        "durationLabel": "7:40",
        "estManualReadMin": 65,
        "teams": ["Alle teams", "IT", "Industrie", "Agrarisch", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Art. 24 WVA; Uitvoeringsregeling S&O-afdrachtvermindering §2; RVO.nl/wbso/so-administratie",
        "legalBasis": "Art. 24 WVA; Art. 52 AWR (7 jaar fiscale bewaarplicht); Uitvoeringsregeling S&O",
        "context": {
            "policyWhy": (
                "Een kloppende urenstaat bewijst dát iemand uren heeft geschreven, maar niet wat hij technisch heeft "
                "gedaan. Daarom verlangt de wet naast de urenregistratie een inhoudelijke S&O-projectadministratie die per "
                "project de aard, inhoud en voortgang van het werk aantoont. Dit dossier moet binnen 2 maanden na elk "
                "kalenderkwartaal gereed zijn en zeven jaar bewaard worden."
            ),
            "clientSignals": [
                "\"Als RVO over twee jaar langskomt, zoeken we de mailtjes en bestanden dan wel even bij elkaar\" → Gevaarlijk! De projectadministratie moet uiterlijk 2 maanden na afloop van ieder kwartaal aantoonbaar klaarliggen (Q1 = 31 mei, Q2 = 31 aug, Q3 = 30 nov, Q4 = 28/29 feb).",
                "\"We hebben honderden Git-commits, dus ons bewijs is toch automatisch in orde?\" → Let op! Kale commit-regels als 'fix bug' of 'update ui' bewijzen géén technisch S&O-knelpunt; je hebt architectuur-notities, benchmarklogs of commit-labels per WBSO-project nodig.",
                "\"Na de 31-maart realisatiemelding gooien we onze tijdelijke testmappen en Slack-kanalen weg\" → Stop! De fiscale bewaarplicht voor alle onderliggende WBSO-administratie, -foto's en -verslagen is 7 jaar!",
                "\"We ontwikkelen in de machinebouw fysieke onderdelen: welk bewijs werkt het best voor RVO?\" → Goud waard: gedateerde CAD-revisies, foto's/video's van testopstellingen (ook mislukte tests!), labjournaals, meetgrafieken en faalrapporten.",
                "\"Ons hele team bespreekt knelpunten mondeling op vrijdagmiddag\" → Onzichtbaar voor RVO! Zorg per kwartaal voor een kort technisch voortgangsverslag waarin mislukte en geslaagde oplossingsstappen gedateerd vastliggen.",
                "\"We hebben onze Git- en Jira-licentie opgezegd na wisseling van tool\" → Alert! Zorg bij softwaremigraties altijd voor een lokale PDF/CSV-export van tickets en commits voor de 7-jaars bewaarplicht."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Auditproof IT/AI-Dossier via Git, Jira & Kwartaalbundel",
                    "title": "Koppeling van WBSO-projectkeys aan Jira-epics, ADR's en benchmarklogs binnen 2 maanden",
                    "sector": "IT / Data Platform (regulier)",
                    "investment": "4.000 S&O-uren × €44 (€176.000) + €26.800 forfait = €202.800 grondslag. Per kwartaal (≤31 mei/31 aug/30 nov/28 feb) automatische PDF-export van Jira-tickets, 4 Architecture Decision Records (ADR's) en profilinggraphs",
                    "calculation": "1e schijf 36% × €202.800 (100% bewijskrachtig bij steekproef RVO twee jaar later)",
                    "outcome": "€73.008 zonder enige correctie goedgekeurd bij inhoudelijke projectaudit over 2025/2026."
                },
                {
                    "label": "Casus B — Fysiek Test- & Mislukkingsdossier in de Machinebouw",
                    "title": "Dateren van mislukte proefruns, meetrapporten en CAD-revisies voor €135.600 grondslag",
                    "sector": "Industrie / Mechatronica (regulier)",
                    "investment": "2.400 S&O-uren × €48 (€115.200) + €20.400 forfait = €135.600. Dossier bevat gedateerde fotoseries van 6 mislukte testopstellingen, oscilloscoopmetingen en kwartaalnotulen",
                    "calculation": "1e schijf 36% × €135.600 (mislukte proeven bewijzen de technische onzekerheid optimaal!)",
                    "outcome": "€48.816 voordeel probleemloos behouden omdat mislukkingen en tussenstappen binnen 2 maanden per kwartaal zijn vastgelegd."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "De 2-maanden kwartaaldeadline negeren en achteraf 'bewijs fabrieken'",
                    "risk": "RVO controleert de bestandsdatums en metagegevens van verslagen en wijst aan dat een document dat een jaar later is aangemaakt niet tijdig binnen 2 maanden na kwartaal is opgesteld.",
                    "recovery": "Zet per kwartaal (31 mei, 31 aug, 30 nov, 28/29 feb) een verplichte dossier-snapshot in de cloud of SharePoint met vaste tijdstempels."
                },
                {
                    "rank": "#2",
                    "title": "Kale Git-commits of uitsluitend eindresultaten bewaren (zonder mislukkingen)",
                    "risk": "Als je alleen het gepolijste eindproduct of cryptische commits als 'WIP' of 'fix' laat zien, lijkt het project triviaal; RVO wil juist de technische worsteling en alternatieven zien.",
                    "recovery": "Bewaar expliciet testfouten, afgevallen ontwerpversies, profiling-pieken en faalanalyses en koppel commits via prefix (bijv. `[WBSO-P1]`) aan het project."
                },
                {
                    "rank": "#3",
                    "title": "Tool-verlies of overschrijden van 7-jaars fiscale bewaarplicht",
                    "risk": "Wanneer een bedrijf overstapt van Jira naar Linear of medewerkers vertrekken gaan oude cloudboards verloren — terwijl de Belastingdienst/RVO tot 7 jaar terug mag controleren.",
                    "recovery": "Exporteer na elk kwartaal een leesbaar PDF/ZIP-archief naar een duurzame administratieschijf die onder het 7-jaars fiscale archief valt."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. WBSO-projectcodes koppelen in bron-tools", "detail": "Maak in Jira, Git, SolidWorks of het lab-ELN expliciete labels of mappen per goedgekeurd RVO-projectnummer aan."},
                {"step": "2. Vaste kwartaal-snapshots inrichten (<2 mnd)", "detail": "Plan automatische export- en reviewmomenten uiterlijk 31 mei (Q1), 31 aug (Q2), 30 nov (Q3) en 28 feb (Q4) voor een kort technisch voortgangsverslag."},
                {"step": "3. Mislukte experimenten expliciet archiveren", "detail": "Leer engineers dat afgekeurde prototypes, negatieve labtesten en trage benchmarks het sterkste bewijs voor technische onzekerheid zijn."},
                {"step": "4. 7-Jaars archiefkluis borgen", "detail": "Bewaar urenstaten, kwartaalverslagen, foto's, CAD-revisies, K&U-facturen/betaalbewijzen en RVO-correspondentie minimaal 7 kalenderjaren."}
            ],
            "nlBestPractice": (
                "Laat iedere R&D-teamlead aan het eind van elk kwartaal in 30 minuten vier screenshots/grafieken plus één "
                "A4'tje per project invullen ('Wat geprobeerd → Wat ging mis → Wat aangepast → Volgende test'): binnen twee "
                "uur per jaar heb je een onverslaanbaar 7-jaars RVO-bewijsarchief."
            ),
            "stackingLinks": [
                {"label": "Check hoe urenadministratie (10 werkdagen) hierop aansluit", "relation": "Vervolgstap", "targetModuleId": 59},
                {"label": "Zet realisatiemelding (31 maart) foutloos klaar met deze cijfers", "relation": "Vervolgstap", "targetModuleId": 61},
                {"label": "Zie wat een RVO-controleur exact vraagt tijdens het bedrijfsbezoek", "relation": "Vervolgstap", "targetModuleId": 62}
            ]
        },
        "scenes": [
            {
                "title": "1. Waarom Uren Alleen Onvoldoende Zijn: De Projectadministratie",
                "durationSec": 75,
                "citation": "Art. 24 WVA; Uitvoeringsregeling S&O-afdrachtvermindering",
                "spokenText": (
                    "Welkom bij Module 60 over de inhoudelijke S&O-projectadministratie en bewijslast. Een perfecte "
                    "urenstaat laat zien dát iemand heeft gewerkt, maar bewijst nog niet dat er daadwerkelijk technisch "
                    "speur- en ontwikkelingswerk is verricht. Daarom eist RVO een projectadministratie waaruit de aard, "
                    "inhoud en voortgang van elk project blijken — en wel binnen twee maanden na ieder kalenderkwartaal, "
                    "met zeven jaar bewaarplicht."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Hard Bewijsritme: 2-Maanden Regel & 7 Jaar Bewaarplicht",
                    "subheading": "Inhoudelijke bewijsvoering per goedgekeurd WBSO-projectnummer",
                    "items": [
                        {"label": "Kwartaaldeadline", "value": "< 2 maanden", "note": "Q1 uiterlijk 31 mei, Q2 31 aug, Q3 30 nov, Q4 28/29 feb", "tone": "danger"},
                        {"label": "Bewaarplicht", "value": "7 jaar fiscaal", "note": "Uren, voortgang, testdata, K&U-facturen en RVO-brieven", "tone": "primary"},
                        {"label": "Kernbewijs IT/AI", "value": "Jira + Git + ADR's", "note": "Tickets, pull-requests met toelichting & benchmarklogs", "tone": "success"},
                        {"label": "Kernbewijs Maak/Agro", "value": "Lab + CAD + Foto's", "note": "Gedateerde testverslagen, meetgrafieken & mislukte proeven", "tone": "success"}
                    ],
                    "callout": "Ook als een S&O-project volledig mislukt blijft het WBSO-voordeel behouden — mits de testresultaten dat netjes aantonen!"
                }
            },
            {
                "title": "2. De Vier Kwartaaldeadlines & Wat RVO Onder 'Bewijs' Verstaat",
                "durationSec": 80,
                "citation": "RVO.nl/wbso/so-administratie-bijhouden; Art. 52 AWR",
                "spokenText": (
                    "Laten we de kalender heel scherp zetten. Over het eerste kwartaal moet de inhoudelijke onderbouwing "
                    "uiterlijk éénendertig mei klaarliggen; over Q-twee uiterlijk éénendertig augustus; over Q-drie dertig "
                    "november en over Q-vier eind februari. Let erop dat bestanden echte tijdstempels hebben uit dat "
                    "kwartaal of kort daarna! Alleen een mooi eindproduct laten zien is te mager: bewaar juist schetsen, "
                    "foutmeldingen, testreeksen en architectuurafwegingen."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Kwartaaldeadlines & Kwaliteitseisen Projectbewijs",
                    "subheading": "Wat moet er binnen 2 maanden na elk kwartaal per project op de plank liggen?",
                    "items": [
                        {"label": "4 Harde Kwartaaldata", "value": "31 mei / 31 aug / 30 nov / 28 feb", "note": "Documentatie met datum en metagegevens uit die periode", "tone": "warning"},
                        {"label": "Inhoudelijke koppeling", "value": "K1–K3 bewijs", "note": "Laat per aangevraagd knelpunt zien wat onderzocht en getest is", "tone": "primary"},
                        {"label": "Waarde van falen", "value": "Mislukte tests bewaren", "note": "Foutlogs en gesneuvelde prototypes bewijzen technische onzekerheid", "tone": "success"},
                        {"label": "7 Jaar Archief", "value": "Tool-onafhankelijk", "note": "Exporteer PDF/CSV vóór tool-migratie (Jira/Slack/Trello)", "tone": "neutral"}
                    ],
                    "callout": "Een digitale map 'WBSO 2026 / Q1 / Project 1' met gedateerde PDF-snapshots voorkomt discussies over aanmaakdatums."
                }
            },
            {
                "title": "3. Klantsignalen: Zwakke Bewijslast Vóór de Controle Herkennen",
                "durationSec": 75,
                "citation": "Subvention Bewijsaudit Praktijk",
                "spokenText": (
                    "Klanten overschatten vaak wat ze straks aan RVO kunnen laten zien. Zegt een tech-startup: al onze kennis "
                    "zit in Slack en een paar Git-commits met alleen 'fix', dan zakt dat bij controle als een kaartenhuis "
                    "in elkaar. Zegt een machinebouwer dat ze na afloop van een test de defecte onderdelen zonder foto in "
                    "de oud-ijzerbak gooien, dan verdwijnt hun sterkste bewijs voorgoed."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Signalen van Kwetsbare S&O-Bewijsvoering",
                    "subheading": "Grijp in vóórdat belangrijke testdata verdwijnen of verjaren",
                    "items": [
                        {"label": "\"We zoeken het later bij controle wel\"", "value": "Schendt 2-mnd eis", "note": "Achteraf gefabriceerde rapporten verraden zich via bestandsdatum", "tone": "danger"},
                        {"label": "\"Commits zeggen alleen 'fix' / 'wip'\"", "value": "Te mager bewijs", "note": "Voeg projectprefix en beknopt kwartaal-ADR toe met uitleg knelpunt", "tone": "warning"},
                        {"label": "\"Mislukt prototype naar oud ijzer\"", "value": "Maak eerst foto/video!", "note": "Gedateerd beeld + meetrapport bewijst fysieke S&O-experimenten", "tone": "primary"},
                        {"label": "\"We stappen over van Jira naar Linear\"", "value": "7-jr archief risico", "note": "Draai vóór afsluiting volledige export voor het fiscale 7-jaarsarchief", "tone": "danger"}
                    ],
                    "callout": "Slack-berichten verdwijnen in gratis accounts na 90 dagen: bewaar belangrijke technische discussies als PDF in de WBSO-map!"
                }
            },
            {
                "title": "4. Twee Bewijscases: Software-ADR's & Fysieke Testreeksen",
                "durationSec": 75,
                "citation": "Subvention Praktijkdossiers WBSO",
                "spokenText": (
                    "Kijk hoe sterk een proactief dossier uitpakt. In Casus A exporteert een dataplatform elk kwartaal "
                    "binnen de twee maanden Jira-epics per WBSO-projectnummer, vier architectuurbeslissingen en grafieken "
                    "van profilingtests: drieënzeventigduizend acht euro doorstaat probleemloos een RVO-steekproef twee jaar "
                    "later. In Casus B bewaart een machinebouwer zes mislukte proefruns met oscilloscoopmetingen en "
                    "redt achtenveertigduizend achthonderdzestien euro."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Bewijslast in de Praktijk: IT-Kluis & Testlab-Archief",
                    "subheading": "Hoe tijdige kwartaal-snapshots grote beschikkingen audit-bestendig maken",
                    "items": [
                        {"label": "IT-Platform (4.000 u × €44 + €26,8k forfait)", "value": "€202.800 grondslag", "note": "Jira-epics, 4 ADR's & benchmarklogs op tijd <2 mnd gearchiveerd", "tone": "primary"},
                        {"label": "Behouden voordeel bij audit na 2 jaar", "value": "€73.008 (100%)", "note": "Direct verband tussen toegekende K1–K3 en code-bewijs aangetoond", "tone": "success"},
                        {"label": "Mechatronica (2.400 u × €48 + €20,4k forfait)", "value": "€135.600 grondslag", "note": "6 mislukte proefruns + oscilloscoopdata + foto's met tijdstempel", "tone": "neutral"},
                        {"label": "Auditproof WBSO-voordeel (36%)", "value": "€48.816", "note": "Mislukte tests weerlegden twijfel over technische moeilijkheidsgraad", "tone": "success"}
                    ],
                    "callout": "Goede kwartaaldossiers kosten de teamlead 30 minuten per kwartaal, maar besparen bij controle wekenlang graafwerk en duizenden euro's."
                }
            },
            {
                "title": "5. Drie Klassieke Valkuilen rond Bewijs & Bewaarplicht",
                "durationSec": 70,
                "citation": "RVO Bezoekrapporten & Art. 52 AWR",
                "spokenText": (
                    "De drie klassieke valkuilen rondom projectbewijs. Op één: pas een jaar later rapporten tikken wanneer "
                    "RVO een bedrijfsbezoek aankondigt — een fout die zowel de twee-maanden-eis schendt als direct door "
                    "metadata opvalt. Op twee: alleen het gepolijste eindproduct tonen zonder de mislukte tussenstappen. "
                    "En op drie: vergeten exports te maken wanneer een software-tool wordt opgezegd."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Bewijsvalkuilen bij WBSO-Projecten",
                    "subheading": "Fouten die de geloofwaardigheid van het hele jaarproject ondergraven",
                    "items": [
                        {"label": "#1 Achteraf opgesteld bewijs", "value": "Schendt 2-mnd eis", "note": "Metadata verraden dat rapporten pas na auditbrief zijn gemaakt", "tone": "danger"},
                        {"label": "#2 Alleen eindresultaat tonen", "value": "Lijkt routinebouw", "note": "Zonder foutlogs of testmislukkingen lijkt ontwikkeling te makkelijk", "tone": "warning"},
                        {"label": "#3 Tool/Slack dataverlies", "value": "Schendt 7-jr plicht", "note": "Verloren licenties zonder PDF-export maken oudere jaren onbewijsbaar", "tone": "danger"}
                    ],
                    "callout": "Bewaar ook de originele WBSO-aanvraag, de vragenbrieven, alle beschikkingen en realisatiemeldingen 7 jaar in dezelfde map!"
                }
            },
            {
                "title": "6. Adviesworkflow: Het Kwartaal-Bewijspakket",
                "durationSec": 80,
                "citation": "Subvention 7-Jaars Bewijsprotocol",
                "spokenText": (
                    "Implementeer bij iedere klant deze vierstappen-bewijsworkflow. Richt in Git, Jira of het lab direct "
                    "projectlabels in per WBSO-projectnummer. Laat medewerkers mislukte testen en tussenstappen standaard "
                    "vastleggen met foto of log. Maak elke twintigste van de tweede maand na een kwartaal een vast PDF-archief "
                    "van ticketstaten en een één-pagina voortgangsnotitie. En bewaar alles veilig in een zevenjaars fiscale kluis."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Kwartaal-Bewijsprotocol voor 100% RVO-Compliance",
                    "subheading": "Lichtgewicht werkwijze die past in moderne R&D- en engineeringteams",
                    "items": [
                        {"label": "Stap 1: Project-Tagging", "value": "Git / Jira / CAD", "note": "Koppel tickets en commits aan het exacte RVO-projectnummer", "tone": "primary"},
                        {"label": "Stap 2: Test & Faal-logging", "value": "Foto's & Benchmarks", "note": "Archiveer mislukte testruns, oscilloscoopdata en foutmeldingen", "tone": "neutral"},
                        {"label": "Stap 3: Kwartaal-Snapshot", "value": "31 mei/aug/nov + feb", "note": "1-pagina update per project + ticketexport vóór 2-mnd deadline", "tone": "warning"},
                        {"label": "Stap 4: 7-Jaars Kluis", "value": "Duurzaam PDF-archief", "note": "Combineer uren, bewijs, K&U en 31-maart realisatie (Module 61)", "tone": "success"}
                    ],
                    "callout": "Sluit dit kwartaal-snapshot meteen aan op de jaarlijkse realisatiemelding: zo heb je op 1 maart al 100% van het dossier klaar!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Binnen welke maximale termijn na afloop van elk kalenderkwartaal moet de inhoudelijke WBSO-projectadministratie (bewijslast) gereed zijn?",
                "options": [
                    "Binnen 10 werkdagen na elk kwartaal",
                    "Binnen 2 maanden na afloop van ieder kalenderkwartaal (bijv. Q1 uiterlijk 31 mei, Q2 uiterlijk 31 augustus)",
                    "Uiterlijk op 31 maart van het daaropvolgende kalenderjaar",
                    "Pas zodra RVO een bedrijfsbezoek aankondigt"
                ],
                "correct": 1,
                "explanation": "De urenstaat kent een termijn van 10 werkdagen, maar de inhoudelijke projectadministratie (voortgang, aard, testbewijs) moet binnen 2 maanden na afloop van elk kalenderkwartaal op orde zijn.",
                "citation": "Uitvoeringsregeling S&O-afdrachtvermindering; RVO.nl/wbso"
            },
            {
                "question": "Hoe lang geldt de wettelijke bewaarplicht voor alle WBSO-uren-, project- en K&U-administraties?",
                "options": [
                    "1 jaar na afloop van het subsidiejaar",
                    "3 jaar na de realisatiemelding",
                    "5 jaar na het verkrijgen van de beschikking",
                    "7 jaar (conform de fiscale bewaarplicht)"
                ],
                "correct": 3,
                "explanation": "Net als voor de reguliere loon- en fiscale administratie geldt voor WBSO-documentatie en het onderliggende bewijsmateriaal een wettelijke bewaarplicht van 7 jaar.",
                "citation": "Art. 52 AWR; RVO Handleiding WBSO"
            },
            {
                "question": "Waarom is een kale lijst met honderden Git-commit hashes zoals 'update code' of 'fix bug' onvoldoende bewijs bij een RVO-audit?",
                "options": [
                    "Omdat RVO geen Git-exports accepteert",
                    "Omdat kale commits zonder toelichting niet aantonen welk specifiek S&O-knelpunt is aangepakt, hoe dat technisch is opgelost en bij welk WBSO-project het hoort",
                    "Omdat Git alleen gebruikt mag worden in de 2e schijf",
                    "Omdat commits altijd in het Nederlands geschreven moeten zijn"
                ],
                "correct": 1,
                "explanation": "RVO moet uit de projectadministratie de technische aard, inhoud en voortgang van het S&O-werk per project kunnen afleiden; commit-prefixes, Jira-beschrijvingen en korte technische notities of benchmarks vullen dat gat.",
                "citation": "Handleiding WBSO 2026 §2; Subvention Auditprotocol"
            },
            {
                "question": "Wat gebeurt er met het WBSO-voordeel als na een jaar intensief testen blijkt dat het fysieke prototype technisch onhaalbaar is en het project wordt stopgezet?",
                "options": [
                    "Het hele WBSO-voordeel moet worden terugbetaald omdat er geen product op de markt komt",
                    "Alleen 50% mag behouden blijven",
                    "Het recht op WBSO blijft volledig behouden voor de verrichte uren en kosten, mits de projectadministratie de uitgevoerde onderzoeken en testresultaten netjes aantoont",
                    "Het voordeel verschuift naar de EIA"
                ],
                "correct": 2,
                "explanation": "De WBSO subsidieert juist het technische ontwikkelingsrisico; mislukte onderzoeken kwalificeren volledig zolang de systematische werkzaamheden en testverslagen gedocumenteerd zijn.",
                "citation": "Handleiding WBSO 2026 §1.1 & §3"
            },
            {
                "question": "Welke datum geldt als uiterste deadline om het inhoudelijke projectbewijs van Q3 (juli–september) gereed te hebben?",
                "options": [
                    "10 oktober",
                    "31 oktober",
                    "30 november (2 maanden na afloop Q3)",
                    "31 maart volgend jaar"
                ],
                "correct": 2,
                "explanation": "Het derde kwartaal eindigt op 30 september; 2 maanden na afloop betekent dat het bewijs uiterlijk op 30 november compleet in de projectadministratie moet zitten.",
                "citation": "Uitvoeringsregeling S&O-afdrachtvermindering"
            },
            {
                "question": "Welk praktisch risico ontstaat wanneer een bedrijf na twee jaar wisselt van projectsoftware (bijv. van Jira/Slack naar Linear) zonder lokaal archief te maken?",
                "options": [
                    "Geen risico, want RVO slaat alle Jira-tickets zelf op",
                    "Het bedrijf riskeert niet te kunnen voldoen aan de 7-jaars bewaarplicht bij een achterafcontrole van RVO of de Belastingdienst",
                    "De WBSO schijfgrens wordt automatisch verlaagd",
                    "Alleen het forfaitaire uurloon daalt"
                ],
                "correct": 1,
                "explanation": "Zonder periodieke export naar een eigen 7-jaars archief gaan onderliggende tickets, testlogs en discussies verloren bij licentie-opzegging, wat bij een latere RVO-controle tot zware correcties leidt.",
                "citation": "Subvention Bewijsprotocol; Art. 52 AWR"
            }
        ],
        "onePager": [
            {"title": "2-Maanden Kwartaalregel", "body": "Inhoudelijk bewijs klaar per project: Q1 ≤31 mei, Q2 ≤31 aug, Q3 ≤30 nov, Q4 ≤28/29 feb."},
            {"title": "7 Jaar Bewaarplicht", "body": "Bewaar urenstaten, technische verslagen, testdata, K&U-facturen/betalingen en RVO-brieven 7 jaar."},
            {"title": "Bewijs voor IT & AI", "body": "Jira-epics met projecttag, gedocumenteerde PR's/commits, ADR's, error-logs en profiling-grafieken."},
            {"title": "Bewijs voor Maak & Agro", "body": "CAD-revisies met tijdstempel, labjournaals, oscilloscoop-/meetrapporten en gedateerde testfoto's."},
            {"title": "Mislukkingen = Goud", "body": "Falen van proeven bewijst technische onzekerheid en houdt recht op WBSO volledig in stand!"},
            {"title": "Geen Achteraf-Rapporten", "body": "Schrijf voortgangsstukken altijd in of vlak na het kwartaal; verlate aanmaakdatums vallen bij audit op."},
            {"title": "Tool-Export bij Overstap", "body": "Draai elk kwartaal een leesbare PDF/ZIP-snapshot zodat overstap van Jira/Slack niets uitwist."},
            {"title": "30-Minuten Kwartaalcard", "body": "'Wat geprobeerd → Wat mislukte → Aanpassing → Volgende stap': snel, licht en 100% RVO-proof."}
        ]
    },
])

MODULES.extend([
    {
        "id": 61,
        "code": "Module 61",
        "scheme": "WBSO",
        "track": "Deadlines, S&O-Administratie & Audit",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Verplichte aanvraag VOORAF",
        "title": "Jaarlijkse Realisatiemelding (Uiterlijk 31 Maart): Correcties, Verrekening & Boetepreventie",
        "durationSec": 450,
        "durationLabel": "7:30",
        "estManualReadMin": 62,
        "teams": ["Alle teams", "Secretariaat", "IT", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO.nl/wbso/na-uw-aanvraag/realisatie-melden; Handleiding WBSO 2026 Hoofdstuk 11",
        "legalBasis": "Art. 24 lid 2 & Art. 26 WVA (verplichte mededeling realisatie & correctie-S&O-verklaring)",
        "context": {
            "policyWhy": (
                "Een WBSO-beschikking aan het begin van het jaar is slechts een voorlopig voorschot op basis van een schatting. "
                "Pas door de verplichte jaarlijkse realisatiemelding (uiterlijk 31 maart van het volgende kalenderjaar) stelt "
                "RVO definitief vast hoeveel S&O-uren en werkelijke kosten/uitgaven daadwerkelijk zijn gerealiseerd, zodat "
                "eventuele over-verrekende loonheffingskorting via een correctie-S&O-verklaring wordt rechtgezet."
            ),
            "clientSignals": [
                "\"We hebben vorig jaar exact alle aangevraagde uren gemaakt, dus we hoeven vóór 31 maart toch niets te melden?\" → Direct corrigeren! De mededeling realisatie is verplicht voor élke werkgever met een S&O-verklaring, óók bij 100% realisatie of bij 0 uren!",
                "\"We hadden twee S&O-verklaringen in 2026: in periode 1 kwamen we 250 uur tekort, maar in periode 2 zaten we er 250 uur boven\" → Goed nieuws: je mag onbenutte uren uit eerdere verklaringen vooruit-schuiven naar latere verklaringen in hetzelfde kalenderjaar met de WBSO Rekentool!",
                "\"In periode 1 hebben we juist méér uren gedraaid dan toegekend en in periode 2 minder; kunnen we terugschuiven?\" → Verboden! Terug-in-de-tijd schuiven van latere S&O-verklaringen naar eerdere periodes is uitgesloten.",
                "\"We kregen gisteren een correctie-S&O-verklaring na onze melding, hoe betalen we dit terug?\" → De terugbetaling gaat niet rechtstreeks naar RVO, maar via correctie in de aangifte loonheffingen bij de Belastingdienst!",
                "\"We hebben dit jaar WBSO-uitgaven te weinig op project A gemaakt maar kochten een nieuw item B van €30.000 dat niet in de aanvraag stond\" → Stop! Je mag wel schuiven met bedragen binnen goedgekeurde K&U-posten, maar géén niet-aangevraagde nieuwe K&U-posten toevoegen.",
                "\"Ons bedrijf gaat per 1 mei failliet of wordt opgeheven; moeten we wachten tot 31 maart volgend jaar?\" → Nee! Meld bedrijfsbeëindiging direct via wbso@rvo.nl; bij beëindiging geldt een realisatieplicht binnen één maand!"
            ],
            "practiceCases": [
                {
                    "label": "Casus A — WBSO Rekentool & Vooruit-Schuiven Tussen 2 Verklaringen",
                    "title": "250 ongebruikte uren uit H1 optimaal benutten in H2 binnen zelfde kalenderjaar",
                    "sector": "IT / Engineering (regulier, 2 verklaringen in 2026)",
                    "investment": "Verklaring 1 (jan–jun): 2.000 u toegekend / 1.750 u gerealiseerd. Verklaring 2 (jul–dec): 2.000 u toegekend / 2.250 u gerealiseerd. S&O-uurloon €45 + €4/u K&U-forfait (= €49 grondslag/uur)",
                    "calculation": "Met RVO Rekentool: 250 u uit Verklaring 1 schuiven vooruit naar Verklaring 2 (totaal 4.000 u volledig benut). Besparing t.o.v. aftoppen per verklaring: 250 × €49 = €12.250 × 36%",
                    "outcome": "€4.410 extra netto WBSO-voordeel rechtmatig behouden (anders zou 250 u vervallen en op een correctiebeschikking eindigen)."
                },
                {
                    "label": "Casus B — Nette Zelfcorrectie vóór 31 Maart vs. Boete-Risico",
                    "title": "Minder gerealiseerde grondslag tijdig melden en verrekenen in loonaangifte",
                    "sector": "Industrie / Mechatronica (regulier)",
                    "investment": "Beschikt in 2026: 3.200 u × €42 + €25.600 K&U = €160.000 (€57.600 voorschot). Werkelijke realisatie: 2.700 u × €42 + €22.000 K&U = €135.400 grondslag",
                    "calculation": "Tijdige melding vóór 31 maart → Correctie-S&O-verklaring over €24.600 verschil × 36% = €8.856 terugbetalen via aangifte loonheffingen (behoudt €48.744)",
                    "outcome": "€48.744 probleemloos behouden en nul boete (te late melding riskeert 100% correctie naar €0 plus bestuurlijke boete art. 26 WVA)."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "De 31-maartdeadline missen omdat men denkt 'het is wel goed gegaan'",
                    "risk": "Verzuim of structureel te laat indienen leidt na aanmaning tot een volledige correctie naar nul uren van alle S&O-verklaringen én een bestuurlijke boete (art. 26 WVA).",
                    "recovery": "Zet vanaf begin februari (zodra het portaal opent) een vaste kantoortaak op 1 maart en controleer alle klanten op de verzendbevestiging vóór 31 maart."
                },
                {
                    "rank": "#2",
                    "title": "Achteruit in de tijd schuiven of niet-toegekende uren/K&U opvoeren",
                    "risk": "Uren uit Verklaring 2 terugschuiven naar Verklaring 1, uren boeken op een afgewezen project of niet-aangevraagde K&U-posten melden leidt tot directe afwijzing bij RVO-controle.",
                    "recovery": "Gebruik altijd de officiële RVO WBSO Rekentool bij 2+ S&O-verklaringen; die topt automatisch juist af en laat alleen vooruit-schuiven toe."
                },
                {
                    "rank": "#3",
                    "title": "Vergeten de S&O-BSN's mee te geven óf correctie-verklaring niet te verwerken in loonrun",
                    "risk": "Een ontvangen correctie-S&O-verklaring niet doorgeven aan de salarisadministrateur leidt tot een naheffingsaanslag loonheffingen met belastingrente; vergeten BSN's kosten gemak bij het t+2 uurloon.",
                    "recovery": "Stuur iedere correctie-S&O-verklaring op dag één per e-mail naar de loonadministrateur en lever tijdens de realisatiemelding direct de BSN's van S&O-werknemers aan."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Open portaal vanaf begin februari & verzamel jaarcijfers", "detail": "Tel per toegekende S&O-verklaring en per project de uren (uit module 59) en betaalde K&U (uit module 57) op."},
                {"step": "2. Draai de WBSO Rekentool bij ≥2 verklaringen", "detail": "Pas de schuifregels strikt correct toe: vrij binnen één verklaring, alleen vooruit van eerdere naar latere verklaringen."},
                {"step": "3. Dien melding in vóór 31 maart + lever BSN's aan", "detail": "Verzend de mededeling tijdig vóór 31 maart (of binnen 1 mnd bij staking) en geef S&O-BSN's mee voor de uurloonberekening t+2 (2028)."},
                {"step": "4. Verwerk eventuele correctie in loonheffingen", "detail": "Controleer de beschikking of correctie-S&O-verklaring van RVO en instrueer de salarisadministratie om eventueel teveel verrekende korting te corrigeren."}
            ],
            "nlBestPractice": (
                "Stuur uiterlijk 15 februari een geautomatiseerde batch-uitvraag naar alle WBSO-klanten voor hun definitieve "
                "jaarexport van S&O-uren, S&O-BSN's en K&U-betaalbewijzen — dan voorkom je de traditionele maart-stress rond "
                "de 31e en houd je tijd over om schuifruimte te optimaliseren."
            ),
            "stackingLinks": [
                {"label": "Check hoe urenstaat (10 werkdagen) de input voor 31 maart levert", "relation": "Vervolgstap", "targetModuleId": 59},
                {"label": "Bereid het dossier voor op een RVO-controle achteraf", "relation": "Vervolgstap", "targetModuleId": 62},
                {"label": "Begrijp hoe BSN-opgave het uurloon in 2027/2028 bepaalt", "relation": "Vervolgstap", "targetModuleId": 66}
            ]
        },
        "scenes": [
            {
                "title": "1. Waarom de Mededeling Realisatie (31 Maart) Onmisbaar Is",
                "durationSec": 70,
                "citation": "RVO.nl/wbso/na-uw-aanvraag/realisatie-melden",
                "spokenText": (
                    "Welkom bij Module 61 over de jaarlijkse realisatiemelding. Iedere werkgever die over het afgelopen jaar "
                    "één of meer S&O-verklaringen heeft gekregen, moet vanaf begin februari tot uiterlijk éénendertig maart "
                    "aan RVO melden wat er écht gerealiseerd is. Dat geldt óók als alle uren precies gehaald zijn én zelfs "
                    "als er nul uur gemaakt is. Bij bedrijfsbeëindiging of faillissement geldt zelfs een termijn van één maand."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Realisatiemelding WBSO in Kerngetallen",
                    "subheading": "Verplichte jaarafrekening voor alle S&O-inhoudingsplichtigen (werkgevers)",
                    "items": [
                        {"label": "Venster melding", "value": "Begin feb – 31 mrt", "note": "Over 2026 uiterlijk 31 maart 2027 indienen in Mijn RVO", "tone": "danger"},
                        {"label": "Bedrijfsbeëindiging", "value": "Binnen 1 maand", "note": "Direct melden via wbso@rvo.nl; versnelde mededelingstaak", "tone": "warning"},
                        {"label": "BSN-doorgifte", "value": "Direct bij melding", "note": "RVO berekent hiermee je toekomstige S&O-uurloon voor t+2 (2028)", "tone": "primary"},
                        {"label": "Verzuim-sanctie", "value": "0 uur + Boete", "note": "Volledige correctie-S&O-verklaring + boete art. 26 WVA mogelijk", "tone": "danger"}
                    ],
                    "callout": "Zelfstandigen zonder personeel (IB) doen géén 31-maart realisatiemelding, maar melden alleen als ze onder de 500 S&O-uren blijven."
                }
            },
            {
                "title": "2. De Spelregels voor Schuiven met Uren & K&U",
                "durationSec": 80,
                "citation": "RVO.nl/wbso/na-uw-aanvraag/realisatie-melden; WBSO Rekentool",
                "spokenText": (
                    "Heb je meerdere S&O-verklaringen of meerdere projecten in één kalenderjaar? Dan mag je slim schuiven, "
                    "maar wel volgens drie strenge regels. Ten eerste: binnen dezelfde S&O-verklaring schuif je vrij tussen "
                    "toegekende projecten. Ten tweede: tussen verklaringen mag je onbenutte uren uit een eerdere periode "
                    "vooruit-schuiven naar een latere periode, maar nooit terug in de tijd! En ten derde: bij K&U mag je "
                    "schuiven met bedragen, maar nooit nieuwe niet-aangevraagde posten toevoegen."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Schuifregels & WBSO Rekentool",
                    "subheading": "Hoe je uren en kosten/uitgaven maximaal benut binnen hetzelfde kalenderjaar",
                    "items": [
                        {"label": "Binnen 1 verklaring", "value": "Vrij schuiven", "note": "Tussen alle toegekende projecten (niet naar afgewezen projecten!)", "tone": "success"},
                        {"label": "Tussen 2+ verklaringen", "value": "Alleen vooruit (→)", "note": "Restant uit periode 1 gebruiken in periode 2 mag; andersom verboden", "tone": "warning"},
                        {"label": "Kosten & Uitgaven", "value": "Bedragen, geen nieuwe post", "note": "Alleen op goedgekeurde K&U-posten per project (betaald in jaar)", "tone": "primary"},
                        {"label": "Correctie-verrekening", "value": "Via loonheffingen", "note": "Bij tekort volgt correctie-S&O-verklaring; terugbetaling via Belastingdienst", "tone": "neutral"}
                    ],
                    "callout": "Gebruik bij 2 of meer S&O-verklaringen altijd de officiële WBSO Rekentool op mijn.rvo.nl om foutloos af te toppen."
                }
            },
            {
                "title": "3. Klantsignalen: Typische Maart-Misverstanden",
                "durationSec": 70,
                "citation": "Subvention Realisatie- & Salarispraktijk",
                "spokenText": (
                    "In maart komen elk jaar dezelfde misverstanden langs op kantoor. Een controller belt en zegt: we hebben "
                    "het toegekende urenplafond precies volgemaakt, dus we hoeven niets in te vullen — fout! Verplichte "
                    "melding geldt altijd. Een ander wil te weinig uren uit het najaar corrigeren met overuren uit januari — "
                    "terugschuiven mag niet. En wie zijn correctie-verklaring niet naar de salarisadministrateur stuurt, "
                    "krijgt later een naheffingsaanslag."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Maart-Signalen die Directe Actie Vereisen",
                    "subheading": "Voorkom boetes, terugschuiffouten en vergeten loonheffingscorrecties",
                    "items": [
                        {"label": "\"Alles gemaakt, dus geen melding\"", "value": "Verplicht melden!", "note": "Elke B.V. met S&O-verklaring moet vóór 31 maart rapporteren", "tone": "danger"},
                        {"label": "\"Tekort H1 compenseren in H2?\"", "value": "Ja, vooruit mag!", "note": "Gebruik de Rekentool om onbenutte H1-uren mee te nemen naar H2", "tone": "success"},
                        {"label": "\"Tekort H2 dekken uit H1?\"", "value": "Verboden richting", "note": "Achteruit in de tijd schuiven is bij RVO wettelijk niet mogelijk", "tone": "danger"},
                        {"label": "\"Correctie-S&O-verklaring ontvangen\"", "value": "Naar salariskantoor!", "note": "Direct verrekenen in de loonaangifte voorkomt fiscale rente", "tone": "warning"}
                    ],
                    "callout": "Meld ook uren bóven je toegekende plafond? Nee, je kunt nooit meer gerealiseerd vergoed krijgen dan in totaal toegekend!"
                }
            },
            {
                "title": "4. Twee Realisatiecases: Rekentoolwinst & Nette Zelfcorrectie",
                "durationSec": 75,
                "citation": "Subvention Realisatiemodellen",
                "spokenText": (
                    "Laten we de twee praktijkcases bekijken. In Casus A schuift een ingenieursbedrijf met de WBSO Rekentool "
                    "tweehonderdvijftig onbenutte uren uit de eerste jaarhelft netjes vooruit naar de tweede jaarhelft. Dat "
                    "redt vierduizend vierhonderdtien euro kasvoordeel dat bij naïef optellen per verklaring verdampt was. "
                    "In Casus B meldt een machinebouwer tijdig zevenentwintighonderd in plaats van tweeëndertighonderd uur: "
                    "achtduizend achthonderdzesenvijftig euro wordt netjes verrekend, achtenveertigduizend euro blijft veilig zonder boete."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Realisatie in Cijfers: Rekentool & Nette Zelfcorrectie",
                    "subheading": "Hoe slim vooruit-schuiven geld redt en tijdige correctie boetes voorkomt",
                    "items": [
                        {"label": "Casus A: 250 u H1 → H2 (à €45 + €4 forfait)", "value": "€12.250 grondslag", "note": "WBSO Rekentool benut schuifruimte vooruit tussen 2 verklaringen", "tone": "primary"},
                        {"label": "Gered voordeel door Rekentool (36%)", "value": "+€4.410", "note": "Anders afgetopt per verklaring en verloren gegaan", "tone": "success"},
                        {"label": "Casus B: 2.700 i.p.v. 3.200 u + €22k K&U", "value": "€8.856 correctie", "note": "Tijdige melding vóór 31 mrt: €24,6k verschil × 36% verrekend", "tone": "warning"},
                        {"label": "Boetevrij behouden voordeel (36%)", "value": "€48.744", "note": "Geen integrale nul-correctie of art. 26 WVA-boete bij controle", "tone": "success"}
                    ],
                    "callout": "Heeft een B.V. nog maar een deel van de beschikte WBSO in de loonheffing verrekend? Dan moet ze eerst bijstellen vóór de looncorrectie."
                }
            },
            {
                "title": "5. Drie Klassieke Valkuilen bij de Realisatiemelding",
                "durationSec": 70,
                "citation": "RVO Handhaving Realisatiemeldingen",
                "spokenText": (
                    "Welke drie missers zien we ieder voorjaar weer? Op nummer één: de deadline van éénendertig maart "
                    "vergeten of denken dat volledige realisatie geen melding vergt — met een integrale nul-correctie en "
                    "boete als gevolg. Op nummer twee: uren terugschuiven naar eerdere periodes of niet-aangevraagde "
                    "kostenposten meesmokkelen. Op nummer drie: de correctie-S&O-verklaring in een lade laten liggen "
                    "buiten de loonadministratie."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Fouten bij Jaarlijkse Realisatiemelding",
                    "subheading": "Waarom zowel te laat melden als fout verrekenen duur betaald wordt",
                    "items": [
                        {"label": "#1 Deadline 31 maart missen", "value": "Volledige correctie + boete", "note": "Te laat melden = beschikking naar €0 + bestuurlijke boete (art. 26 WVA)", "tone": "danger"},
                        {"label": "#2 Achteruit schuiven / Nieuwe K&U", "value": "Afgekeurd bij audit", "note": "Terug in de tijd schuiven of niet-aangevraagde kosten melden is verboden", "tone": "danger"},
                        {"label": "#3 Correctie niet in loonrun", "value": "Naheffing Belastingdienst", "note": "Correctiebeschikking moet via aangifte loonheffingen worden verrekend", "tone": "warning"}
                    ],
                    "callout": "Bewaar de PDF-bevestiging van de realisatiemelding uit Mijn RVO altijd samen met alle kwartaalverslagen in het 7-jaarsarchief!"
                }
            },
            {
                "title": "6. Adviesworkflow: Het Foutloze 31-Maart Protocol",
                "durationSec": 75,
                "citation": "Subvention Jaarafsluitingsprotocol WBSO",
                "spokenText": (
                    "Draai vanaf begin februari voor al je klanten dit vaste vierstappen-protocol. Verzamel eerst de "
                    "definitieve, geschoonde jaarstaten van uren, K&U-betalingen en medewerker-BSN's. Draai ten tweede bij "
                    "twee of meer verklaringen de RVO WBSO Rekentool om schuifruimte maximaal te benutten. Dien uiterlijk "
                    "midden maart in om piekdrukte en storingen vóór te zijn. En begeleid tot slot direct de loonadministrateur "
                    "bij eventuele correctiebeschikkingen."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Protocol voor 31-Maart Realisatie",
                    "subheading": "Van schone jaardata tot BSN-opgave voor het toekomstige S&O-uurloon",
                    "items": [
                        {"label": "Stap 1: Data-verzameling", "value": "Uren + K&U + BSN", "note": "Check sluitende uren, betaalde K&U-facturen en S&O-BSN's", "tone": "primary"},
                        {"label": "Stap 2: RVO Rekentool", "value": "Schuiven (vooruit →)", "note": "Optimaliseer over 2+ S&O-verklaringen zonder foutief aftoppen", "tone": "success"},
                        {"label": "Stap 3: Tijdige Indiening", "value": "Doel: 15 maart", "note": "Ruim vóór 31 maart indienen (of <1 mnd bij bedrijfsbeëindiging)", "tone": "warning"},
                        {"label": "Stap 4: Loonverrekening", "value": "Check correctiebeschikking", "note": "Verwerk teveel verrekende afdracht tijdig in aangifte loonheffingen", "tone": "neutral"}
                    ],
                    "callout": "De BSN's die je bij de realisatie over 2026 in maart 2027 doorgeeft, bepalen je gemiddelde RVO-uurloon in 2028!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Een B.V. heeft in 2026 exact 100% van de aangevraagde en toegekende S&O-uren gemaakt. Moet zij vóór 31 maart 2027 een mededeling van realisatie doen bij RVO?",
                "options": [
                    "Nee, alleen als er minder uren zijn gemaakt dan toegekend",
                    "Ja, iedere S&O-inhoudingsplichtige met een S&O-verklaring is verplicht jaarlijks uiterlijk 31 maart realisatie te melden, ook bij 100% (of 0%) realisatie",
                    "Nee, de Belastingdienst leest dit automatisch uit de loonaangifte",
                    "Alleen als er meer dan €50.000 aan werkelijke K&U is aangevraagd"
                ],
                "correct": 1,
                "explanation": "De jaarlijkse mededeling van de realisatie uiterlijk 31 maart is zonder uitzondering verplicht voor alle S&O-inhoudingsplichtigen met één of meer S&O-verklaringen over dat kalenderjaar.",
                "citation": "RVO.nl/wbso/na-uw-aanvraag/realisatie-melden; Art. 24 WVA"
            },
            {
                "question": "Hoe werken de schuifregels wanneer een bedrijf twee S&O-verklaringen in één kalenderjaar heeft (H1: jan–jun en H2: jul–dec)?",
                "options": [
                    "Uren kunnen zowel van H1 naar H2 als van H2 naar H1 vrij worden geschoven",
                    "Niet-gerealiseerde S&O-uren uit H1 (voorgaande verklaring) mogen vooruit worden gebruikt in H2, maar ongebruikte uren uit H2 mogen nooit achteruit in H1 worden ingezet",
                    "Schuiven tussen verklaringen is helemaal verboden",
                    "Je mag alleen K&U-bedragen schuiven, nooit S&O-uren"
                ],
                "correct": 1,
                "explanation": "Binnen hetzelfde kalenderjaar mag je onbenutte uren/K&U-bedragen uit eerdere S&O-verklaringen gebruiken in latere verklaringen (vooruit schuiven), maar nooit terug in de tijd.",
                "citation": "RVO.nl/wbso/na-uw-aanvraag/realisatie-melden"
            },
            {
                "question": "Waarvoor dient de optie om bij de realisatiemelding over 2026 direct de burgerservicenummers (BSN's) van de S&O-medewerkers door te geven?",
                "options": [
                    "Zodat medewerkers persoonlijk het WBSO-geld op hun privé-rekening krijgen",
                    "RVO gebruikt die BSN's om te controleren of de medewerkers op tijd binnen 10 werkdagen geregistreerd hebben",
                    "RVO berekent met die BSN's en Polisadministratie-loongegevens het werkelijke gemiddelde S&O-uurloon voor over twee jaar (2028)",
                    "Alleen voor de 50%-starterscontrole"
                ],
                "correct": 2,
                "explanation": "Het S&O-uurloon voor jaar t wordt berekend op basis van het gemiddelde SV-loon en de gerealiseerde S&O-uren in jaar t-2; de BSN's koppelen de realisatie aan de loongegevens voor t+2.",
                "citation": "RVO.nl/wbso/na-uw-aanvraag/realisatie-melden"
            },
            {
                "question": "Wat gebeurt er als een ondernemer door een verzuimde realisatiemelding of te hoog voorschot een correctie-S&O-verklaring ontvangt?",
                "options": [
                    "RVO stuurt een acceptgiro die rechtstreeks aan RVO moet worden overgemaakt",
                    "Het teveel toegepaste bedrag aan S&O-afdrachtvermindering moet worden terugbetaald/verrekend via de aangifte loonheffingen bij de Belastingdienst",
                    "Het tekort wordt automatisch van de Vpb-aangifte afgetrokken",
                    "Het tekort mag worden meegenomen naar het volgend kalenderjaar"
                ],
                "correct": 1,
                "explanation": "Na een correctie-S&O-verklaring verrekent de werkgever het correctiebedrag via een correctiebericht in de aangifte loonheffingen bij de Belastingdienst.",
                "citation": "RVO.nl/wbso/na-uw-aanvraag/realisatie-melden"
            },
            {
                "question": "Welke termijn geldt voor de realisatiemelding als een B.V. tijdens het kalenderjaar wordt beëindigd of failliet gaat?",
                "options": [
                    "Gewoon wachten tot 31 maart van het volgende kalenderjaar",
                    "Melding via wbso@rvo.nl en verplichting om binnen één maand de realisatie door te geven",
                    "Er hoeft bij faillissement nooit meer gemeld te worden",
                    "Binnen 6 maanden na ontbinding"
                ],
                "correct": 1,
                "explanation": "Bij bedrijfsbeëindiging of faillissement moet dit direct gemeld worden via wbso@rvo.nl, waarna RVO de mededelingstaak openzet en binnen één maand realisatie gemeld moet worden.",
                "citation": "RVO.nl/wbso/na-uw-aanvraag/realisatie-melden"
            },
            {
                "question": "Welke fout maakt een controller regelmatig bij het invullen van de werkelijke K&U in de realisatiemelding?",
                "options": [
                    "Het gebruik maken van de RVO WBSO Rekentool",
                    "Het opvoeren van volledig nieuwe kostenposten (zoals een extra apparaat) die voor dat project nooit waren aangevraagd en goedgekeurd",
                    "Het weglaten van facturen die pas in januari van het volgende jaar betaald zijn",
                    "Het verrekenen van de verkoopopbrengst van testgewassen"
                ],
                "correct": 1,
                "explanation": "Bij K&U mag binnen goedgekeurde posten per project geschoven worden met bedragen, maar volledig nieuwe kostenposten of posten van niet-aangevraagde/afgewezen projecten zijn verboden.",
                "citation": "RVO.nl/wbso/na-uw-aanvraag/realisatie-melden"
            }
        ],
        "onePager": [
            {"title": "Harde Deadline: 31 Maart", "body": "Alle S&O-inhoudingsplichtigen (ook bij 100% of 0% realisatie) melden realisatie tussen begin feb en 31 mrt."},
            {"title": "Staking / Faillissement", "body": "Direct melden aan wbso@rvo.nl; realisatie moet vervolgens verplicht binnen 1 maand ingediend zijn."},
            {"title": "Schuiven Binnen Verklaring", "body": "Vrij schuiven tussen goedgekeurde projecten binnen dezelfde S&O-verklaring (nooit naar afgewezen projecten)."},
            {"title": "Schuiven Tussen Verklaringen", "body": "Alleen vooruit in de tijd (periode 1 → periode 2); terugschuiven vanuit een latere verklaring is verboden."},
            {"title": "WBSO Rekentool", "body": "Gebruik bij ≥2 S&O-verklaringen altijd RVO's Rekentool voor juiste schuifberekening en aftopping."},
            {"title": "BSN's voor Uurloon t+2", "body": "Lever tijdens realisatie meteen S&O-BSN's aan: deze bepalen over twee jaar automatisch je werkelijke S&O-uurloon."},
            {"title": "Correctie & Loonheffingen", "body": "Minder gerealiseerd? RVO geeft correctie-S&O-verklaring; terugbetalen gebeurt via aangifte loonheffingen."},
            {"title": "Boete bij Verzuim", "body": "Te laat of onjuist melden kan leiden tot volledige nul-correctie én een bestuurlijke boete (art. 26 WVA)."}
        ]
    },
    {
        "id": 62,
        "code": "Module 62",
        "scheme": "WBSO",
        "track": "Deadlines, S&O-Administratie & Audit",
        "level": "Specialist",
        "schemeType": "Fiscaal",
        "allocationType": "Verplichte aanvraag VOORAF",
        "title": "RVO-Bedrijfsbezoek & S&O-Audit: Voorbereiding, Vragenlijst & Correctiebeschikkingen Voorkomen",
        "durationSec": 490,
        "durationLabel": "8:10",
        "estManualReadMin": 75,
        "teams": ["Alle teams", "IT", "Industrie", "Agrarisch", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Art. 24–26 WVA; Handleiding WBSO 2026 Hoofdstuk 12; Rechtspraak CBb (ECLI:NL:CBB:2026:390)",
        "legalBasis": "Art. 24–26 WVA; Algemene wet bestuursrecht (bezwaar/beroep Rb Rotterdam & CBb)",
        "context": {
            "policyWhy": (
                "RVO controleert WBSO-dossiers actief via deskcontroles en fysieke bedrijfsbezoeken, soms tot jaren na dato "
                "en vaak in afstemming met de Belastingdienst. Zoals recente rechtspraak van het CBb (augustus 2026) bevestigt, "
                "kan het schenden van de administratieplicht leiden tot volledige correctie naar nul euro én bestuurlijke boetes "
                "onder artikel 26 WVA. Professionele auditvoorbereiding beschermt de klant tegen catastrofale terugvorderingen."
            ),
            "clientSignals": [
                "\"RVO heeft gisteren een brief gestuurd voor een controlebezoek over 2024 en 2025, wat willen ze zien?\" → Direct actieplan: RVO toetst drie dingen — vormvereisten urenstaat (10 werkdagen + HR-verlof), inhoudelijk projectbewijs (2-mnd kwartaalregel) en daadwerkelijke betaling K&U.",
                "\"De inspecteur wil tijdens het bezoek direct met onze developers en projectleiders praten, niet alleen met de adviseur\" → Normaal en cruciaal! Train het technische team vooraf zodat zij helder uitleggen wélk technisch knelpunt zij zelf oplosten zonder in marketingtaal te vervallen.",
                "\"We vonden tijdens onze eigen voorbereiding 180 uren die per ongeluk op ziektedagen of bij een zuster-BV stonden\" → Doe onmiddellijk een pre-audit check en corrigeer transparant vóór het gesprek — vrijwillige openheid voorkomt boetes en wantrouwen!",
                "\"RVO wil een volledige correctie naar nul opleggen omdat één monteur onduidelijke omschrijvingen schreef\" → Verweer voeren! Onder recente CBb-jurisprudentie mag een herstelsanctie niet onevenredig ver gaan als ander bewijs aantoont dat wél substantieel S&O is verricht — tenzij de hele administratie oncontroleerbaar is.",
                "\"We hebben een definitieve correctie-S&O-verklaring ontvangen waar we het technisch niet mee eens zijn; hoe lang hebben we voor bezwaar?\" → Fatale Awb-termijn van 6 weken na dagtekening van de beschikking! Daarna volgt beroep bij Rechtbank Rotterdam en hoger beroep bij het CBb.",
                "\"De Belastingdienst controleert tegelijkertijd onze aangiftes loonheffingen\" → Check altijd de aansluiting tussen de som van alle WBSO-verklaringen (minus eventuele correctiebeschikkingen) en code S&O in de salarisadministratie."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Bezwaar & Bewijsherstel na Nul-Correctievoornemen",
                    "title": "Verweer tegen 100%-correctievoornemen op €180.000 grondslag met Jira/ADR-reconstructie",
                    "sector": "IT / Data Engineering (regulier)",
                    "investment": "Toegekende grondslag €180.000 (€64.800 voordeel). RVO-deskcontrole kondigt 100% correctie aan wegens magere urenomschrijving; in bezwaar (<6 weken) overlegt adviseur tijdgestempelde Jira-logs, ADR's en kwartaal-benchmarks die 85% aantoonbaar maken",
                    "calculation": "85% behouden (€153.000 × 36% = €55.080) tegenover €0 bij berusting; 15% (€9.720) vrijwillig gecorrigeerd zonder boete",
                    "outcome": "€55.080 netto voordeel gered in bezwaarfase door sluitend tegenbewijs (waar gebrek daaraan bij CBb 2026:390 tot 0% leidde)."
                },
                {
                    "label": "Casus B — Pre-Audit Scan vóór RVO-Bedrijfsbezoek (€500k Dossier)",
                    "title": "Zelfontdekte verlof-/EIA-fout vóór controlebezoek rechtzetten en boete voorkomen",
                    "sector": "Industrie / Automatisering (regulier)",
                    "investment": "Grondslag €500.000 (€140.767 in 1e schijf + €17.437 in 2e schijf = €158.204 voordeel). Pre-audit ontdekt 180 uren op verlofdagen (~€8.100 loon + €720 forfait) plus €25.000 dubbel met EIA geclaimde meetapparatuur in de 2e schijf",
                    "calculation": "Proactieve melding vóór controle: €8.820 × 36% (€3.175) + €25.000 × 16% (€4.000) = €7.175 terugbetalen — voorkomt integrale wantrouwencorrectie (tot €158.204) + boete art. 26 WVA",
                    "outcome": "€151.029 WBSO-voordeel rotsvast behouden tijdens het RVO-bedrijfsbezoek zonder sancties."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Ongedateerd of onvoorbereid het interview met de RVO-inspecteur ingaan",
                    "risk": "Als de CTO of lead-engineer tijdens het bedrijfsbezoek zegt 'eigenlijk gebruikten we gewoon een standaard AWS-pakket en was het niet zo spannend', trekt RVO direct de S&O-verklaring in.",
                    "recovery": "Organiseer minimaal één week vóór het bezoek een volledige proefaudit ('mock-interview') waarin engineers de originele aanvraagteksten en het kwartaalbewijs opnieuw doornemen."
                },
                {
                    "rank": "#2",
                    "title": "De fatale bezwaartermijn van 6 weken missen na een correctiebeschikking",
                    "risk": "Zonder tijdig (pro-forma) bezwaarschrift binnen 6 weken na dagtekening wordt de correctie-S&O-verklaring onherroepelijk — zelfs als RVO inhoudelijk ongelijk had.",
                    "recovery": "Registreer iedere beschikking op dag van ontvangst in het CRM en dien bij twijfel binnen 4 weken een pro-forma bezwaar in om extra motiveringstijd te vragen."
                },
                {
                    "rank": "#3",
                    "title": "Onvolledige koppeling tussen urenstaat, HR-verzuim en salarisadministratie",
                    "risk": "RVO en Belastingdienst vergelijken de Polisadministratie (SV-loon/BSN's) en HR-verlofkaarten met de WBSO-urenstaat; discrepanties leiden tot verdenking van fictieve uren en art. 26-boetes.",
                    "recovery": "Draai vóór verzending van controlebestanden naar RVO altijd een integrale reconciliatie tussen BSN's, salarisruns, verlofstaten en S&O-uren."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Pre-audit binnen 48 uur na aankondigingsbrief", "detail": "Verzamel de originele aanvragen, beschikkingen, urenexport, HR-verlof/ziektelijsten, kwartaalbewijzen en K&U-facturen/bankafschriften."},
                {"step": "2. Technische en cijfermatige kruiscontrole", "detail": "Check 10-werkdagentijdstempels, 0 uren op feest-/ziektedagen, 1-op-1 projectbewijs per knelpunt én juiste loonheffingsverrekening."},
                {"step": "3. Mock-interview met het R&D-team", "detail": "Bereid de echte technici voor op typische RVO-vragen: wat probeerden jullie, waarom faalden bestaande technieken en wat bewijzen de testlogs?"},
                {"step": "4. Nazorg, correctiebeperking & bezwaar (≤6 wkn)", "detail": "Stuur na een concept-voornemen direct onderbouwd tegenbewijs, of dien binnen 6 weken na een definitieve correctiebeschikking bezwaar in (eventueel beroep Rb Rotterdam/CBb)."}
            ],
            "nlBestPractice": (
                "Stuur bij een vooraankondiging van RVO nooit ongezien ruwe Excel-dumps in: draai altijd eerst zelf een volledige "
                "kruischeck op ziekte-/verlofdagen, maak per project een leesbare 'Bewijswijzer' van 2 pagina's met directe "
                "hyperlinks naar testbewijs en bereid een strakke agenda voor het bedrijfsbezoek voor."
            ),
            "stackingLinks": [
                {"label": "Check de #1 oorzaak bij audits: de 10-werkdagen ureneis", "relation": "Vervolgstap", "targetModuleId": 59},
                {"label": "Bouw een onverslaanbaar 7-jaars kwartaalbewijs op", "relation": "Vervolgstap", "targetModuleId": 60},
                {"label": "Voorkom een audittrigger via tijdige 31-maart realisatie", "relation": "Vervolgstap", "targetModuleId": 61}
            ]
        },
        "scenes": [
            {
                "title": "1. Wat Gebeurt Er Zodra RVO een S&O-Controle Aankondigt?",
                "durationSec": 75,
                "citation": "Handleiding WBSO 2026 Hoofdstuk 12; Art. 24–26 WVA",
                "spokenText": (
                    "Welkom bij Module 62 voor specialisten: het RVO-bedrijfsbezoek en de S&O-audit. Elk jaar voert RVO "
                    "honderden deskcontroles en fysieke bedrijfsbezoeken uit — soms al tijdens het lopende jaar, maar vaak "
                    "twee tot vier jaar later, al dan niet samen met de Belastingdienst. Zoals het College van Beroep voor "
                    "het bedrijfsleven in augustus tweeduizendzesentwintig weer onderstreepte: wie zijn administratieplicht "
                    "verzaakt, riskeert een correctie naar nul én een bestuurlijke boete."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "RVO-Audit & Rechtsbescherming in Hoofdlijnen",
                    "subheading": "Waar RVO op controleert en welke termijnen gelden bij conflict",
                    "items": [
                        {"label": "Controle-scope", "value": "Tot 7 jaar terug", "note": "Deskcontrole of fysiek bedrijfsbezoek incl. Belastingdienst", "tone": "primary"},
                        {"label": "Boetebevoegdheid", "value": "Art. 26 lid 1 WVA", "note": "Naast terugvordering ook boete bij schenden art. 24 administratieplicht", "tone": "danger"},
                        {"label": "Bezwaartermijn", "value": "6 weken (Awb)", "note": "Fataal na dagtekening correctie-S&O-verklaring", "tone": "warning"},
                        {"label": "Rechtsgang beroep", "value": "Rb Rotterdam → CBb", "note": "Eerste aanleg Rechtbank Rotterdam; hoger beroep CBb", "tone": "neutral"}
                    ],
                    "callout": "CBb (25-08-2026, ECLI:NL:CBB:2026:390): zonder duidelijke koppeling in uren- en projectadministratie houdt een nul-correctie stand."
                }
            },
            {
                "title": "2. De Drie Audit-Checklists van de RVO-Inspecteur",
                "durationSec": 85,
                "citation": "RVO Controlekader WBSO; Art. 24 WVA",
                "spokenText": (
                    "Waar kijkt een ervaren RVO-inspecteur exact naar tijdens een bedrijfsbezoek? Zijn vragenlijst valt uiteen "
                    "in drie delen. Eén: klopt de urenadministratie formeel — bijgewerkt binnen tien werkdagen, zonder ziekte- "
                    "of verlofuren en met matching BSN's in de Polisadministratie? Twee: toont de projectadministratie binnen "
                    "twee maanden per kwartaal aan dat dit werk echt plaatsvond? En drie: kloppen eventuele K&U-betalingen, "
                    "gebruikerswaarde van prototypes en de aansluiting op de aangifte loonheffingen?"
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "De 3 Controlepilaren Tijdens een S&O-Audit",
                    "subheading": "Alle punten die de inspecteur vooraf en ter plaatse toetst",
                    "items": [
                        {"label": "1. Uren & HR-koppeling", "value": "Polisadmin. + Verlof", "note": "10-werkdagen logs, nul ziekte/feest, echte S&O-medewerkers", "tone": "primary"},
                        {"label": "2. Inhoudelijk Teamgesprek", "value": "Interviews engineers", "note": "Inspecteur vraagt technici zelf naar knelpunten en testbewijs (<2 mnd)", "tone": "warning"},
                        {"label": "3. Prototypes & K&U", "value": "Kas & Gebruikerswaarde", "note": "Facturen, bankafschriften, geen EIA/MIA en geen verkochte bouwuren", "tone": "neutral"},
                        {"label": "4. Loonheffing-aansluiting", "value": "Exacte verrekening", "note": "Totalen uit aangiftes loonheffingen moeten matchen met verklaringen", "tone": "success"}
                    ],
                    "callout": "De inspecteur vraagt zelden aan de adviseur hoe de machine werkt, maar praat rechtstreeks met de uitvoerende engineers!"
                }
            },
            {
                "title": "3. Klantsignalen: Paniek bij een Aankondigingsbrief Bezweren",
                "durationSec": 75,
                "citation": "Subvention Audit-Interventiepraktijk",
                "spokenText": (
                    "Zodra een klant belt met de controlebrief van RVO in de hand, moet jij de rust bewaren en direct sturen. "
                    "Ontdek je in jouw pre-audit zelf dat er per ongeluk uren op verlofdagen of een dubbel geclaimd "
                    "EIA-apparaat in staan, breng dat dan proactief naar voren als zelfcorrectie. En als RVO dreigt de "
                    "volledige beschikking te schrappen terwijl tachtig procent van het bewijs gewoon keihard op tafel ligt, "
                    "beroep je dan op het evenredigheidsbeginsel."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Situaties tijdens Audit & Bezwaar Direct Herkennen",
                    "subheading": "Professioneel handelen voorkomt escalatie, onnodige boetes en reputatieschade",
                    "items": [
                        {"label": "\"Controlebrief voor 2024 & 2025!\"", "value": "48-uurs Pre-Audit", "note": "Stuur niets ongezien op; reconcilieer eerst uren, HR, K&U en loon", "tone": "primary"},
                        {"label": "\"Zelf fout gevonden in verlof/EIA\"", "value": "Proactief melden", "note": "Vrijwillig transparant corrigeren beperkt wantrouwen en voorkomt boete", "tone": "warning"},
                        {"label": "\"RVO dreigt 100% correctie bij deelfout\"", "value": "Evenredigheidstoets", "note": "Toon met bewijs aan welk substantieel deel wél S&O was (bezwaar)", "tone": "success"},
                        {"label": "\"Correctiebeschikking op de mat\"", "value": "6-weken klok!", "note": "Dien tijdig pro-forma bezwaar in om rechten te bewaren", "tone": "danger"}
                    ],
                    "callout": "Let op: de rechtspraak erkent het evenredigheidsbeginsel alleen als de overgelegde administratie inhoudelijk wél degelijk hout snijdt!"
                }
            },
            {
                "title": "4. Twee Auditcases: Bewijsherstel in Bezwaar & Pre-Audit Scan",
                "durationSec": 85,
                "citation": "Subvention Bezwaar- & Auditcases",
                "spokenText": (
                    "Bekijk deze twee echte scenario's. In Casus A dreigde een IT-klant vierenzestigduizend achthonderd euro "
                    "terug te moeten betalen door een rommelige eerste reactie op een deskcontrole. Door binnen zes weken in "
                    "bezwaar alle tijdgestempelde Jira-logs, ADR's en kwartaal-benchmarks netjes te structureren, bleef "
                    "vijfentachtig procent — ruim vijfenvijftigduizend euro — behouden. In Casus B ontdekt onze pre-audit "
                    "tijdig een verlof- en EIA-fout en redt honderdeenenvijftigduizend euro van een half miljoen grondslag."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Auditcases: Bezwaarherstel & Pre-Audit Zelfcorrectie",
                    "subheading": "Hoe gestructureerde voorbereiding tienduizenden euro's redt",
                    "items": [
                        {"label": "Casus A: Nul-voornemen op €180k (€64.800 voordeel)", "value": "85% gered in bezwaar", "note": "Jira/ADR-reconstructie binnen 6 wkn bewees S&O-omvang grotendeels", "tone": "primary"},
                        {"label": "Behouden netto voordeel Casus A", "value": "€55.080", "note": "Alleen 15% (€9.720) onbewijsbaar gecorrigeerd zonder boete", "tone": "success"},
                        {"label": "Casus B: Pre-Audit op €500k (€158.204 voordeel)", "value": "-€7.175 zelfcorrectie", "note": "180 verlofuren + €25k EIA-overlap vóór RVO-bezoek transparant gemeld", "tone": "warning"},
                        {"label": "Veiliggesteld voordeel Casus B", "value": "€151.029 (95,5%)", "note": "Voorkwam integrale afwijzing én art. 26 WVA-boete bij bezoek", "tone": "success"}
                    ],
                    "callout": "Wie zelf een kleine afwijking netjes blootlegt en onderbouwt, behoudt geloofwaardigheid over de volle 95% van het dossier."
                }
            },
            {
                "title": "5. Drie Kostbare Audit- & Bezwaarvalkuilen",
                "durationSec": 75,
                "citation": "Rechtbank Rotterdam & CBb Jurisprudentie WBSO",
                "spokenText": (
                    "Wat mag tijdens een audit- of bezwaartraject nooit gebeuren? Valkuil één is onvoorbereide developers in "
                    "het gesprek laten zonder dat ze hun eigen projectknelpunten uit de oorspronkelijke aanvraag hebben "
                    "opgefrist. Valkuil twee is het missen van de fatale zes-weken bezwaartermijn. En valkuil drie is "
                    "ruwe bestanden opsturen zonder de salaris- en verlofkruischeck vooraf te draaien."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Audit- & Bezwaarvalkuilen",
                    "subheading": "Fouten die een controle direct laten escaleren naar correctie en boete",
                    "items": [
                        {"label": "#1 Onvoorbereid teaminterview", "value": "Fataal in gesprek", "note": "Engineers moeten technische problemen en mislukkingen feitelijk toelichten", "tone": "danger"},
                        {"label": "#2 Bezwaartermijn (> 6 weken)", "value": "Recht vervallen", "note": "Correctie-S&O-verklaring wordt onherroepelijk bij overschrijding", "tone": "danger"},
                        {"label": "#3 Blinde Excel-dumps sturen", "value": "Verraad van fouten", "note": "Zonder voorafgaande HR/loon-reconciliatie lever je eigen bewijs tegen je", "tone": "warning"}
                    ],
                    "callout": "Neem van een controlebezoek altijd direct zelf een eigen gespreksverslag op en controleer het RVO-bezoekverslag op feitelijke juistheid!"
                }
            },
            {
                "title": "6. Adviesworkflow: Het 4-Stappen Auditverdedigingsplan",
                "durationSec": 85,
                "citation": "Subvention Specialistische Audit-Aanpak",
                "spokenText": (
                    "Pas bij elke RVO-aankondiging onmiddellijk dit vierstappen-verdedigingsplan toe. Doe binnen achtenveertig "
                    "uur een volledige pre-audit op alle uren, HR-verlof, kwartaalbewijzen en K&U. Stel ten tweede een "
                    "heldere twee-pagina Bewijswijzer op per project die direct naar de testrapporten linkt. Oefen ten "
                    "derde in een mock-interview met het R&D-team de RVO-vragenlijst. En bewaak tot slot strikt alle "
                    "reactietermijnen plus de zes-weken bezwaartermijn."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Auditverdedigingsplan",
                    "subheading": "Van controlebrief tot rotsvaste verdediging zonder boete",
                    "items": [
                        {"label": "Stap 1: 48-uurs Pre-Audit", "value": "HR + Loon + K&U", "note": "Kruischeck op ziekte, feestdagen, EIA-uitsluiting en BSN-loonaangifte", "tone": "primary"},
                        {"label": "Stap 2: Bewijswijzer bouwen", "value": "1-op-1 per project", "note": "Koppel toegekende K1–K3 direct aan tijdgestempelde testlogs/ADR's", "tone": "success"},
                        {"label": "Stap 3: Mock-Interview", "value": "Team voorbereiden", "note": "Oefen met CTO/engineers zodat jargon aansluit bij de RVO-lat", "tone": "warning"},
                        {"label": "Stap 4: Zienswijze & Bezwaar", "value": "Termijn ≤ 6 weken", "note": "Reageer op voornemen; bij nodig pro-forma bezwaar / beroep Rb & CBb", "tone": "neutral"}
                    ],
                    "callout": "Goede voorbereiding maakt van een spannend RVO-bedrijfsbezoek een professioneel technisch vakgesprek onder gelijken."
                }
            }
        ],
        "quiz": [
            {
                "question": "Hoeveel weken bedraagt de fatale wettelijke termijn voor het indienen van een bezwaarschrift tegen een WBSO correctie-S&O-verklaring of afwijzingsbeschikking?",
                "options": [
                    "2 weken na dagtekening",
                    "4 weken na dagtekening",
                    "6 weken na dagtekening van de beschikking (Algemene wet bestuursrecht)",
                    "3 maanden na afloop van het kalenderjaar"
                ],
                "correct": 2,
                "explanation": "Op grond van de Algemene wet bestuursrecht (Awb) bedraagt de bezwaartermijn 6 weken na de verzenddatum (dagtekening) van de beschikking.",
                "citation": "Art. 6:7 Awb; Handleiding WBSO 2026"
            },
            {
                "question": "Welke rechterlijke instanties behandelen na de bezwaarfase bij RVO achtereenvolgens beroep en hoger beroep over WBSO-beschikkingen en -boetes?",
                "options": [
                    "De kantonrechter en vervolgens de Hoge Raad",
                    "Rechtbank Rotterdam in eerste aanleg en het College van Beroep voor het bedrijfsleven (CBb) in hoger beroep",
                    "Uitsluitend de Afdeling bestuursrechtspraak van de Raad van State",
                    "De Belastingkamer van het Gerechtshof Amsterdam"
                ],
                "correct": 1,
                "explanation": "Voor WVA/WBSO-zaken is Rechtbank Rotterdam bevoegd in eerste aanleg en het College van Beroep voor het bedrijfsleven (CBb) in hoger beroep (zoals bevestigd in ECLI:NL:CBB:2026:390).",
                "citation": "Bijlage 2 Awb; ECLI:NL:CBB:2026:390"
            },
            {
                "question": "Wie wil een RVO-inspecteur tijdens een bedrijfsbezoek naast de directie en adviseur vrijwel altijd zelf spreken?",
                "options": [
                    "De marketingmanager en accountmanagers",
                    "De uitvoerende technici, engineers of projectleiders die de S&O-uren daadwerkelijk hebben geschreven",
                    "Alleen de externe accountant",
                    "De klanten die het eindproduct gaan kopen"
                ],
                "correct": 1,
                "explanation": "De inspecteur toetst tijdens interviews met de uitvoerende ontwikkelaars zelf of zij inhoudelijk op de hoogte zijn van de benoemde knelpunten en systematisch onderzoek verrichtten.",
                "citation": "RVO Controlepraktijk WBSO"
            },
            {
                "question": "Wat is het grootste gevaar wanneer je na aankondiging van een RVO-controle direct alle ruwe Excel-urenstaten en facturen ongecontroleerd doorstuurt?",
                "options": [
                    "RVO accepteert alleen papier via aangetekende post",
                    "Eventuele verborgen fouten zoals uren op verlof-/ziektedagen, niet-eigen werknemers of dubbele EIA-kosten komen onverlicht boven water en leiden tot wantrouwen en boetes",
                    "De beoordeling duurt daardoor twee jaar langer",
                    "Je verliest het recht op het €29 uurloon"
                ],
                "correct": 1,
                "explanation": "Een 48-uurs pre-audit legt eventuele fouten vooraf bloot, zodat je onterechte posten proactief en transparant kunt zuiveren en een leesbare bewijswijzer kunt aanleveren.",
                "citation": "Subvention Auditverdedigingsprotocol"
            },
            {
                "question": "Op grond van welk wetsartikel kan RVO naast een correctie-S&O-verklaring óók een bestuurlijke boete opleggen bij schending van de administratie- of mededelingsplicht?",
                "options": [
                    "Artikel 12b Wet Vpb 1969",
                    "Artikel 26 WVA (bij overtreding van onder meer artikel 24 WVA)",
                    "Artikel 3.77 Wet IB 2001",
                    "Artikel 107 lid 1 VWEU"
                ],
                "correct": 1,
                "explanation": "Wanneer een S&O-inhoudingsplichtige niet voldoet aan de administratie- of mededelingsverplichtingen van artikel 24 WVA, biedt artikel 26 WVA de wettelijke basis voor een bestuurlijke boete.",
                "citation": "Art. 24 & Art. 26 WVA; ECLI:NL:CBB:2026:390"
            },
            {
                "question": "Wanneer kan het aanvoeren van het 'evenredigheidsbeginsel' in bezwaar een volledige 100%-correctie bij lichte administratieve gebreken afwenden?",
                "options": [
                    "Altijd, zelfs als er helemaal geen urenstaat of bewijs bestaat",
                    "Wanneer uit overig betrouwbaar, tijdgestempeld projectbewijs (tekeningen, testlogs, Jira, berekeningen) alsnog overtuigend blijkt dat tot een substantiële omvang S&O-werk is verricht",
                    "Alleen bij starters in jaar 1",
                    "Alleen als de boete lager is dan €500"
                ],
                "correct": 1,
                "explanation": "Zoals blijkt uit CBb-rechtspraak geldt voor evenredigheidsmatiging dat objectieve en tijdige onderbouwing alsnog aannemelijk moet maken dat de kern van de S&O-uren daadwerkelijk is verricht.",
                "citation": "ECLI:NL:CBB:2026:390; Algemene wet bestuursrecht"
            }
        ],
        "onePager": [
            {"title": "Pre-Audit Binnen 48 Uur", "body": "Stuur niets blind op: check uren vs. HR-verlof/ziekte, Polisadministratie, K&U-betalingen en loonheffing."},
            {"title": "Drie RVO-Controlepilaren", "body": "1) Vormvereisten uren (<10 wd, 0 verlof/ziekte); 2) Projectbewijs (<2 mnd/kwartaal); 3) Kasstelsel K&U & prototypes."},
            {"title": "Mock-Interview Engineers", "body": "Bereid de uitvoerende R&D-medewerkers voor op RVO-vragen over knelpunten, experimenten en mislukkingen."},
            {"title": "Bewijswijzer (2 A4)", "body": "Presenteer per project een heldere samenvatting die RVO-knelpunten 1-op-1 linkt aan testlogs en ADR's."},
            {"title": "Proactief Corrigeren", "body": "Zelf ontdekte fouten transparant melden vóór of bij de start van controle voorkomt art. 26 WVA-boetes."},
            {"title": "6 Weken Bezwaartermijn", "body": "Fataal na dagtekening correctie-S&O-verklaring; dien bij tijdgebrek een pro-forma bezwaarschrift in."},
            {"title": "Rechtsgang Rb & CBb", "body": "Na bezwaar bij RVO volgt beroep bij Rechtbank Rotterdam en hoger beroep bij het CBb."},
            {"title": "Lessen CBb 2026:390", "body": "Zonder controleerbare uren- en projectadministratie per S&O-entiteit blijft een nul-correctie én boete in stand."}
        ]
    },
    {
        "id": 63,
        "code": "Module 63",
        "scheme": "WBSO",
        "track": "Innovatiebox, Concerns & Samenloop",
        "level": "Specialist",
        "schemeType": "Fiscaal",
        "allocationType": "Verplichte aanvraag VOORAF",
        "title": "WBSO als Toegangspoort tot de 9% Innovatiebox (Vpb): Nexus-Breuk & Vooroverleg",
        "durationSec": 495,
        "durationLabel": "8:15",
        "estManualReadMin": 78,
        "teams": ["Alle teams", "IT", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Belastingdienst Innovatiebox; Wet Vpb 1969 art. 12b–12bg; Belastingplan 2027 (forfait)",
        "legalBasis": "Wet op de vennootschapsbelasting 1969 art. 12b t/m 12bg (Innovatiebox)",
        "context": {
            "policyWhy": (
                "Voor winstgevende B.V.'s is de WBSO niet alleen een directe loonheffingskorting tijdens het ontwikkelen, "
                "maar vooral de onmisbare sleutel naar de Innovatiebox (9% Vpb in plaats van 19% tot €200.000 en 25,8% daarboven). "
                "Wie tijdens de ontwikkelfase verzuimt om tijdig S&O-verklaringen aan te vragen of veel R&D uitbesteedt aan "
                "verbonden buitenlandse concern-B.V.'s, blokkeert later miljoenen aan fiscaal winstvoordeel."
            ),
            "clientSignals": [
                "\"Onze B.V. draait nog verlies terwijl we bouwen, dus waarom zouden we nu moeite doen voor WBSO?\" → Strategische wake-up call: zonder S&O-verklaring in de bouwfase verliest het MKB zijn toegangsticket tot 9% Vpb zodra de winst straks binnenstroomt!",
                "\"We hebben 12 miljoen omzet en géén octrooi aangevraagd op onze eigen software; kunnen we toch de Innovatiebox in?\" → Ja! Voor 'kleinere belastingplichtigen' (groepsomzet <€50 mln/jr en bruto-innovatievoordelen <€7,5 mln/jr over 5 jaar) volstaat de S&O-verklaring zónder octrooi!",
                "\"We hebben ons hoofdwerk uitbesteed aan onze zuster-BV in Polen of India terwijl we hier WBSO op een klein deeltje hebben\" → Nexus-alarm! Uitbesteding aan verbonden lichamen telt niet in de teller van de nexus-breuk en verlaagt het 9%-voordeel drastisch.",
                "\"Moeten we voor elke €40.000 innovatiewinst een duur transfer-pricingrapport voor de Belastingdienst laten maken?\" → Check het MKB-forfait: 25% van de winst in de Innovatiebox (max. €25.000/jr in 2026, volgens Belastingplan 2027 naar €100.000/jr voor max. 3 jaar) zonder zware winstsplitsing!",
                "\"We verwachten jaarlijks €400.000 tot €2 miljoen innovatiewinst te maken; kunnen we gewoon dat 9%-tarief zelf invullen op de aangifte?\" → Streng af te raden zonder zekerheid: vraag tijdig vooroverleg aan bij het Innovatieboxteam van de Belastingdienst voor een Vaststellingsovereenkomst (VSO).",
                "\"Hoe zit het met de €150.000 aan eerdere ontwikkelingskosten die we al hebben afgetrokken?\" → Leg de 'boxdrempel' uit: voortbrengingskosten moeten eerst worden ingelopen tegen het normale Vpb-tarief voordat de 9%-heffing ingaat."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Kleinere Belastingplichtige met S&O-Verklaring (Software B.V.)",
                    "title": "Toegang tot 9% Innovatiebox over €650.000 winst na inlopen voortbrengingskosten",
                    "sector": "IT / B2B SaaS B.V. (groepsomzet €12 mln < €50 mln drempel)",
                    "investment": "S&O-verklaringen opgebouwd tijdens bouw; voortbrengingskosten €150.000 reeds ingelopen. Huidige fiscale kwalificerende innovatiewinst €650.000 (100% eigen NL-werk → nexus = 1,0) via VSO met Belastingdienst",
                    "calculation": "Normale Vpb (19% × €200.000 + 25,8% × €450.000) = €154.100 vs. Innovatiebox (9% × €650.000) = €58.500",
                    "outcome": "€95.600 netto Vpb-besparing in één jaar dankzij tijdige WBSO S&O-verklaring zónder dat een octrooi nodig was."
                },
                {
                    "label": "Casus B — Nexus-Breuk bij Groepsuitbesteding",
                    "title": "Beperking van 9%-voordeel wanneer 50% R&D is uitbesteed aan verbonden groeps-BV",
                    "sector": "Industrie / Internationaal MKB-concern (innovatiewinst €1.000.000)",
                    "investment": "Totale voortbrengingsuitgaven €500.000: €200.000 eigen NL-S&O + €50.000 uitbesteed aan onafhankelijke derde (= €250.000 kwalificerend) + €250.000 uitbesteed aan verbonden buitenlandse zuster-BV",
                    "calculation": "Nexus-breuk = min(1,0 ; (€250.000 × 1,3) / €500.000) = €325.000 / €500.000 = 0,65 (65%). Kwalificerend voordeel in 9%-box: 65% × €1.000.000 = €650.000 (restant €350.000 blijft belast tegen 25,8%)",
                    "outcome": "Door uitbesteding aan verbonden BV verdampt 35% van de Innovatieboxruimte (~€58.800 gemiste belastingbesparing per miljoen winst)."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "WBSO overslaan tijdens verliesjaren of na start vergeten",
                    "risk": "Zonder S&O-verklaring uit de voortbrengingsperiode verliest een kleinere B.V. (zonder octrooi/kwekersrecht) voorgoed de toegang tot de 9% Innovatiebox voor dat activum.",
                    "recovery": "Zorg dat élk nieuw technisch activum in de BV vanaf het allereerste uur onder een toegekende WBSO S&O-verklaring wordt ontwikkeld — óók bij een startende verlies-BV."
                },
                {
                    "rank": "#2",
                    "title": "R&D uitbesteden aan een verbonden lichaam zonder de nexus-breuk te berekenen",
                    "risk": "Uitgaven betaald aan verbonden groepsmaatschappijen (binnen of buiten NL) tellen niet in de teller van de nexus-breuk (alleen de 30%-opslag vangt een beperkt deel op).",
                    "recovery": "Houd de kern van nieuwe immateriële activa op de eigen Nederlandse loonlijst (of bij onafhankelijke derden) als het IP winst gaat maken in een NL-BV."
                },
                {
                    "rank": "#3",
                    "title": "Grote Vpb-bedragen claimen zonder vaststellingsovereenkomst (vooroverleg) of boxdrempelcheck",
                    "risk": "De Belastingdienst toetst de Innovatiebox streng achteraf; verkeerde winsttoerekening of het vergeten van de boxdrempel (voortbrengingskosten inlopen) leidt tot forse navorderingsaanslagen.",
                    "recovery": "Schakel tijdig een fiscalist in voor vooroverleg met het Innovatieboxteam van de Belastingdienst voor een VSO en documenteer per activum de S&O-uren en kostprijs."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Status 'kleinere' vs. 'grotere' belastingplichtige bepalen", "detail": "Toets het 5-jaarsoverzicht op <€250 mln groepsomzet (<€50 mln/jr) én <€37,5 mln bruto innovatievoordeel (<€7,5 mln/jr); zo ja = alleen S&O-verklaring nodig."},
                {"step": "2. Koppeling WBSO-verklaringen aan immateriële activa", "detail": "Documenteer welk concreet product of software-activum onder welke toegekende S&O-verklaring is voortgebracht én houd voortbrengingskosten (boxdrempel) bij."},
                {"step": "3. Nexus-breuk optimaliseren vóór uitbesteding", "detail": "Bereken (eigen R&D + niet-verbonden derden) × 1,3 / totale uitgaven en waarschuw directies bij uitbesteding naar verbonden entiteiten."},
                {"step": "4. Forfait vs. VSO-vooroverleg Belastingdienst kiezen", "detail": "Toets bij kleine winst het MKB-forfait (25%, max €25k in 2026 / voorstel €100k in 2027) of start samen met de fiscalist een VSO-traject voor duurzame 9%-zekerheid."}
            ],
            "nlBestPractice": (
                "Zet in elk WBSO-adviesrapport één vast rekenblok 'Vervolgwaarde 9% Innovatiebox': zodra een klant ziet dat één "
                "jaar WBSO een latere Vpb-besparing van 16,8 procentpunt (25,8% minus 9%) op toekomstige winsten ontgrendelt, "
                "staat directiefocus op strakke WBSO-dossiervorming meteen bovenaan."
            ),
            "stackingLinks": [
                {"label": "Check hoe concern- & detacheringsregels de WBSO en nexus raken", "relation": "Vervolgstap", "targetModuleId": 64},
                {"label": "Bekijk Belastingplan 2027 verruiming Innovatiebox-forfait naar €100k", "relation": "Vervolgstap", "targetModuleId": 66},
                {"label": "Zorg voor waterdicht 7-jaars projectbewijs dat ook de fiscus overtuigt", "relation": "Vervolgstap", "targetModuleId": 60}
            ]
        },
        "scenes": [
            {
                "title": "1. De Strategische Dubbelklap: WBSO Nu, 9% Innovatiebox Straks",
                "durationSec": 75,
                "citation": "Wet Vpb 1969 art. 12b–12bg; Belastingdienst Innovatiebox",
                "spokenText": (
                    "Welkom bij Module 63, waar fiscaal-strategisch advies echt begint te schitteren. De WBSO verlaagt nu "
                    "direct je loonheffing, maar vormt voor besloten vennootschappen tegelijk de formele toegangspoort tot de "
                    "Innovatiebox. Daarin wordt alle kwalificerende winst uit die innovatie belast tegen slechts negen "
                    "procent vennootschapsbelasting in plaats van negentien of vijfentwintig komma acht procent!"
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Innovatiebox 2026–2027 in Kerncijfers",
                    "subheading": "Waarom één S&O-verklaring jaren later honderdduizenden euro's Vpb bespaart",
                    "items": [
                        {"label": "Vpb-tarief Innovatiebox", "value": "9% effectief", "note": "Tegenover 19% (≤€200k) en 25,8% regulier Vpb-tarief", "tone": "success"},
                        {"label": "Kleinere belastingplichtige", "value": "S&O-verklaring genoeg", "note": "Groepsomzet <€250M/5jr én innovatievoordeel <€37,5M/5jr", "tone": "primary"},
                        {"label": "Grotere belastingplichtige", "value": "S&O + Juridisch recht", "note": "Naast S&O ook octrooi, kwekersrecht, programmatuur e.d.", "tone": "warning"},
                        {"label": "MKB-forfait (max 3 jr)", "value": "25% (max €25k / €100k)", "note": "Max €25.000 in 2026; voorstel Belastingplan 2027: €100.000!", "tone": "success"}
                    ],
                    "callout": "Let op: de Belastingdienst toetst de Innovatiebox achteraf, maar vereist wél een S&O-verklaring die tijdens de bouw is afgegeven!"
                }
            },
            {
                "title": "2. De Regels: Klein vs. Groot, Boxdrempel & Nexus-Breuk",
                "durationSec": 85,
                "citation": "Wet Vpb 1969 art. 12ba, 12bb & 12bd",
                "spokenText": (
                    "Drie kernbegrippen moet je als adviseur foutloos beheersen. Eén: kleinere bedrijven (onder vijftig "
                    "miljoen omzet en zeven komma vijf miljoen innovatievoordeel per jaar) hebben aan de S&O-verklaring "
                    "genoeg; grotere bedrijven hebben daarnaast ook een octrooi of zelfontwikkelde programmatuur nodig. Twee: "
                    "eerst moet de boxdrempel — de voortbrengingskosten — worden ingelopen. En drie: de nexus-breuk beperkt "
                    "het voordeel zodra R&D is uitbesteed aan verbonden groepsmaatschappijen."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Wettelijke Drempels & De Nexus-Formule",
                    "subheading": "Hoe omvang, ontwikkelkosten en uitbesteding het 9%-voordeel begrenzen",
                    "items": [
                        {"label": "Drempel 'Klein' (5-jaarseis)", "value": "<€50M omzet / <€7,5M baten", "note": "Gemeten per jaar gemiddeld (<€250M / <€37,5M in 5 jaar)", "tone": "primary"},
                        {"label": "Boxdrempel (Inlopen)", "value": "Voortbrengingskosten", "note": "Eerst ontwikkelkosten inlopen tegen gewoon tarief; daarna 9%", "tone": "warning"},
                        {"label": "Nexus-breuk formule", "value": "(Kwal. uitg × 1,3) / Totaal", "note": "Max 1,0; uitbesteding aan verbonden B.V. telt niét in de teller!", "tone": "danger"},
                        {"label": "Forfait (art. 12bd Vpb)", "value": "25% winst (max 3 jr)", "note": "Zonder zware winstsplitsingsrapportage (€25k in 2026; €100k in 2027)", "tone": "success"}
                    ],
                    "callout": "Goed nieuws voor grotere softwarebedrijven: 'programmatuur' staat in art. 12ba Vpb als erkend aanvullend toegangsticket naast de S&O-verklaring!"
                }
            },
            {
                "title": "3. Klantsignalen: Voorkom een Geblokkeerde Innovatiebox",
                "durationSec": 75,
                "citation": "Subvention Fiscaal-Strategische Praktijk",
                "spokenText": (
                    "Luister bij ondernemers en fiscalisten scherp naar uitspraken die op lange termijn tonnen kunnen kosten. "
                    "Zegt een startende SaaS-directeur: we hebben dit jaar toch geen Vpb-winst, dus we slaan de WBSO over, "
                    "dan snijdt hij zijn toekomstige negenprocentsvoordeel doormidden. En bouwt een mkb-bedrijf met een "
                    "buitenlandse zuster-B.V. voor het ontwikkelwerk? Reken dan ter plekke de nexus-breuk door vóór ze "
                    "factureren."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Signalen voor Innovatiebox-Kansen & Blokkades",
                    "subheading": "Waarom WBSO en fiscaal concernadvies hand in hand moeten gaan",
                    "items": [
                        {"label": "\"Verlies-BV, WBSO is nu te veel gedoe\"", "value": "Direct waarschuwen", "note": "S&O-verklaring nu = toegangspoort voor 9% Vpb in winstjaren straks", "tone": "danger"},
                        {"label": "\"Omzet €12M, geen octrooi op tool\"", "value": "S&O-verklaring volstaat!", "note": "Onder €50M/€7,5M-grens is geen octrooi nodig voor de Innovatiebox", "tone": "success"},
                        {"label": "\"Coding uitbesteed aan zuster-BV\"", "value": "Nexus-schade!", "note": "Verbonden uitbesteding verlaagt nexus-breuk (<1,0) en drukt 9%-ruimte", "tone": "warning"},
                        {"label": "\"Winst >€300k op eigen platform\"", "value": "VSO aanvragen!", "note": "Ga in vooroverleg met Belastingdienst voor vaste winstsplitsing", "tone": "primary"}
                    ],
                    "callout": "Werk bij complexe winstsplitsing altijd samen met een gespecialiseerd fiscalist richting het landelijke Innovatieboxteam."
                }
            },
            {
                "title": "4. Rekenmodellen: €95.600 Vpb-Besparing & Nexus-Verlies",
                "durationSec": 85,
                "citation": "Wet Vpb 1969 art. 12b–12bb Rekenvoorbeelden",
                "spokenText": (
                    "Laten we de twee rekenvoorbeelden scherp uitwerken. In Casus A heeft een kleinere SaaS-B.V. haar "
                    "honderdvijftigduizend euro voortbrengingskosten al ingelopen en draait zeshonderdvijftigduizend euro "
                    "innovatiewinst met honderd procent eigen Nederlandse R&D. Reguliere Vpb zou ruim honderdvierenvijftigduizend "
                    "euro kosten; met de Innovatiebox betaalt zij slechts achtenvijftigduizend vijfhonderd euro — vijfennegentigduizend "
                    "zeshonderd euro pure winstbesparing in één jaar! Casus B laat zien hoe vijftig procent concernuitbesteding "
                    "de nexus-breuk verlaagt naar nul komma vijfenzestig."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Euro-Impact: Zuivere Innovatiebox vs. Nexus-Aftopping",
                    "subheading": "Netto jaarlijkse Vpb-besparing en het straf-effect van groepsuitbesteding",
                    "items": [
                        {"label": "Casus A: €650k boxwinst (regulier Vpb 19%/25,8%)", "value": "€154.100 belasting", "note": "€200k × 19% (€38.000) + €450k × 25,8% (€116.100)", "tone": "warning"},
                        {"label": "Casus A in 9% Innovatiebox (nexus = 1,0)", "value": "€58.500 belasting", "note": "€95.600 netto jaarlijkse besparing dankzij WBSO S&O-verklaring", "tone": "success"},
                        {"label": "Casus B: €250k eigen/derden vs. €250k verbonden BV", "value": "Nexus = 0,65", "note": "(€250.000 × 1,3) / €500.000 = 0,65 → 35% valt buiten 9%-tarief", "tone": "danger"},
                        {"label": "Belastbaar voordeel Casus B (€1M innovatiewinst)", "value": "€650k tegen 9%", "note": "Over €350k blijft 25,8% gelden (~€58.800 gemist door concernopzet)", "tone": "primary"}
                    ],
                    "callout": "Tot ~23% uitbesteding aan een verbonden partij vangt de wettelijke 1,3× multiplier de nexus-schade nog op; daarboven zakt de breuk onder 1,0!"
                }
            },
            {
                "title": "5. Drie Kostbare Valkuilen op de Brug Tussen WBSO & Innovatiebox",
                "durationSec": 75,
                "citation": "Belastingdienst Innovatiebox & Controlepraktijk",
                "spokenText": (
                    "Welke drie fouten ruïneren een anders gouden Innovatiebox? Op één: tijdens de ontwikkelfase geen "
                    "S&O-verklaring aanvragen en achteraf niet meer terug kunnen. Op twee: zonder nexus-berekening het "
                    "grootste deel van de ontwikkeling laten factureren door een verbonden buitenlandse dochter. En op "
                    "drie: zonder vaststellingsovereenkomst of aandacht voor de boxdrempel agressief negentig procent van "
                    "alle bedrijfswinst zomaar in de box schuiven."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Innovatiebox-Valkuilen bij WBSO-Klanten",
                    "subheading": "Waarom planning aan de voorkant in de bouwfase onvervangbaar is",
                    "items": [
                        {"label": "#1 Geen WBSO in bouwfase", "value": "Toegang geblokkeerd", "note": "Zonder S&O-verklaring (of octrooi) nooit 9% Vpb op dat activum", "tone": "danger"},
                        {"label": "#2 Verbonden groepsuitbesteding", "value": "Nexus daalt < 1,0", "note": "Intercompany R&D boven ~23% van totaal verlaagt de boxbreuk fors", "tone": "danger"},
                        {"label": "#3 Zonder VSO of boxdrempel", "value": "Navordering Belastingdienst", "note": "Eerst voortbrengingskosten inlopen; leg winstsplitsing vast in VSO", "tone": "warning"}
                    ],
                    "callout": "Let op bij verkoop van een succesvol activum of hele onderneming: ook kwalificerende boekwinst valt bij juiste structuur onder de Innovatiebox!"
                }
            },
            {
                "title": "6. Adviesworkflow: WBSO + Innovatiebox als Eén R&D-Straat",
                "durationSec": 80,
                "citation": "Subvention Geïntegreerde R&D-Strategie",
                "spokenText": (
                    "Koppel WBSO en Innovatiebox daarom vanaf dag één als één doorlopende adviesstraat in vier stappen. "
                    "Toets eerst of de klant onder de drempels voor kleinere belastingplichtigen blijft. Koppel vervolgens "
                    "iedere S&O-verklaring helder aan het specifieke immateriële activum én registreer de voortbrengingskosten. "
                    "Bewaak ten derde de nexus-breuk bij groepswerk. En start bij serieuze winst samen met de fiscalist "
                    "het vooroverleg voor een vaststellingsovereenkomst — of benut het nieuwe hogere forfait vanaf 2027."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Geïntegreerde WBSO → Innovatiebox Workflow",
                    "subheading": "Van S&O-verklaring tijdens ontwikkeling naar 9% Vpb in exploitatiefase",
                    "items": [
                        {"label": "Stap 1: Toegangstoets", "value": "Klein vs. Groot", "note": "Check 5-jaarsomzet (€250M) en baten (€37,5M); S&O-verklaring sichern", "tone": "primary"},
                        {"label": "Stap 2: Activum-administratie", "value": "IP + Boxdrempel", "note": "Koppel S&O-projecten aan eigen product/code + volg voortbrengingskosten", "tone": "neutral"},
                        {"label": "Stap 3: Nexus-Bewaking", "value": "R&D-locatie kiezen", "note": "Houd kern-R&D op eigen NL-loonlijst (of niet-verbonden derden)", "tone": "warning"},
                        {"label": "Stap 4: VSO of Forfait", "value": "9% duurzaam borgen", "note": "Forfait (2026: €25k, 2027-voorstel: €100k) of VSO bij hogere winst", "tone": "success"}
                    ],
                    "callout": "Vergeet nooit: een WBSO-dossier dat 7 jaar netjes bewaard blijft is meteen ook het beste bewijsstuk voor het Innovatiebox-vooroverleg!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Welk Vpb-tarief geldt voor kwalificerende winsten in de Nederlandse Innovatiebox ten opzichte van het reguliere tarief in 2026?",
                "options": [
                    "0% vrijstelling in plaats van 19%",
                    "9% in plaats van 19% (tot €200.000) en 25,8% (daarboven)",
                    "15% in plaats van 25,8%",
                    "36% gelijk aan de WBSO"
                ],
                "correct": 1,
                "explanation": "Kwalificerende innovatiewinsten worden in de Innovatiebox effectief belast tegen 9% vennootschapsbelasting (ten opzichte van het reguliere Vpb-tarief van 19% resp. 25,8%).",
                "citation": "Wet Vpb 1969 art. 12b; Belastingdienst"
            },
            {
                "question": "Wanneer volstaat een verkregen WBSO S&O-verklaring alléén (zonder octrooi of kwekersrecht) als toegangsticket voor de Innovatiebox?",
                "options": [
                    "Alleen voor eenmanszaken en VOF's",
                    "Voor 'kleinere belastingplichtigen' met < €50 mln/jr (€250 mln in 5 jr) netto-groepsomzet én < €7,5 mln/jr (€37,5 mln in 5 jr) bruto-voordelen uit innovatieve activa",
                    "Voor elke B.V. ter wereld ongeacht de omzet",
                    "Alleen in het eerste jaar na oprichting"
                ],
                "correct": 1,
                "explanation": "Kleine belastingplichtigen (onder beide 5-jaarsdrempels van €250 mln omzet en €37,5 mln innovatievoordelen) kunnen uitsluitend op basis van een S&O-verklaring toegang krijgen tot de Innovatiebox.",
                "citation": "Wet Vpb 1969 art. 12ba"
            },
            {
                "question": "Hoe luidt de nexus-breuk in de Innovatiebox en wat verlaagt deze breuk onder 1,0?",
                "options": [
                    "(Totale uitgaven / Eigen uren) × 1,0 — wordt verlaagd door marketingkosten",
                    "(Kwalificerende uitgaven × 1,3) / Totale uitgaven (max 1,0) — wordt verlaagd wanneer een substantieel deel (>~23%) wordt uitbesteed aan verbonden lichamen",
                    "Eigen S&O-uren gedeeld door alle personeelsuren",
                    "Het aantal verleende S&O-verklaringen gedeeld door 4"
                ],
                "correct": 1,
                "explanation": "Alleen zelf verrichte R&D en uitbesteding aan niet-verbonden derden zitten in de teller (vermenigvuldigd met 1,3), terwijl uitbesteding aan verbonden lichamen wél in de noemer telt en zo de breuk kan verlagen.",
                "citation": "Wet Vpb 1969 art. 12bb"
            },
            {
                "question": "Wat houdt de 'boxdrempel' (voortbrengingskosten) in voordat daadwerkelijk 9% Vpb wordt bespaard in de Innovatiebox?",
                "options": [
                    "Dat de B.V. eerst minimaal €250.000 winst moet maken voordat zij mag aanvragen",
                    "Dat eerst de eerder tegen het normale tarief afgetrokken voortbrengingskosten van het immateriële activum (en eventuele innovatieverliezen) moeten worden ingelopen tegen datzelfde reguliere tarief",
                    "Dat men €25.000 aan leges moet betalen aan RVO",
                    "Dat alleen nieuwe BV's vanaf 2026 mogen meedoen"
                ],
                "correct": 1,
                "explanation": "Omdat ontwikkelkosten tijdens het bouwen regulier tegen 19%/25,8% aftrekbaar waren, moeten die voortbrengingskosten eerst worden ingelopen voordat toekomstige baten effectief tegen 9% worden belast.",
                "citation": "Wet Vpb 1969 art. 12bc"
            },
            {
                "question": "Welke verruiming van de forfaitaire Innovatiebox-regeling (25% van de winst, max. 3 jaar) is voorgesteld in het Belastingplan 2027 per 1 januari 2027?",
                "options": [
                    "Afschaffing van het forfait voor alle softwarebedrijven",
                    "Verhoging van het maximale jaarlijkse forfaitbedrag van €25.000 naar €100.000",
                    "Verlaging van het Innovatiebox-tarief naar 5%",
                    "Vervallen van de S&O-verklaring als toegangseis voor alle bedrijven"
                ],
                "correct": 1,
                "explanation": "Het Belastingplan 2027 verhoogt het maximum van het MKB-vriendelijke forfait (25% van de winst in de eerste drie jaar) van €25.000 naar €100.000 per jaar.",
                "citation": "Belastingplan 2027; Ondernemersplein.overheid.nl"
            },
            {
                "question": "Waarom is vooroverleg met het Innovatieboxteam van de Belastingdienst (vaststellingsovereenkomst / VSO) bij grotere innovatiewinsten verstandig?",
                "options": [
                    "Omdat RVO anders geen WBSO-verklaring voor 2027 afgeeft",
                    "Omdat je de Innovatiebox anders zelf zonder voorafgaande toets toepast en pas jaren later bij controle discussie krijgt over winsttoerekening, toegang en nexus-breuk",
                    "Omdat de Vpb-aangifte zonder VSO niet digitaal ingediend kan worden",
                    "Omdat een VSO het Vpb-tarief verder verlaagt naar 3%"
                ],
                "correct": 1,
                "explanation": "Anders dan bij WBSO (vooraf door RVO) toetst de Belastingdienst de Innovatiebox in principe achteraf; een VSO na vooroverleg geeft voor meerdere jaren fiscale zekerheid over methode en winstsplitsing.",
                "citation": "Belastingdienst Praktijkkader Innovatiebox"
            }
        ],
        "onePager": [
            {"title": "9% Tariefsvoordeel", "body": "Innovatiewinst belast tegen 9% Vpb i.p.v. 19% (≤€200k) en 25,8% (>€200k) → tot 16,8%-punt besparing!"},
            {"title": "Toegang voor MKB", "body": "Kleinere belastingplichtigen (<€50M omzet/jr & <€7,5M innovatiebaten/jr over 5 jr): S&O-verklaring volstaat."},
            {"title": "Grotere Ondernemingen", "body": "Boven die drempels naast S&O-verklaring ook octrooi, kwekersrecht, programmatuur of vergunning vereist."},
            {"title": "Boxdrempel (Inlopen)", "body": "Eerst geactiveerde/afgetrokken voortbrengingskosten inlopen tegen regulier tarief, daarna valt winst tegen 9% in box."},
            {"title": "Nexus-Breuk Formule", "body": "(Eigen R&D + niet-verbonden derden) × 1,3 / Totale uitgaven (max 1,0): verbonden uitbesteding >23% snijdt 9%-box."},
            {"title": "Forfait (2026 vs. 2027)", "body": "25% van de winst (max 3 jr) zonder zware winstsplitsing: max €25.000 in 2026, voorgesteld €100.000 per 2027."},
            {"title": "Vooroverleg & VSO", "body": "Sluit bij substantiële innovatiewinst vóóraf een Vaststellingsovereenkomst (VSO) met het Innovatieboxteam."},
            {"title": "WBSO in Verliesjaren", "body": "Vraag ook in verliesjaren al WBSO aan om de vereiste S&O-verklaring voor toekomstige winstjaren veilig te stellen."}
        ]
    },
])

MODULES.extend([
    {
        "id": 64,
        "code": "Module 64",
        "scheme": "WBSO",
        "track": "Innovatiebox, Concerns & Samenloop",
        "level": "Specialist",
        "schemeType": "Fiscaal",
        "allocationType": "Verplichte aanvraag VOORAF",
        "title": "WBSO in Concerns, Fiscale Eenheden, Detachering & Uitbesteed Werk",
        "durationSec": 480,
        "durationLabel": "8:00",
        "estManualReadMin": 74,
        "teams": ["Alle teams", "IT", "Industrie", "Agrarisch", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Handleiding WBSO 2026 §1.2, §1.6 & §9 (Fiscale eenheid); CBb ECLI:NL:CBB:2026:390",
        "legalBasis": "Art. 1, Art. 22 & Art. 24 WVA (inhoudingsplichtige, EU-territorialiteit & fiscale eenheid Vpb)",
        "context": {
            "policyWhy": (
                "Middelgrote en grotere ondernemingen werken zelden in één enkele B.V.: vaak zitten medewerkers in een "
                "personeels-B.V., het intellectueel eigendom in een IP-B.V., machines in een werk-B.V., en worden "
                "specialisten gedetacheerd of extern ingehuurd. Omdat de WBSO strikt aangrijpt op de individuele "
                "inhoudingsplichtige per loonheffingennummer — maar wél een bijzondere uitzondering kent voor een "
                "fiscale eenheid Vpb — veroorzaken concernconstructies de duurste fouten."
            ),
            "clientSignals": [
                "\"Al onze engineers staan op de loonlijst van Personeels-B.V. B, terwijl Werk-B.V. A de projecten leidt — ze zitten samen in een fiscale eenheid Vpb\" → Verplichte dubbele actie: Personeels-B.V. B móét zelf een WBSO-aanvraag indienen (eventueel naast A als A ook S&O-personeel heeft)! Binnen de fiscale eenheid Vpb wordt uitlener B dan geacht het S&O zelf te verrichten.",
                "\"Zusterbedrijf C en werk-B.V. A zitten níet in een fiscale eenheid Vpb, maar C leent twee developers uit aan A\" → Gevaar! Buiten een fiscale eenheid krijgt C géén WBSO voor klassieke detachering onder leiding/toezicht van A, en A niet omdat C het loon betaalt!",
                "\"We hebben twee losse werk-B.V.'s met elk een eigen loonheffingennummer en een groot R&D-team\" → Check schijfruimte: de 1e schijfgrens (€391.020) geldt per S&O-inhoudingsplichtige (loonheffingennummer) — let wel op eventuele misbruik- en starterstoets bij herstructurering!",
                "\"Ons Indiase dochterbedrijf of onze Nederlandse onderaannemer programmeert het grootste deel van onze nieuwe app\" → Uitgesloten! WBSO geldt alleen voor eigen werknemers op een Nederlandse loonlijst die hun werk binnen de EU verrichten; uitbesteed werk is 0% WBSO.",
                "\"Ons ingenieursbureau voert op uurtje-factuurtje basis R&D-opdrachten uit bij klanten op locatie\" → Strenge toets: een extern bureau krijgt alleen WBSO als zijn eigen personeel het S&O zélf systematisch organiseert onder eigen technische verantwoordelijkheid (niet als gewone detacheerder!).",
                "\"We zijn één fiscale eenheid Vpb, dus we sturen alleen de uren- en projectmap van werk-B.V. A bij controle over een project van B\" → Let op CBb-rechtspraak 2026: ook binnen één administratie moeten uren en K&U steeds duidelijk per afzonderlijke B.V. en per project herleidbaar zijn!"
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Personeels-B.V. & Werk-B.V. binnen Fiscale Eenheid Vpb",
                    "title": "Correct splitsen van twee aanvragen binnen één fiscale eenheid met gezamenlijke administratie",
                    "sector": "Industrie / Concern (fiscale eenheid Vpb, regulier)",
                    "investment": "Personeels-B.V. B (3.500 u uitgeleend × €45 + €24,8k forfait = €182.300) én Werk-B.V. A (1.500 eigen u × €48 + €15k forfait = €87.000) dienen elk apart een WBSO-aanvraag in op eigen loonheffingennummer",
                    "calculation": "B.V. B: 36% × €182.300 = €65.628 + B.V. A: 36% × €87.000 = €31.320 (elk binnen eigen 1e schijf €391.020)",
                    "outcome": "€96.948 totaal concernvoordeel volledig zekergesteld (als alleen Werk-B.V. A had aangevraagd was €65.628 verloren gegaan!)."
                },
                {
                    "label": "Casus B — Uitbesteding & Detachering buiten Fiscale Eenheid",
                    "title": "Kostenvergelijking: extern ingehuurde R&D vs. eigen loonlijst binnen EU",
                    "sector": "IT / Scale-up (buiten fiscale eenheid)",
                    "investment": "€120.000 uitbesteed aan extern bureau + €80.000 ingeleende detacheerder onder leiding van X (= €0 WBSO) vs. 2.000 eigen S&O-uren × €42 + €18,8k forfait = €102.800",
                    "calculation": "Alleen eigen loonlijst telt: 36% × €102.800 = €37.008 (eigen inhuur van 2 seniors à €120k had daarentegen 36% × €120k ≈ €43.200 extra WBSO opgeleverd)",
                    "outcome": "€43.200 structureel WBSO-verschil maakt inzichtelijk wanneer eigen vaste R&D-werknemers financieel gunstiger zijn dan externe detachering."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Alleen de werk-B.V. laten aanvragen terwijl S&O-personeel in een personeels-B.V. zit",
                    "risk": "Wanneer een werk-B.V. uren opvoert van medewerkers die op de loonlijst van een personeels-B.V. staan, heeft de werk-B.V. geen loonheffing over hen en verliest het concern de volledige WBSO op die uren.",
                    "recovery": "Check bij elke aanvraag de salarisstroken en het exacte loonheffingennummer; dien binnen een fiscale eenheid Vpb per inhoudingsplichtige B.V. afzonderlijk aan."
                },
                {
                    "rank": "#2",
                    "title": "Reguliere detachering aan derden of buiten-EU werk als eigen S&O opvoeren",
                    "risk": "Uitlening buiten een fiscale eenheid Vpb kwalificeert niet als het personeel onder leiding van de opdrachtgever werkt; werk buiten de EU/EER (zoals India/VS) valt wettelijk buiten de WBSO.",
                    "recovery": "Zorg dat ingenieursbureaus die bij klanten testen het S&O zelf systematisch organiseren (eigen projectplan, eigen technische regie) en houd WBSO-werk strikt binnen de EU."
                },
                {
                    "rank": "#3",
                    "title": "Binnen een concern één rommelige administratie voeren zonder splitsing per B.V.",
                    "risk": "Zoals Rechtbank en CBb in 2026 benadrukten, moet RVO per inhoudingsplichtige B.V. kunnen toetsen hoeveel uren en kosten exact in díe B.V. zijn gemaakt.",
                    "recovery": "Gebruik bij een gezamenlijk project binnen een fiscale eenheid Vpb altijd een directe B.V.-kolom in urenstaten en facturenoverzichten, en voer buiten fiscale eenheid strikt gescheiden administraties."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Organogram & Loonheffingennummers opvragen", "detail": "Leg naast het juridische concernschema exact vast op welk loonheffingennummer de S&O-medewerkers en de eventuele fiscale eenheid Vpb staan."},
                {"step": "2. Fiscale-eenheidstoets (Vpb) uitvoeren", "detail": "Bij fiscale eenheid Vpb: dien aparte WBSO-aanvragen in per uitlenende/werkende B.V., maar benut één gezamenlijke (naar B.V. uitgesplitste) administratie en onderlinge K&U-toerekening."},
                {"step": "3. Buiten Fiscale Eenheid & Detachering schiften", "detail": "Toets bij detachering/opdracht-R&D of de aanvrager het S&O zélf systematisch organiseert; sluit externe ZZP'ers en buiten-EU teams altijd uit."},
                {"step": "4. Concern-optimalisatie & Nexus afstemmen", "detail": "Stem schijfgrenzen (€391.020 per inhoudingsplichtige), startersregels en Innovatiebox nexus-breuk (Module 63) af met de concernfiscalist."}
            ],
            "nlBestPractice": (
                "Vraag bij iedere nieuwe concernklant als allereerste document niet het projectplan maar een uitdraai van de "
                "loonheffingsnummers én de formele beschikking Fiscale Eenheid Vpb van de Belastingdienst: één verkeerde B.V.-keuze "
                "maakt een verder foutloze aanvraag direct waardeloos."
            ),
            "stackingLinks": [
                {"label": "Check hoe concernuitbesteding de Innovatiebox nexus-breuk raakt", "relation": "Vervolgstap", "targetModuleId": 63},
                {"label": "Voorkom administratiefouten tussen concern-B.V.'s bij RVO-audit", "relation": "Vervolgstap", "targetModuleId": 62},
                {"label": "Benut MIT R&D-consortia als zuster-B.V.'s of derden samenwerken", "relation": "Alternatief", "targetModuleId": 105}
            ]
        },
        "scenes": [
            {
                "title": "1. De Gouden Concernregel: WBSO Volgt het Loonheffingennummer",
                "durationSec": 75,
                "citation": "Art. 1 & Art. 22 WVA; Handleiding WBSO 2026 §1.2",
                "spokenText": (
                    "Welkom bij Module 64 voor specialisten: concerns, fiscale eenheden, detachering en uitbesteding. "
                    "Het allerbelangrijkste principe om nooit te vergeten is dat de WBSO geen vennootschapsbelasting is, "
                    "maar een loonheffingsregeling! De S&O-verklaring en de schijfgrens van driehonderdeenennegentigduizend "
                    "twintig euro volgen altijd het individuele loonheffingennummer van de inhoudingsplichtige B.V. die het "
                    "personeel betaalt."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Concernstructuur & WBSO-Basisregels",
                    "subheading": "Waarom het organogram en het loonheffingennummer het startpunt zijn",
                    "items": [
                        {"label": "Aanvrager = Werkgever", "value": "Loonheffingennummer", "note": "Elke B.V. met S&O-personeel vraagt zelf aan voor eigen uren", "tone": "primary"},
                        {"label": "1e Schijfgrens", "value": "€391.020 / B.V.", "note": "Geldt per S&O-inhoudingsplichtige entiteit (2027: €401.187)", "tone": "success"},
                        {"label": "Territorialiteit", "value": "Alleen binnen EU", "note": "NL-loonlijstmedewerker moet S&O binnen de EU uitvoeren", "tone": "warning"},
                        {"label": "Uitbesteed R&D", "value": "0% voor opdrachtgever", "note": "Ingehuurde ZZP'ers en externe bureaus nooit WBSO bij opdrachtgever", "tone": "danger"}
                    ],
                    "callout": "Een werk-B.V. die WBSO aanvraagt voor engineers op de loonlijst van een personeels-B.V. verliest 100% van die uren!"
                }
            },
            {
                "title": "2. Fiscale Eenheid Vpb: De Bijzondere Uitzondering",
                "durationSec": 85,
                "citation": "Handleiding WBSO 2026 (Fiscale eenheid); CBb ECLI:NL:CBB:2026:390",
                "spokenText": (
                    "Wanneer werk- en personeels-B.V. samen in een fiscale eenheid voor de vennootschapsbelasting zitten, "
                    "helpt een speciale WBSO-uitzondering. Let goed op de dubbele stap: elke B.V. waar S&O-medewerkers op "
                    "de loonlijst staan moet zélf een eigen WBSO-aanvraag indienen — ook de uitlenende personeels-B.V.! "
                    "Maar binnen die fiscale eenheid wordt de uitlener geacht het werk zélf te verrichten, mogen elkaars "
                    "werkelijke kosten worden opgevoerd én volstaat één gedeelde administratie, mits per B.V. herleidbaar."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Binnen vs. Buiten Fiscale Eenheid Vpb",
                    "subheading": "Cruciale verschillen voor aanvragen, in-/uitleen, K&U en administratie",
                    "items": [
                        {"label": "Binnen FE: In-/Uitlenen", "value": "Elke B.V. eigen aanvraag", "note": "Personeels-B.V. én Werk-B.V. vragen zelf aan; uitlener telt als eigen S&O", "tone": "success"},
                        {"label": "Binnen FE: Admin & K&U", "value": "1 admin + K&U delen", "note": "Gedeelde administratie mag mits B.V. & project apart zichtbaar zijn", "tone": "primary"},
                        {"label": "Buiten FE: Uitlening", "value": "Alleen bij eigen regie", "note": "Uitlener mag alleen aanvragen als hij het S&O zélf systematisch organiseert", "tone": "warning"},
                        {"label": "Buiten FE: Admin", "value": "Strikt gescheiden", "note": "Ieder bedrijf eigen aanvraag, eigen urenstaat én eigen K&U", "tone": "danger"}
                    ],
                    "callout": "Check altijd de formele beschikking Fiscale Eenheid Vpb van de Belastingdienst — een fiscale eenheid btw geeft dit recht NIET!"
                }
            },
            {
                "title": "3. Klantsignalen: Detachering, Buitenland & Concernvalkuilen",
                "durationSec": 75,
                "citation": "Subvention Concern- & Compliancepraktijk",
                "spokenText": (
                    "In concern- en detacheringsdossiers vliegen de waarschuwingen je om de oren. Zegt een ondernemer: onze "
                    "werk-B.V. en personeels-B.V. zitten in een btw-groep, maar géén Vpb-fiscale eenheid — dan geldt "
                    "de fiscale-eenheidsregel niet! En huurt een B.V. drie freelancers of een softwareteam in Servië of India "
                    "in, dan kun je direct nul euro WBSO incalculeren voor dat externe team."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Concern- & Detacheringssignalen Direct Ontrafelen",
                    "subheading": "Herken constructies waar de WBSO ongemerkt klem loopt",
                    "items": [
                        {"label": "\"Personeel in B.V. B, werk in B.V. A\"", "value": "Check Vpb-eenheid!", "note": "Bij FE Vpb: beide apart aanvragen. Geen FE Vpb = knel bij uitleen", "tone": "warning"},
                        {"label": "\"Developers zitten in buitenlands kantoor\"", "value": "Buiten-EU = 0%", "note": "Alleen eigen NL-loonlijstmedewerkers die binnen de EU werken tellen", "tone": "danger"},
                        {"label": "\"Wij detacheren ingenieurs bij klant\"", "value": "Wie heeft regie?", "note": "Onder leiding klant = geen WBSO; alleen eigen georganiseerd S&O telt", "tone": "warning"},
                        {"label": "\"Meerdere B.V.'s op 1 project\"", "value": "Splits per B.V.!", "note": "CBb 2026: elke B.V. moet eigen uren/kosten aantonen in administratie", "tone": "primary"}
                    ],
                    "callout": "Let bij overnames binnen het jaar (fusie of activa-passivatransactie) ook direct op het tijdig doorgeven en opnieuw aanvragen!"
                }
            },
            {
                "title": "4. Rekenmodellen: Fiscale Eenheid vs. Externe Inhuur",
                "durationSec": 80,
                "citation": "Subvention Concerncalculaties",
                "spokenText": (
                    "Bekijk de financiële impact van de juiste concernopzet. In Casus A dienen binnen een fiscale eenheid "
                    "Vpb zowel de personeels-B.V. als de werk-B.V. keurig apart een WBSO-aanvraag in op hun eigen "
                    "loonheffingennummer. Samen pakken ze bijna zevenennegentigduizend euro; had alleen de werk-B.V. "
                    "aangevraagd, dan was vijfenzestigduizend euro direct verdampt! In Casus B zie je dat inhuur voor "
                    "tweehonderdduizend euro nul WBSO oplevert."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Concern- & Detacheringsmath in Euro's",
                    "subheading": "Waarom aanvragen op de juiste entiteit tienduizenden euro's beslist",
                    "items": [
                        {"label": "FE Vpb: Personeels-B.V. B (3.500 u × €45 + €24,8k)", "value": "€65.628 WBSO", "note": "36% over €182.300; aparte aanvraag op loonheffingsnummer B!", "tone": "success"},
                        {"label": "FE Vpb: Werk-B.V. A (1.500 u × €48 + €15k)", "value": "€31.320 WBSO", "note": "36% over €87.000 = €96.948 totaal concernvoordeel", "tone": "primary"},
                        {"label": "Extern bureau €120k + Detacheerder €80k", "value": "€0 WBSO", "note": "Uitbesteding en detachering onder klantregie uitgesloten", "tone": "danger"},
                        {"label": "Alternatief: 2 seniors op eigen loonlijst (€120k)", "value": "+€43.200 WBSO", "note": "36% extra korting maakt vast in dienst nemen netto veel voordeliger", "tone": "success"}
                    ],
                    "callout": "Bereken bij langdurige inhuur voor klanten altijd de 'netto WBSO-gecorrigeerde loonkosten': vast personeel is daardoor vaak 30% goedkoper!"
                }
            },
            {
                "title": "5. Drie Klassieke Concern- & Detacheringsvalkuilen",
                "durationSec": 75,
                "citation": "RVO Controles Concerns & CBb ECLI:NL:CBB:2026:390",
                "spokenText": (
                    "Deze drie fouten gaan binnen groepen het vaakst mis. Nummer één: alleen de werkmaatschappij aanvragen "
                    "terwijl de developers op de personeels-B.V. staan. Nummer twee: denken dat een detacheerder die op "
                    "uurtarief onder aansturing van de klant werkt WBSO kan krijgen — dat strandt op de eis van 'zelf "
                    "systematisch organiseren'. En nummer drie: alle B.V.-uren op één hoop gooien zonder herleidbaarheid per B.V."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Valkuilen bij Concerns & Detachering",
                    "subheading": "Juridische struikelblokken die bij RVO-controle direct tot correctie leiden",
                    "items": [
                        {"label": "#1 Verkeerde entiteit vraagt aan", "value": "0% verrekening", "note": "Werk-B.V. krijgt geen loonheffingskorting over loonlijst personeels-B.V.", "tone": "danger"},
                        {"label": "#2 Detachering zonder eigen regie", "value": "Afwijzing / Correctie", "note": "Alleen als uitlener S&O zélf systematisch organiseert (tenzij FE Vpb)", "tone": "danger"},
                        {"label": "#3 Onherleidbare concern-admin", "value": "CBb-risico (nul)", "note": "Zonder splitsing per B.V. is ook bij FE Vpb een correctie onvermijdelijk", "tone": "warning"}
                    ],
                    "callout": "Let ook op de btw-eenheid: ondernemers verwarren een fiscale eenheid btw vaak met een fiscale eenheid Vpb — check altijd de Vpb-beschikking!"
                }
            },
            {
                "title": "6. Adviesworkflow: Waterdichte Concern- & Inleenarchitectuur",
                "durationSec": 75,
                "citation": "Subvention Concern-Protocol WBSO",
                "spokenText": (
                    "Werk bij concerns daarom altijd met deze vierstappen-checklist. Vraag als eerste het loonheffingsschema "
                    "en de formele fiscale-eenheidsbeschikking Vpb op. Dien bij fiscale eenheden voor élke betrokken "
                    "inhoudingsplichtige apart in, maar koppel de administratie netjes per B.V.-kolom. Schrap buiten de "
                    "fiscale eenheid alle gewone detachering, ZZP-inhuur en werk buiten de EU. En stem tenslotte de "
                    "schijfruimte af met de Innovatiebox-nexus."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Concern- & Inleenprotocol",
                    "subheading": "Zekerheid over entiteiten, schijven, loonlijsten en EU-territorialiteit",
                    "items": [
                        {"label": "Stap 1: Loonlijst & FE Vpb", "value": "Check beschikkingen", "note": "Verifieer exacte loonheffingennummers en Vpb-eenheid", "tone": "primary"},
                        {"label": "Stap 2: Per B.V. Indienen", "value": "Eigen schijf €391.020", "note": "Laat elke uitlenende/uitvoerende B.V. eigen WBSO aanvragen", "tone": "success"},
                        {"label": "Stap 3: Regie- & EU-Filter", "value": "Geen inhuur / non-EU", "note": "Sluit ZZP'ers, klant-gestuurde detachering en werk buiten EU uit", "tone": "warning"},
                        {"label": "Stap 4: B.V.-Kolom in Admin", "value": "Nexus & Auditproof", "note": "Houd uren/K&U per B.V. herleidbaar en optimaliseer nexus-breuk", "tone": "neutral"}
                    ],
                    "callout": "Vergeet bij oprichting of overname van een dochter-B.V. nooit de 5-jaarshistorie op een mogelijke doorstart-starterstoets te checken!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Binnen een fiscale eenheid voor de vennootschapsbelasting (Vpb) leent Personeels-B.V. B ontwikkelaars uit aan Werk-B.V. A (die zelf ook één projectleider heeft). Hoe moet de WBSO worden aangevraagd?",
                "options": [
                    "Alleen Werk-B.V. A vraagt voor iedereen aan",
                    "Zowel Personeels-B.V. B als Werk-B.V. A moeten elk een eigen WBSO-aanvraag indienen voor hun eigen loonlijstpersoneel, waarbij B geacht wordt het S&O bij A zelf te verrichten",
                    "De moederholding vraagt één geconsolideerde WBSO aan namens de hele fiscale eenheid",
                    "Geen van beide kan WBSO krijgen bij personeelsuitleen"
                ],
                "correct": 1,
                "explanation": "Binnen een fiscale eenheid Vpb moet iedere B.V. waar werknemers op de loonlijst staan zelf WBSO aanvragen; de uitlener (B) wordt door de fiscale-eenheidsuitzondering geacht het S&O bij inlener A zelf te verrichten.",
                "citation": "Handleiding WBSO 2026 (Fiscale eenheid)"
            },
            {
                "question": "Geldt het hierboven genoemde voordeel van de 'fiscale eenheid' óók als twee B.V.'s alleen een fiscale eenheid voor de btw vormen (en niet voor de Vpb)?",
                "options": [
                    "Ja, btw-eenheid en Vpb-eenheid zijn voor de WBSO gelijk",
                    "Nee, de uitzondering voor in-/uitlenen, gedeelde administratie en onderlinge K&U geldt uitsluitend voor een fiscale eenheid voor de vennootschapsbelasting (Vpb)",
                    "Ja, mits beide B.V.'s dezelfde directeur hebben",
                    "Alleen bij starters"
                ],
                "correct": 1,
                "explanation": "De WVA verwijst expliciet naar de fiscale eenheid voor de vennootschapsbelasting (Wet Vpb 1969), niet naar de omzetbelasting (btw).",
                "citation": "Handleiding WBSO 2026 (Fiscale eenheid)"
            },
            {
                "question": "Een detacheringsbureau zet eigen ingenieurs op uurtarief in binnen het R&D-project van een externe opdrachtgever, onder leiding en toezicht van die opdrachtgever. Wie mag hiervoor WBSO aanvragen?",
                "options": [
                    "De opdrachtgever, want hij betaalt de factuur",
                    "Het detacheringsbureau, want zij staan op de loonlijst",
                    "Geen van beiden: de opdrachtgever draagt geen loonheffing af over hen, en het detacheringsbureau organiseert het S&O-werk niet zelf systematisch onder eigen verantwoordelijkheid",
                    "Allebei voor 50%"
                ],
                "correct": 2,
                "explanation": "Buiten een fiscale eenheid Vpb kwalificeert uitlenen alleen als de uitlener het S&O ook zélf systematisch organiseert in die onderneming; bij reguliere detachering onder klantregie vervalt de WBSO voor beide partijen.",
                "citation": "Handleiding WBSO 2026 §1.2 & §1.6"
            },
            {
                "question": "Hoe zit het met een eigen Nederlandse werknemer (op de NL-loonlijst) die gedurende 6 maanden vanuit huis in de Verenigde Staten of India voor de B.V. programmeert?",
                "options": [
                    "Alle uren tellen gewoon mee zolang er Nederlandse loonheffing wordt ingehouden",
                    "Die uren tellen niet mee voor de WBSO, omdat het S&O-werk binnen de Europese Unie (EU) moet worden uitgevoerd",
                    "Alleen de helft van de uren telt mee",
                    "Buiten de EU telt alleen mee in de 2e schijf"
                ],
                "correct": 1,
                "explanation": "Wettelijke voorwaarde voor de WBSO is dat het S&O-werk door het eigen personeel binnen de Europese Unie (EU) wordt uitgevoerd.",
                "citation": "Art. 1 WVA; CBS/RVO WBSO-kader"
            },
            {
                "question": "Mag een concern met één fiscale eenheid Vpb die gebruik maakt van één gezamenlijke S&O-administratie volstaan met één totaalstaat zonder splitsing per B.V.?",
                "options": [
                    "Ja, in een fiscale eenheid hoeft niemand te zien bij welke B.V. welke uren horen",
                    "Nee, ook in één gedeelde administratie binnen een fiscale eenheid Vpb moeten de S&O-uren en eventuele K&U duidelijk per individuele B.V. en per project herleidbaar zijn",
                    "Alleen als de jaaromzet onder €10 mln blijft",
                    "Alleen als het forfait gekozen is"
                ],
                "correct": 1,
                "explanation": "Hoewel binnen een fiscale eenheid Vpb één gezamenlijke S&O-administratie is toegestaan, eisen RVO en de bestuursrechter (CBb) dat alle uren en K&U per afzonderlijke onderneming en per project herleidbaar blijven.",
                "citation": "Handleiding WBSO 2026; ECLI:NL:CBB:2026:390"
            },
            {
                "question": "Een Nederlandse werk-B.V. besteedt €150.000 aan een universiteit en €90.000 aan een gespecialiseerd ZZP-bureau om technische tests en code te leveren. Wat mag de werk-B.V. hiervan als werkelijke K&U in de WBSO opvoeren?",
                "options": [
                    "€240.000 (100% van alle uitbestedingen)",
                    "€150.000 (alleen het universitaire onderzoek)",
                    "€0: kosten van uitbesteed onderzoek en ingehuurde arbeid komen volledig niet in aanmerking voor WBSO",
                    "€10 per ingehuurd uur"
                ],
                "correct": 2,
                "explanation": "WBSO is strikt voor eigen S&O-werk: kosten van uitbesteed onderzoek aan kennisinstellingen of derden én ingehuurde arbeid/ZZP'ers zijn volledig uitgesloten van zowel uren als K&U.",
                "citation": "Handleiding WBSO 2026 §1.6"
            }
        ],
        "onePager": [
            {"title": "Loonheffingennummer Leidend", "body": "Elke inhoudingsplichtige B.V. vraagt eigen WBSO aan en heeft een eigen 1e schijfgrens (€391.020 in 2026)."},
            {"title": "Fiscale Eenheid Vpb", "body": "Personeels-B.V. én werk-B.V. moeten elk zelf aanvragen; uitlener wordt dan geacht het S&O zelf te verrichten."},
            {"title": "Let op: Geen btw-eenheid!", "body": "De fiscale-eenheidsfaciliteit geldt alleen voor een fiscale eenheid Vpb, niet voor een btw-eenheid."},
            {"title": "Administratie Binnen FE", "body": "1 gezamenlijke administratie mag, mits uren en K&U per afzonderlijke B.V. en per project herleidbaar zijn."},
            {"title": "Detachering & Opdracht-R&D", "body": "Buiten FE Vpb alleen WBSO als uitlener S&O zélf systematisch organiseert; reguliere detachering = 0%."},
            {"title": "Uitbesteed R&D = 0%", "body": "Facturen van universiteiten, ingenieursbureaus en ZZP'ers zijn uitgesloten als S&O-uren én K&U."},
            {"title": "EU-Territorialiteit", "body": "S&O-werk moet binnen de Europese Unie (EU) worden verricht door werknemers op Nederlandse loonlijst."},
            {"title": "Eigen Personeel vs. Inhuur", "body": "Vaste R&D-werknemers in loondienst geven 36–50% WBSO + helpen de Innovatiebox nexus-breuk hoog te houden."}
        ]
    },
    {
        "id": 65,
        "code": "Module 65",
        "scheme": "WBSO",
        "track": "Innovatiebox, Concerns & Samenloop",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Verplichte aanvraag VOORAF",
        "title": "Stapelen van WBSO met MIT R&D, DEI+, Horizon Europe & Regionale Subsidies (AGVV)",
        "durationSec": 465,
        "durationLabel": "7:45",
        "estManualReadMin": 65,
        "teams": ["Alle teams", "IT", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO.nl/wbso; EU Staatssteunrecht (art. 107 VWEU & AGVV art. 25); Horizon Europe AGA",
        "legalBasis": "Art. 107 lid 1 VWEU (geen staatssteun); AGVV (EU 651/2014) art. 8 & 25; Regeling nationale EZK- en LNV-subsidies",
        "context": {
            "policyWhy": (
                "De WBSO is juridisch gezien een generieke fiscale maatregel en vormt daardoor géén Europese staatssteun in de "
                "zin van artikel 107 VWEU. Dat maakt de WBSO een unieke financiële fundering: je mag hem meestal combineren "
                "met cash-subsidies zoals MIT R&D, DEI+, provinciale EFRO-regelingen of Horizon Europe — mits je per "
                "subsidie nauwkeurig let op eventuele aftrekregels om verboden dubbele financiering (>100%) te voorkomen."
            ),
            "clientSignals": [
                "\"We krijgen 35% MIT R&D-subsidie op ons nieuwe project; mogen we op diezelfde uren ook WBSO aanvragen of overschrijden we het AGVV-plafond?\" → Stapelen is toegestaan! Omdat WBSO een generieke regeling is (géén staatssteun), telt zij niet mee in het maximale AGVV-steunpercentage van MIT R&D.",
                "\"We vragen een regionale EFRO- of OP-subsidie aan; moeten we ons WBSO-voordeel van de projectbegroting aftrekken?\" → Check het exacte openstellingsbesluit! Waar landelijke MIT/DEI+ WBSO meestal ongekort toestaan op het vaste uurtarief, schrijven sommige regionale EFRO-programma's of Europese fondsen een aftrek van WBSO voor om dubbele dekking van loonkosten uit te sluiten.",
                "\"Ons DeepTech-project heeft een Horizon Europe RIA-subsidie met 100% vergoeding + 25% overhead gekregen; kan daar nog WBSO bovenop?\" → Pas uiterst goed op! In Horizon Europe mag je alleen werkelijk gemaakte personeelskosten declareren; als de WBSO diezelfde uren direct verlaagt, moet je ofwel WBSO buiten dat werkpakket houden of het geoormerkte WBSO-voordeel op de Horizon-loonkosten in mindering brengen.",
                "\"We doen mee aan een MIT Haalbaarheidsproject (40% tot €20.000): overlapt dat met WBSO?\" → Vaak complementair! MIT Haalbaarheid vergoedt vooral markt-/haalbaarheidsstudie (geen S&O) en eventueel beperkt experimenteel voorwerk; pas alleen bij dat kleine technische testje op voor overlap!",
                "\"We hebben bij DEI+ een grote circulaire pilot van €1,5 miljoen en tevens WBSO-uren; telt ons WBSO-voordeel als eigen cofinanciering?\" → Ja, fiscaal! De niet-gesubsidieerde projectkosten (eigen bijdrage) mag het bedrijf met WBSO-cash verlichten zonder het AGVV-maximum van DEI+ te breken (tenzij de specifieke DEI+-beschikking anders voorschrijft).",
                "\"Mogen we WBSO werkelijke K&U voor een demo-machine combineren met EIA of MIA op dezelfde machine?\" → Keihard verboden (Module 57)! Maar je mag de interne WBSO-loonkosten voor het ontwerp/testen vaak wél combineren naast EIA op de losse gekochte componenten als er geen dubbeling op hetzelfde middel is."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Krachtige Stapeling: WBSO + MIT R&D-Samenwerking",
                    "title": "MKB-consortium benut 35% MIT R&D plus 36% WBSO op dezelfde interne R&D-uren",
                    "sector": "Industrie / Machinebouw (MKB-partner in MIT R&D)",
                    "investment": "Eigen projectbegroting binnen MIT R&D: €400.000 (waarvan 4.600 interne S&O-uren à €60 standaard MIT-tarief = €276.000 + €124.000 materialen/derden). WBSO: 4.600 u × €45 t-2 uurloon + €29.200 forfait = €236.200 grondslag",
                    "calculation": "MIT R&D (35% × €400.000) = €140.000 cash + WBSO (36% × €236.200) = €85.032 loonheffingskorting (WBSO = geen staatssteun onder AGVV!)",
                    "outcome": "€225.032 totale publieke projectsteun (~56,3% dekking) in één jaar, volledig rechtmatig gestapeld."
                },
                {
                    "label": "Casus B — Horizon Europe (100% + 25%) & Anti-Dubbelfinanciering",
                    "title": "Scheiden of verrekenen van WBSO bij 100%-vergoede Horizon Europe personeelskosten",
                    "sector": "IT / DeepTech Scale-up (Horizon Europe RIA-beneficiary)",
                    "investment": "€300.000 werkelijke personeelskosten voor een Horizon-werkpakket (100% directe vergoeding + 25% flat-rate indirect = €375.000 Horizon-grant). Geoormerkte WBSO over deze uren zou €58.000 bedragen",
                    "calculation": "Optie 1: €58.000 WBSO-uren buiten laten op Horizon-WP → €375.000 Horizon behouden (125%). Optie 2: beide claimen dwingt tot netto-aftrek van WBSO op Horizon-personeel → (€242k × 1,25 = €302,5k Horizon + €58k WBSO = €360,5k totaal!)",
                    "outcome": "In 100%-EU-calls levert WBSO weglaten (Optie 1: €375.000) dankzij de 25% indirecte opslag zelfs €14.500 méér op én nul auditrisico!"
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Horizon Europe-uren én WBSO-voordeel tegelijk ongekort declareren",
                    "risk": "De Europese Commissie ziet specifieke R&D-loonheffingskorting op gedeclareerde projecturen bij een 100%-RIA als niet-gemaakte kosten (overfinanciering >100%) en vordert bij EC-audit terug met sancties.",
                    "recovery": "Reken altijd door of de 25%-indirecte opslag in Horizon Europe niet betekent dat WBSO achterwege laten (of beperken tot niet-Horizon projecten) netto voordeliger en 100% veilig is."
                },
                {
                    "rank": "#2",
                    "title": "Regionale EFRO- / Provinciale regels verwarren met landelijke MIT-regels",
                    "risk": "Waar landelijke RVO-regelingen zoals MIT R&D WBSO vrijwel altijd toestaan als geen-staatssteun, vereisen sommige provinciale/EFRO-subsidies dat ontvangen WBSO in mindering komt op de projectkosten.",
                    "recovery": "Lees altijd artikel voor artikel de cumulatie- en kostenbepaling in het exacte openstellingsbesluit vóórdat je in de subsidiebegroting met een WBSO-stapel rekent."
                },
                {
                    "rank": "#3",
                    "title": "WBSO verwarren met stimulerend effect ('aanvraag ná start project')",
                    "risk": "Een MIT- of DEI+-project start soms per 1 april na indiening, maar de ondernemer vergeet de WBSO vóór 31 maart apart in te dienen — waardoor alleen de cash-subsidie loopt en de WBSO vervalt.",
                    "recovery": "Synchroniseer in het advieskantoor elke MIT-, DEI+- of EFRO-indiening met een directe WBSO-deadlinetaak vóór de maandgrens!"
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. WBSO als basislaag vóór elke subsidiecheck", "detail": "Borg dat eigen R&D-uren tijdig vóór startdatum (maandgrens) in de WBSO zitten als generieke steun zonder AGVV-plafonddruk."},
                {"step": "2. Staatssteun- & AGVV-toets (MIT / DEI+ / Regionaal)", "detail": "Check het specifieke reglement op anti-cumulatiebepalingen: tel AGVV-cashsubsidies samen, maar houd WBSO apart als generieke maatregel (tenzij lokaal aftrekplichtig)."},
                {"step": "3. Horizon Europe / EU-Grant rekencheck (100% + 25%)", "detail": "Vergelijk bij EU-directe calls (EIC / Horizon) altijd het netto-effect mét vs. zonder WBSO vanwege de 25% indirect-cost multiplier en anti-dubbelfinanciering."},
                {"step": "4. Gescheiden uren- en kostenadministratie per regeling", "detail": "Label urencodes in het tijdregistratiesysteem zodat zowel RVO (WBSO/MIT) als EC-auditors exact zien welke uren waar verantwoord worden."}
            ],
            "nlBestPractice": (
                "Bouw voor elke R&D-klant een 'Subsidie-Stapelmatrix' op één A4: zet WBSO (fiscale basis) op rij 1, "
                "MIT/DEI+ (AGVV cash) op rij 2, en check op rij 3 of EIA/MIA ergens een bedrijfsmiddel raakt — zo voorkom "
                "je onbedoelde uitsluitingen én maximale kasverliezen."
            ),
            "stackingLinks": [
                {"label": "Check exacte regels MIT R&D-samenwerking (35% tot €350k)", "relation": "Combineren", "targetModuleId": 105},
                {"label": "Bekijk praktijkdossier stapelen WBSO + MIT R&D", "relation": "Combineren", "targetModuleId": 113},
                {"label": "Check DEI+ pilots & demonstraties (25–80% steun)", "relation": "Combineren", "targetModuleId": 81}
            ]
        },
        "scenes": [
            {
                "title": "1. Waarom de WBSO als 'Geen Staatssteun' de Perfecte Basislaag Is",
                "durationSec": 75,
                "citation": "Art. 107 lid 1 VWEU; AGVV (EU 651/2014)",
                "spokenText": (
                    "Welkom bij Module 65 over het slim stapelen van de WBSO met nationale en Europese cash-subsidies. "
                    "De juridische superkracht van de WBSO schuilt in het Europese staatssteunrecht: omdat de WBSO voor "
                    "alle ondernemers in Nederland gelijk geldt en niet selectief is, vormt ze onder artikel 107 van het "
                    "Werkingsverdrag géén staatssteun. Daarom eet WBSO nooit de steunruimte op binnen AGVV-regelingen zoals "
                    "MIT of DEI-plus!"
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "WBSO & Europese Staatssteunregels (AGVV)",
                    "subheading": "Waarom WBSO en directe subsidies elkaar meestal versterken",
                    "items": [
                        {"label": "WBSO-status EU", "value": "Geen staatssteun", "note": "Generieke fiscale maatregel; telt niet mee voor AGVV-plafonds", "tone": "success"},
                        {"label": "MIT R&D / Haalbaarheid", "value": "Goed te stapelen", "note": "35–40% AGVV-steun bovenop WBSO op eigen R&D-uren (Module 113)", "tone": "primary"},
                        {"label": "DEI+ (25–80% steun)", "value": "Complementair", "note": "WBSO verlaagt de eigen bijdrage van interne ontwikkeluren", "tone": "primary"},
                        {"label": "Horizon Europe (100%+25%)", "value": "Pas op dubbeling!", "note": "Anti-dubbelfinanciering: netto-aftrek vs. 25% indirecte opslag", "tone": "warning"}
                    ],
                    "callout": "Let op: 'geen staatssteun' betekent niet dat je boven 100% van de werkelijke kosten mag uitkomen als een subsidieregeling aftrek eist!"
                }
            },
            {
                "title": "2. De Regels per Regeling: MIT, DEI+, EFRO & Horizon Europe",
                "durationSec": 85,
                "citation": "RVO Stapelingsregels MIT/DEI+; Horizon Europe AGA",
                "spokenText": (
                    "Laten we de vier belangrijkste combinaties precies uit elkaar houden. Bij de landelijke MIT Haalbaarheid, "
                    "MIT R&D en DEI-plus mag je de WBSO op je eigen uren in de regel vrij stapelen, zolang een kostenpost "
                    "niet twee keer via verschillende fiscale investeringsregelingen zoals EIA of MIA loopt. Bij provinciale "
                    "EFRO-subsidies hangt het af van de verordening. En bij Horizon Europe geldt het verbod op dubbele "
                    "financiering bij werkelijke personeelskosten."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Stapelmatrix: WBSO + Vier Grote Subsidieprogramma's",
                    "subheading": "Exact onderscheid tussen nationale AGVV-ruimte, EFRO en EU-directe calls",
                    "items": [
                        {"label": "WBSO + MIT R&D (35%)", "value": "Vrij stapelbaar", "note": "AGVV art. 25 ziet WBSO niet als staatssteun; dekt >50% kosten", "tone": "success"},
                        {"label": "WBSO + DEI+ (25–80%)", "value": "Sterke combi", "note": "WBSO voor uren, DEI+ voor dure pilotapparatuur & testoperaties", "tone": "success"},
                        {"label": "WBSO + EFRO / Provincie", "value": "Check tekst!", "note": "Sommige regionale regelingen trekken WBSO af van loonkosten", "tone": "warning"},
                        {"label": "WBSO + Horizon Europe", "value": "Geen 100%+ dekking", "note": "Alleen netto gedragen loonkosten (100% + 25% flat-rate multiplier!)", "tone": "danger"}
                    ],
                    "callout": "Check altijd óók de omgekeerde timing: een WBSO-aanvraag moet vóór startdatum van het MIT- of DEI+-project binnen zijn!"
                }
            },
            {
                "title": "3. Klantsignalen: Kansen Benutten & Dubbelfinanciering Vermijden",
                "durationSec": 75,
                "citation": "Subvention Cross-Scheme Adviespraktijk",
                "spokenText": (
                    "In gesprekken met bedrijven die al subsidie hebben hoor je vaak aannames. Een mkb'er met MIT R&D "
                    "denkt ten onrechte dat hij geen WBSO meer mag aanvragen vanwege staatssteun: daar pak je meteen "
                    "tienduizenden euro's extra op! Andersom wil een universitaire spin-off in een Horizon Europe-project "
                    "alles dubbel claimen: dan grijp je juist in vóórdat een Europese accountant de zaak afkeurt."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Signalen voor Stapeling vs. Anti-Dubbelfinanciering",
                    "subheading": "Direct zien waar extra subsidie ligt en waar een EU-auditloep dreigt",
                    "items": [
                        {"label": "\"We hebben al MIT R&D gekregen\"", "value": "Pak óók WBSO!", "note": "MIT R&D en WBSO vullen elkaar optimaal aan (vóór maandgrens)", "tone": "success"},
                        {"label": "\"We zitten in Horizon Europe RIA\"", "value": "Rekensom maken!", "note": "Check 25% indirect-multiplier vs. WBSO op diezelfde uren", "tone": "warning"},
                        {"label": "\"Provinciale EFRO-subsidie aanvragen\"", "value": "Lees besluit goed", "note": "Sommige regio's eisen WBSO-aftrek op de subsidiabele loonkosten", "tone": "primary"},
                        {"label": "\"MIT Haalbaarheid = €20k marktstudie\"", "value": "Complementair", "note": "MIT dekt studie (geen S&O); WBSO start zodra code/bouw start", "tone": "neutral"}
                    ],
                    "callout": "Vergeet bij MIT R&D of DEI+ nooit de WBSO-projectcodes in te richten naast de subsidie-urenstaat voor 100% transparantie!"
                }
            },
            {
                "title": "4. Rekenmodellen: WBSO + MIT R&D vs. Horizon Europe Paradox",
                "durationSec": 85,
                "citation": "Subvention Stapelingsberekeningen; Horizon Europe AGA",
                "spokenText": (
                    "Bekijk deze twee verbluffende berekeningen. In Casus A combineert een MKB-machinebouwer vierhonderdduizend "
                    "euro MIT R&D — goed voor honderdveertigduizend euro cash — met WBSO over zijn interne uren ter waarde van "
                    "vijfentachtigduizend euro: samen ruim tweehonderdvijfentwintigduizend euro publiek voordeel, oftewel "
                    "zesenvijftig procent projectdekking! In Casus B laat de Horizon Europe-paradox zien dat door de "
                    "vijfentwintig procent overheadopslag WBSO weglaten op een honderdprocents-call zelfs veertienduizend "
                    "vijfhonderd euro méér oplevert!"
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Stapel-Math: MIT R&D Winst vs. Horizon Europe Paradox",
                    "subheading": "Waarom WBSO + MIT R&D maximaliseert, terwijl Horizon 100%+25% anders rekent",
                    "items": [
                        {"label": "Casus A: MIT R&D (35% × €400k begroting)", "value": "€140.000 cash", "note": "Onder art. 25 AGVV (experimentele ontwikkeling + samenwerking)", "tone": "primary"},
                        {"label": "Casus A: WBSO op 4.600 interne uren (36%)", "value": "+€85.032 loonheffing", "note": "Totaal €225.032 (= 56,3% dekking) volledig rechtmatig!", "tone": "success"},
                        {"label": "Casus B: Horizon (€300k loon × 125% = €375k)", "value": "€375.000 zonder WBSO", "note": "Elke €100 netto loon levert in Horizon €125 (incl. 25% overhead)!", "tone": "primary"},
                        {"label": "Casus B: Met €58k WBSO-aftrek (€242k × 1,25 + €58k)", "value": "€360.500 totaal", "note": "-€14.500 minder door verlies van 25% indirect op het WBSO-deel!", "tone": "warning"}
                    ],
                    "callout": "Let op: bij EU-calls met 70% vergoeding (Innovation Action) of op niet-Horizon uren werkt de som juist weer anders; reken dus altijd per WP!"
                }
            },
            {
                "title": "5. Drie Klassieke Stapelingsvalkuilen",
                "durationSec": 70,
                "citation": "RVO & Europese Auditpraktijk",
                "spokenText": (
                    "Welke drie fouten maken adviseurs bij het stapelen? Nummer één: een Horizon Europe-beneficiary "
                    "gewoon ongekort WBSO én honderd procent EU-personeelskosten laten claimen zonder rekening te houden "
                    "met het verbod op dubbele financiering. Nummer twee: regionale EFRO-eisen verwarren met de soepelere "
                    "landelijke MIT-regels. En nummer drie: de MIT-aanvraag keurig indienen maar vergeten om de WBSO vóór "
                    "de eerste werkdag aan te vragen."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Stapelingsvalkuilen met WBSO",
                    "subheading": "Waar landelijke en Europese regels elkaar in de weg kunnen zitten",
                    "items": [
                        {"label": "#1 Dubbelclaim in Horizon 100%", "value": "EC-terugvordering", "note": "Verlies 25%-multiplier + auditcorrectie op niet-gedragen loon", "tone": "danger"},
                        {"label": "#2 Regionale EFRO-aftrek missen", "value": "Korting op vaststelling", "note": "Lees altijd het specifieke provinciale/EFRO-openstellingsbesluit", "tone": "warning"},
                        {"label": "#3 WBSO-start vergeten bij MIT", "value": "Gemiste helft steun", "note": "Start MIT-project pas ná ingangsdatum van de WBSO-beschikking", "tone": "danger"}
                    ],
                    "callout": "Zet bij samenwerking tussen een MKB'er en een kennisinstelling: de kennisinstelling mag géén WBSO, wel MIT/DEI+/Horizon!"
                }
            },
            {
                "title": "6. Adviesworkflow: Subsidie-Stapelmatrix per Klantproject",
                "durationSec": 75,
                "citation": "Subvention Geïntegreerde Subsidiestrategie",
                "spokenText": (
                    "Pas bij elk groter innovatieproject deze vierstappen-stapelmatrix toe. Zet altijd WBSO als basislaag "
                    "klaar vóórdat het werk start. Toets bij MIT, DEI+ of regionale regelingen direct de staatssteun- en "
                    "anti-cumulatieregels. Reken bij Horizon Europe het netto-effect per werkpakket door inclusief de "
                    "vijfentwintig procent overheadopslag. En houd via gescheiden urencodes elke subsidie-auditor tevreden."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Stapelingsprotocol rondom WBSO",
                    "subheading": "Maximale publieke cofinanciering met nul risico op dubbelfinanciering",
                    "items": [
                        {"label": "Stap 1: WBSO-Basis (Vooraf)", "value": "Maandgrens halen", "note": "Zeker interne S&O-uren als geen-staatssteun vóór start project", "tone": "primary"},
                        {"label": "Stap 2: MIT / DEI+ / EFRO", "value": "AGVV & Tekstcheck", "note": "Combineer MIT R&D (Module 105/113) & DEI+ (81); check EFRO-aftrek", "tone": "success"},
                        {"label": "Stap 3: Horizon-Rekening", "value": "125%-paradox toetsen", "note": "Bereken per WP of WBSO meedraait of beter buiten WP blijft", "tone": "warning"},
                        {"label": "Stap 4: Gescheiden Codes", "value": "1-op-1 Urenmapping", "note": "Bied RVO én EU-auditors glasheldere scheiding zonder dubbeling", "tone": "neutral"}
                    ],
                    "callout": "Bekijk voor uitgewerkte praktijkcases ook Module 113 ('WBSO + MIT R&D stapelen') in het samenloop-track!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Waarom telt een WBSO-beschikking niet mee voor de maximale staatssteunintensiteit (bijv. 25–60% onder AGVV art. 25) binnen een MIT R&D- of DEI+-project?",
                "options": [
                    "Omdat de WBSO lager is dan €200.000 de-minimissteun",
                    "Omdat de WBSO een generieke fiscale maatregel is voor alle sectoren en daarmee juridisch geen staatssteun vormt in de zin van artikel 107 lid 1 VWEU",
                    "Omdat RVO geen gegevens uitwisselt met Brussel",
                    "Alleen voor starters geldt dat WBSO geen staatssteun is"
                ],
                "correct": 1,
                "explanation": "Omdat WBSO generiek openstaat voor alle ondernemingen die S&O verrichten en niet selectief is, is het geen staatssteun (art. 107 VWEU) en telt zij niet mee in het AGVV-steunplafond.",
                "citation": "Art. 107 lid 1 VWEU; RVO Staatssteun & WBSO"
            },
            {
                "question": "Een MKB-bedrijf ontwikkelt samen met een partner onder MIT R&D-samenwerking (35% cash) en gebruikt WBSO voor zijn eigen S&O-uren. Wat is de juiste combinatie-aanpak?",
                "options": [
                    "Kiezen tussen MIT R&D of WBSO omdat beide over loonkosten gaan",
                    "Dezelfde eigen S&O-uren mogen in Nederland in principe met beide regelingen worden ondersteund, mits de WBSO tijdig vóór aanvang is aangevraagd",
                    "WBSO mag alleen op de materialen worden geclaimd",
                    "MIT R&D wordt verlaagd met 50% als je WBSO hebt"
                ],
                "correct": 1,
                "explanation": "WBSO (fiscale basis) en MIT R&D-samenwerking (35% tender onder AGVV) vormen dé klassieke Nederlandse stapelcombinatie voor MKB-R&D-consortia.",
                "citation": "RVO.nl/mit; Subvention Stapelingsmatrix"
            },
            {
                "question": "Waarom kan het voor een deelnemer aan een Horizon Europe Research & Innovation Action (RIA: 100% directe kosten + 25% flat-rate indirect) soms nadelig zijn om WBSO toe te passen op diezelfde uren?",
                "options": [
                    "Omdat Horizon Europe bedrijven met WBSO verbiedt om mee te doen",
                    "Omdat geoormerkte loonheffingskorting als niet-gemaakte kosten van de declarabele Horizon-personeelskosten moet worden afgetrokken, waardoor je ook de 25% indirecte opslag daarover misloopt (€1,25 EU-steun vs. €1,00 WBSO)",
                    "Omdat WBSO 50% terugbetaalt aan Brussel",
                    "Omdat de WBSO in Horizon Europe alleen geldt voor universiteiten"
                ],
                "correct": 1,
                "explanation": "In Horizon Europe (100% + 25% flat-rate = 125% effectief) levert elke €100 declarabel nettoloon €125 EU-subsidie op; korting door geoormerkte WBSO verlaagt de declarabele basis en kost zo 25% indirecte dekking.",
                "citation": "Horizon Europe Annotated Grant Agreement (AGA); RVO"
            },
            {
                "question": "Waar moet je specifiek op letten bij het combineren van WBSO met regionale EFRO- of provinciale innovatiesubsidies?",
                "options": [
                    "Provinciale subsidies mogen nooit samen met WBSO",
                    "Controleer het specifieke openstellingsbesluit, omdat sommige regionale/EFRO-regelingen wél voorschrijven dat WBSO-voordeel op de subsidiabele loonkosten in mindering komt om overfinanciering te voorkomen",
                    "EFRO verhoogt automatisch de 1e WBSO-schijf naar 50%",
                    "Bij EFRO vervalt de 10-werkdagen urenplicht"
                ],
                "correct": 1,
                "explanation": "In tegenstelling tot landelijke MIT-regels hanteren sommige regionale EFRO-programma's expliciete anti-overfinancieringsregels waarbij WBSO-voordeel moet worden verrekend met de begroting.",
                "citation": "Leidraad Innovatie Samenwerking & EU Staatssteunrecht"
            },
            {
                "question": "Mogen universiteiten of publieke kennisinstellingen in een DEI+- of MIT-consortium net als bedrijven WBSO aanvragen voor hun projecturen?",
                "options": [
                    "Ja, tegen het starterstarief van 50%",
                    "Nee, publieke kennisinstellingen zijn uitgesloten van de WBSO (zij kunnen wel via andere regelingen of TKI-toeslag samenwerken)",
                    "Alleen voor TWO-projecten",
                    "Ja, mits de B.V.-penvoerder namens hen tekent"
                ],
                "correct": 1,
                "explanation": "Alleen ondernemingen (inhoudingsplichtigen/ondernemers) kunnen WBSO aanvragen; publieke kennisinstellingen en onderzoeksorganisaties zijn uitgesloten van de WBSO.",
                "citation": "Art. 1 WVA; Handleiding WBSO 2026"
            },
            {
                "question": "Een startup wil een MIT Haalbaarheidsstudie (40% tot €20.000) aanvragen én direct WBSO voor programmeeruren. Hoe verhoudt de scope van beide zich doorgaans?",
                "options": [
                    "Ze dekken 100% precies dezelfde marketingactiviteiten",
                    "MIT Haalbaarheid financiert o.a. literatuur-, octrooi- en markthaalbaarheidsonderzoek (geen S&O), terwijl WBSO start zodra het daadwerkelijke eigen technische ontwikkel- en experimentele codewerk begint",
                    "WBSO blokkeert de toegang tot MIT Haalbaarheid",
                    "MIT Haalbaarheid mag pas worden aangevraagd nadat de WBSO is afgerond"
                ],
                "correct": 1,
                "explanation": "Markt- en octrooionderzoek in MIT Haalbaarheid valt buiten WBSO, zodat beide regelingen qua fase en activiteit uitstekend op elkaar aansluiten.",
                "citation": "RVO.nl/mit; Subvention Stapelingsmatrix"
            }
        ],
        "onePager": [
            {"title": "WBSO = Geen Staatssteun", "body": "Generieke fiscale maatregel (art. 107 VWEU): telt niet mee in maximale AGVV-steunpercentages."},
            {"title": "WBSO + MIT R&D (35%)", "body": "Krachtigste MKB-combi: 35% cash-subsidie + 36–50% WBSO op dezelfde interne R&D-uren (~55%+ dekking)."},
            {"title": "WBSO + DEI+ (25–80%)", "body": "WBSO verlaagt interne S&O-loonkosten terwijl DEI+ grote circulaire of energie-pilots meefinanciert."},
            {"title": "Horizon Europe Paradox", "body": "Bij 100% + 25% flat-rate overhead kan WBSO aftrek op declarabele uren netto nadelig uitpakken: reken per WP!"},
            {"title": "EFRO & Regionale Checks", "body": "Lees altijd het specifieke provinciale/EFRO-besluit; sommige programma's verplichten WBSO-aftrek op loonkosten."},
            {"title": "MIT Haalbaarheid + WBSO", "body": "MIT Haalbaarheid dekt markt/octrooi-voorstudie; WBSO volgt naadloos zodra het echte technische werk start."},
            {"title": "EIA/MIA Uitsluiting", "body": "Bedrijfsmiddelen met EIA of MIA mogen niet in WBSO werkelijke K&U (wel WBSO-uren voor apart ontwerp/testen)."},
            {"title": "Kennisinstellingen = 0%", "body": "Universiteiten en publieke kennisinstellingen krijgen géén WBSO; alleen ondernemingen mogen WBSO aanvragen."}
        ]
    },
    {
        "id": 66,
        "code": "Module 66",
        "scheme": "WBSO",
        "track": "Innovatiebox, Concerns & Samenloop",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Verplichte aanvraag VOORAF",
        "title": "WBSO 2026 → 2027 Voorbereiding: Nieuwe Schijfgrens €401.187 & Meerjarenplanning",
        "durationSec": 450,
        "durationLabel": "7:30",
        "estManualReadMin": 64,
        "teams": ["Alle teams", "Secretariaat", "IT", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO.nl/wbso (Wijzigingen 2027); Handleiding WBSO 2027; Belastingplan 2027",
        "legalBasis": "Wet vermindering afdracht loonbelasting (WVA) & Belastingplan 2027 (aangenomen amendement 1e schijfgrens)",
        "context": {
            "policyWhy": (
                "Nu december 2026 is aangebroken, maken vooruitziende adviseurs de overstap van het lopende WBSO-jaar 2026 naar "
                "2027 en verder. Het Belastingplan 2027 brengt aanzienlijke pluspunten: een verhoogd budget (€1.959 mln), "
                "een verhoogde grens van de 1e schijf (€401.187 per amendement), een hoger forfaitair uurloon (€33 in plaats "
                "van €29), scherpere prototypelijnen, het vervallen van de farmacie-uitzondering én een forfaitaanscherping "
                "in de Innovatiebox (€100.000)."
            ),
            "clientSignals": [
                "\"We plannen onze WBSO-aanvraag voor 2027 in januari wel rustig in na de kerstvakantie\" → Direct corrigeren! Voor start op 1 januari 2027 móét de volledige of vormvrije aanvraag uiterlijk zondag 20 december 2026 (23:59 uur) binnen zijn!",
                "\"Hoeveel extra levert die nieuwe 2027-schijfgrens van €401.187 ons precies op?\" → Voor bedrijven boven de €401k grondslag verschuift €10.167 extra uit de 16% 2e schijf naar de 36% 1e schijf = +€2.033 (regulier) of zelfs +€3.457 (starters 50%) extra voordeel!",
                "\"We starten in 2027 voor het eerst met WBSO (of hadden in 2025 géén WBSO); welk uurloon krijgen we?\" → Goed nieuws! Het forfaitaire S&O-uurloon stijgt van €29 (2026) naar €33 (2027), wat €4/uur extra grondslag betekent over ieder S&O-uur.",
                "\"We zijn een farmaceutisch/klinisch onderzoeksbedrijf: blijven onze oude uitzonderingen uit de farmaciebrief in 2027 bestaan?\" → Belangrijke wetswijziging 2027: de bijzondere positie in het farmaciedomein ('vervallen farmaciebrief') verdwijnt per 2027; toets lopende klinische trajecten opnieuw aan het reguliere WBSO-kader!",
                "\"We hebben dit jaar in 2026 veel uren op de grens zitten: moeten we in 2027 nog steeds de BSN's opgeven?\" → Ja! De BSN's die je bij de 2026-realisatiemelding (uiterlijk 31 maart 2027) doorgeeft bepalen jouw werkelijke gemiddelde S&O-uurloon voor 2028!",
                "\"We willen in 2027 gebruikmaken van het MKB-Innovatiebox-forfait: verandert daar iets?\" → Ja, het Belastingplan 2027 stelt voor het maximale jaarforfait (25% van de winst, max. 3 jaar) per 1-1-2027 te verhogen van €25.000 naar €100.000!"
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Doorgroeiend Bedrijf: 2026 vs. 2027 Schijfgrens (€391.020 → €401.187)",
                    "title": "Rekeneffect van +€10.167 1e-schijfruimte bij €405.000 S&O-grondslag",
                    "sector": "Industrie / Mechatronica (regulier, t-2 uurloon historie)",
                    "investment": "Identieke jaargrondslag van €405.000 vergeleken tussen parameters 2026 en 2027 (36% 1e schijf / 16% 2e schijf)",
                    "calculation": "2026: (36% × €391.020 = €140.767) + (16% × €13.980 = €2.237) = €143.004 vs. 2027: (36% × €401.187 = €144.427) + (16% × €3.813 = €610) = €145.037",
                    "outcome": "+€2.033 direct extra WBSO-voordeel voor regulier (en +€3.457 extra voor een 50%-starter) door hogere 1e schijfgrens!"
                },
                {
                    "label": "Casus B — Eerstejaars Starter 2026 vs. 2027 Forfaitair Uurloon (€29 → €33)",
                    "title": "Stijging van forfaitair S&O-uurloon verhoogt startende tech-B.V. met €6.000 cash",
                    "sector": "IT / Robotics (startende B.V. 50%, zonder t-2 historie)",
                    "investment": "3.000 S&O-uren + €22.800 K&U-forfait: onder 2026-uurloon €29 (€109.800 grondslag) vs. 2027-uurloon €33 (€121.800 grondslag)",
                    "calculation": "2026: 50% × €109.800 = €54.900 vs. 2027: 50% × €121.800 = €60.900",
                    "outcome": "+€6.000 (+10,9%) extra WBSO-cash in jaar 1 en 2 dankzij stijging van het forfaitaire S&O-uurloon naar €33!"
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "De december-overgang 2026 → 2027 onderschatten (zondag 20 december 2026!)",
                    "risk": "Doordat 20 december 2026 op een zondag valt denken veel ondernemers dat maandag 21 december nog op tijd is; indienen op 21 december kost meteen heel januari 2027.",
                    "recovery": "Zet vóór 18 december 2026 alle 2027-aanvragen (inclusief lopende meerjarenprojecten met nieuwe 'Update project') definitief of vormvrij in Mijn RVO."
                },
                {
                    "rank": "#2",
                    "title": "Doorlopende farmacie- of prototypeprojecten ongezien overhevelen naar 2027",
                    "risk": "Per 2027 vervalt de bijzondere positie voor het farmaciedomein ('farmaciebrief') en gelden verduidelijkte eenvormige prototyperegels (§1.4.1 & §4.4 Handleiding 2027).",
                    "recovery": "Herbeoordeel alle farmacie-, medische en first-of-a-kind prototype-dossiers nu tegen Handleiding WBSO 2027 voordat je ze voor 1 januari indient."
                },
                {
                    "rank": "#3",
                    "title": "BSN-planning en salarisstrategie voor t+2 (2028/2029) vergeten",
                    "risk": "Wie bij een hoge loonsom in 2026 dure senior-engineers niet mee laat schrijven of hun BSN's niet koppelt, krijgt over twee jaar (2028) een onnodig laag gemiddeld S&O-uurloon.",
                    "recovery": "Lever bij de 2026-realisatiemelding (uiterlijk 31 maart 2027) volledig alle BSN's van werkelijke S&O-medewerkers aan en neem meerjaren-loongroei mee in de planning."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. 2027-Parametercheck & December-Sprint (≤20 dec 2026)", "detail": "Pas in offertes en prognoses de 2027-cijfers toe (€1.959 mln budget, €401.187 schijfgrens, €33 forfaitair uurloon) en dien vóór zondag 20 december 23:59 uur in."},
                {"step": "2. Specifieke 2027-wijzigingen toetsen", "detail": "Check klanten op de aangescherpte prototype-lijn (Handleiding 2027 §1.4.1/§4.4), het vervallen van de farmaciebrief en blijvend streng AI-kader."},
                {"step": "3. Dubbelspoor Q1 2027: Realisatie 2026 + Uurloon 2028", "detail": "Bereid in januari/februari de 2026-realisatiemelding (uiterlijk 31 maart 2027) voor én lever meteen alle S&O-BSN's voor het 2028-uurloon aan."},
                {"step": "4. Meerjarenplan WBSO + Innovatiebox (€100k forfait) + Subsidies", "detail": "Plan in Q1 2027 het hele jaar: 2027-vervolgaanvragen (max 4), MIT-openstelling april, DEI+ en eventueel benutten van het verruimde €100k Innovatiebox-forfait."}
            ],
            "nlBestPractice": (
                "Stuur uiterlijk 1 december ieder jaar een 'Jaarwisselings-Update WBSO' naar alle innovatieve klanten met een "
                "1-op-1 vergelijking van het nieuwe schijfplafond, de keuzemomenten voor werkelijke K&U in het nieuwe jaar en "
                "een harde uitvraag voor 20 december én 31 maart."
            ),
            "stackingLinks": [
                {"label": "Check alle basisparameters 2026 (budget €1.817M & €391.020)", "relation": "Vervolgstap", "targetModuleId": 49},
                {"label": "Zorg dat de 20 december deadline niet gemist wordt", "relation": "Vervolgstap", "targetModuleId": 58},
                {"label": "Benut in 2027 het verruimde €100k Innovatiebox-forfait", "relation": "Combineren", "targetModuleId": 63}
            ]
        },
        "scenes": [
            {
                "title": "1. WBSO 2026 → 2027: Meer Budget & Hogere Parameters",
                "durationSec": 75,
                "citation": "RVO.nl/wbso (Wijzigingen 2027); Belastingplan 2027",
                "spokenText": (
                    "Welkom bij de slotmodule van het WBSO-curriculum: Module 66 over de overgang van tweeduizendzesentwintig "
                    "naar tweeduizendzevenentwintig en meerjarenplanning. Er is uitstekend nieuws voor innovatieve klanten. "
                    "Het landelijke budget groeit van achttienhonderdzeventien miljoen naar negentienhonderdnegenenvijftig "
                    "miljoen euro. Bovendien verhoogde de Tweede Kamer per amendement de grens van de eerste schijf naar "
                    "vierhonderdeenenduizend honderdzevenentachtig euro!"
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Parameters Vergelijking: 2026 vs. 2027",
                    "subheading": "Alle macrocijfers voor offertes, adviezen en meerjarenprognoses",
                    "items": [
                        {"label": "Landelijk Budget", "value": "€1.817M → €1.959M", "note": "+€142 miljoen extra R&D-stimulans in 2027", "tone": "success"},
                        {"label": "Grens 1e Schijf", "value": "€391.020 → €401.187", "note": "Aangenomen amendement Belastingplan 2027 (+€10.167 ruimte)", "tone": "primary"},
                        {"label": "Forfaitair S&O-uurloon", "value": "€29 → €33 / uur", "note": "+€4/uur voor eerstejaars en bedrijven zonder t-2 historie", "tone": "success"},
                        {"label": "Tarieven (1e / 2e schijf)", "value": "36% (50%) / 16%", "note": "Percentages blijven in 2027 gelijk aan 2026", "tone": "neutral"}
                    ],
                    "callout": "Let op de decemberkalender: voor start per 1 januari 2027 moet de aanvraag uiterlijk zondag 20 december 2026 (23:59 u) binnen zijn!"
                }
            },
            {
                "title": "2. Inhoudelijke Wetswijzigingen & Meerjarenregels per 2027",
                "durationSec": 80,
                "citation": "RVO.nl/wbso; Handleiding WBSO 2027 §1.4.1 & §4.4; Belastingplan 2027",
                "spokenText": (
                    "Naast hogere eurobedragen kent tweeduizendzevenentwintig drie inhoudelijke aandachtspunten uit de nieuwe "
                    "Handleiding. Eén: de bijzondere positie voor aanvragers in het farmaciedomein vervalt — de zogenoemde "
                    "farmaciebrief stopt. Twee: de lijn voor prototypes met en zonder gebruikerswaarde wordt eenduidiger "
                    "beschreven in paragraaf één-punt-vier-punt-één en vier-punt-vier. En drie: het Belastingplan verhoogt "
                    "het Innovatiebox-forfait naar honderdduizend euro, terwijl AI in 2027 nog steeds onder de strenge "
                    "softwarelat blijft vallen."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Belangrijke Inhoudelijke Wijzigingen Richting 2027",
                    "subheading": "Waarom lopende meerjarendossiers in december opnieuw getoetst moeten worden",
                    "items": [
                        {"label": "Farmaciedomein", "value": "Farmaciebrief vervalt", "note": "Bijzondere positie vervalt in 2027; regulier S&O-kader geldt", "tone": "danger"},
                        {"label": "Prototypes 2027", "value": "Eenduidige lijn", "note": "Verduidelijkt in Handleiding 2027 §1.4.1 & §4.4 (gebruikerswaarde)", "tone": "warning"},
                        {"label": "AI & Programmatuur", "value": "Nog géén verruiming", "note": "Kamerbrief sept 2026 onderzoekt toekomst, maar 2027 ongewijzigd streng", "tone": "neutral"},
                        {"label": "Innovatiebox-forfait", "value": "€25.000 → €100.000", "note": "Voorstel Belastingplan 2027 per 1-1-2027 (25% winst, max. 3 jaar)", "tone": "success"}
                    ],
                    "callout": "Vergeet ook het t-2 uurlooneffect niet: de gerealiseerde 2025-uren bepalen je 2027-uurloon en 2026-BSN's bepalen 2028!"
                }
            },
            {
                "title": "3. Klantsignalen in het Eindejaars- & Meerjarengesprek",
                "durationSec": 75,
                "citation": "Subvention December- & Meerjarenadvies",
                "spokenText": (
                    "In december komen elk jaar dezelfde klantvragen op je bureau. Zegt een ondernemer: we kijken in "
                    "januari na de feestdagen wel naar 2027, dan moet je direct wijzen op zondag twintig december — één "
                    "dag later kost heel januari. Zegt een starter dat zijn kosten stijgen: reken direct het nieuwe "
                    "drieëndertig-euro forfait voor. En bij farmacieklanten zet je direct een hertoetsing op."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "December- & Jaarwisselingsignalen in de Praktijk",
                    "subheading": "Proactief sturen in Q4 voorkomt gemiste maanden en verrassingen in 2027",
                    "items": [
                        {"label": "\"In januari vragen we voor 2027 aan\"", "value": "20 dec (zondag!)", "note": "Indienen in januari betekent start 1 februari (of vormvrij ≤20 dec)", "tone": "danger"},
                        {"label": "\"Eerste keer WBSO in 2027\"", "value": "€33 uurloon!", "note": "€4/uur meer dan 2026 = aanzienlijk hoger nettokasvoordeel", "tone": "success"},
                        {"label": "\"Klinisch farma-onderzoek loopt door\"", "value": "Hertoetsen!", "note": "Check impact vervallen farmaciebrief vóór indiening 2027", "tone": "warning"},
                        {"label": "\"Volgend jaar ook €120k winst\"", "value": "€100k Box-forfait!", "note": "Combineer 2027 WBSO met verruimd Innovatiebox-forfait (max €16,8k Vpb)", "tone": "primary"}
                    ],
                    "callout": "Kies vóór de eerste 2027-aanvraag bewust opnieuw tussen forfait (€10/€4) en werkelijke K&U voor heel kalenderjaar 2027!"
                }
            },
            {
                "title": "4. Rekenmodellen: Winst van de 2027-Parameters",
                "durationSec": 75,
                "citation": "RVO.nl/wbso/bereken-wbso-voordeel (2026 vs. 2027)",
                "spokenText": (
                    "Hoeveel levert die 2027-verhoging concreet op in keiharde euro's? Kijk naar Casus A: een doorgroeiend "
                    "maakbedrijf met vierhonderdvijfduizend euro grondslag ziet tweedertig procent — sorry, tweeduizend "
                    "drieëndertig euro extra korting verschijnen, puur doordat ruim tienduizend euro verschuift van zestien "
                    "naar zesendertig procent. In Casus B ziet een startende tech-B.V. haar voordeel bij drieduizend "
                    "uren met maar liefst zesduizend euro stijgen door het drieëndertig euro forfaitaire uurloon!"
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Euro-Impact van WBSO 2027 t.o.v. 2026",
                    "subheading": "Extra cashflow uit de verhoogde 1e schijfgrens en het €33 forfaitaire uurloon",
                    "items": [
                        {"label": "Casus A: €405k grondslag (2026 grens €391.020)", "value": "€143.004", "note": "36% × €391.020 + 16% × €13.980", "tone": "neutral"},
                        {"label": "Casus A onder 2027 (grens €401.187)", "value": "€145.037 (+€2.033)", "note": "36% × €401.187 + 16% × €3.813 (starter: +€3.457 extra!)", "tone": "success"},
                        {"label": "Casus B: Starter 3.000 u (2026 à €29 + €22,8k)", "value": "€54.900", "note": "50% × €109.800 grondslag", "tone": "primary"},
                        {"label": "Casus B onder 2027 (à €33 + €22,8k)", "value": "€60.900 (+€6.000)", "note": "+10,9% extra kasvoordeel door nieuw €33 forfaitair uurloon!", "tone": "success"}
                    ],
                    "callout": "Vergeet de onherroepelijke K&U-keuze bij 2027-aanvraag #1 niet: check grote testapparatuur die pas in Q3 2027 gekocht wordt nu al!"
                }
            },
            {
                "title": "5. Drie Klassieke Valkuilen rond de Jaarwissel",
                "durationSec": 70,
                "citation": "Subvention Jaarwisselingsanalyse WBSO",
                "spokenText": (
                    "Pas rond de jaarwisseling op voor drie valkuilen. Nummer één is de zondagswaanzin op twintig december "
                    "tweeduizendzesentwintig: wie wacht tot maandag éénentwintig december verliest heel januari tweeduizendzevenentwintig. "
                    "Nummer twee is een farmacie- of prototypeproject blindelings verlengen zonder de 2027-wijzigingen te toetsen. "
                    "En nummer drie is je t-plus-twee uurloon schaden door in maart slordig om te springen met medewerker-BSN's."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Valkuilen bij Overgang 2026 → 2027",
                    "subheading": "Waarom december 2026 én Q1 2027 maximale adviesdiscipline vragen",
                    "items": [
                        {"label": "#1 Zondag 20 dec negeren", "value": "Verlies januari 2027", "note": "Geen weekenduitstel naar 21 dec; dien uiterlijk 20 dec 23:59 u in", "tone": "danger"},
                        {"label": "#2 Wijzigingen 2027 missen", "value": "Afwijzingsrisico", "note": "Check vervallen farmaciebrief & nieuwe prototype-tekst Handleiding 2027", "tone": "warning"},
                        {"label": "#3 BSN-opgave versloffen", "value": "Lager loon in 2028", "note": "Juiste BSN's bij 2026-realisatie (≤31 mrt) borgen t-2 uurloon voor 2028", "tone": "warning"}
                    ],
                    "callout": "Maak voor meerjarige projecten in Mijn RVO altijd een verse 'Update project' met behaalde resultaten uit 2026 en nieuwe knelpunten voor 2027!"
                }
            },
            {
                "title": "6. Adviesworkflow: De Jaarrond WBSO- & Innovatieroadmap",
                "durationSec": 70,
                "citation": "Subvention Jaarkalender Innovatieadvies",
                "spokenText": (
                    "Sluit het jaar en het hele WBSO-curriculum af met deze jaarrond roadmap in vier kwartalen. Dien vóór "
                    "twintig december in voor heel volgend jaar, met de juiste K&U-keuze en nieuwste 2027-regels. Sluit in "
                    "februari tot uiterlijk éénendertig maart de realisatie plus BSN's af en bereid april-subsidies zoals "
                    "MIT Haalbaarheid voor. Benut van april tot september nieuwe vervolgaanvragen, en start in oktober met "
                    "de meerjaren-evaluatie plus Innovatiebox."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Jaarrond WBSO- & Innovatieroadmap (2026 → 2027)",
                    "subheading": "De complete cyclische jaarkalender voor maximale R&D-financiering",
                    "items": [
                        {"label": "Nov – 20 Dec (2026)", "value": "Aanvraag 1 (2027)", "note": "Nieuwe schijf €401.187, K&U-keuze, prototype/farma check & eH3", "tone": "danger"},
                        {"label": "Feb – 31 Mrt (2027)", "value": "Realisatie + MIT-start", "note": "Realisatiemelding 2026 + BSN's (2028-loon) + Q4 bewijs ≤28 feb", "tone": "warning"},
                        {"label": "Apr – 30 Sept (2027)", "value": "Max 4 Aanvragen + MIT", "note": "MIT Haalbaarheid/R&D, kwartaalbewijs (<2 mnd) & uiterste 2027-kans 30 sept", "tone": "primary"},
                        {"label": "Okt – Dec (2027)", "value": "Innovatiebox & 2028", "note": "Forfait €100k / VSO benutten + meerjarenplan 2028 voorbereiden", "tone": "success"}
                    ],
                    "callout": "Gefeliciteerd! Met de beheersing van Modules 49 t/m 66 adviseer je elk R&D-bedrijf door de volledige WBSO- en Innovatiebox-cyclus."
                }
            }
        ],
        "quiz": [
            {
                "question": "Naar welke bedragen stijgen het landelijke WBSO-budget en de grens van de 1e schijf van 2026 naar 2027?",
                "options": [
                    "Budget van €1.817 mln naar €1.850 mln; 1e schijfgrens blijft €391.020",
                    "Budget van €1.817 mln naar €1.959 mln; 1e schijfgrens stijgt van €391.020 naar €401.187 (per aangenomen amendement Belastingplan 2027)",
                    "Budget van €1.817 mln naar €2.200 mln; 1e schijfgrens €500.000",
                    "Budget daalt naar €1.600 mln en 1e schijf wordt afgeschaft"
                ],
                "correct": 1,
                "explanation": "In 2027 stijgt het WBSO-budget naar €1.959 miljoen en wordt de grens van de 1e schijf via het aangenomen amendement op het Belastingplan 2027 verhoogd van €391.020 naar €401.187.",
                "citation": "RVO.nl/wbso; Belastingplan 2027"
            },
            {
                "question": "Hoe verandert het forfaitaire S&O-uurloon (voor bedrijven zonder WBSO-historie in t-2) van 2026 naar 2027?",
                "options": [
                    "Het daalt van €29 naar €25",
                    "Het blijft ongewijzigd op €29",
                    "Het stijgt van €29 (in 2026) naar €33 (in 2027)",
                    "Het stijgt van €33 naar €39"
                ],
                "correct": 2,
                "explanation": "Voor nieuwe aanvragers en bedrijven zonder t-2 historie stijgt het forfaitaire S&O-uurloon per 2027 van €29 naar €33 per uur.",
                "citation": "RVO.nl/wbso (Wijzigingen in 2027)"
            },
            {
                "question": "Welke twee inhoudelijke veranderingen meldt RVO specifiek op de agenda voor de WBSO in 2027?",
                "options": [
                    "Vrijstelling voor AI-prompts en afschaffing van de urenadministratie",
                    "Het vervallen van de bijzondere positie in het farmaciedomein ('farmaciebrief') én een meer eenduidige lijn voor prototypes in Handleiding WBSO 2027 (§1.4.1 & §4.4)",
                    "Afschaffing van de Innovatiebox en invoering van achteraf aanvragen",
                    "Verhoging van het maximum aantal aanvragen voor werkgevers van 4 naar 12"
                ],
                "correct": 1,
                "explanation": "Per 2027 vervalt de bijzondere positie voor aanvragers binnen het farmaciedomein en geeft Handleiding WBSO 2027 in §1.4.1 en §4.4 een meer eenduidige lijn voor prototypes (gebruikerswaarde).",
                "citation": "RVO.nl/wbso (Wijzigingen in 2027)"
            },
            {
                "question": "Hoeveel extra WBSO-voordeel levert de stijging van de 1e schijfgrens (€391.020 → €401.187) maximaal op voor een regulier (36%) bedrijf met een grondslag boven €401.187?",
                "options": [
                    "€10.167 extra voordeel",
                    "€3.660 extra voordeel",
                    "€2.033 extra voordeel (€10.167 verschuift van 16% naar 36% = +20% × €10.167)",
                    "€0 extra voordeel"
                ],
                "correct": 2,
                "explanation": "Over €10.167 (€401.187 minus €391.020) ontvangt een reguliere aanvrager voortaan 36% in plaats van 16%, een nettowinst van 20% × €10.167 ≈ €2.033 (en voor een 50%-starter +34% = €3.457).",
                "citation": "RVO.nl/wbso/bereken-wbso-voordeel"
            },
            {
                "question": "20 december 2026 valt op een zondag. Tot wanneer kan een werkgever uiterlijk de WBSO-aanvraag indienen om per 1 januari 2027 te mogen starten?",
                "options": [
                    "Maandag 21 december 2026 om 17:00 uur vanwege de weekendregeling",
                    "Zondag 20 december 2026 om 23:59 uur (digitaal via Mijn RVO; geen weekendverlenging)",
                    "Donderdag 31 december 2026 om 23:59 uur",
                    "Dinsdag 5 januari 2027"
                ],
                "correct": 1,
                "explanation": "De deadline van 20 december 23:59 uur voor start op 1 januari geldt strikt op de kalenderdatum zelf, óók als 20 december op een zaterdag of zondag valt.",
                "citation": "Handleiding WBSO 2026/2027; Art. 22 WVA"
            },
            {
                "question": "Hoe verbindt de WBSO-realisatiemelding van begin 2027 (uiterlijk 31 maart 2027 over 2026) het heden met de meerjarenplanning voor 2028?",
                "options": [
                    "De realisatie over 2026 bepaalt het budget van de 1e schijf in 2028",
                    "Door bij de 2026-realisatiemelding direct de BSN's van S&O-werknemers mee te geven, berekent RVO daarop het werkelijke gemiddelde S&O-uurloon voor 2028 (t-2 systematiek)",
                    "De melding verlengt automatisch alle WBSO-projecten naar 2028 zonder nieuwe aanvraag",
                    "De melding schrapt de Innovatiebox-drempel"
                ],
                "correct": 1,
                "explanation": "Het S&O-uurloon in jaar t (2028) is gebaseerd op het werkelijke gemiddelde SV-loon en de gerealiseerde S&O-uren in t-2 (2026), gekoppeld via de opgegeven BSN's.",
                "citation": "RVO.nl/wbso/na-uw-aanvraag/realisatie-melden"
            }
        ],
        "onePager": [
            {"title": "2027 Macroparameters", "body": "Budget €1.959 mln (+€142M); 1e schijf 36%/50% verhoogd tot €401.187 (2026: €391.020); 2e schijf 16%."},
            {"title": "Forfaitair Uurloon €33", "body": "Stijgt van €29 (2026) naar €33 (2027) voor bedrijven zonder WBSO-historie in t-2 (2025)."},
            {"title": "Vervallen Farmaciebrief", "body": "Bijzondere positie voor het farmaciedomein vervalt in 2027: toets lopende klinische projecten opnieuw!"},
            {"title": "Eenduidige Prototypelijn", "body": "Handleiding WBSO 2027 (§1.4.1 & §4.4) scherpt uniforme toets op prototypes met/zonder gebruikerswaarde aan."},
            {"title": "AI-Kader Blijft Streng", "body": "Geen verruiming per 1-1-2027 (Kamerbrief sept 2026): zelf geschreven nieuwe programmatuur blijft leidend."},
            {"title": "Innovatiebox €100k Forfait", "body": "Belastingplan 2027 verhoogt het 25% MKB-forfait (max 3 jr) van €25.000 naar €100.000 per jaar."},
            {"title": "Zondag 20 Dec 2026!", "body": "Harde deadline voor start per 1-1-2027 — geen uitstel naar maandag 21 dec (gebruik zo nodig vormvrij)."},
            {"title": "Jaarcyclus → 2028-Loon", "body": "Meld vóór 31 mrt 2027 de 2026-realisatie + BSN's aan, zodat het 2028-uurloon automatisch juist berekend wordt."}
        ]
    },
])

"""Curriculum Pack 8: ISDE Zakelijk (Modules 117-128) voor Subvention Academy (2026)."""

MODULES = []

MODULES.extend([
    {
        "id": 117,
        "code": "Module 117",
        "scheme": "ISDE",
        "track": "ISDE Zakelijk: Basis, Vooraf-Eis & Technieken",
        "level": "Basis",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Verplichte aanvraag VOORAF (zakelijk!)",
        "title": "ISDE Zakelijk 2026 Basis: Doelgroep, Vaste Normbedragen & Cash Onafhankelijk van Vpb-Winst",
        "durationSec": 450,
        "durationLabel": "7:30",
        "estManualReadMin": 55,
        "teams": ["Alle teams", "Vastgoed", "Wonen", "Industrie", "Agrarisch", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO ISDE voor zakelijke gebruikers 2026 & Stand van zaken budget (02-12-2026)",
        "legalBasis": "Regeling nationale EZK- en LNV-subsidies (Titel 4.5, art. 4.5.1 e.v., BWBR0035474); AGVV (EU) nr. 651/2014",
        "context": {
            "policyWhy": (
                "Fiscale instrumenten zoals de EIA helpen alleen bedrijven met voldoende inkomsten- of vennootschapsbelasting. "
                "De zakelijke ISDE verlaagt de investeringsdrempel via directe cash-normbedragen voor kleinschalige duurzame warmte en erfwind. "
                "Daardoor kunnen ook starters, verlieslatende mkb-ers, zzp-ers, stichtingen, verenigingen en overheden bestaande panden vóór 2030 aardgasvrij maken."
            ),
            "clientSignals": [
                "\"Wij draaien door hoge energiekosten of opstartinvesteringen dit jaar fiscaal quitte of verlies.\" -> Direct naar ISDE-cash schakelen: uitkering is 100% onafhankelijk van winst.",
                "\"Als stichting of sportvereniging betalen we geen Vpb, dus EIA levert ons niets op.\" -> ISDE Zakelijk staat wél open voor stichtingen, verenigingen en overheden.",
                "\"We willen ook meteen de spouwmuur en het dak van ons bedrijfspand met ISDE isoleren.\" -> Stop: zakelijke gebruikers krijgen geen ISDE voor isolatie of glas (check EIA).",
                "\"Ik wacht wel tot januari met aanvragen, het is nu al december 2026.\" -> Let op! Wacht alleen bij budgetuitputting als 2027 gunstiger is; in 2026 liggen lucht-water kW-bedragen (€225/kW) veel hoger dan 2027 (€120/kW).",
                "\"Mijn collega heeft thuis ook ISDE gekregen op zijn warmtenet en elektrische kookplaat.\" -> Uitsluiten: warmtenet en koken zijn in ISDE uitsluitend voor particuliere woningeigenaren.",
                "\"We bezitten drie vakantiewoningen in een BV of privé voor de verhuur.\" -> Let op de scheidslijn: eigenaren van vakantiewoningen of niet-verhuurde 2e woningen vallen onder ISDE Zakelijk."
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Verlieslatend MKB",
                    "title": "Ambachtelijke bakkerij met aanloopverlies en 22 kW lucht-waterwarmtepomp",
                    "sector": "MKB Voeding & Retail (BV zonder Vpb-ruimte)",
                    "investment": "€ 31.500 excl. btw voor nieuwe 22 kW A+++ warmtepomp (bouwjaar pand 2004)",
                    "calculation": "EIA: 40% x € 31.500 = € 12.600 aftrek -> € 0 cash door fiscaal verlies. ISDE: € 1.025 start + (22 x € 225) + € 200 A+++ = € 6.175 vast normbedrag.",
                    "outcome": "€ 6.175 directe cash-subsidie na vaststelling (19,6% van de investering), direct bruikbaar voor liquiditeit."
                },
                {
                    "label": "Casus B · Non-profit Stichting",
                    "title": "Buurtcentrum (stichting zonder Vpb) met zonneboiler en 14 kW warmtepomp",
                    "sector": "Maatschappelijk / Stichting (Vpb-vrijgesteld)",
                    "investment": "€ 26.000 totaal (€ 19.000 warmtepomp 14 kW A++ + € 7.000 zonneboiler 4,5 m² / 2.200 kWh)",
                    "calculation": "Warmtepomp ISDE = € 1.025 + (14 x € 225) = € 4.175. Zonneboiler (<=5 m²) = 2.200 x € 1,02 = € 2.244. Totaal zonder DUMAVA-stapeling.",
                    "outcome": "€ 6.419 directe rijkssubsidie (24,7%) via doorlopend ISDE-loket zonder te hoeven wachten op een jaarlijkse DUMAVA-tender."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Valkuil",
                    "title": "Zakelijke isolatie of zonnepanelen mee-begroten in ISDE",
                    "risk": "Adviseurs nemen ten onrechte dakisolatie, HR++-glas of zonnepanelen op in een zakelijke ISDE-begroting, waardoor de klant op duizenden euro's misrekent.",
                    "recovery": "Splits de investering: warmtepomp/zonneboiler in ISDE, bedrijfsisolatie en kleinzakelijke PV (>15 kWp) onderbrengen in de EIA-melding."
                },
                {
                    "rank": "#2 Valkuil",
                    "title": "Te laat handelen bij uitputting van het jaarplafond eind 2026",
                    "risk": "Op 2 december 2026 was ruim 90% (€ 447,2 mln van € 500 mln) van het hoofdbudget geclaimd. Raakt de pot leeg, dan wijst RVO nieuwe aanvragen direct af.",
                    "recovery": "Dien urgente 2026-offertes direct in zolang er budget is (bort 2026-tarieven), of bereid conceptstukken voor op opening 2027 (5 januari 2027, 12:00 uur)."
                },
                {
                    "rank": "#3 Valkuil",
                    "title": "Afschrijvingseffect vergeten in de netto cashflow-prognose",
                    "risk": "Voor een Vpb-betalende BV verlaagt een cash-subsidie als de ISDE fiscaal de boekwaarde van het bedrijfsmiddel, waardoor toekomstige afschrijving daalt.",
                    "recovery": "Corrigeer bij winstgevende klanten het bruto ISDE-bedrag met de contante waarde van de gemiste afschrijving (circa 15-22%) vóór de keuze tegen EIA."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 · Rechtspersoon & Winstcheck",
                    "detail": "Bepaal of de aanvrager een zakelijke gebruiker is (BV, VOF, ZZP, stichting, overheid, vakantiewoning) en toets Vpb/IB-winstpositie."
                },
                {
                    "step": "Stap 2 · Techniekfilter (3 Pijlers)",
                    "detail": "Toets of de geplande maatregel binnen de zakelijke ISDE-pijlers valt: warmtepomp, zonneboiler/PVT of kleine windturbine (<=15m)."
                },
                {
                    "step": "Stap 3 · Bouwjaar & Budgetstatus",
                    "detail": "Controleer BAG-bouwjaar pand (< 1 januari 2019) en actuele RVO-budgetstand (€ 500 mln hoofdloket vs. € 5 mln apart windbudget)."
                },
                {
                    "step": "Stap 4 · Stop-Signaal Vóór Tekenen",
                    "detail": "Blokkeer iedere offerte-ondertekening of opdrachtbevestiging totdat het zakelijke ISDE-dossier via Mijn RVO is ingediend."
                }
            ],
            "nlBestPractice": (
                "Gebruik in het eerste intakegesprek altijd de Subvention 3-vragen-scan: (1) Wie is juridisch eigenaar/aanvrager, "
                "(2) Wat is het bouwjaar van het pand (<2019), en (3) Is er al een handtekening gezet? Daarmee scheid je binnen twee minuten ISDE, EIA, SVVE en DUMAVA."
            ),
            "stackingLinks": [
                {"label": "Waarom zakelijk altijd VOORAF moet aanvragen", "relation": "Vervolgstap", "targetModuleId": 118},
                {"label": "Exact rekenmodel: ISDE cash vs. 40% EIA-aftrek", "relation": "Alternatief", "targetModuleId": 123},
                {"label": "Afbakening stichtingen, VvE's, agrariërs & ZZP'ers", "relation": "Vervolgstap", "targetModuleId": 128}
            ]
        },
        "scenes": [
            {
                "title": "1. Wat is ISDE Zakelijk in 2026?",
                "durationSec": 75,
                "citation": "RVO.nl/isde/zakelijke-gebruikers; RNES Titel 4.5",
                "spokenText": (
                    "Welkom bij de ISDE Zakelijk-leerlijn van Subvention Academy. De Investeringssubsidie duurzame energie en energiebesparing, kortweg ISDE, "
                    "is de directe rijkssubsidie voor kleinschalige verduurzaming en loopt door tot en met 2030. Waar de fiscale EIA alleen werkt bij voldoende winst, "
                    "keert de ISDE een vast normbedrag in keiharde euro's uit op de bankrekening. Dat maakt de regeling onmisbaar voor bedrijven met lage winst, "
                    "verlieslatende starters, zzp'ers én Vpb-vrijgestelde stichtingen, verenigingen en overheden."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "ISDE Zakelijk 2026 in Cijfers",
                    "subheading": "Directe cash-subsidie onafhankelijk van fiscale winst (loopt t/m 2030)",
                    "items": [
                        {"label": "Hoofdbudget 2026", "value": "€ 500 mln", "note": "€ 447,2 mln geclaimd per 02-12-2026 (€ 31,5 mln zakelijk)", "tone": "primary"},
                        {"label": "Apart Windbudget", "value": "€ 5,0 mln", "note": "Slechts € 0,3 mln geclaimd (eind 2026 nog volop ruimte)", "tone": "success"},
                        {"label": "Uitkeringsvorm", "value": "100% Cash", "note": "Vaste normbedragen; werkt ook bij € 0 Vpb of fiscaal verlies", "tone": "primary"},
                        {"label": "Staatssteunkader", "value": "AGVV (EU)", "note": "Verplichte aanvraag VOORAF vóór tekenen opdracht", "tone": "warning"}
                    ],
                    "callout": "Peildatum aanvraag bepaalt het tarief: indienen in 2026 borgt de hogere 2026-normbedragen."
                }
            },
            {
                "title": "2. Wie Valt Onder Zakelijke Gebruikers?",
                "durationSec": 75,
                "citation": "RVO.nl/isde/zakelijke-gebruikers (Voor wie)",
                "spokenText": (
                    "Wie beschouwt RVO als zakelijke gebruiker? De doelgroep is opvallend breed. Natuurlijk alle ondernemers in het mkb: van besloten vennootschap "
                    "en vennootschap onder firma tot maatschap en zzp'er. Maar óók provincies, gemeenten, waterschappen, woningbouwcorporaties, sportverenigingen, "
                    "religieuze instellingen en stichtingen mogen zakelijk aanvragen. Zelfs particulieren die eigenaar zijn van een vakantiewoning of een niet-verhuurde "
                    "tweede woning vallen onder dit zakelijke loket. Let wel op: VvE's en particuliere woningverhuurders hebben eigen regelingen zoals SVVE en SVOH."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Doelgroep Zakelijke ISDE (en Uitsluitingen)",
                    "subheading": "Beoordeel eerst de juridische status van het object en de eigenaar",
                    "items": [
                        {"label": "Ondernemingen", "value": "BV, NV, VOF, CV, Maatschap, ZZP", "note": "Mits ingeschreven in KvK en investering op zakelijk adres", "tone": "success"},
                        {"label": "Non-profit & Overheid", "value": "Stichting, Vereniging, Gemeente, Kerk", "note": "Ideaal omdat deze partijen zelden Vpb voor EIA benutten", "tone": "success"},
                        {"label": "Vastgoedspecifiek", "value": "Woningcorporatie & Vakantiewoning", "note": "Ook eigenaar van 2e woning zonder verhuur valt hieronder", "tone": "primary"},
                        {"label": "Uitgesloten loket", "value": "VvE (warmte) & Particuliere verhuurder", "note": "VvE -> SVVE (behalve kleine windturbine!); Verhuurder -> SVOH", "tone": "error"}
                    ],
                    "callout": "Check altijd of een pand als hoofdverblijf (particulier) of zakelijk/recreatief object wordt gebruikt."
                }
            },
            {
                "title": "3. De 3 Zakelijke Technieken vs. Particulier",
                "durationSec": 75,
                "citation": "RVO.nl/isde/zakelijke-gebruikers & Budgetoverzicht dec 2026",
                "spokenText": (
                    "Een klassieke fout bij startende adviseurs is denken dat bedrijven dezelfde maatregelenlijst hebben als woningeigenaren. Vergeet dat meteen! "
                    "Woningeigenaren krijgen in 2026 ISDE voor isolatie, glas, ventilatie, warmtenet en elektrisch koken. Voor zakelijke gebruikers zijn die allemaal "
                    "uitgesloten. Zakelijk blijft de ISDE strikt beperkt tot drie technieken: warmtepompen, zonneboilers inclusief PVT-systemen, en kleinschalige "
                    "windturbines tot vijftien meter ashoogte. Voor zakelijke isolatie en zonnepanelen schakel je dus direct door naar de EIA of SDE++."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Zakelijke Scope: Wat Wel en Niet in ISDE Zit",
                    "subheading": "3 toegestane investeringslijnen vs. veelvoorkomende misverstanden",
                    "items": [
                        {"label": "WEL in ISDE Zakelijk", "value": "Warmtepompen (lucht/bodem/water)", "note": "€ 30,9 mln geclaimd zakelijk in 2026; geen lucht-lucht airco's!", "tone": "success"},
                        {"label": "WEL in ISDE Zakelijk", "value": "Zonneboilers & PVT (thermisch)", "note": "€ 1,1 mln zakelijk geclaimd; max. 200 m² apertuuroppervlak", "tone": "success"},
                        {"label": "WEL in ISDE Zakelijk", "value": "Kleine windturbines (<=15m)", "note": "Alleen zakelijk! Max. € 140/m² rotoroppervlak, apart € 5 mln budget", "tone": "success"},
                        {"label": "NIET in ISDE Zakelijk", "value": "Isolatie, Warmtenet & Zon-PV", "note": "Zakelijke isolatie/PV -> EIA of SDE++; zakelijk warmtenet -> 0%", "tone": "error"}
                    ],
                    "callout": "Zonnepanelen en thuisbatterijen vallen NOOIT onder ISDE (ook niet voor woningeigenaren)."
                }
            },
            {
                "title": "4. Vaste Normbedragen & Peildatum 2026 vs. 2027",
                "durationSec": 75,
                "citation": "RVO ISDE: Wat wijzigt er vanaf 2026 / 2027",
                "spokenText": (
                    "Hoe bepaalt RVO de hoogte van het bedrag? Anders dan bij de EIA, waar je een percentage van je werkelijke factuurbedrag aftrekt, "
                    "werkt de ISDE met vaste normbedragen per apparaat of per eenheid vermogen. Bijzonder belangrijk in december 2026: bij de zakelijke ISDE "
                    "bepaalt de datum van je subsidieaanvraag welk tarievenjaar geldt. Dien je in 2026 in en plaats je de warmtepomp pas in 2027, dan behoud "
                    "je het 2026-tarief van tweehonderdvijfentwintig euro per kilowatt — terwijl dat in 2027 daalt naar honderdtwintig euro."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Normbedragen & De 2026-vs-2027 Peildatum",
                    "subheading": "Waarom timing rond de jaarwisseling duizenden euro's verschil maakt",
                    "items": [
                        {"label": "Berekeningsbasis", "value": "Vast normbedrag", "note": "Onafhankelijk van aanschafprijs; gebaseerd op kWth, kWh of m² rotor", "tone": "primary"},
                        {"label": "Peildatum zakelijk", "value": "Datum aanvraag", "note": "Aanvragen in 2026 + installeren in 2027 = tarieven 2026 gelden", "tone": "success"},
                        {"label": "Tariefverschuiving 2027", "value": "€ 225 -> € 120 / kW", "note": "Voorgenomen verlaging lucht-water per 1-1-2027 (wel +€200 slim-bonus)", "tone": "warning"},
                        {"label": "Fiscaal neveneffect", "value": "Lagere afschrijving", "note": "Subsidie komt in mindering op fiscale boekwaarde bij Vpb/IB-ondernemers", "tone": "neutral"}
                    ],
                    "callout": "Bij een 20 kW lucht-waterwarmtepomp scheelt aanvragen in 2026 versus 2027 al € 2.100 bruto!"
                }
            },
            {
                "title": "5. Budgetstand Eind 2026 & AGVV Staatssteun",
                "durationSec": 75,
                "citation": "RVO Budgetstand ISDE (02-12-2026) & AGVV",
                "spokenText": (
                    "Omdat de zakelijke ISDE onder de Europese Algemene Groepsvrijstellingsverordening valt, gelden strikte staatssteunregels. Ten eerste moet het "
                    "gebouw waar je installeert een bouwjaar vóór één januari 2019 hebben, tenzij de omgevingsvergunning vóór één juli 2018 is aangevraagd. "
                    "Ten tweede wordt het budget toegekend op volgorde van binnenkomst. In december 2026 is het hoofdloket van vijfhonderd miljoen euro voor "
                    "meer dan negentig procent vergeven. Is het geld op, dan wijst RVO af — behalve bij windturbines, waar nog vierenhalf miljoen klaarligt."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Budgetdruk & Wettelijke Drempels",
                    "subheading": "Check bouwjaar, volgorde van binnenkomst en staatssteunregels",
                    "items": [
                        {"label": "Bouwjaareis pand", "value": "Vóór 1 jan 2019", "note": "Of omgevingsvergunning aangevraagd vóór 1 juli 2018 (geen nieuwbouw!)", "tone": "warning"},
                        {"label": "Volgorde binnenkomst", "value": "Wie eerst komt...", "note": "Hoofdpot >90% op in dec 2026; ná verlening is bedrag wel gegarandeerd", "tone": "error"},
                        {"label": "Windbudget ruim", "value": "€ 4,7 mln resterend", "note": "Voor erfwindmolens is in eind 2026 nauwelijks budget geclaimd", "tone": "success"},
                        {"label": "Nieuw & 1 jaar bezit", "value": "Geen tweedehands", "note": "Apparaat moet nieuw zijn en min. 1 jaar na vaststelling blijven staan", "tone": "neutral"}
                    ],
                    "callout": "Zodra een subsidieverlening binnen is, blijft het bedrag gereserveerd — ook als de jaarpot later sluit."
                }
            },
            {
                "title": "6. Jouw Adviesprotocol bij Elk Klantgesprek",
                "durationSec": 75,
                "citation": "Subvention Academy Adviespraktijk",
                "spokenText": (
                    "Hoe pas je deze basiskennis vandaag direct toe bij Subvention? Zodra een zakelijke klant spreekt over het verduurzamen van een "
                    "bedrijfspand, stal, praktijkruimte of sportkantine, leg je eerst de drie smaken op tafel: warmtepomp, zonneboiler of kleine windturbine. "
                    "Check meteen het bouwjaar van het pand in de BAG, toets of er winstbelasting wordt betaald en roep het allerbelangrijkste stopwoord: "
                    "nog geen offerte tekenen! In de volgende module duiken we diep in waarom die ene handtekening het verschil maakt tussen duizenden euro's of nul."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Intake voor ISDE Zakelijk",
                    "subheading": "Van klantsignaal naar directe routekeuze",
                    "items": [
                        {"label": "1. Doelgroep & Winst", "value": "Vpb/IB vs. Non-profit", "note": "Verlies of stichting? Direct ISDE-cash verkiezen boven EIA", "tone": "primary"},
                        {"label": "2. Maatregel & Bouwjaar", "value": "3 technieken & <2019", "note": "Sluit isolatie, warmtenet en zonnepanelen voor ISDE direct uit", "tone": "primary"},
                        {"label": "3. Meldcode & Tarief", "value": "RVO Lijst 2026", "note": "Vergelijk normbedrag met EIA-netto-effect vóór order", "tone": "success"},
                        {"label": "4. Stop-teken Offerte", "value": "Eerst Mijn RVO in!", "note": "Laat klant NOOIT tekenen vóór indiening van de zakelijke aanvraag", "tone": "error"}
                    ],
                    "callout": "Altijd vooraf checken, altijd vooraf aanvragen, nooit combineren met EIA op hetzelfde apparaat."
                }
            }
        ],
        "quiz": [
            {
                "question": "Een stichting zonder Vpb-plicht (buurtcentrum, bouwjaar 1995) wil een zakelijke lucht-waterwarmtepomp (10 kW, A+++) plaatsen. Waarom is ISDE Zakelijk hier effectiever dan de EIA?",
                "options": [
                    "Omdat de EIA geen warmtepompen ondersteunt",
                    "Omdat de ISDE een directe cash-subsidie uitkeert onafhankelijk van winst of belastingplicht",
                    "Omdat stichtingen bij de EIA slechts 10% aftrek krijgen",
                    "Omdat de ISDE bij stichtingen ook dakisolatie vergoedt"
                ],
                "correct": 1,
                "explanation": "ISDE keert een vast normbedrag in cash uit aan ook Vpb-vrijgestelde organisaties (stichtingen, verenigingen, overheden) en verlieslatende bedrijven, terwijl fiscale winstaftrek (EIA) geen voordeel oplevert zonder belastbare winst.",
                "citation": "RVO.nl/isde/zakelijke-gebruikers"
            },
            {
                "question": "Welke investering komt voor een zakelijke gebruiker (MKB-BV) NIET in aanmerking voor ISDE-subsidie in 2026?",
                "options": [
                    "Een grond-waterwarmtepomp in een kantoorpand uit 2005",
                    "Een zonneboiler van 12 m² apertuuroppervlakte op een bedrijfshal uit 2010",
                    "Dak- en gevelisolatie inclusief HR++-glas voor een bedrijfspand uit 1990",
                    "Een kleinschalige windturbine op het bedrijfserf met een ashoogte van 14 meter"
                ],
                "correct": 2,
                "explanation": "Zakelijke gebruikers kunnen geen ISDE aanvragen voor isolatiemaatregelen, glas, warmtenetaansluitingen of losse zonnepanelen; voor bedrijfsisolatie moet worden gekeken naar EIA (of DUMAVA bij maatschappelijk vastgoed).",
                "citation": "RVO ISDE Zakelijke gebruikers (Uitsluitingen)"
            },
            {
                "question": "Een B.V. vraagt op 15 december 2026 een zakelijke ISDE-aanvraag in voor een lucht-waterwarmtepomp. De installatie vindt pas plaats in mei 2027. Welke normbedragen gelden voor deze subsidie?",
                "options": [
                    "De nieuwe, lagere tarieven van het installatiejaar 2027 (€ 120/kW)",
                    "Het gemiddelde van de 2026- en 2027-tarieven",
                    "De tarieven van 2026 (€ 225/kW), omdat de datum van subsidieaanvraag bepalend is",
                    "Geen subsidie, want installatie en aanvraag moeten in hetzelfde kalenderjaar vallen"
                ],
                "correct": 2,
                "explanation": "Bij ISDE Zakelijk bepaalt het jaar van de subsidieaanvraag de toepasselijke subsidiebedragen uit de Meldcodelijst. Aanvragen in december 2026 borgt dus de 2026-tarieven, mits binnen 24 maanden na verlening geïnstalleerd.",
                "citation": "RVO.nl/isde/zakelijke-gebruikers (Het jaar dat u subsidie aanvraagt)"
            },
            {
                "question": "Aan welke gebouwgebonden voorwaarde moet het bedrijfspand voldoen om in aanmerking te komen voor een zakelijke ISDE-warmtepomp of zonneboiler?",
                "options": [
                    "Het pand moet minimaal 500 m² bruto vloeroppervlak hebben",
                    "Het gebouw moet zijn gebouwd vóór 1 januari 2019 (of omgevingsvergunning vóór 1 juli 2018)",
                    "Het gebouw moet reeds energielabel A of hoger bezitten",
                    "Het pand mag uitsluitend een agrarische of industriële bestemming hebben"
                ],
                "correct": 1,
                "explanation": "Voor zakelijke warmtepompen en zonneboilers geldt de eis van bestaande bouw: bouwjaar vóór 1 januari 2019 of een omgevingsvergunning voor het bouwwerk aangevraagd vóór 1 juli 2018.",
                "citation": "RVO ISDE Warmtepomp & Zonneboiler zakelijk"
            },
            {
                "question": "Wat was eind 2026 (peildatum 2 december 2026) het grote verschil in budgetuitputting binnen de ISDE?",
                "options": [
                    "Het windbudget van € 5 mln was al in februari volledig vergeven, terwijl warmtepompen ruim overhielden",
                    "Het hoofdbudget (€ 500 mln) was voor ruim 90% (€ 447,2 mln) geclaimd, terwijl van het € 5 mln windbudget pas € 0,3 mln was aangevraagd",
                    "Beide budgetten waren eind 2026 voor exact 50% benut",
                    "Voor zakelijke gebruikers geldt geen budgetplafond, alleen voor woningeigenaren"
                ],
                "correct": 1,
                "explanation": "Per 02-12-2026 was van het € 500 mln hoofdbudget € 447,2 mln geclaimd (>90%), waardoor nieuwe aanvragen bij uitputting risico lopen. Voor het aparte € 5 mln budget voor kleine windturbines was pas € 0,3 mln (14 aanvragen) geclaimd.",
                "citation": "RVO ISDE Stand van zaken budget (02-12-2026)"
            },
            {
                "question": "Waarom moet bij een winstgevende B.V. in het rekenmodel naast het bruto ISDE-bedrag een fiscale correctie worden gemaakt?",
                "options": [
                    "Omdat de B.V. 21% btw over de ontvangen ISDE-subsidie moet afdragen",
                    "Omdat de ISDE-subsidie fiscaal op de kostprijs in mindering komt en dus de toekomstige afschrijvingsruimte verlaagt",
                    "Omdat ISDE-ontvangst het Vpb-tarief van 19% naar 25,8% verhoogt",
                    "Omdat de Belastingdienst 40% van de ISDE-uitkering inhoudt als voorheffing"
                ],
                "correct": 1,
                "explanation": "Een directe investeringssubsidie verlaagt fiscaal de boekwaarde (investering minus subsidie), waardoor de ondernemer over de levensduur minder afschrijft en dus iets minder fiscaal afschrijvingsvoordeel heeft.",
                "citation": "Wet IB / Wet Vpb investeringssubsidies & Subvention Rekenmethodiek"
            }
        ],
        "onePager": [
            {"title": "Kernkarakter ISDE", "body": "Directe cash-subsidie onafhankelijk van fiscale winst. Ideaal bij verlies, lage Vpb, zzp en non-profit (stichtingen/overheden). Loopt t/m 2030."},
            {"title": "Budget 2026", "body": "€ 500 mln hoofdloket (>90% geclaimd dec 2026; € 31,5 mln zakelijk) + € 5 mln apart budget kleine windturbines (€ 0,3 mln geclaimd dec 2026)."},
            {"title": "3 Zakelijke Pijlers", "body": "Alleen: (1) Warmtepompen (lucht-water/grond/water), (2) Zonneboilers & PVT (thermisch), (3) Kleine windturbines (<=15m ashoogte)."},
            {"title": "Zakelijke Uitsluitingen", "body": "GEEN ISDE voor zakelijke isolatie, glas, warmtenetten, elektrisch koken, lucht-lucht airco's, zonnepanelen of batterijen."},
            {"title": "Doelgroep & Routing", "body": "Bedrijven, zzp, overheden, stichtingen, verenigingen, woningcorporaties, 2e/vakantiewoning. VvE (warmte) -> SVVE; verhuurders -> SVOH."},
            {"title": "Bouwjaar- & Nieuweis", "body": "Pand gebouwd vóór 1-1-2019 (of vergunning vóór 1-7-2018). Alleen nieuwe installaties; min. 1 jaar na vaststelling in eigendom houden."},
            {"title": "Tariefpeildatum", "body": "Aanvraagjaar bepaalt subsidiebedrag. Indienen in 2026 borgt € 225/kW lucht-water (vs. voorgenomen € 120/kW in 2027)."},
            {"title": "Gouden Staatssteunregel", "body": "AGVV-stimulerend effect: ZAKELIJK ALTIJD VOORAF AANVRAGEN (vóór tekenen offerte/koopovereenkomst). Nooit stapelen met EIA."}
        ]
    },
    {
        "id": 118,
        "code": "Module 118",
        "scheme": "ISDE",
        "track": "ISDE Zakelijk: Basis, Vooraf-Eis & Technieken",
        "level": "Basis",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Verplichte aanvraag VOORAF (zakelijk!)",
        "title": "Fatale Regel Particulier vs. Zakelijk: VERPLICHT Aanvragen Vóór Koopovereenkomst/Opdracht",
        "durationSec": 430,
        "durationLabel": "7:10",
        "estManualReadMin": 50,
        "teams": ["Alle teams", "Vastgoed", "Industrie", "Agrarisch", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO ISDE Stappenplan Zakelijke Gebruikers & Regeling nationale EZK-subsidies art. 4.5.7",
        "legalBasis": "Regeling nationale EZK- en LNV-subsidies (Titel 4.5); Verordening (EU) nr. 651/2014 (AGVV art. 6 stimulerend effect)",
        "context": {
            "policyWhy": (
                "Het Europese staatssteunrecht (AGVV artikel 6) verbiedt overheden om ondernemingen te subsidiëren voor investeringen waartoe zij zich al juridisch "
                "hebben verplicht, omdat de subsidie dan geen aantoonbaar stimulerend effect meer heeft. Voor eigenaar-bewoners geldt geen staatssteunrecht, "
                "waardoor zij wél achteraf mogen aanvragen. Dit juridische onderscheid maakt de timing tussen particulier en zakelijk een fatale valkuil."
            ),
            "clientSignals": [
                "\"De installateur zei dat we net als bij mijn huis de ISDE gewoon achteraf met de factuur kunnen aanvragen.\" -> ALARM: Foutief advies voor zakelijke gebruikers, direct opdracht tekenen blokkeren!",
                "\"Ik heb de offerte gisteren per e-mail met 'akkoord' bevestigd, maar nog niets betaald.\" -> Ook een e-mailakkoord of mondelinge opdracht telt als koopovereenkomst: ISDE Zakelijk is helaas vervallen.",
                "\"We hebben al een ongetekende offerte en willen eerst de omgevingsvergunning voorbereiden.\" -> Uitstekend! Offerte opvragen en vergunning aanvragen mag wél vóór de ISDE-indiening.",
                "\"De aannemer vraagt om een aanbetaling om het toestel alvast te reserveren.\" -> Stop! Elke aanbetaling of reserveringsopdracht vóór de RVO-aanvraagdatum geldt als onherroepelijke verplichting.",
                "\"We tekenen snel op 30 december voor het hogere 2026-tarief en dienen de ISDE in januari in.\" -> Fatale fout: tekenen in 2026 en pas in 2027 aanvragen levert nul euro ISDE op!",
                "\"Onze klant werkt via een nieuwe BV die nog geen KvK-nummer of eHerkenning heeft.\" -> Los eHerkenning/ketenmachtiging op vóór ondertekening; nooit 'alvast bestellen'."
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Succesvol Stop-Signaal",
                    "title": "Tandartspraktijk BV wacht 48 uur met tekenen offerte voor 18 kW warmtepomp",
                    "sector": "Zorg / MKB Vastgoed (BV)",
                    "investment": "€ 28.500 voor 18 kW A+++ lucht-waterwarmtepomp (ongetekende offerte d.d. 01-12-2026)",
                    "calculation": "Adviseur dient op 03-12-2026 ISDE in via Mijn RVO (vóór handtekening). Klant tekent offerte op 04-12-2026. Subsidie: € 1.025 + (18 x € 225) + € 200 = € 5.275.",
                    "outcome": "€ 5.275 cash-subsidie veiliggesteld (én 2026-tarief geborgd) enkel door 48 uur te wachten met tekenen."
                },
                {
                    "label": "Casus B · Fatale Bestelling",
                    "title": "ZZP-meubelmaker ondertekent offerte per DocuSign vóór ISDE-indiening",
                    "sector": "Ambacht / ZZP (Werkplaats met zakelijke aansluiting)",
                    "investment": "€ 14.500 voor 10 kW hybride lucht-waterwarmtepomp (getekend 12-10-2026)",
                    "calculation": "ISDE-aanvraag ingediend op 20-10-2026 wordt 100% afgewezen o.g.v. ontbreken stimulerend effect. Herstelcheck: <3 mnd voor EIA (uiterlijk 12-01-2027) -> mits R290/SCOP >=4,0 onder code 211107.",
                    "outcome": "€ 3.475 ISDE definitief verloren; beperkte schadebeperking van € 1.500–€ 2.100 via EIA-reddingsroute."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Valkuil",
                    "title": "Installateursadvies uit de woningbouw kopiëren naar zakelijke klanten",
                    "risk": "Veel installateurs zijn gewend aan particuliere ISDE (achteraf aanvragen) en zetten zakelijke klanten aan om eerst te tekenen en na plaatsing te melden.",
                    "recovery": "Als het nog <3 maanden geleden is getekend: schakel direct over op EIA (Module 124). Is ook die termijn voorbij, dan vervalt elke rijkssteun behoudens KIA."
                },
                {
                    "rank": "#2 Valkuil",
                    "title": "Onduidelijke offertedatum versus opdrachtdatum op factuur",
                    "risk": "Op de eindfactuur bij vaststelling vermeldt de installateur een opdrachtdatum of aanbetalingsdatum die vóór de ISDE-aanvraagdatum ligt -> volledige terugvordering!",
                    "recovery": "Zorg voor een strikte tijdslijn: (1) Ongetekende offerte, (2) RVO-ontvangstbevestiging, (3) Daarna pas opdrachtbevestiging en aanbetaling."
                },
                {
                    "rank": "#3 Valkuil",
                    "title": "Wachten op de formele verleningsbeschikking (8–16 weken) als de levertijd dringt",
                    "risk": "Ondernemers denken soms dat je 8–16 weken moet wachten met tekenen tot de goedkeuringsbrief binnen is, terwijl het project al gestart moet worden.",
                    "recovery": "Zodra de aanvraag in Mijn RVO is ingediend (e-mail bevestiging + referentienummer), mag de klant op eigen risico tekenen. Wel veiliger is verlening afwachten."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 · Contract-Audit",
                    "detail": "Vraag bij het eerste klantcontact letterlijk naar getekende offertes, e-mailbevestigingen, aanbetalingsfacturen of bestelbonnen."
                },
                {
                    "step": "Stap 2 · Ongetekende Offerte-Check",
                    "detail": "Laat een conceptofferte opstellen met expliciet opschrift 'Conceptofferte / nog niet geaccepteerd' en check alle technische codes."
                },
                {
                    "step": "Stap 3 · Eerst Indienen in Mijn RVO",
                    "detail": "Dien de ISDE-aanvraag digitaal in en sla de pdf-ontvangstbevestiging met exacte datum en tijdstempel op in het klantdossier."
                },
                {
                    "step": "Stap 4 · Vrijgave voor Opdracht",
                    "detail": "Geef de klant pas na ontvangst van de RVO-indieningsbevestiging (bij voorkeur na verlening) groen licht om de offerte te tekenen."
                }
            ],
            "nlBestPractice": (
                "Stuur bij iedere intake voor bedrijfspandverduurzaming automatisch een rode 'Teken-Stop' waarschuwing mee in de bevestigingsmail "
                "én instrueer vaste partner-installateurs om zakelijke offertes nooit direct via DocuSign te laten aftekenen voordat Subvention de RVO-indiening heeft bevestigd."
            ),
            "stackingLinks": [
                {"label": "Al getekend? Herstelroute binnen 3 maanden via EIA", "relation": "Alternatief", "targetModuleId": 124},
                {"label": "Offerte-eisen, eHerkenning (eH3) & Ketenmachtiging", "relation": "Vervolgstap", "targetModuleId": 125},
                {"label": "Zakelijke warmtepompen: typen & Meldcodelijst", "relation": "Vervolgstap", "targetModuleId": 119}
            ]
        },
        "scenes": [
            {
                "title": "1. Het Dodelijke Verschil: Particulier vs. Zakelijk",
                "durationSec": 70,
                "citation": "RVO.nl/isde/woningeigenaren vs. RVO.nl/isde/zakelijke-gebruikers",
                "spokenText": (
                    "Dit is verreweg de belangrijkste les van het hele ISDE-curriculum, want hier gaan in Nederland jaarlijks miljoenen euro's door verloren. "
                    "Een particuliere huiseigenaar laat eerst zijn warmtepomp installeren en vraagt de ISDE pas achteraf aan, tot vierentwintig maanden na installatie. "
                    "Maar bij een zakelijke gebruiker is het precies andersom! Je moet de ISDE-subsidie altijd vooraf aanvragen, nog voordat je akkoord geeft op de "
                    "offerte of een koopovereenkomst tekent. Wie als bedrijf eerst bestelt en dan pas ISDE aanvraagt, krijgt honderd procent zeker een afwijzing."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Particulier vs. Zakelijk: Tegengestelde Klok!",
                    "subheading": "Eén verkeerde volgorde leidt tot 100% afwijzing door RVO",
                    "items": [
                        {"label": "Particulier (Hoofdverblijf)", "value": "ACHTERAF", "note": "Eerst installeren -> aanvragen binnen 24 maanden na installatie (DigiD)", "tone": "primary"},
                        {"label": "Zakelijk (Onderneming/Non-profit)", "value": "VOORAF", "note": "Eerst ISDE aanvragen -> daarna pas offerte tekenen / bestellen (eH)", "tone": "error"},
                        {"label": "Risico bij te laat zakelijk", "value": "0% ISDE", "note": "RVO hanteert nul coulance door Europees staatssteunrecht (AGVV)", "tone": "error"},
                        {"label": "Nooduitgang bij fout", "value": "< 3 mnd EIA", "note": "Alleen indien IB/Vpb-plichtig en op Energielijst (zie Module 124)", "tone": "warning"}
                    ],
                    "callout": "Zakelijk ISDE aanvragen = vóór koopovereenkomst. Particulier = ná installatie."
                }
            },
            {
                "title": "2. Waarom? Het Europese Stimulerend Effect (AGVV)",
                "durationSec": 70,
                "citation": "Verordening (EU) nr. 651/2014 (AGVV art. 6); RNES art. 4.5.7",
                "spokenText": (
                    "Waarom is RVO zo keihard op deze datum? Dat is geen bureaucratische pesterij, maar verplicht Europees recht. Subsidies aan ondernemingen "
                    "vallen onder de Algemene Groepsvrijstellingsverordening, de AGVV. Artikel zes daarvan eist dat overheidssteun een stimulerend effect heeft: "
                    "de subsidie moet de doorslag geven om wél te investeren. Heb je de koopovereenkomst al getekend voordat je aanvraagt, dan had je die "
                    "investering blijkbaar ook zonder subsidie al besloten. Dan is staatssteun volgens Brussel verboden en moet RVO de aanvraag wettelijk afwijzen."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Juridische Grond: AGVV Artikel 6",
                    "subheading": "Waarom RVO wettelijk geen uitzondering mag maken voor zakelijke aanvragers",
                    "items": [
                        {"label": "Particulier = geen onderneming", "value": "Geen staatssteun", "note": "Eigenaar-bewoner valt buiten EU-staatssteunregels -> aanvraag achteraf mag", "tone": "primary"},
                        {"label": "Zakelijk = economische activiteit", "value": "AGVV Art. 6 geldt", "note": "Verplicht 'stimulerend effect': aanvraag vóór start werkzaamheden/opdracht", "tone": "warning"},
                        {"label": "Controle bij vaststelling", "value": "Factuur & Koopcontract", "note": "RVO vergelijkt getekende opdrachtdatum op factuur/contract met indieningsdatum", "tone": "error"},
                        {"label": "Herstel achteraf mogelijk?", "value": "Nee, nooit", "note": "Ook niet bij onwetendheid of foute voorlichting door de installateur", "tone": "error"}
                    ],
                    "callout": "Zelfs een stichting die onder economische activiteiten valt, wordt door RVO getoetst op vooraf-indiening!"
                }
            },
            {
                "title": "3. Wat Telt Precies als 'Opdracht Verstrekken'?",
                "durationSec": 75,
                "citation": "RVO Stappenplan Zakelijk & Handhavingspraktijk",
                "spokenText": (
                    "In de praktijk ontstaat vaak discussie over het exacte moment waarop een klant zich verplicht. Let op: het gaat niet alleen om een formeel "
                    "papieren contract met natte handtekening. Een digitale klik op akkoord, een korte bevestigingsmail aan de installateur, een ondertekende "
                    "werkbon of het overmaken van een aanbetaling gelden voor RVO allemaal als een bindende overeenkomst. Wat mag wél vooraf? Een vrijblijvende "
                    "offerte opvragen, een energiescan uitvoeren, of alvast een omgevingsvergunning bij de gemeente aanvragen — zolang de aankoop zelf nog ongetekend is."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Wat Mag Wel en Niet Vóór de ISDE-Aanvraag?",
                    "subheading": "Scherpe grens tussen voorbereiding en juridische verplichting",
                    "items": [
                        {"label": "WEL toegestaan vooraf", "value": "Ongetekende offerte", "note": "Inclusief technische fiches, energieadvies en gebouwopname", "tone": "success"},
                        {"label": "WEL toegestaan vooraf", "value": "Vergunning aanvragen", "note": "Bij windturbines is het aanvragen van omgevingsvergunning zelfs verplicht vooraf!", "tone": "success"},
                        {"label": "VERBODEN vóór aanvraag", "value": "Handtekening / DocuSign", "note": "Ook een 'akkoord per WhatsApp of e-mail' vernietigt het recht op ISDE", "tone": "error"},
                        {"label": "VERBODEN vóór aanvraag", "value": "Aanbetaling / Inkoop", "note": "Elke financiële verbintenis of materiaalbestelling op klantnaam vooraf is fataal", "tone": "error"}
                    ],
                    "callout": "Houd de volgorde keihard: 1. Conceptofferte -> 2. RVO-indiening -> 3. Daarna pas tekenen."
                }
            },
            {
                "title": "4. Mag Je Tekenen Direct na Indienen of Wachten op Beschikking?",
                "durationSec": 70,
                "citation": "RVO ISDE Aanvraagproces (Stap 3 t/m 5)",
                "spokenText": (
                    "Een veelgestelde vraag uit de praktijk: moet mijn klant acht tot zestien weken wachten op de formele verleningsbrief voordat hij de installateur "
                    "mag laten starten? Het eerlijke antwoord is tweeledig. Juridisch gezien mag de klant tekenen zodra de aanvraag volledig is ingediend en je "
                    "het RVO-referentienummer in de mailbox hebt. Maar let op: zolang RVO nog niet heeft beschikt, loopt de klant risico op afwijzing als het "
                    "budget inmiddels op is — zoals eind 2026 — of als een model zonder meldcode technisch wordt afgekeurd. Bij krap budget dus bij voorkeur verlening afwachten."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Tijdslijn: Indiening versus Verleningsbeschikking",
                    "subheading": "Wanneer mag de handtekening gezet worden zonder subsidierisico?",
                    "items": [
                        {"label": "T = 0: Conceptofferte", "value": "Nog 0% verplichting", "note": "Alle specs en meldcode checken op ongetekende offerte", "tone": "neutral"},
                        {"label": "T = 1: Mijn RVO Indiening", "value": "Referentienummer", "note": "Vanaf dit tijdstip is aan het formele 'vooraf-vereiste' voldaan", "tone": "primary"},
                        {"label": "T = 1+ (Risicozone)", "value": "Tekenen op eigen risico", "note": "Alleen doen als budget zeker toereikend is en meldcode vaststaat", "tone": "warning"},
                        {"label": "T = 8–16 weken: Beschikking", "value": "100% Budgetgarantie", "note": "Subsidie is gereserveerd; start de 24-maanden realisatietermijn", "tone": "success"}
                    ],
                    "callout": "Zonder meldcode (>70 kW) of in een bijna lege pot (december): wacht de beschikking af vóór definitieve bestelling!"
                }
            },
            {
                "title": "5. Top-3 Valkuilen & December-Valstrik 2026",
                "durationSec": 75,
                "citation": "RVO.nl/isde/budget & Overgangsregels 2026-2027",
                "spokenText": (
                    "Rond de jaarwisseling van 2026 naar 2027 loert een extra gemene valstrik. Omdat het lucht-water kW-tarief in 2027 daalt van tweehonderdvijfentwintig "
                    "naar honderdtwintig euro, willen installateurs klanten nú nog in december een koopcontract laten tekenen om 'de 2026-prijzen te claimen'. "
                    "Maar voor zakelijke gebruikers werkt dat dodelijk verkeerd! Teken je in december 2026 en dien je pas in januari 2027 in, dan krijg je nul "
                    "euro ISDE. Bij zakelijke ISDE moet namelijk de aanvraag zélf in 2026 bij RVO liggen, nog vóórdat de handtekening wordt gezet."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "3 Dodelijke Valkuilen rond de Vooraf-Eis",
                    "subheading": "Speciale alertheid bij eindejaarsacties en mondelinge deals",
                    "items": [
                        {"label": "Valkuil 1 · Eindejaarscontract", "value": "Tekenen in dec, aanvraag jan", "note": "Levert 100% afwijzing op zakelijk (werkt alleen bij particuliere overgang!)", "tone": "error"},
                        {"label": "Valkuil 2 · Factuurdatum-mythe", "value": "'De factuur komt later'", "note": "RVO kijkt naar de opdracht-/koopdatum, niet naar factuur- of installatiedatum", "tone": "error"},
                        {"label": "Valkuil 3 · Vage e-mails", "value": "'Zet maar alvast in planning'", "note": "Een inkooporder of planningsbevestiging kan als bindende opdracht gelden", "tone": "warning"}
                    ],
                    "callout": "De particuliere overgangsregel ('kopen in 2026, installeren in 2027') geldt zakelijk alleen als je óók in 2026 aanvraagt vóór koop!"
                }
            },
            {
                "title": "6. Noodplan Als de Klant Toch al Getekend Heeft",
                "durationSec": 70,
                "citation": "Brochure EIA 2026 & Subvention Triageprotocol",
                "spokenText": (
                    "En wat als een klant ons belt en vrolijk zegt: we hebben gisteren getekend, kunnen jullie de ISDE even aanvragen? Blijf rustig, maar wees "
                    "direct glashelder: ISDE Zakelijk is helaas definitief voorbij, en geen enkel trucje met een aangepaste offertedatum is toegestaan — dat "
                    "is subsidiefraude. Maar je hebt wél één gouden reddingsboei: de EIA! Mits de klant winstbelasting betaalt, het apparaat op de Energielijst "
                    "staat en de besteldatum minder dan drie maanden oud is, kunnen we de investering vaak alsnog redden. Hoe dat precies werkt, leer je in Module 124."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Triage bij Aangetroffen Handtekening",
                    "subheading": "Nooit sjoemelen met data — schakel direct over naar de EIA-check",
                    "items": [
                        {"label": "1. Offerte antedateren?", "value": "STRIKT VERBODEN", "note": "Fraude-risico & RVO-controle op factuur/ordernummer; altijd weigeren", "tone": "error"},
                        {"label": "2. Check Besteldatum", "value": "< 3 maanden oud?", "note": "Is handtekening/opdracht jonger dan 3 kalendermaanden? Start EIA-triage!", "tone": "success"},
                        {"label": "3. Toets EIA-lijst 2026", "value": "Vpb/IB + Scop/R290", "note": "Check of model aan strengere Energielijst-code voldoet + min. € 2.500", "tone": "primary"},
                        {"label": "4. Procesverbetering", "value": "Teken-Stop in CRM", "note": "Borg dat volgende installaties bij deze klant altijd vóór order worden gemeld", "tone": "neutral"}
                    ],
                    "callout": "ISDE gemist door tekenen? Binnen 3 maanden na opdracht kan EIA nog tot ~10,3% netto redden!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Waarom moet een zakelijke gebruiker de ISDE-subsidie aanvragen vóórdat de koopovereenkomst wordt getekend, terwijl een woningeigenaar dit pas ná installatie doet?",
                "options": [
                    "Omdat zakelijke installateurs maar één keer per jaar offertes mogen uitbrengen",
                    "Vanwege het Europese staatssteunvereiste van 'stimulerend effect' (AGVV art. 6) dat alleen voor ondernemingen geldt",
                    "Omdat zakelijke warmtepompen altijd zonder meldcode worden ingediend",
                    "Omdat de Belastingdienst voor bedrijven de btw pas na aanvraag teruggeeft"
                ],
                "correct": 1,
                "explanation": "Ondernemingen vallen onder het EU-staatssteunrecht (AGVV), dat vereist dat subsidie voorafgaand aan de koopverplichting wordt aangevraagd zodat het stimulerend effect aantoonbaar is. Eigenaar-bewoners zijn geen onderneming in staatssteunzin.",
                "citation": "Verordening (EU) nr. 651/2014 (AGVV art. 6); RNES Titel 4.5"
            },
            {
                "question": "Een MKB-klant heeft op 18 november 2026 de offerte voor een zakelijke zonneboiler per e-mail met 'Akkoord, u kunt bestellen' bevestigd, maar er is nog geen factuur verstuurd en nog niets geïnstalleerd. Mag hij op 25 november 2026 nog ISDE Zakelijk aanvragen?",
                "options": [
                    "Ja, zolang de zonneboiler nog niet fysiek aan de muur hangt mag het altijd",
                    "Ja, zolang er nog geen aanbetaling van de bankrekening is afgeschreven",
                    "Nee, het e-mailakkoord is juridisch een koopverplichting vóór aanvraagdatum, wat leidt tot 100% afwijzing",
                    "Alleen als de installateur een nieuwe offerte met datum 26 november opmaakt"
                ],
                "correct": 2,
                "explanation": "Ook een schriftelijk of digitaal akkoord op een offerte geldt als het aangaan van een verplichting. Antedateren of opnieuw offreren is onrechtmatig; deze klant moet binnen 3 maanden na 18 november worden getoetst op EIA.",
                "citation": "RVO.nl/isde/zakelijke-gebruikers (Stappenplan)"
            },
            {
                "question": "Welke voorbereidingshandeling mag een bedrijf wél uitvoeren vóórdat de zakelijke ISDE-aanvraag bij RVO is ingediend?",
                "options": [
                    "Een bindende inkooporder met aanbetaling van 25% plaatsen om levertijd te verkorten",
                    "Een ongetekende conceptofferte opvragen, een technisch onderzoek doen en een omgevingsvergunning aanvragen",
                    "De warmtepomp alvast laten leveren in het magazijn zonder aan te sluiten",
                    "Een leasecontract voor de warmtepomp ondertekenen"
                ],
                "correct": 1,
                "explanation": "Vrijblijvende offertes opvragen, technisch vooronderzoek en het aanvragen van vergunningen (bij windturbines zelfs verplicht bij de aanvraag!) zijn geen aankoopverplichting en zijn vooraf toegestaan.",
                "citation": "RVO ISDE Stappenplan Zakelijk & Kleinschalige Windturbine"
            },
            {
                "question": "Een installateur belt op 20 december 2026: 'Als mijn zakelijke klant de offerte vóór 31 december tekent, mag hij dan in januari 2027 alsnog het hogere 2026-tarief bij RVO aanvragen?' Wat is je antwoord?",
                "options": [
                    "Ja, de overgangsregel geldt voor zowel particulieren als bedrijven",
                    "Nee, voor zakelijke gebruikers leidt tekenen in december en aanvragen in januari tot 100% afwijzing; hij moet ook in 2026 aanvragen vóór tekenen",
                    "Ja, mits de installateur de pomp vóór 1 maart 2027 oplevert",
                    "Alleen bij hybride warmtepompen onder 10 kW"
                ],
                "correct": 1,
                "explanation": "Bij zakelijke ISDE is het tekenen vóór aanvraag altijd fataal, én geldt het tarief van het aanvraagjaar. Wie in 2026 tekent en in 2027 pas ISDE aanvraagt, krijgt geen cent ISDE.",
                "citation": "RVO ISDE Zakelijke gebruikers & Tariefpeildatum"
            },
            {
                "question": "Wanneer mag een zakelijke klant — strikt juridisch gezien — de offerte voor zijn warmtepomp ondertekenen zonder het vooraf-vereiste te schenden?",
                "options": [
                    "Pas nadat de installatie volledig is betaald",
                    "Zodra de aanvraag digitaal is ingediend en de ontvangstbevestiging (met referentienummer) van RVO is ontvangen",
                    "Alleen op de dag dat de monteur langskomt",
                    "Drie maanden na plaatsing van de warmtepomp"
                ],
                "correct": 1,
                "explanation": "Formeel mag de verplichting worden aangegaan ná het moment van indienen bij Mijn RVO (bevestigd via referentienummer). Bij krap budget of apparaten zonder meldcode is het echter veiliger de formele verleningsbeschikking af te wachten.",
                "citation": "RVO ISDE Zakelijk (Stap 3 t/m 5)"
            },
            {
                "question": "Een klant ontdekt dat zijn bedrijfsleider twee weken geleden een zakelijke warmtepomp (€ 45.000) zonder voorafgaande ISDE-aanvraag heeft besteld. Wat is de juiste herstelactie van de adviseur?",
                "options": [
                    "De klant adviseren alsnog ISDE als particulier via zijn DigiD aan te vragen",
                    "De leverancier vragen de opdracht te annuleren en overmorgen opnieuw te factureren",
                    "Direct toetsen of de investering (binnen 3 maanden na besteldatum) voldoet aan de EIA-voorwaarden (Energielijst & Vpb/IB-winst)",
                    "De aanvraag onder DUMAVA indienen zonder de besteldatum te vermelden"
                ],
                "correct": 2,
                "explanation": "Wanneer zakelijke ISDE is verspeeld door voortijdig bestellen, vormt EIA binnen 3 maanden na de besteldatum het legale vangnet (mits de klant Vpb/IB-plichtig is en de installatie voldoet aan de Energielijst-eisen).",
                "citation": "Brochure EIA 2026; Subvention Herstelprotocol"
            }
        ],
        "onePager": [
            {"title": "De Hoofdregel", "body": "Particulier = achteraf (<24 mnd na installatie). Zakelijk = ALTIJD VOORAF (vóór tekenen offerte, opdrachtbevestiging of aanbetaling)."},
            {"title": "Waarom Zo Streng?", "body": "EU-staatssteunrecht (AGVV art. 6) eist 'stimulerend effect'. Een al aangegane koopverplichting maakt ISDE-subsidie wettelijk onmogelijk."},
            {"title": "Wat Telt als Tekenen?", "body": "Papieren handtekening, DocuSign, e-mail 'akkoord', mondelinge opdracht op factuur en iedere aanbetaling/bestelling op naam."},
            {"title": "Wat Mag Wél Vooraf?", "body": "Ongetekende conceptofferte opvragen, technisch advies, gebouwmeting en alvast een omgevingsvergunning aanvragen."},
            {"title": "Indienen vs. Beschikking", "body": "Na digitale RVO-bevestiging mag tekenen op eigen risico; na verlening (8–16 wkn) is budget 100% gereserveerd. Wacht bij krap budget of >70 kW."},
            {"title": "December-Valstrik 2026", "body": "Teken NOOIT in december 2026 om pas in januari 2027 ISDE aan te vragen. Ook de aanvraag zelf moet vóór opdracht in Mijn RVO staan."},
            {"title": "Geen Antedatering", "body": "Offertes aanpassen of kunstmatig annuleren/hertekenen is subsidiefraude; RVO controleert onderliggende factuur- en besteldata."},
            {"title": "Reddingsboei <3 Mnd", "body": "Al besteld? Check direct besteldatum! Binnen 3 kalendermaanden kan mogelijk nog naar EIA (40% aftrek) worden uitgeweken."}
        ]
    },
    {
        "id": 119,
        "code": "Module 119",
        "scheme": "ISDE",
        "track": "ISDE Zakelijk: Basis, Vooraf-Eis & Technieken",
        "level": "Basis",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Verplichte aanvraag VOORAF (zakelijk!)",
        "title": "Zakelijke Warmtepompen 2026: Typen, Thermisch Vermogen & RVO Meldcodelijst",
        "durationSec": 465,
        "durationLabel": "7:45",
        "estManualReadMin": 60,
        "teams": ["Vastgoed", "Wonen", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO ISDE: Warmtepomp zakelijke gebruikers 2026 & Meldcodelijst Warmtepompen",
        "legalBasis": "Regeling nationale EZK- en LNV-subsidies art. 4.5.2 & 4.5.3; Verordening (EU) 2024/573 (F-gassen)",
        "context": {
            "policyWhy": (
                "Ruimteverwarming en tapwater in bestaande bedrijfspanden leunen nog zwaar op aardgas. Via vaste normbedragen per kW thermisch vermogen "
                "versnelt ISDE de overstap naar hybride en all-electric warmtepompen. In 2026 scherpte RVO de regels gericht aan op milieuvriendelijke "
                "koudemiddelen (F-gassen), tweede units zonder dubbel startbedrag en volledige gasloosheid bij zakelijke lucht-waterwarmtepompen."
            ),
            "clientSignals": [
                "\"We plaatsen een grote VRF-airco of lucht-luchtwarmtepomp om onze werkplaats te verwarmen.\" -> Direct blokkeren voor ISDE: lucht-lucht is uitgesloten in ISDE (wel EIA code 211108!).",
                "\"In de folder van de fabrikant staat 8 kW, dus we rekenen 8 x € 225.\" -> Let op! RVO rekent uitsluitend met het geregistreerde subsidiabel vermogen op de Meldcodelijst (soms lager/hoger).",
                "\"We zetten drie identieke 12 kW lucht-waterunits naast elkaar op het dak.\" -> Let op de 2026-regel: alleen de 1e unit krijgt het € 1.025 startbedrag en € 200 A+++ bonus; unit 2 en 3 alleen € 225/kW!",
                "\"We willen een compacte split-warmtepomp met R410A (1,8 kg) plaatsen.\" -> Afgekeurd in 2026! Split lucht-water met <3 kg vulling en GWP >750 krijgt sinds 2026 geen ISDE meer.",
                "\"We houden de gasaansluiting naast onze all-electric lucht-waterwarmtepomp nog voor een gasheater in de loods.\" -> Pas op: zakelijke lucht-waterwarmtepompen vereisen bij vaststelling een netbeheerder-bevestiging voor verwijdering aardgasmeter (bodem/water-water niet!).",
                "\"De warmtepomp verwarmt uitsluitend ons bedrijfszwembad / wellnessbad.\" -> Afwijzing: ISDE vereist primair gebruik voor ruimteverwarming en/of warm tapwater."
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Meerdere Lucht-Water Units",
                    "title": "Kantoorpand (1998) met 1e hoofdunit (24 kW A+++) plus 2e unit bijgebouw (12 kW A+++)",
                    "sector": "Zakelijke Dienstverlening / Kantoor",
                    "investment": "€ 44.000 voor twee R290 monoblock lucht-waterwarmtepompen + aanvraag gasmeterverwijdering",
                    "calculation": "Unit 1 (24 kW A+++): € 1.025 + (24 x € 225) + € 200 = € 6.625. Unit 2 (12 kW): alleen 12 x € 225 = € 2.700 (geen 2e start/labelbonus in 2026!).",
                    "outcome": "€ 9.325 ISDE-subsidie toegekend (mits netbeheerder-bevestiging gasmeterverwijdering bij vaststelling wordt meegestuurd)."
                },
                {
                    "label": "Casus B · Bodemwarmtepomp met Behoud Gas",
                    "title": "Bistro/Hotel (1985) installeert 18 kW grond-waterwarmtepomp (meldcode)",
                    "sector": "Horeca & Recreatie",
                    "investment": "€ 49.000 incl. bodemlus (keuken houdt gasaansluiting voor fornuis)",
                    "calculation": "Grond-waterwarmtepomp (18 kW) met vaste meldcode (bijv. € 5.625 op Meldcodelijst). Geen verplichting om aardgasmeter weg te halen bij grond-water/water-water!",
                    "outcome": "€ 5.625 ISDE cash (plus mogelijkheid resterend budget/koken op gas zonder afwijzing bij vaststelling)."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Valkuil",
                    "title": "Aardgasmeter-verwijderingseisen bij zakelijke lucht-waterwarmtepomp negeren",
                    "risk": "Op de RVO-pagina voor zakelijke warmtepompen staat dat bij vaststelling van een lucht-waterwarmtepomp een netbeheerder-bevestiging nodig is dat de aardgasmeter is (of wordt) weggehaald. Blijft de gasmeter zitten, dan weigert RVO uitbetaling!",
                    "recovery": "Check vooraf of het pand volledig van het gas af gaat (kies bij behoud gasmeter voor keuken/proces een grond-water/water-waterwarmtepomp of check expliciet hybride-status op de Meldcodelijst/EIA)."
                },
                {
                    "rank": "#2 Valkuil",
                    "title": "Split-unit met hoog GWP-koudemiddel (<3 kg en GWP >750) offreren in 2026",
                    "risk": "Oudere voorraad split-warmtepompen met bijv. R410A (GWP 2088) en <3 kg vulling staan niet meer of vervallen op de 2026-lijst door EU-F-gassenregels.",
                    "recovery": "Specificeer op de offerte altijd R290 (propaan, GWP 3) of R32 (GWP 675) en controleer de actuele 2026 Meldcodelijst op KA-nummer."
                },
                {
                    "rank": "#3 Valkuil",
                    "title": "Subsidiabel vermogen verwarren met maximaal brochure-vermogen",
                    "risk": "Fabrikanten adverteren vaak met maximaal vermogen bij 7°C of bijverwarming (bijv. 16 kW), terwijl de Meldcodelijst Prated (bijv. 12 kW) hanteert. Dat scheelt 4 x € 225 = € 900 in je begroting.",
                    "recovery": "Reken offertes altijd door op basis van de exacte KA-meldcode in de maandelijkse RVO-download en noteer die KA-code in de offerte."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 · Type & Koudemiddel-Check",
                    "detail": "Bevestig dat het gaat om lucht-water, grond-water, water-water of warmtepompboiler (geen lucht-lucht!) en check koudemiddel GWP <= 750."
                },
                {
                    "step": "Stap 2 · KA-Meldcode Opzoeken",
                    "detail": "Zoek het exacte typenummer in de RVO Meldcodelijst Warmtepompen 2026, lees het officiële subsidiabel kW-vermogen en energieklasse (A++/A+++) af."
                },
                {
                    "step": "Stap 3 · Gasmeter & Bouwjaar Checken",
                    "detail": "Toets bouwjaar <2019 en bespreek bij lucht-water direct het netbeheerder-traject (mijnaansluiting.nl) voor verwijdering aardgasmeter."
                },
                {
                    "step": "Stap 4 · Staffeltoets bij Meerdere Units",
                    "detail": "Reken unit 1 met startbedrag (€ 1.025) + A+++ bonus (€ 200) en alle volgende lucht-waterunits uitsluitend tegen € 225/kW."
                }
            ],
            "nlBestPractice": (
                "Laat de installateur het exacte 7-karakter RVO-meldcodenummer (bijv. KA12345) letterlijk op de conceptofferte vermelden én check "
                "zelf de maandelijkse RVO Excel-lijst op subsidiabel vermogen, energielabel en koudemiddel GWP voordat je de aanvraag indient."
            ),
            "stackingLinks": [
                {"label": "Geen meldcode of >70 kW / cascade? Technische bewijslast", "relation": "Vervolgstap", "targetModuleId": 120},
                {"label": "Check alternatief: EIA Warmtepompen Gebouwen (code 211107/08)", "relation": "Alternatief", "targetModuleId": 8},
                {"label": "Vaststelling, inbedrijfsstelling & aardgasmeterbewijs", "relation": "Vervolgstap", "targetModuleId": 126}
            ]
        },
        "scenes": [
            {
                "title": "1. Welke Warmtepompen Wel en Niet in ISDE 2026?",
                "durationSec": 75,
                "citation": "RVO.nl/isde/zakelijke-gebruikers/warmtepomp",
                "spokenText": (
                    "Zakelijke warmtepompen vormen veruit het grootste deel van het zakelijke ISDE-budget: ruim dertig miljoen euro in 2026. "
                    "Welke types komen in aanmerking? Vier categorieën: lucht-waterwarmtepompen — zowel hybride als all-electric — grond-waterwarmtepompen, "
                    "water-waterwarmtepompen en warmtepompboilers voor tapwater. Wat categorisch buiten de ISDE valt, zijn lucht-luchtwarmtepompen, oftewel airco's "
                    "die warme lucht blazen in een hal of kantoor. Die moet je als adviseur direct ombuigen naar de EIA onder Energielijstcode 211108."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "4 Toegestane Warmtepomptypen (vs. 1 Uitsluiting)",
                    "subheading": "Alleen nieuwe toestellen in panden van vóór 1 januari 2019",
                    "items": [
                        {"label": "Lucht-water (Hybride/All-El.)", "value": "€ 1.025 + € 225/kW", "note": "Plus € 200 bonus bij A+++ (minimaal € 500 totaal)", "tone": "success"},
                        {"label": "Grond-water (Bodem)", "value": "Vaak € 4.200+", "note": "Hogere vaste bedragen per model op RVO Meldcodelijst", "tone": "success"},
                        {"label": "Water-water & WP-Boiler", "value": "Modelgebonden", "note": "WP-boiler ca. € 500–€ 950; water-water hoge kW-norm", "tone": "primary"},
                        {"label": "Lucht-lucht (Airco)", "value": "UITGESLOTEN", "note": "Nooit ISDE! Verwijs naar EIA code 211108 (>12 kW, SCOP >= 4,0)", "tone": "error"}
                    ],
                    "callout": "ISDE eist ruimteverwarming en/of tapwater; zwembadverwarming of pure koeling is uitgesloten."
                }
            },
            {
                "title": "2. De 2026-Formule: Eerste vs. Tweede Warmtepomp",
                "durationSec": 80,
                "citation": "RVO ISDE: Wat is er gewijzigd vanaf 2026",
                "spokenText": (
                    "Voor lucht-waterwarmtepompen hanteert RVO in 2026 een vernieuwde formule. Voor de eerste unit krijg je duizendvijfentwintig euro "
                    "startbedrag, plus tweehonderdvijfentwintig euro voor iedere kilowatt al vanaf de eerste kilowatt, en tweehonderd euro labelbonus bij A+++. "
                    "Let op de grote versobering sinds 2026 bij meerdere toestellen: installeert een bedrijf een tweede of derde lucht-waterwarmtepomp, "
                    "dan vervallen het startbedrag en de labelbonus volledig! Die vervolgunits ontvangen uitsluitend tweehonderdvijfentwintig euro per kilowatt."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekenvoorbeeld Lucht-Water 2026 (1e vs. 2e Unit)",
                    "subheading": "Let op: startbedrag (€ 1.025) en A+++ bonus (€ 200) zijn eenmalig",
                    "items": [
                        {"label": "1e unit: 10 kW A+++", "value": "€ 3.475", "note": "€ 1.025 start + (10 x € 225) + € 200 labelbonus", "tone": "success"},
                        {"label": "2e unit: 10 kW A+++", "value": "€ 2.250", "note": "Nieuw 2026: alleen 10 x € 225/kW (scheelt € 1.225!)", "tone": "warning"},
                        {"label": "Minimum bij toekenning", "value": "€ 500", "note": "Elke goedgekeurde (hybride) warmtepomp krijgt min. € 500", "tone": "primary"},
                        {"label": "Vooruitblik 2027", "value": "€ 120 / kW", "note": "In 2027 daalt kW-tarief lucht-water met € 105/kW (bodem blijft gelijk)", "tone": "neutral"}
                    ],
                    "callout": "Zelfs als de 1e unit al in 2025 subsidie kreeg, ontvangt een 2e lucht-waterunit in 2026 geen startbedrag!"
                }
            },
            {
                "title": "3. Hoe Gebruik Je de RVO Meldcodelijst?",
                "durationSec": 75,
                "citation": "RVO.nl/isde/meldcodelijsten",
                "spokenText": (
                    "Hoe voorkom je verrassingen over het exacte bedrag? Raadpleeg altijd de maandelijkse RVO Meldcodelijst Warmtepompen. Daarin staan "
                    "ruim drieduizend driehonderd goedgekeurde toestellen tot zeventig kilowatt met een eigen KA-code. Waarom is die lijst heilig? "
                    "Omdat RVO uitsluitend rekent met het 'subsidiabel vermogen' dat achter die meldcode staat — en dat is vaak anders dan het piekvermogen "
                    "op de marketingfolder van de fabrikant! Zet de KA-meldcode dus altijd letterlijk op de ongetekende offerte van de installateur."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "De RVO Meldcodelijst (KA-Codes) Slim Gebruiken",
                    "subheading": "3.298+ vooraf getoetste modellen tot en met 70 kWth",
                    "items": [
                        {"label": "Snelle zekerheid", "value": "Code KAxxxxx", "note": "Bij bekende meldcode hoef je géén technische dossiers op te sturen", "tone": "success"},
                        {"label": "Subsidiabel kWth", "value": "Prated-norm RVO", "note": "Brochure-kW wijkt vaak af; alleen de kolom 'Vermogen' op de RVO-lijst telt", "tone": "warning"},
                        {"label": "Combinatie binnen/buiten", "value": "Exact typenummer", "note": "Check of zowel buitenunit als binnenunit (hydrobox) exact matchen", "tone": "primary"},
                        {"label": "Niet op lijst (>70 kW)?", "value": "Code 'Overig'", "note": "Aanvraag blijft mogelijk met volledige ErP-fiche (zie Module 120)", "tone": "neutral"}
                    ],
                    "callout": "Aan een oude gedownloade Excel-lijst kun je geen rechten ontlenen; check altijd live vóór indienen."
                }
            },
            {
                "title": "4. Nieuw in 2026: F-Gassen Eis (<3 kg & GWP >750)",
                "durationSec": 75,
                "citation": "RVO ISDE Warmtepomp & Artikel 4.5.2 RNES (F-gassen 2026)",
                "spokenText": (
                    "Per één januari 2026 is een strenge Europese milieu-eis ingegaan die je op elke offerte moet controleren. Split lucht-waterwarmtepompen "
                    "met een koudemiddelvulling onder drie kilogram én een Global Warming Potential hoger dan zevenhonderdvijftig komen niet meer in aanmerking "
                    "voor ISDE. Concreet betekent dit dat oudere split-units op het koudemiddel R410A, met een GWP van ruim tweeduizend, zijn geschrapt. "
                    "Systemen op propaan R290 met GWP drie, of R32 met GWP zeshonderdvijfenzeventig, blijven in 2026 wél subsidiabel."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Koudemiddel-Filter 2026 (F-Gassenverordening)",
                    "subheading": "Geen ISDE meer voor split lucht-water met <3 kg en GWP >750",
                    "items": [
                        {"label": "R290 (Propaan)", "value": "GWP = 3 · WEL ISDE", "note": "Natuurlijk koudemiddel; ook vereist voor veel EIA-codes (halogeenvrij!)", "tone": "success"},
                        {"label": "R32", "value": "GWP = 675 · WEL ISDE", "note": "Onder grens van 750 in 2026 (let op: voor EIA 211107 vaak uitgesloten!)", "tone": "primary"},
                        {"label": "R410A (<3 kg split)", "value": "GWP = 2.088 · GEEN ISDE", "note": "Uitlopende voorraadmodellen; sinds 1 jan 2026 afgekeurd voor ISDE", "tone": "error"}
                    ],
                    "callout": "Let bij R290 propaan-toestellen ook op verplichte veiligheidscertificering van de monteur (BRL 100 / propaan)!"
                }
            },
            {
                "title": "5. Zakelijke Aardgasmeter-Eis bij Lucht-Water",
                "durationSec": 80,
                "citation": "RVO ISDE: Warmtepomp zakelijke gebruikers & Wijzigingen 2026",
                "spokenText": (
                    "Let bij zakelijke aanvragen heel scherp op de aardgasmeter-voorwaarde! Op de RVO-voorwaardenpagina voor zakelijke warmtepompen staat "
                    "dat je bij de vaststellingsaanvraag van een lucht-waterwarmtepomp een bevestiging van de netbeheerder moet meesturen dat de aardgasmeter "
                    "is weggehaald of wordt weggehaald. Een belangrijke versoepeling in 2026: een aanvraagbevestiging van de netbeheerder volstaat al, zodat "
                    "je niet maanden hoeft te wachten op je geld. Voor grond-water- en water-waterwarmtepompen geldt die gasmeter-eis overigens niet!"
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Aardgasmeter Verwijderen bij Zakelijke Vaststelling",
                    "subheading": "Cruciaal verschil tussen lucht-water en bodem-/water-waterwarmtepompen",
                    "items": [
                        {"label": "Lucht-water (Zakelijk)", "value": "Gasmeter weg!", "note": "Bevestiging netbeheerder bij vaststelling verplicht (2026: aanvraag volstaat)", "tone": "warning"},
                        {"label": "Grond-water / Water-water", "value": "Vrijgesteld", "note": "Voor bodem- en water-watersystemen geldt de gasmeter-eis NIET", "tone": "success"},
                        {"label": "Proces/Keuken nog op gas?", "value": "Risico afwijzing", "note": "Kan gasmeter niet weg? Kies grond-water of wijk uit naar EIA (geen gasmeter-eis!)", "tone": "error"}
                    ],
                    "callout": "Kan een restaurant of bedrijfshal zijn gasmeter niet opzeggen? Check dan direct EIA of bodemwarmte!"
                }
            },
            {
                "title": "6. Checklist Warmtepomp-Intake",
                "durationSec": 80,
                "citation": "RVO ISDE Meldcodelijst & Stappenplan",
                "spokenText": (
                    "Laten we de warmtepomp-intake in vier heldere controles samenvatten. Eén: controleer het type — geen lucht-lucht airco — en toets of "
                    "het koudemiddel voldoet aan de 2026 GWP-grens. Twee: zoek het exacte model op in de actuele RVO Meldcodelijst en reken met het "
                    "subsidiabel kW-vermogen. Drie: toets bij meerdere units de versobering voor een tweede lucht-waterpomp. En vier: bespreek vóóraf of "
                    "de aardgasmeter weg kan. Zit jouw klant boven de zeventig kilowatt zonder meldcode? Dan pakken we direct door naar Module 120."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4 Checks Vóór Indiening Zakelijke Warmtepomp",
                    "subheading": "Voorkom technische afkeuring of verrassingen bij uitbetaling",
                    "items": [
                        {"label": "1. Type & GWP <= 750", "value": "Geen R410A split / airco", "note": "Alleen lucht-water, grond-water, water-water of warmtepompboiler", "tone": "primary"},
                        {"label": "2. KA-Code in offerte", "value": "Subsidiabel kWth", "note": "Check live Meldcodelijst op modelmatch en label (A++ vs A+++)", "tone": "success"},
                        {"label": "3. Multi-unit & Gasmeter", "value": "1e vs 2e + Netbeheerder", "note": "Startbedrag maar 1x; bij lucht-water vooraf verwijdering gasmeter plannen", "tone": "warning"},
                        {"label": "4. >70 kW of Ontbreekt?", "value": "Route 'Overig'", "note": "Lever ErP-productfiche & EN 14825 mee (volgende module)", "tone": "neutral"}
                    ],
                    "callout": "Meldcode bekend? Dan staat het normbedrag vast. Geen meldcode? Zorg voor waterdichte ErP-bewijslast!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Een bedrijf koopt voor zijn kantoorpand (bouwjaar 2002) twee identieke lucht-waterwarmtepompen van elk 8 kW (energielabel A+++) in één project in 2026. Hoeveel ISDE-subsidie ontvangt het bedrijf in totaal?",
                "options": [
                    "€ 6.050 (2 x € 3.025)",
                    "€ 4.825 (€ 3.025 voor de 1e unit + € 1.800 voor de 2e unit)",
                    "€ 3.600 (16 kW x € 225 zonder startbedrag)",
                    "€ 5.025 (€ 3.025 + € 2.000)"
                ],
                "correct": 1,
                "explanation": "Sinds 2026 geldt voor de 1e lucht-waterwarmtepomp € 1.025 start + 8 x € 225 + € 200 (A+++) = € 3.025. Voor de 2e (en volgende) lucht-waterwarmtepomp gelden het startbedrag en de A+++ bonus niet meer: alleen 8 x € 225 = € 1.800. Totaal € 4.825.",
                "citation": "RVO ISDE: Wat is er gewijzigd vanaf 2026"
            },
            {
                "question": "Een distributiecentrum wil zijn bedrijfshal van 2.000 m² verwarmen met drie zware lucht-luchtwarmtepompen (airco/dakunits, totaal 60 kW). Welke regeling past in 2026?",
                "options": [
                    "ISDE Zakelijk, want elke warmtepomp voor ruimteverwarming telt mee",
                    "ISDE is uitgesloten voor lucht-luchtwarmtepompen; schakel over naar EIA (code 211108, SCOP >= 4,0)",
                    "Zowel ISDE als EIA zijn mogelijk als het pand vóór 2019 is gebouwd",
                    "Alleen DUMAVA omdat het om een grote hal gaat"
                ],
                "correct": 1,
                "explanation": "Lucht-luchtwarmtepompen (airco-systemen) zijn categorisch uitgesloten van ISDE. Voor bestaande bedrijfsgebouwen is wél EIA mogelijk onder Energielijstcode 211108 (>12 kW, SCOP >= 4,0).",
                "citation": "RVO ISDE Warmtepomp & Energielijst 2026 code 211108"
            },
            {
                "question": "Welke split lucht-waterwarmtepomp is per 1 januari 2026 uitgesloten van ISDE-subsidie?",
                "options": [
                    "Een monoblock warmtepomp met 1,5 kg propaan (R290, GWP 3)",
                    "Een split lucht-waterwarmtepomp met een koudemiddelvulling onder 3 kg en een GWP hoger dan 750 (zoals R410A)",
                    "Een grond-waterwarmtepomp met R32 (GWP 675)",
                    "Een split-warmtepomp met een thermisch vermogen boven 15 kW"
                ],
                "correct": 1,
                "explanation": "Door Europese F-gassenregels vervalt per 2026 de ISDE-subsidie voor split lucht-waterwarmtepompen met een vulgewicht < 3 kg én GWP > 750 (bijv. R410A met GWP 2088). R290 (GWP 3) en R32 (GWP 675) blijven toegestaan.",
                "citation": "RVO ISDE: Wat is er gewijzigd vanaf 2026; art. 4.5.2 RNES"
            },
            {
                "question": "Op de brochure van een warmtepomp staat '10 kW nominaal vermogen', maar in de RVO Meldcodelijst staat achter de KA-code een subsidiabel vermogen van 8 kW vermeld. Met welk vermogen rekent RVO het ISDE-bedrag uit?",
                "options": [
                    "Met de 10 kW uit de officiële fabrikantenbrochure",
                    "Met het gemiddelde (9 kW)",
                    "Uitsluitend met het geregistreerde subsidiabel vermogen van 8 kW op de RVO Meldcodelijst",
                    "De installateur mag op de factuur 10 kW invullen zodat het hogere bedrag geldt"
                ],
                "correct": 2,
                "explanation": "RVO bepaalt het normbedrag uitsluitend aan de hand van het officieel getoetste en geregistreerde subsidiabel vermogen (Prated) achter de meldcode op de Meldcodelijst, nooit op basis van marketingvermogens.",
                "citation": "RVO ISDE Meldcodelijst Warmtepompen"
            },
            {
                "question": "Wat geldt sinds 2026 bij de vaststellingsaanvraag van een zakelijke lucht-waterwarmtepomp ten aanzien van de aardgasmeter?",
                "options": [
                    "De aardgasmeter moet altijd fysiek zijn verwijderd vóór de aanvraag wordt ingediend",
                    "Er is een netbeheerder-bevestiging vereist dat de gasmeter is weggehaald of wordt weggehaald (aanvraagbevestiging volstaat in 2026); voor grond-water/water-water geldt dit niet",
                    "Voor zakelijke gebruikers geldt geen enkele eis rondom de aardgasmeter",
                    "Alleen stichtingen hoeven hun gasmeter te verwijderen"
                ],
                "correct": 1,
                "explanation": "Bij vaststelling van een zakelijke lucht-waterwarmtepomp vraagt RVO een bevestiging van de netbeheerder dat de gasmeter is/wordt weggehaald (sinds 2026 volstaat de aanvraagbevestiging). Voor water-water en grond-waterwarmtepompen geldt deze eis niet.",
                "citation": "RVO ISDE Warmtepomp zakelijke gebruikers & Wijzigingen 2026"
            },
            {
                "question": "Een recreatiebedrijf wil met ISDE-subsidie een nieuwe lucht-waterwarmtepomp aanschaffen die uitsluitend bedoeld is om het buitenzwembad op 28°C te houden. Komt deze investering in aanmerking?",
                "options": [
                    "Ja, zolang het toestel een A+++ label en een meldcode heeft",
                    "Nee, ISDE-warmtepompen moeten bestemd zijn voor ruimteverwarming en/of warm tapwater in/aan het gebouw",
                    "Ja, maar alleen met een verlaagd tarief van € 100 per kW",
                    "Alleen als er ook een zonneboiler bij wordt gekocht"
                ],
                "correct": 1,
                "explanation": "ISDE ondersteunt uitsluitend warmtepompen voor ruimteverwarming en/of bereiding van warm tapwater voor gebouwen. Toestellen voor proceswarmte, koeling of zwembadverwarming zijn uitgesloten.",
                "citation": "Regeling nationale EZK- en LNV-subsidies art. 4.5.2; RVO ISDE"
            }
        ],
        "onePager": [
            {"title": "Toegestane Typen", "body": "Lucht-water (hybride/all-electric), grond-water (bodem), water-water en warmtepompboiler. GEEN lucht-lucht (airco -> EIA 211108)."},
            {"title": "2026 Formule Lucht-Water", "body": "1e unit: € 1.025 start + € 225/kW (vanaf 1e kW!) + € 200 bij A+++ (min. € 500). 2e+ unit: alleen € 225/kW (geen start/labelbonus!)."},
            {"title": "Bodem & Water-Water", "body": "Productgebonden hogere bedragen op Meldcodelijst (vaak € 4.200+); ook vrijgesteld van aardgasmeter-verwijderingseis."},
            {"title": "Meldcodelijst (KA-code)", "body": "Ca. 3.300 codes (t/m 70 kW). Altijd rekenen met 'subsidiabel vermogen' op de RVO-lijst, niet met folder-piekvermogen!"},
            {"title": "F-Gassen Eis 2026", "body": "GEEN ISDE meer voor split lucht-waterwarmtepompen met <3 kg vulling én GWP >750 (R410A valt af; R290/R32 wel toegestaan)."},
            {"title": "Gasmeter-Eis Zakelijk", "body": "Bij vaststelling lucht-water: netbeheerder-bevestiging verwijdering gasmeter (2026: aanvraag volstaat). Geldt niet voor grond-/water-water."},
            {"title": "Gebouw & Toepassing", "body": "Bouwjaar pand <1-1-2019 (of vergunning <1-7-2018). Uitsluitend ruimteverwarming en/of warm tapwater (geen zwembad/pure koeling)."},
            {"title": "Vooruitblik 2027", "body": "Voornemen 2027: lucht-water daalt naar € 120/kW (A+++ wordt € 250 + € 200 slim-bonus). Indienen in 2026 = 2026-tarieven!"}
        ]
    }
])

MODULES.extend([
    {
        "id": 120,
        "code": "Module 120",
        "scheme": "ISDE",
        "track": "ISDE Zakelijk: Basis, Vooraf-Eis & Technieken",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Verplichte aanvraag VOORAF (zakelijk!)",
        "title": "Warmtepompen Zonder Meldcode: Technische Bewijslast, Productfiche & Berekening",
        "durationSec": 470,
        "durationLabel": "7:50",
        "estManualReadMin": 65,
        "teams": ["Vastgoed", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO ISDE: Warmtepomp zakelijke gebruikers (>70 kW & cascade-installaties) & ErP-documentatie",
        "legalBasis": "Regeling nationale EZK- en LNV-subsidies art. 4.5.2 & 4.5.3; EU Ecodesign Verordening 813/2013 & 811/2013",
        "context": {
            "policyWhy": (
                "De RVO Meldcodelijst is geoptimaliseerd voor seriematige toestellen tot en met 70 kW. Grotere utiliteitsgebouwen, agrarische loodsen "
                "en productiehallen vereisen echter zwaardere warmtepompen (>70 kW) of gekoppelde cascade-opstellingen tot 500 kW. "
                "Via de maatwerkroute zonder meldcode ('Overig') houdt RVO de poort open voor maatwerk, mits de aanvrager vooraf sluitend Europees testbewijs aanlevert."
            ),
            "clientSignals": [
                "\"Onze nieuwe industriële warmtepomp is 95 kW en staat nergens op de RVO Meldcodelijst.\" -> Perfecte kandidaat voor 'Overig / geen meldcode' met ErP-productfiche & EN 14825 rapport!",
                "\"We koppelen zes modulaire R290-units van 40 kW in één cascade-opstelling (240 kW).\" -> Gebruik de RVO ISDE-rekentool voor cascade-installaties (tot 500 kW totaal vermogen).",
                "\"De fabrikant heeft alleen een Nederlandstalige commerciële flyer met COP 4,8.\" -> Onvoldoende! RVO eist een officiële ErP-productfiche en testnorm EN 14825 / EN 14511.",
                "\"We bestellen de 110 kW machine vast want de levertijd is vijf maanden, en vragen straks na oplevering wel om de beoordeling.\" -> Fataal! Ook zonder meldcode geldt zakelijk keihard: VOORAF aanvragen.",
                "\"Dit gloednieuwe type is 32 kW en komt pas over drie maanden op de meldcodelijst.\" -> Wacht indien mogelijk op meldcode-opname, of dien nu in als 'Overig' met compleet ErP-dossier.",
                "\"Onze 85 kW chiller wordt vooral gebruikt voor proceskoeling met bijverwarming als bijproduct.\" -> Risico afwijzing: ISDE vereist primair ruimteverwarming of warm tapwater (proceskoeling -> EIA)."
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Groot Vermogen (>70 kW)",
                    "title": "Tuincentrum & kassenbedrijf met 110 kW lucht-waterwarmtepomp zonder meldcode",
                    "sector": "Agrarisch / Tuinbouw & Retail (BV)",
                    "investment": "€ 128.000 excl. btw (vervanging gas-gestookte winkelverwarming, bouwjaar 2006)",
                    "calculation": "Geen meldcode want >70 kW. Productfiche toont Prated = 105 kW bij A7/W35, ηs = 162% (A++ equivalent), propaan R290. ISDE schatting: € 1.025 + (105 x € 225) = € 24.650.",
                    "outcome": "€ 24.650 ISDE-subsidie verleend na individuele technische toetsing; klant wachtte op verleningsbeschikking vóór tekenen!"
                },
                {
                    "label": "Casus B · Cascade-Opstelling (<500 kW)",
                    "title": "Kantoorverzamelgebouw met cascade van 4 x 50 kW (200 kW totaal) propaan-units",
                    "sector": "Commercieel Vastgoed",
                    "investment": "€ 235.000 incl. buffervaten en hydraulische verdeler (aansluiting gasmeter vervalt)",
                    "calculation": "Individuele units 50 kW staan wél of niet op lijst; gekoppeld in één cascadesysteem (200 kW < 500 kW grens). 1e unit € 1.025 + € 200 + (50 x € 225) = € 12.475; units 2–4: 150 x € 225 = € 33.750.",
                    "outcome": "Totaal € 46.225 ISDE-indicatie (direct vergelijken met EIA over € 235.000 totaalbudget in Module 123!)."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Valkuil",
                    "title": "Verkoopbrochure uploaden in plaats van een erkend ErP / EN 14825 testdocument",
                    "risk": "Commerciële brochures geven vaak een eenpunts-COP (bijv. +7°C/+35°C) zonder seizoensrendement ηs of Prated. RVO wijst aanvragen zonder officiële testdata zonder pardon af.",
                    "recovery": "Eis bij de fabrikant of importeur vóór indiening de verplichte EU-Ecodesign Productfiche (Verordening 813/2013) en het EN 14825/EN 14511 testblad op."
                },
                {
                    "rank": "#2 Valkuil",
                    "title": "Tekenen vóórdat de individuele RVO-toets is afgerond",
                    "risk": "Bij toestellen zonder meldcode is de kans op afwijzing (bijv. nét te lage ηs of verkeerd testpunt 55°C i.p.v. 35°C) veel groter. Heb je al getekend na indiening, dan verlies je zowel ISDE als tijd.",
                    "recovery": "Neem in de conceptofferte een ontbindende voorwaarde op ('onder voorbehoud van ISDE-subsidieverlening') of wacht de 8–16 weken beschikking af."
                },
                {
                    "rank": "#3 Valkuil",
                    "title": "Cascade > 500 kW indienen of EIA-alternatief over het hoofd zien",
                    "risk": "Boven 500 kW cascadevermogen stopt het standaard RVO-rekentoolbereik, en bij dure leidingwerken/grondboringen rond >70 kW kan 40% EIA over de totaalprijs soms hoger zijn dan ISDE.",
                    "recovery": "Draai vóór indiening altijd zowel de RVO ISDE-rekentool als de netto EIA-vergelijking (Module 123) door op basis van Prated en totale CAPEX."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 · Dossier Compleet-Eis Fabrikant",
                    "detail": "Vraag vóór aanvraag: ErP-productfiche (813/2013), EN 14825/14511 rapport, koudemiddelgegevens (kg & GWP) en hydraulisch cascadeschema."
                },
                {
                    "step": "Stap 2 · Rendement & Prated Verifiëren",
                    "detail": "Controleer of de seizoensruimteverwarmingsefficiëntie (ηs) minimaal voldoet aan de ISDE-drempels voor A++ / A+++ (laag- en middentemperatuur)."
                },
                {
                    "step": "Stap 3 · Rekentool & Casusvergelijking",
                    "detail": "Bereken het verwachte normbedrag met de officiële RVO ISDE-rekentool (voor losse >70 kW of cascades t/m 500 kW) en vergelijk met EIA."
                },
                {
                    "step": "Stap 4 · Beschikking Afwachten",
                    "detail": "Dien in via code 'Overig' in Mijn RVO, beantwoord eventuele technische vragenbrieven binnen termijn en teken bij voorkeur pas ná verlening."
                }
            ],
            "nlBestPractice": (
                "Laat de leverancier bij elke >70 kW aanvraag een vooraf ingevuld technisch verificatievel tekenen met Prated (kW), ηs (%), SCOP bij 35°C en 55°C, "
                "koudemiddel GWP en EN 14825 testnorm — en bouw waar mogelijk een 'subsidievoorbehoud' in de koopovereenkomst."
            ),
            "stackingLinks": [
                {"label": "Basisregels warmtepompen & Meldcodelijst (t/m 70 kW)", "relation": "Vervolgstap", "targetModuleId": 119},
                {"label": "Alternatief bij >70 kW: EIA Warmtepompen Gebouwen", "relation": "Alternatief", "targetModuleId": 8},
                {"label": "Exact rekenmodel: ISDE cash vs. 40% EIA-aftrek", "relation": "Vervolgstap", "targetModuleId": 123}
            ]
        },
        "scenes": [
            {
                "title": "1. Wanneer Heeft een Warmtepomp Geen Meldcode?",
                "durationSec": 75,
                "citation": "RVO.nl/isde/zakelijke-gebruikers/warmtepomp (>70 kW)",
                "spokenText": (
                    "De RVO Meldcodelijst bevat ruim drieduizend warmtepompen, maar in de zakelijke praktijk kom je geregeld installaties tegen zónder meldcode. "
                    "Dat gebeurt vooral in drie situaties: bij grote utiliteits- en industriewarmtepompen boven zeventig kilowatt thermisch vermogen, bij gekoppelde "
                    "cascade-installaties tot vijfhonderd kilowatt, en bij gloednieuwe modellen of maatwerkoplossingen die fabrikanten nog niet op de lijst "
                    "hebben aangemeld. Goed nieuws: ook zonder meldcode kun je ISDE aanvragen — maar de bewijslast ligt dan volledig bij jou als adviseur."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Warmtepompen Zonder Meldcode: 3 Scenario's",
                    "subheading": "Indienen via 'Overig' met individuele technische beoordeling door RVO",
                    "items": [
                        {"label": "Grote Units (>70 kW)", "value": "Individuele toets", "note": "Staan vrijwel nooit op de standaard Meldcodelijst", "tone": "primary"},
                        {"label": "Cascade-systemen", "value": "Tot 500 kW totaal", "note": "Meerdere verbonden warmtepompen in één hydraulisch systeem", "tone": "success"},
                        {"label": "Nieuwe / Maatwerk Modellen", "value": "< 70 kW zonder KA", "note": "Fabrikant wacht nog op opname, of specialistische water-waterunit", "tone": "warning"},
                        {"label": "Doorlooptijd & Risico", "value": "8–16 weken toets", "note": "RVO beoordeelt technisch dossier; onvolledig = directe afwijzing", "tone": "error"}
                    ],
                    "callout": "Zonder meldcode geldt géén vooraf gegarandeerd normbedrag: pas na verleningsbrief staat het vast."
                }
            },
            {
                "title": "2. De Verplichte Technische Documentatie (ErP & EN 14825)",
                "durationSec": 85,
                "citation": "RVO ISDE Warmtepomp (Documentatie zonder meldcode); EU 813/2013",
                "spokenText": (
                    "Wat moet je direct bij de aanvraag uploaden als een warmtepomp niet op de meldcodelijst staat? Verreweg de meeste afwijzingen ontstaan "
                    "doordat adviseurs alleen een gelikte verkoopbrochure meesturen. RVO eist keiharde Europese testbewijzen: ten eerste de officiële "
                    "Ecodesign-productfiche volgens Verordening achthonderddertien tweeduizenddertien, ten tweede technische testbladen conform norm EN "
                    "veertienduizend achthonderdvijfentwintig en veertienduizend vijfhonderdelf, met daarop het nominale thermisch vermogen Prated en de "
                    "seizoensrendementen SCOP en èta-s bij vijfendertig en vijfenvijftig graden."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Verplicht Technisch Dossier bij Route 'Overig'",
                    "subheading": "Upload alle 4 documenten direct bij indiening in Mijn RVO",
                    "items": [
                        {"label": "1. ErP-Productfiche", "value": "EU 813/2013 & 811/2013", "note": "Toont Prated, seizoensenergie-efficiëntie (ηs) en energieklasse", "tone": "success"},
                        {"label": "2. Testnorm-Datasheet", "value": "EN 14825 & EN 14511", "note": "Onafhankelijke vermogens- en SCOP-data bij A7/W35, A-7/W35 of B0/W35", "tone": "primary"},
                        {"label": "3. Koudemiddel-Spec", "value": "Type, kg & GWP", "note": "Verplicht voor toetsing 2026 F-gasseneis (<3 kg split max. GWP 750)", "tone": "warning"},
                        {"label": "4. Principe- & Systeemschets", "value": "Functie & Doel", "note": "Bewijst ruimteverwarming/tapwater en koppeling bij cascades", "tone": "neutral"}
                    ],
                    "callout": "Let op boven 70 kW: ErP-labelplicht stopt bij 70 kW, dus RVO toetst op basis van EN 14825 / ηs!"
                }
            },
            {
                "title": "3. Berekening van Prated, Label-Equivalent & Cascade",
                "durationSec": 80,
                "citation": "RVO ISDE Rekentool & Warmtepompen >70 kW",
                "spokenText": (
                    "Hoe rekent RVO het subsidiebedrag uit wanneer een toestel boven de zeventig kilowatt geen energielabelsticker heeft? RVO kijkt naar "
                    "het genormaliseerde thermisch vermogen Prated op het testrapport bij gemiddeld Europees klimaat, en toetst of het seizoensrendement "
                    "èta-s overeenkomt met minimaal de wettelijke eisen voor energieklasse A plus plus. Bij gekoppelde cascade-installaties tot vijfhonderd "
                    "kilowatt rekent de RVO ISDE-rekentool het hele systeem door: één keer het startbedrag plus tweehonderdvijfentwintig euro per kilowatt voor alle aangesloten units."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekenmethodiek >70 kW & Cascade (tot 500 kW)",
                    "subheading": "RVO rekent met Prated en seizoensrendement ηs, niet met piekvermogen",
                    "items": [
                        {"label": "1. Grondslag vermogen", "value": "Prated (kWth)", "note": "Nominaal ontwerpvermogen bij gemiddeld klimaat (EN 14825)", "tone": "primary"},
                        {"label": "2. Rendementstoets", "value": "ηs -> A++ / A+++", "note": "Min. drempelruimteverwarming behalen; hoge ηs geeft A+++-opslag", "tone": "success"},
                        {"label": "3. Cascade-cap (2026)", "value": "Max. 500 kW totaal", "note": "Verbonden toestellen in 1 systeem via RVO-rekentool berekenen", "tone": "primary"},
                        {"label": "4. Startbedrag in cascade", "value": "Slechts 1x € 1.025", "note": "Volgende lucht-waterunits in cascade alleen € 225/kW (geen extra start)", "tone": "warning"}
                    ],
                    "callout": "Een verkeerde aanvoertemperatuur (55°C i.p.v. 35°C) kan ηs onder de drempel trekken: check beide waarden!"
                }
            },
            {
                "title": "4. Praktijkduel: ISDE >70 kW vs. EIA Warmtepomp (211107)",
                "durationSec": 75,
                "citation": "Brochure EIA Energielijst 2026 & RVO ISDE Rekentool",
                "spokenText": (
                    "Bij systemen boven zeventig kilowatt moet je als Subvention-specialist altijd twee knoppen naast elkaar leggen: ISDE via route Overig "
                    "óf EIA onder code tweehonderdelf honderdzeven. Want bij grote vermogens zijn de kosten van buffervaten, leidingwerk, regeltechniek "
                    "en eventuele bronboringen enorm hoog. De EIA geeft veertig procent aftrek over de héle installatie tot tweeduizend euro per kilowatt. "
                    "De ISDE kijkt alleen naar het kale warmtepompvermogen. Bij hoge winstbelasting en hoge installatiekosten wint EIA daarom verrassend vaak!"
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Grote Warmtepomp (>70 kW): Wanneer ISDE vs. EIA?",
                    "subheading": "Vergelijk kale apparaatnorm (ISDE) met integrale projectkosten (EIA)",
                    "items": [
                        {"label": "ISDE wint vaak bij", "value": "Hoge kW / Lage CAPEX", "note": "Compacte lucht-water >70 kW, lage winst, of Vpb-vrijgestelde partij", "tone": "success"},
                        {"label": "EIA wint vaak bij", "value": "Bodem / Veel leidingwerk", "note": "Dure bronboringen/buffervaten/verdelers vallen wél onder EIA (25,8% Vpb)", "tone": "primary"},
                        {"label": "Technisch verschil", "value": "Halogeenvrij vs. R32", "note": "EIA 211107 eist halogeenvrij (R290) + SCOP >=4,0; ISDE accepteert R32 ook", "tone": "warning"}
                    ],
                    "callout": "Gebruikt de >70 kW warmtepomp R32? Dan valt EIA 211107 af en is ISDE vaak de enige kans!"
                }
            },
            {
                "title": "5. Top-3 Valkuilen bij Maatwerk Zonder Meldcode",
                "durationSec": 75,
                "citation": "RVO Beoordelingspraktijk 'Overig'",
                "spokenText": (
                    "Waar gaat het mis bij aanvragen zonder meldcode? Valkuil één: te vroeg de opdracht bevestigen. Omdat RVO een aanvraag zonder meldcode "
                    "inhoudelijk moet goedkeuren, weet je pas bij de verleningsbeschikking zeker of de documentatie voldoet. Valkuil twee: een onduidelijke "
                    "combinatie van binnen- en buitenunits of een reversibele koelmachine waarvan RVO vindt dat hij primair voor koeling dient. En valkuil drie: "
                    "een aanvraag voor zes units die RVO als één cascade ziet, waardoor startbedragen worden geschrapt."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "3 Valkuilen bij Warmtepompen Zonder Meldcode",
                    "subheading": "Bescherm je klant tegen onverwachte afkeuring tijdens de 16-weken toets",
                    "items": [
                        {"label": "1. Tekenen vóór verlening", "value": "Geen voorbehoud", "note": "Keurt RVO na 10 weken de ErP-fiche af? Dan is opdracht al bindend!", "tone": "error"},
                        {"label": "2. Proces- of Koelmachine", "value": "Chiller-risico", "note": "Reversibele machines voor koeling + verwarming vereisen heldere gebouwfunctie", "tone": "warning"},
                        {"label": "3. Vergeten Vraagbrieven", "value": "Hersteltermijn 2–4 wkn", "note": "RVO stuurt bij twijfel een herstelverzoek; te laat reageren = buiten behandeling", "tone": "error"}
                    ],
                    "callout": "Werk altijd met een contractueel subsidievoorbehoud of wacht bij 'Overig' de verleningsbrief af."
                }
            },
            {
                "title": "6. Stappenplan Zonder-Meldcode Dossier",
                "durationSec": 80,
                "citation": "RVO ISDE Aanvraagportaal & Rekentool",
                "spokenText": (
                    "Jouw gouden werkproces voor een warmtepomp zonder meldcode verloopt in vier strakke stappen. Eén: vraag de fabrikant vooraf om de "
                    "ErP-productfiche, EN 14825 datasheet en koudemiddelspecificatie. Twee: draai de RVO ISDE-rekentool én de EIA-vergelijking om zeker te "
                    "weten dat ISDE financieel wint. Drie: dien vóór het tekenen van de koopovereenkomst in onder categorie Overig en monitor Mijn RVO "
                    "actief op aanvullende vragen. Vier: geef pas opdracht na akkoord, of leg een schriftelijk subsidievoorbehoud vast."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Werkproces Warmtepomp Zonder Meldcode",
                    "subheading": "Van fabrikantendata tot foutloze verleningsbeschikking",
                    "items": [
                        {"label": "1. Fabrikant-Audit", "value": "ErP + EN 14825 + GWP", "note": "Nooit genoegen nemen met een commerciële verkoopfolder", "tone": "primary"},
                        {"label": "2. Rekentool & EIA-Duel", "value": "500 kW Cascade Check", "note": "Vergelijk netto ISDE-cash met 40% EIA over totale installatiekosten", "tone": "primary"},
                        {"label": "3. Indienen ('Overig')", "value": "eH3 + Alle Bijlagen", "note": "Volledig technisch dossier meteen bij de vooraf-aanvraag uploaden", "tone": "success"},
                        {"label": "4. Contractueel Vangnet", "value": "Wacht beschikking af", "note": "Of neem ontbindend ISDE-voorbehoud op in de koopovereenkomst", "tone": "warning"}
                    ],
                    "callout": "Goed voorbereid 'Overig'-dossier = snelle doorloop zonder vertraging of afwijzing."
                }
            }
        ],
        "quiz": [
            {
                "question": "Een bedrijfspand installeert een nieuwe lucht-waterwarmtepomp van 95 kWth. Dit model staat niet op de RVO Meldcodelijst. Hoe kan de ondernemer tóch ISDE aanvragen?",
                "options": [
                    "Dat kan niet; warmtepompen boven 70 kW zijn volledig uitgesloten van ISDE",
                    "Via meldcode 'Overig' vóór koop, door direct een ErP-productfiche en technische documentatie (EN 14825/14511) mee te sturen voor individuele RVO-toetsing",
                    "Door op de factuur te splitsen naar twee losse machines van 47,5 kW op papier",
                    "Door eerst af te wachten tot de leverancier het model over een half jaar op de lijst krijgt"
                ],
                "correct": 1,
                "explanation": "Warmtepompen >70 kW staan doorgaans niet op de Meldcodelijst, maar kunnen wél vooraf worden aangevraagd via 'Overig'. Verplicht is het meesturen van de productbeschrijving, ErP-fiche en technische testdocumenten zodat RVO individueel kan toetsen.",
                "citation": "RVO ISDE: Warmtepomp zakelijke gebruikers (>70 kW)"
            },
            {
                "question": "Tot welk maximaal gezamenlijk thermisch vermogen ondersteunt de RVO ISDE-rekentool verbonden cascade-warmtepompen in één systeem?",
                "options": [
                    "Maximaal 70 kW totaal",
                    "Maximaal 150 kW totaal",
                    "Maximaal 500 kW totaal",
                    "Er geldt een minimum van 500 kW"
                ],
                "correct": 2,
                "explanation": "Volgens RVO kan met de ISDE-rekentool het subsidiebedrag worden berekend voor verbonden warmtepompen in één cascade-installatie tot een totaal vermogen van 500 kW.",
                "citation": "RVO ISDE: Warmtepomp zakelijke gebruikers aanvragen"
            },
            {
                "question": "Welke technische testdocumenten heeft RVO nodig bij een warmtepomp zonder meldcode om het subsidiabele vermogen en het energielabel-equivalent betrouwbaar vast te stellen?",
                "options": [
                    "Een commerciële verkoopbrochure met een foto van het typeplaatje",
                    "Alleen een ondertekende verklaring van de plaatselijke installateur",
                    "De EU-Ecodesign productfiche (813/2013) en testdata conform EN 14825 / EN 14511 met Prated, SCOP, ηs en koudemiddelspecificatie",
                    "Een energielabel van het volledige bedrijfspand (NTA 8800)"
                ],
                "correct": 2,
                "explanation": "Zonder meldcode toetst RVO het nominale thermisch vermogen (Prated), het seizoensrendement (ηs / SCOP bij 35°C/55°C) en het koudemiddel (F-gasseneis) aan de hand van officiële ErP-productfiches en EN 14825/EN 14511-rapporten.",
                "citation": "RVO ISDE Technische eisen warmtepompen & EU 813/2013"
            },
            {
                "question": "Een grote utiliteitsklant overweegt een 120 kW bodemwarmtepomp (totale CAPEX € 210.000 incl. bronboringen, 25,8% Vpb). Het koudemiddel is R32. Welke check is hier cruciaal tussen ISDE 'Overig' en EIA code 211107?",
                "options": [
                    "EIA eist halogeenvrij koudemiddel (R290/ammoniak) voor veel gebouwcodes; met R32 kan ISDE de enige route zijn — check altijd koudemiddel per code!",
                    "R32 krijgt automatisch 50% hogere ISDE-subsidie dan R290",
                    "Zowel ISDE als EIA verbieden bodemwarmtepompen boven 100 kW",
                    "De klant mag beide regelingen op dezelfde 120 kW machine stapelen"
                ],
                "correct": 0,
                "explanation": "Op de Energielijst 2026 vereisen specifieke warmtepompcodes (zoals 211107 voor lucht-water of bepaalde gebouwinstallaties) vaak een halogeenvrij koudemiddel (zoals R290), terwijl ISDE ook R32 (GWP 675 < 750) toestaat. Toets beide regelingen dus zowel technisch als fiscaal.",
                "citation": "Brochure EIA Energielijst 2026 & RVO ISDE 2026"
            },
            {
                "question": "Waarom is het bij een aanvraag zonder meldcode gevaarlijk om direct na digitale indiening — nog vóór de RVO-beslissing — de koopovereenkomst zonder ontbindende voorwaarde te tekenen?",
                "options": [
                    "Omdat de indieningsdatum dan vervalt en opnieuw moet worden aangevraagd",
                    "Omdat het model nog niet vooraf is goedgekeurd: als RVO bij individuele beoordeling afwijst wegens onvoldoende ηs of onvolledige ErP-fiche, zit de klant al aan de aankoop vast",
                    "Omdat de installateur dan geen inbedrijfsstellingsformulier mag afgeven",
                    "Omdat RVO bij 'Overig' automatisch 50% korting toepast als je al besteld hebt"
                ],
                "correct": 1,
                "explanation": "Bij een meldcode staat technische goedkeuring vooraf vast. Bij 'Overig' vindt de technische toetsing pas na indiening plaats (8–16 weken). Tekenen vóór de verleningsbeschikking zonder subsidievoorbehoud legt het volledige afkeuringsrisico bij de klant.",
                "citation": "RVO ISDE Warmtepomp (Individuele beoordeling)"
            },
            {
                "question": "Hoeveel startbedragen (€ 1.025) worden in 2026 meegerekend bij een gekoppeld cascadesysteem van vier lucht-waterwarmtepompen van elk 45 kW?",
                "options": [
                    "Vier keer € 1.025, omdat het vier aparte motoren zijn",
                    "Eén keer € 1.025 voor het eerste toestel (plus eventueel € 200 A+++), en voor de drie overige toestellen uitsluitend € 225 per kW",
                    "Geen enkel startbedrag boven de 70 kW",
                    "Twee keer € 1.025 bij cascades boven de 100 kW"
                ],
                "correct": 1,
                "explanation": "Vanaf 2026 geldt bij meerdere lucht-waterwarmtepompen dat alleen de eerste unit recht heeft op het startbedrag (€ 1.025) en de labelbonus (€ 200); voor de overige units geldt uitsluitend € 225 per kW.",
                "citation": "RVO ISDE Wijzigingen 2026 & Rekentool cascade"
            }
        ],
        "onePager": [
            {"title": "Wanneer Geen Meldcode?", "body": "Units > 70 kWth, cascadesystemen (tot 500 kW), maatwerkmachines en spiksplinternieuwe modellen die nog niet op de lijst staan."},
            {"title": "Route 'Overig'", "body": "Gewoon vooraf aanvragen in Mijn RVO via categorie 'Overig'. RVO voert daarna een individuele technische toetsing uit (8–16 wkn)."},
            {"title": "Verplichte Bewijslast", "body": "Upload direct: (1) ErP-productfiche (813/2013), (2) EN 14825/14511 testblad, (3) Koudemiddel-spec (GWP), (4) Principe-/cascadeschema."},
            {"title": "Rekengrondslag RVO", "body": "Prated (nominaal ontwerpvermogen bij gemiddeld klimaat) en seizoensrendement ηs / SCOP bij 35°C en 55°C bepalen toelating en bedrag."},
            {"title": "Cascade-Limiet & Staffels", "body": "RVO rekentool ondersteunt cascades tot 500 kW. Bij lucht-water maar 1x startbedrag (€ 1.025) + A+++ bonus (€ 200); rest alleen € 225/kW."},
            {"title": "Geen Brochure-Knipsels", "body": "Alleen een wervend folder-COP leidt tot herstelverzoek of afwijzing. Eis officiële Ecodesign/EN-testrapporten bij de fabrikant."},
            {"title": "ISDE vs. EIA >70 kW", "body": "Boven 70 kW zijn bijkomende kosten (bron/buffer/leiding) vaak hoog -> check of 40% EIA over totale CAPEX meer oplevert dan ISDE!"},
            {"title": "Contract-Advies", "body": "Wacht bij 'Overig' bij voorkeur de verleningsbeschikking af of neem een ontbindend subsidievoorbehoud op in de koopovereenkomst."}
        ]
    },
    {
        "id": 121,
        "code": "Module 121",
        "scheme": "ISDE",
        "track": "ISDE Zakelijk: Basis, Vooraf-Eis & Technieken",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Verplichte aanvraag VOORAF (zakelijk!)",
        "title": "Zonneboilers & PVT-Systemen Zakelijk: Collectoreisen, Jaaropbrengst & Berekening",
        "durationSec": 455,
        "durationLabel": "7:35",
        "estManualReadMin": 60,
        "teams": ["Vastgoed", "Agrarisch", "Industrie", "Wonen"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO ISDE: Zonneboiler zakelijke gebruikers 2026 & Technisch Document Zonneboilers",
        "legalBasis": "Regeling nationale EZK- en LNV-subsidies art. 4.5.2 & 4.5.5; EU Verordening 812/2013 & Solar Keymark (EN 12975/ISO 9806)",
        "context": {
            "policyWhy": (
                "Bedrijven met een hoge dagelijkse warmwatervraag — zoals melkveehouderijen, hotels, sporthallen, wassalons en zorglocaties — kunnen "
                "via zonthermie (zonneboilers en PVT-systemen) structureel gas besparen. Om zowel kleine collectoren als grotere zakelijke daken tot 200 m² "
                "te bedienen, hanteert ISDE een degressieve staffel per kWh jaarlijkse zonne-energiebijdrage."
            ),
            "clientSignals": [
                "\"We willen op onze melkstal of sporthal een zonneboiler van 25 m² plaatsen.\" -> Topkans binnen ISDE Zakelijk (tot 200 m² apertuur via 'Overig' + Solar Keymark).",
                "\"Als we er één collectorpaneel bij leggen gaan we van 4,8 m² naar 6,0 m², dat geeft vast meer subsidie!\" -> STOP en REKEN NA: boven 5 m² daalt het tarief van € 1,02 naar € 0,55/kWh!",
                "\"We kiezen PVT-panelen omdat we weinig dakoppervlak hebben en stroom én warmte willen.\" -> Let op: ISDE subsidieert alleen het thermische deel (nooit het elektrische PV-deel!).",
                "\"Onze zonnecollector levert warmte rechtstreeks aan een procesbad zonder voorraadvat.\" -> Check voorwaarde: ISDE vereist collectoren + boilervat voor tapwater of ruimteverwarming.",
                "\"We hebben 250 m² dak vol zonnecollectoren gepland op onze fabriek.\" -> Boven 200 m² apertuuroppervlakte is ISDE uitgesloten! Wijk uit naar EIA (code 250101) of SDE++.",
                "\"We willen de zonneboiler zonder vooraf-aanvraag meepakken naast een warmtepomp.\" -> Fataal: voor zakelijke zonneboilers geldt exact dezelfde harde VOORAF-aanvraagplicht!"
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Agrarische Zonneboiler (>10 m²)",
                    "title": "Melkveehouderij (VOF) plaatst 18 m² vacuümbuis-zonneboiler met 1.500L boilervat",
                    "sector": "Agrarisch (Melkveehouderij, gebouw 2008)",
                    "investment": "€ 22.000 excl. btw (spoel- en reinigingswater + ondersteuning bedrijfsruimte)",
                    "calculation": "Apertuur = 18 m² (>10 m² en <=200 m², route 'Overig'). Solar Keymark Qsol jaaropbrengst = 11.800 kWh/jaar x € 0,28/kWh = € 3.304 ISDE (vergelijk EIA 40% over € 22.000).",
                    "outcome": "€ 3.304 cash-subsidie bij lage winst; als VOF in hoge IB-schijf zit, levert EIA (ca. € 4.000+) meer op -> vooraf doorrekenen!"
                },
                {
                    "label": "Casus B · Het 5 m²-Kliff Effect",
                    "title": "Kapsalon/B&B vergelijkt 4,6 m² (KA-code) vs. 5,4 m² zonneboiler op tapwater",
                    "sector": "MKB Horeca & Dienstverlening",
                    "investment": "€ 6.200 (4,6 m²) vs. € 7.400 (5,4 m²)",
                    "calculation": "Model 4,6 m² (<=5 m², Qsol 1.950 kWh): 1.950 x € 1,02 = € 1.989 ISDE. Model 5,4 m² (5–10 m², Qsol 2.350 kWh): 2.350 x € 0,55 = € 1.293 ISDE!",
                    "outcome": "Door net onder de 5,0 m² te blijven ontvangt de klant € 696 MEER subsidie én bespaart hij € 1.200 aanschafkosten!"
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Valkuil",
                    "title": "Over de 5 m² of 10 m² apertuurgrens heen ontwerpen zonder herberekening",
                    "risk": "Omdat RVO geen schijvenstelsel hanteert maar het hele systeem in het lagere tarief (€ 0,55 vanaf 5 m², € 0,28 boven 10 m²) plaatst, zakt de totale subsidie bij grensoverschrijding fors omlaag.",
                    "recovery": "Check altijd het exacte apertuuroppervlak (m²) in de offerte en bereken of een systeem van 4,8 m² of 9,8 m² financieel gunstiger uitpakt."
                },
                {
                    "rank": "#2 Valkuil",
                    "title": "Verwachten dat PVT-panelen via ISDE ook opweksubsidie krijgen voor elektriciteit",
                    "risk": "Leveranciers verkopen PVT soms met de belofte 'ISDE op het hele dakpaneel'. ISDE vergoedt echter uitsluitend het thermische collectorgedeelte (of als bron voor een PVT-warmtepomp op de Meldcodelijst).",
                    "recovery": "Toets bij grotere PVT-projecten (>15 kWp elektrisch) altijd of EIA (code 251102 / 250101) of SDE++ voor het totaalproject gunstiger is."
                },
                {
                    "rank": "#3 Valkuil",
                    "title": "Ontbreken van Solar Keymark-certificaat & RVO Excel-Productkaart bij >10 m²",
                    "risk": "Systemen >10 m² staan niet op de Meldcodelijst. Zonder het verplichte Excel-bestand 'Technisch Document en Productkaart Zonneboilers' en Solar Keymark wijst RVO af.",
                    "recovery": "Download de nieuwste RVO-template op rvo.nl/isde/meldcodelijsten en laat de fabrikant deze vóór aanvraag compleet invullen en ondertekenen."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 · Apertuur & Doel Checken",
                    "detail": "Toets of totale apertuur <= 200 m² is, er zowel collectoren als een boilervat aanwezig zijn, en het pand van vóór 1 jan 2019 dateert."
                },
                {
                    "step": "Stap 2 · Staffel-Optimalisatie (5 / 10 m²)",
                    "detail": "Bereken de jaaropbrengst x € 1,02 (<=5 m²), € 0,55 (5–10 m²) of € 0,28 (>10 m²) en voorkom onnodig verlies net boven de grens."
                },
                {
                    "step": "Stap 3 · Meldcode vs. Solar Keymark",
                    "detail": "Zoek KA-meldcode (<10 m²) op, of verzamel bij >10 m² / PVT zonder code het Technisch Document Zonneboilers + Solar Keymark certificaat."
                },
                {
                    "step": "Stap 4 · PVT & EIA Afwegen",
                    "detail": "Leg bij PVT en grote systemen (>10 m²) altijd het ISDE-bedrag (€ 0,28/kWh) naast 40% EIA over de integrale installatiekosten."
                }
            ],
            "nlBestPractice": (
                "Controleer bij elke zakelijke zonneboiler niet het bruto collectoroppervlak uit de folder, maar het exacte 'apertuuroppervlak' in m² én "
                "de gesimuleerde thermische jaaropbrengst (Qsol in kWh) op de Solar Keymark-productkaart — dat voorkomt miscalculaties rond 5 en 10 m²."
            ),
            "stackingLinks": [
                {"label": "Alternatief voor PVT & groot zon-PV: EIA Zon-PV / PVT", "relation": "Alternatief", "targetModuleId": 21},
                {"label": "Zakelijke PV (kleinzakelijk vs. SDE++) & combinaties", "relation": "Vervolgstap", "targetModuleId": 127},
                {"label": "Exact rekenmodel: ISDE vs. 40% EIA-aftrek", "relation": "Alternatief", "targetModuleId": 123}
            ]
        },
        "scenes": [
            {
                "title": "1. Zakelijke Zonneboilers: Wanneer & Voorwaarden",
                "durationSec": 75,
                "citation": "RVO.nl/isde/zakelijke-gebruikers/zonneboiler",
                "spokenText": (
                    "Waar warmtepompen vooral ruimteverwarming oplossen, schittert de zonneboiler bij bedrijven met veel warm tapwater: denk aan melkveehouders, "
                    "hotels, sportscholen, campings en zorginstellingen. Om zakelijk ISDE te krijgen moet het systeem nieuw zijn, bestaan uit zonnecollectoren "
                    "én een boilervat, en worden gebruikt voor warm tapwater of ruimteverwarming in combinatie met tapwater. Net als bij warmtepompen geldt "
                    "het bouwjaar vóór één januari 2019, installatie door een erkend bedrijf en een maximum apertuuroppervlak van tweehonderd vierkante meter."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Kernvoorwaarden Zakelijke Zonneboiler 2026",
                    "subheading": "Altijd vooraf aanvragen vóór akkoord op offerte",
                    "items": [
                        {"label": "Systeemopbouw", "value": "Collectoren + Boilervat", "note": "Voor warm tapwater (of combinatie ruimteverwarming + warm tapwater)", "tone": "success"},
                        {"label": "Oppervlaktegrens", "value": "Max. 200 m² apertuur", "note": "Boven 200 m² geen ISDE -> verwijs naar EIA 250101 of SDE++", "tone": "primary"},
                        {"label": "Gebouw & Uitvoering", "value": "< 2019 · Erkend bedrijf", "note": "Niet zelf installeren; min. 1 jaar na vaststelling in eigendom", "tone": "warning"},
                        {"label": "Uitsluiting", "value": "Zwembaden / Puur proces", "note": "Uitsluitend proceswarmte of zwembadverwarming zonder tapwater valt af", "tone": "error"}
                    ],
                    "callout": "Let op: reken altijd met het apertuuroppervlak (lichtdoorlatend oppervlak), niet het bruto frame!"
                }
            },
            {
                "title": "2. De 3-Traps Staffel (kWh Jaaropbrengst) & Het Grens-Effect",
                "durationSec": 80,
                "citation": "RVO ISDE: Zonneboiler zakelijke gebruikers (Hoeveel subsidie?)",
                "spokenText": (
                    "Hoe berekent RVO het exacte subsidiebedrag? Op basis van de jaarlijkse zonne-energiebijdrage Qsol in kilowattuur volgens de productkaart, "
                    "vermenigvuldigd met een tarief in drie harde treden. Tot en met vijf vierkante meter apertuur krijg je één euro twee per kilowattuur. "
                    "Van vijf tot en met tien vierkante meter zakt dat naar vijfenvijftig cent, en boven tien vierkante meter naar achtentwintig cent. "
                    "Pas op: dit is géén schijvenstelsel! Komt een systeem op vijf komma één vierkante meter uit, dan valt de hele installatie terug naar vijfenvijftig cent."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "RVO Zonneboiler-Staffel 2026 & Kliff-Effect",
                    "subheading": "Bedrag per kWh jaarlijkse zonne-energiebijdrage (op basis van apertuur)",
                    "items": [
                        {"label": "<= 5 m² apertuur", "value": "€ 1,02 / kWh", "note": "Hoogste categorie: bijv. 4,8 m² (2.000 kWh) = € 2.040 subsidie", "tone": "success"},
                        {"label": "5 tot <= 10 m²", "value": "€ 0,55 / kWh", "note": "Valstrik: 5,2 m² (2.200 kWh) = € 1.210 -> € 830 MINDER dan 4,8 m²!", "tone": "warning"},
                        {"label": "> 10 m² t/m 200 m²", "value": "€ 0,28 / kWh", "note": "Grote dakinstallaties; altijd vergelijken met EIA (40% aftrek)", "tone": "primary"},
                        {"label": "Rechtstreekse check", "value": "Meldcode of 'Overig'", "note": "Staat de zonneboiler op de lijst? Dan staat het vaste €-bedrag erachter", "tone": "neutral"}
                    ],
                    "callout": "Een iets kleinere zonneboiler net onder 5 m² of 10 m² levert in de ISDE vaak honderden euro's méér cash op!"
                }
            },
            {
                "title": "3. Meldcodelijst vs. Grote Systemen (10–200 m² 'Overig')",
                "durationSec": 75,
                "citation": "RVO ISDE Meldcodelijsten & Zonneboilers >10 m²",
                "spokenText": (
                    "Systemen tot tien vierkante meter staan meestal kant-en-klaar met een KA-code op de RVO Meldcodelijst Zonneboilers. "
                    "Maar bij zakelijke klanten zie je vaak grote collectorensystemen tussen tien en tweehonderd vierkante meter op bedrijfshallen of stallen. "
                    "Die staan niet op de meldcodelijst. Je kiest dan in Mijn RVO voor meldcode Overig en uploadt het verplichte Excel-formulier "
                    "'Technisch Document en Productkaart Zonneboilers' inclusief het Solar Keymark-certificaat. RVO berekent dan per aanvraag het exacte Qsol-bedrag."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Indienen: Meldcodelijst vs. Route 'Overig' (10–200 m²)",
                    "subheading": "Verplichte technische bijlagen voor grote zakelijke zonneboilers",
                    "items": [
                        {"label": "Standaard (<=10 m²)", "value": "KA-Meldcode", "note": "Direct geselecteerd op Meldcodelijst Zonneboilers; snelste toekenning", "tone": "success"},
                        {"label": "Grootzakelijk (10–200 m²)", "value": "Meldcode 'Overig'", "note": "Individuele RVO-beoordeling; aanvraag altijd vóór tekenen offerte", "tone": "primary"},
                        {"label": "Verplichte Template", "value": "Productkaart.xlsx", "note": "RVO 'Technisch Document en Productkaart Zonneboilers' (EN 12975)", "tone": "warning"},
                        {"label": "Certificering", "value": "Solar Keymark", "note": "Onafhankelijk testcertificaat van het gebruikte collectortype meesturen", "tone": "neutral"}
                    ],
                    "callout": "Zonder geldig Solar Keymark-certificaat wijst RVO een zonneboiler zonder meldcode af."
                }
            },
            {
                "title": "4. PVT-Systemen onder ISDE 2026: Alleen Thermisch!",
                "durationSec": 80,
                "citation": "RVO ISDE Zonneboiler & Stimular/EIA PVT-afbakening",
                "spokenText": (
                    "Steeds meer bedrijven kiezen voor PVT-panelen: hybride panelen die aan de voorkant elektriciteit opwekken zoals zonnepanelen en aan de "
                    "achterkant warmte oogsten voor een zonneboiler of water-waterwarmtepomp. Maar let scherp op de subsidiegrens! ISDE subsidieert "
                    "uitsluitend het thermische collectordeel van PVT — ofwel via een erkende PVT-meldcode op de zonneboilerlijst, of als bronsysteem "
                    "gekoppeld aan een warmtepomp. Voor het elektrische zon-PV gedeelte geeft ISDE nul euro. Bij grotere PVT-daken boven vijftien kilowattpiek "
                    "moet je dus kiezen tussen ISDE-warmtesubsidie óf EIA voor het totale systeem."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "PVT-Systemen in 2026: De Splitsing Warmte vs. Stroom",
                    "subheading": "Voorkom overschatting bij offertes van PVT-leveranciers",
                    "items": [
                        {"label": "Thermisch deel (ISDE)", "value": "WEL subsidiabel", "note": "Mits gekoppeld aan boilervat of warmtepomp en thermisch gecertificeerd", "tone": "success"},
                        {"label": "Elektrisch PV-deel (ISDE)", "value": "€ 0 in ISDE", "note": "ISDE geeft geen subsidie op stroomopwekking door zonnecellen", "tone": "error"},
                        {"label": "Alternatief: EIA", "value": "Code 251102 / 250101", "note": "Bij >15 kWp (<=3x80 A) of groot zonthermiesysteem: kies EIA (nooit stapelen!)", "tone": "primary"},
                        {"label": "Alternatief: SDE++", "value": "Alleen grootverbruik", "note": "PVT op >3x80 A aansluiting kan in SDE++ (categorie Zon-PV, niet zonthermie)", "tone": "neutral"}
                    ],
                    "callout": "Nooit ISDE en EIA stapelen op dezelfde PVT-panelen: reken vóóraf uit welke van de twee wint!"
                }
            },
            {
                "title": "5. Zakelijke Rekenafweging: € 0,28/kWh vs. 40% EIA",
                "durationSec": 70,
                "citation": "RVO Zonneboilerstaffel & Brochure EIA 2026",
                "spokenText": (
                    "Kijk bij systemen boven tien vierkante meter altijd kritisch naar het rendement van de subsidieroute. Omdat het ISDE-tarief daar daalt "
                    "naar slechts achtentwintig cent per kilowattuur, komt een groot zonneboilersysteem van bijvoorbeeld dertigduizend euro in de ISDE vaak "
                    "niet hoger dan drie- à vierduizend euro cash. Draait jouw klant winst onder het hoge Vpb-tarief van vijfentwintig komma acht procent? "
                    "Dan kan de EIA — met ruim tien komma drie procent netto aftrek over alle installatiekosten inclusief leidingwerk — zomaar gunstiger zijn."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Valkuilen bij Zakelijke Zonneboilers & PVT",
                    "subheading": "Wanneer ISDE-tarief daalt naar € 0,28/kWh loert suboptimaal advies",
                    "items": [
                        {"label": "Valkuil 1 · Hoge Vpb + >10 m²", "value": "€ 0,28/kWh vs. 10,3% EIA", "note": "Reken altijd na: boven 10 m² wint EIA regelmatig bij winstgevende BV's", "tone": "warning"},
                        {"label": "Valkuil 2 · Grens 5 of 10 m²", "value": "1 paneel te veel", "note": "Net over 5 m² stappen halveert het kWh-tarief van € 1,02 naar € 0,55", "tone": "error"},
                        {"label": "Valkuil 3 · Geen voorraadvat", "value": "Collector zonder boiler", "note": "ISDE vereist compleet systeem incl. boilervat (behalve erkend PVT-bronconcept)", "tone": "error"}
                    ],
                    "callout": "Vraag bij PVT altijd na of het systeem een zelfstandige zonneboiler is of thermische bron voor een warmtepomp."
                }
            },
            {
                "title": "6. Advieschecklist Zonneboiler & PVT",
                "durationSec": 75,
                "citation": "Subvention Academy Adviesprotocol",
                "spokenText": (
                    "Tot slot de vier vaste stappen voor zonneboilers en PVT. Eén: controleer het apertuuroppervlak en toets of je net onder de vijf of tien "
                    "vierkante meter kunt blijven als dat meer cash oplevert. Twee: verzamel de KA-meldcode of het ingevulde RVO Excel-formulier met Solar "
                    "Keymark-certificaat. Drie: maak bij systemen boven tien vierkante meter en PVT altijd een doorrekening naast EIA of SDE++. En vier: "
                    "dien de zakelijke ISDE altijd in vóórdat de offerte getekend is!"
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappenplan Zonneboiler & PVT Zakelijk",
                    "subheading": "Optimale regelingkeuze en foutloze technische aanvraag",
                    "items": [
                        {"label": "1. Apertuur & Qsol Check", "value": "<= 5 / 10 / 200 m²", "note": "Check exacte m² apertuur en Solar Keymark jaaropbrengst in kWh", "tone": "primary"},
                        {"label": "2. PVT-Afbakening", "value": "Thermisch vs. PV", "note": "Alleen thermisch in ISDE; bij >15 kWp PV-deel toetsen tegen EIA/SDE++", "tone": "warning"},
                        {"label": "3. Meldcode / Overig", "value": "Excel + Keymark", "note": "Voor >10 m² direct Technisch Document Zonneboilers bij aanvraag voegen", "tone": "success"},
                        {"label": "4. Vooraf Indienen", "value": "Vóór opdracht", "note": "Ongetekende offerte + eH3 indiening -> daarna pas installeren (<24 mnd)", "tone": "error"}
                    ],
                    "callout": "Meldcode-zonneboilers <= 5 m² geven € 1,02/kWh; boven 10 m² zakt dit naar € 0,28/kWh — reken scherp!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Wat zijn in 2026 de drie zakelijke ISDE-tarieven per kWh jaarlijkse zonne-energiebijdrage afhankelijk van het apertuuroppervlak?",
                "options": [
                    "€ 2,00 (<=5 m²), € 1,00 (5–10 m²) en € 0,50 (>10 m²)",
                    "€ 1,02 (<=5 m²), € 0,55 (5–10 m²) en € 0,28 (>10 m² t/m 200 m²)",
                    "Een vast tarief van € 0,75 per kWh ongeacht het oppervlak",
                    "€ 1,02 per vierkante meter ongeacht het aantal kWh"
                ],
                "correct": 1,
                "explanation": "RVO hanteert voor zonneboilers in 2026 drie treden op basis van apertuuroppervlak: € 1,02/kWh tot en met 5 m², € 0,55/kWh tussen 5 en 10 m², en € 0,28/kWh boven 10 m² (tot maximaal 200 m²).",
                "citation": "RVO.nl/isde/zakelijke-gebruikers/zonneboiler"
            },
            {
                "question": "Een bedrijf overweegt een zonneboiler van 4,8 m² (jaaropbrengst 2.000 kWh) versus een groter model van 5,3 m² (jaaropbrengst 2.300 kWh). Wat gebeurt er met de totale ISDE-subsidie?",
                "options": [
                    "Het 5,3 m² model krijgt meer subsidie, omdat de eerste 5 m² tegen € 1,02 wordt vergoed en alleen de 0,3 m² extra tegen € 0,55",
                    "Het 4,8 m² model krijgt € 2.040 (2.000 x € 1,02), terwijl het 5,3 m² model terugvalt naar € 1.265 (2.300 x € 0,55) — € 775 minder!",
                    "Beide systemen krijgen exact € 2.000",
                    "Boven 5 m² vervalt de volledige ISDE voor zakelijke gebruikers"
                ],
                "correct": 1,
                "explanation": "De staffel is geen schijvenstelsel: bij overschrijding van 5 m² valt de volledige jaaropbrengst in de lagere trede van € 0,55/kWh. 2.000 x € 1,02 = € 2.040 tegenover 2.300 x € 0,55 = € 1.265.",
                "citation": "RVO ISDE Zonneboilerstaffel 2026"
            },
            {
                "question": "Hoe behandelt RVO hybride PVT-panelen (zonnepanelen gecombineerd met thermische warmteopwekking) binnen de ISDE Zakelijk?",
                "options": [
                    "Zowel het elektrische zon-PV vermogen (Wp) als de thermische opbrengst krijgen ISDE-subsidie",
                    "Uitsluitend het thermische gedeelte komt (onder zonneboiler-/warmtepompvoorwaarden) voor ISDE in aanmerking; het elektrische PV-deel valt buiten de ISDE",
                    "PVT-systemen zijn in 2026 volledig verboden binnen zowel ISDE als EIA",
                    "PVT-panelen krijgen het vaste windturbine-tarief van € 140 per m²"
                ],
                "correct": 1,
                "explanation": "ISDE geeft geen subsidie voor opwekking van zonne-elektriciteit (PV). Bij PVT-systemen kan uitsluitend het thermische deel via ISDE worden gesubsidieerd (of kies voor het geheel voor EIA/SDE++ zonder ISDE-stapeling).",
                "citation": "RVO ISDE Zonneboiler & EIA/SDE++ PVT-afbakening"
            },
            {
                "question": "Een agrarisch bedrijf wil 28 m² zonnecollectoren met een groot voorraadvat aanschaffen. Deze grote combinatie staat niet op de Meldcodelijst. Hoe vraagt de adviseur hiervoor ISDE aan?",
                "options": [
                    "Aanvragen als twee losse particuliere aanvragen onder DigiD",
                    "Indienen vóór koop onder meldcode 'Overig', voorzien van het ingevulde Technisch Document en Productkaart Zonneboilers (.xlsx) en Solar Keymark-certificaat",
                    "Het is niet mogelijk; alleen voorgeprogrammeerde meldcodes onder 10 m² mogen meedoen",
                    "Eerst plaatsen en na 12 maanden via een accountantsverklaring melden"
                ],
                "correct": 1,
                "explanation": "Zakelijke zonneboilers tussen 10 m² en 200 m² staan niet op de meldcodelijst, maar zijn wel subsidiabel via meldcode 'Overig' mits het ingevulde RVO Technisch Document Zonneboilers en het Solar Keymark-certificaat worden meegestuurd.",
                "citation": "RVO ISDE: Zonneboiler zakelijke gebruikers aanvragen"
            },
            {
                "question": "Wat is het maximaal toegestane totale apertuuroppervlak voor een zonneboilersysteem binnen de ISDE?",
                "options": [
                    "50 m²",
                    "100 m²",
                    "200 m²",
                    "500 m²"
                ],
                "correct": 2,
                "explanation": "Een zonneboiler mag binnen de ISDE een totale apertuuroppervlakte van maximaal 200 m² hebben. Voor grotere installaties boven 200 m² zijn bedrijven aangewezen op EIA (code 250101) of SDE++.",
                "citation": "Regeling nationale EZK- en LNV-subsidies art. 4.5.2; RVO ISDE"
            },
            {
                "question": "Wanneer moet je bij een zonneboiler > 10 m² of een groot PVT-dak extra scherp naar de EIA kijken in plaats van de ISDE?",
                "options": [
                    "Alleen als de klant een stichting is zonder vennootschapsbelasting",
                    "Als het om een winstgevend bedrijf (bijv. 25,8% Vpb) gaat met hoge bijkomende installatie-/leidingkosten, omdat € 0,28/kWh ISDE daar vaak lager is dan 10,3% EIA-voordeel over het totaalbedrag",
                    "Alleen als het pand ná 2022 is gebouwd, want dan krijgt EIA € 1,02/kWh",
                    "Je hoeft nooit te kiezen want zonneboilers mogen altijd dubbel worden ingediend in ISDE én EIA"
                ],
                "correct": 1,
                "explanation": "Boven 10 m² daalt het ISDE-tarief naar € 0,28/kWh, terwijl EIA (40% aftrek, ~10,3% netto bij 25,8% Vpb) ook de dure installatie-, leiding- en opslagkosten meeneemt — en ook bij nieuwbouw of PVT-elektra voordeel kan bieden. Stapelen is verboden.",
                "citation": "RVO ISDE Zonneboiler & Brochure EIA 2026"
            }
        ],
        "onePager": [
            {"title": "Doel & Systeemeis", "body": "Nieuwe zonneboiler (collectoren + boilervat) voor tapwater of ruimteverwarming + tapwater in pand van vóór 1-1-2019."},
            {"title": "2026 Tarifering (Qsol)", "body": "<= 5 m² apertuur: € 1,02/kWh | 5–10 m²: € 0,55/kWh | > 10 m² (t/m 200 m²): € 0,28/kWh jaarlijkse zonne-energiebijdrage."},
            {"title": "Grens-Valkuil (5/10 m²)", "body": "Geen schijvenstelsel! Net over 5 m² of 10 m² gaan drukt het hele systeem in een lager tarief -> reken vooraf door."},
            {"title": "Maximum Oppervlak", "body": "Maximaal 200 m² apertuuroppervlakte voor ISDE. Daarboven uitwijken naar EIA (code 250101) of SDE++."},
            {"title": "Grote Systemen ('Overig')", "body": "10–200 m² staan niet op meldcodelijst: aanvragen via 'Overig' + RVO Technisch Document Productkaart.xlsx + Solar Keymark."},
            {"title": "PVT-Nuance", "body": "ISDE dekt alleen het thermische deel van PVT (via boiler/warmtepomp), nooit het PV-stroomdeel. Bij >15 kWp PV check EIA/SDE++."},
            {"title": "ISDE vs. EIA (>10 m²)", "body": "Bij 25,8% Vpb en € 0,28/kWh wint 40% EIA over alle installatiekosten vaak van ISDE -> altijd vergelijken vóór bestellen!"},
            {"title": "Timing & Vaststelling", "body": "Zakelijk aanvragen VÓÓR akkoord offerte; realisatie <24 mnd; vaststelling binnen 13 weken na installatie (factuur + betaalbewijs)."}
        ]
    },
    {
        "id": 122,
        "code": "Module 122",
        "scheme": "ISDE",
        "track": "ISDE Zakelijk: Basis, Vooraf-Eis & Technieken",
        "level": "Specialist",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Verplichte aanvraag VOORAF (zakelijk!)",
        "title": "Kleine Windturbines Zakelijk 2026: Ashoogte ≤15m, €5 mln Windbudget & Vergunning",
        "durationSec": 480,
        "durationLabel": "8:00",
        "estManualReadMin": 70,
        "teams": ["Agrarisch", "Industrie", "Vastgoed"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO ISDE: Kleinschalige windturbine zakelijke gebruikers 2026 & Budgetstand (02-12-2026)",
        "legalBasis": "Regeling nationale EZK- en LNV-subsidies art. 4.5.2 & 4.5.6; Omgevingswet / gemeentelijk omgevingsplan (ashoogte <=15m)",
        "context": {
            "policyWhy": (
                "Op winderige bedrijfserven — vooral bij melkveehouders, akkerbouwers, waterschappen en kustbedrijven — vult een kleinschalige erfwindmolen "
                "zonnestroom perfect aan in de winter en 's nachts. Omdat grote SDE++-turbines ruimtelijk vaak onhaalbaar zijn en zon-PV het net overbelast, "
                "reserveert het Rijk via ISDE jaarlijks € 5 miljoen apart budget exclusief voor zakelijke gebruikers, verlengd tot en met 31 december 2027."
            ),
            "clientSignals": [
                "\"Onze melkveehouderij wil een erfwindmolen met 15 meter mast plaatsen om de melkrobot en warmtepomp te voeden.\" -> Topkans! Apart € 5 mln budget (eind 2026 nog 94% onbenut!) en € 140/m² rotor.",
                "\"De hoofdpot van de ISDE is eind 2026 bijna op, dus een windturbine lukt dit jaar zeker niet meer.\" -> Misvatting! Kleine windturbines hebben een eigen € 5 mln budget waar in dec 2026 pas € 0,3 mln uit geclaimd was.",
                "\"We zetten de molen op een 3x160 A grootverbruikersaansluiting op het bedrijventerrein.\" -> STOP: ISDE eist een kleinverbruikersaansluiting met totale maximale doorlaatwaarde van 3x80 A!",
                "\"We vragen de ISDE alvast aan terwijl we de omgevingsvergunning volgend jaar wel een keer indienen.\" -> Afwijzing! Bij de ISDE-aanvraag moet je al aantonen dat de omgevingsvergunning is AANGEVRAAGD.",
                "\"We kiezen een compact dakmolentje van 12 m² rotoroppervlak.\" -> Afgekeurd: elke windturbine in het project moet een minimaal rotoroppervlak van 50 m² hebben.",
                "\"Als VvE van een appartementencomplex kunnen we toch geen ISDE gebruiken?\" -> Voor warmtepompen niet (SVVE), maar voor kleine windturbines mag een VvE wél naar ISDE!"
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Agrarische Erfwindmolen",
                    "title": "Melkveebedrijf (Friesland) plaatst 15m erfwindturbine met 15 m rotordiameter (177 m²)",
                    "sector": "Agrarisch (Melkveehouderij VOF)",
                    "investment": "€ 74.000 incl. kantelbare 15m-mast, fundatie & plaatsing (3x80 A aansluiting)",
                    "calculation": "Rotoroppervlak = pi x (7,5 m)² = 176,7 m² (>= 50 m² eis). Subsidie: 176,7 x € 140/m² = € 24.738 ISDE-cash (33,4% van de investering!).",
                    "outcome": "€ 24.738 directe subsidie + ~65.000 kWh eigen stroomproductie (zeker bij wegvallen saldering vanaf 2027 extreem waardevol)."
                },
                {
                    "label": "Casus B · Dubbele Turbine op Kleinverbruik",
                    "title": "Kust-opslagbedrijf met twee kleine windturbines van elk 65 m² rotoroppervlak",
                    "sector": "Industrie & Logistiek (kustprovincie)",
                    "investment": "€ 92.000 voor twee gecertificeerde turbines (ashoogte 15 m, elk 65 m² rotor, netaansluiting 3x80 A)",
                    "calculation": "Beide turbines >= 50 m² (toegestaan in één project!). Totaal 130 m² x € 140 = € 18.200 ISDE-subsidie. Omgevingsvergunning aangevraagd vóór ISDE-indiening.",
                    "outcome": "€ 18.200 subsidie verleend uit het ruime € 5 mln windbudget; vergunning bij vaststelling overlegd binnen 24 maanden."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Valkuil",
                    "title": "ISDE-aanvraag indienen voordat de omgevingsvergunning is aangevraagd",
                    "risk": "RVO eist bij het indienen van de ISDE-windaanvraag direct bewijs dat de omgevingsvergunning al bij de gemeente is aangevraagd. Zonder dat indieningsbewijs volgt afwijzing.",
                    "recovery": "Dien eerst via het Omgevingsloket (DSO) de aanvraag omgevingsvergunning in, download de ontvangstbevestiging en voeg die toe aan Mijn RVO."
                },
                {
                    "rank": "#2 Valkuil",
                    "title": "Aangesloten zijn op een grootverbruikersaansluiting (> 3x80 A)",
                    "risk": "Veel grotere bedrijven en agrariërs hebben al 3x100 A of een trafo-aansluiting. RVO wijst windturbines buiten kleinverbruik (max. 3x80 A) onherroepelijk af.",
                    "recovery": "Check vooraf de netbeheerder-factuur/EAN-code op maximale doorlaatwaarde <= 3x80 A (of toets bij >3x80 A alternatieven zoals SDE++ / EIA)."
                },
                {
                    "rank": "#3 Valkuil",
                    "title": "Verlenging en vergunningstraject duren langer dan de 24 maanden realisatietermijn",
                    "risk": "Provinciale ecologische quickscans, bezwaarschriften van omwonenden of stikstof/geluidsonderzoek kunnen de definitieve omgevingsvergunning vertragen.",
                    "recovery": "Vraag tijdig vóór afloop van de 24 maanden via 'Mijn aanvragen' een gemotiveerd Wijzigingsverzoek (uitstel) aan met bewijs van de koopovereenkomst en vergunningsstatus."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 · Locatie, Ashoogte & Netcheck",
                    "detail": "Toets gemeentelijk/provinciaal beleid voor ashoogte <= 15 m, rotoroppervlak >= 50 m² en bevestig een kleinverbruikersaansluiting <= 3x80 A."
                },
                {
                    "step": "Stap 2 · Omgevingsvergunning Aanvragen",
                    "detail": "Laat eerst de omgevingsvergunningaanvraag indienen (incl. geluid/ecologie) en bewaar het officiële indieningsbewijs uit het Omgevingsloket."
                },
                {
                    "step": "Stap 3 · ISDE Vooraf Indienen",
                    "detail": "Dien vóór ondertekening van de koopovereenkomst van de turbine de ISDE-aanvraag in (€ 140/m²) met vergunningbewijs en ongetekende offerte."
                },
                {
                    "step": "Stap 4 · Vergunning Verleend & Vaststelling",
                    "detail": "Realiseer binnen 24 maanden via erkend installateur en vraag binnen 13 weken na ingebruikname vaststelling aan mét de definitief verleende vergunning."
                }
            ],
            "nlBestPractice": (
                "Attendeer agrarische en buitengebied-klanten eind 2026 proactief op de vergeten € 5 miljoen ISDE-windpot: met ruim 94% onbenut budget "
                "en € 140 per m² rotoroppervlak levert een erfwindmolen vaak 25% tot 35% directe cash-subsidie op zonder Vpb-afhankelijkheid."
            ),
            "stackingLinks": [
                {"label": "Verplichte vooraf-regel vóór opdrachtbevestiging", "relation": "Vervolgstap", "targetModuleId": 118},
                {"label": "Realisatietermijn 24 mnd, uitstel & vaststellingsbewijzen", "relation": "Vervolgstap", "targetModuleId": 126},
                {"label": "VvE-uitzondering & agrarische afbakening (Module 128)", "relation": "Combineren", "targetModuleId": 128}
            ]
        },
        "scenes": [
            {
                "title": "1. De Vergeten Pot: € 5 Miljoen Exclusief voor Zakelijke Wind",
                "durationSec": 75,
                "citation": "RVO.nl/isde/zakelijke-gebruikers/kleinschalige-windturbine & Budget (02-12-2026)",
                "spokenText": (
                    "Terwijl de algemene ISDE-pot van vijfhonderd miljoen euro in december 2026 vrijwel leegloopt, ligt er een verborgen goudmijn voor "
                    "adviseurs te wachten: het aparte windbudget van vijf miljoen euro, exclusief voor zakelijke gebruikers. Per twee december 2026 waren "
                    "er pas veertien aanvragen ingediend voor een totaalclaim van slechts driehonderdduizend euro. Er ligt dus nog ruim vierenhalf miljoen "
                    "euro klaar, en de regeling voor kleine windturbines is inmiddels verlengd tot en met eenendertig december 2027!"
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "ISDE Kleine Windturbines 2026 (Alleen Zakelijk)",
                    "subheading": "Eigen budgetpot los van warmtepompen/isolatie — loopt t/m 31-12-2027",
                    "items": [
                        {"label": "Apart Windbudget 2026", "value": "€ 5,0 mln", "note": "Slechts € 0,3 mln geclaimd (14 aanvragen t/m dec 2026)", "tone": "success"},
                        {"label": "Maximaal Subsidiebedrag", "value": "€ 140 / m²", "note": "Per m² rotoroppervlak (bijv. 177 m² rotor = € 24.780 cash!)", "tone": "primary"},
                        {"label": "Ashoogte & Rotor", "value": "<=15 m · >=50 m²", "note": "Standaard erfmolenmaat <=15m ashoogte; min. 50 m² rotor per turbine", "tone": "primary"},
                        {"label": "Netaansluiting", "value": "<= 3 x 80 A", "note": "Uitsluitend op een kleinverbruikersaansluiting; niet met EIA/SDE++", "tone": "warning"}
                    ],
                    "callout": "Let op: ook VvE's, verenigingen en stichtingen mogen voor een kleine windturbine wél bij ISDE terecht!"
                }
            },
            {
                "title": "2. Technische Eisen: Ashoogte, Rotoroppervlak & 3x80 A",
                "durationSec": 80,
                "citation": "RVO ISDE Kleinschalige windturbine (Voorwaarden)",
                "spokenText": (
                    "Aan welke technische spelregels moet de windturbine voldoen? Eén: elke afzonderlijke windturbine moet een rotoroppervlak hebben "
                    "van minimaal vijftig vierkante meter — miniturbines op een dak vallen dus direct af. Je mag wel meerdere turbines van minstens vijftig "
                    "vierkante meter in één project combineren. Twee: voor kleine erfwindmolens hanteren gemeenten en provincies vrijwel altijd een "
                    "maximale ashoogte van vijftien meter. Drie: de turbine moet in Nederland worden aangesloten op een kleinverbruikersaansluiting van maximaal drie maal tachtig ampère."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "4 Technische Randvoorwaarden Kleine Windturbine",
                    "subheading": "Check alle vier vóór het uitwerken van de aanvraag",
                    "items": [
                        {"label": "Rotoroppervlak", "value": "Min. 50 m² per turbine", "note": "Cirkel pi x r² (diameter >= 8 m). Meerdere turbines >=50 m² toegestaan", "tone": "success"},
                        {"label": "Ruimtelijke grens", "value": "Ashoogte <= 15 meter", "note": "Standaard grens in gemeentelijke/provinciale erfmolen-regels", "tone": "primary"},
                        {"label": "Netaansluiting", "value": "Max. 3 x 80 A", "note": "Kleinverbruik vereist; grootverbruik (>3x80 A) is uitgesloten in ISDE", "tone": "error"},
                        {"label": "Installatie & Eigendom", "value": "Nieuw · Erkend bedrijf", "note": "Geen gebruikte turbine; binnen 24 mnd gebruiken & min. 1 jr bezit", "tone": "neutral"}
                    ],
                    "callout": "Let op: de vaak genoemde oude bovengrens van 500 m² gezamenlijk rotoroppervlak is geschrapt, maar 3x80 A blijft de grens!"
                }
            },
            {
                "title": "3. Berekening: € 140 per m² Rotoroppervlak vs. EIA",
                "durationSec": 80,
                "citation": "RVO ISDE Kleinschalige windturbine & Brochure EIA 2026",
                "spokenText": (
                    "Hoe reken je de ISDE-subsidie voor een kleine erfwindmolen uit? Simpel en zeer royaal: maximaal honderdveertig euro per vierkante meter "
                    "rotoroppervlak. Heeft een populaire agrarische erfmolen een rotordiameter van vijftien meter, dan is de straal zeven komma vijf meter "
                    "en het rotoroppervlak circa honderdzevenenzeventig vierkante meter. Maal honderdveertig euro levert dat bijna vijfentwintigduizend euro "
                    "cash op — vaak dertig procent van de aanschafprijs! Dat verslaat de tien procent netto EIA-aftrek met enorme voorsprong."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekensom: Erfwindmolen (15 m Diameter = 177 m² Rotor)",
                    "subheading": "Waarom ISDE cash vrijwel altijd wint van EIA op kleine windturbines",
                    "items": [
                        {"label": "Rotoroppervlak (pi x r²)", "value": "176,7 m²", "note": "Bij diameter 15,0 m (r = 7,5 m -> 3,1416 x 56,25 = 176,7 m²)", "tone": "primary"},
                        {"label": "ISDE Cash (x € 140)", "value": "€ 24.738 bruto", "note": "Circa 33% van € 74.000 investering (ook bij verlies of 0% Vpb!)", "tone": "success"},
                        {"label": "Ter vergelijking: EIA (25,8%)", "value": "€ 7.637 netto", "note": "40% x € 74.000 x 25,8% Vpb -> ISDE levert > € 17.000 meer op!", "tone": "warning"},
                        {"label": "Samenloop", "value": "Nooit combineren", "note": "ISDE en EIA of SDE++ mogen nooit op dezelfde windturbine", "tone": "error"}
                    ],
                    "callout": "Vanaf 1 januari 2027 stopt salderen: hoge eigen windproductie in de winter maakt erfmolens extra rendabel!"
                }
            },
            {
                "title": "4. De Cruciale Vergunningseis (Aanvraag vs. Vaststelling)",
                "durationSec": 85,
                "citation": "RVO ISDE Kleinschalige windturbine (Omgevingsvergunning)",
                "spokenText": (
                    "Let bij kleine windturbines op een unieke tweeslag rond de omgevingsvergunning, want hier gaat het zonder goede begeleiding mis. "
                    "Om ISDE te mogen aanvragen hoeft de vergunning nog niet verleend te zijn, maar je moet wél bij de aanvraag al aantonen dat de "
                    "omgevingsvergunning officieel bij de gemeente is aangevraagd! Zonder dat aanvraagbewijs wijst RVO af. Vervolgens heb je tot de "
                    "vaststelling — dus na realisatie binnen vierentwintig maanden — de tijd om de definitief verleende omgevingsvergunning te overleggen."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Tweeslag Omgevingsvergunning in Mijn RVO",
                    "subheading": "Aangevraagd bij subsidieaanvraag -> Verleend bij subsidievaststelling",
                    "items": [
                        {"label": "Moment 1 · Vóór ISDE-aanvraag", "value": "Vergunning AANGEVRAAGD", "note": "Upload DSO/Omgevingsloket-ontvangstbevestiging direct bij ISDE-indiening", "tone": "warning"},
                        {"label": "Moment 2 · Koopovereenkomst", "value": "Ná ISDE-aanvraag", "note": "Ook voor wind geldt keihard: pas turbine kopen nadat ISDE is ingediend!", "tone": "error"},
                        {"label": "Moment 3 · Bij Vaststelling", "value": "Vergunning VERLEEND", "note": "Definitieve omgevingsvergunning verplicht meesturen voor uitbetaling", "tone": "success"}
                    ],
                    "callout": "Let op: sommige gemeenten stellen voor ashoogte <=15m strikte voorwaarden (geluid, slagschaduw, erfgrensafstand)."
                }
            },
            {
                "title": "5. Top-3 Valkuilen bij Kleine Windturbines",
                "durationSec": 80,
                "citation": "RVO Uitvoeringspraktijk Wind & Omgevingswet",
                "spokenText": (
                    "Welke drie risico's moet je als specialist vooraf tackelen? Ten eerste: de aansluitwaarde. Blijkt bij controle van de energierekening "
                    "dat een groot melkveebedrijf een drie maal honderd ampère aansluiting heeft in plaats van drie maal tachtig ampère, dan vervalt het "
                    "hele ISDE-recht. Ten tweede: vergunningsvertraging door bezwaren of ecologische onderzoeken waardoor vierentwintig maanden te krap wordt "
                    "— vraag dan op tijd uitstel aan! Ten derde: onterecht denken dat VvE's of stichtingen niet mee mogen doen."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "3 Valkuilen bij Kleine Windturbines",
                    "subheading": "Check hoofdzekering, vergunningdoorlooptijd en bestemmingsplan",
                    "items": [
                        {"label": "1. Grootverbruik (>3x80 A)", "value": "Directe afwijzing", "note": "Check altijd het EAN-aansluitregister (niet gokken met agrariërs!)", "tone": "error"},
                        {"label": "2. Geen aanvraagbewijs DSO", "value": "Te vroege ISDE-indiening", "note": "Zonder ingediende omgevingsvergunningaanvraag geen ontvankelijke ISDE", "tone": "error"},
                        {"label": "3. Bouwvertraging >24 mnd", "value": "Te laat uitstel vragen", "note": "Dien tijdig Wijzigingsverzoek in vóór verstrijken 24-maanden termijn", "tone": "warning"}
                    ],
                    "callout": "Controleer gemeentelijk erfmolenbeleid (sommige provincies eisen landschappelijke inpassing of ecologische quickscan)."
                }
            },
            {
                "title": "6. Adviesroute Erfwindmolen voor Klanten",
                "durationSec": 80,
                "citation": "Subvention Academy Specialist Wind",
                "spokenText": (
                    "Hoe zet je dit direct om in winstgevend advieswerk bij Subvention? Inventariseer in je agrarische en kust-portefeuille welke klanten "
                    "een kleinverbruikersaansluiting tot drie maal tachtig ampère en een hoog jaarverbruik hebben, zoals melkrobots, koelcellen of warmtepompen. "
                    "Zet eerst het vergunningstraject voor maximaal vijftien meter ashoogte in gang, dien daarna met eHerkenning de ISDE-aanvraag in uit "
                    "de ruime vijf-miljoen-pot, en zorg dat de turbine pas daarna wordt besteld. Zo claim je tot ruim vijfentwintigduizend euro gratis liquiditeit."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappenplan ISDE Kleine Windturbine",
                    "subheading": "Van erfcheck tot € 140/m² cash-uitbetaling",
                    "items": [
                        {"label": "1. Technische Quickscan", "value": "3x80 A · >=50 m² · <=15m", "note": "Check hoofdaansluiting, rotoroppervlak en provinciaal windbeleid", "tone": "primary"},
                        {"label": "2. Vergunning Indienen", "value": "Omgevingsloket (DSO)", "note": "Vraag omgevingsvergunning aan vóórdat je het ISDE-portaal opent", "tone": "warning"},
                        {"label": "3. ISDE Vooraf Claimen", "value": "Uit € 5 mln Windpot", "note": "Ongetekende offerte + vergunningaanvraag uploaden; dan pas bestellen", "tone": "success"},
                        {"label": "4. Realisatie & Vaststelling", "value": "<24 mnd · Verleend", "note": "Binnen 13 wkn na ingebruikname vaststellen met definitieve vergunning", "tone": "neutral"}
                    ],
                    "callout": "Windbudget 2026 heeft nog € 4,7 mln over — maak eind 2026 en in 2027 actief jacht op deze kans!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Hoeveel apart subsidiebudget is er in 2026 beschikbaar voor kleinschalige windturbines voor zakelijke gebruikers, en hoe vol was dit potje begin december 2026?",
                "options": [
                    "€ 500 miljoen, dat volledig gedeeld wordt met isolatie en warmtepompen",
                    "€ 5 miljoen apart budget, waarvan per 2 december 2026 pas € 0,3 miljoen (14 aanvragen) was geclaimd",
                    "€ 1 miljoen apart budget, dat al in januari was uitgeput",
                    "€ 25 miljoen alleen voor particulieren met een koopwoning"
                ],
                "correct": 1,
                "explanation": "Voor zakelijke kleine windturbines is in 2026 een apart budget van € 5 miljoen beschikbaar (verlengd t/m 31-12-2027). Per 02-12-2026 was daar slechts € 0,3 miljoen uit geclaimd, zodat er nog ruim € 4,7 miljoen beschikbaar was.",
                "citation": "RVO ISDE: Stand van zaken budget (02-12-2026)"
            },
            {
                "question": "Een akkerbouwer in Groningen bestelt een kleine erfwindmolen met ashoogte 15 meter en een rotoroppervlak van 160 m² op zijn 3x80 A aansluiting. Hoe hoog is de maximale ISDE-subsidie in 2026?",
                "options": [
                    "€ 10.560 (€ 66 per m² rotoroppervlak)",
                    "€ 22.400 (€ 140 per m² rotoroppervlak)",
                    "€ 36.000 (€ 225 per m²)",
                    "€ 0, want akkerbouwers mogen geen erfwindmolen plaatsen"
                ],
                "correct": 1,
                "explanation": "De maximale ISDE-subsidie voor kleinschalige windturbines bedraagt € 140 per m² rotoroppervlak (160 m² x € 140 = € 22.400).",
                "citation": "RVO ISDE: Kleinschalige windturbine zakelijke gebruikers"
            },
            {
                "question": "Aan welke netaansluitingseis en minimale afmeting moet elke kleinschalige windturbine in de ISDE voldoen?",
                "options": [
                    "Grootverbruikersaansluiting (>3x80 A) en rotoroppervlak minimaal 20 m²",
                    "Kleinverbruikersaansluiting (totale maximale doorlaatwaarde 3x80 A) en rotoroppervlak minimaal 50 m² per turbine",
                    "Geen aansluiteis en rotoroppervlak maximaal 15 m²",
                    "Aansluiting 3x25 A en minimaal 500 m² rotoroppervlak"
                ],
                "correct": 1,
                "explanation": "RVO vereist bij ISDE voor kleine windturbines een minimaal rotoroppervlak van 50 m² per afzonderlijke windturbine en aansluiting op het elektriciteitsnet met een maximale doorlaatwaarde van 3x80 A.",
                "citation": "RVO ISDE Kleinschalige windturbine (Voorwaarden)"
            },
            {
                "question": "Welke regel geldt in de zakelijke ISDE rondom de omgevingsvergunning bij het aanvragen en vaststellen van een kleine windturbine?",
                "options": [
                    "Een omgevingsvergunning is niet nodig tot 15 meter ashoogte",
                    "Bij de ISDE-aanvraag moet je aantonen dat de omgevingsvergunning is aangevraagd; bij de vaststelling moet de definitieve vergunning verleend zijn",
                    "De omgevingsvergunning moet al 2 jaar vóór de aanvraag verleend zijn",
                    "RVO vraagt zelf de omgevingsvergunning aan bij de gemeente namens de klant"
                ],
                "correct": 1,
                "explanation": "Bij de subsidieaanvraag moet je laten zien dat een omgevingsvergunning voor het windturbineproject is aangevraagd; bij de vaststellingsaanvraag (na realisatie) moet je in het bezit zijn van deze verleende omgevingsvergunning.",
                "citation": "RVO ISDE: Kleinschalige windturbine zakelijke gebruikers"
            },
            {
                "question": "Een VvE (Vereniging van Eigenaars) van een appartementencomplex aan de kust heeft een gemeenschappelijke kleinverbruikersaansluiting (3x63 A) en wil een kleine windturbine van 60 m² rotoroppervlak plaatsen. Mag deze VvE hiervoor ISDE aanvragen?",
                "options": [
                    "Nee, VvE's zijn voor alle maatregelen uitgesloten van ISDE en moeten altijd naar SVVE",
                    "Ja! Hoewel VvE's voor warmtepompen, zonneboilers en warmtenetten naar SVVE moeten, kunnen zij voor een kleine windturbine wél bij ISDE terecht",
                    "Alleen als iedere bewoner individueel via DigiD aanvraagt",
                    "Nee, kleine windturbines zijn alleen voor agrarische bedrijven met SBI-code 01"
                ],
                "correct": 1,
                "explanation": "Volgens RVO zijn VvE's voor warmtepompen, zonneboilers en warmtenetten aangewezen op de SVVE, maar voor kleinschalige windturbines kunnen VvE's uitdrukkelijk terecht bij de ISDE.",
                "citation": "RVO ISDE Zakelijke gebruikers (Afbakening VvE)"
            },
            {
                "question": "Mag een ondernemer zijn kleine windturbine (ashoogte 15 m, 100 m² rotor) combineren met EIA of SDE++ op dezelfde turbine?",
                "options": [
                    "Ja, ISDE (€ 140/m²) plus EIA (40% aftrek) mogen op dezelfde windturbine worden gestapeld",
                    "Nee, voor dezelfde windturbine is samenloop tussen ISDE en EIA of SDE++ uitgesloten",
                    "Alleen als de helft op de werk-BV en de helft op de holding wordt geboekt",
                    "Ja, mits de subsidie onder € 10.000 blijft"
                ],
                "correct": 1,
                "explanation": "Voor dezelfde windturbine krijgt de zakelijke gebruiker maar één keer overheidssteun: combineren met EIA of SDE++ is verboden. Wel zijn ISDE-windturbines veruit de sterkste keuze (€ 140/m² vs. 10,3% EIA).",
                "citation": "RVO ISDE Kleinschalige windturbine (Samenloop)"
            }
        ],
        "onePager": [
            {"title": "Apart Windbudget", "body": "€ 5,0 mln apart zakelijk budget in 2026 (dec 2026 pas € 0,3 mln geclaimd!). Regeling verlengd t/m 31 december 2027."},
            {"title": "Subsidiebedrag 2026", "body": "Maximaal € 140 per m² rotoroppervlak (bijv. 15m diameter = 177 m² -> € 24.780 cash). Verslaat vrijwel altijd de EIA!"},
            {"title": "Maat- & Hoogte-eisen", "body": "Minimaal 50 m² rotoroppervlak per turbine (meerdere turbines mogelijk); erfmolens praktisch ashoogte <= 15 meter (gemeentebeleid)."},
            {"title": "Kleinverbruik <= 3x80 A", "body": "Aansluiting op het net moet kleinverbruik zijn (max. 3x80 A). Grootverbruikersaansluitingen (>3x80 A) worden afgewezen."},
            {"title": "Vergunning-Tweeslag", "body": "Bij ISDE-aanvraag bewijs van AANGEVRAAGDE omgevingsvergunning meesturen; bij vaststelling definitief VERLEENDE vergunning tonen."},
            {"title": "Timing & Installateur", "body": "Zoals altijd zakelijk: eerst ISDE aanvragen vóór koopovereenkomst. Erkend installateur verplicht; nieuw toestel; <24 mnd gebruiken."},
            {"title": "VvE-Uitzondering!", "body": "VvE's gaan voor warmte naar SVVE, maar mogen voor een kleinschalige windturbine wél zakelijke ISDE aanvragen."},
            {"title": "Geen EIA/SDE++ Combi", "body": "Nooit ISDE-windturbine stapelen met EIA of SDE++ op dezelfde installatie. Wel te combineren met ISDE-warmtepomp in zelfde bedrijf."}
        ]
    }
])

MODULES.extend([
    {
        "id": 123,
        "code": "Module 123",
        "scheme": "ISDE",
        "track": "Fiscale Afweging, Portaal & Doelgroepen",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Verplichte aanvraag VOORAF (zakelijk!)",
        "title": "ISDE Zakelijk vs. EIA 2026: Het Exacte Rekenmodel (Cash vs. 40% Aftrek)",
        "durationSec": 480,
        "durationLabel": "8:00",
        "estManualReadMin": 70,
        "teams": ["Alle teams", "Vastgoed", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026 & RVO ISDE Zakelijk (Samenloop & Rekenregels)",
        "legalBasis": "Wet IB 2001 art. 3.42 (EIA); Wet Vpb 1969; Regeling nationale EZK- en LNV-subsidies Titel 4.5 (ISDE)",
        "context": {
            "policyWhy": (
                "Ondernemers die onder de inkomsten- of vennootschapsbelasting vallen, mogen op één bedrijfsmiddel nooit ISDE en EIA combineren. "
                "Omdat ISDE een vast normbedrag per apparaat uitkeert en EIA 40% van de totale projectinvestering aftrekt van de fiscale winst, "
                "verschuift het omslagpunt sterk per belastingtarief, kW-prijs, bijkomend installatiewerk en afschrijvingsduur. Alleen een exact netto-rekenmodel voorkomt verkeerde keuzes."
            ),
            "clientSignals": [
                "\"We zetten de warmtepomp gewoon zowel in de ISDE als in de EIA-melding, lekker dubbel voordeel!\" -> Verboden samenloop! Vooraf rekenen en één route kiezen.",
                "\"Onze B.V. zit in de lage Vpb-schijf (19%) of draait net break-even.\" -> Reken na: bij 19% Vpb geeft EIA slechts 7,60% netto voordeel; ISDE cash wint dan bijna altijd.",
                "\"De warmtepomp kost € 35.000, maar met bronboringen, buffervaten en nieuw leidingwerk komt de factuur op € 140.000.\" -> Grote kans voor EIA! EIA pakt 40% over de hele € 140.000 (tot € 2.000/kW), ISDE alleen over het toestel.",
                "\"We zijn een eenmanszaak of VOF in de hoogste IB-schijf (49,5%).\" -> Let op: na 12,7% MKB-winstvrijstelling levert EIA ~17,3% netto belastingvoordeel op! Dat verslaat ISDE regelmatig.",
                "\"We houden de gasaansluiting in onze bakkerij nog nodig voor de ovens naast de lucht-waterwarmtepomp.\" -> Kies EIA! EIA kent géén verplichting om de aardgasmeter weg te halen.",
                "\"We plaatsen het systeem in een splinternieuw bedrijfspand (bouwjaar 2025).\" -> ISDE is verboden (eis <2019); controleer direct of de investering onder EIA-nieuwbouweisen past."
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Waar ISDE Cash Wint",
                    "title": "Groothandel BV (19% Vpb-schijf) met 32 kW A+++ lucht-waterwarmtepomp",
                    "sector": "Groothandel & Opslag (MKB BV, winst < € 200.000)",
                    "investment": "€ 44.000 all-in (R290 warmtepomp + plaatsing; aardgasmeter gaat weg)",
                    "calculation": "EIA: 40% x € 44.000 = € 17.600 aftrek x 19% Vpb = € 3.344 netto. ISDE: € 1.025 + (32 x € 225) + € 200 = € 8.425 bruto -> na 19% afschrijvingscorrectie (ca. € 1.350 PV) = € 7.075 netto!",
                    "outcome": "ISDE wint met +€ 3.731 netto cashvoordeel (16,1% netto subsidie tegenover 7,6% via EIA) + directe liquiditeit."
                },
                {
                    "label": "Casus B · Waar 40% EIA Wint",
                    "title": "Drukkerij BV (25,8% Vpb) met 90 kW bodemwarmtepomp incl. bronboringen & afgifte",
                    "sector": "Industrie / Grafisch (Winst > € 200.000, Vpb 25,8%)",
                    "investment": "€ 210.000 totaal (machine € 75.000 + bronboringen, leidingwerk en buffervat € 135.000; R290/halogeenvrij, SCOP 4,6)",
                    "calculation": "EIA (max € 2.000/kW -> max € 180.000, of via volledige code-grenzen): 40% x € 180.000 = € 72.000 aftrek x 25,8% = € 18.576 netto. ISDE normbedrag (90 kW bodem zonder code) ca. € 15.500 bruto -> ~€ 12.100 netto na Vpb-afschrijvingscorrectie.",
                    "outcome": "EIA wint met +€ 6.476 netto voordeel (én geen gedoe met gasmeter of pandbouwjaar <2019 als het nieuwbouw is)."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Valkuil",
                    "title": "Bruto ISDE vergelijken met netto EIA zonder Vpb/IB-afschrijvingscorrectie",
                    "risk": "Wie € 10.000 bruto ISDE naast € 9.500 netto EIA zet, kiest ten onrechte voor ISDE. Want die € 10.000 ISDE verlaagt de fiscale boekwaarde met € 10.000, wat bij 25,8% Vpb ruim € 2.100 aan toekomstige afschrijving kost!",
                    "recovery": "Bereken ISDE altijd netto na belastingeffect: ISDE_netto ≈ ISDE_bruto x (1 - belastingtarief x 0,85 contantewaardefactor)."
                },
                {
                    "rank": "#2 Valkuil",
                    "title": "KIA (Kleinschaligheidsinvesteringsaftrek) en IB MKB-winstvrijstelling vergeten",
                    "risk": "Bij een eenmanszaak/VOF is 40% EIA in de 49,5%-schijf niet 19,8% waard, maar na 12,7% MKB-winstvrijstelling ~17,3%. En let op de KIA-drempels: een lagere boekwaarde door ISDE kan soms gunstig of ongunstig uitpakken.",
                    "recovery": "Draai het volledige fiscale plaatje door inclusief rechtsvorm (BV vs. IB), winstverwachting en overige jaarlijkse KIA-investeringen."
                },
                {
                    "rank": "#3 Valkuil",
                    "title": "Denken dat elk ISDE-model automatisch aan de strengere EIA-Energielijst voldoet",
                    "risk": "Adviseurs kiezen op papier voor EIA vanwege de som, maar ontdekken na bestelling dat de R32-warmtepomp of te lage SCOP wordt afgekeurd onder Energielijstcode 211107.",
                    "recovery": "Toets vóór de keuze altijd óók de technische haalbaarheid in de Energielijst 2026 (halogeenvrij koudemiddel, SCOP >= 4,0 bij 35°C)."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 · Fiscaal Profiel Ophalen",
                    "detail": "Noteer rechtsvorm (BV, IB, Non-profit), marginaal belastingtarief (0%, 19%, 25,8% Vpb of 36,97%/49,5% IB) en verwachte fiscale winst."
                },
                {
                    "step": "Stap 2 · Dubbele Berekening Draaien",
                    "detail": "Reken zowel ISDE netto (bruto minus contante waarde afschrijvingsverlies) als EIA netto (40% x subsidiabele CAPEX x effectief tarief)."
                },
                {
                    "step": "Stap 3 · Randvoorwaarden-Matrix",
                    "detail": "Toets bouwjaar (<2019), koudemiddel (R290 vs R32), aardgasmeter-verwijdering en timing (vooraf ISDE vs <3 mnd EIA)."
                },
                {
                    "step": "Stap 4 · Adviesrapport Vastleggen",
                    "detail": "Presenteer beide scenario's in één overzicht aan de klant en dien de winnende regeling tijdig in via Mijn RVO."
                }
            ],
            "nlBestPractice": (
                "Hanteer als vuistregel het Subvention Omslagpunt: bij 19% Vpb of verlies wint ISDE bijna altijd; bij 25,8% Vpb of 49,5% IB + dure "
                "bijkomende installatiekosten (> € 2.000/kW of bronboringen) wint meestal EIA — maar maak altijd de exacte netto som inclusief afschrijvingscorrectie."
            ),
            "stackingLinks": [
                {"label": "EIA 2026 Basisregels, 40% aftrek & VOF-samentelling", "relation": "Alternatief", "targetModuleId": 1},
                {"label": "EIA Warmtepompen Gebouwen: code 211107/08 & max € 2.000/kW", "relation": "Alternatief", "targetModuleId": 8},
                {"label": "Te laat voor ISDE? Herstelroute binnen 3 maanden via EIA", "relation": "Vervolgstap", "targetModuleId": 124}
            ]
        },
        "scenes": [
            {
                "title": "1. Waarom Kiezen? Het Verbod op Samenloop ISDE & EIA",
                "durationSec": 75,
                "citation": "Brochure EIA 2026 & RVO ISDE Voorwaarden",
                "spokenText": (
                    "Eén van de meest waardevolle diensten van een Subvention-adviseur is niet simpelweg een formulier invullen, maar vooraf de slimste "
                    "subsidieknop kiezen. Want op hetzelfde bedrijfsmiddel — zoals één warmtepomp, zonneboiler of windturbine — mag je de zakelijke ISDE "
                    "en de EIA nóóit combineren. Kies je ISDE, dan vervalt EIA op die installatie. Kies je EIA, dan is ISDE verboden. Om eerlijk te "
                    "adviseren leggen we dus eerst de twee totaal verschillende rekenmechanismes naast elkaar."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "ISDE Cash vs. EIA Aftrek: Fundamentele Verschillen",
                    "subheading": "Nooit stapelen op hetzelfde bedrijfsmiddel — altijd vooraf doorrekenen",
                    "items": [
                        {"label": "ISDE Zakelijk (Cash)", "value": "Vast normbedrag", "note": "Onafhankelijk van aanschafprijs en winst; altijd VOORAF aanvragen", "tone": "primary"},
                        {"label": "EIA 2026 (Fiscaal)", "value": "40% winstaftrek", "note": "Over werkelijke projectkosten (tot plafond); melden <3 mnd na order", "tone": "success"},
                        {"label": "Netto EIA bij Vpb", "value": "7,60% of 10,32%", "note": "7,60% bij 19% Vpb (<=€200k winst); 10,32% bij 25,8% Vpb (>€200k)", "tone": "primary"},
                        {"label": "Netto EIA bij IB (MKB)", "value": "~12,9% – 17,3%", "note": "Inclusief effect 12,7% MKB-winstvrijstelling in 2026 (indien winst!)", "tone": "warning"}
                    ],
                    "callout": "ISDE kijkt alleen naar kW/kWh/m² van het apparaat; EIA kijkt naar de volledige factuur!"
                }
            },
            {
                "title": "2. De Verborgen Fiscale Factor: Afschrijvingscorrectie op ISDE",
                "durationSec": 85,
                "citation": "Wet IB 2001 / Wet Vpb 1969 (Kostprijs na investeringssubsidie)",
                "spokenText": (
                    "Hier maken veel beginnende adviseurs een klassieke rekenfout. Stel, een B.V. in de hoge Vpb-schijf van vijfentwintig komma acht procent "
                    "krijgt tienduizend euro ISDE-subsidie. Is dat tienduizend euro netto voordeel? Nee! Want fiscaal moet die tienduizend euro worden afgetrokken "
                    "van de aanschafwaarde op de balans. Over een afschrijvingstermijn van tien jaar loopt de B.V. dus tienduizend euro afschrijving mis, "
                    "wat contant gemaakt ruim tweeduizend euro extra Vpb kost. Bruto tienduizend euro ISDE is netto ongeveer achtenzeventig honderd euro waard!"
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Netto-Formule: Bruto ISDE Corrigeren voor Belasting",
                    "subheading": "Investeringssubsidie verlaagt de fiscale boekwaarde (= minder afschrijving)",
                    "items": [
                        {"label": "Stichting / Verlies-BV (0%)", "value": "100% Netto", "note": "€ 10.000 ISDE = € 10.000 netto cash (EIA levert € 0 op!)", "tone": "success"},
                        {"label": "MKB BV (19% Vpb)", "value": "~84% Netto", "note": "€ 10.000 ISDE minus ~€ 1.600 PV afschrijvingsverlies = ~€ 8.400 netto", "tone": "primary"},
                        {"label": "Grote BV (25,8% Vpb)", "value": "~78–80% Netto", "note": "€ 10.000 ISDE minus ~€ 2.150 PV afschrijvingsverlies = ~€ 7.850 netto", "tone": "warning"},
                        {"label": "IB-ondernemer (49,5%)", "value": "~65% Netto", "note": "Hoge IB-schijf (na 12,7% vrijstelling) drukt netto waarde ISDE flink!", "tone": "error"}
                    ],
                    "callout": "Bij EIA blijft de gewone afschrijving 100% intact en komt de 40% EIA er bóvenop als extra aftrek!"
                }
            },
            {
                "title": "3. De Tweede Sleutel: Kale Apparaatnorm vs. Integrale CAPEX",
                "durationSec": 80,
                "citation": "Brochure EIA Energielijst 2026 (code 211107) & RVO ISDE",
                "spokenText": (
                    "De tweede beslissende factor in het rekenmodel is welke kosten er op de offerte staan. De ISDE betaalt uitsluitend een vast bedrag "
                    "voor de machine zelf. Of de installateur nu vijfduizend of vijftigduizend euro rekent voor leidingwerk, buffervaten, dakdoorvoeren of "
                    "bodemboringen, je ISDE stijgt er geen euro door. Bij de EIA tel je al die noodzakelijke installatiekosten wél mee — tot tweeduizend euro "
                    "per kilowatt voor lucht-water onder code tweehonderdelf honderdzeven. Bij dure totaalsystemen trekt de EIA dus keihard aan het langste eind."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Kostenbasis-Verschil: Normbedrag vs. Integrale Factuur",
                    "subheading": "Hoe hoger de installatiekosten per kW, hoe aantrekkelijker de EIA wordt",
                    "items": [
                        {"label": "ISDE Kostenbasis", "value": "Ongeacht factuur", "note": "€ 225/kW lucht-water blijft gelijk bij goedkope én dure plaatsing", "tone": "primary"},
                        {"label": "EIA Kostenbasis", "value": "Totale aanschaf/montage", "note": "Buffervaten, leidingen, regeling & bronboringen tellen mee (tot plafond)", "tone": "success"},
                        {"label": "KIA-Interactie", "value": "EIA + KIA mag!", "note": "EIA combineert met KIA (28% tot € 70k in 2026); ISDE verlaagt KIA-grondslag", "tone": "primary"},
                        {"label": "Liquiditeit & Snelheid", "value": "ISDE binnen enkele mnd", "note": "EIA-voordeel komt pas bij de jaarlijkse IB/Vpb-aangifte (of voorlopige aanslag)", "tone": "neutral"}
                    ],
                    "callout": "Omslagpunt lucht-water (25,8% Vpb): pas als all-in kosten boven ~€ 1.800–€ 2.100/kW komen, passeert EIA vaak de ISDE!"
                }
            },
            {
                "title": "4. Beslismatrix 2026: Wie Wint Wanneer?",
                "durationSec": 80,
                "citation": "Subvention Beslismatrix ISDE vs. EIA 2026",
                "spokenText": (
                    "Laten we de beslismatrix scherp neerzetten. ISDE Cash wint in vijf situaties: bij stichtingen en overheden zonder Vpb, bij verlieslatende "
                    "of laag-winstgevende bedrijven in het negentienprocents Vpb-tarief, bij compacte warmtepompen en kleine zonneboilers tot vijf vierkante meter, "
                    "bij erfwindturbines waar ISDE een derde van de investering vergoedt, en wanneer de warmtepomp R32 gebruikt. EIA wint bij hoge Vpb of IB "
                    "met hoge bijkomende boor- of montagekosten, bij nieuwbouw ná 2019, bij lucht-lucht airco's en als de klant al heeft getekend."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "De Beslismatrix: ISDE vs. EIA in 1 Oogopslag",
                    "subheading": "Combineer fiscaal rendement met harde technische uitsluitingsgronden",
                    "items": [
                        {"label": "Kies ISDE Zakelijk", "value": "Non-profit / 19% Vpb / Wind", "note": "Ook bij R32-pompen, compacte units <€1.800/kW of zonneboilers <=5 m²", "tone": "success"},
                        {"label": "Kies EIA (40% aftrek)", "value": "25,8% Vpb + Hoge CAPEX", "note": "Bij dure bronboringen, nieuwbouw (>2019), behoud gasmeter of lucht-lucht", "tone": "primary"},
                        {"label": "Verplichte EIA-route", "value": "Al getekend (<3 mnd)!", "note": "Zodra opdracht getekend is vóór melding blijft alleen EIA (binnen 3 mnd) over", "tone": "error"}
                    ],
                    "callout": "Vergeet niet: ook bij twee maatregelen op één dak/pand (warmtepomp = ISDE, isolatie/PV = EIA) mag je wél verdelen!"
                }
            },
            {
                "title": "5. Top-3 Valkuilen in de Adviescalculatie",
                "durationSec": 80,
                "citation": "Subvention Kwaliteitstoets & RVO Samentelbepaling 2026",
                "spokenText": (
                    "Let bij de fiscale afweging op drie venijnige valkuilen. Eén: bij de EIA geldt sinds één januari 2026 de samentelbepaling voor een eigen "
                    "onderneming en een VOF voor het maximumplafond, al raak je die honderddrieënvijftig miljoen niet snel — wél belangrijk bij KIA-staffels! "
                    "Twee: als je klant kiest voor een lucht-waterwarmtepomp in ISDE maar achteraf zijn gasaansluiting niet kan missen, blokkeert de uitbetaling. "
                    "En drie: beloof nooit EIA zonder dat het koudemiddel en de SCOP-eis van de Energielijst 2026 keihard gecheckt zijn."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "3 Reken- & Adviesvalkuilen bij ISDE vs. EIA",
                    "subheading": "Waar ogenschijnlijk slimme berekeningen in de praktijk spaak lopen",
                    "items": [
                        {"label": "1. Gasmeter nodig voor proces", "value": "ISDE lucht-water stopt!", "note": "Kan gasmeter niet weg? Dan levert ISDE € 0 bij vaststelling -> kies EIA!", "tone": "error"},
                        {"label": "2. R32 in EIA code 211107", "value": "Halogeenvrij-eis", "note": "R32 voldoet wél voor ISDE (<750 GWP), maar NIET voor code 211107 EIA!", "tone": "error"},
                        {"label": "3. Verliesjaar / Carry-back", "value": "Uitgesteld effect", "note": "EIA in een verliesjaar schuift pas door naar winstjaren; ISDE is direct cash", "tone": "warning"}
                    ],
                    "callout": "Check bij elke berekening óók de kasstroombehoefte: directe liquiditeit (ISDE) weegt voor MKB vaak zwaarder!"
                }
            },
            {
                "title": "6. Van Rekensom naar Definitief Klantadvies",
                "durationSec": 80,
                "citation": "Subvention Adviesstandaard 2026",
                "spokenText": (
                    "Zo breng je het rekenmodel professioneel naar de klant. Leg in een simpel één-pagina overzicht naast elkaar: de investering, de "
                    "bruto én netto ISDE-waarde na afschrijvingseffect, en de netto EIA-besparing rekening houdend met het werkelijke belastingtarief. "
                    "Benoem daarbij direct de randvoorwaarden zoals het vooraf tekenen en de gasmeter-eis. En blijkt tijdens dat gesprek dat de klant "
                    "twee weken geleden toch stiekem al getekend heeft? Dan schakel je direct naar de reddingsoperatie van Module 124."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Rekenmodel in de Klantpresentatie",
                    "subheading": "Transparant onderbouwd advies voorkomt achteraf-spijt",
                    "items": [
                        {"label": "1. Invoer Klantparameters", "value": "Tarief & Rechtsvorm", "note": "Vpb 19% / 25,8% of IB-schijf + MKB-winstvrijstelling + winstruimte", "tone": "primary"},
                        {"label": "2. Netto ISDE vs. Netto EIA", "value": "Appél-met-Appel", "note": "Neem fiscale boekwaardeverlaging door ISDE altijd mee in vergelijking", "tone": "success"},
                        {"label": "3. Technische Knock-outs", "value": "Gasmeter / GWP / <2019", "note": "Toets of gekozen route juridisch en technisch haalbaar is vóór opdracht", "tone": "warning"},
                        {"label": "4. Portfolio-Splitsing", "value": "ISDE + EIA op 2 assets", "note": "Warmtepomp in ISDE én isolatie/PV in EIA mag wél op aparte bedrijfsmiddelen", "tone": "primary"}
                    ],
                    "callout": "Met het exacte netto-rekenmodel verdien je je adviesfee vaak al dubbel en dwars terug vóór de aankoop!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Een winstgevende B.V. in de hoge Vpb-schijf (25,8%) kan kiezen tussen € 10.000 ISDE-cash of € 9.000 netto EIA-belastingvoordeel voor dezelfde warmtepomp. Welke optie levert na belasting het hoogste netto financiële voordeel op?",
                "options": [
                    "ISDE, want € 10.000 is altijd € 1.000 hoger dan € 9.000",
                    "EIA (€ 9.000 netto), omdat de € 10.000 ISDE-cash fiscaal de boekwaarde verlaagt en dus ruim € 2.000 aan toekomstige afschrijving kost (~€ 7.800 netto)",
                    "Ze leveren exact hetzelfde bedrag op",
                    "Geen van beide, want ISDE en EIA moeten altijd 50/50 worden verdeeld"
                ],
                "correct": 1,
                "explanation": "Een cash-subsidie (ISDE) verlaagt fiscaal de afschrijvingsbasis. Bij 25,8% Vpb daalt het netto-effect van € 10.000 ISDE door gemiste afschrijving naar circa € 7.800–€ 8.000 contant, waardoor € 9.000 netto EIA hier wint.",
                "citation": "Wet Vpb / Wet IB kostprijs na investeringssubsidie"
            },
            {
                "question": "Wat is in 2026 het directe netto belastingvoordeel van 40% EIA bij een MKB-B.V. met een belastbare winst tot € 200.000 (Vpb-tarief 19%) versus boven € 200.000 (25,8%)?",
                "options": [
                    "10,0% bij beide schijven",
                    "7,60% bij 19% Vpb en 10,32% bij 25,8% Vpb",
                    "19,0% bij lage Vpb en 25,8% bij hoge Vpb",
                    "40% directe korting op de energiefactuur"
                ],
                "correct": 1,
                "explanation": "40% aftrek van de fiscale winst levert bij 19% Vpb een belastingbesparing op van 40% x 19% = 7,60% van de subsidiabele investering, en bij 25,8% Vpb 40% x 25,8% = 10,32%.",
                "citation": "Brochure EIA – Energielijst 2026"
            },
            {
                "question": "Een bedrijfspand uit 2010 krijgt een 30 kW lucht-waterwarmtepomp (€ 42.000 all-in) en blijft de lage Vpb-schijf (19%) gebruiken. Er is een RVO-meldcode met € 7.975 ISDE. Waarom wint ISDE hier ruim van EIA?",
                "options": [
                    "Omdat EIA geen warmtepompen boven 20 kW accepteert",
                    "Omdat ISDE € 7.975 bruto (~€ 6.650 netto na afschrijving) oplevert tegenover slechts € 3.192 netto EIA (7,6% van € 42.000)",
                    "Omdat de B.V. op ISDE geen btw hoeft te betalen",
                    "Omdat EIA een maximale aanvraagtermijn van 24 maanden vóór aankoop heeft"
                ],
                "correct": 1,
                "explanation": "Bij compacte tot middelgrote investeringen met 19% Vpb is EIA slechts 7,60% (€ 3.192) waard, terwijl ISDE met € 7.975 bruto (~€ 6.650 netto) meer dan het dubbele oplevert.",
                "citation": "RVO ISDE & EIA Rekenvergelijking 2026"
            },
            {
                "question": "Een industriële klant (25,8% Vpb) investeert € 220.000 in een 90 kW bodemwarmtepompsysteem inclusief dure verticale bronboringen (€ 145.000 boor- en leidingkosten). Waarom komt EIA hier doorgaans gunstiger uit dan ISDE?",
                "options": [
                    "Omdat ISDE voor bodemwarmtepompen een vast normbedrag per apparaat geeft ongeacht de hoge boor- en leidingkosten, terwijl EIA 40% over alle integrale installatiekosten aftrekt",
                    "Omdat EIA altijd 100% van de bronboringen als cash uitkeert",
                    "Omdat grond-waterwarmtepompen zijn uitgesloten van ISDE",
                    "Omdat bronboringen onder de kleinschaligheidsregeling van DUMAVA vallen"
                ],
                "correct": 0,
                "explanation": "ISDE keert een vast normbedrag uit dat niet meestijgt met dure bodemboringen, leidingwerken en buffervaten. EIA rekent 40% over de volledige subsidiabele installatiekosten (tot het eventuele kW-plafond), wat bij boorintensieve projecten fors hoger uitvalt.",
                "citation": "Brochure EIA 2026 & RVO ISDE"
            },
            {
                "question": "In welke van de volgende situaties is ISDE Zakelijk bij voorbaat onmogelijk, waardoor je direct naar EIA (of andere regelingen) moet uitwijken?",
                "options": [
                    "De klant is een stichting zonder Vpb-plicht",
                    "Het bedrijfspand is gebouwd in 2024 (nieuwbouw), of de gasmeter moet verplicht behouden blijven bij een lucht-waterwarmtepomp",
                    "De klant heeft de ongetekende offerte gisteren ontvangen",
                    "Het gaat om een hybride 12 kW warmtepomp in een winkel uit 1995"
                ],
                "correct": 1,
                "explanation": "ISDE geldt alleen voor gebouwen van vóór 1 januari 2019 (of vergunning < 1 juli 2018), en bij zakelijke lucht-waterwarmtepompen eist RVO verwijdering van de aardgasmeter bij vaststelling. Bij nieuwbouw of behoud van de gasmeter is EIA het aangewezen alternatief.",
                "citation": "RVO ISDE Warmtepomp zakelijke gebruikers"
            },
            {
                "question": "Een ondernemer (VOF) bestelt een R290-warmtepomp (€ 40.000) én laat tegelijk voor € 60.000 het bedrijfsdak isoleren. Mag hij deze twee maatregelen fiscaal-subsidieërend combineren?",
                "options": [
                    "Nee, op één vestigingsadres mag je nooit ISDE en EIA in hetzelfde jaar gebruiken",
                    "Ja! ISDE aanvragen vóór koop voor de warmtepomp én binnen 3 maanden na opdracht EIA melden voor de dakisolatie is toegestaan, mits het gescheiden bedrijfsmiddelen en factuurregels zijn",
                    "Alleen als hij zowel voor isolatie als warmtepomp ISDE aanvraagt",
                    "Nee, tenzij het totaalbedrag onder € 50.000 blijft"
                ],
                "correct": 1,
                "explanation": "Samenloop is verboden op hetzelfde bedrijfsmiddel, maar wél toegestaan tussen afzonderlijke bedrijfsmiddelen in hetzelfde pand: warmtepomp via ISDE Zakelijk en zakelijke dakisolatie (die niet in ISDE zit!) via EIA.",
                "citation": "RVO ISDE & EIA Samenloopregels"
            }
        ],
        "onePager": [
            {"title": "Verbod op Samenloop", "body": "ISDE en EIA mogen NOOIT samen op dezelfde installatie. Wel te splitsen over aparte maatregelen (warmtepomp = ISDE, dakisolatie = EIA)."},
            {"title": "Netto-Waarde EIA 2026", "body": "40% extra aftrek -> 7,60% netto bij 19% Vpb (<=€200k winst); 10,32% netto bij 25,8% Vpb; ~12,9–17,3% in IB (na 12,7% MKB-vrijstelling)."},
            {"title": "Netto-Correctie ISDE", "body": "ISDE verlaagt de fiscale boekwaarde (= lagere afschrijving). Netto ISDE ≈ 100% (non-profit/verlies), ~84% (19% Vpb), ~78–80% (25,8% Vpb)."},
            {"title": "Wanneer ISDE Wint", "body": "Non-profit/verlies, 19% Vpb, erfwindturbine (€ 140/m²), zonneboiler <=5 m², R32-unit (geweigerd in EIA 211107), of krappe liquiditeit."},
            {"title": "Wanneer EIA Wint", "body": "25,8% Vpb / hoge IB + hoge montage-/boorkosten (>€ 1.800–€ 2.100/kW), nieuwbouw (>2019), behoud gasmeter, lucht-lucht of al besteld (<3 mnd)."},
            {"title": "KIA-Bonus", "body": "EIA mag worden gestapeld met Kleinschaligheidsinvesteringsaftrek (KIA); bij ISDE verlaagt de subsidie de investeringsgrondslag voor KIA."},
            {"title": "Koudemiddel-Check", "body": "EIA-code 211107 eist veelal halogeenvrij koudemiddel (R290) + SCOP >= 4,0; ISDE accepteert ook R32 (GWP 675 < 750)."},
            {"title": "Timing-Verschil", "body": "ISDE zakelijk = strikt VOORAF aanvragen (vóór tekenen). EIA = achteraf melden binnen 3 maanden ná besteldatum!"}
        ]
    },
    {
        "id": 124,
        "code": "Module 124",
        "scheme": "ISDE",
        "track": "Fiscale Afweging, Portaal & Doelgroepen",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Verplichte aanvraag VOORAF (zakelijk!)",
        "title": "Herstelroute bij Te Laat Aanvragen ISDE: Binnen 3 Maanden Uitwijken naar EIA",
        "durationSec": 450,
        "durationLabel": "7:30",
        "estManualReadMin": 60,
        "teams": ["Alle teams", "Vastgoed", "Industrie", "Agrarisch", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026 (§2.1 Meldtermijn) & RVO ISDE Zakelijk",
        "legalBasis": "Wet IB 2001 art. 3.42; Uitvoeringsregeling EIA 2001 (3-maanden meldtermijn); RNES Titel 4.5 (AGVV)",
        "context": {
            "policyWhy": (
                "In de praktijk komt een bedrijf vaak pas bij de adviseur aankloppen nadat de monteur of verkoper de offerte al heeft laten ondertekenen. "
                "Voor ISDE Zakelijk is dat onherstelbaar fataal door het EU-vereiste van stimulerend effect. Omdat de Energie-investeringsaftrek (EIA) een "
                "fiscaal instrument is met een meldtermijn van 3 maanden achteraf na besteldatum, vormt EIA de enige legale reddingsboei in het subsidiewereldje."
            ),
            "clientSignals": [
                "\"De warmtepomp is twee weken geleden besteld en staat nu gepland voor levering — kunnen we snel nog ISDE indienen?\" -> STOP: ISDE = € 0. Direct besteldatum vastpinnen voor 3-maanden EIA-redding!",
                "\"Ik heb in september getekend, maar de factuur is gisteren (december) binnengekomen, dus ik kan toch nog EIA melden?\" -> NEE! Voor EIA telt de besteldatum (september -> uiterlijk december!), nooit de factuurdatum.",
                "\"De leverancier zegt dat we de oude offerte gewoon verscheuren en een nieuwe datum erop zetten voor ISDE.\" -> Strikte weigering! Antedatering is valsheid in geschrifte en leidt tot RVO-sancties.",
                "\"Wij zijn een stichting of sportclub zonder Vpb, en hebben vorige week al getekend voor de warmtepomp.\" -> Slecht nieuws: zonder Vpb/IB-plicht werkt ook de EIA-reddingsboei niet (€ 0 aftrek).",
                "\"We hebben drie weken geleden een R32 lucht-waterwarmtepomp besteld, kunnen we uitwijken naar EIA code 211107?\" -> Check koudemiddel! Code 211107 eist halogeenvrij koudemiddel (R290), geen R32!",
                "\"We hebben eind oktober 2026 getekend, moeten we dan het EIA-formulier van 2026 of 2027 pakken als we in januari 2027 melden?\" -> Altijd het formulier van het BESTELJAAR (2026) gebruiken!"
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Succesvolle EIA-Redding",
                    "title": "Autogarage BV bestelt zonder overleg R290-warmtepomp op 14 oktober 2026 (€ 38.000)",
                    "sector": "Automotive / MKB BV (25,8% Vpb)",
                    "investment": "€ 38.000 voor 20 kW R290 lucht-waterwarmtepomp (SCOP 4,4 bij 35°C, getekend 14-10-2026)",
                    "calculation": "ISDE (€ 5.725) vervallen door ondertekening vóór aanvraag. Redding via EIA code 211107: uiterlijk melden vóór 14-01-2027 (3 mnd na 14-10-2026) op 2026-formulier. 40% x € 38.000 x 25,8% = € 3.922 netto (+ KIA!).",
                    "outcome": "€ 3.922 belastingvoordeel gered (circa 68% van het gemiste ISDE-bedrag terugverdiend binnen de 3-maandstermijn)."
                },
                {
                    "label": "Casus B · Technische Blokkade bij Redding",
                    "title": "Lunchroom BV tekent 6 weken geleden voor een 15 kW R32 lucht-waterwarmtepomp (€ 24.000)",
                    "sector": "Horeca & Retail (BV)",
                    "investment": "€ 24.000 voor 15 kW R32 split-unit (besteldatum 01-11-2026)",
                    "calculation": "ISDE verloren door tekenen vóór aanvraag. Herstelcheck EIA 211107: uiterste melddatum 01-02-2027, maar code 211107 eist een halogeenvrij koudemiddel (GWP laag/natuurlijk); R32 bevat fluor en valt af! Alleen KIA resteert.",
                    "outcome": "Geen ISDE én geen EIA mogelijk -> transparante terugkoppeling en KIA (28%) veiligstellen + CRM-blokkade op vervolgorders."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Valkuil",
                    "title": "De 3-maanden EIA-klok verkeerd tellen vanaf factuur of levering",
                    "risk": "Adviseurs die na een gemiste ISDE-kans te laat schakelen en rekenen vanaf de oplever- of factuurdatum, missen ook de 3-maanden EIA-termijn — waardoor de klant dubbel verlies lijdt.",
                    "recovery": "Tel exact 3 kalendermaanden vanaf de allereerste besteldatum (getekende offerte, e-mailakkoord of aanbetaling) en zet direct een deadline op dag -7."
                },
                {
                    "rank": "#2 Valkuil",
                    "title": "Aannemen dat een 'ISDE-warmtepomp' automatisch voldoet aan de EIA-Energielijst",
                    "risk": "EIA-codes (zoals 211107 voor lucht-waterwarmtepompen) hebben afwijkende en vaak strengere voorwaarden (zoals halogeenvrij koudemiddel en SCOP >= 4,0 bij 35°C) dan de ISDE Meldcodelijst.",
                    "recovery": "Controleer altijd de letterlijke tekst van de Energielijst 2026 (en maxima per kW) voordat je de klant belooft dat de EIA-reddingsboei werkt."
                },
                {
                    "rank": "#3 Valkuil",
                    "title": "Bij jaarovergang (besteld nov/dec 2026, gemeld jan/feb 2027) het verkeerde formulierjaar kiezen",
                    "risk": "Wie in januari 2027 een EIA-melding indient voor een bestelling uit november 2026 en per ongeluk het 2027-formulier gebruikt, wordt door RVO afgewezen.",
                    "recovery": "Selecteer in het RVO-portaal altijd het EIA-meldingsformulier van het jaar waarin de opdracht/koopovereenkomst is getekend (2026!)."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 · Schadestop & Besteldatum",
                    "detail": "Vraag direct de ondertekende offerte of bestelmail op, bepaal de exacte besteldatum en tel exact 3 kalendermaanden vooruit."
                },
                {
                    "step": "Stap 2 · Vpb/IB & Winsttoets",
                    "detail": "Controleer of de klant IB- of Vpb-plichtig is (stichting zonder Vpb valt af!) en voldoende fiscale winst of carry-back/forward-ruimte heeft."
                },
                {
                    "step": "Stap 3 · Energielijst 2026 Audit",
                    "detail": "Check exacte code (bijv. 211107 lucht-water, 211108 lucht-lucht, 250101 zonthermie), halogeenvrij koudemiddel, SCOP >= 4,0 en min. € 2.500."
                },
                {
                    "step": "Stap 4 · Direct Indienen (+ KIA)",
                    "detail": "Dien de EIA-melding digitaal in op het formulier van het besteljaar via eHerkenning (eH2+/eH3) en informeer accountant over KIA-combinatie."
                }
            ],
            "nlBestPractice": (
                "Bouw in je kantoor een vast 'ISDE-Spijtoptanten Protocol': elke keer dat een klant belt met een al getekende offerte gaat binnen 24 uur "
                "de EIA-noodcheck aan (besteldatum +3 maanden, Energielijst koudemiddel/SCOP-check, Vpb/IB-toets), zónder ooit mee te werken aan antedatering."
            ),
            "stackingLinks": [
                {"label": "Waarom tekenen fataal is voor ISDE (Module 118)", "relation": "Vervolgstap", "targetModuleId": 118},
                {"label": "EIA 2026 Basis: 3-maandstermijn, drempels & KIA", "relation": "Alternatief", "targetModuleId": 1},
                {"label": "RVO Portaal & eHerkenning eH3 inrichten voor spoedmelding", "relation": "Vervolgstap", "targetModuleId": 26}
            ]
        },
        "scenes": [
            {
                "title": "1. De Klant Belt: 'We Hebben Gisteren Getekend...'",
                "durationSec": 75,
                "citation": "RVO ISDE Zakelijk vs. EIA Meldtermijn",
                "spokenText": (
                    "Het overkomt iedere subsidie-adviseur: een klant belt enthousiast dat hij gisteren de warmtepomp of zonneboiler heeft besteld en vraagt "
                    "of wij de zakelijke ISDE kunnen aanvragen. Zoals je weet uit Module 118 is zakelijke ISDE dan onherroepelijk verloren. Maar gooi "
                    "de hoorn nooit neer zonder de herstelroute te checken! Want zolang de besteldatum korter dan drie maanden geleden is, ligt er een "
                    "legale reddingsboei klaar: uitwijken naar de Energie-investeringsaftrek, de EIA."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Herstelprotocol bij Voortijdige Handtekening",
                    "subheading": "ISDE verloren door tekenen? Binnen 3 maanden redt EIA vaak het rendement",
                    "items": [
                        {"label": "ISDE Zakelijk", "value": "0% Kans", "note": "Door getekende offerte/opdracht vervalt stimulerend effect onherstelbaar", "tone": "error"},
                        {"label": "Reddingsboei: EIA", "value": "Tot 3 mnd ná order", "note": "40% extra winstaftrek (~7,6%–10,3% netto Vpb; hoger in IB)", "tone": "success"},
                        {"label": "Extra Vangnet: KIA", "value": "Tot 28% aftrek", "note": "Kleinschaligheidsinvesteringsaftrek combineert met EIA (of als EIA mist)", "tone": "primary"},
                        {"label": "Fraude-Grens", "value": "NOOIT antedateren", "note": "Oude offerte vernietigen en nieuwe datum zetten is strafbare fraude", "tone": "error"}
                    ],
                    "callout": "De 3-maanden EIA-klok is de allerbelangrijkste levensredder voor te late zakelijke ISDE-aanvragers."
                }
            },
            {
                "title": "2. De Exacte 3-Maanden Rekenregel (en Het Besteljaar!)",
                "durationSec": 75,
                "citation": "Brochure EIA – Energielijst 2026 (§2.1)",
                "spokenText": (
                    "Hoe tel je die drie maanden precies? De klok begint te lopen op de dag dat de koopovereenkomst of opdrachtbevestiging is getekend "
                    "— dus de besteldatum, níét de leverdatum of factuurdatum! Tekent een bedrijf op twintig november 2026, dan moet de EIA-melding "
                    "uiterlijk op twintig februari 2027 digitaal bij RVO binnen zijn. En let op een beruchte valstrik rond oud en nieuw: meld je in "
                    "januari of februari 2027 een order uit november 2026, dan kies je in het portaal verplicht het formulier van het besteljaar 2026!"
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "De EIA 3-Maanden Klok over de Jaargrens",
                    "subheading": "Tel vanaf de besteldatum en kies het formulier van het besteljaar",
                    "items": [
                        {"label": "Startpunt klok", "value": "Besteldatum", "note": "Datum handtekening offerte / PO / e-mailakkoord (niet de factuur!)", "tone": "warning"},
                        {"label": "Voorbeeld: 20-11-2026", "value": "Deadline 20-02-2027", "note": "Exact 3 kalendermaanden; valt op weekend? Eerstvolgende werkdag (liever eerder!)", "tone": "primary"},
                        {"label": "Formulierjaar in RVO", "value": "Besteljaar (2026)", "note": "Besteld in 2026 -> altijd 2026-formulier & Energielijst 2026 gebruiken", "tone": "success"},
                        {"label": "Minimaal bedrag", "value": "€ 2.500", "note": "Bedrijfsmiddel moet min. € 2.500 kosten en nieuw (ongebruikt) zijn", "tone": "neutral"}
                    ],
                    "callout": "Is de besteldatum al 3 maanden en 1 dag oud? Dan is ook EIA voor aanschafkosten 100% vervallen!"
                }
            },
            {
                "title": "3. De 4 Technische & Fiscale Drempels van de Reddingsroute",
                "durationSec": 80,
                "citation": "Brochure EIA – Energielijst 2026 (Codes 211107, 250101, 251102)",
                "spokenText": (
                    "Lukt de uitwijkroute naar EIA altijd als de drie maanden nog niet om zijn? Nee! Controleer vier harde filters vóórdat je goed nieuws "
                    "brengt. Eén: de klant moet inkomsten- of vennootschapsbelasting betalen; een Vpb-vrijgestelde stichting heeft nul euro aan EIA. "
                    "Twee: de investering moet minstens tweeduizend vijfhonderd euro bedragen. Drie: kijk naar het koudemiddel! Energielijstcode "
                    "tweehonderdelf honderdzeven voor lucht-waterwarmtepompen eist een halogeenvrij koudemiddel zoals propaan R290 én een SCOP van vier komma nul. "
                    "Is er een R32-unit besteld, dan blokkeert die code ook de EIA!"
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "4 Checkpoints Voordat de EIA-Reddingsboei Werkt",
                    "subheading": "EIA stelt op de Energielijst vaak strengere koudemiddel- en SCOP-eisen dan ISDE",
                    "items": [
                        {"label": "1. Fiscale plicht", "value": "IB of Vpb vereist", "note": "Stichtingen/verenigingen zonder Vpb of verliesbedrijven hebben niets aan EIA", "tone": "error"},
                        {"label": "2. Koudemiddel 211107", "value": "Halogeenvrij (R290)", "note": "Lucht-water op Energielijst 2026: R290 mag wel, R32 bevat fluor en valt vaak af!", "tone": "warning"},
                        {"label": "3. Rendement (SCOP)", "value": "SCOP >= 4,0 (35°C)", "note": "Check ook max. € 2.000/kW plafond bij code 211107 (lucht-water)", "tone": "primary"},
                        {"label": "4. Drempel & Type", "value": "Min. € 2.500", "note": "Zonnecollectoren: check code 250101; windturbine: check energielijst-code", "tone": "neutral"}
                    ],
                    "callout": "Check bij twijfel ook de generieke codes? Nee: als een specifieke [W]-code bestaat, is generiek melden verboden!"
                }
            },
            {
                "title": "4. Voortbrengingskosten & Eigen Bouw als Nuance",
                "durationSec": 70,
                "citation": "Brochure EIA 2026 (§2.1 Voortbrengingskosten)",
                "spokenText": (
                    "Een subtiel maar belangrijk verschil bij de reddingsroute: wat als een technisch bedrijf geen kant-en-klare warmtepomp inkoopt, "
                    "maar uit losse componenten een eigen installatie samenstelt? Dan zijn dat fiscaal voortbrengingskosten. Voor voortbrengingskosten "
                    "geldt bij de EIA niet drie maanden na een besteldatum, maar drie maanden ná afloop van het kalenderkwartaal waarin de kosten zijn gemaakt. "
                    "Bij verreweg de meeste warmtepompen en zonneboilers gaat het echter om aanschafkosten via een installateur — houd dus strikt die besteldatum aan."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Aanschafkosten vs. Voortbrengingskosten bij EIA-Redding",
                    "subheading": "Weet welk termijnregime van toepassing is na gemiste ISDE",
                    "items": [
                        {"label": "Aanschafkosten (95% cases)", "value": "Besteldatum + 3 mnd", "note": "Aankoop bij leverancier/installateur -> dag van tekenen is heilig", "tone": "primary"},
                        {"label": "Voortbrengingskosten", "value": "Kwartaal + 3 mnd", "note": "Alleen bij echte eigen bouw met eigen personeel/losse componenten", "tone": "neutral"},
                        {"label": "Foutieve splitsing", "value": "Risico afwijzing", "note": "Kant-en-klare installatie van derden mag nooit als voortbrenging worden gemeld", "tone": "error"}
                    ],
                    "callout": "Bij normale installateursopdrachten geldt altijd: besteldatum + 3 kalendermaanden, géén kwartaalverlenging!"
                }
            },
            {
                "title": "5. Top-3 Valkuilen & Waarom Nooit Sjoemelen",
                "durationSec": 75,
                "citation": "RVO Handhaving & Subvention Integriteitscode",
                "spokenText": (
                    "Sommige wanhopige ondernemers of verkopers opperen: kunnen we de oorspronkelijke opdracht niet even crediteren en vandaag een nieuwe offerte "
                    "tekenen zodat ISDE alsnog kan? Het antwoord van Subvention is een keihard nee. RVO controleert bij twijfel onderliggende e-mails, "
                    "ordernummers, aanbetalingen en seriematige factuurdata. Een gemanipuleerde orderdatum leidt tot integrale afwijzing, terugvordering "
                    "én een integriteitsmelding. Leg de klant eerlijk uit dat EIA binnen drie maanden — plus eventueel KIA — de zuivere en verantwoorde weg is."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "3 Valkuilen bij de Herstelroute",
                    "subheading": "Zuiver handelen en snel schakelen redden wat er te redden valt",
                    "items": [
                        {"label": "1. Offerte 'heruitgeven'", "value": "Subsidiefraude", "note": "Oude order annuleren en opnieuw daten voor ISDE wordt streng bestraft door RVO", "tone": "error"},
                        {"label": "2. Wachten op eHerkenning", "value": "Klok tikt door!", "note": "Aanvragen eH2+/eH3 duurt enkele werkdagen; gebruik ketenmachtiging intermediair!", "tone": "warning"},
                        {"label": "3. Vergeten KIA-aangifte", "value": "Extra 28% aftrek", "note": "Ook als EIA technisch niet lukt (bijv. R32), kan KIA tot 28% vaak nog wél!", "tone": "primary"}
                    ],
                    "callout": "Zet bij spoedmeldingen (<1 week voor EIA-deadline) direct de ketenmachtiging van het advieskantoor in."
                }
            },
            {
                "title": "6. Herstel-Checklist voor Binnendienst & Adviseurs",
                "durationSec": 75,
                "citation": "Subvention Triageprotocol",
                "spokenText": (
                    "Zet dit vierstappenplan als standaard macro in je geheugen. Eén: controleer het exacte bewijs van bestelling en leg de uiterste "
                    "drie-maandsdatum vast in de agenda. Twee: toets de rechtsvorm, winstpositie en Energielijst-code op halogeenvrij koudemiddel en "
                    "SCOP-rendement. Drie: check of de klant al eHerkenning heeft of via ketenmachtiging direct door ons kan laten melden op het formulier "
                    "van het besteljaar. En vier: voorkom herhaling door in het portaal direct te trainen op Module 125."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Noodprotocol Gemiste ISDE",
                    "subheading": "Van bad-news call naar maximale fiscale schadebeperking",
                    "items": [
                        {"label": "1. Fixeer Besteldatum", "value": "Dag + 3 mnd alarm", "note": "Direct contract/e-mail checken; zet harde alarmbel op T minus 7 dagen", "tone": "error"},
                        {"label": "2. Energielijst 2026 Audit", "value": "R290 / SCOP / >=€2.500", "note": "Toets Vpb/IB-plicht + technische code (bijv. 211107 / 211108 / 250101)", "tone": "primary"},
                        {"label": "3. Spoedmelding via eH3", "value": "Formulier besteljaar", "note": "Gebruik eigen ketenmachtiging als klant geen actief eHerkenning-middel heeft", "tone": "success"},
                        {"label": "4. KIA-Vangnet & Borging", "value": "Accountant + CRM-gate", "note": "Laat accountant KIA meenemen en voorkom voortijdige tekening bij vervolg", "tone": "neutral"}
                    ],
                    "callout": "Goede adviseurs maken het verschil juist als het bij de klant bijna misging: red binnen 3 maanden via EIA!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Een aannemers-B.V. (25,8% Vpb) heeft op 28 oktober 2026 een offerte getekend voor een nieuwe R290 lucht-waterwarmtepomp (€ 45.000, SCOP 4,5) zonder eerst ISDE aan te vragen. De klant belt op 1 december 2026. Wat is de juiste reddingsactie en uiterste datum?",
                "options": [
                    "Alsnog ISDE aanvragen vóór 31 december 2026 met de mededeling dat nog niet betaald is",
                    "EIA melden (code 211107) op het 2026-formulier uiterlijk op 28 januari 2027 (3 maanden ná de besteldatum van 28 oktober)",
                    "EIA melden uiterlijk 3 maanden na de verwachte installatiedatum in 2027",
                    "De offerte laten verscheuren en per 2 december 2026 opnieuw laten dateren voor ISDE"
                ],
                "correct": 1,
                "explanation": "Na ondertekening op 28-10-2026 is ISDE definitief verloren. Binnen 3 maanden na de besteldatum (uiterlijk 28-01-2027) kan de B.V. nog uitwijken naar EIA (code 211107) met gebruik van het meldingsformulier van het besteljaar (2026).",
                "citation": "Brochure EIA – Energielijst 2026 (§2.1)"
            },
            {
                "question": "Een klant tekende op 15 november 2026 een koopovereenkomst voor een warmtepomp (€ 50.000) zonder voorafgaande ISDE. We melden op 10 januari 2027 voor de herstelroute EIA. Welk meldingsformulier moet je in het RVO-portaal kiezen?",
                "options": [
                    "Het formulier 2027, omdat het moment van digitaal indienen in januari 2027 ligt",
                    "Het formulier 2026, omdat de investering in 2026 is besteld (het besteljaar bepaalt)",
                    "Het maakt niet uit zolang de meldcode gelijk blijft",
                    "Het ISDE-wijzigingsformulier"
                ],
                "correct": 1,
                "explanation": "Bij EIA moet altijd het meldingsformulier (en de Energielijst) van het kalenderjaar waarin de verplichting is aangegaan (besteljaar 2026) worden gebruikt.",
                "citation": "Brochure EIA 2026 & RVO.nl/eia"
            },
            {
                "question": "Een restaurant-B.V. bestelde drie weken geleden een 18 kW lucht-waterwarmtepomp (€ 26.000) met koudemiddel R32 zonder vooraf ISDE aan te vragen. Lukt de uitwijkroute naar EIA onder Energielijstcode 211107?",
                "options": [
                    "Ja, want R32 heeft een GWP onder 750 en mag dus in zowel ISDE als EIA",
                    "Waarschijnlijk niet voor code 211107: die Energielijstcode eist in 2026 veelal een halogeenvrij koudemiddel (zoals R290), terwijl R32 fluor bevat. Check altijd de exacte Energielijst-eisen!",
                    "Ja, maar alleen met 20% aftrek in plaats van 40%",
                    "Nee, want restaurants mogen nooit EIA gebruiken"
                ],
                "correct": 1,
                "explanation": "Een gevaarlijke valkuil bij de EIA-reddingsroute is dat de Energielijst 2026 (bijv. code 211107) strengere eisen stelt — zoals een halogeenvrij koudemiddel (R290/propaan) en SCOP >= 4,0 — waaraan R32-machines niet voldoen.",
                "citation": "Brochure EIA – Energielijst 2026 (code 211107)"
            },
            {
                "question": "Een Vpb-vrijgestelde amateurvoetbalclub (stichting/vereniging zonder ondernemingsbelasting) heeft per ongeluk al getekend voor een warmtepomp van € 30.000 zonder eerst ISDE aan te vragen. Werkt de 3-maanden herstelroute naar EIA hier?",
                "options": [
                    "Ja, verenigingen krijgen de 40% EIA-aftrek dan als cash-uitkering via RVO",
                    "Nee, EIA is een fiscale winstaftrek voor IB- of Vpb-plichtige ondernemers; zonder belastingplicht levert EIA € 0 voordeel op",
                    "Alleen als de voorzitter via zijn eigen privé-inkomstenbelasting meldt",
                    "Ja, mits de club meer dan 200 leden heeft"
                ],
                "correct": 1,
                "explanation": "EIA werkt alleen als aftrek op belastbare winst in de inkomsten- of vennootschapsbelasting. Stichtingen en verenigingen die geen Vpb betalen kunnen de EIA-herstelroute niet benutten.",
                "citation": "Wet Vpb 1969; Brochure EIA 2026"
            },
            {
                "question": "Wat moet een adviseur antwoorden als een installateur voorstelt: 'We maken vandaag even een nieuwe offerte met een nieuw offertenummer en annuleren de getekende opdracht van vorige week, dan kan ISDE alsnog'?",
                "options": [
                    "Prima idee, zolang het nieuwe nummer maar hoger is",
                    "Dit kan alleen bij bedragen onder € 5.000",
                    "Strikt weigeren: het kunstmatig verleggen of maskeren van een al aangegane koopverplichting is onrechtmatig en leidt bij RVO-controle tot volledige terugvordering en sancties",
                    "Alleen toegestaan als de leverancier een korting van 1% geeft"
                ],
                "correct": 2,
                "explanation": "RVO toetst op de werkelijke datum van de eerste verplichting (order/akkoord/aanbetaling). Antedateren of schijncorrecties zijn subsidiefraude; het adviesbureau weigert dit principieel en benut het legale EIA-vangnet.",
                "citation": "Algemene wet bestuursrecht & RVO Handhavingsbeleid"
            },
            {
                "question": "Een klant tekende 7 weken geleden een warmtepomp van € 18.000 die helaas noch voor ISDE (te laat) noch voor EIA (R32 / SCOP te laag) in aanmerking komt. Welke fiscale faciliteit kan de accountant bij de jaarrekening vaak nog wél toepassen?",
                "options": [
                    "De Kleinschaligheidsinvesteringsaftrek (KIA, tot 28% aftrek) als het bedrijfsmiddel en de jaarlijkse investeringsbandbreedte passen",
                    "De Vamil zonder MIA-melding",
                    "De DUMAVA-aanvraag achteraf",
                    "Particuliere ISDE via DigiD op de B.V."
                ],
                "correct": 0,
                "explanation": "De KIA vereist geen voorafgaande RVO-melding; zolang het bedrijfsmiddel nieuw/investeringsgerechtigd is en de totale bedrijfsinvesteringen in het jaar binnen de KIA-bandbreedte vallen, past de accountant KIA toe in de aangifte.",
                "citation": "Wet IB 2001 art. 3.41 (KIA); Belastingdienst"
            }
        ],
        "onePager": [
            {"title": "De 3-Maanden Redding", "body": "ISDE gemist door al te tekenen? Binnen 3 kalendermaanden ná besteldatum kan een winstbelaste klant mogelijk uitwijken naar EIA (40% aftrek)."},
            {"title": "Startpunt Klok", "body": "Datum van getekende offerte, koopcontract, akkoordmail of aanbetaling telt — NOOIT de factuur- of installatiedatum!"},
            {"title": "Formulierjaar = Besteljaar", "body": "Besteld in nov/dec 2026 en gemeld in jan/feb 2027? Kies verplicht het RVO EIA-formulier en de Energielijst van 2026!"},
            {"title": "4 Vangnet-Checks", "body": "(1) IB/Vpb-plicht + winst, (2) <3 mnd oud, (3) Min. € 2.500 investering, (4) Strengere Energielijst-eisen (halogeenvrij R290 + SCOP >=4,0)."},
            {"title": "Let op Non-profit & R32", "body": "Stichting zonder Vpb = € 0 EIA. R32 lucht-waterwarmtepomp valt vaak af onder EIA-code 211107 (halogeenvrij-eis)."},
            {"title": "Voortbrengingskosten", "body": "Alleen bij echte eigen bouw met eigen personeel geldt 3 mnd na kwartaaleinde; bij leveranciersaankoop altijd besteldatum + 3 mnd."},
            {"title": "Extra Vangnet: KIA", "body": "Lukt ook EIA niet (of bóvenop EIA)? Check met de accountant de Kleinschaligheidsinvesteringsaftrek (KIA) zonder RVO-melding."},
            {"title": "Integriteit (Nooit Sjoemelen)", "body": "Nooit meewerken aan het herschrijven of antedateren van offertes/orders. Beter legaal EIA redden dan subsidiefraude riskeren."}
        ]
    },
    {
        "id": 125,
        "code": "Module 125",
        "scheme": "ISDE",
        "track": "Fiscale Afweging, Portaal & Doelgroepen",
        "level": "Basis",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Verplichte aanvraag VOORAF (zakelijk!)",
        "title": "Erkend Installateur, Offerte-Eisen, eHerkenning (eH3) & Ketenmachtiging",
        "durationSec": 445,
        "durationLabel": "7:25",
        "estManualReadMin": 55,
        "teams": ["Alle teams", "Secretariaat", "Vastgoed", "Agrarisch", "Industrie"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO ISDE Stappenplan Zakelijke Gebruikers, eHerkenning & Formulier Machtiging Intermediair",
        "legalBasis": "Regeling nationale EZK- en LNV-subsidies art. 4.5.2 & 4.5.8; Algemene wet bestuursrecht (vertegenwoordiging)",
        "context": {
            "policyWhy": (
                "Een foutloos inhoudelijk advies loopt alsnog stuk als de aanvraag bij RVO vormfouten bevat: een zelfklussende ondernemer in plaats van een "
                "erkend installatiebedrijf, een onvolledige offerte zonder meldcode of adres, of een verlopen/verkeerd eHerkenningsmiddel in de drukke decemberweek. "
                "Professionele dossier- en portaalinrichting (eH3 + ketenmachtiging) maakt snelle en schaalbare indiening voor klanten mogelijk."
            ),
            "clientSignals": [
                "\"Onze eigen technische dienst van het productiebedrijf of een handige neef monteert de warmtepomp zelf wel even.\" -> STOP: 100% afwijzing! Een erkend bouwinstallatiebedrijf (KvK-installateur) moet installeren.",
                "\"De offerte vermeldt alleen 'warmtepomp compleet incl. installatie € 22.000'.\" -> Afkeurrisico! Offerte moet merk, type, KA-meldcode, installatieadres en bouwinstallateur-KvK tonen — en mag NOG NIET getekend zijn.",
                "\"We hebben op 23 december nog geen eHerkenning, kan de directeur zijn DigiD gebruiken voor zijn B.V.?\" -> Nee! Zakelijke RVO-aanvragen vereisen eHerkenning (min. eH2+; kantoorstandaard eH3) of een gemachtigde intermediair.",
                "\"Geef mij uw eHerkenning-inlogcode en wachtwoord maar even door, dan dien ik als adviseur in.\" -> STRIKT VERBODEN! Een intermediair logt altijd in met zijn EIGEN eHerkenningsmiddel via ketenmachtiging.",
                "\"Moeten we dat getekende machtigingsformulier altijd meteen uploaden in Mijn RVO?\" -> Nee, niet meesturen tenzij gevraagd, maar wel verplicht getekend bewaren in het klantdossier.",
                "\"We plaatsen vijf warmtepompen op drie verschillende bedrijfspanden van onze holding.\" -> Slim: bij ISDE Zakelijk kun je meerdere apparaten op meerdere adressen in één aanvraag bundelen!"
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Gebundelde Portaalindiening via eH3",
                    "title": "Advieskantoor dient met eigen eH3 + ketenmachtiging voor 3 bedrijfspanden tegelijk in",
                    "sector": "Secretariaat / Vastgoedportefeuille (BV)",
                    "investment": "€ 68.000 totaal (3 lucht-waterwarmtepompen op 3 afzonderlijke vestigingen)",
                    "calculation": "Klant tekent formulier Machtiging intermediair subsidies + geeft digitale ketenmachtiging (eH3) af. Adviseur bundelt 3 adressen in 1 Mijn RVO-aanvraag met ongetekende offertes voorzien van KA-codes.",
                    "outcome": "Binnen 1 dag ingediend vóór jaareinde (zonder dat klant zelf 5 dagen op eH3 hoefde te wachten); alle 3 verleningen binnen 7 weken."
                },
                {
                    "label": "Casus B · Afwijzing door Zelfmontage",
                    "title": "Agrarisch bedrijf koopt warmtepomp rechtstreeks bij groothandel en sluit zelf aan",
                    "sector": "Agrarisch (Melkveehouderij)",
                    "investment": "€ 11.500 (inkoopfactuur technische groothandel zonder montagefactuur)",
                    "calculation": "Bij vaststelling ontbreekt een factuur én inbedrijfsstellingsformulier van een erkend bouwinstallatiebedrijf (SBI 43.22). Zelfmontage is bij ISDE uitgesloten.",
                    "outcome": "€ 3.700 ISDE-vaststelling volledig afgewezen en teruggevorderd; lesgeld door niet-erkende installateur."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Valkuil",
                    "title": "Zelfmontage of installatie door een bedrijf zonder juiste KvK-installatie-inschrijving",
                    "risk": "Als de factuur afkomstig is van een webshop, algemene handelsonderneming of klusbedrijf zonder bouwinstallatie-SBI, én bij R290 zonder BRL 100/propaancertificering, weigert RVO de vaststelling.",
                    "recovery": "Check vóór aanvraag het KvK-uittreksel van de installateur (bouwinstallatiebedrijf, bijv. SBI 43.22) en leg vast dat deze het inbedrijfsstellingsformulier ondertekent."
                },
                {
                    "rank": "#2 Valkuil",
                    "title": "eHerkenning pas in de laatste week aanvragen en daardoor budget/tariefjaar missen",
                    "risk": "Aanvragen en valideren van een eHerkenningsmiddel (eH2+ of eH3) duurt vaak 3 tot 7 werkdagen (identiteitscontrole/KvK-tekenbevoegdheid). In december loopt de klant daarmee de 2026-deadline mis.",
                    "recovery": "Zet direct op dag 1 de eH3-aanvraag in gang óf schakel direct via het formulier Machtiging intermediair subsidies + eigen eH3-ketenmachtiging van het advieskantoor."
                },
                {
                    "rank": "#3 Valkuil",
                    "title": "Inloggen met andermans eHerkenning of onduidelijke offerte-status",
                    "risk": "Inloggen met het persoonlijke eH-middel van een directeur is in strijd met de voorwaarden van eHerkenning en RVO; en een offerte zonder datum/status wekt twijfel of hij al getekend was.",
                    "recovery": "Gebruik altijd eigen eH3 + ketenmachtiging, laat op de conceptofferte expliciet 'Ongetekende conceptofferte' zetten met volledige KA-code en installatieadres."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 · Installateur & KvK-Check",
                    "detail": "Verifieer dat de beoogde partij een erkend bouwinstallatiebedrijf is (KvK-SBI bouw/installatie + koudemiddelcertificering) en inbedrijfsstelling tekent."
                },
                {
                    "step": "Stap 2 · Offerte-Checklist Toetsen",
                    "detail": "Controleer ongetekende offerte op: klantnaam/KvK, installatieadres (<2019), merk/type, KA-meldcode, vermogen/m² en uitsplitsing kosten."
                },
                {
                    "step": "Stap 3 · eH3 & Ketenmachtiging Regelen",
                    "detail": "Regel ketenmachtiging op minimaal eH2+ (kantoorstandaard eH3 voor RVO-diensten) én laat het formulier Machtiging intermediair subsidies tekenen."
                },
                {
                    "step": "Stap 4 · Bundelen & Indienen",
                    "detail": "Kies indien mogelijk één gebundelde aanvraag voor meerdere apparaten/adressen, download pdf-bevestiging met referentienummer en geef pas daarna teken-vrijgave."
                }
            ],
            "nlBestPractice": (
                "Stel binnen je team een standaard 'Offerte- & Portaal-Poortwachter' in: geen enkele ISDE-aanvraag gaat het portaal in zonder (1) ongetekende "
                "offerte met KA-code, (2) KvK-check op bouwinstallatie-SBI en (3) ondertekende Machtiging intermediair subsidies + actieve eH3-ketenmachtiging."
            ),
            "stackingLinks": [
                {"label": "RVO Portaal & eHerkenning eH3: machtigingen & beheer", "relation": "Vervolgstap", "targetModuleId": 26},
                {"label": "Waarom offerte pas getekend mag worden ná indiening", "relation": "Vervolgstap", "targetModuleId": 118},
                {"label": "Na verlening: realisatie <24 mnd & vaststellingsbewijzen", "relation": "Vervolgstap", "targetModuleId": 126}
            ]
        },
        "scenes": [
            {
                "title": "1. Wie Mag Installeren? De Erkende Bouwinstallateur",
                "durationSec": 75,
                "citation": "RVO.nl/isde/zakelijke-gebruikers (Voorwaarden installateur)",
                "spokenText": (
                    "Een succesvolle ISDE-aanvraag begint niet achter het toetsenbord, maar bij de keuze van de installateur en de kwaliteit van de offerte. "
                    "RVO eist bij alle drie de zakelijke technieken — warmtepompen, zonneboilers én windturbines — dat de volledige installatie wordt uitgevoerd "
                    "door een erkend bouwinstallatiebedrijf. Zelfmontage, installatie door de eigen technische dienst van een fabriek, of een losse aankoop "
                    "via een webshop zonder installatiefactuur leidt zonder uitzondering tot afwijzing bij vaststelling."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Eis: Erkend Bouwinstallatiebedrijf",
                    "subheading": "Geen zelfmontage, geen webshop-doos zonder gecertificeerde plaatsing",
                    "items": [
                        {"label": "KvK-registratie", "value": "Bouw / Installatietechniek", "note": "Bedrijf moet ingeschreven staan met relevante installatie-SBI (zoals 43.22/43.21)", "tone": "success"},
                        {"label": "Koudemiddel-certificering", "value": "BRL 100 / R290 (Propaan)", "note": "Vanaf eind 2025 verplicht gecertificeerd voor werk aan koudemiddelcircuits", "tone": "warning"},
                        {"label": "Inbedrijfsstelling", "value": "Getekend formulier", "note": "Installateur vult verplicht RVO-inbedrijfsstellingsformulier in bij oplevering", "tone": "primary"},
                        {"label": "Zelf installeren?", "value": "100% Verboden", "note": "Ook niet door een handige agrariër, klusbedrijf of interne facilitair monteur", "tone": "error"}
                    ],
                    "callout": "Check het KvK-nummer van de installateur al bij de conceptofferte, niet pas na montage!"
                }
            },
            {
                "title": "2. De 6 Verplichte Elementen op een Ongetekende Offerte",
                "durationSec": 75,
                "citation": "RVO ISDE Stappenplan Zakelijk (Stap 3)",
                "spokenText": (
                    "Om een zakelijke ISDE-aanvraag zonder herstelverzoek door RVO te loodsen, moet de conceptofferte aan zes eisen voldoen. Eén: volledig "
                    "ongetekend en nog niet geaccepteerd! Twee: exacte merk- en typeaanduiding plus het zeven-karakter KA-meldcodenummer, of een volledig "
                    "ErP-pakket bij Overig. Drie: het installatieadres met pandbouwjaar vóór 2019. Vier: gegevens en KvK-nummer van de klant én het erkende "
                    "installatiebedrijf. Vijf: het thermisch vermogen of apertuuroppervlak. En zes: heldere kostenopbouw los van niet-subsidiabele werken."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "6 Verplichte Offerte-Eisen Zakelijke ISDE",
                    "subheading": "Gebruik dit als vinklijst voordat het dossier naar Mijn RVO gaat",
                    "items": [
                        {"label": "1. Status & Datum", "value": "ONGETEKEND", "note": "Mag nog niet ondertekend/geaccepteerd zijn vóór aanvraagdatum!", "tone": "error"},
                        {"label": "2. Product & Code", "value": "KA-Meldcode + Type", "note": "Exact modelnummer matchend met RVO-lijst (of 'Overig' + datasheets)", "tone": "success"},
                        {"label": "3. Adres & Partijen", "value": "Klant + Installateur", "note": "Exacte installatie-locatie (<2019), KvK-nummers van beide partijen", "tone": "primary"},
                        {"label": "4. Maat & Kosten", "value": "kWth / m² / €-splits", "note": "Splits subsidiabele maatregel helder van evt. vloerverwarming/verbouwing", "tone": "neutral"}
                    ],
                    "callout": "Staat de klantnaam op de werk-BV en het pand op de vastgoed-BV? Stem de eigenaar/gebruiker-tenaamstelling vooraf af!"
                }
            },
            {
                "title": "3. eHerkenning (eH2+ vs. eH3) in het RVO Portaal",
                "durationSec": 75,
                "citation": "RVO ISDE Zakelijke gebruikers (Aanvragen & eHerkenning)",
                "spokenText": (
                    "Dan het portaal zelf: Mijn RVO. Een particuliere woningeigenaar logt in met zijn DigiD, maar voor elke zakelijke gebruiker is "
                    "eHerkenning verplicht. Wettelijk vereist RVO voor ISDE Zakelijk minimaal betrouwbaarheidsniveau twee-plus met de dienstverlening "
                    "RVO-diensten. Binnen Subvention en bij veel moderne RVO-loketten zoals DUMAVA en SDE++ houden we echter standaard niveau drie, "
                    "eH3 aan. Vraag eHerkenning op tijd aan, want de doorlooptijd van uitgifte kan zo een werkweek duren!"
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Portaaltoegang: eHerkenning (eH2+ en eH3)",
                    "subheading": "Voorkom decemberstress door tijdige aanvraag of inzet intermediair",
                    "items": [
                        {"label": "Wettelijk minimum RVO", "value": "eH2+ (RVO-diensten)", "note": "Vereist voor zakelijke ISDE- en EIA-portalen op mijn.rvo.nl", "tone": "primary"},
                        {"label": "Adviesstandaard Subvention", "value": "eHerkenning eH3", "note": "Dekt naadloos ISDE, EIA, DUMAVA, SDE++ en ketenmachtigingen af", "tone": "success"},
                        {"label": "Doorlooptijd aanvraag", "value": "3 tot 7 werkdagen", "note": "Identificatie & tekenbevoegdheidscheck kosten tijd -> fataal op 28 dec!", "tone": "warning"},
                        {"label": "DigiD toegestaan?", "value": "Alleen particulier", "note": "Een eenmanszaak/ZZP voor hoofdverblijf gebruikt DigiD; zakelijk = eH!", "tone": "error"}
                    ],
                    "callout": "Check ook bij een stichting of VOF wie volgens de KvK alleen of gezamenlijk tekenbevoegd is voor eH3!"
                }
            },
            {
                "title": "4. Intermediair, Ketenmachtiging & Bewaarplicht Formulier",
                "durationSec": 75,
                "citation": "RVO Machtiging intermediair subsidies & Ketenmachtiging",
                "spokenText": (
                    "Wat als de klant zelf helemaal geen eHerkenning heeft, of het volledig aan jou als adviseur uitbesteedt? Dan werk je via een "
                    "ketenmachtiging en het RVO-formulier 'Machtiging intermediair subsidies'. Let heel goed op de gouden regel: je logt als adviseur "
                    "nóóit in met de eHerkenning van de klant, maar altijd met je eigen eH3-middel namens de klant. Het samen ondertekende "
                    "machtigingsformulier hoef je niet met de aanvraag mee te sturen, maar je bent wel verplicht het in je dossier te bewaren."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Werken als Gemachtigde Intermediair (eH3)",
                    "subheading": "Nooit inloggegevens delen — gebruik de officiële machtigingsroute",
                    "items": [
                        {"label": "1. Eigen eH3 Adviseur", "value": "Nooit klant-login", "note": "Intermediair logt altijd in met eigen KvK-gekoppelde eHerkenning", "tone": "success"},
                        {"label": "2. Ketenmachtiging", "value": "Via eH-leverancier", "note": "Klant autoriseert jouw kantoor digitaal voor RVO-diensten op eH2+/eH3", "tone": "primary"},
                        {"label": "3. Machtigingsformulier", "value": "Bewaren (niet uploaden)", "note": "'Machtiging intermediair subsidies' door beiden tekenen & bewaren bij controle", "tone": "warning"},
                        {"label": "4. Bundelen mogelijk!", "value": "Meerdere adressen", "note": "Meerdere apparaten op meerdere zakelijke adressen kunnen in 1 aanvraag", "tone": "neutral"}
                    ],
                    "callout": "Let op: bij een verandering van formulieren rond 1 jan (zoals 2025->2026) wist Mijn RVO oude conceptaanvragen!"
                }
            },
            {
                "title": "5. Top-3 Portaal- & Offerte-Valkuilen",
                "durationSec": 70,
                "citation": "RVO Mijn RVO & Secretariaatservaring",
                "spokenText": (
                    "Kijk uit voor deze drie portaalvalkuilen uit de dagelijkse adviespraktijk. Eén: oude conceptaanvragen laten staan rond de jaarwisseling — "
                    "bij het vernieuwen van formulieren op één januari verwijdert RVO opgeslagen concepten automatisch. Twee: niet het KvK-nummer van de "
                    "juiste werk- of vastgoed-BV gebruiken waardoor de later binnenkomende factuur op een ander KvK-nummer staat dan de subsidiebeschikking. "
                    "En drie: bij een VOF of maatschap vergeten dat de ketenmachtiging soms door alle beherende vennoten getekend moet worden."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "3 Praktische Valkuilen in het Portaal",
                    "subheading": "Voorkom tenaamstellingsfouten en verloren concepten",
                    "items": [
                        {"label": "1. Verkeerde BV / KvK", "value": "Mismatch factuur", "note": "Aanvrager, factuur en bankrekening bij betaling moeten van dezelfde KvK zijn!", "tone": "error"},
                        {"label": "2. Concept opgeslagen dec", "value": "Gewist per 1 jan", "note": "Conceptaanvragen in Mijn RVO verdwijnen bij jaarlijkse formulierupdate", "tone": "warning"},
                        {"label": "3. Geen betaalbewijs/adres", "value": "Vertraging 8–16 wkn", "note": "Onvolledige bijlagen leiden tot herstelverzoeken en trage uitbetaling", "tone": "primary"}
                    ],
                    "callout": "Check vóór verzenden altijd de 3-eenheid: KvK-aanvrager = Naam op Factuur = Betalende Bankrekening!"
                }
            },
            {
                "title": "6. Portaal-Gereed Dossier Afleveren",
                "durationSec": 75,
                "citation": "Subvention Secretariaat Checklist",
                "spokenText": (
                    "Met deze vier vinkjes levert elk team een waterdicht portaaldossier aan. Eén: bevestig dat de installateur een erkend KvK-bouwinstallatiebedrijf "
                    "is. Twee: controleer de ongetekende offerte op KA-code, adres en KvK-tenaamstelling. Drie: borg je eH3-ketenmachtiging en bewaar "
                    "het getekende machtigingsformulier in het dossier. Vier: dien in, sla de ontvangstbevestiging op en begeleid na realisatie de "
                    "vaststelling — dat laatste bespreken we tot in detail in Module 126."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Secretariaat & Adviseur: Klaar voor Verzending",
                    "subheading": "De laatste check vóór de druk op 'Indienen' in Mijn RVO",
                    "items": [
                        {"label": "Installateur-Check", "value": "Erkend (SBI 43.2x)", "note": "Factuur én inbedrijfsstelling komen straks van deze erkende partij", "tone": "success"},
                        {"label": "Offerte-Check", "value": "Ongetekend + KA-code", "note": "Juiste KvK, pand <2019, geen handtekening of aanbetaling vooraf", "tone": "primary"},
                        {"label": "Portaal-Check", "value": "eH3 + Ketenmachtiging", "note": "Getekende machtiging gearchiveerd; pdf-bevestiging meteen na verzenden opslaan", "tone": "success"}
                    ],
                    "callout": "Direct na verzenden ontvangt de aanvrager het referentienummer -> dat moment markeert de veilige start!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Een MKB-productiebedrijf heeft een eigen technische dienst met twee gediplomeerde monteurs in loondienst en wil de nieuwe lucht-waterwarmtepomp zelf aansluiten. Mag dat voor ISDE Zakelijk?",
                "options": [
                    "Ja, mits de technische dienst het inbedrijfsstellingsformulier zelf ondertekent",
                    "Nee, RVO vereist dat een erkend extern bouwinstallatiebedrijf de installatie uitvoert; zelfmontage is uitgesloten",
                    "Ja, zolang het vermogen onder de 20 kW blijft",
                    "Alleen voor de zonneboiler, niet voor de warmtepomp"
                ],
                "correct": 1,
                "explanation": "Bij ISDE Zakelijk (warmtepompen, zonneboilers én windturbines) geldt de harde voorwaarde dat een erkend bouwinstallatiebedrijf de installatie uitvoert. Zelf installeren leidt tot afwijzing bij vaststelling.",
                "citation": "RVO.nl/isde/zakelijke-gebruikers (Voorwaarden)"
            },
            {
                "question": "Welk eHerkenningsniveau vereist RVO minimaal voor het zakelijke ISDE-portaal, en waarom hanteert de Subvention-adviespraktijk standaard eH3?",
                "options": [
                    "Minimaal eH1; eH3 is alleen voor particulieren",
                    "Wettelijk minimum is eH2+ (met machtiging RVO-diensten); in de praktijk wordt eH3 gehanteerd zodat het voor alle RVO-portalen (ISDE, EIA, DUMAVA, SDE++) en ketenmachtigingen werkt",
                    "DigiD niveau Midden volstaat ook voor B.V.'s",
                    "eHerkenning is alleen nodig bij bedragen boven € 25.000"
                ],
                "correct": 1,
                "explanation": "RVO vereist bij ISDE Zakelijk minimaal eHerkenning niveau 2+ (eH2+) voor RVO-diensten, maar veel zakelijke loketten en intermediairs werken standaard op eH3 voor brede portaaltoegang en ketenmachtigingen.",
                "citation": "RVO ISDE Zakelijke gebruikers & eHerkenning RVO"
            },
            {
                "question": "Hoe handelt een subsidieadviseur (intermediair) bij het indienen van een zakelijke ISDE-aanvraag namens een klant?",
                "options": [
                    "De adviseur vraagt de persoonlijke eHerkenning-inloggegevens van de directeur op en logt daarmee in",
                    "De adviseur logt in met zijn EIGEN eHerkenningsmiddel via ketenmachtiging (eH2+/eH3) en bewaart het samen ingevulde formulier 'Machtiging intermediair subsidies' in het dossier",
                    "De adviseur dient de aanvraag per aangetekende brief in zonder eHerkenning",
                    "Het machtigingsformulier moet bij de aanvraag worden opgestuurd, maar eigen eHerkenning is niet nodig"
                ],
                "correct": 1,
                "explanation": "Een gemachtigde logt altijd in met zijn eigen eHerkenningsmiddel (via ketenmachtiging) en vult samen met de klant het formulier Machtiging intermediair subsidies in. Dat formulier hoeft niet meegezonden te worden, maar moet wel bewaard blijven.",
                "citation": "RVO.nl/isde/zakelijke-gebruikers (Iemand machtigen?)"
            },
            {
                "question": "Welke combinatie van document- en partijgegevens moet bij het aanvragen én vaststellen naadloos overeenkomen om afwijzing te voorkomen?",
                "options": [
                    "De naam van de adviseur moet op de factuur van de installateur staan",
                    "De rechtspersoon (KvK-nummer) van de aanvrager in Mijn RVO, de tenaamstelling van de factuur en de betalende bankrekening moeten bij dezelfde entiteit horen",
                    "De naam van de monteur moet gelijk zijn aan de eigenaar van het pand",
                    "Offerte en factuur moeten exact op dezelfde dag zijn gedateerd"
                ],
                "correct": 1,
                "explanation": "Aanvrager (KvK), tenaamstelling op offerte en factuur, en de bankrekening waarvan betaald wordt moeten aansluiten bij dezelfde rechtspersoon (bijv. niet aanvragen op Holding B.V. en betalen vanaf Werk B.V.).",
                "citation": "RVO ISDE Stappenplan & Vaststellingsvereisten"
            },
            {
                "question": "Een vastgoed-BV wil vijf zakelijke warmtepompen laten plaatsen verspreid over drie verschillende bedrijfspanden in Nederland. Hoe moeten deze worden aangevraagd?",
                "options": [
                    "Voor elk apparaat en elk adres moet een volledig afzonderlijke aanvraag worden aangemaakt",
                    "Zakelijke gebruikers kunnen in één aanvraag subsidie aanvragen voor meerdere apparaten op meerdere adressen",
                    "Maximaal twee apparaten per kalenderjaar per KvK-nummer",
                    "Alleen het hoofdadres op de KvK mag ISDE aanvragen"
                ],
                "correct": 1,
                "explanation": "Op de RVO-pagina voor zakelijke gebruikers staat expliciet dat je in één aanvraag subsidie kunt aanvragen voor meerdere apparaten op meerdere adressen (of een collectieve maatregel).",
                "citation": "RVO.nl/isde/zakelijke-gebruikers"
            },
            {
                "question": "Wat gebeurt er bij RVO met opgeslagen, nog niet verstuurde conceptaanvragen op Mijn RVO wanneer RVO per 1 januari een nieuw aanvraagformulier uitrolt?",
                "options": [
                    "Die worden automatisch omgezet en ingediend tegen het oude tarief",
                    "Die blijven vijf jaar bewaard in het archief",
                    "Die kunnen worden verwijderd door RVO als het formulier voor het nieuwe jaar wordt vernieuwd — dus concepten vóór jaarwisseling afronden of lokaal opslaan!",
                    "Die krijgen automatisch voorrang op 5 januari"
                ],
                "correct": 2,
                "explanation": "Bij de vernieuwing van het ISDE-formulier per 1 januari worden oude conceptaanvragen uit het voorgaande jaar weggehaald; dien dringende aanvragen dus tijdig definitief in.",
                "citation": "RVO ISDE: Wat is er gewijzigd vanaf 2026"
            }
        ],
        "onePager": [
            {"title": "Erkend Installateur", "body": "Verplicht voor warmtepomp, zonneboiler én windturbine. KvK bouw/installatie (SBI 43.2x) + R290/BRL 100. Zelfmontage = afwijzing."},
            {"title": "6 Offerte-Eisen", "body": "Ongetekend, merk/type, KA-meldcode (of specs), exact installatieadres (<2019), KvK klant + installateur, en opgesplitste kosten."},
            {"title": "eHerkenning (eH2+ / eH3)", "body": "Wettelijk min. eH2+ (RVO-diensten); kantoorstandaard eH3 voor ISDE/EIA/DUMAVA/SDE++. Doorlooptijd aanvraag: 3–7 werkdagen!"},
            {"title": "Ketenmachtiging", "body": "Intermediair logt NOOIT in met klant-login, maar met eigen eH3 + ketenmachtiging. Beheer meerdere aanvragen professioneel en snel."},
            {"title": "Machtigingsformulier", "body": "'Machtiging intermediair subsidies' samen invullen en tekenen; NIET uploaden bij aanvraag, WEL verplicht bewaren in dossier."},
            {"title": "Meerdere Adressen", "body": "Zakelijk mag je in één Mijn RVO-aanvraag meerdere apparaten op meerdere vestigingen/adressen van dezelfde entiteit bundelen."},
            {"title": "KvK-Drie-Eenheid", "body": "Voorkom BV-verwarring: KvK aanvrager = tenaamstelling offerte/factuur = eigenaar van de bankrekening die de factuur betaalt."},
            {"title": "Jaarwisseling Concepten", "body": "Onverzonden conceptaanvragen kunnen per 1 januari worden gewist bij formulierupdates. Tijdig definitief indienen of lokaal archiveren!"}
        ]
    }
])

MODULES.extend([
    {
        "id": 126,
        "code": "Module 126",
        "scheme": "ISDE",
        "track": "Fiscale Afweging, Portaal & Doelgroepen",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Verplichte aanvraag VOORAF (zakelijk!)",
        "title": "Realisatietermijn (<24 Maanden), Factuur-/Betaalbewijs & Vaststelling",
        "durationSec": 460,
        "durationLabel": "7:40",
        "estManualReadMin": 60,
        "teams": ["Alle teams", "Secretariaat", "Vastgoed", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO ISDE Zakelijke gebruikers: Na uw aanvraag, Uitstel & Stap 7 Vaststelling",
        "legalBasis": "Regeling nationale EZK- en LNV-subsidies art. 4.5.9 t/m 4.5.14; Algemene wet bestuursrecht (subsidievaststelling)",
        "context": {
            "policyWhy": (
                "Een subsidieverlening op papier levert nog geen euro op de bankrekening op. RVO controleert bij de vaststelling achteraf streng "
                "of de installatie binnen de 24-maanden realisatietermijn daadwerkelijk is gekocht, op naam gefactureerd, aantoonbaar giraal betaald, "
                "vakkundig in bedrijf gesteld én minstens één jaar operationeel blijft. Slordige dossiervorming leidt ook ná een eerdere toekenning nog tot nul euro uitbetaling."
            ),
            "clientSignals": [
                "\"Het ISDE-budget van 2026 is inmiddels helemaal op, krijgen wij onze eerder verleende subsidie dan nog wel uitbetaald?\" -> Geruststellen! Na verlening is jouw bedrag gereserveerd en wordt vaststelling gewoon uitgekeerd.",
                "\"Door netcongestie of lange levertijden halen we de 24 maanden na de beslissing niet.\" -> Direct vóór afloop van de 24 maanden een Wijzigingsverzoek (uitstel) indienen in Mijn RVO mét kopie koopovereenkomst!",
                "\"De warmtepomp draait al vier maanden, maar we moeten nog even de vaststelling aanvragen.\" -> Haast geboden! RVO hanteert een termijn van binnen 13 weken ná installatie/ingebruikname voor het vaststellingsverzoek.",
                "\"We hebben de factuur deels contant of via een rekening-courant verrekening met de leverancier voldaan.\" -> ALARM: RVO eist een duidelijk bankbetaalbewijs vanaf de rekening van de aanvrager!",
                "\"De factuur van de warmtepomp staat op naam van onze werk-BV, terwijl de holding de ISDE heeft aangevraagd.\" -> Probleem bij vaststelling: aanvrager, factuurnaam en betalingsbewijs moeten matchen!",
                "\"We gaan het bedrijfspand zes maanden na de uitbetaling verkopen en de warmtepomp demonteren.\" -> Terugvordering! De installatie moet minimaal 1 jaar na vaststelling in bezit en operationeel blijven."
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Uitstel door Netverzwaring",
                    "title": "Metaalbewerkingsbedrijf (BV) redt € 14.200 subsidie via tijdig Wijzigingsverzoek",
                    "sector": "Industrie (Metaal & Maakindustrie)",
                    "investment": "€ 88.000 voor 55 kW warmtepompinstallatie (verlening d.d. 10-03-2025 -> termijn 10-03-2027)",
                    "calculation": "Netbeheerder levert verzwaring pas in Q3 2027. In januari 2027 (vóór maand 24!) dient adviseur via 'Mijn aanvragen' een Wijzigingsverzoek in met toelichting vertraging, getekende koopovereenkomst en nieuwe opleverdatum.",
                    "outcome": "RVO verleent 9 maanden uitstel; na oplevering in okt 2027 volgt binnen 13 wkn foutloze vaststelling van € 14.200."
                },
                {
                    "label": "Casus B · Blokkade bij Vaststelling",
                    "title": "Kantoor-BV mist gasmeter-bevestiging én inbedrijfsstellingsformulier bij vaststelling",
                    "sector": "Commercieel Vastgoed",
                    "investment": "€ 34.000 voor 20 kW lucht-waterwarmtepomp (verleend € 5.725)",
                    "calculation": "Bij het vaststellingsverzoek uploadt klant alleen een factuur. RVO stuurt herstelverzoek voor: (1) bankbetaalbewijs, (2) getekend inbedrijfsstellingsformulier, en (3) netbeheerder-bevestiging gasmeterverwijdering.",
                    "outcome": "Door snelle nalevering van aanvraagbevestiging netbeheerder (2026-versoepeling!) en installateursformulier alsnog € 5.725 uitbetaald."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Valkuil",
                    "title": "De 24-maanden realisatietermijn laten verlopen zonder tijdig uitstelverzoek",
                    "risk": "Verstrijkt de 24-maandendeadline zonder ingebruikname én zonder ingediend Wijzigingsverzoek, dan trekt RVO de volledige subsidieverlening onherroepelijk in.",
                    "recovery": "Zet in het kantoorsysteem automatische signalen op maand 18 en maand 21 na verleningsdatum om tijdig via 'Mijn aanvragen' een Wijzigingsverzoek met koopovereenkomst in te dienen."
                },
                {
                    "rank": "#2 Valkuil",
                    "title": "Onvolledige betaalbewijzen, intercompany verrekening of contante betaling",
                    "risk": "Een boekhoudkundige journaalpost, deelfactuur zonder sluitend bankafschrift of betaling vanaf een privé-rekening wordt door RVO afgewezen als onvoldoende betaalbewijs.",
                    "recovery": "Lever altijd het pdf-bankafschrift (met IBAN tenaamstelling aanvrager, datum, exact bedrag en naam installateur) op naam van de rechtspersoon die de subsidie aanvroeg."
                },
                {
                    "rank": "#3 Valkuil",
                    "title": "Installatie binnen 1 jaar na vaststelling verplaatsen, verkopen of uitschakelen",
                    "risk": "RVO hanteert een verplichte instandhoudingsplicht van minimaal 1 jaar na datum van de subsidievaststelling. Bij steekproeven en verkoop binnen het jaar volgt volledige terugvordering.",
                    "recovery": "Bespreek voorgenomen vastgoedtransacties of verhuizingen vóóraf met de klant en houd de installatie minstens 12 maanden na vaststellingsbeschikking aantoonbaar actief."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 · Verlening & 24-Mnd Klok",
                    "detail": "Noteer de dagtekening van de verleningsbeschikking (binnen 8–16 weken na aanvraag) en stel mijlpalen in op +12, +18 en +21 maanden."
                },
                {
                    "step": "Stap 2 · Uitstel-Check bij Vertraging",
                    "detail": "Dreigt vertraging (>24 mnd)? Dien vóór einddatum via 'Mijn aanvragen' een Wijzigingsverzoek in met reden, nieuwe datum en kopie koopovereenkomst."
                },
                {
                    "step": "Stap 3 · Opleverdossier (13 Weken)",
                    "detail": "Verzamel direct na ingebruikname: factuur, giraal betaalbewijs, installatieadres, inbedrijfsstellingsformulier (+ evt. gasmeterbewijs of vergunning)."
                },
                {
                    "step": "Stap 4 · Vaststelling & 1-Jaar Borging",
                    "detail": "Dien binnen 13 weken na installatie de vaststelling in via Mijn RVO en leg klant schriftelijk de 1-jaar eigendoms- en gebruiksplicht uit."
                }
            ],
            "nlBestPractice": (
                "Vraag de installateur al bij de opdrachtbevestiging om direct bij oplevering het officiële RVO-inbedrijfsstellingsformulier te tekenen én "
                "laat de klant meteen na inbedrijfsstelling de pdf-bankafschriften klaarzetten — zo rond je de vaststelling moeiteloos binnen 4 weken af."
            ),
            "stackingLinks": [
                {"label": "Offerte-eisen, eHerkenning eH3 & aanvraagvoorbereiding", "relation": "Vervolgstap", "targetModuleId": 125},
                {"label": "Gasmeter-eis bij zakelijke lucht-waterwarmtepompen", "relation": "Vervolgstap", "targetModuleId": 119},
                {"label": "Definitieve omgevingsvergunning bij windturbine-vaststelling", "relation": "Vervolgstap", "targetModuleId": 122}
            ]
        },
        "scenes": [
            {
                "title": "1. Van Aanvraag naar Verlening (en Budgetgarantie!)",
                "durationSec": 75,
                "citation": "RVO.nl/isde/zakelijke-gebruikers (Beslissing & Budget)",
                "spokenText": (
                    "Als jouw zakelijke ISDE-aanvraag eenmaal in Mijn RVO is ingediend, start de beoordelingsfase. RVO behandelt aanvragen op volgorde "
                    "van binnenkomst en stuurt normaal gesproken binnen acht weken een verleningsbesluit; bij topdrukte kan dat oplopen tot maximaal zestien "
                    "weken. Het allergrootste misverstand dat we in december vaak horen: als het jaarbudget daarna opraakt, zou ons bedrag vervallen. "
                    "Fout! Zodra jij die verleningsbeschikking hebt, staat jouw subsidiebedrag keihard bij RVO gereserveerd."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Doorlooptijd & Budgetzekerheid ná Verlening",
                    "subheading": "Verlening = gereserveerd budget, óók als de jaarpot later leegloopt",
                    "items": [
                        {"label": "Beslistermijn RVO", "value": "8 wkn (max. 16 wkn)", "note": "Op volgorde van binnenkomst; verlengingsbrief bij topdrukte", "tone": "primary"},
                        {"label": "Budgetstatus ná Verlening", "value": "100% Gereserveerd", "note": "Uitputting van het jaarbudget raakt al verleende aanvragen NIET", "tone": "success"},
                        {"label": "Realisatietermijn", "value": "< 24 maanden", "note": "Installatie en ingebruikname binnen 24 mnd ná datum verleningsbesluit", "tone": "warning"},
                        {"label": "Vaststellingsloket", "value": "< 13 weken", "note": "Uitbetaling aanvragen binnen 13 wkn na installatie/ingebruikname", "tone": "primary"}
                    ],
                    "callout": "Verlening is nog geen cash op de rekening: pas ná vaststelling keert RVO het subsidiebedrag uit!"
                }
            },
            {
                "title": "2. De 24-Maanden Realisatietermijn & Uitstel Aanvragen",
                "durationSec": 80,
                "citation": "RVO ISDE Zakelijke gebruikers (Uitstel aanvragen)",
                "spokenText": (
                    "Na de verleningsbeschikking tikt een belangrijke klok: de installatie moet binnen vierentwintig maanden volledig zijn geplaatst en in "
                    "gebruik genomen. Lukt dat niet door lange fabriekslijsten, vertraagde vergunningen of netcongestie bij de netbeheerder? Laat de deadline "
                    "nooit stilletjes passeren! Ga vóór afloop van die twee jaar in Mijn RVO naar Mijn aanvragen, dien een Wijzigingsverzoek in met uitleg "
                    "van de vertraging, een concrete nieuwe installatiedatum en een kopie van de ondertekende koopovereenkomst. Dan verleent RVO doorgaans uitstel."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Uitstel Aanvragen bij Vertraging (> 24 Maanden)",
                    "subheading": "Alleen via tijdig Wijzigingsverzoek in Mijn RVO (vóór afloop termijn)",
                    "items": [
                        {"label": "1. Waar indienen?", "value": "'Mijn aanvragen'", "note": "Kies 'Wijzigingsverzoek' in Mijn RVO met eHerkenning (ketenmachtiging)", "tone": "primary"},
                        {"label": "2. Verplichte motivatie", "value": "Oorzaak + Nieuwe datum", "note": "Leg concreet uit waarom vertraagd en wanneer ingebruikname plaatsvindt", "tone": "warning"},
                        {"label": "3. Verplichte bijlage", "value": "Kopie koopovereenkomst", "note": "Bewijs dat het apparaat daadwerkelijk is besteld (ná aanvraagdatum!)", "tone": "success"},
                        {"label": "4. Te laat gemeld?", "value": "Intrekking subsidie", "note": "Na overschrijding van 24 mnd zonder uitstelverzoek vervalt de beschikking", "tone": "error"}
                    ],
                    "callout": "Agendeer bij elk dossier automatisch een uitstel-check op maand 18 en maand 21 na verlening!"
                }
            },
            {
                "title": "3. Stap 7: Vaststelling Aanvragen Binnen 13 Weken",
                "durationSec": 80,
                "citation": "RVO ISDE Zakelijke gebruikers (Stap 7: Vaststelling)",
                "spokenText": (
                    "Draait de warmtepomp, zonneboiler of windturbine? Dan komt Stap Zeven: binnen dertien weken na installatie en ingebruikname vraag je "
                    "vaststelling aan voor de uitbetaling. Wat moet je uploaden? Voor elke techniek gelden de drie basisstukken: de gespecificeerde factuur "
                    "op naam van de aanvrager, het volledige bankbetaalbewijs en het exacte installatieadres. Daarnaast vraagt RVO per techniek specifieke "
                    "bewijzen: een inbedrijfsstellingsformulier voor warmtepompen, een gasmeter-bevestiging bij lucht-water, of de verleende vergunning bij wind."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "De Verplichte Bewijslijst bij Vaststelling (< 13 Weken)",
                    "subheading": "Elke ontbrekende bijlage vertraagt uitbetaling met 4 tot 8 weken",
                    "items": [
                        {"label": "Altijd verplicht (Alle 3)", "value": "Factuur + Bankbewijs + Adres", "note": "Giraal betaalbewijs vanaf eigen zakelijke rekening; matching KvK-naam", "tone": "primary"},
                        {"label": "Extra bij Warmtepomp", "value": "Inbedrijfsstellingsformulier", "note": "Ingevuld en getekend door het erkende bouwinstallatiebedrijf bij oplevering", "tone": "success"},
                        {"label": "Extra bij Lucht-Water", "value": "Aardgasmeter-bevestiging", "note": "Bevestiging netbeheerder dat gasmeter weg is/wordt gehaald (niet bij bodem!)", "tone": "warning"},
                        {"label": "Extra bij Windturbine", "value": "Verleende vergunning", "note": "Definitieve omgevingsvergunning + bewijs aansluiting <= 3x80 A", "tone": "primary"}
                    ],
                    "callout": "Goede versoepeling sinds 2026: bij lucht-water volstaat de aanvraagbevestiging van netbeheerder voor gasmeterverwijdering!"
                }
            },
            {
                "title": "4. Factuur- & Betaalbewijzen: Waar RVO Streng op Controleert",
                "durationSec": 75,
                "citation": "RVO Controlepraktijk Facturen & Betaalbewijzen",
                "spokenText": (
                    "Op papier klinken factuur en betaalbewijs simpel, maar hier vallen verrassend veel dossiers over. RVO controleert drie dingen messcherp. "
                    "Ten eerste moet de tenaamstelling van de factuur identiek zijn aan de subsidieaanvrager — dus niet op de naam van een zuster-BV of "
                    "bestuurder privé. Ten tweede moet het betaalbewijs een echt bankafschrift of transactie-overzicht zijn waarop het volledige bedrag "
                    "aansluit bij de factuur; contante betaling of vage onderlinge verrekening keurt RVO af. Ten derde moet de factuurdatum ná de aanvraagdatum liggen."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "De 4 Factuur- & Betaalbewijsregels van RVO",
                    "subheading": "Zorg voor een 100% sluitend financieel auditspoor",
                    "items": [
                        {"label": "1. Tenaamstelling", "value": "Exact zelfde KvK", "note": "Aanvrager = Factuuradres/naam = Betalende IBAN-houder", "tone": "primary"},
                        {"label": "2. Betaalvorm", "value": "Giraal Bankafschrift", "note": "Geen contant geld, geen onduidelijke rekening-courantverrekening", "tone": "error"},
                        {"label": "3. Deelbetalingen", "value": "Alle termijnen compleet", "note": "Voorschot- en eindfactuur + alle gekoppelde bankafschriften uploaden", "tone": "warning"},
                        {"label": "4. Factuurinhoud", "value": "Type, Meldcode & Datum", "note": "Check dat op factuur geen oudere 'orderdatum vóór aanvraag' staat!", "tone": "success"}
                    ],
                    "callout": "Lease of huurkoop? Let extra goed op eigendomsoverdracht en betaalstructuur voordat je indient!"
                }
            },
            {
                "title": "5. De 1-Jaar Instandhoudingsplicht na Vaststelling",
                "durationSec": 75,
                "citation": "RVO ISDE Warmtepomp / Zonneboiler / Windturbine (Voorwaarden)",
                "spokenText": (
                    "Zodra het geld op de rekening staat, ben je er nog nét niet voor honderd procent. Op alle drie de zakelijke technieken rust namelijk "
                    "een wettelijke instandhoudingsplicht: het apparaat moet na de datum van de subsidievaststelling nog minimaal één jaar in eigendom "
                    "blijven en geïnstalleerd én operationeel zijn op het opgegeven adres. Verkoopt de klant het pand met losse overname, of haalt hij de "
                    "machine binnen dat jaar weg? Dan kan RVO het hele subsidiebedrag met rente terugvorderen."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "3 Valkuilen Ná Verlening en Uitbetaling",
                    "subheading": "Bescherm de klant tegen intrekking of terugvordering achteraf",
                    "items": [
                        {"label": "1. Verkoop binnen 1 jaar", "value": "Terugvordering!", "note": "Apparaat moet min. 1 jaar na vaststelling in bezit en geïnstalleerd blijven", "tone": "error"},
                        {"label": "2. Vergeten 13-wkn klok", "value": "Te late vaststelling", "note": "Meld vaststelling altijd binnen 13 weken na ingebruikname via Mijn RVO", "tone": "warning"},
                        {"label": "3. Geen inbedrijfsstelling", "value": "Monteur onbereikbaar", "note": "Laat het RVO-inbedrijfsstellingsformulier op de dag van oplevering tekenen", "tone": "primary"}
                    ],
                    "callout": "Wordt het pand binnen 1 jaar na vaststelling verkocht? Meld dit tijdig bij RVO voor advies over evt. overdracht/gevolgen."
                }
            },
            {
                "title": "6. Vaststellings-Playbook voor Secretariaat & Adviseur",
                "durationSec": 75,
                "citation": "Subvention Secretariaat Playbook",
                "spokenText": (
                    "Tot slot jouw praktische draaiboek om elk ISDE-dossier soepel tot uitbetaling te brengen. Eén: registreer direct de vierentwintig-maanden "
                    "deadline zodra de verlening binnen is. Twee: controleer op maand achttien of alles op schema ligt en vraag zo nodig tijdig uitstel "
                    "aan. Drie: laat op de dag van oplevering direct het inbedrijfsstellingsformulier tekenen en check bij lucht-water de netbeheerder-bevestiging. "
                    "Vier: dien binnen dertien weken compleet vaststelling in en wijs de klant op de één-jaars instandhoudingsplicht."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Playbook Verlening tot Uitbetaling",
                    "subheading": "Zero-error vaststelling zonder herstelverzoeken of terugvorderingen",
                    "items": [
                        {"label": "1. Monitoring (Mnd 1–24)", "value": "CRM Deadlines", "note": "Alarm op mnd 18 & 21; tijdig Wijzigingsverzoek met koopcontract bij vertraging", "tone": "primary"},
                        {"label": "2. Oplever-Pakket", "value": "Monteur + Netbeheerder", "note": "Inbedrijfsstellingsformulier op opleverdag laten tekenen + gasmeterbewijs", "tone": "warning"},
                        {"label": "3. Vaststelling (<13 wkn)", "value": "Factuur + Giraal Bewijs", "note": "Upload volledige bankafschriften, factuur en verleende vergunning (wind)", "tone": "success"},
                        {"label": "4. Nazorg (1 Jaar)", "value": "Instandhoudingsplicht", "note": "Bevestig klant dat installatie min. 1 jaar na vaststelling operationeel blijft", "tone": "neutral"}
                    ],
                    "callout": "Goede vaststellingsbegeleiding voorkomt 90% van alle terugvorderings- en vertragingsklachten!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Een bedrijf heeft in mei 2026 een ISDE-verleningsbeschikking ontvangen. Eind 2026 raakt het landelijke ISDE-hoofdbudget van € 500 miljoen volledig uitgeput voordat de warmtepomp is geïnstalleerd. Wat betekent dit voor het bedrijf?",
                "options": [
                    "De subsidie vervalt automatisch en het bedrijf moet in 2027 opnieuw aanvragen",
                    "Het bedrijf krijgt nog slechts 50% uitgekeerd",
                    "Niets nadeligs: bij subsidieverlening is het bedrag al gereserveerd, dus het bedrijf kan na installatie gewoon vaststelling aanvragen en uitbetaald krijgen",
                    "Alleen bedrijven in het noorden van Nederland houden hun reservering"
                ],
                "correct": 2,
                "explanation": "RVO stelt expliciet dat zodra een project subsidieverlening heeft gekregen, het subsidiebedrag al is gereserveerd. Ook als het jaarbudget daarna opraakt, kan de aanvrager na realisatie gewoon vaststelling aanvragen en het geld ontvangen.",
                "citation": "RVO.nl/isde/zakelijke-gebruikers (Raakt het subsidiebudget op?)"
            },
            {
                "question": "Binnen hoeveel maanden na ontvangst van de ISDE-subsidieverleningsbeschikking moet de installatie uiterlijk zijn geïnstalleerd en in gebruik genomen, en binnen hoeveel weken daarna moet vaststelling worden aangevraagd?",
                "options": [
                    "Binnen 12 maanden realiseren; binnen 4 weken vaststelling aanvragen",
                    "Binnen 24 maanden realiseren; binnen 13 weken na installatie vaststelling aanvragen",
                    "Binnen 36 maanden realiseren; binnen 24 maanden vaststelling aanvragen",
                    "Binnen 6 maanden realiseren; binnen 52 weken vaststelling aanvragen"
                ],
                "correct": 1,
                "explanation": "Zakelijke ISDE-installaties moeten binnen 24 maanden na de verleningsbeslissing worden geïnstalleerd en gebruikt; vervolgens moet binnen 13 weken na installatie vaststelling worden aangevraagd.",
                "citation": "RVO ISDE Zakelijke gebruikers (Voorwaarden & Stap 7)"
            },
            {
                "question": "Door lange levertijden en netverzwaring haalt een fabriek de 24-maanden realisatietermijn niet. Hoe en wanneer moet uitstel worden geregeld bij RVO?",
                "options": [
                    "Achteraf bij het vaststellingsverzoek een kort briefje bijvoegen",
                    "Vóór afloop van de 24 maanden via 'Mijn aanvragen' een Wijzigingsverzoek sturen met reden vertraging, nieuwe installatiedatum en kopie van de koopovereenkomst",
                    "Een compleet nieuwe ISDE-aanvraag indienen voor dezelfde reeds bestelde machine",
                    "Telefonisch uitstel aanvragen bij de installateur"
                ],
                "correct": 1,
                "explanation": "Uitstel moet tijdig (vóór afloop van de 2 jaar) via een Wijzigingsverzoek in Mijn RVO worden aangevraagd, voorzien van reden van vertraging, geplande nieuwe installatiedatum en kopie van de koopovereenkomst.",
                "citation": "RVO.nl/isde/zakelijke-gebruikers (Uitstel aanvragen)"
            },
            {
                "question": "Welke documenten moeten naast factuur, betaalbewijs en installatieadres verplicht worden meegestuurd bij de vaststelling van een zakelijke lucht-waterwarmtepomp?",
                "options": [
                    "Alleen een foto van de buitenunit op het dak",
                    "Een door het installatiebedrijf ingevuld inbedrijfsstellingsformulier én een bevestiging van de netbeheerder dat de aardgasmeter is of wordt weggehaald",
                    "De winst- en verliesrekening over het afgelopen boekjaar",
                    "Alleen een energielabel van de woning van de directeur"
                ],
                "correct": 1,
                "explanation": "Bij vaststelling van een zakelijke lucht-waterwarmtepomp eist RVO naast factuur, betaalbewijs en adres ook het inbedrijfsstellingsformulier (ingevuld door monteur/bouwinstallatiebedrijf) én een netbeheerder-bevestiging van verwijdering van de aardgasmeter.",
                "citation": "RVO ISDE Zakelijke gebruikers (Stap 7: Vaststelling)"
            },
            {
                "question": "Welke betaling voldoet NIET als geldig betaalbewijs bij een RVO ISDE-vaststelling?",
                "options": [
                    "Een girale bankoverschrijving vanaf de zakelijke IBAN van de subsidieaanvrager",
                    "Twee girale bankoverschrijvingen (30% aanbetaling + 70% eindfactuur, beide ná aanvraagdatum) vanaf de bedrijfsrekening",
                    "Een contante betaling met kwitantie of een onduidelijke onderlinge verrekening zonder bankafschrift",
                    "Een iDEAL/bankbetaling met downloadbaar bankafschrift op naam van de aanvragende B.V."
                ],
                "correct": 2,
                "explanation": "RVO accepteert alleen verifieerbare girale betalingen via bankafschriften vanaf een rekening op naam van de aanvrager. Contante betalingen of ongespecificeerde onderlinge verrekeningen leiden tot afwijzing.",
                "citation": "RVO ISDE Vaststellingsvereisten"
            },
            {
                "question": "Hoe lang moet een zakelijke gebruiker de warmtepomp, zonneboiler of windturbine na de datum van subsidievaststelling minimaal in eigendom houden en geïnstalleerd laten op het adres?",
                "options": [
                    "3 maanden",
                    "Minimaal 1 jaar vanaf de datum van de subsidievaststelling",
                    "Minimaal 10 jaar",
                    "Er geldt geen behoudtermijn zodra het geld is bijgeschreven"
                ],
                "correct": 1,
                "explanation": "De installatie moet minimaal één jaar in eigendom blijven en geïnstalleerd en operationeel zijn op het adres, gerekend vanaf de datum van de subsidievaststelling.",
                "citation": "RVO ISDE Warmtepomp, Zonneboiler & Windturbine (Voorwaarden)"
            }
        ],
        "onePager": [
            {"title": "Beslissing & Reservering", "body": "Verlening binnen 8 wkn (max. 16 wkn). Zodra verleend is budget 100% gereserveerd — ook als jaarbudget daarna opraakt!"},
            {"title": "Realisatie < 24 Maanden", "body": "Volledig installeren en in gebruik nemen binnen 24 maanden ná dagtekening van de verleningsbeschikking."},
            {"title": "Uitstel (Wijzigingsverzoek)", "body": "Haal je 24 mnd niet? Dien VÓÓR vervaldatum via 'Mijn aanvragen' een Wijzigingsverzoek in + kopie koopovereenkomst + reden + nieuwe datum."},
            {"title": "Vaststelling < 13 Weken", "body": "Binnen 13 weken na installatie uitbetaling aanvragen via Mijn RVO. Te laat of onvolledig vertraagt of blokkeert uitkering."},
            {"title": "Basisbewijzen (Alle)", "body": "Factuur op exact dezelfde KvK-naam + volledig giraal bankbetaalbewijs (geen cash!) + installatieadres."},
            {"title": "Specifieke Bewijzen", "body": "Warmtepomp: inbedrijfsstellingsformulier + (bij lucht-water) netbeheerder-bevestiging gasmeter weg. Wind: verleende omgevingsvergunning."},
            {"title": "Gasmeter-Versoepeling 2026", "body": "Bij zakelijke lucht-waterwarmtepomp volstaat in 2026 de aanvraagbevestiging van netbeheerder voor gasmeterverwijdering."},
            {"title": "1-Jaar Instandhoudingsplicht", "body": "Apparaat moet minimaal 1 jaar ná datum subsidievaststelling in eigendom blijven en geïnstalleerd/operationeel zijn op het adres."}
        ]
    },
    {
        "id": 127,
        "code": "Module 127",
        "scheme": "ISDE",
        "track": "Fiscale Afweging, Portaal & Doelgroepen",
        "level": "Specialist",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Verplichte aanvraag VOORAF (zakelijk!)",
        "title": "Warmtenet, Zakelijke Zonnepanelen (Kleinzakelijk vs. SDE++) & Combinaties",
        "durationSec": 470,
        "durationLabel": "7:50",
        "estManualReadMin": 65,
        "teams": ["Vastgoed", "Industrie", "Agrarisch", "IT"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO ISDE Zakelijk (Uitsluitingen), EIA Energielijst 2026 (251102), SDE++ 2026 & SCE",
        "legalBasis": "Regeling nationale EZK- en LNV-subsidies Titel 4.5 (ISDE); Besluit SDE++; Wet IB 2001 (EIA); AGVV cumulatieregels",
        "context": {
            "policyWhy": (
                "Verduurzaming van een bedrijfspand bestaat zelden uit één los apparaat: klanten willen tegelijk van het gas af via een warmtenet of "
                "warmtepomp, het dak volleggen met zonnepanelen en het pand isoleren. De Nederlandse subsidie-architectuur trekt echter harde schotten tussen "
                "ISDE, EIA, SDE++ en SCE. Wie die architectuur beheerst, haalt het maximale legale stapelvoordeel zonder dubbele-steun-afwijzingen."
            ),
            "clientSignals": [
                "\"Ons bedrijfspand wordt aangesloten op een nieuw lokaal warmtenet — pakken we net als woningen € 3.775 ISDE?\" -> NEE! Warmtenet-ISDE is uitsluitend voor eigenaar-bewoners (VvE -> SVVE; maatschappelijk -> DUMAVA).",
                "\"We leggen 120 zonnepanelen (52 kWp) op ons kantoor met een 3x63 A aansluiting via ISDE.\" -> Twee correcties: geen ISDE voor zon-PV! Wel EIA code 251102 (>15 kWp op <=3x80 A) + KIA!",
                "\"Onze fabriekshal heeft een grootverbruikersaansluiting (3x250 A) en krijgt 600 kWp zonnepanelen.\" -> Geen ISDE en geen EIA code 251102 (eist <=3x80 A)! Richt je op SDE++ (najaarsopenstelling).",
                "\"Per 1 januari 2027 stopt de salderingsregeling, hoe verandert dat ons advies voor PV + warmtepomp?\" -> Maximaal zelfverbruik (warmtepomp, zonneboiler, batterij) vervangt teruglevering!",
                "\"We plaatsen én een warmtepomp én dakisolatie én 45 kWp zonnepanelen op onze werkplaats.\" -> Droomcombinatie: warmtepomp in ISDE Zakelijk, isolatie + zon-PV in EIA (gescheiden factuurregels!).",
                "\"We combineren een kleine windturbine (ISDE) met zonnepanelen (SDE++) op dezelfde kleinverbruikaansluiting?\" -> Check aansluitwaarde! SDE++ eist grootverbruik (>3x80 A), ISDE wind eist kleinverbruik (<=3x80 A)!"
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Perfecte Multi-Regeling Stacking",
                    "title": "Logistiek centrum (25,8% Vpb) combineert ISDE-warmtepomp, EIA-isolatie/LED en SDE++ PV",
                    "sector": "Industrie & Logistiek (Grootverbruik 3x250 A)",
                    "investment": "€ 380.000 totaal: 35 kW kantoorwarmtepomp (€ 42k) + dakisolatie & LED-hal (€ 118k) + 280 kWp zon-PV (€ 220k)",
                    "calculation": "Warmtepomp (ISDE vooraf): € 9.100 cash. Dakisolatie + LED (EIA <3 mnd): 40% x € 118.000 x 25,8% = € 12.178 netto. Zon-PV 280 kWp (>3x80 A): SDE++ exploitatiesteun (~15 jaar). Nul overlap op hetzelfde bedrijfsmiddel!",
                    "outcome": "Ruim € 21.278 direct investerings-/belastingvoordeel plus 15 jaar SDE++-opbrengstgarantie door schone opknip."
                },
                {
                    "label": "Casus B · Kleinzakelijk Routing (<= 3x80 A)",
                    "title": "Bloemengroothandel (3x63 A) wil 'ISDE' voor 80 kWp zon-PV, spouwisolatie én zonneboiler",
                    "sector": "Agrarisch & Handel (Kleinverbruik 3x63 A)",
                    "investment": "€ 95.000: zonneboiler 4,8 m² (€ 6.500) + dak-/gevelisolatie (€ 28.500) + 80 kWp PV (€ 60.000)",
                    "calculation": "ISDE alleen voor zonneboiler (€ 2.040). Isolatie (Energielijst) + 80 kWp PV (code 251102: >15 kWp & <=3x80 A) gaan naar EIA: 40% x € 88.500 = € 35.400 aftrek (~€ 9.133 bij 25,8% Vpb) + KIA!",
                    "outcome": "Volledige ontzorging door verkeerde ISDE-verwachting om te buigen naar legaal ISDE + EIA + KIA-pakket."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Valkuil",
                    "title": "Aannemen dat zakelijke aansluiting op een warmtenet of zon-PV in ISDE past",
                    "risk": "Particuliere kennis wordt klakkeloos geprojecteerd op bedrijven: een warmtenet levert bedrijven € 0 op in ISDE en PV is in geheel ISDE uitgesloten.",
                    "recovery": "Check bij warmtenet direct de rechtspersoon (VvE -> SVVE, maatschappelijk -> DUMAVA, commercieel -> lokale/EIA-regeling) en routeer zakelijk PV direct naar EIA 251102 of SDE++."
                },
                {
                    "rank": "#2 Valkuil",
                    "title": "Aansluiting (<= 3x80 A vs. > 3x80 A) verkeerd matchen met EIA 251102 en SDE++",
                    "risk": "Zonnepanelen op een grootverbruikersaansluiting proberen te melden onder EIA code 251102 leidt tot afwijzing (max. 3x80 A!), en <3x80 A indienen voor SDE++ wordt eveneens geweigerd.",
                    "recovery": "Check altijd het EAN-nummer / energiefactuur op exacte doorlaatwaarde: >15 kWp tot 100 kWp & <=3x80 A -> EIA 251102; >=15 kWp & >3x80 A -> SDE++."
                },
                {
                    "rank": "#3 Valkuil",
                    "title": "Eén verzamelcontract tekenen en daardoor EIA én ISDE op het hele gebouw verwarren",
                    "risk": "Als warmtepomp, isolatie en zonnepanelen in één ongesplitste turnkey-aannemingsovereenkomst zitten, ontstaat verwarring over kostenbasis en vooraf-tekenen.",
                    "recovery": "Splits de offertes en facturen per bedrijfsmiddel: afzonderlijke ongetekende offerte voor ISDE-warmtepomp (eerst indienen!), aparte contractregels voor EIA-isolatie/PV."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 · Netaansluiting & Maatregel-Split",
                    "detail": "Noteer hoofdaansluiting (<= 3x80 A kleinverbruik vs. > 3x80 A grootverbruik) en deel het project op in warmte, schil (isolatie) en elektra (PV/wind)."
                },
                {
                    "step": "Stap 2 · Route per Component Bepalen",
                    "detail": "Warmtepomp/zonneboiler -> ISDE (of EIA); Klein-wind -> ISDE; Zakelijk warmtenet -> geen ISDE (SVVE/DUMAVA); Isolatie -> EIA; PV -> EIA 251102 of SDE++."
                },
                {
                    "step": "Stap 3 · Volgorde & Samenloop Toetsen",
                    "detail": "Verifieer dat géén enkel bedrijfsmiddel dubbel wordt gesubsidieerd (EIA vs ISDE vs SDE++ vs SCE) en let op ISDE-vooraf-volgorde."
                },
                {
                    "step": "Stap 4 · Gescheiden Facturering Borgstellen",
                    "detail": "Laat leveranciers aparte offertes en factuurspecificaties opstellen per subsidie-entiteit (ISDE vs. EIA vs. SDE++)."
                }
            ],
            "nlBestPractice": (
                "Teken bij integrale bedrijfspandverduurzaming altijd een 'Subsidie-Architectuurkaart' met vier losse bakjes (Warmte = ISDE, Schil/Techniek = EIA, "
                "Zon-PV klein = EIA 251102, Zon-PV groot = SDE++). Zorg voor gescheiden offerte- en factuurregels en wijs op het einde van de salderingsregeling per 1-1-2027."
            ),
            "stackingLinks": [
                {"label": "EIA Zon-PV & PVT: code 251102 (>15 kWp, <=3x80 A) & 2027 saldering", "relation": "Alternatief", "targetModuleId": 21},
                {"label": "Zonneboilers & PVT onder ISDE Zakelijk", "relation": "Vervolgstap", "targetModuleId": 121},
                {"label": "ISDE Zakelijk vs. EIA exact rekenmodel", "relation": "Alternatief", "targetModuleId": 123}
            ]
        },
        "scenes": [
            {
                "title": "1. Warmtenet in ISDE: Particulier Wel, Zakelijk Niet!",
                "durationSec": 75,
                "citation": "RVO.nl/isde/woningeigenaren vs. RVO.nl/isde/zakelijke-gebruikers",
                "spokenText": (
                    "Laten we meteen twee hardnekkige misverstanden uit de wereld helpen. Ten eerste: de aansluiting op een warmtenet. Woningeigenaren krijgen "
                    "daarvoor in 2026 drieduizend zevenhonderdvijfenzeventig euro ISDE-subsidie. Maar zakelijke gebruikers kunnen voor een warmtenetaansluiting "
                    "géén ISDE aanvragen! Moet een VvE aan het warmtenet? Dan schakel je naar de SVVE. Is het een school of zorggebouw? Dan kijk je "
                    "naar DUMAVA. En voor commerciële bedrijven onderzoek je lokale gemeentelijke warmtesubsidies of specifieke EIA-warmtenetcodes."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Warmtenetaansluiting: Wie Mag Waar Aanvragen?",
                    "subheading": "Zakelijke ISDE sluit warmtenetaansluitingen volledig uit",
                    "items": [
                        {"label": "Eigenaar-bewoner (Woning)", "value": "ISDE: € 3.775 (2026)", "note": "Geldt uitsluitend voor eigen hoofdwoning (achteraf via DigiD)", "tone": "success"},
                        {"label": "Bedrijfspand (BV / MKB)", "value": "GEEN ISDE", "note": "Uitgesloten in ISDE Zakelijk -> check EIA / gemeentelijk warmtenetfonds", "tone": "error"},
                        {"label": "VvE / Wooncoöperatie", "value": "SVVE (€ 3.375/woning)", "note": "Centrale aansluiting op warmtenet via VvE-regeling SVVE", "tone": "primary"},
                        {"label": "Maatschappelijk Vastgoed", "value": "DUMAVA (20–40%)", "note": "Scholen, zorg, sport & culturele ANBI's via jaarlijks DUMAVA-loket", "tone": "primary"}
                    ],
                    "callout": "Ook zakelijke isolatie en elektrische kookvoorzieningen vallen buiten de zakelijke ISDE!"
                }
            },
            {
                "title": "2. Zakelijke Zonnepanelen (PV): Kleinzakelijk (EIA) vs. Grootzakelijk (SDE++)",
                "durationSec": 85,
                "citation": "Brochure EIA 2026 (code 251102) & RVO SDE++ 2026",
                "spokenText": (
                    "Het tweede grote misverstand: zonnepanelen, afgekort zon-PV. Die vallen nooit onder de ISDE — niet particulier en niet zakelijk. "
                    "Voor zakelijke zon-PV bepaalt één getal op de meter de subsidieroute: drie maal tachtig ampère! Zit een bedrijf op een kleinverbruikersaansluiting "
                    "tot en met drie maal tachtig ampère en plaatst het meer dan vijftien kilowattpiek — en niet op landbouw- of natuurgrond — dan past "
                    "EIA code vijfentwintig elf nul twee, plus KIA! Heeft het pand een grootverbruikersaansluiting boven drie maal tachtig ampère? Dan is het SDE++-terrein."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Route Zakelijke Zonnepanelen 2026 (0% ISDE!)",
                    "subheading": "De hoofdzekering (<=3x80 A vs. >3x80 A) bepaalt EIA vs. SDE++ vs. SCE",
                    "items": [
                        {"label": "Kleinzakelijk (<=3x80 A)", "value": "EIA 251102 + KIA", "note": "Piekvermogen >15 kWp (tot 100 kWp); verboden op landbouw-/natuurgrond!", "tone": "success"},
                        {"label": "Grootzakelijk (>3x80 A)", "value": "SDE++ (Tender)", "note": ">=15 kWp grootverbruik; exploitatiesteun 15 jr (najaarsfases oct/nov)", "tone": "primary"},
                        {"label": "Coöperatie / VvE Collectief", "value": "SCE-regeling", "note": "Subsidieregeling Coöperatieve Energieopwekking (niet + EIA!)", "tone": "primary"},
                        {"label": "Einde Salderen (1-1-2027)", "value": "Zelfverbruik = Koning", "note": "Saldering stopt per 2027 -> PV combineren met ISDE-warmtepomp loont enorm!", "tone": "warning"}
                    ],
                    "callout": "Let op: EIA en SDE++ of SCE mogen nooit op dezelfde PV-installatie worden gestapeld!"
                }
            },
            {
                "title": "3. Slim Stapelen op Eén Pand: Wat Mag Wel & Niet?",
                "durationSec": 80,
                "citation": "RVO ISDE Samenloop & Brochure EIA 2026",
                "spokenText": (
                    "Wanneer mag je regelingen dan wél combineren in één verduurzamingstraject? De hoofdregel is kristalhelder: nooit op hetzelfde bedrijfsmiddel, "
                    "maar wél tussen verschillende bedrijfsmiddelen op hetzelfde pand! Zo mag je op één bedrijfshal gerust ISDE aanvragen voor de warmtepomp "
                    "én een zonneboiler, terwijl je voor datzelfde pand binnen drie maanden na bestelling de EIA aanvraagt voor dakisolatie, LED-verlichting "
                    "én de kleinzakelijke zonnepanelen. Zolang iedere installatie zijn eigen factuurregel en eigen loket krijgt, is stapelen 100% legaal."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Samenloop-Matrix op Bedrijfspandniveau",
                    "subheading": "Scheid bedrijfsmiddelen scherp op offerte en factuur",
                    "items": [
                        {"label": "ISDE WP + ISDE Zonneboiler", "value": "TOEGESTAAN", "note": "Zelfs samen met ISDE kleine windturbine in één pand of één aanvraag", "tone": "success"},
                        {"label": "ISDE WP + EIA Isolatie / PV", "value": "TOEGESTAAN", "note": "Verschillende bedrijfsmiddelen -> ISDE op WP, EIA op isolatie/LED/PV", "tone": "success"},
                        {"label": "ISDE + EIA op zelfde WP", "value": "VERBODEN", "note": "Dubbele rijkssteun op één apparaat is wettelijk uitgesloten", "tone": "error"},
                        {"label": "ISDE + DUMAVA / MIA / SDE++", "value": "VERBODEN", "note": "Geen cumulatie van meerdere Rijkssubsidies op hetzelfde investeringsobject", "tone": "error"}
                    ],
                    "callout": "Eind 2026 extra slim: PV (EIA/SDE++) levert straks na einde saldering goedkope stroom voor je ISDE-warmtepomp!"
                }
            },
            {
                "title": "4. De Verbinding met Thuis- en Bedrijfsbatterijen (2026–2027)",
                "durationSec": 75,
                "citation": "Energielijst 2026 & Einde Salderingsregeling 2027",
                "spokenText": (
                    "Nu de salderingsregeling per één januari 2027 volledig verdwijnt, vragen veel mkb-klanten naar een accu of batterij bij hun "
                    "zonnepanelen en warmtepomp. Ook hier is het antwoord voor ISDE simpel: batterijopslag valt buiten ISDE! Maar let op hoe de regelingen "
                    "toch samenwerken: onder EIA code 251102 voor kleinzakelijke zon-PV kan een gekoppelde accu voor opslag van zonnestroom onder voorwaarden "
                    "meelopen, of check aparte stationaire opslagcodes op de Energielijst 2026. De warmtepomp pak je dan apart via ISDE."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Synergie-Blauwdruk vanaf 2027 (Zonder Saldering)",
                    "subheading": "Combineer opwek (EIA/SDE++), thermische buffer (ISDE) en sturing",
                    "items": [
                        {"label": "1. Warmteopwek (ISDE)", "value": "Warmtepomp + Boilervat", "note": "Zet overdag goedkope zonnestroom om in warm water / thermische buffer", "tone": "success"},
                        {"label": "2. Stroomopwek (EIA/SDE++)", "value": "Zon-PV (>15 kWp)", "note": "EIA 251102 (<=3x80 A) of SDE++ (>3x80 A) + eventueel lokale opslag", "tone": "primary"},
                        {"label": "3. Batterij in ISDE?", "value": "€ 0 (Uitgesloten)", "note": "Losse batterijen vallen buiten ISDE; wel checken onder EIA / lokale regeling", "tone": "warning"},
                        {"label": "4. Slimme aansturing", "value": "+ € 200 bonus in 2027", "note": "In 2027 geeft ISDE bonus voor slimme communicatie (EEBus/S2/Matter)", "tone": "neutral"}
                    ],
                    "callout": "Na afschaffing van salderen (2027) is een ISDE-warmtepomp met buffervat de goedkoopste 'thermische batterij'!"
                }
            },
            {
                "title": "5. Top-3 Valkuilen bij Combinatietrajecten",
                "durationSec": 75,
                "citation": "RVO Handhaving & AGVV Cumulatie",
                "spokenText": (
                    "Waar struikelen adviseurs in grotere combinatietrajecten? Ten eerste: één turnkey-offerte laten tekenen voor zowel zonnepanelen, "
                    "isolatie als de warmtepomp. Zodra de handtekening erop staat is EIA voor de panelen nog te redden, maar is ISDE voor de warmtepomp dood! "
                    "Ten tweede: proberen de investeringskosten van een warmtepomp kunstmatig in twee stukken te knippen om een deel in ISDE en de leidingen "
                    "in EIA te stoppen — dat verbiedt RVO streng. Ten derde: de >15 kWp ondergrens van EIA code 251102 over het hoofd zien."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "3 Valkuilen bij Combineren van Subsidies",
                    "subheading": "Voorkom kruisbesmetting tussen ISDE-, EIA- en SDE++-dossiers",
                    "items": [
                        {"label": "1. Eén Turnkey-Contract", "value": "ISDE voortijdig dood", "note": "Tekenen voor totaalproject (PV + isolatie + WP) vernietigt vooraf-eis ISDE!", "tone": "error"},
                        {"label": "2. Kunstmatig Splitsen", "value": "WP in ISDE, leiding in EIA", "note": "Onlosmakelijk bijbehorend leidingwerk van 1 machine mag niet dubbel worden opgeknipt", "tone": "error"},
                        {"label": "3. Klein PV <= 15 kWp", "value": "Geen EIA & Geen ISDE", "note": "Zonnepanelen <= 15 kWp zakelijk krijgen alleen KIA (en evt. 0% btw bij woningen)", "tone": "warning"}
                    ],
                    "callout": "Laat de warmtepomp ALTIJD apart offreren én eerst indienen bij Mijn RVO voordat het totaalcontract getekend wordt!"
                }
            },
            {
                "title": "6. Advieschecklist Integrale Verduurzaming",
                "durationSec": 80,
                "citation": "Subvention Integrale Adviesstandaard",
                "spokenText": (
                    "Pas deze vierstappen-checklist toe op elk integraal bedrijfspandproject. Eén: check direct de hoofdaansluiting om PV tussen EIA "
                    "en SDE++ te plaatsen. Twee: knip het project op in losse offertes per bedrijfsmiddel: warmtepomp en zonneboiler apart voor ISDE, "
                    "schil-isolatie en klein-PV apart voor EIA. Drie: zet eerst de zakelijke ISDE-aanvragen in Mijn RVO voordat de klant ook maar één krabbel "
                    "zet. Vier: meld de EIA-componenten strak binnen drie maanden na besteldatum."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappenplan Integrale Bedrijfspand-Stacking",
                    "subheading": "Maximale subsidie zonder verboden samenloop",
                    "items": [
                        {"label": "1. EAN-Check (3x80 A)", "value": "Klein vs. Grootverbruik", "note": "Bepaalt PV-route (EIA 251102 vs SDE++) én mogelijkheid kleine windturbine", "tone": "primary"},
                        {"label": "2. Offertes Opsplitsen", "value": "Los per bedrijfsmiddel", "note": "Warmtepomp/zonneboiler los van isolatie en zonnepanelen laten offreren", "tone": "warning"},
                        {"label": "3. ISDE Eerst (VOORAF)", "value": "Mijn RVO vóór order", "note": "Warmtepomp/zonneboiler/wind eerst aanvragen -> daarna pas opdrachten geven", "tone": "success"},
                        {"label": "4. EIA (<3 mnd) & SDE++", "value": "Achteraf / Tender", "note": "Isolatie, LED en PV (>15 kWp) melden binnen 3 mnd ná opdracht (of SDE++-tender)", "tone": "primary"}
                    ],
                    "callout": "Goed opknippen = ISDE cash op warmte + EIA aftrek op isolatie en kleinzakelijk PV + KIA!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Een commerciële kantoor-B.V. wil haar pand uit 1995 aansluiten op het nieuwe stadswarmtenet én 60 kWp zonnepanelen op een 3x63 A aansluiting plaatsen. Wat vergoedt de ISDE Zakelijk hiervoor in 2026?",
                "options": [
                    "€ 3.775 voor de warmtenetaansluiting en € 140/m² voor de zonnepanelen",
                    "€ 0 in ISDE: zowel zakelijke warmtenetaansluitingen als zonnepanelen zijn uitgesloten van ISDE Zakelijk (check wel EIA code 251102 voor de >15 kWp zonnepanelen!)",
                    "Alleen € 3.775 voor het warmtenet, niets voor zonnepanelen",
                    "Alleen subsidie op de zonnepanelen als ze een meldcode hebben"
                ],
                "correct": 1,
                "explanation": "Warmtenetaansluitingen in ISDE zijn strikt voor woningeigenaren; zonnepanelen (PV) vallen in het geheel niet onder ISDE. Op een 3x63 A aansluiting (>15 kWp) komen de zakelijke zonnepanelen wél in aanmerking voor EIA (code 251102) en KIA.",
                "citation": "RVO ISDE Zakelijke gebruikers & Energielijst 2026 code 251102"
            },
            {
                "question": "Wanneer moet je bij zakelijke zonnepanelen kiezen voor EIA (code 251102) en wanneer voor SDE++?",
                "options": [
                    "EIA is voor installaties op grootverbruikersaansluitingen (>3x80 A) en SDE++ voor kleinverbruik (<=3x80 A)",
                    "EIA code 251102 geldt voor kleinverbruik (<=3x80 A en >15 kWp op dak/niet-landbouwgrond); SDE++ geldt voor grootverbruikersaansluitingen (>3x80 A en >=15 kWp)",
                    "Je kunt altijd zowel EIA als SDE++ stapelen op hetzelfde zonnepanelenproject",
                    "EIA is alleen voor particulieren en SDE++ alleen voor overheden"
                ],
                "correct": 1,
                "explanation": "EIA code 251102 vereist een aansluiting met maximale doorlaatwaarde 3x80 A en >15 kWp vermogen. Voor grotere netaansluitingen (>3x80 A) geldt de SDE++-regeling. Combineren van EIA en SDE++ is verboden.",
                "citation": "Brochure EIA – Energielijst 2026 (code 251102) & RVO SDE++"
            },
            {
                "question": "Welke combinatie binnen één en hetzelfde bedrijfspand (MKB-B.V., bouwjaar 2005) is in 2026 WEL wettelijk toegestaan?",
                "options": [
                    "ISDE aanvragen voor een lucht-waterwarmtepomp én tegelijk EIA melden voor diezelfde warmtepomp",
                    "ISDE aanvragen voor de zonneboiler én binnen 3 maanden na opdracht EIA aanvragen voor dakisolatie en 40 kWp zonnepanelen (op aparte factuurregels)",
                    "ISDE aanvragen voor een kleine windturbine én SCE aanvragen voor dezelfde windturbine",
                    "ISDE en DUMAVA stapelen op dezelfde warmtepomp"
                ],
                "correct": 1,
                "explanation": "Het cumulatieverbod geldt per bedrijfsmiddel. Afzonderlijke investeringen in hetzelfde pand mogen elk hun eigen best passende regeling benutten: bijv. zonneboiler/warmtepomp via ISDE (vooraf) en dakisolatie + zon-PV via EIA.",
                "citation": "RVO ISDE & EIA Samenloopregels"
            },
            {
                "question": "Een bedrijf heeft een totaalofferte ontvangen waarop (1) 20 kW warmtepomp, (2) dakisolatie en (3) 30 kWp zonnepanelen samen staan. De directeur tekent deze ene offerte om korting te pakken, voordat ISDE is aangevraagd. Wat is het gevolg?",
                "options": [
                    "Alleen het aandeel warmtepomp moet even uitgesteld worden, daarna mag ISDE alsnog",
                    "Door de totaalofferte te tekenen is de koopverplichting voor de warmtepomp al aangegaan -> ISDE voor de warmtepomp is 100% verloren! (Alleen EIA-redding binnen 3 mnd rest eventueel)",
                    "Er is geen probleem zolang de facturen straks gesplitst worden",
                    "Zowel EIA als ISDE worden automatisch afgewezen"
                ],
                "correct": 1,
                "explanation": "Een getekende totaalofferte geldt als bindende opdracht voor alle daarin opgenomen maatregelen. Daardoor vervalt het recht op zakelijke ISDE voor de warmtepomp direct, terwijl de EIA-melding (binnen 3 mnd na opdracht) nog wel kan worden benut voor de kwalificerende delen.",
                "citation": "RVO ISDE Stappenplan & AGVV art. 6"
            },
            {
                "question": "Waarom kunnen zonnepanelen op een kleinzakelijk dak (40 kWp) onder EIA code 251102 tóch afgekeurd worden als de ondernemer een boomgaard of weiland gebruikt naast de loods?",
                "options": [
                    "Omdat de EIA geen panelen op agrarische bedrijven toestaat",
                    "Omdat op de Energielijst onder code 251102 zonnepanelen op landbouwgrond of in natuurgebieden zijn uitgesloten",
                    "Omdat 40 kWp boven het maximum van 15 kWp voor EIA ligt",
                    "Omdat agrariërs alleen ISDE mogen aanvragen voor zonnepanelen"
                ],
                "correct": 1,
                "explanation": "Volgens de EIA-voorwaarden voor zonnepanelen (code 251102) komen zonnepanelen op landbouwgrond of in natuurgebieden niet in aanmerking — ze moeten op daken/bebouwing/overige niet-landbouwgrond liggen.",
                "citation": "Brochure EIA – Energielijst 2026 (code 251102)"
            },
            {
                "question": "Wat verandert er per 1 januari 2027 voor Nederlandse eigenaren van kleinzakelijke zonnepanelen die deze combineren met een ISDE-warmtepomp?",
                "options": [
                    "De salderingsregeling verdubbelt voor zakelijke gebruikers",
                    "De salderingsregeling stopt per 1 januari 2027 volledig, waardoor direct zelfverbruik van zonnestroom via een warmtepomp en thermisch buffervat financieel veel belangrijker wordt",
                    "Vanaf 2027 komen losse zonnepanelen onder de ISDE te vallen",
                    "Warmtepompen mogen vanaf 2027 niet meer op zonnestroom draaien"
                ],
                "correct": 1,
                "explanation": "Per 1 januari 2027 eindigt de salderingsregeling volledig. Het direct inzetten van zelfopgewekte zonnestroom voor een warmtepomp (thermische buffer) verhoogt het zelfverbruik en beschermt de businesscase.",
                "citation": "Wetgeving afschaffing salderingsregeling (per 01-01-2027)"
            }
        ],
        "onePager": [
            {"title": "Warmtenet Zakelijk", "body": "GEEN ISDE voor zakelijke warmtenetaansluitingen (€ 3.775 is puur particulier). VvE -> SVVE; Maatschappelijk vastgoed -> DUMAVA."},
            {"title": "Zon-PV (Nooit ISDE)", "body": "Losse zonnepanelen vallen nooit in ISDE. Routing hangt af van de netaansluiting: <= 3x80 A vs. > 3x80 A."},
            {"title": "Kleinzakelijk PV (<=3x80 A)", "body": "> 15 kWp tot 100 kWp op dak (geen landbouw-/natuurgrond) -> EIA code 251102 (40% aftrek) + KIA. <= 15 kWp alleen KIA."},
            {"title": "Grootzakelijk PV (>3x80 A)", "body": ">= 15 kWp op grootverbruikersaansluiting -> SDE++ (15 jaar exploitatiesteun, najaarsopenstelling). Coöperaties/VvE -> SCE."},
            {"title": "Toegestane Combinaties", "body": "ISDE (warmtepomp/zonneboiler/wind) + EIA (bedrijfsisolatie/LED/PV >15 kWp) in één pand is TOEGESTAAN op losse bedrijfsmiddelen."},
            {"title": "Verboden Samenloop", "body": "Nooit ISDE + EIA, ISDE + MIA, ISDE + SDE++ of ISDE + DUMAVA op hetzelfde bedrijfsmiddel. Eén keuze per installatie!"},
            {"title": "Contracten Splitsen", "body": "Nooit één totaalofferte tekenen vóór ISDE-aanvraag! Laat warmtepomp/zonneboiler apart offreren en dien eerst bij Mijn RVO in."},
            {"title": "2027 Saldering-Stop", "body": "Saldering stopt per 1-1-2027: combineer PV (EIA/SDE++) strategisch met ISDE-warmtepomp en boilervat voor maximaal eigen verbruik."}
        ]
    },
    {
        "id": 128,
        "code": "Module 128",
        "scheme": "ISDE",
        "track": "Fiscale Afweging, Portaal & Doelgroepen",
        "level": "Specialist",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Verplichte aanvraag VOORAF (zakelijk!)",
        "title": "ISDE voor Stichtingen, VvE's, Agrariërs & ZZP'ers: Afbakening met SVVE en DUMAVA",
        "durationSec": 485,
        "durationLabel": "8:05",
        "estManualReadMin": 75,
        "teams": ["Alle teams", "Vastgoed", "Wonen", "Agrarisch", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO ISDE Zakelijke gebruikers (Afbakening), SVVE, SVOH & DUMAVA 2026 (Stcrt. 2026, 16962)",
        "legalBasis": "RNES Titel 4.5 (ISDE); Regeling SVVE; Regeling SVOH; Subsidieregeling DUMAVA 2026",
        "context": {
            "policyWhy": (
                "RVO verdeelt gebouwgebonden klimaatsubsidies bewust over gespecialiseerde loketten per type eigenaar: ISDE Zakelijk voor ondernemers en losse "
                "installaties, SVVE voor verenigingen van eigenaars, SVOH voor verhuurders van huurwoningen en DUMAVA (€ 405 mln in 2026) voor maatschappelijk "
                "vastgoed. Wie bij het verkeerde loket aanklopt verliest tijd, budget of een hogere integrale subsidie (zoals DUMAVA's 30–40%)."
            ),
            "clientSignals": [
                "\"Onze VvE van 30 appartementen wil ISDE aanvragen voor een collectieve warmtepomp en zonneboiler.\" -> STOP: VvE's moeten voor warmtepomp, zonneboiler, isolatie en warmtenet naar SVVE (alleen wind = ISDE!).",
                "\"Wij zijn een schoolbestuur of amateursportvereniging en willen ons clubgebouw isoleren én een warmtepomp.\" -> Check DUMAVA (20–40% op integraal pakket incl. isolatie)! Alleen voor losse WP buiten het DUMAVA-tijdvak past ISDE.",
                "\"Ik verhuur vijf bestaande appartementen als particuliere of zakelijke belegger en wil ISDE op warmtepompen.\" -> Sinds 2025 naar SVOH (t/m 2029), niet naar ISDE (behalve woningcorporaties / niet-woningen!).",
                "\"Als ZZP-fotograaf werk ik op zolder in mijn eigen koopwoning en zet ik een warmtepomp neer.\" -> Hoofdverblijf privé = ISDE Woningeigenaar (achteraf via DigiD)! Apart bedrijfsgebouw op de zaak = ISDE Zakelijk (VOORAF via eH)!",
                "\"Een agrarische VOF plaatst een warmtepomp in de melkstal én één in de bedrijfswoning op hetzelfde erf.\" -> Splits scherp: melkstal = ISDE Zakelijk (VOORAF, eH), privé-bedrijfswoning (hoofdverblijf) = Woningeigenaar!",
                "\"Onze culturele ANBI-stichting wil de warmtepomp eerst via DUMAVA én daarna ook in ISDE opvoeren.\" -> Verboden! Kies één rijksregeling per maatregel."
            ],
            "practiceCases": [
                {
                    "label": "Casus A · VvE-Splitsing (SVVE vs. ISDE)",
                    "title": "Appartementen-VvE (24 woningen) met collectieve warmtepomp én kleine windturbine",
                    "sector": "Wonen / VvE (Woonvereniging)",
                    "investment": "€ 115.000: collectieve bodemwarmtepomp (€ 72k) + dakisolatie (€ 18k) + kleine windturbine 60 m² op terrein (€ 25k)",
                    "calculation": "Warmtepomp & dakisolatie -> verplicht via SVVE (vóór uitvoering aanvragen!). Kleine windturbine (60 m² x € 140 = € 8.400) -> valt onder ISDE Zakelijk (omgevingsvergunning aanvragen + ISDE vóór koop!).",
                    "outcome": "Volledig foutloze indiening over twee gescheiden RVO-loketten zonder afwijzing op doelgroep-uitsluiting."
                },
                {
                    "label": "Casus B · Sportvereniging (DUMAVA vs. ISDE)",
                    "title": "Amateursportvereniging vervangt in nov 2026 acuut de defecte cv-ketel door 28 kW warmtepomp",
                    "sector": "Maatschappelijk Vastgoed / Vereniging (0% Vpb)",
                    "investment": "€ 38.000 voor 28 kW A+++ lucht-waterwarmtepomp (DUMAVA-loket 2026 sloot 16 oktober 2026!)",
                    "calculation": "DUMAVA 2026 is gesloten tot juni 2027 (én vereist vooraf energieadvies). ISDE Zakelijk is in nov 2026 wél open: € 1.025 + (28 x € 225) + € 200 = € 7.525 cash (19,8%) met directe realisatie!",
                    "outcome": "€ 7.525 cash via ISDE zonder 8 maanden te moeten wachten op DUMAVA 2027 (bij nieuw integraal plan in 2027 wel DUMAVA kiezen!)."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Valkuil",
                    "title": "VvE-warmtepomp of zonneboiler indienen bij ISDE in plaats van SVVE",
                    "risk": "VvE's, woonverenigingen en wooncoöperaties zijn bij ISDE wettelijk uitgesloten voor warmtepompen, zonneboilers en warmtenetten. De aanvraag wordt afgewezen terwijl de uitvoering vaak al gestart is.",
                    "recovery": "Routeer VvE's altijd direct naar SVVE (ook vooraf aanvragen vóór uitvoering!), met als enige uitzondering de kleinschalige windturbine (wél ISDE!)."
                },
                {
                    "rank": "#2 Valkuil",
                    "title": "Maatschappelijk vastgoed in ISDE stoppen terwijl DUMAVA 30–40% integraal biedt",
                    "risk": "Een school of zorginstelling alleen € 6.000 ISDE laten pakken op een warmtepomp terwijl een integraal DUMAVA-traject (incl. isolatie & advies) 30–40% oplevert (€ 50.000+), kost de klant tienduizenden euro's.",
                    "recovery": "Leg bij elk maatschappelijk pand (onderwijs, zorg/SBI, cultuur-ANBI, sport, religie, niet-woonhuis monument) eerst de DUMAVA-optie (20–40%, min. € 2.500 subsidie) naast ISDE."
                },
                {
                    "rank": "#3 Valkuil",
                    "title": "ZZP-werkruimte en agrarische bedrijfswoning door het verkeerde loket (DigiD vs. eH) sturen",
                    "risk": "Als een ZZP'er zijn losse bedrijfsloods (KvK) achteraf via privé-DigiD aanvraagt, wijst RVO af wegens zakelijk gebruik. Andersom verliest een privé-bedrijfswoning onnodig tijd of verkeerde eisen in het zakelijke loket.",
                    "recovery": "Check eigendomsakte, BAG-functie (woonfunctie hoofdverblijf vs. bedrijfsfunctie) en zakelijke balansactivering vóór de keuze tussen DigiD (achteraf) en eH3 (vooraf)."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "Stap 1 · Juridische & Gebouw-Check",
                    "detail": "Stel exact vast: Ondernemer (BV/VOF/ZZP), VvE, Verhuurder woningen, Maatschappelijk vastgoed (SBI/ANBI) of Eigenaar-bewoner privé."
                },
                {
                    "step": "Stap 2 · Loketrouter Toepassen",
                    "detail": "VvE (warmte) -> SVVE | Verhuurwoning -> SVOH | School/Zorg/Sport (integraal) -> DUMAVA | Bedrijf/Stichting losse WP/ZB/Wind -> ISDE Zakelijk."
                },
                {
                    "step": "Stap 3 · Timing & Percentage-Duel",
                    "detail": "Vergelijk bij stichtingen/sportclubs: ISDE (jaarrond, losse techniek) vs. DUMAVA (20–40% juni–okt, incl. isolatie & gemeentelijk stapelen tot 100%)."
                },
                {
                    "step": "Stap 4 · ZZP/Agrariër Balans-Audit",
                    "detail": "Splits privé-hoofdverblijf (Woningeigenaar ISDE achteraf) van zakelijk pand/stal (ISDE Zakelijk VOORAF) en let op VOF-samentelling bij EIA."
                }
            ],
            "nlBestPractice": (
                "Gebruik in het adviesteam de 5-Lokettenbeslisboom (Woningeigenaar vs. ISDE Zakelijk vs. SVVE vs. SVOH vs. DUMAVA): één foutief gekozen loket bij "
                "een VvE, verhuurder of ZZP'er betekent bijna altijd dat de vooraf-deadline bij het juiste loket ongemerkt verstrijkt."
            ),
            "stackingLinks": [
                {"label": "DUMAVA 2026 Basis: 20–40%, SBI/ANBI-doelgroep & 100% lokaal stapelen", "relation": "Alternatief", "targetModuleId": 129},
                {"label": "Keuzehulp: DUMAVA (integraal) vs. ISDE Zakelijk (snel & los)", "relation": "Alternatief", "targetModuleId": 138},
                {"label": "Terug naar basis: doelgroep & mechanisme ISDE Zakelijk", "relation": "Vervolgstap", "targetModuleId": 117}
            ]
        },
        "scenes": [
            {
                "title": "1. De 5 Loketten: Waarom Doelgroep-Afbakening Alles Bepaalt",
                "durationSec": 75,
                "citation": "RVO.nl/isde/zakelijke-gebruikers (Voor wie / Andere regelingen)",
                "spokenText": (
                    "In deze laatste module van de ISDE-leerlijn trekken we de cirkel rond tussen alle aanpalende Nederlandse gebouwregelingen. "
                    "Want 'een zakelijke partij' betekent bij RVO niet automatisch dat je in het ISDE-zakelijke loket moet zijn! VvE's, particuliere en "
                    "zakelijke woningverhuurders, scholen, zorginstellingen, agrariërs en zzp'ers aan huis hebben elk hun eigen afbakening met SVVE, "
                    "SVOH en DUMAVA. Eén misstap bij het kiezen van het juiste loket leidt onherroepelijk tot een formele afwijzing."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "De 5 RVO-Loketten voor Warmte & Gebouwen (2026)",
                    "subheading": "Kies op dag 1 het juiste loket op basis van juridische entiteit & gebouwfunctie",
                    "items": [
                        {"label": "ISDE Zakelijk", "value": "Bedrijf / Non-profit", "note": "WP, zonneboiler & kleine wind (VOORAF eH3; ook woningcorporaties & 2e woning)", "tone": "primary"},
                        {"label": "SVVE (VvE-Loket)", "value": "VvE & Wooncoöperatie", "note": "Verplicht voor warmtepomp, zonneboiler, isolatie & warmtenet (wind = wel ISDE!)", "tone": "warning"},
                        {"label": "SVOH (Verhuurders)", "value": "Huurwoningen (<2029)", "note": "Particuliere & zakelijke verhuurders van bestaande huurwoningen (sinds 2025)", "tone": "neutral"},
                        {"label": "DUMAVA (€ 405 mln)", "value": "20% – 40% Integraal", "note": "Scholen, zorg (SBI), culturele ANBI, sport, religie & niet-woonhuis monumenten", "tone": "success"}
                    ],
                    "callout": "Check altijd eerst: (1) Wie is eigenaar? (2) Woning of utiliteit? (3) Verhuur, VvE of eigen gebruik?"
                }
            },
            {
                "title": "2. Stichtingen, Verenigingen & Maatschappelijk Vastgoed: ISDE vs. DUMAVA",
                "durationSec": 85,
                "citation": "RVO DUMAVA 2026 (Stcrt. 2026, 16962) & RVO ISDE",
                "spokenText": (
                    "Stichtingen, scholen, zorginstellingen en sportverenigingen kunnen voor een warmtepomp of zonneboiler kiezen uit twee loketten: "
                    "ISDE Zakelijk óf DUMAVA. Nooit op hetzelfde apparaat stapelen! Hoe kies je slim? DUMAVA keert twintig tot zelfs veertig procent "
                    "subsidie uit over het hele verduurzamingspakket inclusief isolatie en energieadvies, en mag sinds 2026 met gemeentelijke subsidies "
                    "stapelen tot honderd procent. Maar DUMAVA kent één vast jaartijdvak van juni tot oktober. Buiten dat tijdvak — of voor één snelle "
                    "losse warmtepomp — is het doorlopende ISDE-loket je wendbare alternatief."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Keuzehulp Non-profit: DUMAVA (20–40%) vs. ISDE Zakelijk",
                    "subheading": "Leg timing, isolatiepakket en subsidiepercentage naast elkaar",
                    "items": [
                        {"label": "DUMAVA 2026/2027", "value": "20% / 30% / 40%", "note": "Min. € 2.500 subsidie (verlaagd in 2026!); dekt ook isolatie + advies; jun–okt", "tone": "success"},
                        {"label": "Gemeentelijk Stapelen", "value": "Tot 100% (DUMAVA)", "note": "Sinds 2026 mag DUMAVA met niet-Rijkssubsidies stapelen tot 100% van kosten!", "tone": "primary"},
                        {"label": "ISDE Zakelijk", "value": "Jaarrond open loket", "note": "Snel & zonder verplicht maatwerkadvies; ideaal buiten DUMAVA-openstelling", "tone": "warning"},
                        {"label": "Samenloop", "value": "Strikt alternatief", "note": "Nooit twee Rijkssubsidies (ISDE + DUMAVA) op dezelfde warmtepomp aanvragen", "tone": "error"}
                    ],
                    "callout": "Heeft een buurthuis of school acute ketelpech in november? Dan redt ISDE het project zonder 7 maanden wachten!"
                }
            },
            {
                "title": "3. VvE's (SVVE) & Huurwoningverhuurders (SVOH)",
                "durationSec": 80,
                "citation": "RVO.nl/svve & RVO.nl/svoh & ISDE Afbakening",
                "spokenText": (
                    "Heel scherp blijven bij verenigingen van eigenaars en verhuurders! Een VvE, woonvereniging of wooncoöperatie mag voor collectieve "
                    "warmtepompen, zonneboilers, isolatie en warmtenetten NIET naar de ISDE — die gaan allemaal naar de SVVE. De enige verrassende "
                    "uitzondering op die regel is een kleinschalige windturbine: daarvoor klopt een VvE wél aan bij de ISDE Zakelijk! En verhuurt een "
                    "particuliere of zakelijke belegger bestaande huurwoningen? Dan is vanaf 2025 niet ISDE, maar de SVOH het aangewezen loket."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Afbakening VvE (SVVE) en Verhuurders (SVOH)",
                    "subheading": "Alleen kleine windturbines voor VvE's en niet-woningen blijven in ISDE",
                    "items": [
                        {"label": "VvE: Warmte & Isolatie", "value": "Verplicht SVVE", "note": "Warmtepomp, zonneboiler, warmtenet & isolatie via SVVE (eH2+ / VvE-beheerder)", "tone": "primary"},
                        {"label": "VvE: Kleine Windturbine", "value": "WEL in ISDE Zakelijk", "note": "€ 140/m² rotor uit € 5 mln windbudget, mits kleinverbruik <= 3x80 A", "tone": "success"},
                        {"label": "Verhuurde Woningen", "value": "Verplicht SVOH", "note": "Particuliere (sinds 2025) én zakelijke verhuurders/beleggers -> SVOH (t/m 2029)", "tone": "warning"},
                        {"label": "Verhuurd Bedrijfspand", "value": "WEL ISDE Zakelijk", "note": "Verhuurde winkels, kantoren en bedrijfshallen (niet-woningen) blijven in ISDE!", "tone": "success"}
                    ],
                    "callout": "Let op: eigenaren van vakantiewoningen of een niet-verhuurde 2e woning vallen wél onder ISDE Zakelijk!"
                }
            },
            {
                "title": "4. Agrariërs: Erfwindmolen, Stalwarmte & Bedrijfswoning",
                "durationSec": 80,
                "citation": "RVO ISDE Agrarisch & EIA 2026 Samentelbepaling",
                "spokenText": (
                    "Agrariërs zijn echte grootverbruikers van ISDE Zakelijk: denk aan zonneboilers voor melkstalreiniging, warmtepompen in loodsen en "
                    "stallen, én kleine erfwindturbines uit het vijf miljoen windbudget. Let als adviseur op één klassieke boeren-valkuil: het verschil "
                    "tussen de stal en de agrarische bedrijfswoning! Staat de bedrijfswoning op privénaam als hoofdverblijf van het gezin, dan geldt het "
                    "particuliere loket achteraf met DigiD. Ligt de installatie in een bedrijfsgebouw of VOF-vermogen, dan geldt ISDE Zakelijk altijd vóóraf."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Agrarische Praktijk: Zakelijk Erf vs. Privé-Bedrijfswoning",
                    "subheading": "Splits KvK-bedrijfsgebouwen scherp van de eigen hoofdwoning",
                    "items": [
                        {"label": "Stal / Melklokaal / Loods", "value": "ISDE Zakelijk (VOORAF)", "note": "Warmtepomp, zonneboiler (>10 m²) of erfwindmolen <=15m (€ 140/m²)", "tone": "success"},
                        {"label": "Bedrijfswoning (Hoofdverblijf)", "value": "Particulier (ACHTERAF)", "note": "Eigen koopwoning/hoofdverblijf -> DigiD binnen 24 mnd (ook isolatie!)", "tone": "primary"},
                        {"label": "EIA in VOF / Maatschap", "value": "2026 Samentelbepaling", "note": "Bij keuze voor EIA telt eigen onderneming + VOF samen voor € 153 mln grens", "tone": "warning"}
                    ],
                    "callout": "Agrariër met 3x80 A aansluiting en hoog stroomverbruik? Check altijd óók de € 140/m² erfwindmolen!"
                }
            },
            {
                "title": "5. ZZP'ers: Thuiskantoor vs. Los Bedrijfspand",
                "durationSec": 80,
                "citation": "RVO ISDE Woningeigenaren vs. Zakelijke gebruikers",
                "spokenText": (
                    "Ook bij ZZP'ers en eenmanszaken loopt het onderscheid dwars door het woonhuis heen. Werkt een zelfstandig adviseur vanuit zijn eigen "
                    "koopwoning waar hij ook hoofdbewoner is, zonder apart zakelijk aansluitadres? Dan valt een warmtepomp op die woning gewoon onder "
                    "ISDE Woningeigenaren — mét recht op isolatie én aanvraag achteraf via DigiD! Heeft de ZZP-fysiotherapeut of timmerman echter een "
                    "apart praktijkpand, atelier of werkplaats met eigen KvK-vestiging en zakelijke energiemeter? Dan is het keihard ISDE Zakelijk vóóraf!"
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "3 Doelgroep-Valkuilen (ZZP, VvE & Stichting)",
                    "subheading": "Zorg dat nooit de verkeerde poort (DigiD vs. eH3) wordt geopend",
                    "items": [
                        {"label": "1. ZZP in bedrijfsloods", "value": "Achteraf via DigiD?", "note": "Fout! Een apart bedrijfspand op KvK vereist zakelijke ISDE VOORAF via eH!", "tone": "error"},
                        {"label": "2. VvE zonder SVVE-check", "value": "ISDE warmtepomp", "note": "ISDE wijst warmtepomp van VvE af; doorsturen naar SVVE vóór uitvoering", "tone": "error"},
                        {"label": "3. Stichting mist DUMAVA", "value": "30–40% misgelopen", "note": "Check bij elke maatschappelijke stichting eerst of DUMAVA ruimschoots wint", "tone": "warning"}
                    ],
                    "callout": "Bij twijfel bij een ZZP-woning met aanbouw: vraag vóór bestelling na op wiens naam en functie de WOZ/BAG staat!"
                }
            },
            {
                "title": "6. Meesterschap ISDE Zakelijk: Samenvatting & Vervolg",
                "durationSec": 85,
                "citation": "Subvention Academy Pack 8 Afronding",
                "spokenText": (
                    "Gefeliciteerd met het afronden van alle twaalf modules over ISDE Zakelijk 2026! Je beheerst nu het complete speelveld: van de "
                    "drie zakelijke technieken en het koudemiddelfilter tot grote machines boven zeventig kilowatt, zonneboilers, PVT en het vijf-miljoen "
                    "windbudget. Je voorkomt de fatale handtekening vooraf, redt te late klanten binnen drie maanden via de EIA, maakt het exacte netto "
                    "rekenmodel en leidt stichtingen, VvE's, agrariërs en zzp'ers feilloos naar ISDE, SVVE, SVOH of DUMAVA. Tijd voor de laatste toets!"
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "De Gouden Route-Beslisboom van Pack 8",
                    "subheading": "Altijd in 4 vragen naar de hoogste, foutloze subsidie",
                    "items": [
                        {"label": "1. Wie & Welk Pand?", "value": "ISDE / SVVE / SVOH / DUMAVA", "note": "Check eigenaar, Vpb-plicht, bouwjaar <2019 en maatschappelijke SBI/ANBI", "tone": "primary"},
                        {"label": "2. Welke Techniek?", "value": "WP / ZB / Wind / PV / Schil", "note": "Splits warmte (ISDE), wind (ISDE € 5 mln) en isolatie/PV (EIA/SDE++)", "tone": "success"},
                        {"label": "3. Rekenmodel & Timing", "value": "ISDE netto vs. EIA", "note": "Nooit samen op 1 asset; ISDE zakelijk VOORAF, EIA eventueel <3 mnd nadien", "tone": "warning"},
                        {"label": "4. Portaal & Vaststelling", "value": "eH3 + 24 mnd + 13 wkn", "note": "Ongetekende offerte, erkend installateur, factuur + betaalbewijs + 1 yr bezit", "tone": "primary"}
                    ],
                    "callout": "Ga door naar Pack 9 (DUMAVA, Modules 129–140) om het complete Nederlandse verduurzamingsspel te beheersen!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Een Vereniging van Eigenaars (VvE) van een appartementencomplex uit 1982 wil een collectieve hybride warmtepomp, dakisolatie én een kleine windturbine (60 m² rotor, 3x80 A) op het binnenterrein realiseren. Welke subsidieloketten gelden?",
                "options": [
                    "Alle drie de maatregelen aanvragen via ISDE Zakelijk",
                    "Alle drie de maatregelen aanvragen via SVVE",
                    "Warmtepomp en dakisolatie verplicht via SVVE aanvragen; voor de kleine windturbine kan de VvE wél bij ISDE Zakelijk terecht",
                    "VvE's komen uitsluitend in aanmerking voor DUMAVA"
                ],
                "correct": 2,
                "explanation": "VvE's zijn voor warmtepompen, zonneboilers, isolatie en warmtenetten aangewezen op de SVVE, maar voor kleinschalige windturbines kunnen zij uitdrukkelijk wel ISDE Zakelijk aanvragen.",
                "citation": "RVO.nl/isde/zakelijke-gebruikers & RVO SVVE"
            },
            {
                "question": "Een particuliere verhuurder (niet als verhuurder ingeschreven bij de KvK) en een zakelijke woningbelegger willen in 2026 de warmtepompen in tien bestaande huurwoningen verduurzamen. Welke regeling is hiervoor bestemd?",
                "options": [
                    "ISDE Woningeigenaren via DigiD",
                    "ISDE Zakelijk voor particuliere verhuurders",
                    "De Subsidieregeling Verduurzaming en Onderhoud Huurwoningen (SVOH)",
                    "De Energie-investeringsaftrek voor woningen"
                ],
                "correct": 2,
                "explanation": "Vanaf 2025 kunnen particuliere verhuurders geen ISDE meer aanvragen; zowel particuliere als zakelijke verhuurders van bestaande huurwoningen zijn voor verduurzaming en onderhoud aangewezen op de SVOH.",
                "citation": "RVO.nl/isde/zakelijke-gebruikers & RVO SVOH"
            },
            {
                "question": "Een basisschoolbestuur (stichting zonder Vpb) wil in maart 2026 haar schoolgebouw integraal verduurzamen: dakisolatie, HR++-glas én een 50 kW warmtepomp. Welke regeling levert meestal veel meer op dan alleen ISDE Zakelijk?",
                "options": [
                    "EIA code 211107 via een eigen B.V.",
                    "DUMAVA (20–40% subsidie over het integrale pakket incl. isolatie, jaarlijks loket juni–oktober, en stapelbaar met gemeentelijke subsidies tot 100%)",
                    "SVVE omdat het een schoolstichting is",
                    "SDE++ voor dakisolatie en glas"
                ],
                "correct": 1,
                "explanation": "Scholen, zorginstellingen (met SBI), culturele ANBI's en amateursportclubs kunnen in DUMAVA 20–40% subsidie krijgen over een integraal pakket (incl. isolatie die buiten ISDE valt), én sinds 2026 stapelen met niet-Rijkssubsidies tot 100%. ISDE en DUMAVA mogen niet op dezelfde maatregel.",
                "citation": "RVO DUMAVA 2026 (Stcrt. 2026, 16962)"
            },
            {
                "question": "Wanneer kiest een Vpb-vrijgestelde sportvereniging tóch bewust voor ISDE Zakelijk in plaats van DUMAVA voor een nieuwe warmtepomp?",
                "options": [
                    "Omdat je ISDE én DUMAVA op dezelfde warmtepomp mag stapelen voor 60% subsidie",
                    "Wanneer de ketel in november acuut uitvalt buiten het jaarlijkse DUMAVA-openstellingsvenster (juni–oktober) of voor een kleine losse installatie zonder verplicht maatwerkadvies",
                    "Omdat ISDE bij sportclubs ook de kleedkamer-isolatie vergoedt",
                    "Omdat sportverenigingen wettelijk zijn uitgesloten van DUMAVA"
                ],
                "correct": 1,
                "explanation": "DUMAVA kent een jaarlijkse beperkte openstellingsperiode (in 2026: 1 juni – 16 oktober) en vereist voor integrale projecten voorbereiding (o.a. energieadvies). Het jaarrond geopende ISDE-loket is ideaal als directe cash-oplossing voor een losse warmtepomp buiten DUMAVA-tijdvak.",
                "citation": "RVO DUMAVA 2026 vs. RVO ISDE Zakelijk"
            },
            {
                "question": "Een ZZP-fysiotherapeut bezit een eigen koopwoning (zijn hoofdverblijf) én een apart gekocht praktijkpandje op een bedrijventerrein (op naam van zijn eenmanszaak). Hij plaatst in beide panden een warmtepomp. Welke aanvraagregels gelden?",
                "options": [
                    "Beide panden achteraf via DigiD omdat hij een natuurlijk persoon is",
                    "Beide panden strikt vooraf via eHerkenning omdat hij KvK-ondernemer is",
                    "Zijn eigen koopwoning (hoofdverblijf) valt onder ISDE Woningeigenaren (achteraf via DigiD), maar zijn praktijkpand valt onder ISDE Zakelijk (VOORAF aanvragen vóór tekenen offerte via eHerkenning!)",
                    "Alleen het praktijkpand krijgt subsidie; de eigen woning is uitgesloten"
                ],
                "correct": 2,
                "explanation": "De grens loopt langs het object en gebruik: een koopwoning die als eigen hoofdverblijf dient valt onder ISDE Woningeigenaren (achteraf, DigiD); een zakelijk praktijkpand of bedrijfsgebouw valt onder ISDE Zakelijk (altijd VOORAF via eHerkenning).",
                "citation": "RVO.nl/isde (Woningeigenaren vs. Zakelijke gebruikers)"
            },
            {
                "question": "Een melkveehouderij (VOF) koopt één lucht-waterwarmtepomp voor de melkstal en laat tegelijk de eigenaar-bewoner boerderijwoning (hoofdverblijf op privénaam) voorzien van dakisolatie + warmtepomp. Waarop moet de adviseur letten?",
                "options": [
                    "Alles samen in één zakelijke aanvraag indienen",
                    "Melkstal = ISDE Zakelijk (VOORAF aanvragen vóór koopovereenkomst!); privé-hoofdverblijfboerderij = ISDE Woningeigenaar (achteraf, incl. verdubbeling isolatiesubsidie bij 2+ maatregelen)",
                    "Agrarische stallen mogen nooit ISDE gebruiken",
                    "Voor een boerderijwoning geldt altijd DUMAVA"
                ],
                "correct": 1,
                "explanation": "De zakelijke stal valt onder de vooraf-verplichting van ISDE Zakelijk (en zonder isolatiesubsidie). De privé bewoonde bedrijfswoning (hoofdverblijf) volgt het particuliere ISDE-regime (achteraf via DigiD, waar dakisolatie + warmtepomp binnen 24 mnd bovendien tot verdubbeling van het isolatiebedrag leidt).",
                "citation": "RVO ISDE Woningeigenaren & Zakelijke gebruikers"
            }
        ],
        "onePager": [
            {"title": "5-Loketten Beslisboom", "body": "Eigenaar-bewoner -> ISDE Particulier | Bedrijf/Non-profit -> ISDE Zakelijk | VvE -> SVVE | Verhuurwoning -> SVOH | Maatschappelijk -> DUMAVA."},
            {"title": "Stichtingen & DUMAVA", "body": "Scholen, zorg (SBI), culturele ANBI, sport, religie: DUMAVA geeft 20–40% integraal (jun–okt, stapelen tot 100% lokaal!). Nooit + ISDE op 1 asset."},
            {"title": "Wanneer ISDE bij Non-profit?", "body": "Buiten DUMAVA-tijdvak (okt–mei), snelle losse warmtepomp zonder integraal energieadvies, of onder DUMAVA-ondergrens (€ 2.500 subsidie)."},
            {"title": "VvE-Regel (SVVE vs. ISDE)", "body": "VvE's/wooncoöperaties moeten voor warmtepomp, zonneboiler, isolatie & warmtenet naar SVVE. Alleen kleine windturbine mag in ISDE!"},
            {"title": "Verhuurders -> SVOH", "body": "Particuliere & zakelijke verhuurders van bestaande huurwoningen gaan naar SVOH (t/m 2029). Verhuurde bedrijfspanden blijven wél ISDE Zakelijk."},
            {"title": "Vakantie- & 2e Woning", "body": "Eigenaren van vakantiewoningen of een niet-verhuurde 2e woning vallen onder ISDE Zakelijk -> dus ook VOORAF aanvragen!"},
            {"title": "Agrariër (Stal vs. Woning)", "body": "Stal/loods/erfwindmolen = ISDE Zakelijk VOORAF (eH). Privé-boerderij (hoofdverblijf) = Woningeigenaar achteraf (DigiD + isolatieverdubbeling)."},
            {"title": "ZZP-Scheiding", "body": "Werkruimte in eigen koopwoning = Particulier achteraf. Los bedrijfspand/praktijk/atelier op KvK = ISDE Zakelijk VOORAF vóór tekenen!"}
        ]
    }
])

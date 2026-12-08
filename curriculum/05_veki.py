"""Curriculum Pack 5: VEKI (Modules 67–80) voor Subvention Academy (2026)."""

MODULES = []

MODULES.extend([
    {
        "id": 67,
        "code": "Module 67",
        "scheme": "VEKI",
        "track": "VEKI Kader, Doelgroep & Thema's",
        "level": "Basis",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst (VOORAF)",
        "title": "VEKI 2026 Basis: Openstelling (7 mei 2026 – 28 jan 2027), €123,2 mln & Volgorde van Binnenkomst",
        "durationSec": 420,
        "durationLabel": "7:00",
        "estManualReadMin": 50,
        "teams": ["Alle teams", "Industrie", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Staatscourant 2026, 15135 (24-04-2026); RVO Handleiding VEKI (april 2026), hoofdstuk 1, 3 en 4",
        "legalBasis": "RNES Titel 4.6 (art. 4.6.1–4.6.10) & ROES 2026 (Stcrt. 2026, 15135); Kaderbesluit nationale EZK- en LNV-subsidies",
        "context": {
            "policyWhy": (
                "De Versnelde Klimaatinvesteringen Industrie (VEKI) overbrugt het financiële gat bij industriële "
                "verduurzamingsprojecten die technisch al bewezen zijn, maar door hoge investeringslasten een "
                "terugverdientijd langer dan vijf jaar kennen. Zo versnelt het Rijk directe CO₂-reductie in "
                "Nederland richting de klimaatdoelstelling van 55% reductie in 2030."
            ),
            "clientSignals": [
                '"We willen pas in december aanvragen, het loket staat toch open tot eind januari?" → Waarschuw direct: VEKI werkt op volgorde van binnenkomst én het budget van €123,2 mln raakt vroegtijdig overtekend.',
                '"Onze offerte komt volgende week, dus we dienen vast een leeg formulier in om plek te reserveren." → Niet doen! De volgordeplek bij RVO gaat pas in op de dag dat de aanvraag volledig is.',
                '"Het budget is overtekend volgens RVO, dus indienen heeft geen zin meer." → Fout: aanvragen blijft mogelijk tot 28 januari 2027 omdat afgewezen dossiers budget laten vrijvallen voor wachtrijprojecten.',
                '"We hebben een kleine besparing van €20.000 subsidie op het oog." → Check de ondergrens: minimaal €30.000 subsidie voor MKB en €125.000 voor grootbedrijf.',
                '"De nieuwe machine levert in 2031 pas CO₂-winst op na verhuizing." → Kritieke eis: het project moet aantoonbaar leiden tot absolute CO₂-reductie in Nederland in 2030.',
                '"We willen een aanvraag doen van €45 miljoen voor onze nieuwe fabriek." → Toets het projectplafond: maximaal €30 miljoen per project en altijd maximaal €80 per ton vermeden CO₂ over 15 jaar.',
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Tijdige volledige indiening (Middelgroot voedingsbedrijf)",
                    "title": "Warmteterugwinning op droogproces bij zuivelfabriek (vooraan in de rij)",
                    "sector": "Industrie (Middelgroot bedrijf, SBI 10.51)",
                    "investment": "€1.400.000 meerkosten; TVT zonder subsidie 6,8 jaar; reductie 1.150 ton CO₂/jaar",
                    "calculation": "Thema Energie-efficiëntie: 30% basis + 10% MKB-opslag = 40% × €1,4 mln = €560.000; CO₂-toets 15 jaar: 17.250 ton × €80 = €1.380.000 (plafond niet geraakt)",
                    "outcome": "€560.000 directe cash-subsidie binnen 8 weken beschikt dankzij foutloos dossier op 18 mei 2026.",
                },
                {
                    "label": "Casus B — Onvolledige indiening op overtekend budget (Metaalgieterij)",
                    "title": "Inductieovens met vertraagde bijlage-upload (plaatsverlies in wachtrij)",
                    "sector": "Industrie (Grootbedrijf, SBI 24.51)",
                    "investment": "€4.200.000 meerkosten; TVT 7,4 jaar; gevraagde subsidie 40% = €1.680.000",
                    "calculation": "Aanvraag ingediend zonder getekende Verklaring geen EML en zonder groepsjaarrekening; 19 dagen later aangevuld",
                    "outcome": "RVO schuift indieningsdatum 19 dagen op; intussen is €123,2 mln uitgeput en eindigt project op wachtlijst voor herallocatie.",
                },
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Denken dat de aanvraagdatum van een onvolledig dossier telt",
                    "risk": "Bij VEKI bepaalt pas het moment van volledige ontvangst (inclusief alle 5 RVO-modellen en jaarrekeningen) de plek in de rij; één ontbrekend pdf'je kost weken vertraging en mogelijk het hele budget.",
                    "recovery": "Draai 10 dagen vóór indiening een formele completeness-audit met secretariaat en financieel controller voordat u in Mijn RVO op verzenden klikt.",
                },
                {
                    "rank": "#2",
                    "title": "Verkeerd inschatten van het €80/ton CO₂-plafond",
                    "risk": "Projecten met hoge investeringskosten en relatief beperkte CO₂-besparing overschrijden €80/ton over 15 jaar (of kortere levensduur) en worden onverwacht fors gekort op het subsidiebedrag.",
                    "recovery": "Bereken al bij de quickscan de 15-jaars CO₂-reductie gedeeld door de gevraagde subsidie; pas eventueel de scope of regelingkeuze aan voordat u indient.",
                },
                {
                    "rank": "#3",
                    "title": "Projectidee niet tijdig voorleggen bij twijfel over overtekening of scope",
                    "risk": "Zonder voorafgaande RVO-toets loopt u het risico op afwijzing na 8 tot 16 weken beoordeling, terwijl in de tussentijd alternatieve regelingen of 2026-budgetten sluiten.",
                    "recovery": "Gebruik bij complexe of grensgevallen het vrijblijvende RVO-projectideeformulier én bereid parallel een back-uproute (EIA of volgende VEKI-ronde) voor.",
                },
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Openstellings- & drempelcheck",
                    "detail": "Toets direct de datum (7 mei 2026 09:00 – 28 jan 2027 17:00), het subsidieminimum (€30k MKB / €125k groot) en het projectmaximum (€30 mln).",
                },
                {
                    "step": "2. Budgetstatus & wachtrijstrategie bepalen",
                    "detail": "Controleer de actuele RVO-budgetstand (€123,2 mln in 2026) en adviseer bij overtekening over kansen via uitval van afgewezen aanvragen of 2027-budget (€77 mln indicatief).",
                },
                {
                    "step": "3. Dubbele harde grens doorrekenen",
                    "detail": "Verifieer in een vroege quickscan zowel TVT > 5 jaar zonder subsidie als de kosteneffectiviteitsgrens van maximaal €80 per ton vermeden CO₂ over 15 jaar.",
                },
                {
                    "step": "4. First-Time-Right indieningskalender blokkeren",
                    "detail": "Plan de volledige verzameling van offertes, jaarrekeningen en alle vijf verplichte RVO-modellen vóór de streefdatum, en leg een bestelstop op tot ná ontvangstbevestiging.",
                },
            ],
            "nlBestPractice": (
                "Behandel elke VEKI-aanvraag als een beursemissie op datum: dien uitsluitend een 100% compleet en "
                "intern geauditeerd dossier in via eHerkenning (niveau 3), en houd via RVO-updates zicht op "
                "vrijvallend budget als het loket tussentijds overtekend raakt."
            ),
            "stackingLinks": [
                {
                    "label": "Toets direct of uw klant onder SBI C, D of E valt en recht heeft op +10%/+20% MKB-opslag",
                    "relation": "Vervolgstap",
                    "targetModuleId": 68,
                },
                {
                    "label": "Bekijk de 5 verplichte RVO-modellen voor een foutloze indiening",
                    "relation": "Vervolgstap",
                    "targetModuleId": 75,
                },
                {
                    "label": "Is de techniek nog niet marktrijp (pilot/demo)? Vergelijk VEKI met DEI+",
                    "relation": "Alternatief",
                    "targetModuleId": 91,
                },
            ],
        },
        "scenes": [
            {
                "title": "1. Openstelling 2026 & Budget €123,2 mln",
                "durationSec": 70,
                "citation": "Staatscourant 2026, 15135 (24-04-2026); RVO.nl/veki",
                "spokenText": (
                    "Welkom bij de basismodule over de VEKI 2026, voluit Versnelde Klimaatinvesteringen Industrie. "
                    "Voor deze openstellingsronde heeft het ministerie van Klimaat en Groene Groei via Staatscourant "
                    "2026 nummer 15135 een totaalbudget van honderddrieëntwintig komma twee miljoen euro vastgesteld. "
                    "Ondernemers kunnen aanvragen indienen van donderdag zeven mei 2026 om negen uur tot en met "
                    "donderdag achtentwintig januari 2027 om vijf uur. Daarmee is VEKI een van de krachtigste "
                    "directe cash-investeringssubsidies voor bewezen CO₂-reductie in de Nederlandse industrie."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "VEKI 2026 in één oogopslag",
                    "subheading": "Stcrt. 2026, 15135 — Regeling nationale EZ-, LVVN- en KGG-subsidies (Titel 4.6)",
                    "items": [
                        {"label": "Openstelling", "value": "7 mei '26 – 28 jan '27", "note": "09:00 start tot 17:00 sluiting", "tone": "primary"},
                        {"label": "Subsidieplafond 2026", "value": "€123,2 mln", "note": "Indicatief €77 mln voor 2027", "tone": "success"},
                        {"label": "Verdeling", "value": "Volgorde binnenkomst", "note": "Datum volledige aanvraag telt", "tone": "warning"},
                        {"label": "Max. per project", "value": "€30 miljoen", "note": "€25M/€11M voor infra-specifiek", "tone": "neutral"},
                    ],
                    "callout": "Direct cash op capex-meerkosten — geen lening en geen jaarlijkse tender-ranking.",
                },
            },
            {
                "title": "2. Volgorde van binnenkomst & Overtekening",
                "durationSec": 70,
                "citation": "Handleiding VEKI (april 2026), §3.2 en §5",
                "spokenText": (
                    "Anders dan bij tenders zoals DEI+ of SDE++ werkt VEKI strikt op volgorde van binnenkomst. "
                    "Let daarbij op de valkuil: niet het eerste concept dat u uploadt telt, maar de datum en het "
                    "tijdstip waarop RVO een volledig dossier met alle verplichte modellen ontvangt. Raakt het "
                    "budget van ruim honderddrieëntwintig miljoen voortijdig overtekend, dan sluit RVO het loket "
                    "niet direct. Blijven indienen kan lonen, want afgewezen of ingetrokken aanvragen maken "
                    "tussentijds budget vrij voor projecten die daarachter in de rij staan."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Spelregels wachtrij & beoordelingstermijn",
                    "subheading": "Waarom compleetheid op dag één het verschil maakt",
                    "items": [
                        {"label": "Rangnummer = volledige aanvraag", "value": "Art. 4.6.x / Kaderbesluit", "note": "Herstelverzoek schuift indieningsdatum op!", "tone": "error"},
                        {"label": "Beoordelingstermijn RVO", "value": "8 weken (+ 8 weken)", "note": "Gerekend vanaf datum compleet dossier", "tone": "primary"},
                        {"label": "Overtekening is niet het einde", "value": "Herallocatie bij uitval", "note": "Afgewezen dossiers schuiven budget door", "tone": "warning"},
                    ],
                    "callout": "Één ontbrekende handtekening onder de EML-verklaring kan u 20 plaatsen in de wachtrij kosten.",
                },
            },
            {
                "title": "3. Drempels, Plafonds & €80/ton CO₂-Grens",
                "durationSec": 70,
                "citation": "Handleiding VEKI (april 2026), §4.1; RVO.nl/veki",
                "spokenText": (
                    "Niet elk project haalt de financiële onder- en bovengrenzen van de VEKI. Voor een kleine of "
                    "middelgrote onderneming geldt een minimaal subsidiebedrag van dertigduizend euro per aanvraag; "
                    "voor een grootbedrijf ligt die drempel op honderdvijfentwintigduizend euro. Het absolute "
                    "projectmaximum bedraagt dertig miljoen euro, met lagere plafonds voor specifieke waterstof- en "
                    "warmte-infrastructuur. Bovendien hanteert RVO een kosteneffectiviteitseis: de subsidie bedraagt "
                    "maximaal tachtig euro per ton vermeden CO₂ over de eerste vijftien jaar vanaf ingebruikname."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Financiële bandbreedte & Kosteneffectiviteit",
                    "subheading": "Ondergrenzen, plafonds en aftopping bij €80/ton CO₂",
                    "items": [
                        {"label": "Minimum subsidie MKB", "value": "€30.000", "note": "Klein en middelgroot bedrijf", "tone": "primary"},
                        {"label": "Minimum grootbedrijf", "value": "€125.000", "note": "Geldt op concernniveau", "tone": "neutral"},
                        {"label": "Plafond per ton CO₂", "value": "Max. €80 / ton", "note": "Gemeten over 15 jaar (of kortere levensduur)", "tone": "warning"},
                        {"label": "2030-criterium", "value": "Absolute reductie NL", "note": "Moet in 2030 in Nederland neerslaan", "tone": "success"},
                    ],
                    "callout": "Is 40% subsidie meer dan €80 × 15-jaars CO₂-reductie? Dan topt RVO de subsidie af!",
                },
            },
            {
                "title": "4. Rekensom: €80/ton Plafond in de Praktijk",
                "durationSec": 70,
                "citation": "Handleiding VEKI (april 2026), §4.1 & Rekenmodel CO₂",
                "spokenText": (
                    "Laten we het €80-plafond concreet doorrekenen aan de hand van twee praktijkvoorbeelden. Stel, "
                    "een middelgroot bedrijf vraagt voor energie-efficiëntie veertig procent subsidie aan over één "
                    "komma vier miljoen euro meerkosten, dus vijfhonderdzestigduizend euro. De installatie bespaart "
                    "duizend honderdvijftig ton CO₂ per jaar, oftewel zeventienduizend tweehonderdvijftig ton over "
                    "vijftien jaar. Keer tachtig euro geeft dat ruim één komma drie miljoen ruimte, dus krijgt de "
                    "klant het volledige bedrag. Bij slechts driehonderd ton per jaar wordt echter afgetopt op driehonderdzestigduizend euro."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekenvoorbeeld: Percentage vs. €80/ton CO₂-aftopping",
                    "subheading": "Middelgroot bedrijf (40% op €1.400.000 meerkosten = €560.000 basisclaim)",
                    "items": [
                        {"label": "Scenario A: 1.150 ton/jaar", "value": "17.250 ton × €80 = €1,38 mln", "note": "Volledige €560.000 subsidie uitgekeerd (€32,46/ton)", "tone": "success"},
                        {"label": "Scenario B: 300 ton/jaar", "value": "4.500 ton × €80 = €360.000", "note": "Subsidie wordt afgetopt van €560k naar €360k!", "tone": "warning"},
                        {"label": "Scenario C: Levensduur 10 jaar", "value": "10 × jaarreductie × €80", "note": "Kortere levensduur dan 15 jaar verkort rekenhorizon", "tone": "neutral"},
                    ],
                    "callout": "Check altijd of de €80/ton-toets de beperkende factor wordt voordat u verwachtingen wekt.",
                },
            },
            {
                "title": "5. Signalen & Klassieke Valkuilen bij Intake",
                "durationSec": 70,
                "citation": "Handleiding VEKI (april 2026), §3.3 & Bijlage 2",
                "spokenText": (
                    "In het eerste klantgesprek herkent u meteen drie klassieke valkuilen. Ten eerste klanten die "
                    "nog snel willen tekenen met hun leverancier vóórdat de aanvraag bij RVO ligt: dat verbreekt "
                    "het stimulerend effect en maakt het dossier kansloos. Ten tweede bedrijven die een pro-forma "
                    "aanvraag willen inschieten zonder volledig ingevuld TVT-model. En ten derde investeerders die "
                    "vergeten dat VEKI uitsluitend bewezen technieken financiert met een terugverdientijd boven vijf "
                    "jaar, en nooit wettelijk verplichte energiebesparingsmaatregelen."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 intakevalkuilen bij VEKI 2026",
                    "subheading": "Waar aanvragen in de eerste selectie al sneuvelen",
                    "items": [
                        {"label": "1. Bestelling vóór indiening", "value": "Onherstelbaar fataal", "note": "Geen stimulerend effect onder AGVV", "tone": "error"},
                        {"label": "2. Onvolledig dossier indienen", "value": "Verlies rangnummer", "note": "Plek telt pas na laatste verplichte bijlage", "tone": "warning"},
                        {"label": "3. Verkeerde regeling gekozen", "value": "TVT <= 5 jaar of TRL < 8", "note": "Dan hoort het bij EIA, ISDE of DEI+", "tone": "neutral"},
                    ],
                    "callout": "Leg bij elk intakegesprek eerst een formele tekenstop op voor apparatuur en installatie.",
                },
            },
            {
                "title": "6. Adviesroute & Voorbereiding op VEKI",
                "durationSec": 70,
                "citation": "RVO Handleiding VEKI (april 2026), §5 & RVO Projectidee",
                "spokenText": (
                    "Hoe pakt u als Subvention-adviseur een VEKI-traject professioneel aan? Begin met een strakke "
                    "intake: toets de SBI-code, de vijfjaarsterugverdientijd en het €80-per-tonplafond. Twijfelt u "
                    "of de techniek voldoende bewezen is of past binnen de thema's, dien dan eerst het gratis RVO-"
                    "projectideeformulier in. Zorg intussen dat de klant géén onomkeerbare verplichtingen aangaat en "
                    "plan direct de vijf verplichte RVO-bijlagen in. In de volgende module kijken we scherp naar "
                    "de doelgroep, SBI-codes en MKB-opslagen."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Staps VEKI-adviesaanpak vanaf dag 1",
                    "subheading": "Van eerste signaal tot tijdige indiening in Mijn RVO",
                    "items": [
                        {"label": "Stap 1: Quickscan & Tekenstop", "value": "Dag 1", "note": "TVT > 5 jr, SBI C/D/E, geen orders tekenen", "tone": "primary"},
                        {"label": "Stap 2: RVO Projectidee (optioneel)", "value": "Week 1–2", "note": "Laagdrempelige check op thema en TRL 8–9", "tone": "neutral"},
                        {"label": "Stap 3: 5 Modellen + Offertes", "value": "Week 2–5", "note": "Projectplan, Begroting, TVT, CO₂ en EML-verklaring", "tone": "success"},
                        {"label": "Stap 4: Interne audit & Indiening", "value": "Week 6", "note": "First-Time-Right via eHerkenning niveau 3", "tone": "warning"},
                    ],
                    "callout": "Volgende stap: check SBI-codes en concern-MKB-status in Module 68.",
                },
            },
        ],
        "quiz": [
            {
                "question": "Wanneer krijgt een VEKI-aanvraag in 2026 zijn definitieve plek in de wachtrij op volgorde van binnenkomst?",
                "options": [
                    "Op het moment dat u een concept aanmaakt in Mijn RVO",
                    "Op de datum waarop de aanvraag volledig is ontvangen inclusief alle verplichte bijlagen",
                    "Na afloop van de sluitingsdatum op 28 januari 2027 om 17:00 uur",
                    "Zodra de leverancier de offerte heeft ondertekend",
                ],
                "correct": 1,
                "explanation": "RVO behandelt VEKI-aanvragen op volgorde van binnenkomst, waarbij de datum geldt waarop de aanvraag volledig is inclusief alle verplichte modellen en bewijsstukken.",
                "citation": "Handleiding VEKI (april 2026), §3.2 & §5",
            },
            {
                "question": "Wat is het totale subsidieplafond en de openstellingsperiode voor VEKI 2026 volgens Stcrt. 2026, 15135?",
                "options": [
                    "€77 miljoen, open van 1 januari 2026 tot 31 december 2026",
                    "€123,2 miljoen, open van 7 mei 2026 (09:00) tot en met 28 januari 2027 (17:00)",
                    "€460 miljoen, doorlopend open zonder einddatum",
                    "€123,2 miljoen, met een tender-sluiting op 1 oktober 2026",
                ],
                "correct": 1,
                "explanation": "Staatscourant 2026, 15135 stelt de VEKI in 2026 open van 7 mei 2026 09:00 uur tot 28 januari 2027 17:00 uur met een plafond van €123.200.000.",
                "citation": "Stcrt. 2026, 15135, §2.2; RVO.nl/veki",
            },
            {
                "question": "Een middelgroot bedrijf vraagt VEKI aan voor een project met €2.000.000 meerkosten (40% = €800.000). Over 15 jaar wordt in totaal 8.500 ton CO₂ bespaard. Hoeveel VEKI-subsidie ontvangt het bedrijf maximaal?",
                "options": [
                    "€800.000, omdat het percentage van 40% leidend is",
                    "€680.000, vanwege de aftopping op maximaal €80 per ton vermeden CO₂ over 15 jaar",
                    "€500.000, omdat middelgrote bedrijven een vast maximum hebben",
                    "€0, omdat de minimale besparing 10.000 ton moet zijn",
                ],
                "correct": 1,
                "explanation": "De VEKI-subsidie bedraagt maximaal €80 per ton CO₂-reductie over de eerste 15 jaar vanaf ingebruikname (8.500 ton × €80 = €680.000).",
                "citation": "Handleiding VEKI (april 2026), §4.1; RVO.nl/veki",
            },
            {
                "question": "Welke minimale subsidiedrempels gelden per VEKI-aanvraag voor respectievelijk MKB en grootbedrijf?",
                "options": [
                    "€2.500 voor MKB en €25.000 voor grootbedrijf",
                    "€30.000 voor MKB en €125.000 voor grootbedrijf",
                    "€50.000 voor MKB en €250.000 voor grootbedrijf",
                    "Er geldt geen minimumdrempel voor MKB",
                ],
                "correct": 1,
                "explanation": "Voor kleine en middelgrote ondernemingen bedraagt het minimale subsidiebedrag €30.000 en voor grote ondernemingen €125.000 per project.",
                "citation": "RVO.nl/veki; Handleiding VEKI (april 2026), §4.1",
            },
            {
                "question": "Het VEKI-budget van €123,2 miljoen is halverwege de openstelling overtekend. Wat adviseert u een klant met een kansrijk dossier?",
                "options": [
                    "Direct de bestelling plaatsen en volgend jaar opnieuw kijken",
                    "Niet meer aanvragen omdat het loket juridisch gesloten is",
                    "Toch volledig indienen zolang het loket open is (t/m 28 jan 2027), omdat afgewezen dossiers budget vrijmaken",
                    "Een gedeeltelijk leeg formulier uploaden en afwachten",
                ],
                "correct": 2,
                "explanation": "RVO houdt het loket open tot de sluitingsdatum: bij afwijzing of intrekking van eerdere aanvragen valt budget vrij voor volledige aanvragen daarachter in de rij.",
                "citation": "RVO.nl/veki; EIFFEL / Holdwise VEKI 2026 toelichting",
            },
            {
                "question": "Wat is de reguliere beoordelingstermijn van RVO nadat een volledige VEKI-aanvraag is ingediend?",
                "options": [
                    "2 weken, zonder verlengingsmogelijkheid",
                    "8 weken, eenmalig te verlengen met maximaal 8 weken",
                    "13 weken na sluiting van de gehele openstellingsronde",
                    "6 maanden vanaf ingebruikname",
                ],
                "correct": 1,
                "explanation": "Na ontvangst van een volledige aanvraag beslist RVO binnen 8 weken, met de mogelijkheid deze termijn eenmalig te verlengen met nog eens 8 weken.",
                "citation": "Handleiding VEKI (april 2026), §3.2",
            },
        ],
        "onePager": [
            {"title": "Openstelling 2026", "body": "7 mei 2026 (09:00) t/m 28 januari 2027 (17:00), gebaseerd op Stcrt. 2026, 15135 (RNES Titel 4.6)."},
            {"title": "Budget & Verdeling", "body": "€123,2 mln op volgorde van binnenkomst van volledige aanvragen; 2027 indicatief €77 mln in Rijksbegroting."},
            {"title": "Ondergrenzen", "body": "Minimaal €30.000 subsidie voor MKB en minimaal €125.000 subsidie voor grootbedrijf (concernniveau)."},
            {"title": "Projectplafonds", "body": "Algemeen max. €30 mln per project; €25 mln voor specifieke infra/opslag en €11 mln voor openbare H₂-infra."},
            {"title": "CO₂-Kosteneffectiviteit", "body": "Maximaal €80 subsidie per ton vermeden CO₂ over de eerste 15 jaar (of kortere levensduur); reductie moet in 2030 in NL plaatsvinden."},
            {"title": "Harde Randvoorwaarden", "body": "Alleen bewezen techniek (TRL 8–9), TVT > 5 jaar zonder subsidie, geen wettelijke EML-maatregelen, strikt VOOR verplichting indienen."},
            {"title": "Beoordelingstermijn", "body": "8 weken na volledige aanvraag, eenmalig verlengbaar met 8 weken. Overtekening? Blijf compleet indienen voor vrijvallend budget."},
            {"title": "First-Time-Right", "body": "Onvolledige dossiers verliezen hun wachtrijpositie. Gebruik RVO-projectideeformulier bij twijfel over thema of haalbaarheid."},
        ],
    },
    {
        "id": 68,
        "code": "Module 68",
        "scheme": "VEKI",
        "track": "VEKI Kader, Doelgroep & Thema's",
        "level": "Basis",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst (VOORAF)",
        "title": "Doelgroep & Afbakening VEKI: Industrie, SBI-Codes & MKB-Opslagen (+10% / +20%)",
        "durationSec": 430,
        "durationLabel": "7:10",
        "estManualReadMin": 55,
        "teams": ["Alle teams", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Handleiding VEKI (april 2026), §3.1, §4.2 & Bijlage 4; RVO.nl/veki (SBI-toelichting)",
        "legalBasis": "RNES Titel 4.6; Europese AGVV (EU) 651/2014 Bijlage I (MKB-definitie) & art. 2 lid 18 (Onderneming in moeilijkheden)",
        "context": {
            "policyWhy": (
                "VEKI is specifiek gericht op de Nederlandse industriële keten, energiedistributie en "
                "afvalwaterverwerking, omdat daar grote geconcentreerde emissiebronnen zitten met hoge capex-drempels. "
                "Met +10% en +20% MKB-opslagen compenseert de regeling het schaalnadeel en de hogere "
                "financieringskosten van kleinere en middelgrote industriële spelers."
            ),
            "clientSignals": [
                '"Onze KVK-hoofdcode is groothandel (SBI 46), maar we produceren in een aparte hal en daar zit de CO₂-besparing." → Check de feitelijke activiteit: de SBI-code van de besparende activiteit (C, D of E) is bepalend, niet per se de KVK-hoofdinschrijving!',
                '"We zijn een BV met 35 medewerkers, dus we krijgen +20% klein-bedrijf-opslag!" → Let op: 100% dochter van een Duits concern met 800 medewerkers? Dan telt u als grootbedrijf (0% opslag).',
                '"We hebben een glastuinbouwbedrijf en willen onze kas verduurzamen met VEKI." → Afwijzen voor VEKI: primaire land-/tuinbouw (SBI A) valt erbuiten; verwijs naar EG, SDE++ of EIA.',
                '"Vorig jaar hadden we door een herstructurering een negatief eigen vermogen, maar dit jaar gaat het beter." → Voer direct de OiM-toets uit (Onderneming in Moeilijkheden) op eigen entiteit én groepsniveau!',
                '"Een externe investeerder (ESCO) koopt de installatie en wij leasen die operationeel." → Toets eigendom en risico: aanvrager moet investeren voor eigen rekening en risico binnen eigen bedrijfsvoering (let op AGVV-leasevoorwaarden).',
                '"Wij verwerken industrieel afvalwater onder SBI 37.00 en vragen ons af of we wel onder industrie vallen." → Ja! Hoofdgroep E (waterbedrijven en afvalbeheer) behoort expliciet tot de VEKI-doelgroep.',
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Afwijkende activiteit-SBI vs. KVK (Verpakkingsbedrijf)",
                    "title": "Extrusielijn gerecycled kunststof onder nevenactiviteit SBI 22.2",
                    "sector": "Industrie (KVK-hoofdcode SBI 46.76 Groothandel, productielocatie SBI 22.22)",
                    "investment": "€950.000 meerkosten, zelfstandig familiebedrijf met 42 fte en €8,4 mln omzet (Kleinbedrijf)",
                    "calculation": "Thema Circulaire Economie: 40% basis + 20% opslag klein bedrijf = 60% × €950.000 = €570.000",
                    "outcome": "Toelaatbaar omdat RVO toetst op de SBI-code van de activiteit waarmee de CO₂-reductie wordt gerealiseerd, mits goed onderbouwd in het projectplan.",
                },
                {
                    "label": "Casus B — Groepsconsolidatie MKB-status & OiM (Buitenlandse dochter-BV)",
                    "title": "Nederlandse chemie-BV (38 fte) van Frans chemieconcern (1.400 fte)",
                    "sector": "Chemie (SBI 20.14, Nederland)",
                    "investment": "€2.500.000 meerkosten warmtepomp/recompressie; aangevraagd als kleinbedrijf (60%)",
                    "calculation": "Concernconsolidatie wijst op grootbedrijf (30% basis + 0% opslag = €750.000 i.p.v. €1.250.000)",
                    "outcome": "Direct gecorrigeerd vóór indiening naar grootbedrijfstarief én complete groepsjaarrekening bijgevoegd tegen OiM-afwijzing.",
                },
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Nederlandse werk-BV automatisch als MKB bestempelen",
                    "risk": "Als een BV verbonden is met een holding, private-equityfonds of buitenlands moederbedrijf boven de EU-MKB-grenzen, vervalt het +10%/+20%-voordeel én stijgt de minimumdrempel van €30k naar €125k.",
                    "recovery": "Teken altijd eerst het volledige organogram tot en met de UBO/moederholding en toets alle verbonden (>50%) en partnerondernemingen (25–50%) op fte, omzet en balanstotaal.",
                },
                {
                    "rank": "#2",
                    "title": "Status 'Onderneming in moeilijkheden' (OiM) over het hoofd zien",
                    "risk": "Onder EU-staatssteunrecht (AGVV art. 2 lid 18) leidt een OiM-status — bijvoorbeeld >50% van geplaatst aandelenkapitaal verloren door opgebouwde verliezen bij entiteit of groep — tot verplichte afwijzing.",
                    "recovery": "Doorloop het RVO OiM-beslisschema met de meest recente volledige jaarrekening van zowel de BV als de geconsolideerde groep; los eventueel een kapitaaltekort op via agiostorting vóór indiening.",
                },
                {
                    "rank": "#3",
                    "title": "Aanvrager voert het project niet voor eigen rekening en risico uit",
                    "risk": "Wanneer een SPV of derde partij zonder industriële SBI C/D/E-activiteit investeert en alleen warmte of stoom verkoopt zonder juiste scope, valt het project buiten doelgroep of thema.",
                    "recovery": "Positioneer de industriële eindgebruiker als aanvrager/investeerder, of toets bij warmtelevering expliciet het thema Lokale infrastructuurvoorzieningen.",
                },
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. SBI-activiteitencheck (C, D of E)",
                    "detail": "Stel vast of de feitelijke CO₂-reducerende bedrijfsactiviteit valt onder SBI C (Industrie), D (Energievoorziening) of E (Water/afvalbeheer), los van de algemene KVK-inschrijving.",
                },
                {
                    "step": "2. EU-MKB & concerntoets uitvoeren",
                    "detail": "Bepaal aan de hand van het concernorganogram de grootte (Klein <50 fte & <=€10M; Middelgroot <250 fte & <=€50M omzet / €43M balans) en stel de opslag (+20% / +10% / 0%) en drempel (€30k / €125k) vast.",
                },
                {
                    "step": "3. OiM- & continuïteitstoets (eigen entiteit + groep)",
                    "detail": "Bereken solvabiliteit, liquiditeit en het criterium 'helft van geplaatst kapitaal verloren' over de recentste volledige jaarrekeningen van de aanvrager én de groep.",
                },
                {
                    "step": "4. Eigendom, risico & locatie in Nederland borgen",
                    "detail": "Controleer dat de investering in Nederland plaatsvindt, op de balans wordt geactiveerd en voor eigen rekening en risico wordt geëxploiteerd.",
                },
            ],
            "nlBestPractice": (
                "Voer bij elke nieuwe VEKI-klant binnen 48 uur een 'MKB- & OiM-precheck' uit op concernniveau "
                "met het officiële organogram en de laatste jaarcijfers: daarmee voorkomt u zowel overschatting "
                "van de MKB-opslag als fatale afwijzingen op de staatssteuntoets."
            ),
            "stackingLinks": [
                {
                    "label": "Koppel de vastgestelde bedrijfsgrootte aan de 4 VEKI-thema's en percentages",
                    "relation": "Vervolgstap",
                    "targetModuleId": 69,
                },
                {
                    "label": "Reken de financiële continuïteit en meerkostenbegroting door",
                    "relation": "Vervolgstap",
                    "targetModuleId": 72,
                },
                {
                    "label": "Bekijk de kernkaders en budgetstand van VEKI 2026",
                    "relation": "Vervolgstap",
                    "targetModuleId": 67,
                },
            ],
        },
        "scenes": [
            {
                "title": "1. Doelgroep: SBI-Hoofdgroepen C, D en E",
                "durationSec": 70,
                "citation": "RVO.nl/veki (SBI-toelichting); Handleiding VEKI (april 2026), §3.1",
                "spokenText": (
                    "Wie mag er nu precies VEKI-subsidie aanvragen? De regeling staat open voor ondernemers die voor "
                    "eigen rekening en risico investeren in Nederland en waarvan de CO₂-reducerende activiteit valt "
                    "onder SBI-hoofdgroep C Industrie, hoofdgroep D Energievoorziening of hoofdgroep E Waterbedrijven "
                    "en afvalbeheer. Een gouden adviestip uit de praktijk: RVO kijkt naar de SBI-code van de "
                    "daadwerkelijke activiteit waarmee u de CO₂ reduceert, en die mag afwijken van de hoofdcode "
                    "waarmee het bedrijf bij de Kamer van Koophandel staat ingeschreven."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Toegelaten SBI-hoofdgroepen in VEKI 2026",
                    "subheading": "Bepalend is de activiteit die de CO₂-reductie realiseert",
                    "items": [
                        {"label": "SBI C — Industrie (10 t/m 33)", "value": "Kern-doelgroep", "note": "Chemie, voeding, metaal, papier, bouwmaterialen", "tone": "primary"},
                        {"label": "SBI D — Energievoorziening (35)", "value": "Energiedistributie", "note": "O.a. warmte- en waterstofnetten (geen fossiele centrales)", "tone": "success"},
                        {"label": "SBI E — Water & Afvalbeheer (36–39)", "value": "Afvalwater & Recycling", "note": "Afvalwaterzuivering en materiaalherwinning", "tone": "success"},
                        {"label": "SBI A, F, G, H, L", "value": "Uitgesloten (hoofdregel)", "note": "Landbouw, bouw, handel en vastgoed tenzij nevenactiviteit C/D/E", "tone": "error"},
                    ],
                    "callout": "KVK-code is groothandel, maar productie in NL? Onderbouw de feitelijke SBI C-activiteit!",
                },
            },
            {
                "title": "2. MKB-Opslagen (+10% en +20%) & EU-Definitie",
                "durationSec": 75,
                "citation": "Handleiding VEKI (april 2026), §4.2; AGVV Bijlage I",
                "spokenText": (
                    "De grootte van de onderneming bepaalt niet alleen de minimale subsidiedrempel, maar levert "
                    "ook enorme extra cash op. Naast het basispercentage krijgt een middelgroot bedrijf namelijk "
                    "tien procentpunt extra subsidie, en een klein bedrijf zelfs twintig procentpunt extra! Voor "
                    "de bepaling volgt RVO strikt de Europese MKB-definitie: minder dan vijftig fte en maximaal "
                    "tien miljoen omzet of balans voor klein; minder dan tweehonderdvijftig fte en maximaal "
                    "vijftig miljoen omzet of drieënveertig miljoen balans voor middelgroot."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "EU-MKB-grenzen & VEKI-opslagpercentages",
                    "subheading": "Getoetst over de gehele groep van verbonden en partnerondernemingen",
                    "items": [
                        {"label": "Klein bedrijf", "value": "+20%-punt opslag", "note": "< 50 fte én omzet of balans <= €10 mln (min. €30k)", "tone": "success"},
                        {"label": "Middelgroot bedrijf", "value": "+10%-punt opslag", "note": "< 250 fte én omzet <= €50 mln of balans <= €43 mln", "tone": "primary"},
                        {"label": "Grootbedrijf", "value": "+0%-punt (basis)", "note": ">= 250 fte of boven financiële grenzen (min. €125k)", "tone": "neutral"},
                        {"label": "Buitenlandse moeder", "value": "Wereldwijd meegeteld", "note": "NL-BV van groot concern = grootbedrijf!", "tone": "warning"},
                    ],
                    "callout": "MKB-opslag kan bij €2 mln meerkosten €200.000 tot €400.000 extra cash opleveren.",
                },
            },
            {
                "title": "3. Buitenlandse Groepen & Verbonden Ondernemingen",
                "durationSec": 70,
                "citation": "Handleiding VEKI (april 2026), §3.1; Holdwise/RVO toelichting",
                "spokenText": (
                    "Een Nederlandse BV die onderdeel is van een internationaal concern mag gewoon VEKI "
                    "aanvragen, zolang de investering fysiek in Nederland neerslaat en hier tot CO₂-reductie "
                    "leidt. Maar let op bij het invullen van het aanvraagformulier: voor zowel de MKB-toets als "
                    "de financiële continuïteitstoets kijkt RVO door de Nederlandse BV heen naar het gehele "
                    "wereldwijde concern. Een dochter-BV met dertig medewerkers onder een Amerikaanse of Duitse "
                    "beursgenoteerde groep valt dus onherroepelijk in de categorie grootbedrijf."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Concernrelaties & Grensoverschrijdende Structuur",
                    "subheading": "Wat RVO controleert op het organogram",
                    "items": [
                        {"label": "Verbonden ondernemingen (>50%)", "value": "100% meetellen", "note": "Alle fte, omzet en balans van moeder/zusters optellen", "tone": "warning"},
                        {"label": "Partnerondernemingen (25–50%)", "value": "Naar rato meetellen", "note": "Geldt ook bij participaties en investeringsfondsen", "tone": "primary"},
                        {"label": "Buitenlandse moedermaatschappij", "value": "NL-investering welkom", "note": "Wel geconsolideerde groepsjaarrekening meeleveren", "tone": "neutral"},
                    ],
                    "callout": "Vraag bij private equity altijd de zeggenschapsstructuur op om verbondenheid uit te sluiten.",
                },
            },
            {
                "title": "4. De Status 'Onderneming in Moeilijkheden' (OiM)",
                "durationSec": 75,
                "citation": "Handleiding VEKI (april 2026), §3.3 & Bijlage 4",
                "spokenText": (
                    "Een van de strengste afwijzingsgronden binnen Europese staatssteunregels is de toets op "
                    "'Onderneming in moeilijkheden'. Is een onderneming ouder dan drie jaar en heeft zij door "
                    "opgebouwde verliezen meer dan de helft van haar geplaatste aandelenkapitaal verloren, dan mag "
                    "RVO geen VEKI-subsidie verlenen. Bij de aanvraag moet u een ondertekende OiM-verklaring, "
                    "het beslisschema én de meest recente volledige jaarrekeningen van zowel de aanvrager als de "
                    "gehele groep meesturen. Ook solvabiliteit en liquiditeit worden kritisch getoetst."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "OiM- & Continuïteitstoets in VEKI",
                    "subheading": "Verplichte financiële onderbouwing bij de aanvraag",
                    "items": [
                        {"label": "Kapitaalverlies > 50%", "value": "Fataal (OiM)", "note": "Geplaatst kapitaal minus reserves <= 50% (onderneming > 3 jr)", "tone": "error"},
                        {"label": "Schuld/EV-ratio (grootbedrijf)", "value": "> 7,5 én EBITDA < 1,0", "note": "Extra OiM-toets over laatste 2 boekjaren voor grootbedrijf", "tone": "warning"},
                        {"label": "Solvabiliteit & Liquiditeit", "value": "Verplicht toelichten", "note": "In projectplan voor eigen entiteit én verbonden groep", "tone": "primary"},
                    ],
                    "callout": "Negatieve signalen op balans? Motiveer continuïteit expliciet of versterk eigen vermogen vóór indiening.",
                },
            },
            {
                "title": "5. Rekencasus: Het Verschil in MKB-Opslag",
                "durationSec": 70,
                "citation": "Handleiding VEKI (april 2026), §4.2",
                "spokenText": (
                    "Hoe groot is het financiële verschil tussen klein, middelgroot en grootbedrijf in de "
                    "VEKI-praktijk? Stel, een kunststofrecycler investeert negenhonderdvijftigduizend euro in "
                    "meerkosten onder het thema Circulaire Economie, waar veertig procent als basis geldt. Als "
                    "zelfstandig kleinbedrijf krijgt de klant twintig procentpunt opslag, dus zestig procent of "
                    "vijfhonderdzeventigduizend euro. Blijkt bij controle echter dat een grotere holding veertig "
                    "procent van de aandelen houdt, dan daalt het bedrag naar middelgroot of groot."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Impact van ondernemingsgrootte op €950.000 meerkosten (Circulair)",
                    "subheading": "Basispercentage 40% (art. 47 AGVV) — onder voorbehoud €80/ton CO₂-toets",
                    "items": [
                        {"label": "Kleinbedrijf (40% + 20%)", "value": "60% = €570.000", "note": "Zelfstandig (< 50 fte, <= €10 mln)", "tone": "success"},
                        {"label": "Middelgroot bedrijf (40% + 10%)", "value": "50% = €475.000", "note": "Zelfstandig of kleine groep (< 250 fte)", "tone": "primary"},
                        {"label": "Grootbedrijf (40% + 0%)", "value": "40% = €380.000", "note": "Verschil met kleinbedrijf bedraagt €190.000 cash!", "tone": "neutral"},
                    ],
                    "callout": "Foutief geclaimde MKB-opslag leidt tot korting bij vaststelling of terugvordering.",
                },
            },
            {
                "title": "6. Praktische Doelgroepcheck & Afbakening",
                "durationSec": 70,
                "citation": "Handleiding VEKI (april 2026), §3.1 & §3.3",
                "spokenText": (
                    "Samenvattend doorloopt u voor elke potentiële VEKI-klant vier doelgroepstappen. Eén: controleer "
                    "of de CO₂-reducerende activiteit onder SBI C, D of E valt en in Nederland draait. Twee: "
                    "check op concernniveau het werkelijke MKB-statuspercentage en de ondergrens van dertig- of "
                    "honderdvijfentwintigduizend euro. Drie: toets tijdig de OiM-regels en lever complete "
                    "groepsjaarrekeningen aan. En vier: leg vast dat de aanvrager de installatie voor eigen "
                    "rekening en risico op zijn balans activeert. Daarna kiest u het juiste VEKI-thema."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Checklist Doelgroep & MKB-kwalificatie",
                    "subheading": "Go/No-Go toets vóórdat u gaat rekenen",
                    "items": [
                        {"label": "1. SBI C, D of E activiteit", "value": "In Nederland", "note": "Activiteit telt, ook bij andere KVK-hoofdcode", "tone": "primary"},
                        {"label": "2. MKB-organogram compleet", "value": "EU-definitie", "note": "Verbonden/partnerbedrijven wereldwijd meenemen", "tone": "success"},
                        {"label": "3. OiM-beslisschema groen", "value": "Entiteit + Groep", "note": "Geen >50% kapitaalverlies; solvabiliteit aantonen", "tone": "warning"},
                        {"label": "4. Eigen rekening & risico", "value": "Activeren", "note": "Geen pure bouw/landbouw zonder industriële SBI", "tone": "neutral"},
                    ],
                    "callout": "Groen licht op doelgroep en MKB? Dan bepaalt u in Module 69 welk van de 4 thema's past.",
                },
            },
        ],
        "quiz": [
            {
                "question": "De KVK-inschrijving van een klant luidt SBI 46.90 (Groothandel), maar in een eigen productiehal onder nevenactiviteit SBI 25.61 (Oppervlaktebehandeling metalen) wordt een elektrische verffabriekslijn geplaatst. Mag deze klant VEKI aanvragen?",
                "options": [
                    "Nee, alleen de hoofd-SBI-code bij de KVK is bepalend",
                    "Ja, mits de daadwerkelijke activiteit waarmee de CO₂-reductie wordt bereikt onder SBI C, D of E valt",
                    "Alleen als de klant eerst bij de KVK zijn hoofdcode laat wijzigen voordat de aanvraag open gaat",
                    "Nee, metaalbehandeling valt altijd onder de bouwsector (SBI F)",
                ],
                "correct": 1,
                "explanation": "Volgens RVO geldt de SBI-code van de daadwerkelijke activiteit waarmee de CO₂-reductie wordt gerealiseerd; deze mag afwijken van de KVK-hoofdinschrijving.",
                "citation": "RVO.nl/veki (Toelichting SBI-code)",
            },
            {
                "question": "Een Nederlandse productie-BV heeft 30 werknemers en €7 miljoen omzet, maar is voor 100% eigendom van een Belgisch moederbedrijf met 400 werknemers. Welk VEKI-regime geldt?",
                "options": [
                    "Klein bedrijf: +20% MKB-opslag en €30.000 minimumsubsidie",
                    "Middelgroot bedrijf: +10% MKB-opslag en €30.000 minimumsubsidie",
                    "Grootbedrijf: 0% MKB-opslag en €125.000 minimumsubsidie",
                    "Uitgesloten omdat een buitenlandse aandeelhouder niet is toegestaan",
                ],
                "correct": 2,
                "explanation": "RVO toetst bedrijfsgrootte volgens de Europese MKB-definitie inclusief verbonden ondernemingen wereldwijd. Door het moederbedrijf (>250 fte) geldt het grootbedrijf-regime.",
                "citation": "Handleiding VEKI (april 2026), §3.1 & §4.2; AGVV Bijlage I",
            },
            {
                "question": "Hoe hoog zijn de MKB-opslagen bovenop het VEKI-basispercentage voor kleine en middelgrote bedrijven?",
                "options": [
                    "+5% voor klein en +2,5% voor middelgroot",
                    "+10% voor klein en +5% voor middelgroot",
                    "+20%-punt voor klein en +10%-punt voor middelgroot",
                    "+25%-punt voor klein en +15%-punt voor middelgroot",
                ],
                "correct": 2,
                "explanation": "Kleine ondernemingen ontvangen +20 procentpunt en middelgrote ondernemingen +10 procentpunt extra subsidie bovenop het basistarief van het thema.",
                "citation": "Handleiding VEKI (april 2026), §4.2; Holdwise / RVO.nl/veki",
            },
            {
                "question": "Welke extra financiële bewijsstukken eist RVO naast het projectplan om continuïteit en het ontbreken van 'Onderneming in moeilijkheden' (OiM) te toetsen?",
                "options": [
                    "Alleen een korte toelichting van de directeur zonder jaarcijfers",
                    "Verklaring geen OiM met beslisschema, organogram en de meest recente volledige jaarrekeningen van zowel eigen entiteit als verbonden groep",
                    "Uitsluitend de belastingaangifte Vpb van twee jaar geleden",
                    "Een bankafschrift van de zakelijke rekening op de dag van indiening",
                ],
                "correct": 1,
                "explanation": "RVO toetst continuïteit (solvabiliteit en liquiditeit) en OiM-status op basis van de Verklaring geen OiM, organogram en meest recente volledige jaarrekeningen van entiteit én groep.",
                "citation": "Handleiding VEKI (april 2026), §3.1, §3.3 & Bijlage 4",
            },
            {
                "question": "Welke combinatie van hoofdgroepen vormt precies de toegelaten VEKI-doelgroep?",
                "options": [
                    "SBI A (Landbouw), SBI C (Industrie) en SBI F (Bouw)",
                    "SBI C (Industrie), SBI D (Energievoorziening) en SBI E (Waterbedrijven en afvalbeheer)",
                    "Uitsluitend SBI C (Industrie) vanaf 250 medewerkers",
                    "Alle zakelijke bedrijven met een grootverbruikersaansluiting in Nederland",
                ],
                "correct": 1,
                "explanation": "VEKI staat open voor activiteiten onder SBI-hoofdgroepen C (Industrie), D (Energievoorziening/-distributie) en E (Waterbedrijven en afvalbeheer/afvalwaterverwerking).",
                "citation": "RVO.nl/veki; Handleiding VEKI (april 2026), §3.1",
            },
            {
                "question": "Een grootbedrijf (300 fte) verliest al enkele jaren geld en heeft meer dan de helft van het geplaatste aandelenkapitaal verloren door opgebouwde verliezen, terwijl ook de boekwaarde schuld/eigen vermogen > 7,5 is. Wat gebeurt er bij VEKI-indiening?",
                "options": [
                    "RVO kent een hoger percentage toe om het bedrijf financieel te steunen",
                    "RVO wijst de aanvraag verplicht af omdat sprake is van een 'Onderneming in moeilijkheden'",
                    "RVO accepteert de aanvraag als de klant een goed businessplan inlevert",
                    "RVO verlaagt het voorschot van 90% naar 50%",
                ],
                "correct": 1,
                "explanation": "Onder de AGVV mag RVO geen subsidie verlenen aan een onderneming in moeilijkheden; dit is een harde, dwingende afwijzingsgrond.",
                "citation": "Handleiding VEKI (april 2026), §3.3 & Bijlage 4",
            },
        ],
        "onePager": [
            {"title": "Doelgroep SBI-Codes", "body": "Alleen SBI C (Industrie), D (Energievoorziening) en E (Water/afvalbeheer) in Nederland; activiteit die CO₂ reduceert is leidend."},
            {"title": "KVK vs. Feitelijke Activiteit", "body": "De SBI-code van de besparende activiteit mag afwijken van de KVK-hoofdinschrijving, mits goed toegelicht in het projectplan."},
            {"title": "Kleinbedrijf (+20%-punt)", "body": "< 50 fte en omzet of balanstotaal <= €10 mln (concernniveau); ondergrens subsidie €30.000."},
            {"title": "Middelgroot (+10%-punt)", "body": "< 250 fte en omzet <= €50 mln of balans <= €43 mln (concernniveau); ondergrens subsidie €30.000."},
            {"title": "Grootbedrijf (0% opslag)", "body": ">= 250 fte of boven financiële grenzen (incl. buitenlandse moeder/verbonden bedrijven); ondergrens €125.000."},
            {"title": "Geen OiM toegestaan", "body": "Onderneming in Moeilijkheden (AGVV) leidt tot directe afwijzing. Check kapitaalverlies (>50%) op entiteit én groepsniveau."},
            {"title": "Continuïteit & Solvabiliteit", "body": "Benoem solvabiliteit en liquiditeit in het projectplan en onderbouw met meest recente volledige jaarrekeningen (entiteit + groep)."},
            {"title": "Eigen Rekening & Risico", "body": "De aanvrager moet de installatie zelf op de balans activeren en voor eigen rekening en risico in Nederland exploiteren."},
        ],
    },
    {
        "id": 69,
        "code": "Module 69",
        "scheme": "VEKI",
        "track": "VEKI Kader, Doelgroep & Thema's",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst (VOORAF)",
        "title": "De 4 VEKI-Thema's: Energie-efficiëntie, Recycling/Circulair, Lokale Infra & Overige CO₂",
        "durationSec": 480,
        "durationLabel": "8:00",
        "estManualReadMin": 65,
        "teams": ["Industrie", "Vastgoed", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Handleiding VEKI (april 2026), hoofdstuk 2 (§2.1–2.2) & §4.2",
        "legalBasis": "AGVV (EU) 651/2014 art. 36 (Milieubescherming), art. 38 (Energie-efficiëntie), art. 41/46/56 (Lokale infra), art. 47 (Circulair)",
        "context": {
            "policyWhy": (
                "Omdat VEKI direct aansluit op de Europese Algemene Groepsvrijstellingsverordening (AGVV), kent "
                "elk van de vier thema's een eigen juridisch artikel met specifieke basispercentages, "
                "kostengrondslagen en strenge uitsluitingen. Het juist positioneren van een project onder het "
                "meest passende thema kan 10 tot 20 procentpunt extra subsidie schelen of voorkomt een "
                "onnodige thema-afwijzing."
            ),
            "clientSignals": [
                '"We stappen over van een aardgasoven op een elektrische oven, dus dat is toch energie-efficiëntie (30%)?" → Let op! Brandstofswitch / proceselektrificatie past vaak beter onder Overige CO₂-reductie (art. 36 AGVV = 40% basis!), mits geen aardgasapparatuur.',
                '"We willen een nieuwe gasgestookte HR-ketel plaatsen ter vervanging van onze oude stoomketel." → Uitgesloten! Investeringen in energie-uitrusting op fossiele brandstoffen (incl. aardgas) zijn in VEKI verboden.',
                '"We willen als fabriek een zonnepark op ons terrein aanleggen met VEKI." → Uitgesloten! Projecten voor opwekking van hernieuwbare energie (zon/wind onder art. 41 AGVV) vallen buiten VEKI; verwijs naar SDE++ of EIA.',
                '"We bouwen een afvalverbrandingslijn om stroom mee op te wekken uit bedrijfsafval." → Verboden onder thema Circulair: afvalverwijdering en energieterugwinning uit afval zijn uitgesloten van art. 47 AGVV.',
                '"We leggen een stoomleiding aan van onze fabriek naar het buurbedrijf over het industrieterrein." → Check thema Lokale infrastructuur (tot 50% basis over financieringstekort), maar let op: afnemerapparatuur valt erbuiten!',
                '"We willen CO₂ afvangen uit de rookgassen en opslaan onder de Noordzee (CCS)." → Uitgesloten van VEKI! CO₂-afvang/-opslag (CCS) en blauwe waterstof zijn uitgesloten (ga naar SDE++).',
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Strategische themakeuze (30% vs. 40% basis)",
                    "title": "Proceselektrificatie + mechanische damprecompressie in papierfabriek (grootbedrijf)",
                    "sector": "Industrie (Papier & Karton, SBI 17.12, Grootbedrijf)",
                    "investment": "€6.000.000 meerkosten; directe vervanging aardgasstoom door elektrische damprecompressie",
                    "calculation": "Onder Energie-efficiëntie (art. 38): 30% = €1,8 mln. Onder Overige CO₂-reductie (art. 36): 40% = €2,4 mln (beide ruim binnen €80/ton)",
                    "outcome": "€600.000 extra subsidie door correcte rubricering onder Overige CO₂-reducerende maatregelen (art. 36 AGVV).",
                },
                {
                    "label": "Casus B — Lokale infrastructuur met exploitatiewinstcorrectie",
                    "title": "Restwarmteleiding (2,8 km) van chemiecluster naar naburig bedrijventerrein",
                    "sector": "Energiedistributie (SBI 35.30, Middelgroot samenwerkingsvehikel)",
                    "investment": "€5.000.000 leidinginfra (geen opslag); verdisconteerde exploitatiewinst €1.200.000",
                    "calculation": "Subsidiabel financieringstekort = €5,0 mln - €1,2 mln = €3,8 mln; art. 36/46 + 10% middelgroot = 60% max, begrensd op tekort of tarief",
                    "outcome": "Heldere toekenning na onderbouwing van meerjarige getekende warmteleverings- en afnamecontracten.",
                },
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Fossiele brandstofuitrusting of verplichte EU-normen aanvragen",
                    "risk": "Nieuwe gasketels, gasgestookte WKK's, fossiele fornuizen of investeringen om aan reeds geldende EU-milieunormen te voldoen leiden tot onherroepelijke afwijzing.",
                    "recovery": "Schrap elke fossiele component uit de VEKI-begroting; voor toekomstige aangenomen EU-normen geldt de strenge eis dat de investering minstens 18 maanden vóór inwerkingtreding wordt gerealiseerd.",
                },
                {
                    "rank": "#2",
                    "title": "Exploitatiewinst vergeten bij thema Lokale Infrastructuur",
                    "risk": "Bij warmte- en waterstofleidingen wordt niet blind 50–70% van de capex vergoed: de verwachte exploitatiewinst moet vooraf op basis van afnamecontracten in mindering worden gebracht op het financieringstekort.",
                    "recovery": "Stel al bij aanvraag een realistisch exploitatiemodel op met ondertekende afnamecontracten en reserveer ruimte in het projectplan voor eventuele terugvorderingsclausules.",
                },
                {
                    "rank": "#3",
                    "title": "Afval-naar-energie of reeds winstgevende recycling indienen onder Circulair",
                    "risk": "Art. 47 AGVV sluit investeringen uit die afval verbranden voor energieproductie, wettelijke producentenverantwoordelijkheid (UPV) invullen of in de hele EU al winstgevend zijn.",
                    "recovery": "Focus bij thema Circulair aantoonbaar op hoogwaardige materiaalrecycling, decontaminatie of afvalpreventie met TVT > 5 jaar.",
                },
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Primaire techniek matchen met AGVV-artikel",
                    "detail": "Toets of de kern van het project draait om energiebesparing (art. 38), materiaalkringloop (art. 47), restwarmte/H₂-netwerk (art. 36/46/56) of directe CO₂-reductie/elektrificatie (art. 36).",
                },
                {
                    "step": "2. Uitsluitingslijst per thema afvinken",
                    "detail": "Verifieer dat er geen fossiele apparatuur, zon/wind-opwek (art. 41), CCS, blauwe waterstof, UPV-plicht of afvalverbranding in het projectplan zit.",
                },
                {
                    "step": "3. Thema-specifieke rekenregels toepassen",
                    "detail": "Bepaal het juiste basispercentage (30%, 40% of 50%) plus MKB-opslag, én controleer of bij infra-projecten de exploitatiewinst in mindering moet worden gebracht.",
                },
                {
                    "step": "4. EU-normen & 18-maandsregel checken",
                    "detail": "Controleer of de investering verder gaat dan geldende Unienormen (of bij aangenomen nieuwe normen minimaal 18 maanden vóór ingangsdatum wordt afgerond).",
                },
            ],
            "nlBestPractice": (
                "Analyseer bij elke industriële elektrificatie- of warmtepompcase eerst of het dossier kwalificeert "
                "onder 'Overige CO₂-reducerende maatregelen' (art. 36: 40% basis) in plaats van 'Energie-efficiëntie' "
                "(art. 38: 30% basis); die analyse levert zonder extra capex vaak 10% meer subsidie op."
            ),
            "stackingLinks": [
                {
                    "label": "Check of uw innovatieve project niet onder VEKI maar onder DEI+ hoort",
                    "relation": "Alternatief",
                    "targetModuleId": 70,
                },
                {
                    "label": "Verdieping op warmtepompen, restwarmte en elektrische ovens",
                    "relation": "Vervolgstap",
                    "targetModuleId": 78,
                },
                {
                    "label": "Bouw de meerkostenbegroting per AGVV-artikel waterdicht op",
                    "relation": "Vervolgstap",
                    "targetModuleId": 72,
                },
            ],
        },
        "scenes": [
            {
                "title": "1. Vier Thema's & Basispercentages op een Rij",
                "durationSec": 80,
                "citation": "Handleiding VEKI (april 2026), §2.1 & §4.2",
                "spokenText": (
                    "VEKI kent precies vier inhoudelijke thema's, elk gekoppeld aan een artikel uit de Europese "
                    "Algemene Groepsvrijstellingsverordening. Energie-efficiëntie onder artikel 38 biedt dertig "
                    "procent basissubsidie voor grootbedrijven. Circulaire economie onder artikel 47 en Overige "
                    "CO₂-reducerende maatregelen onder artikel 36 geven maar liefst veertig procent basissubsidie. "
                    "Voor lokale infrastructuur voor afvalwarmte en waterstof gelden percentages tot vijftig procent "
                    "voor grootbedrijf — met voor elk thema de bekende plus tien of plus twintig procentpunt voor MKB."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "De 4 VEKI-Thema's & Subsidiepercentages (meerkosten)",
                    "subheading": "Grootbedrijf basis | Middelgroot (+10%) | Klein (+20%)",
                    "items": [
                        {"label": "1. Energie-efficiëntie (art. 38)", "value": "30% | 40% | 50%", "note": "Lager energieverbruik per eenheid product", "tone": "primary"},
                        {"label": "2. Circulaire economie (art. 47)", "value": "40% | 50% | 60%", "note": "Recycling, hergebruik en afvalpreventie", "tone": "success"},
                        {"label": "3. Lokale infra (art. 36/46/56)", "value": "50% | 60% | 70%", "note": "Max. €25M (infra/opslag) of €11M (openbare H₂)", "tone": "warning"},
                        {"label": "4. Overige CO₂-reductie (art. 36)", "value": "40% | 50% | 60%", "note": "Elektrificatie, niet-CO₂ broeikasgassen, milieubescherming", "tone": "success"},
                    ],
                    "callout": "Let op: bij geen referentie-investering gelden onder art. 36 (20%) en art. 38 (15%) verlaagde tarieven op totale kosten.",
                },
            },
            {
                "title": "2. Thema 1: Energie-efficiëntie (art. 38 AGVV)",
                "durationSec": 80,
                "citation": "Handleiding VEKI (april 2026), §2.2 (Energie-efficiëntie)",
                "spokenText": (
                    "Thema één is Energie-efficiëntie, met dertig tot vijftig procent subsidie op de meerkosten. "
                    "De kernvraag is: daalt het energieverbruik binnen een bestaand productieproces, of ligt het "
                    "energieverbruik per eenheid geproduceerd goed lager dan bij een gangbaar referentieproces? "
                    "Cruciale uitsluitingen: investeringen in fossiele energie-uitrusting zoals aardgasketels of "
                    "fossiele fornuizen komen nooit in aanmerking. Ook warmtekrachtkoppeling, stadsverwarming en "
                    "maatregelen voor reeds geldende EU-normen vallen buiten dit thema."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Energie-efficiëntie (art. 38 AGVV): Voorwaarden & Grenzen",
                    "subheading": "Streng afgebakend tegen fossiele lock-in en verplichte normen",
                    "items": [
                        {"label": "Bestaand vs. Uitbreiding", "value": "Lager verbruik / eenheid", "note": "Bij nieuwbouw ook absolute CO₂-daling in NL in 2030 vereist", "tone": "primary"},
                        {"label": "Fossiele uitsluiting", "value": "Verboden", "note": "Geen aardgasketels, gasbranders of fossiele ovens", "tone": "error"},
                        {"label": "Reeds geldende EU-norm", "value": "Geen subsidie", "note": "Toekomstige aangenomen norm? Afronding >= 18 mnd vóór ingang!", "tone": "warning"},
                    ],
                    "callout": "WKK en stadsverwarming zijn uitgesloten onder Thema 1 (Energy Efficiency).",
                },
            },
            {
                "title": "3. Thema 2: Circulaire Economie & Recycling (art. 47)",
                "durationSec": 80,
                "citation": "Handleiding VEKI (april 2026), §2.2 (Circulaire economie)",
                "spokenText": (
                    "Thema twee ondersteunt de circulaire economie met veertig procent basissubsidie, oplopend "
                    "tot zestig procent voor kleinbedrijven. Subsidiabel zijn investeringen voor het voorkomen of "
                    "beperken van afval, decontaminatie, hoogwaardig sorteren en recycling van materialen of "
                    "reststromen van de aanvrager of derden. Maar opgelet: installaties voor afvalverwijdering of "
                    "verbranding om energie op te wekken zijn strikt uitgesloten. Ook maatregelen uit verplichte "
                    "uitgebreide producentenverantwoordelijkheid of EU-breed al rendabele technieken krijgen geen cent."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Circulaire Economie (art. 47 AGVV): Wat mag wel en niet?",
                    "subheading": "Alleen hoogwaardige materiaalkringloop met bewezen CO₂-winst",
                    "items": [
                        {"label": "Toegestane activiteiten", "value": "Preventie & Recycling", "note": "Voorbereiding hergebruik, decontaminatie en grondstofherwinning", "tone": "success"},
                        {"label": "Afval-naar-energie", "value": "Uitgesloten", "note": "Geen afvalverwijdering of opwek uit afvalverbranding", "tone": "error"},
                        {"label": "Wettelijke UPV / EU-norm", "value": "Uitgesloten", "note": "Kosten onder uitgebreide producentenverantwoordelijkheid blijven eigen last", "tone": "warning"},
                    ],
                    "callout": "Toon aan dat het circulaire proces leidt tot aantoonbare keten-CO₂-reductie zonder extra afval.",
                },
            },
            {
                "title": "4. Thema 3: Lokale Infrastructuur (Warmte & Waterstof)",
                "durationSec": 80,
                "citation": "Handleiding VEKI (april 2026), §2.2 & §4.1 (Lokale infra)",
                "spokenText": (
                    "Het derde thema richt zich op lokale infrastructuurvoorzieningen voor afvalwarmte en "
                    "waterstof, onder artikelen 36, 46 en 56 van de AGVV. Denk aan leidingen voor industriële "
                    "stoom of warm water naar omliggende bedrijven of energie-efficiënte stadsverwarming met "
                    "minstens vijftig procent afvalwarmte. Belangrijke beperkingen: afnemersapparatuur en "
                    "waterstofproductie zelf vallen erbuiten, tankinfrastructuur en havens zijn uitgesloten, "
                    "waterstof moet uit elektriciteit komen met zeventig procent broeikasgasreductie, én "
                    "exploitatiewinst wordt afgetrokken van het financieringstekort."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Lokale Infrastructuur: Strikte Scope & Maxima",
                    "subheading": "Alleen transmissie/distributie tussen leverancier en afnemer",
                    "items": [
                        {"label": "Specifieke infra / opslag", "value": "Max. €25 mln", "note": "Warmte- of waterstofleiding tussen aanbieder en afnemer", "tone": "primary"},
                        {"label": "Openbare H₂-infra", "value": "Max. €11 mln", "note": "Geen tankstations, haven- of luchtvaartinfra", "tone": "warning"},
                        {"label": "Exploitatiewinstaftrek", "value": "Verplicht", "note": "Prognose op getekende contracten of terugvordering", "tone": "error"},
                        {"label": "Waterstof-eis (art. 36/56)", "value": ">= 70% BKG-reductie", "note": "T.o.v. 94 g CO₂eq/MJ en geproduceerd uit elektriciteit", "tone": "success"},
                    ],
                    "callout": "Afnemerapparatuur (zoals branders of warmtewisselaars bij afnemer) valt buiten Thema 3.",
                },
            },
            {
                "title": "5. Thema 4: Overige CO₂-Reductie (art. 36 AGVV)",
                "durationSec": 80,
                "citation": "Handleiding VEKI (april 2026), §2.2 & Bijlage 1",
                "spokenText": (
                    "Thema vier is vaak het financiële goudmijntje voor industriële klanten: Overige "
                    "CO₂-reducerende maatregelen onder artikel 36 van de AGVV, met veertig procent basis voor "
                    "grootbedrijf tot zestig procent voor kleinbedrijf. Hieronder vallen proceselektrificatie, "
                    "industriële warmtepompen en het afvangen van niet-CO₂ broeikasgassen zoals lachgas, methaan "
                    "of F-gassen volgens bijlage één. Let wel scherp op de grenzen: pure zon- en windprojecten "
                    "onder artikel 41, én CO₂-afvang en opslag zoals CCS en blauwe waterstof zijn uitgesloten."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Overige CO₂-Reducerende Maatregelen (art. 36 AGVV)",
                    "subheading": "40% basis — hogere steun dan Energie-efficiëntie",
                    "items": [
                        {"label": "Proceselektrificatie & Warmtepomp", "value": "40% – 60% steun", "note": "Vervangen aardgas door elektrische warmte/ovens", "tone": "success"},
                        {"label": "Niet-CO₂ broeikasgassen", "value": "Bijlage 1 factoren", "note": "Afvang/reductie CH₄, N₂O, HFK's omgerekend naar CO₂-eq", "tone": "primary"},
                        {"label": "Uitgesloten in gehele VEKI", "value": "CCS, Zon/Wind, Blauwe H₂", "note": "Art. 41 zon/wind hoort in SDE++; CCS is expliciet uitgesloten", "tone": "error"},
                    ],
                    "callout": "Geen afwenteling toegestaan: emissiereductie mag niet simpelweg verplaatsen naar een andere sector.",
                },
            },
            {
                "title": "6. Beslisboom: Welk Thema Kies Je?",
                "durationSec": 80,
                "citation": "Handleiding VEKI (april 2026), §2.1–2.2",
                "spokenText": (
                    "Hoe kiest u in de praktijk het optimale thema? Stel vier snelle vragen. Eén: gaat het om "
                    "materiaalrecycling of afvalpreventie zonder energieverbranding? Kies Circulaire economie voor "
                    "veertig procent basis. Twee: bouwt de klant een leidingnet voor restwarmte of hernieuwbare "
                    "waterstof? Kies Lokale infra tot vijftig procent op het financieringstekort. Drie: wordt "
                    "fossiel vervangen door elektriciteit of verdwijnen andere broeikasgassen? Toets eerst Overige "
                    "CO₂-reductie voor veertig procent. Vier: blijft het puur procesbesparing? Dan is Energie-efficiëntie uw route."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Beslisboom VEKI-Themakeuze (van hoog naar laag)",
                    "subheading": "Altijd eerst controleren op thema-uitsluitingen en 18-mnd EU-normen",
                    "items": [
                        {"label": "Stap 1: Externe pijplijn / netwerk?", "value": "Lokale Infra (50%)", "note": "Alleen transport/distributie; exploitatiecontracten nodig", "tone": "warning"},
                        {"label": "Stap 2: Afval -> Grondstof / Recycling?", "value": "Circulair (40%)", "note": "Geen energieterugwinning of UPV-verplichting", "tone": "success"},
                        {"label": "Stap 3: Brandstofswitch / Elektrificatie?", "value": "Overige CO₂ (40%)", "note": "Check hogere steun t.o.v. Energie-efficiëntie", "tone": "primary"},
                        {"label": "Stap 4: Pure energiebesparing?", "value": "Energie-efficiëntie (30%)", "note": "Lager energieverbruik per producteenheid", "tone": "neutral"},
                    ],
                    "callout": "Twijfel tussen art. 36 en art. 38? Leg de scope vóór indiening voor via RVO-projectidee.",
                },
            },
        ],
        "quiz": [
            {
                "question": "Wat is het basis-subsidiepercentage voor een middelgroot bedrijf (+10% MKB-opslag) onder het thema Circulaire Economie (art. 47 AGVV)?",
                "options": [
                    "30% van de meerkosten",
                    "40% van de meerkosten",
                    "50% van de meerkosten",
                    "60% van de meerkosten",
                ],
                "correct": 2,
                "explanation": "Thema Circulaire Economie kent een basispercentage van 40% voor grootbedrijf, plus 10%-punt MKB-opslag voor middelgrote ondernemingen = 50%.",
                "citation": "Handleiding VEKI (april 2026), §4.2",
            },
            {
                "question": "Welke van de onderstaande investeringen is wél subsidiabel onder het VEKI-thema Lokale infrastructuurvoorzieningen?",
                "options": [
                    "Een openbaar waterstoftankstation langs de snelweg",
                    "Een industriële stoomleiding om restwarmte van fabriek A naar fabriek B te transporteren",
                    "De aanschaf van een nieuwe warmtewisselaar bij de afnemende fabriek zelf",
                    "Een elektrolyser voor de productie van groene waterstof",
                ],
                "correct": 1,
                "explanation": "Thema Lokale infra dekt alleen transmissie- en distributie-infrastructuur (zoals stoom- of warmwaterleidingen op basis van industriële afvalwarmte), geen productie, tankstations of afnemersapparatuur.",
                "citation": "Handleiding VEKI (april 2026), §2.2 (Lokale infra)",
            },
            {
                "question": "Een bedrijf moet over 12 maanden voldoen aan een reeds vastgestelde EU-milieunorm en wil daarom nu een investering met VEKI subsidiëren. Mag dat?",
                "options": [
                    "Ja, zolang de norm vandaag nog niet van kracht is",
                    "Nee, bij aangenomen maar nog niet geldende Unienormen moet de investering minstens 18 maanden vóór inwerkingtreding worden uitgevoerd",
                    "Ja, mits de investering meer dan €1 miljoen bedraagt",
                    "Alleen onder het thema Energie-efficiëntie voor kleinbedrijven",
                ],
                "correct": 1,
                "explanation": "Voor investeringen om te voldoen aan reeds aangenomen maar nog niet geldende Unienormen geldt de voorwaarde dat de investering minstens 18 maanden vóór ingang van de norm is uitgevoerd.",
                "citation": "Handleiding VEKI (april 2026), §2.2",
            },
            {
                "question": "Waarom is het strategisch belangrijk om bij proceselektrificatie het thema 'Overige CO₂-reducerende maatregelen' (art. 36) te toetsen vóór 'Energie-efficiëntie' (art. 38)?",
                "options": [
                    "Omdat art. 36 een basistarief van 40% kent versus 30% bij art. 38",
                    "Omdat bij art. 36 geen TVT > 5 jaar geldt",
                    "Omdat art. 36 ook gasketels toelaat",
                    "Omdat onder art. 36 geen EML-verklaring nodig is",
                ],
                "correct": 0,
                "explanation": "Onder Overige CO₂-reductie (art. 36 AGVV) is het basistarief 40% (tot 60% voor kleinbedrijf), tegenover 30% (tot 50%) bij Energie-efficiëntie (art. 38).",
                "citation": "Handleiding VEKI (april 2026), §4.2",
            },
            {
                "question": "Welke technologieën zijn expliciet uitgesloten in het thema Circulaire Economie (art. 47 AGVV)?",
                "options": [
                    "Mechanische en chemische recycling van kunststoffen",
                    "Decontaminatie en hergebruik van industriële reststromen",
                    "Afvalverwijdering, afvalverbranding voor energieproductie en wettelijk verplichte producentenverantwoordelijkheid (UPV)",
                    "Gescheiden inzameling en voorbehandeling voor materiaalrecycling",
                ],
                "correct": 2,
                "explanation": "VEKI ondersteunt onder art. 47 AGVV materiaalhergebruik en afvalpreventie, maar sluit energieterugwinning uit afval, afvalverwijdering en verplichte UPV-verplichtingen uit.",
                "citation": "Handleiding VEKI (april 2026), §2.2 (Circulaire economie)",
            },
            {
                "question": "Een bedrijf wil via VEKI €8 miljoen aanvragen voor het afvangen van eigen proces-CO₂ om dit permanent ondergronds op te slaan (CCS). Wat is uw advies?",
                "options": [
                    "Indienen onder Overige CO₂-reductie voor 40% subsidie",
                    "Afwijzen voor VEKI: CCS en blauwe waterstof zijn expliciet uitgesloten; wijs de klant op de SDE++",
                    "Indienen onder Lokale infrastructuur (art. 46)",
                    "Indienen onder Circulaire economie als hergebruik van koolstof",
                ],
                "correct": 1,
                "explanation": "Projecten voor CO₂-afvang, -opslag (CCS) en blauwe waterstof zijn uitgesloten van VEKI en behoren tot het domein van de SDE++.",
                "citation": "RVO.nl/veki; Handleiding VEKI (april 2026), §2.2",
            },
        ],
        "onePager": [
            {"title": "Energie-efficiëntie (art. 38)", "body": "30% groot | 40% middelgroot | 50% klein over meerkosten. Verlaagt energieverbruik per eenheid product; geen fossiele ketels/fornuizen."},
            {"title": "Circulair / Recycling (art. 47)", "body": "40% groot | 50% middelgroot | 60% klein. Voor afvalpreventie en materiaalhergebruik; geen afval-naar-energie of verplichte UPV."},
            {"title": "Lokale Infra (art. 36/46/56)", "body": "50% groot | 60% middelgroot | 70% klein op financieringstekort (minus exploitatiewinst!). Max €25M (opslag/infra) of €11M (openbare H₂)."},
            {"title": "Overige CO₂ (art. 36)", "body": "40% groot | 50% middelgroot | 60% klein. Voor proceselektrificatie, warmtepompen en niet-CO₂ broeikasgassen (bijlage 1)."},
            {"title": "Exploitatiewinst Infra", "body": "Bij warmte-/waterstofinfra wordt verwachte exploitatiewinst in mindering gebracht via afnamecontracten of terugvorderingsmechanisme."},
            {"title": "Harde Uitsluitingen", "body": "Zon/wind (art. 41 AGVV), CCS, blauwe waterstof, tankstations, haven-/luchtvaartinfra en fossiele installaties zijn uitgesloten."},
            {"title": "EU-Normen & 18-Mnd Regel", "body": "Geldende EU-normen krijgen geen steun; bij toekomstige aangenomen normen moet afronding >= 18 maanden vóór ingang liggen."},
            {"title": "Waterstof-Voorwaarde", "body": "Alleen H₂ geproduceerd uit elektriciteit met >= 70% BKG-reductie t.o.v. 94 g CO₂eq/MJ komt onder art. 36/56 in aanmerking."},
        ],
    },
    {
        "id": 70,
        "code": "Module 70",
        "scheme": "VEKI",
        "track": "VEKI Kader, Doelgroep & Thema's",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst (VOORAF)",
        "title": "Bewezen Techniek (TRL 8–9) vs. DEI+ Demonstratie: De Juiste Regeling Kiezen",
        "durationSec": 450,
        "durationLabel": "7:30",
        "estManualReadMin": 60,
        "teams": ["Industrie", "Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Stcrt. 2026, 15135 (§2.2); RVO Handleiding VEKI (april 2026), §1 & §3.1; RVO DEI+ afbakening",
        "legalBasis": "RNES Titel 4.6 (VEKI) vs. RNES Titel 4.2 §4.2.10 (DEI+ Energie-innovatie)",
        "context": {
            "policyWhy": (
                "Staatscourant 2026, 15135 markeert de beleidsmatige estafette tussen DEI+ en VEKI: waar DEI+ "
                "(Titel 4.2 Energie-innovatie) het technische ontwikkel- en demonstratierisico afdekt voor "
                "innovaties (TRL 5–8), vangt VEKI (Titel 4.6) de directe vervolgfase op voor bewezen "
                "technologieën (TRL 8–9) die in Nederland door hoge uitrolkosten nog niet binnen vijf jaar renderen."
            ),
            "clientSignals": [
                '"Onze machinebouwer bouwt dit type elektrische pyrolyse-oven voor het eerst op industriële schaal ter wereld." → Stop voor VEKI! Zonder 3 praktijkreferenties is het technisch risico te hoog; kies DEI+ Demonstratie of Pilot.',
                '"We willen eerst een haalbaarheidsonderzoek doen naar de beste warmtepomp-configuratie." → Let op: studies zijn uitgesloten van VEKI; stuur eerst door naar TSE Industrie Studies (STUDI) voordat de VEKI-investering volgt.',
                '"Deze techniek draait al in zes fabrieken in Duitsland, maar is in Nederland nog duur." → Ideaal VEKI-profiel! Bewezen TRL 8–9 (minimaal 3 toepassingen), laag technisch risico, hoge capex-drempel.',
                '"We combineren een standaard warmtepomp met een experimenteel membraanfilter dat we zelf hebben bedacht." → Hybride risico! RVO toetst de volledige keten: breek het innovatieve deel af richting DEI+ of WBSO/MIT.',
                '"Hoe weet ik zeker of RVO onze 3 referenties als voldoende vergelijkbaar accepteert?" → Check schaalgrootte, procescondities en emissiereductie; bij afwijking in schaal of grondstof vraagt RVO door of verwijst naar DEI+.',
                '"Kunnen we niet voor hetzelfde project zowel DEI+ als VEKI aanvragen als backup?" → Nooit voor dezelfde kosten dubbelen; bepaal op basis van het Technology Readiness Level en risicoprofiel één hoofdroute vóór bestelling.',
            ],
            "practiceCases": [
                {
                    "label": "Casus A — 3 Buitenlandse referenties kwalificeren voor VEKI (TRL 9)",
                    "title": "Mechanische damprecompressie op basis van bestaande Duitse installaties",
                    "sector": "Voedingsmiddelenindustrie (SBI 10.89, Middelgroot bedrijf)",
                    "investment": "€1.850.000 meerkosten; TVT = 6,4 jaar; 4 referentiefabrieken in EU op gelijke schaal",
                    "calculation": "Thema Overige CO₂ (40% + 10% MKB = 50%): €925.000 VEKI-subsidie op volgorde van binnenkomst",
                    "outcome": "Snelle beschikking binnen 8 weken zonder tenderconcurrentie dankzij vier goed gedocumenteerde industriële referentie-installaties.",
                },
                {
                    "label": "Casus B — Eerste opschaling van nieuw membraanproces (TRL 7 -> DEI+)",
                    "title": "Nieuw katalytisch terugwinproces met slechts één laboratoriumopstelling",
                    "sector": "Fijnchemie (SBI 20.59, Kleinbedrijf)",
                    "investment": "€2.200.000 totaal; geen industriële referenties, aanzienlijk technisch faalrisico",
                    "calculation": "VEKI wijst af op TRL < 8; in DEI+ Demonstratie geldt innovatiebeoordeling en tot 45–60% steun voor demo-opstelling",
                    "outcome": "Adviseur pivoteert vóór indiening naar DEI+, voorkomt 12 weken vertraging en haalt innovatiesubsidie binnen.",
                },
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Referentie-installaties op te kleine schaal of in het laboratorium opvoeren",
                    "risk": "RVO eist minimaal drie vergelijkbare industriële toepassingen; pilotopstellingen of proeffabrieken op 1/10e schaal tellen niet als bewezen TRL 8–9 in VEKI.",
                    "recovery": "Verzamel vooraf van de leverancier drie concrete industriële klantreferenties (locatie, jaar ingebruikname, capaciteit en draaiuren) voordat u de VEKI-route kiest.",
                },
                {
                    "rank": "#2",
                    "title": "Een prototype verkopen als bewezen om de DEI+-tender te omzeilen",
                    "risk": "Sommige klanten proberen via VEKI sneller geld te krijgen dan via een DEI+-tender, maar RVO-technologen prikken bij de beoordeling van de technische risicoanalyse direct door een TRL 6–7 concept heen.",
                    "recovery": "Kies eerlijk op basis van TRL: moet u nog testen of de technologie onder industriële productiecondities werkt? Kies DEI+.",
                },
                {
                    "rank": "#3",
                    "title": "TSE Industrie Studies (STUDI) en VEKI door elkaar halen in de fasering",
                    "risk": "Engineering- en voorstudies los aanvragen in VEKI mag niet; omgekeerd mag u na een STUDI-haalbaarheidsstudie niet vergeten de bestelstop te bewaren voor de latere VEKI-aanvraag.",
                    "recovery": "Positioneer STUDI (Stcrt. 2026, 15135) strak als voorfase zónder aankoopverplichting, en dien pas ná afronding van de studie de VEKI-investeringsaanvraag in.",
                },
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. TRL- & referentie-audit (de 3-referentieregel)",
                    "detail": "Vraag de leverancier om minimaal drie draaiende industriële referenties op vergelijkbare schaal en procescondities met aantoonbare praktijkuren.",
                },
                {
                    "step": "2. Risicoprofiel wegen: technisch vs. financieel",
                    "detail": "Ligt de drempel bij technisch risico/R&D (kies DEI+), of ligt die puur bij capex en TVT > 5 jaar bij bewezen techniek (kies VEKI)?",
                },
                {
                    "step": "3. Vergelijk verdeelmechanisme en steunplafond",
                    "detail": "Weeg VEKI (volgorde binnenkomst, max €30M, TVT > 5 jr) af tegen DEI+ (tender/rangschikking, lagere max-bedragen, geen strikte >5 jr TVT-drempel) en SDE++ (12–15 jr OPEX).",
                },
                {
                    "step": "4. Fasering vastleggen met STUDI of EIA als vangnet",
                    "detail": "Gebruik bij vooronderzoek TSE Industrie Studies (STUDI), en leg bij afbakening tussen innovatie en standaardvervanging de knip duidelijk vast in de begroting.",
                },
            ],
            "nlBestPractice": (
                "Vraag bij de allereerste technische kick-off altijd het '3-referentieblad' van de machineleverancier op: "
                "kan de leverancier binnen één week drie vergelijkbare draaiende installaties benoemen, dan is het VEKI; "
                "zo niet, bespaar uzelf een afwijzing en schakel direct door naar DEI+."
            ),
            "stackingLinks": [
                {
                    "label": "Verdiep u in het complete DEI+-kader voor pilot- en demonstratieprojecten",
                    "relation": "Alternatief",
                    "targetModuleId": 81,
                },
                {
                    "label": "Bekijk de directe vergelijkingstabel DEI+ versus VEKI",
                    "relation": "Alternatief",
                    "targetModuleId": 91,
                },
                {
                    "label": "Toets het gekozen VEKI-thema op specifieke uitsluitingen",
                    "relation": "Vervolgstap",
                    "targetModuleId": 69,
                },
            ],
        },
        "scenes": [
            {
                "title": "1. De Estafette tussen DEI+ en VEKI (Stcrt. 2026, 15135)",
                "durationSec": 75,
                "citation": "Staatscourant 2026, 15135 (§2.2); Handleiding VEKI (april 2026), §1",
                "spokenText": (
                    "In de Nederlandse klimaatsubsidies vormen DEI+ en VEKI twee opeenvolgende schakels. "
                    "Staatscourant 2026 nummer 15135 verwoordt het haarscherp: innovatieve projecten met technisch "
                    "risico horen thuis in de DEI+ onder titel Energie-innovatie. Zodra een innovatie zich in de "
                    "praktijk heeft bewezen, maar de uitrol nog wordt geremd door hoge investeringskosten en een "
                    "lange terugverdientijd, neemt VEKI het stokje over. Verkeerd kiezen tussen die twee leidt "
                    "onherroepelijk tot een inhoudelijke afwijzing bij RVO."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "VEKI vs. DEI+: De Juiste Regeling op het Juiste Moment",
                    "subheading": "Stcrt. 2026, 15135 — Afbakening tussen bewezen uitrol en innovatie",
                    "items": [
                        {"label": "VEKI (TRL 8–9)", "value": "Bewezen / Marktrijp", "note": "Laag technisch risico; min. 3 industriële toepassingen", "tone": "success"},
                        {"label": "DEI+ (TRL 5–8)", "value": "Pilot & Demonstratie", "note": "Nieuw voor Nederland/sector; technisch testrisico", "tone": "primary"},
                        {"label": "TSE Studies (STUDI)", "value": "Voorstudie", "note": "Haalbaarheidsstudie vóór DEI+ of VEKI-investering", "tone": "neutral"},
                        {"label": "SDE++ (OPEX)", "value": "Exploitatiesteun", "note": "12–15 jaar opwek-/reductiecontract per eenheid", "tone": "warning"},
                    ],
                    "callout": "VEKI = financieel risico (TVT > 5 jr) overbruggen; DEI+ = technisch innovatierisico delen.",
                },
            },
            {
                "title": "2. De 3-Referentie-Eis voor Bewezen Techniek",
                "durationSec": 75,
                "citation": "Handleiding VEKI (april 2026), §3.1; EIFFEL / RVO praktijk",
                "spokenText": (
                    "Hoe bewijst u bij RVO dat een technologie marktrijp is op TRL acht of negen? De praktische "
                    "vuistregel in de VEKI is dat de techniek zich al in ten minste drie soortgelijke industriële "
                    "toepassingen moet hebben bewezen. Dat betekent dat u in het projectplan concrete "
                    "referentieprojecten benoemt met vergelijkbare capaciteit, temperatuur, druk en inputstromen. "
                    "Een pilotopstelling in een universiteitslab of één kleinschalig prototype in een schuur "
                    "is onvoldoende en wijst direct richting DEI+."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Wat accepteert RVO als 'Bewezen Techniek'?",
                    "subheading": "Concreet bewijs in het Model projectplan VEKI",
                    "items": [
                        {"label": "Minimaal 3 praktijktoepassingen", "value": "TRL 8–9 vereist", "note": "Draaiende industriële installaties (in NL of buitenland)", "tone": "success"},
                        {"label": "Vergelijkbare schaal & proces", "value": "Match op condities", "note": "Opschaling x10 vanaf proefopstelling geldt als niet bewezen", "tone": "warning"},
                        {"label": "Geen onderzoeksdoel", "value": "Commerciële uitrol", "note": "Installatie moet direct productief en betrouwbaar draaien", "tone": "primary"},
                    ],
                    "callout": "Vraag altijd referentie-overzichten op bij de OEM/leverancier voordat u VEKI optuigt.",
                },
            },
            {
                "title": "3. Vergelijkingsmatrix: VEKI vs. DEI+ vs. SDE++",
                "durationSec": 75,
                "citation": "RVO.nl/veki; RVO.nl/dei; Handleiding VEKI §1",
                "spokenText": (
                    "Naast het innovatiegehalte verschillen de verdelings- en financiële spelregels flink. VEKI "
                    "verdeelt op volgorde van binnenkomst met maximaal dertig miljoen per project en eist een "
                    "terugverdientijd langer dan vijf jaar. DEI+ kent vaak tender- of rangschikkingscriteria "
                    "waarbij innovatiewaarde en CO₂-reductie concurreren, maar stelt geen harde vijfjaarstvt-grens. "
                    "En waar VEKI directe cash geeft op de aanschafkosten, keert de SDE++ vijftien jaar lang "
                    "exploitatiesubsidie uit per megawattuur of ton CO₂."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Keuzematrix: Welke regeling past bij het knelpunt?",
                    "subheading": "Drie knelpunten, drie verschillende RVO-instrumenten",
                    "items": [
                        {"label": "Hoge capex + bewezen techniek + TVT > 5 jr", "value": "Kies VEKI", "note": "30–70% meerkosten; volgorde binnenkomst; max €30M", "tone": "success"},
                        {"label": "Nieuwe aanpassing / opschaling / eerste in NL", "value": "Kies DEI+", "note": "Pilot/demo met technisch testrisico; geen >5 jr TVT-eis", "tone": "primary"},
                        {"label": "Standaardtechniek met hoge energiekosten-gap", "value": "Kies SDE++", "note": "12–15 jaar OPEX-steun; let op basislast & vergunningen", "tone": "warning"},
                    ],
                    "callout": "Vooronderzoek naar deze keuze? Kijk eerst naar TSE Industrie Studies (STUDI)!",
                },
            },
            {
                "title": "4. Rekencasus: Dezelfde Klant, Twee Routes",
                "durationSec": 75,
                "citation": "Praktijkvergelijking VEKI vs. DEI+ 2026",
                "spokenText": (
                    "Kijken we naar een concrete afweging uit de adviespraktijk. Een fijnchemiebedrijf wil een "
                    "oplosmiddel-terugwinunit plaatsen van twee komma twee miljoen euro. Is het een beproefde "
                    "destillatie-unit die al bij vier fabrieken in Europa draait met een terugverdientijd van "
                    "zes komma vijf jaar? Dan scoort u via VEKI betrouwbaar veertig tot zestig procent subsidie "
                    "zonder tenderconcurrentie. Betreft het echter een nieuw keramisch membraan dat nog nergens "
                    "op industriële schaal is getest, dan voorkomt DEI+ een afwijzing."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Casusvergelijking: Membraan-innovatie vs. Bewezen Unit (€2,2 mln)",
                    "subheading": "Hoe TRL en referenties de regelingkeuze bepalen",
                    "items": [
                        {"label": "Route 1: Bewezen destillatie (4 ref.)", "value": "VEKI (TRL 9)", "note": "Kleinbedrijf 60% of Groot 40% op meerkosten; geen ranking", "tone": "success"},
                        {"label": "Route 2: Nieuw keramisch membraan", "value": "DEI+ Demo (TRL 7)", "note": "Innovatierisico afgedekt; voorkomt TRL-afwijzing in VEKI", "tone": "primary"},
                        {"label": "Foutieve mix in één dossier", "value": "Afwijsrisico", "note": "Splits experimentele R&D (DEI+/WBSO) van bewezen uitrol", "tone": "error"},
                    ],
                    "callout": "Check bij hybride lijnen altijd welk deel bewezen is en welk deel echt nieuw wordt getest.",
                },
            },
            {
                "title": "5. Valkuilen bij Grensgevallen & Hybride Projecten",
                "durationSec": 75,
                "citation": "Handleiding VEKI (april 2026), §3.3 & Bijlage 2",
                "spokenText": (
                    "De grootste valkuil bij het kiezen tussen VEKI en DEI+ ontstaat bij zogenaamde hybride "
                    "investeringen: een klant koopt grotendeels bewezen installaties, maar zet er één "
                    "experimentele voorzuivering vóór die cruciaal is voor de werking. Als dat experimentele "
                    "onderdeel uitvalt, staat de hele investering stil, waardoor RVO het totale project als "
                    "onvoldoende bewezen beoordeelt. Ook het verwarren van een haalbaarheidsstudie met "
                    "engineering in VEKI leidt geregeld tot discussie."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Valkuilen op het snijvlak van TRL 7 en TRL 8",
                    "subheading": "Voorkom vertraging door verkeerd regelingloket",
                    "items": [
                        {"label": "1. Onbewezen schakel in keten", "value": "Ketenrisico", "note": "Één ongeteste unit besmet de bewezenheid van het geheel", "tone": "error"},
                        {"label": "2. Kijken naar alleen TRL-marketing", "value": "Leveranciersclaim", "note": "Verifieer de 3 referenties zelf met plaats en capaciteit", "tone": "warning"},
                        {"label": "3. Dubbel indienen", "value": "Verbod op dubbele steun", "note": "Kies één regeling per bedrijfsmiddel of splits helder", "tone": "neutral"},
                    ],
                    "callout": "Bewijs van marktrijpheid komt uit draaiuren bij klanten, niet uit de verkoopbrochure.",
                },
            },
            {
                "title": "6. Stappenplan: Van Intake naar Juiste Loket",
                "durationSec": 75,
                "citation": "Stcrt. 2026, 15135; RVO Projectideeformulier",
                "spokenText": (
                    "Gebruik voor elke industriële innovatie- of verduurzamingscase ons vaste vierstappenprotocol. "
                    "Stap één: toets de drie referenties en bepaal het werkelijke TRL-niveau. Stap twee: check "
                    "de terugverdientijd en de omvang van het eigen financieringsgat. Stap drie: toets bij een "
                    "grensgeval vrijblijvend het projectidee bij RVO, want dezelfde RVO-adviseurs kennen zowel "
                    "DEI+ als VEKI en geven binnen enkele dagen richting. Stap vier: zet het dossier pas in de "
                    "steigers nadat de regelingkeuze definitief is bevestigd."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Adviesprotocol VEKI vs. DEI+ Keuze",
                    "subheading": "Altijd vooraf de technische en financiële fit toetsen",
                    "items": [
                        {"label": "1. Leveranciersaudit (3 referenties)", "value": "TRL 8–9 check", "note": "Vraag bedrijfsnamen, jaartallen en procescapaciteit op", "tone": "primary"},
                        {"label": "2. Knelpuntanalyse", "value": "Risico vs. Capex", "note": "Technisch faalrisico = DEI+; TVT > 5 jr bewezen = VEKI", "tone": "success"},
                        {"label": "3. RVO Projectidee toetsen", "value": "Gratis loketcheck", "note": "Laat RVO meedenken bij twijfel tussen VEKI en DEI+", "tone": "warning"},
                        {"label": "4. Regeling vastklikken", "value": "Vóór bestelling", "note": "Bewaar bestelstop voor zowel DEI+ als VEKI", "tone": "neutral"},
                    ],
                    "callout": "In Track 2 duiken we diep in het TVT-Excel model, de meerkosten en de EML-toets.",
                },
            },
        ],
        "quiz": [
            {
                "question": "Hoeveel vergelijkbare industriële praktijktoepassingen hanteert de praktijk als richtlijn om bij VEKI aan te tonen dat een techniek bewezen (TRL 8–9) is?",
                "options": [
                    "Minstens 1 laboratoriumopstelling",
                    "Minstens 3 vergelijkbare industriële toepassingen in de praktijk",
                    "Minstens 25 verkochte eenheden binnen de EU",
                    "Er gelden geen referentie-eisen als er een CE-markering is",
                ],
                "correct": 1,
                "explanation": "Voor VEKI moet de technologie zich bewezen hebben in soortgelijke industriële projecten; in de praktijk wordt getoetst op minimaal drie draaiende industriële toepassingen.",
                "citation": "RVO Handleiding VEKI (april 2026), §3.1; EIFFEL VEKI-voorwaarden",
            },
            {
                "question": "Een bedrijf wil een innovatieve reactor testen die nog nergens ter wereld op fabrieksschaal draait. De terugverdientijd is bovendien onzeker. Welke regeling adviseert u?",
                "options": [
                    "VEKI onder Overige CO₂-reductie",
                    "DEI+ (Demonstratie Energie- en Klimaatinnovatie)",
                    "EIA Categorie A zonder melding",
                    "ISDE Zakelijk",
                ],
                "correct": 1,
                "explanation": "DEI+ (Titel 4.2 RNES) is specifiek bedoeld voor pilot- en demonstratieprojecten van innovaties die zich nog niet op industriële schaal hebben bewezen.",
                "citation": "Stcrt. 2026, 15135, §2.2; Handleiding VEKI §1",
            },
            {
                "question": "Wat is volgens Stcrt. 2026, 15135 het beleidsmatige verband tussen DEI+ en VEKI?",
                "options": [
                    "DEI+ en VEKI zijn identieke regelingen met verschillende loketten",
                    "DEI+ ondersteunt de innovatie-/demofase; VEKI sluit aan op de vervolgfase voor bewezen technieken met hoge uitrolkosten",
                    "VEKI gaat vooraf aan DEI+ voordat men mag testen",
                    "DEI+ vervangt VEKI vanaf 2026 volledig",
                ],
                "correct": 1,
                "explanation": "Zodra via innovatie/DEI+ is aangetoond dat een technologie werkt, ondersteunt VEKI de opschaling en uitrol van die bewezen technologieën in de industrie.",
                "citation": "Stcrt. 2026, 15135, §2.2",
            },
            {
                "question": "Een klant wil eerst €120.000 onderzoeken laten uitvoeren om te bepalen welke techniek het beste past. Kunt u die studie los via VEKI aanvragen?",
                "options": [
                    "Ja, voorbereidende studies tot 50% zijn altijd los aan te vragen in VEKI",
                    "Nee, voor studies voor duurzame industrie bestaat TSE Industrie Studies (STUDI); VEKI is alleen voor investeringen in activa",
                    "Ja, mits de klant een kleinbedrijf is",
                    "Alleen onder het thema Circulaire Economie",
                ],
                "correct": 1,
                "explanation": "VEKI subsidieert investeringen in materiële en immateriële activa (geen losse onderzoeksprojecten); voor studies is TSE Industrie Studies (STUDI, eveneens in Stcrt. 2026, 15135) ingericht.",
                "citation": "Stcrt. 2026, 15135, §2.1–2.2; Handleiding VEKI §4.3",
            },
            {
                "question": "Welke laagdrempelige RVO-voorziening adviseert u als u twijfelt of een installatie voldoende bewezen is voor VEKI of beter naar DEI+ kan?",
                "options": [
                    "Gewoon indienen en kijken wat de beschikking zegt",
                    "Het gratis invullen en voorleggen van het RVO-projectideeformulier",
                    "Eerst bestellen en tijdens de controle door de accountant toetsen",
                    "Alleen EIA aanvragen binnen 3 maanden",
                ],
                "correct": 1,
                "explanation": "Via het RVO-projectideeformulier toetsen adviseurs vrijblijvend de haalbaarheid, themapassing en of VEKI, DEI+ of een andere regeling beter aansluit.",
                "citation": "RVO.nl/veki (Toets uw projectidee); Handleiding VEKI §1",
            },
            {
                "question": "Waarin verschilt de beoordeling van de terugverdientijd (TVT) tussen VEKI en DEI+?",
                "options": [
                    "DEI+ vereist een TVT korter dan 2 jaar, VEKI korter dan 5 jaar",
                    "VEKI kent de keiharde eis dat de investering zonder subsidie een TVT > 5 jaar heeft; DEI+ hanteert innovatie- en projectcriteria zonder die strikte 5-jaars eis",
                    "Beide regelingen hanteren exact dezelfde TVT-grens van 5 jaar",
                    "Geen van beide regelingen kijkt naar de terugverdientijd",
                ],
                "correct": 1,
                "explanation": "VEKI vereist expliciet dat de terugverdientijd van de meerkosten zonder subsidie langer is dan 5 jaar, terwijl DEI+ zich richt op technisch innovatieve pilots en demonstraties.",
                "citation": "Handleiding VEKI (april 2026), §3.3 & §4.3",
            },
        ],
        "onePager": [
            {"title": "Kernverschil VEKI vs. DEI+", "body": "VEKI = marktrijpe, bewezen techniek (TRL 8–9, laag technisch risico). DEI+ = pilot/demonstratie van innovatie (TRL 5–8, hoog technisch risico)."},
            {"title": "De 3-Referentieregel", "body": "Bewijs marktrijpheid met minimaal 3 vergelijkbare industriële toepassingen (schaal, procescondities, draaiuren) in het projectplan."},
            {"title": "Estafette Stcrt. 2026, 15135", "body": "Eerst haalbaarheid (TSE Industrie Studies / STUDI), dan pilot/demo (DEI+), en daarna brede industriële uitrol bij lange TVT via VEKI."},
            {"title": "Verdeling & Concurrentie", "body": "VEKI: volgorde van binnenkomst (snelheid en volledigheid winnen). DEI+: doorgaans tender/rangschikking op inhoud en impact."},
            {"title": "Financiële Drempel", "body": "VEKI eist hard TVT > 5 jaar zonder subsidie en max €80/ton CO₂ over 15 jaar; DEI+ kent die harde 5-jaars drempel niet."},
            {"title": "Hybride Risico", "body": "Eén ongetest prototype-onderdeel in een verder bewezen lijn kan leiden tot VEKI-afwijzing. Splits R&D-delen af."},
            {"title": "SDE++ Afbakening", "body": "SDE++ vergoedt 12–15 jaar exploitatie (OPEX) voor gestandaardiseerde opwek/reductie; VEKI is eenmalige directe CAPEX-cash."},
            {"title": "RVO Projectideeformulier", "body": "Gebruik bij grensgevallen vóór aanvraag altijd de vrijblijvende RVO-projectideetoets om loketkeuze te valideren."},
        ],
    },
])

MODULES.extend([
    {
        "id": 71,
        "code": "Module 71",
        "scheme": "VEKI",
        "track": "TVT-Model, Meerkosten & EML-Toets",
        "level": "Basis",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst (VOORAF)",
        "title": "Terugverdientijd (TVT) > 5 Jaar Zonder Subsidie: TVT-Excel Model & Nulscenario",
        "durationSec": 435,
        "durationLabel": "7:15",
        "estManualReadMin": 55,
        "teams": ["Alle teams", "Industrie"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Handleiding VEKI (april 2026), §3.3 & §4.3; RVO Excel-model Berekening terugverdientijd VEKI",
        "legalBasis": "RNES Titel 4.6 (art. 4.6.x); Kaderbesluit nationale EZK- en LNV-subsidies; AGVV stimulerend effect",
        "context": {
            "policyWhy": (
                "Maatregelen die zich binnen vijf jaar terugverdienen gelden in het Nederlandse klimaatbeleid als "
                "bedrijfseconomisch rendabel en vallen voor energie-intensieve bedrijven bovendien al onder de "
                "wettelijke energiebesparingsplicht. De VEKI is uitsluitend bedoeld om investeringen met een "
                "terugverdientijd boven vijf jaar over de drempel te trekken, gemeten in RVO's gestandaardiseerde "
                "TVT-Excelmodel ten opzichte van het nulscenario."
            ),
            "clientSignals": [
                '"Onze interne controller rekent met 4,6 jaar TVT inclusief VEKI-subsidie, dan zitten we toch onder de 5 jaar?" → Let op: RVO toetst de terugverdientijd ZONDER enige subsidie! Méér dan 5,0 jaar vóór subsidie is vereist.',
                '"We betalen dit jaar minder gasprijs door een oud contract, daardoor komt onze TVT op 6,2 jaar." → Check RVO-regels: hanteer de voorgeschreven RVO-energieprijzen of onderbouwde meerjarige contractprijzen, én let op dat EML-maatregelen altijd uitgesloten blijven ongeacht eigen prijzen.',
                '"Als we de onderhoudskosten weglaten en de besparing conservatief schatten, redden we de 5,1 jaar net." → Gevaarlijk! RVO-beoordelaars toetsen de technische én economische aannemelijkheid en rekenen direct door op reële parameters.',
                '"We hebben geen alternatieve machine, dus zetten we €0 bij het nulscenario." → Onderbouw altijd welk realistisch, gangbaar alternatief (dat aan milieunormen voldoet) u zonder subsidie zou kopen; alleen bij echte add-on zonder alternatief kan nulscenario €0 zijn.',
                '"Onze investering bespaart ook op afvalwaterheffing en ETS-rechten, moeten we dat meenemen in de baten?" → Ja! Alle jaarlijkse netto exploitatievoordelen (energie, grondstoffen, onderhoudsverschil en CO₂-heffing/ETS) horen in het TVT-model.',
                '"Met VEKI zakt onze TVT van 7,5 naar 4,2 jaar; weigert RVO dan?" → Nee! Het hele doel van VEKI is juist dat de TVT ná subsidie verbetert; alleen de TVT vóór subsidie moet strikt > 5,0 jaar zijn.',
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Solide TVT > 5 jaar zonder subsidie (Kunststofverwerker)",
                    "title": "Warmteterugwinning & elektrische persverwarming t.o.v. conventioneel systeem",
                    "sector": "Industrie (Kunststofproducten, SBI 22.29, Middelgroot)",
                    "investment": "Nieuwe installatie €1.600.000 minus referentie-investering €500.000 = €1.100.000 meerkosten",
                    "calculation": "Jaarlijkse netto energie- en onderhoudsbesparing: €165.000/jr -> TVT zonder subsidie = €1.100.000 / €165.000 = 6,67 jaar (> 5,0 jr)",
                    "outcome": "Goedgekeurd! Met 40% VEKI (€440.000) daalt netto eigen investering naar €660.000 en wordt de TVT mét subsidie 4,0 jaar.",
                },
                {
                    "label": "Casus B — Nulscenario onderschat -> TVT zakt onder 5 jaar (Metaalbewerker)",
                    "title": "Frequentiegeregelde compressoren + lekdetectie zonder realistische baten",
                    "sector": "Industrie (Metaalwaren, SBI 25.99, Kleinbedrijf)",
                    "investment": "Investering €420.000; referentie-investering €120.000 -> meerkosten €300.000",
                    "calculation": "Aanvrager rekende €55.000/jr besparing (TVT 5,45 jr), maar RVO corrigeert gas-/stroomtarief naar RVO-norm -> €68.000/jr besparing = TVT 4,41 jaar",
                    "outcome": "Afwijzing op grond van TVT <= 5 jaar én EML-overlap; advies: schuif direct door naar EIA (40% aftrek).",
                },
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Verkeerde richting denken: TVT mét subsidie toetsen in plaats van zónder subsidie",
                    "risk": "Adviseurs of CFO's rekenen soms de terugverdientijd ná aftrek van VEKI/EIA en schrikken van <5 jaar, óf omgekeerd: men vergeet dat eventuele baten uit ETS/CO₂-heffing of grondstofbesparing de TVT zonder subsidie onder 5 jaar duwen.",
                    "recovery": "Draai het RVO Excel-model 'Berekening terugverdientijd VEKI' volledig zonder subsidies, maar mét alle realistische jaarlijkse baten (energie, grondstoffen, CO₂-kosten en onderhoudsdelta).",
                },
                {
                    "rank": "#2",
                    "title": "Ongeloofwaardig nulscenario of vergeten vervangingsinvestering",
                    "risk": "Als een oude installatie aan het einde van haar levensduur is en hoe dan ook vervangen moet worden, is het nulscenario géén €0 maar de prijs van een gangbare nieuwe installatie.",
                    "recovery": "Onderbouw de referentie-investering met een reële richtprijs of offerte voor het gangbare alternatief dat voldoet aan geldende wettelijke normen.",
                },
                {
                    "rank": "#3",
                    "title": "Afwijkende Excel-sheet gebruiken in plaats van het verplichte RVO-format",
                    "risk": "Zelfgebouwde CFO-DCF-modellen met andere afschrijvingsregels of disconteringsvoeten leiden tot onvolledigheidsmeldingen en vertraging in de wachtrij.",
                    "recovery": "Gebruik te allen tijde het officiële RVO-bestand 'Berekening terugverdientijd VEKI.xlsx' van de actuele 2026-openstelling en sluit dit 1-op-1 aan op het Model Begroting.",
                },
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Nulscenario scherp definiëren",
                    "detail": "Stel vast welk gangbaar, wettelijk conform alternatief de klant zou kiezen zonder subsidie (end-of-life vervanging vs. add-on retrofit).",
                },
                {
                    "step": "2. Meerkosten vs. totale netto cashflow opstellen",
                    "detail": "Breng naast energiebesparing ook elektriciteitsmeerkosten (bij elektrificatie!), onderhoudsverschillen, grondstofbesparing en ETS/CO₂-heffing in kaart.",
                },
                {
                    "step": "3. RVO TVT-Excel vullen & stresstesten",
                    "detail": "Vul de officiële RVO TVT-Excel in met de geldende energieprijzen en test wat er gebeurt bij +10% energieprijs of -10% capex: blijft de TVT veilig boven 5,0 jaar?",
                },
                {
                    "step": "4. Consistentie tussen alle bijlagen borgen",
                    "detail": "Controleer dat de investeringsbedragen en energiekentallen in het TVT-Excel exact matchen met het Model Begroting, het CO₂-Rekenmodel en het Projectplan.",
                },
            ],
            "nlBestPractice": (
                "Doe bij elke grensgeval-TVT tussen 5,0 en 5,8 jaar vóór indiening een 'RVO-stresstest': reken met "
                "iets hogere energieprijzen en controleer of onderhoudsbesparingen of ETS-baten de TVT niet alsnog "
                "onder de 5,0 jaar trekken, want RVO wijst grensgevallen zonder clementie af."
            ),
            "stackingLinks": [
                {
                    "label": "Werk de referentie-investering en meerkostenbegroting in detail uit",
                    "relation": "Vervolgstap",
                    "targetModuleId": 72,
                },
                {
                    "label": "Toets direct of onderdelen van uw besparing onder de verplichte EML vallen",
                    "relation": "Vervolgstap",
                    "targetModuleId": 73,
                },
                {
                    "label": "Wat als de TVT toch net onder 5 jaar uitkomt? Bekijk de herstelstrategie",
                    "relation": "Alternatief",
                    "targetModuleId": 80,
                },
            ],
        },
        "scenes": [
            {
                "title": "1. De Harde 5-Jaars Terugverdientijd-Eis",
                "durationSec": 70,
                "citation": "Handleiding VEKI (april 2026), §3.3 & §4.3; RVO.nl/veki",
                "spokenText": (
                    "De allerbelangrijkste financiële poortwachter van de VEKI is de vijfjaarseis: zonder "
                    "subsidie moet de terugverdientijd van de meerkosten langer zijn dan vijf jaar. Het idee "
                    "achter deze regel is helder: investeringen die zich binnen vijf jaar vanzelf terugverdienen, "
                    "kan een bedrijf zelf financieren en zijn vaak zelfs al verplicht onder de Wet milieubeheer "
                    "of Omgevingswet. VEKI is daarom exclusief bestemd voor de moeilijke businesscases met een "
                    "terugverdientijd vanaf vijf komma één jaar."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "De TVT-Drempel in VEKI 2026",
                    "subheading": "Alleen meerkosten met een terugverdientijd > 5,0 jaar zonder subsidie",
                    "items": [
                        {"label": "Harde ondergrens TVT", "value": "> 5,0 jaar", "note": "Berekend ZONDER VEKI of andere subsidies", "tone": "warning"},
                        {"label": "TVT <= 5,0 jaar", "value": "Directe afwijzing", "note": "Ook bij 4,9 jaar volgt afwijzing (check EIA/ISDE)", "tone": "error"},
                        {"label": "Rekenbasis", "value": "Meerkosten vs. Nulscenario", "note": "Netto extra capex / netto jaarlijkse exploitatiebaten", "tone": "primary"},
                        {"label": "Verplicht format", "value": "TVT-Excel RVO", "note": "'Berekening terugverdientijd VEKI.xlsx'", "tone": "success"},
                    ],
                    "callout": "Na subsidie mag de TVT natuurlijk wél onder de 5 jaar zakken — dat is juist het doel!",
                },
            },
            {
                "title": "2. Het Nulscenario (Referentie-investering)",
                "durationSec": 75,
                "citation": "Handleiding VEKI (april 2026), §4.3",
                "spokenText": (
                    "In het RVO TVT-Excelmodel vergelijkt u uw duurzame project altijd met een realistisch "
                    "nulscenario: de referentie-investering. Stel dat een dertig jaar oude droogtrommel kapot "
                    "is en vervangen moet worden. Dan is het nulscenario géén nul euro, maar een nieuwe "
                    "conventionele gasgestookte droger die voldoet aan geldende normen. U zet alleen het verschil "
                    "in aanschafkosten af tegen het verschil in jaarlijkse energie-, onderhouds- en "
                    "emissiekosten tussen beide opties."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Hoe bepaalt u het juiste Nulscenario?",
                    "subheading": "Conventioneel alternatief dat voldoet aan geldende milieunormen",
                    "items": [
                        {"label": "Vervangingsinvestering", "value": "Gangbare nieuwe machine", "note": "Bijv. nieuwe gasketel met vergelijkbare productiecapaciteit", "tone": "primary"},
                        {"label": "Add-on / Energiebesparing", "value": "Vaak referentie €0 (indien zuiver extra)", "note": "Bijv. losse warmtewisselaar op bestaande lijn die doorloopt", "tone": "success"},
                        {"label": "Nieuwbouw / Uitbreiding", "value": "Standaard nieuwbouwfabriek", "note": "Moet voldoen aan minimale Nederlandse milieustandaarden", "tone": "warning"},
                    ],
                    "callout": "Onderbouw elk nulscenario met een marktconforme offerte of onafhankelijke kostenraming.",
                },
            },
            {
                "title": "3. Welke Cashflows Tellen Mee in het TVT-Excel?",
                "durationSec": 75,
                "citation": "RVO Excel-model Berekening terugverdientijd VEKI; Handleiding VEKI §4.3",
                "spokenText": (
                    "In het TVT-Excelmodel telt niet alleen de besparing op aardgas. RVO kijkt naar het totale "
                    "netto exploitatieverschil ten opzichte van het nulscenario. Dat betekent: bespaarde kuubs "
                    "gas minus extra verbruikte kilowatturen stroom bij elektrificatie, plus of min het verschil "
                    "in jaarlijks onderhoud, chemicaliën, grondstoffen en besparing op CO₂-heffing of EU-ETS. "
                    "Gebruik altijd reële bedrijfsspecifieke of door RVO gehanteerde energieprijzen en "
                    "documenteer uw aannames kristalhelder in de toelichting."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Componenten van de Jaarlijkse Exploitatie-Delta",
                    "subheading": "Alle directe baten én lasten meenemen in Berekening terugverdientijd VEKI",
                    "items": [
                        {"label": "Energiedelta (Gas vs. Elektra)", "value": "Netto besparing €/jr", "note": "Let op: bij warmtepomp stijgt stroomverbruik maar daalt gas", "tone": "primary"},
                        {"label": "OPEX & Onderhoudsverschil", "value": "+/- €/jr", "note": "Minder of juist meer servicekosten t.o.v. referentie", "tone": "neutral"},
                        {"label": "CO₂-heffing / EU-ETS / Afval", "value": "Vaak vergeten baat!", "note": "Vermeden ETS-rechten verkorten de TVT aanzienlijk", "tone": "warning"},
                    ],
                    "callout": "Vergeten ETS-baten of onjuiste energieprijzen leiden regelmatig tot herberekening door RVO.",
                },
            },
            {
                "title": "4. Rekencasus: Zonder Subsidie vs. Mét VEKI",
                "durationSec": 75,
                "citation": "Praktijkberekening TVT-model VEKI 2026",
                "spokenText": (
                    "Laten we een rekenvoorbeeld doorlopen voor een middelgrote kunststofverwerker. De nieuwe "
                    "elektrische lijn met warmteterugwinning kost één komma zes miljoen euro. Een gangbare "
                    "conventionele vervanging zou vijfhonderdduizend euro kosten, dus de meerkosten zijn één "
                    "komma één miljoen euro. De jaarlijkse netto energie- en onderhoudsbesparing bedraagt "
                    "honderdvijfenzestigduizend euro. Zonder subsidie is de terugverdientijd zes komma "
                    "zevenenzestig jaar, dus ruim boven vijf jaar. Met veertig procent VEKI daalt dat naar vier jaar."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "TVT-Rekenvoorbeeld: Kunststofverwerker (Middelgroot)",
                    "subheading": "TVT zonder subsidie > 5,0 jaar opent toegang tot VEKI-cash",
                    "items": [
                        {"label": "Meerkosten (Capex - Referentie)", "value": "€1.100.000", "note": "€1.600.000 duurzame lijn - €500.000 conventioneel", "tone": "primary"},
                        {"label": "Netto jaarlijkse baten", "value": "€165.000 / jaar", "note": "Gasbesparing minus extra stroom + onderhoudsdelta", "tone": "neutral"},
                        {"label": "TVT zonder subsidie", "value": "6,67 jaar (> 5,0 jr)", "note": "Voldoet aan harde VEKI-eis! (Met 40% VEKI -> 4,0 jr)", "tone": "success"},
                    ],
                    "callout": "Zakt de netto jaarlijkse baat naar €225.000? Dan daalt de TVT naar 4,89 jaar en volgt afwijzing!",
                },
            },
            {
                "title": "5. Top-3 Fouten in het TVT-Excelmodel",
                "durationSec": 70,
                "citation": "Handleiding VEKI (april 2026), §3.3 & Bijlage 2",
                "spokenText": (
                    "Waarom wijst RVO aanvragen af op de terugverdientijdtoets? Op nummer één staat het "
                    "vergeten van een reële referentie-investering bij vervanging van verouderde machines, "
                    "of juist het kunstmatig opblazen van investeringskosten zonder onderbouwde offerte. Op "
                    "nummer twee staat het hanteren van extreem lage energieprijzen uit het verleden terwijl de "
                    "actuele contractprijs veel hoger ligt. En op drie: cijfers in het TVT-Excel die niet "
                    "overeenkomen met de begroting of het projectplan."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Valkuilen bij de TVT > 5 Jaar-Onderbouwing",
                    "subheading": "Waar RVO-financieel beoordelaars direct op aanslaan",
                    "items": [
                        {"label": "1. Onlogisch €0-nulscenario", "value": "Vervanging negeren", "note": "Oude afgeschreven ketel moet toch vervangen worden", "tone": "error"},
                        {"label": "2. Inconsistente energieprijzen", "value": "RVO corrigeert", "note": "Afwijkende prijzen zonder onderliggend energiecontract", "tone": "warning"},
                        {"label": "3. Mismatch tussen Excel & Plan", "value": "Onvolledig / twijfel", "note": "Capex of bespaarde GJ wijken af tussen 5 bijlagen", "tone": "neutral"},
                    ],
                    "callout": "RVO-beoordelaars vergelijken Begroting, TVT-Excel en CO₂-rekenmodel cel voor cel.",
                },
            },
            {
                "title": "6. Advieschecklist voor Waterdichte TVT-Onderbouwing",
                "durationSec": 70,
                "citation": "Handleiding VEKI (april 2026), §4.3 & §6",
                "spokenText": (
                    "Sluit elke TVT-exercitie af met een vaste kruiscontrole. Zorg dat het nulscenario logisch "
                    "is gedocumenteerd met een offerte of ingenieursraming. Controleer dat alle energieprijzen "
                    "onderbouwd zijn met recente energiefacturen of contracten. Doe een gevoeligheidsanalyse "
                    "zodat u weet hoe dicht de klant bij de grens van vijf jaar zit. En check tenslotte of de "
                    "investering niet stiekem een verplichte EML-maatregel bevat — want daarover gaat module drieënzeventig."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Staps TVT-Audit vóór Indiening",
                    "subheading": "Zero-error protocol voor Berekening terugverdientijd VEKI",
                    "items": [
                        {"label": "1. Nulscenario-bewijs", "value": "Offerte / raming", "note": "Documenteer conventioneel alternatief met gelijke capaciteit", "tone": "primary"},
                        {"label": "2. Prijs- & ETS-check", "value": "Contractbewijs", "note": "Voeg meest recente energiecontract/factuur als referentie toe", "tone": "neutral"},
                        {"label": "3. Gevoeligheidsmarge", "value": "Veilig > 5,0 jaar", "note": "Check of +10% energieprijs TVT onder 5,0 jr drukt", "tone": "warning"},
                        {"label": "4. Cross-check 5 modellen", "value": "100% gelijk", "note": "Capex, kWh, m³ gas en uren identiek in alle spreadsheets", "tone": "success"},
                    ],
                    "callout": "Volgende stap: hoe bepaalt u de exacte subsidiabele meerkosten in het Model Begroting (Module 72)?",
                },
            },
        ],
        "quiz": [
            {
                "question": "Hoe wordt de terugverdientijd (TVT > 5 jaar) bij een VEKI-aanvraag precies berekend?",
                "options": [
                    "Na aftrek van de verwachte VEKI-subsidie en de EIA",
                    "Zonder subsidie, door de meerkosten (t.o.v. het nulscenario) af te zetten tegen het jaarlijkse netto exploitatievoordeel",
                    "Over de totale nieuwwaarde gedeeld door alleen de bespaarde gasprijs zonder stroommeerkosten",
                    "Op basis van de fiscale afschrijvingstermijn van 10 jaar",
                ],
                "correct": 1,
                "explanation": "De TVT-toets (> 5 jaar) vindt plaats zonder enige subsidie op basis van de meerkosten ten opzichte van het nulscenario gedeeld door de jaarlijkse netto besparingen (energie, onderhoud, ETS/CO₂).",
                "citation": "Handleiding VEKI (april 2026), §3.3 & §4.3",
            },
            {
                "question": "Een bedrijf moet een versleten aardgasdroger vervangen en overweegt een duurzame elektrische variant van €2.000.000. Een nieuwe standaard gasdroger kost €700.000. Wat is het nulscenario voor het TVT-model?",
                "options": [
                    "€0, omdat de oude droger al volledig is afgeschreven",
                    "€700.000, zijnde de realistische referentie-investering van het gangbare minder milieuvriendelijke alternatief",
                    "€2.000.000, gelijk aan de duurzame installatie",
                    "De restwaarde van €50.000 voor schroot van de oude droger",
                ],
                "correct": 1,
                "explanation": "Bij vervanging of nieuwe installatie vormt een realistisch, minder milieuvriendelijk alternatief met vergelijkbare capaciteit dat voldoet aan geldende normen de referentie-investering (€700.000).",
                "citation": "Handleiding VEKI (april 2026), §4.3",
            },
            {
                "question": "Waarom moet u ook een eventuele besparing op EU-ETS-emissierechten of nationale CO₂-heffing meenemen in de TVT-berekening?",
                "options": [
                    "Dat hoeft niet; RVO kijkt uitsluitend naar kWh en m³ aardgas",
                    "Omdat het een direct economisch voordeel van de investering is dat de werkelijke terugverdientijd zonder subsidie verkort",
                    "Alleen als het bedrijf onder het MKB valt",
                    "Omdat ETS-rechten apart worden vergoed via VEKI",
                ],
                "correct": 1,
                "explanation": "Alle werkelijke netto exploitatiewinsten en kostenbesparingen ten opzichte van het nulscenario bepalen de economische terugverdientijd; het weglaten van ETS/CO₂-baten leidt bij RVO tot correctie of afwijzing.",
                "citation": "Handleiding VEKI (april 2026), §3.3 & TVT-Excel",
            },
            {
                "question": "De TVT zonder subsidie is 6,4 jaar, maar mét 40% VEKI-subsidie daalt de TVT naar 3,8 jaar. Wat oordeelt RVO?",
                "options": [
                    "Afwijzing, omdat de TVT mét subsidie onder 5 jaar komt",
                    "Toelaatbaar: de grens > 5 jaar geldt expliciet zónder subsidie",
                    "Korting van de subsidie totdat de TVT mét subsidie precies 5,0 jaar is",
                    "Verwijzing naar DEI+",
                ],
                "correct": 1,
                "explanation": "VEKI is bedoeld om projecten met een TVT > 5 jaar zónder subsidie financieel haalbaar te maken; dat de TVT mét subsidie onder 5 jaar zakt is juist beoogd.",
                "citation": "RVO.nl/veki; Handleiding VEKI (april 2026), §3.3",
            },
            {
                "question": "Wat gebeurt er als een aanvrager een eigen intern Excel-rekenmodel gebruikt in plaats van het RVO-format 'Berekening terugverdientijd VEKI'?",
                "options": [
                    "Dat is geen probleem zolang er een PDF-samenvatting bij zit",
                    "De aanvraag is onvolledig, wat leidt tot een herstelverzoek en verlies van de indieningsdatum in de wachtrij",
                    "RVO zet het eigen model automatisch om",
                    "Alleen bij projecten boven €10 miljoen is het RVO-model verplicht",
                ],
                "correct": 1,
                "explanation": "Het RVO-model 'Berekening terugverdientijd VEKI' is een van de vijf verplichte bijlagen; zonder het officiële format geldt de aanvraag niet als volledig.",
                "citation": "RVO.nl/veki (Modellen bijlagen); Handleiding VEKI §6",
            },
            {
                "question": "Een bedrijf heeft €900.000 meerkosten en €190.000/jaar aan netto besparingen (TVT = 4,74 jaar). De directie wil toch indienen met lagere geschatte besparingen (15% minder) om op 5,5 jaar uit te komen. Wat adviseert u?",
                "options": [
                    "Doen, RVO controleert alleen of het getal in de cel boven 5,0 staat",
                    "Niet doen: kunstmatig drukken van baten is kansloos bij RVO-toetsing; onderzoek liever een legitieme scope-aanpassing of schakel door naar EIA/MIA",
                    "Zet €100.000 aan onvoorziene kosten extra in de capex om de teller op te hogen",
                    "Vraag 25% minder subsidie aan om de TVT kunstmatig op te rekken",
                ],
                "correct": 1,
                "explanation": "RVO toetst technische en economische haalbaarheid en energiebesparingen; onrealistische aannames leiden tot afwijzing. EIA (40% aftrek) kent geen >5-jaars eis en is dan het betere alternatief.",
                "citation": "Handleiding VEKI (april 2026), §3.3 & Bijlage 2",
            },
        ],
        "onePager": [
            {"title": "De 5-Jaarseis", "body": "TVT zonder subsidie moet strikt > 5,0 jaar zijn. Projecten met TVT <= 5,0 jaar worden onherroepelijk afgewezen."},
            {"title": "Verplicht Excel-Model", "body": "Gebruik altijd het officiële RVO-format 'Berekening terugverdientijd VEKI.xlsx' van de 2026-ronde."},
            {"title": "Nulscenario / Referentie", "body": "Vergelijk met een realistisch, minder milieuvriendelijk alternatief dat aan geldende milieunormen voldoet."},
            {"title": "Netto Cashflow-Delta", "body": "Tel alle jaarlijkse effecten: gasbesparing, stroommeerkosten, onderhoudsverschillen, grondstoffen en ETS/CO₂-heffing."},
            {"title": "Onderbouw Energieprijzen", "body": "Hanteer RVO-parameters of bedrijfsspecifieke prijzen onderbouwd met recente energiecontracten of facturen."},
            {"title": "TVT Mét Subsidie", "body": "Het is toegestaan en wenselijk dat de TVT mét VEKI-subsidie onder de 5 jaar zakt; alleen vóór subsidie geldt > 5 jaar."},
            {"title": "Stresstest bij 5,0–5,8 Jaar", "body": "Voer een gevoeligheidsanalyse uit voor energieprijsstijgingen of vergeten baten om onverwachte afwijzing te voorkomen."},
            {"title": "100% Kruisconsistentie", "body": "Capex, referentiekosten en energiebesparingen moeten exact aansluiten op Begroting, CO₂-rekenmodel en Projectplan."},
        ],
    },
    {
        "id": 72,
        "code": "Module 72",
        "scheme": "VEKI",
        "track": "TVT-Model, Meerkosten & EML-Toets",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst (VOORAF)",
        "title": "Meerkostenbegroting & Referentie-investering: Subsidiabele Kosten (30–50% tot €30 mln)",
        "durationSec": 470,
        "durationLabel": "7:50",
        "estManualReadMin": 65,
        "teams": ["Industrie", "Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Handleiding VEKI (april 2026), §4.2, §4.3 & §3.1 (Netaansluiting & Lease)",
        "legalBasis": "AGVV art. 36, 38, 46, 47, 56 (berekening meerkosten); RNES Titel 4.6; Kaderbesluit EZK/LNV",
        "context": {
            "policyWhy": (
                "Het Europese staatssteunkader (AGVV) staat in beginsel niet toe dat de overheid reguliere "
                "vervangings- of uitbreidingsinvesteringen financiert: alleen de milieugerelateerde meerkosten ten "
                "opzichte van een conventionele investering mogen gesubsidieerd worden. Het 'Model begroting VEKI' "
                "dwingt aanvragers daarom elke euro te koppelen aan activeerbare investeringskosten en een "
                "aantoonbaar nulscenario."
            ),
            "clientSignals": [
                '"We willen een nieuwe hal bouwen voor onze elektrische productielijn; zijn de betonvloer en het dak ook subsidiabel?" → Alleen voor zover direct toerekenbaar en noodzakelijk voor de CO₂-reducerende installatie (bijv. machinefundatie), nooit reguliere gebouwonderdelen.',
                '"Onze eigen monteurs besteden 1.200 uur aan de installatie van de warmtepomp, mogen die uren in de VEKI-begroting?" → Alleen als die interne uren volgens goed koopmansgebruik op de balans worden geactiveerd als onderdeel van het bedrijfsmiddel (geen losse exploitatiekosten).',
                '"De netbeheerder verzwaart onze aansluiting van 3 MVA naar 8 MVA voor de elektrische oven. Telt dat mee?" → Ja! Netaansluitingskosten (doorgaans tot 10 MVA) zijn volledig subsidiabel als de capaciteit gelijk is aan het project, en anders naar rato.',
                '"Er bestaat helemaal geen fossiel alternatief voor dit specifieke energieterugwinapparaat!" → Check AGVV-regel: zonder referentie-investering gelden lagere percentages op de totale kosten (15% art. 38 / 20% art. 36 groot) óf 100% add-on onder strikte voorwaarden.',
                '"We sluiten een operational leasecontract af voor de installatie voor 10 jaar." → Let op de splitsing: financial lease mag voor alle thema\'s, maar operational lease is alleen toegestaan onder art. 36 en art. 38 AGVV (zonder exploitatiekosten!).',
                '"De klant wil 15% onvoorzien opnemen in de Model begroting VEKI." → Pas op! RVO accepteert alleen reëel onderbouwde directe projectkosten op basis van offertes of ramingen, geen algemene stelposten.',
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Meerkosten met netverzwaring naar rato (Bakkerij / Voeding)",
                    "title": "Elektrische tunneloven + netverzwaring met overcapaciteit",
                    "sector": "Voedingsindustrie (SBI 10.71, Middelgroot)",
                    "investment": "Elektrische oven €2.400.000 + netaansluiting €600.000 (10 MVA totaal, waarvan 6 MVA voor oven en 4 MVA voor overige uitbreiding); gasoven-referentie €900.000",
                    "calculation": "Ovenmeerkosten = €2,4M - €0,9M = €1,5M. Netkosten naar rato = 60% × €600k = €360k. Totaal subsidiabel = €1,86 mln × 50% (art. 36 + 10% MKB) = €930.000",
                    "outcome": "Volledig gehonoreerd omdat netverzwaring exact naar rato van projectcapaciteit was toegerekend.",
                },
                {
                    "label": "Casus B — Geactiveerde eigen bouwuren vs. afgedekte exploitatie (Chemie)",
                    "title": "Warmteterugwininstallatie met interne engineering en onderhoudscontract",
                    "sector": "Chemie (SBI 20.16, Grootbedrijf)",
                    "investment": "Hardware €3.000.000, externe installatie €700.000, geactiveerde interne uren €250.000, onderhoudscontract 5 jaar €300.000",
                    "calculation": "Onderhoudscontract (€300k) is OPEX en niet subsidiabel. Referentie €0 (add-on art. 38 zonder alternatief = 15% op €3,95M óf 30% op add-on meerkosten conform model)",
                    "outcome": "Adviseur verwijdert het 5-jarige servicecontract vóór indiening en onderbouwt activering van interne uren met urenregistratie en accountantsbeleid.",
                },
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Exploitatie- of verplichte onderhoudskosten in de capex-begroting verstoppen",
                    "risk": "Servicecontracten, softwarelicenties voor exploitatie, energiekosten, losse studies of financieringskosten zijn niet subsidiabel; opnemen leidt tot schrapping en vertraging.",
                    "recovery": "Splits offertes van leveranciers strak uit in eenmalige geactiveerde investeringskosten (hardware, leidingwerk, montage, inbedrijfstelling) versus latere exploitatie en onderhoud.",
                },
                {
                    "rank": "#2",
                    "title": "Overcapaciteit in de netaansluiting volledig opvoeren",
                    "risk": "Als een bedrijf een 10 MVA aansluiting bestelt terwijl de VEKI-installatie maar 4 MVA gebruikt, schrapt RVO bij ontdekking het overtollige deel of stelt lastige vragen over de kostenverdeling.",
                    "recovery": "Bepaal het exacte benodigde vermogen van het VEKI-project (normaliter tot 10 MVA) en reken de netaansluitingskosten bij overcapaciteit direct naar rato toe.",
                },
                {
                    "rank": "#3",
                    "title": "Vergeten dat kosten zonder referentie-investering lagere AGVV-tarieven kennen",
                    "risk": "In een gewone uitbreiding zonder specifiek referentiealternatief onder art. 36 of 38 AGVV geldt niet 40%/30%, maar slechts 20% (milieubescherming) of 15% (energie-efficiëntie) over totale kosten voor grootbedrijf.",
                    "recovery": "Breng altijd een deugdelijke referentie-investering in kaart als die in de markt bestaat (want 40% over €1,5M meerkosten is vaak lucratiever of zuiverder dan 20% over €2,0M), en laat de Model Begroting Excel exact de AGVV-route bepalen.",
                },
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Capex-offertes uitsplitsen op activeerbaarheid",
                    "detail": "Toets elke regel uit leveranciersoffertes: alleen geactiveerde materiële en immateriële activa (excl. btw bij btw-plichtige ondernemer) zijn subsidiabel.",
                },
                {
                    "step": "2. Referentie-investering onderbouwen",
                    "detail": "Verzamel een vergelijkbare marktprijs of offerte voor het minder duurzame alternatief met gelijke productiecapaciteit en bereken de meerkosten.",
                },
                {
                    "step": "3. Netaansluiting, eigen uren & lease toetsen",
                    "detail": "Check bij netverzwaring de rato-regel (tot 10 MVA), borg activering van eigen uren op de balans en check bij lease of eigendom overgaat (financial lease) of dat art. 36/38 van toepassing is.",
                },
                {
                    "step": "4. Model Begroting VEKI koppelen aan financieringsplan",
                    "detail": "Zorg dat het totaalbedrag van investering plus eigen aandeel (incl. btw-voorfinanciering en werkkapitaal) sluit met de overgelegde bank-/concernfinanciering.",
                },
            ],
            "nlBestPractice": (
                "Laat leveranciers offertes altijd gespecificeerd uitsplitsen in levering, montage, engineering en "
                "eventueel onderhoud/service: zo sluit u niet-subsidiabele OPEX bij de bron uit en voorkomt u "
                "discussie bij zowel verlening als de latere accountantscontrole."
            ),
            "stackingLinks": [
                {
                    "label": "Koppel de meerkostenbegroting terug aan de TVT > 5 jaar berekening",
                    "relation": "Vervolgstap",
                    "targetModuleId": 71,
                },
                {
                    "label": "Bereken de CO₂-besparing en de €80/ton-grens op basis van deze begroting",
                    "relation": "Vervolgstap",
                    "targetModuleId": 74,
                },
                {
                    "label": "Optimaliseer de niet-gesubsidieerde restinvestering met EIA of MIA",
                    "relation": "Combineren",
                    "targetModuleId": 77,
                },
            ],
        },
        "scenes": [
            {
                "title": "1. Meerkostenprincipe volgens de AGVV",
                "durationSec": 80,
                "citation": "Handleiding VEKI (april 2026), §4.2 & §4.3",
                "spokenText": (
                    "In VEKI ontvangt een ondernemer vrijwel nooit subsidie over het volledige factuurbedrag "
                    "van een nieuwe productielijn, maar over de meerkosten. Dat zijn de extra investeringskosten "
                    "ten opzichte van een realistisch, minder milieuvriendelijk referentie-alternatief dat aan "
                    "alle geldende wettelijke normen voldoet. Bestaat er echt geen alternatief en rekent het "
                    "systeem onder artikel 36 of 38 met de volledige investering, dan zakt het basistarief voor "
                    "grootbedrijf naar twintig respectievelijk vijftien procent in plaats van veertig of dertig."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Subsidiabele Grondslag: Meerkosten vs. Volledige Investering",
                    "subheading": "Handleiding VEKI (april 2026) — AGVV art. 36, 38 & 47",
                    "items": [
                        {"label": "Meerkostenmethode (standaard)", "value": "30–50% (+MKB)", "note": "Totale capex minus realistische referentie-investering", "tone": "success"},
                        {"label": "Zonder referentie (art. 36)", "value": "20% groot (+MKB)", "note": "Geldt over volledige investering indien geen alternatief", "tone": "primary"},
                        {"label": "Zonder referentie (art. 38)", "value": "15% groot (+MKB)", "note": "Energie-efficiëntie over volledige kosten zonder alternatief", "tone": "warning"},
                        {"label": "Activeringsvereiste", "value": "Op balans", "note": "Alleen geactiveerde materiële/immateriële activa (excl. btw)", "tone": "neutral"},
                    ],
                    "callout": "De RVO Model Begroting VEKI.xlsx rekent automatisch de juiste AGVV-methode uit.",
                },
            },
            {
                "title": "2. Wat hoort wel en niet in Model Begroting VEKI?",
                "durationSec": 80,
                "citation": "Handleiding VEKI (april 2026), §4.3 & Model begroting VEKI",
                "spokenText": (
                    "Welke kostenposten mag u opvoeren in de Model begroting VEKI? Subsidiabel zijn kosten die "
                    "rechtstreeks aan het project zijn toe te rekenen en op de balans worden geactiveerd: "
                    "machines, apparatuur, procesbesturing, leidingwerk, montage, installatie en externe "
                    "engineering ten behoeve van de realisatie. Niet subsidiabel zijn grondkosten, terugvorderbare "
                    "btw, onderhouds- en exploitatiecontracten, losse voorstudies, financieringsrente en "
                    "algemene overhead die niet mag worden geactiveerd."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Subsidiabele vs. Niet-Subsidiabele Kosten",
                    "subheading": "Strikte scheiding tussen CAPEX (activering) en OPEX",
                    "items": [
                        {"label": "Machines, apparatuur & montage", "value": "Wel subsidiabel", "note": "Inclusief civiel werk direct nodig voor de installatie", "tone": "success"},
                        {"label": "Interne uren eigen personeel", "value": "Alleen indien geactiveerd", "note": "Moet in boekhouding als activum geactiveerd worden", "tone": "primary"},
                        {"label": "Grond, voorstudies & onderhoud", "value": "Niet subsidiabel", "note": "OPEX, reguliere gebouwen en terugvorderbare btw schrappen", "tone": "error"},
                    ],
                    "callout": "Let op: de eigen bijdrage mag nooit gefinancierd worden uit eigen subsidie-uren.",
                },
            },
            {
                "title": "3. Netaansluiting (tot 10 MVA) & Leaseconstructies",
                "durationSec": 80,
                "citation": "Handleiding VEKI (april 2026), §3.1 & §4.3",
                "spokenText": (
                    "Bij proceselektrificatie en warmtepompen vormen netverzwaring en trafo-aansluitingen een "
                    "enorme kostenpost. Gelukkig zijn netaansluitingskosten tot normaliter tien MVA subsidiabel. "
                    "Let op de twee scenario's van RVO: komt het gevraagde vermogen overeen met het "
                    "VEKI-project, dan tellen alle kosten mee; bij extra overcapaciteit worden de kosten naar "
                    "rato verdeeld. Bij lease geldt: financiële lease waarbij klant eigenaar wordt mag altijd; "
                    "operationele lease mag alleen onder artikel 36 en 38 zonder exploitatiekosten."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Speciale Kostenposten: Netaansluiting & Lease",
                    "subheading": "Cruciale nuance bij elektrificatieprojecten in 2026",
                    "items": [
                        {"label": "Netaansluiting (= projectcapaciteit)", "value": "100% subsidiabel", "note": "Normaliter tot ca. 10 MVA; direct toerekenbaar", "tone": "success"},
                        {"label": "Netaansluiting (groter dan project)", "value": "Naar rato", "note": "Alleen het % vermogen voor het VEKI-project telt mee", "tone": "warning"},
                        {"label": "Financial vs. Operational Lease", "value": "Beperking op op. lease", "note": "Financial lease altijd; operational lease alleen art. 36/38 (geen OPEX)", "tone": "primary"},
                    ],
                    "callout": "Bij netbeheerder-opgelegde grotere aansluiting altijd de exacte rato-berekening documenteren.",
                },
            },
            {
                "title": "4. Rekencasus: Begroting Elektrische Tunneloven",
                "durationSec": 80,
                "citation": "Praktijkbegroting VEKI 2026 (Model begroting VEKI)",
                "spokenText": (
                    "Laten we dit doorrekenen voor een middelgrote industriële bakkerij. De nieuwe elektrische "
                    "tunneloven kost twee komma vier miljoen euro. Voor de benodigde trafo en netverzwaring "
                    "van tien MVA betaalt de bakkerij zeshonderdduizend euro, waarvan zes MVA voor de oven is "
                    "en vier MVA voor toekomstige koelcellen. De referentie-gasoven kost negenhonderdduizend "
                    "euro. De meerkosten zijn dan anderhalf miljoen plus zestig procent van de netaansluiting, "
                    "dus één komma zesentachtig miljoen. Met vijftig procent VEKI ontvangt de klant negenhonderddertigduizend euro."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekenvoorbeeld Meerkosten & Netaansluiting naar rato",
                    "subheading": "Middelgroot bedrijf — Overige CO₂-reductie (40% basis + 10% MKB = 50%)",
                    "items": [
                        {"label": "Ovenmeerkosten (€2,4M - €0,9M)", "value": "€1.500.000", "note": "Referentie: gangbare gasgestookte tunneloven", "tone": "primary"},
                        {"label": "Netaansluiting (6 van 10 MVA = 60%)", "value": "€360.000", "note": "Overige 40% (koelcellen) valt buiten projectscope", "tone": "warning"},
                        {"label": "VEKI-subsidie (50% over €1,86M)", "value": "€930.000 cash", "note": "Mits €930k <= €80 × 15-jaars CO₂-reductie!", "tone": "success"},
                    ],
                    "callout": "Leg het offerte-overzicht van zowel de nieuwe installatie als de referentie bij de aanvraag.",
                },
            },
            {
                "title": "5. Valkuilen in Offertes & Eigen Financiering",
                "durationSec": 75,
                "citation": "Handleiding VEKI (april 2026), §3.3 & §4.3",
                "spokenText": (
                    "RVO kijkt in het Model begroting niet alleen naar wat u aanvraagt, maar ook naar de "
                    "financiering van de niet-gesubsidieerde helft. Als de ondernemer de eigen bijdrage "
                    "financiert via een banklening of investeerder, moeten getekende financieringsdocumenten "
                    "of een concrete planning inclusief due diligence worden meegestuurd. Ook de solvabiliteit "
                    "en liquiditeit van de entiteit én groep worden gewogen. En let op: stelposten 'onvoorzien' "
                    "worden door RVO kritisch geschrapt."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Begrotings- & Financieringsvalkuilen",
                    "subheading": "Waarom RVO begrotingen kort of aanvragen afwijst",
                    "items": [
                        {"label": "1. Stelposten 'Onvoorzien'", "value": "Niet toegestaan", "note": "Onderbouw elke kostenregel met offertes of harde raming", "tone": "error"},
                        {"label": "2. Zwakke financiering eigen deel", "value": "Directe afwijzing", "note": "Due diligence zonder tijdpad of ontbrekende jaarcijfers financier", "tone": "warning"},
                        {"label": "3. Referentie niet gedocumenteerd", "value": "Korting naar lager %", "note": "Zonder referentie-offerte dreigt terugval naar 15%/20%-tarief", "tone": "neutral"},
                    ],
                    "callout": "Niet-bancaire financiers (zoals moederholding/aandeelhouder) moeten ook recente jaarcijfers meesturen!",
                },
            },
            {
                "title": "6. Adviesaanpak Model Begroting VEKI",
                "durationSec": 75,
                "citation": "Handleiding VEKI (april 2026), §4.3 & §6",
                "spokenText": (
                    "Zo bouwt u een onaanvechtbare VEKI-begroting. Vraag eerst een gedetailleerde offerte voor "
                    "de nieuwe installatie en een referentieofferte voor het gangbare alternatief. Haal alle "
                    "btw, servicecontracten, grond en niet-geactiveerde uren eruit. Bereken bij netverzwaring "
                    "strak het projectaandeel tot tien MVA. En regel ten slotte sluitend bewijs voor het eigen "
                    "financieringsaandeel. In module drieenzeventig controleren we vervolgens of u geen "
                    "verboden EML-maatregelen heeft meegenomen."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Staps Begrotingsprotocol voor Adviseurs",
                    "subheading": "Van leveranciersofferte naar auditbestendige Model Begroting VEKI",
                    "items": [
                        {"label": "1. Offertes ontbundelen", "value": "CAPEX vs. OPEX", "note": "Scheid hardware/montage van onderhoud, training en btw", "tone": "primary"},
                        {"label": "2. Referentie-offerte vastleggen", "value": "Nulscenario", "note": "Bewaar ondertekende of schriftelijke marktprijsreferentie", "tone": "success"},
                        {"label": "3. Netaansluiting & Uren", "value": "Activeringsproof", "note": "Rato-verdeling trafo/kabel en accountantsbevestiging uren", "tone": "warning"},
                        {"label": "4. Financieringsdossier sluiten", "value": "Eigen aandeel", "note": "Bankofferte/jaarrekeningen + due diligence planning bijvoegen", "tone": "neutral"},
                    ],
                    "callout": "Volgende check: de wettelijke EML-uitsluiting (Module 73) voordat de begroting definitief wordt.",
                },
            },
        ],
        "quiz": [
            {
                "question": "Wanneer zijn interne loonuren van eigen technici subsidiabel binnen het Model begroting VEKI?",
                "options": [
                    "Altijd, tegen een vast RVO-uurtarief van €75 per uur zonder activering",
                    "Alleen als deze kosten rechtstreeks toerekenbaar zijn aan het investeringsproject én op de balans worden geactiveerd als onderdeel van het bedrijfsmiddel",
                    "Nooit, eigen uren zijn in VEKI volledig uitgesloten",
                    "Alleen om het eigen financieringsaandeel van de aanvrager mee aan te vullen",
                ],
                "correct": 1,
                "explanation": "VEKI subsidieert geactiveerde investeringen in activa; eigen arbeidsuren kunnen alleen meetellen als ze volgens de jaarrekeningregels worden geactiveerd, en ze mogen niet dienen als eigen bijdrage.",
                "citation": "Handleiding VEKI (april 2026), §4.2 & §4.3",
            },
            {
                "question": "Een bedrijf legt een nieuwe 10 MVA netaansluiting aan à €800.000. De VEKI-warmtepomp gebruikt daarvan 7 MVA; de overige 3 MVA zijn voor een toekomstige productiehal. Hoeveel van de netaansluitingskosten mag in de VEKI-begroting?",
                "options": [
                    "€0, netaansluitingen vallen onder het netbeheerderstarief en tellen niet mee",
                    "€800.000, omdat elke aansluiting tot 10 MVA volledig subsidiabel is",
                    "€560.000 (70% naar rato van de projectcapaciteit)",
                    "€400.000 (standaard 50% forfait)",
                ],
                "correct": 2,
                "explanation": "Netaansluitingskosten (normaliter tot 10 MVA) zijn volledig subsidiabel als de capaciteit gelijk is aan het project, en naar rato wanneer ook voor andere bedrijfsonderdelen capaciteit wordt gereserveerd.",
                "citation": "Handleiding VEKI (april 2026), §3.1 (Netaansluiting)",
            },
            {
                "question": "Welke regel geldt voor leaseconstructies binnen VEKI 2026?",
                "options": [
                    "Zowel financial lease als operational lease zijn onder alle thema's onbeperkt toegestaan",
                    "Financial lease (huurkoop met eigendomsoverdracht) is voor alle projecten mogelijk; operational lease (huur) alleen onder art. 36 en 38 AGVV en zonder exploitatiekosten",
                    "Alle vormen van lease zijn verboden in VEKI",
                    "Alleen operational lease onder Circulaire Economie (art. 47) is toegestaan",
                ],
                "correct": 1,
                "explanation": "Volgens §4.3 van de Handleiding VEKI is financial lease voor alle projecten toegestaan (leasenemer wordt eigenaar), terwijl operational lease alleen onder art. 36 en 38 AGVV mag zonder exploitatiekosten.",
                "citation": "Handleiding VEKI (april 2026), §4.3",
            },
            {
                "question": "Hoe gaat RVO om met een niet-bancaire partij (bijvoorbeeld een investerende aandeelhouder of zuster-BV) die het eigen aandeel van het project financiert?",
                "options": [
                    "Een korte e-mail met de toezegging is voldoende",
                    "U moet getekende overeenkomsten (of due diligence planning) aanleveren én met recente jaarcijfers aantonen dat die partij over voldoende middelen beschikt",
                    "Niet-bancaire partijen mogen geen eigen bijdrage financieren",
                    "RVO toetst financiering pas bij de vaststelling na 4 jaar",
                ],
                "correct": 1,
                "explanation": "Voor externe niet-bancaire financiers eist RVO inzicht in voorwaarden, planning/due diligence én bewijs van voldoende financiële middelen (zoals recente jaarcijfers).",
                "citation": "Handleiding VEKI (april 2026), §3.1 & §3.3",
            },
            {
                "question": "Wat gebeurt er met het basistarief van grootbedrijven als er voor een project onder artikel 38 AGVV (Energie-efficiëntie) géén referentie-investering kan worden vastgesteld en de totale investering als grondslag geldt?",
                "options": [
                    "Het percentage blijft 30% over de totale investering",
                    "Het basistarief voor een grootbedrijf bedraagt dan 15% over de volledige investering (en 20% bij art. 36 milieubescherming)",
                    "Het project ontvangt automatisch 50% basissubsidie",
                    "De meerkosten worden altijd op €0 gesteld",
                ],
                "correct": 1,
                "explanation": "Wanneer op basis van AGVV-regels wordt gerekend op de volledige investering zonder referentie-investering, is het basistarief voor grootbedrijven 15% (art. 38) respectievelijk 20% (art. 36).",
                "citation": "Handleiding VEKI (april 2026), §4.2; Holdwise VEKI 2026",
            },
            {
                "question": "Welke kostenpost moet u direct uit een leveranciersofferte schrappen voordat u deze opvoert in de Model begroting VEKI?",
                "options": [
                    "De aanschafprijs van de hoofdwarmtepomp",
                    "Direct toerekenbare leidingen en elektrotechnische installatiekosten",
                    "Een meeverkocht 5-jarig onderhouds- en servicecontract en terugvorderbare btw",
                    "Inbedrijfstellingskosten van de nieuwe installatie",
                ],
                "correct": 2,
                "explanation": "VEKI subsidieert alleen geactiveerde investeringskosten in activa (excl. terugvorderbare btw); exploitatie- en onderhoudscontracten zijn OPEX en niet subsidiabel.",
                "citation": "Handleiding VEKI (april 2026), §4.3",
            },
        ],
        "onePager": [
            {"title": "Meerkosten als Grondslag", "body": "Subsidie wordt berekend over geactiveerde investeringskosten minus de realistische referentie-investering (nulscenario)."},
            {"title": "Zonder Referentie (AGVV)", "body": "Wordt zonder referentie op totale investering gerekend? Dan geldt grootbedrijf 20% (art. 36) of 15% (art. 38) + MKB-opslag."},
            {"title": "Wel Subsidiabel", "body": "Machines, apparatuur, directe civiele fundering, montage, externe engineering, inbedrijfstelling en geactiveerde interne uren."},
            {"title": "Niet Subsidiabel", "body": "Grond, reguliere gebouwen, btw (indien verrekenbaar), onderhouds-/servicecontracten, exploitatiekosten, losse studies en stelposten."},
            {"title": "Netaansluiting (<= 10 MVA)", "body": "Volledig subsidiabel als capaciteit gelijk is aan projectbehoefte; bij extra overcapaciteit voor derden/andere hallen naar rato."},
            {"title": "Lease-Regels", "body": "Financial lease (eigendom gaat over) mag bij alle thema's; operational lease alleen onder art. 36 & 38 (zonder OPEX)."},
            {"title": "Financiering Eigen Aandeel", "body": "Toon aanvrager + groep solvabiliteit/liquiditeit aan, plus getekende bank/investeerder-stukken (en jaarcijfers niet-bancaire financier)."},
            {"title": "Maximum Plafonds", "body": "30–50% basis (+10%/+20% MKB) tot max €30 mln (€25M specifieke infra/opslag; €11M openbare H₂) en max €80/ton CO₂."},
        ],
    },
    {
        "id": 73,
        "code": "Module 73",
        "scheme": "VEKI",
        "track": "TVT-Model, Meerkosten & EML-Toets",
        "level": "Basis",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst (VOORAF)",
        "title": "Wettelijke EML-Uitsluiting (Erkende Maatregelenlijst) & Verklaring Geen EML",
        "durationSec": 410,
        "durationLabel": "6:50",
        "estManualReadMin": 50,
        "teams": ["Alle teams", "Industrie", "Vastgoed", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Verklaring VEKI-aanvraag: geen EML-maatregelen (april 2026); Handleiding VEKI §3.1 & §3.3",
        "legalBasis": "Omgevingsregeling Bijlage VII & Bijlage XIV (Bal & Bbl Energiebesparingsplicht); RNES Titel 4.6",
        "context": {
            "policyWhy": (
                "Sinds de invoering van de Omgevingswet zijn bedrijven en instellingen vanaf 50.000 kWh stroom of "
                "25.000 m³ aardgas(equivalent) per jaar wettelijk verplicht alle energiebesparende maatregelen "
                "met een terugverdientijd van 5 jaar of minder uit te voeren, uitgewerkt in de Erkende "
                "Maatregelenlijst (EML). Om te voorkomen dat rijkssubsidie wordt besteed aan investeringen die "
                "wettelijk al verplicht zijn, sluit VEKI elke EML-maatregel categorisch uit."
            ),
            "clientSignals": [
                '"We willen onze fabriekshal isoleren, LED-verlichting plaatsen én een nieuwe persluchtcompressor met frequentieregeling via VEKI aanvragen." → Stop! Dakisolatie, LED en frequentieregelaars op compressoren staan vrijwel altijd op de EML (Gebouwen/Faciliteiten/Processen) en zijn uitgesloten!',
                '"Door ons extreem goedkope meerjarige gascontract heeft deze EML-maatregel bij ons een TVT van 6,1 jaar, dus dan mag hij toch wel in VEKI?" → Mis! Handleiding VEKI bepaalt expliciet dat ook bij bedrijfsspecifieke energieprijzen de wettelijke EML-plicht van kracht blijft!',
                '"We vergeten dat pdf-formulier over EML wel even en sturen het later als RVO erom vraagt." → Fataal voor uw rangnummer! De getekende Verklaring geen EML-maatregelen is een van de 5 verplichte bijlagen bij indiening.',
                '"Onze grote warmtepomp is geen EML, maar de leverancier heeft ook leidingisolatie en een economizer op de stoomketel meegenomen in dezelfde offerte." → Splits de offerte! De EML-onderdelen (zoals leidingisolatie of economizer) móéten uit de VEKI-begroting worden gehaald.',
                '"We verbruiken maar 20.000 kWh en 5.000 m³ gas per jaar; geldt de EML-verklaring dan ook voor ons?" → De verklaring moet u tóch ondertekend bijvoegen; als u onder de drempel van 50.000 kWh / 25.000 m³ zit bent u niet EML-plichtig, maar check altijd of de investering wel TVT > 5 jaar haalt!',
                '"De nieuwe EML staat onder de Wet milieubeheer toch?" → Let op actualiteit 2026: sinds 2024 staat de wettelijke grondslag in het Bal en Bbl onder de Omgevingswet, uitgewerkt in Bijlage VII en Bijlage XIV van de Omgevingsregeling!',
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Hybride offerte opschonen (Voedingsmiddelenbedrijf)",
                    "title": "Industriële warmtepomp inclusief leidingisolatie & LED-ombouw in machinekamer",
                    "sector": "Industrie (Vleesverwerking, SBI 10.13, Kleinbedrijf; verbruik 1,8 mln kWh & 450.000 m³ gas)",
                    "investment": "Totaalofferte €1.050.000: €920.000 warmtepomp + buffertank; €85.000 leidingisolatie/appendage-isolatie; €45.000 LED-verlichting",
                    "calculation": "Leidingisolatie en LED zijn EML-maatregelen (Bijlage VII/XIV Omgevingsregeling) -> geschrapt! Alleen €920.000 warmtepomp in VEKI (60% kleinbedrijf over meerkosten)",
                    "outcome": "Door proactieve opschoning vóór indiening wordt de Verklaring geen EML rechtsgeldig ondertekend en voorkomt de klant integrale afwijzing.",
                },
                {
                    "label": "Casus B — Bedrijfsspecifiek contract vs. EML-uitsluiting (Metaalfabriek)",
                    "title": "Warmteterugwinning op compressor met laag stroomcontract",
                    "sector": "Industrie (Machinebouw, SBI 28.99, Middelgroot)",
                    "investment": "€190.000 warmteterugwinning op grote persluchtinstallatie; eigen stroomtarief gaf TVT 5,4 jaar",
                    "calculation": "Maatregel staat op EML Processen/Faciliteiten voor inrichting > 50.000 kWh -> wettelijk verplicht en uitgesloten van VEKI",
                    "outcome": "Adviseur voorkomt onjuiste ondertekening van de Verklaring geen EML (valsheid/terugvordering!) en benut in plaats daarvan 40% EIA-aftrek.",
                },
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Ondertekenen van de Verklaring geen EML zonder feitelijke EML-scan",
                    "risk": "Een bestuurder die blindelings tekent terwijl er wél EML-maatregelen (zoals spouwmuur-/leidingisolatie, warmteterugwinning op compressoren of frequentieregelaars) in de offerte zitten, riskeert afwijzing of latere intrekking en terugvordering.",
                    "recovery": "Loop voorafgaand aan ondertekening alle drie EML-lijsten (Gebouwen, Faciliteiten, Processen) op RVO.nl langs per offerte-onderdeel en schrap twijfelgevallen naar de reguliere eigen lasten.",
                },
                {
                    "rank": "#2",
                    "title": "Veronderstellen dat een eigen TVT > 5 jaar een EML-maatregel VEKI-geschikt maakt",
                    "risk": "Handleiding VEKI vermeldt uitdrukkelijk dat bedrijven, óók als zij in het TVT-model rekenen met bedrijfsspecifieke energieprijzen, verplicht blijven erkende maatregelen met TVT <= 5 jaar op eigen kracht uit te voeren.",
                    "recovery": "Scheid EML-verplichtingen altijd rigoureus van de VEKI-projectscope; verwijs EML-onderdelen eventueel naar fiscale EIA als ze op de Energielijst staan.",
                },
                {
                    "rank": "#3",
                    "title": "Verouderde of niet-bevoegd getekende EML-verklaring uploaden",
                    "risk": "Een oud format met verwijzing naar het Activiteitenbesluit in plaats van de 2026-verklaring (Omgevingsregeling bijlage VII & XIV), of getekend door een onbevoegde projectleider, leidt tot een onvolledige aanvraag.",
                    "recovery": "Download altijd de actuele 2026-pdf 'Verklaring VEKI-aanvraag: geen EML-maatregelen' van RVO.nl en laat een tekenbevoegd bestuurder volgens KVK tekenen.",
                },
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Verbruiksdrempel Energiebesparingsplicht checken",
                    "detail": "Stel vast of de vestiging >= 50.000 kWh elektriciteit of >= 25.000 m³ aardgas(equivalent) per jaar verbruikt (voor VEKI-klanten vrijwel altijd het geval).",
                },
                {
                    "step": "2. Offerteregels toetsen aan de 3 EML-domeinen",
                    "detail": "Check elke investeringscomponent op overlap met EML Gebouwen (bijlage XIV), EML Faciliteiten en EML Processen (bijlage VII Omgevingsregeling).",
                },
                {
                    "step": "3. EML-componenten afsplitsen of naar EIA verplaatsen",
                    "detail": "Haal verplichte EML-posten uit de VEKI-begroting en de TVT/CO₂-modellen, en beoordeel afzonderlijk of EIA-melding nog mogelijk is.",
                },
                {
                    "step": "4. Actuele 2026 EML-verklaring rechtsgeldig laten tekenen",
                    "detail": "Laat het officiële RVO-pdf-formulier ondertekenen door een KVK-tekenbevoegde bestuurder en voeg dit bij de 5 verplichte bijlagen.",
                },
            ],
            "nlBestPractice": (
                "Maak vóór elke VEKI-aanvraag een 1-pagina 'EML-uitsluitingsmatrix' per offerteregel naast de RVO "
                "EML-catalogus (Processen, Faciliteiten, Gebouwen): daarmee dekt u niet alleen het bestuur in "
                "bij ondertekening van de Verklaring geen EML, maar voorkomt u discussie tijdens RVO-beoordeling."
            ),
            "stackingLinks": [
                {
                    "label": "Stem de geschoonde begroting af met het TVT-Excelmodel",
                    "relation": "Vervolgstap",
                    "targetModuleId": 71,
                },
                {
                    "label": "Bekijk de volledige lijst van 5 verplichte RVO-indieningsmodellen",
                    "relation": "Vervolgstap",
                    "targetModuleId": 75,
                },
                {
                    "label": "Valt de maatregel toch onder EML of TVT <= 5 jaar? Check EIA!",
                    "relation": "Alternatief",
                    "targetModuleId": 1,
                },
            ],
        },
        "scenes": [
            {
                "title": "1. De Wettelijke Basis: Omgevingsregeling Bijlage VII & XIV",
                "durationSec": 65,
                "citation": "Verklaring VEKI-aanvraag: geen EML-maatregelen (2026); Omgevingsregeling",
                "spokenText": (
                    "Een klassieke dooddoener bij VEKI-aanvragen is de wettelijke Energiebesparingsplicht. "
                    "Onder de Omgevingswet — uitgewerkt in het Besluit activiteiten leefomgeving en het Besluit "
                    "bouwwerken leefomgeving — zijn locaties vanaf vijftigduizend kilowattuur elektriciteit of "
                    "vijfentwintigduizend kuub aardgas per jaar verplicht om alle energiebesparende maatregelen "
                    "met een terugverdientijd van vijf jaar of minder door te voeren. De uitgewerkte Erkende "
                    "Maatregelenlijsten in bijlage zeven en veertien van de Omgevingsregeling zijn daarom hard uitgesloten van VEKI."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Wettelijke EML-Drempels & Uitsluiting (2026)",
                    "subheading": "Omgevingsregeling Bijlage VII (Activiteiten/Processen) & Bijlage XIV (Gebouwen)",
                    "items": [
                        {"label": "Verbruiksdrempel plicht", "value": ">= 50.000 kWh / >= 25.000 m³", "note": "Geldt per locatie/gebouw per jaar (incl. m³-equivalenten)", "tone": "warning"},
                        {"label": "3 EML-lijsten toetsen", "value": "Processen, Faciliteiten, Gebouwen", "note": "Elke toepasselijke erkende maatregel is uitgesloten", "tone": "primary"},
                        {"label": "Verplichte EML-verklaring", "value": "PDF getekend bijvoegen", "note": "Zonder deze verklaring is de VEKI-aanvraag onvolledig", "tone": "error"},
                    ],
                    "callout": "Overheid subsidieert nooit wettelijk al verplichte energiebesparingsmaatregelen!",
                },
            },
            {
                "title": "2. Waarom 'Eigen Energieprijs' Geen Ontsnapping Biedt",
                "durationSec": 70,
                "citation": "Handleiding VEKI (april 2026), §3.1 & §4.3",
                "spokenText": (
                    "Let op een subtiele maar dodelijke bepaling in de Handleiding VEKI 2026. Soms betoogt een "
                    "ondernemer: wij hebben nog een oud voordelig stroom- of gascontract, dus bij onze eigen "
                    "energieprijzen is de terugverdientijd van deze EML-maatregel langer dan vijf jaar! RVO "
                    "veegt dat argument resoluut van tafel. Ook als u in het TVT-model met bedrijfsspecifieke "
                    "energieprijzen rekent, blijft de wettelijke uitsluiting voor erkende maatregelen onverkort gelden."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Misvattingen over EML & Terugverdientijd",
                    "subheading": "Waarom de EML-lijst voorrang heeft op eigen TVT-berekeningen",
                    "items": [
                        {"label": "'Onze eigen energieprijs geeft TVT > 5 jr'", "value": "Toch uitgesloten!", "note": "Handleiding VEKI: EML-plicht blijft onverminderd van kracht", "tone": "error"},
                        {"label": "'Wij hebben een hele moderne versie'", "value": "Check maatregelomschrijving", "note": "Staat de techniek op EML voor uw proces? Dan uitgesloten", "tone": "warning"},
                        {"label": "'Onder de 50k kWh / 25k m³ verbruik'", "value": "Niet EML-plichtig", "note": "Wel blijft de algemene TVT > 5 jaar-eis voor VEKI gelden!", "tone": "success"},
                    ],
                    "callout": "EML = per definitie uitgesloten van VEKI, ongeacht uw onderliggende energiecontract.",
                },
            },
            {
                "title": "3. Veelvoorkomende EML-Maatregelen in Industriële Offertes",
                "durationSec": 70,
                "citation": "RVO EML-catalogus (Processen, Faciliteiten, Gebouwen 2026)",
                "spokenText": (
                    "In totaalprojecten van installateurs zitten vaak ongemerkt verplichte EML-maatregelen "
                    "verstopt. Denk aan leidingisolatie rond stoom- en warmwaterleidingen, frequentieregelaars "
                    "op ventilatoren en pompen, warmteterugwinning op compressoren, LED-verlichting in "
                    "productiehallen, dakisolatie of een rookgascondensor op een bestaande ketel. Als die "
                    "componenten in de hoofdofferte staan verwerkt, moet u ze eerst uitlichten en schrappen uit "
                    "de VEKI-begroting en CO₂-berekening."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Klassieke EML-Verstekelingen in Fabrieksoffertes",
                    "subheading": "Haal deze posten uit de VEKI-scope vóórdat u indient",
                    "items": [
                        {"label": "EML Processen", "value": "Economizers & Compressoren", "note": "Rookgascondensors, persluchtlek-herstel, WTW compressor", "tone": "warning"},
                        {"label": "EML Faciliteiten", "value": "Frequentieregelaars & Isolatie", "note": "Toerentalregeling pompen/ventilatoren en appendages-isolatie", "tone": "warning"},
                        {"label": "EML Gebouwen", "value": "LED & Schil-isolatie", "note": "Halverlichting, dakisolatie en aanwezigheidsdetectie", "tone": "error"},
                        {"label": "Wel VEKI-waardig", "value": "Diepe proceselektrificatie", "note": "Industriële warmtepompen >100°C, elektrische ovens, hoogwaardige recycling", "tone": "success"},
                    ],
                    "callout": "Vraag de leverancier om een gesplitste offerte waarin EML-werk apart is geprijsd.",
                },
            },
            {
                "title": "4. Praktijkcasus: Hybride Warmtepomp-Offerte Opschonen",
                "durationSec": 70,
                "citation": "Praktijkcasus Subvention Academy (Vleesverwerking 2026)",
                "spokenText": (
                    "Bekijk deze praktijkcasus bij een vleesverwerker die ruim vierhonderdvijftigduizend kuub "
                    "gas verbruikt. De totale offerte bedraagt één miljoen vijftigduizend euro: "
                    "negenhonderdtwintigduizend euro voor de grote industriële warmtepomp met buffervat, "
                    "vijfentachtigduizend voor leiding- en appendage-isolatie en vijfenveertigduizend voor LED "
                    "in de technische ruimte. Omdat isolatie en LED op de EML staan, schrappen we die "
                    "honderddertigduizend euro vóór indiening. Over de resterende negenhonderdtwintigduizend "
                    "euro kan het bedrijf volkomen legaal en risicovrij VEKI aanvragen."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Casus: Hybride Offerte Opschonen (Vleesverwerking, Kleinbedrijf)",
                    "subheading": "Totaalofferte €1.050.000 -> Schoonmaken voor Verklaring geen EML",
                    "items": [
                        {"label": "1. Warmtepomp + buffervat", "value": "€920.000 (VEKI-waardig)", "note": "Geen EML; TVT > 5 jaar -> subsidiabel in VEKI (60% meerkosten)", "tone": "success"},
                        {"label": "2. Leiding- & appendage-isolatie", "value": "€85.000 (EML -> Schrappen!)", "note": "Verplicht op basis van Bijlage VII Omgevingsregeling", "tone": "error"},
                        {"label": "3. LED machinekamer", "value": "€45.000 (EML -> Schrappen!)", "note": "Verplicht op basis van Bijlage XIV; eventueel EIA checken", "tone": "warning"},
                    ],
                    "callout": "Zonder deze opschoning is de getekende EML-verklaring onjuist en riskeert u integrale afwijzing.",
                },
            },
            {
                "title": "5. Het Formulier 'Verklaring Geen EML-Maatregelen'",
                "durationSec": 65,
                "citation": "RVO Verklaring VEKI-aanvraag: geen EML-maatregelen (2026)",
                "spokenText": (
                    "Het formulier 'Verklaring VEKI-aanvraag: geen EML-maatregelen' is een korte maar "
                    "juridisch zwaarwegende pdf van één pagina. Hierin verklaart de onderneming dat de "
                    "aanvraag geen investeringen bevat die zij verplicht is uit te voeren op grond van "
                    "bijlage zeven en bijlage veertien van de Omgevingsregeling. Let op drie dingen: gebruik "
                    "het actuele 2026-pdf-format, laat het ondertekenen door een volgens het KVK-uittreksel "
                    "bevoegde bestuurder en upload de pdf direct bij indiening in Mijn RVO."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Valkuilen rond de Verklaring Geen EML",
                    "subheading": "Formele en inhoudelijke fouten die direct pijn doen",
                    "items": [
                        {"label": "1. Verouderde PDF (Activiteitenbesluit)", "value": "Herstelverzoek", "note": "Gebruik de 2026-versie met Omgevingsregeling Bijl. VII & XIV", "tone": "warning"},
                        {"label": "2. Onbevoegde ondertekenaar", "value": "Ongeldige verklaring", "note": "Altijd KVK-tekenbevoegde bestuurder of geldige volmacht", "tone": "error"},
                        {"label": "3. Wel EML-posten in CO₂-model", "value": "Inconsistentie", "note": "Vergeet niet geschrapte EML-posten ook uit TVT/CO₂ te halen!", "tone": "neutral"},
                    ],
                    "callout": "Na schrappen van EML-posten altijd alle drie de Excel-modellen opnieuw synchroniseren!",
                },
            },
            {
                "title": "6. Workflow: EML-Audit in 4 Stappen",
                "durationSec": 70,
                "citation": "Handleiding VEKI (april 2026), §3.1 & §6",
                "spokenText": (
                    "Bouw de EML-check als standaardpoort in uw adviestraject. Stap één: controleer het "
                    "jaarlijkse gas- en elektriciteitsverbruik tegen de wettelijke drempels. Stap twee: loop "
                    "elke installatieregel uit de offertes door tegen de RVO-catalogi Processen, Faciliteiten en "
                    "Gebouwen. Stap drie: haal gevonden EML-posten eruit én verwijder hun besparingen uit het "
                    "TVT- en CO₂-rekenmodel — mogelijk worden ze via EIA nog fiscaal aantrekkelijk. Stap vier: "
                    "laat het bestuur de 2026-verklaring tekenen. Daarna is het tijd voor het RVO CO₂-rekenmodel."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Staps EML-Vrijwaringsprotocol",
                    "subheading": "Vóór ondertekening en vóór indiening in Mijn RVO",
                    "items": [
                        {"label": "1. Verbruikscheck locatie", "value": "50k kWh / 25k m³", "note": "Bepaal of vestiging onder Energiebesparingsplicht valt", "tone": "primary"},
                        {"label": "2. Offerteregels vs. 3 EML-lijsten", "value": "Item-voor-item", "note": "Check Processen, Faciliteiten en Gebouwen op RVO.nl", "tone": "warning"},
                        {"label": "3. Scope & Excel opschonen", "value": "Synchroniseer", "note": "Haal EML uit Begroting, TVT en CO₂-model (evt. -> EIA)", "tone": "success"},
                        {"label": "4. Tekenbevoegde ondertekening", "value": "2026 PDF-format", "note": "Uploaden als één van de 5 verplichte VEKI-bijlagen", "tone": "neutral"},
                    ],
                    "callout": "Volgende stap: de bespaarde energie omrekenen naar CO₂-winst in Module 74.",
                },
            },
        ],
        "quiz": [
            {
                "question": "Op welke wettelijke regeling is de uitsluiting van EML-maatregelen in de Verklaring VEKI-aanvraag (2026) gebaseerd?",
                "options": [
                    "De Wet op de vennootschapsbelasting 1969",
                    "Bijlage VII en Bijlage XIV van de Omgevingsregeling (Energiebesparingsplicht onder de Omgevingswet)",
                    "De Europese Subsidierichtlijn voor MKB",
                    "Het Bouwbesluit 2012 zonder uitzonderingen",
                ],
                "correct": 1,
                "explanation": "De Verklaring VEKI-aanvraag: geen EML-maatregelen verwijst in 2026 expliciet naar de verplichte energiebesparingsmaatregelen in bijlage VII en bijlage XIV van de Omgevingsregeling.",
                "citation": "RVO Verklaring VEKI-aanvraag: geen EML-maatregelen (april 2026)",
            },
            {
                "question": "Vanaf welk jaarlijks energieverbruik is een vestiging in Nederland in beginsel onderworpen aan de wettelijke Energiebesparingsplicht (en dus de EML)?",
                "options": [
                    "Vanaf 10.000 kWh of 5.000 m³ aardgas",
                    "Vanaf 50.000 kWh elektriciteit of 25.000 m³ aardgas(equivalent) per jaar",
                    "Uitsluitend boven 1.000.000 kWh of 500.000 m³ aardgas",
                    "Alleen bedrijven met meer dan 250 medewerkers",
                ],
                "correct": 1,
                "explanation": "De Energiebesparingsplicht geldt voor locaties/gebouwen met een jaarlijks verbruik vanaf 50.000 kWh elektriciteit of 25.000 m³ aardgas(equivalent).",
                "citation": "Omgevingsregeling / RVO Energiebesparingsplicht & EML",
            },
            {
                "question": "Een klant toont aan dat door een extreem laag, vastgeklikt gascontract een erkende EML-maatregel voor hem een terugverdientijd van 6,3 jaar heeft. Mag hij deze maatregel nu opnemen in VEKI?",
                "options": [
                    "Ja, zodra het eigen TVT-Excel boven 5,0 jaar uitkomt is alles toegestaan",
                    "Nee, Handleiding VEKI bepaalt dat ook bij bedrijfsspecifieke energieprijzen de verplichting tot uitvoering van EML-maatregelen (TVT <= 5 jaar) onverminderd geldt",
                    "Ja, mits de maatregel onder Circulaire Economie wordt ingediend",
                    "Alleen als de klant een kleinbedrijf is",
                ],
                "correct": 1,
                "explanation": "De Handleiding VEKI benadrukt dat aanvragers óók bij hantering van bedrijfsspecifieke energieprijzen verplicht blijven de wettelijke EML-maatregelen zelf uit te voeren zonder VEKI.",
                "citation": "Handleiding VEKI (april 2026), §3.1 / §4.3",
            },
            {
                "question": "In een totaalofferte voor een grote warmtepomp zit €60.000 aan leiding- en appendage-isolatie verweven, wat op de EML staat. Hoe handelt u vóór VEKI-indiening?",
                "options": [
                    "Gewoon mee-aanvragen; RVO kijkt alleen naar de hoofdinvestering",
                    "De offerte laten uitsplitsen en de €60.000 leidingisolatie verwijderen uit de VEKI-begroting, het TVT-model én het CO₂-rekenmodel",
                    "De isolatie apart onder een andere bedrijfsnaam in VEKI indienen",
                    "De Verklaring geen EML leeg laten en later invullen",
                ],
                "correct": 1,
                "explanation": "EML-onderdelen moeten uit de volledige VEKI-projectscope (Begroting, TVT én CO₂-model) worden verwijderd zodat de Verklaring geen EML naar waarheid kan worden getekend.",
                "citation": "Handleiding VEKI (april 2026), §3.3 & §6",
            },
            {
                "question": "Welke drie EML-onderdelen moet u naast elkaar leggen bij de screening van een industriële investering?",
                "options": [
                    "EML Particulier, EML Vervoer en EML Landbouw",
                    "EML Gebouwen, EML Faciliteiten en EML Processen",
                    "EML Stroom, EML Warmte en EML Waterstof",
                    "Alleen EML Gebouwen geldt bij VEKI",
                ],
                "correct": 1,
                "explanation": "De Erkende Maatregelenlijst energiebesparing (EML) is opgesplitst in maatregelen voor Gebouwen, Faciliteiten en Processen; industriële installaties raken vooral Processen en Faciliteiten.",
                "citation": "RVO EML / Omgevingsregeling Bijlage VII & XIV",
            },
            {
                "question": "Wat is het directe gevolg als de 'Verklaring VEKI-aanvraag: geen EML-maatregelen' ontbreekt bij het indienen in Mijn RVO?",
                "options": [
                    "Geen enkel gevolg, RVO stuurt de verklaring na toekenning mee",
                    "De aanvraag is onvolledig; de plek in de wachtrij (volgorde van binnenkomst) gaat pas in na volledige nalevering",
                    "Het subsidiepercentage wordt automatisch verlaagd met 10%",
                    "De accountant mag dit later bij de vaststelling oplossen",
                ],
                "correct": 1,
                "explanation": "De EML-verklaring behoort tot de vijf verplichte aanvraagbijlagen; ontbreekt zij of is ze onbevoegd getekend, dan schuift de indieningsdatum op totdat het dossier compleet is.",
                "citation": "Handleiding VEKI (april 2026), §3.2 & §6",
            },
        ],
        "onePager": [
            {"title": "Wettelijke EML-Uitsluiting", "body": "Maatregelen die onder de Energiebesparingsplicht vallen (Omgevingsregeling bijl. VII & XIV, TVT <= 5 jr) krijgen nooit VEKI."},
            {"title": "Verbruiksgrens", "body": "Plicht geldt bij locaties >= 50.000 kWh elektriciteit of >= 25.000 m³ aardgas(equivalent) per jaar."},
            {"title": "Bedrijfsspecifieke Prijzen", "body": "Ook als eigen lage energieprijzen een TVT > 5 jaar geven op een EML-maatregel, blijft de EML-uitsluiting onverminderd gelden."},
            {"title": "Drie EML-Domeinen", "body": "Toets elke offerteregel tegen EML Processen (bijv. economizer, compressor-WTW), EML Faciliteiten (frequentieregelaar, isolatie) en Gebouwen (LED)."},
            {"title": "Verklaring Geen EML (2026)", "body": "Verplichte ondertekende PDF-bijlage bij indiening. Zorg voor het actuele 2026-format en een KVK-bevoegde handtekening."},
            {"title": "Hybride Offertes Opschonen", "body": "Splits EML-componenten uit de leveranciersofferte en verwijder ze ook uit TVT-Excel en CO₂-rekenmodel."},
            {"title": "Alternatief voor EML?", "body": "Staat de maatregel wel op de Energielijst 2026? Onderzoek dan fiscale EIA-aftrek (40%), maar nooit VEKI."},
            {"title": "Synchronisatie Bijlagen", "body": "Elk geschrapt EML-bedrag moet direct in Begroting, TVT-model, CO₂-model én Projectplan worden aangepast."},
        ],
    },
    {
        "id": 74,
        "code": "Module 74",
        "scheme": "VEKI",
        "track": "TVT-Model, Meerkosten & EML-Toets",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst (VOORAF)",
        "title": "CO₂-Reductie Berekenen met het RVO CO₂-Rekenmodel (10-Jaars Effect)",
        "durationSec": 465,
        "durationLabel": "7:45",
        "estManualReadMin": 65,
        "teams": ["Industrie", "Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Handleiding VEKI (april 2026), §3.1, §4.1, Bijlage 1 (CO₂-eq) & Bijlage 3 (NOx); Rekenmodel kosteneffectiviteit",
        "legalBasis": "RNES Titel 4.6 (max €80/ton CO₂, absolute reductie NL in 2030); AGVV milieubescherming & broeikasgassen",
        "context": {
            "policyWhy": (
                "VEKI is geen generieke investeringssubsidie maar een klimaatdoel-instrument dat stuurt op maximale "
                "broeikasgasreductie per publieke euro in Nederland vóór 2030. Via het verplichte 'Rekenmodel "
                "kosteneffectiviteit en CO₂-berekening VEKI' toetst RVO niet alleen het cumulatieve 10- en 15-jaars "
                "reductie-effect en het €80/ton-plafond, maar ook de netto elektrificatie-impact, niet-CO₂-gassen "
                "en het vermijden van emissieverplaatsing."
            ),
            "clientSignals": [
                '"We besparen 1.000.000 m³ aardgas per jaar en verbruiken daardoor 4.000.000 kWh extra stroom; dan tellen we alleen de bespaarde gas-CO₂ toch?" → Fout! In het CO₂-rekenmodel moet u de RVO-emissiefactor voor de extra ingekochte elektriciteit aftrekken van de gas-CO₂-winst!',
                '"Onze klant zegt groene stroom met GVO\'s in te kopen, dus rekenen we elektriciteit op 0 gram CO₂/kWh." → Pas op! RVO schrijft in het CO₂-rekenmodel vaste standaard-emissiefactoren voor het NL-stroomnet voor (geen GVO-nulstelling voor grijze netstroom!).',
                '"De nieuwe fabriek vervangt een oude lijn bij een zusterbedrijf in Duitsland; dus besparen we in Europa veel CO₂." → Afwijzingsgrond! VEKI eist een absolute vermindering van de CO₂-emissies IN NEDERLAND in 2030.',
                '"Onze installatie leidt wel tot minder CO₂, maar door een andere verbranding stijgt de NOx-uitstoot." → Check Bijlage 3 van de Handleiding VEKI: het project vereist ook een NOx-emissieberekening en mag niet tot onaanvaardbare milieuschade leiden.',
                '"We vangen methaan (CH₄) of lachgas (N₂O) af in plaats van CO₂; komt dat überhaupt in aanmerking?" → Ja! Gebruik Bijlage 1 van de Handleiding VEKI met officiële omrekenfactoren naar CO₂-equivalenten (GWP).',
                '"Onze levensduur is 10 jaar; rekent RVO dan toch nog met 15 jaar voor de €80/ton-grens?" → Nee! Bij een kortere technische levensduur dan 15 jaar (bijv. 10 jaar) telt de kortere levensduur mee voor het €80/ton-plafond.',
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Gasbesparing vs. Stroomtoename (Elektrische Droogoven)",
                    "title": "Netto CO₂-effect & aftoppingstoets bij proceselektrificatie",
                    "sector": "Bouwmaterialenindustrie (SBI 23.32, Grootbedrijf)",
                    "investment": "€4.500.000 meerkosten; gevraagd 40% (art. 36) = €1.800.000",
                    "calculation": "Besparing 1,8 mln m³ aardgas/jr (ca. 3.210 ton CO₂/jr) MINUS extra verbruik 6,0 mln kWh stroom/jr (met RVO-factor 0,25 kg/kWh = 1.500 ton/jr) = 1.710 ton netto/jr -> 17.100 ton (10 jr) / 25.650 ton (15 jr) × €80 = €2.052.000",
                    "outcome": "Volledige €1,8 mln past ruim binnen de €80/ton-kosteneffectiviteitseis; zonder stroomcorrectie was de berekening direct afgekeurd.",
                },
                {
                    "label": "Casus B — Korte levensduur (10 jaar) triggert €80/ton-plafond (Chemie)",
                    "title": "Specifieke koudemiddel-afvang & membraanunit met 10-jaars levensduur",
                    "sector": "Chemie (SBI 20.14, Middelgroot)",
                    "investment": "€1.200.000 meerkosten; 50% (art. 36 + 10% MKB) = €600.000 theoretisch",
                    "calculation": "Levensduur = 10 jaar; jaarlijkse besparing = 620 ton CO₂eq/jr -> 10-jaars cumulatief effect = 6.200 ton × €80 = €496.000 maximaal",
                    "outcome": "Subsidie wordt automatisch afgetopt van €600.000 op €496.000; adviseur berekent dit vooraf door zodat de businesscase van de CFO klopt.",
                },
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Elektriciteitsverbruik op nul zetten door GVO-certificaten te claimen",
                    "risk": "Wie bij elektrificatie 0 g CO₂/kWh invoert voor ingekochte netstroom zonder aantoonbare additionele eigen opwek, overschat de CO₂-winst enorm en krijgt een onherroepelijke correctie van RVO.",
                    "recovery": "Gebruik altijd de in het RVO CO₂-rekenmodel voorgeschreven nationale emissiefactoren voor aardgas en elektriciteit (en check het effect op zowel 10-jaars als 15-jaars niveau).",
                },
                {
                    "rank": "#2",
                    "title": "Capaciteitsuitbreiding zonder absolute CO₂-daling in Nederland in 2030",
                    "risk": "Een efficiëntere nieuwe fabriekslijn die extra productie draait verlaagt wel het verbruik per ton product, maar verhoogt soms de totale absolute uitstoot op de vestiging in Nederland.",
                    "recovery": "Toon bij uitbreiding of nieuwbouw hard aan hoe de absolute uitstoot in NL in 2030 daalt (bijv. doordat oudere Nederlandse productiecapaciteit aantoonbaar wordt afgebouwd).",
                },
                {
                    "rank": "#3",
                    "title": "Scope-3 keteneffecten buiten beschouwing laten of emissie verplaatsen",
                    "risk": "Als een proces in eigen huis CO₂ bespaart maar dat afwentelt door een veel energie-intensiever voorproduct bij een Nederlandse toeleverancier te betrekken, keurt RVO de besparing af.",
                    "recovery": "Breng de volledige systeemgrens van vóór en ná de investering in kaart in het rekenmodel en licht randvoorwaarden zoals warmte- en stoombalansen toe.",
                },
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Energie- & massabalans opstellen (vóór vs. ná)",
                    "detail": "Inventariseer exact alle energiedragers (aardgas, stookolie, elektriciteit, warmte, stoom) én niet-CO₂-broeikasgassen vóór en ná de investering.",
                },
                {
                    "step": "2. RVO CO₂-Rekenmodel invullen met vaste factoren",
                    "detail": "Gebruik het officiële Excel 'Rekenmodel kosteneffectiviteit en CO₂-berekening VEKI' met de voorgeschreven RVO-emissiefactoren en Bijlage 1-factoren (CH₄, N₂O, HFK's).",
                },
                {
                    "step": "3. 10-jaars effect, 15-jaars grens & 2030-effect verifiëren",
                    "detail": "Controleer de cumulatieve CO₂-reductie (10-jaars horizon / kortere levensduur vs. 15-jaars grens) en verifieer dat subsidie <= €80/ton blijft én 2030-emissie in NL daalt.",
                },
                {
                    "step": "4. NOx-impact & afwentelingcheck uitvoeren",
                    "detail": "Check Bijlage 3 (NOx-emissieberekening indien relevant) en bevestig in het projectplan dat emissies niet slechts naar een andere sector worden verschoven.",
                },
            ],
            "nlBestPractice": (
                "Bouw voor elk elektrificatieproject eerst een eenvoudige energie- en CO₂-balans vóórdat u één "
                "offerte laat tekenen: door de stroom-emissiefactor af te trekken van de gasbesparing ziet u direct "
                "of het 10- en 15-jaars effect voldoende ruimte biedt onder het €80/ton-plafond."
            ),
            "stackingLinks": [
                {
                    "label": "Koppel de berekende CO₂-kosteneffectiviteit aan de meerkostenbegroting",
                    "relation": "Vervolgstap",
                    "targetModuleId": 72,
                },
                {
                    "label": "Bekijk rekenvoorbeelden voor warmtepompen, restwarmte en elektrische ovens",
                    "relation": "Vervolgstap",
                    "targetModuleId": 78,
                },
                {
                    "label": "Toets hoe VEKI-reductie samenloopt met EIA en SDE++",
                    "relation": "Combineren",
                    "targetModuleId": 77,
                },
            ],
        },
        "scenes": [
            {
                "title": "1. Doel van het RVO CO₂-Rekenmodel",
                "durationSec": 75,
                "citation": "Handleiding VEKI (april 2026), §3.1, §4.1 & Rekenmodel CO₂",
                "spokenText": (
                    "Het vierde verplichte model naast Projectplan, Begroting en TVT-Excel is het 'Rekenmodel "
                    "kosteneffectiviteit en CO₂-berekening VEKI'. Dit model bewijst twee kernvoorwaarden van "
                    "de regeling. Ten eerste moet het project leiden tot een absolute vermindering van de "
                    "broeikasgasuitstoot in Nederland in 2030. Ten tweede toetst het rekenmodel hoeveel subsidie "
                    "per ton vermeden CO₂ wordt gevraagd over de rekenhorizon, waarbij de keiharde grens ligt "
                    "op maximaal tachtig euro per ton over vijftien jaar of de kortere levensduur."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Kernparameters in het RVO CO₂-Rekenmodel",
                    "subheading": "Kosteneffectiviteit & Klimaatimpact 2030",
                    "items": [
                        {"label": "Kosteneffectiviteitsgrens", "value": "Max. €80 / ton CO₂", "note": "Cumulatief over 15 jaar of kortere levensduur (bijv. 10 jaar)", "tone": "warning"},
                        {"label": "2030-effect in Nederland", "value": "Absolute daling", "note": "Verplicht voor elke VEKI-aanvraag (ook bij uitbreiding)", "tone": "success"},
                        {"label": "10-Jaars & 15-Jaars Effect", "value": "Cumulatieve berekening", "note": "Toont robuustheid reductie over gebruiksperiode", "tone": "primary"},
                        {"label": "Niet-CO₂ broeikasgassen", "value": "CO₂-equivalenten", "note": "Via Bijlage 1 GWP-factoren (CH₄, N₂O, HFK's)", "tone": "neutral"},
                    ],
                    "callout": "Bij kortere technische levensduur (bijv. 10 jaar) verkort de rekenhorizon direct naar 10 jaar!",
                },
            },
            {
                "title": "2. RVO-Emissiefactoren & Netto Elektriciteits-Effect",
                "durationSec": 80,
                "citation": "Rekenmodel kosteneffectiviteit VEKI (2026); Handleiding VEKI Bijlage 1",
                "spokenText": (
                    "De meest gemaakte rekenfout bij proceselektrificatie is het vergeten van de ingekochte "
                    "stroomemissie. Wanneer een fabriek één komma acht miljoen kuub aardgas vervangt door zes "
                    "miljoen kilowattuur elektriciteit uit het openbare net, bespaart zij niet simpelweg ruim "
                    "drieduizend tweehonderd ton CO₂ per jaar. De voorgeschreven RVO-emissiefactor van het "
                    "Nederlandse elektriciteitsnet moet van die besparing worden afgetrokken. En pas op: "
                    "ingekochte groene stroomcertificaten of GVO's zetten die netfactor voor RVO niet op nul."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Rekenregels Energiedragers in het CO₂-Model",
                    "subheading": "Netto-effect van bespaard gas minus extra elektriciteit",
                    "items": [
                        {"label": "Aardgasbesparing", "value": "Vaste RVO-factor", "note": "Ca. 1,785 kg CO₂ per m³ aardgas (conform RVO-tabel)", "tone": "success"},
                        {"label": "Extra elektriciteitsverbruik", "value": "Aftrekken met NL-factor", "note": "Geen 0-factor voor GVO's tenzij additioneel eigen achter-de-meter", "tone": "warning"},
                        {"label": "Niet-CO₂ gassen (Bijlage 1)", "value": "GWP-omrekening", "note": "Methaan (CH₄), lachgas (N₂O) en koudemiddelen in CO₂-eq", "tone": "primary"},
                    ],
                    "callout": "Check bij warmtepompen met lage COP of de netto CO₂-reductie t.o.v. netstroom groot genoeg blijft.",
                },
            },
            {
                "title": "3. Kortere Levensduur (10 jaar) vs. 15-Jaars Plafond",
                "durationSec": 80,
                "citation": "Handleiding VEKI (april 2026), §4.1; RVO.nl/veki",
                "spokenText": (
                    "Waarom zien we in de praktijk zowel het tienjaars- als het vijftienjaarseffect terug in "
                    "adviesrapporten? Het rekenmodel werkt met jaarlijkse emissiereducties over de "
                    "economische en technische levensduur van de installatie, en begrenst de kosteneffectiviteit "
                    "op vijftien jaar óf op de kortere levensduur. Heeft een specifiek membraansysteem of "
                    "katalysator-unit een levensduur van tien jaar, dan telt RVO dus tien keer de jaarlijkse "
                    "besparing maal tachtig euro — wat het maximale subsidiebedrag stevig kan aftoppen."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "De Impact van de Rekenhorizon op Uw Subsidie",
                    "subheading": "10 jaar vs. 15 jaar in het RVO-rekenmodel",
                    "items": [
                        {"label": "Levensduur >= 15 jaar (bijv. oven/leiding)", "value": "15 × jaarreductie × €80", "note": "Maximale benutting van het €80/ton-budget", "tone": "success"},
                        {"label": "Levensduur 10 jaar (bijv. membraan/katalysator)", "value": "10 × jaarreductie × €80", "note": "33% minder CO₂-ruimte -> sneller aftopping!", "tone": "warning"},
                        {"label": "Tijdelijke uitfasering vóór 2035", "value": "Beperkte gebruiksjaren", "note": "Stopt fabriek eerder? Dan tellen alleen actieve jaren mee", "tone": "error"},
                    ],
                    "callout": "Onderbouw de technische levensduur (bijv. 15 of 20 jaar) met leveranciersspecificaties.",
                },
            },
            {
                "title": "4. Rekencasus: Elektrificatie & 10-Jaars Aftopping",
                "durationSec": 75,
                "citation": "Praktijkberekening Rekenmodel kosteneffectiviteit VEKI 2026",
                "spokenText": (
                    "Een heldere rekensom laat zien hoe gevoelig dit model is. Stel, een chemiebedrijf investeert "
                    "als middelgrote onderneming één komma twee miljoen euro meerkosten in een proceseenheid "
                    "met tien jaar levensduur. Theoretisch geeft vijftig procent zeshonderdduizend euro "
                    "subsidie. De eenheid bespaart netto zeshonderdtwintig ton CO₂-equivalent per jaar. Over de "
                    "tienjarige levensduur is dat zesduizend tweehonderd ton. Keer tachtig euro levert dat "
                    "vierhonderdzesennegentigduizend euro op — precies het maximum dat RVO zal verlenen."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekensom: 10-Jaars Levensduur vs. €80/ton Plafond",
                    "subheading": "Middelgroot chemiebedrijf — €1.200.000 meerkosten (50% = €600k basis)",
                    "items": [
                        {"label": "Netto besparing per jaar", "value": "620 ton CO₂eq / jr", "note": "Na aftrek emissiefactor extra elektriciteit", "tone": "primary"},
                        {"label": "Cumulatief (10 jaar levensduur)", "value": "6.200 ton CO₂eq", "note": "Maximale subsidie = 6.200 × €80 = €496.000", "tone": "warning"},
                        {"label": "Aftopping t.o.v. 50%-eis (€600k)", "value": "-€104.000 gekort", "note": "Gevraagde VEKI wordt afgetopt op €496.000", "tone": "error"},
                    ],
                    "callout": "Tip: als de installatie aantoonbaar 15 jaar meegaat (9.300 ton × €80 = €744k), blijft de volle €600k behouden!",
                },
            },
            {
                "title": "5. Bijlage 3 (NOx) & Verbod op Emissieverplaatsing",
                "durationSec": 75,
                "citation": "Handleiding VEKI (april 2026), §2.2, §3.1 & Bijlage 3",
                "spokenText": (
                    "Twee technische controles in de handleiding worden vaak vergeten. Ten eerste mag een "
                    "VEKI-project de uitstoot niet van de ene sector naar de andere verplaatsen, maar moet het "
                    "totaal in Nederland echt omlaag. Ten tweede bevat Bijlage drie van de Handleiding VEKI "
                    "een verplichte toelichting op de NOx-emissieberekening voor verbrandings- of "
                    "procesinstallaties waarbij stikstofoxiden kunnen wijzigen. Zorg dus dat het CO₂-model "
                    "naadloos aansluit op vergunningen en milieu-effectrapportages."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Overige Emissievalkuilen (NOx, 2030 & Verplaatsing)",
                    "subheading": "Handleiding VEKI Bijlage 1 & Bijlage 3 + AGVV-voorwaarden",
                    "items": [
                        {"label": "1. Emissieverplaatsing naar NL-keten", "value": "Verboden", "note": "Bijv. gas stoken bij externe stoomleverancier i.p.v. intern", "tone": "error"},
                        {"label": "2. NOx-stijging niet getoetst", "value": "Bijlage 3 check", "note": "Documenteer stikstofoxiden bij omschakeling energiedrager", "tone": "warning"},
                        {"label": "3. Buitenlandse besparing claimen", "value": "Geen NL-effect", "note": "Alleen absolute CO₂-reductie binnen Nederland telt voor 2030", "tone": "neutral"},
                    ],
                    "callout": "Leg het energie- en emissieschema vóór/ná op één tekening vast als bijlage bij het Projectplan.",
                },
            },
            {
                "title": "6. Advieschecklist RVO CO₂-Rekenmodel",
                "durationSec": 80,
                "citation": "Handleiding VEKI (april 2026), §4.1 & §6",
                "spokenText": (
                    "Vóór het uploaden van het CO₂-rekenmodel doorloopt u deze vier controles. Eén: verifieer "
                    "dat de bespaarde gas- en elektriciteitshoeveelheden identiek zijn aan die in het "
                    "TVT-Excelmodel. Twee: gebruik uitsluitend de RVO-emissiefactoren uit het 2026-rekenmodel "
                    "en reken extra stroomverbruik eerlijk mee. Drie: onderbouw de technische levensduur van "
                    "tien, vijftien of twintig jaar om onnodige aftopping op €80 per ton te voorkomen. Vier: "
                    "bewijs de absolute Nederlandse reductie in 2030. In Track 3 gaan we naar de indiening."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Staps Controle CO₂-Rekenmodel",
                    "subheading": "Waterdichte onderbouwing van zowel effect als kosteneffectiviteit",
                    "items": [
                        {"label": "1. Systeemgrens & Balans", "value": "Vóór vs. Ná", "note": "Zelfde MJ/kWh/m³-cijfers als in TVT-Excel en Projectplan", "tone": "primary"},
                        {"label": "2. Emissiefactoren RVO", "value": "2026-model", "note": "Geen eigen GVO-nulstelling; Bijlage 1 GWP voor niet-CO₂", "tone": "warning"},
                        {"label": "3. Levensduur & €80/ton", "value": "10–15 jr horizon", "note": "Check of aftopping optreedt en pas budgetverwachting aan", "tone": "success"},
                        {"label": "4. 2030- & NOx-borging", "value": "NL-uitstoot", "note": "Absolute CO₂-daling in NL in 2030 en Bijlage 3 NOx-check", "tone": "neutral"},
                    ],
                    "callout": "Track 2 afgerond! In Module 75 bundelen we alle 5 verplichte modellen voor First-Time-Right indiening.",
                },
            },
        ],
        "quiz": [
            {
                "question": "Hoe gaat het RVO CO₂-rekenmodel om met extra elektriciteitsverbruik wanneer een klant een aardgasketel vervangt door een elektrische oven en beweert groene stroom met GVO's in te kopen?",
                "options": [
                    "Door de GVO's mag het elektriciteitsverbruik altijd op 0 gram CO₂ per kWh worden gezet",
                    "RVO hanteert de vaste nationale standaard-emissiefactor voor elektriciteit in het rekenmodel en trekt die emissies af van de gasbesparing",
                    "Alleen het aardgasverbruik telt mee; stroomverbruik wordt genegeerd",
                    "De klant mag zelf een internationale emissiefactor kiezen",
                ],
                "correct": 1,
                "explanation": "In het RVO CO₂-rekenmodel moet bij elektrificatie het extra stroomverbruik worden doorgerekend met de vaste RVO-standaardemissiefactoren; GVO's leiden niet tot 0-emissie.",
                "citation": "Rekenmodel kosteneffectiviteit en CO₂-berekening VEKI; Handleiding VEKI",
            },
            {
                "question": "Een bedrijf bespaart 800 ton CO₂ per jaar met een installatie die een technische levensduur heeft van 10 jaar. De theoretische VEKI-subsidie op basis van 40% meerkosten is €750.000. Hoeveel subsidie verleent RVO maximaal?",
                "options": [
                    "€750.000 (40% gaat boven het ton-plafond)",
                    "€960.000 (omdat RVO altijd met 15 jaar rekent)",
                    "€640.000 (10 jaar × 800 ton × €80/ton)",
                    "€80.000 (maximaal één jaar telt mee)",
                ],
                "correct": 2,
                "explanation": "De kosteneffectiviteitsgrens van €80/ton geldt over 15 jaar of over de gehele levensduur als die korter is dan 15 jaar (10 × 800 × €80 = €640.000).",
                "citation": "Handleiding VEKI (april 2026), §4.1; RVO.nl/veki",
            },
            {
                "question": "Waarvoor dient Bijlage 1 van de Handleiding VEKI (april 2026)?",
                "options": [
                    "De lijst van erkende maatregelen (EML)",
                    "De officiële omrekenfactoren van niet-CO₂-broeikasgassen (zoals CH₄, N₂O en koudemiddelen) naar CO₂-equivalenten",
                    "De maximale salarisschalen voor interne uren",
                    "De lijst van uitgesloten SBI-codes",
                ],
                "correct": 1,
                "explanation": "Bijlage 1 bevat de omrekenfactoren (GWP) om de afvang of vermindering van niet-CO₂-broeikasgassen om te rekenen naar tonnen CO₂-equivalenten.",
                "citation": "Handleiding VEKI (april 2026), §2.2 & Bijlage 1",
            },
            {
                "question": "Een multinational wil met een nieuwe efficiënte productielijn in Nederland de productie uit een oude Belgische fabriek overnemen. De lijn bespaart per eenheid product 30% energie, maar de totale uitstoot op de Nederlandse locatie stijgt. Is dit toegestaan in VEKI?",
                "options": [
                    "Ja, zolang het energieverbruik per geproduceerde ton daalt",
                    "Nee, ook bij uitbreiding of nieuwbouw moet het project leiden tot een absolute vermindering van de CO₂-emissies in Nederland in 2030",
                    "Ja, Europese CO₂-reductie in België telt gelijkwaardig mee",
                    "Alleen onder thema Circulaire Economie",
                ],
                "correct": 1,
                "explanation": "VEKI vereist expliciet dat het project bijdraagt aan een absolute vermindering van de CO₂-uitstoot in Nederland in 2030 (bijv. door elders in NL capaciteit af te bouwen).",
                "citation": "Handleiding VEKI (april 2026), §2.2 & §3.1",
            },
            {
                "question": "Welke extra emissietoets staat in Bijlage 3 van de Handleiding VEKI (april 2026)?",
                "options": [
                    "Een toelichting op de fijnstof-heffing",
                    "Een toelichting op de NOx-emissieberekening",
                    "Een berekening van de geluidsoverlast in dB(A)",
                    "Een berekening van de watervoetafdruk",
                ],
                "correct": 1,
                "explanation": "Bijlage 3 van de Handleiding VEKI 2026 geeft de toelichting op de NOx-emissieberekening naast de broeikasgastoets.",
                "citation": "Handleiding VEKI (april 2026), Bijlage 3",
            },
            {
                "question": "Waarom moet de bespaarde energiehoeveelheid (m³ gas / kWh stroom) in het RVO CO₂-rekenmodel exact overeenkomen met het TVT-Excelmodel?",
                "options": [
                    "Omdat de RVO-software bestanden anders automatisch weigert bij het uploaden",
                    "Omdat RVO-beoordelaars alle bijlagen kruislings controleren en tegenstrijdigheden leiden tot vertraging of twijfel aan de technische/economische haalbaarheid",
                    "Omdat een afwijking alleen voor het MKB verboden is",
                    "Alleen als de subsidie boven €1 miljoen ligt",
                ],
                "correct": 1,
                "explanation": "Consistentie tussen Projectplan, Begroting, TVT-Excel en CO₂-rekenmodel is cruciaal voor de beoordeling van de technische en economische haalbaarheid zonder vertragende vragenrondes.",
                "citation": "Handleiding VEKI (april 2026), §3.2 & §3.3",
            },
        ],
        "onePager": [
            {"title": "Plafond €80 / ton CO₂", "body": "Subsidie is begrensd op max €80 per ton vermeden CO₂ over 15 jaar (of kortere levensduur, bijv. 10-jaars horizon)."},
            {"title": "Absolute Reductie NL 2030", "body": "Elk project (ook uitbreiding/nieuwbouw) moet leiden tot absolute CO₂-daling in Nederland in 2030."},
            {"title": "Netto Elektrificatie-Effect", "body": "Trek de emissie van extra ingekochte elektriciteit (vaste RVO-factor, geen GVO=0) altijd af van de gasbesparing."},
            {"title": "Niet-CO₂ Gassen (Bijlage 1)", "body": "Reductie van CH₄, N₂O en koudemiddelen telt mee na omrekening met de Bijlage 1 GWP-factoren naar CO₂-eq."},
            {"title": "Geen Afwenteling", "body": "Emissies mogen niet simpelweg verschuiven naar een toeleverancier of andere sector in Nederland."},
            {"title": "NOx-Toets (Bijlage 3)", "body": "Verifieer en bereken eventuele wijzigingen in NOx-emissies volgens Bijlage 3 van de Handleiding VEKI."},
            {"title": "Levensduur Onderbouwen", "body": "Documenteer een technische levensduur >= 15 jaar met leveranciersspecificaties om onnodige 10-jaars aftopping te vermijden."},
            {"title": "100% Balans-Synchronisatie", "body": "Gebruik identieke energie- en productiecijfers in TVT-Excel, CO₂-rekenmodel, Begroting en Projectplan."},
        ],
    },
])

MODULES.extend([
    {
        "id": 75,
        "code": "Module 75",
        "scheme": "VEKI",
        "track": "Indiening, Samenloop & Realisatie",
        "level": "Basis",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst (VOORAF)",
        "title": "De 5 Verplichte RVO-Bijlagen voor een Volledige VEKI-Indiening (First-Time-Right)",
        "durationSec": 430,
        "durationLabel": "7:10",
        "estManualReadMin": 55,
        "teams": ["Alle teams", "Industrie", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO.nl/veki (Uw aanvraag voorbereiden / Modellen); Handleiding VEKI (april 2026), §5 & §6",
        "legalBasis": "RNES Titel 4.6; Kaderbesluit nationale EZK- en LNV-subsidies (indieningsvereisten & compleetheid)",
        "context": {
            "policyWhy": (
                "Bij verdeling op volgorde van binnenkomst maakt het RVO-portaal geen voorbehoud voor half "
                "ingevulde dossiers: de rechtsgeldige ontvangstdatum gaat pas lopen zodra de aanvraag volledig "
                "is. Door vijf gestandaardiseerde RVO-modellen plus financiële bewijsstukken vooraf "
                "'First-Time-Right' te eisen, voorkomt RVO vervuiling van de wachtrij en borgt zij gelijke "
                "beoordeling van €123,2 mln aan industriële investeringsdossiers."
            ),
            "clientSignals": [
                '"We sturen vast het Model projectplan en de offerte op, en mailen het TVT-Excel volgende week na." → Stop! Een onvolledige aanvraag krijgt géén wachtrijplek; pas als alle 5 modellen en bijlagen binnen zijn gaat de klok lopen.',
                '"Onze directeur heeft nog geen eHerkenning, maar we kunnen toch wel inloggen met zijn DigiD?" → Nee! Zakelijke aanvragen via Mijn RVO vereisen minimaal eHerkenning niveau 3 (of eigen intermediairmachtiging van het adviesbureau).',
                '"De accountant is nog bezig met de jaarrekening 2025, dus we slaan de financiële bijlagen over." → Risico op onvolledigheid! Lever de meest recente volledige jaarrekening van eigen entiteit én groep aan plus actuele cijfers indien nodig.',
                '"We hebben alleen één totaaloﬀerte van de leverancier, geen offerte voor de referentie-investering." → Zonder onderbouwing van het nulscenario kan RVO de meerkosten niet toetsen; vraag vooraf een schriftelijke richtprijs/offerte voor het gangbare alternatief op.',
                '"De financiële due diligence met onze huisbank loopt nog vier weken; kunnen we dan pas na afronding aanvragen?" → Nee! U kunt nú indienen, mits u in het projectplan helder de financieringspartijen, voorwaarden én de exacte tijdslijn van de due diligence opneemt.',
                '"We hadden vorig jaar een aanvraag voorbereid met de Word- en Excel-formats van 2025, die gebruiken we wel even opnieuw." → Gevaarlijk! RVO actualiseert jaarlijks de formulieren (zoals de 2026 EML-verklaring en tabbladen); download altijd vers van RVO.nl/veki.',
            ],
            "practiceCases": [
                {
                    "label": "Casus A — First-Time-Right indiening zonder herstelronde (Metaalcoating)",
                    "title": "Nieuwe elektrische poedercoatoven met compleet 8-delig indieningspakket",
                    "sector": "Industrie (Oppervlaktebehandeling, SBI 25.61, Kleinbedrijf)",
                    "investment": "€880.000 meerkosten; gevraagd 60% = €528.000",
                    "calculation": "Alle 5 RVO-modellen + OiM-verklaring + organogram + jaarrekeningen + 2 offertes + bankterm-sheet in één keer geüpload via eHerkenning 3",
                    "outcome": "Direct volledige indieningsdatum op dag 1; beschikking zonder aanvullende vragenrondes binnen 6 weken ontvangen.",
                },
                {
                    "label": "Casus B — Wachtrijverlies door ontbrekende OiM-groepsjaarrekening (Logistiek/Recycling)",
                    "title": "Kunststofsorteerlijn vertraagd door incomplete concernstukken",
                    "sector": "Afvalbeheer & Recycling (SBI 38.32, Middelgroot concern)",
                    "investment": "€3.100.000 meerkosten; gevraagd 50% = €1.550.000",
                    "calculation": "Aanvrager vergat de volledige geconsolideerde jaarrekening van de buitenlandse holding bij de OiM-verklaring te voegen; 24 dagen later hersteld",
                    "outcome": "Indieningsdatum verschoof 24 dagen naar achteren, precies voorbij de grens van de €123,2 mln budgetuitputting.",
                },
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "De 5 RVO-modellen wel vullen, maar de ondersteunende bewijsstukken vergeten",
                    "risk": "Naast de 5 verplichte RVO-modellen (Projectplan, Begroting, TVT, CO₂ en Geen EML) eist RVO ook de OiM-verklaring, organogram, volledige jaarrekeningen (entiteit + groep), offertes en financieringsbewijs; ontbreekt één stuk, dan bent u incompleet.",
                    "recovery": "Werk altijd met een strakke 10-punts uploadchecklist voor het secretariaat en controleer vóór verzenden dat elk tabblad van de Excels is doorgerekend.",
                },
                {
                    "rank": "#2",
                    "title": "Niet-ondertekende PDF's of ontbrekende machtiging bij intermediair",
                    "risk": "Als een adviesbureau indient met zijn eigen eHerkenning zonder geregistreerde ketenmachtiging, of als de bestuurdershandtekening op de EML- of OiM-verklaring ontbreekt, blijft de aanvraag hangen.",
                    "recovery": "Regel ketenmachtiging (eHerkenning niveau 3 voor RVO-diensten) al in week 1 van het adviestraject en check handtekeningen tegen het KVK-uittreksel.",
                },
                {
                    "rank": "#3",
                    "title": "Tabbladen of formules in de RVO Excel-modellen verbreken of verbergen",
                    "risk": "Het overschrijven van beveiligde cellen, invoegen van eigen tabbladen in het Model Begroting of opslaan als PDF in plaats van .xlsx veroorzaakt foutmeldingen bij RVO-beoordelaars.",
                    "recovery": "Laat de originele RVO .xlsx- en .docx-structuur intact en upload Excel-bestanden als werkend .xlsx-bestand (en ondertekende verklaringen als PDF).",
                },
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Verse 2026 RVO-formats & eHerkenning klaarzetten",
                    "detail": "Download op dag 1 alle 5 officiële modellen + de OiM-verklaring van RVO.nl/veki en verifieer eHerkenning niveau 3 / ketenmachtiging.",
                },
                {
                    "step": "2. De 5 kernmodellen inhoudelijk synchroniseren",
                    "detail": "Vul Model projectplan (Word), Model begroting (Excel), TVT-berekening (Excel), CO₂-rekenmodel (Excel) en Verklaring geen EML (PDF) met 100% gelijke cijfers.",
                },
                {
                    "step": "3. Bewijspakket verzamelen (OiM, Offertes, Financiering)",
                    "detail": "Voeg OiM-verklaring + beslisschema, organogram, volledige jaarrekeningen (entiteit + groep), investerings- en referentieoffertes en financieringsbewijzen/due-diligence-planning toe.",
                },
                {
                    "step": "4. Pre-submission audit & Directe bevestiging borgen",
                    "detail": "Laat het secretariaat/tweede adviseur een volledige 4-ogen-check doen op leesbaarheid, handtekeningen en bestandsformaten; archiveer de officiële indieningsbevestiging.",
                },
            ],
            "nlBestPractice": (
                "Hanteer in het team een verplichte 'T-minus 3 dagen freeze': drie dagen vóór indiening worden geen "
                "bedragen meer gewijzigd, controleert het secretariaat alle 5 RVO-modellen + financiële bijlagen op "
                "compleetheid en handtekeningen, en gaat de aanvraag gegarandeerd First-Time-Right het portaal in."
            ),
            "stackingLinks": [
                {
                    "label": "Bewaak de fatale verplichtingengrens vóórdat u het loket indient",
                    "relation": "Vervolgstap",
                    "targetModuleId": 76,
                },
                {
                    "label": "Check de EML-verklaring en bijlage VII/XIV Omgevingsregeling",
                    "relation": "Vervolgstap",
                    "targetModuleId": 73,
                },
                {
                    "label": "Wat volgt na volledige indiening en verlening? Voorschotten & vaststelling",
                    "relation": "Vervolgstap",
                    "targetModuleId": 79,
                },
            ],
        },
        "scenes": [
            {
                "title": "1. Waarom First-Time-Right Levensreddend is in 2026",
                "durationSec": 70,
                "citation": "RVO.nl/veki; Handleiding VEKI (april 2026), §3.2 & §5",
                "spokenText": (
                    "Bij VEKI telt maar één datum: de dag waarop RVO een volledig dossier ontvangt. Omdat het "
                    "budget van honderddrieëntwintig komma twee miljoen euro wordt verdeeld op volgorde van "
                    "binnenkomst, is een herstelverzoek wegens een ontbrekende bijlage een ramp. Elke dag dat "
                    "uw dossier incompleet is, schuift uw rangnummer naar achteren. First-Time-Right indienen "
                    "is daarom geen luxe, maar bittere noodzaak om vooraan in de rij te blijven."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Het Prinicpe van First-Time-Right bij Volgorde van Binnenkomst",
                    "subheading": "Alleen een volledig dossier claimt een geldige datumstempel",
                    "items": [
                        {"label": "Verplichte RVO-modellen", "value": "5 bestanden", "note": "1 Word, 3 Excels, 1 getekende EML-PDF", "tone": "primary"},
                        {"label": "Aanvullende bewijsstukken", "value": "OiM + Offertes + Fin.", "note": "Jaarrekeningen entiteit/groep, organogram, lening/eigen geld", "tone": "warning"},
                        {"label": "Toegang portaal", "value": "eHerkenning EH3", "note": "Of ketenmachtiging voor het adviesbureau", "tone": "neutral"},
                        {"label": "Straf bij incompleetheid", "value": "Datumverlies", "note": "Indieningsdatum schuift op naar dag van laatste aanvulling", "tone": "error"},
                    ],
                    "callout": "Tip: upload eerst in concept in Mijn RVO zodat alle velden rustig gecontroleerd kunnen worden.",
                },
            },
            {
                "title": "2. De 5 Verplichte RVO-Modellen Ontleed",
                "durationSec": 75,
                "citation": "RVO.nl/veki (Gebruik voor uw bijlagen de volgende modellen)",
                "spokenText": (
                    "Welke vijf officiële modellen moet u verplicht downloaden en vullen vanaf RVO punt nl? "
                    "Nummer één: Model projectplan VEKI in Word, voor techniek, referenties, planning en "
                    "financiering. Nummer twee: Model begroting VEKI in Excel, een uitgebreid werkboek van "
                    "tien tabbladen. Nummer drie: Berekening terugverdientijd VEKI in Excel voor de vijfjaarseis. "
                    "Nummer vier: Rekenmodel kosteneffectiviteit en CO₂-berekening VEKI in Excel. En nummer "
                    "vijf: de ondertekende PDF Verklaring VEKI-aanvraag: geen EML-maatregelen."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "De 5 Verplichte RVO-Modellen (2026)",
                    "subheading": "Stuk voor stuk verplicht in het officiële RVO-format",
                    "items": [
                        {"label": "1. Model projectplan VEKI (.docx)", "value": "Strategie & Techniek", "note": "3 referenties, planning <=4 jr, risico's, continuïteit & eigen financiering", "tone": "primary"},
                        {"label": "2. Model begroting VEKI (.xlsx)", "value": "AGVV-kosten & Meerkosten", "note": "Kostenposten, referentie-investering, netaansluiting, eigen uren", "tone": "success"},
                        {"label": "3. Berekening terugverdientijd (.xlsx)", "value": "TVT > 5,0 jaar", "note": "Zonder subsidie t.o.v. nulscenario met onderbouwde energieprijzen", "tone": "warning"},
                        {"label": "4. Rekenmodel CO₂ & kosteneff. (.xlsx)", "value": "<= €80/ton & 2030", "note": "Netto reductie in NL (incl. stroomcorrectie en Bijlage 1)", "tone": "primary"},
                        {"label": "5. Verklaring geen EML (.pdf)", "value": "Getekend", "note": "Omgevingsregeling bijlage VII & XIV; bevoegde bestuurder", "tone": "error"},
                    ],
                    "callout": "Gebruik nooit oude formats uit 2023–2025; download voor elke ronde de actuele 2026-versie.",
                },
            },
            {
                "title": "3. De Onmisbare Aanvullende Bewijsstukken",
                "durationSec": 75,
                "citation": "Handleiding VEKI (april 2026), §3.1 & §6; RVO.nl/veki",
                "spokenText": (
                    "Met alleen de vijf modellen bent u er nog niet! Voor de beoordeling van de financiële "
                    "gezondheid en staatssteunregels moet u ten eerste de Verklaring geen onderneming in "
                    "moeilijkheden met het beslisschema, een volledig concernorganogram en de meest recente "
                    "volledige jaarrekeningen van zowel de aanvrager als de groep bijvoegen. Voeg daarnaast de "
                    "leveranciersoffertes voor zowel het duurzame project als de referentie-investering toe, "
                    "plus concrete documentatie over de financiering van het eigen aandeel."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Aanvullende Verplichte Bewijzen bij Mijn RVO",
                    "subheading": "Zonder deze bewijsstukken dreigt een herstelverzoek of financiële afwijzing",
                    "items": [
                        {"label": "OiM-pakket & Jaarrekeningen", "value": "Entiteit + Groep", "note": "Verklaring geen OiM, beslisschema, organogram & volledige jaarcijfers", "tone": "error"},
                        {"label": "Offertes & Ramingen", "value": "Project + Referentie", "note": "Onderbouwen elk bedrag in de Model begroting VEKI", "tone": "primary"},
                        {"label": "Financiering eigen aandeel", "value": "Bank / Investeerder", "note": "Getekend contract of due-diligence tijdslijn + jaarcijfers financier", "tone": "warning"},
                    ],
                    "callout": "Vergeet bij buitenlandse moeders niet de geconsolideerde groepsjaarrekening te uploaden!",
                },
            },
            {
                "title": "4. Praktijkcasus: 6-Weekse Doorlooptijd naar Volledig Dossier",
                "durationSec": 70,
                "citation": "Praktijkplanning Subvention Academy (Metaalcoating 2026)",
                "spokenText": (
                    "Hoe ziet een succesvolle voorbereiding van zes weken eruit bij een MKB-metaalcoatingbedrijf "
                    "dat achthonderdtachtigduizend euro meerkosten aanvraagt? In week één checken we SBI, MKB-status, "
                    "drie referenties en eHerkenning. In week twee en drie verzamelen we de gesplitste offertes, "
                    "het nulscenario en de bank-term-sheet. In week vier bouwen we projectplan, begroting, TVT "
                    "en CO₂-model parallel. In week vijf tekent de bestuurder de EML- en OiM-verklaringen, en "
                    "in week zes gaat het volledig geauditeerde dossier zonder enige vertraging het portaal in."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "6-Weekse Sprint naar First-Time-Right (Metaalcoating, €528k)",
                    "subheading": "Van intake naar foutloze beschikking in 6 weken doorlooptijd",
                    "items": [
                        {"label": "Week 1–2: Basis & Tekenstop", "value": "Go/No-Go + EH3", "note": "Ketenmachtiging regelen, EML opschonen, 3 referenties borgen", "tone": "primary"},
                        {"label": "Week 3–4: 4 Inhoudelijke Modellen", "value": "Offertes + Excel", "note": "Word-projectplan en 3 Excels kruislings 100% gelijk trekken", "tone": "neutral"},
                        {"label": "Week 5–6: Handtekeningen & Upload", "value": "0 herstelvragen", "note": "Beschikking binnen 6 weken zonder verlies van rangnummer!", "tone": "success"},
                    ],
                    "callout": "Vroege start van ketenmachtiging en verzameling jaarrekeningen bespaart gemiddeld 2 weken.",
                },
            },
            {
                "title": "5. Technisch & Portaal-Valkuilen bij Uploaden",
                "durationSec": 70,
                "citation": "Handleiding VEKI (april 2026), §5 & §6",
                "spokenText": (
                    "Ook op de dag van verzenden gaat het nog weleens mis in Mijn RVO. Een klassieke fout "
                    "is het uploaden van Excel-modellen die als PDF zijn opgeslagen in plaats van als werkend "
                    "Excel-bestand, waardoor RVO de onderliggende formules niet kan controleren. Ook komen "
                    "onvolledige jaarrekeningen zonder toelichting of balansaansluiting voor, of het indienen "
                    "via het privé-eHerkenningsmiddel van een medewerker zonder juiste bevoegdheid. Check tot "
                    "slot altijd de maximale bestandsgroottes en bestandsnamen zonder vreemde tekens."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Portaal- & Bestandsvalkuilen in Mijn RVO",
                    "subheading": "Kleine administratieve missers met grote budgetgevolgen",
                    "items": [
                        {"label": "1. Excels als PDF uploaden", "value": "Afgekeurd format", "note": "Begroting, TVT en CO₂ altijd als werkend .xlsx uploaden", "tone": "error"},
                        {"label": "2. Publicatiestukken i.p.v. volledige jaarrekening", "value": "Incompleet voor OiM", "note": "KVK-uittrekselbalans is te summier; volledige jaarrekening vereist", "tone": "warning"},
                        {"label": "3. Vergeten eHerkenning-machtiging", "value": "Kan niet verzenden", "note": "Test portaaltoegang (EH3) minstens 1 week vóór streefdatum", "tone": "neutral"},
                    ],
                    "callout": "Bewaar de digitale ontvangstbevestiging met datum/tijdstempel direct in het klantdossier!",
                },
            },
            {
                "title": "6. Secretariaats- & Adviseurs-Pre-Flight Check",
                "durationSec": 70,
                "citation": "Subvention Academy Quality Protocol VEKI 2026",
                "spokenText": (
                    "Sluit de voorbereiding altijd af met onze vaste Pre-Flight Check door adviseur én "
                    "secretariaat samen. Liggen alle vijf officiële 2026-modellen klaar in het juiste "
                    "bestandsformaat? Zitten OiM-verklaring, organogram, volledige jaarrekeningen, dubbele "
                    "offertes en financieringsstukken erbij? Klopt elk totaalbedrag over alle documenten heen? "
                    "En staat op de werkvloer de bestelstop nog muurvast? Want dat brengt ons bij module "
                    "zesenzeventig: de fatale verplichtingengrens!"
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Staps Pre-Flight Check vóór Verzenden",
                    "subheading": "Samenwerking Adviseur + Secretariaat = First-Time-Right",
                    "items": [
                        {"label": "1. 5 Modellen-check", "value": "Docx + 3×Xlsx + PDF", "note": "Actuele 2026-versies, formules intact, geen beveiligingsfouten", "tone": "primary"},
                        {"label": "2. Financieel & OiM-pakket", "value": "Compleet", "note": "Volledige jaarrekeningen entiteit & groep + financieringsbewijs", "tone": "warning"},
                        {"label": "3. Handtekeningen & EH3", "value": "KVK-conform", "note": "EML- en OiM-verklaring getekend door bevoegd bestuurder", "tone": "success"},
                        {"label": "4. Bevestiging & Tekenstop", "value": "Vastleggen", "note": "Ontvangstbevestiging archiveren; pas dán eventueel contracteren", "tone": "neutral"},
                    ],
                    "callout": "Volgende stap: waarom één handtekening op een offerte vóór indiening fataal is (Module 76).",
                },
            },
        ],
        "quiz": [
            {
                "question": "Welke vijf officiële RVO-modellen moet elke VEKI-aanvraag in 2026 verplicht bevatten?",
                "options": [
                    "Alleen een offerte, jaarrekening, KVK-uittreksel, businesscase en EIA-melding",
                    "Model projectplan, Model begroting, Berekening terugverdientijd, Rekenmodel kosteneffectiviteit en CO₂-berekening, en Verklaring geen EML-maatregelen",
                    "Projectplan, SDE++-haalbaarheidsstudie, bouwvergunning, accountantsverklaring en energiecontract",
                    "Model begroting, leasecontract, GVO-certificaten, EML-checklist en bouwtekening",
                ],
                "correct": 1,
                "explanation": "De vijf verplichte RVO-modellen op RVO.nl/veki zijn: Model projectplan VEKI, Model begroting VEKI, Berekening terugverdientijd VEKI, Rekenmodel kosteneffectiviteit en CO₂-berekening VEKI, en Verklaring VEKI-aanvraag: geen EML-maatregelen.",
                "citation": "RVO.nl/veki (Bijlagen & Modellen); Handleiding VEKI §6",
            },
            {
                "question": "Wat gebeurt er als u uw VEKI-aanvraag op 1 juni indient zonder de volledige groepsjaarrekening, en u die pas op 22 juni nastuurt?",
                "options": [
                    "1 juni blijft gewoon uw rangnummer in de wachtrij",
                    "22 juni wordt de geldige indieningsdatum voor de volgorde van binnenkomst",
                    "RVO kent een boete van 5% subsidiekorting toe maar behoudt 1 juni",
                    "De aanvraag schuift automatisch door naar de ronde van 2027",
                ],
                "correct": 1,
                "explanation": "Bij volgorde van binnenkomst bepaalt het moment waarop een aanvraag volledig is (inclusief alle verplichte bijlagen) de plek in de rij: de wachtrijdatum schuift op naar 22 juni.",
                "citation": "Handleiding VEKI (april 2026), §3.2 & §5",
            },
            {
                "question": "Welk type jaarrekening moet u bijvoegen naast de OiM-verklaring en het organogram?",
                "options": [
                    "Alleen een verkorte KVK-publicatiebalans",
                    "De meest recente volledige jaarrekeningen van zowel de aanvragende entiteit als (indien van toepassing) de geconsolideerde groep",
                    "Een zelf getypt overzicht in Word van de omzet",
                    "Geen, RVO haalt alle cijfers zelf bij de Belastingdienst op",
                ],
                "correct": 1,
                "explanation": "Handleiding VEKI vereist de meest recente en volledige jaarrekeningen (niet alleen de KVK-publicatiestukken) van de eigen entiteit en de groep om continuïteit en OiM te beoordelen.",
                "citation": "Handleiding VEKI (april 2026), §3.1 (Financiële continuïteit) & Bijlage 4",
            },
            {
                "question": "De due diligence bij de bank voor financiering van de eigen bijdrage is op het moment van VEKI-indiening nog niet volledig afgerond. Wat is vereist om toch volledig te kunnen indienen?",
                "options": [
                    "Niets, u mag de financiering na beschikking pas benoemen",
                    "Beschrijf in het projectplan de beoogde financiers en voorwaarden, voeg beschikbare documenten toe en geef een concrete tijdsplanning inclusief de due-diligence-stappen en termijn",
                    "Vraag de bank alleen om een mondeling akkoord per telefoon",
                    "Laat dit onderdeel leeg tot het herstelverzoek",
                ],
                "correct": 1,
                "explanation": "Als externe financieringsovereenkomsten nog niet zijn getekend, moet bij indiening duidelijk zijn wie financiert, onder welke voorwaarden en met welke concrete tijdsplanning de due diligence wordt afgerond.",
                "citation": "Handleiding VEKI (april 2026), §3.1 (Externe financiering)",
            },
            {
                "question": "Welk inlogmiddel en formaat gelden bij indiening van de VEKI-aanvraag via Mijn RVO?",
                "options": [
                    "Persoonlijke DigiD en alle Excels omgezet naar PDF",
                    "eHerkenning (minimaal niveau 3, of ketenmachtiging bij intermediair) en de Excels uploaden als werkende .xlsx-bestanden",
                    "Alleen een e-mail aan klantcontact@rvo.nl",
                    "Inloggen met een KVK-nummer zonder wachtwoord",
                ],
                "correct": 1,
                "explanation": "Indienen verloopt digitaal via Mijn RVO met eHerkenning (niveau 3 / ketenmachtiging voor adviseurs), waarbij Begroting, TVT en CO₂-rekenmodel als werkende Excel-bestanden worden meegestuurd.",
                "citation": "RVO.nl/veki (Aanvraag voorbereiden); Handleiding VEKI §5",
            },
            {
                "question": "Waarom is het gevaarlijk om bij het indienen van VEKI de RVO-modellen van een vorig openstellingsjaar (bijv. 2023 of 2024) te hergebruiken?",
                "options": [
                    "Omdat de kleur van het logo is veranderd",
                    "Omdat RVO tabbladen, emissiefactoren en wettelijke verwijzingen (zoals de Omgevingsregeling bijlage VII/XIV in de EML-verklaring) actualiseert voor 2026",
                    "Omdat oude Excel-bestanden altijd een virus bevatten",
                    "Omdat het subsidiebedrag dan automatisch wordt gehalveerd",
                ],
                "correct": 1,
                "explanation": "Oude versies bevatten verouderde emissiefactoren of verouderde wetsverwijzingen (Activiteitenbesluit i.p.v. Omgevingsregeling), wat tot herstelverzoeken en rangnummerverlies leidt.",
                "citation": "RVO.nl/veki; Verklaring geen EML-maatregelen (april 2026)",
            },
        ],
        "onePager": [
            {"title": "1. Model projectplan VEKI", "body": "Word-format: onderbouw techniek, 3 referenties, planning <=4 jaar, risico's, continuïteit (solvabiliteit/liquiditeit) en eigen financiering."},
            {"title": "2. Model begroting VEKI", "body": "Excel-werkboek (.xlsx): directe capex-kosten, referentie-investering, netaansluiting (<=10 MVA), lease en geactiveerde interne uren."},
            {"title": "3. Berekening TVT VEKI", "body": "Excel-format (.xlsx): bewijs dat terugverdientijd zonder subsidie strikt > 5,0 jaar is t.o.v. nulscenario."},
            {"title": "4. Rekenmodel CO₂ & Kosteneff.", "body": "Excel-format (.xlsx): bewijs <= €80/ton CO₂ (15 jr of korter) en absolute NL-emissiereductie in 2030."},
            {"title": "5. Verklaring geen EML", "body": "Ondertekende 2026-PDF (Omgevingsregeling bijlage VII & XIV) door KVK-bevoegd bestuurder."},
            {"title": "Aanvullend Bewijspakket", "body": "OiM-verklaring + beslisschema, organogram, volledige jaarrekeningen (entiteit & groep), dubbele offertes en financieringsstukken."},
            {"title": "eHerkenning & Format", "body": "EH3 (of ketenmachtiging intermediair) vereist. Upload Excels altijd als werkend .xlsx, niet als platte PDF."},
            {"title": "Volledigheid = Rangnummer", "body": "Pas op de dag dat alle verplichte documenten compleet binnen zijn krijgt u uw officiële plek in de wachtrij."},
        ],
    },
    {
        "id": 76,
        "code": "Module 76",
        "scheme": "VEKI",
        "track": "Indiening, Samenloop & Realisatie",
        "level": "Basis",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst (VOORAF)",
        "title": "Fatale Verplichtingengrens: Geen Bestelling of Onomkeerbare Opdracht Vóór Indiening",
        "durationSec": 415,
        "durationLabel": "6:55",
        "estManualReadMin": 50,
        "teams": ["Alle teams", "Industrie", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Handleiding VEKI (april 2026), §3.1 & §3.3 (Start van de werkzaamheden); RVO.nl/veki",
        "legalBasis": "AGVV (EU) 651/2014 art. 6 (Stimulerend effect); Kaderbesluit nationale EZK- en LNV-subsidies",
        "context": {
            "policyWhy": (
                "Op grond van artikel 6 van de Europese AGVV mag staatssteun uitsluitend worden verleend als de "
                "subsidie een aantoonbaar 'stimulerend effect' heeft. Als een bedrijf al vóór indiening van de "
                "aanvraag een machine bestelt of bindende verplichtingen aangaat, bewijst het dat de investering "
                "ook zónder subsidie zou plaatsvinden — waarmee het recht op VEKI-subsidie definitief en "
                "onherstelbaar vervalt."
            ),
            "clientSignals": [
                '"De levertijd van de transformator en elektrische ketel is 14 maanden; onze technisch directeur heeft gisteren de opdrachtbevestiging getekend." → Alarmfase rood! Een onvoorwaardelijke opdrachtbevestiging of aanbetaling vóór VEKI-indiening maakt het hele project onherroepelijk niet-subsidiabel!',
                '"We hebben een stuk naastgelegen bedrijfsgrond aangekocht en de omgevingsvergunning al aangevraagd — zijn we nu al te laat?" → Nee! Grondaankoop, vergunningen aanvragen en voorbereidende haalbaarheidsstudies gelden NIET als start van de werkzaamheden.',
                '"Onze inkoopafdeling wil een Letter of Intent (LOI) met de machinebouwer sluiten om productiecapaciteit in de fabriek te reserveren." → Zeer voorzichtig! Als een LOI of reserveringsvergoeding juridisch bindend is of leidt tot afnameverplichting, ziet RVO dat als start. Teken niets zonder harde ontbindende/opschortende clausule, of wacht op de ontvangstbevestiging.',
                '"Mag ik direct na het klikken op verzenden in Mijn RVO gaan bestellen, of moet ik wachten op de beschikking?" → Na ontvangstbevestiging van indiening vervalt de fatale verplichtingen-uitsluiting, maar bestellen vóór de definitieve verleningsbeschikking is volledig voor eigen risico!',
                '"We hebben een aparte netverzwaringsofferte van TenneT of Enexis al maanden geleden getekend, terwijl we die netaansluiting nu willen opvoeren." → Check exact de datum en scope: eerdere onvoorwaardelijke opdracht voor een investeringspost maakt die post of het project riskant; toets direct of de netverzwaring al als start geldt.',
                '"Na verlening willen we rustig twee jaar wachten voordat we de eerste spullen bestellen." → Let op de andere tijdsgrens: ná de subsidiebeschikking moet het project juist binnen 6 maanden daadwerkelijk starten en binnen 4 jaar afgerond zijn!',
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Tijdige interventie voorkomt fatale aanbetaling (Voedingsindustrie)",
                    "title": "Ondertekening aankoopcontract voor damprecompressie-unit afgewend",
                    "sector": "Voedingsindustrie (SBI 10.61, Middelgroot)",
                    "investment": "€1.950.000 meerkosten; gevraagd 50% VEKI = €975.000",
                    "calculation": "Leverancier vroeg €100.000 aanbetaling op 12 mei voor productieslot. Adviseur zet directe stop op betaling/order en dient complete VEKI in op 26 mei; contract getekend op 28 mei (op eigen risico) óf na beschikking",
                    "outcome": "€975.000 VEKI-subsidie volledig behouden door een ingebouwde bestelstop van slechts 14 dagen.",
                },
                {
                    "label": "Casus B — Eerder ondertekende netaansluiting & machine-order (Fataal verzuim)",
                    "title": "Verplichting 3 weken vóór indiening ondertekend in ERP-systeem",
                    "sector": "Metaalindustrie (SBI 25.11, Grootbedrijf)",
                    "investment": "€3.200.000 meerkosten; ordernummer gedateerd 18 april, VEKI ingediend op 12 mei",
                    "calculation": "Bij beoordeling (of latere vaststellingscontrole) controleert RVO factuur- en opdrachtdata; datum 18 april ligt vóór 12 mei",
                    "outcome": "Integrale afwijzing (of volledige terugvordering bij vaststelling) wegens ontbreken stimulerend effect. Enige redding: binnen 3 maanden na 18 april EIA melden!",
                },
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Verwarren van EIA-meldingstermijn (achteraf) met VEKI-indiening (vooraf)",
                    "risk": "Ondernemers die gewend zijn aan EIA of MIA ('binnen 3 maanden ná bestelling melden'), bestellen eerst de machine en bellen daarna de subsidieadviseur voor VEKI — wat bij VEKI dodelijk is.",
                    "recovery": "Zet bij alle industriële adviesklanten standaard een 'Subsidiepoort vóór Inkoop': elke kapitaalinvestering > €75.000 moet langs het subsidieteam vóórdat Inkoop een PO uitstuurt.",
                },
                {
                    "rank": "#2",
                    "title": "Schijn-voorwaardelijke contracten of een bindende aanbetaling vóór indiening",
                    "risk": "Een overeenkomst met een niet-terugvorderbare aanbetaling of boeteclausule bij niet-afname is volgens RVO een onomkeerbare verplichting — ook al staat er in de voettekst 'onder voorbehoud van financiering'.",
                    "recovery": "Teken vóór indiening alleen vrijblijvende offertes; mocht een slotreservering echt onvermijdelijk zijn, leg die dan strikt juridisch vrijblijvend vast met een expliciete opschortende voorwaarde op VEKI-indiening én 100% restitutie.",
                },
                {
                    "rank": "#3",
                    "title": "Na verlening te lang stilzitten (vergeten van de 6-maands startplicht)",
                    "risk": "Vóór indiening mag u niet starten, maar ná de verleningsbeschikking móét u binnen 6 maanden starten met de werkzaamheden, anders riskeert u intrekking van de subsidie.",
                    "recovery": "Zet direct na ontvangst van de VEKI-beschikking een harde mijlpaal in de agenda op maand 3 en maand 5 voor het plaatsen van de eerste bindende order of start bouw.",
                },
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Directe Inkoop- & Orderstop afkondigen",
                    "detail": "Stuur op dag 1 van het adviestraject een formele e-mail naar directie én afdeling Inkoop: géén PO's, aanbetalingen of getekende opdrachten tot na VEKI-ontvangstbevestiging.",
                },
                {
                    "step": "2. Reeds uitgevoerde voorbereidingen toetsen",
                    "detail": "Controleer welke stappen al gezet zijn: grondaankoop, vergunningsaanvragen en haalbaarheidsstudies zijn toegestaan; controleer dat er geen bindende leveringsafspraken liggen.",
                },
                {
                    "step": "3. Risicogesprek over bestellen tussen indiening en beschikking",
                    "detail": "Leg schriftelijk vast dat starten ná indiening maar vóór definitieve beschikking formeel mag, maar volledig op eigen risico van de klant gebeurt bij een eventuele afwijzing.",
                },
                {
                    "step": "4. 6-Maanden startklok & 4-Jaars eindklok bewaken",
                    "detail": "Plan de daadwerkelijke opdrachtverstrekking binnen 6 maanden na beschikking (om niet in verzuim te raken) en bewaak afronding binnen 4 jaar.",
                },
            ],
            "nlBestPractice": (
                "Stuur bij de kick-off van elk VEKI-dossier een verplichte 'Inkoop-Waarschuwing' naar zowel de CFO "
                "als de inkoper (met kopie naar het secretariaat), en vraag het volledige offertetijdpad op zodat "
                "geen enkel machine-slot per ongeluk wordt vastgelegd vóór de RVO-ontvangstbevestiging."
            ),
            "stackingLinks": [
                {
                    "label": "Zorg dat alle 5 RVO-bijlagen direct compleet klaarstaan vóór indiening",
                    "relation": "Vervolgstap",
                    "targetModuleId": 75,
                },
                {
                    "label": "Start binnen 6 maanden na verlening & voorschotten managen",
                    "relation": "Vervolgstap",
                    "targetModuleId": 79,
                },
                {
                    "label": "Is de order per ongeluk toch al getekend? Check binnen 3 maanden EIA als reddingsboei!",
                    "relation": "Combineren",
                    "targetModuleId": 1,
                },
            ],
        },
        "scenes": [
            {
                "title": "1. Wat is de Fatale Verplichtingengrens (AGVV art. 6)?",
                "durationSec": 70,
                "citation": "Handleiding VEKI (april 2026), §3.1 & §3.3; AGVV art. 6",
                "spokenText": (
                    "Als er één regel in de VEKI is die adviseurs nachtmerries bezorgt, dan is het de fatale "
                    "verplichtingengrens. Op grond van het Europese staatssteunrecht moet de subsidie een "
                    "stimulerend effect hebben. Daarom mag u pas starten met de werkzaamheden nádat de "
                    "volledige VEKI-aanvraag door RVO is ontvangen. Zodra een ondernemer vóór indiening een "
                    "bindende bestelling plaatst of een koopcontract tekent, vervalt het hele recht op VEKI "
                    "onherroepelijk."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Tijdlijn van Verplichtingen in VEKI 2026",
                    "subheading": "Strikte scheiding vóór indiening, na indiening en na verlening",
                    "items": [
                        {"label": "Vóór indiening", "value": "GEEN verplichtingen", "note": "Elke onomkeerbare opdracht of aanbetaling is fataal", "tone": "error"},
                        {"label": "Tussen indiening & beschikking", "value": "Op eigen risico", "note": "Juridisch toegestaan na ontvangstbevestiging, risico bij afwijzing", "tone": "warning"},
                        {"label": "Ná verleningsbeschikking", "value": "Start <= 6 maanden", "note": "Project moet binnen 6 mnd starten na beschikking", "tone": "primary"},
                        {"label": "Totale realisatieduur", "value": "Max. 4 jaar", "note": "Volledig afgerond binnen 4 jaar na start werkzaamheden", "tone": "success"},
                    ],
                    "callout": "Onomkeerbaar besteld vóór indiening = 100% afwijzing of volledige terugvordering.",
                },
            },
            {
                "title": "2. Wat geldt wél en niet als 'Start van de Werkzaamheden'?",
                "durationSec": 70,
                "citation": "Handleiding VEKI (april 2026), §3.1; RVO / Holdwise toelichting",
                "spokenText": (
                    "Wat mag een bedrijf nu wél al voorbereiden voordat de VEKI-aanvraag de deur uit is, en "
                    "wat absoluut niet? Toegestaan zijn de aankoop van grond, het aanvragen van "
                    "omgevingsvergunningen, het opvragen van vrijblijvende offertes en het uitvoeren van "
                    "haalbaarheidsstudies. Verboden als start zijn het plaatsen van een definitieve, bindende "
                    "bestelling voor machines, het geven van een onherroepelijke bouwopdracht of het beginnen "
                    "met fysieke werkzaamheden op het terrein."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Groen vs. Rood vóór het Indieningsmoment",
                    "subheading": "Precieze afbakening van voorbereiding t.o.v. projectstart",
                    "items": [
                        {"label": "Aankoop grond, vergunningen & studies", "value": "TOEGESTAAN", "note": "Tellen onder AGVV niet als start van investeringswerkzaamheden", "tone": "success"},
                        {"label": "Vrijblijvende offertes opvragen", "value": "TOEGESTAAN", "note": "Zolang er geen afnameverplichting of boeteclausule aan hangt", "tone": "primary"},
                        {"label": "Bindende PO, aanbetaling of start bouw", "value": "FATAAL VERBODEN", "note": "Maakt het gehele project niet-subsidiabel onder VEKI", "tone": "error"},
                    ],
                    "callout": "Let op: bij netverzwaring met langdurige doorlooptijd geen onvoorwaardelijke realisatieopdracht tekenen vóór indiening!",
                },
            },
            {
                "title": "3. Hoe Herkent U Riskante Signalen bij Inkoop & Directie?",
                "durationSec": 70,
                "citation": "Adviespraktijk Subvention Academy; Handleiding VEKI §3.1",
                "spokenText": (
                    "In de praktijk gebeurt de fout zelden uit kwaadwilligheid, maar door gescheiden werelden "
                    "op de werkvloer. De technisch directeur onderhandelt over prijs en levertijd van een "
                    "warmtepomp of trafo, krijgt een deadline van de leverancier voor de jaarlijkse prijsverhoging "
                    "en zet snel zijn krabbel op een offerte of mailbevestiging. Of Inkoop betaalt alvast "
                    "tien procent aan om een productieslot vast te leggen. Ook per e-mail akkoord geven op een "
                    "offerte geldt juridisch al als een bindende overeenkomst!"
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Rode Vlaggen in de Klantcommunicatie",
                    "subheading": "Grijp direct in als u één van deze zinnen hoort",
                    "items": [
                        {"label": "'We hebben gisteren via mail akkoord gegeven'", "value": "Bindende opdracht!", "note": "Ook een e-mailbevestiging zonder formeel contract telt als start", "tone": "error"},
                        {"label": "'We betalen een kleine aanbetaling voor het slot'", "value": "Fataal risico", "note": "Betaling op een offerte bewijst start van verplichting", "tone": "error"},
                        {"label": "'Leverancier wil een LOI met boeteclausule'", "value": "Stopzetten", "note": "Elke boete bij afzien ondergraaft het stimulerend effect", "tone": "warning"},
                    ],
                    "callout": "Controleer bij de vaststelling ook altijd de opdrachtdata op alle facturen!",
                },
            },
            {
                "title": "4. Praktijkcasus: 14 Dagen Uitstel Redt €975.000",
                "durationSec": 70,
                "citation": "Praktijkcasus Subvention Academy (Voedingsindustrie 2026)",
                "spokenText": (
                    "Een sprekend voorbeeld uit de voedingsindustrie. Een middelgroot bedrijf wilde een "
                    "damprecompressie-unit van één komma vijfennegentig miljoen euro meerkosten aanschaffen. "
                    "De leverancier eiste op twaalf mei honderdduizend euro aanbetaling voor het productieslot. "
                    "Onze adviseur liet de directie direct de aanbetaling blokkeren en een opschortende "
                    "offerteverlenging tekenen. Op zesentwintig mei ging de volledige VEKI-aanvraag de deur "
                    "uit, en op achtentwintig mei werd besteld: bijna één miljoen euro cash gered."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Casus: €975.000 VEKI Gered door 14 Dagen Tekenstop",
                    "subheading": "Middelgroot voedingsbedrijf — Overige CO₂ (50% over €1,95 mln)",
                    "items": [
                        {"label": "12 mei: Geplande aanbetaling €100k", "value": "GEBLOKKEERD", "note": "Zou hele VEKI (€975k) hebben vernietigd", "tone": "error"},
                        {"label": "26 mei: Volledige VEKI-indiening", "value": "Datumstempel RVO", "note": "Alle 5 RVO-modellen + offertes + jaarrekeningen compleet", "tone": "primary"},
                        {"label": "28 mei+: Bestelling ná indiening", "value": "€975.000 behouden", "note": "Tussen indiening en beschikking is wel voor eigen risico!", "tone": "success"},
                    ],
                    "callout": "Is een bestelling toch al geplaatst? Controleer direct of EIA binnen 3 maanden nog kan!",
                },
            },
            {
                "title": "5. Valkuilen: Van EIA-Verwarring tot Te Laat Starten",
                "durationSec": 65,
                "citation": "Handleiding VEKI (april 2026), §3.1 & §7",
                "spokenText": (
                    "Let op drie valkuilen rond de verplichtingengrens. Eén: verwarring met EIA. Voor de "
                    "Energie-investeringsaftrek mag u juist achteraf melden binnen drie maanden ná bestelling, "
                    "maar bij VEKI is dat dodelijk. Twee: vage 'onder voorbehoud van subsidie'-clausules waar "
                    "toch kosten aan kleven. En drie: na de beschikking juist te lang wachten! U moet na "
                    "verlening binnen zes maanden daadwerkelijk starten en binnen vier jaar opleveren."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Tijdlijnvalkuilen (Vóór én Ná Indiening)",
                    "subheading": "Het nauwe venster tussen 'niet te vroeg' en 'niet te laat'",
                    "items": [
                        {"label": "1. Denken in EIA-termijnen", "value": "Achteraf = Fataal", "note": "EIA meldt binnen 3 mnd ná bestelling; VEKI strikt VOOR bestelling", "tone": "error"},
                        {"label": "2. Schijn-opschortende clausules", "value": "RVO prikt doorheen", "note": "Alleen 100% vrijblijvende optie zonder kosten blijft buiten schot", "tone": "warning"},
                        {"label": "3. Starttermijn > 6 mnd na beschikking", "value": "Intrekkingsrisico", "note": "Vraag tijdig uitstel via wijzigingsverzoek als vergunning uitloopt", "tone": "neutral"},
                    ],
                    "callout": "Accountant controleert bij subsidies >= €125.000 óók de contract- en opdrachtdata!",
                },
            },
            {
                "title": "6. Contract- & Inkoopprotocol voor de Praktijk",
                "durationSec": 70,
                "citation": "Subvention Academy Compliance Protocol VEKI 2026",
                "spokenText": (
                    "Zorg dat u dit protocol standaard inbouwt in elke industriële klantrelatie. Zet bij "
                    "intake meteen een schriftelijke inkoopstop op tafel. Beoordeel of reeds gedane "
                    "uitgaven uitsluitend vergunningen, grond of voorstudies betreffen. Laat eventuele "
                    "intenties pas na het binnenkomen van de RVO-ontvangstbevestiging omzetten in orders. "
                    "En blijkt een klant onverhoopt tóch te hebben getekend? Schakel dan pijlsnel naar onze "
                    "samenloop- en alternatievenmodule zevenenzeventig, zoals EIA."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Staps Verplichtingen- & Timingprotocol",
                    "subheading": "Bescherm het stimulerend effect van intake tot oplevering",
                    "items": [
                        {"label": "1. Tekenstop per e-mail (Dag 1)", "value": "Directie + Inkoop", "note": "Geen PO's, aanbetalingen of mail-akkoorden vóór indiening", "tone": "error"},
                        {"label": "2. Historiecheck voorbereiding", "value": "Grond/Studie OK", "note": "Controleer of eerdere stappen onder uitzonderingen vallen", "tone": "primary"},
                        {"label": "3. Order ná ontvangstbevestiging", "value": "Eigen risico tot verlening", "note": "Liefst wachten op beschikking; anders expliciet risico tekenen", "tone": "warning"},
                        {"label": "4. Start <= 6 mnd & Finish <= 4 jr", "value": "Mijlpaal bewaken", "note": "Documenteer start werkzaamheden met eerste opdrachtbevestiging", "tone": "success"},
                    ],
                    "callout": "Volgende stap: hoe combineert u VEKI optimaal met EIA, SDE++ en regionale fondsen (Module 77)?",
                },
            },
        ],
        "quiz": [
            {
                "question": "Welke handeling vóór het indienen van een VEKI-aanvraag is wél toegestaan zonder dat dit geldt als een fatale 'start van de werkzaamheden'?",
                "options": [
                    "Een bindende bestelling plaatsen voor de hoofdwarmtepomp met 10% aanbetaling",
                    "Grond aankopen, omgevingsvergunningen aanvragen en een voorbereidende haalbaarheidsstudie laten uitvoeren",
                    "Per e-mail een onvoorwaardelijke opdrachtbevestiging sturen voor de elektrische ketel",
                    "Starten met het storten van de betonnen fundering voor de nieuwe installatie",
                ],
                "correct": 1,
                "explanation": "Onder de AGVV-regels van VEKI gelden grondaankoop, voorbereidende haalbaarheidsstudies en het aanvragen van vergunningen niet als start van de werkzaamheden.",
                "citation": "Handleiding VEKI (april 2026), §3.1; Holdwise / RVO.nl",
            },
            {
                "question": "Een klant heeft gisteren een definitieve koopovereenkomst voor een elektrische oven getekend, en belt u vandaag voor VEKI-subsidie. Wat is uw oordeel?",
                "options": [
                    "Geen probleem als we de VEKI-aanvraag vandaag nog indienen",
                    "Fataal voor VEKI: door het ontbreken van stimulerend effect is VEKI uitgesloten; schakel direct naar EIA (melden binnen 3 maanden na opdrachtdatum)",
                    "Laat de leverancier de factuur vier maanden later dateren",
                    "U kunt nog aanvragen als u de aanbetaling terugdraait",
                ],
                "correct": 1,
                "explanation": "Een getekende koopovereenkomst vóór VEKI-indiening verbreekt het stimulerend effect (AGVV art. 6) en maakt VEKI onmogelijk; EIA (40% aftrek) kan wél tot 3 maanden ná opdrachtdatum worden gemeld.",
                "citation": "Handleiding VEKI (april 2026), §3.1 & §3.3; Brochure EIA 2026",
            },
            {
                "question": "Mag de ondernemer direct ná ontvangstbevestiging van de volledige VEKI-aanvraag, maar vóórdat de definitieve beschikking er is, al opdrachten verstrekken?",
                "options": [
                    "Nee, dat is net zo fataal als bestellen vóór indiening",
                    "Ja, dat verbreekt de verplichtingengrens niet meer, maar het gebeurt volledig op eigen financieel risico van de aanvrager",
                    "Alleen als het project kleiner is dan €500.000",
                    "Alleen na telefonische toestemming van een RVO-medewerker",
                ],
                "correct": 1,
                "explanation": "Zodra de volledige aanvraag is ingediend (ontvangstbevestiging), is aan het stimulerend effect voldaan; vervroegd starten vóór beschikking mag op eigen risico (risico bij afwijzing of budgetuitputting).",
                "citation": "Handleiding VEKI (april 2026), §3.1",
            },
            {
                "question": "Binnen welke termijn ná de VEKI-verleningsbeschikking moet het project verplicht starten, en binnen hoeveel tijd moet het zijn afgerond?",
                "options": [
                    "Starten binnen 1 maand en afronden binnen 1 jaar",
                    "Starten binnen 6 maanden na subsidieverlening en afronden binnen 4 jaar na start",
                    "Starten binnen 2 jaar en afronden binnen 10 jaar",
                    "Er gelden geen start- of eindtermijnen bij VEKI",
                ],
                "correct": 1,
                "explanation": "Na de subsidieverlening moet binnen 6 maanden met de werkzaamheden worden gestart, en het project moet binnen 4 jaar na de start van de werkzaamheden zijn voltooid.",
                "citation": "Handleiding VEKI (april 2026), §3.1 & §7; Stcrt. 2025, 30380",
            },
            {
                "question": "Waarom controleert een accountant bij de eindvaststelling (vanaf €125.000 subsidie) onder meer de datums van offertes en opdrachtbevestigingen?",
                "options": [
                    "Alleen om het juiste btw-tarief te bepalen",
                    "Om vast te stellen dat de verplichtingen inderdaad pas ná de VEKI-indieningsdatum zijn aangegaan en de kosten binnen de projectperiode vallen",
                    "Alleen om te kijken of de leverancier uit Nederland komt",
                    "Dat doet een accountant nooit bij VEKI",
                ],
                "correct": 1,
                "explanation": "Als bij eindcontrole blijkt dat onomkeerbare verplichtingen al vóór indiening waren aangegaan, kan RVO de subsidie alsnog intrekken en het voorschot terugvorderen.",
                "citation": "Handleiding VEKI (april 2026), §3.1 & §7",
            },
            {
                "question": "Een machineleverancier vraagt vóór indiening om een 'reserveringsvergoeding' met bindende afnameverplichting om een productieslot vast te zetten. Hoe adviseert u?",
                "options": [
                    "Gewoon tekenen, dat ziet RVO niet",
                    "Niet tekenen: een bindende afnameverplichting geldt als start; vraag uitstel tot na indiening of beding een strikt vrijblijvende, kosteloos herroepbare optie",
                    "Zet de factuur op naam van de dochter-BV",
                    "Boek de reserveringsvergoeding als advieskosten",
                ],
                "correct": 1,
                "explanation": "Elke onomkeerbare economische verbintenis die het project vastlegt geldt als start van de werkzaamheden; wacht altijd tot ná de volledige indiening.",
                "citation": "Handleiding VEKI (april 2026), §3.1; AGVV art. 6",
            },
        ],
        "onePager": [
            {"title": "De Gouden Regel", "body": "Dien de VEKI-aanvraag altijd volledig in VOORDAT enige bindende opdracht, koopovereenkomst of aanbetaling plaatsvindt."},
            {"title": "Wat is WEL start? (Verboden)", "body": "Getekende koopovereenkomst, mail-akkoord op offerte, bindende PO, aanbetaling op levering of fysieke bouwwerkzaamheden."},
            {"title": "Wat is GEEN start? (Toegestaan)", "body": "Grondaankoop, vergunningsaanvragen, haalbaarheidsstudies en vrijblijvende offertes zonder afnameverplichting."},
            {"title": "Tussen Indiening & Beschikking", "body": "Na ontvangstbevestiging van een volledige aanvraag mag op eigen risico worden gestart; bij afwijzing draagt klant 100% van de kosten."},
            {"title": "Startplicht ná Verlening", "body": "Na subsidieverlening moet u binnen 6 maanden daadwerkelijk starten (tijdig uitstel vragen via wijzigingsverzoek bij vertraging)."},
            {"title": "Realisatietermijn 4 Jaar", "body": "Het project moet binnen 4 jaar na de start van de werkzaamheden volledig zijn afgerond en in gebruik genomen."},
            {"title": "Verschil met EIA", "body": "EIA wordt achteraf gemeld (<= 3 maanden ná bestelling); VEKI moet strikt VOORAF worden aangevraagd."},
            {"title": "Reddingsboei bij Te Laat", "body": "Is toch al besteld vóór VEKI-indiening? Schakel binnen 3 maanden na opdrachtdatum over naar EIA (40% aftrek)."},
        ],
    },
    {
        "id": 77,
        "code": "Module 77",
        "scheme": "VEKI",
        "track": "Indiening, Samenloop & Realisatie",
        "level": "Specialist",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst (VOORAF)",
        "title": "VEKI Combineren met EIA, SDE++ & Regionale Fondsen: Staatssteunplafonds",
        "durationSec": 495,
        "durationLabel": "8:15",
        "estManualReadMin": 75,
        "teams": ["Industrie", "Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Handleiding VEKI (april 2026), §4.4 (Provincie/Gemeente) & §4.5 (EIA en MIA/Vamil); AGVV art. 8",
        "legalBasis": "AGVV (EU) 651/2014 art. 8 (Cumulatie); RNES Titel 4.6; Wet IB 2001 art. 3.42 (EIA) & 3.45 (MIA/Vamil)",
        "context": {
            "policyWhy": (
                "Grote industriële transitieprojecten stapelen vaak nationale, regionale en fiscale regelingen, "
                "maar het Europese staatssteunrecht (AGVV artikel 8) verbiedt overstimulering boven de geldende "
                "steunintensiteitsplafonds. Specifiek voor 2026 kent de Handleiding VEKI een cruciale actualiteit "
                "rondom de Energie-investeringsaftrek (EIA): omdat EIA een generieke fiscale maatregel is en geen "
                "staatssteun, mag stapelen vaak slimmer dan adviseurs denken — mits de fiscale grondslagcorrectie klopt."
            ),
            "clientSignals": [
                '"We hebben 40% VEKI ontvangen; mogen we over de hele investering ook nog 40% EIA aanvragen?" → Half juist, let op de 2026-regel! RVO brengt ontvangen EIA bij VEKI-vaststelling NIET meer in mindering, maar voor de EIA-aangifte moet de definitief vastgestelde VEKI-subsidie wél van de aanschafkosten worden afgetrokken (en vergeet de 3-maandsmeldtermijn niet!).',
                '"Onze klant vraagt voor dezelfde circulaire machine 50% VEKI én 45% MIA + Vamil aan." → Alarm! MIA\\Vamil is wél staatssteun onder AGVV en telt mee in het cumulatieplafond — RVO kort de VEKI als het steunmaximum wordt overschreden. Splits liever of vergelijk netto waarde.',
                '"De provincie en het JTF (Just Transition Fund) geven ook €400.000 subsidie voor ditzelfde project." → Altijd melden bij aanvraag én vaststelling! RVO telt alle overheidssteun op dezelfde kosten op en kapt VEKI af boven het AGVV-maximum (bijv. 40–60%).',
                '"We willen op onze e-boiler zowel VEKI als 15 jaar SDE++ ontvangen." → Pas op voor overstimulering! SDE++ is exploitatiesubsidie die RVO meeneemt in het steunkader en de MSK-toets; vaak kiest u óf SDE++ op de warmtebron óf VEKI op de interne procesintegratie.',
                '"Als we EIA pas over twee jaar benutten bij ingebruikname, kunnen we dan met melden wachten?" → Fataal! EIA moet binnen 3 maanden ná opdrachtbevestiging gemeld worden, los van het moment waarop u VEKI aanvraagt of vaststelt.',
                '"Mag WBSO op de eigen R&D-uren van een procesingenieur gecombineerd worden met VEKI?" → Ja, mits een glasheldere administratieve scheiding: R&D-uren (TRL < 8) in WBSO mogen niet tegelijk als geactiveerde bouwuren in de VEKI-begroting!',
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Optimale stapeling VEKI + EIA in 2026 (Middelgroot voedingsbedrijf)",
                    "title": "Elektrische procesketel + warmteterugwinning: VEKI + EIA op restinvestering",
                    "sector": "Voedingsindustrie (SBI 10.51, Middelgroot, Vpb 25,8%)",
                    "investment": "€2.000.000 investering (Energielijst-geschikt); referentie €500.000 -> €1.500.000 meerkosten",
                    "calculation": "VEKI (art. 36 + 10% MKB = 50% × €1,5M) = €750.000 cash. EIA wordt gemeld binnen 3 mnd na opdracht over restant na definitieve subsidie: (€2,0M - €750k) = €1,25M × 40% × 25,8% Vpb = €129.000 extra belastingvoordeel",
                    "outcome": "Gecombineerd netto voordeel €879.000 (€750k cash + €129k fiscaal), waarbij VEKI in 2026 het EIA-voordeel niet meer kort bij vaststelling!",
                },
                {
                    "label": "Casus B — Cumulatie VEKI + Provinciaal Fonds (JTF/EFRO) bij Grootbedrijf",
                    "title": "Circulaire kunststofrecycling met €1.000.000 regionale EFRO-bijdrage",
                    "sector": "Recycling (SBI 38.32, Grootbedrijf)",
                    "investment": "€4.000.000 meerkosten; AGVV art. 47 max steunintensiteit = 40% (€1.600.000)",
                    "calculation": "Provinciaal/EU-fonds keert €1.000.000 staatssteun uit; resterende ruimte onder 40%-AGVV-plafond = €1.600.000 - €1.000.000 = €600.000 VEKI",
                    "outcome": "VEKI-subsidie wordt verlaagd van €1,6 mln naar €600.000, tenzij regionale steun deels wordt gericht op kosten buiten de VEKI-begroting (zoals gebouw/voorbereiding).",
                },
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "De verouderde 2023-regel toepassen op VEKI + EIA (of de 3-maandstermijn EIA missen)",
                    "risk": "Vroeger bracht RVO bij VEKI-vaststelling EIA-voordeel in mindering; in 2026 hoeft dat bij VEKI-vaststelling niet meer, maar als de adviseur de 3-maandsklok van EIA na bestelling vergeet is het EIA-voordeel (€100k+) definitief weg.",
                    "recovery": "Meld geschikte bedrijfsmiddelen (o.a. Energielijst proceselektrificatie) altijd binnen 3 maanden na opdrachtbevestiging voor EIA, met vermelding/correctie van de verwachte of vastgestelde investeringssubsidie.",
                },
                {
                    "rank": "#2",
                    "title": "Provinciale subsidies, EFRO of Horizon niet melden bij de VEKI-aanvraag",
                    "risk": "Verzwijgen van andere overheidsbijdragen (gemeente, provincie, Europa of SDE++) leidt bij ontdekking tijdens de vaststelling of steuncontrole tot forse terugvordering inclusief wettelijke rente.",
                    "recovery": "Vul elke verwachte of ontvangen overheidsbijdrage (ook garanties en leningen met steunelement) volledig in bij het VEKI-aanvraagformulier en de begroting.",
                },
                {
                    "rank": "#3",
                    "title": "VEKI en MIA\\Vamil ongesplitst op exact hetzelfde bedrijfsmiddel stapelen",
                    "risk": "Omdat MIA\\Vamil wél kwalificeert als staatssteun, drukt de bruto steunwaarde van MIA\\Vamil de VEKI-ruimte direct weg onder het AGVV-plafond (en bovendien mogen EIA en MIA nooit samen op hetzelfde bedrijfsmiddel).",
                    "recovery": "Splits de investering op bedrijfsmiddelniveau: gebruik VEKI + EIA voor de energie-/CO₂-hoofdinstallatie en reserveer MIA\\Vamil alleen voor losse, niet-VEKI-gesubsidieerde milieuactiva.",
                },
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Volledige subsidiestapel & staatssteunkader inventariseren",
                    "detail": "Check welke overige regelingen spelen: EIA, MIA\\Vamil, SDE++, WBSO, regionale/provinciale fondsen, EFRO/JTF of Horizon Europe.",
                },
                {
                    "step": "2. Scheiding maken tussen Staatssteun vs. Generieke Fiscale Steun",
                    "detail": "Bereken het AGVV-maximum (40–70% meerkosten): alle overheidssteun incl. MIA, SDE++ en regionale subsidies telt mee; EIA is geen staatssteun maar verlaagt wel grondslag aan de fiscale kant.",
                },
                {
                    "step": "3. Bedrijfsmiddelen slim splitsen tussen regelingen",
                    "detail": "Plaats ongesubsidieerde installatiedelen (bijv. randapparatuur, civiele aanpassingen of referentiekosten) in aparte bedrijfsmiddelen voor EIA of MIA\\Vamil zonder dubbele dekking.",
                },
                {
                    "step": "4. Drie klokken synchroon bewaken (VEKI, EIA, SDE++)",
                    "detail": "VEKI vóór opdracht indienen; EIA binnen 3 maanden ná opdracht melden; bij SDE++ de jaarlijkse MSK-overstimuleringstoets (ca. 1 jaar na ingebruikname) meerekenen.",
                },
            ],
            "nlBestPractice": (
                "Teken vóór indiening altijd een 'Subsidiestapel-Matrix per Bedrijfsmiddel' voor de CFO en "
                "belastingadviseur: geef per factuurpost aan of VEKI, EIA, MIA of regionale steun van toepassing is, "
                "zodat zowel het AGVV-plafond als de 3-maandstermijn voor EIA vlekkeloos worden benut."
            ),
            "stackingLinks": [
                {
                    "label": "Combineer VEKI-restkosten met EIA (2026 spelregels & 3-maandsklok)",
                    "relation": "Combineren",
                    "targetModuleId": 1,
                },
                {
                    "label": "Bekijk specifieke EIA-codes voor industriële proceselektrificatie",
                    "relation": "Combineren",
                    "targetModuleId": 14,
                },
                {
                    "label": "Toets wanneer MIA\\Vamil een beter alternatief is voor niet-VEKI-activa",
                    "relation": "Alternatief",
                    "targetModuleId": 31,
                },
            ],
        },
        "scenes": [
            {
                "title": "1. Staatssteunplafonds onder AGVV Artikel 8",
                "durationSec": 80,
                "citation": "Handleiding VEKI (april 2026), §4.4 & §4.5; AGVV art. 8",
                "spokenText": (
                    "Grote investeringsprojecten komen al snel in aanraking met meerdere subsidies tegelijk: "
                    "VEKI, EIA, MIA-Vamil, SDE++, provinciale fondsen of Europese programma's zoals JTF en "
                    "EFRO. De gouden Europese spelregel onder artikel acht van de AGVV luidt: alle staatssteun "
                    "voor dezelfde subsidiabele kosten moet worden opgeteld en mag nooit het maximale "
                    "steunpercentage van dat thema — dertig tot zeventig procent afhankelijk van thema en "
                    "MKB-status — overschrijden. Overschrijding betekent dat RVO de VEKI-subsidie direct verlaagt."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Overzicht Samenloop & Staatssteunstatus (2026)",
                    "subheading": "Handleiding VEKI (april 2026) §4.4 & §4.5 — Wel of geen staatssteun?",
                    "items": [
                        {"label": "EIA (40% aftrek)", "value": "GEEN staatssteun", "note": "In 2026 geen aftrek bij VEKI-vaststelling; wél fiscale grondslagcheck", "tone": "success"},
                        {"label": "MIA\\Vamil (27–45%)", "value": "WEL staatssteun", "note": "Telt mee in AGVV-cumulatieplafond; niet samen met EIA op zelfde object", "tone": "warning"},
                        {"label": "SDE++ (OPEX 12–15 jr)", "value": "WEL staatssteun", "note": "RVO toetst cumulatie + MSK-overstimulering; vaak kiezen of splitsen", "tone": "error"},
                        {"label": "Provincie / EFRO / JTF", "value": "WEL staatssteun", "note": "Altijd melden; trekt ruimte weg onder AGVV-plafond op dezelfde kosten", "tone": "primary"},
                    ],
                    "callout": "Niet-gemelde overheidssteun leidt bij controle tot terugvordering plus rente!",
                },
            },
            {
                "title": "2. De 2026-Regel voor VEKI + EIA (Cruciale Update!)",
                "durationSec": 85,
                "citation": "Handleiding VEKI (april 2026), §4.5 (Combinatie met EIA)",
                "spokenText": (
                    "Let op een uiterst belangrijke verduidelijking in de Handleiding VEKI van april 2026 over "
                    "de combinatie met EIA. Omdat de Energie-investeringsaftrek een generiek belastingvoordeel is "
                    "en géén staatssteun, en EIA bovendien vrijwel altijd ná VEKI wordt aangevraagd, houdt RVO "
                    "bij zowel verlening áls vaststelling van de VEKI-subsidie in 2026 géén rekening met EIA. "
                    "Ontvangen EIA-voordeel wordt niet op de VEKI gekort! Aan de fiscale zijde geldt wel dat "
                    "definitief vastgestelde cashsubsidie in mindering gaat op de EIA-aanschafkosten."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "VEKI + EIA Combineren volgens Handleiding VEKI (2026)",
                    "subheading": "Asymmetrische behandeling: geen korting op VEKI, wél meldingstermijn EIA",
                    "items": [
                        {"label": "Bij VEKI-verlening & -vaststelling", "value": "Geen EIA-aftrek!", "note": "2026-handleiding: ontvangen EIA hoeft niet in mindering op VEKI", "tone": "success"},
                        {"label": "Bij de EIA-aanvraag / Belastingdienst", "value": "Vastgestelde VEKI aftrekken", "note": "Fiscale afschrijvings-/EIA-grondslag wordt verlaagd met definitieve cashsubsidie", "tone": "primary"},
                        {"label": "Harde EIA-termijn na opdracht", "value": "Binnen 3 maanden!", "note": "Verlies geen EIA door te wachten op VEKI-beschikking of oplevering", "tone": "error"},
                    ],
                    "callout": "Dubbelcheck altijd of de techniek exact voldoet aan een 2026 Energielijst-code!",
                },
            },
            {
                "title": "3. VEKI + MIA\\Vamil, SDE++ & Regionale Fondsen",
                "durationSec": 85,
                "citation": "Handleiding VEKI (april 2026), §4.4 & §4.5; SDE++ MSK-toets",
                "spokenText": (
                    "Hoe zit het met MIA-Vamil, SDE++ en provinciale subsidies? MIA en Vamil bevatten wél "
                    "staatssteun en mogen daarom niet met VEKI boven het AGVV-maximum uitkomen — en EIA en MIA "
                    "sluiten elkaar bovendien uit op hetzelfde bedrijfsmiddel. Bij SDE++ ontstaat snel "
                    "overstimulering door de Europese Milieusteunkader-toets: combineer alleen als u "
                    "verschillende installatiedelen scherp afbakent. Regionale bijdragen van provincie, "
                    "gemeente, EFRO of Just Transition Fund moet u direct melden en drukken de VEKI op dezelfde kosten."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Strategisch Splitsen bij MIA\\Vamil, SDE++ en Regiofondsen",
                    "subheading": "Voorkom korting door slimme afbakening per bedrijfsmiddel of kostensoort",
                    "items": [
                        {"label": "VEKI + MIA\\Vamil", "value": "Splits bedrijfsmiddelen", "note": "MIA alleen op niet-VEKI-onderdelen (bijv. waterzuivering buiten scope)", "tone": "warning"},
                        {"label": "VEKI + SDE++", "value": "MSK-overstimulering", "note": "SDE++ dekt productie-installatie (OPEX); VEKI eventueel procesintegratie", "tone": "error"},
                        {"label": "VEKI + Provincie / JTF / EFRO", "value": "Richt regiofonds anders", "note": "Zet regionale steun in op studies, bouw of niet-VEKI-onderdelen", "tone": "primary"},
                    ],
                    "callout": "Samenloop met WBSO? Houd TRL < 8 R&D-uren strikt gescheiden van geactiveerde bouwuren.",
                },
            },
            {
                "title": "4. Rekencasus: €2,0 mln Investering met VEKI + EIA",
                "durationSec": 85,
                "citation": "Rekenvoorbeeld Subvention Academy (2026, Vpb 25,8%)",
                "spokenText": (
                    "Laten we de opbrengst van slim stapelen voorrekenen voor een middelgroot voedingsbedrijf "
                    "dat twee miljoen euro investeert in een elektrische stoomketel en warmteterugwinning, met "
                    "vijfhonderdduizend euro referentiekosten. Op anderhalf miljoen meerkosten ontvangt de klant "
                    "vijftig procent VEKI onder artikel 36, oftewel zevenhonderdvijftigduizend euro cash. Over "
                    "het restant van één komma vijfentwintig miljoen euro benut de klant binnen drie maanden "
                    "ná opdracht veertig procent EIA-aftrek — goed voor honderdnegenentwintigduizend euro extra Vpb-voordeel!"
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Stapel-Rekensom: VEKI (50%) + EIA (40%) op €2,0 mln Project",
                    "subheading": "Middelgroot bedrijf (Vpb-tarief 25,8%) — meerkosten €1,5 mln (referentie €0,5 mln)",
                    "items": [
                        {"label": "1. VEKI-cashsubsidie (50% × €1,5M)", "value": "€750.000 direct cash", "note": "In 2026 geen aftrek voor later EIA-voordeel bij vaststelling", "tone": "success"},
                        {"label": "2. EIA-grondslag (€2,0M - €750k)", "value": "€1.250.000 restant", "note": "40% EIA = €500.000 extra winstaftrek (melden <= 3 mnd na order)", "tone": "primary"},
                        {"label": "3. Netto gecombineerd voordeel", "value": "€879.000 (44% totaal!)", "note": "€750k VEKI + €129k Vpb-besparing (+ evt. KIA checken)", "tone": "warning"},
                    ],
                    "callout": "Door de referentie-investering (€0,5M) te benutten in de EIA-grondslag verhoogt u het voordeel!",
                },
            },
            {
                "title": "5. Top-3 Stapelvalkuilen & Terugvorderingsrisico's",
                "durationSec": 80,
                "citation": "Handleiding VEKI (april 2026), §4.4, §4.5 & §7",
                "spokenText": (
                    "Waar gaat het bij samenloop mis in de adviespraktijk? Valkuil één is dat de "
                    "belastingadviseur achteraf op dezelfde machine MIA-Vamil claimt in de jaarrekening, "
                    "zonder dat de subsidieadviseur dit wist — waardoor RVO bij de VEKI-vaststelling achteraf "
                    "moet korten wegens AGVV-overschrijding. Valkuil twee is het missen van de "
                    "driemaandsmeldingstermijn voor EIA tijdens het wachten op de VEKI-beschikking. En "
                    "valkuil drie is het niet tijdig melden van regionale subsidies."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Samenloopvalkuilen die Cash Kosten",
                    "subheading": "Fiscale en subsidie-afdelingen moeten synchroon schakelen",
                    "items": [
                        {"label": "1. Ongecoördineerde MIA\\Vamil-melding", "value": "AGVV-overschrijding", "note": "Fiscalist meldt MIA op VEKI-activa -> korting op VEKI-cash", "tone": "error"},
                        {"label": "2. Wachten met EIA tot na VEKI-beschikking", "value": "3-maands grens gemist", "note": "VEKI-beoordeling duurt 8–16 weken; EIA-klok start bij bestelling!", "tone": "warning"},
                        {"label": "3. Regionale subsidie vergeten te melden", "value": "Terugvordering", "note": "Elke provinciale/EU-bijdrage verplicht opgeven bij aanvraag & vaststelling", "tone": "neutral"},
                    ],
                    "callout": "Stem bij opdrachtverstrekking altijd dezelfde dag nog de EIA-aanvraagklok af met de fiscalist!",
                },
            },
            {
                "title": "6. Architectuur voor Optimale Stapeling",
                "durationSec": 80,
                "citation": "Subvention Academy Stapelmethodiek 2026",
                "spokenText": (
                    "Bouw bij elk groter industrieel project vanaf dag één een gezamenlijke "
                    "subsidiestapel-matrix tussen u, de fiscalist en de CFO. Reserveer VEKI voor de "
                    "dure kerninstallatie met lange terugverdientijd. Zet op dag van bestellen direct de "
                    "driemaandsklok voor EIA aan op Energielijst-geschikte investeringsdelen. Benut "
                    "provinciale en Europese fondsen bij voorkeur voor voorstudies of randprojecten buiten de "
                    "VEKI-begroting. In module achtenzeventig passen we dit toe op concrete procesinstallaties."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Staps Stapelarchitectuur (VEKI + Fiscaal + Regio)",
                    "subheading": "Maximale netto steun binnen Europese staatssteunregels",
                    "items": [
                        {"label": "1. Regie met fiscalist & CFO", "value": "Dag 1 afstemming", "note": "Voorkom ongewenste samenloop EIA vs. MIA op zelfde factuur", "tone": "primary"},
                        {"label": "2. Kosten slim afbakenen", "value": "Per bedrijfsmiddel", "note": "VEKI + EIA op kernsysteem; regiofondsen op aparte randkosten", "tone": "success"},
                        {"label": "3. Dubbele meldingstermijn", "value": "VOOR + <= 3 mnd", "note": "VEKI strikt VOOR bestelling; EIA binnen 3 maanden NÁ bestelling", "tone": "warning"},
                        {"label": "4. Transparantie bij vaststelling", "value": "Alle steun melden", "note": "Overzicht van alle verleende overheidssteun bij eindverzoek", "tone": "neutral"},
                    ],
                    "callout": "Volgende stap: concrete praktijkcases met warmtepompen, restwarmte en elektrische ovens (Module 78).",
                },
            },
        ],
        "quiz": [
            {
                "question": "Hoe gaat RVO in 2026 volgens Handleiding VEKI §4.5 om met een combinatie van VEKI-subsidie en Energie-investeringsaftrek (EIA)?",
                "options": [
                    "EIA is verboden zodra u VEKI heeft aangevraagd",
                    "EIA is een fiscaal voordeel (geen staatssteun): RVO houdt bij verlening én vaststelling van VEKI géén rekening met EIA; wel wordt definitieve VEKI-subsidie bij de EIA-aangifte afgetrokken van de aanschafkosten",
                    "RVO kort de VEKI bij vaststelling standaard met 25% als ook EIA wordt benut",
                    "U mag EIA alleen over de reeds gesubsidieerde meerkosten berekenen zonder aftrek",
                ],
                "correct": 1,
                "explanation": "Handleiding VEKI (april 2026) §4.5 bepaalt expliciet dat EIA geen staatssteun is en bij verlening noch vaststelling van VEKI in mindering hoeft te worden gebracht; bij de EIA wordt definitief vastgestelde cashsubsidie wél afgetrokken van de fiscale grondslag.",
                "citation": "Handleiding VEKI (april 2026), §4.5",
            },
            {
                "question": "Waarom geldt voor de combinatie VEKI + MIA\\Vamil een strengere beperking dan voor VEKI + EIA?",
                "options": [
                    "MIA\\Vamil heeft een meldtermijn van 1 week",
                    "MIA\\Vamil kwalificeert wél als staatssteun onder het Europese steunkader en telt daardoor mee voor het maximale AGVV-steunplafond op dezelfde kosten",
                    "MIA\\Vamil is alleen voor agrarische bedrijven",
                    "VEKI mag nooit met enige fiscale regeling gecombineerd worden",
                ],
                "correct": 1,
                "explanation": "Omdat MIA\\Vamil staatssteun is, moeten VEKI en MIA\\Vamil samen binnen de maximale AGVV-intensiteit (bijv. 40–60%) blijven, waardoor cumulatie op dezelfde kosten vaak tot korting op de VEKI leidt.",
                "citation": "Handleiding VEKI (april 2026), §4.5; AGVV art. 8",
            },
            {
                "question": "Een bedrijf krijgt voor een circulair project met €3.000.000 meerkosten (max AGVV 40% = €1.200.000) óók €500.000 provinciale EFRO-subsidie op exact dezelfde investering. Wat gebeurt er met de VEKI-subsidie?",
                "options": [
                    "Het bedrijf krijgt €1.200.000 VEKI + €500.000 EFRO = €1.700.000",
                    "RVO verlaagt de VEKI naar €700.000 zodat de gezamenlijke staatssteun het 40%-AGVV-maximum (€1.200.000) niet overschrijdt",
                    "Beide subsidies worden integraal afgewezen",
                    "De provincie moet haar €500.000 terugvorderen",
                ],
                "correct": 1,
                "explanation": "Bij cumulatie van staatssteun op dezelfde subsidiabele kosten mag het geldende AGVV-steunplafond niet worden overschreden; RVO brengt de regionale bijdrage in mindering zodat het totaal binnen 40% blijft.",
                "citation": "Handleiding VEKI (april 2026), §4.4; AGVV art. 8",
            },
            {
                "question": "Wanneer moet de EIA-melding bij RVO plaatsvinden als u VEKI en EIA wilt combineren op een nieuwe warmtepomp?",
                "options": [
                    "Pas nadat de VEKI na 4 jaar is vastgesteld",
                    "Binnen 3 maanden ná de opdrachtbevestiging / besteldatum van de warmtepomp",
                    "Vóór het aanvragen van de VEKI-subsidie",
                    "Gelijktijdig met het invullen van het Model projectplan VEKI",
                ],
                "correct": 1,
                "explanation": "De EIA-termijn van 3 maanden start onverbiddelijk op de bestel- of opdrachtdatum, los van de doorlooptijd van de VEKI-beschikking of oplevering.",
                "citation": "Brochure EIA 2026; Handleiding VEKI §4.5",
            },
            {
                "question": "Wat is een belangrijk aandachtspunt bij het stapelen van VEKI met een SDE++-exploitatiesubsidie?",
                "options": [
                    "SDE++ is net als EIA geen staatssteun",
                    "SDE++ is langlopende exploitatiesubsidie (12–15 jaar) en valt onder Europese cumulatie- en MSK-overstimuleringsregels; vaak moet scherp worden gesplitst op installatiedelen om korting te voorkomen",
                    "SDE++ mag altijd onbeperkt bovenop 50% VEKI gestapeld worden op dezelfde ketel",
                    "VEKI vervalt zodra een bedrijf ook maar één zonnepaneel met SDE++ heeft",
                ],
                "correct": 1,
                "explanation": "Omdat zowel VEKI als SDE++ staatssteun zijn (en SDE++ de jaarlijkse MSK-overstimuleringstoets kent), kunnen ze op dezelfde installatie niet onbeperkt stapelen zonder verlaging.",
                "citation": "Handleiding VEKI (april 2026), §4.4; SDE++ MSK-toets",
            },
            {
                "question": "Een bedrijf heeft een eigen ingenieur die zowel R&D-werkzaamheden verricht voor een nieuw procesonderdeel als later de montage begeleidt. Hoe combineert u WBSO en VEKI rechtsgeldig?",
                "options": [
                    "Dezelfde loonuren van dezelfde maand in zowel WBSO als de VEKI-begroting opvoeren",
                    "Een strikte urenscheiding aanhouden: S&O-uren (ontwikkeling) alleen in WBSO en uitsluitend geactiveerde bouw-/installatie-uren na R&D in de VEKI-begroting",
                    "WBSO telt niet mee als overheidsregeling dus u mag alles dubbel opvoeren",
                    "WBSO en VEKI zijn op bedrijfsniveau volledig onverenigbaar",
                ],
                "correct": 1,
                "explanation": "S&O-activiteiten (WBSO) en geactiveerde uitvoeringsuren van het VEKI-investeringsproject moeten strikt gescheiden zijn in urenadministratie en kostengrondslag.",
                "citation": "Handleiding VEKI (april 2026), §4.3 & §4.4",
            },
        ],
        "onePager": [
            {"title": "VEKI + EIA (2026-Regel)", "body": "EIA is geen staatssteun: RVO kort de VEKI bij verlening/vaststelling in 2026 NIET. Bij de EIA trekt u definitieve VEKI af van aanschafkosten."},
            {"title": "Let op EIA-3-Maandsklok", "body": "Meld geschikte activa binnen 3 maanden ná opdrachtdatum voor EIA (40% aftrek), ook als VEKI nog in behandeling is."},
            {"title": "VEKI + MIA\\Vamil", "body": "MIA\\Vamil is WEL staatssteun; samenloop op dezelfde kosten botst op AGVV-plafonds. Splits liever naar aparte bedrijfsmiddelen."},
            {"title": "VEKI + SDE++", "body": "Exploitatiesubsidie (12–15 jr) wordt getoetst op AGVV/MSK-overstimulering. Baken scherp af: SDE++ op opwek vs. VEKI op procesintegratie."},
            {"title": "Provincie, Gemeente & EU", "body": "EFRO, JTF, Horizon en regionale subsidies zijn meldplichtig en verlagen VEKI indien het AGVV-maximum (40–70%) wordt geraakt."},
            {"title": "VEKI + WBSO", "body": "Mogelijk op projectniveau mits strikt gescheiden uren: S&O-uren in WBSO, alleen geactiveerde realisatie-uren in VEKI."},
            {"title": "Meldingsplicht Steun", "body": "Geef álle aangevraagde of verleende subsidies, garanties en overheidsleningen op bij zowel aanvraag als vaststelling."},
            {"title": "Stapel-Matrix per Factuur", "body": "Stem vóór bestelling met fiscalist en CFO per bedrijfsmiddel de optimale route (VEKI+EIA vs. MIA vs. SDE++) af."},
        ],
    },
])

MODULES.extend([
    {
        "id": 78,
        "code": "Module 78",
        "scheme": "VEKI",
        "track": "Indiening, Samenloop & Realisatie",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst (VOORAF)",
        "title": "Energie-intensieve Processen: Industriële Warmtepompen, Restwarmte & Elektrische Ovens",
        "durationSec": 475,
        "durationLabel": "7:55",
        "estManualReadMin": 65,
        "teams": ["Industrie", "Agrarisch", "Vastgoed"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Handleiding VEKI (april 2026), §2.2 & §3.1 (Netaansluiting & Waterstof/Warmte); Stcrt. 2026, 15135",
        "legalBasis": "AGVV art. 36 (Milieubescherming), art. 38 (Energie-efficiëntie), art. 46 (Stadsverwarming); RNES Titel 4.6",
        "context": {
            "policyWhy": (
                "De grootste industriële CO₂-klappers in Nederland zitten bij proceswarmte en hoogwaardige "
                "thermische processen boven 100 °C, waar aardgas nog dominant is. VEKI maakt juist deze "
                "kapitaalintensieve technieken — industriële warmtepompen, restwarmtekoppelingen en "
                "elektrische ovens — haalbaar, maar vereist scherp advies op vier knelpunten: COP versus "
                "netstroomemissies, netcongestie binnen vier jaar, en afbakening met ISDE, EIA en SDE++."
            ),
            "clientSignals": [
                '"We plaatsen een industriële lucht-waterwarmtepomp van 250 kWth om onze bedrijfshal te verwarmen." → Check direct ISDE vs. EIA! Voor gebouwverwarming of kleine warmtepompen is VEKI (TVT > 5 jr & min. €30k) vaak te zwaar; voor proceswarmte >100°C of megawatt-units is VEKI juist goud.',
                '"Onze elektrische stoomketel draait maar 1.200 uur per jaar als flexibele back-up." → Let op! Bij lage draaiuren zakt de jaarlijkse CO₂-reductie snel, waardoor het €80/ton-plafond de VEKI-subsidie fors kan aftoppen (en check of SDE++ voor e-boilers niet pas vanaf voldoende vollasturen werkt).',
                '"De netbeheerder geeft aan dat de 8 MVA verzwaring voor onze elektrische smeltoven pas in Q3 2031 wordt opgeleverd." → Alarm! VEKI vereist afronding binnen 4 jaar na start én absolute CO₂-reductie in Nederland in 2030. Zonder tijdige netcapaciteit wijst RVO het dossier af!',
                '"We willen onze restwarmte via een leiding van 1,5 km leveren aan het naburige logistieke centrum, maar we hebben nog geen contract." → Voor Lokale infra (art. 36/46) eist RVO concrete, herleidbare prognoses en getekende afnamecontracten om exploitatiewinst te toetsen.',
                '"Onze hoge-temperatuur warmtepomp haalt COP 2,4 bij 130 °C stoomlevering; bespaart dat wel netto CO₂ in het RVO-model?" → Reken altijd door! Bij lage COP en relatief hoge RVO-elektriciteitsemissiefactor daalt de netto CO₂-winst ten opzichte van aardgas aanzienlijk.',
                '"We bouwen een gasgestookte naverbrander met warmteterugwinning om op gas te besparen." → Verboden! Fossiel gestookte installaties (incl. aardgas) zijn in VEKI-thema Energie-efficiëntie en Overige CO₂ uitgesloten.',
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Hoge-temperatuur Warmtepomp + MVR (Zuivel/Voeding)",
                    "title": "Stoomrecompressie + industriële warmtepomp (115 °C) met netverzwaring",
                    "sector": "Voedingsindustrie (SBI 10.51, Middelgroot)",
                    "investment": "€3.200.000 totaal (warmtepomp, MVR, 4 MVA aansluiting); referentie nieuwe gasketel €600.000 -> €2.600.000 meerkosten",
                    "calculation": "COP gemiddeld 3,5 -> netto CO₂-winst 2.450 ton/jr (36.750 ton over 15 jr × €80 = €2,94M plafond); TVT zonder subsidie 6,9 jr; 50% art. 36 (+10% MKB) = €1.300.000 VEKI",
                    "outcome": "€1,3 mln cash + EIA op restant (€3,2M - €1,3M = €1,9M grondslag); aansluiting gerealiseerd binnen 22 maanden dankzij batterij-/piekafvlakking.",
                },
                {
                    "label": "Casus B — Externe Restwarmteleiding vs. Interne Warmteterugwinning (Chemie/Papier)",
                    "title": "Afbakening leidinginfra (Thema 3) t.o.v. afnemerswarmtewisselaars",
                    "sector": "Chemie & Energiedistributie (SBI 20.13 / 35.30, Grootbedrijf)",
                    "investment": "€2.800.000 leidinginfra tussen leverancier en buurfabriek + €900.000 installaties bij afnemer",
                    "calculation": "Onder Lokale infra (art. 36) is uitsluitend de €2,8M leidinginfra subsidiabel (minus verdisconteerde exploitatiewinst op getekende contracten); de €900k afnemerapparatuur valt erbuiten",
                    "outcome": "Door afnemerapparatuur in een apart VEKI- of EIA-dossier bij de afnemer onder te brengen blijft beide steun behouden.",
                },
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Netcongestie negeren bij elektrische ovens, e-boilers en grote warmtepompen",
                    "risk": "Als de netbeheerder pas ná 2030 kan verzwaren, valt zowel de 4-jaars realisatietermijn als de verplichte absolute CO₂-reductie in Nederland in 2030 in duigen — met afwijzing of intrekking tot gevolg.",
                    "recovery": "Voeg bij elektrificatieprojecten altijd een schriftelijke transportcapaciteitsbevestiging of congestie-oplossing (bijv. batterij, BESS/Flex-e of groepscontract) bij het projectplan.",
                },
                {
                    "rank": "#2",
                    "title": "Warmtepomp-COP te rooskleurig aannemen bij hoge procestemperaturen",
                    "risk": "Bij uitgaande temperaturen boven 100–130 °C daalt de werkelijke seizoens-COP (SCOP), waardoor zowel de gas-vs-stroom-cashbesparing als de netto CO₂-winst tegenvalt in RVO's toets.",
                    "recovery": "Laat de leverancier een uur-voor-uur jaarprofiel (SCOP bij werkelijke bron- en afgiftetemperaturen) aanleveren voordat u het TVT- en CO₂-rekenmodel vastlegt.",
                },
                {
                    "rank": "#3",
                    "title": "VEKI aanvragen waar ISDE of SDE++ veel geschikter is",
                    "risk": "Kleinere warmtepompen voor ruimteverwarming horen thuis in de ISDE (sneller en geen TVT > 5 jr eis); hele grote basislast-warmtepompen (>1–5 MWth) met laag capex-tekort maar hoge stroomkosten zijn vaak beter af in SDE++.",
                    "recovery": "Maak voor proceswarmte en ovens altijd een 3-weg vergelijking tussen VEKI (CAPEX cash), SDE++ (OPEX 12–15 jr) en ISDE/EIA (laagdrempelig).",
                },
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Thermodynamisch & COP-profiel toetsen",
                    "detail": "Check brontemperatuur, afgiftetemperatuur, draaiuren en realistische SCOP voor warmtepompen, of rendement voor elektrische ovens (inductie/IR/weerstand).",
                },
                {
                    "step": "2. Netaansluiting & 4-jaars/2030-tijdpad borgen",
                    "detail": "Verifieer benodigde MVA (subsidiabel tot 10 MVA/rato) en documenteer in het projectplan dat de netaansluiting binnen de 4-jaars uitvoeringsperiode en vóór 2030 werkt.",
                },
                {
                    "step": "3. Restwarmte: intern proces vs. externe levering splitsen",
                    "detail": "Interne warmteterugwinning hoort onder Energie-efficiëntie (30%+); externe warmte-overdracht naar derden valt onder Lokale Infra (50% op tekort + afnamecontracten).",
                },
                {
                    "step": "4. Optimale regelingkeuze: VEKI vs. SDE++ vs. ISDE/EIA",
                    "detail": "Vergelijk netto contante waarde van VEKI (+ EIA op restkosten) tegenover SDE++ (12/15 jr exploitatie) en kies het hoogste zekere rendement.",
                },
            ],
            "nlBestPractice": (
                "Vraag bij elk industrieel elektrificatie- of warmtepomptraject direct drie stukken op: het "
                "thermische uurprofiel (SCOP & draaiuren), de transportcapaciteitstoets van de netbeheerder en de "
                "referentieprijs van een nieuwe gasinstallatie — die drie samen bepalen binnen één dag de slaagkans."
            ),
            "stackingLinks": [
                {
                    "label": "Bekijk de specifieke EIA-kansen bij proceselektrificatie en warmtepompen",
                    "relation": "Combineren",
                    "targetModuleId": 14,
                },
                {
                    "label": "Kleinere zakelijke warmtepomp of thermische techniek? Check ISDE!",
                    "relation": "Alternatief",
                    "targetModuleId": 117,
                },
                {
                    "label": "Toets het juiste VEKI-thema en percentage (30–50% basis) voor uw installatie",
                    "relation": "Vervolgstap",
                    "targetModuleId": 69,
                },
            ],
        },
        "scenes": [
            {
                "title": "1. De Drie Industriële Werkpaarden in VEKI",
                "durationSec": 80,
                "citation": "Handleiding VEKI (april 2026), §2.2 & §3.1",
                "spokenText": (
                    "Binnen de Nederlandse industrie draait het merendeel van de VEKI-aanvragen om drie "
                    "technologiegroepen: industriële warmtepompen voor stoom en heet proceswater, "
                    "restwarmtebenutting — intern of over de erfgrens heen — en elektrische ovens of "
                    "e-boilers ter vervanging van aardgas. Alle drie zijn inmiddels bewezen op TRL acht tot "
                    "negen, maar kennen door hoge investeringskosten en netverzwaringen bijna altijd een "
                    "terugverdientijd boven vijf jaar zonder subsidie."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Top-3 Technieken in Energie-Intensieve Processen",
                    "subheading": "Waarom warmtepompen, restwarmte en elektrische ovens perfect passen in VEKI",
                    "items": [
                        {"label": "Industriële Warmtepomp", "value": "Art. 36 (40%) / 38 (30%)", "note": "MVR en HT-warmtepompen >80–150 °C (check SCOP & netstroom)", "tone": "primary"},
                        {"label": "Interne Restwarmte (WTW)", "value": "Art. 38 (30% + MKB)", "note": "Warmtewisselaars, ORC's; let goed op EML-uitsluiting!", "tone": "success"},
                        {"label": "Externe Restwarmte-infra", "value": "Art. 36/46 (tot 50%)", "note": "Leidingnet naar afnemers; minus exploitatiewinst", "tone": "warning"},
                        {"label": "Elektrische Ovens & Inductie", "value": "Art. 36 (40% + MKB)", "note": "Directe brandstofswitch; let scherp op 10 MVA-netaansluiting", "tone": "success"},
                    ],
                    "callout": "Check bij elke techniek: is het geen fossiel apparaat én staat het niet op de EML?",
                },
            },
            {
                "title": "2. Industriële Warmtepompen: COP, CO₂ & ISDE-Grens",
                "durationSec": 80,
                "citation": "Handleiding VEKI (april 2026), §2.2 & §4.1; RVO.nl/veki",
                "spokenText": (
                    "Bij industriële warmtepompen kijkt de adviseur eerst naar temperatuur en schaal. Gaat het "
                    "om een gebouwgebonden warmtepomp van vijftig kilowatt? Dan is ISDE of EIA vaak sneller. "
                    "Maar bij proceswarmte van negentig tot honderdvijftig graden of mechanische damprecompressie "
                    "loopt de investering snel in de miljoenen. Let in het CO₂-model wel op de seizoens-COP: "
                    "hoe lager het rendement, hoe hoger het stroomverbruik en hoe krapper de netto "
                    "CO₂-besparing onder het tachtig-euro-plafond."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Aandachtspunten Industriële Warmtepompen",
                    "subheading": "Thermodynamica vertalen naar het VEKI-rekenmodel",
                    "items": [
                        {"label": "Seizoens-COP (SCOP) >= 2,5–3,0", "value": "Netto CO₂-toets", "note": "Bij te lage SCOP eet stroomemissie de gasbesparing op", "tone": "warning"},
                        {"label": "VEKI vs. ISDE Zakelijk", "value": "Schaal & Proceswarmte", "note": "ISDE voor standaard warmtepompen; VEKI voor proces-maatwerk >€30k", "tone": "primary"},
                        {"label": "VEKI vs. SDE++", "value": "Vollasturen wegen", "note": "SDE++ loont bij zeer hoge vollasturen en krappe exploitatiemarge", "tone": "neutral"},
                    ],
                    "callout": "Vraag altijd het werkelijke temperatuur- en urenprofiel op i.p.v. een piek-COP uit de folder.",
                },
            },
            {
                "title": "3. Restwarmte: Intern Hergebruik vs. Externe Infra",
                "durationSec": 80,
                "citation": "Handleiding VEKI (april 2026), §2.2 (Energie-efficiëntie & Lokale infra)",
                "spokenText": (
                    "Bij restwarmte maakt VEKI een vlijmscherp onderscheid tussen binnen de poort en buiten "
                    "de poort. Gebruikt de fabriek rookgas- of proceswarmte intern voor eigen drogers of "
                    "voorverwarming? Dan zit u in Energie-efficiëntie of Overige CO₂-reductie, maar moet u "
                    "extra alert zijn op verplichte EML-maatregelen. Legt het bedrijf een stoom- of "
                    "warmwaterleiding aan naar omliggende bedrijven of een warmtenet? Dan geldt thema "
                    "Lokale Infrastructuur, mits afnamecontracten zijn onderbouwd."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Restwarmte Route A (Intern) vs. Route B (Extern Netwerk)",
                    "subheading": "Verkeerd gekozen route betekent onjuiste kostenbegroting",
                    "items": [
                        {"label": "Interne restwarmte (eigen fabriek)", "value": "Art. 38 / 36 (30–40%)", "note": "Check eerst of economizer/WTW geen verplichte EML is!", "tone": "warning"},
                        {"label": "Externe stoom-/warmwaterleiding", "value": "Lokale Infra (50%)", "note": "Art. 36/46; exploitatiewinst aftrekken op basis van contracten", "tone": "primary"},
                        {"label": "Afnemerapparatuur bij buren", "value": "Aparte aanvraag!", "note": "Niet subsidiabel in leidingdossier; afnemer dient zelf VEKI/EIA in", "tone": "error"},
                    ],
                    "callout": "Bij warmtenetten onder art. 46 AGVV moet minimaal 50% afvalwarmte worden gebruikt.",
                },
            },
            {
                "title": "4. Rekencasus: Elektrische Smeltoven & Netcongestie",
                "durationSec": 80,
                "citation": "Handleiding VEKI (april 2026), §3.1 & §3.3 (Looptijd & Netaansluiting)",
                "spokenText": (
                    "Een klassieke praktijkcasus zien we bij elektrische ovens, inductie en e-boilers. Stel, "
                    "een middelgroot zuivel- of metaalbedrijf investeert drie komma twee miljoen euro in een "
                    "warmtepomp met damprecompressie en een vier-MVA-netverzwaring, met zeshonderdduizend "
                    "euro referentiekosten. Over twee komma zes miljoen meerkosten ontvangt de klant één "
                    "komma drie miljoen euro VEKI. Maar let op: krijgt het bedrijf pas in 2031 netcapaciteit? "
                    "Dan wijst RVO af wegens overschrijding van de vierjaarstermijn en het 2030-criterium!"
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Casus: €3,2 mln Warmtepomp + MVR + 4 MVA Netverzwaring",
                    "subheading": "Middelgroot bedrijf — 50% VEKI (art. 36 + 10% MKB) = €1.300.000 cash",
                    "items": [
                        {"label": "Meerkosten (€3,2M - €0,6M gasketel)", "value": "€2.600.000", "note": "Inclusief 4 MVA aansluiting (volledig voor project)", "tone": "primary"},
                        {"label": "CO₂-toets (SCOP 3,5 -> 2.450 ton/jr)", "value": "36.750 ton (15 jr)", "note": "Max ruimte = €2,94 mln (€80/ton) -> geen aftopping!", "tone": "success"},
                        {"label": "Netcongestie-risico (4 jr & 2030)", "value": "Harde eis!", "note": "Toon netcapaciteit/batterij aan om afwijzing te voorkomen", "tone": "error"},
                    ],
                    "callout": "Geen volledige netcapaciteit vóór 2030? Onderzoek tussenoplossing met Flex-e of batterij.",
                },
            },
            {
                "title": "5. Top-3 Technische & Regelingvalkuilen",
                "durationSec": 75,
                "citation": "Handleiding VEKI (april 2026), §2.2 & §3.3",
                "spokenText": (
                    "Drie valkuilen duiken steeds opnieuw op bij energie-intensieve processen. Ten eerste: een "
                    "installatie met heel weinig draaiuren per jaar, zoals een piek-e-boiler, waardoor het "
                    "tachtig-euro-per-tonplafond de subsidie halveert. Ten tweede: onvoldoende vergunningen- of "
                    "levertijdenplanning voor trafo's, waardoor RVO twijfelt aan afronding binnen vier jaar. "
                    "En ten derde: projecten waarbij onder het mom van efficiëntie toch weer nieuwe "
                    "aardgasgestookte branders of WKK-units worden besteld."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Valkuilen bij Warmtepompen, Restwarmte & Ovens",
                    "subheading": "Waar technische aanvragen in 2026 op stranden",
                    "items": [
                        {"label": "1. Onhaalbare levertijd / netverzwaring", "value": "Overschrijdt 4 jaar", "note": "RVO wijst af als oplevering binnen 4 jaar niet aannemelijk is", "tone": "error"},
                        {"label": "2. Lage draaiuren -> €80/ton-afknijping", "value": "Korting op steun", "note": "Piek-installaties leveren te weinig ton CO₂ per capex-euro", "tone": "warning"},
                        {"label": "3. Verboden gascomponenten / WKK", "value": "Uitgesloten", "note": "Geen fossiele ketels, gasfornuizen of fossiele WKK in VEKI", "tone": "neutral"},
                    ],
                    "callout": "Plan bij lange trafo-levertijden de vergunning- en netbeheerder-mijlpalen scherp in!",
                },
            },
            {
                "title": "6. Advieschecklist Proceselektrificatie & Warmte",
                "durationSec": 80,
                "citation": "Handleiding VEKI (april 2026), §2.2, §3.1 & §4.5",
                "spokenText": (
                    "Sluit elk energie-intensief adviesproject af met vier vaste stappen. Eén: controleer "
                    "thermodynamisch of de COP en de jaarlijkse vollasturen voldoende CO₂-winst opleveren "
                    "onder tachtig euro per ton. Twee: check bij de netbeheerder en omgevingsdienst of de "
                    "vierjaars- en 2030-deadlines haalbaar zijn. Drie: toets direct naast VEKI óók EIA "
                    "proceselektrificatie, ISDE en SDE++ zodat de klant maximaal netto rendement haalt. En "
                    "vier: begeleid daarna het bevoorschotting- en vaststellingstraject strak zoals in module negenenzeventig."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Staps Procesadvies voor Elektrificatie & Warmte",
                    "subheading": "Van thermodynamica tot maximaal stapelrendement",
                    "items": [
                        {"label": "1. Thermische & Draaiuren-check", "value": "SCOP & €80/ton", "note": "Bereken netto gas-minus-stroom effect over 15 jaar", "tone": "primary"},
                        {"label": "2. Netcongestie & Vergunningen", "value": "<= 4 jr & in 2030", "note": "Bewijs tijdige trafo-/netbeschikbaarheid in het projectplan", "tone": "error"},
                        {"label": "3. Loketvergelijking", "value": "VEKI vs. SDE++/ISDE", "note": "Check ook EIA Categorie B / proceselektrificatie (Module 14)", "tone": "success"},
                        {"label": "4. Contractuele afbakening", "value": "Intern vs. Extern", "note": "Scheid netinfrastructuur (Thema 3) van afnemerapparatuur", "tone": "warning"},
                    ],
                    "callout": "Volgende stap: uw project is beschikt — hoe managet u voorschotten, rapportages en accountant (Module 79)?",
                },
            },
        ],
        "quiz": [
            {
                "question": "Een metaalgieterij wil overstappen op een elektrische smeltoven via VEKI, maar door zware netcongestie kan de netbeheerder de benodigde 6 MVA-verzwaring pas in 2031 leveren. Wat is het grootste risico bij VEKI-indiening in 2026?",
                "options": [
                    "Geen risico, RVO wacht automatisch tot de netbeheerder klaar is",
                    "Afwijzing door RVO omdat afronding binnen de maximale 4-jaarslooptijd én absolute CO₂-reductie in Nederland in 2030 niet aannemelijk zijn",
                    "De klant krijgt alleen een hogere MKB-opslag als compensatie",
                    "Het project verhuist automatisch naar het thema Lokale infrastructuur",
                ],
                "correct": 1,
                "explanation": "Handleiding VEKI §3.3 vermeldt expliciet dat RVO afwijst als niet aannemelijk is dat het project binnen 4 jaar wordt afgerond (incl. netaansluiting/vergunningen) en leidt tot absolute CO₂-reductie in Nederland in 2030.",
                "citation": "Handleiding VEKI (april 2026), §3.1 & §3.3",
            },
            {
                "question": "Waarom moet bij een industriële warmtepomp met een relatief lage seizoens-COP (bijv. SCOP 2,2 bij zeer hoge temperatuur) extra kritisch worden gekeken naar het CO₂-rekenmodel?",
                "options": [
                    "Warmtepompen onder SCOP 3,0 zijn per definitie verboden in VEKI",
                    "Een lagere COP betekent veel extra ingekochte elektriciteit met RVO-netemissie, waardoor de netto CO₂-reductie krimpt en het €80/ton-plafond de subsidie kan aftoppen",
                    "Omdat de terugverdientijd bij lage COP automatisch onder 2 jaar zakt",
                    "Omdat een warmtepomp onder SCOP 3,0 altijd op de EML staat",
                ],
                "correct": 1,
                "explanation": "Bij elektrificatie worden de CO₂-emissies van het extra elektriciteitsverbruik afgetrokken van de bespaarde gas-CO₂; een lagere COP drukt dus direct de netto CO₂-besparing en daarmee de €80/ton-ruimte.",
                "citation": "Handleiding VEKI (april 2026), §4.1 & RVO CO₂-rekenmodel",
            },
            {
                "question": "Een bedrijf legt een stoomleiding aan om restwarmte van de eigen fabriek over het industrieterrein te leveren aan een buurbedrijf. Welk deel van de kosten is wél en niet subsidiabel onder VEKI-thema Lokale Infrastructuur?",
                "options": [
                    "Alleen de apparatuur bij de afnemer is subsidiabel, de pijplijn niet",
                    "Alleen de transmissie-/distributie-infrastructuur tussen leverancier en afnemer (minus exploitatiewinst) is onder Thema 3 subsidiabel; afnemersapparatuur valt erbuiten",
                    "Zowel de pijplijn als een nieuwe gas-back-upketel zijn samen subsidiabel onder Thema 3",
                    "Restwarmteleidingen vallen onder Circulaire Economie (art. 47)",
                ],
                "correct": 1,
                "explanation": "Handleiding VEKI §2.2 bepaalt bij Lokale infrastructuur dat uitsluitend de infrastructuur voor verdeling tussen toeleverancier en afnemer subsidiabel is, en geen afnemersapparatuur.",
                "citation": "Handleiding VEKI (april 2026), §2.2 (Lokale infrastructuur)",
            },
            {
                "question": "Wanneer kiest u voor een zakelijke warmtepomp meestal beter voor ISDE of EIA in plaats van VEKI?",
                "options": [
                    "Wanneer de warmtepomp €5 miljoen kost en een TVT van 8 jaar heeft",
                    "Wanneer het gaat om kleinere of gestandaardiseerde warmtepompen (zoals ruimteverwarming) waar de benodigde VEKI-subsidie onder €30k blijft of de TVT <= 5 jaar is",
                    "Nooit, elke warmtepomp hoort verplicht in VEKI",
                    "Alleen als het bedrijf in het buitenland staat",
                ],
                "correct": 1,
                "explanation": "VEKI heeft een minimumdrempel van €30k (MKB) / €125k (groot), vereist TVT > 5 jaar en vijf complexe bijlagen; kleinere/korter terugverdiende warmtepompen zijn beter af met ISDE of EIA.",
                "citation": "RVO.nl/veki; Afbakening VEKI / ISDE / EIA 2026",
            },
            {
                "question": "Hoeveel afvalwarmte moet een energie-efficiënt stadsverwarmings- of koelingssysteem onder artikel 46 AGVV (Thema Lokale Infra) ten minste benutten?",
                "options": [
                    "Ten minste 10%",
                    "Ten minste 25%",
                    "Ten minste 50% afvalwarmte",
                    "100% zonder enige back-up",
                ],
                "correct": 2,
                "explanation": "Onder artikel 46 AGVV (Lokale infrastructuur) moet het gaan om transmissie, distributie en opslag voor energie-efficiënte stadsverwarming/-koeling dat ten minste 50% afvalwarmte gebruikt.",
                "citation": "Handleiding VEKI (april 2026), §2.2 (Lokale infra art. 46 AGVV)",
            },
            {
                "question": "Een bedrijf wil een elektrische stoomketel (e-boiler) inzetten die slechts 800 uur per jaar draait tijdens uren met negatieve stroomprijzen. Wat gebeurt er in het VEKI-model?",
                "options": [
                    "Dat is geen probleem; RVO kijkt alleen naar het opgestelde megawatt-vermogen",
                    "Door de lage draaiuren is de jaarlijkse CO₂-besparing laag, waardoor het €80/ton-plafond over 15 jaar de maximale subsidie sterk beperkt (en mogelijk onder het minimumbedrag duwt)",
                    "Negatieve stroomprijzen geven dubbele VEKI-subsidie",
                    "E-boilers zijn altijd onder Lokale Infra subsidiabel",
                ],
                "correct": 1,
                "explanation": "De totale subsidie is begrensd op €80 per ton daadwerkelijk vermeden CO₂ over 15 jaar; een piek-e-boiler met maar 800 vollasturen bespaart relatief weinig tonnen CO₂ per euro capex.",
                "citation": "Handleiding VEKI (april 2026), §4.1",
            },
        ],
        "onePager": [
            {"title": "Industriële Warmtepompen", "body": "Proceswarmte/MVR past in Overige CO₂ (40%+) of Energie-efficiëntie (30%+). Toets altijd SCOP en netto CO₂ na stroomemissie."},
            {"title": "Restwarmte Intern vs. Extern", "body": "Intern: art. 38/36 (let scherp op EML-uitsluiting!). Extern leidingnet: Thema 3 Lokale infra (50% op tekort minus exploitatiewinst)."},
            {"title": "Elektrische Ovens & E-Boilers", "body": "Brandstofswitch valt onder Overige CO₂ (40% + MKB); check voldoende draaiuren i.v.m. het €80/ton-CO₂-plafond."},
            {"title": "Netaansluiting <= 10 MVA", "body": "Verzwaring voor elektrische ovens/warmtepompen is subsidiabel (volledig of naar rato), mits tijdig opgeleverd."},
            {"title": "Netcongestie-Risico", "body": "Netlevering ná 2030 of >4 jaar na start leidt tot afwijzing. Onderbouw netcapaciteit of batterij/Flex-e in projectplan."},
            {"title": "Afnemerapparatuur (Thema 3)", "body": "Bij externe warmtenetten valt de apparatuur bij de afnemer buiten Thema 3; vraag die apart aan bij afnemer."},
            {"title": "Gasgestookte Installaties", "body": "Nieuwe aardgasketels, fossiele fornuizen en WKK-installaties op fossiele brandstoffen zijn verboden in VEKI."},
            {"title": "VEKI vs. SDE++ / ISDE / EIA", "body": "Kleine/standaard warmtepompen -> ISDE/EIA; extreem veel vollasturen -> toets SDE++ naast VEKI + EIA-restkosten."},
        ],
    },
    {
        "id": 79,
        "code": "Module 79",
        "scheme": "VEKI",
        "track": "Indiening, Samenloop & Realisatie",
        "level": "Specialist",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst (VOORAF)",
        "title": "Voorschotten, Voortgangsrapportages, Wijzigingsverzoeken & Vaststelling (Accountant)",
        "durationSec": 485,
        "durationLabel": "8:05",
        "estManualReadMin": 70,
        "teams": ["Industrie", "Secretariaat", "Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Handleiding VEKI (april 2026), hoofdstuk 7 (Als uw project subsidie krijgt); RVO.nl/veki (Bestuursverklaring & Format eindrapport)",
        "legalBasis": "Kaderbesluit nationale EZK- en LNV-subsidies (voorschotten, meldplicht, wijziging, vaststelling & controleverklaring); Awb Titel 4.2",
        "context": {
            "policyWhy": (
                "Na de verleningsbeschikking begint de echte uitvoeringstijd van maximaal vier jaar waarin een "
                "subsidie vaak onder druk staat door levertijden, scope-aanpassingen of kostenschommelingen. "
                "RVO verstrekt 90% voorschotten voor liquiditeit tijdens de bouw, maar borgt de rechtmatigheid "
                "via jaarlijkse voortgangsrapportages, voorafgaande wijzigingsverzoeken, een openbaar en "
                "vertrouwelijk eindrapport én een accountantscontroleverklaring vanaf €125.000 subsidie."
            ),
            "clientSignals": [
                '"De subsidie is verleend, dus krijgen we meteen 100% van het geld op de bank gestort?" → Nee! RVO betaalt tijdens uitvoering in totaal maximaal 90% in voorschotten uit; de laatste 10% wordt pas uitgekeerd na de definitieve subsidievaststelling.',
                '"Door vertraging bij de netbeheerder halen we de einddatum in onze beschikking niet, we leveren gewoon zes maanden later vaststelling in." → Zeer gevaarlijk! U moet vóóraf (tijdig vóór afloop van de einddatum!) een officieel wijzigingsverzoek voor verlenging indienen bij RVO.',
                '"De nieuwe machine bleek €200.000 duurder dan begroot, krijgen we bij de vaststelling 40% over de extra kosten erbij?" → Nee! De verleende subsidie is het harde maximum; worden de kosten lager, dan daalt de subsidie naar rato mee (en moet teveel voorschot worden terugbetaald)!',
                '"De nieuwe machine is uiteindelijk €300.000 goedkoper ingekocht dan begroot; mooi toch, de extra subsidie houden we?" → Fout! Vaststelling geschiedt op basis van werkelijke betaalde en geactiveerde kosten: lagere meerkosten betekent een lagere definitieve subsidie en terugbetaling van teveel ontvangen voorschot.',
                '"We hebben €95.000 VEKI-subsidie gekregen; moeten we nu een dure accountantscontroleverklaring regelen?" → Goed nieuws: onder €125.000 (€30.000 t/m €124.999) volstaat de RVO Bestuursverklaring VEKI! Pas vanaf €125.000 is een controleverklaring van een accountant verplicht.',
                '"Ons project duurt maar 10 maanden, moeten we dan ook jaarlijkse voortgangsrapportages sturen?" → Bij een looptijd van 12 maanden of korter is er in beginsel geen jaarlijkse tussenrapportage vereist; pas vanaf > 12 maanden rapporteert u jaarlijks.',
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Kostenonderschrijding & Accountantsvaststelling (>= €125.000)",
                    "title": "Elektrische oven valt €400.000 goedkoper uit dan begroot; controleverklaring accountant",
                    "sector": "Metaalindustrie (SBI 24.51, Middelgroot)",
                    "investment": "Begroot €2.000.000 meerkosten -> verleend 50% = €1.000.000 (€900.000 voorschotten ontvangen). Werkelijk betaald & geactiveerd: €1.600.000 meerkosten",
                    "calculation": "Definitieve subsidie = 50% × €1.600.000 = €800.000. Ontvangen voorschot was €900.000 -> klant moet €100.000 terugbetalen bij vaststelling!",
                    "outcome": "Door tijdige prognose door adviseur in de laatste voortgangsrapportage werd €100k liquiditeit gereserveerd en tekende de accountant een schone controleverklaring.",
                },
                {
                    "label": "Casus B — Tijdige wijzigingsaanvraag bij technische wijziging & uitstel (Chemie)",
                    "title": "Wisseling van leverancier + 9 maanden uitstel wegens lange levertijd warmtewisselaar",
                    "sector": "Chemie (SBI 20.14, Kleinbedrijf, €110.000 subsidie)",
                    "investment": "€183.333 meerkosten (60% = €110.000 subsidie); leverancier A ging failliet tijdens uitvoering",
                    "calculation": "Direct wijzigingsverzoek ingediend met nieuwe offerte (gelijke of betere CO₂-reductie) + verlenging binnen 4-jaarsgrens; vaststelling onder €125k met Bestuursverklaring VEKI",
                    "outcome": "RVO keurt de wijziging goed, bespaart klant €18.000 aan accountantskosten (Bestuursverklaring i.p.v. controleverklaring) en keert de laatste 10% (€11.000) uit.",
                },
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Afwijken van techniek, leverancier of planning zónder voorafgaand wijzigingsverzoek",
                    "risk": "Wie stilzwijgend een goedkoper of ander technisch systeem plaatst of de 6-maands starttermijn / einddatum overschrijdt zonder RVO-toestemming, riskeert korting of volledige intrekking bij de vaststelling.",
                    "recovery": "Dien bij elke substantiële wijziging in planning, techniek, eigendom/fusie of kostenstructuur onmiddellijk en vóóraf een formeel wijzigingsverzoek in via Mijn RVO.",
                },
                {
                    "rank": "#2",
                    "title": "Vergeten dat ook de betaalde facturen op naam van de aanvrager én betaald moeten zijn",
                    "risk": "Als facturen op naam van een zuster-BV of holding staan, of de laatste leveranciersfactuur nog niet is betaald (of verrekend met creditnota's) op het moment van vaststelling, schrapt de accountant die kostenpost.",
                    "recovery": "Zorg dat alle facturen en bankbetalingen 1-op-1 lopen via de aanvragende rechtspersoon, volledig zijn betaald én in de activastaat zijn opgenomen vóór de vaststellingsaanvraag.",
                },
                {
                    "rank": "#3",
                    "title": "De 10% eindafrekening niet opzijzetten voor mogelijke terugbetaling bij kostenmeevaller",
                    "risk": "Omdat RVO tijdens de bouw 90% voorschot overmaakt, kan een kostenmeevaller van >10% betekenen dat het bedrijf bij de eindvaststelling geld moet terugstorten aan RVO.",
                    "recovery": "Herbereken halfjaarlijks de werkelijke realisatiekosten ten opzichte van de beschikte begroting en informeer RVO via de jaarlijkse voortgangsrapportage zodra kosten flink dalen.",
                },
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Beschikking ontleden & Voorschotschema vastleggen",
                    "detail": "Noteer de startdeadline (6 mnd), einddeadline (4 jr max), eventuele mijlpalen en het 90%-voorschotritme direct in het adviessysteem.",
                },
                {
                    "step": "2. Jaarlijkse voortgangsrapportages (> 12 mnd) sturen",
                    "detail": "Rapporteer bij looptijden langer dan 12 maanden jaarlijks tijdig over voortgang, kostenrealisatie en planning in Mijn RVO.",
                },
                {
                    "step": "3. Wijzigingsverzoek vooraf bij afwijkingen",
                    "detail": "Vraag tijdig goedkeuring bij wijziging van einddatum, techniek, rechtsvorm/overname of budgetverschuivingen voordat wijzigingen onomkeerbaar worden doorgevoerd.",
                },
                {
                    "step": "4. Vaststelling met Eindrapport & Accountants-/Bestuursverklaring",
                    "detail": "Lever binnen de vaststellingstermijn het Format eindrapport VEKI (vertrouwelijk + openbaar), bewijs van werkelijke betaling/activering én Bestuursverklaring (<€125k) of Controleverklaring (>=€125k).",
                },
            ],
            "nlBestPractice": (
                "Richt vanaf dag één van de uitvoering een aparte 'VEKI-Auditmap' in op projectnummer (contracten, "
                "facturen op juiste BV-naam, bankafschriften en activaboeking) en betrek de controlerend accountant "
                "al halverwege de bouw als de subsidie >= €125.000 bedraagt: dat bespaart enorme correcties bij vaststelling."
            ),
            "stackingLinks": [
                {
                    "label": "Zorg dat bij aanvraag het 5-delige dossier al aansluit op latere vaststelling",
                    "relation": "Vervolgstap",
                    "targetModuleId": 75,
                },
                {
                    "label": "Controleer eventuele samenloopcorrecties (EIA/regiofondsen) bij vaststelling",
                    "relation": "Combineren",
                    "targetModuleId": 77,
                },
                {
                    "label": "Dreigt intrekking of afwijzing in de beoordeling/uitvoering? Bekijk herstelopties",
                    "relation": "Alternatief",
                    "targetModuleId": 80,
                },
            ],
        },
        "scenes": [
            {
                "title": "1. Voorschotten: De 90%-Regel en Betalingsritme",
                "durationSec": 80,
                "citation": "Handleiding VEKI (april 2026), hoofdstuk 7; Holdwise / RVO",
                "spokenText": (
                    "Gefeliciteerd, de VEKI-subsidie is verleend! Dan begint een nieuwe fase die adviseurs vaak "
                    "onderschatten. Tijdens de uitvoering van het project betaalt RVO maximaal negentig procent "
                    "van het verleende subsidiebedrag als voorschot uit — zonder mijlpalen volgens het "
                    "reguliere betaalritme of via afgesproken projectmijlpalen bij grote maatwerktrajecten. De "
                    "laatste tien procent houdt RVO achter als zekerheidsmarge totdat het project is "
                    "afgerond en definitief is vastgesteld."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Uitbetaling & Termijnen ná Verleningsbeschikking",
                    "subheading": "Handleiding VEKI (april 2026), Hoofdstuk 7",
                    "items": [
                        {"label": "Bevoorschotting tijdens bouw", "value": "90% van verlening", "note": "Met of zonder mijlpalen; 10% volgt pas bij vaststelling", "tone": "primary"},
                        {"label": "Starttermijn", "value": "<= 6 maanden", "note": "Daadwerkelijk starten binnen 6 mnd na beschikkingsdatum", "tone": "warning"},
                        {"label": "Maximale doorlooptijd", "value": "<= 4 jaar", "note": "Afronding binnen 4 jaar na start van de werkzaamheden", "tone": "success"},
                        {"label": "Voortgangsrapportage", "value": "Jaarlijks (> 12 mnd)", "note": "Verplicht voor alle projecten die langer dan 1 jaar duren", "tone": "neutral"},
                    ],
                    "callout": "Check de verleningsbeschikking altijd op project-specifieke rapportagedata en mijlpalen!",
                },
            },
            {
                "title": "2. Voortgangsrapportages & Wijzigingsverzoeken",
                "durationSec": 80,
                "citation": "Handleiding VEKI (april 2026), §7; Kaderbesluit EZK/LNV",
                "spokenText": (
                    "Duurt het project langer dan twaalf maanden? Dan bent u verplicht jaarlijks een "
                    "voortgangsrapportage in te dienen via Mijn RVO. Maar minstens zo belangrijk is het "
                    "tijdig indienen van een wijzigingsverzoek. Vertraagt de bouw door leveringsproblemen, "
                    "verandert er iets in de technische opzet, wordt een andere leverancier gekozen of vindt er "
                    "een juridische overname of fusie plaats? Vraag dan altijd vóóraf goedkeuring bij RVO — "
                    "achteraf melden kan leiden tot subsidiekorting."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Wanneer moet u een Wijzigingsverzoek Indienen?",
                    "subheading": "Nooit stilzwijgend afwijken van het verleende Projectplan",
                    "items": [
                        {"label": "Uitstel start (>6 mnd) of einddatum", "value": "Vooraf aanvragen", "note": "Doe dit ruim vóór het verstrijken van de lopende deadline", "tone": "warning"},
                        {"label": "Technische wijziging / andere leverancier", "value": "CO₂-check behouden", "note": "Toon aan dat het nieuwe ontwerp minstens gelijkwaardig CO₂ bespaart", "tone": "primary"},
                        {"label": "Bedrijfsoverdracht / Fusie / Splitsing", "value": "Direct melden", "note": "Subsidiebeschikking moet juridisch op juiste entiteit overgaan", "tone": "error"},
                    ],
                    "callout": "Afwijken van het projectplan zonder voorafgaand RVO-akkoord is op eigen risico!",
                },
            },
            {
                "title": "3. Eindvaststelling: Bestuursverklaring vs. Accountant",
                "durationSec": 85,
                "citation": "RVO.nl/veki (Bestuursverklaring & Format eindrapport); Handleiding VEKI §7",
                "spokenText": (
                    "Na voltooiing en ingebruikname dient de ondernemer het verzoek tot subsidievaststelling in. "
                    "Daarbij horen twee verplichte eindrapporten via het Format eindrapport VEKI: een "
                    "vertrouwelijk verslag voor RVO én een openbare samenvatting voor kennisdeling. Voor de "
                    "financiële controle geldt een heldere grens op honderdvijfentwintigduizend euro "
                    "subsidie. Ligt de subsidie tussen dertigduizend en honderdvijfentwintigduizend euro, "
                    "dan volstaat de Bestuursverklaring VEKI. Vanaf honderdvijfentwintigduizend euro is een "
                    "controleverklaring van een accountant verplicht."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Vereisten bij Aanvraag Vaststelling VEKI",
                    "subheading": "Drempel van €125.000 bepaalt de financiële controlelast",
                    "items": [
                        {"label": "Eindrapport (Altijd verplicht)", "value": "Vertrouwelijk + Openbaar", "note": "RVO Format eindrapport VEKI (.docx) inclusief gerealiseerde techniek", "tone": "primary"},
                        {"label": "Subsidie €30.000 t/m €124.999", "value": "Bestuursverklaring VEKI", "note": "Geen dure accountant nodig; wel volledige facturenadministratie paraat", "tone": "success"},
                        {"label": "Subsidie >= €125.000", "value": "Controleverklaring accountant", "note": "Onafhankelijke RA/AA-audit op werkelijk gemaakte & betaalde kosten", "tone": "warning"},
                    ],
                    "callout": "Let op: ook onder €125.000 kan RVO steekproefsgewijs facturen en betaalbewijzen opvragen!",
                },
            },
            {
                "title": "4. Rekencasus: Kostenmeevaller vs. Kostenoverschrijding",
                "durationSec": 80,
                "citation": "Handleiding VEKI (april 2026), §7 (Vaststelling op werkelijke kosten)",
                "spokenText": (
                    "Hoe werkt de eindafrekening in euro's als de werkelijke projectkosten afwijken van de "
                    "begroting? Twee regels zijn ijzersterk: stijgen de kosten tijdens de bouw, dan krijgt u "
                    "géén euro extra boven het verleende maximum. Dalen de kosten echter, dan daalt de "
                    "subsidie evenredig mee! Stel: er was één miljoen euro VEKI verleend en negenhonderdduizend "
                    "bevoorschot, maar de werkelijke meerkosten vallen twintig procent lager uit. Dan wordt "
                    "vastgesteld op achthonderdduizend en moet de klant honderdduizend euro terugbetalen."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Eindafrekening: Verleend €1.000.000 (90% Voorschot = €900.000)",
                    "subheading": "Middelgroot bedrijf (50% op begrote €2,0M meerkosten) — twee scenario's",
                    "items": [
                        {"label": "Scenario A: Werkelijk €2.300.000 (+€300k)", "value": "Vaststelling = €1.000.000", "note": "Verleend bedrag is bovengrens; laatste 10% (€100k) wordt uitgekeerd", "tone": "success"},
                        {"label": "Scenario B: Werkelijk €1.600.000 (-€400k)", "value": "Vaststelling = €800.000", "note": "50% × €1,6M = €800k -> €100.000 teveel ontvangen voorschot terugbetalen!", "tone": "error"},
                        {"label": "Check op €80/ton CO₂-plafond", "value": "Geen kortere inzet", "note": "Blijf gerealiseerde installatie conform plan in bedrijf houden", "tone": "neutral"},
                    ],
                    "callout": "Tip: controleer vóór vaststelling ook of een lagere referentie-investering werkelijk is gedocumenteerd!",
                },
            },
            {
                "title": "5. Top-3 Auditvalkuilen voor de Accountant",
                "durationSec": 80,
                "citation": "Kaderbesluit EZK/LNV; Controleprotocol RVO subsidies >= €125.000",
                "spokenText": (
                    "Waar struikelt een accountantscontroleverklaring vaak over na vier jaar bouwen? Op nummer "
                    "één staan facturen die op naam van een andere BV binnen het concern zijn gezet of betaald. "
                    "Op twee: facturen die op het moment van de vaststellingsaanvraag nog niet daadwerkelijk "
                    "zijn overgemaakt, of interne uren zonder sluitende urenregistratie en balansactivering. "
                    "En op drie: vergeten factuurdata checken — staat er een opdrachtdatum vóór de oorspronkelijke "
                    "VEKI-indiening, dan gaat alsnog de rode streep door de hele subsidie."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Waar de Accountant & RVO bij Vaststelling op Haken",
                    "subheading": "Voorkom onnodige afkeuring van op zich gemaakte kosten",
                    "items": [
                        {"label": "1. Factuur/betaling via verkeerde BV", "value": "Niet subsidiabel", "note": "Moet op naam en rekening van subsidieontvanger zijn betaald", "tone": "error"},
                        {"label": "2. Onbetaalde slottermijn / creditnota", "value": "Kosten geschrapt", "note": "Kosten moeten niet alleen gefactureerd maar ook betaald en geactiveerd zijn", "tone": "warning"},
                        {"label": "3. Ontbrekende tijdregistratie eigen uren", "value": "Uren afgekeurd", "note": "Zonder dag/taak-registratie en activaboeking keurt accountant uren af", "tone": "neutral"},
                    ],
                    "callout": "Plan 6 maanden vóór oplevering een proefcontrole in met de accountant!",
                },
            },
            {
                "title": "6. Post-Beschikkingsbeheer in 4 Stappen",
                "durationSec": 80,
                "citation": "Subvention Academy Projectbeheer VEKI 2026",
                "spokenText": (
                    "Professionele subsidiebegeleiding stopt niet na de verleningsbeschikking; dáár onderscheidt "
                    "Subvention Academy zich juist. Bewaak stap één: start binnen zes maanden en leg dat vast. "
                    "Bewaak stap twee: dien jaarlijks voortgangsrapportages in en vraag vooraf wijziging bij "
                    "elke kink in de kabel. Bewaak stap drie: houd een schone projectadministratie bij met "
                    "betaalde en geactiveerde facturen op de juiste entiteit. En sluit in stap vier vlekkeloos "
                    "af met eindrapporten en controleverklaring. In module tachtig kijken we tot slot naar "
                    "afwijzingen en herstelstrategieën."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Levenscyclusbeheer Ná Verlening (0–4 Jaar)",
                    "subheading": "Van eerste voorschot tot schone vaststelling en de laatste 10%",
                    "items": [
                        {"label": "1. Start & Voorschotplanning", "value": "Mnd 0–6", "note": "Eerste order binnen 6 mnd; 90%-voorschottranches monitoren", "tone": "primary"},
                        {"label": "2. Rapportage & Wijzigingsradar", "value": "Jaarlijks", "note": "Voortgangsrapportages (>12 mnd) en wijzigingsverzoek altijd vooraf", "tone": "warning"},
                        {"label": "3. Pre-Audit Projectadministratie", "value": "Tijdens bouw", "note": "Juiste BV-naam, bankbewijzen, balansactivering & urenstaat", "tone": "neutral"},
                        {"label": "4. Vaststelling & Eindrapport", "value": "Oplevering", "note": "Openbaar + vertrouwelijk rapport & Bestuurs-/Controleverklaring", "tone": "success"},
                    ],
                    "callout": "Volgende stap: wat te doen bij een VEKI-afwijzing of een TVT net onder 5 jaar (Module 80)?",
                },
            },
        ],
        "quiz": [
            {
                "question": "Hoeveel procent van het verleende VEKI-subsidiebedrag betaalt RVO maximaal uit als voorschot tijdens de uitvoering van het project?",
                "options": [
                    "50% bij start en 50% halverwege",
                    "Maximaal 90% tijdens uitvoering; de laatste 10% volgt na definitieve vaststelling",
                    "100% direct binnen twee weken na beschikking",
                    "0%, alle subsidie wordt pas na 4 jaar in één keer uitgekeerd",
                ],
                "correct": 1,
                "explanation": "Volgens Handleiding VEKI §7 ontvangt de aanvrager tijdens de uitvoering in totaal 90% van het verleende subsidiebedrag als voorschot; de resterende 10% wordt uitgekeerd bij definitieve vaststelling.",
                "citation": "Handleiding VEKI (april 2026), §7; Holdwise",
            },
            {
                "question": "Vanaf welk verleend VEKI-subsidiebedrag is bij de eindvaststelling een controleverklaring van een accountant verplicht?",
                "options": [
                    "Vanaf €30.000",
                    "Vanaf €50.000",
                    "Vanaf €125.000 (daaronder volstaat de Bestuursverklaring VEKI)",
                    "Alleen vanaf €1.000.000",
                ],
                "correct": 2,
                "explanation": "Bij een subsidie van €30.000 tot €125.000 volstaat een Bestuursverklaring VEKI; vanaf €125.000 is een officiële controleverklaring van een accountant verplicht.",
                "citation": "Handleiding VEKI (april 2026), §7; RVO.nl/veki",
            },
            {
                "question": "Een bedrijf heeft €800.000 VEKI verleend gekregen (50% over €1,6 mln begrote meerkosten) en €720.000 voorschotten ontvangen. Bij afronding blijkt de leverancier €200.000 goedkoper te hebben geleverd, zodat werkelijke meerkosten €1,4 mln bedragen. Wat gebeurt er bij vaststelling?",
                "options": [
                    "Het bedrijf krijgt alsnog €800.000 als beloning voor efficiënt inkopen",
                    "De definitieve subsidie wordt vastgesteld op 50% × €1,4 mln = €700.000, en het bedrijf moet €20.000 teveel ontvangen voorschot terugbetalen",
                    "De subsidie wordt volledig ingetrokken",
                    "Het bedrijf ontvangt de resterende €80.000 omdat het binnen 15% marge valt",
                ],
                "correct": 1,
                "explanation": "Vaststelling vindt plaats op basis van werkelijk gemaakte, betaalde en geactiveerde kosten; bij lagere kosten daalt de subsidie naar rato mee en wordt teveel ontvangen voorschot teruggevorderd.",
                "citation": "Handleiding VEKI (april 2026), §7",
            },
            {
                "question": "Wanneer is een jaarlijkse voortgangsrapportage voor een VEKI-project verplicht?",
                "options": [
                    "Elke maand voor alle projecten",
                    "Eén keer per jaar bij projecten met een looptijd langer dan 12 maanden",
                    "Pas na oplevering van het project",
                    "Alleen voor grootbedrijven boven €10 miljoen",
                ],
                "correct": 1,
                "explanation": "Voor VEKI-projecten met een looptijd langer dan 12 maanden moet u eenmaal per jaar een voortgangsrapportage bij RVO indienen.",
                "citation": "Handleiding VEKI (april 2026), §7; Holdwise",
            },
            {
                "question": "De bouw van een elektrische installatie loopt door netbeheerder-vertraging 8 maanden uit voorbij de einddatum in de beschikking. Wat moet de klant doen?",
                "options": [
                    "Niets, zolang het maar binnen 10 jaar af komt",
                    "Ruim vóór het verstrijken van de lopende einddatum een formeel wijzigingsverzoek (uitstel) indienen bij RVO via Mijn RVO",
                    "Wachten tot de vaststellingsaanvraag en dan een uitleg toevoegen",
                    "Alleen de accountant informeren",
                ],
                "correct": 1,
                "explanation": "Afwijkingen in planning (start > 6 mnd of einddatum overschreden), techniek of rechtsvorm moeten altijd vooraf via een wijzigingsverzoek aan RVO worden voorgelegd.",
                "citation": "Handleiding VEKI (april 2026), §7; Kaderbesluit EZK/LNV",
            },
            {
                "question": "Welke documenten behoren tot het verplichte 'Format eindrapport VEKI' bij een aanvraag tot vaststelling?",
                "options": [
                    "Alleen een facturenoverzicht in Excel",
                    "Zowel een vertrouwelijk eindrapport (technische en financiële realisatie) als een openbaar eindrapport voor kennisdeling",
                    "Een kopie van de oprichtingsakte van de BV",
                    "Uitsluitend een foto van de nieuwe machine",
                ],
                "correct": 1,
                "explanation": "Bij elke VEKI-vaststelling moet het Format eindrapport VEKI worden aangeleverd in zowel een vertrouwelijke als een openbare versie.",
                "citation": "RVO.nl/veki (Format eindrapport VEKI); Subsidiewijzer / Handleiding VEKI §7",
            },
        ],
        "onePager": [
            {"title": "90% Voorschotten", "body": "Tijdens uitvoering betaalt RVO 90% als voorschot (met/zonder mijlpalen); de resterende 10% volgt na vaststelling."},
            {"title": "Start- & Eindtermijn", "body": "Start binnen 6 maanden na verleningsbeschikking; rond volledig af binnen 4 jaar na de start van werkzaamheden."},
            {"title": "Voortgangsrapportage", "body": "Verplicht eenmaal per jaar bij projecten met een doorlooptijd langer dan 12 maanden (of conform beschikking)."},
            {"title": "Wijzigingsverzoek Vooraf", "body": "Vraag bij uitstel, technische aanpassing, leverancierswissel of overname/fusie altijd vóóraf akkoord aan in Mijn RVO."},
            {"title": "Eindrapport (2 Versies)", "body": "Gebruik Format eindrapport VEKI en lever zowel een vertrouwelijk verslag als een openbare publieksversie aan."},
            {"title": "Bestuurs- vs. Controleverklaring", "body": "€30k–€124.999: Bestuursverklaring VEKI. Vanaf €125.000: verplichte controleverklaring van een accountant (RA/AA)."},
            {"title": "Werkelijke Kosten-Principe", "body": "Lagere werkelijke meerkosten = lagere vastgestelde subsidie (eventueel terugbetaling). Hogere kosten = verleende plafond blijft maximum."},
            {"title": "Audit-Hygiëne", "body": "Facturen en bankbetalingen moeten op naam van de subsidieontvanger staan, volledig betaald zijn en op de balans geactiveerd zijn."},
        ],
    },
    {
        "id": 80,
        "code": "Module 80",
        "scheme": "VEKI",
        "track": "Indiening, Samenloop & Realisatie",
        "level": "Specialist",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde van binnenkomst (VOORAF)",
        "title": "VEKI Afwijzingsanalyse & Herstelstrategie: Wat als de TVT net Onder 5 Jaar Uitkomt?",
        "durationSec": 500,
        "durationLabel": "8:20",
        "estManualReadMin": 75,
        "teams": ["Industrie", "Alle teams", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Handleiding VEKI (april 2026), §3.3 & Bijlage 2 (Toelichting redenen voor afwijzing); Awb art. 6:7",
        "legalBasis": "RNES Titel 4.6; Kaderbesluit EZK/LNV; Algemene wet bestuursrecht (Awb) Bezwaar- en beroepstermijn (6 weken)",
        "context": {
            "policyWhy": (
                "Uit Kamerstukken en evaluaties van VEKI blijkt dat een aanzienlijk deel van de ingediende "
                "aanvragen strandt op strenge poortwachters zoals TVT <= 5 jaar, financiering van eigen aandeel, "
                "onbewezen techniek of de verplichtingengrens — waarbij juist uitgevallen dossiers budget "
                "vrijmaken voor de wachtrij. Voor een topadviseur begint de meerwaarde pas echt bij de "
                "herstelstrategie: hoe los je een nipte TVT van 4,4–4,9 jaar legitiem op of pivoteer je "
                "bliksemsnel naar EIA, MIA of DEI+?"
            ),
            "clientSignals": [
                '"Onze voorlopige TVT zonder subsidie komt in het RVO-model uit op 4,7 jaar; kunnen we gewoon de gasprijs in de sheet iets verlagen naar €0,30/m³?" → Nee! Kunstmatig sleutelen aan energieprijzen wordt door RVO direct gecorrigeerd en leidt tot afwijzing; zoek eerst legitieme scope- en kostenposten!',
                '"We hadden bij de referentie-investering €900.000 staan, maar eigenlijk is een veel simpeler alternatief van €450.000 ons reële nulscenario." → Check die referentie! Als een realistisch lager nulscenario de meerkosten verhoogt, stijgt de echte TVT mogelijk legitiem boven 5,0 jaar.',
                '"Onze investeringskosten zijn inclusief de benodigde 5 MVA trafo-aanpassing en civiele fundering toch hoger dan de kale machineofferte." → Neem álle direct toerekenbare en activeerbare meerkosten (netaansluiting, montage, engineering) eerlijk mee — vaak lag daar de ontbrekende 0,4 jaar TVT!',
                '"De TVT blijft na eerlijke toetsing écht steken op 4,3 jaar; is het hele subsidietraject nu verloren?" → Zeker niet! Schakel direct naar 40% EIA (géén 5-jaars eis, + KIA!), MIA\\Vamil of ISDE — die zijn juist bij 3–5 jaar TVT goud waard.',
                '"RVO heeft onze aanvraag afgewezen omdat de due diligence van de bank volgens hen nog te vaag was; wat nu?" → Twee opties binnen 6 weken: formeel Awb-bezwaar (indien beoordelingsfout) óf razendsnel verbeterde herindiening zolang de openstelling loopt en de bestelstop nog intact is!',
                '"We hadden al besteld vóór indiening en kregen gisteren de afwijzingsbeschikking binnen." → Bezwaar op een gebroken verplichtingengrens is vrijwel kansloos; check direct of de 3-maandstermijn voor EIA ná besteldatum nog openstaat!',
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Legitieme Scope- & Nulscenariocorrectie (TVT 4,7 -> 5,6 jaar)",
                    "title": "Elektrische drooglijn: vergeten netverzwaring & te hoog nulscenario hersteld vóór indiening",
                    "sector": "Hout- & Bouwmaterialenindustrie (SBI 16.23, Middelgroot)",
                    "investment": "Eerste schets: machine €1.400k - referentie €500k = €900k / €190k baat = 4,74 jr. Bij check blijken €220k verplichte trafo/civiel werk vergeten én het reële nulscenario kost slechts €400k",
                    "calculation": "Werkelijke meerkosten = (€1.400k + €220k) - €400k = €1.220k; netto jaarbaat incl. extra elektriciteitsvastrecht/onderhoud = €210k -> echte TVT = 5,81 jaar (> 5,0 jr)!",
                    "outcome": "Legitiem en volledig onderbouwd door RVO goedgekeurd voor 50% VEKI = €610.000 zonder enig kunstmatig rekenwerk.",
                },
                {
                    "label": "Casus B — Harde TVT 4,1 jaar: Pivot naar EIA + KIA + Regionale Duurzaamheidslening",
                    "title": "Industriële warmtepomp met extreem hoog rendement (SCOP 4,5) zakt onder 5 jaar",
                    "sector": "Zuivelindustrie (SBI 10.51, Kleinbedrijf)",
                    "investment": "€650.000 totale investering; jaarlijkse besparing €135.000 -> TVT zonder subsidie 4,1 jaar (EML-vrij, maar te rendabel voor VEKI)",
                    "calculation": "VEKI wijst af (TVT <= 5 jr). Directe pivot op besteldatum: 40% EIA (€260k aftrek × 25,8% = €67.080 Vpb-voordeel) + 100% vrije verkoop zonder 4-jaars VEKI-verplichtingen",
                    "outcome": "Klant bestelt direct, versnelt energiebesparing met een jaar (€135k extra bespaard!) en behaalt binnen 3 maanden zeker EIA-voordeel.",
                },
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "TVT kunstmatig boven 5 jaar 'rekenen' door energieprijzen of baten te manipuleren",
                    "risk": "RVO controleert de ingevulde energieprijzen, draaiuren en besparingsaannames tegen vaste normen en recente jaarrekeningen/contracten; manipulatie leidt tot afwijzing én verlies van rangnummer.",
                    "recovery": "Pas nooit een parameter aan zonder feitelijke offerte of contractbewijs. Ligt de echte TVT onder 5,0 jaar, accepteer dat en schakel direct over naar EIA, MIA of ISDE.",
                },
                {
                    "rank": "#2",
                    "title": "De fatale 6-wekentermijn voor Awb-bezwaar laten verlopen of zinloos bezwaar voeren",
                    "risk": "Bij een onjuiste RVO-berekening moet binnen 6 weken na dagtekening bezwaar worden gemaakt; omgekeerd is bezwaar bij een terechte budgetuitputting of verplichting vóór indiening zonde van tijd terwijl een snelle herindiening (op vrijgevallen budget!) soms wel kan.",
                    "recovery": "Analyseer binnen 48 uur ná ontvangst van een afwijzingsbeschikking of het een formele herstelbare fout betreft (herindienen vóór 28 jan 2027!) of een inhoudelijk geschil voor bezwaar (binnen 6 weken).",
                },
                {
                    "rank": "#3",
                    "title": "Tijdens het bezwaar- of herindieningstraject alsnog bestellen vóór nieuwe indiening",
                    "risk": "Als een aanvraag wordt afgewezen en de ondernemer tussentijds bestelt, is ook een eventuele nieuwe herindiening in 2026 of de 2027-ronde (€77 mln indicatief) voorgoed onmogelijk.",
                    "recovery": "Handhaaf de bestelstop als u wilt herindienen of op vrijvallend budget mikt; kies bewust vóór opdracht of u definitief overschakelt op EIA/ISDE.",
                },
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Diagnose van de afwijzingsgrond (Bijlage 2 Handleiding VEKI)",
                    "detail": "Classificeer direct welke van de 7 hoofdgronden raakt: TVT <= 5 jr, thema-uitsluiting, niet bewezen (<3 ref.), OiM, financiering eigen aandeel, looptijd > 4 jr, of start vóór indiening.",
                },
                {
                    "step": "2. TVT-herstelcheck (alleen op reële, legitieme posten)",
                    "detail": "Controleer bij TVT tussen 4,4 en 4,9 jr of vergeten activeerbare meerkosten (netverzwaring, montage, engineering), een zuiverder nulscenario of extra diepe CO₂-maatregelen de TVT realistisch > 5,0 jaar brengen.",
                },
                {
                    "step": "3. Juridische route: Bezwaar (<= 6 weken) vs. Herindiening",
                    "detail": "Bepaal binnen 5 dagen: is RVO-afwijzing aantoonbaar onterecht (Awb-bezwaar binnen 6 weken), of beter een aangescherpte nieuwe aanvraag (mits bestelstop intact!)?",
                },
                {
                    "step": "4. Snelle Pivot bij definitieve No-Go VEKI",
                    "detail": "Zet direct om naar het optimale alternatief: EIA (40% binnen 3 mnd na order!), MIA\\Vamil, ISDE, DEI+ (indien toch innovatief) of wachtrij 2027-ronde (€77 mln).",
                },
            ],
            "nlBestPractice": (
                "Als een project in de voorbereiding tussen 4,5 en 4,9 jaar TVT hangt, bouw dan meteen een 'Dubbel "
                "Advies-Scenario' voor de directie: Scenario 1 toetst of toevoeging van vergeten net-/integratiekosten "
                "legitiem > 5,0 jaar geeft; Scenario 2 rekent direct de snelle cashflow van 40% EIA + directe bestelling uit."
            ),
            "stackingLinks": [
                {
                    "label": "Herzie de TVT-aannames en het nulscenario in het RVO Excel-model",
                    "relation": "Vervolgstap",
                    "targetModuleId": 71,
                },
                {
                    "label": "Blijft TVT onder 5 jaar? Zet direct om naar 40% EIA (binnen 3 mnd na bestelling)",
                    "relation": "Alternatief",
                    "targetModuleId": 1,
                },
                {
                    "label": "Blijkt het project toch te innovatief/onbewezen (<3 referenties)? Ga naar DEI+!",
                    "relation": "Alternatief",
                    "targetModuleId": 91,
                },
            ],
        },
        "scenes": [
            {
                "title": "1. Top-7 Afwijzingsgronden in Handleiding VEKI §3.3",
                "durationSec": 85,
                "citation": "Handleiding VEKI (april 2026), §3.3 & Bijlage 2",
                "spokenText": (
                    "Waarom wijst RVO in de praktijk een VEKI-aanvraag af? Bijlage twee en paragraaf drie punt "
                    "drie van de Handleiding VEKI geven de zeven harde afwijzingsgronden. Denk aan een project "
                    "buiten de thema's, niet aannemelijk binnen vier jaar af te ronden door vergunningen of "
                    "trafo-levertijden, een onderneming in moeilijkheden, onvoldoende vertrouwen in de eigen "
                    "financiering, te weinig bewezen vaardigheden of technische haalbaarheid, én de bekendste: "
                    "onvoldoende vertrouwen dat de terugverdientijd zonder subsidie boven vijf jaar ligt."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "De 7 Dwingende Afwijzingsgronden (Handleiding §3.3)",
                    "subheading": "Zodra één grond van toepassing is, moet RVO afwijzen",
                    "items": [
                        {"label": "1. TVT <= 5,0 jaar zonder subsidie", "value": "Meest voorkomend", "note": "Onvoldoende vertrouwen in > 5 jr t.o.v. realistisch nulscenario", "tone": "error"},
                        {"label": "2. Eigen financiering & OiM", "value": "Financiële toets", "note": "Zwakke solvabiliteit/liquiditeit, vage due diligence of OiM-status", "tone": "warning"},
                        {"label": "3. Looptijd > 4 jaar of Thema-misfit", "value": "Planning / Scope", "note": "Vergunningen/netverzwaring te laat of geen TRL 8–9 bewijs", "tone": "primary"},
                        {"label": "4. Verplichting vóór indiening / EML", "value": "Formeel fataal", "note": "Order getekend vóór indiening of EML-maatregel meegenomen", "tone": "error"},
                    ],
                    "callout": "Afgewezen VEKI-dossiers spelen wel budget vrij voor volledige aanvragen achter hen in de rij!",
                },
            },
            {
                "title": "2. Nipt Onder 5 Jaar (4,4–4,9 jaar): Wat Mag Wél en Niet?",
                "durationSec": 85,
                "citation": "Handleiding VEKI (april 2026), §3.3 & §4.3",
                "spokenText": (
                    "Stel, u rekent het project voor uw klant door en het TVT-model landt op vier komma "
                    "zeven jaar — nét drie tiende jaar te kort voor VEKI. Wat mag wél en wat mag absoluut "
                    "niet? Verboden is het kunstmatig verlagen van de energieprijs of weglaten van baten. "
                    "Wat wél volledig legitiem is: toetsen of vergeten direct toerekenbare capex-kosten — "
                    "zoals netverzwaring, leidingaanpassingen en installatie-uren — zijn meegeteld, of het "
                    "nulscenario eerlijk niet te hoog was ingeschat, én of extra net-OPEX is meegenomen."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Legitiem TVT-Herstel vs. Verboden Manipulatie",
                    "subheading": "Hoe u een nipte TVT van 4,5–4,9 jaar eerlijk toetst",
                    "items": [
                        {"label": "Vergeten directe capex meenemen", "value": "TOEGESTAAN", "note": "Netverzwaring, trafo, civiele fundering, geactiveerde engineering", "tone": "success"},
                        {"label": "Te duur nulscenario corrigeren", "value": "TOEGESTAAN", "note": "Toets op simpelste realistische alternatief dat aan normen voldoet", "tone": "primary"},
                        {"label": "Scope uitbreiden naar diepere reductie", "value": "TOEGESTAAN", "note": "Extra duurzame restwarmtestap toevoegen als integrale investering", "tone": "success"},
                        {"label": "Gasprijs kunstmatig drukken / OPEX verzwijgen", "value": "VERBODEN", "note": "RVO prikt hier direct doorheen en wijst af", "tone": "error"},
                    ],
                    "callout": "Elke aanpassing moet 100% bewijsbaar zijn met offertes, nettarieven en energiecontracten.",
                },
            },
            {
                "title": "3. Rekencasus: Van 4,74 Jaar (No-Go) naar 5,81 Jaar (Go)",
                "durationSec": 85,
                "citation": "Praktijkcasus Subvention Academy (Hout-/Bouwmaterialenindustrie 2026)",
                "spokenText": (
                    "Kijk mee naar een echt herstelvoorbeeld uit de bouwmaterialenindustrie. In de eerste "
                    "schets kostte de elektrische drooglijn één komma vier miljoen, met vijfhonderdduizend "
                    "referentie en honderdnegentigduizend jaarbaat: een terugverdientijd van vier komma "
                    "vierenzeventig jaar — afwijzing! Bij doorvragen bleken tweehonderdtwintigduizend euro "
                    "verplichte trafo- en funderingskosten vergeten én was het echte referentiealternatief "
                    "slechts vierhonderdduizend euro. Met extra vastrecht daalde de netbaat lichtjes naar tweehonderdtienduizend: "
                    "werkelijke TVT vijf komma eenentachtig jaar, goed voor zeshonderdtienduizend euro VEKI!"
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Casus: Legitiem Herstel van TVT 4,74 naar 5,81 Jaar",
                    "subheading": "Hout- & Bouwmaterialenindustrie (Middelgroot) — €610.000 VEKI gered",
                    "items": [
                        {"label": "Oude schets (€1,4M - €0,5M / €190k)", "value": "4,74 jaar (AFWIJZING)", "note": "Machineofferte kaal zonder net/fundering en te dure referentie", "tone": "error"},
                        {"label": "Werkelijke meerkosten incl. trafo", "value": "€1.220.000", "note": "(€1,4M + €220k net/civiel) - €400k reële referentie", "tone": "primary"},
                        {"label": "Werkelijke TVT (€1.220k / €210k)", "value": "5,81 jaar (> 5,0 jr)", "note": "50% VEKI = €610.000 volledig onderbouwd goedgekeurd!", "tone": "success"},
                    ],
                    "callout": "Vergeet bij proceselektrificatie ook het hogere periodieke transport-/vastrechttarief voor stroom niet!",
                },
            },
            {
                "title": "4. Bezwaar (6 Weken) vs. Herindienen vs. 2027-Ronde",
                "durationSec": 85,
                "citation": "Algemene wet bestuursrecht art. 6:7; Stcrt. 2026, 15135",
                "spokenText": (
                    "Wat als RVO uw ingediende VEKI-aanvraag tóch afwijst? Dan staan twee formele paden "
                    "open. Is RVO aantoonbaar uitgegaan van verkeerde cijfers of een onjuiste rechtsopvatting, "
                    "dien dan binnen de fatale termijn van zes weken een onderbouwd bezwaarschrift in onder de "
                    "Algemene wet bestuursrecht. Lag het echter aan een gebrek in het eigen dossier — zoals "
                    "een ontbrekend financieringsstuk — dan is intrekken en opnieuw compleet indienen (mits "
                    "de bestelstop intact is!) vaak veel sneller, of mikken op de aangekondigde 2027-ronde van zevenenzeventig miljoen."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Strategische Keuze ná een Afwijzingsbeschikking",
                    "subheading": "Awb-bezwaar (6 weken) versus snelle herindiening",
                    "items": [
                        {"label": "1. Reken-/beoordelingsfout door RVO", "value": "Bezwaar (<= 6 weken)", "note": "Harde Awb-termijn; vraag pro-forma bezwaar aan om termijn te redden", "tone": "primary"},
                        {"label": "2. Eigen dossiergebrek (bijv. bankstuk)", "value": "Herindienen!", "note": "Sneller dan maandenlang bezwaar — mits project nog NIET besteld is!", "tone": "success"},
                        {"label": "3. Bestelling al vóór aanvraag geplaatst", "value": "Geen VEKI-kans", "note": "Bezwaar kansloos; schakel direct naar EIA (<= 3 mnd) of stop", "tone": "error"},
                    ],
                    "callout": "Let op: bij herindiening tijdens overtekening krijgt het nieuwe dossier wel een nieuwe rangdatum!",
                },
            },
            {
                "title": "5. Snelle Pivot als TVT Echt < 5 Jaar Blijft",
                "durationSec": 80,
                "citation": "Adviespraktijk Subvention Academy; Brochure EIA 2026; DEI+ / ISDE",
                "spokenText": (
                    "Blijft de eerlijk berekende terugverdientijd echt onder de vijf jaar steken, bijvoorbeeld "
                    "op vier komma twee jaar? Dan is dat bedrijfseconomisch eigenlijk goed nieuws! Houd de "
                    "klant niet onnodig vast in een kansloze VEKI-procedure, maar schakel direct over. De "
                    "investering mag meteen worden besteld, waarna u binnen drie maanden veertig procent EIA "
                    "meldt (bovenop gewone afschrijving en eventueel KIA). Voor innovaties ligt DEI+ klaar, "
                    "en voor kleinere thermische units is ISDE vaak direct toegankelijk."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "De 4 Beste Alternatieven bij TVT <= 5 Jaar of Afwijzing",
                    "subheading": "Geen tijd verliezen en direct maximaal alternatief rendement pakken",
                    "items": [
                        {"label": "EIA (Energielijst 2026)", "value": "40% aftrek (~10,3%)", "note": "Geen >5 jr TVT-eis; melden <= 3 mnd ná besteldatum", "tone": "success"},
                        {"label": "MIA\\Vamil (Milieulijst)", "value": "27–45% MIA + 75% Vamil", "note": "Ideaal voor circulaire/milieu-activa buiten Energielijst (<= 3 mnd)", "tone": "primary"},
                        {"label": "ISDE Zakelijk", "value": "Direct cash", "note": "Voor standaard warmtepompen/zonneboilers zonder complexe modellen", "tone": "warning"},
                        {"label": "DEI+ (TRL < 8)", "value": "Pilot / Demo cash", "note": "Als afwijzing kwam door gebrek aan 3 bewezen referenties", "tone": "neutral"},
                    ],
                    "callout": "Een TVT van 4,1 jaar + 40% EIA + snellere besparing verslaat maanden wachten op een kansloze VEKI!",
                },
            },
            {
                "title": "6. Eindprotocol: Herstel- & Pivotbeslisboom",
                "durationSec": 80,
                "citation": "Subvention Academy Masterclass VEKI 2026",
                "spokenText": (
                    "Hiermee ronden we het complete VEKI-curriculum van veertien modules af. Als u één ding "
                    "onthoudt uit deze specialistmodule: kijk nooit alleen naar het probleem, maar stuur op de "
                    "beslisboom. Check eerst legitieme capex, nulscenario en netkosten bij een nipte TVT. "
                    "Bewaak keihard de bestelstop als u wilt herindienen of bezwaar maakt binnen zes weken. En "
                    "pivoteer zodra VEKI echt niet past pijlsnel naar EIA, MIA-Vamil, ISDE of DEI+, zodat u "
                    "voor elke industriële klant altijd het maximale subsidieresultaat borgt."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Staps Afwijzings- & Herstelbeslisboom",
                    "subheading": "Van diagnose naar legitiem herstel of succesvolle pivot",
                    "items": [
                        {"label": "1. Diagnose & Bestelstopcheck", "value": "Binnen 48 uur", "note": "Is fout herstelbaar en is bestelstop nog 100% intact?", "tone": "primary"},
                        {"label": "2. Reële TVT- & Scope-audit", "value": "Nulscenario / Capex", "note": "Alleen onderbouwde trafo-, civiele en referentiecorrecties", "tone": "warning"},
                        {"label": "3. Bezwaar vs. Herindiening", "value": "<= 6 weken Awb", "note": "Juridische fout -> bezwaar; eigen dossiergebrek -> herindienen", "tone": "neutral"},
                        {"label": "4. Directe Pivot (No-Go VEKI)", "value": "EIA / MIA / DEI+", "note": "Direct bestellen en binnen 3 maanden EIA/MIA melden!", "tone": "success"},
                    ],
                    "callout": "Gefeliciteerd: u beheerst nu het complete VEKI 2026-adviesproces van A tot Z!",
                },
            },
        ],
        "quiz": [
            {
                "question": "De voorlopige TVT zonder subsidie komt uit op 4,7 jaar. Welke van de volgende aanpassingen is wél een legitieme herstelmaatregel om te toetsen of de TVT eigenlijk boven 5,0 jaar ligt?",
                "options": [
                    "De energieprijs in het Excelmodel handmatig verlagen zonder contractbewijs",
                    "Controleren of direct toerekenbare netverzwaringskosten, civiele fundering en periodieke vastrechtverhoging wel zijn meegenomen én of het nulscenario niet te hoog is ingeschat",
                    "De jaarlijkse besparing kunstmatig met 20% halveren",
                    "Gewoon indienen zonder iets aan te passen en hopen dat RVO het niet ziet",
                ],
                "correct": 1,
                "explanation": "Alleen feitelijk aantoonbare correcties — zoals vergeten directe capex (netaansluiting/fundering), stijgende stroomvastrechtkosten of een te ruim ingeschat nulscenario — zijn legitiem; kunstmatige manipulatie is verboden.",
                "citation": "Handleiding VEKI (april 2026), §3.3 & §4.3",
            },
            {
                "question": "Hoe lang is de wettelijke termijn om bezwaar te maken als u het inhoudelijk oneens bent met een VEKI-afwijzingsbeschikking van RVO?",
                "options": [
                    "14 dagen na dagtekening",
                    "6 weken na dagtekening van de beschikking (Algemene wet bestuursrecht)",
                    "3 maanden na de besteldatum",
                    "Tot het einde van de openstellingsronde op 28 januari 2027",
                ],
                "correct": 1,
                "explanation": "Op grond van artikel 6:7 van de Algemene wet bestuursrecht geldt een harde bezwaartermijn van 6 weken na de verzenddatum (dagtekening) van het besluit.",
                "citation": "Algemene wet bestuursrecht art. 6:7; RVO bezwaarprocedure",
            },
            {
                "question": "RVO wijst een VEKI-aanvraag af omdat de meegestuurde bankdocumentatie onvoldoende vertrouwen gaf in de financiering van het eigen aandeel. De klant heeft nog géén bestelling geplaatst. Wat is meestal effectiever dan een langdurige bezwaarprocedure?",
                "options": [
                    "De machine direct bestellen en alsnog bezwaar maken",
                    "De ontbrekende getekende bankovereenkomst of due-diligence-planning toevoegen en direct opnieuw volledig indienen (zolang het loket open is en bestelstop intact)",
                    "Alleen bellen met klantcontact@rvo.nl zonder nieuwe stukken",
                    "Zonder toestemming het TVT-model aanpassen",
                ],
                "correct": 1,
                "explanation": "Als de afwijzing berust op een herstelbaar gebrek in de eigen aanvraagstukken (en er nog niet is besteld!), leidt een aangescherpte nieuwe aanvraag in een lopende ronde vaak sneller tot een positieve beschikking (of aanspraak op vrijvallend budget) dan bezwaar.",
                "citation": "Handleiding VEKI (april 2026), §3.2 & §3.3",
            },
            {
                "question": "Na eerlijke doorrekening blijft de TVT zonder subsidie steken op 4,2 jaar. Wat is in de regel het beste directe alternatief om alsnog fiscaal voordeel te behalen zonder 5-jaarseis?",
                "options": [
                    "Als nog steeds proberen onder Thema Lokale Infra",
                    "Direct overschakelen naar de Energie-investeringsaftrek (EIA: 40% extra aftrek + eventueel KIA, melden binnen 3 maanden na opdrachtdatum)",
                    "Overstappen naar SDE++ voor een eenmalige capex-gift",
                    "De investering twee jaar uitstellen zonder reden",
                ],
                "correct": 1,
                "explanation": "EIA kent geen 5-jaars TVT-ondergrens, keert 40% fiscale investeringsaftrek uit (circa 10,3% netto voordeel bij 25,8% Vpb) en laat de ondernemer direct bestellen mits gemeld binnen 3 maanden na opdracht.",
                "citation": "Brochure EIA 2026; Handleiding VEKI §4.5",
            },
            {
                "question": "Een klant kreeg een VEKI-afwijzing omdat volgens RVO de technologie niet bewezen is (slechts 1 referentietoepassing in Europa). Welke regeling is dan het logische vervolgpad?",
                "options": [
                    "Opnieuw indienen bij VEKI met dezelfde referentie",
                    "Overschakelen naar DEI+ (Demonstratie Energie- en Klimaatinnovatie) voordat er besteld wordt",
                    "Het project indienen als wettelijke EML-maatregel",
                    "Wachten op de vaststelling",
                ],
                "correct": 1,
                "explanation": "Wanneer een technologie onvoldoende bewezen is (< 3 industriële toepassingen, TRL < 8), hoort het project inhoudelijk thuis bij de DEI+ voor pilot- of demonstratieprojecten.",
                "citation": "Stcrt. 2026, 15135, §2.2; Handleiding VEKI §1",
            },
            {
                "question": "Welk indicatief budget heeft het kabinet volgens de Rijksbegroting 2027 (Prinsjesdag 2026) gereserveerd als een aanvraag niet meer in de 2026-ronde past en de ondernemer kan wachten met bestellen?",
                "options": [
                    "€0, de VEKI stopt definitief na 28 januari 2027",
                    "€77 miljoen indicatief voor een nieuwe openstellingsronde in 2027",
                    "€500 miljoen in januari 2027",
                    "€12,3 miljoen uitsluitend voor het MKB",
                ],
                "correct": 1,
                "explanation": "In de Rijksbegroting 2027 (Prinsjesdag 2026) is indicatief €77 miljoen uitgetrokken voor een nieuwe openstelling van de VEKI (mits natuurlijk nog niet besteld is).",
                "citation": "Rijksbegroting 2027 / EIFFEL & Holdwise VEKI-overzicht 2026",
            },
        ],
        "onePager": [
            {"title": "7 Afwijzingsgronden (§3.3)", "body": "Thema-misfit, doorlooptijd > 4 jr, OiM-status, geen eigen financiering, gebrek haalbaarheid/vaardigheden, TVT <= 5 jr, te vroege start."},
            {"title": "Nipte TVT (4,4–4,9 jaar)", "body": "Controleer op vergeten directe capex (netverzwaring, fundering), periodieke netkosten (OPEX) en een te hoog ingeschat nulscenario."},
            {"title": "Manipulatie = Kansloos", "body": "Verander nooit kunstmatig energieprijzen of besparingsvolumes zonder contractbewijs; RVO prikt er direct doorheen."},
            {"title": "Bezwaar (6 Weken Awb)", "body": "Bij een reken- of rechtsfout van RVO binnen 6 weken bezwaar indienen (desnoods pro-forma bezwaar om termijn te borgen)."},
            {"title": "Herindiening i.p.v. Bezwaar", "body": "Bij eigen dossiergebrek (bijv. vage bankstukken) is snel opnieuw compleet indienen effectiever — mits bestelstop 100% intact blijft!"},
            {"title": "Pivot bij TVT <= 5 Jaar", "body": "Schakel direct om naar EIA (40% aftrek, melden <= 3 mnd na order) of MIA\\Vamil / ISDE zonder >5-jaars drempel."},
            {"title": "Pivot bij TRL < 8", "body": "Afgewezen op gebrek aan 3 bewezen referenties? Stap vóór bestelling over naar DEI+ Pilot/Demonstratie."},
            {"title": "Vooruitblik 2027", "body": "Budget 2026 overtekend of net te laat? In Rijksbegroting 2027 is indicatief €77 mln gereserveerd (handhaaf dan wel de bestelstop!)."},
        ],
    },
])

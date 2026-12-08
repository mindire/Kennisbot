"""Curriculum Pack 7: MIT Haalbaarheid (IDs 95..104) & MIT R&D-Samenwerking (IDs 105..116) — 22 modules."""

MODULES = []

MODULES.extend([
    {
        "id": 95,
        "code": "Module 95",
        "scheme": "MIT Haalbaarheid",
        "track": "MIT Haalbaarheid: Verkenning & Dag-1 Race",
        "level": "Basis",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde / Loting (VOORAF)",
        "title": "MIT Haalbaarheid 2026 Basis: 40% Cash-Subsidie (Max. €20.000), TRL 3–4 & Individueel MKB",
        "durationSec": 430,
        "durationLabel": "7:10",
        "estManualReadMin": 50,
        "teams": ["IT", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "MIT-Haalbaarheid-2026-RVO-Provincies.pdf & Regeling nationale EZK- en LNV-subsidies (Stcrt. 2026, 12326)",
        "legalBasis": "Regeling nationale EZK- en LNV-subsidies (RNES) § 3.4 & Kaderbesluit nationale EZK- en LNV-subsidies; De-minimisverordening (EU) 2023/2831 / AGVV (EU) 651/2014 art. 25 lid 2d",
        "context": {
            "policyWhy": "Mkb-ondernemers aarzelen vaak voordat zij tonnen investeren in een risicovol R&D-traject. MIT Haalbaarheid overbrugt precies die vroege onzekerheidsfase (TRL 3–4) met 40% directe cash-subsidie tot €20.000, zodat individuele bedrijven zonder partnerdruk de technische, economische en juridische haalbaarheid grondig kunnen toetsen.",
            "clientSignals": [
                "\"We hebben een nieuw idee voor een autonoom machineonderdeel of AI-platform, maar weten nog niet of het haalbaar is\" → Schoolvoorbeeld MIT Haalbaarheid (TRL 3–4)!",
                "\"We willen dit onderzoek eerst zelfstandig doen zonder verplicht consortium met andere bedrijven\" → Perfect: MIT Haalbaarheid is specifiek voor individuele mkb-ers!",
                "\"We draaien dit jaar nog weinig winst door aanloopverliezen, dus fiscale aftrek helpt ons niet\" → MIT Haalbaarheid is een directe cash-uitkering onafhankelijk van Vpb-winst!",
                "\"Onze directie wil volgende maand alvast de eerste laboratoriumtests inkopen voordat de aanvraag weg is\" → STOP! Niet starten of verplichtingen aangaan vóór indiening van de aanvraag.",
                "\"We zitten met 280 fte net boven de mkb-grens, maar de werkmaatschappij heeft maar 40 medewerkers\" → Alarmbel! Geconsolideerde MKB-toets over alle verbonden entiteiten voorkomt afwijzing.",
                "\"Als blijkt dat het technisch niet werkt, moeten we dan de €20.000 subsidie terugbetalen?\" → Nee! MIT Haalbaarheid kent geen verplichting tot slagen, mits het onderzoek aantoonbaar is uitgevoerd."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Agritech / Sensoriek",
                    "title": "Haalbaarheidsstudie multispectrale stikstofsensor voor akkerbouw",
                    "sector": "Agrarisch / High Tech (<250 fte)",
                    "investment": "€50.000 begrote projectkosten (€34.000 haalbaarheidsstudie [68%] + €16.000 veldproefopstelling [32%])",
                    "calculation": "40% subsidie over €50.000 subsidiabele kosten = €20.000 maximale cash-subsidie (voldoet aan ≥60% studie-eis).",
                    "outcome": "€20.000 directe cash-subsidie; onderzoeksrapport onderbouwt direct de vervolgstap naar MIT R&D."
                },
                {
                    "label": "Casus B — SaaS & Industriële Automatisering",
                    "title": "Haalbaarheidsverkenning predictive-maintenance digital twin voor verpakkingslijnen",
                    "sector": "IT / Industrie (42 fte)",
                    "investment": "€45.000 begrote kosten (€31.500 studie-uren & FTO-check [70%] + €13.500 lab-sensoropstelling [30%])",
                    "calculation": "40% subsidie over €45.000 = €18.000 directe cash-subsidie (geen verspilling aan onnodige urenopslag).",
                    "outcome": "€18.000 subsidie en scherp inzicht in datakwaliteit en API-architectuur vóór grote R&D-investering."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Al opdrachten tekenen of uren schrijven vóór indiening",
                    "risk": "Bij het vooraf aangaan van onomkeerbare verplichtingen (getekende opdracht aan extern bureau) ontbreekt het stimulerend effect en wordt de hele aanvraag afgewezen.",
                    "recovery": "Leg elke externe offerte vrijblijvend vast onder opschortende voorwaarde van indiening en start de urenregistratie pas ná de formele ontvangstbevestiging."
                },
                {
                    "rank": "#2",
                    "title": "Een commercieel marktonderzoek of reguliere software-implementatie indienen",
                    "risk": "Een standaard bedrijfsplan, marktonderzoek voor een bestaand product of aankoop van standaardlicenties valt buiten TRL 3–4 innovatie en wordt op inhoud geweigerd.",
                    "recovery": "Positioneer het onderzoek scherp rond het technologische kennisgat, de octrooirisico's en de koppeling met een Topsector of Kennis- en Innovatieagenda."
                },
                {
                    "rank": "#3",
                    "title": "Te laat beginnen en pas in april de aanvraag voorbereiden",
                    "risk": "Omdat provinciale MIT Haalbaarheidsloketten vrijwel altijd op dag één van de april-openstelling overtekend raken, ben je zonder kant-en-klaar dossier in maart kansloos.",
                    "recovery": "Start de intake in januari/februari, rond de MKB-toets en begroting in maart af en dien op openingsdag één stipt om 09:00 uur in."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Intake & TRL-check (jan/feb)", "detail": "Toets of het idee zich in TRL 3–4 bevindt, koppel aan een Topsector/KIA en verifieer zelfstandige MKB-status (<250 fte)."},
                {"step": "2. Kostenmix & Loketscan (feb)", "detail": "Bouw de begroting richting €50.000 op met ≥60% studie en ≤40% proefopstelling, en selecteer het bevoegde provinciale loket."},
                {"step": "3. Dossier & Vrijwaring (mrt)", "detail": "Schrijf het haalbaarheidsplan, verzamel vrijblijvende offertes (FTO/advies) en controleer eHerkenning niveau 2+ of 3."},
                {"step": "4. Dag-1 Indiening & Uitvoering (apr+)", "detail": "Dien volledig in op openingsdag 1 (loting), start na indiening binnen 4 maanden na beschikking en rond binnen 12 maanden af."}
            ],
            "nlBestPractice": "Gebruik MIT Haalbaarheid als laagdrempelige instapper voor innovatieve mkb-klanten die nog twijfelen over WBSO of een groot consortium: met €20.000 cash tegen beperkte administratieve last bouw je direct de onderbouwing voor MIT R&D.",
            "stackingLinks": [
                {"label": "Verplicht ≥60% studie vs. ≤40% proefopstelling correct inrichten", "relation": "Combineren", "targetModuleId": 96},
                {"label": "Eigen technische onderzoeksuren verlagen met WBSO Basis", "relation": "Combineren", "targetModuleId": 49},
                {"label": "Haalbaarheid aangetoond? Doorgroeien naar MIT R&D-samenwerking", "relation": "Vervolgstap", "targetModuleId": 105}
            ]
        },
        "scenes": [
            {
                "title": "1. Wat is MIT Haalbaarheid 2026 precies?",
                "durationSec": 75,
                "citation": "RVO.nl/mit/haalbaarheidsprojecten & RNES § 3.4",
                "spokenText": "Welkom bij de basismodule over MIT Haalbaarheid tweeduizend zesentwintig. De regeling Mkb-innovatiestimulering Regio en Topsectoren helpt zelfstandige ondernemers om de eerste grote onzekerheden rond een innovatief idee af te dekken. Waar andere regelingen pas instappen bij volledige productontwikkeling of samenwerking, richt MIT Haalbaarheid zich specifiek op één individueel mkb-bedrijf. Je krijgt veertig procent directe cash-subsidie over maximaal vijftigduizend euro aan subsidiabele kosten, oftewel maximaal twintigduizend euro per project.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "MIT Haalbaarheid 2026 in één oogopslag",
                    "subheading": "Laagdrempelige cash-subsidie voor vroege innovatieverkenning",
                    "items": [
                        {"label": "Subsidiepercentage", "value": "40%", "note": "Directe cash-uitkering (geen belastingaftrek)", "tone": "primary"},
                        {"label": "Maximale subsidie", "value": "€20.000", "note": "Gebaseerd op €50.000 subsidiabele projectkosten", "tone": "success"},
                        {"label": "Doelgroep", "value": "Individueel MKB", "note": "<250 fte en omzet ≤€50 mln of balans ≤€43 mln", "tone": "neutral"},
                        {"label": "Innovatiefase", "value": "TRL 3–4", "note": "Proof-of-concept en vroege haalbaarheidsverkenning", "tone": "warning"}
                    ],
                    "callout": "Direct cash op de bankrekening — ideaal voor startups, scale-ups en innovatief mkb met lage fiscale winst."
                }
            },
            {
                "title": "2. TRL 3–4: Waar zit de grens met gewone R&D?",
                "durationSec": 70,
                "citation": "RVO Innovatiekader & Handleiding MIT 2026",
                "spokenText": "Een cruciale vraag bij elke klantintake is in welke technologische fase het idee verkeert. MIT Haalbaarheid zit nadrukkelijk op Technology Readiness Level drie tot en met vier. Het concept is dus niet langer een puur papieren hersenspinsel op niveau één, maar is ook nog lang geen verkoopbaar prototype op niveau zeven. Je wilt onderzoeken of de kernprincipes technisch werkend te krijgen zijn, welke octrooien van anderen in de weg liggen en of de marktprijs wel klopt.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Juiste innovatiefase kiezen (TRL-positionering)",
                    "subheading": "Voorkom afwijzing door te vroeg of te ver ontwikkeld in te dienen",
                    "items": [
                        {"label": "TRL 1–2 (Te vroeg)", "value": "Fundamenteel idee", "note": "Alleen basisprincipes geobserveerd — hoort eerder thuis bij universiteiten.", "tone": "danger"},
                        {"label": "TRL 3–4 (Sweet spot)", "value": "MIT Haalbaarheid", "note": "Experimenteel proof-of-concept en technische/economische haalbaarheidstoets.", "tone": "success"},
                        {"label": "TRL 4–7 (Vervolg)", "value": "MIT R&D-samenwerking", "note": "Gezamenlijke doorontwikkeling tot industrieel prototype in een consortium.", "tone": "primary"},
                        {"label": "TRL 7–8 (Pilot)", "value": "DEI+ / Demonstratie", "note": "Eerste praktijkdemonstratie onder reële bedrijfs- of klimaatomstandigheden.", "tone": "neutral"}
                    ],
                    "callout": "Toets altijd of het project echte technische en economische onzekerheid onderzoekt in plaats van reguliere engineering."
                }
            },
            {
                "title": "3. Alleen voor individueel MKB (zonder partnerverplichting)",
                "durationSec": 70,
                "citation": "Aanbeveling 2003/361/EG & MIT Voorwaarden",
                "spokenText": "Anders dan bij MIT R&D hoef je voor een haalbaarheidsproject geen samenwerkingspartner mee te nemen. Sterker nog: de aanvraag wordt ingediend door precies één zelfstandig mkb-bedrijf. Wel mag dat bedrijf specialistische kennis inhuren bij derden, zoals een octrooigemachtigde, een marktonderzoeksbureau of een kennisinstelling zoals TNO of een hogeschool. Let wel scherp op de Europese MKB-definitie: als een groot bedrijf of holding meer dan vijfentwintig of vijftig procent van de aandelen bezit, vervalt de MKB-status mogelijk.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Aanvrager & rol van derden",
                    "subheading": "Eén penvoerend MKB-bedrijf met vrije keuze voor externe experts",
                    "items": [
                        {"label": "Hoofdaanvrager", "value": "1 MKB-onderneming", "note": "Minder dan 250 fte én omzet ≤ €50 mln of balanstotaal ≤ €43 mln.", "tone": "primary"},
                        {"label": "Samenwerkingsplicht", "value": "Geen consortium nodig", "note": "Je hoeft geen tweede mkb-partner te zoeken zoals bij MIT R&D.", "tone": "success"},
                        {"label": "Inhuur derden", "value": "Toegestaan & vaak slim", "note": "Octrooibureau, labtesten of marktonderzoek mogen op de begroting.", "tone": "neutral"},
                        {"label": "Grootbedrijf / Holding", "value": "Uitgesloten (let op 25%/50%)", "note": "Check altijd het organogram tot aan de uiteindelijke aandeelhouders.", "tone": "warning"}
                    ],
                    "callout": "Eén enkel mkb-bedrijf mag wel kennis inkopen, maar niet samen met een zuster-bv kunstmatig tweemaal aanvragen."
                }
            },
            {
                "title": "4. Klantsignalen in de adviespraktijk herkennen",
                "durationSec": 70,
                "citation": "Subvention Academy Adviespraktijk 2026",
                "spokenText": "Hoe pik je MIT Haalbaarheid feilloos op tijdens een klantgesprek? Let op vier uitspraken. Ten eerste: een ondernemer zegt dat hij een nieuw algoritme, apparaat of circulair materiaal wil testen voordat hij een grote investering vrijgeeft. Ten tweede: hij heeft nog geen externe ontwikkelpartner gevonden of wil zijn IP eerst zelf verkennen. Ten derde: zijn bedrijf maakt dit jaar fiscaal nog weinig winst. En ten vierde: let op het gevaarlijkste signaal — dat ze alvast een offerte hebben getekend!",
                "slide": {
                    "type": "signals",
                    "heading": "Klantsignalen voor directe actie",
                    "subheading": "Vertaal ondernemersvragen naar een kansrijke MIT-aanvraag",
                    "items": [
                        {"label": "\"Eerst testen vóór grote R&D\"", "value": "TRL 3–4 match", "note": "Perfect voor een haalbaarheidsstudie met eventueel kleine proefopstelling.", "tone": "success"},
                        {"label": "\"Nog geen partner aan boord\"", "value": "Individueel MKB", "note": "MIT Haalbaarheid vereist geen consortium en helpt partners vinden.", "tone": "primary"},
                        {"label": "\"We maken nog geen winst\"", "value": "Cash vs. fiscaal", "note": "40% directe uitkering werkt ook bij aanloopverliezen (itt EIA/Innovatiebox).", "tone": "success"},
                        {"label": "\"Offerte gisteren al getekend\"", "value": "Rode vlag (STOP)", "note": "Verplichting vóór indiening aangegaan? Dan vervalt subsidiabiliteit!", "tone": "danger"}
                    ],
                    "callout": "Stel in elk kennismakingsgesprek de controlevraag: zijn er al onomkeerbare opdrachten getekend of uren gestart?"
                }
            },
            {
                "title": "5. Rekensom aan de hand van twee praktijkcasussen",
                "durationSec": 75,
                "citation": "Provinciale MIT Loketten Rekenvoorbeelden 2026",
                "spokenText": "Laten we het rekenmodel tastbaar maken. Stel, een agritech-ondernemer in Drenthe wil een multispectrale stikstofsensor onderzoeken. Hij begroot vierendertigduizend euro aan eigen uren en octrooionderzoek en zestienduizend euro voor een kleinschalige veldproefopstelling. Totaal: vijftigduizend euro. Omdat achtenzestig procent haalbaarheidsstudie is, voldoet hij ruim aan de zestigprocentsgrens en ontvangt hij veertig procent, precies twintigduizend euro cash. Bij een kleiner softwaretraject van vijfenveertigduizend euro is veertig procent achttienduizend euro netto steun.",
                "slide": {
                    "type": "case-math",
                    "heading": "Rekenvoorbeeld: Maximaal €20.000 benutten",
                    "subheading": "Optimale begroting van €50.000 bij 40% subsidie-intensiteit",
                    "items": [
                        {"label": "Haalbaarheidsstudie (68%)", "value": "€34.000", "note": "Eigen onderzoeksuren, literatuurstudie, FTO-octrooiscan en marktvalidatie.", "tone": "primary"},
                        {"label": "Proefopstelling (32%)", "value": "€16.000", "note": "Lab-testopstelling en eerste functionele proof-of-concept (≤40%).", "tone": "neutral"},
                        {"label": "Totale projectbegroting", "value": "€50.000", "note": "Boven €50.000 wordt de extra subsidie afgetopt op het plafond.", "tone": "neutral"},
                        {"label": "Cash-subsidie (40%)", "value": "€20.000", "note": "Maximale MIT Haalbaarheidssubsidie per zelfstandig MKB-project.", "tone": "success"}
                    ],
                    "callout": "Kosten boven €50.000 leveren geen extra MIT-euro op; schuif extra ontwikkelkosten liever door naar WBSO of MIT R&D."
                }
            },
            {
                "title": "6. Voorwaarden op een rij & vervolgstap naar WBSO en MIT R&D",
                "durationSec": 70,
                "citation": "RVO MIT-Regeling & Subsidiespelregels 2026",
                "spokenText": "Tot slot de spelregels waarmee jij als adviseur het verschil maakt. Het project mag pas starten nadat de aanvraag is ingediend, moet binnen vier maanden na verlening van start gaan en duurt maximaal twaalf maanden. Omdat veel provinciale loketten in april op de eerste dag al door hun budget heen zijn, bereid je het volledige plan in februari en maart voor. En het mooiste resultaat? Na afronding ligt een professioneel onderbouwd dossier klaar voor WBSO en een grote MIT R&D-aanvraag.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Termijnen, voorbereiding & innovatieladder",
                    "subheading": "Van een scherp plan in maart tot doorstroom in het najaar",
                    "items": [
                        {"label": "Voorbereiding (feb/mrt)", "value": "Kant-en-klaar", "note": "Aanvraag volledig vullen in provinciaal loket vóór de april-opening.", "tone": "warning"},
                        {"label": "Start & Looptijd", "value": "Start ≤4 mnd · Max 1 jr", "note": "Project starten ná indiening; afronden binnen 12 maanden.", "tone": "primary"},
                        {"label": "Resultaatplicht", "value": "Inspanningsverplichting", "note": "Ook een negatieve uitkomst ('niet haalbaar') behoudt recht op subsidie.", "tone": "success"},
                        {"label": "Vervolgstap", "value": "WBSO + MIT R&D", "note": "Direct doorpakken naar 36%/50% WBSO of €350.000 MIT R&D-consortium.", "tone": "primary"}
                    ],
                    "callout": "Zet MIT Haalbaarheid strategisch in als opstap: €20.000 vooronderzoek voorkomt tonnen aan verkeerde R&D-keuzes."
                }
            }
        ],
        "quiz": [
            {
                "question": "Wat is het maximale subsidiebedrag en -percentage bij MIT Haalbaarheid volgens het basiscurriculum?",
                "options": [
                    "35% tot maximaal €50.000 bij €143.000 kosten",
                    "40% tot maximaal €20.000 op basis van €50.000 subsidiabele kosten",
                    "50% tot maximaal €25.000 zonder kostenplafond",
                    "25% tot maximaal €15.000 uitsluitend voor ICT-bedrijven"
                ],
                "correct": 1,
                "explanation": "MIT Haalbaarheid biedt 40% directe cash-subsidie over maximaal €50.000 aan subsidiabele projectkosten, wat neerkomt op maximaal €20.000 subsidie per project.",
                "citation": "RNES § 3.4 & RVO MIT Haalbaarheid"
            },
            {
                "question": "Welke rechtsvorm of samenstelling mag een MIT Haalbaarheidsproject aanvragen?",
                "options": [
                    "Alleen een consortium van minstens twee onafhankelijke mkb-bedrijven",
                    "Uitsluitend een individuele zelfstandige mkb-onderneming (<250 fte)",
                    "Alleen een universiteit samen met een grootbedrijf",
                    "Elke Nederlandse rechtspersoon ongeacht omzet of personeelsomvang"
                ],
                "correct": 1,
                "explanation": "MIT Haalbaarheid is specifiek bedoeld voor één individuele mkb-onderneming (<250 fte én omzet ≤ €50 mln of balans ≤ €43 mln). Een consortium is pas vereist bij MIT R&D.",
                "citation": "Aanbeveling 2003/361/EG & MIT Haalbaarheid Voorwaarden"
            },
            {
                "question": "In welke TRL-fase (Technology Readiness Level) past een MIT Haalbaarheidsproject het best?",
                "options": [
                    "TRL 1–2: puur fundamenteel wetenschappelijk onderzoek zonder toepassing",
                    "TRL 3–4: proof-of-concept en vroege technische/economische haalbaarheidsverkenning",
                    "TRL 8–9: commerciële uitrol en opschaling van bewezen fabrieksapparatuur",
                    "TRL 9+: reguliere vervangingsinvesteringen en marketingcampagnes"
                ],
                "correct": 1,
                "explanation": "MIT Haalbaarheid richt zich op TRL 3–4: toetsen of een innovatief concept technisch, economisch en juridisch haalbaar is voordat kostbare R&D (TRL 4–7) start.",
                "citation": "RVO Innovatiekader TRL 3–4"
            },
            {
                "question": "Een klant heeft al een bindende opdracht getekend bij een ingenieursbureau voordat de MIT Haalbaarheidsaanvraag is ingediend. Wat is het gevolg?",
                "options": [
                    "De kosten blijven subsidiabel als de factuur maar ná de opening valt",
                    "Er ontbreekt stimulerend effect; de reeds aangegane verplichting maakt het project niet-subsidiabel",
                    "De klant krijgt alleen 20% in plaats van 40% subsidie",
                    "RVO verrekent de opdracht automatisch met het voorschot"
                ],
                "correct": 1,
                "explanation": "Bij MIT geldt de strikte regel dat geen onomkeerbare verplichtingen mogen zijn aangegaan en het project niet mag zijn gestart vóór indiening van de subsidieaanvraag.",
                "citation": "Kaderbesluit nationale EZK- en LNV-subsidies"
            },
            {
                "question": "Waarom is MIT Haalbaarheid financieel aantrekkelijk voor een jonge tech-startup die nog verlies draait?",
                "options": [
                    "Omdat MIT Haalbaarheid werkt via extra afschrijving op de winstbelasting",
                    "Omdat het een directe cash-subsidie is die onafhankelijk van fiscale winst wordt uitgekeerd",
                    "Omdat de startup geen projectadministratie hoeft bij te houden",
                    "Omdat de subsidie automatisch elk jaar wordt verlengd"
                ],
                "correct": 1,
                "explanation": "In tegenstelling tot fiscale regelingen zoals EIA, MIA\\Vamil of de Innovatiebox is MIT Haalbaarheid een directe cash-subsidie, waardoor ook bedrijven zonder Vpb-winst het volledige voordeel benutten.",
                "citation": "RVO MIT Haalbaarheid"
            },
            {
                "question": "Wat gebeurt er met de ontvangen subsidie als uit de studie blijkt dat de nieuwe technologie technisch onhaalbaar is?",
                "options": [
                    "De ondernemer moet de volledige €20.000 binnen 30 dagen terugbetalen",
                    "De subsidie wordt omgezet in een renteloze lening van 5 jaar",
                    "De subsidie blijft behouden mits alle onderzoeksactiviteiten aantoonbaar zijn uitgevoerd",
                    "De provincie kort de subsidie automatisch met 50%"
                ],
                "correct": 2,
                "explanation": "MIT Haalbaarheid kent een inspanningsverplichting en géén verplichting tot slagen: aantoonbaar aantonen dat iets niet haalbaar is voorkomt dure misinvesteringen en behoudt het subsidierecht.",
                "citation": "RVO & Provinciale Vaststellingsregels MIT"
            }
        ],
        "onePager": [
            {"title": "Subsidie & Plafond", "body": "40% directe cash-subsidie op subsidiabele kosten tot €50.000 = maximaal €20.000 per project."},
            {"title": "Wie mag aanvragen?", "body": "Eén individueel zelfstandig mkb-bedrijf (<250 fte, omzet ≤ €50 mln of balans ≤ €43 mln); geen consortium nodig."},
            {"title": "Innovatiefase", "body": "TRL 3–4: onderzoek naar technische, economische en juridische haalbaarheid vóór grootschalige R&D."},
            {"title": "60/40-Kostenregel", "body": "Minimaal 60% van de begroting bestaat uit de haalbaarheidsstudie; maximaal 40% mag naar proefopstelling."},
            {"title": "Thematische eis", "body": "Project moet aantoonbaar aansluiten op een Topsector of Kennis- en Innovatieagenda (KIA)."},
            {"title": "Startverbod vooraf", "body": "Niet starten en geen bindende opdrachten tekenen vóór indiening. Start uiterlijk 4 mnd na verlening; duur max. 12 mnd."},
            {"title": "April Dag-1 Race", "body": "Openstelling meestal begin april via provinciaal loket; op dag 1 vrijwel altijd loting → volledig dossier in maart gereed."},
            {"title": "Slim Doorgroeien", "body": "Combineer technische uren eventueel met WBSO en gebruik het eindrapport als opstap naar MIT R&D (€50k–€350k)."}
        ]
    },
    {
        "id": 96,
        "code": "Module 96",
        "scheme": "MIT Haalbaarheid",
        "track": "MIT Haalbaarheid: Verkenning & Dag-1 Race",
        "level": "Basis",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde / Loting (VOORAF)",
        "title": "De 60%-Regel: Haalbaarheidsstudie (≥60%) vs. Proefopstelling (≤40%)",
        "durationSec": 420,
        "durationLabel": "7:00",
        "estManualReadMin": 48,
        "teams": ["IT", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "MIT-Haalbaarheid-2026-RVO-Provincies.pdf & Regionale Uitvoeringsverordeningen MIT 2026",
        "legalBasis": "RNES § 3.4 art. 3.4.3; AGVV (EU) 651/2014 art. 2 punt 87 (haalbaarheidsstudie) & art. 25 lid 2 onder c/d",
        "context": {
            "policyWhy": "MIT Haalbaarheid mag geen verkapte investeringssubsidie worden voor machines of reguliere productbouw. Daarom dwingt de 60%-regel ondernemers om eerst systematisch kennis te vergaren via onderzoek (≥60% studiekosten) voordat hooguit 40% wordt besteed aan experimentele ontwikkeling of een kleinschalige proefopstelling om aannames te testen.",
            "clientSignals": [
                "\"We willen voor €40.000 aan CNC-onderdelen en motoren kopen om een eerste verkoopbare machine te bouwen\" → Afwijzing! Dat is >80% hardware/ontwikkeling en geen haalbaarheidsstudie.",
                "\"Is een proefopstelling eigenlijk verplicht, of mogen we 100% studie indienen?\" → Een proefopstelling is optioneel; 100% haalbaarheidsstudie (en 0% proefopstelling) is volledig toegestaan!",
                "\"Waar valt het programmeren van een proof-of-concept AI-model onder: studie of experimentele ontwikkeling?\" → Het testen/coderen van de proefopzet valt onder de ≤40% proefopstelling; dataverkenning, architectuur- en FTO-analyse onder ≥60% studie.",
                "\"We begroten precies 60% studie en 40% prototype, dan zitten we toch veilig?\" → Risicovol! Als later €2.000 studie-uren niet worden gehaald, zakt studie onder 60% en wordt de proefopstelling gekort.",
                "\"Mogen we het testmodel na het project meteen verkopen aan onze pilotklant?\" → Nee, een haalbaarheidsproefopstelling mag geen commercieel productief bedrijfsmiddel zijn.",
                "\"Vallen labtesten bij TNO of een certificeringsinstituut onder de studie?\" → Analyse- en meetonderzoek om technische haalbaarheid vast te stellen past in de studie, mits helder gescheiden van hardwarebouw."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Veilige 65/35-buffer",
                    "title": "Haalbaarheidsproject circulaire biobased verpakkingscoating",
                    "sector": "Industrie / Chemie (28 fte)",
                    "investment": "€50.000 begroot (€32.500 studie = 65% [literatuur-, REACH- & FTO-onderzoek, leveranciersscan] + €17.500 lab-testopstelling = 35%)",
                    "calculation": "Bij vaststelling vallen studiekosten €1.500 lager uit (€31.000 vs €17.500 = 63,9% studie): nog steeds ≥60%, dus volledige 40% subsidie over €48.500 = €19.400 blijft intact.",
                    "outcome": "Dankzij 5% veiligheidsmarge boven 60% wordt er bij de eindvaststelling niets gekort op de proefopstelling."
                },
                {
                    "label": "Casus B — De 60%-knip bij onderbesteding",
                    "title": "Slimme logistieke sorteerarm met te krappe studieverhouding",
                    "sector": "Industrie / IT (19 fte)",
                    "investment": "€50.000 begroot op exact 60/40 (€30.000 studie / €20.000 proefopstelling), maar realisatie wordt €24.000 studie en €20.000 proefopstelling",
                    "calculation": "Max. subsidiabele proefopstelling = 40/60 × €24.000 = €16.000. €4.000 van de proefopstelling wordt afgekeurd; subsidiabele som = €40.000 → subsidie €16.000 i.p.v. €17.600.",
                    "outcome": "Onderbesteding op studie-uren snijdt direct in de vergoeding van de proefopstelling."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Exact op 60,0% studie / 40,0% proefopstelling begroten zonder buffer",
                    "risk": "Als in de uitvoering ook maar één urenblok van de studie wegvalt of een offerte voor octrooionderzoek lager uitvalt, daalt het studieaandeel onder 60% en vervalt subsidie op de proefopstelling.",
                    "recovery": "Begroot standaard 65% tot 75% aan haalbaarheidsstudie en beperk de proefopstelling tot 25%–35% als ingebouwde veiligheidsbuffer."
                },
                {
                    "rank": "#2",
                    "title": "Commerciële productie-apparatuur of volledige MVP-bouw als 'proefopstelling' opvoeren",
                    "risk": "Beoordelaars prikken snel door een aanvraag waarbij een bijna-klaar apparaat of commercieel inzetbare softwaremodule als testopstelling wordt gelabeld.",
                    "recovery": "Beschrijf het testmodel expliciet als niet-commerciële lab- of bench-opstelling die uitsluitend één of twee kritische technische risico's uit de studie valideert."
                },
                {
                    "rank": "#3",
                    "title": "Onduidelijke scheiding tussen studie-uren en bouw-uren in de urenadministratie",
                    "risk": "Als een engineer alle uren op één verzamelcode boekt, kan de subsidiebeoordelaar bij vaststelling de 60/40-verhouding niet controleren.",
                    "recovery": "Splits het werkpakkettenplan én de urenregistratie vanaf dag 1 in aparte codes: WP1/WP2 Studie (≥60%) versus WP3 Proefopstelling (≤40%)."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Werkpakketten splitsen", "detail": "Verdeel het projectplan strikt in studie-werkpakketten (technisch, economisch, IP) en optioneel een proefopstellingspakket."},
                {"step": "2. 65/35-marge inbouwen", "detail": "Stuur de begroting bewust op minstens 65% studie en maximaal 35% proefopstelling om latere vaststellingskortingen voor te zijn."},
                {"step": "3. Commerciële grens bewaken", "detail": "Controleer of materialen en testapparatuur geen restwaarde hebben als verkoopbaar eindproduct of permanente productiemachine."},
                {"step": "4. Apart uren boeken", "detail": "Richt de tijdregistratie bij de klant direct in met gescheiden projectcodes voor studie en proefopstelling."}
            ],
            "nlBestPractice": "Leg aan elke klant uit dat 100% haalbaarheidsstudie prima mag — een proefopstelling is een optie, geen verplichting. Voeg je toch een proefopstelling toe, richt het budget dan op 65–70% studie zodat factuurverschuivingen nooit tot korting leiden.",
            "stackingLinks": [
                {"label": "Eerst basisvoorwaarden & TRL 3–4 controleren", "relation": "Alternatief", "targetModuleId": 95},
                {"label": "De begroting van €50.000 exact opbouwen met uurtarieven & octrooicheck", "relation": "Combineren", "targetModuleId": 101},
                {"label": "Technische uren in de proefopstelling meepakken in WBSO", "relation": "Combineren", "targetModuleId": 49}
            ]
        },
        "scenes": [
            {
                "title": "1. De kern van de 60%-regel uitgelegd",
                "durationSec": 70,
                "citation": "RNES § 3.4 & AGVV art. 2 punt 87",
                "spokenText": "De belangrijkste inhoudelijke en financiële vuistregel van MIT Haalbaarheid is de zestigprocentsregel. Van de totale begrote en gerealiseerde subsidiabele projectkosten moet minimaal zestig procent bestaan uit de eigenlijke haalbaarheidsstudie. Hoogstens veertig procent mag gaan naar experimentele ontwikkeling, zoals het bouwen en testen van een eerste kleinschalige proefopstelling. De achterliggende gedachte van EZK en de provincies is helder: onderzoek en analyse moeten dominant zijn, niet het bouwen van hardware of software.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "De verplichte kostenverdeling in MIT Haalbaarheid",
                    "subheading": "Zowel bij aanvraag als bij eindvaststelling getoetst",
                    "items": [
                        {"label": "Haalbaarheidsstudie", "value": "≥ 60%", "note": "Minimumdrempel: literatuur, octrooi, markt & technische analyse.", "tone": "success"},
                        {"label": "Proefopstelling / Test", "value": "≤ 40%", "note": "Plafond voor experimentele ontwikkeling (0% is ook toegestaan!).", "tone": "warning"},
                        {"label": "Veilige adviesmarge", "value": "65% / 35%", "note": "Voorkomt korting als studie-uren in de praktijk lager uitvallen.", "tone": "primary"}
                    ],
                    "callout": "Let op: de 40% proefopstelling is een maximumplafond, géén verplichting. 100% studie is volledig rechtsgeldig."
                }
            },
            {
                "title": "2. Wat telt wél mee als Haalbaarheidsstudie (≥60%)?",
                "durationSec": 75,
                "citation": "AGVV Definitie Haalbaarheidsstudie & Handleiding MIT",
                "spokenText": "Wat mag je allemaal scharen onder die verplichte zestig procent haalbaarheidsstudie? Volgens de Europese definitie gaat het om de evaluatie en analyse van het potentieel van een project ter ondersteuning van besluitvorming. Denk aan technisch literatuuronderzoek, een Freedom-to-Operate octrooicheck via een octrooigemachtigde, onderzoek naar normen en certificering zoals CE of de AI Act, gesprekken met beoogde ketenpartners, markt- en kostprijsonderzoek en een gestructureerde risicoanalyse.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Activiteiten binnen de ≥60% Haalbaarheidsstudie",
                    "subheading": "Systematische kennisverwerving vóór de ontwikkelbeslissing",
                    "items": [
                        {"label": "Technisch & Literatuuronderzoek", "value": "State-of-the-art", "note": "Onderzoek naar natuurkundige grenzen, materialen, algoritmen en architectuurkeuzes.", "tone": "primary"},
                        {"label": "IP- & Octrooionderzoek (FTO)", "value": "Juridische check", "note": "Prior-art en Freedom-to-Operate search om inbreukrisico's uit te sluiten.", "tone": "success"},
                        {"label": "Economische & Marktverkenning", "value": "Businesscase", "note": "Kostprijsraming, betalingsbereidheid, concurrentieanalyse en terugverdientijd.", "tone": "neutral"},
                        {"label": "Partner- & Wetgevingsscan", "value": "Keten & compliance", "note": "Inventarisatie van toekomstige R&D-partners, vergunningen, MDR of AI Act.", "tone": "neutral"}
                    ],
                    "callout": "Hoe specifieker het onderzoeksvraagstuk wordt afgebakend, hoe sterker het studiekarakter richting beoordelaars."
                }
            },
            {
                "title": "3. Wat valt onder Experimentele Ontwikkeling (≤40%)?",
                "durationSec": 70,
                "citation": "MIT Voorwaarden Experimentele Proefopstelling 2026",
                "spokenText": "De overige maximaal veertig procent van het budget mag je gebruiken voor experimentele ontwikkeling — in de praktijk meestal een kleinschalige proefopstelling of laboratoriumtest. Dat is bijvoorbeeld een vereenvoudigde testbank om de warmteoverdracht te meten, een klein stuk testcode om de nauwkeurigheid van een model op geanonimiseerde data te verifiëren, of een paar lab-samples van een nieuwe coating. Belangrijk: een proefopstelling is puur bedoeld om technische aannames uit de studie te bewijzen.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Grenzen aan de ≤40% proefopstelling",
                    "subheading": "Alleen gericht op technische conceptvalidatie — nooit commercieel",
                    "items": [
                        {"label": "Wel toegestaan", "value": "Bench / Lab-test", "note": "Klein testmodel, sensormeting of proof-of-concept algoritme voor 1 kritisch risico.", "tone": "success"},
                        {"label": "Niet toegestaan", "value": "Commercieel product", "note": "Volledig MVP voor directe klantverkoop of permanente productiemachine.", "tone": "danger"},
                        {"label": "Materiële kosten", "value": "Verbruik / Afschrijving", "note": "Alleen projectgebonden verbruiksgoederen of afschrijving binnen looptijd.", "tone": "warning"},
                        {"label": "Koppeling", "value": "Onderbouwt studie", "note": "De testresultaten voeden rechtstreeks het haalbaarheidsrapport.", "tone": "primary"}
                    ],
                    "callout": "Als een machine of prototype na afloop commercieel ingezet kan worden, telt alleen afschrijving of keurt het loket de post af."
                }
            },
            {
                "title": "4. De harde rekenkundige valkuil bij eindvaststelling",
                "durationSec": 70,
                "citation": "Provinciale Vaststellingspraktijk MIT",
                "spokenText": "Waarom hameren ervaren subsidieadviseurs altijd op een veiligheidsmarge boven de zestig procent? Stel dat een klant exact dertigduizend euro studie en twintigduizend euro proefopstelling begroot. Precies zestig-veertig. Maar tijdens de uitvoering werkt een medewerker sneller en worden er maar vierentwintigduizend euro aan studie-uren gemaakt, terwijl de twintigduizend euro voor de proefopstelling volledig wordt uitgegeven. Dan zakt het studieaandeel naar vierenvijftigkomma vijf procent, en kort het loket vierduizend euro op de proefopstelling!",
                "slide": {
                    "type": "case-math",
                    "heading": "Effect van onderbesteding op de 60/40-verhouding",
                    "subheading": "Waarom 60/40 begroten gevaarlijk is bij de eindafrekening",
                    "items": [
                        {"label": "Begroting (risicovol)", "value": "€30k / €20k", "note": "Exact 60,0% studie en 40,0% proefopstelling = nul speling.", "tone": "warning"},
                        {"label": "Realisatie studie", "value": "€24.000", "note": "Valt €6.000 lager uit door efficiënter bureauonderzoek.", "tone": "neutral"},
                        {"label": "Max. erkende proefopstelling", "value": "€16.000", "note": "Formule: (40 / 60) × €24.000 = €16.000; €4.000 hardware wordt geschrapt!", "tone": "danger"},
                        {"label": "Veilige buffer (65/35)", "value": "€32,5k / €17,5k", "note": "Vangt normale urenafwijkingen moeiteloos op zonder subsidieverlies.", "tone": "success"}
                    ],
                    "callout": "Rekenformule bij vaststelling: maximale proefopstelling = tweederde van de werkelijk gerealiseerde studiekosten."
                }
            },
            {
                "title": "5. Top 3 valkuilen en hoe je ze voorkomt",
                "durationSec": 65,
                "citation": "Controle-ervaringen SNN, Stimulus & RVO",
                "spokenText": "De drie meest gemaakte fouten rond de zestigprocentsregel zie je steeds terug. Eén: alles in één werkpakket stoppen zonder aparte urencodes, waardoor de accountant of controleur studie en bouw niet kan scheiden. Twee: standaardsoftware of voorraadhardware boeken als proefopstelling. En drie: onbedoeld een deelstudie schrappen zonder de proefopstelling mee naar beneden bij te stellen. Richt daarom bij aanvang twee aparte projectnummers in de boekhouding en urenadministratie in.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top 3 Valkuilen rond de 60%-Regel",
                    "subheading": "Zo blijft de volledige 40%-subsidie overeind bij vaststelling",
                    "items": [
                        {"label": "#1 Gemengde urenboeking", "value": "Geen splitsing", "note": "Zonder gescheiden WP-codes voor studie en bouw kan het loket corrigeren.", "tone": "danger"},
                        {"label": "#2 Te veel hardware", "value": "0%-marge", "note": "Begroot maximaal 30%–35% proefopstelling om onder het 40%-plafond te blijven.", "tone": "warning"},
                        {"label": "#3 Verkoopbare pilot", "value": "Commercieel doel", "note": "Factureer nooit een MIT-proefopstelling door als klantopdracht.", "tone": "danger"}
                    ],
                    "callout": "Maak direct bij projectstart twee kostenplaatsen aan: MIT-Studie (≥60%) en MIT-Proefopstelling (≤40%)."
                }
            },
            {
                "title": "6. Adviesworkflow voor een waterdichte kostenmix",
                "durationSec": 70,
                "citation": "Subvention Academy Kwaliteitsprotocol MIT",
                "spokenText": "In vier vaste stappen bouw je elke kostenmix waterdicht op. Stap één: definieer de onderzoeksvragen in het studiegedeelte zo dat zij rechtstreeks het kennisrisico wegnemen. Stap twee: beslis of een proefopstelling echt nodig is, en begroot die op maximaal vijfendertig procent. Stap drie: koppel een vrijblijvende offerte voor octrooi- of labonderzoek aan het studiebudget. En stap vier: leg aan de controller uit hoe hij uren en facturen per werkpakket splitst tot aan de vaststelling.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappenplan voor een veilige 60/40-begroting",
                    "subheading": "Van projectopzet naar een probleemloze eindvaststelling",
                    "items": [
                        {"label": "Stap 1: Studie definiëren", "value": "Onderzoeksvragen", "note": "Techniek, octrooien (FTO), marktprijs en regelgeving helder afbakenen.", "tone": "primary"},
                        {"label": "Stap 2: Buffer kiezen", "value": "65%–75% studie", "note": "Optionele proefopstelling beperken tot 25%–35% van de totale kosten.", "tone": "success"},
                        {"label": "Stap 3: Offertes koppelen", "value": "Vrijblijvend", "note": "Externe adviseurs onder opschortende voorwaarde aan studie koppelen.", "tone": "neutral"},
                        {"label": "Stap 4: Codes inrichten", "value": "Admin-split", "note": "Gescheiden urencodes en grootboekrekeningen inrichten vóór aanvang.", "tone": "primary"}
                    ],
                    "callout": "Een goede 65/35-begroting beschermt zowel de dag-1 kans bij toetsing als de volledige uitbetaling achteraf."
                }
            }
        ],
        "quiz": [
            {
                "question": "Hoe verhouden haalbaarheidsstudie en proefopstelling zich verplicht binnen MIT Haalbaarheid?",
                "options": [
                    "Minimaal 60% proefopstelling en maximaal 40% haalbaarheidsstudie",
                    "Minimaal 60% haalbaarheidsstudie en maximaal 40% experimentele ontwikkeling/proefopstelling",
                    "Exact 50% haalbaarheidsstudie en 50% proefopstelling",
                    "Minimaal 80% proefopstelling en maximaal 20% advieskosten"
                ],
                "correct": 1,
                "explanation": "Minimaal 60% van de subsidiabele kosten moet bestaan uit de haalbaarheidsstudie; maximaal 40% mag bestaan uit experimentele ontwikkeling of een kleinschalige proefopstelling.",
                "citation": "RNES § 3.4 & MIT Haalbaarheid Voorwaarden"
            },
            {
                "question": "Is een ondernemer verplicht om een proefopstelling in de begroting op te nemen?",
                "options": [
                    "Ja, zonder fysieke proefopstelling wordt elke aanvraag afgewezen",
                    "Ja, ten minste 20% moet altijd uit materiaalkosten bestaan",
                    "Nee, 100% haalbaarheidsstudie (en 0% proefopstelling) is volledig toegestaan",
                    "Alleen voor softwarebedrijven is een proefopstelling verplicht"
                ],
                "correct": 2,
                "explanation": "De 40%-grens voor experimentele ontwikkeling / proefopstelling is een plafond, geen ondergrens. Een project dat voor 100% uit een haalbaarheidsstudie bestaat voldoet ruimschoots aan de ≥60%-eis.",
                "citation": "RVO & Provinciale Loketten Handleiding MIT"
            },
            {
                "question": "Een bedrijf begroot €30.000 studie en €20.000 proefopstelling. Bij eindvaststelling blijkt €24.000 studie en €20.000 proefopstelling te zijn gerealiseerd. Voor welk bedrag wordt de proefopstelling maximaal erkend?",
                "options": [
                    "€20.000 (volledig bedrag)",
                    "€16.000 (40/60 van €24.000 gerealiseerde studie)",
                    "€12.000 (de helft van de studie)",
                    "€0 (de volledige aanvraag wordt ingetrokken)"
                ],
                "correct": 1,
                "explanation": "Omdat de proefopstelling maximaal 40% van de totale subsidiabele kosten mag uitmaken (verhouding 40:60 t.o.v. studie), is de maximaal erkende proefopstelling (40/60) × €24.000 = €16.000.",
                "citation": "Vaststellingssystematiek MIT Haalbaarheid"
            },
            {
                "question": "Welke activiteit hoort thuis in het ≥60%-gedeelte (haalbaarheidsstudie)?",
                "options": [
                    "Het assembleren van vijf verkoopeenheden voor de eerste beurs",
                    "Een Freedom-to-Operate octrooionderzoek en technische literatuurstudie",
                    "Het aanschaffen van een CNC-freesmachine voor reguliere productie",
                    "Het inkopen van Google Ads-campagnes voor de lancering"
                ],
                "correct": 1,
                "explanation": "Octrooi- (FTO), literatuur-, normerings- en marktpotentieelonderzoek zijn klassieke onderdelen van de haalbaarheidsstudie. Commerciële productie en marketing zijn nooit subsidiabel.",
                "citation": "AGVV art. 2 punt 87"
            },
            {
                "question": "Waarom adviseren subsidieadviseurs een kostenmix van circa 65%–70% studie en 30%–35% proefopstelling in plaats van precies 60/40?",
                "options": [
                    "Omdat de provincie bij 65% studie automatisch 45% subsidie uitkeert",
                    "Om een veiligheidsmarge in te bouwen tegen uren- of factuurverschuivingen bij vaststelling",
                    "Omdat een aanvraag met precies 60% studie wordt uitgesloten van loting",
                    "Omdat WBSO alleen geldt boven de 65% studiekosten"
                ],
                "correct": 1,
                "explanation": "Een buffer boven de 60% voorkomt dat bij kleine afwijkingen in gerealiseerde studie-uren of externe facturen het studieaandeel onder 60% zakt en de proefopstelling gekort wordt.",
                "citation": "Subvention Academy Adviespraktijk"
            },
            {
                "question": "Welke administratieve maatregel voorkomt discussie over de 60/40-splitsing bij controle?",
                "options": [
                    "Alle projecturen op één algemene verzamelcode 'Innovatie' boeken",
                    "Vanaf dag één gescheiden werkpakket- en urencodes aanmaken voor studie en proefopstelling",
                    "Facturen pas na afloop van het project laten dateren",
                    "Geen uren registreren en alleen externe offertes indienen"
                ],
                "correct": 1,
                "explanation": "Door eigen uren en externe facturen vanaf projectstart direct op aparte werkpakket- en kostencodes voor Studie (WP1/2) en Proefopstelling (WP3) te boeken, is de 60/40-verhouding altijd controleerbaar.",
                "citation": "Administratievoorschriften MIT"
            }
        ],
        "onePager": [
            {"title": "De 60%-Hardheid", "body": "Minimaal 60% van de totale gerealiseerde kosten moet bestaan uit de haalbaarheidsstudie; maximaal 40% uit proefopstelling."},
            {"title": "100% Studie Mag", "body": "Een proefopstelling of testmodel is optioneel; volledig papieren/analytisch onderzoek (100/0) is toegestaan."},
            {"title": "Veilige Buffer", "body": "Begroot bij voorkeur 65%–75% studie en 25%–35% proefopstelling als marge tegen urenafwijkingen."},
            {"title": "Studie-onderdelen", "body": "Literatuuronderzoek, octrooi-/FTO-scan, technische haalbaarheidsanalyse, marktvalidatie, normen & partnerscan."},
            {"title": "Proefopstelling-grens", "body": "Alleen kleinschalige conceptvalidatie voor technische risico's; geen verkoopbaar eindproduct of machinepark."},
            {"title": "Kortingsformule", "body": "Zakt studie bij vaststelling? Dan is max. proefopstelling gelijk aan 40/60 × gerealiseerde studiekosten."},
            {"title": "Gescheiden Urencodes", "body": "Splits tijdregistratie en grootboek direct in WP-studie en WP-proefopstelling voor probleemloze controle."},
            {"title": "Commerciële Uitsluiting", "body": "Reguliere marketing, verkoopkosten, standaard-IT en productievoorraad vallen altijd buiten de regeling."}
        ]
    },
    {
        "id": 97,
        "code": "Module 97",
        "scheme": "MIT Haalbaarheid",
        "track": "MIT Haalbaarheid: Verkenning & Dag-1 Race",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde / Loting (VOORAF)",
        "title": "Topsectoren & KIA-Koppeling: Thema Strategisch Verankeren",
        "durationSec": 440,
        "durationLabel": "7:20",
        "estManualReadMin": 55,
        "teams": ["IT", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "MIT-Haalbaarheid-2026-RVO-Provincies.pdf, Kennis- en Innovatieconvenant (KIC) 2024–2027 & Nationale Technologiestrategie (NTS)",
        "legalBasis": "RNES § 3.4 art. 3.4.3 lid 1 (aansluiting op een of meer missies/sleuteltechnologieën binnen de Kennis- en Innovatieagenda's 2024–2027)",
        "context": {
            "policyWhy": "De Nederlandse overheid richt schaars innovatiegeld via het Missiegedreven Topsectoren- en Innovatiebeleid en de Kennis- en Innovatieagenda's (KIA's 2024–2027) op maatschappelijke transities en strategische autonomie. Zonder aantoonbare koppeling met minimaal één KIA, Topsector of sleuteltechnologie uit de Nationale Technologiestrategie (NTS) is een MIT-aanvraag formeel kansloos.",
            "clientSignals": [
                "\"Wij maken een nieuwe horeca-reserveringsapp met kortingsacties; past dat in MIT?\" → Waarschijnlijk niet! Geen technische vernieuwing gekoppeld aan een maatschappelijke KIA-missie of NTS-sleuteltechnologie.",
                "\"Ons logistieke bedrijf wil verpakkingsafval terugdringen via een nieuw bio-composiet\" → Sterke match met KIA Circulaire Economie (KIA CE) én Topsector Chemie/Logistiek!",
                "\"We bouwen AI-vision software voor het inspecteren van windturbinebladen\" → Dubbele koppeling: KIA Digitalisering & Sleuteltechnologieën (AI/Robotica) + KIA Klimaat & Energie.",
                "\"Welk vakje moeten we aanvinken bij de KIA-keuze in het provinciale portaal?\" → Kies één dominante primaire KIA en onderbouw concreet bij welke missie of programmalijn het onderzoek aansluit.",
                "\"Maakt het uit of we aan een regionale speerpuntsector of KIA koppelen?\" → Ja! Sommige provincies eisen naast de landelijke KIA ook aansluiting op een regionale prioriteit of belonen dat later bij MIT R&D.",
                "\"Kunnen defensie- of cybersecurity-innovaties ook binnen MIT Haalbaarheid?\" → Zeker, via KIA Veiligheid (cyberweerbaarheid, dual-use, vitale infrastructuur) — mits voor civiele/toegestane toepassing!"
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Thema-framing van 'gewoon' naar KIA",
                    "title": "Herpositionering van slimme magazijnsoftware naar KIA Digitalisering & Circulaire Logistiek",
                    "sector": "IT / Logistiek (35 fte)",
                    "investment": "€48.000 haalbaarheidsstudie naar AI-gestuurde retourstroom-optimalisatie (remanufacturing & verpakkingsreductie)",
                    "calculation": "Als 'algemene ERP-tool' scoort het 0 KIA-fit; gekoppeld aan KIA Circulaire Economie + KIA Digitalisering (AI/Data) past het 100% binnen het missiegedreven beleid (€19.200 subsidie).",
                    "outcome": "Heldere probleemstelling gekoppeld aan grondstofreductie en sleuteltechnologie levert directe ontvankelijkheid op."
                },
                {
                    "label": "Casus B — Sleuteltechnologieën & Gezondheid",
                    "title": "Haalbaarheidsstudie fotonische chip voor snelle bloeddiagnose",
                    "sector": "Industrie / Medtech (14 fte)",
                    "investment": "€50.000 begroot (fotonica-simulatie, MDR-scan, FTO-octrooicheck & bench-test)",
                    "calculation": "Koppeling aan KIA Gezondheid & Zorg (Missie II/IV: betaalbare diagnostiek buiten het ziekenhuis) én NTS-sleuteltechnologie Geïntegreerde Fotonica → €20.000 subsidie.",
                    "outcome": "Sterke verankering in zowel KIA als NTS vormt ideale opmaat voor prioritaire bonuspunten in later MIT R&D."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Slechts een KIA-titel aankruisen zonder inhoudelijke missiekoppeling in de tekst",
                    "risk": "Als de tekst vol staat met commercieel bedrijfsbelang en nergens uitlegt welke specifieke KIA-missie of sleuteltechnologie wordt gediend, kan het loket het project afwijzen.",
                    "recovery": "Citeer de exacte KIA-doelstelling of NTS-technologie uit het Kennis- en Innovatieconvenant 2024–2027 en vertaal dat naar meetbare projectdoelen."
                },
                {
                    "rank": "#2",
                    "title": "Kiezen voor 'alle 8 KIA's tegelijk' om maar breed te lijken",
                    "risk": "Een aanvraag die beweert zowel Gezondheid, Veiligheid, Landbouw als Energie op te lossen komt ongeloofwaardig en ongefocust over op vakbeoordelaars.",
                    "recovery": "Selecteer één primaire hoofd-KIA als anker en noem hooguit één ondersteunende dwarsdoorsnijdende KIA (zoals Digitalisering of Sleuteltechnologieën)."
                },
                {
                    "rank": "#3",
                    "title": "Regionale KIA-prioriteiten van provincies zoals SNN, Oost of Stimulus negeren",
                    "risk": "Sommige provinciale regelingen leggen in hun uitvoeringsverordening extra nadruk op specifieke regionale KIA's (bijv. groene chemie in Noord of smart industry in Oost/Zuid).",
                    "recovery": "Raadpleeg elk voorjaar de regionale openstellingsregeling en stem het thema-ankering daar expliciet op af."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Missie & Technologiemapping", "detail": "Koppel de innovatie aan de juiste KIA 2024–2027 en controleer of een NTS-sleuteltechnologie (zoals AI, fotonica of bio-tech) de kern vormt."},
                {"step": "2. Topsector & TKI-check", "detail": "Identificeer de bijbehorende Topsector/TKI-roadmap zodat je begrippen en beleidsdoelen naadloos aansluiten."},
                {"step": "3. Regio-check op prioriteiten", "detail": "Vergelijk het onderwerp met de provinciale KIA-aandachtsgebieden van SNN, Overijssel, Gelderland, Stimulus of West."},
                {"step": "4. Impactparagraaf schrijven", "detail": "Formuleer een korte, feitelijke alinea met maatschappelijke KPI's (CO₂, grondstoffen, zorgdruk, productiviteit) passend bij de gekozen KIA."}
            ],
            "nlBestPractice": "Koppel digitale/IT-projecten bijna altijd op twee assen: de toegepaste domein-KIA (bijv. Energie, Landbouw of Gezondheid) voor de maatschappelijke impact, én de transversale KIA Digitalisering of Sleuteltechnologieën voor de diepe tech-onderbouwing.",
            "stackingLinks": [
                {"label": "Hoe de KIA-keuze en missies doorwerken in het MIT Haalbaarheidsplan", "relation": "Combineren", "targetModuleId": 102},
                {"label": "Van KIA-aansluiting naar dubbele impactpunten in MIT R&D-ranking", "relation": "Vervolgstap", "targetModuleId": 109},
                {"label": "AI-gerichte innovaties ook toetsen op speciale WBSO AI-kaders", "relation": "Alternatief", "targetModuleId": 53}
            ]
        },
        "scenes": [
            {
                "title": "1. Waarom Nederland werkt met Topsectoren & KIA's",
                "durationSec": 75,
                "citation": "Kennis- en Innovatieconvenant (KIC) 2024–2027",
                "spokenText": "De naam MIT staat letterlijk voor Mkb-innovatiestimulering Regio en Topsectoren. Dat tweede deel is geen vrijblijvende titel, maar een harde toegangseis. Al het MIT-geld is gekoppeld aan het missiegedreven innovatiebeleid van Nederland. Een ondernemer mag dus niet zomaar iets nieuws verzinnen dat alleen zijn eigen omzet verhoogt; het project moet aantoonbaar bijdragen aan ten minste één van de Kennis- en Innovatieagenda's, de zogeheten KIA's, of aan een sleuteltechnologie.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Beleidsarchitectuur achter de MIT-regeling",
                    "subheading": "Van traditionele Topsectoren naar Missiegedreven KIA's (2024–2027)",
                    "items": [
                        {"label": "Topsectoren", "value": "10 sectoren", "note": "O.a. HTSM, ICT, Energie, Agri&Food, LSH, Chemie, Water & Logistiek.", "tone": "primary"},
                        {"label": "Kennis- & Innovatieagenda's", "value": "KIA's 24–27", "note": "Leidende thematische agenda's voor missies en sleuteltechnologieën.", "tone": "success"},
                        {"label": "Nationale Technologiestrategie", "value": "10 NTS-techs", "note": "O.a. AI/Data, Fotonica, Quantum, Biotech, Semicon & Mechatronica.", "tone": "warning"}
                    ],
                    "callout": "Geen KIA- of missie-aansluiting = geen subsidiabel MIT-project, hoe commercieel briljant het idee ook is."
                }
            },
            {
                "title": "2. Het overzicht van de KIA's 2024–2027",
                "durationSec": 80,
                "citation": "NWO / RVO Kennis- en Innovatieagenda's 2024–2027",
                "spokenText": "Welke Kennis- en Innovatieagenda's onderscheiden we in de periode tot en met tweeduizend zevenentwintig? Er zijn thematische missie-KIA's zoals Klimaat en Energie, Circulaire Economie, Landbouw Water en Voedsel, Gezondheid en Zorg, en Veiligheid. Daarnaast bestaan er dwarsdoorsnijdende KIA's die in elke sector landen: Digitalisering, Sleuteltechnologieën en Maatschappelijk Verdienvermogen. Vooral de combinatie van een maatschappelijke KIA met Digitalisering of Sleuteltechnologieën werkt in de praktijk ijzersterk.",
                "slide": {
                    "type": "rules-list",
                    "heading": "De belangrijkste KIA's voor MIT-aanvragen",
                    "subheading": "Kies één hoofd-KIA plus eventueel een transversale tech-KIA",
                    "items": [
                        {"label": "Klimaat, Energie & Circulair", "value": "Energietransitie & CE", "note": "CO₂-reductie, elektrificatie, batterijen, hergebruik en biobased materialen.", "tone": "success"},
                        {"label": "Landbouw, Water & Voedsel", "value": "Agri & Water", "note": "Precisielandbouw, kringlooplandbouw, eiwittransitie en waterveiligheid.", "tone": "primary"},
                        {"label": "Gezondheid & Zorg / Veiligheid", "value": "LSH & Security", "note": "Medtech, preventie, e-health, cybersecurity en vitale infrastructuur.", "tone": "neutral"},
                        {"label": "Digitalisering & Sleuteltech", "value": "Transversaal", "note": "AI, data-architectuur, fotonica, robotica, nanotech en mechatronica.", "tone": "warning"}
                    ],
                    "callout": "Tip: verbind 'wat het doet' (domein-KIA) met 'hoe je het bouwt' (KIA Digitalisering / Sleuteltechnologieën)."
                }
            },
            {
                "title": "3. De rol van de Nationale Technologiestrategie (NTS)",
                "durationSec": 70,
                "citation": "Ministerie van EZK Nationale Technologiestrategie",
                "spokenText": "Naast de KIA's is sinds kort de Nationale Technologiestrategie, afgekort NTS, steeds bepalender. Nederland koos tien prioritaire sleuteltechnologieën waarin ons land strategisch voorop moet blijven lopen: onder andere halfgeleiders, optische systemen en geïntegreerde fotonica, quantumtechnologie, biomoleculaire technologie, industriële biotechnologie, proces- en energietechnologie, mechatronica en artificial intelligence. Sluit een haalbaarheidsproject op zo'n NTS-technologie aan, dan positioneer je de klant meteen aan de top van het rijksbeleid.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Nationale Technologiestrategie (NTS) in het MKB",
                    "subheading": "Waarom sleuteltechnologieën doorslaggevend zijn voor beoordelaars",
                    "items": [
                        {"label": "Digitale & Chip-tech", "value": "AI / Semicon / Quantum", "note": "Edge-AI, betrouwbare algoritmen, chipontwerp en cybersecurity.", "tone": "primary"},
                        {"label": "Fysieke High-Tech", "value": "Fotonica / Mechatronica", "note": "Optische sensoren, slimme robotica en hoogprecieze aandrijfsystemen.", "tone": "success"},
                        {"label": "Life & Materials", "value": "Biotech / Procestech", "note": "Alternatieve eiwitten, bio-katalyse, membraanscheiding en circulaire chemie.", "tone": "neutral"},
                        {"label": "Strategisch voordeel", "value": "Klaar voor MIT R&D", "note": "NTS-technologieën leveren in vervolgtenders vaak extra beoordelingspunten op.", "tone": "warning"}
                    ],
                    "callout": "Check of het project een NTS-sleuteltechnologie benut: dat geeft extra zwaarte aan het haalbaarheidsrapport."
                }
            },
            {
                "title": "4. Herpositioneren: van commercieel idee naar KIA-propositie",
                "durationSec": 75,
                "citation": "Adviespraktijk Thema-ankering MIT",
                "spokenText": "Veel innovatieve bedrijven verkopen zichzelf in een eerste subsidiegesprek tekort. Een logistiek IT-bedrijf zegt bijvoorbeeld: we bouwen nieuwe magazijnsoftware om minder fouten te maken. Klinkt als een gewone IT-verbetering. Maar vraag je door, dan blijkt het systeem retourstromen real-time te herleiden voor hergebruik van verpakkingsmateriaal. Opeens zit je midden in de KIA Circulaire Economie én de KIA Digitalisering! Zo herschrijf je nooit de waarheid, maar maak je de maatschappelijke innovatiewaarde zichtbaar.",
                "slide": {
                    "type": "case-math",
                    "heading": "Herpositionering: Dezelfde tech, 10× sterkere KIA-fit",
                    "subheading": "Hoe een adviseur de missiegedreven kern naar boven haalt",
                    "items": [
                        {"label": "Oorspronkelijke klantvraag", "value": "\"Magazijn-app\"", "note": "Klinkt als reguliere automatisering zonder publiek maatschappelijk doel.", "tone": "danger"},
                        {"label": "Doorvraag-inzicht", "value": "Retour & hergebruik", "note": "Nieuw AI-beslismodel herkent herbruikbare verpakkingen en voorkomt afval.", "tone": "primary"},
                        {"label": "Gekozen ankers", "value": "KIA CE + Digitalisering", "note": "Concreet gekoppeld aan 50% minder primaire grondstoffen in 2030.", "tone": "success"},
                        {"label": "Subsidie-uitkomst", "value": "€19.200 cash (40%)", "note": "Volledig ontvankelijke aanvraag binnen €48.000 haalbaarheidsbegroting.", "tone": "success"}
                    ],
                    "callout": "Vraag bij elke klant door op 'waarom heeft Nederland of het klimaat/de zorg/de industrie dit nodig?'"
                }
            },
            {
                "title": "5. Provinciale voorkeuren vs. landelijke KIA's",
                "durationSec": 70,
                "citation": "Provinciale Openstellingsregelingen MIT 2026",
                "spokenText": "Omdat MIT Haalbaarheid wordt uitgevoerd door de provincies en landsdelige loketten zoals SNN en Stimulus, moet je ook letten op regionale accenten. Elke provincie volgt de landelijke KIA-systematiek, maar legt in beleidsstukken soms eigen zwaartepunten — denk aan groene waterstof en agrifood in Noord-Nederland, maakindustrie en fotonica in Oost en Zuid, of maritiem en haven-energietransitie in Zuid-Holland. Check vóór indiening altijd of een regionale prioriteit extra aandacht vraagt.",
                "slide": {
                    "type": "signals",
                    "heading": "Regionale accenten naast de landelijke KIA's",
                    "subheading": "Sluit aan op het economisch profiel van het bevoegde loket",
                    "items": [
                        {"label": "Noord (SNN)", "value": "Chemie, Water, Agri", "note": "Sterke focus op circulaire chemie, watertechnologie en duurzame landbouw.", "tone": "primary"},
                        {"label": "Oost (OV / GLD)", "value": "Smart Industry & Food", "note": "Hightech maakindustrie, medtech, energie en food-innovatie.", "tone": "success"},
                        {"label": "Zuid (Stimulus)", "value": "HTSM, Fotonica, Bio", "note": "Brainport-maakindustrie, semicon, circulaire chemie en agrifood.", "tone": "warning"},
                        {"label": "West & Midden", "value": "Maritiem, AI, LSH", "note": "Haven/energie, Life Sciences & Health, quantum en digitale veiligheid.", "tone": "neutral"}
                    ],
                    "callout": "Gebruik nooit een standaard-KIA-kopie; leg altijd de brug tussen landelijke KIA en het regionale ecosysteem."
                }
            },
            {
                "title": "6. Checklist voor waterdichte thema-verankering",
                "durationSec": 70,
                "citation": "RVO & Provinciale Formuliervereisten 2026",
                "spokenText": "Tot slot de praktische checklist voor je aanvraagformulier. Kies één hoofd-KIA die het hart van het project raakt, en voeg alleen een tweede KIA toe als er daadwerkelijk een sleuteltechnologie in zit. Benoem concreet welke missie of programmalijn uit de KIA tweeduizend vierentwintig tot tweeduizend zevenentwintig je adresseert. Onderbouw ten slotte met één of twee cijfermatige indicatoren wat de verwachte bijdrage is, zoals procenten energiebesparing, materiaalreductie of diagnostische snelheidswinst.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Checklist Thema-verankering in het Projectplan",
                    "subheading": "Vier eisen voor een overtuigende KIA-paragraaf",
                    "items": [
                        {"label": "1. Eén hoofd-KIA", "value": "Scherpe focus", "note": "Kies de primaire KIA i.p.v. alle acht vinkjes aan te zetten.", "tone": "primary"},
                        {"label": "2. Specifieke missie", "value": "Naam & nummer", "note": "Verwijs naar de concrete missie of programmalijn binnen die KIA.", "tone": "success"},
                        {"label": "3. Tech-laag (NTS)", "value": "Sleuteltechnologie", "note": "Benoem de onderliggende sleuteltechnologie (bijv. AI, fotonica, biotech).", "tone": "neutral"},
                        {"label": "4. Meetbare impact", "value": "Kwantitatief doel", "note": "Onderbouw met concrete KPI's (kWh, kg afval, uren zorgbesparing).", "tone": "warning"}
                    ],
                    "callout": "Een scherpe KIA-koppeling kost twintig minuten onderzoek en voorkomt directe onontvankelijkheid."
                }
            }
        ],
        "quiz": [
            {
                "question": "Waarom is aansluiting bij een Topsector of Kennis- en Innovatieagenda (KIA) verplicht bij MIT Haalbaarheid?",
                "options": [
                    "Alleen voor extra bonuspunten bij de notariële loting",
                    "Het is een formele toelatingseis: zonder aantoonbare aansluiting op een KIA-missie of sleuteltechnologie is het project niet subsidiabel",
                    "Alleen als de projectbegroting hoger is dan €100.000",
                    "Uitsluitend wanneer een universiteit partner is in het project"
                ],
                "correct": 1,
                "explanation": "De MIT-regeling is gebaseerd op het missiegedreven innovatiebeleid. Aansluiting op minimaal één KIA (missie of sleuteltechnologie) is een harde toelatingseis.",
                "citation": "RNES § 3.4 art. 3.4.3"
            },
            {
                "question": "Hoe kun je als adviseur het best een digitaal/AI-project in bijvoorbeeld de zorg of logistiek aan de KIA's koppelen?",
                "options": [
                    "Alle acht KIA's tegelijk aanvinken om het risico te spreiden",
                    "De domein-KIA (bijv. Gezondheid & Zorg of Circulaire Economie) verbinden met de dwarsdoorsnijdende KIA Digitalisering / Sleuteltechnologieën",
                    "Alleen 'algemene softwareontwikkeling' vermelden zonder maatschappelijke missie",
                    "Een eigen regionale KIA bedenken in de inleiding"
                ],
                "correct": 1,
                "explanation": "De combinatie van één primaire domein-KIA (maatschappelijke toepassing) en een transversale KIA (Digitalisering of Sleuteltechnologieën) maakt zowel de tech-innovatie als de maatschappelijke waarde overtuigend.",
                "citation": "KIC 2024–2027 & RVO KIA-overzicht"
            },
            {
                "question": "Wat is de Nationale Technologiestrategie (NTS) in relatie tot MIT?",
                "options": [
                    "Een lijst van tien prioritaire sleuteltechnologieën (zoals AI, fotonica, quantum en biotech) die strategisch worden gestimuleerd",
                    "Een fiscaal afschrijvingspercentage voor zonnepanelen",
                    "De naam van het portaal van de Provincie Noord-Holland",
                    "Een verplichte lening voor startups jonger dan twee jaar"
                ],
                "correct": 0,
                "explanation": "De NTS benoemt 10 prioritaire sleuteltechnologieën (o.a. AI, fotonica, semicon, quantum, mechatronica, biotech) die richting geven aan zowel MIT Haalbaarheid als prioritaire bonuspunten in MIT R&D.",
                "citation": "EZK Nationale Technologiestrategie"
            },
            {
                "question": "Welke fout maken aanvragers vaak bij het invullen van het KIA-onderdeel in het aanvraagformulier?",
                "options": [
                    "Slechts één primaire KIA kiezen",
                    "Alleen het vinkje aankruisen zonder in de projectbeschrijving concreet uit te leggen welke missie en meetbare impact het project levert",
                    "Kwantitatieve doelen voor CO₂- of grondstofreductie opnemen",
                    "De link leggen naar een TKI-roadmap"
                ],
                "correct": 1,
                "explanation": "Beoordelaars toetsen of de gekozen KIA inhoudelijk klopt met de onderzoeksactiviteiten. Een los vinkje zonder missie-onderbouwing in de tekst leidt tot risico op afwijzing.",
                "citation": "Provinciale Beoordelingspraktijk MIT"
            },
            {
                "question": "Een klant ontwikkelt een nieuw biobased composiet dat zwaar plastic in bouwpanelen vervangt. Welke KIA is hier het sterkste primaire anker?",
                "options": [
                    "KIA Veiligheid",
                    "KIA Circulaire Economie (evt. i.c.m. Sleuteltechnologieën / procestechnologie)",
                    "KIA Gezondheid & Zorg",
                    "Geen enkele KIA omdat het om bouwmaterialen gaat"
                ],
                "correct": 1,
                "explanation": "Vervanging van primaire fossiele kunststoffen door biobased, herbruikbare materialen sluit rechtstreeks aan op de doelen van KIA Circulaire Economie (50% minder primaire grondstoffen in 2030).",
                "citation": "KIA Circulaire Economie 2024–2027"
            },
            {
                "question": "Waarom moet je bij MIT Haalbaarheid ook rekening houden met de economische speerpunten van de eigen provincie?",
                "options": [
                    "Omdat de provincie de aanvraag uitvoert en uitvoeringsverordeningen regionale KIA-prioriteiten kunnen benadrukken",
                    "Omdat RVO alle Haalbaarheidsprojecten in Noord- en Zuid-Nederland zelf beoordeelt",
                    "Omdat een provincie alleen agrarische bedrijven mag subsidiëren",
                    "Omdat de nationale KIA's niet gelden voor bedrijven buiten de Randstad"
                ],
                "correct": 0,
                "explanation": "MIT Haalbaarheid wordt gedecentraliseerd uitgevoerd via provinciale en landsdelige loketten; elke uitvoeringsverordening kan aanvullende accenten leggen op regionale prioriteiten en KIA's.",
                "citation": "Decentrale Uitvoeringsverordeningen MIT 2026"
            }
        ],
        "onePager": [
            {"title": "Harde Toegangseis", "body": "Elke MIT-aanvraag moet aantoonbaar aansluiten bij minimaal één KIA-missie of sleuteltechnologie."},
            {"title": "De 8 KIA's (2024–2027)", "body": "Energie/Klimaat, Circulaire Economie, Landbouw/Water/Voedsel, Gezondheid/Zorg, Veiligheid, Digitalisering, Sleuteltechnologieën & Verdienvermogen."},
            {"title": "NTS-Sleuteltechnologieën", "body": "10 strategische techs waaronder AI/Data, Fotonica, Semicon, Quantum, Mechatronica, Biotech en Procestech."},
            {"title": "Dubbel Anker (Tech + Domein)", "body": "Combineer een maatschappelijke domein-KIA (wat het oplost) met Digitalisering of Sleuteltechnologieën (hoe het werkt)."},
            {"title": "Focus i.p.v. Hagelschot", "body": "Kies één hoofd-KIA en hooguit één ondersteunende KIA; alle acht aanvinken verzwakt de geloofwaardigheid."},
            {"title": "Missie-vertaling", "body": "Vraag bij elke commerciële innovatie door naar publieke winst: grondstofreductie, zorgdruk, veiligheid of CO₂."},
            {"title": "Regionale Aansluiting", "body": "Check de verordening van SNN, Overijssel, Gelderland, Stimulus of West op regionale KIA-voorkeuren."},
            {"title": "Doorwerking naar R&D", "body": "Een sterke KIA- en NTS-koppeling legt nu al de basis voor dubbele impactpunten bij latere MIT R&D-tenders."}
        ]
    },
    {
        "id": 98,
        "code": "Module 98",
        "scheme": "MIT Haalbaarheid",
        "track": "MIT Haalbaarheid: Verkenning & Dag-1 Race",
        "level": "Basis",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde / Loting (VOORAF)",
        "title": "De April Dag-1 Race & Loting: Voorbereiding in Feb/Mrt bij Provinciale Loketten",
        "durationSec": 435,
        "durationLabel": "7:15",
        "estManualReadMin": 50,
        "teams": ["Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "MIT-Haalbaarheid-2026-RVO-Provincies.pdf & Openstellingsberichten Provincies 2026 (7 april 2026)",
        "legalBasis": "Algemene wet bestuursrecht (Awb) art. 4:25 lid 2 & Provinciale Subsidieverordeningen (notariële dag-1 loting bij overschrijding subsidieplafond)",
        "context": {
            "policyWhy": "MIT Haalbaarheid wordt niet verdeeld als inhoudelijke kwaliteitstender, maar op volgorde van binnenkomst ('wie het eerst komt, wie het eerst maalt') met een notariële loting voor alle volledige aanvragen van de openingsdag. Omdat het beperkte regionale budget razendsnel populair is, raakt de pot in de meeste regio's al op dag één (vaak 7 april) meerdere keren overtekend.",
            "clientSignals": [
                "\"Het is pas februari, kom eind maart maar terug als het loket bijna open gaat\" → GEVAARLIJK! Dan mis je de voorbereidingswindow en haal je eHerkenning of de MKB-toets niet op tijd.",
                "\"Wij zitten precies om 09:00:02 klaar achter de computer, dus we zijn zeker sneller dan de rest!\" → Misvatting: alle volledige aanvragen van openingsdag 1 (tot sluiting dag 1) gaan samen in de notariële loting.",
                "\"We dienen vandaag vast een half concept in zonder MKB-verklaring en sturen de bijlagen later na\" → Dodelijk! Onvolledige aanvragen tellen pas vanaf de dag van completering (= ná dag 1).",
                "\"Als we zijn uitgeloot in april, mogen we het dan volgend jaar nog eens proberen?\" → Ja, mits het project nog niet gestart is en de verplichtingen nog niet zijn aangegaan!",
                "\"Mijn eHerkenning van de Belastingdienst werkt niet in het portaal van de provincie\" → Juist: check al in februari het vereiste eHerkenningsniveau (vaak EH2+ of EH3) en ketenmachtiging!",
                "\"Waarom hoorden we dat Flevoland of een andere provincie op een andere dag of uur opende?\" → Elke regio stelt zijn eigen openingsdatum (in 2026 veelal 7 april, Flevoland 8 april) en plafond vast."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Volledige Dag-1 Loting (Winnaar)",
                    "title": "Drentse machinebouwer met concept klaar op 20 maart voor SNN-opening 7 april",
                    "sector": "Industrie (32 fte)",
                    "investment": "€50.000 haalbaarheidsproject (advies + testopstelling), volledig klaargezet in SNN-portaal in maart",
                    "calculation": "Op 7 april tussen 09:00 en 17:00 komen bij SNN aanvragen voor >2,5× het budget binnen → notariële loting; dankzij 100% volledige bijlagen loot de aanvrager gunstig en ontvangt €20.000.",
                    "outcome": "Door strakke maart-voorbereiding zat alle bewijslast meteen in de dag-1 trekking."
                },
                {
                    "label": "Casus B — Uitgesteld ijkmoment door ontbrekend document",
                    "title": "Utrechtse AI-startup stuurt ongetekende de-minimisverklaring in op 7 april",
                    "sector": "IT (9 fte)",
                    "investment": "€42.000 haalbaarheidsproject; aanvraag ingediend op 7 april om 09:04 uur, herstelverzoek ingevuld op 14 april",
                    "calculation": "Jurisprudentie/regeling stelt als ontvangstdatum de dag waarop de aanvraag *volledig* is (14 april). Op 7 april was het Utrechtse budget (~€2,59 mln) al overtekend → afwijzing wegens plafond.",
                    "outcome": "€16.800 subsidie misgelopen puur door één niet-ondertekende bijlage op openingsdag."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Onvolledige aanvraag indienen op dag 1 en rekenen op hersteltermijn",
                    "risk": "Bij een plafondregeling met loting schuift een formeel onvolledige aanvraag naar de datum van herstel; tegen die tijd is het plafond al uitgeput.",
                    "recovery": "Draai 7 dagen vóór de opening een volledige vierogen-controle op alle verplichte bijlagen (MKB-verklaring, de-minimis/AGVV, begroting, handtekeningen)."
                },
                {
                    "rank": "#2",
                    "title": "eHerkenning- of ketenmachtiging-problemen op de ochtend van opening",
                    "risk": "Het aanvragen of upgraden van eHerkenning (niveau 2+ of 3) of het activeren van een intermediaire ketenmachtiging duurt 3 tot 10 werkdagen.",
                    "recovery": "Test de portal-login met de klant én als gemachtigde adviseur uiterlijk eind februari."
                },
                {
                    "rank": "#3",
                    "title": "Project al starten tijdens het wachten op de lotingsuitslag",
                    "risk": "Als een uitgelote ondernemer al tijdens de bezinnings- of wachtperiode is gestart, mag hij volgend jaar niet opnieuw indienen.",
                    "recovery": "Wacht altijd met bindende opdrachten tot na indiening — en bouw een plan-B (zoals WBSO of eigen financiering) voor het geval de loting ongunstig uitvalt."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Regiokalender & Portalcheck (feb)", "detail": "Noteer de officiële publicatiedatum in Staatscourant/provinciaal blad (feb/mrt), budgetplafond en test eHerkenning."},
                {"step": "2. Dossierproductie (mrt)", "detail": "Rond uiterlijk half maart het projectplan, begroting, MKB-toets en de-minimisverklaring af en laad concepten in het portaal."},
                {"step": "3. Vierogen-audit (T-7 dagen)", "detail": "Controleer handtekeningen, KvK-bevoegdheid van de tekenaar en bestandsformaten zodat geen herstelverzoek kan ontstaan."},
                {"step": "4. Dag-1 indiening & Plan-B (apr)", "detail": "Dien op openingsdag 1 in (tussen 09:00 en sluiting dag 1 voor notariële loting) en bewaak de startblokkade tot de uitslag."}
            ],
            "nlBestPractice": "Stuur in januari al een 'MIT Voorjaarsalert' naar alle innovatieve mkb-klanten en plan alle intakes vóór 1 maart. In de praktijk win je de april-race in februari en maart — niet op 7 april zelf.",
            "stackingLinks": [
                {"label": "Welk provinciaal loket is bevoegd in jouw regio?", "relation": "Combineren", "targetModuleId": 99},
                {"label": "MKB-toets, 2-jarenregel en de-minimis vooraf foutloos checken", "relation": "Combineren", "targetModuleId": 100},
                {"label": "Uitgeloot in april? Schakel direct door naar WBSO Basis", "relation": "Alternatief", "targetModuleId": 49}
            ]
        },
        "scenes": [
            {
                "title": "1. Waarom MIT Haalbaarheid een Dag-1 Race is",
                "durationSec": 75,
                "citation": "Provinciale Openstellingen MIT 2026 (7 april)",
                "spokenText": "Waar MIT R&D later in het jaar een kwalitatieve tender is, werkt MIT Haalbaarheid compleet anders: op volgorde van binnenkomst. En omdat de drempel laagdrempelig is en er tot twintigduizend euro cash klaarligt, stromen de portals op de openingsdag in april volledig vol. In tweeduizend zesentwintig openden vrijwel alle regio's op zeven april om negen uur 's ochtends, en in zes van de acht regio's was het volledige jaarbudget al op diezelfde eerste dag ruim overtekend.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Dynamiek van de April-openstelling (2026)",
                    "subheading": "Geen kwaliteitstender, maar verdeling op binnenkomst & dag-1 loting",
                    "items": [
                        {"label": "Typische opening", "value": "Begin april (09:00)", "note": "In 2026: 7 april in vrijwel alle regio's (Flevoland 8 april).", "tone": "primary"},
                        {"label": "Dag-1 overtekening", "value": "6 van 8 regio's", "note": "Noord, Oost, Zuid, Utrecht & Zuid-Holland direct op dag 1 vol.", "tone": "danger"},
                        {"label": "Verdeelmechanisme", "value": "Notariële loting", "note": "Alle volledige aanvragen op dag 1 krijgen gelijke kansen.", "tone": "warning"}
                    ],
                    "callout": "Wie in mei pas begint na te denken over MIT Haalbaarheid, is in de meeste provincies bijna een jaar te laat."
                }
            },
            {
                "title": "2. Hoe notariële dag-1 loting precies werkt",
                "durationSec": 70,
                "citation": "Awb art. 4:25 & Provinciale Subsidieregels",
                "spokenText": "Een veelgehoord misverstand bij ondernemers is dat ze om precies negen uur en één seconde moeten klikken om te winnen. Gelukkig hoeft die digitale klikrace niet tot op de milliseconde: alle volledige aanvragen die op de eerste openingsdag binnenkomen — meestal tussen negen uur 's ochtends en het dagsluitingsuur of middernacht per verordening — worden als gelijktijdig ontvangen beschouwd. Onder toezicht van een notaris wordt vervolgens de behandelingsvolgorde geloot.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Spelregels van de notariële Dag-1 loting",
                    "subheading": "Gelijke lotingskansen mits de aanvraag 100% volledig is",
                    "items": [
                        {"label": "Gelijktijdigheid", "value": "Hele openingsdag", "note": "Indienen om 09:05 of 15:30 op dag 1 weegt in de loting even zwaar.", "tone": "primary"},
                        {"label": "Notaris toezicht", "value": "Objectieve volgorde", "note": "Een onafhankelijke notaris trekt de ranglijst van alle dag-1 dossiers.", "tone": "neutral"},
                        {"label": "Harde voorwaarde", "value": "Volledigheidseis", "note": "Alleen compleet ingediende aanvragen behouden hun dag-1 datum!", "tone": "danger"},
                        {"label": "Restbudget uitzondering", "value": "Regio afhankelijk", "note": "Enkele regio's zonder dag-1 overtekening blijven open tot budget op is.", "tone": "success"}
                    ],
                    "callout": "Snel klikken helpt niets als één bijlage ontbreekt: kwaliteit en volledigheid vóór 09:00 uur beslissen je lotnummer."
                }
            },
            {
                "title": "3. De dodelijke valkuil van de onvolledige aanvraag",
                "durationSec": 75,
                "citation": "Jurisprudentie Volledigheidsbeginsel Subsidieverdeling",
                "spokenText": "Wat gaat er het vaakst mis bij de dag-1 loting? De datum van ontvangst is juridisch namelijk de dag waarop de aanvraag volledig is, inclusief alle verplichte bijlagen en rechtsgeldige handtekeningen. Stuur je op zeven april een aanvraag in waar de de-minimisverklaring ontbreekt of door iemand zonder KvK-tekenbevoegdheid is ondertekend, dan krijg je een hersteltermijn. Zodra je het ontbrekende stuk een week later nastuurt, geldt die latere dag als ontvangstdatum — ver achter de dag-1 loting!",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Waarom 'even snel indienen en later aanvullen' fataal is",
                    "subheading": "Verschuiving van de ontvangstdatum betekent direct afwijzing",
                    "items": [
                        {"label": "#1 Ontbrekende verklaring", "value": "Datum schuift op", "note": "Herstel op 14 april betekent achteraan aansluiten na alle dag-1 dossiers.", "tone": "danger"},
                        {"label": "#2 Onbevoegde tekenaar", "value": "Niet rechtsgeldig", "note": "Check altijd het KvK-uittreksel op zelfstandige vs. gezamenlijke tekenbevoegdheid.", "tone": "warning"},
                        {"label": "#3 eHerkenning niet actief", "value": "Login blokkade", "note": "Ketenmachtiging of EH2+/EH3 te laat aanvragen blokkeert de verzending.", "tone": "danger"}
                    ],
                    "callout": "Voer op 1 april een formele nul-fouten-audit uit: één missend vinkje of verkeerde handtekening kost €20.000."
                }
            },
            {
                "title": "4. De ideale jaarkalender: Januari t/m April",
                "durationSec": 75,
                "citation": "Subvention Academy Jaarplanning MIT",
                "spokenText": "Hoe organiseert een goed subsidiekantoor de MIT-campagne? Al in januari waarschuw je mkb-klanten met innovatieplannen en maak je een shortlist. In februari controleer je het eHerkenningsniveau, de MKB-verklaring en eventuele regionale budgetpublicaties — die verschijnen meestal tussen half februari en eind maart in de Staatscourant en provinciale bladen. In maart schrijf je het volledige plan en vul je alle webformulieren als concept in, zodat ze op openingsdag slechts verzonden hoeven te worden.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "De winnende Feb/Mrt-tijdlijn vóór April-opening",
                    "subheading": "Spreid de werkdruk en voorkom paniek rond 7 april",
                    "items": [
                        {"label": "Januari", "value": "Klantscan & Intake", "note": "Innovatieve mkb-klanten signaleren en vooraf waarschuwen niet te starten.", "tone": "neutral"},
                        {"label": "Februari", "value": "Toegang & MKB-toets", "note": "eHerkenning (EH2+/EH3), ketenmachtiging en bedrijfsrelaties checken.", "tone": "primary"},
                        {"label": "Maart", "value": "Plan & Concept vullen", "note": "Projectplan, 65/35-begroting, offertes en bijlagen compleet uploaden.", "tone": "warning"},
                        {"label": "Dag-1 April", "value": "Verzenden & Bevestigen", "note": "Definitief indienen en ontvangstbevestiging archiveren.", "tone": "success"}
                    ],
                    "callout": "Zet al je MIT-concepten uiterlijk 31 maart als 'klaar voor verzending' in de regionale portals."
                }
            },
            {
                "title": "5. Wat als een klant wordt uitgeloot?",
                "durationSec": 70,
                "citation": "MIT Afhandeling & Alternatieve Routes",
                "spokenText": "Omdat in regio's als Noord-Nederland, Utrecht of Zuid-Nederland soms wel twee tot drie keer zoveel geld wordt aangevraagd als er beschikbaar is, valt een deel van de goede aanvragen helaas buiten de loting. Bereid je klant daar mentaal vooraf op voor! Er zijn dan drie slimme vervolgopties: direct opschakelen naar de WBSO voor de eigen technische uren, een partner zoeken voor de MIT R&D-tender in juni, of wachten met starten tot volgend jaar.",
                "slide": {
                    "type": "signals",
                    "heading": "Plan-B bij een ongunstige lotingsuitslag",
                    "subheading": "Laat een uitgelote klant nooit met lege handen naar huis gaan",
                    "items": [
                        {"label": "Route 1: WBSO activeren", "value": "36% / 50% S&O-afdracht", "note": "Voor technische ontwikkeluren kun je het hele jaar door maandelijks aanvragen.", "tone": "success"},
                        {"label": "Route 2: Opschalen naar R&D", "value": "Tender 9 jun – 15 sep", "note": "Vind een mkb-partner en dien direct doorontwikkeling in zonder loting.", "tone": "primary"},
                        {"label": "Route 3: Wachten tot 2027", "value": "Startblokkade behouden", "note": "Niet starten = volgend jaar hetzelfde sterke plan opnieuw indienen.", "tone": "neutral"}
                    ],
                    "callout": "Leg het startverbod goed uit: is het project ná april toch al begonnen, dan is hetzelfde plan volgend jaar uitgesloten."
                }
            },
            {
                "title": "6. Casusvergelijking: Voorbereid vs. Last-Minute",
                "durationSec": 75,
                "citation": "Praktijkevaluatie Regionale Loketten 2026",
                "spokenText": "Vergelijk twee echte situaties uit het voorjaar van tweeduizend zesentwintig. De Drentse machinebouwer had al op twintig maart alle stukken compleet in het SNN-portaal klaarstaan, doorstond de dag-1 loting met een geldig dossier en ontving twintigduizend euro. De Utrechtse AI-startup daarentegen verstuurde gehaast op zeven april een ongetekende de-minimisverklaring. De hersteldatum op veertien april lag achter het dag-1 plafond — en de volledige zestienachthonderd euro subsidie ging in rook op.",
                "slide": {
                    "type": "case-math",
                    "heading": "Dag-1 Praktijkvergelijking: Voorbereiding beslist €20k",
                    "subheading": "Twee vergelijkbare mkb-aanvragen, één fataal vormverzuim",
                    "items": [
                        {"label": "Machinebouwer (SNN)", "value": "Volledig op 20 mrt", "note": "Alle bijlagen vooraf gecontroleerd; geloot op dag 1 (7 april) → €20.000 toegekend.", "tone": "success"},
                        {"label": "AI-startup (Utrecht)", "value": "Herstel op 14 apr", "note": "Ongetekende verklaring op 7 april; nieuwe ontvangstdatum valt buiten budget → €0.", "tone": "danger"},
                        {"label": "Netto waarde check", "value": "€20.000 verschil", "note": "Een vierogencheck van 30 minuten vooraf voorkomt 100% uitval.", "tone": "primary"}
                    ],
                    "callout": "Loting kun je niet sturen, maar een foutloze dag-1 inzending dwing je zelf af in februari en maart."
                }
            }
        ],
        "quiz": [
            {
                "question": "Hoe wordt het budget bij MIT Haalbaarheid verdeeld wanneer op de openingsdag in april meer aanvragen binnenkomen dan het subsidieplafond toelaat?",
                "options": [
                    "Op basis van de hoogste technologische score van een beoordelingscommissie",
                    "Via een loting onder toezicht van een notaris over alle volledige aanvragen van openingsdag 1",
                    "Uitsluitend op exacte milliseconde van binnenkomst om 09:00:00",
                    "Alle aanvragers krijgen pro rata een kleiner percentage van de kosten"
                ],
                "correct": 1,
                "explanation": "Alle volledige aanvragen die op de eerste openingsdag zijn ontvangen worden als gelijktijdig binnengekomen beschouwd; een notaris bepaalt via loting de volgorde van behandeling.",
                "citation": "Awb art. 4:25 & Provinciale Subsidieregels MIT"
            },
            {
                "question": "Wat gebeurt er juridisch als een aanvraag op 7 april wordt ingediend maar één verplichte handtekening op de MKB- of de-minimisverklaring ontbreekt?",
                "options": [
                    "De aanvraag houdt gewoon zijn dag-1 datum als je binnen twee weken herstelt",
                    "De ontvangstdatum verschuift naar de dag waarop het ontbrekende stuk is aangevuld, waardoor je buiten de dag-1 loting valt",
                    "Het loket vult de handtekening zelf aan op basis van het KvK-register",
                    "Je krijgt alsnog 50% van de subsidie als voorschot"
                ],
                "correct": 1,
                "explanation": "Bij plafondregelingen geldt de datum waarop de aanvraag volledig is als ontvangstdatum. Bij dag-1 overtekening betekent later herstellen dus feitelijk dat het budget al op is.",
                "citation": "Awb & Provinciale Lotingregels"
            },
            {
                "question": "Wanneer moet je als subsidieadviseur uiterlijk starten met het voorbereiden van MIT Haalbaarheid?",
                "options": [
                    "Begin mei, nadat de rust is teruggekeerd",
                    "In februari/maart, zodat het dossier eind maart volledig klaarstaat voor de april-openstelling",
                    "Op de middag van de openingsdag zelf",
                    "Pas nadat het project volledig is afgerond"
                ],
                "correct": 1,
                "explanation": "Omdat 6 van de 8 regio's al op dag 1 in april overtekend raken en eHerkenning of bijlagen tijd kosten, moet de voorbereiding in februari en maart plaatsvinden.",
                "citation": "Subvention Academy Adviespraktijk"
            },
            {
                "question": "Welke technische toegangsvoorwaarde moet je al in februari met de klant testen?",
                "options": [
                    "Alleen een persoonlijk DigiD van de boekhouder",
                    "eHerkenning op het vereiste betrouwbaarheidsniveau (vaak EH2+ of EH3) en eventuele ketenmachtiging",
                    "Een zakelijke creditcard voor de legeskosten",
                    "Een internationale EORI-registratie bij de Douane"
                ],
                "correct": 1,
                "explanation": "Provinciale en RVO-loketten vereisen eHerkenning (niveau 2+ of 3) en bij tussenpersonen een geregistreerde ketenmachtiging; aanvraag daarvan duurt al snel 3–10 werkdagen.",
                "citation": "Provinciale Portaalvereisten MIT"
            },
            {
                "question": "Is het zinvol om op 7 april om 09:00:01 te klikken met een nog half afgemaakt projectplan, om later het definitieve plan toe te voegen?",
                "options": [
                    "Ja, de tijdstempel om 09:00:01 is altijd leidend",
                    "Nee, een onvolledig of onafgewerkt plan schuift door naar de hersteldatum of wordt inhoudelijk afgewezen",
                    "Ja, mits de begroting alvast op €50.000 staat",
                    "Alleen in de provincie Gelderland is dat toegestaan"
                ],
                "correct": 1,
                "explanation": "Snelheid binnen dag 1 heeft geen voordeel zolang de aanvraag vóór de dag-1 sluitingstijd maar 100% compleet en kwalitatief afgerond wordt ingediend.",
                "citation": "Regeling MIT Haalbaarheid Dag-1 Loting"
            },
            {
                "question": "Wat is een goed advies als een klant helaas wordt uitgeloot in april, maar het onderzoek nog niet gestart is?",
                "options": [
                    "Direct alle onderzoeksfacturen terugdateren naar januari",
                    "Kijken naar WBSO voor technische uren, opschalen naar MIT R&D (juni–sep) of wachten op de volgende MIT-ronde",
                    "Dezelfde aanvraag de volgende dag opnieuw indienen bij een andere provincie waar het bedrijf niet gevestigd is",
                    "Toch starten en alsnog met terugwerkende kracht MIT Haalbaarheid claimen"
                ],
                "correct": 1,
                "explanation": "Een uitgelote aanvrager kan doorschakelen naar WBSO (maandelijkse aanvraag voor S&O-uren), een partner zoeken voor MIT R&D, of wachten zonder te starten voor het volgende jaar.",
                "citation": "MIT Haalbaarheid & Alternatieven"
            }
        ],
        "onePager": [
            {"title": "April-Openstelling", "body": "Vrijwel alle loketten openen begin april (in 2026: 7 april om 09:00, Flevoland 8 april)."},
            {"title": "Dag-1 Overtekening", "body": "Budget in de meeste regio's (6 van 8 in 2026) is al op de allereerste openingsdag volledig overtekend."},
            {"title": "Notariële Loting", "body": "Alle volledige aanvragen van openingsdag 1 worden als gelijktijdig gezien; een notaris loot de volgorde."},
            {"title": "Volledigheidsvalkuil", "body": "Ontbreekt een bijlage of handtekening? Dan geldt de latere hersteldatum en val je buiten het budget."},
            {"title": "Feb/Mrt Voorbereiding", "body": "Jan: intake & startverbod. Feb: eHerkenning (EH2+/3) & MKB-toets. Mrt: plan, begroting & upload klaarzetten."},
            {"title": "KvK-Bevoegdheid", "body": "Laat alle verklaringen uitsluitend tekenen door een volgens het KvK-uittreksel zelfstandig/gezamenlijk bevoegde."},
            {"title": "Startverbod Bewaken", "body": "Niet starten of tekenen vóór indiening. Uitgeloot? Dan blijft uitstel tot volgend jaar mogelijk."},
            {"title": "Plan-B Opties", "body": "Bij uitloten direct schakelen naar WBSO (eigen S&O-uren) of partner zoeken voor MIT R&D (juni–september)."}
        ]
    },
])

MODULES.extend([
    {
        "id": 99,
        "code": "Module 99",
        "scheme": "MIT Haalbaarheid",
        "track": "MIT Haalbaarheid: Verkenning & Dag-1 Race",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde / Loting (VOORAF)",
        "title": "Provinciaal Loket (Noord, Oost, Zuid, West) vs. Landelijk RVO-Loket",
        "durationSec": 430,
        "durationLabel": "7:10",
        "estManualReadMin": 55,
        "teams": ["Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Loketwijzer MIT 2026, SNN, Stimulus, Provincie Utrecht/Zuid-Holland/Noord-Holland/Overijssel/Gelderland/Flevoland",
        "legalBasis": "Bestuursakkoord Samenwerkingsagenda Rijk–Provincies (decentralisatie MIT) & Provinciale Subsidieverordeningen (SNN, MIT Zuid, OV, GLD, NH, ZH, UT, FL)",
        "context": {
            "policyWhy": "Nederland voert de MIT-regeling decentraal uit zodat regionale innovatie-ecosystemen (zoals Brainport, Foodvalley, Watercampus en Havencluster) direct aansluiten bij het lokale mkb. Waar het Rijk voor MIT R&D nog een landelijk vangnetloket beheert voor bovenregionale consortia, verloopt MIT Haalbaarheid sinds 2025 volledig via de provinciale en landsdelige loketten.",
            "clientSignals": [
                "\"Onze holding staat statutair ingeschreven in Amsterdam, maar de fabriek en R&D-afdeling zitten in Eindhoven. Welk loket moeten we hebben?\" → Check de uitvoeringslocatie! Stimulus (MIT Zuid) kijkt naar waar het project en de mkb-activiteiten feitelijk plaatsvinden.",
                "\"We kunnen toch gewoon voor MIT Haalbaarheid bij RVO.nl in Den Haag indienen?\" → Niet meer! RVO heeft de uitvoering van MIT Haalbaarheid volledig overgedragen aan de 8 regionale/provinciale loketten.",
                "\"Zit er één loket voor heel West-Nederland net zoals SNN in het Noorden?\" → Nee! Noord heeft SNN en Zuid heeft Stimulus, maar in West/Midden hebben Noord-Holland, Zuid-Holland, Utrecht en Flevoland elk een eigen provinciaal loket.",
                "\"In Overijssel en Gelderland hoorde ik over een vast bedrag van €20.000 of afwijkende regels, klopt dat?\" → Ja! Check altijd de regionale verordening per loket: tarieven, percentages (35%/40% of vast bedrag) en maximale projectduur kunnen per regio nuanceverschillen kennen.",
                "\"Ons bedrijf heeft twee vestigingen: één in Rotterdam en één in Zwolle. Mogen we bij allebei aanvragen?\" → Nee, nooit voor dezelfde entiteit/project tweemaal aanvragen; de feitelijke projectlocatie bepaalt één bevoegd loket.",
                "\"Waarom moeten we de Loketwijzer van RVO invullen als we toch naar de provincie gaan?\" → De Loketwijzer voorkomt onontvankelijkheid door verkeerde indiening tussen provincies en vangt voor MIT R&D de bovenregionale verdeling af."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Holding in West vs. Uitvoering in Zuid",
                    "title": "Vestigingsplaatsanalyse voor hightech maakbedrijf met holding in Amsterdam",
                    "sector": "Industrie (48 fte)",
                    "investment": "€50.000 haalbaarheidsproject (onderzoek door R&D-team op de productielocatie in Helmond)",
                    "calculation": "Statutaire zetel = Noord-Holland, maar nevenvestiging & 100% R&D-uitvoering = Noord-Brabant → Stimulus Programmamanagement (MIT Zuid) is bevoegd loket (€20.000 subsidie).",
                    "outcome": "Voorkomt niet-ontvankelijkheid bij Provincie Noord-Holland wegens ontbreken regionale projectuitvoering."
                },
                {
                    "label": "Casus B — Meerdere vestigingen en juiste portalstrategie",
                    "title": "Agri-IT scale-up kiest correcte regio uit de acht Nederlandse MIT-loketten",
                    "sector": "IT / Agrarisch (22 fte)",
                    "investment": "€46.000 haalbaarheidsstudie bij R&D-vestiging in Leeuwarden (hoofdkantoor Utrecht verwerkt alleen administratie)",
                    "calculation": "Door KvK-vestigingsnummer in Leeuwarden en fysieke loonkosten daar te onderbouwen, verloopt aanvraag via SNN (Noord-Nederland) voor 40% (€18.400) i.p.v. foutief bij Utrecht.",
                    "outcome": "Heldere documentatie van de projectlocatie voorkomt discussie tussen twee regionale uitvoeringsorganisaties."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Verkeerd loket kiezen bij meerdere KvK-vestigingen of statutaire holdingzetel",
                    "risk": "Als een aanvraag op 7 april bij het verkeerde provinciale loket belandt, wordt zij niet-ontvankelijk verklaard; tegen de tijd dat je dat hoort is het juiste loket al gesloten of uitgeloot.",
                    "recovery": "Toets altijd zowel het KvK-vestigingsadres als de feitelijke werkplek van de onderzoekende medewerkers via de RVO Loketwijzer en de tekst van de provinciale regeling."
                },
                {
                    "rank": "#2",
                    "title": "Aannemen dat alle acht regio's identieke formulieren, voorschotten en budgetten hebben",
                    "risk": "Elk loket (SNN, Overijssel, Gelderland, Stimulus, NH, ZH, Utrecht, Flevoland) gebruikt eigen formats, eigen portalen, eigen de-minimis/AGVV-formulieren en soms eigen uurtarieven.",
                    "recovery": "Download uiterlijk in maart de officiële sjablonen en verordening van het specifieke uitvoerende loket — kopieer nooit een format van een andere provincie."
                },
                {
                    "rank": "#3",
                    "title": "Verwarring tussen MIT Haalbaarheid (100% regionaal) en MIT R&D (regionaal + landelijk RVO)",
                    "risk": "Adviseurs zoeken voor Haalbaarheid vergeefs naar een landelijk RVO-loket of vergeten dat de openingstijden in Flevoland of Overijssel kunnen afwijken.",
                    "recovery": "Gebruik voor MIT Haalbaarheid altijd het regionale loket van de uitvoeringsprovincie, en bewaar het landelijke RVO-loket voor bovenregionale R&D-consortia en de AI-tender."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. KvK & Werkplek checken", "detail": "Stel vast waar de aanvrager statutair én feitelijk gevestigd is en waar de onderzoeksuren plaatsvinden."},
                {"step": "2. RVO Loketwijzer invullen", "detail": "Doorloop de Loketwijzer en controleer het exacte uitvoeringsorgaan (SNN, Stimulus, provincieportaal)."},
                {"step": "3. Regionale verordening lezen", "detail": "Check lokale afwijkingen: budgetplafond, openingstijd (bijv. 7 vs 8 april), uurtarief en eventuele vaste bedragen."},
                {"step": "4. Portaal & formats klaarmaken", "detail": "Maak account aan in het specifieke regionale portaal en gebruik uitsluitend de regionale Excel- en Word-sjablonen."}
            ],
            "nlBestPractice": "Onderhoud in je kantoor een jaarlijks bijgewerkte 'MIT Regio-Matrix' met alle acht regionale loketten, portal-URL's, vereiste eHerkenningsniveaus, publicatiedata, budgetplafonds en lokale bijzonderheden (zoals vast bedrag in Oost vs. procentuele afrekening elders).",
            "stackingLinks": [
                {"label": "Hoe de april dag-1 loting per provinciaal loket verloopt", "relation": "Combineren", "targetModuleId": 98},
                {"label": "Provinciaal vs. bovenregionaal RVO-loket bij MIT R&D-consortia", "relation": "Vervolgstap", "targetModuleId": 110},
                {"label": "Speciale landelijke MIT R&D AI-tender via RVO-loket", "relation": "Alternatief", "targetModuleId": 106}
            ]
        },
        "scenes": [
            {
                "title": "1. De decentrale kaart van MIT in Nederland",
                "durationSec": 75,
                "citation": "Samenwerkingsagenda Rijk–Provincies & RVO Loketwijzer",
                "spokenText": "Wie denkt dat alle rijkssubsidies bij RVO in Den Haag worden aangevraagd, komt bij MIT bedrogen uit. Voor MIT Haalbaarheid geldt een vrijwel volledige decentralisatie naar acht regionale loketten, medegefinancierd door Rijk en provincies. Sinds tweeduizend vijfentwintig voert RVO zelf geen landelijke Haalbaarheidsronde meer uit. Elke ondernemer meldt zich dus bij de eigen regio: dat zijn SNN in het Noorden, Overijssel en Gelderland in het Oosten, Stimulus in het Zuiden en de losse provincieloketten in Midden en West.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "De 8 Regionale Loketten voor MIT Haalbaarheid",
                    "subheading": "Decentrale uitvoering met Rijk- en Provincie-cofinanciering",
                    "items": [
                        {"label": "Noord-Nederland", "value": "SNN", "note": "Groningen, Fryslân & Drenthe via Samenwerkingsverband Noord-Nederland.", "tone": "primary"},
                        {"label": "Oost-Nederland", "value": "OV & GLD", "note": "Eigen provinciale loketten van Provincie Overijssel en Provincie Gelderland.", "tone": "success"},
                        {"label": "Zuid-Nederland", "value": "Stimulus", "note": "Noord-Brabant, Limburg & Zeeland via Stimulus Programmamanagement.", "tone": "warning"},
                        {"label": "West & Midden", "value": "4 Provincies", "note": "Afzonderlijke loketten voor Noord-Holland, Zuid-Holland, Utrecht & Flevoland.", "tone": "neutral"}
                    ],
                    "callout": "Let op: voor MIT Haalbaarheid is er géén landelijk RVO-loket meer — je moet altijd naar het bevoegde regionale loket!"
                }
            },
            {
                "title": "2. SNN, Oost, Stimulus en de vier West/Midden-provincies",
                "durationSec": 75,
                "citation": "Regelgeving SNN, Stimulus & Provincies 2026",
                "spokenText": "Laten we de loketten concreet langslopen. In het Noorden bundelen Groningen, Friesland en Drenthe hun budget bij het SNN. In het Zuiden doet Stimulus dat voor Noord-Brabant, Limburg en Zeeland. Maar opgelet in Oost en West: Overijssel en Gelderland hebben elk hun eigen provinciale portal en budgetplafond, en in West en Midden werken Noord-Holland, Zuid-Holland, Utrecht en Flevoland eveneens allemaal met aparte portals, budgetten en soms een afwijkende openingsdag zoals Flevoland op acht april.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Portalen & regionale bijzonderheden (2026)",
                    "subheading": "Waarom één format uit Brabant niet past in Utrecht of Overijssel",
                    "items": [
                        {"label": "SNN (Noord)", "value": "3 provincies samen", "note": "Eén gedeeld Noordelijk plafond (GR, FR, DR) en uniforme SNN-portal.", "tone": "primary"},
                        {"label": "Overijssel & Gelderland", "value": "Eigen regels/plafond", "note": "Oost-NL hanteert eigen provinciale verordeningen (let op vaste-bedragregels).", "tone": "warning"},
                        {"label": "Stimulus (Zuid)", "value": "MIT Zuid (NB, LB, ZL)", "note": "Eindhoven-uitvoering, strakke lotingsdatum en bekende MIT-R&D doorstroom.", "tone": "success"},
                        {"label": "NH / ZH / UT / FL", "value": "4 losse portals", "note": "Zuid-Holland, Noord-Holland, Utrecht en Flevoland hanteren aparte budgetten.", "tone": "neutral"}
                    ],
                    "callout": "Download altijd de begroting en verklaringen uit het portaal van de specifieke provincie — nooit oude bestanden hergebruiken."
                }
            },
            {
                "title": "3. Welk loket geldt bij meerdere vestigingen of holding?",
                "durationSec": 70,
                "citation": "Provinciale Vestigingsvereisten MIT 2026",
                "spokenText": "Een klassiek adviesvraagstuk doet zich voor bij bedrijven met een holding in de ene provincie en de werkmaatschappij of R&D-vestiging in een andere provincie. Welke regio is dan bevoegd? De vuistregel in vrijwel alle uitvoeringsverordeningen is waar de onderneming feitelijk gevestigd is én waar de onderzoeksactiviteiten daadwerkelijk worden uitgevoerd. Zit de statutaire holding in Amsterdam, maar werken de ingenieurs vanuit een KvK-nevenvestiging in Eindhoven, dan dien je dus in bij Stimulus in Zuid.",
                "slide": {
                    "type": "signals",
                    "heading": "Bepalen van het juiste loket bij complexe structuren",
                    "subheading": "Feitelijke bedrijfsvoering en projectlocatie geven de doorslag",
                    "items": [
                        {"label": "Alleen 1 vestiging", "value": "Eenvoudig", "note": "KvK-hoofdvestiging bepaalt rechtstreeks de bevoegde provincie/regio.", "tone": "success"},
                        {"label": "Holding ≠ Werk-BV", "value": "Werk-BV leidend", "note": "De aanvragende en uitvoerende mkb-onderneming bepaalt het loket.", "tone": "primary"},
                        {"label": "Meerdere vestigingen", "value": "Projectlocatie check", "note": "Waar zitten de R&D-medewerkers en vindt de haalbaarheidsstudie plaats?", "tone": "warning"},
                        {"label": "Verkeerd loket gekozen", "value": "Niet-ontvankelijk", "note": "Verkeerd ingediende aanvragen schuiven niet automatisch door naar een andere regio.", "tone": "danger"}
                    ],
                    "callout": "Check bij twijfel tussen twee provincies altijd vooraf telefonisch of per e-mail met de regioloketten en bewaar het antwoord."
                }
            },
            {
                "title": "4. Wat doet het landelijke RVO-loket nog wél?",
                "durationSec": 70,
                "citation": "RVO.nl/mit & Loketwijzer 2026",
                "spokenText": "Wanneer komt het landelijke RVO-loket dan wél in beeld binnen MIT? Op twee belangrijke momenten, allebei bij MIT R&D-samenwerkingsprojecten! Ten eerste bij bovenregionale consortia: als mkb-partners uit bijvoorbeeld Zuid-Holland, Gelderland en Brabant samenwerken en geen enkele regio minstens de helft van de kosten vertegenwoordigt, vangt het landelijke RVO-loket die aanvraag op. Ten tweede loopt de speciale landelijke MIT R&D AI-tender altijd uitsluitend via RVO, zelfs als beide partners uit dezelfde provincie komen.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Provinciale loketten vs. Landelijk RVO-loket",
                    "subheading": "Heldere taakverdeling tussen Haalbaarheid, Reguliere R&D en AI-tender",
                    "items": [
                        {"label": "MIT Haalbaarheid", "value": "100% Provinciaal", "note": "Geen landelijk loket meer; altijd via de 8 regionale loketten.", "tone": "primary"},
                        {"label": "MIT R&D (Regionaal)", "value": "Provincie meerderheid", "note": "Regionaal loket als >50% van projectkosten (en vaak penvoerder) in 1 regio zit.", "tone": "success"},
                        {"label": "MIT R&D (Bovenregionaal)", "value": "Landelijk RVO", "note": "Vangnetbudget bij RVO als geen enkele regio aan de drempel komt.", "tone": "warning"},
                        {"label": "MIT R&D AI-Tender", "value": "Altijd Landelijk RVO", "note": "Apart landelijk budget (€3,55 mln in 2026), ongeacht vestigingsregio.", "tone": "primary"}
                    ],
                    "callout": "Onthoud dit onderscheid: Haalbaarheid = regio; R&D = regio tenzij bovenregionaal; R&D AI = altijd RVO."
                }
            },
            {
                "title": "5. Verschillen in uitvoeringsregels en budget per regio",
                "durationSec": 70,
                "citation": "Provinciale Verordeningen & Budgetoverzichten 2026",
                "spokenText": "Een ervaren adviseur kent de kleine lettertjes per regio. Hoewel de hoofdstructuur van MIT Haalbaarheid landelijk afgestemd is, verschillen provincies op details. Zo hanteren Overijssel en Gelderland in hun provinciale verordening bijvoorbeeld een vast bedrag van twintigduizend euro of eigen de-minimisafhandeling, variëren voorschotpercentages tussen vijftig en tachtig procent, en verschillen de budgetten per regio enorm — van ruim tweeënhalf miljoen in Utrecht tot kleinere provinciale plafonds in het noorden of oosten.",
                "slide": {
                    "type": "case-math",
                    "heading": "Waarom de regionale verordening lezen cruciaal is",
                    "subheading": "Detailverschillen tussen provincies die impact hebben op de adviespraktijk",
                    "items": [
                        {"label": "Subsidie-afrekening", "value": "40% vs. Vast/35%", "note": "Check altijd het exacte regionale percentage of vast-bedragmodel van het loket.", "tone": "warning"},
                        {"label": "Voorschotpercentage", "value": "50% – 80% / 90%", "note": "Bepaalt hoeveel liquiditeit de klant direct na de beschikking ontvangt.", "tone": "primary"},
                        {"label": "Plafond & Sluiting", "value": "1 dag tot paar wkn", "note": "Overijssel sloot in 2026 al op 14 april; Stimulus op 7 mei; loting op dag 1.", "tone": "danger"},
                        {"label": "Doorstroom R&D", "value": "Regio-specifiek", "note": "Check of vervolgen met MIT R&D op hetzelfde onderwerp in dezelfde regio toegestaan is.", "tone": "neutral"}
                    ],
                    "callout": "Staar je nooit blind op algemene blogs: de officiële uitvoeringsregeling van het loket in februari/maart is wet."
                }
            },
            {
                "title": "6. Stappenplan voor loketselectie & portalsucces",
                "durationSec": 70,
                "citation": "Subvention Academy Kwaliteitsprotocol",
                "spokenText": "Hoe voorkom je elke loketfout? Doorloop vier eenvoudige stappen in februari. Check één: kijk in het KvK-uittreksel waar de R&D-werknemers op de loonlijst staan en waar de studie fysiek plaatsvindt. Check twee: vul de officiële Loketwijzer van RVO in. Check drie: download de actuele provinciale verordening zodra die wordt gepubliceerd. En check vier: maak ruim op tijd een account aan in dat specifieke provinciale portaal en test je machtiging.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Staps Loketprotocol voor Februari",
                    "subheading": "Zekerheid over bevoegdheid vóór je één letter schrijft",
                    "items": [
                        {"label": "1. KvK & Werkplek", "value": "Feitelijke locatie", "note": "Bepaal waar de aanvrager gevestigd is en het onderzoek uitvoert.", "tone": "primary"},
                        {"label": "2. RVO Loketwijzer", "value": "Formele route", "note": "Verifieer digitaal welk van de 8 loketten formeel bevoegd is.", "tone": "success"},
                        {"label": "3. Verordening check", "value": "Lokale regels", "note": "Controleer percentage/vast bedrag, uurtarief en vereiste bijlagen.", "tone": "warning"},
                        {"label": "4. Portaal & EH-test", "value": "Toegang testen", "note": "Login testen met eHerkenning in het juiste regionale aanvraagportaal.", "tone": "primary"}
                    ],
                    "callout": "Eén verkeerd loket op 7 april is onherstelbaar — controleer vestiging en regeling altijd in februari."
                }
            }
        ],
        "quiz": [
            {
                "question": "Waar moet een mkb-onderneming in 2026 haar aanvraag voor MIT Haalbaarheid indienen?",
                "options": [
                    "Altijd bij het landelijke RVO-loket in Den Haag",
                    "Bij het bevoegde regionale of provinciale loket (zoals SNN, Stimulus of de betreffende provincie)",
                    "Via de jaarlijkse aangifte vennootschapsbelasting bij de Belastingdienst",
                    "Naar keuze bij het goedkoopste provinciale loket in Nederland"
                ],
                "correct": 1,
                "explanation": "RVO voert sinds 2025 geen landelijke MIT Haalbaarheid meer uit; ondernemers dienen in bij het regionale loket (SNN, Stimulus of het eigen provinciale loket).",
                "citation": "RVO Loketwijzer MIT 2026"
            },
            {
                "question": "Welke provincies worden bediend door het Samenwerkingsverband Noord-Nederland (SNN) en Stimulus Programmamanagement?",
                "options": [
                    "SNN bedient Noord-Holland en Utrecht; Stimulus bedient Gelderland en Overijssel",
                    "SNN bedient Groningen, Fryslân en Drenthe; Stimulus (MIT Zuid) bedient Noord-Brabant, Limburg en Zeeland",
                    "SNN bedient heel Nederland behalve de Randstad; Stimulus alleen Eindhoven",
                    "SNN voert alleen MIT R&D uit en Stimulus alleen landbouwsubsidies"
                ],
                "correct": 1,
                "explanation": "SNN voert MIT uit voor de drie noordelijke provincies (Groningen, Fryslân, Drenthe) en Stimulus doet dat namens Noord-Brabant, Limburg en Zeeland.",
                "citation": "SNN & Stimulus MIT 2026"
            },
            {
                "question": "Een bedrijf heeft zijn statutaire holding in Utrecht, maar de R&D-werkmaatschappij met 25 engineers en lab zit als zelfstandige vestiging in Eindhoven (Noord-Brabant). Waar dient de aanvraag waarschijnlijk te worden ingediend?",
                "options": [
                    "Altijd in Utrecht vanwege de statutaire holdingzetel",
                    "Bij Stimulus (MIT Zuid) als de aanvragende werkmaatschappij en projectuitvoering in Noord-Brabant plaatsvinden",
                    "In beide provincies tegelijk om de lotingskans te verdubbelen",
                    "Bij het landelijke RVO-loket omdat er twee provincies betrokken zijn"
                ],
                "correct": 1,
                "explanation": "Bij MIT Haalbaarheid geldt niet de holdingadres-constructie maar de vestiging en feitelijke uitvoering van de aanvragende mkb-onderneming. Dubbel aanvragen is verboden.",
                "citation": "Provinciale Vestigingsvereisten MIT"
            },
            {
                "question": "In welke twee situaties blijft het landelijke RVO-loket wél de juiste plek binnen het MIT-instrumentarium?",
                "options": [
                    "Voor alle aanvragen uit Zuid-Holland en Noord-Holland",
                    "Voor bovenregionale MIT R&D-samenwerkingsprojecten en de speciale MIT R&D AI-tender",
                    "Voor individuele haalbaarheidsstudies boven €100.000",
                    "Voor bedrijven in de agrarische sector"
                ],
                "correct": 1,
                "explanation": "Het landelijke RVO-loket fungeert als vangnet voor bovenregionale MIT R&D-consortia (waar geen enkele regio de meerderheidsdrempel haalt) en als enig loket voor de MIT R&D AI-tender.",
                "citation": "RVO.nl/mit/rd-samenwerkingsprojecten"
            },
            {
                "question": "Hoe is de loketstructuur georganiseerd voor de provincies Noord-Holland, Zuid-Holland, Utrecht en Flevoland?",
                "options": [
                    "Zij gebruiken allemaal één gezamenlijk portaal genaamd 'Kansen voor West MIT'",
                    "Elke provincie heeft een eigen provinciaal loket, portaal, budgetplafond en soms een afwijkende openingsdag",
                    "Zij doen sinds 2024 niet meer mee aan MIT Haalbaarheid",
                    "Zij worden uitgevoerd door Stimulus in Eindhoven"
                ],
                "correct": 1,
                "explanation": "In tegenstelling tot Noord (SNN) en Zuid (Stimulus) voeren Noord-Holland, Zuid-Holland, Utrecht en Flevoland hun MIT-openstellingen afzonderlijk uit met eigen portals en budgetten.",
                "citation": "Provinciale Openstellingen MIT 2026"
            },
            {
                "question": "Waarom moet een adviseur elk voorjaar opnieuw de specifieke verordening van het regionale loket checken?",
                "options": [
                    "Omdat de regionale verordening bepaalt of je überhaupt een MKB-bedrijf moet zijn",
                    "Omdat details zoals forfaitair uurtarief, vast bedrag versus percentage, voorschot en de-minimis/AGVV-formulieren per regio kunnen verschillen",
                    "Omdat elke provincie een ander TRL-nummer hanteert voor haar naam",
                    "Omdat je pas na goedkeuring een eHerkenning mag aanvragen"
                ],
                "correct": 1,
                "explanation": "Hoewel het basiskader landelijk is afgestemd, kennen regio's verschillen in bijvoorbeeld vast bedrag (€20.000 in delen van Oost) vs. procentueel, voorschotpercentages, sluitdata en formulieren.",
                "citation": "Regionale Uitvoeringsverordeningen MIT 2026"
            }
        ],
        "onePager": [
            {"title": "100% Decentraal Haalbaar", "body": "MIT Haalbaarheid loopt altijd via 8 regionale/provinciale loketten — niet meer via een landelijk RVO-loket."},
            {"title": "Noord: SNN", "body": "Groningen, Fryslân en Drenthe werken samen onder één noordelijk loket: SNN."},
            {"title": "Oost: OV & GLD", "body": "Provincie Overijssel en Provincie Gelderland hebben elk eigen portalen en regionale verordeningen."},
            {"title": "Zuid: Stimulus", "body": "Noord-Brabant, Limburg en Zeeland bundelen uitvoering via Stimulus Programmamanagement (MIT Zuid)."},
            {"title": "West & Midden", "body": "Noord-Holland, Zuid-Holland, Utrecht en Flevoland hanteren vier afzonderlijke provinciale portals."},
            {"title": "Landelijk RVO-Loket", "body": "Alleen nog voor bovenregionale MIT R&D-consortia (vangnet) en de landelijke MIT R&D AI-tender."},
            {"title": "Projectlocatie Leidend", "body": "Niet het postadres van de holding, maar de KvK-vestiging en plek van R&D-uitvoering bepalen het loket."},
            {"title": "Loketwijzer & Regels", "body": "Check elk voorjaar de RVO Loketwijzer en de exacte provinciale verordening op tarieven en bijlagen."}
        ]
    },
    {
        "id": 100,
        "code": "Module 100",
        "scheme": "MIT Haalbaarheid",
        "track": "MIT Haalbaarheid: Toets, Begroting & Afronding",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde / Loting (VOORAF)",
        "title": "De 2-Kalenderjaren Regel, MKB-Toets & De-Minimis Check",
        "durationSec": 450,
        "durationLabel": "7:30",
        "estManualReadMin": 60,
        "teams": ["Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "MIT-Haalbaarheid-2026-RVO-Provincies.pdf, Europese MKB-definitie (2003/361/EG) & De-minimisverordening (EU) 2023/2831",
        "legalBasis": "RNES § 3.4; Aanbeveling 2003/361/EG (MKB); Verordening (EU) 2023/2831 (algemene de-minimis €300.000 / 3 jaar) & AGVV art. 2 lid 18 (onderneming in moeilijkheden)",
        "context": {
            "policyWhy": "Formele staatssteun- en frequentietoetsen bewaken dat het beperkte MIT-budget terechtkomt bij echte zelfstandige mkb-ondernemingen zonder sluipende stapeling boven Europese plafonds. Eén rekenfout in de groepsstructuur, eerdere MIT-frequentie of de-minimisruimte betekent onverbiddelijke afwijzing — zelfs als je de dag-1 loting wint.",
            "clientSignals": [
                "\"Vorig jaar kreeg ons bedrijf al MIT Haalbaarheid; mogen we nu met een compleet nieuw tweede idee weer aanvragen?\" → Let op de 2-kalenderjaren regel (en check of de specifieke regionale verordening 1× per 2 jaar of 1× per jaar hanteert)!",
                "\"We hebben twee werkmaatschappijen onder één holding: vragen we toch gewoon met de andere bv opnieuw aan?\" → Alarmbel! Verbonden ondernemingen binnen één economische eenheid tellen vaak mee bij de frequentie- en de-minimistoets.",
                "\"We hebben 18 medewerkers, maar een private-equityfonds bezit 60% van de aandelen\" → Geconsolideerde MKB-toets nodig! De fte's en omzet van het PE-fonds én al haar andere meerderheidsdeelnemingen tellen mee.",
                "\"Hoeveel de-minimisruimte hebben we eigenlijk nog over na eerdere regionale vouchers?\" → Per Verordening (EU) 2023/2831 is het plafond €300.000 over een voortschrijdende periode van 3×365 dagen.",
                "\"Ons eigen vermogen is negatief door R&D-investeringen, maakt dat uit voor MIT?\" → ZWARE RODE VLAG! Toets direct of sprake is van een 'onderneming in moeilijkheden' (AGVV art. 2 lid 18).",
                "\"Wij zitten in de primaire glastuinbouw: geldt voor ons ook het plafond van €300.000 de-minimis?\" → Nee! Primaire landbouwproductie kent een veel lager sectoraal landbouw-de-minimisplafond (check AGVV-route i.p.v. de-minimis!)."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Frequentiecheck & De-minimis voortschrijdend",
                    "title": "Driejarig de-minimisoverzicht voor snelgroeiend maakbedrijf met regionale vouchers",
                    "sector": "Industrie (62 fte)",
                    "investment": "€50.000 MIT Haalbaarheid (€20.000 subsidie) + in voorgaande 36 maanden €215.000 ontvangen aan OP-Zuid/MKB-vouchers en Borgstellingskrediet-steun",
                    "calculation": "Voortschrijdende 3-jaars de-minimis (Verordening 2023/2831): €215.000 + €20.000 = €235.000 ≤ €300.000 plafond (en geen MIT Haalbaarheid ontvangen in voorgaand kalenderjaar).",
                    "outcome": "€65.000 de-minimisruimte blijft over; de-minimisverklaring kan rechtsgeldig worden getekend."
                },
                {
                    "label": "Casus B — MKB-statusverlies door deelneming van 55%",
                    "title": "Tech-spin-off (15 fte) blijkt verbonden onderneming van internationaal ingenieursconcern",
                    "sector": "IT / Industrie (15 fte lokaal, 310 fte geconsolideerd)",
                    "investment": "Beoogde MIT Haalbaarheidsaanvraag €50.000 (€20.000 subsidie); Duits ingenieursbureau bezit 55% van de aandelen",
                    "calculation": "Deelname >50% = verbonden onderneming → 100% van het moederbedrijf (310 fte, €68 mln omzet) optellen bij de 15 fte → totaal 325 fte (>250 fte) = GROOTBEDRIJF!",
                    "outcome": "Geen MKB-status → volledig uitgesloten van MIT Haalbaarheid (zelfs met een lage jaaromzet in de dochter-bv)."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Het oude de-minimisplafond (€200k / 3 belastingjaren) gebruiken in plaats van €300k voortschrijdend",
                    "risk": "Onder Verordening (EU) 2023/2831 kijken toetsers naar de exacte datum 3 jaar (3×365 dagen) terug op basis van het nieuwe plafond van €300.000 — wie oude belastingjaren optelt kan een piek missen.",
                    "recovery": "Maak een chronologische lijst van alle verleningsdata (beschikkingen!) in de afgelopen 36 maanden, inclusief de-minimissteun van alle verbonden ondernemingen binnen één 'één-onderneming'-groep."
                },
                {
                    "rank": "#2",
                    "title": "'Onderneming in moeilijkheden' (OiM) over het hoofd zien bij jonge verlieslatende BV's >3 jaar",
                    "risk": "Als een BV ouder dan 3 jaar meer dan de helft van het geplaatste kapitaal (inclusief agio) heeft verloren door opgebouwde verliezen, volgt automatische afwijzing van MIT.",
                    "recovery": "Bereken vóór indiening altijd het OiM-beslisschema aan de hand van de laatst vastgestelde jaarrekening; zo nodig kan agiostorting of kapitaalverhoging vóór aanvraagdatum de BV nog redden."
                },
                {
                    "rank": "#3",
                    "title": "De 2-kalenderjaren regel of groepslimiet niet checken bij een zuster-BV",
                    "risk": "Veel ondernemers denken per KvK-nummer te kunnen aanvragen, maar zowel de-minimis ('één onderneming') als veel regionale MIT-regelingen blokkeren dubbele toekenning binnen de groep.",
                    "recovery": "Check voor de hele fiscale/juridische groep welke MIT-subsidies in het lopende en voorgaande kalenderjaar zijn verleend en toets de exacte provinciale tekst (1× per 2 jaar vs. 1× per jaar)."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Groeps- & Organogramcheck", "detail": "Teken de volledige eigendomsstructuur uit naar boven en beneden (≥25% partner, >50% verbonden) en tel fte, omzet en balans op."},
                {"step": "2. 2-Kalenderjaren & Frequentiecheck", "detail": "Controleer of de aanvrager of groepsmaatschappij in het lopende of voorgaande kalenderjaar al MIT Haalbaarheid ontving en lees de regiotekst."},
                {"step": "3. De-minimis & OiM-berekening", "detail": "Inventariseer alle de-minimisbeschikkingen in de laatste 36 maanden (plafond €300k) en vul het RVO/provinciale OiM-beslisschema in."},
                {"step": "4. Kapitaalherstel of Alternatief", "detail": "Blijkt OiM of grootbedrijf? Adviseer dan tijdig agiostorting vóór indiening of schakel over naar WBSO (geen de-minimis/OiM-blokkade op die manier)."}
            ],
            "nlBestPractice": "Vraag bij elke mkb-klant die ouder is dan 3 jaar meteen de laatste balans en het aandeelhoudersregister op tijdens de intake in februari. Een OiM-probleem of een onverwachte 30%-investeerder ontdek je liever in februari dan als afwijzingsgrond in juni.",
            "stackingLinks": [
                {"label": "Verdieping: partner- & verbonden ondernemingen doorrekenen (≥25%/≥50%)", "relation": "Combineren", "targetModuleId": 108},
                {"label": "Hoe de april dag-1 loting werkt na deze formele checks", "relation": "Combineren", "targetModuleId": 98},
                {"label": "Uitgesloten als grootbedrijf of OiM? Check WBSO Basis", "relation": "Alternatief", "targetModuleId": 49}
            ]
        },
        "scenes": [
            {
                "title": "1. De 2-Kalenderjaren Regel: Hoe vaak mag je aanvragen?",
                "durationSec": 75,
                "citation": "MIT Haalbaarheid Voorwaarden & Regionale Verordeningen",
                "spokenText": "Een klant die vorig jaar een succesvol MIT Haalbaarheidsproject heeft afgerond, komt dit voorjaar vaak enthousiast terug voor het volgende idee. Let dan meteen op de frequentiebeperking! In het klassieke MIT-kader geldt de twee-kalenderjaren regel: een mkb-onderneming mag in principe maximaal één keer per twee kalenderjaren subsidie ontvangen voor een haalbaarheidsproject. Let op de actuele regionale nuance: enkele provincies hebben dit verruimd naar één keer per kalenderjaar, maar controleer altijd of het loket op groepsniveau toetst.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Frequentieregel: 2 Kalenderjaren vs. 1× per Jaar",
                    "subheading": "Voorkom directe afwijzing bij terugkerende mkb-klanten",
                    "items": [
                        {"label": "Klassieke MIT-regel", "value": "1× per 2 kalenderjaren", "note": "Ontvangen in 2025? Dan pas weer in 2027 aanvraagbaar onder de 2-jaarsregel.", "tone": "warning"},
                        {"label": "Regionale afwijking", "value": "Check verordening", "note": "Sommige provinciale loketten (o.a. aanpassingen 2025/2026) hanteren 1× per jaar.", "tone": "primary"},
                        {"label": "Uitgeloot of afgewezen", "value": "Telt niet mee", "note": "Alleen daadwerkelijk verleende MIT Haalbaarheid telt voor het maximum.", "tone": "success"},
                        {"label": "Verbonden zuster-BV", "value": "Pas op! Groepstoets", "note": "Veel regelingen sluiten ook verbonden ondernemingen in dezelfde periode uit.", "tone": "danger"}
                    ],
                    "callout": "Check het subsidieregister van de klant over minimaal de laatste 24 maanden vóór je een nieuw traject start."
                }
            },
            {
                "title": "2. De Europese MKB-Toets in een notendop",
                "durationSec": 75,
                "citation": "Europese Aanbeveling 2003/361/EG",
                "spokenText": "MIT is exclusief gereserveerd voor het midden- en kleinbedrijf. Maar wanneer ben je volgens Brussel een mkb-onderneming? Er gelden twee criteria die je samen bekijkt: minder dan tweehonderdvijftig werkzame personen in fte — dat is verplicht — én daarnaast mag óf de jaaromzet maximaal vijftig miljoen euro zijn óf het balanstotaal maximaal drieënveertig miljoen euro. Cruciaal is dat je niet alleen naar de aanvragende bv kijkt, maar ook naar aandeelhouders en dochterbedrijven boven vijfentwintig en vijftig procent.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Europese MKB-Drempels (Aanbeveling 2003/361/EG)",
                    "subheading": "Geldt geconsolideerd over partner- en verbonden ondernemingen",
                    "items": [
                        {"label": "Personeel (verplicht)", "value": "< 250 fte", "note": "Aantal werkzame personen in voltijdsequivalenten (incl. directie/uitzend).", "tone": "primary"},
                        {"label": "Jaaromzet (of)", "value": "≤ €50 miljoen", "note": "Minstens één van beide financiële grenzen (omzet of balans) moet voldoen.", "tone": "success"},
                        {"label": "Balanstotaal (of)", "value": "≤ €43 miljoen", "note": "Gebaseerd op laatst afgesloten boekjaar (twee opeenvolgende jaren).", "tone": "neutral"},
                        {"label": "Deelnemingen", "value": "25% / >50% check", "note": "Partner (25–50%): pro rata optellen · Verbonden (>50%): 100% optellen!", "tone": "warning"}
                    ],
                    "callout": "Een BV van 12 fte die voor 51% eigendom is van een grootbedrijf is géén MKB en wordt onherroepelijk afgewezen."
                }
            },
            {
                "title": "3. De-Minimisverordening 2023/2831: €300.000 voortschrijdend",
                "durationSec": 75,
                "citation": "Verordening (EU) 2023/2831 (in werking 1 jan 2024)",
                "spokenText": "Veel provinciale MIT Haalbaarheidsloketten verlenen de twintigduizend euro op grond van de algemene de-minimisverordening. Goed om te weten voor tweeduizend zesentwintig: sinds één januari tweeduizend vierentwintig is het algemene plafond verhoogd van tweehonderdduizend naar driehonderdduizend euro! Maar let op de telmethode: je rekent niet meer per drie belastingjaren, maar drie jaar voortschrijdend vanaf de verwachte verleningsdatum. En alle Nederlandse de-minimissteun binnen één economische groep telt bij elkaar op.",
                "slide": {
                    "type": "case-math",
                    "heading": "De-Minimis Check (Verordening EU 2023/2831)",
                    "subheading": "Nieuw plafond €300.000 over 3×365 dagen voortschrijdend",
                    "items": [
                        {"label": "Algemeen plafond", "value": "€300.000", "note": "Over een voortschrijdende periode van 3 jaar (exact 3×365 dagen terug).", "tone": "primary"},
                        {"label": "Groepsbegrip", "value": "'Één onderneming'", "note": "Alle verbonden Nederlandse entiteiten onder dezelfde zeggenschap tellen mee.", "tone": "warning"},
                        {"label": "Al ontvangen (voorbeeld)", "value": "€215.000", "note": "Eerdere regionale vouchers, innovatiesubsidies & borgstellingssteun (BMKB).", "tone": "neutral"},
                        {"label": "Ruimte voor MIT", "value": "€85.000 vrij", "note": "Ruim voldoende voor €20.000 MIT Haalbaarheid (blijft €65k over).", "tone": "success"}
                    ],
                    "callout": "Let op bij primaire landbouw: daarvoor geldt een aparte landbouw-de-minimisgrens (vaak veel lager) of een AGVV-route!"
                }
            },
            {
                "title": "4. De-Minimis vs. AGVV artikel 25 lid 2 onder d",
                "durationSec": 70,
                "citation": "AGVV (EU) nr. 651/2014 art. 25 & Provinciale Regelingen",
                "spokenText": "Slimme adviseurs kijken ook op welk Europees staatssteunartikel het provinciale loket de MIT Haalbaarheid baseert. Sommige provincies kiezen voor de-minimissteun — lekker simpel qua formulier, want er is geen uitgebreide staatssteunanalyse nodig — terwijl andere regio's of opties werken onder artikel vijfentwintig lid twee sub d van de AGVV voor haalbaarheidsstudies. Het grote voordeel van die AGVV-grondslag is dat die subsidie jouw de-minimisruimte van driehonderdduizend euro helemaal niet opsoupeert!",
                "slide": {
                    "type": "rules-list",
                    "heading": "De-Minimis vs. AGVV voor Haalbaarheidsstudies",
                    "subheading": "Ken de staatssteungrondslag van je provinciale loket",
                    "items": [
                        {"label": "De-minimis (2023/2831)", "value": "Max. €300k / 3 jaar", "note": "Eenvoudige verklaring, maar verbruikt je vrije de-minimisbudget.", "tone": "neutral"},
                        {"label": "AGVV art. 25 lid 2d", "value": "Haalbaarheidsstudies", "note": "Basis 50% + 20% klein MKB (70%) of +10% middelgroot (60%); raakt de-minimis niet!", "tone": "success"},
                        {"label": "Let op BMKB / Borgstelling", "value": "Verborgen steun", "note": "Ook een staatsgarantie op een banklening bevat een de-minimiswaarde!", "tone": "warning"}
                    ],
                    "callout": "Vraag klanten altijd ook naar garantiekredieten (BMKB/GO) en gemeentelijke vouchers voor een eerlijke de-minimisverklaring."
                }
            },
            {
                "title": "5. Onderneming in moeilijkheden (OiM): De stille afwijzer",
                "durationSec": 70,
                "citation": "AGVV art. 2 punt 18 & RVO OiM-Beslisschema",
                "spokenText": "Zelfs als een bedrijf onder de mkb-grens zit én genoeg de-minimisruimte heeft, kan een onzichtbare valkuil de aanvraag nekken: het label 'onderneming in moeilijkheden'. Voor een besloten vennootschap die langer dan drie jaar bestaat geldt die status zodra meer dan de helft van het geplaatste aandelenkapitaal — inclusief agio — is verdampt door opgebouwde verliezen. Voor veel diep investerende tech-scale-ups van vier of vijf jaar oud is dit een directe blokkade!",
                "slide": {
                    "type": "pitfalls",
                    "heading": "De 3 Stille Afwijzers bij Formele Toetsing",
                    "subheading": "Check balans, eigendom en verleden vóór ondertekening",
                    "items": [
                        {"label": "#1 OiM (>3 jaar oud)", "value": ">50% kapitaal weg", "note": "Opgebouwd verlies >50% van geplaatst kapitaal + agio = directe afwijzing.", "tone": "danger"},
                        {"label": "#2 Vergeten BMKB-steun", "value": "Foute de-minimis", "note": "Vergeten van eerder ontvangen de-minimissteun leidt tot terugvordering.", "tone": "warning"},
                        {"label": "#3 Zuster-BV aanvraag", "value": "Groepsbeperking", "note": "Een verbonden entiteit in dezelfde periode aanmelden riskeert weigering.", "tone": "danger"}
                    ],
                    "callout": "Oplossing bij dreigende OiM: een tijdige agiostorting door aandeelhouders vóór de datum van indiening herstelt het eigen vermogen!"
                }
            },
            {
                "title": "6. Formele toetsingsworkflow vóór dag 1",
                "durationSec": 70,
                "citation": "Subvention Academy Compliance Checklist MIT",
                "spokenText": "Sluit deze module af met een ijzersterke compliance-routine. Stap één: teken het eigendomsorganogram volledig uit en toets fte, omzet en balans. Stap twee: check eerdere MIT-beschikkingen binnen de hele groep over het huidige en vorige kalenderjaar. Stap drie: tel alle de-minimisbeschikkingen in de laatste zesendertig maanden op — inclusief leningen met garantie. Stap vier: vul altijd het OiM-beslisschema in aan de hand van de meest recente jaarrekening.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Compliance-Audit vóór Indiening",
                    "subheading": "Geen enkele aanvraag de deur uit zonder deze vier vinkjes",
                    "items": [
                        {"label": "1. Organogram & MKB", "value": "25% / 50% rekenen", "note": "Tel verbonden en partnerondernemingen mee richting <250 fte.", "tone": "primary"},
                        {"label": "2. Frequentiecheck", "value": "2-jarenregel", "note": "Controleer eerdere MIT Haalbaarheid binnen de groep en de regioregel.", "tone": "warning"},
                        {"label": "3. De-minimisstaat", "value": "≤ €300.000 / 3 jr", "note": "Voortschrijdende telling van alle NL-steun binnen 'één onderneming'.", "tone": "success"},
                        {"label": "4. OiM-balanstoets", "value": "Eigen vermogen", "note": "Toets jaarrekening bij bedrijven >3 jaar (evt. agiostorting vooraf).", "tone": "neutral"}
                    ],
                    "callout": "Deze vier checks kosten vooraf een half uur, maar voorkomen 100% van alle formele weigeringen achteraf."
                }
            }
        ],
        "quiz": [
            {
                "question": "Wat is sinds Verordening (EU) 2023/2831 het algemene de-minimisplafond en over welke periode wordt dat berekend?",
                "options": [
                    "€200.000 over de drie meest recente fiscale boekjaren",
                    "€300.000 over een voortschrijdende periode van drie jaar (3×365 dagen terug)",
                    "€500.000 per kalenderjaar per KvK-nummer",
                    "€100.000 over vijf jaar voor de gehele EU"
                ],
                "correct": 1,
                "explanation": "Onder Verordening (EU) 2023/2831 bedraagt het algemene de-minimisplafond €300.000 per 'één onderneming' over een voortschrijdende periode van drie jaar vanaf verlening.",
                "citation": "Verordening (EU) 2023/2831"
            },
            {
                "question": "Hoe werkt de geconsolideerde MKB-toets wanneer een buitenlands concern 55% van de aandelen in een Nederlandse startup (15 fte) bezit?",
                "options": [
                    "De startup blijft mkb omdat ze zelf maar 15 fte heeft",
                    "Er wordt slechts 55% van de fte's van het concern opgeteld",
                    "Bij >50% deelname is het een verbonden onderneming en moeten 100% van de fte's, omzet en balans van het concern worden opgeteld",
                    "Alleen Nederlandse dochterbedrijven tellen mee"
                ],
                "correct": 2,
                "explanation": "Een meerderheidsbelang (>50% van de stemrechten of het kapitaal) maakt partijen verbonden ondernemingen; 100% van fte, omzet en balanstotaal van het concern telt dan mee.",
                "citation": "Europese Aanbeveling 2003/361/EG"
            },
            {
                "question": "Wanneer valt een besloten vennootschap (BV) doorgaans onder het verbod 'onderneming in moeilijkheden' (OiM)?",
                "options": [
                    "Zodra een startup in haar allereerste oprichtingsjaar verlies lijdt",
                    "Als een BV ouder dan 3 jaar meer dan de helft van het geplaatste aandelenkapitaal (incl. agio) door opgebouwde verliezen heeft verloren",
                    "Als het bedrijf minder dan €1 miljoen omzet draait",
                    "Zodra er een WBSO-verklaring is afgegeven"
                ],
                "correct": 1,
                "explanation": "Volgens AGVV art. 2 punt 18 is een kmo ouder dan 3 jaar in moeilijkheden als meer dan de helft van het geplaatste kapitaal (incl. agioreserve) door opgebouwde verliezen is verdwenen.",
                "citation": "AGVV (EU) 651/2014 art. 2 punt 18"
            },
            {
                "question": "Hoe ga je als adviseur om met de 2-kalenderjaren regel als een mkb-klant in 2025 al MIT Haalbaarheid ontving?",
                "options": [
                    "Gewoon opnieuw indienen op naam van de persoonlijke holding van de DGA",
                    "Toetsen of het bevoegde regionale loket de 2-kalenderjaren regel of een verruimde 1×-per-jaar regel hanteert, en controleren of de regeling verbonden entiteiten in dezelfde groep uitsluit",
                    "Dezelfde studie hernoemen en nogmaals aanvragen",
                    "De facturen aan een leverancier laten adresseren"
                ],
                "correct": 1,
                "explanation": "Onder de klassieke 2-kalenderjaren regel mag een onderneming max. 1× per 2 kalenderjaren ontvangen (sommige regio's versoepelden in 2025/2026 naar 1× per jaar); altijd toetsen aan de specifieke regiovoorwaarden én groepsbeperkingen.",
                "citation": "MIT Haalbaarheid Voorwaarden 2026"
            },
            {
                "question": "Welke kosten of regelingen moet een ondernemer vaak onverwacht wél meetellen op de de-minimisverklaring?",
                "options": [
                    "Fiscale S&O-afdrachtvermindering uit de WBSO",
                    "Het steunelement van staatsgaranties zoals een BMKB-krediet en eerdere gemeentelijke/provinciale innovatievouchers binnen dezelfde groep",
                    "Reguliere btw-teruggaven",
                    "De jaarlijkse loonkosten van de directeur"
                ],
                "correct": 1,
                "explanation": "WBSO is generiek (geen de-minimis), maar borgstellingskredieten (BMKB/GO) en gemeentelijke/provinciale de-minimisvouchers binnen één economische eenheid tellen wél mee!",
                "citation": "RVO & SNN Staatssteuntoelichting"
            },
            {
                "question": "Wat is een praktisch voordeel als een provincie MIT Haalbaarheid baseert op AGVV art. 25 lid 2d in plaats van de-minimissteun?",
                "options": [
                    "Je mag het project achteraf aanvragen",
                    "De verleende subsidie tast de vrije de-minimisruimte (€300.000) van de onderneming niet aan",
                    "Ook multinationals boven 250 fte mogen dan aanvragen",
                    "Er hoeft geen MKB-toets meer plaats te vinden"
                ],
                "correct": 1,
                "explanation": "AGVV-steun voor haalbaarheidsstudies (art. 25 lid 2 onder d) valt onder een vrijgestelde categorie en verbruikt dus geen de-minimisruimte.",
                "citation": "AGVV art. 25 lid 2d & De-minimis"
            }
        ],
        "onePager": [
            {"title": "2-Kalenderjaren Regel", "body": "Klassieke norm: max. 1× per 2 kalenderjaren (check per regio of verruimd naar 1×/jaar en groepsverbod)."},
            {"title": "MKB-Drempels", "body": "<250 fte verplicht én (omzet ≤ €50 mln óf balanstotaal ≤ €43 mln) op geconsolideerd niveau."},
            {"title": "Deelnemingen Rekenen", "body": "<25% zelfstandig; 25%–50% partneronderneming (pro rata optellen); >50% verbonden (100% optellen)."},
            {"title": "De-Minimis 2023/2831", "body": "Plafond €300.000 per 'één onderneming' over 3 voortschrijdende jaren (3×365 dagen terug)."},
            {"title": "Verborgen Steun", "body": "Vergeet BMKB-garanties, coronasteun/vouchers of steun aan zuster-BV's niet mee te tellen."},
            {"title": "Landbouwgrens", "body": "Primaire landbouw kent een aanzienlijk lager de-minimisplafond; check altijd de sectorale regels."},
            {"title": "OiM-Rode Vlag", "body": "BV >3 jaar en >50% kapitaal + agio verloren door verliezen = onderneming in moeilijkheden (afwijzing)."},
            {"title": "Herstel vóór Indiening", "body": "Agiostorting of kapitaalversterking vóór indiening kan een dreigende OiM-afwijzing tijdig voorkomen."}
        ]
    },
    {
        "id": 101,
        "code": "Module 101",
        "scheme": "MIT Haalbaarheid",
        "track": "MIT Haalbaarheid: Toets, Begroting & Afronding",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde / Loting (VOORAF)",
        "title": "Begroting €50.000 Opbouwen: Eigen Uren, Externe Advieskosten & Octrooicheck",
        "durationSec": 440,
        "durationLabel": "7:20",
        "estManualReadMin": 55,
        "teams": ["IT", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "MIT-Haalbaarheid-2026-RVO-Provincies.pdf & RVO Subsidiespelregels (Forfaitair vs. Integrale Kostensystematiek)",
        "legalBasis": "Kaderbesluit nationale EZK- en LNV-subsidies hoofdstuk 3 (subsidiabele kosten) & RNES § 3.4; RVO Regeling kostenbegroting",
        "context": {
            "policyWhy": "Veel ondernemers schatten een haalbaarheidsonderzoek te laag in op €15.000 of vullen de begroting met niet-subsidiabele posten zoals reguliere softwarelicenties, btw en kantoorkosten. Door eigen uren, externe adviezen, een professionele octrooicheck en een begrensde proefopstelling realistisch te structureren tot €50.000 benut je het maximum van €20.000 cash zonder onverwachte correcties achteraf.",
            "clientSignals": [
                "\"Wij maken een haalbaarheidsstudie van €50.000; mogen we het hele bedrag gewoon opvoeren tegen ons commerciële adviesuurtarief van €145 per uur?\" → NEE! Commerciële verkooptarieven zijn verboden; je gebruikt het vastgestelde forfaitaire uurtarief (veelal €60/uur) of de integrale kostensystematiek.",
                "\"De DGA werkt fulltime op zijn eigen DGA-salaris of heeft helemaal geen loonstrook in de eenmanszaak — mag hij uren schrijven?\" → Check het tariefstelsel van het loket! Bij het forfaitaire uurtarief (€60/uur) tellen ook uren van een DGA of zzp-eigenaar vaak mee als daadwerkelijk gemaakte en gelogde projecturen.",
                "\"Is €8.000 voor een octrooigemachtigde eigenlijk wel zinvol of zonde van het geld?\" → Juist heel slim! Een Freedom-to-Operate octrooicheck + Prior Art-onderzoek hoort bij de ≥60% studie en voorkomt jarenlange inbreukrisico's.",
                "\"We huren voor €18.000 een zuster-BV uit dezelfde holding in als externe adviseur\" → RODE VLAG! Transacties tussen verbonden ondernemingen mogen niet met winstopslag en worden scherp getoetst of geweigerd.",
                "\"Telt de 21% btw op de facturen van het marktonderzoeksbureau mee in de €50.000?\" → Alleen als de aanvrager geen recht heeft op btw-aftrek (zoals bij btw-vrijgestelde zorg); voor reguliere btw-plichtige mkb-ers is de begroting altijd exclusief btw.",
                "\"Kunnen we de aanschaf van een nieuwe MacBook of 3D-printer van €6.000 meenemen als proefopstelling?\" → Algemene kantoor- en standaardwerkplaatsapparatuur is niet subsidiabel; hooguit projectspecifieke afschrijving op unieke testapparatuur."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Optimale €50.000-begroting (68% studie / 32% test)",
                    "title": "Haalbaarheidsbegroting voor slimme warmtepomp-regelaar",
                    "sector": "Industrie / IT (18 fte)",
                    "investment": "Eigen uren studie: 320 uur × €60 = €19.200; Octrooicheck & FTO (extern): €6.800; Externe markt-/certificeringsadvies: €8.000; Proefopstelling (200 eigen uren × €60 = €12.000 + €4.000 testcomponenten) = €16.000",
                    "calculation": "Studie = €19.200 + €6.800 + €8.000 = €34.000 (68%). Proefopstelling = €16.000 (32%). Totaal = €50.000 ex btw → 40% subsidie = €20.000.",
                    "outcome": "Heldere, marktconforme opbouw die de ≥60%-drempel met 8% marge passeert en exact €20.000 oplevert."
                },
                {
                    "label": "Casus B — Btw-, kantoorkosten- en tariefcorrectie",
                    "title": "Foutief ingediende €50.000-begroting door onervaren startup",
                    "sector": "IT (4 fte)",
                    "investment": "Begroot: €10.000 commercieel uurtarief DGA (€125/u), €5.000 kantoorhuur/laptops, €25.000 externe app-bouwer incl. 21% btw, €10.000 Google Ads-test",
                    "calculation": "Afgekeurd: Google Ads (marketing = €0), btw (€4.339), kantoorhuur/laptops (€5.000), uurtarief naar €60 (€4.800 i.p.v. €10.000) én 100% app-bouw overtreedt 60%-studie-eis!",
                    "outcome": "Van de geclaimde €50.000 blijft vrijwel niets over → heropbouw vereist vóór indiening."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Commercieel uurtarief opvoeren of vergeten dat het forfaitair tarief all-in is",
                    "risk": "Wie €110/uur rekent én apart overhead/kantoorkosten opvoert, wordt bij de toets genadeloos teruggezet naar het forfaitaire tarief (veelal €60/uur) waardoor de totale begroting inzakt.",
                    "recovery": "Check vooraf de exacte tariefsystematiek van het regionale loket (forfaitair €60/u all-in of IKS) en reken de benodigde uren realistisch door."
                },
                {
                    "rank": "#2",
                    "title": "Facturen tussen gelieerde BV's of de eigen holding opvoeren als 'kosten derden'",
                    "risk": "Inkoop bij verbonden ondernemingen of aandeelhouders zonder onderbouwing tegen kostprijs (zonder winstmarge) wordt door loketten gezien als ontoelaatbare rondpompconstructie.",
                    "recovery": "Boek uren van eigen mensen direct in de aanvragende werkmaatschappij en schakel uitsluitend echte onafhankelijke derden in op basis van marktconforme offertes."
                },
                {
                    "rank": "#3",
                    "title": "Niet-subsidiabele algemene kosten zoals laptops, btw, reiskosten of marketing opnemen",
                    "risk": "Standaard bedrijfsmiddelen, verrekenbare btw, octrooiaanvraagkosten (let op: octrooi*onderzoek* mag wel, patent-*aanvraag/indieningsleges* vaak niet!) en reclame zijn uitgesloten.",
                    "recovery": "Schrap elke algemene overhead- of verkooppost en beperk externe offertes strikt tot haalbaarheidsonderzoek en proefopstellingsmaterialen."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Kostenmethodiek vaststellen", "detail": "Check bij het regionale loket of het forfaitaire uurtarief (veelal €60/u all-in) of IKS verplicht is voor eigen uren."},
                {"step": "2. Offertes externen opvragen", "detail": "Vraag vrijblijvende offertes aan voor FTO-octrooicheck, laboratoriumtest (TNO/kennisinstelling) en specialistische marktvalidatie."},
                {"step": "3. €50k begroting balanceren", "detail": "Combineer eigen uren en externe offertes naar ~€50.000 ex btw met minimaal 65% in de studiekolom."},
                {"step": "4. Tarief- & uitsluitingscheck", "detail": "Loop alle regels na op verboden posten: geen btw, geen marketing, geen gelieerde winstopslag en geen standaardlaptops."}
            ],
            "nlBestPractice": "Stuur klanten bij een €50.000-begroting altijd richting een professionele Freedom-to-Operate octrooicheck (€4.000–€8.000, evt. i.c.m. vooronderzoek via Octrooicentrum Nederland). Dat vult niet alleen het ≥60% studiebudget slim, maar voorkomt ook dat de klant innoveert op een al geoctrooieerde uitvinding.",
            "stackingLinks": [
                {"label": "Eerst de verplichte 60%-regel voor deze begroting borgen", "relation": "Combineren", "targetModuleId": 96},
                {"label": "Hoe de begrotingsregels werken bij grotere MIT R&D-projecten (IKS vs forfait)", "relation": "Vervolgstap", "targetModuleId": 111},
                {"label": "Eigen S&O-uren ook meenemen via WBSO Basis", "relation": "Combineren", "targetModuleId": 49}
            ]
        },
        "scenes": [
            {
                "title": "1. De anatomie van een €50.000 MIT-begroting",
                "durationSec": 75,
                "citation": "Kaderbesluit nationale EZK- en LNV-subsidies & MIT 2026",
                "spokenText": "Om de volle twintigduizend euro subsidie bij veertig procent binnen te halen, heb je precies vijftigduizend euro aan subsidiabele projectkosten nodig. Meer begroten mag, maar elke euro boven de vijftigduizend levert geen extra haalbaarheidssubsidie op. Een gezonde MIT-begroting leunt vrijwel altijd op vier bouwstenen: eigen onderzoeksuren, externe deskundigen zoals een octrooigemachtigde of marktonderzoeker, eventueel ingehuurde testfaciliteiten en tot slot verbruiksmaterialen voor een kleine proefopstelling.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Optimale opbouw naar €50.000 subsidiabele kosten",
                    "subheading": "Vier erkende kostencategorieën binnen het Kaderbesluit",
                    "items": [
                        {"label": "1. Eigen uren", "value": "€18k – €30k", "note": "Doorgaans €60/uur forfaitair (incl. indirecte kosten); 300–500 projecturen.", "tone": "primary"},
                        {"label": "2. Externe adviezen", "value": "€8k – €18k", "note": "Marktvalidatie, wetgevingsscan (CE/MDR/AI Act) en technische experts.", "tone": "success"},
                        {"label": "3. Octrooicheck (FTO)", "value": "€4k – €8k", "note": "Prior-art & Freedom-to-Operate scan bij onafhankelijk octrooibureau.", "tone": "warning"},
                        {"label": "4. Proefopstelling", "value": "€0 – €17,5k", "note": "Verbruiksmaterialen/specifieke testonderdelen (maximaal ≤40% totaal).", "tone": "neutral"}
                    ],
                    "callout": "Altijd exclusief btw (tenzij onderneming btw-vrijgesteld is). Kostensom €50.000 = €20.000 cash."
                }
            },
            {
                "title": "2. Eigen uren: Forfaitair uurtarief (€60) vs. IKS",
                "durationSec": 75,
                "citation": "RVO & Provinciale Uurtariefsystematiek 2026",
                "spokenText": "De grootste bron van begrotingsfouten is het uurtarief voor eigen personeel. Ondernemers vullen vaak hun commerciële factuurprijs van honderdtwintig euro in. Dat wordt direct geschrapt! Bij vrijwel alle regionale MIT-loketten geldt een standaard forfaitair uurtarief — in Nederland veelal zestig euro per uur — waarin directe loonkosten én algemene indirecte kosten zoals kantoor en computer al volledig zijn verdisconteerd. Het mooie daarvan: ook uren van een DGA of eenmanszaak-ondernemer kun je zonder ingewikkelde loonberekening tegen dat vaste tarief opvoeren.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Hoe reken je eigen uren correct uit?",
                    "subheading": "Commerciële uurtarieven zijn altijd verboden bij subsidiebegrotingen",
                    "items": [
                        {"label": "Forfaitair tarief (regio's)", "value": "€60 / uur (all-in)", "note": "Geen extra opslagen voor huisvesting of overhead bovenop dit tarief.", "tone": "primary"},
                        {"label": "DGA / Zelfstandige", "value": "Mag meedoen", "note": "Mits aantoonbaar uren geschreven in tijdregistratie op het project.", "tone": "success"},
                        {"label": "Winstopslag", "value": "Verboden", "note": "Commerciële adviestarieven (€110–€150/u) worden naar beneden gecorrigeerd.", "tone": "danger"},
                        {"label": "Urenadministratie", "value": "Per dag & taak", "note": "Per werknemer, datum, aantal uren en omschrijving binnen WP-studie/test.", "tone": "neutral"}
                    ],
                    "callout": "500 uur eigen onderzoek à €60 is al €30.000 — maar laat voldoende ruimte voor onafhankelijke externe validatie."
                }
            },
            {
                "title": "3. Externe advieskosten & de onmisbare Octrooicheck",
                "durationSec": 75,
                "citation": "Octrooicentrum Nederland & MIT Studiekosten",
                "spokenText": "Waarom is een externe octrooicheck zo'n gouden greep in je begroting? Ten eerste vraagt een serieuze haalbaarheidsstudie om objectiviteit; je kunt niet alleen je eigen vlees keuren. Een octrooigemachtigde voert een Prior Art- en Freedom-to-Operate onderzoek uit voor vier- tot achtduizend euro en toetst of je straks niet tegen een patentmuur aanloopt. Let wel op een subtiel juridisch verschil: het octrooionderzoek zelf is subsidiabel als studie, maar de leges om later een patent in te dienen of te registreren meestal niet!",
                "slide": {
                    "type": "rules-list",
                    "heading": "Externe inhuur: Wat wel en wat niet?",
                    "subheading": "Onafhankelijke bewijslast versterkt zowel begroting als onderzoek",
                    "items": [
                        {"label": "Octrooionderzoek (FTO)", "value": "Wel subsidiabel", "note": "Onderzoek naar bestaande patenten en inbreukrisico door gemachtigde.", "tone": "success"},
                        {"label": "Octrooiaanvraag / leges", "value": "Meestal uitgesloten", "note": "Het daadwerkelijk aanvragen/verdedigen van een octrooi valt buiten MIT Haalbaarheid.", "tone": "danger"},
                        {"label": "Kennisinstelling / TNO", "value": "Wel subsidiabel", "note": "Inhuur van labtesten, meetrapporten of onafhankelijke haalbaarheidsvalidatie.", "tone": "primary"},
                        {"label": "Gelieerde zuster-BV", "value": "Risico / Geen marge", "note": "Inhuur bij verbonden entiteit mag niet tegen commercieel tarief met winstopslag.", "tone": "warning"}
                    ],
                    "callout": "Laat externe bureaus vóór indiening altijd een vrijblijvende offerte onder opschortende voorwaarde sturen als bijlage/onderbouwing."
                }
            },
            {
                "title": "4. Voorbeeld doorrekening: Van 0 naar €50.000",
                "durationSec": 70,
                "citation": "Praktijkmodel Advieskantoor MIT 2026",
                "spokenText": "Kijk mee naar een concreet rekenvoorbeeld voor een warmtepomp-ontwikkelaar met achttien fte. Voor de studie begroot hij driehonderdtwintig eigen uren à zestig euro, dat is negentienduizend tweehonderd euro. Daarbij komen zesduizend achthonderd euro voor een FTO-octrooiscan en achtduizend euro voor externe certificerings- en marktvalidatie. Samen vierendertigduizend euro studie, oftewel achtenzestig procent. Voor de proefopstelling plant hij tweehonderd uren à zestig euro plus vierduizend euro aan testcomponenten: zestienduizend euro. Totaal exact vijftigduizend euro!",
                "slide": {
                    "type": "case-math",
                    "heading": "Modelbegroting €50.000 — Perfect in balans (68/32)",
                    "subheading": "Gecombineerde kracht van eigen team, octrooigemachtigde en labtest",
                    "items": [
                        {"label": "Studie — Eigen uren (320u)", "value": "€19.200", "note": "320 uur × €60 forfaitair voor architectuur-, risico- en ketenanalyse.", "tone": "primary"},
                        {"label": "Studie — FTO & Extern advies", "value": "€14.800", "note": "€6.800 FTO-octrooiscan + €8.000 markt-/certificeringsstudie (samen 68%).", "tone": "success"},
                        {"label": "Proefopstelling (200u + mat.)", "value": "€16.000", "note": "200 uur × €60 (€12.000) + €4.000 testcomponenten (32% ≤ 40% grens).", "tone": "neutral"},
                        {"label": "Totaal & MIT Cash (40%)", "value": "€50k → €20.000", "note": "Maximale benutting met ingebouwde 8%-buffer boven de 60%-eis.", "tone": "success"}
                    ],
                    "callout": "Let op: bij regionale verordeningen met 35% of een vast bedrag van €20.000 schaal je de totale kosten naar boven (bijv. €57.200)!"
                }
            },
            {
                "title": "5. Verboden kostenposten die direct worden geschrapt",
                "durationSec": 70,
                "citation": "Kaderbesluit EZK- en LNV-subsidies & Controlelijst",
                "spokenText": "Welke kostenposten moet je direct uit het eerste kladje van de ondernemer strepen? Op nummer één: verrekenbare btw. Op nummer twee: reguliere kantoorhuur, laptops, kantoorkosten en abonnementen op standaardsoftware — die zitten al in het forfaitaire uurtarief. Op nummer drie: Google Ads, beursbezoek en verkoopbrochures, want marketing is nooit subsidiabel. En op nummer vier: doorbelasting met winstmarge vanuit een persoonlijke holding of zusterbedrijf. Die haal je er meteen uit.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Niet-subsidiabele kosten in MIT Haalbaarheid",
                    "subheading": "Streep deze vier posten altijd vóór indiening uit de begroting",
                    "items": [
                        {"label": "#1 Verrekenbare btw & laptops", "value": "Dubbeltelling / Fiscaal", "note": "Btw vordert de ondernemer terug; kantoor/IT zit al in het forfaitaire tarief.", "tone": "danger"},
                        {"label": "#2 Marketing & beurzen", "value": "Commercieel", "note": "Advertenties, websites en verkoopreizen horen nooit in een innovatieonderzoek.", "tone": "danger"},
                        {"label": "#3 Gelieerde facturen + winst", "value": "Onzakelijk", "note": "Onderling factureren met winstopslag tussen zuster-BV's wordt geschrapt.", "tone": "warning"}
                    ],
                    "callout": "Beter een zuivere begroting van €44.000 zonder ruis dan een opgeblazen €50.000-begroting vol geschrapte posten."
                }
            },
            {
                "title": "6. Praktische begrotingschecklist voor adviseurs",
                "durationSec": 75,
                "citation": "Subvention Academy Kwaliteitsprotocol MIT",
                "spokenText": "Tot slot de vier stappen voor een vlekkeloze begroting. Check eerst bij het bevoegde provinciale loket het exacte uurtarief — bijvoorbeeld zestig euro forfaitair — en check of het loket veertig procent, vijfendertig procent of een vast bedrag hanteert. Verzamel daarna vrijblijvende offertes van een octrooigemachtigde en externe adviseurs. Zorg ten derde voor een heldere vijfenzestig-vijfendertig verhouding tussen studie en proefopstelling. En koppel elke kostenregel één-op-één aan een concreet werkpakket.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Staps Begrotingsopbouw vóór Indiening",
                    "subheading": "Realistisch, transparant en bestand tegen vaststellingscontrole",
                    "items": [
                        {"label": "1. Regiotarief checken", "value": "€60 forfait / IKS", "note": "Verifieer het uurtarief en percentage/vast bedrag in de lokale regeling.", "tone": "primary"},
                        {"label": "2. FTO & Advies offertes", "value": "Marktconform", "note": "Vraag vrijblijvende offertes onder voorbehoud aan voor onafhankelijke toetsing.", "tone": "success"},
                        {"label": "3. 65/35-verhouding", "value": "Veilige buffer", "note": "Houd de totale kosten rond €50.000 met ≥65% in studiewerkpakketten.", "tone": "warning"},
                        {"label": "4. WP-koppeling", "value": "1-op-1 match", "note": "Laat elke uur- en kostenpost direct aansluiten bij het tekstuele projectplan.", "tone": "neutral"}
                    ],
                    "callout": "Een begroting en projectplan zijn één tweeling: elk begroot uur moet herleidbaar zijn naar een concrete onderzoeksvraag."
                }
            }
        ],
        "quiz": [
            {
                "question": "Mag een mkb-bedrijf zijn eigen medewerkers in een MIT Haalbaarheidsbegroting opvoeren tegen het commerciële adviestarief van €130 per uur?",
                "options": [
                    "Ja, als het bedrijf dat tarief normaal ook aan klanten factureert",
                    "Nee, commerciële verkooptarieven met winstopslag zijn niet subsidiabel; je rekent met het vastgestelde forfaitaire uurtarief (veelal €60/u) of IKS",
                    "Alleen voor medewerkers met een universitair diploma",
                    "Ja, mits de accountant daarvoor een verklaring tekent"
                ],
                "correct": 1,
                "explanation": "Subsidiebegrotingen staan geen winstopslag op eigen werk toe. Loketten hanteren een forfaitair uurtarief (veelal €60/uur all-in) of de integrale kostensystematiek.",
                "citation": "Kaderbesluit nationale EZK- en LNV-subsidies"
            },
            {
                "question": "Hoe verhoudt een octrooionderzoek (FTO / Prior Art) zich tot octrooiaanvraagkosten binnen de MIT Haalbaarheidsbegroting?",
                "options": [
                    "Zowel octrooionderzoek als octrooiaanvraagleges zijn 100% uitgesloten",
                    "Het octrooionderzoek (FTO/Prior Art) is een kernonderdeel van de ≥60% haalbaarheidsstudie; leges voor een daadwerkelijke octrooiaanvraag vallen er doorgaans buiten",
                    "Alleen octrooiaanvraagleges zijn subsidiabel, geen onderzoek",
                    "Beide kosten vallen verplicht onder de ≤40% proefopstelling"
                ],
                "correct": 1,
                "explanation": "Onderzoeken of er bestaande octrooien in de weg liggen (FTO/Prior Art) is onderdeel van de haalbaarheidsstudie; het formeel deponeren of verdedigen van een patent hoort niet in MIT Haalbaarheid.",
                "citation": "MIT Haalbaarheid Voorwaarden"
            },
            {
                "question": "Wanneer mag de 21% btw op een externe adviesfactuur wél worden meegenomen in de €50.000 MIT-begroting?",
                "options": [
                    "Altijd, omdat elke factuur inclusief btw wordt betaald",
                    "Uitsluitend wanneer de aanvragende ondernemer kan aantonen dat de btw niet verrekenbaar of compensabel is (zoals in sommige vrijgestelde zorgsectoren)",
                    "Alleen als het factuurbedrag lager is dan €5.000",
                    "Nooit, zelfs niet bij btw-vrijgestelde ondernemingen"
                ],
                "correct": 1,
                "explanation": "Verrekenbare btw is nooit een kostenpost voor de ondernemer en daarom niet subsidiabel. Alleen niet-verrekenbare btw mag worden opgevoerd.",
                "citation": "Kaderbesluit EZK/LNV Subsidiabele Kosten"
            },
            {
                "question": "Wat gebeurt er als een ondernemer naast het forfaitaire uurtarief van €60/uur ook €4.000 voor reguliere kantoorhuur en standaardlaptops begroot?",
                "options": [
                    "De laptops worden goedgekeurd onder de proefopstelling",
                    "Deze algemene indirecte kosten worden geschrapt omdat zij al in het all-in forfaitaire uurtarief zitten en geen projectspecifieke proefopstelling zijn",
                    "Het uurtarief stijgt dan automatisch naar €75/uur",
                    "De btw over de huur wordt vergoed"
                ],
                "correct": 1,
                "explanation": "Het forfaitaire uurtarief van €60/uur is inclusief indirecte kosten zoals huisvesting, kantoor en standaard werkplek-IT. Extra opvoeren daarvan leidt tot dubbeltelling en afkeuring.",
                "citation": "Subsidieregels Forfaitair Uurtarief"
            },
            {
                "question": "Waarom is het inhuren van een verbonden zuster-BV tegen een commercieel consultancy-tarief in een MIT-begroting problematisch?",
                "options": [
                    "Omdat facturen van zuster-BV's altijd een lager btw-tarief hebben",
                    "Omdat onderlinge facturatie tussen gelieerde ondernemingen niet met winstopslag subsidiabel is en streng wordt getoetst als verkapte eigen uren",
                    "Omdat een zuster-BV geen KvK-nummer heeft",
                    "Het is juist verplicht om eerst een zuster-BV in te huren"
                ],
                "correct": 1,
                "explanation": "Transacties binnen gelieerde ondernemingen mogen geen winstmarge bevatten; het loket vereist kostprijsonderbouwing of urenboeking bij de aanvrager zelf.",
                "citation": "RVO & Provinciale Begrotingsregels"
            },
            {
                "question": "Wat is een belangrijk voordeel van €60/uur forfaitair tarief voor een DGA of eenmanszaak zonder reguliere loonstrook?",
                "options": [
                    "Dat zij geen enkele urenregistratie meer hoeven bij te houden",
                    "Dat zij gemaakte eigen onderzoeksuren eenvoudig en eenduidig tegen het vaste forfaitaire tarief kunnen opvoeren mits gelogd",
                    "Dat zij automatisch 100% voorschot ontvangen zonder vaststelling",
                    "Dat zij ook weekendtoeslagen mogen optellen boven de €60"
                ],
                "correct": 1,
                "explanation": "Waar werkelijke loonkosten voor een ondernemer zonder klassiek dienstverband lastig zijn te berekenen, biedt het forfaitaire uurtarief van €60 een heldere grondslag voor gelogde eigen projecturen.",
                "citation": "Provinciale Forfaitaire Uurtariefregels"
            }
        ],
        "onePager": [
            {"title": "Doelbedrag €50.000", "body": "Bij 40% subsidie levert €50.000 subsidiabele kosten ex btw exact het maximum van €20.000 cash op."},
            {"title": "Forfaitair Uurtarief", "body": "Veelal €60/uur all-in (direct loon + indirecte kosten); ook toepasbaar voor aantoonbare uren van een DGA."},
            {"title": "Octrooicheck (FTO)", "body": "Prior-art en Freedom-to-Operate scan (€4k–€8k) is een ijzersterke studiepost (aanvraagleges patent zelf vaak niet)."},
            {"title": "Externe Adviezen", "body": "Labtesten, norm- en certificeringsadvies (CE/MDR/AI Act) en marktonderzoek onderbouwen de aanvraag objectief."},
            {"title": "Geen Btw / Overhead", "body": "Verrekenbare btw, kantoorhuur, standaardlaptops en marketingkosten (Google Ads/beurzen) worden geschrapt."},
            {"title": "Gelieerde Inhuur", "body": "Vermijd commerciële facturen vanuit zuster-BV's of holdings; gebruik alleen onafhankelijke marktconforme derden."},
            {"title": "65/35-Verdeling", "body": "Zorg dat eigen uren + externe studie samen minstens 65% vormen en de proefopstelling max. 35%."},
            {"title": "1-op-1 Werkpakketten", "body": "Koppel elke begrotingsregel rechtstreeks aan de activiteiten en urencodes in het haalbaarheidsplan."}
        ]
    },
    {
        "id": 102,
        "code": "Module 102",
        "scheme": "MIT Haalbaarheid",
        "track": "MIT Haalbaarheid: Toets, Begroting & Afronding",
        "level": "Specialist",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde / Loting (VOORAF)",
        "title": "Sterk Haalbaarheidsplan Schrijven: Technische, Economische & Juridische Risico's",
        "durationSec": 465,
        "durationLabel": "7:45",
        "estManualReadMin": 68,
        "teams": ["IT", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Model Projectplan MIT Haalbaarheid 2026 (SNN, Stimulus, Provincies) & Beoordelingskader RVO",
        "legalBasis": "RNES § 3.4 art. 3.4.3 & 3.4.4; Algemene groepsvrijstellingsverordening (EU) 651/2014 art. 2 punt 87 (haalbaarheidsstudie)",
        "context": {
            "policyWhy": "Zelfs als een aanvraag de dag-1 loting wint, volgt er een inhoudelijke en financieel-technische beoordeling door adviseurs van de provincie of uitvoeringsorganisatie. Wie een oppervlakkige verkoopbrochure inlevert zonder expliciete technische, economische en juridische onderzoeksvragen of go/no-go criteria, riskeert alsnog een inhoudelijke afwijzing na gunstige loting.",
            "clientSignals": [
                "\"We plakken gewoon onze commerciële pitchdeck en bedrijfsplan in het projectplan-format, dat leest lekker weg!\" → FATAAL! Een verkoopverhaal overtuigt juist dat het idee al 'af' is en geen onderzoeksvragen meer heeft.",
                "\"Ons idee is 100% zeker dat het werkt; we hebben eigenlijk geen risico's\" → Rode vlag voor de beoordelaar! Zonder serieuze technische of economische onzekerheden is er geen R&D-haalbaarheid nodig.",
                "\"Hoe gedetailleerd moet de IP- en wetgevingsparagraaf zijn bij een AI- of medtech-studie?\" → Heel concreet: benoem specifieke normen (EU AI Act hoog-risico, MDR klasse IIa, AVG, CE) én hoe je de FTO-octrooicheck aanpakt.",
                "\"Hoeveel pagina's moet een goed MIT Haalbaarheidsplan ongeveer zijn?\" → Volg strikt het verplichte modelformat (vaak 6–10 pagina's): helder, feitelijk en zonder wollige herhaling.",
                "\"Moeten we nu al een volledig consortium hebben voor de vervolgfase?\" → Nee, maar een concrete inventarisatie van beoogde ontwikkel- en ketenpartners als onderdeel van de studie scoort uitstekend.",
                "\"Wat zijn goede go/no-go beslispunten aan het einde van het projectplan?\" → Kwantitatieve drempels zoals: '<5% foutmarge bij 60°C', 'kostprijs ≤ €180/unit bij 1.000 stuks' en 'geen blokkerend FTO-octrooi in EU/VS'."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Specialistisch 3-pijlerplan (Goedgekeurd)",
                    "title": "Haalbaarheidsplan enzymatische recycling van gemengd polyesterafval",
                    "sector": "Industrie / Circulaire Chemie (31 fte)",
                    "investment": "€50.000 haalbaarheidsproject (68% studie / 32% lab-reactortest), ingediend bij Stimulus Zuid",
                    "calculation": "Plan formuleert 3 meetbare risico's: (1) Technisch: enzymstabiliteit bij pH 5–7 en 55°C (go/no-go ≥85% depolymerisatie binnen 6u); (2) Economisch: kostprijs gerecycled monomeer ≤115% van virgin PET; (3) Juridisch: FTO op 4 basispatenten + REACH-registratieplicht.",
                    "outcome": "Direct goedgekeurd bij inhoudelijke toetsing na loting (€20.000); plan dient als blauwdruk voor MIT R&D."
                },
                {
                    "label": "Casus B — Afgewezen 'Pitchdeck-plan' zonder onderzoeksvraag",
                    "title": "Herschrijfcase B2B-platform dat afwijzing riskeerde door te stellige taal",
                    "sector": "IT (14 fte)",
                    "investment": "€48.000 aanvraag voor nieuw federatief data-deelplatform in de bouwlogistiek",
                    "calculation": "Concept v1 beweerde: 'Het platform werkt sneller en wordt door 500 bedrijven gekocht' (0 risico's). Concept v2 benoemde latency-knelpunt bij versleutelde edge-queries, kostenmodel per API-call en EU Data Act / AVG-aansprakelijkheid.",
                    "outcome": "Door van verkooptaal naar toetsbare onderzoekshypothesen om te schakelen wordt het project wél erkend als echte TRL 3–4 haalbaarheidsstudie (€19.200)."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Een jubelverhaal schrijven in plaats van kritische onderzoekshypothesen en risico's",
                    "risk": "Beoordelaars wijzen projecten af als blijkt dat de aanvrager vooral 'wil bouwen wat hij al zeker weet', omdat het financiële/technische risico en kennisgat dan ontbreken.",
                    "recovery": "Draai elke bewering om naar een onderzoeksvraag: niet 'onze sensor werkt accuraat', maar 'wij onderzoeken of drift onder 2% blijft bij 95% luchtvochtigheid'."
                },
                {
                    "rank": "#2",
                    "title": "Juridische en regulatoire haalbaarheid (FTO, AI Act, MDR, vergunningen) vergeten",
                    "risk": "Veel technici schrijven 80% over techniek en 20% over markt, en vergeten IP- en regelgevingsrisico's — terwijl juist die vaak leiden tot het stopzetten van R&D.",
                    "recovery": "Neem altijd een dedicated werkpakket of subparagraaf op voor (a) FTO/octrooien en (b) specifieke wet- en regelgeving (CE, MDR, AI Act, REACH, PFAS, etc.)."
                },
                {
                    "rank": "#3",
                    "title": "Vage werkpakketten zonder deliverables, urenkoppeling en go/no-go criteria",
                    "risk": "Als werkpakket-titels en resultaten te abstract zijn ('onderzoek doen naar markt en techniek'), is bij vaststelling niet toetsbaar of de studie is geslaagd als inspanningsproject.",
                    "recovery": "Geef elk werkpakket een SMART-oplevering (bijv. FTO-rapport, testmatrix, kostprijsmodel) en sluit af met expliciete kwantitatieve go/no-go criteria."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Risico-interview met CTO/DGA", "detail": "Vraag door op waar het idee technisch kan falen, waar de kostprijs knelt en welke wetten of patenten in de weg kunnen zitten."},
                {"step": "2. State-of-the-art benchmark", "detail": "Beschrijf het vertrekpunt ten opzichte van huidige technieken en maak het innovatieve kennisgat meetbaar."},
                {"step": "3. Drie-pijler werkpakketten", "detail": "Bouw WP1 (Technisch & Proefopstelling), WP2 (Economisch & Keten/Partners) en WP3 (Juridisch/IP & Go/No-Go besluitvorming)."},
                {"step": "4. Kwantitatieve Go/No-Go toets", "detail": "Definieer 3 tot 5 harde meetwaarden die aan het eind van de 12 maanden bepalen of het bedrijf doorpakt naar MIT R&D."}
            ],
            "nlBestPractice": "Een toptip bij het schrijven van een MIT Haalbaarheidsplan: gebruik een 'Risico → Onderzoeksvraag → Methode → Go/No-Go drempel'-tabel voor de drie dimensies (Technisch, Economisch, Juridisch). Beoordelaars zien dan in 30 seconden dat dit geen verkapte bouwopdracht maar een volwassen haalbaarheidsstudie is.",
            "stackingLinks": [
                {"label": "Hoe je de 60/40-werkpakketten onderbouwt in de €50.000-begroting", "relation": "Combineren", "targetModuleId": 101},
                {"label": "Hoe de KIA-missie en sleuteltechnologie strategisch verankerd worden", "relation": "Combineren", "targetModuleId": 97},
                {"label": "Het haalbaarheidsplan omzetten in een winnend MIT R&D-tenderplan", "relation": "Vervolgstap", "targetModuleId": 109}
            ]
        },
        "scenes": [
            {
                "title": "1. De omslag van pitchdeck naar haalbaarheidsplan",
                "durationSec": 75,
                "citation": "Model Projectplan MIT Haalbaarheid 2026",
                "spokenText": "Een goed subsidieplan voor MIT Haalbaarheid leest totaal anders dan een investeringspitch voor een bank of venture capitalist. In een investeerderspitch benadruk je dat je technologie geweldig is en zeker gaat slagen. Doe je dat in een MIT-aanvraag, dan denkt de provinciebeoordelaar meteen: blijkbaar is de techniek al bewezen en heb je helemaal geen haalbaarheidsstudie meer nodig! In een sterk MIT-plan zet je dus juist de onzekerheden, knelpunten en kritische onderzoeksvragen in de schijnwerpers.",
                "slide": {
                    "type": "signals",
                    "heading": "Investeerderspitch vs. Sterk MIT Haalbaarheidsplan",
                    "subheading": "Waarom 'zekerheid claimen' leidt tot inhoudelijke afwijzing",
                    "items": [
                        {"label": "Pitchdeck-taal (Fout)", "value": "\"Het werkt al\"", "note": "Claimt bewezen succes; geeft beoordelaar het idee van reguliere uitrol.", "tone": "danger"},
                        {"label": "MIT-taal (Goed)", "value": "\"Onzekerheid X toetsen\"", "note": "Benoemt welk technisch/economisch probleem onopgelost is en hoe je dat meet.", "tone": "success"},
                        {"label": "Doel projectplan", "value": "Go / No-Go besluit", "note": "Bewijst dat onderzoek nodig is vóór een risicovolle R&D-investering.", "tone": "primary"}
                    ],
                    "callout": "Schrijf nooit 'wij gaan het nieuwe systeem bouwen', maar 'wij onderzoeken of architectuur X onder grenswaarde Y haalbaar is'."
                }
            },
            {
                "title": "2. Pijler 1: Technische risico's & state-of-the-art",
                "durationSec": 80,
                "citation": "RVO & Provinciaal Beoordelingskader Techniek",
                "spokenText": "De eerste pijler van het haalbaarheidsplan is de technische haalbaarheid. Begin met de internationale state-of-the-art: wat kunnen bestaande producten of algoritmen vandaag al, en waarom lossen die het probleem nog niet op? Benoem vervolgens twee of drie heel specifieke technische faalrisico's. Bijvoorbeeld bij chemie de enzymstabiliteit bij hogere temperaturen, of bij software de rekenvertraging bij versleutelde data. Koppel aan elk risico exact welke literatuurstudie of labproefopstelling in de begroting dat vraagstuk beantwoordt.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Pijler 1: Technische Haalbaarheid scherp formuleren",
                    "subheading": "Van state-of-the-art naar toetsbare technische kernvragen",
                    "items": [
                        {"label": "State-of-the-art", "value": "Technisch gat", "note": "Toon concreet waarom bestaande oplossingen uit de markt fysiek/digitaal tekortschieten.", "tone": "primary"},
                        {"label": "Technische knelpunten", "value": "2–3 kernrisico's", "note": "Bijv. nauwkeurigheid, warmte-afvoer, levensduur, latentie of materiaalcompatibiliteit.", "tone": "warning"},
                        {"label": "Toetsmethode", "value": "Studie + bench-test", "note": "Leg uit hoe literatuur, simulaties en max. 40% proefopstelling de risico's testen.", "tone": "success"}
                    ],
                    "callout": "Wees niet bang om echte technische twijfels te benoemen — juist daarvoor bestaat een haalbaarheidsstudie!"
                }
            },
            {
                "title": "3. Pijler 2: Economische risico's, kostprijs & ketenpartners",
                "durationSec": 80,
                "citation": "AGVV Haalbaarheidsdefinitie & Businesscase-eisen",
                "spokenText": "Technisch briljant maar onbetaalbaar betekent commercieel kansloos. Daarom eist MIT Haalbaarheid als tweede pijler een gedegen onderzoek naar de economische haalbaarheid. Wat onderzoek je hierin? Denk aan de haalbare eenheidskostprijs bij schaalvergroting, de bereidheid tot betalen in de markt, terugverdientijden bij de eindklant, afhankelijkheid van schaarse grondstoffen en — heel belangrijk voor het vervolgtraject — welke strategische mkb-partners of toeleveranciers je nodig hebt voor een latere R&D-fase.",
                "slide": {
                    "type": "case-math",
                    "heading": "Pijler 2: Economische Haalbaarheid & Partnerverkenning",
                    "subheading": "Bewijs dat het onderzoek niet stopt bij een leuk labexperiment",
                    "items": [
                        {"label": "Kostprijsdoel", "value": "Target Costing", "note": "Toetsen of de nieuwe techniek bij seriegrootte onder de marktprijs blijft.", "tone": "primary"},
                        {"label": "Adoptie & ROI", "value": "Klantwaarde", "note": "Onderzoek naar terugverdientijd, overstapdrempels en betalingsbereidheid.", "tone": "success"},
                        {"label": "Keten & Partners", "value": "Opmaat MIT R&D", "note": "Inventariseer welke onafhankelijke mkb-partners nodig zijn in de vervolgfase.", "tone": "warning"}
                    ],
                    "callout": "Een partnerinventarisatie als onderdeel van de studie slaat meteen de brug naar de volgende trede: MIT R&D-samenwerking."
                }
            },
            {
                "title": "4. Pijler 3: Juridische & regulatoire risico's (IP, AI Act, MDR)",
                "durationSec": 80,
                "citation": "FTO, CE-normering, EU AI Act & MDR Praktijk",
                "spokenText": "De vaakst vergeten maar voor specialisten onmisbare derde pijler is de juridische en regulatoire haalbaarheid. Stel dat een medtech-bedrijf een prachtige sensor ontwikkelt, maar pas na een half miljoen euro R&D ontdekt dat een Amerikaans bedrijf het basisoctrooi bezit of dat de Europese Medical Device Regulation drie jaar klinische validatie vereist. Neem daarom in het projectplan altijd een Freedom-to-Operate octrooicheck én een analyse van relevante wetgeving op, zoals de AI Act, AVG, REACH of CE-markering.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Pijler 3: Juridische & Regulatoire Risico-analyse",
                    "subheading": "Voorkom onoverkomelijke patentmuren of vergunningsblokkades",
                    "items": [
                        {"label": "Intellectueel Eigendom", "value": "FTO & Prior Art", "note": "Toets vrijheid van handelen (geen inbreuk) én eigen octrooieerbaarheid.", "tone": "primary"},
                        {"label": "Productwetgeving", "value": "CE / MDR / REACH", "note": "Breng certificeringseisen, doorlooptijden en testen vroegtijdig in kaart.", "tone": "warning"},
                        {"label": "Data & AI-regels", "value": "AVG & EU AI Act", "note": "Onderzoek risicoclassificatie, trainingsdata-rechten en transparantie-eisen.", "tone": "success"}
                    ],
                    "callout": "Juist bij AI-, medtech- en chemietrajecten is de juridische toets vaak even bepalend voor go/no-go als de techniek."
                }
            },
            {
                "title": "5. Werkpakketten, deliverables & kwantitatieve Go/No-Go criteria",
                "durationSec": 75,
                "citation": "Projectplanstructuur SNN / Stimulus / Provincies",
                "spokenText": "Hoe giet je deze drie pijlers in strakke werkpakketten? Gebruik bij voorkeur vier overzichtelijke werkpakketten: WP1 Technisch & Literatuuronderzoek, WP2 Optionele Proefopstelling van maximaal vijfendertig procent, WP3 Economische & Ketenverkenning, en WP4 Juridische IP-scan en Eindrapportage. Sluit af met keiharde kwantitatieve go/no-go criteria: bijvoorbeeld minimaal vijfentachtig procent omzettingsrendement in het lab, een verwachte kostprijs onder de marktbenchmark en nul blokkerende EU-octrooien.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Ideale 4-Werkpakkettenstructuur met Go/No-Go Beslismatrix",
                    "subheading": "Helder voor beoordelaars én waterdicht bij urencontrole",
                    "items": [
                        {"label": "WP1: Technisch Onderzoek", "value": "Studie (≥60% deel)", "note": "Literatuur, ontwerpalternatieven & risicoanalyse → Tech-rapport.", "tone": "primary"},
                        {"label": "WP2: Proefopstelling", "value": "Max. 35% (≤40%)", "note": "Kleinschalige bench-/data-validatie van 1–2 technische risico's → Meetdataset.", "tone": "warning"},
                        {"label": "WP3: Economie & Partners", "value": "Studie (≥60% deel)", "note": "Kostprijsmodel, marktomvang & R&D-partnerverkenning → Businesscase.", "tone": "success"},
                        {"label": "WP4: IP, Wetgeving & Go/No-Go", "value": "Studie (≥60% deel)", "note": "FTO-octrooicheck, AI Act/CE-scan & geïntegreerd eindbesluit.", "tone": "neutral"}
                    ],
                    "callout": "Elk werkpakket levert één concreet tastbaar document of dataset op — dat vereenvoudigt ook de vaststelling enorm."
                }
            },
            {
                "title": "6. Eindredactie: Drie valkuilen vóór verzending",
                "durationSec": 75,
                "citation": "Kwaliteitschecklist Subsidieadviseur MIT",
                "spokenText": "Voordat je het haalbaarheidsplan uploadt, check je drie redactieregels. Eén: komen alle uren en externe offertes uit de begroting exact terug in de werkpakketten van het projectplan? Twee: blijft de lengte netjes binnen het voorgeschreven modelformat zonder ongevraagde bijlagen die de beoordelaar negeert? En drie: eindigt de samenvatting helder met waarom dit onderzoek nodig is om later al dan niet te besluiten tot een grote innovatie-investering? Dan staat er een dijk van een plan.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top 3 Schrijfvalkuilen bij het Haalbaarheidsplan",
                    "subheading": "Laatste redactiecheck vóór indiening in het portaal",
                    "items": [
                        {"label": "#1 Plan ≠ Begroting", "value": "Mismatch uren", "note": "Uren of adviseurs in de begroting die ontbreken in de WP-tekst wekken argwaan.", "tone": "danger"},
                        {"label": "#2 Te veel jargon / vaagheid", "value": "Onleesbaar", "note": "Beoordelaars zijn breed technisch onderlegd: leg het kernprobleem helder uit.", "tone": "warning"},
                        {"label": "#3 Geen eindbeslissing", "value": "Open einde", "note": "Vermeld expliciet welke kwantitatieve drempels tot 'go' of 'no-go' leiden.", "tone": "primary"}
                    ],
                    "callout": "Een helder geschreven plan van 7 pagina's met scherpe cijfers wint het altijd van 25 pagina's vage vaktaal."
                }
            }
        ],
        "quiz": [
            {
                "question": "Waarom werkt een enthousiast commercieel pitchdeck ('dit product gaat de markt veroveren en werkt gegarandeerd') averechts bij een MIT Haalbaarheidsplan?",
                "options": [
                    "Omdat het plan dan te kort is",
                    "Omdat beoordelaars daardoor concluderen dat de technische/economische haalbaarheid al vaststaat en subsidie dus niet nodig is",
                    "Omdat een pitchdeck alleen mag worden gebruikt bij MIT R&D AI",
                    "Omdat een provincie geen pdf-bestanden accepteert"
                ],
                "correct": 1,
                "explanation": "Een haalbaarheidsstudie financiert het wegnemen van onzekerheid vóór de ontwikkelbeslissing. Claimen dat alles al zeker is ondergraaft de noodzaak van onderzoek.",
                "citation": "Beoordelingskader MIT Haalbaarheid"
            },
            {
                "question": "Welke drie risicodimensies behoren samen de kern te vormen van een specialistisch MIT Haalbaarheidsplan?",
                "options": [
                    "Marketingrisico's, HR-verlofplanning en huisvestingsrisico's",
                    "Technische haalbaarheid/risico's, economische haalbaarheid/kostprijs en juridische/IP/regulatoire risico's",
                    "Aandelenkoersen, btw-tarieven en beurskoersen",
                    "Alleen het wervingsplan voor stagiairs"
                ],
                "correct": 1,
                "explanation": "Een volwaardig haalbaarheidsplan onderzoekt de technische werking, het economisch verdienmodel/kostprijs en de juridische/IP/normeringsrandvoorwaarden.",
                "citation": "Model Projectplan MIT Haalbaarheid"
            },
            {
                "question": "Wat is een voorbeeld van een sterk kwantitatief Go/No-Go criterium in het haalbaarheidsplan?",
                "options": [
                    "\"Het team heeft er aan het eind van het jaar een goed gevoel bij\"",
                    "\"De kostprijs bij 1.000 stuks blijft ≤ €180/stuk, meetfout blijft <2% bij 60°C en de FTO-scan toont geen blokkerend EU-octrooi\"",
                    "\"We hebben ten minste tien LinkedIn-berichten gepost\"",
                    "\"Alle ingehuurde adviseurs hebben hun factuur betaald gekregen\""
                ],
                "correct": 1,
                "explanation": "Meetbare technische, financiële en juridische drempelwaarden (KPI's) maken het onderzoek objectief toetsbaar en ondersteunen een zakelijke go/no-go beslissing.",
                "citation": "Subvention Academy Kwaliteitsprotocol"
            },
            {
                "question": "Waarom hoort een inventarisatie van mogelijke toekomstige R&D-partners uitstekend thuis in het haalbaarheidsplan?",
                "options": [
                    "Omdat je bij MIT Haalbaarheid al verplicht een getekende samenwerkingsovereenkomst moet bijvoegen",
                    "Omdat verkennen wie complementaire technologie bezit onderdeel is van haalbaarheid (AGVV) en direct de opstap vormt naar een MIT R&D-consortium",
                    "Omdat een partner de helft van de €20.000 moet terugbetalen",
                    "Alleen als die partner een universiteit uit het buitenland is"
                ],
                "correct": 1,
                "explanation": "Partnerinventarisatie voor vervolgontwikkeling is expliciet passend binnen een haalbaarheidsstudie en legt een natuurlijke brug naar een latere MIT R&D-aanvraag.",
                "citation": "MIT Haalbaarheid Voorwaarden"
            },
            {
                "question": "Welke fout in de werkpakkettenstructuur levert bij controle achteraf de grootste problemen op?",
                "options": [
                    "Vier heldere werkpakketten gebruiken met per werkpakket één concreet opleverproduct",
                    "Begrotingscijfers of externe adviseurs opnemen die nergens in de werkpakketten van het projectplan zijn beschreven, of vage verzamelpakketten zonder deliverables",
                    "Een apart werkpakket voor de FTO-octrooicheck maken",
                    "Het plan schrijven in het verplichte modelformat van het loket"
                ],
                "correct": 1,
                "explanation": "Begroting en werkpakketten moeten één-op-één aansluiten; ontbrekende beschrijvingen of vage verzamelpakketten zonder deliverables veroorzaken vragen bij beoordeling én vaststelling.",
                "citation": "Model Projectplan & Vaststellingsregels"
            },
            {
                "question": "Welke juridische onderwerpen mag je bij een medtech- of AI-haalbaarheidsstudie zeker niet vergeten in het plan?",
                "options": [
                    "Alleen het arbeidsrecht van de schoonmaakdienst",
                    "Freedom-to-Operate (FTO) octrooiscans én sectorale regelgeving zoals MDR (medtech), CE-markering, AVG en de EU AI Act",
                    "De huurovereenkomst van het hoofdkantoor",
                    "De gemeentelijke parkeerverordening"
                ],
                "correct": 1,
                "explanation": "Patentinbreuk (FTO) en zware certificeringskaders (MDR voor medtech, EU AI Act voor AI, AVG, CE, REACH) bepalen vaak of een innovatie überhaupt op de markt mag komen.",
                "citation": "Juridische Haalbaarheidsanalyse MIT"
            }
        ],
        "onePager": [
            {"title": "Onderzoek vs. Pitch", "body": "Benadruk technische, economische en juridische onzekerheden — verkoop geen 'al bewezen' eindproduct."},
            {"title": "Pijler 1: Technisch", "body": "Beschrijf state-of-the-art, het kennisgat en 2–3 kritische technische faalrisico's + toetsmethode."},
            {"title": "Pijler 2: Economisch", "body": "Onderzoek doel-kostprijs, marktpotentie, ROI voor de klant en mogelijke R&D-ketenpartners."},
            {"title": "Pijler 3: Juridisch/IP", "body": "Plan altijd een FTO-octrooicheck + scan van normen (CE, MDR, REACH, AVG, EU AI Act)."},
            {"title": "4 Werkpakketten", "body": "WP1 Techniek, WP2 Optionele Proefopstelling (≤35%), WP3 Economie/Partners, WP4 IP/Compliance & Besluit."},
            {"title": "Harde Go/No-Go KPI's", "body": "Definieer kwantitatieve drempels (rendement, kostprijs, latentie, octrooivrijheid) voor het eindbesluit."},
            {"title": "1-op-1 Begroting", "body": "Elke begrotingsregel (eigen uren en externe offertes) moet terugkomen in de WP-omschrijving."},
            {"title": "Opmaat naar Vervolg", "body": "Positioneer het eindrapport bewust als startpunt voor interne go/no-go, WBSO of een MIT R&D-tender."}
        ]
    },
])

MODULES.extend([
    {
        "id": 103,
        "code": "Module 103",
        "scheme": "MIT Haalbaarheid",
        "track": "MIT Haalbaarheid: Toets, Begroting & Afronding",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde / Loting (VOORAF)",
        "title": "Combineren van MIT Haalbaarheid met WBSO & Doorgroei naar MIT R&D",
        "durationSec": 435,
        "durationLabel": "7:15",
        "estManualReadMin": 55,
        "teams": ["IT", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "MIT-Haalbaarheid-2026-RVO-Provincies.pdf, Handleiding WBSO 2026 & RVO Samenloopregels",
        "legalBasis": "Wet vermindering afdracht loonbelasting en premie voor de volksverzekeringen (WVA / WBSO), RNES § 3.4 & Kaderbesluit EZK/LNV samenloopbepalingen",
        "context": {
            "policyWhy": "De Nederlandse innovatieladder is ontworpen als een doorlopende keten: een ondernemer verkent eerst risico's met MIT Haalbaarheid (TRL 3–4), verlaagt zijn eigen technische ontwikkeluren doorlopend met WBSO en schaalt na positief resultaat op naar een groot consortium in MIT R&D (TRL 4–7). Wie deze drie instrumenten op elkaar afstemt verlaagt het netto risico voor het mkb drastisch zonder verboden dubbele financiering.",
            "clientSignals": [
                "\"Mogen we onze marktonderzoeksuren en het octrooibureau uit MIT Haalbaarheid ook opvoeren voor de WBSO?\" → NEE! WBSO vergoedt uitsluitend eigen S&O-uren voor technisch-wetenschappelijk onderzoek of nieuwe producten/programmatuur; markt-, juridisch en extern advies is uitgesloten.",
                "\"Hoe zit het dan met de eigen uren voor de proefopstelling of technische haalbaarheidstoets?\" → Die technische ontwikkel- en onderzoeksuur (mits zelf uitgevoerd door eigen personeel in loondienst/zelfstandige) kan wél in aanmerking komen voor WBSO, onder toetsing van regionale samenloopregels!",
                "\"We willen in april MIT Haalbaarheid doen en direct in september ook MIT R&D indienen voor exact hetzelfde prototype\" → PAS OP! Check zowel het startmoment als regionale regels: je mag nooit twee keer subsidie ontvangen voor dezelfde activiteiten/uren.",
                "\"Wanneer moeten we WBSO aanvragen als ons MIT Haalbaarheidsproject in juni van start gaat?\" → Uiterlijk op de laatste dag van de maand vóór de periode waarin het WBSO-werk start (dus uiterlijk 31 mei voor start op 1 juni)!",
                "\"Onze studie toonde aan dat we een AI-visionpartner nodig hebben — hoe maken we nu de stap naar MIT R&D?\" → Gebruik het afgeronde haalbaarheidsrapport als feitelijke onderbouwing voor de tender-aanvraag van 9 juni t/m 15 september.",
                "\"Telt WBSO mee voor ons de-minimisplafond van €300.000?\" → Nee, WBSO is een generieke fiscale regeling (geen de-minimissteun), maar let bij directe stapeling met een subsidie wel op samenloop- en AGVV-grenzen in de provinciale regeling."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Gescheiden activiteiten: MIT + WBSO (Clean Stack)",
                    "title": "Slimme robotgrijper: studie in MIT, technische proefopstelling via MIT + WBSO",
                    "sector": "Industrie (26 fte)",
                    "investment": "€50.000 MIT Haalbaarheid (€32.500 studie [eigen marktanalyse + FTO + tech-scan] + €17.500 proefopstelling incl. €12.000 eigen S&O-loonkosten)",
                    "calculation": "MIT Haalbaarheid = €20.000 cash. Op de €12.000 technische S&O-loonkosten voor de proefopstelling (vooraf aangevraagd in WBSO) bespaart het bedrijf bij 36% (en afhankelijk van regionale anti-cumulatie / AGVV-ruimte) ca. €2.400–€4.320 extra loonheffingsvoordeel.",
                    "outcome": "Door exact te splitsen tussen niet-WBSO studiekosten en wel-WBSO technische bouwuren blijft de stapeling zuiver en controleerbaar."
                },
                {
                    "label": "Casus B — Volledig innovatiepad: April '26 → Juni '27",
                    "title": "Doorgroei van €20k MIT Haalbaarheid naar €210k MIT R&D-consortium",
                    "sector": "IT / Agrarisch (16 fte)",
                    "investment": "Fase 1 (2026): €50.000 MIT Haalbaarheid (€20.000 subsidie) bewijst sensornauwkeurigheid. Fase 2 (2027): €600.000 MIT R&D-consortium met hardwarepartner (€210.000 subsidie + WBSO)",
                    "calculation": "Geen overlap van activiteiten: Fase 1 = TRL 3–4 onderzoek & partnerscan (afgerond apr 2027); Fase 2 = TRL 4–7 industriële ontwikkeling vanaf sep 2027.",
                    "outcome": "€230.000+ totale directe cash-subsidie + WBSO over een tweejarig innovatieprogramma."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Commercieel marktonderzoek of externe facturen in de WBSO-aanvraag stoppen",
                    "risk": "RVO wijst bij WBSO-controle meedogenloos alle uren af die zien op marktverkenning, octrooionderzoek (FTO), certificering of werk van ingehuurde derden.",
                    "recovery": "Splits de projectomschrijving scherp: zet markt, FTO en inhuur alleen in MIT Haalbaarheid, en vraag WBSO uitsluitend aan voor het echte technisch-wetenschappelijk onderzoek en eigen programmeer-/prototypewerk."
                },
                {
                    "rank": "#2",
                    "title": "De WBSO-indieningsdeadline (vóór start van de maand) vergeten na MIT-beschikking",
                    "risk": "WBSO kent nul terugwerkende kracht: wie pas na een verleningsbeschikking in juli aan WBSO denkt terwijl de tech-uren al in juni zijn begonnen, verliest maanden aan S&O-afdrachtvermindering.",
                    "recovery": "Zet bij elke MIT-klant direct de maandelijkse WBSO-deadline (laatste dag van de voorafgaande maand) in de agenda zodra de startdatum bekend is."
                },
                {
                    "rank": "#3",
                    "title": "Regionale anti-cumulatiebepalingen of dubbele subsidiëring bij vervolg naar MIT R&D negeren",
                    "risk": "Sommige provinciale verordeningen verbieden stapeling van twee regionale subsidies op precies dezelfde kostenpost of begrenzen stapeling bij exact hetzelfde onderwerp in hetzelfde jaar.",
                    "recovery": "Check vooraf zowel het anti-cumulatieartikel van het provinciale loket (voor Haalbaarheid + WBSO) als het strakke tijdsverschil tussen afronding Haalbaarheid en aanvraag R&D."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. WBSO-kwalificatie scheiden", "detail": "Label welke werkpakketten puur studie/FTO/markt zijn (alleen MIT) en welke werkpakketten eigen S&O bevatten (MIT + mogelijk WBSO)."},
                {"step": "2. Deadlines synchroniseren", "detail": "Stem de MIT-startdatum (binnen 4 mnd na verlening) af op de WBSO-indiening uiterlijk op de laatste dag van de maand voorafgaand aan de start."},
                {"step": "3. Regio-anticumulatie checken", "detail": "Controleer de lokale MIT-verordening op specifieke regels rond samenloop met fiscale regelingen en eventuele maximale steunintensiteit."},
                {"step": "4. R&D-brug bouwen", "detail": "Plan 3 maanden vóór einde Haalbaarheid een strategiesessie om partners uit het rapport om te zetten in een MIT R&D-consortium."}
            ],
            "nlBestPractice": "Gebruik het eindrapport van MIT Haalbaarheid bewust als bijlage of feitelijke referentie bij de vervolgaanvraag in MIT R&D: beoordelaars in de R&D-tender waarderen het enorm wanneer je aantoont dat technische onzekerheden en FTO-risico's al grondig voorverkend zijn.",
            "stackingLinks": [
                {"label": "Alles over de WBSO Basisregeling en S&O-eisen", "relation": "Combineren", "targetModuleId": 49},
                {"label": "Het exacte WBSO + MIT R&D stapelingsrekenmodel binnen AGVV", "relation": "Vervolgstap", "targetModuleId": 113},
                {"label": "Overzicht van MIT R&D-Samenwerking (Klein vs. Groot, 35%)", "relation": "Vervolgstap", "targetModuleId": 105}
            ]
        },
        "scenes": [
            {
                "title": "1. De Nederlandse innovatieladder: MIT Haalbaarheid → WBSO → MIT R&D",
                "durationSec": 75,
                "citation": "RVO Innovatie-instrumentarium 2026",
                "spokenText": "Een goede subsidieadviseur kijkt nooit naar één losse aanvraag van twintigduizend euro, maar ziet de hele innovatieladder voor zijn klant. Op trede één staat MIT Haalbaarheid: vier tot twaalf maanden verkennen bij TRL drie tot vier voor twintigduizend euro cash. Tijdens technische testen en daarna bij de ontwikkeling draait de WBSO continu mee voor fiscale loonkostenverlaging. En zodra de haalbaarheid is bewezen, klimt de klant naar trede drie: een MIT R&D-consortium tot driehonderdvijftigduizend euro cash!",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "De 3-Traps Innovatieladder voor het MKB",
                    "subheading": "Slimme fasering voorkomt dubbelfinanciering en maximaliseert cashflow",
                    "items": [
                        {"label": "Trede 1: MIT Haalbaarheid", "value": "TRL 3–4 · Max €20k", "note": "Verkenning, FTO-octrooi, businesscase en testopstelling (april-ronde).", "tone": "primary"},
                        {"label": "Doorlopend: WBSO", "value": "36% / 50% S&O", "note": "Maandelijks/periodiek fiscaal voordeel op eigen technische S&O-uren.", "tone": "success"},
                        {"label": "Trede 2: MIT R&D", "value": "TRL 4–7 · Tot €350k", "note": "Consortiumontwikkeling met ≥2 mkb-ers (tender 9 jun – 15 sep).", "tone": "warning"},
                        {"label": "Trede 3: DEI+ / Uitrol", "value": "TRL 7–8 · Pilot", "note": "Eerste praktijkdemonstratie of energietransitie-pilot na doorontwikkeling.", "tone": "neutral"}
                    ],
                    "callout": "Verkoop geen los formulier: ontwerp bij aanvang meteen de routekaart voor de komende 24 tot 36 maanden."
                }
            },
            {
                "title": "2. Welke uren uit MIT Haalbaarheid passen wél en niet in WBSO?",
                "durationSec": 75,
                "citation": "Handleiding WBSO 2026 & MIT Kostenafbakening",
                "spokenText": "Mogen uren uit een MIT Haalbaarheidsproject ook worden meegenomen in een WBSO-aanvraag? Het eerlijke antwoord is: gedeeltelijk! De WBSO kent namelijk strenge definities van speur- en ontwikkelingswerk. Marktonderzoek, businesscase-berekeningen, een FTO-octrooicheck bij een gemachtigde en ingekochte externe adviezen vallen allemaal buiten de WBSO. Maar de eigen uren voor het programmeren van een proof-of-concept of het bouwen en doormeten van een technische proefopstelling zijn wél klassiek S&O-werk!",
                "slide": {
                    "type": "rules-list",
                    "heading": "WBSO-kwalificatie binnen MIT Haalbaarheid",
                    "subheading": "Alleen eigen technisch-wetenschappelijk onderzoek & ontwikkeling past in WBSO",
                    "items": [
                        {"label": "Markt-, prijs- & FTO-studie", "value": "Geen WBSO", "note": "Commerciële en juridische verkenning hoort alléén in MIT Haalbaarheid.", "tone": "danger"},
                        {"label": "Externe adviseurs / labhuur", "value": "Geen WBSO", "note": "Uitbesteed werk is nooit subsidiabel in WBSO (wel in MIT!).", "tone": "warning"},
                        {"label": "Tech-onderzoek (eigen team)", "value": "Wel WBSO (TWO)", "note": "Technisch-wetenschappelijk onderzoek met eigen personeel kwalificeert vaak wel.", "tone": "success"},
                        {"label": "Proefopstelling (eigen bouw)", "value": "Wel WBSO (Ontw.)", "note": "Zelf bouwen/programmeren van technisch nieuwe proefopstellingen past perfect.", "tone": "primary"}
                    ],
                    "callout": "Check altijd het samenloopartikel van de regionale MIT-verordening en de AGVV-grens voordat je dezelfde uren dubbel claimt."
                }
            },
            {
                "title": "3. Timing & Samenloop: Voorkom terugvordering of gemiste WBSO",
                "durationSec": 75,
                "citation": "WVA art. 24 & Provinciale Anticumulatie-eisen",
                "spokenText": "Let bij het combineren van MIT Haalbaarheid met WBSO scherp op twee punten: timing en samenloopregels. Voor WBSO geldt dat je uiterlijk één dag vóór aanvang van de maand moet indienen — voor een start op één juni dus uiterlijk éénendertig mei. Daarnaast hanteren enkele provinciale loketten een samenloopgrens of anticumulatieregel: soms mag de optelsom van subsidie en andere overheidsbijdragen op dezelfde kostenpost het toepasselijke maximum niet overschrijden. Controleer dat altijd per verordening.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Timing & Anticumulatie bij MIT + WBSO",
                    "subheading": "Zo voorkom je verrassingen bij RVO en de provincie",
                    "items": [
                        {"label": "#1 WBSO te laat ingediend", "value": "Geen terugwerkende kracht", "note": "Uren gemaakt vóór de ingangsdatum van de S&O-verklaring tellen nooit mee.", "tone": "danger"},
                        {"label": "#2 Anticumulatie verordening", "value": "Check lokaal plafond", "note": "Enkele provincies beperken cumulatie op dezelfde loonuren boven AGVV-grens.", "tone": "warning"},
                        {"label": "#3 Onzuivere urenboekhouding", "value": "Splits twee projecten", "note": "Houd uren voor niet-WBSO-studie en WBSO-proefopstelling strikt uit elkaar.", "tone": "primary"}
                    ],
                    "callout": "Vuistregel: plan WBSO vooral op de technische proefopstelling en vervolgontwikkeling, en laat MIT de studie/externen dragen."
                }
            },
            {
                "title": "4. Rekenvoorbeeld: Slim combineren zonder wrijving",
                "durationSec": 70,
                "citation": "Praktijkmodel Subvention Academy 2026",
                "spokenText": "Bekijk hoe een machinebouwer met zesentwintig medewerkers dit slim oplost. Hij heeft vijftigduizend euro MIT Haalbaarheid: tweeëndertigduizend vijfhonderd euro gaat naar marktstudie, octrooiscan en literatuuronderzoek zonder WBSO. Zeventienduizend vijfhonderd euro zit in een technische proefopstelling, waarvan twaalfduizend euro eigen programmeer- en testloonkosten zijn. Over de gehele vijftigduizend euro ontvangt hij twintigduizend euro MIT cash, en op die twaalfduizend euro technische S&O-uren claimt hij aanvullend WBSO binnen het toegestane kader.",
                "slide": {
                    "type": "case-math",
                    "heading": "Rekenvoorbeeld: MIT Haalbaarheid + WBSO op Proefopstelling",
                    "subheading": "Heldere afbakening tussen studie (MIT-only) en S&O-test (MIT + WBSO)",
                    "items": [
                        {"label": "Studie & FTO (65%)", "value": "€32.500", "note": "40% MIT (€13.000); géén WBSO-uren om discussie over marktonderzoek te mijden.", "tone": "primary"},
                        {"label": "Proefopstelling (35%)", "value": "€17.500", "note": "40% MIT (€7.000) + €12.000 eigen S&O-loonkosten deels via WBSO verlaagd.", "tone": "success"},
                        {"label": "Totale MIT cash", "value": "€20.000", "note": "Volledig benut op een schone €50.000-begroting.", "tone": "success"},
                        {"label": "Extra WBSO-voordeel", "value": "~€2.4k – €4.3k", "note": "Afhankelijk van starterstarief (50%/36%) en lokale samenloopgrens.", "tone": "neutral"}
                    ],
                    "callout": "Buiten de MIT-studie start het echte WBSO-vuurwerk zodra het bedrijf doorontwikkelt richting prototype!"
                }
            },
            {
                "title": "5. Van Haalbaarheidsrapport naar MIT R&D-consortium",
                "durationSec": 75,
                "citation": "RVO & Stimulus Doorstroompraktijk 2026",
                "spokenText": "De echte klapper maak je bij de doorgroei naar MIT R&D-samenwerking. Stel dat jouw klant in april tweeduizend zesentwintig een haalbaarheidsproject opstart. Rond de winter is het eindrapport gereed met twee concrete uitkomsten: het technisch principe klopt én er is een onafhankelijke machinebouwer of AI-partner nodig voor opschaling. Die inzichten vormen het fundament voor een MIT R&D-aanvraag in de volgende juni-tot-september tender van vijftig- tot driehonderdvijftigduizend euro!",
                "slide": {
                    "type": "signals",
                    "heading": "De ideale brug van Haalbaarheid naar MIT R&D",
                    "subheading": "Zo benut je het eindrapport maximaal in de kwaliteitstender",
                    "items": [
                        {"label": "Bewijs van vernieuwing", "value": "FTO & State-of-art", "note": "Het FTO-rapport bewijst in de R&D-tender direct dat de oplossing echt nieuw is.", "tone": "success"},
                        {"label": "Partnerselectie afgerond", "value": "≥ 2 MKB'ers", "note": "De partnerscan uit de studie levert het winnende consortium op.", "tone": "primary"},
                        {"label": "Economisch perspectief", "value": "Gevalideerde case", "note": "De kostprijs- en marktanalyse tilt het criterium 'Economische waarde' omhoog.", "tone": "success"},
                        {"label": "Let op: Geen overlap", "value": "Nieuwe fase TRL 4–7", "note": "Zorg dat Haalbaarheid is afgerond (of strikt gescheiden) en start nieuwe R&D-uren.", "tone": "warning"}
                    ],
                    "callout": "Check per provincie (zoals Zuid-Nederland/Stimulus) de exacte voorwaarden voor vervolg op hetzelfde onderwerp in MIT R&D."
                }
            },
            {
                "title": "6. Advieschecklist voor de doorlopende innovatieroute",
                "durationSec": 70,
                "citation": "Subvention Academy Kwaliteitsprotocol",
                "spokenText": "Onthoud vier concrete acties om het hele potentieel te benutten. Eén: scheid commerciële studieposten van technische S&O-uren in het projectplan. Two: leg WBSO voor technische testuren vóór de eerste dag van de startmaand vast. Drie: controleer het lokale anti-cumulatieartikel in de provinciale MIT-verordening. En vier: plan vier maanden vóór het einde van de haalbaarheidsstudie alvast een partnermeeting om tijdig de aanvraag voor de volgende MIT R&D-tender voor te bereiden.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappenplan: MIT + WBSO + Doorgroei R&D",
                    "subheading": "Van één kleine verkenning naar structurele innovatiefinanciering",
                    "items": [
                        {"label": "1. Activiteiten scheiden", "value": "FTO vs. S&O", "note": "Houd niet-WBSO studiekosten apart van eigen technische proefopstellingsuren.", "tone": "primary"},
                        {"label": "2. WBSO tijdig indienen", "value": "Eind maand -1", "note": "Dien WBSO altijd uiterlijk de laatste dag van de voorafgaande maand in.", "tone": "warning"},
                        {"label": "3. Samenloop checken", "value": "Regioverordening", "note": "Verifieer maximale cumulatie-eisen tussen MIT en fiscale instrumenten.", "tone": "neutral"},
                        {"label": "4. Consortium bouwen", "value": "T-4 mnd voor einde", "note": "Gebruik de haalbaarheidsresultaten voor een hoog scorende MIT R&D-aanvraag.", "tone": "success"}
                    ],
                    "callout": "Een MIT Haalbaarheidsklant die goed wordt begeleid is bijna altijd jouw volgende MIT R&D- én WBSO-klant."
                }
            }
        ],
        "quiz": [
            {
                "question": "Welke kosten uit een MIT Haalbaarheidsproject komen doorgaans NIET in aanmerking voor de WBSO?",
                "options": [
                    "Eigen uren voor het bouwen en testen van een technisch nieuwe proefopstelling",
                    "Marktonderzoek, een extern octrooionderzoek (FTO) en facturen van ingehuurde adviesbureaus",
                    "Eigen uren van een softwareontwikkelaar die een nieuw algoritme programmeert",
                    "Technisch-wetenschappelijk onderzoek uitgevoerd door eigen personeel in loondienst"
                ],
                "correct": 1,
                "explanation": "WBSO is strikt voor eigen S&O-werk (technisch-wetenschappelijk onderzoek en eigen ontwikkeling van fysieke producten, processen of programmatuur). Marktonderzoek, octrooichecks en externen tellen nooit mee voor WBSO.",
                "citation": "Handleiding WBSO 2026"
            },
            {
                "question": "Uiterlijk wanneer moet een bedrijf met personeel een WBSO-aanvraag indienen als de technische proefopstelling binnen MIT Haalbaarheid op 1 juni start?",
                "options": [
                    "Binnen 3 maanden na de start van het project",
                    "Uiterlijk op 31 mei (de laatste dag van de maand voorafgaand aan de startmaand)",
                    "Pas bij het indienen van de eindvaststelling van MIT Haalbaarheid",
                    "Altijd vóór 20 december van het volgende jaar"
                ],
                "correct": 1,
                "explanation": "WBSO kent geen terugwerkende kracht: een nieuwe aanvraag moet uiterlijk op de laatste dag van de kalendermaand vóór aanvang van de periode (31 mei voor start 1 juni) bij RVO binnen zijn.",
                "citation": "WVA / Handleiding WBSO 2026"
            },
            {
                "question": "Hoe versterkt een succesvol afgerond MIT Haalbaarheidsproject direct de kansen bij een daaropvolgende MIT R&D-aanvraag?",
                "options": [
                    "Het garandeert automatisch dat je de R&D-tender zonder beoordeling wint",
                    "Het levert feitelijk bewijs voor technologische vernieuwing (FTO), gevalideerde kostprijzen (economische waarde) en geselecteerde partners",
                    "Je hoeft in MIT R&D geen consortium meer te vormen",
                    "De eerder ontvangen €20.000 wordt bij MIT R&D opgeteld tot €370.000"
                ],
                "correct": 1,
                "explanation": "In de kwaliteitstender van MIT R&D verhogen een afgerond FTO-onderzoek, een onderbouwde markt-/kostprijsstudie en duidelijk gekozen partners de score op alle drie de RVO-rankingcriteria.",
                "citation": "RVO MIT R&D Rankingpraktijk"
            },
            {
                "question": "Waar moet een adviseur altijd op letten als hij technische uren uit MIT Haalbaarheid wil combineren met WBSO?",
                "options": [
                    "Of het totale project minimaal €500.000 kost",
                    "Of de regionale MIT-verordening en samenloopregels beperkingen stellen aan dubbele ondersteuning op exact dezelfde uren",
                    "Of de klant ook btw-vrijgesteld is",
                    "Of de WBSO-uren eerst door een notaris zijn geloot"
                ],
                "correct": 1,
                "explanation": "Hoewel WBSO een generieke fiscale regeling is, bevatten diverse regionale verordeningen en het Kaderbesluit samenloop-/anticumulatieregels om overcompensatie op dezelfde kosten te voorkomen.",
                "citation": "Kaderbesluit EZK/LNV & Regionale Verordeningen"
            },
            {
                "question": "Wat is de juiste chronologische volgorde van de Nederlandse innovatieladder voor een mkb-er?",
                "options": [
                    "DEI+ → MIT Haalbaarheid → MIT R&D",
                    "MIT Haalbaarheid (TRL 3–4) → doorlopend WBSO + MIT R&D-samenwerking (TRL 4–7) → DEI+ pilot (TRL 7–8)",
                    "MIT R&D → MIT Haalbaarheid → WBSO achteraf",
                    "Alleen WBSO, want combineren met MIT is verboden"
                ],
                "correct": 1,
                "explanation": "MIT Haalbaarheid test eerst het vroege concept (TRL 3–4), WBSO verlaagt doorlopend de eigen S&O-loonkosten, MIT R&D financiert gezamenlijke doorontwikkeling (TRL 4–7) en DEI+ faciliteert grote praktijkpilots.",
                "citation": "RVO Innovatieladder 2026"
            },
            {
                "question": "Mag je in september voor MIT R&D exact dezelfde onderzoekswerkzaamheden aanvragen waarvoor je in april al MIT Haalbaarheid hebt gekregen?",
                "options": [
                    "Ja, voor exact dezelfde uren krijg je dan 75% cash",
                    "Nee, dubbele subsidiëring voor dezelfde activiteiten is verboden; MIT R&D moet de vervolgfase (TRL 4–7) betreffen met nieuwe ontwikkelactiviteiten",
                    "Alleen als een andere partner de factuur verstuurt",
                    "Ja, mits de projectnaam wordt aangepast"
                ],
                "correct": 1,
                "explanation": "Activiteiten die al gesubsidieerd zijn binnen MIT Haalbaarheid mogen niet nogmaals in MIT R&D worden opgevoerd; MIT R&D financiert de vervolgontwikkeling in consortiumverband.",
                "citation": "Weigeringsgronden & Anticumulatie MIT"
            }
        ],
        "onePager": [
            {"title": "3-Traps Innovatieladder", "body": "MIT Haalbaarheid (TRL 3–4) → doorlopend WBSO op eigen S&O → MIT R&D (TRL 4–7) → DEI+ (TRL 7–8)."},
            {"title": "Geen WBSO op Studie", "body": "Markt-, prijs-, FTO-octrooionderzoek en externe adviezen vallen niét onder WBSO (alleen eigen S&O-werk)."},
            {"title": "Wel WBSO op Proef", "body": "Eigen programmeer-/testuren voor technisch nieuwe proefopstellingen kunnen wél voor WBSO kwalificeren."},
            {"title": "WBSO Timing-eis", "body": "Geen terugwerkende kracht: vraag WBSO uiterlijk op de laatste dag van de maand vóór aanvang aan."},
            {"title": "Samenloop Controleren", "body": "Toets altijd de regionale anti-cumulatieregels en voorkom >100% of AGVV-overschrijding op dezelfde uren."},
            {"title": "Geen Dubbele Posten", "body": "Zorg voor strikte scheiding tussen reeds gesubsidieerde haalbaarheidsactiviteiten en het nieuwe R&D-project."},
            {"title": "Sterkere R&D-Aanvraag", "body": "Gebruik het FTO-, markt- en partnerrapport uit Haalbaarheid als bewijslast in de MIT R&D-tender."},
            {"title": "Regio-afstemming", "body": "Controleer per regio (bijv. Zuid-Nederland) de exacte termijnregels voor vervolgaanvragen."}
        ]
    },
    {
        "id": 104,
        "code": "Module 104",
        "scheme": "MIT Haalbaarheid",
        "track": "MIT Haalbaarheid: Toets, Begroting & Afronding",
        "level": "Basis",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Volgorde / Loting (VOORAF)",
        "title": "Uitvoering, Eindrapportage (Geen Verplichting tot Slagen) & Vaststelling",
        "durationSec": 420,
        "durationLabel": "7:00",
        "estManualReadMin": 48,
        "teams": ["Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "MIT-Haalbaarheid-2026-RVO-Provincies.pdf & Vaststellingsinstructies SNN / Stimulus / Provincies",
        "legalBasis": "Awb afdeling 4.2.5 (subsidievaststelling); Kaderbesluit nationale EZK- en LNV-subsidies hoofdstuk 5 (verplichtingen & vaststelling)",
        "context": {
            "policyWhy": "Subsidie verlenen is stap één, maar het geld definitief behouden bij de vaststelling is waar de administratieve discipline telt. Omdat het gaat om onderzoek met onzekere uitkomst geldt er géén verplichting tot slagen, maar wél een strikte plicht om tijdige start, uren, facturen en de 60/40-balans aan te tonen.",
            "clientSignals": [
                "\"We hebben gisteren de verleningsbeschikking gekregen; wanneer moeten we uiterlijk beginnen?\" → Meestal binnen 4 (of 6, afhankelijk van verordening) maanden starten en het project binnen 12 maanden afronden!",
                "\"Na zes maanden testen blijkt het chemische principe niet stabiel te krijgen. Moeten we stoppen en het voorschot terugbetalen?\" → NEE! Onderbouw het negatieve resultaat in het eindrapport: geen resultaatplicht, wel inspanningsplicht!",
                "\"Onze onderzoeker heeft het hele jaar doorgewerkt, maar vergeten zijn uren per dag bij te houden — we schatten achteraf wel 400 uur in\" → GEVAARLIJK! Zonder tijdige, verifieerbare urenregistratie per datum en activiteit worden eigen uren geschrapt.",
                "\"We lopen twee maanden uit door leveringsproblemen bij het lab. Mogen we dat achteraf bij het eindverslag gewoon uitleggen?\" → NOOIT wachten! Vraag vóór de oorspronkelijke einddatum schriftelijk uitstel / wijziging aan bij het loket.",
                "\"Hebben we voor een MIT Haalbaarheidsproject van €20.000 subsidie een dure accountantsverklaring nodig bij vaststelling?\" → Bij bedragen onder €25.000 (en ook tot €125.000) is vrijwel nooit een controleverklaring vereist, wél het standaard eindformulier + bewijzen (check altijd de beschikking!).",
                "\"In Overijssel/Gelderland hoorden we over een vast bedrag van €20.000; hoe werkt de vaststelling daar?\" → Check of jouw beschikking afrekent op werkelijke kosten (40% tot €20k) of als lumpsum/vast bedrag (prestatieverantwoording dat studie is uitgevoerd)."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Negatieve uitkomst toch 100% vastgesteld",
                    "title": "Biotech-mkb toont via eindrapport aan dat nieuwe membraanfiltratie te kostbaar is",
                    "sector": "Industrie / Water (21 fte)",
                    "investment": "€47.500 gerealiseerde kosten (€32.000 studie & FTO [67%] + €15.500 labopstelling [33%])",
                    "calculation": "Uitkomst van de studie: membraan vervuilt te snel (No-Go besluit). Door volledige urenlijsten, betaalde facturen en het onderbouwde eindrapport vastgesteld op 40% × €47.500 = €19.000.",
                    "outcome": "Klant bespaart €350.000 aan een zinloos vervolgtraject én ontvangt €19.000 definitieve subsidie."
                },
                {
                    "label": "Casus B — Kortingsgevaar door te laat verzoek & urenschatting",
                    "title": "Softwarebedrijf mist einddatum en verzuimt uren per werkpakket te loggen",
                    "sector": "IT (11 fte)",
                    "investment": "€50.000 begroot, waarvan €28.000 eigen uren (forfait €60/u), maar pas 4 maanden na einddatum vaststelling aangevraagd zonder urenstaten",
                    "calculation": "Loket stuurt waarschuwing, keurt 180 niet-onderbouwde geschatte uren (€10.800) af en stelt subsidie lager vast; restant voorschot (€4.320) moet worden terugbetaald.",
                    "outcome": "Door eenvoudige maandelijkse urencontrole en tijdige verlengingsaanvraag was 100% van het bedrag behouden gebleven."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Projectvertraging of budgetverschuiving niet vooraf melden via wijzigingsverzoek",
                    "risk": "Wie zonder voorafgaande toestemming na de uiterste einddatum doorgaat maakt kosten buiten de subsidiabele projectperiode, die automatisch worden afgekeurd.",
                    "recovery": "Dien minimaal 4 weken vóór de oorspronkelijke einddatum een kort gemotiveerd verzoek om verlenging of inhoudelijke wijziging in via het portaal."
                },
                {
                    "rank": "#2",
                    "title": "Achteraf gefabriceerde of niet-verifieerbare urenstaten aanleveren",
                    "risk": "Globale maandtotalen zonder datum, naam medewerker en relatie tot het werkpakket (studie vs. proefopstelling) sneuvelen bij de financieel-technische toets.",
                    "recovery": "Zet direct na indiening een wekelijkse urenexport klaar (Excel/tijdregistratietool) gekoppeld aan WP1/WP2 en WP3."
                },
                {
                    "rank": "#3",
                    "title": "De vaststellingsdeadline van 13 weken na projecteinde missen",
                    "risk": "Te laat aanvragen van de subsidievaststelling kan leiden tot ambtshalve lagere vaststelling of volledige terugvordering van het reeds uitgekeerde voorschot.",
                    "recovery": "Zet drie herinneringen in het klantdossier: 1 maand vóór projecteinde, op einddatum en uiterlijk week 8 van de 13-wekentermijn."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Kick-off & Admin-inrichting", "detail": "Lees de verleningsbeschikking (starttermijn, voorschot, einddatum, rapportage-eisen) en richt urencodes + factuurmap in."},
                {"step": "2. Kwartalen monitoren", "detail": "Check elke 3 maanden de gerealiseerde 60/40-verhouding, voortgang en eventuele vertraging zodat tijdig een wijzigingsverzoek kan worden ingediend."},
                {"step": "3. Eindrapportage opstellen", "detail": "Schrijf het eindrapport langs de 3 haalbaarheidspijlers met een helder onderbouwd Go- of No-Go besluit — ook als het resultaat negatief is."},
                {"step": "4. Vaststellingsdossier (≤13 wkn)", "detail": "Verzamel urenstaten, externe facturen, bankafschriften/betaalbewijzen en dien het vaststellingsverzoek ruim binnen 13 weken in."}
            ],
            "nlBestPractice": "Plan bij elke MIT Haalbaarheidsklant automatisch een 'halverwege-check' in maand 6: controleer de urenlijsten, check of de 60/40-balans nog veilig is en check of een verlengingsverzoek nodig is. Dit halfuur nazorg voorkomt vrijwel alle terugvorderingen.",
            "stackingLinks": [
                {"label": "Hoe de 60/40-balans wordt getoetst bij eindvaststelling", "relation": "Combineren", "targetModuleId": 96},
                {"label": "Van het eindrapport direct doorstappen naar MIT R&D-samenwerking", "relation": "Vervolgstap", "targetModuleId": 105},
                {"label": "Projectbeheer, voortgangsrapportages & vaststelling bij 2-jaars MIT R&D", "relation": "Vervolgstap", "targetModuleId": 115}
            ]
        },
        "scenes": [
            {
                "title": "1. Na de beschikking: Starttermijn, voorschot & looptijd",
                "durationSec": 70,
                "citation": "Verleningsbeschikking MIT & Kaderbesluit EZK/LNV",
                "spokenText": "Hoera, de aanvraag is door de loting gekomen en de verleningsbeschikking valt op de digitale mat! Wat staat er precies in dat besluit? Allereerst de verplichting om het project op tijd te starten — doorgaans binnen vier of zes maanden na indiening of beschikking — en binnen maximaal twaalf maanden af te ronden. Vaak betaalt het provinciale loket direct een voorschot uit tussen vijftig en tachtig procent, zodat de ondernemer meteen liquiditeit heeft om zijn onderzoek te bekostigen.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Kritische termijnen na de verleningsbeschikking",
                    "subheading": "Check altijd de exacte data in de eigen beschikking van het loket",
                    "items": [
                        {"label": "Starttermijn", "value": "≤ 4 mnd (of 6 mnd)", "note": "Project moet tijdig aantoonbaar starten (mag al na indiening op eigen risico).", "tone": "primary"},
                        {"label": "Maximale looptijd", "value": "12 maanden", "note": "Kosten buiten de vastgestelde projectperiode zijn niet subsidiabel.", "tone": "warning"},
                        {"label": "Voorschot", "value": "50% – 80%", "note": "Per provincie verschillend; restant volgt na definitieve vaststelling.", "tone": "success"},
                        {"label": "Vaststellingsaanvraag", "value": "≤ 13 weken", "note": "In te dienen uiterlijk 13 weken na de einddatum van het project.", "tone": "neutral"}
                    ],
                    "callout": "Lees elke verleningsbeschikking direct na ontvangst op bijzondere voorschriften (zoals meldplichten of format-links)."
                }
            },
            {
                "title": "2. Geen verplichting tot slagen — wel tot aantonen!",
                "durationSec": 70,
                "citation": "RVO & Provinciale Vaststellingsregels MIT",
                "spokenText": "Een enorme geruststelling voor elke mkb-er: MIT Haalbaarheid kent géén verplichting tot slagen! Het hele punt van een haalbaarheidsonderzoek is immers dat je vóór een grote investering uitzoekt of een idee werkt. Blijkt het algoritme niet schaalbaar, ligt er een blokkerend octrooi of is de kostprijs dubbel zo hoog als de marktprijs? Dan is een eerlijk 'No-Go'-eindrapport juist een succesvolle haalbaarheidsstudie! Je behoudt honderd procent recht op subsidie, mits je de onderzoeksactiviteiten netjes aantoont.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Inspanningsverplichting vs. Resultaatverplichting",
                    "subheading": "Ook een 'No-Go' uitkomst behoudt volledig recht op subsidie",
                    "items": [
                        {"label": "Positief resultaat (Go)", "value": "Door naar R&D", "note": "Studie toont technische, economische & juridische haalbaarheid aan.", "tone": "success"},
                        {"label": "Negatief resultaat (No-Go)", "value": "Subsidie blijft intact!", "note": "Aantoonbaar stoppen bespaart onrendabele investeringen en voldoet aan het doel.", "tone": "primary"},
                        {"label": "Harde vereiste", "value": "Uitvoering bewijzen", "note": "Alle geplande activiteiten, testen en analyses moeten aantoonbaar zijn verricht.", "tone": "warning"}
                    ],
                    "callout": "Stop nooit halverwege zonder eindrapport: rond het onderzoek af met een gedocumenteerde conclusie waarom het idee niet haalbaar is."
                }
            },
            {
                "title": "3. De projectadministratie die elke controle doorstaat",
                "durationSec": 75,
                "citation": "Administratievoorschriften Kaderbesluit & Provincies",
                "spokenText": "Waar knapt een vaststelling het vaakst op af? Niet op het eindrapport, maar op slordige urenstaten en ontbrekende betaalbewijzen! Voor eigen medewerkers — inclusief de DGA — is een tijdige urenregistratie per dag, per medewerker en gesplitst per werkpakket vereist. En let op voor externe adviseurs zoals het octrooibureau of TNO: alleen de factuur is niet genoeg, je moet bij steekproef of verantwoording ook het daadwerkelijke betaalbewijs op het bankafschrift en de offerte of opdrachtbevestiging kunnen tonen.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Minimumeisen aan de MIT-Projectadministratie",
                    "subheading": "Leg dit dossier doorlopend vast — nooit pas achteraf",
                    "items": [
                        {"label": "Urenregistratie", "value": "Datum + naam + WP", "note": "Dagelijkse/wekelijkse registratie per werkpakket (studie vs. proefopstelling).", "tone": "primary"},
                        {"label": "Externe facturen", "value": "Op naam + periode", "note": "Factuur moet slaan op onderzoek binnen de goedgekeurde projectlooptijd.", "tone": "success"},
                        {"label": "Betaalbewijzen", "value": "Bankafschrift", "note": "Niet-betaalde of onderling verrekende facturen worden niet vergoed.", "tone": "warning"},
                        {"label": "Accountantsverklaring", "value": "Niet nodig <€25k", "note": "Onder €25k (en veelal <€125k) volstaat een eigen vaststellingsverklaring.", "tone": "neutral"}
                    ],
                    "callout": "Let op: bij vaste-bedragregelingen (zoals in delen van Oost-NL) verantwoort men vaak op geleverde prestaties (het rapport) i.p.v. bonnetjes — check altijd de beschikking!"
                }
            },
            {
                "title": "4. Wijzigingen en verlenging tijdens de looptijd",
                "durationSec": 70,
                "citation": "Meldplicht Subsidieontvanger Awb & MIT",
                "spokenText": "Wat als tijdens de uitvoering blijkt dat de levering van een testsensor acht weken vertraging oploopt of het octrooibureau door een ander bureau wordt vervangen? De gouden regel in het Nederlandse subsidierecht is de voorafgaande meldplicht. Zodra er een wezenlijke afwijking dreigt in planning, einddatum of begrote activiteiten, dien je vóór de oorspronkelijke einddatum een kort wijzigings- of uitstelverzoek in via het loket. Wachten tot na de einddatum leidt vaak tot afkeuring van latere kosten.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top 3 Valkuilen tijdens Uitvoering & Vaststelling",
                    "subheading": "Hoe een kleine administratieve fout duizenden euro's kan kosten",
                    "items": [
                        {"label": "#1 Verlopen einddatum", "value": "Geen uitstel gevraagd", "note": "Kosten gemaakt na de einddatum van de beschikking worden geschrapt.", "tone": "danger"},
                        {"label": "#2 Achteraf geschatte uren", "value": "Niet verifieerbaar", "note": "Rondgetallen zonder dagstaten (bijv. '400 uur onderzoek') worden afgekeurd.", "tone": "danger"},
                        {"label": "#3 60%-grens geschonden", "value": "Minder studie dan test", "note": "Bij lagere studierealisatie wordt de proefopstellingspost naar rato gekort.", "tone": "warning"}
                    ],
                    "callout": "Plan op maand 6 een vaste 30-minutencheck met de klant om voortgang, 60/40-ratio en einddatum tijdig te bewaken."
                }
            },
            {
                "title": "5. Het eindrapport & het vaststellingsformulier (binnen 13 weken)",
                "durationSec": 70,
                "citation": "Formats Eindrapportage & Vaststelling MIT 2026",
                "spokenText": "Na afronding van het onderzoek heeft de ondernemer uiterlijk dertien weken de tijd om de definitieve vaststelling aan te vragen. Daarin lever je twee hoofdzaken aan: het inhoudelijke eindrapport volgens het modelformat van het loket — waarin de conclusies over technische, economische en juridische haalbaarheid en het go- of no-go besluit staan — en het financiële kostenoverzicht. Bij een lager eindbedrag wordt een teveel betaald voorschot teruggevorderd; bij volledige realisatie volgt direct het restant.",
                "slide": {
                    "type": "case-math",
                    "heading": "Afrekening bij Vaststelling: Voorschot vs. Realisatie",
                    "subheading": "Rekenvoorbeeld met 70% voorschot (€14.000 op max €20.000)",
                    "items": [
                        {"label": "Verleende subsidie (max)", "value": "€20.000", "note": "40% over €50.000 begrote kosten; voorschot (70%) = €14.000 ontvangen.", "tone": "neutral"},
                        {"label": "Scenario A: €47.500 gerealiseerd", "value": "Vaststelling €19.000", "note": "Ook bij 'No-Go' resultaat: resterende nabetaling van €5.000 wordt uitgekeerd.", "tone": "success"},
                        {"label": "Scenario B: €30.000 gerealiseerd", "value": "Vaststelling €12.000", "note": "40% × €30k = €12.000; teveel ontvangen voorschot van €2.000 moet terug.", "tone": "warning"}
                    ],
                    "callout": "Lever de vaststelling altijd uiterlijk in week 8–10 van de 13-wekentermijn in zodat er tijd blijft voor eventuele vragen."
                }
            },
            {
                "title": "6. Vaststellingsworkflow: Van beschikking tot eindafrekening",
                "durationSec": 65,
                "citation": "Subvention Academy Kwaliteitsprotocol",
                "spokenText": "Kortom: succesvol afronden vraagt vier eenvoudige routine-stappen. Stap één: verwerk de beschikking direct na ontvangst en richt urencodes in. Stap twee: doe in maand zes de 60/40- en tijdscheck en vraag tijdig uitstel als het lab vertraagt. Stap drie: schrijf een helder eindrapport met een scherp onderbouwd go- of no-go besluit. En stap vier: dien het financiële en inhoudelijke vaststellingsdossier binnen dertien weken in en bespreek meteen de vervolgstap naar MIT R&D.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Staps Uitvoerings- & Vaststellingsprotocol",
                    "subheading": "Zekerheid van de definitieve bijschrijving op de bankrekening",
                    "items": [
                        {"label": "1. Start & Codes (Maand 1)", "value": "Beschikking lezen", "note": "Starttermijn bewaken en gescheiden uren-/factuurmappen openen.", "tone": "primary"},
                        {"label": "2. Mid-term Review (Maand 6)", "value": "60/40 & verlenging", "note": "Toets studieratio en dien eventueel tijdig een wijzigingsverzoek in.", "tone": "warning"},
                        {"label": "3. Eindrapport (Maand 12)", "value": "Go / No-Go conclusie", "note": "Documenteer alle uitkomsten volledig (ook bij negatieve haalbaarheid).", "tone": "neutral"},
                        {"label": "4. Vaststelling (≤13 weken)", "value": "Definitief besluit", "note": "Lever rapport, urenstaten en betaalbewijzen in voor de slotbetaling.", "tone": "success"}
                    ],
                    "callout": "Goede nazorg bij vaststelling maakt het verschil tussen een eenmalige opdracht en een vaste adviesklant."
                }
            }
        ],
        "quiz": [
            {
                "question": "Wat gebeurt er bij een MIT Haalbaarheidsproject als uit gedegen onderzoek blijkt dat het idee technisch of economisch NIET haalbaar is?",
                "options": [
                    "De ondernemer moet alle ontvangen voorschotten met wettelijke rente terugbetalen",
                    "Het recht op subsidie blijft volledig bestaan omdat er een inspanningsverplichting geldt en géén verplichting tot slagen",
                    "Het subsidiepercentage wordt automatisch verlaagd van 40% naar 20%",
                    "De ondernemer is verplicht om het project alsnog te verlengen totdat het wél lukt"
                ],
                "correct": 1,
                "explanation": "MIT Haalbaarheid kent géén resultaatplicht: aantonen dat een risicovol idee niet haalbaar is voorkomt dure misinvesteringen. Mits alle onderzoeksactiviteiten zijn uitgevoerd en aangetoond, blijft het subsidierecht intact.",
                "citation": "MIT Vaststellingsregels RVO & Provincies"
            },
            {
                "question": "Wat moet een ondernemer doen als hij tijdens het haalbaarheidsproject merkt dat de einddatum van 12 maanden door externe vertraging niet gehaald wordt?",
                "options": [
                    "Gewoon doorwerken en het in het eindrapport achteraf uitleggen",
                    "Vóór het verstrijken van de oorspronkelijke einddatum een gemotiveerd verlengings- of wijzigingsverzoek indienen bij het loket",
                    "Facturen van na de einddatum laten terugdateren door de leverancier",
                    "Een compleet nieuwe MIT-aanvraag indienen voor de laatste maanden"
                ],
                "correct": 1,
                "explanation": "Kosten gemaakt na de goedgekeurde einddatum zijn niet subsidiabel tenzij vóór afloop van de projectperiode schriftelijk uitstel/verlenging is aangevraagd en verleend.",
                "citation": "Kaderbesluit EZK/LNV Meldplicht & Wijzigingen"
            },
            {
                "question": "Binnen welke termijn na afronding van het MIT Haalbaarheidsproject moet doorgaans de aanvraag tot subsidievaststelling worden ingediend?",
                "options": [
                    "Binnen 14 dagen",
                    "Binnen 13 weken na de einddatum van het project",
                    "Pas na twee jaar samen met de jaarrekening",
                    "Alleen als het voorschot kleiner was dan €10.000"
                ],
                "correct": 1,
                "explanation": "De standaardtermijn onder het Kaderbesluit en provinciale verordeningen voor het indienen van het vaststellingsverzoek is binnen 13 weken na afloop van de projectperiode.",
                "citation": "Awb & Kaderbesluit EZK/LNV"
            },
            {
                "question": "Welke bewijsstukken zijn essentieel in de projectadministratie om eigen uren en externe facturen bij vaststelling goedgekeurd te krijgen?",
                "options": [
                    "Alleen een jaarlijkse schatting op een A4'tje en onbetaalde offertes",
                    "Tijdige urenregistratie per datum/medewerker/werkpakket plus externe facturen mét bijbehorend bankafschrift/betaalbewijs",
                    "Uitsluitend een mondelinge verklaring van de DGA",
                    "Een verplichte controleverklaring van een registeraccountant vanaf €5.000"
                ],
                "correct": 1,
                "explanation": "Eigen uren vereisen tijdige, controleerbare urenstaten per werkpakket; externe kosten vereisen zowel facturen op naam/projectperiode als betaalbewijzen. Onder €25k (en veelal <€125k) is geen accountantsverklaring nodig.",
                "citation": "Administratievoorschriften MIT"
            },
            {
                "question": "Een bedrijf ontvangt €14.000 voorschot (70% van max €20.000), maar realiseert uiteindelijk slechts €30.000 aan subsidiabele kosten (met ≥60% studie). Wat is het eindresultaat bij vaststelling?",
                "options": [
                    "De subsidie wordt definitief vastgesteld op €20.000",
                    "De definitieve subsidie wordt 40% × €30.000 = €12.000; het teveel ontvangen voorschot van €2.000 wordt teruggevorderd",
                    "De volledige €14.000 wordt teruggevorderd wegens onderbesteding",
                    "De overheid vult het resterende bedrag automatisch aan"
                ],
                "correct": 1,
                "explanation": "Bij een procentuele afrekening (40%) wordt de subsidie naar rato van de werkelijk gerealiseerde subsidiabele kosten vastgesteld (€12.000); het verschil met het voorschot (€14.000) wordt verrekend.",
                "citation": "Vaststellingssystematiek MIT"
            },
            {
                "question": "Waarom is een 'halverwege-check' in maand 6 zo waardevol in de begeleiding van MIT Haalbaarheid?",
                "options": [
                    "Omdat de provincie verplicht dat iedereen in maand 6 een nieuwe loting doet",
                    "Om tijdig te controleren of de urenregistratie loopt, de ≥60% studieverhouding behouden blijft en of een verlengingsverzoek vóór einddatum nodig is",
                    "Om in maand 6 de overige 60% van de kosten nog naar marketing te verplaatsen",
                    "Omdat WBSO dan pas aangevraagd mag worden"
                ],
                "correct": 1,
                "explanation": "Een tussentijdse check in maand 6 voorkomt dat uren niet zijn bijgehouden, de 60/40-verhouding scheefzakt of de einddatum stilzwijgend wordt overschreden.",
                "citation": "Subvention Academy Kwaliteitsprotocol"
            }
        ],
        "onePager": [
            {"title": "Start & Looptijd", "body": "Start binnen 4 (of 6) mnd na verlening/indiening; maximale projectduur 12 maanden."},
            {"title": "Geen Resultaatplicht", "body": "Een negatief ('No-Go') onderzoeksresultaat behoudt volledig subsidierecht mits aantoonbaar uitgevoerd."},
            {"title": "Urenadministratie", "body": "Dagelijks/wekelijks bijhouden per medewerker, datum en apart werkpakket (studie vs. proefopstelling)."},
            {"title": "Facturen & Betaling", "body": "Bewaar offertes, facturen binnen projectlooptijd én bankafschriften als bewijs van daadwerkelijke betaling."},
            {"title": "Meldplicht Vooraf", "body": "Vertraging of scope-wijziging? Vraag vóór de oorspronkelijke einddatum schriftelijk uitstel of wijziging aan."},
            {"title": "60/40-Check Maand 6", "body": "Monitor halverwege of studie ≥60% blijft zodat de proefopstellingskosten bij vaststelling niet worden gekort."},
            {"title": "Vaststelling ≤13 Wkn", "body": "Dien eindrapport (format loket) en financieel overzicht uiterlijk binnen 13 weken na projecteinde in."},
            {"title": "Geen Accountant Nodig", "body": "Voor een subsidie tot €20.000 is geen dure controleverklaring vereist (check altijd bijzondere voorwaarden in beschikking)."}
        ]
    },
    {
        "id": 105,
        "code": "Module 105",
        "scheme": "MIT R&D",
        "track": "MIT R&D-Samenwerking: Tender & AI",
        "level": "Basis",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Kwaliteitstender (9 jun – 15 sep)",
        "title": "MIT R&D-Samenwerking 2026 Basis: 35% Subsidie, Klein (€50k–€200k) vs. Groot (€200k–€350k) & Tender (9 jun–15 sep)",
        "durationSec": 450,
        "durationLabel": "7:30",
        "estManualReadMin": 55,
        "teams": ["IT", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "MIT-RD-Samenwerking-Tender-2026.pdf & RVO.nl/mit/rd-samenwerkingsprojecten (Stcrt. 2026, 12326)",
        "legalBasis": "Regeling nationale EZK- en LNV-subsidies (RNES) § 3.4 art. 3.4.5; AGVV (EU) nr. 651/2014 art. 25 (Onderzoeks- en ontwikkelingsprojecten)",
        "context": {
            "policyWhy": "Grote technologische doorbraken ontstaan zelden binnen de muren van één enkel mkb-bedrijf. MIT R&D-samenwerking stimuleert daarom consortia van minimaal twee onafhankelijke mkb-ondernemingen om samen een nieuw product, productieproces of dienst te ontwikkelen (TRL 4–7). Omdat het geld via een kwaliteitstender wordt verdeeld, winnen niet de snelste klikkers maar de beste innovatieprojecten.",
            "clientSignals": [
                "\"We bouwen samen met een bevriende software-mkb'er een compleet nieuw inspectiesysteem van €400.000 — kunnen we subsidie krijgen?\" → Ja! Ideaal voor Klein MIT R&D (35% = €140.000 cash-subsidie)!",
                "\"Moeten we op 9 juni om 09:00 uur voor de laptop zitten zoals bij MIT Haalbaarheid?\" → Nee! MIT R&D is een kwaliteitstender van 9 juni t/m 15 september (17:00 uur): kwaliteit van het plan bepaalt de rangschikking, niet indieningssnelheid.",
                "\"Wij hebben €800.000 aan ontwikkelkosten — vallen we dan onder Klein of Groot MIT R&D?\" → 35% van €800.000 = €280.000 subsidie, dus dat is een Groot R&D-project (€200k–€350k subsidie; let op max. 50% deelplafond!).",
                "\"Mijn compagnon heeft één kleine partner nodig die maar €15.000 aan kosten meedoet, mag dat?\" → FOUT! Elke deelnemer moet minimaal €25.000 subsidie ontvangen (≈ €71.429 aan kosten bij 35%) én niemand mag >70% kosten dragen.",
                "\"Waarom ligt het omslagpunt tussen Klein en Groot precies bij €571.429 aan projectkosten?\" → Omdat 35% × €571.428 = €200.000 subsidie! Daarboven spring je in de prijscategorie Groot R&D met andere concurrentie.",
                "\"We ontwikkelen samen met een groot bedrijf van 400 medewerkers of een universiteit; tellen zij als consortiumpartner?\" → Nee! Alleen mkb-ondernemingen mogen aanvrager en subsidieontvanger zijn (grootbedrijf of kennisinstelling kan hooguit als betaalde derde meedoen)."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Klein R&D-samenwerkingsproject (2 partners)",
                    "title": "Slimme energie-stuurbox: Elektronica-MKB + Cloud-softwarebedrijf",
                    "sector": "IT / Industrie (18 fte & 24 fte)",
                    "investment": "€460.000 totale projectkosten (Partner A €270.000 [58,7%], Partner B €190.000 [41,3%])",
                    "calculation": "35% subsidie = €161.000 totaal (Partner A €94.500, Partner B €66.500). Beide liggen tussen €25.000 en €100.000 per partner en niemand overschrijdt 70% kosten → perfect Klein R&D.",
                    "outcome": "€161.000 directe cash-subsidie + minder felle concurrentie in het aparte Klein-deelplafond."
                },
                {
                    "label": "Casus B — Groot R&D-project op het randje (€580k vs €570k)",
                    "title": "Strategische afweging tussen Groot (€203k) en Klein (€200k) rondom het omslagpunt",
                    "sector": "Agrarisch / Machinebouw (3 partners)",
                    "investment": "Initieel plan €580.000 projectkosten → 35% = €203.000 subsidie (valt in categorie Groot R&D)",
                    "calculation": "Voor €3.000 extra subsidie belandt het project in Groot R&D waar slechts max. 50% van het loketbudget beschikbaar is (en slechts een handvol grote projecten past). Door €9.000 niet-kritische kosten te schrappen naar €571.000 = €199.850 subsidie (Klein R&D) stijgen de toekenningskansen fors!",
                    "outcome": "Bewuste positionering in Klein R&D levert €199.850 zekere kans op i.p.v. nipt verliezen in Groot."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Onbewust net boven €200.000 subsidie (€571.428 kosten) uitkomen",
                    "risk": "Bij €201.000 subsidie schuift het project naar 'Groot R&D', waarvoor bij RVO en provincies maximaal 50% van het plafond beschikbaar is (en grotere concurrentie met €1 mln-projecten ontstaat).",
                    "recovery": "Zit een begroting tussen €572.000 en €650.000? Reken dan altijd door of scherpere focus tot ≤€571.428 (Klein R&D) een veel betere kans/opbrengst-verhouding geeft."
                },
                {
                    "rank": "#2",
                    "title": "De minimum- (€25k) en maximum- (€100k / €175k) deelnemersgrenzen vergeten",
                    "risk": "Als één partner €20.000 subsidie krijgt (bij <€71.429 kosten) of in Klein R&D boven €100.000 uitkomt, is het hele consortium regelingtechnisch niet-ontvankelijk.",
                    "recovery": "Toets elke partnerbegroting hard aan drie bandbreedtes: (a) ≥€25.000 subsidie, (b) ≤€100k (Klein) of ≤€175k (Groot), en (c) ≤70% van de totale kosten."
                },
                {
                    "rank": "#3",
                    "title": "Pas in augustus beginnen met schrijven voor de sluiting op 15 september",
                    "risk": "Een kwaliteitstender vraagt partnerafstemming, een getekende samenwerkingsovereenkomst, MKB-verklaringen en diepgaande onderbouwing op de 3–4 rankingcriteria — dat lukt niet in 3 vakantieweken.",
                    "recovery": "Start de consortiumvorming in april/mei en reserveer juli en augustus voor redactie en de Consortium Agreement, zodat je uiterlijk 10 september foutloos indient."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Consortium & Grenzencheck (mei)", "detail": "Verifieer ≥2 onafhankelijke mkb'ers, kosten ≤70% per partner en elke deelnemer tussen €25k en €100k/€175k subsidie."},
                {"step": "2. Klein vs. Groot optimalisatie (jun)", "detail": "Bepaal of totale kosten ≤€571.428 (Klein) of daarboven (Groot tot €1 mln+) strategisch sterker staan in het beoogde loket."},
                {"step": "3. Tenderplan & Consortiumovereenkomst (jul/aug)", "detail": "Schrijf het modelprojectplan rond technologische vernieuwing, economische waarde en samenwerking; laat CA tekenen."},
                {"step": "4. Sluitingscheck & Indiening (≤15 sep 17:00)", "detail": "Voer uiterlijk 5 dagen vóór 15 september 17:00 uur een volledige bijlagenaudit uit (eHerkenning penvoerder, OiM, MKB-verklaring)."}
            ],
            "nlBestPractice": "Rond de grens van €571.428 projectkosten (€200.000 subsidie) moet je als adviseur altijd strategisch rekenen: een project van €590.000 levert €206.500 op in het krappe Groot-potje, maar afgeslankt naar €570.000 geeft het €199.500 met aanzienlijk betere rangschikkingskansen in Klein R&D!",
            "stackingLinks": [
                {"label": "Check de #1 valkuil: consortium-eisen & verbonden DGA's", "relation": "Combineren", "targetModuleId": 107},
                {"label": "Werk je aan generatieve AI of machine learning? Check de speciale AI-tender!", "relation": "Alternatief", "targetModuleId": 106},
                {"label": "Hoe de 3 RVO-rankingcriteria de tenderuitslag bepalen", "relation": "Combineren", "targetModuleId": 109}
            ]
        },
        "scenes": [
            {
                "title": "1. Wat is MIT R&D-Samenwerking 2026?",
                "durationSec": 75,
                "citation": "RVO.nl/mit/rd-samenwerkingsprojecten & Stcrt. 2026",
                "spokenText": "Welkom bij deel B van dit curriculum: MIT R&D-samenwerkingsprojecten. Waar MIT Haalbaarheid bedoeld is voor één enkel bedrijf in de verkenningsfase, financiert MIT R&D echte gezamenlijke product-, proces- of dienstontwikkeling in TRL-fase vier tot en met zeven. Minimaal twee onafhankelijke mkb-bedrijven bundelen hun krachten en ontvangen vijfendertig procent directe cash-subsidie over hun gezamenlijke projectkosten, tot maar liefst driehonderdvijftigduizend euro subsidie bij een groot project.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "MIT R&D-Samenwerking 2026 — Kernparameters",
                    "subheading": "35% directe cash-subsidie voor gezamenlijke MKB-ontwikkeling",
                    "items": [
                        {"label": "Subsidiepercentage", "value": "35%", "note": "Directe cash over subsidiabele loon-, materiaal- en derdenkosten.", "tone": "primary"},
                        {"label": "Consortium-eis", "value": "≥ 2 MKB'ers", "note": "Minimaal 2 niet-verbonden, onafhankelijke mkb-ondernemingen.", "tone": "success"},
                        {"label": "Innovatiefase", "value": "TRL 4–7", "note": "Industrieel onderzoek en/of experimentele ontwikkeling tot prototype.", "tone": "neutral"},
                        {"label": "Tenderperiode 2026", "value": "9 jun – 15 sep", "note": "Geen dag-1 race: alle inzendingen vóór 15 sep 17:00 worden gerangschikt.", "tone": "warning"}
                    ],
                    "callout": "35% tot €350.000 cash + behoud van WBSO-mogelijkheden maakt MIT R&D de favoriete MKB-innovatiesubsidie van Nederland."
                }
            },
            {
                "title": "2. Klein R&D (€50k–€200k) vs. Groot R&D (€200k–€350k)",
                "durationSec": 80,
                "citation": "RNES § 3.4 art. 3.4.5 & Regionale Verordeningen",
                "spokenText": "Binnen de reguliere MIT R&D-tender bestaan twee categorieën met harde financiële bandbreedtes. Bij een Klein R&D-project ligt de totale subsidie tussen vijftigduizend en tweehonderdduizend euro, en ontvangt elke deelnemer tussen de vijfentwintigduizend en honderdduizend euro subsidie. Daarboven — dus vanaf één euro meer dan tweehonderdduizend tot en met driehonderdvijftigduizend euro subsidie — spreek je van een Groot R&D-project, waarin het maximum per deelnemer opschuift naar honderdvijfenzeventigduizend euro.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Financiële Bandbreedtes: Klein vs. Groot R&D (35%)",
                    "subheading": "Let op zowel projecttotalen als deelnemersminima en -maxima",
                    "items": [
                        {"label": "Klein R&D (Project)", "value": "€50k – €200k subsidie", "note": "Komt overeen met €142.858 – €571.428 aan subsidiabele kosten.", "tone": "primary"},
                        {"label": "Klein R&D (Per partner)", "value": "€25k – €100k subsidie", "note": "Elke deelnemer moet minstens ~€71.429 kosten dragen; max 70% van totaal.", "tone": "neutral"},
                        {"label": "Groot R&D (Project)", "value": "€200k – €350k subsidie", "note": "Kosten boven €571.428 tot €1.000.000 (of hoger met eigen bijdrage).", "tone": "success"},
                        {"label": "Groot R&D (Per partner)", "value": "€25k – €175k subsidie", "note": "Ook bij groot geldt: min. €25k/deelnemer en max. 70% kosten per partner.", "tone": "warning"}
                    ],
                    "callout": "Let op het deelplafond: maximaal 50% van het totale budget bij RVO en provincies mag naar Grote R&D-projecten gaan!"
                }
            },
            {
                "title": "3. De strategische knip bij €571.428 projectkosten",
                "durationSec": 75,
                "citation": "Deelplafondsystematiek RVO & Provincies 2026",
                "spokenText": "Waarom is de grens van tweehonderdduizend euro subsidie — precies vijfhonderdeenenzeventigduizend vierhonderdachtentwintig euro aan projectkosten — zo strategisch? Bij zowel RVO als de regionale loketten zoals Overijssel en Stimulus geldt namelijk een deelplafond: hoogstens de helft van het totaalbudget mag naar Grote projecten gaan! Bij één comma vijf miljoen euro budget passen er maar vier tot zes grote projecten in. Zit een klant rond vijfhonderdtachtigduizend euro kosten, dan win je vaak veel vaker door slim onder de tweehonderdduizend euro subsidie in Klein R&D te blijven!",
                "slide": {
                    "type": "case-math",
                    "heading": "Strategisch Sturen Rondom het Omslagpunt (€571.428)",
                    "subheading": "Wanneer €3.000 minder subsidie vragen je winstkans verdubbelt",
                    "items": [
                        {"label": "Plan zonder aanpassing", "value": "€580k → €203k", "note": "Valt in Groot R&D; concurreert met €1 mln-projecten om max. 50% budget.", "tone": "warning"},
                        {"label": "Slim geschaald plan", "value": "€570k → €199,5k", "note": "Valt in Klein R&D; verliest maar €3.500 subsidie, maar krijgt ruimere pot.", "tone": "success"},
                        {"label": "Echt groot project", "value": "€900k → €315k", "note": "Pas vanaf ~€750k+ kosten loont het echt om de Groot-tender in te gaan.", "tone": "primary"}
                    ],
                    "callout": "Adviesvuistregel: kies Groot R&D alleen als de subsidiebehoefte ruim boven €240.000 uitkomt (kosten > €685.000)."
                }
            },
            {
                "title": "4. Kwaliteitstender (9 jun – 15 sep) vs. Dag-1 Loting",
                "durationSec": 75,
                "citation": "MIT R&D Tenderprocedure 2026",
                "spokenText": "In tweeduizend zesentwintig liep de reguliere MIT R&D-tender van dinsdag negen juni negen uur 's ochtends tot en met dinsdag vijftien september vijf uur 's middags. Vergeet de hectiek van MIT Haalbaarheid: hier heeft op negen juni indienen nul zin! Integendeel, alle volledige aanvragen die tussen juni en vijftien september binnenkomen worden verzameld en door een onafhankelijke deskundigencommissie beoordeeld op kwaliteit. Alleen de hoogst gerangschikte projecten binnen het plafond ontvangen de subsidie.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Tendermechanisme (9 juni – 15 september 2026)",
                    "subheading": "Kwaliteit beslist de rangschikking — snelheid geeft nul bonus",
                    "items": [
                        {"label": "Indienperiode 2026", "value": "9 jun – 15 sep (17:00)", "note": "Ruim 3 maanden de tijd — benut die volledig voor kwaliteit!", "tone": "primary"},
                        {"label": "Verdeling", "value": "Kwaliteitsranking", "note": "Punten op Technologische vernieuwing, Economische waarde & Samenwerking (+ Impact).", "tone": "success"},
                        {"label": "Slagingspercentage", "value": "Selectief (~30%–45%)", "note": "Bijv. RVO landelijk 2025: 12 van 28 gerangschikte projecten gehonoreerd.", "tone": "warning"},
                        {"label": "Fatale deadline", "value": "15 sep 17:00:00", "note": "Eén minuut te laat of na sluiting aanvullen = onherroepelijk buiten de tender.", "tone": "danger"}
                    ],
                    "callout": "Gebruik juni, juli en augustus om te schaven aan het projectplan; dien idealiter enkele dagen vóór 15 september definitief in."
                }
            },
            {
                "title": "5. Top 3 valkuilen voor nieuwe MIT R&D-consortia",
                "durationSec": 75,
                "citation": "Afwijzingsgronden MIT R&D RVO & Provincies",
                "spokenText": "Welke beginnersfouten zie je het vaakst bij bedrijven die voor het eerst op MIT R&D afgaan? Fout één: denken dat een zusterbedrijf onder dezelfde holding als tweede partner telt — helaas, het moeten echt onafhankelijke, niet-verbonden mkb'ers zijn. Fout twee: vergeten dat iedere partner minimaal vijfentwintigduizend euro subsidie nodig heeft en één partij maximaal zeventig procent van de kosten mag dragen. En fout drie: starten of investeringsverplichtingen aangaan vóór het moment van indiening.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top 3 Beginnersfouten bij MIT R&D-Consortia",
                    "subheading": "Formele uitsluiting vóór de commissie het plan zelfs maar leest",
                    "items": [
                        {"label": "#1 Verbonden partners", "value": "Zelfde DGA/holding", "note": "Alleen onafhankelijke mkb-bedrijven tellen als partner.", "tone": "danger"},
                        {"label": "#2 Scheve kostenbalans", "value": "<€25k of >70%", "note": "Elke partner ≥€25k subsidie (≥€71.429 kosten) en ≤70% kostenanteil.", "tone": "danger"},
                        {"label": "#3 Te vroeg gestart", "value": "Vóór 9 jun–15 sep", "note": "Project en onomkeerbare verplichtingen mogen pas ná indiening starten.", "tone": "warning"}
                    ],
                    "callout": "Controleer deze drie formele eisen altijd in week 1 van de intake voordat een consortium uren steekt in het schrijven."
                }
            },
            {
                "title": "6. Planning van een succesvolle tender-aanvraag",
                "durationSec": 70,
                "citation": "Subvention Academy Tender-aanpak",
                "spokenText": "Een goede tenderplanning begint ruim vóór de zomer. In april en mei vorm je het consortium, doe je de MKB-toets over alle partners en check je via de RVO Loketwijzer welk regionaal of landelijk loket bevoegd is. In juni leg je het concept projectplan vast in de vaste RVO-structuur, in juli en augustus regel je de samenwerkingsovereenkomst en scherpe rekensommen, en rond zeven tot tien september rond je de laatste vierogencontrole af — ruim vóór de harde sluiting.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Ideale Tijdslijn voor MIT R&D (Mei – September)",
                    "subheading": "Zonder zomerstress naar een top-3 notering in de rangschikking",
                    "items": [
                        {"label": "Mei: Consortium & Loket", "value": "MKB & 70%-check", "note": "Onafhankelijkheid toetsen, loket kiezen via Loketwijzer & Klein/Groot bepalen.", "tone": "primary"},
                        {"label": "Juni: Planstructuur", "value": "3 Rankingcriteria", "note": "Werkpakketten, state-of-the-art, vernieuwing en verdienmodel uitschrijven.", "tone": "neutral"},
                        {"label": "Juli/Aug: Begroting & CA", "value": "Getekend akkoord", "note": "Uren/IKS-begroting sluitend maken en Consortium Agreement laten tekenen.", "tone": "warning"},
                        {"label": "≤10 Sep: Audit & Indienen", "value": "Voor 15 sep 17:00", "note": "Volledigheidscheck op alle OiM/MKB-verklaringen en ruim op tijd verzenden.", "tone": "success"}
                    ],
                    "callout": "Wie rond 10 september indient vermijdt vastlopende portals en last-minute ontbrekende handtekeningen op 15 september."
                }
            }
        ],
        "quiz": [
            {
                "question": "Hoeveel subsidie ontvangt een consortium binnen MIT R&D-samenwerking en wat zijn de bandbreedtes voor Klein versus Groot R&D?",
                "options": [
                    "40% subsidie: Klein €20k–€100k, Groot €100k–€200k",
                    "35% subsidie: Klein €50.000–€200.000 per project (€25k–€100k/deelnemer) en Groot €200.000–€350.000 (€25k–€175k/deelnemer)",
                    "50% subsidie voor elk consortium tot €500.000",
                    "25% subsidie uitsluitend in de vorm van een achtergestelde lening"
                ],
                "correct": 1,
                "explanation": "MIT R&D vergoedt 35% van de subsidiabele kosten: Klein R&D ligt tussen €50k en €200k (€25k–€100k per partner), Groot R&D tussen €200k en €350k (€25k–€175k per partner).",
                "citation": "RVO.nl/mit/rd-samenwerkingsprojecten"
            },
            {
                "question": "Hoe verliep de verdeling en de aanvraagperiode voor reguliere MIT R&D-samenwerking in 2026?",
                "options": [
                    "Op 7 april via notariële dag-1 loting",
                    "Als kwaliteitstender van 9 juni t/m 15 september (17:00), waarbij de hoogst gerangschikte aanvragen binnen het budget worden toegekend",
                    "Doorlopend hele jaar tot 31 december via de Belastingdienst",
                    "Via automatische loting onder alle indieners van juni"
                ],
                "correct": 1,
                "explanation": "MIT R&D is een kwaliteitstender die in 2026 liep van 9 juni (09:00) tot en met 15 september (17:00). Een onafhankelijke commissie beoordeelt en rangschikt alle voorstellen ná sluiting.",
                "citation": "MIT R&D Tender 2026"
            },
            {
                "question": "Een consortium van twee onafhankelijke mkb'ers heeft €585.000 aan subsidiabele ontwikkelkosten. Waarom kan het slim zijn om de begroting terug te brengen naar €570.000?",
                "options": [
                    "Omdat het project anders onder MIT Haalbaarheid valt",
                    "Omdat je bij €585.000 (€204.750 subsidie) nipt in Groot R&D valt waar max. 50% budget beschikbaar is, terwijl €570.000 (€199.500) in het ruimere Klein R&D-segment valt",
                    "Omdat boven €571.428 de WBSO vervalt",
                    "Omdat je bij Groot R&D verplicht 5 partners moet hebben"
                ],
                "correct": 1,
                "explanation": "Bij €571.428 kosten ligt precies de €200.000-subsidiegrens (35%). Voor een paar duizend euro extra in het krappe Groot-deelplafond belanden kan je slagingskans verlagen t.o.v. Klein R&D.",
                "citation": "Deelplafondsystematiek MIT R&D"
            },
            {
                "question": "Wat is de minimale subsidieomvang per afzonderlijke deelnemer in een MIT R&D-consortium (35%-regeling)?",
                "options": [
                    "€10.000 subsidie per deelnemer",
                    "€25.000 subsidie per deelnemer (wat neerkomt op minimaal circa €71.429 aan kosten per partner)",
                    "€50.000 subsidie per deelnemer",
                    "Er is geen minimum per deelnemer zolang het totaal €50.000 is"
                ],
                "correct": 1,
                "explanation": "Elke deelnemer moet minimaal €25.000 subsidie ontvangen (bij 35% betekent dat minstens €71.429 aan subsidiabele projectkosten) en niemand mag meer dan 70% van de projectkosten dragen.",
                "citation": "RNES § 3.4 & MIT R&D Voorwaarden"
            },
            {
                "question": "Mag een consortium van 1 mkb-bedrijf en 1 technische universiteit (of 1 multinational van 800 fte) gezamenlijk als twee aanvragers MIT R&D aanvragen?",
                "options": [
                    "Ja, zolang het mkb-bedrijf penvoerder is",
                    "Nee, het consortium moet bestaan uit ten minste twee zelfstandige, onafhankelijke mkb-ondernemingen; kennisinstellingen en grootbedrijven zijn geen subsidiabele aanvragers",
                    "Ja, mits de universiteit 50% korting geeft",
                    "Alleen binnen de categorie Groot R&D"
                ],
                "correct": 1,
                "explanation": "Alleen mkb-ondernemingen kunnen deelnemer/subsidieontvanger zijn in een MIT R&D-consortium (min. 2 onafhankelijke mkb'ers). Kennisinstellingen en grootbedrijven kunnen uitsluitend als ingehuurde derde bijdragen.",
                "citation": "RVO MIT R&D Voorwaarden"
            },
            {
                "question": "Welk deel van het totale MIT R&D-subsidieplafond mag bij RVO en de meeste regio's maximaal worden toegekend aan Grote R&D-projecten (€200k–€350k)?",
                "options": [
                    "Maximaal 10% van het totale budget",
                    "Maximaal 50% van het totale subsidieplafond",
                    "100% als er weinig kleine aanvragen zijn",
                    "Exact 75% voor grote en 25% voor kleine projecten"
                ],
                "correct": 1,
                "explanation": "Zowel RVO als regionale loketten hanteren een deelplafond waarbij ten hoogste 50% van het beschikbare MIT R&D-budget naar Grote R&D-samenwerkingsprojecten gaat.",
                "citation": "Stcrt. 2026 MIT R&D & RVO Budgetverdeling"
            }
        ],
        "onePager": [
            {"title": "35% Cash-Subsidie", "body": "Directe innovatiesubsidie voor gezamenlijke ontwikkeling (TRL 4–7) over eigen uren, materialen & derden."},
            {"title": "Klein vs. Groot R&D", "body": "Klein: €50k–€200k subsidie (€25k–€100k/partner). Groot: €200k–€350k subsidie (€25k–€175k/partner)."},
            {"title": "Deelplafond 50%", "body": "Max. 50% van elk budgetplafond gaat naar Groot R&D — stuur rond €571.428 kosten strategisch op Klein."},
            {"title": "Consortium-minimum", "body": "Minimaal 2 onafhankelijke, niet-verbonden mkb-ondernemingen (kennisinstelling/grootbedrijf alleen als derde)."},
            {"title": "Partnerlimieten", "body": "Elke deelnemer ≥€25.000 subsidie (≥€71.429 kosten) en geen enkele partner >70% van de projectkosten."},
            {"title": "Kwaliteitstender 2026", "body": "Indienperiode 9 juni 09:00 t/m 15 september 17:00; niet snelheid maar rangschikkingsscore beslist."},
            {"title": "Startverbod vooraf", "body": "Geen activiteiten starten of onomkeerbare verplichtingen aangaan vóór indiening van de aanvraag."},
            {"title": "Looptijd 2 Jaar", "body": "Start binnen 4 maanden na verleningsbeschikking; maximale projectduur 2 jaar (combineerbaar met WBSO)."}
        ]
    },
    {
        "id": 106,
        "code": "Module 106",
        "scheme": "MIT R&D",
        "track": "MIT R&D-Samenwerking: Tender & AI",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Kwaliteitstender (9 jun – 15 sep)",
        "title": "De Speciale MIT R&D AI-Tender 2026: Kansen voor IT-, Data- & AI-Consortia",
        "durationSec": 445,
        "durationLabel": "7:25",
        "estManualReadMin": 58,
        "teams": ["IT", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "MIT-RD-Samenwerking-Tender-2026.pdf & RVO.nl/mit/rd-samenwerkingsprojecten-ai (2026: 7 apr – 26 mei, €3,55 mln)",
        "legalBasis": "RNES § 3.4 (specifieke openstelling MIT R&D-samenwerkingsprojecten Artificiële Intelligentie / AiNed); AGVV (EU) 651/2014 art. 25",
        "context": {
            "policyWhy": "Om Nederlandse mkb-bedrijven versneld te laten profiteren van generatieve AI en machine learning richtte het Rijk binnen AiNed een aparte landelijke AI-tender op binnen MIT R&D. Omdat generieke AI-toepassingen vaak het onderspit dolven in regionale maakindustrie-tenders, opent deze landelijke AI-pot (€3.550.000 in 2026) een eigen route voor betrouwbare, mensgerichte AI-consortia.",
            "clientSignals": [
                "\"Wij bouwen samen een nieuw AI-project en willen in juni indienen voor de MIT AI-tender — dat loopt toch gelijk met de gewone MIT R&D?\" → NEE, OPGELET! In 2026 opende de AI-tender al eerder: van 7 april t/m 26 mei 2026!",
                "\"Beide AI-partners zitten in Noord-Brabant; moeten we de AI-tender dan bij Stimulus indienen?\" → Nee! De speciale MIT R&D AI-tender is ALLÉÉN landelijk bij RVO beschikbaar, ongeacht waar de partners zitten!",
                "\"We zetten de OpenAI-API op een bestaande CRM-koppeling en noemen dat een AI-project — maakt dat kans?\" → Kansloos! Het moet gaan om echte ontwikkeling/toepassing van generatieve AI of machine learning met technologische vernieuwing binnen een werkgebied van AIC4NL.",
                "\"Hoeveel van de indieners haalden in 2026 eigenlijk de eindstreep bij de AI-tender?\" → Het is een pittige competitie: van de 77 gerangschikte voorstellen in 2026 kregen er 18 subsidie uit het budget van €3,55 mln!",
                "\"Zijn er extra documenten vereist vergeleken met de gewone AI-aanpak?\" → Ja: RVO eist expliciet het ingevulde 'Beslisschema' en de getekende 'Verklaring geen onderneming in moeilijkheden', plus onderbouwing van mensgerichte/betrouwbare AI en AIC4NL-fit.",
                "\"Als we in mei worden afgewezen bij de AI-tender, mogen we het plan dan bijschaven en in september bij de gewone MIT R&D indienen?\" → Ja, mits het project nog NIET is gestart! Dat maakt twee kansen in één jaar mogelijk voor een goed AI-consortium."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Winnend AI-consortium (Klein AI R&D, €500k)",
                    "title": "Multimodale akoestische/visuele AI voor industriële storingsdetectie",
                    "sector": "IT + Industrie (14 fte & 38 fte)",
                    "investment": "€500.000 totale ontwikkelkosten (€260k AI-softwarebedrijf, €240k sensormaker) voor edge-ML + explainable AI",
                    "calculation": "35% subsidie = €175.000 via landelijke RVO AI-tender (voorschot tot 90% in termijnen). Project adresseert AIC4NL-werkgebied Industrie & Productie en bevat transparante bias-/datakwaliteitswaarborgen.",
                    "outcome": "Scoort hoog in de AI-tender (top-18 van 77 aanvragen) dankzij eigen modelontwikkeling + mensgerichte AI-architectuur."
                },
                {
                    "label": "Casus B — Afgewezen 'API-wrapper' zonder ML-R&D & te laat gestart",
                    "title": "Prompt-schil boven standaard LLM als niet-innovatief afgewezen",
                    "sector": "IT (8 fte & 11 fte)",
                    "investment": "€280.000 kosten voor het koppelen van een standaard LLM-API aan advocatendossiers zonder eigen modeltraining of mensgerichte validatie",
                    "calculation": "Commissie geeft <10 punten op Technologische vernieuwing (enkel applicatie-integratie van bestaande AI) en mist aantoonbare bijdrage aan betrouwbare/mensgerichte AI of AIC4NL-uitdaging.",
                    "outcome": "Onder de minimumdrempel (<50 pt / <10 pt op een criterium) en dus afgewezen ongeacht het resterende budget."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "De eerdere voorjaarsdeadline (april–mei) verwarren met de reguliere R&D-tender (juni–sep)",
                    "risk": "Wie in mei pas begint met kijken naar de AI-tender omdat de reguliere MIT R&D op 9 juni start, is voor de AI-ronde (in 2026: 7 april – 26 mei) al te laat.",
                    "recovery": "Begin de AI-consortiumintake al in januari/februari tegelijk met MIT Haalbaarheid, zodat je vóór begin april startklaar bent."
                },
                {
                    "rank": "#2",
                    "title": "Een simpele API-koppeling of standaard chatbot presenteren als R&D-innovatie",
                    "risk": "In een selectieve tender (18 van 77 winnaars in 2026) scoren wrappers rond standaard commerciële LLM's zeer laag op technologische vernieuwing.",
                    "recovery": "Leg de technische uitdaging scherp bloot: eigen domeinspecifieke fine-tuning, federatief leren, edge-compressie, hallucinatiereductie of synthetische datageneratie."
                },
                {
                    "rank": "#3",
                    "title": "Het werkgebied van AIC4NL, betrouwbare/mensgerichte AI en OiM-verklaringen onderschatten",
                    "risk": "Zonder concrete aansluiting op AIC4NL, uitleg over mensgerichte/ethische AI (EU AI Act) én het verplichte RVO-beslisschema OiM riskeer je directe puntverliezen of formele weigering.",
                    "recovery": "Wijd een expliciete sectie aan mensgerichte/betrouwbare AI (governance, uitlegbaarheid, datakwaliteit) en laat elke partner vroeg het OiM-beslisschema en organogram compleet invullen."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. AI-inhouds- & AIC4NL-toets (feb)", "detail": "Check of het project echt generatieve AI / ML ontwikkelt, een nieuw probleem in een AIC4NL-werkgebied oplost en betrouwbare AI omarmt."},
                {"step": "2. Landelijk RVO & OiM-check (mrt)", "detail": "Verifieer alle MKB-grenzen + Beslisschema geen onderneming in moeilijkheden (en organogram/jaarrapport) voor alle partners."},
                {"step": "3. AI-projectplan schrijven (apr)", "detail": "Werk technologische ML-uitdagingen, datastrategie, mensgerichtheid (AI Act) en economische valorisatie scherp uit in het RVO AI-format."},
                {"step": "4. Vóór 26 mei indienen + Reserveplan", "detail": "Dien in via het landelijke RVO-portaal (voorschot tot 90%) en houd startdatum ná indiening aan zodat bij afwijzing nog de juni–sep reguliere tender resteert."}
            ],
            "nlBestPractice": "Zie de speciale MIT R&D AI-tender niet als vervanger van reguliere MIT R&D, maar als extra vroege kans in april/mei! Zolang het consortium ná indiening in mei nog niet start met het project, kun je bij een krappe afwijzing de feedback van RVO gebruiken om het plan te verbeteren en in september alsnog in te dienen bij de reguliere regionale of landelijke tender.",
            "stackingLinks": [
                {"label": "Eerst basisvoorwaarden Klein vs Groot MIT R&D (ook geldig voor AI) bekijken", "relation": "Combineren", "targetModuleId": 105},
                {"label": "AI-uren verder verlagen via WBSO AI & Programmatuur", "relation": "Combineren", "targetModuleId": 53},
                {"label": "Hoe de 3 RVO-rankingcriteria (plus maatschappelijke impact) werken", "relation": "Combineren", "targetModuleId": 109}
            ]
        },
        "scenes": [
            {
                "title": "1. Waarom een aparte MIT R&D AI-tender? (2026: €3,55 mln)",
                "durationSec": 75,
                "citation": "RVO.nl/mit/rd-samenwerkingsprojecten-ai (Tender 2026)",
                "spokenText": "Nederland wil niet achterblijven in de mondiale AI-race. Daarom bestaat er naast de reguliere MIT R&D-ronde een aparte landelijke tender speciaal voor Artificiële Intelligentie, gefinancierd vanuit het AiNed-programma. In tweeduizend zesentwintig stelde RVO hiervoor drie komma vijfenvijftig miljoen euro beschikbaar. Maar pas op met je agenda: waar de reguliere tender in juni opent, liep deze AI-tender al vroeg in het voorjaar — van zeven april tot en met zesentwintig mei!",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "MIT R&D AI-Tender 2026 — Kerncijfers RVO",
                    "subheading": "Apart landelijk budget buiten de provinciale MIT-loketten om",
                    "items": [
                        {"label": "Tendervenster 2026", "value": "7 apr – 26 mei", "note": "Korte periode van 7 weken in het voorjaar (vóór de gewone R&D-ronde!).", "tone": "warning"},
                        {"label": "Landelijk AI-budget", "value": "€3.550.000", "note": "Uitsluitend landelijk RVO-loket (ook als beide partners in 1 regio zitten).", "tone": "primary"},
                        {"label": "Competitie 2026", "value": "18 van 77", "note": "77 voorstellen gerangschikt; 18 winnaars (~23% honorering)!", "tone": "danger"},
                        {"label": "Steun & Voorschot", "value": "35% · 90% vooraf", "note": "Zelfde bedragen Klein/Groot (€50k–€350k), maar RVO keert tot 90% voorschot uit.", "tone": "success"}
                    ],
                    "callout": "Zowel kleine (€50k–€200k) als grote (€200k–€350k) AI-consortia kunnen hier aanvragen — voorbereiding start in februari!"
                }
            },
            {
                "title": "2. De drie verplichte AI-inhoudscriteria van RVO",
                "durationSec": 80,
                "citation": "RVO Thema AI & AIC4NL Voorwaarden 2026",
                "spokenText": "Niet elk softwareproject met het label 'AI' mag zomaar meedoen aan deze tender. RVO hanteert drie specifieke inhoudelijke toetsen bovenop de standaard MIT R&D-regels. Ten eerste moet het project bijdragen aan de ontwikkeling en inzet van generatieve AI en/of machine learning. Ten tweede moet het een duidelijke aanpak bevatten voor betrouwbare en mensgerichte AI. En ten derde moet het een aantoonbaar nieuwe oplossing bieden voor één of meer werkgebieden van de AI Coalitie voor Nederland, de AIC4NL.",
                "slide": {
                    "type": "rules-list",
                    "heading": "De 3 Specifieke AI-Toetsingseisen van RVO",
                    "subheading": "Naast alle reguliere MIT R&D-eisen (≥2 mkb'ers, 35%, ≤70% kosten)",
                    "items": [
                        {"label": "1. GenAI & Machine Learning", "value": "Echte ML/GenAI R&D", "note": "Geen simpele API-koppeling of vaste als-dan-regels, maar echte AI-ontwikkeling.", "tone": "primary"},
                        {"label": "2. Betrouwbaar & Mensgericht", "value": "Responsible AI", "note": "Uitlegbaarheid, privacy-by-design, bias-preventie en human-in-the-loop (AI Act).", "tone": "success"},
                        {"label": "3. AIC4NL Werkgebied", "value": "Aantoonbaar nieuw", "note": "Oplossing binnen een van de AIC4NL-domeinen (bijv. Zorg, Agrifood, Industrie, Mobiliteit).", "tone": "warning"}
                    ],
                    "callout": "Lees vóór het schrijven de werkgebieden van AIC4NL door en benoem expliciet welk maatschappelijk domeinknelpunt je oplost."
                }
            },
            {
                "title": "3. Hoe onderscheid je echte AI-R&D van een 'API-wrapper'?",
                "durationSec": 75,
                "citation": "Praktijkbeoordeling MIT AI-Commissie 2026",
                "spokenText": "Met zevenenzeventig gerangschikte voorstellen voor slechts achttien beschikbare plekken is de concurrentie bij de AI-tender moordend. Wie alleen een bestaande clouddienst of ChatGPT-API aan een database koppelt, valt direct onder de minimumgrens van tien punten op technologische vernieuwing. Wat scoort wél? Eigen domeinspecifieke architecturen, het oplossen van schaarse of vervuilde trainingsdata via synthetische data, edge-AI op energiezuinige chips, of verifieerbare RAG-systemen zonder hallucinaties in kritieke sectoren.",
                "slide": {
                    "type": "signals",
                    "heading": "Hoog scoren vs. Afvallen in de AI-Tender",
                    "subheading": "Technologische diepgang scheidt de top-18 van de andere 59 aanvragen",
                    "items": [
                        {"label": "Laag risico / Wrapper", "value": "Kansloos (<10 pt)", "note": "Prompting of UI bouwen rond standaard LLM-API's van Big Tech.", "tone": "danger"},
                        {"label": "Domein-ML & Edge", "value": "Sterke R&D-kern", "note": "Multimodale sensorfusie, edge-inference, eigen modelcompressie of federated learning.", "tone": "success"},
                        {"label": "Hallucinatie & Validatie", "value": "Betrouwbare AI", "note": "Meetbare betrouwbaarheidsarchitectuur voor zorg, techniek of industrie.", "tone": "primary"},
                        {"label": "Unieke datapositie", "value": "Consortiumkracht", "note": "Partner A levert unieke industriële dataset/domeinkennis; Partner B bouwt het AI-model.", "tone": "success"}
                    ],
                    "callout": "De gouden consortiumformule: één mkb-AI-specialist + één domein-mkb'er met unieke praktijkdata en eerste markttoegang!"
                }
            },
            {
                "title": "4. Landelijk loket, OiM-beslisschema & beslistermijn",
                "durationSec": 75,
                "citation": "RVO Indieningsregels AI-Tender 2026",
                "spokenText": "Een belangrijk formeel punt bij de AI-tender: je kijkt niet naar provincies! Ook als beide mkb-ers in dezelfde straat in Eindhoven of Groningen zitten, dien je de AI-aanvraag in bij het landelijke RVO-loket. Vergeet daarbij nooit de extra verplichte OiM-documenten: RVO verlangt bij de AI-tender zowel het ingevulde 'Beslisschema Verklaring geen onderneming in moeilijkheden' als de getekende verklaring zelf, plus indien nodig een organogram en jaarrapport. Binnen dertien weken na sluiting neemt RVO een besluit.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Formele Bijzonderheden bij RVO AI-Indiening",
                    "subheading": "Eén verkeerde bijlage kost je deelname in de landelijke rangschikking",
                    "items": [
                        {"label": "Bevoegd loket", "value": "Altijd RVO Landelijk", "note": "Geen provinciale loketwijzer nodig voor AI-tender (100% landelijk budget).", "tone": "primary"},
                        {"label": "Verplichte OiM-set", "value": "Beslisschema + Verklaring", "note": "Voor élke partner meesturen (+ evt. organogram & laatste jaarrapport).", "tone": "danger"},
                        {"label": "Beslistermijn", "value": "13 weken (+13 wkn)", "note": "RVO beslist binnen 13 weken na 26 mei (mag eenmaal met 13 weken verlengen).", "tone": "neutral"},
                        {"label": "Voorschotregime", "value": "Tot 90% in termijnen", "note": "Gunstige liquiditeitsfinanciering gedurende de 2-jarige looptijd.", "tone": "success"}
                    ],
                    "callout": "Check de OiM-status van alle partners al vóór 1 april — als één partner in moeilijkheden zit, wordt het hele consortium afgewezen!"
                }
            },
            {
                "title": "5. Slimme dubbelstrategie: Mei (AI-tender) + September (Regulier)",
                "durationSec": 70,
                "citation": "Strategische Tenderplanning Advieskantoor",
                "spokenText": "Kijk eens hoe slim je de kalender van mei en september in kunt zetten voor een AI-consortium. Omdat de AI-tender sluit op zesentwintig mei en je het project pas na indiening mag starten, adviseren veel topkantoren het consortium om nog even te wachten met starten tot het besluit valt — of een variant klaar te houden. Wordt de aanvraag in een druk bezette AI-tender net buiten budget gerangschikt? Dan verwerk je de RVO-feedback en dien je in september opnieuw in bij het regionale loket!",
                "slide": {
                    "type": "case-math",
                    "heading": "Twee Kansen in Eén Jaar voor AI-Consortia",
                    "subheading": "Mits het project na 26 mei nog niet gestart is!",
                    "items": [
                        {"label": "Stap 1: April/Mei", "value": "AI-tender RVO", "note": "Kans in landelijke €3,55 mln AI-pot (sluiting 26 mei); uitslag in augustus.", "tone": "primary"},
                        {"label": "Bij winst (Top-18)", "value": "Direct starten", "note": "€50k–€350k cash + tot 90% voorschot binnen het AiNed-programma.", "tone": "success"},
                        {"label": "Bij 'buiten budget'", "value": "Regulier ≤15 sep", "note": "Verwerk commissiefeedback en dien vóór 15 sep in bij de provincie of RVO!", "tone": "warning"}
                    ],
                    "callout": "Voorwaarde voor herkansing in september: de werkzaamheden en verplichtingen mogen na 26 mei nog níet gestart zijn!"
                }
            },
            {
                "title": "6. Stappenplan om bij de top-18 AI-winnaars te horen",
                "durationSec": 70,
                "citation": "Subvention Academy AI-Tender Protocol",
                "spokenText": "Tot slot vier stappen om in de krappe top vijfentwintig procent van de AI-tender te eindigen. Stap één: koppel een echte AI-ontwikkelaar aan een domeinpartner met een uniek marktprobleem en eigen data. Stap twee: formuleer drie meetbare ML- of GenAI-uitdagingen waarom bestaande modellen falen. Stap drie: werk de AI Act- en ethiekparagraaf serieus uit onder betrouwbare AI. En stap vier: combineer straks de eigen AI-uren met WBSO AI binnen de Europese AGVV-grenzen.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Staps Blauwdruk voor een Winnende AI-Tender",
                    "subheading": "Zo kom je door de strenge selectie van 18 op 77 aanvragen",
                    "items": [
                        {"label": "1. Sterke AI+Domein mix", "value": "Data + Tech", "note": "Combineer diepe ML-kennis met een partner die domeindata en afzet bezit.", "tone": "primary"},
                        {"label": "2. Echte ML-onzekerheid", "value": "Geen API-schil", "note": "Onderbouw modelarchitectuur, foutmarges, datakwaliteit en schaalbaarheid.", "tone": "success"},
                        {"label": "3. Responsible AI & AIC4NL", "value": "Betrouwbaarheid", "note": "Benoem expliciet AI Act, menselijke controle, privacy en het AIC4NL-domein.", "tone": "warning"},
                        {"label": "4. Vroege OiM-check & WBSO", "value": "Feb/Mrt klaar", "note": "Lever alle OiM-formulieren foutloos aan vóór 26 mei en koppel met WBSO.", "tone": "neutral"}
                    ],
                    "callout": "Vergeet nooit: een AI-consortium scoort pas echt hoog als zowel het AI-algoritme als de sectorale impact overtuigt."
                }
            }
        ],
        "quiz": [
            {
                "question": "Bij welk loket dien je een aanvraag voor de speciale MIT R&D AI-tender in?",
                "options": [
                    "Bij het provinciale loket waar de penvoerder gevestigd is",
                    "Altijd bij het landelijke RVO-loket, ongeacht in welke provincie de deelnemers zitten",
                    "Naar keuze bij SNN of Stimulus",
                    "Via de gemeente waar het datacentrum staat"
                ],
                "correct": 1,
                "explanation": "Voor de MIT R&D AI-tender (AiNed) is uitsluitend landelijk budget beschikbaar en verloopt elke aanvraag via het landelijke RVO-loket.",
                "citation": "RVO.nl/mit/rd-samenwerkingsprojecten-ai"
            },
            {
                "question": "Wanneer liep de aanvraagperiode voor de MIT R&D AI-tender in 2026 en wat was het budget?",
                "options": [
                    "Van 9 juni t/m 15 september met een budget van €20 miljoen",
                    "Van 7 april t/m 26 mei 2026 met een landelijk budget van €3.550.000",
                    "Van 1 januari t/m 31 december zonder budgetplafond",
                    "Uitsluitend op 7 april via notariële loting"
                ],
                "correct": 1,
                "explanation": "In 2026 opende de AI-tender aanzienlijk eerder dan de reguliere MIT R&D-ronde: van 7 april 09:00 tot 26 mei 17:00, met een totaal budget van €3.550.000.",
                "citation": "RVO MIT R&D AI 2026"
            },
            {
                "question": "Welke drie specifieke AI-eisen stelt RVO in de AI-tender bovenop de reguliere MIT R&D-regels?",
                "options": [
                    "Het moet alleen een website met chatbot zijn, zonder winstoogmerk en met een universiteit",
                    "Het draagt bij aan generatieve AI/machine learning, hanteert een betrouwbare/mensgerichte AI-aanpak en biedt een nieuwe oplossing voor een werkgebied van AIC4NL",
                    "Het moet volledig open-source zijn en gebouwd in Python",
                    "Het mag uitsluitend betrekking hebben op defensie en cryptografie"
                ],
                "correct": 1,
                "explanation": "RVO eist bijdrage aan generatieve AI en/of machine learning, oog voor betrouwbare en mensgerichte AI en een aantoonbaar nieuwe oplossing voor één of meer werkgebieden van AIC4NL.",
                "citation": "RVO Voorwaarden MIT AI 2026"
            },
            {
                "question": "Waarom valt een project dat alleen een commerciële LLM-API (zoals GPT) koppelt aan een bestaand klantportaal meestal af in de AI-tender?",
                "options": [
                    "Omdat API's verboden zijn bij Nederlandse bedrijven",
                    "Omdat er onvoldoende technologische vernieuwing / AI-R&D in zit (concurrentie is hoog: in 2026 slechts 18 winnaars op 77 voorstellen)",
                    "Omdat RVO geen Engelse taalmodellen toestaat",
                    "Omdat zulke aanvragen verplicht onder MIT Haalbaarheid vallen"
                ],
                "correct": 1,
                "explanation": "De AI-tender is zeer selectief (18 van 77 voorstellen gehonoreerd in 2026). Zuivere applicatie-integratie van bestaande AI scoort <10 punten op technologische vernieuwing.",
                "citation": "RVO Uitslagen & Beoordeling AI-Tender 2026"
            },
            {
                "question": "Welke extra verplichte documenten rond financiële gezondheid wijst RVO expliciet aan als afwijzingsrisico bij de AI-tender?",
                "options": [
                    "Een bankgarantie van €100.000 per partner",
                    "Het ingevulde 'Beslisschema' en de ondertekende 'Verklaring geen onderneming in moeilijkheden' (plus evt. organogram en jaarrapport)",
                    "Een verklaring omtrent gedrag (VOG) van de CTO",
                    "Een ondertekende koopintentieverklaring van vijf klanten"
                ],
                "correct": 1,
                "explanation": "Als één bedrijf in het consortium een onderneming in moeilijkheden is, wordt de hele aanvraag afgewezen. RVO eist daarom het beslisschema en de verklaring OiM plus onderliggende bijlagen.",
                "citation": "RVO AI-Tender Checklist 2026"
            },
            {
                "question": "Een AI-consortium wordt in augustus bij de AI-tender net 'buiten budget' gerangschikt, maar heeft het project nog niet gestart. Wat is een slimme strategische zet?",
                "options": [
                    "Het hele project alsnog met terugwerkende kracht declareren bij RVO",
                    "De feedback uit het RVO-besluit verwerken en het verbeterde voorstel vóór 15 september alsnog indienen bij de reguliere (regionale/landelijke) MIT R&D-tender",
                    "Zonder partner een nieuw AI-project indienen onder MIT Haalbaarheid voor €200.000",
                    "Bezwaar maken met als enige argument dat je het budget te laag vindt"
                ],
                "correct": 1,
                "explanation": "Omdat het project nog niet gestart is en de reguliere MIT R&D-tender pas op 15 september sluit, kan een afgewezen voorstel verbeterd worden heringediend in de reguliere ronde.",
                "citation": "Tenderplanning MIT R&D 2026"
            }
        ],
        "onePager": [
            {"title": "Alleen Landelijk RVO", "body": "MIT R&D AI loopt 100% via het landelijke RVO-loket — nooit via regionale of provinciale portalen."},
            {"title": "Vroege Voorjaarsronde", "body": "In 2026: 7 april t/m 26 mei (7 weken), ruim vóór de reguliere juni–september MIT R&D-tender."},
            {"title": "Budget & Selectiviteit", "body": "€3.550.000 budget in 2026; slechts 18 van 77 voorstellen (~23%) gehonoreerd (Klein én Groot mogelijk)."},
            {"title": "Techniek: ML / GenAI", "body": "Echte ontwikkeling in machine learning en/of generatieve AI — geen simpele API-wrapper of integratie."},
            {"title": "Betrouwbaar & AIC4NL", "body": "Verplichte aandacht voor betrouwbare/mensgerichte AI (AI Act) + nieuw voor werkgebied van AIC4NL."},
            {"title": "Gouden Consortiummix", "body": "Koppel een gespecialiseerde AI-ontwikkelaar aan een domein-mkb'er met unieke praktijkdata en markttoegang."},
            {"title": "OiM-Dossier Verplicht", "body": "Beslisschema én Verklaring geen onderneming in moeilijkheden (+ organogram/jaarrapport) van elke partner."},
            {"title": "90% Voorschot & Plan-B", "body": "RVO keert tot 90% voorschot uit. Niet gewonnen maar nog niet gestart? Herindienen vóór 15 sep in reguliere R&D!"}
        ]
    },
])

MODULES.extend([
    {
        "id": 107,
        "code": "Module 107",
        "scheme": "MIT R&D",
        "track": "MIT R&D-Samenwerking: Tender & AI",
        "level": "Basis",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Kwaliteitstender (9 jun – 15 sep)",
        "title": "Consortium-Eisen (#1 Valkuil): ≥2 Onafhankelijke MKB'ers, Geen Verbonden DGA & Max. 70% Kosten",
        "durationSec": 430,
        "durationLabel": "7:10",
        "estManualReadMin": 50,
        "teams": ["IT", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "MIT-RD-Samenwerking-Tender-2026.pdf & RVO Voorwaarden Samenwerkingsverband 2026",
        "legalBasis": "RNES § 3.4 art. 3.4.5; AGVV (EU) 651/2014 art. 25 lid 6 sub b onder i (daadwerkelijke samenwerking tussen onafhankelijke kmo's)",
        "context": {
            "policyWhy": "De 35%-subsidie en samenwerkingstoeslag onder de AGVV vereisen een écht samenwerkingsverband waarin minimaal twee zelfstandige ondernemingen risico's en resultaten delen. Zonder strenge controle op onderlinge onafhankelijkheid en een maximale kostenverdeling van 70% zouden holdings of opdrachtgever-leverancierrelaties het tenderbudget wegkapen.",
            "clientSignals": [
                "\"Ik heb twee BV's onder mijn eigen persoonlijke holding: een machinefabriek en een software-BV. Samen zijn wij toch een mooi consortium?\" → #1 AFWIJZINGSVALKUIL! Beide BV's hebben dezelfde DGA/moeder en zijn verbonden ondernemingen — dat telt als 1 partij!",
                "\"Partner A betaalt €360.000 van het project en Partner B doet voor €40.000 mee om aan de 2-partnereis te voldoen\" → DUBBEL FOUT! Partner A draagt 90% (>70% max!) én Partner B krijgt maar €14.000 subsidie (<€25.000 minimum!).",
                "\"De technische universiteit of een multinational doet mee als onze tweede consortiumpartner\" → ONJUIST! Alleen mkb-ondernemingen zijn subsidiabele consortiumdeelnemers; grootbedrijf/universiteit kan alleen ingehuurd worden als derde.",
                "\"Onze zwager heeft een engineeringbedrijf op hetzelfde bedrijventerrein en we werken samen op dezelfde markt — zijn we onafhankelijk?\" → ALARM! Controleer familiaire banden en aangrenzende markten onder AGVV Bijlage I art. 3 lid 3!",
                "\"Partner B werkt puur als uurtje-factuurtje onderaannemer zonder inspraak of rechten op het eindresultaat\" → GEVAAR! Bij gebrek aan 'daadwerkelijke samenwerking' (gedeeld risico + gedeelde resultaten) vervalt de samenwerkingstoeslag en de MIT-subsidie!",
                "\"We zetten een derde mkb-er erbij met €75.000 kosten; mag die naast ons tweeën ook gewoon partner zijn?\" → Ja! Drie of vier onafhankelijke mkb'ers is vaak zelfs sterker, zolang elke partner ≥€25.000 subsidie krijgt."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Afwijzing op verbonden DGA & 70%-regel (Reparatie)",
                    "title": "Herstructurering van een vastgelopen consortium rond één DGA-holding",
                    "sector": "Industrie / IT (28 fte)",
                    "investment": "Oorspronkelijk: Holding X bezit 60% van BV A (€300k kosten) en 100% van BV B (€150k kosten)",
                    "calculation": "Omdat Holding X in beide >50% houdt zijn BV A en BV B verbonden → slechts 1 mkb-er! Oplossing: BV A (€280k = 66,7% kosten, €98k subsidie) haalt onafhankelijke software-mkb C (€140k = 33,3%, €49k subsidie) aan boord.",
                    "outcome": "Consortium voldoet aan ≥2 onafhankelijke mkb'ers, ≤70% kosten en ≥€25.000 subsidie per partner (€147k totaal)."
                },
                {
                    "label": "Casus B — Driepartijen-consortium perfect binnen alle bandbreedtes",
                    "title": "Drie complementaire mkb'ers bouwen geautomatiseerde sorteerlijn",
                    "sector": "Industrie / Agrarisch (3 partners)",
                    "investment": "€600.000 projectkosten: Machinebouwer A €360.000 (60%), Vision-AI B €150.000 (25%), Testbedrijf C €90.000 (15%)",
                    "calculation": "35% subsidie = €210.000 (Groot R&D): Partner A €126.000 (≤€175k), Partner B €52.500, Partner C €31.500 (≥€25k). Max. kostenandel = 60% (≤70%).",
                    "outcome": "Optimale risicospreiding over de hele waardeketen binnen alle formele grenswaarden."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Verbonden BV's van dezelfde DGA, holding of stichting als consortium indienen",
                    "risk": "Twee BV's onder dezelfde moeder, holding of meerderheidsaandeelhouder worden juridisch gezien als één onderneming; het consortium wordt zonder verdere beoordeling afgewezen.",
                    "recovery": "Check vooraf het hele KvK- en UBO-register van alle partners; zit er een onderlinge aandelenrelatie of gezamenlijke grootaandeelhouder >50% (of >25% invloed), vervang dan één partner."
                },
                {
                    "rank": "#2",
                    "title": "De 70%-kostendrempel of de €25.000-minimumsubsidie per partner schenden",
                    "risk": "Eén kleine wijziging in uren of materialen tijdens het begroten kan een dominante partner over 70,1% tillen of de kleinste partner onder €25.000 subsidie (€71.429 kosten) drukken.",
                    "recovery": "Houd een beleidsmarge aan: begroot de grootste partner op maximaal 65%–67% en elke kleine partner op minstens €80.000 aan kosten (€28.000 subsidie)."
                },
                {
                    "rank": "#3",
                    "title": "Een verkapt opdrachtgever-onderaannemer contract verpakken als consortium",
                    "risk": "Als één partner alleen uren verkoopt tegen vaste betaling en nul commercieel belang of IP-recht op het resultaat heeft, erkent RVO geen 'daadwerkelijke samenwerking'.",
                    "recovery": "Leg in zowel het projectplan als de Consortium Agreement vast hoe alle partners technisch risico lopen, bijdragen aan R&D en resultaten gezamenlijk exploiteren."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Onafhankelijkheidstoets", "detail": "Vraag uittreksels & aandeelhoudersregisters van alle partners op en sluit >50% gedeelde eigendom of nauwe familiebanden op dezelfde markt uit."},
                {"step": "2. Kostenverdeling balanceren", "detail": "Controleer in Excel dat elke partner tussen €25k en €100k/€175k subsidie valt en geen enkele deelnemer >70% van de projectkosten draagt."},
                {"step": "3. Derdenrollen juist plaatsen", "detail": "Verplaats eventuele universiteiten, TNO of grootbedrijven naar de regel 'kosten derden' (maximaal onderbouwd zonder consortiumstatus)."},
                {"step": "4. Gedeeld risico & IP borgen", "detail": "Controleer of elke partner werkelijk R&D-taken uitvoert en recht krijgt op exploitatie of licentiëring van de resultaten."}
            ],
            "nlBestPractice": "Stuur nieuwe consortia altijd weg van een 70/30-randje: mik op een 60/40- of 50/30/20-verdeling en minstens €80.000 kosten per partij. Zo blijf je ook bij kleine vaststellingscorrecties ruim boven €25.000 subsidie en onder de 70%-grens.",
            "stackingLinks": [
                {"label": "Specialist: Partner- en verbonden ondernemingen exact doorrekenen (≥25%/≥50%)", "relation": "Combineren", "targetModuleId": 108},
                {"label": "Hoe je de 3 RVO-rankingcriteria hoog laat scoren rondom deze samenwerking", "relation": "Combineren", "targetModuleId": 109},
                {"label": "Rechten, IP en exit vastleggen in de Samenwerkingsovereenkomst", "relation": "Vervolgstap", "targetModuleId": 112}
            ]
        },
        "scenes": [
            {
                "title": "1. De #1 Valkuil in MIT R&D: Wat is een 'onafhankelijk consortium'?",
                "durationSec": 75,
                "citation": "RVO MIT R&D Voorwaarden & AGVV art. 25",
                "spokenText": "Vraag een ervaren MIT-beoordelaar wat de nummer één formele afwijzingsreden is in heel Nederland, en het antwoord is unaniem: niet-onafhankelijke partners! Veel ondernemers denken heel creatief: ik heb al een machinebouw-bv en een aparte software-bv onder mijn holding, dus ik richt zelf een mooi consortium op. Mis! Twee bedrijven met dezelfde DGA, holding of meerderheidsaandeelhouder zijn verbonden ondernemingen. Voor de MIT-regeling tellen zij als één en hetzelfde bedrijf — en één partner is nul consortium.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Consortium-Valkuil #1: Schijnsamenwerking & Verbondenheid",
                    "subheading": "Waarom twee BV's van één eigenaar nooit een geldig consortium zijn",
                    "items": [
                        {"label": "Zelfde holding / DGA", "value": "Verbonden = 1 partij", "note": "Twee dochter-BV's met >50% gedeelde eigendom vormen géén consortium.", "tone": "danger"},
                        {"label": "Kruislingse deelneming", "value": "Check ≥25% / >50%", "note": "Als Partner A >50% in Partner B bezit zijn zij direct verbonden.", "tone": "danger"},
                        {"label": "Familieband + zelfde markt", "value": "Verborgen link", "note": "Partner-BV's van familieleden op dezelfde markt kunnen ook als verbonden gelden!", "tone": "warning"}
                    ],
                    "callout": "Vuistregel: beide partners moeten volledig los van elkaar staan en zelfstandig ondernemen buiten elkaars zeggenschap."
                }
            },
            {
                "title": "2. De 70%-regel én de €25.000-ondergrens per deelnemer",
                "durationSec": 75,
                "citation": "RNES § 3.4 & Regionale Verordeningen MIT R&D",
                "spokenText": "Naast onafhankelijkheid gelden twee harde getalsregels voor de verdeling van het geld binnen het consortium. Regel één: geen enkele deelnemer mag meer dan zeventig procent van de totale subsidiabele projectkosten voor zijn rekening nemen. Dat voorkomt dat één groot mkb-er een minipartner als excuus meeneemt. Regel twee: elke deelnemer moet minstens vijfentwintigduizend euro subsidie ontvangen, wat bij vijfendertig procent neerkomt op minimaal eenenzeventigduizend vierhonderdnegenentwintig euro aan eigen subsidiabele kosten per partner.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Harde Financiële Verdelingsregels binnen het Consortium",
                    "subheading": "Geldt zowel bij aanvraag als bij definitieve vaststelling",
                    "items": [
                        {"label": "Max. aandeel 1 partner", "value": "≤ 70% kosten", "note": "Niemand mag meer dan 70% van de totale projectkosten dragen.", "tone": "danger"},
                        {"label": "Min. subsidie / partner", "value": "≥ €25.000", "note": "Komt bij 35% overeen met minstens €71.429 aan kosten per partner.", "tone": "warning"},
                        {"label": "Max. subsidie (Klein)", "value": "€100.000 / partner", "note": "Totale projectsubsidie €50.000 – €200.000.", "tone": "primary"},
                        {"label": "Max. subsidie (Groot)", "value": "€175.000 / partner", "note": "Totale projectsubsidie €200.000 – €350.000.", "tone": "success"}
                    ],
                    "callout": "Tip: begroot voor elke partner minstens €80.000 kosten (€28k subsidie) en voor de trekker max. 65% als veiligheidsmarge!"
                }
            },
            {
                "title": "3. Welke partijen mogen géén consortiumpartner zijn?",
                "durationSec": 70,
                "citation": "RVO MIT R&D Doelgroep & Kosten Derden",
                "spokenText": "Een andere klassieke misvatting gaat over kennisinstellingen en grote bedrijven. Stel dat een mkb-er samenwerkt met de TU Delft, TNO of Philips. Mogen zij samen als consortium van twee partners MIT R&D aanvragen? Het antwoord is nee! Alleen mkb-ondernemingen kunnen deelnemer zijn en vijfendertig procent subsidie ontvangen. Gelukkig kunnen universiteiten, hogescholen, TNO of grote bedrijven wél via een marktconforme offerte worden ingehuurd als 'derde' op de begroting van één van de twee mkb-consortiumpartners.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Wie mag aanvrager zijn vs. wie mag meedoen als derde?",
                    "subheading": "Alleen zelfstandige MKB-ondernemingen tellen voor het minimum van 2",
                    "items": [
                        {"label": "Zelfstandig MKB (<250 fte)", "value": "Consortiumpartner", "note": "Telt mee voor ≥2-eis en ontvangt zelf 35% directe cash-subsidie.", "tone": "success"},
                        {"label": "TU / HBO / TNO", "value": "Alleen als derde", "note": "Geen subsidieontvanger; kan wel ingehuurd worden voor labtesten/onderzoek.", "tone": "warning"},
                        {"label": "Grootbedrijf (≥250 fte)", "value": "Alleen als derde", "note": "Mag specialistische diensten leveren of launching customer zijn, geen partner.", "tone": "danger"},
                        {"label": "Buitenlands MKB", "value": "Check regio-eis!", "note": "Nederlandse loketten vereisen doorgaans in Nederland gevestigde mkb'ers.", "tone": "neutral"}
                    ],
                    "callout": "Heb je 1 mkb-er + TNO? Zoek eerst een tweede Nederlandse mkb-partner voordat je aan MIT R&D begint!"
                }
            },
            {
                "title": "4. Daadwerkelijke samenwerking vs. verkapte onderaanneming",
                "durationSec": 75,
                "citation": "AGVV (EU) 651/2014 art. 2 punt 90 (Daadwerkelijke samenwerking)",
                "spokenText": "Het Europese staatssteunrecht stelt nóg een subtiele eis waaraan beoordelaars toetsen: er moet sprake zijn van 'daadwerkelijke samenwerking'. Wat betekent dat? Dat twee partijen níet alleen op papier een handtekening zetten waarbij Partner A alles bedenkt en Partner B een gewone opdracht als betaalde leverancier uitvoert. Beide partners moeten een wezenlijke inhoudelijke bijdrage leveren aan het onderzoek en de ontwikkeling, samen het technische en financiële risico dragen en beide toegang en exploitatierechten hebben op de nieuwe technologie.",
                "slide": {
                    "type": "signals",
                    "heading": "Toets op 'Daadwerkelijke Samenwerking' (AGVV art. 2)",
                    "subheading": "Verschil tussen echt consortium en verkapte leveranciersrelatie",
                    "items": [
                        {"label": "Verkapte inkoop (Risico)", "value": "Geen risicodeling", "note": "Partner B stuurt factuur met winstmarge naar Partner A zonder eigen belang.", "tone": "danger"},
                        {"label": "Echt consortium (Goed)", "value": "Complementair R&D", "note": "Partner A bouwt hardware, Partner B ontwikkelt AI; beide innoveren en profiteren.", "tone": "success"},
                        {"label": "Onderlinge facturen", "value": "Niet subsidiabel!", "note": "Consortiumpartners mogen elkaars projecturen niet onderling factureren op de begroting.", "tone": "warning"}
                    ],
                    "callout": "Onthoud: partners in een MIT R&D-consortium voeren elk eigen begrote kosten op — zij factureren elkaar niet binnen het project."
                }
            },
            {
                "title": "5. Rekenvoorbeeld: Scheef vs. gezond consortium herstellen",
                "durationSec": 70,
                "citation": "Adviespraktijk Herstructurering Consortia",
                "spokenText": "Bekijk hoe je als adviseur een scheve opzet repareert. Een consortium meldt zich met een machinebouwer die driehonderdzestigduizend euro wil besteden en een kleine sensorbouwer met veertigduizend euro. Dat is negentig-tien en dus twee keer afgewezen: boven zeventig procent én onder vijfentwintigduizend euro subsidie. Door de sensorbouwer ook het uitleesplatform en de veldvalidatie te laten ontwikkelen naar honderdtwintigduizend euro, wordt de balans vijfentwintig-zeventig. Nee, nog beter: drieënzeventig tegen zeventig? Nee, zeventig procent grens! Dus driehonderd tegen honderdvijftig geeft precies zesenzestigkomma zeven procent en vijfendertig procent subsidie voor allebei.",
                "slide": {
                    "type": "case-math",
                    "heading": "Herontwerp Consortiumverdeling (Van Fout naar Gezond)",
                    "subheading": "Zorg dat elke partner onder ≤70% en boven ≥€25.000 subsidie blijft",
                    "items": [
                        {"label": "Scheve opzet (Afgewezen)", "value": "€360k / €40k (90/10)", "note": "Partner A >70% én Partner B krijgt slechts €14.000 subsidie (<€25k).", "tone": "danger"},
                        {"label": "Krap op de grens (Riskant)", "value": "€280k / €120k (70/30)", "note": "Exact 70,0% — één euro minder bij Partner B maakt Partner A >70%!", "tone": "warning"},
                        {"label": "Gezonde opzet (Veilig)", "value": "€270k / €150k (64/36)", "note": "Partner A €94,5k subsidie, Partner B €52,5k subsidie — ruime marge!", "tone": "success"}
                    ],
                    "callout": "Test je begrotingsverdeling altijd op een 10%-schok: blijft Partner A ≤70% en Partner B ≥€25.000 subsidie als uren schuiven?"
                }
            },
            {
                "title": "6. Checklist consortiumbouw vóór schrijven",
                "durationSec": 70,
                "citation": "Subvention Academy Consortium-audit",
                "spokenText": "Doorloop deze vier checks nog voordat er één woord van het tenderplan geschreven wordt. Eén: controleer alle KvK- en aandeelhoudersgegevens om verbonden ondernemingen en DGA-overlap uit te sluiten. Twee: zet eventuele kennisinstellingen of grootbedrijven om naar derdenkosten. Drie: bouw een gezonde kostenverdeling waarbij de grootste partner maximaal vijfenzestig procent draagt en de kleinste minstens tachtigduizend euro kosten heeft. En vier: leg de gezamenlijke werkpakketten en IP-rechten meteen vast.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Staps Consortium-Audit vóór de Tenderstart",
                    "subheading": "Bescherm jezelf tegen weken vergeefs schrijfwerk",
                    "items": [
                        {"label": "1. Onafhankelijkheid", "value": "0% DGA-overlap", "note": "Verifieer dat geen gedeelde meerderheidsaandeelhouder of familieband bestaat.", "tone": "primary"},
                        {"label": "2. Kostenmarge", "value": "≤65% & ≥€80k/part.", "note": "Veilige buffer binnen de wettelijke 70%-grens en €25.000-ondergrens.", "tone": "success"},
                        {"label": "3. Zuivere rollen", "value": "Alleen MKB partner", "note": "Zet grootbedrijf/TNO op de post 'derden' en vermijd onderlinge facturen.", "tone": "warning"},
                        {"label": "4. Werkverdeling", "value": "Gedeeld belang", "note": "Toon per partner de unieke R&D-bijdrage én de commerciële exploitatie.", "tone": "neutral"}
                    ],
                    "callout": "Een consortium dat bij de intake kraakt op eigendom of kostenverhouding los je in mei op — in september is het te laat."
                }
            }
        ],
        "quiz": [
            {
                "question": "Twee mkb-BV's (een machinefabriek van 35 fte en een softwarebedrijf van 12 fte) hebben dezelfde DGA die via zijn holding 100% van beide BV's bezit. Vormen zij een geldig MIT R&D-consortium?",
                "options": [
                    "Ja, want het zijn twee aparte KvK-nummers met verschillende SBI-codes",
                    "Nee, via dezelfde DGA/holding zijn het verbonden ondernemingen die als één partij gelden, waardoor er géén geldig samenwerkingsverband van ≥2 onafhankelijke mkb'ers is",
                    "Ja, mits de software-BV minder dan 30% van de kosten draagt",
                    "Alleen binnen een Klein R&D-project"
                ],
                "correct": 1,
                "explanation": "De #1 afwijzingsvalkuil bij MIT R&D is dat verbonden ondernemingen (via dezelfde holding of DGA) proberen samen een consortium te vormen. Zij worden juridisch als één partij beschouwd.",
                "citation": "RVO MIT R&D Consortium-eisen"
            },
            {
                "question": "Wat is het maximale percentage van de totale subsidiabele projectkosten dat één enkele deelnemer in een MIT R&D-consortium mag dragen?",
                "options": [
                    "Maximaal 50% van de kosten",
                    "Maximaal 70% van de subsidiabele projectkosten",
                    "Maximaal 85% van de kosten",
                    "Er geldt geen maximum zolang er twee partners zijn"
                ],
                "correct": 1,
                "explanation": "Om evenwichtige samenwerking af te dwingen mag geen enkele partner meer dan 70% van de totale subsidiabele kosten voor zijn rekening nemen.",
                "citation": "RNES § 3.4 & MIT R&D Voorwaarden"
            },
            {
                "question": "Wat gebeurt er als één van de twee partners slechts €60.000 aan subsidiabele projectkosten heeft binnen het MIT R&D-project?",
                "options": [
                    "Geen probleem, want samen zitten zij boven €100.000",
                    "Het consortium wordt afgewezen: 35% × €60.000 = €21.000 subsidie, en dat ligt onder het verplichte minimum van €25.000 subsidie per deelnemer",
                    "RVO verhoogt de subsidie voor die partner automatisch naar 42%",
                    "De andere partner krijgt dat verschil extra uitgekeerd"
                ],
                "correct": 1,
                "explanation": "Elke deelnemer moet minimaal €25.000 subsidie ontvangen, wat bij 35% neerkomt op minimaal €71.429 aan subsidiabele kosten per deelnemer.",
                "citation": "MIT R&D Bandbreedtes"
            },
            {
                "question": "Mogen twee consortiumpartners elkaar tijdens het MIT R&D-project facturen sturen voor geleverde R&D-uren binnen het project?",
                "options": [
                    "Ja, zo kan de penvoerder alle kosten op één rekening verzamelen",
                    "Nee, onderlinge facturatie tussen consortiumpartners is niet subsidiabel; iedere partner voert zijn eigen gemaakte kosten rechtstreeks op in de projectbegroting",
                    "Alleen als de facturen zonder btw zijn opgesteld",
                    "Alleen bij Grote R&D-projecten boven €200.000"
                ],
                "correct": 1,
                "explanation": "Binnen een samenwerkingsverband voert iedere partner zijn eigen personeels-, materiaal- en derdenkosten op. Elkaar onderling inhuren binnen hetzelfde project is niet toegestaan.",
                "citation": "RVO & AGVV Daadwerkelijke Samenwerking"
            },
            {
                "question": "Hoe kan een technische universiteit of een grootbedrijf (>250 fte) tóch bijdragen aan een MIT R&D-samenwerkingsproject?",
                "options": [
                    "Als volwaardige 2e of 3e consortiumpartner met 35% subsidie",
                    "Uitsluitend als ingehuurde derde (opdrachtnemer op de begroting van een van de mkb-partners) — zij tellen niet mee als consortiumpartner",
                    "Door tijdelijk 10% van de aandelen van een partner te kopen",
                    "Dat is volledig verboden in elke vorm"
                ],
                "correct": 1,
                "explanation": "Alleen mkb-ondernemingen kunnen consortiumpartner zijn. Kennisinstellingen en grootbedrijven mogen wel specialistisch werk verrichten als ingehuurde derde (onderbouwd tegen marktconforme kosten).",
                "citation": "RVO MIT R&D Voorwaarden"
            },
            {
                "question": "Waarom adviseren subsidieadviseurs een kostenverdeling van maximaal ~65% en minstens €80.000 kosten per partner in plaats van exact 70% en €71.429?",
                "options": [
                    "Omdat RVO boven 65% maar 25% subsidie uitkeert",
                    "Als veiligheidsmarge: als er bij vaststelling een paar duizend euro aan kosten afvalt of verschuift, blijft de aanvraag toch binnen ≤70% en ≥€25.000 subsidie",
                    "Omdat 65% het maximum is in de AI-tender",
                    "Zodat het project automatisch als Klein R&D wordt beoordeeld"
                ],
                "correct": 1,
                "explanation": "Zowel de 70%-grens als de €25.000-ondergrens per partner worden ook bij eindvaststelling getoetst. Een veiligheidsbuffer beschermt tegen terugvordering bij lichte onderbesteding.",
                "citation": "Subvention Academy Adviespraktijk"
            }
        ],
        "onePager": [
            {"title": "≥2 Onafhankelijke MKB'ers", "body": "Consortium bestaat uit minimaal 2 zelfstandige, niet-verbonden mkb-ondernemingen (<250 fte)."},
            {"title": "#1 Valkuil: Zelfde DGA", "body": "Twee BV's onder één holding of dezelfde meerderheids-DGA tellen als 1 onderneming = directe afwijzing."},
            {"title": "Max. 70% Regel", "body": "Geen enkele deelnemer mag meer dan 70% van de totale subsidiabele projectkosten voor zijn rekening nemen."},
            {"title": "Min. €25.000 Subsidie", "body": "Elke deelnemer moet ≥€25.000 subsidie ontvangen (≥€71.429 kosten bij 35%); adviseer ≥€80k als buffer."},
            {"title": "Geen Grootbedrijf / TU Partner", "body": "Grote bedrijven en kennisinstellingen kunnen nooit partner/subsidieontvanger zijn, alleen ingehuurde derde."},
            {"title": "Geen Onderlinge Facturen", "body": "Partners mogen elkaars projecturen niet onderling doorfactureren; ieder verantwoordt eigen kosten."},
            {"title": "Daadwerkelijke Samenwerking", "body": "Beide partners dragen technisch/financieel risico én hebben recht op resultaten (geen verkapte leverancier)."},
            {"title": "Check Familie & Markt", "body": "Ook ondernemingen van directe familieleden op dezelfde/aangrenzende markt kunnen als verbonden gelden."}
        ]
    },
    {
        "id": 108,
        "code": "Module 108",
        "scheme": "MIT R&D",
        "track": "MIT R&D-Samenwerking: Tender & AI",
        "level": "Specialist",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Kwaliteitstender (9 jun – 15 sep)",
        "title": "MKB-Verklaring & Verbonden Ondernemingen Doorrekenen (Deelnames ≥25%/≥50%)",
        "durationSec": 470,
        "durationLabel": "7:50",
        "estManualReadMin": 72,
        "teams": ["Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Europese MKB-gebruikersgids (Aanbeveling 2003/361/EG), RVO MKB-Toets & Beslisschema Verbonden Ondernemingen",
        "legalBasis": "Bijlage I bij Verordening (EU) nr. 651/2014 (AGVV) / Aanbeveling 2003/361/EG artikelen 1 t/m 6 (Zelfstandig, Partner ≥25%–50%, Verbonden >50%)",
        "context": {
            "policyWhy": "In de Nederlandse praktijk blijken schijnbaar kleine mkb-startups of familiebedrijven regelmatig onderdeel van een groter investerings-, holding- of concernnetwerk. De Europese MKB-rekensystematiek (2003/361/EG) kent exacte consolidatie- en toerekeningsregels voor deelnames vanaf 25% en boven 50%. Wie dit verkeerd doorrekent levert een ongeldige MKB-verklaring in, met onmiddellijke afwijzing of latere terugvordering als gevolg.",
            "clientSignals": [
                "\"Een durfkapitaalfonds (VC) heeft 32% van onze aandelen gekocht: tellen nu alle portfoliobedrijven van dat fonds mee?!\" → GENUANCEERD! Toets direct de uitzondering in art. 3 lid 2 Bijlage I voor venture capital / business angels (≤€1,25 mln) versus reguliere investeringsmaatschappijen!",
                "\"Onze BV zit onder Holding X (100%), en Holding X heeft weer 40% in een Duits bedrijf Y (200 fte). Hoe tellen we dat?\" → Eerst 100% van Holding X optellen (verbonden >50%), én daarna 40% van Duits bedrijf Y (partner van een verbonden onderneming)!",
                "\"Vorig jaar hadden we 230 fte, maar dit boekjaar groeiden we door een overname naar 275 fte — zijn we meteen grootbedrijf?\" → LET OP DE 2-JAARSREGEL (art. 4 lid 2): organische groei >250 fte kost pas na 2 opeenvolgende afgesloten boekjaren de MKB-status, maar bij een overname/fusie vaak direct!",
                "\"De echtgenoot van onze directeur bezit een ander engineeringbedrijf in dezelfde branche: moeten we die meerekenen?\" → JA, pas op! Natuurlijke personen die in onderling overleg handelen (familie) met >50% in ondernemingen op dezelfde of aangrenzende markten maken die ondernemingen 'verbonden'!",
                "\"Hoe bepaal je of je Klein MKB (<50 fte, ≤€10 mln) of Middelgroot MKB (50–249 fte) bent voor het AGVV-stapelplafond?\" → Exact dezelfde geconsolideerde MKB-toets! Klein MKB krijgt in MIT+WBSO een 60%-AGVV-plafond voor experimentele ontwikkeling, middelgroot MKB 50%!",
                "\"Onze 28%-investeerder heeft 28% van de aandelen maar via een aandeelhoudersovereenkomst 55% van het stemrecht en vetorecht op het bestuur\" → Hoogste van kapitaal- of stemrecht geldt! Door >50% stemrecht/zeggenschap is het een verbonden onderneming (100% meerekenen)."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Meertak-consolidatie (100% + 40% Partner)",
                    "title": "Doorrekening Holdingketen met zowel een dochter als een 40%-partneronderneming",
                    "sector": "Industrie (Aanvrager 45 fte)",
                    "investment": "Aanvrager BV: 45 fte, €9 mln omzet. Moeder Holding H (100%): 5 fte, €1 mln. Zuster D (100% van H): 110 fte, €22 mln. Minderheidsdeelneming P (40% in bezit van H): 180 fte, €30 mln.",
                    "calculation": "Keten verbonden (>50%): 45 + 5 + 110 = 160 fte; omzet = €9 + €1 + €22 = €32 mln (intercompany geëlimineerd). Partner P (40% van verbonden H): + 40% × 180 = +72 fte; + 40% × €30 mln = +€12 mln. Totaal = 232 fte (<250!) en €44 mln omzet (≤€50 mln!).",
                    "outcome": "Middelgroot MKB-bedrijf (50–249 fte) met geldige MKB-verklaring — maar wel goed letten op 50% AGVV-plafond i.p.v. 60%!"
                },
                {
                    "label": "Casus B — Familiale verbondenheid & VC-uitzondering",
                    "title": "DGA's op dezelfde aangrenzende markt vs. gekwalificeerd VC-belang",
                    "sector": "IT / Agrarisch (2 partners)",
                    "investment": "Partner 1: 30 fte, 35%-belang door geregistreerde VC-maatschappij (geen beslissende zeggenschap). Partner 2: 20 fte, 100% eigendom persoon A, terwijl echtgenoot B 100% bezit in groot agro-handelsbedrijf (240 fte) op aangrenzende markt.",
                    "calculation": "Partner 1: VC-uitzondering art. 3 lid 2 onder a (<50%, geen groepsinvloed) → Zelfstandig Klein MKB! Partner 2: natuurlijke personen in familieverband op aangrenzende markt → 20 + 240 = 260 fte (>250 fte!) → GROOTBEDRIJF.",
                    "outcome": "Partner 1 kwalificeert probleemloos; Partner 2 moet worden vervangen anders valt het gehele consortium af."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Alleen naar het % aandelen kijken en stemrechten of statutaire vetorechten negeren",
                    "risk": "Bij cumulatieve preferente aandelen, prioriteitsaandelen of een aandeelhoudersovereenkomst kunnen stemrechten of bestuursbenoemingsrechten hoger liggen dan het kapitaalpercentage.",
                    "recovery": "Lees altijd de statuten en aandeelhoudersovereenkomst: het hoogste percentage van (a) kapitaalbelang of (b) stemrecht bepaalt de categorie."
                },
                {
                    "rank": "#2",
                    "title": "Partnerondernemingen (>25% t/m 50%) van verbonden boven- of onderbedrijven vergeten",
                    "risk": "Adviseurs tellen vaak alleen rechtstreekse 25%–50% deelnemingen van de aanvrager zelf op, en vergeten dat je bij een verbonden moeder- of dochtermaatschappij ook háár partnerondernemingen naar rato moet optellen.",
                    "recovery": "Volg strikt het RVO-stappenschema: eerst de hele >50%-keten (opwaarts én neerwaarts) voor 100%, daarna elke 25%–50%-partner die direct aan een entiteit in die 100%-keten hangt."
                },
                {
                    "rank": "#3",
                    "title": "De 'natuurlijke personen op aangrenzende markten'-regel (art. 3 lid 3) over het hoofd zien",
                    "risk": "Als twee ogenschijnlijk losse BV's privé worden gehouden door dezelfde persoon of directe familieleden en in dezelfde/aangrenzende waardeketen opereren, kan RVO hen optellen én verbonden achten.",
                    "recovery": "Vraag altijd expliciet naar privé-ondernemingen en nevenbelangen van de DGA en diens directe familie in de sector."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Volledig organogram uittekenen", "detail": "Breng elke aandeelhouder en dochter (opwaarts én neerwaarts) in kaart, inclusief natuurlijke personen, stichtingen en investeerders."},
                {"step": "2. Ketenregel (>50% eerst, 25–50% daarna)", "detail": "Tel alle >50%-verbonden entiteiten voor 100% op (intercompany corrigeren), en neem daarna alle 25%–50%-partnerentiteiten pro rata mee."},
                {"step": "3. Uitzonderingen & 2-jaarsregel toetsen", "detail": "Check art. 3 lid 2 (VC/business angels/universiteiten onder 50%) en art. 4 lid 2 (twee opeenvolgende afgesloten boekjaren bij organische groei)."},
                {"step": "4. Klein vs. Middelgroot labelen", "detail": "Stel vast of elke partner Klein (<50 fte, ≤€10 mln) of Middelgroot (<250 fte) is voor de latere AGVV/WBSO-stapelingsberekening."}
            ],
            "nlBestPractice": "Bouw een gestandaardiseerd 'MKB-Consolidatieblad' in Excel volgens Bijlage I (art. 3–6) dat per partner wordt meegetekend. RVO vraagt bij twijfel in de tender altijd het organogram en de jaarrekeningen op — wie dit meteen bij aanvraag compleet meelevert wint weken doorlooptijd.",
            "stackingLinks": [
                {"label": "Hoe verbonden ondernemingen ook consortiumvorming blokkeren (#1 Valkuil)", "relation": "Combineren", "targetModuleId": 107},
                {"label": "Waarom Klein (<50 fte) vs Middelgroot (50–249 fte) bepalend is bij WBSO-stapeling", "relation": "Vervolgstap", "targetModuleId": 113},
                {"label": "MKB-toets, 2-kalenderjaren regel & de-minimis bij MIT Haalbaarheid", "relation": "Alternatief", "targetModuleId": 100}
            ]
        },
        "scenes": [
            {
                "title": "1. De drie MKB-categorieën: Zelfstandig, Partner & Verbonden",
                "durationSec": 80,
                "citation": "Bijlage I bij AGVV / Aanbeveling 2003/361/EG art. 3",
                "spokenText": "Een MKB-verklaring tekenen lijkt een simpel vinkje, maar onder de motorkap schuilt één van de meest technisch-juridische toetsen van Europa: Aanbeveling tweeduizend drie driehonderdeenenzestig EG. Je moet elk bedrijf indelen in één van drie klassen. Ben je voor minder dan vijfentwintig procent in handen van anderen en heb je zelf minder dan vijfentwintig procent elders? Dan ben je zelfstandig. Zit een belang tussen vijfentwintig en vijftig procent, dan spreken we van een partneronderneming en tel je naar rato op. Boven de vijftig procent ben je verbonden: honderd procent meetellen!",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "De 3 Relatiecategorieën volgens Europese MKB-Definitie",
                    "subheading": "Altijd het hoogste percentage van kapitaalbelang óf stemrecht hanteren",
                    "items": [
                        {"label": "Zelfstandig (<25%)", "value": "0% optellen", "note": "Alle belangen <25%: alleen eigen fte, omzet en balans tellen.", "tone": "success"},
                        {"label": "Partner (25% – 50%)", "value": "Pro rata %", "note": "Tel het exacte % aan fte, omzet en balanstotaal van de partner mee.", "tone": "warning"},
                        {"label": "Verbonden (>50%)", "value": "100% optellen", "note": "Meerderheid stemmen of beslissende zeggenschap = volledige consolidatie.", "tone": "danger"},
                        {"label": "Klein vs. Middelgroot", "value": "<50 vs. <250 fte", "note": "Klein (<50 fte & ≤€10M omzet/balans) vs. Middelgroot (<250 fte & ≤€50M/€43M).", "tone": "primary"}
                    ],
                    "callout": "Let op: de classificatie Klein vs. Middelgroot bepaalt later ook je maximum AGVV-plafond (60% vs. 50%) bij WBSO-stapeling!"
                }
            },
            {
                "title": "2. De ketenregel stap-voor-stap doorrekenen",
                "durationSec": 85,
                "citation": "Europese MKB-Gebruikersgids art. 6 (Gegevensvaststelling)",
                "spokenText": "Hoe reken je een gelaagd organogram uit zonder fouten te maken? Volg een strikte rekensleutel! Stap één: volg alle verbonden lijnen boven vijftig procent zowel omhoog naar holdings als omlaag naar dochters en tel die allemaal voor honderd procent op, waarbij je onderlinge leveringen tussen die bedrijven schrapt. Stap twee: kijk voor elk bedrijf in die verbonden groep of zij een partnerbelang van vijfentwintig tot vijftig procent heeft — tel die partners vervolgens voor dat percentage mee. Maar: de partners van partners tel je niet verder door!",
                "slide": {
                    "type": "case-math",
                    "heading": "Doorrekening Keten: Verbonden (100%) + Partner (40%)",
                    "subheading": "Holding H (100% eigenaar van aanvrager & zuster) heeft 40% in Bedrijf P",
                    "items": [
                        {"label": "Aanvrager + Holding + Zuster", "value": "160 fte / €32M", "note": "100% optelling van 45 + 5 + 110 fte (intercompany omzet geschrapt).", "tone": "primary"},
                        {"label": "Partner P (40% van Holding)", "value": "+72 fte / +€12M", "note": "40% van P's 180 fte en €30 mln omzet telt mee via verbonden Holding!", "tone": "warning"},
                        {"label": "Eventuele partner achter P", "value": "0% (Stopt hier)", "note": "De keten stopt één stap na een partneronderneming (art. 6 lid 3).", "tone": "neutral"},
                        {"label": "Geconsolideerd Totaal", "value": "232 fte / €44M", "note": "Blijft onder 250 fte en ≤€50 mln → Geldig Middelgroot MKB!", "tone": "success"}
                    ],
                    "callout": "Vergeet nooit een partneronderneming die aan een verbonden holding of zuster hangt — dat is de klassieke rekentoets!"
                }
            },
            {
                "title": "3. De vier specifieke 25%–50%-uitzonderingen (VC, Business Angels, TU's)",
                "durationSec": 75,
                "citation": "Bijlage I art. 3 lid 2 sub a–d (Uitzonderingen Partnerstatus)",
                "spokenText": "Gelukkig kent Brussel een slimme reddingsboei voor snelgroeiende startups met durfkapitaal. In artikel drie lid twee staan vier categorieën investeerders die tussen vijfentwintig en vijftig procent aandelen mogen bezitten zonder dat jij alsnog hun hele portfolio hoeft mee te tellen! Dat zijn publieke participatiemaatschappijen, gekwalificeerde durfkapitaalfondsen — Venture Capital — universiteiten of kenniscentra zonder winstoogmerk, en institutionele beleggers of business angels die maximaal één komma vijfentwintig miljoen euro investeren in dezelfde onderneming. Voorwaarde is wél: onder de vijftig procent blijven en géén groepszeggenschap!",
                "slide": {
                    "type": "rules-list",
                    "heading": "De Uitzonderingen op Partnerstatus (25%–50%)",
                    "subheading": "Artikel 3 lid 2 voorkomt grootbedrijf-besmetting door vroege investeerders",
                    "items": [
                        {"label": "Publieke & VC-fondsen", "value": "Vrijgesteld 25%–50%", "note": "Regionale ontwikkelingsmaatschappijen (ROM's) en venture capital (mitst <50%).", "tone": "success"},
                        {"label": "Business Angels", "value": "Max. €1,25 mln", "note": "Informal investors actief met kapitaal tot €1,25 mln per onderneming (<50%).", "tone": "primary"},
                        {"label": "Universiteiten / Non-profit", "value": "Vrijgesteld 25%–50%", "note": "Kennisinstellingen zonder winstoogmerk die een spin-off steunen.", "tone": "neutral"},
                        {"label": "Harde grens: >50%", "value": "Uitzondering vervalt!", "note": "Zodra een VC of grootinvesteerder >50% of vetorecht krijgt, telt alles weer 100% mee.", "tone": "danger"}
                    ],
                    "callout": "Check bij elke VC-investering tussen 25% en 50% de aandeelhoudersovereenkomst: beschermingsrechten mogen geen 'beslissende zeggenschap' geven!"
                }
            },
            {
                "title": "4. Natuurlijke personen & familiale verbondenheid (art. 3 lid 3)",
                "durationSec": 75,
                "citation": "Bijlage I art. 3 lid 3 & Europese Jurisprudentie",
                "spokenText": "Veel specialisten trappen in de valkuil dat natuurlijke personen buiten de consolidatieregels vallen. Dat is maar ten dele waar! Bezit één privépersoon twee BV's in totaal verschillende werelden — bijvoorbeeld een strandtent én een softwarebedrijf — dan tellen ze niet bij elkaar op. Maar opereren de twee bedrijven van diezelfde persoon, of van in onderling overleg handelende familieleden zoals partners of ouders en kinderen, op dezelfde markt of aangrenzende markten? Dan beschouwt het recht ze wél als verbonden ondernemingen!",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Verborgen Verbondenheid via Privépersonen & Familie",
                    "subheading": "Artikel 3 lid 3: Dezelfde of aangrenzende markten",
                    "items": [
                        {"label": "#1 Gezins-BV's zelfde keten", "value": "Aangrenzende markt", "note": "Man heeft groothandel, vrouw heeft verwerkingsfabriek in zelfde sector → verbonden!", "tone": "danger"},
                        {"label": "#2 Aandeelhouders-veto", "value": "Stemrecht > Kapitaal", "note": "20% aandelen met statutair benoemingsrecht voor meerderheid directie = verbonden.", "tone": "danger"},
                        {"label": "#3 Vergeten buitenland", "value": "Wereldwijd tellen", "note": "Duitse of Amerikaanse zusters/moeders tellen voor 100% mee bij de grens van 250 fte!", "tone": "warning"}
                    ],
                    "callout": "Aangrenzende markt = markt direct stroomopwaarts of stroomafwaarts in dezelfde waardeketen!"
                }
            },
            {
                "title": "5. De tweejaarstoets (art. 4 lid 2): Wanneer kantelt de status?",
                "durationSec": 70,
                "citation": "Bijlage I art. 4 lid 2 (Referentieperiode)",
                "spokenText": "Nog een parel uit de specialistische praktijk: wat als een succesvol softwarebedrijf organisch groeit van tweehonderddertig naar tweehonderdzestig medewerkers? Artikel vier lid twee geeft een fijne adempauze: je verliest of verkrijgt de MKB-status bij autonome groei pas wanneer je de drempelwaarden in twee opeenvolgende afgesloten boekjaren overschrijdt! Maar let op het gevaarlijke onderscheid: vindt de overschrijding plaats door een overname of fusie met een grootbedrijf, dan vervalt de MKB-status volgens de Europese Commissie en RVO meestal onmiddellijk!",
                "slide": {
                    "type": "signals",
                    "heading": "Het Twee-Boekjarenprincipe vs. Overnames",
                    "subheading": "Zo bepaal je de juiste peildatum voor de MKB-verklaring",
                    "items": [
                        {"label": "Organische groei >250 fte", "value": "1e jaar blijft MKB", "note": "Status kantelt pas na 2 opeenvolgende afgesloten boekjaren boven grens.", "tone": "success"},
                        {"label": "Overname / >50% verkoop", "value": "Direct grootbedrijf", "note": "Bij wijziging van eigendomsstructuur geldt de nieuwe structuur direct.", "tone": "danger"},
                        {"label": "Pas opgericht (<1 jr)", "value": "Te goeder trouw", "note": "Startups zonder jaarrekening ramen fte/omzet/balans op basis van het ondernemingsplan.", "tone": "primary"}
                    ],
                    "callout": "Check altijd of het eigendom recent is gewijzigd vóór indiening: een overname een week vóór indiening maakt de MKB-verklaring direct ongeldig!"
                }
            },
            {
                "title": "6. Specialistisch stappenplan voor een onfeilbare MKB-Verklaring",
                "durationSec": 75,
                "citation": "RVO MKB-Verklaring & Auditprotocol 2026",
                "spokenText": "Samenvattend doorloop je bij elke MIT R&D-partner een vierstappenaudit. Stap één: teken voor élke partner het volledige organogram tot en met natuurlijke personen en buitenlandse groepsmaatschappijen. Stap twee: toets statuten en aandeelhoudersovereenkomsten op afwijkende stemrechten en VC-vrijstellingen. Stap drie: draai de Excel-consolidatie over de laatste twee afgesloten boekjaren. En stap vier: leg zowel de hoofdclassificatie — klein versus middelgroot — als de zelfstandigheid tussen de consortiumpartners schriftelijk vast in het aanvraagdossier.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Staps Specialistisch Auditprotocol MKB-Verklaring",
                    "subheading": "Zekerheid bij RVO-steekproeven én basis voor AGVV-berekening",
                    "items": [
                        {"label": "1. Wereldwijd Organogram", "value": "Op & neer + privé", "note": "Breng elke relatie ≥25% in kaart incl. familiebelangen op aangrenzende markten.", "tone": "primary"},
                        {"label": "2. Zeggenschapscheck", "value": "Stemrecht & VC", "note": "Toets hoogste van kapitaal/stemrecht en eventuele art. 3 lid 2 vrijstellingen.", "tone": "warning"},
                        {"label": "3. 2-Jaars Consolidatie", "value": "Boekjaar N-1 & N-2", "note": "Pas ketenregel (>50% eerst, 25–50% daarna) toe en corrigeer intercompany.", "tone": "neutral"},
                        {"label": "4. Output Labelen", "value": "Klein vs. Middelgroot", "note": "Bepaal MKB-status voor MIT R&D én AGVV-stapelingsplafond (60% vs. 50%).", "tone": "success"}
                    ],
                    "callout": "Een partner die op de MKB-toets faalt, brengt het héle consortium ten val — check dus álle partners even grondig!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Hoe worden cijfers (fte, omzet, balans) van een partneronderneming (25% t/m 50%) versus een verbonden onderneming (>50%) meegeteld in de MKB-toets?",
                "options": [
                    "Beide worden voor 100% opgeteld vanaf 25%",
                    "Partnerondernemingen (25%–50%) tellen pro rata naar het hoogste % kapitaal/stemrecht mee; verbonden ondernemingen (>50%) tellen voor 100% mee",
                    "Alleen dochterondernemingen tellen mee, moedermaatschappijen nooit",
                    "Beide tellen slechts voor 50% mee"
                ],
                "correct": 1,
                "explanation": "Volgens Bijlage I bij Aanbeveling 2003/361/EG worden partnerondernemingen (25%–50%) naar rato (%) meegeteld en verbonden ondernemingen (>50% of beslissende zeggenschap) voor 100% geconsolideerd.",
                "citation": "Aanbeveling 2003/361/EG art. 3 & 6"
            },
            {
                "question": "Een VC-fonds bezit 38% van de aandelen in een tech-startup (18 fte) zonder verdere zeggenschap of meerderheidsrechten. Worden alle andere portfoliobedrijven van dat VC-fonds meegeteld?",
                "options": [
                    "Ja, altijd voor 38%",
                    "Nee, artikel 3 lid 2 biedt een uitzondering voor gekwalificeerde durfkapitaalfondsen (VC), ROM's, universiteiten en business angels (<50% en zonder groepsinvloed)",
                    "Alleen als de startup ouder is dan 3 jaar",
                    "Ja, voor 100% ongeacht het percentage"
                ],
                "correct": 1,
                "explanation": "Artikel 3 lid 2 sub a–d zondert publieke participatiemaatschappijen, durfkapitaalondernemingen (VC), universiteiten en business angels (≤€1,25 mln) uit van partnerstatus mits zij <50% bezitten en geen beslissende zeggenschap uitoefenen.",
                "citation": "Bijlage I AGVV art. 3 lid 2"
            },
            {
                "question": "Holding H (100% eigenaar van aanvrager BV A) bezit ook 40% van de aandelen in Bedrijf P. Hoe wordt Bedrijf P meegerekend in de MKB-toets van BV A?",
                "options": [
                    "Helemaal niet, omdat BV A zelf geen aandelen in P heeft",
                    "Voor 40% van de fte, omzet en balans van Bedrijf P, omdat H een verbonden onderneming (100%) van BV A is en haar partnerondernemingen naar rato meetellen",
                    "Voor 100%, omdat het via een holding loopt",
                    "Voor 20%, omdat er twee schakels tussen zitten"
                ],
                "correct": 1,
                "explanation": "Volgens de ketenregel worden eerst alle >50%-verbonden ondernemingen (Holding H) voor 100% opgeteld en worden vervolgens ook de 25%–50% partnerondernemingen van die verbonden entiteiten (40% van P) pro rata meegeteld.",
                "citation": "Europese MKB-Gebruikersgids art. 6"
            },
            {
                "question": "Wanneer verliest een bedrijf dat autonoom/organisch groeit van 235 naar 265 fte zijn MKB-status volgens artikel 4 lid 2?",
                "options": [
                    "Op de exacte dag dat werknemer nummer 250 tekent",
                    "Pas wanneer de grenswaarden gedurende twee opeenvolgende afgesloten boekjaren zijn overschreden",
                    "Pas na vijf jaar",
                    "Het bedrijf behoudt voor altijd de status van oprichting"
                ],
                "correct": 1,
                "explanation": "Bij autonome groei wijzigt de MKB-status pas als de drempels in twee opeenvolgende afgesloten boekjaren zijn overschreden. (Let op: bij fusie of overname geldt de nieuwe situatie wél direct!).",
                "citation": "Bijlage I AGVV art. 4 lid 2"
            },
            {
                "question": "Een aandeelhouder bezit 24% van het aandelenkapitaal van een onderneming, maar heeft via een aandeelhoudersovereenkomst 52% van de stemrechten. Hoe kwalificeert dit belang?",
                "options": [
                    "Als zelfstandig, omdat het kapitaalbelang onder de 25% blijft",
                    "Als verbonden onderneming (100% meetellen), omdat altijd het hoogste percentage van kapitaalbelang óf stemrechten beslissend is",
                    "Als partneronderneming voor 24%",
                    "Alleen Nederlandse stemrechten tellen mee"
                ],
                "correct": 1,
                "explanation": "Artikel 3 kijkt naar het hoogste van het kapitaalbelang of de stemrechten/beslissende zeggenschap. Door >50% stemrecht zijn beide ondernemingen verbonden (100% consolidatie).",
                "citation": "Aanbeveling 2003/361/EG art. 3"
            },
            {
                "question": "Waarom is het onderscheid tussen 'Klein MKB' (<50 fte en ≤€10 mln) en 'Middelgroot MKB' (<250 fte) ook binnen MIT R&D praktisch belangrijk?",
                "options": [
                    "Omdat alleen Klein MKB MIT R&D mag aanvragen",
                    "Omdat het maximum AGVV-steunplafond bij experimentele ontwikkeling voor Klein MKB 60% bedraagt en voor Middelgroot MKB 50% (relevant bij WBSO-stapeling)",
                    "Omdat Middelgroot MKB 45% subsidie krijgt in plaats van 35%",
                    "Omdat Klein MKB geen consortium hoeft te vormen"
                ],
                "correct": 1,
                "explanation": "Hoewel beide 35% MIT R&D krijgen, bepaalt de MKB-subcategorie de extra MKB-opslag onder de AGVV (+20% voor klein vs. +10% voor middelgroot), wat bepalend is bij stapeling met WBSO.",
                "citation": "AGVV art. 25 lid 6"
            }
        ],
        "onePager": [
            {"title": "3 Relatietypen", "body": "<25% Zelfstandig (0%); 25%–50% Partner (pro rata %); >50% of zeggenschap Verbonden (100%)."},
            {"title": "Hoogste van Twee", "body": "Hanteer altijd het hoogste percentage van aandelenkapitaal óf stemrecht/benoemingsrecht."},
            {"title": "Ketenregel Art. 6", "body": "Eerst alle >50%-verbonden schakels (op & neer) voor 100% tellen; daarna hun 25%–50%-partners pro rata."},
            {"title": "VC-Uitzondering", "body": "ROM's, VC-fondsen, TU's en business angels (≤€1,25M) blijven buiten schot als zij <50% en geen veto hebben."},
            {"title": "Privé & Familie", "body": "Bedrijven van dezelfde DGA of familie op dezelfde/aangrenzende markten kunnen tóch verbonden zijn."},
            {"title": "2-Boekjarenregel", "body": "Autonome groei verandert status pas na 2 opeenvolgende boekjaren (let op: overname/fusie werkt direct!)."},
            {"title": "Klein vs. Middelgroot", "body": "Klein (<50 fte & ≤€10M) vs. Middelgroot (50–249 fte) bepaalt AGVV-plafond (60% vs. 50%) bij WBSO."},
            {"title": "Hele Consortium", "body": "Als één partner onjuist is doorgerekend en grootbedrijf blijkt, wordt het gehele consortium afgewezen."}
        ]
    },
    {
        "id": 109,
        "code": "Module 109",
        "scheme": "MIT R&D",
        "track": "MIT R&D-Samenwerking: Tender & AI",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Kwaliteitstender (9 jun – 15 sep)",
        "title": "De 3 RVO-Rankingcriteria: Technologische Vernieuwing, Economische Waarde & Samenwerking",
        "durationSec": 455,
        "durationLabel": "7:35",
        "estManualReadMin": 60,
        "teams": ["IT", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "MIT-RD-Samenwerking-Tender-2026.pdf & RVO Rangschikkingscriteria 2026 (incl. Maatschappelijke Impact & NTS)",
        "legalBasis": "RNES § 3.4 (rangschikkingscriteria R&D-samenwerkingsprojecten: minimumscores en prioritaire missie/NTS-weging)",
        "context": {
            "policyWhy": "Omdat in MIT R&D (en de AI-tender) vaak twee tot vier keer zoveel geld wordt aangevraagd als beschikbaar is, beslist de onafhankelijke adviescommissie via een puntensysteem. Wie het tenderplan niet exact bouwt rond de drie RVO-hoofdcriteria (plus maatschappelijke impact / prioritaire NTS-verdubbeling) scoort in de middenmoot en eindigt buiten budget.",
            "clientSignals": [
                "\"Als het een super goed plan is op 2 onderdelen en wat korter op samenwerking, komen we er wel met het gemiddelde, toch?\" → NEE! Elk criterium kent een harde minimumscore (10 punten per criterium en 50 totaal); één zwak onderdeel betekent automatische afwijzing!",
                "\"Hoeveel aandacht moeten we besteden aan de maatschappelijke impact of NTS-technologie in het formulier?\" → HEEL VEEL! Bijdrage aan een prioritaire missie of NTS-sleuteltechnologie kan de punten op maatschappelijke impact verdubbelen (max. +25 bonuspunten)!",
                "\"Moeten we alle tien pagina's volschrijven met technische code-details of formules?\" → Onbalans! Technologische vernieuwing is maar één van de pijlers: Economische waarde en Kwaliteit samenwerking wegen net zo zwaar.",
                "\"We schrijven gewoon dat we de omzet binnen vijf jaar naar €10 miljoen zien groeien — dat is toch een sterk economisch perspectief?\" → Te vaag! Commissies willen een onderbouwde eenheidskostprijs, een concreet verdienmodel per partner, terugverdientijd en bewijs van marktvraag (LOI's).",
                "\"Welke rol speelt projectmanagement en risicospreiding onder het criterium Samenwerking?\" → Een hele grote rol: complementaire disciplines, slimme taakverdeling zonder dubbele rollen en heldere IP-/exploitatieafspraken.",
                "\"We hebben vorig jaar al eens een tender verloren met 445 punten terwijl de grens 535 lag — hoe halen we die 90 punten in?\" → Analyseer precies op welk subcriterium de commissie punten liet liggen (vaak: gebrek aan concrete marktvalidatie of vage state-of-the-art!)."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Gebalanceerd Top-Scorend Plan + NTS-Bonus",
                    "title": "Slimme energie-efficiënte chipmodule voor datacenters haalt top-5 ranking",
                    "sector": "IT / Industrie (2 MKB-partners)",
                    "investment": "€540.000 Klein R&D-project: chipontwerper (60%) + koelingssysteem-MKB (40%), gekoppeld aan NTS Halfgeleiders / Energietransitie",
                    "calculation": "Scores op de 3 pijlers + impact ruim boven het minimum (≥10/criterium, ≥50 totaal), aangevuld met verdubbeling op Maatschappelijke Impact door NTS-sleuteltechnologie & energiereductie-KPI's (+25 extra punten).",
                    "outcome": "Stijgt van middenmoot naar rang #4 binnen het plafond en ontvangt €189.000 subsidie."
                },
                {
                    "label": "Casus B — Afgewezen ondanks briljante techniek (<10 pt op Samenwerking)",
                    "title": "High-tech labproject struikelt over onderbezette commerciële en samenwerkingsparagraaf",
                    "sector": "Medtech / Chemie (2 partners)",
                    "investment": "€450.000 project waarin 85% van het plan over scheikundige reacties gaat en slechts 1 alinea over markt en samenwerking",
                    "calculation": "Technologische vernieuwing: hoog (22 pt), maar Economische waarde (11 pt) en Kwaliteit samenwerking (8 pt < 10 pt minimum!) door onduidelijke rolverdeling en ontbrekend verdienmodel per partner.",
                    "outcome": "Directe uitsluiting vanwege ondergrens <10 punten op één criterium."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Alleen focussen op techniek en vergeten om het verdienmodel van álle partners te onderbouwen",
                    "risk": "Technisch georiënteerde schrijvers besteden 70% van het plan aan het R&D-vraagstuk en raffelen economische waardecreatie en samenwerking in twee alinea's af, waardoor de 10-puntendrempel gevaar loopt.",
                    "recovery": "Verdeel ruimte en aandacht evenwichtig (ca. 30% Techniek, 30% Economie, 25% Samenwerking, 15% Maatschappelijke Impact) en werk per partner het commerciële verdienmodel uit."
                },
                {
                    "rank": "#2",
                    "title": "De state-of-the-art te rooskleurig schetsen zonder internationale referentie",
                    "risk": "Als de commissie vindt dat het 'nieuwe' idee in Duitsland of de VS al commercieel bestaat (of zonder onderbouwing nieuw wordt genoemd), keldert Technologische vernieuwing onder de 10 punten.",
                    "recovery": "Noem minimaal 3 bestaande concurrerende technologieën/producten bij naam en laat met harde parameters zien waar die fysiek of digitaal vastlopen."
                },
                {
                    "rank": "#3",
                    "title": "Geen gebruik maken van prioritair missie-/NTS-beleid voor dubbele impactpunten",
                    "risk": "Je laat gratis tot 25 extra punten liggen die in een krappe tender (zoals bij RVO of Stimulus) precies het verschil maken tussen plaats 12 (binnen budget) en plaats 14 (buiten budget).",
                    "recovery": "Check voor elk loket of het project aantoonbaar past in een prioritaire (deel)missie of NTS-sleuteltechnologie en kwantificeer de maatschappelijke KPI's."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Benchmark & State-of-Art (Criterium 1)", "detail": "Vergelijk het voorstel met 3–5 bestaande marktalternatieven en definieer meetbare technische ontwikkeldoelen (TRL 4→7)."},
                {"step": "2. Businesscase & LOI's (Criterium 2)", "detail": "Reken TAM/SAM/SOM, doel-kostprijs, omzetprognose en werkgelegenheidsgroei door per partner en voeg intentieverklaringen van pilotklanten bij."},
                {"step": "3. Complementariteit & IP (Criterium 3)", "detail": "Bewijs waarom geen van beide partners dit alleen kan, toon per werkpakket de rolverdeling en leg IP- en risico-afspraken helder uit."},
                {"step": "4. Impact & Prioritaire Bonus (Criterium 4)", "detail": "Koppel concreet aan een prioritaire missie/NTS-sleuteltechnologie of regionale prioriteit om de impactverdubbeling (+25 pt) binnen te halen."}
            ],
            "nlBestPractice": "Laat elk MIT R&D-concept plan vóór indiening altijd 'blind scoren' door een collega-adviseur die niet meeschreef met een scorekaart op de 3 criteria + Impact (min. 10 pt elk, min. 50 pt totaal). Alles wat geen keiharde cijfers of bronnen heeft wordt geschrapt of aangescherpt.",
            "stackingLinks": [
                {"label": "Hoe de adviescommissie na sluiting rangschikt en wanneer bezwaar zin heeft", "relation": "Vervolgstap", "targetModuleId": 114},
                {"label": "Consortium-eisen: complementariteit en onafhankelijkheid als fundament", "relation": "Combineren", "targetModuleId": 107},
                {"label": "Waar het consortium indient (regionale prioriteiten vs. RVO)", "relation": "Combineren", "targetModuleId": 110}
            ]
        },
        "scenes": [
            {
                "title": "1. Hoe werkt de MIT R&D-scorematrix in 2026?",
                "durationSec": 75,
                "citation": "RVO.nl/mit/rd-samenwerkingsprojecten & Rangschikkingsregels",
                "spokenText": "In de MIT R&D-tender strijden de beste plannen tegen elkaar om een vast bedrag. Hoe oordeelt de onafhankelijke commissie? Op basis van drie grote pijlers: technologische vernieuwing, economische waardecreatie en kwaliteit van de samenwerking — aangevuld met maatschappelijke impact. En let op de twee harde knockout-drempels: een project moet op elk afzonderlijk criterium minimaal tien punten halen én in totaal minimaal vijftig punten scoren. Eén zwak onderdeel betekent dus directe afwijzing!",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "RVO-Rangschikkingsmatrix & Minimumdrempels",
                    "subheading": "Alle vier beoordelingsassen moeten ruim boven de knockout-grens uitstijgen",
                    "items": [
                        {"label": "1. Tech. Vernieuwing", "value": "Min. 10 pt", "note": "Mate van nieuwheid of wezenlijke nieuwe toepassing t.o.v. state-of-the-art.", "tone": "primary"},
                        {"label": "2. Economische Waarde", "value": "Min. 10 pt", "note": "Marktpotentie, businesscase, internationale kansen en schaalbaarheid.", "tone": "success"},
                        {"label": "3. Samenwerking", "value": "Min. 10 pt", "note": "Complementariteit, rolverdeling, risicospreiding en projectorganisatie.", "tone": "neutral"},
                        {"label": "4. Impact + NTS-Bonus", "value": "Tot +25 pt extra!", "note": "Minimum 50 pt totaal; prioritaire missie/NTS verdubbelt impactscore!", "tone": "warning"}
                    ],
                    "callout": "Scoor je 22 + 20 + 8 = 50+ punten? Toch afgewezen wegens de <10-puntengrens op één criterium!"
                }
            },
            {
                "title": "2. Criterium 1: Technologische Vernieuwing overtuigend bewijzen",
                "durationSec": 75,
                "citation": "RVO Beoordelingskader Technologische Vernieuwing",
                "spokenText": "Hoe verdien je topscores op technologische vernieuwing? Zeg nooit alleen dat jouw product 'beter, sneller of goedkoper' is. Bewijs het! Beschrijf heel feitelijk wat de huidige state-of-the-art wereldwijd is en noem drie concurrerende oplossingen bij naam. Laat daarna met meetbare grootheden — zoals energieverbruik per uur, detectiefoutmarge of reactietijd — zien waarom bestaande systemen daar vastlopen en welke fundamentele nieuwe technische aanpak jullie gaan ontwikkelen van TRL vier naar TRL zeven.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Topscore op Criterium 1: Technologische Vernieuwing",
                    "subheading": "Van vage claims naar verifieerbare technische doorbraken",
                    "items": [
                        {"label": "State-of-the-Art Benchmark", "value": "3+ referenties", "note": "Toon exact wat vandaag op de markt of in de literatuur al mogelijk is.", "tone": "primary"},
                        {"label": "Technische Knopen", "value": "Waarom het faalt", "note": "Leg de fysische, chemische of algoritmische barrières helder uit.", "tone": "warning"},
                        {"label": "Meetbare TRL-sprong", "value": "TRL 4 → TRL 7", "note": "Kwantificeer doelen (bijv. -40% energie, +99,2% precisie) per werkpakket.", "tone": "success"}
                    ],
                    "callout": "Verwijs indien uitgevoerd naar een voorafgaande FTO-octrooicheck of MIT Haalbaarheidsstudie als bewijs van nieuwheid!"
                }
            },
            {
                "title": "3. Criterium 2: Economische Waardecreatie voor álle partners",
                "durationSec": 80,
                "citation": "RVO Beoordelingskader Economisch Perspectief",
                "spokenText": "Het tweede criterium — economische waarde — is waar technische bedrijven vaak punten morsen. De commissie wil zien dat het project niet stopt bij een werkend prototype in de schuur, maar dat het geld oplevert voor alle consortiumpartners én voor de Nederlandse economie. Werk dus de doelmarkt uit, bereken de beoogde kostprijs versus marktprijs, benoem de internationale opschalingsroute en voeg als kers op de taart één of twee steunbrieven — Letters of Intent — van potentiële launching customers bij!",
                "slide": {
                    "type": "case-math",
                    "heading": "Topscore op Criterium 2: Economische Waardecreatie",
                    "subheading": "Laat zien wie gaat betalen, hoeveel het oplevert en waarom klanten overstappen",
                    "items": [
                        {"label": "Verdienmodel per partner", "value": "Hardware + SaaS", "note": "Hoe verdienen zowel Partner A (machine) als Partner B (licentie/data) geld?", "tone": "primary"},
                        {"label": "Markt & Export", "value": "TAM / SAM / SOM", "note": "Onderbouw doelomzet jaar 1–5 na projecteinde met realistische marges.", "tone": "success"},
                        {"label": "Klantvalidatie", "value": "2–3 LOI's", "note": "Niet-bindende intentieverklaringen van launching customers bewijzen marktbehoefte.", "tone": "warning"}
                    ],
                    "callout": "Vergeet ook de gevraagde financiële kengetallen van elke partner niet — ontbrekende kerncijfers kunnen de aanvraag onvolledig maken!"
                }
            },
            {
                "title": "4. Criterium 3: Kwaliteit van de Samenwerking scherp neerzetten",
                "durationSec": 75,
                "citation": "RVO Beoordelingskader Samenwerking",
                "spokenText": "Waarom moet dit project per se door dit specifieke consortium worden uitgevoerd? Dat is de kernvraag achter criterium drie: kwaliteit van de samenwerking. Beschrijf hoe de twee of drie mkb-partners elkaar inhoudelijk aanvullen — bijvoorbeeld mechanica plus software plus sensordata — zonder overlappend werk. Laat ook een strakke projectgovernance zien met duidelijke mijlpalen, maandelijkse stuurgroepoverleggen, een realistisch risicoregister en heldere afspraken over intellectueel eigendom en gezamenlijke marktintroductie.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Topscore op Criterium 3: Kwaliteit Samenwerking",
                    "subheading": "Bewijs dat 1 + 1 = 3 én dat de samenwerking professioneel bestuurd wordt",
                    "items": [
                        {"label": "Complementariteit", "value": "1 + 1 = 3", "note": "Toon welk cruciaal kennisstuk iedere partner inbrengt dat de ander mist.", "tone": "primary"},
                        {"label": "Werkpakket-governance", "value": "Mijlpalen & Risico", "note": "Duidelijke RACI-verdeling, penvoerderrol, planning en fallback-scenario's.", "tone": "neutral"},
                        {"label": "IP & Exploitatie", "value": "Consortium Agreement", "note": "Heldere afspraken over Background/Foreground IP en gezamenlijke verkoop.", "tone": "success"}
                    ],
                    "callout": "Vermijd twee partners die hetzelfde doen (bijv. twee identieke ICT-bureaus); complementariteit is goud waard in punten!"
                }
            },
            {
                "title": "5. Het geheime wapen: Prioritaire Missies, NTS & Dubbele Impactpunten",
                "durationSec": 75,
                "citation": "RVO.nl/mit/rd-samenwerkingsprojecten (Bonusregels Impact)",
                "spokenText": "Hier ligt een gigantisch concurrentievoordeel dat veel adviseurs missen. Voldoet jouw project eerst aan alle minimumeisen — dus minimaal tien punten op elk criterium en vijftig totaal — én draagt het aantoonbaar bij aan een prioritaire deelmissie of een sleuteltechnologie uit de Nationale Technologiestrategie of regionale prioriteit? Dan worden de punten op maatschappelijke impact verdubbeld, goed voor maximaal vijfentwintig extra punten! In een nek-aan-nekrace in de rangschikking duwt dat een project rechtstreeks binnen budget.",
                "slide": {
                    "type": "signals",
                    "heading": "Impact-Verdubbeling (+25 Punten) Activeren",
                    "subheading": "Alleen als basisdrempel (≥10/criterium en ≥50 totaal) eerst is gehaald",
                    "items": [
                        {"label": "Basisvoorwaarde", "value": "≥10 & ≥50 pt", "note": "Zonder de basisdrempel vervalt ook de verdubbelingsbonus.", "tone": "warning"},
                        {"label": "Prioritaire Missie / NTS", "value": "2× Impactscore", "note": "Koppel expliciet aan prioritaire KIA-missie, NTS of loketprioriteit (max +25 pt).", "tone": "success"},
                        {"label": "Meetbare Maatschappij-KPI", "value": "Cijfers leveren", "note": "Kwantificeer CO₂-reductie, circulaire grondstoffenwinst of zorgbesparing.", "tone": "primary"}
                    ],
                    "callout": "Check bij élk loket (RVO en provincies) welke KIA's of NTS-technologieën dit jaar de status 'prioritair' hebben!"
                }
            },
            {
                "title": "6. Eindreview-workflow met de 'Mock Commissie'",
                "durationSec": 70,
                "citation": "Subvention Academy Kwaliteitsprotocol Tender",
                "spokenText": "Hoe weet je op één september of jouw aanvraag gaat winnen? Organiseer binnen je team een echte proefbeoordeling. Laat een collega die niet aan de tekst heeft meegeschreven het plan lezen met de RVO-scorekaart ernaast. Vraag haar op elk van de vier assen streng te scoren en genadeloos te strepen in wollige marketingtaal. Waar de proeflezer onder de twaalf of vijftien punten uitkomt, bouw je in de laatste tien dagen gericht bewijsmateriaal of berekeningen bij.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Staps Redactie & Mock-Ranking Vóór 15 September",
                    "subheading": "Laat zwakke plekken in eigen huis sneuvelen — niet bij de commissie",
                    "items": [
                        {"label": "1. Evenwichtige opbouw", "value": "Geen 80% tech-tunnel", "note": "Geef Techniek, Economie, Samenwerking en Impact elk volwaardige aandacht.", "tone": "primary"},
                        {"label": "2. Bewijslast toevoegen", "value": "FTO + LOI's", "note": "Voeg concrete state-of-art bronnen, kostprijsdata en klantbrieven toe.", "tone": "success"},
                        {"label": "3. Prioriteiten-check", "value": "NTS / Missie-fit", "note": "Check aansluiting op prioritaire missies/NTS voor de +25-puntenverdubbeling.", "tone": "warning"},
                        {"label": "4. Mock Commissie", "value": "T-14 dagen review", "note": "Laat een onafhankelijke senior adviseur proefscoren op de minimumdrempels.", "tone": "neutral"}
                    ],
                    "callout": "Wie zelf kritisch proefscoort vóór 1 september wint het merendeel van zijn kwalitatieve tenders."
                }
            }
        ],
        "quiz": [
            {
                "question": "Welke minimumdrempels gelden in de kwalitatieve MIT R&D-beoordeling voordat een project überhaupt in aanmerking komt voor subsidie?",
                "options": [
                    "Alleen een totaalscore van minimaal 30 punten",
                    "Minimaal 10 punten per afzonderlijk criterium én minimaal 50 punten voor alle criteria samen",
                    "Alleen minimaal 20 punten op Technologische vernieuwing",
                    "Er gelden geen minimumdrempels zolang het budget nog niet op is"
                ],
                "correct": 1,
                "explanation": "Elke aanvraag moet minimaal 10 punten op elk afzonderlijk beoordelingscriterium behalen én minimaal 50 punten in totaal; anders volgt directe afwijzing ongeacht het budget.",
                "citation": "RVO.nl/mit/rd-samenwerkingsprojecten"
            },
            {
                "question": "Welke drie hoofdcriteria (naast maatschappelijke impact) vormen de kern van de RVO-ranking in MIT R&D?",
                "options": [
                    "Bedrijfsomvang, aantal patenten en oprichtingsjaar",
                    "Technologische vernieuwing, economische waardecreatie (perspectief) en kwaliteit van de samenwerking",
                    "Snelheid van indiening, locatie in de Randstad en lage uurtarieven",
                    "Aantal vrouwelijke bestuurders, kantooroppervlak en btw-afdracht"
                ],
                "correct": 1,
                "explanation": "De beoordelingscommissie rangschikt op technologische vernieuwing, economische waarde/perspectief en kwaliteit van de samenwerking (aangevuld met maatschappelijke impact).",
                "citation": "RNES § 3.4 & RVO Beoordelingskader"
            },
            {
                "question": "Hoe kan een MIT R&D-voorstel tot 25 extra punten verdienen via het criterium maatschappelijke impact?",
                "options": [
                    "Door een extra dikke bijlage van 100 pagina's mee te sturen",
                    "Door naast het halen van de minimumdrempels (≥10/criterium, ≥50 totaal) aantoonbaar bij te dragen aan een prioritaire (deel)missie, loketprioriteit of NTS-technologie, waardoor de impactscore wordt verdubbeld",
                    "Door op 9 juni om 09:00 uur in te dienen",
                    "Door het eigen uurtarief te halveren"
                ],
                "correct": 1,
                "explanation": "Projecten die aan de minimumeisen voldoen en aantoonbaar bijdragen aan een prioritaire missie of NTS-sleuteltechnologie kunnen een verdubbeling van de score op maatschappelijke impact krijgen (tot +25 extra punten).",
                "citation": "RVO Rangschikkingscriteria 2026"
            },
            {
                "question": "Hoe onderbouw je 'Technologische vernieuwing' zo sterk mogelijk in het projectplan?",
                "options": [
                    "Door alleen te schrijven dat het systeem 'innovatief en uniek' is",
                    "Door 3+ bestaande alternatieven (state-of-the-art) te benoemen, het specifieke kennisgat aan te wijzen en kwantitatieve technische doelen (TRL 4→7) vast te leggen",
                    "Door zo veel mogelijk verkoopprognoses in de techniekparagraaf te zetten",
                    "Door te beweren dat er helemaal geen technische risico's zijn"
                ],
                "correct": 1,
                "explanation": "Een feitelijke state-of-the-art benchmark met internationale concurrenten/literatuur en meetbare technologische doorbraakdoelen overtuigt de technische deskundigen in de commissie.",
                "citation": "RVO & Provinciale Beoordelingspraktijk"
            },
            {
                "question": "Wat scoort het sterkst bij het criterium 'Economische waardecreatie'?",
                "options": [
                    "Een algemene schatting van €10 miljoen omzet zonder onderbouwing",
                    "Een concreet verdienmodel voor álle partners, doel-kostprijs vs. marktprijs, opschalingsplan en steunbrieven (LOI's) van beoogde launching customers",
                    "Alleen laten zien dat de subsidie de salarissen van dit jaar dekt",
                    "De toezegging dat het product gratis wordt weggegeven"
                ],
                "correct": 1,
                "explanation": "Beoordelaars toetsen of alle partners commercieel kunnen groeien dankzij het project, ondersteund door kostprijsanalyse, marktpotentieel en bij voorkeur klantvalidatie (LOI's).",
                "citation": "MIT R&D Rankingscriteria Economie"
            },
            {
                "question": "Waarom krijgt een consortium met twee identieke softwarebureaus vaak een lagere score op 'Kwaliteit van de samenwerking' dan een software-AI-bedrijf samen met een industriële machinebouwer?",
                "options": [
                    "Omdat twee softwarebureaus niet samen mogen aanvragen",
                    "Omdat de complementariteit in disciplines, kennis en markttoegang bij twee identieke partijen veel zwakker is dan bij ketenpartners met complementaire rollen",
                    "Omdat softwarebureaus in een lagere schijf vallen",
                    "Omdat een machinebouwer altijd een hoger uurtarief heeft"
                ],
                "correct": 1,
                "explanation": "Onder Kwaliteit van de samenwerking wordt sterk gelet op complementariteit (1+1=3), duidelijke rolverdeling zonder overlap en gezamenlijke slagkracht richting de markt.",
                "citation": "RVO Beoordelingskader Samenwerking"
            }
        ],
        "onePager": [
            {"title": "Knockout-Drempels", "body": "Minimaal 10 punten per afzonderlijk criterium én minimaal 50 punten totaal is verplicht voor honorering."},
            {"title": "1. Tech. Vernieuwing", "body": "Onderbouw t.o.v. state-of-the-art (3+ referenties), benoem technische barrières en kwantitatieve TRL 4→7 doelen."},
            {"title": "2. Economische Waarde", "body": "Werk verdienmodel voor élke partner uit, onderbouw doel-kostprijs en voeg klant-LOI's toe."},
            {"title": "3. Samenwerking", "body": "Bewijs complementariteit (1+1=3), heldere WP-/RACI-verdeling, risicomanagement en IP-afspraken."},
            {"title": "4. Impact & NTS-Bonus", "body": "Bijdrage aan prioritaire missie/NTS verdubbelt impactscore (tot +25 extra punten!) mits drempels gehaald."},
            {"title": "Balans in Tekst", "body": "Verdeel ruimte gelijkwaardig over alle criteria; tunnelvisie op alleen techniek verliest op de 10-pt grens."},
            {"title": "Financiële Kengetallen", "body": "Vul per partner verplichte financiële kerncijfers volledig in voor een ontvankelijke aanvraag."},
            {"title": "Mock Commissie Review", "body": "Laat 2 weken vóór 15 september een onafhankelijke adviseur het plan blind scoren op zwakke schakels."}
        ]
    },
    {
        "id": 110,
        "code": "Module 110",
        "scheme": "MIT R&D",
        "track": "MIT R&D-Samenwerking: Tender & AI",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Kwaliteitstender (9 jun – 15 sep)",
        "title": "Penvoerder, Provinciaal Loket vs. Bovenregionaal Landelijk Loket",
        "durationSec": 440,
        "durationLabel": "7:20",
        "estManualReadMin": 55,
        "teams": ["Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "MIT-RD-Samenwerking-Tender-2026.pdf, RVO Loketwijzer MIT 2026 & Regionale Verordeningen (SNN, OV, GLD, Stimulus, NH, ZH, UT, FL)",
        "legalBasis": "RNES § 3.4 & Bestuursafspraken Decentrale/Landelijke Loketverdeling (vangnetregeling bovenregionale R&D-projecten & Penvoerdervereisten)",
        "context": {
            "policyWhy": "Omdat MIT R&D zowel door acht regionale loketten als via een landelijk vangnetloket bij RVO wordt uitgevoerd, is de loketkeuze bij consortia over provinciegrenzen heen strategisch én juridisch cruciaal. Wie per ongeluk bij het verkeerde loket indient wordt niet-ontvankelijk verklaard, terwijl een slimme keuze voor penvoerder en kostenverdeling toegang opent tot regionale prioriteiten of het landelijke RVO-budget.",
            "clientSignals": [
                "\"Partner A zit in Overijssel (60% van de kosten) en Partner B in Gelderland (40%), waar dienen we in?\" → Bij Provincie Overijssel! Ruim de helft van de subsidiabele kosten ligt in Overijssel, dus het regionale loket Overijssel is bevoegd.",
                "\"Drie partners zitten in Utrecht, Friesland en Limburg met elk exact 33,3% van de projectkosten — mogen we kiezen bij welk provinciaal loket we gaan?\" → NEE! Geen enkele regio haalt >50%, dus dit is een bovenregionaal project dat naar het landelijke RVO-loket moet!",
                "\"Ons bedrijf in Zuid-Holland heeft 40% van de kosten en de partner in Noord-Brabant heeft 60%, maar wij willen als Zuid-Hollands bedrijf graag penvoerder zijn. Mag dat bij Stimulus (MIT Zuid)?\" → Controleer de precieze loketregels per regio! In bijv. Noord-Holland en Noord-Nederland (SNN) moet ook de penvoerder in de regio zitten en werken; in andere regio's geldt primair de >50%-kostenregel.",
                "\"Kunnen we de gehuurde TU Delft tot penvoerder maken zodat die al het schrijf- en regelwerk doet?\" → NEE! Alleen één van de deelnemende mkb-ondernemingen mag penvoerder zijn (en dient in met eigen eHerkenning of ketenmachtiging).",
                "\"Welke rol en aansprakelijkheid heeft de penvoerder precies tijdens de uitvoering?\" → De penvoerder dient de aanvraag in, is formeel aanspreekpunt, ontvangt de voorschotten namens het consortium en moet die tijdig doorstorten naar de andere partners!",
                "\"Stel dat we rond 50/50 zitten tussen twee provincies — mogen we dan bewust één kostenpost iets verschuiven om voor een bepaald loket in aanmerking te komen?\" → Ja, mits reëel! Een kleine reële taakverschuiving (bijv. 55%/45%) vóór indiening bepaalt rechtsgeldig of je regionaal of landelijk (RVO) indient."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Bovenregionaal driepartijen-consortium (RVO Vangnet)",
                    "title": "Drie mkb'ers in drie verschillende landsdelen schakelen naar Landelijk RVO",
                    "sector": "IT / Agrarisch / Industrie (3 partners)",
                    "investment": "€600.000 totaal: Partner A in Zuid-Holland €220k (36,7%), Partner B in Overijssel €200k (33,3%), Partner C in Noord-Brabant €180k (30,0%)",
                    "calculation": "Geen enkele regio haalt >50% van de subsidiabele kosten. Via de RVO Loketwijzer kwalificeert het project als bovenregionaal samenwerkingsproject → indienen in het landelijke RVO-vangnetloket (€3,0 mln plafond in 2026) voor €210.000 subsidie.",
                    "outcome": "Heldere loketkeuze zonder risico op niet-ontvankelijkheid bij één van de drie provincies."
                },
                {
                    "label": "Casus B — Noord-Holland / SNN Penvoerder-eis",
                    "title": "Partnerverdeling tussen Noord-Holland en Utrecht (penvoerder-valkuil ontweken)",
                    "sector": "IT + Industrie (2 partners)",
                    "investment": "€400.000 totaal: Partner A in Amsterdam (Noord-Holland) €170k (42,5%), Partner B in Utrecht €230k (57,5%)",
                    "calculation": "Als de Amsterdamse partner penvoerder wordt voor Utrecht loop je vast op de Utrechtse regel (kosten én deelnemers in Utrecht, of geen >50% in NH voor penvoerder). Door ofwel kosten naar 55% NH te schuiven (met NH-penvoerder) óf via de exacte Utrecht/RVO-regels in de Loketwijzer te checken, voorkom je afwijzing!",
                    "outcome": "Door in mei de Loketwijzer en regionale verordening te toetsen valt het consortium feilloos onder het juiste bevoegde loket."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "De extra vestigings- en penvoerderseisen van Noord-Holland, SNN en Utrecht over het hoofd zien",
                    "risk": "In sommige regio's volstaat >50% van de kosten in de regio, maar Noord-Holland en Noord-Nederland eisen bijvoorbeeld ook dat de penvoerder in de regio gevestigd is en daar werkt, terwijl Utrecht strenge eisen stelt aan welke mkb-ers subsidie ontvangen in Utrecht.",
                    "recovery": "Lees na de RVO Loketwijzer altijd het specifieke artikel over 'doelgroep/plaats van vestiging' in de provinciale regeling voordat je een partij als penvoerder aanwijst."
                },
                {
                    "rank": "#2",
                    "title": "Onbewust op precies 50% / 50% kostenverdeling tussen twee regio's uitkomen",
                    "risk": "Bij een 50%/50% split tussen twee provincies haalt géén van beide regio's de meerderheid ('ruim de helft' / >50%) waardoor je plotseling in het krappe landelijke RVO-loket terechtkomt — of andersom bij kleine urenafwijking tussen wal en schip valt.",
                    "recovery": "Zorg bij een tweekamp tussen provincies altijd voor een duidelijke marge (minimaal 55%/45% als je regionaal wilt, of 45%/45%/10% / drie regio's als je bewust bovenregionaal via RVO wilt)."
                },
                {
                    "rank": "#3",
                    "title": "Geen doorbetalings- en aansprakelijkheidsregels voor de penvoerder vastleggen",
                    "risk": "De penvoerder ontvangt alle voorschotten namens het hele consortium op zijn bankrekening. Als onderlinge termijnen of faillissementsrisico's niet geregeld zijn ontstaat ruzie of vertraging bij partner B.",
                    "recovery": "Neem in de Consortium Agreement een harde doorbetalingstermijn (bijv. binnen 10 werkdagen na ontvangst voorschot van RVO/provincie) en een duidelijke verdeling van terugvorderingsrisico op."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Kostenverdeling per regio mappen", "detail": "Zet per partner de vestigingsprovincie, uitvoeringslocatie en het % van de projectkosten in een tabel."},
                {"step": "2. RVO Loketwijzer & Regiocheck", "detail": "Doorloop de RVO Loketwijzer en check speciale eisen rond penvoerder en uitvoeringslocatie in de beoogde regio."},
                {"step": "3. Penvoerder benoemen", "detail": "Kies een administratief sterke mkb-partner (meestal de grootste kostendrager in de bevoegde regio) met werkende eHerkenning niveau 3."},
                {"step": "4. Regionale prioriteit checken", "detail": "Toets of het project aansluit op de extra regionale prioriteiten (bijv. voor dubbele impactpunten) en pas zonodig de tekstfocus aan."}
            ],
            "nlBestPractice": "Kijk bij consortia op een 55/45-randje tussen twee provincies (of tussen regionaal vs. landelijk RVO) altijd naar twee dingen: (1) hoe groot is het budget in dat specifieke loket ten opzichte van het aantal lokale aanvragen, en (2) valt ons project onder een regionale prioriteit die dubbele impactpunten geeft?",
            "stackingLinks": [
                {"label": "Speciale AI-tender: altijd landelijk RVO ongeacht waar partners zitten", "relation": "Alternatief", "targetModuleId": 106},
                {"label": "De rol van penvoerder vastleggen in de Samenwerkingsovereenkomst (CA)", "relation": "Combineren", "targetModuleId": 112},
                {"label": "Hoe de loketten verschillen in beslistermijn en bezwaarprocedure", "relation": "Vervolgstap", "targetModuleId": 114}
            ]
        },
        "scenes": [
            {
                "title": "1. Provinciaal Loket vs. Landelijk RVO-Vangnet: De basisregel",
                "durationSec": 75,
                "citation": "RVO Loketwijzer MIT R&D 2026",
                "spokenText": "Waar moet een MIT R&D-consortium met partners uit verschillende provincies eigenlijk aankloppen? De hoofdregel is verrassend logisch: je dient de aanvraag in bij het regionale loket waar ruim de helft — dus meer dan vijftig procent — van de subsidiabele kosten ligt bij deelnemers uit die regio. Zitten beide partners in Brabant, dan ga je naar Stimulus. Zit zestig procent van de kosten in Overijssel en veertig procent in Gelderland, dan ga je naar Overijssel. Voldoet géén enkele regio aan de drempel, dan vangt het landelijke RVO-loket het project op!",
                "slide": {
                    "type": "rules-list",
                    "heading": "Loketkeuze bij MIT R&D-Samenwerking (2026)",
                    "subheading": "Gebruik altijd de officiële RVO Loketwijzer om niet-ontvankelijkheid te voorkomen",
                    "items": [
                        {"label": "1 Regio > 50% kosten", "value": "Regionaal Loket", "note": "Indienen bij het provinciale of landsdelige loket van de dominante regio.", "tone": "primary"},
                        {"label": "Geen regio > 50%", "value": "Landelijk RVO", "note": "Bovenregionaal vangnetbudget (€3,0 mln in 2026; max 50% Groot R&D).", "tone": "success"},
                        {"label": "Thema AI-tender", "value": "Altijd RVO Landelijk", "note": "Voor de speciale AI-tender gelden géén regionale loketten (100% RVO).", "tone": "warning"},
                        {"label": "Vrij kiezen mag niet", "value": "Harde bevoegdheid", "note": "Je mag niet 'shoppen' bij RVO als één regio wél >50% van de kosten draagt.", "tone": "danger"}
                    ],
                    "callout": "Check bij SNN (Noord) en Stimulus (Zuid) dat drie provincies samen één landsdelig loket vormen voor de >50%-som!"
                }
            },
            {
                "title": "2. Let op lokale penvoerder- en vestigingseisen per regio!",
                "durationSec": 80,
                "citation": "Provinciale Verordeningen NH, SNN, Utrecht & Overijssel 2026",
                "spokenText": "Pas echter op voor de drie beroemde regionale uitzonderingen die de algemene vuistregel verfijnen. In Noord-Holland en Noord-Nederland — dus SNN — geldt niet alleen dat ruim de helft van de kosten in de regio ligt, maar moet óók de penvoerder in die regio gevestigd zijn én daar zijn projectwerk uitvoeren. In de provincie Utrecht liggen de regels nog specifieker rond Utrechtse mkb-ers en de in Utrecht gemaakte kosten. En let ook op dat SNN drie provincies bundelt — Groningen, Fryslân en Drenthe tellen samen als één regio!",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Regionale Extra Eisen bovenop de >50%-Regel",
                    "subheading": "Eén verkeerde penvoerder kan het hele consortium bij het foute loket laten belanden",
                    "items": [
                        {"label": "Noord-Holland & SNN", "value": "Penvoerder in regio!", "note": "De penvoerder moet in de regio gevestigd zijn en daar de activiteiten uitvoeren.", "tone": "warning"},
                        {"label": "Provincie Utrecht", "value": "Strikte kosten-/regio-eis", "note": "Controleer Utrechtse eis dat de gesubsidieerde kosten en bedrijven daar zitten.", "tone": "danger"},
                        {"label": "SNN & Stimulus", "value": "Landsdelig = 1 regio", "note": "Partner in Groningen (30%) + Partner in Drenthe (30%) = 60% SNN Noord!", "tone": "primary"}
                    ],
                    "callout": "SNN (GR/FR/DR) en Stimulus (NB/LB/ZL) tellen hun provincies bij elkaar op; in West en Oost geldt elke provincie afzonderlijk!"
                }
            },
            {
                "title": "3. Hoe werkt de penvoerder in een consortium?",
                "durationSec": 75,
                "citation": "Kaderbesluit EZK/LNV & Penvoerdersmandaat",
                "spokenText": "Wie is eigenlijk die mysterieuze penvoerder, en wat komt daarbij kijken? De penvoerder is één van de deelnemende mkb-ondernemingen — dus nooit een extern adviesbureau of universiteit — die namens het consortium optreedt richting RVO of de provincie. De penvoerder dient de aanvraag in via zijn eigen eHerkenning of met een gemachtigde adviseur, verzamelt alle ondertekeningen, ontvangt als enige de officiële beschikking en krijgt de subsidievoorschotten op zijn rekening gestort om die direct naar de partners door te betalen.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Rol, Rechten & Plichten van de Penvoerder",
                    "subheading": "Kies een administratief stabiele partner als spil van het consortium",
                    "items": [
                        {"label": "Wie mag het zijn?", "value": "1 MKB-deelnemer", "note": "Altijd een subsidiabele mkb-partner (meestal grootste kostendrager in regio).", "tone": "primary"},
                        {"label": "Indiening & Contact", "value": "Enige loketcontact", "note": "Alle correspondentie, vragenbrieven en wijzigingsverzoeken lopen via penvoerder.", "tone": "neutral"},
                        {"label": "Geldstroom & Voorschot", "value": "Doorbetalingsplicht", "note": "Penvoerder ontvangt 100% van de cash en keert partnerdelen onverwijld uit.", "tone": "success"},
                        {"label": "Machtiging (CA)", "value": "Schriftelijk mandaat", "note": "In de Consortium Agreement verlenen partners formeel mandaat aan de penvoerder.", "tone": "warning"}
                    ],
                    "callout": "Kies nooit een financieel zwakke startup als penvoerder als een stabielere partner in dezelfde regio meedoet."
                }
            },
            {
                "title": "4. Bovenregionaal voorbeeld: Drie regio's naar RVO",
                "durationSec": 70,
                "citation": "RVO Landelijk Vangnet Voorbeelden",
                "spokenText": "Kijk mee naar een bovenregionaal praktijkvoorbeeld. Een consortium bestaat uit een AI-bedrijf in Zuid-Holland met tweehonderdtwintigduizend euro kosten, een sensorbouwer in Overijssel met tweehonderdduizend euro en een machinefabriek in Noord-Brabant met honderdtachtigduizend euro. Zuid-Holland heeft zevenendertig procent, Overijssel drieëndertig procent, Brabant dertig procent. Geen enkele regio haalt ruim de helft! Daarmee kwalificeert dit consortium zich automatisch als bovenregionaal en dient de penvoerder rechtsgeldig in bij het landelijke loket van RVO.",
                "slide": {
                    "type": "case-math",
                    "heading": "Voorbeeld Bovenregionaal Consortium (€600k → RVO)",
                    "subheading": "Drie regio's onder 50% activeert automatisch het landelijke RVO-loket",
                    "items": [
                        {"label": "Partner A (Zuid-Holland)", "value": "€220k (36,7%)", "note": "Onder 50%-grens van Zuid-Holland → Zuid-Holland niet bevoegd.", "tone": "neutral"},
                        {"label": "Partner B (Overijssel)", "value": "€200k (33,3%)", "note": "Onder 50%-grens van Overijssel → Overijssel niet bevoegd.", "tone": "neutral"},
                        {"label": "Partner C (Noord-Brabant)", "value": "€180k (30,0%)", "note": "Onder 50%-grens van Stimulus Zuid → Stimulus niet bevoegd.", "tone": "neutral"},
                        {"label": "Bevoegd loket", "value": "RVO Landelijk (€210k)", "note": "Vangnet van €3,0 mln bij RVO; 35% subsidie = €210.000 Groot R&D.", "tone": "success"}
                    ],
                    "callout": "Let op: het landelijke RVO-budget is beperkt (€3,0 mln in 2026); controleer altijd of aanpassing naar 55/45 in een ruime regio gunstiger is!"
                }
            },
            {
                "title": "5. Strategische loketkeuze bij grensgevallen (50/50 vs. 55/45)",
                "durationSec": 70,
                "citation": "Strategische Tenderadvisering MIT R&D",
                "spokenText": "Hier schuilt voor een ervaren subsidieadviseur echte strategische waarde. Stel dat een partner in Overijssel tweehonderdvijftigduizend euro wil besteden en een partner in Brabant ook tweehonderdvijftigduizend euro. Precies vijftig-vijftig! Zonder aanpassing stuurt die gelijke verdeling je naar RVO landelijk, waar slechts een klein vangnetbudget van drie miljoen beschikbaar is voor heel Nederland. Schuiven beide partners binnen de realiteit zo dat de Brabantse partner wat extra veldtesten op zich neemt naar vijfenvijftig procent, dan open je mogelijk het grotere regionale budget!",
                "slide": {
                    "type": "signals",
                    "heading": "Strategisch Schakelen tussen Regio's & RVO-Vangnet",
                    "subheading": "Reële taakverdeling vóór indiening optimaliseert zowel budgetkans als regio-prioriteit",
                    "items": [
                        {"label": "Exact 50% / 50%", "value": "Riskant grensgeval", "note": "Geen regio haalt >50%; kleine verschuiving maakt loketkeuze onzeker.", "tone": "danger"},
                        {"label": "55% / 45% (Reëel)", "value": "Heldere meerderheid", "note": "Duidelijk bevoegd regionaal loket + eventueel lokale prioriteitsbonus.", "tone": "success"},
                        {"label": "Budgetvergelijking", "value": "Plafond checken", "note": "Vergelijk regionale plafonds (bijv. €2,88M in OV vs €3,0M landelijk RVO).", "tone": "primary"}
                    ],
                    "callout": "Verander alleen echte werkverdelingen vóór indiening — spiegel nooit op papier een vestiging die feitelijk niet klopt."
                }
            },
            {
                "title": "6. Stappenplan: Van Loketwijzer naar penvoerdersmandaat",
                "durationSec": 70,
                "citation": "Subvention Academy Loketprotocol MIT R&D",
                "spokenText": "Volg deze vier stappen in mei om de loketkeuze voor eens en altijd dicht te timmeren. Stap één: zet van iedere partner de uitvoeringslocatie en geraamde kosten per provincie in een overzicht. Stap twee: vul samen de RVO Loketwijzer in en lees de specifieke regels voor de penvoerder in die provincie. Stap drie: leg in de Consortium Agreement vast dat de penvoerder gemachtigd is en voorschotten binnen tien werkdagen doorbetaalt. En stap vier: check of regionale prioriteitsthema's dubbele impactpunten opleveren.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Staps Loket- & Penvoerdersprotocol",
                    "subheading": "Zekerheid over het juiste portaal vóór het schrijven start",
                    "items": [
                        {"label": "1. Regio-kostentabel", "value": "% per regio bepalen", "note": "Tel kosten op per landsdeel (SNN/Stimulus) of afzonderlijke provincie.", "tone": "primary"},
                        {"label": "2. Loketwijzer & Regels", "value": "Penvoerderscheck", "note": "Check of de beoogde regio vestiging & uitvoering van de penvoerder eist.", "tone": "warning"},
                        {"label": "3. Mandaat & Doorbetaling", "value": "CA-clausule", "note": "Leg formele penvoerdersmachtiging en snelle voorschotdoorstorting vast.", "tone": "neutral"},
                        {"label": "4. Prioriteiten-scan", "value": "Impact-check", "note": "Koppel aan het prioritaire thema van het gekozen loket voor extra punten.", "tone": "success"}
                    ],
                    "callout": "Eén verkeerde afslag in de Loketwijzer kost de hele zomer werk: leg het loket altijd eerst vast in mei!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Wanneer moet een regulier MIT R&D-samenwerkingsproject (buiten de AI-tender) worden ingediend bij het landelijke RVO-loket in plaats van bij een regionaal loket?",
                "options": [
                    "Wanneer één van de partners dat handiger vindt",
                    "Als geen enkele regio (provincie of landsdeel zoals SNN/Stimulus) aan de drempel van ruim de helft (>50%) van de subsidiabele kosten komt (bovenregionaal vangnet)",
                    "Altijd bij Grote R&D-projecten boven €200.000",
                    "Zodra een van de partners in het buitenland gevestigd is"
                ],
                "correct": 1,
                "explanation": "Het landelijke RVO-loket fungeert als vangnet voor bovenregionale samenwerkingsprojecten waarbij geen enkele regio de vereiste meerderheid van kosten in de regio haalt.",
                "citation": "RVO Loketwijzer MIT R&D 2026"
            },
            {
                "question": "Partner A in Groningen draagt 30% van de kosten, Partner B in Drenthe 30%, en Partner C in Overijssel 40%. Waar hoort deze MIT R&D-aanvraag thuis?",
                "options": [
                    "Bij Provincie Overijssel (want 40% is de grootste enkele provincie)",
                    "Bij SNN (Noord-Nederland), omdat Groningen en Drenthe samen één noordelijk landsdeel vormen met 60% (>50%) van de subsidiabele kosten!",
                    "Bij Landelijk RVO",
                    "In drie aparte aanvragen bij elk van de provincies"
                ],
                "correct": 1,
                "explanation": "SNN voert de MIT gezamenlijk uit voor Groningen, Fryslân en Drenthe (60% samen), net zoals Stimulus voor Noord-Brabant, Limburg en Zeeland. De penvoerder moet in SNN wel in de regio zitten.",
                "citation": "SNN & RVO Loketwijzer 2026"
            },
            {
                "question": "Welke extra eis geldt bij regio's zoals Noord-Holland en Noord-Nederland (SNN) bovenop het aandeel van >50% van de kosten in de regio?",
                "options": [
                    "Dat het hele project minimaal €1 miljoen moet kosten",
                    "Dat ook de penvoerder zelf in de betreffende regio gevestigd is én daar de projectactiviteiten uitvoert",
                    "Dat beide partners minimaal 10 jaar bestaan",
                    "Dat een universiteit de penvoerder is"
                ],
                "correct": 1,
                "explanation": "In regio's zoals Noord-Holland en SNN moet naast het vereiste kostenaandeel in de regio ook de penvoerder in die regio zijn gevestigd en daar werken.",
                "citation": "Regionale Verordeningen MIT R&D 2026"
            },
            {
                "question": "Wie mag binnen een MIT R&D-consortium optreden als penvoerder?",
                "options": [
                    "De ingehuurde subsidieadviseur",
                    "Een deelnemende mkb-onderneming uit het consortium zelf",
                    "De technische universiteit die voor €80.000 wordt ingehuurd",
                    "Een onafhankelijke stichting zonder projectkosten"
                ],
                "correct": 1,
                "explanation": "Alleen één van de subsidiabele mkb-deelnemers uit het samenwerkingsverband mag penvoerder zijn (adviseurs kunnen wel via ketenmachtiging het formulier indienen namens de penvoerder).",
                "citation": "RVO Penvoerdervereisten MIT"
            },
            {
                "question": "Waarom is een exacte 50% / 50% verdeling over twee provincies (bijv. 50% Zuid-Holland en 50% Gelderland) onhandig voor een consortium?",
                "options": [
                    "Omdat de subsidie dan gehalveerd wordt naar 17,5%",
                    "Omdat geen van beide regio's 'ruim de helft' haalt en al bij kleine kostenverschuivingen discussie ontstaat welk loket bevoegd is (regionaal vs. landelijk RVO)",
                    "Omdat RVO alleen projecten met 3 partners accepteert",
                    "Omdat elke provincie dan apart moet worden afgerekend"
                ],
                "correct": 1,
                "explanation": "Bij een 50/50-verdeling voldoet geen regio aan het vereiste meerderheidscriterium. Een duidelijke taakverdeling (bijv. 55–60% in één regio, of drie regio's naar RVO) voorkomt onzekerheid over het loket.",
                "citation": "RVO Loketwijzer Adviespraktijk"
            },
            {
                "question": "Wat is een onmisbare financiële afspraak over de penvoerder die in de Consortium Agreement moet staan?",
                "options": [
                    "Dat de penvoerder 10% commissie mag inhouden op de subsidie van de andere partner",
                    "Dat de penvoerder ontvangen voorschotten en slotbetalingen van RVO/provincie binnen een vaste korte termijn (bijv. 10 werkdagen) pro rata doorbetaalt aan de partners",
                    "Dat alleen de penvoerder recht heeft op het resultaat",
                    "Dat de andere partners geen uren hoeven bij te houden"
                ],
                "correct": 1,
                "explanation": "Omdat RVO/provincies uitsluitend uitbetalen aan de penvoerder, moeten partners harde doorbetalingstermijnen en afrekenafspraken vastleggen in de Samenwerkingsovereenkomst.",
                "citation": "Consortium Agreement Praktijk MIT"
            }
        ],
        "onePager": [
            {"title": "Hoofdregel Loketkeuze", "body": "Dien in bij de regio waar >50% van de subsidiabele projectkosten ligt via de RVO Loketwijzer."},
            {"title": "Landsdelen = 1 Regio", "body": "SNN bundelt Groningen/Fryslân/Drenthe; Stimulus bundelt Noord-Brabant/Limburg/Zeeland."},
            {"title": "Bovenregionaal RVO", "body": "Als geen enkele regio >50% haalt (bijv. 3 regio's à 33%), geldt het landelijke RVO-vangnet (€3,0M in 2026)."},
            {"title": "AI-Tender = Altijd RVO", "body": "De speciale MIT R&D AI-tender gaat altijd via RVO landelijk, ook bij 100% regionale partners."},
            {"title": "Extra Regio-eisen", "body": "Check altijd extra regels: o.a. penvoerder gevestigd/werkzaam in regio bij Noord-Holland en SNN."},
            {"title": "Penvoerder = MKB", "body": "Alleen één van de mkb-consortiumpartners mag penvoerder zijn (nooit universiteit of extern bureau)."},
            {"title": "Doorbetalingsplicht", "body": "Penvoerder ontvangt alle voorschotten en moet partnerdelen contractueel tijdig doorstorten."},
            {"title": "Geen 50/50 Twijfel", "body": "Vermijd een 50/50-split tussen provincies; stuur reëel op ≥55% in één regio of duidelijk bovenregionaal."}
        ]
    },
])

MODULES.extend([
    {
        "id": 111,
        "code": "Module 111",
        "scheme": "MIT R&D",
        "track": "MIT R&D: Begroting, Consortium & Praktijk",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Kwaliteitstender (9 jun – 15 sep)",
        "title": "Begroting, Eigen Uren (Standaardtarief vs. Integrale Kosten) & Derdenkosten",
        "durationSec": 445,
        "durationLabel": "7:25",
        "estManualReadMin": 58,
        "teams": ["IT", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "MIT-RD-Samenwerking-Tender-2026.pdf, RVO Integrale Kostensystematiek (IKS) & Provinciale Begrotingsmodellen 2026",
        "legalBasis": "Kaderbesluit nationale EZK- en LNV-subsidies hoofdstuk 3 (IKS & forfaitaire uurtarieven); RNES § 3.4 & Regionale Verordeningen MIT R&D",
        "context": {
            "policyWhy": "Bij MIT R&D-projecten van €150.000 tot €1.000.000+ maakt de gekozen uurtariefmethodiek tienduizenden euro's verschil. Het Kaderbesluit staat daarom — afhankelijk van het gekozen loket — naast een eenvoudig forfaitair standaardtarief (€60/u) ook de Integrale Kostensystematiek (IKS) op basis van werkelijke loonkosten plus vaste opslag toe, mits de kostenadministratie daarop is ingericht.",
            "clientSignals": [
                "\"Onze senior AI-architecten verdienen €110.000 per jaar; moeten we nu echt rekenen met €60 per uur?\" → Niet altijd! Check bij het bevoegde loket of Integrale Kostensystematiek (IKS / loon + opslag) is toegestaan; bij hoge salarissen levert IKS al snel €85–€115/uur op!",
                "\"We hebben twee partners: Partner A wil het €60-forfait gebruiken en Partner B wil IKS gebruiken — kan dat?\" → Controleer de loketregels: per onderneming moet één vaste systematiek voor het hele project worden gekozen (nooit binnen één bedrijf junior à €60 en senior à IKS mixen!).",
                "\"We kopen in het project een nieuwe CNC-freesbank van €120.000 aan — zetten we die volledig in de MIT-begroting?\" → NEE! Alleen de projectgebonden afschrijvingskosten gedurende de looptijd (bijv. 2 jaar van 10 jaar = €24.000, pro rata voor projecturen) zijn subsidiabel!",
                "\"Mogen we 70% van onze begroting uitbesteden aan een groot extern softwarebureau in India of Nederland?\" → ALARM! Extreem hoge derdenkosten ondermijnen zowel je score op samenwerking als de gedachte dat de mkb-partners zelf ontwikkelen!",
                "\"Waarom vraagt RVO bij een Groot R&D-project (>€200k subsidie) om een aparte gedetailleerde Excel-begroting naast het Model Projectplan?\" → Omdat bij Grote projecten alle uren, tariefberekeningen en derdenposten gedetailleerder financieel-technisch getoetst worden!",
                "\"Hoeveel productieve uren per fte mag je maximaal hanteren in een IKS-uurloonberekening?\" → Doorgaans 1.600 tot 1.720 uur per fulltime jaar volgens RVO IKS-spelregels (vakantie en ziekte worden afgetrokken van het bruto jaarsalaris)."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Forfaitair (€60/u) vs. IKS (€92/u) bij Senior R&D-team",
                    "title": "Tariefkeuze voor 3.000 eigen ontwikkeluren bij biotech/AI-scale-up",
                    "sector": "IT / Biotech (28 fte)",
                    "investment": "3.000 projecturen door R&D-specialisten met gemiddeld bruto jaarloon €82.000 (+ ~25% werkgeverslasten = €102.500 over 1.650 productieve uren = €62,12 direct uurloon)",
                    "calculation": "Forfaitair tarief (€60/u): 3.000 × €60 = €180.000 kosten → 35% = €63.000 subsidie. IKS (direct uurloon €62,12 + vaste indirecte opslag / RVO IKS-methode ≈ €92/u): 3.000 × €92 = €276.000 kosten → 35% = €96.600 subsidie (+€33.600 extra cash!).",
                    "outcome": "Door IKS te kiezen waar toegestaan wint één partner €33.600 extra cash-subsidie over exact dezelfde uren."
                },
                {
                    "label": "Casus B — Afschrijving proefinstallatie vs. volledige aanschaf",
                    "title": "Correctie van investeringsbegroting voor testextruder (€100.000)",
                    "sector": "Industrie (34 fte)",
                    "investment": "Partner A wil €100.000 aankoopprijs van een testextruder (economische levensduur 8 jaar) voor 100% in het 2-jarige MIT-project begroten",
                    "calculation": "Niet subsidiabel als volledige aanschaf. Afschrijving per jaar = €100.000 / 8 = €12.500. Over 2 jaar projectduur met 60% projectinzet = 2 × €12.500 × 60% = €15.000 afschrijving + €8.000 specifieke verbruiksmaterialen = €23.000 subsidiabel.",
                    "outcome": "Voorkomt dat €77.000 bij de aanvraag of vaststelling wordt geschrapt (en daarmee het partnertotaal onder de €25k-grens duikt!)."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Apparatuur of machines voor 100% opvoeren in plaats van afschrijving tijdens projectduur",
                    "risk": "Beoordelaars schrappen volledige aankoopbedragen van duurzame productiemiddelen; dat kan de begroting zomaar onder het minimum van €25.000 subsidie/partner trekken.",
                    "recovery": "Neem uitsluitend de afschrijving over de projectperiode (naar rato van bezettingsgraad) op, of lease-/huurkosten en zuivere verbruiksmaterialen zonder restwaarde."
                },
                {
                    "rank": "#2",
                    "title": "Het €60-forfait gebruiken terwijl het R&D-team hoogbetaald is (of andersom: IKS kiezen zonder administratie)",
                    "risk": "Met forfait €60/uur laat een senior R&D-bedrijf tienduizenden euro's liggen; met IKS zonder sluitende loonadministratie en indirecte-kostenonderbouwing volgt correctie bij vaststelling.",
                    "recovery": "Maak in week 2 een snelle proefberekening: ligt direct loon + lasten / 1.650 uur boven de €42–€45, kies dan (mits toegestaan in het loket) IKS; anders is €60 forfait vaak voordeliger voor starters/DGA's."
                },
                {
                    "rank": "#3",
                    "title": "Te hoge derdenkosten opvoeren zonder marktconforme offertes en motivatie",
                    "risk": "Een aanvraag waarbij partners bijna alles uitbesteden aan derden oogt als een lege huls, scoort laag op samenwerking en krijgt vragen over marktconformiteit.",
                    "recovery": "Beperk derdenkosten (TNO/specialisten/certificering) tot complementaire niet-in-huis expertise (richtlijn veelal ≤30%–40%), voeg offertes toe en onderbouw waarom eigen personeel dit niet kan."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Loket-tariefregels checken", "detail": "Controleer of het gekozen loket (RVO, SNN, Stimulus, provincie) IKS toestaat, een vast forfait (€60/u) voorschrijft of keuze biedt."},
                {"step": "2. Tariefvergelijking per partner", "detail": "Vergelijk voor elke partner het forfaitaire uurtarief met de IKS-berekening op basis van salarisadministratie en 1.650 productieve uren."},
                {"step": "3. Apparatuur & Derden toetsen", "detail": "Reken machines om naar project-afschrijving (levensduur × projectgebruik) en verzamel marktconforme offertes voor externe derden."},
                {"step": "4. Model Begroting invullen", "detail": "Verwerk alle bedragen in het officiële RVO-/provinciale begrotingsformat (verplicht bij Grote projecten) en check ≥€25k en ≤70% per partner."}
            ],
            "nlBestPractice": "Reken voor elke partner eerst één keer 'Forfaitair vs. IKS' uit: een startup waar de DGA zichzelf een laag salaris uitkeert wint enorm met €60/uur forfaitair, terwijl een volwassen high-tech partner met dure PhD-engineers vaak 30% tot 60% meer subsidie haalt via IKS!",
            "stackingLinks": [
                {"label": "Hoe de partnerverdeling (≥€25k & ≤70%) in deze begroting wordt bewaakt", "relation": "Combineren", "targetModuleId": 107},
                {"label": "Het volledige rekenmodel voor stapeling van eigen uren met WBSO", "relation": "Vervolgstap", "targetModuleId": 113},
                {"label": "Eindafrekening van begrote kosten bij vaststelling (2 jaar later)", "relation": "Vervolgstap", "targetModuleId": 115}
            ]
        },
        "scenes": [
            {
                "title": "1. De vijf subsidiabele kostensoorten in MIT R&D",
                "durationSec": 75,
                "citation": "Kaderbesluit nationale EZK- en LNV-subsidies & RVO Begrotingsformat",
                "spokenText": "Een sterke MIT R&D-begroting is het financiële spiegelbeeld van de werkpakketten in je projectplan. Volgens het Kaderbesluit mag je vijf kostensoorten opvoeren: ten eerste de directe personeelskosten van eigen medewerkers in loondienst of de meewerkende ondernemer. Ten tweede de indirecte kosten — als vaste opslag of verwerkt in een all-in uurtarief. Ten derde kosten van ingehuurde derden. Ten vierde verbruiksmaterialen en componenten voor het prototype. En ten vijfde afschrijving op specifieke onderzoeksapparatuur.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "De 5 Erkende Kostencategorieën in MIT R&D",
                    "subheading": "Altijd exclusief verrekenbare btw en zonder onderlinge partnerfacturatie",
                    "items": [
                        {"label": "1 & 2. Eigen Uren + Opslag", "value": "Forfait of IKS", "note": "Hoofdmoot van de meeste projecten; uurtariefkeuze is cruciaal.", "tone": "primary"},
                        {"label": "3. Kosten Derden", "value": "Marktconform", "note": "TNO, universiteit, labtesten, specialistische engineering of certificering.", "tone": "success"},
                        {"label": "4. Materialen / Verbruik", "value": "Geen voorraad", "note": "Prototypesensoren, chemicaliën, printplaten en verbruiksonderdelen.", "tone": "neutral"},
                        {"label": "5. Afschrijving Apparatuur", "value": "Pro rata looptijd", "note": "Alleen economische afschrijving tijdens projectinzet — nooit volle aankoopprijs!", "tone": "warning"}
                    ],
                    "callout": "Bij Grote R&D-projecten (>€200k subsidie) vereist RVO verplicht een aparte uitgebreide Excel-begroting naast het projectplan."
                }
            },
            {
                "title": "2. Standaardtarief (€60) vs. Integrale Kostensystematiek (IKS)",
                "durationSec": 80,
                "citation": "RVO.nl/onderwerpen/subsidiespelregels/ez/iks & Regionale Regels",
                "spokenText": "Hier verdien je als adviseur je adviesfee dubbel en dwars terug: de uurtariefkeuze! Veel regionale loketten werken met een vast forfaitair standaardtarief van zestig euro per uur, waarin zowel directe loonkosten als overhead zitten. Bij RVO — en waar de verordening dat toelaat — kun je kiezen voor de Integrale Kostensystematiek, kortweg IKS. Dan reken je per medewerker het echte directe uurloon op basis van bruto jaarsalaris plus sociale lasten, verhoogd met de vaste RVO-opslag voor indirecte kosten.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Forfaitair (€60/u) vs. Integrale Kostensystematiek (IKS)",
                    "subheading": "Kies per partner het hoogst toegestane én controleerbare tariefmodel",
                    "items": [
                        {"label": "Forfaitair (€60/uur)", "value": "Simpel & DGA-proof", "note": "Ideaal bij lage startuplonen, DGA zonder hoge loonstrook of als loket €60 eist.", "tone": "primary"},
                        {"label": "IKS (Loon + Opslag)", "value": "Vaak €75 – €115/uur", "note": "Gouden kans bij hoogopgeleide seniors met salarissen >€65k–€100k.", "tone": "success"},
                        {"label": "Productieve uren", "value": "~1.600 – 1.720 u/jr", "note": "Jaarloon + werkgeverslasten delen door werkbare uren (excl. verlof/ziekte).", "tone": "neutral"},
                        {"label": "Consistentie-eis", "value": "1 methode / partner", "note": "Binnen één onderneming mag je niet per medewerker mixen tussen forfait en IKS.", "tone": "danger"}
                    ],
                    "callout": "Check altijd eerst in de specifieke regionale verordening of IKS is toegestaan: sommige provincies verplichten €60 forfaitair!"
                }
            },
            {
                "title": "3. Rekenmodel uurtarief: Hoe €33.600 extra cash ontstaat",
                "durationSec": 70,
                "citation": "Rekenvoorbeeld IKS vs. Forfait RVO",
                "spokenText": "Zie het verschil in harde euro's bij een project van drieduizend ontwikkeluren door ervaren AI-engineers met een bruto jaarsalaris van tweeëntachtigduizend euro. Met vijfentwintig procent werkgeverslasten kosten zij honderdduizend vijfhonderd euro per jaar over zestienhonderdvijftig productieve uren, dus ruim tweeënzestig euro direct uurloon. Tel daar de integrale indirecte kostenopslag bij op en je zit rond tweeënnegentig euro per uur. Dat levert zesennegentigduizend zeshonderd euro subsidie op in plaats van drieënzestigduizend — ruim drieëndertigduizend euro winst!",
                "slide": {
                    "type": "case-math",
                    "heading": "Tariefvergelijking op 3.000 R&D-uren (Senior Team)",
                    "subheading": "Waarom vooraf doorrekenen bij RVO-aanvragen loont",
                    "items": [
                        {"label": "Direct uurloon (IKS)", "value": "€62,12 / uur", "note": "(€82.000 + 25% lasten = €102.500) / 1.650 productieve uren.", "tone": "neutral"},
                        {"label": "Integraal tarief (IKS)", "value": "~€92,00 / uur", "note": "Direct uurloon plus RVO-opslag voor indirecte kosten.", "tone": "primary"},
                        {"label": "Subsidie bij €60 forfait", "value": "€63.000", "note": "35% × (3.000 × €60 = €180.000) — laat veel waarde liggen.", "tone": "warning"},
                        {"label": "Subsidie bij IKS", "value": "€96.600", "note": "35% × (3.000 × €92 = €276.000) — €33.600 extra directe cash!", "tone": "success"}
                    ],
                    "callout": "Keerzijde: bij jonge startups waar de oprichters maar €35.000 loon opnemen is juist €60/uur forfaitair veel voordeliger!"
                }
            },
            {
                "title": "4. Derdenkosten slim en veilig begroten",
                "durationSec": 75,
                "citation": "Kaderbesluit Kosten Derden & Marktconformiteit",
                "spokenText": "Dan de kosten van derden — zoals een technische universiteit, TNO, een keuringsinstantie of een gespecialiseerd engineeringbureau. Die kosten zijn honderd procent subsidiabel tegen vijfendertig procent, mits aan drie regels is voldaan. Eén: de derde voert geen taken uit van een partner, maar vult een echt kennis- of testgat. Twee: de prijs is marktconform, bij voorkeur onderbouwd met een offerte. En drie: grote opdrachten besteed je niet uit aan een eigen zusterbedrijf of aandeelhouder tegen commercieel tarief.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Spelregels voor Kosten Derden in MIT R&D",
                    "subheading": "Hoe kennisinstellingen en specialisten wél optimaal meedraaien",
                    "items": [
                        {"label": "Kennisgat vullen", "value": "Complementair", "note": "Onderbouw waarom TNO, TU of specialist nodig is naast eigen team.", "tone": "primary"},
                        {"label": "Marktconformiteit", "value": "Offertes bijvoegen", "note": "Vraag vóór 15 september vrijblijvende offertes op (geen binding vooraf!).", "tone": "success"},
                        {"label": "Geen 'lege huls'", "value": "Eigen R&D dominant", "note": "Partners moeten het merendeel van de kernontwikkeling zelf uitvoeren.", "tone": "warning"},
                        {"label": "Geen gelieerde winst", "value": "Onafhankelijke derden", "note": "Inkoop bij verbonden entiteit mag alleen zonder winstopslag/kostprijs.", "tone": "danger"}
                    ],
                    "callout": "Let op: de derde tekent nooit een opdrachtbevestiging vóórdat de aanvraag is ingediend — offertes blijven vrijblijvend!"
                }
            },
            {
                "title": "5. Apparatuur, prototypes & de drie dodelijke fouten",
                "durationSec": 70,
                "citation": "RVO & Provinciale Controle-ervaringen",
                "spokenText": "Tot slot de fysieke spullen: prototypes en apparatuur. Komt er na twee jaar een verkoopbare machine uit de werkplaats? Dan mag je alleen verbruiksonderdelen en specifieke testcomponenten direct boeken, terwijl duurzame machines slechts via economische afschrijving over de projectmaanden tellen. De drie grootste begrotingsmissers? Honderd procent aankoopwaarde van een machine opvoeren, overhead dubbel tellen bovenop een all-in tarief, en vergeten dat elke partner ná aftrek nog boven vijfentwintigduizend euro subsidie moet blijven.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top 3 Begrotingsfouten bij MIT R&D",
                    "subheading": "Waar financieel-technische toetsers direct in snijden",
                    "items": [
                        {"label": "#1 Machine 100% boeken", "value": "Alleen afschrijving", "note": "Een CNC-machine van €100k die 8 jaar meegaat telt maar pro rata voor 2 jaar.", "tone": "danger"},
                        {"label": "#2 Dubbele overhead", "value": "Bovenop forfait/IKS", "note": "Apart kantoor-, laptop- of kantoorkosten opvoeren boven all-in uurtarief.", "tone": "warning"},
                        {"label": "#3 Partner <€25k na correctie", "value": "Margin-risico", "note": "Als geschrapte kosten een partner onder €71.429 duwen valt hele aanvraag af!", "tone": "danger"}
                    ],
                    "callout": "Bouw bij elke partner een veiligheidsmarge in: begroot minstens €80.000+ zuivere kosten per partner!"
                }
            },
            {
                "title": "6. Stappenplan voor een waterdichte tenderbegroting",
                "durationSec": 75,
                "citation": "Subvention Academy Begrotingsprotocol",
                "spokenText": "Rond de begroting van elk MIT R&D-consortium in vier vaste stappen af. Check eerst welke uurtariefsystematiek het bevoegde loket voorschrijft en kies per partner tussen forfaitair of IKS. Inventariseer daarna alle uren per werkpakket en vraag vrijblijvende offertes aan voor derden zoals TNO. Reken ten derde duurzame apparatuur strak terug naar projectafschrijving. En draai ten slotte de dubbele check: blijft iedere partner tussen vijfentwintigduizend en het maximum, en blijft iedereen onder zeventig procent?",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappenplan naar een Controleproof MIT R&D-Begroting",
                    "subheading": "Eerst structuur, dan tariefoptimalisatie, dan grensbewaking",
                    "items": [
                        {"label": "1. Loket- & Tariefcheck", "value": "Forfait vs. IKS", "note": "Kies per partner het voordeligste toegestane systeem (1 lijn per partner).", "tone": "primary"},
                        {"label": "2. WP-Uren & Offertes", "value": "Vrijblijvend", "note": "Koppel uren aan werkpakketten en voeg offertes voor derden (TNO/lab) bij.", "tone": "success"},
                        {"label": "3. Capex → Afschrijving", "value": "Pro rata looptijd", "note": "Corrigeer duurzame machines naar economische afschrijving + verbruik.", "tone": "warning"},
                        {"label": "4. Drempels & Buffer", "value": "€25k–€175k · ≤70%", "note": "Verifieer Klein/Groot totaal, max 70% aandeel en ruime €25k-veiligheidsmarge.", "tone": "neutral"}
                    ],
                    "callout": "Een strakke Excel-begroting geeft beoordelaars vertrouwen dat het consortium zijn project professioneel begroot en beheerst."
                }
            }
        ],
        "quiz": [
            {
                "question": "Wanneer levert de Integrale Kostensystematiek (IKS) doorgaans aanzienlijk meer MIT R&D-subsidie op dan het forfaitaire standaardtarief van €60/uur?",
                "options": [
                    "Wanneer het team vooral bestaat uit stagiairs en DGA's zonder hoog loon",
                    "Wanneer de inzet bestaat uit ervaren R&D-specialisten met hoge bruto salarissen waardoor direct uurloon + indirecte-kostenopslag ruim boven €60 uitkomt (bijv. €85–€115/uur)",
                    "Alleen als de aanvraag ná 15 september wordt ingediend",
                    "IKS levert altijd exact €60 per uur op"
                ],
                "correct": 1,
                "explanation": "Bij hoogbetaalde ingenieurs en AI-specialisten komt het integrale uurtarief (directe loonkosten gedeeld door ~1.650 productieve uren + vaste indirecte opslag) vaak veel hoger uit dan het forfaitaire €60-tarief.",
                "citation": "RVO Integrale Kostensystematiek (IKS)"
            },
            {
                "question": "Mag één en dezelfde onderneming binnen hetzelfde MIT R&D-project de junior medewerkers tegen €60 forfaitair opvoeren en de senior architect via IKS?",
                "options": [
                    "Ja, je mag per werknemer het gunstigste tarief kiezen",
                    "Nee, binnen één project moet één onderneming consequent één vaste kostenmethodiek hanteren voor haar eigen uren",
                    "Ja, maar alleen bij Grote R&D-projecten",
                    "Alleen met toestemming van een notaris"
                ],
                "correct": 1,
                "explanation": "De gekozen uurtariefsystematiek geldt uniform per deelnemende onderneming voor het gehele project — kersenplukken tussen tariefstelsels binnen één bedrijf is niet toegestaan.",
                "citation": "Kaderbesluit EZK/LNV Subsidiabele Kosten"
            },
            {
                "question": "Een bedrijf koopt een nieuwe testopstelling/machine van €100.000 (economische levensduur 8 jaar) voor een 2-jarig MIT R&D-project met 60% projectgebruik. Welk bedrag is hiervoor subsidiabel?",
                "options": [
                    "€100.000 (de volledige aankoopprijs direct)",
                    "€15.000 (afschrijving: (€100.000 / 8 jaar) × 2 projectjaren × 60% projectinzet)",
                    "€50.000 (altijd standaard de helft)",
                    "€0, omdat afschrijvingen nooit subsidiabel zijn"
                ],
                "correct": 1,
                "explanation": "Voor duurzame bedrijfsmiddelen zijn alleen de afschrijvingskosten gedurende de projectperiode (naar rato van gebruik voor het project) subsidiabel, nooit de gehele aanschafwaarde ineens.",
                "citation": "Kaderbesluit Afschrijving Apparatuur"
            },
            {
                "question": "Waarom vragen RVO en regionale loketten naar offertes en een inhoudelijke onderbouwing bij hoge kosten derden (zoals een ingehuurd bureau of TNO)?",
                "options": [
                    "Om te toetsen of de opdracht al getekend is vóór de tender",
                    "Om marktconformiteit te controleren en te borgen dat uitbesteding een echt kennisgat vult terwijl de mkb-partners zelf de kern-R&D uitvoeren",
                    "Omdat derdenkosten tegen 50% worden gesubsidieerd",
                    "Alleen om de btw te kunnen verrekenen"
                ],
                "correct": 1,
                "explanation": "Derdenkosten zijn bedoeld voor specialistische kennis/faciliteiten die partners zelf niet bezitten, tegen marktconforme voorwaarden (en vrijblijvende offertes vóór indiening).",
                "citation": "RVO MIT R&D Kosten Derden"
            },
            {
                "question": "Welke extra financiële eis stelt RVO expliciet op het aanvraagportaal bij een Groot MIT R&D-project (>€200.000 subsidie) vergeleken met een Klein project?",
                "options": [
                    "Een verplichte bankgarantie van €350.000",
                    "Het meezenden van de uitgebreide verplichte Excel-begroting naast het Model Projectplan",
                    "Dat het hele team gratis werkt zonder uren op te voeren",
                    "Een verplichte lening bij een regionale ontwikkelingsmaatschappij"
                ],
                "correct": 1,
                "explanation": "RVO vereist bij aanvragen voor een Groot R&D-samenwerkingsproject altijd naast het Model Projectplan ook het verplichte uitgebreide Begrotingsformat.",
                "citation": "RVO.nl/mit/rd-samenwerkingsprojecten"
            },
            {
                "question": "Waarom is een hoog forfaitair uurtarief (€60/uur) juist voordelig voor een jonge startup waar de twee oprichters/DGA's zichzelf tijdelijk slechts €35.000 jaarsalaris uitkeren?",
                "options": [
                    "Omdat zij dan geen tijdregistratie hoeven te voeren",
                    "Omdat hun werkelijke IKS-uurloon op basis van €35.000 jaarsalaris ruim onder €60/uur zou liggen, terwijl zij bij het forfaitaire tarief €60 per gewerkt uur mogen rekenen (waar toegestaan)",
                    "Omdat IKS verboden is voor bedrijven jonger dan 5 jaar",
                    "Omdat zij met forfaitair tarief ook winstopslag op materiaal krijgen"
                ],
                "correct": 1,
                "explanation": "Waar een laag DGA-salaris bij IKS slechts een laag uurtarief oplevert, biedt het forfaitaire uurtarief van €60 (bij regelingen die het bieden) voor aantoonbaar gewerkte uren een veel hogere grondslag.",
                "citation": "Regionale & RVO Uurtariefsystematiek"
            }
        ],
        "onePager": [
            {"title": "5 Kostensoorten", "body": "Eigen personeel, indirecte opslag/forfait, kosten derden, verbruiksmaterialen en afschrijving apparatuur."},
            {"title": "Forfaitair (€60/u)", "body": "Eenvoudig all-in tarief (incl. overhead), ook sterk voor DGA's/starters (check per regio of verplicht)."},
            {"title": "IKS (Loon + Opslag)", "body": "Werkelijke loonkosten / ~1.650 productieve uren + vaste opslag; vaak €75–€115/u voor senior R&D."},
            {"title": "1 Systeem per Partner", "body": "Geen mix binnen één bedrijf tussen forfaitair voor junior en IKS voor senior."},
            {"title": "Apparatuur = Afschrijving", "body": "Machines nooit 100% opvoeren; alleen economische afschrijving tijdens projectduur × % projectinzet."},
            {"title": "Derden Onderbouwen", "body": "Vraag vrijblijvende offertes op (niet tekenen vóór indiening!), toon marktconformiteit en kennisgat."},
            {"title": "Exclusief Btw", "body": "Alle kosten ex verrekenbare btw; geen standaardkantoorhuur/laptops bovenop all-in tarief."},
            {"title": "Groot Project Format", "body": "Bij Groot R&D (>€200k subsidie) altijd naast het Model Projectplan ook de verplichte Excel-begroting uploaden."}
        ]
    },
    {
        "id": 112,
        "code": "Module 112",
        "scheme": "MIT R&D",
        "track": "MIT R&D: Begroting, Consortium & Praktijk",
        "level": "Specialist",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Kwaliteitstender (9 jun – 15 sep)",
        "title": "Samenwerkingsovereenkomst (Consortium Agreement): IP, Exploitatie & Aansprakelijkheid",
        "durationSec": 470,
        "durationLabel": "7:50",
        "estManualReadMin": 70,
        "teams": ["IT", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Model Samenwerkingsovereenkomst MIT R&D, DESCA-principes & Nederlands Burgerlijk Wetboek (Boek 3/6)",
        "legalBasis": "RNES § 3.4 (verplichte samenwerkingsovereenkomst); AGVV (EU) 651/2014 art. 25; Art. 3:166 BW (gemeenschap/joint IP) & Art. 101 VWEU (mededinging)",
        "context": {
            "policyWhy": "Zonder getekende Samenwerkingsovereenkomst (Consortium Agreement, CA) is een MIT R&D-aanvraag onvolledig of niet-verleenbaar. Bovendien ontstaan in de praktijk de duurste juridische conflicten tussen mkb-partners niet tijdens het onderzoek, maar zodra het gezamenlijke product commercieel succesvol wordt — of juist als één partner halverwege afhaakt.",
            "clientSignals": [
                "\"We vertrouwen elkaar al jaren, dus we zetten wel snel een half A4'tje op waarin staat dat we alles eerlijk delen\" → LEVENSGEVAARLIJK! Juist zonder concrete afspraken over Background IP, Foreground IP en exit blokkeert één boze partner of curator straks alle verkoop.",
                "\"We spreken simpelweg af dat al het nieuw ontwikkelde IP gezamenlijk 50/50 eigendom wordt!\" → SPECIALISTEN-VALKUIL! Joint ownership zonder duidelijke gebruiks- en licentieregels onder art. 3:166 BW kan betekenen dat geen van beide partijen zelfstandig mag doorontwikkelen of licentiëren zonder instemming van de ander!",
                "\"Partner A schrijft in het contract dat hij een vaste winstmarge krijgt en alle IP voor €1 overneemt na afloop\" → DODELIJK VOOR DE SUBSIDIE! Dan is er geen 'daadwerkelijke samenwerking' onder AGVV meer en vervalt de gehele MIT-subsidie!",
                "\"Wat als Partner B failliet gaat of niet reageert op RVO-vragen en wij daardoor het hele voorschot moeten terugbetalen?\" → Leg in de CA expliciet de persoonlijke vrijwaring vast: de partner die tekortschiet draagt intern 100% van de daaruit voortvloeiende subsidiekorting of terugvordering!",
                "\"Mogen we in de overeenkomst vastleggen voor welke minimumprijs Partner B onze machine mag verkopen?\" → VERBODEN! Verticale/horizontale prijsafspraken en harde klant-/gebiedsverdelingen schenden het Europese en Nederlandse mededingingsrecht (art. 101 VWEU / Mw).",
                "\"Moet de CA eigenlijk al vóór 15 september door alle directeuren ondertekend meegestuurd worden?\" → Check het specifieke loket! Bij de meeste MIT-loketten is een volledig ondertekende CA een verplichte bijlage bij de aanvraag (of een directe voorwaarde voor rangschikking)."
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Domeinsplitsing Foreground IP (IT + Machinebouw)",
                    "title": "Voorkomen van 50/50-patstelling tussen software-MKB en machinebouwer",
                    "sector": "IT + Industrie (2 partners)",
                    "investment": "€480.000 project waarin Partner A nieuwe sorteerhardware bouwt en Partner B het AI-vision algoritme ontwikkelt",
                    "calculation": "I.p.v. onwerkbaar 50/50 joint ownership wordt afgesproken: (1) Background IP blijft 100% eigen (met royalty-vrije projectlicentie); (2) Foreground IP volgt de schepper (hardware bij A, AI-algoritme bij B); (3) Beide verlenen elkaar een marktconforme commerciële cross-licentie uitsluitend voor integratie in elkaars marktdomein.",
                    "outcome": "Heldere exploitatie zonder mededingingsbezwaar, 100% AGVV-conform en een topscore op criterium Samenwerking."
                },
                {
                    "label": "Casus B — Subsidie-terugvorderingsvrijwaring bij uitval van Partner B",
                    "title": "Bescherming van de penvoerder tegen administratieve fouten van een medepartner",
                    "sector": "Agritech (3 partners)",
                    "investment": "€750.000 Groot R&D-project (€262.500 subsidie, waarvan €236.250 voorschot ontvangen via penvoerder A)",
                    "calculation": "Partner C houdt zijn urenadministratie niet bij waardoor RVO bij vaststelling €31.500 subsidie op het aandeel van Partner C terugvordert bij de penvoerder. Dankzij de vrijwarings- en verrekenclausule in de CA kan penvoerder A dat bedrag direct verhalen op Partner C (en desnoods verrekenen met nog openstaande doorbetalingen).",
                    "outcome": "Goede partners hoeven niet te bloeden voor de administratieve nalatigheid van één mede-consortiumlid."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Blind kiezen voor '50/50 gezamenlijk eigendom' (Joint IP) zonder exploitatieregels",
                    "risk": "Onder Nederlands goederenrecht (gemeenschap) kunnen twee mede-eigenaren van een octrooi of softwarecode elkaar juridisch blokkeren bij commerciële exploitatie, licenties aan derden of verkoop van de BV.",
                    "recovery": "Kies bij voorkeur voor 'IP volgt creator' (gescheiden Foreground IP op hardware vs. software) met wederzijdse gebruiks-/licentierechten voor het eigen marktsegment, of leg bij onsplitsbaar Joint IP expliciet zelfstandige exploitatie- en royalty-afspraken vast."
                },
                {
                    "rank": "#2",
                    "title": "Vergeten van een faillissements- en exitclausule (en vervangingsplicht)",
                    "risk": "Als één partner in een 2-partnerconsortium afhaakt of failliet gaat en het project stopt zonder toegang tot de ontwikkelde code/CAD-tekeningen in de boedel, verliest de overblijvende partner zowel het product als zijn subsidie.",
                    "recovery": "Neem in de CA op dat bij verzuim, uittreding of faillissement de blijvende partner directe toegangsrechten behoudt om het project met een vervangende onafhankelijke mkb-partner af te maken."
                },
                {
                    "rank": "#3",
                    "title": "Verboden mededingingsbeperkende clausules of schijnsamenwerking opnemen",
                    "risk": "Vaste verkoopprijzen, verboden klantenverdeling of een eenzijdige bepaling dat partner B al zijn IP zonder vergoeding overdraagt aan A zijn nietig (art. 101 VWEU) of schaden de AGVV-samenwerkingstoets.",
                    "recovery": "Houd commerciële afspraken binnen het mededingingsrecht (focus op functionele licentie-scopes per toepassing) en borg voor iedere partner reële economische waarde uit de samenwerking."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. IP-inventarisatie vóór de start", "detail": "Leg in Bijlage 1 van de CA nauwkeurig vast welk bestaand Background IP (code, patenten, tekeningen) elke partner inbrengt."},
                {"step": "2. Foreground & Licenties kiezen", "detail": "Kies het juiste IP-model (Creator-owns + cross-licenties of gereguleerd Joint IP) en stem de commerciële exploitatierechten af."},
                {"step": "3. Governance, Penvoerder & Vrijwaring", "detail": "Regel besluitvorming, geheimhouding (NDA), doorbetaling binnen 10 werkdagen door penvoerder en interne vrijwaring voor subsidiekortingen."},
                {"step": "4. Exit- & Tijdige Tekening (aug)", "detail": "Bouw een regeling voor partneruitval/faillissement in en laat alle KvK-bevoegde bestuurders uiterlijk begin september tekenen."}
            ],
            "nlBestPractice": "Stel de Consortium Agreement altijd al in juli op, niet op 14 september om middernacht! In de praktijk duurt de onderhandeling tussen twee mkb-directeuren over Background IP, aansprakelijkheid en wat er gebeurt als één van beiden wil verkopen vaak drie tot vijf weken.",
            "stackingLinks": [
                {"label": "Hoe de rol van penvoerder aansluit op loketkeuze en voorschotbetaling", "relation": "Combineren", "targetModuleId": 110},
                {"label": "Wat te doen als een partner tijdens de 2-jaars looptijd echt wegvalt", "relation": "Vervolgstap", "targetModuleId": 115},
                {"label": "Zie hoe IP en samenwerking uitpakken in echte praktijkcases (IT, Agri, Medtech)", "relation": "Vervolgstap", "targetModuleId": 116}
            ]
        },
        "scenes": [
            {
                "title": "1. Waarom de Consortium Agreement de ruggengraat is van MIT R&D",
                "durationSec": 75,
                "citation": "RVO & Provinciale Vereisten Samenwerkingsovereenkomst 2026",
                "spokenText": "Voor de aanvraag in september heb je naast het projectplan en de begroting één juridisch kernstuk nodig: de ondertekende Samenwerkingsovereenkomst, in vaktaal de Consortium Agreement. Zolang het onderzoek nog bezig is lijkt alles koek en ei, maar zodra het product geld gaat opbrengen — óf als één partij verzuimt zijn uren bij te houden — bepaalt dit contract wie wint en wie betaalt. Een goede CA beschermt het intellectueel eigendom, voorkomt kartelboetes en vangt bestuurlijke risico's op.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "De 4 Pijlers van een Sterke Consortium Agreement",
                    "subheading": "Verplicht contractueel fundament tussen de mkb-consortiumpartners",
                    "items": [
                        {"label": "1. IP-Regime", "value": "Background vs. Foreground", "note": "Heldere scheiding tussen bestaande kennis en nieuwe R&D-resultaten.", "tone": "primary"},
                        {"label": "2. Exploitatie & Licenties", "value": "Markttoegang", "note": "Wie mag verkopen, tegen welke licentievoorwaarden en binnen welke sector?", "tone": "success"},
                        {"label": "3. Geld & Vrijwaring", "value": "Penvoerder & Risico", "note": "Doorbetaling voorschot én verhaalrecht bij fouten van één partner.", "tone": "warning"},
                        {"label": "4. Governance & Exit", "value": "Uitval & Faillissement", "note": "Besluitvorming, geschillen en continuïteit als een partner wegvalt.", "tone": "neutral"}
                    ],
                    "callout": "Start het contractproces uiterlijk in juli — juridische afstemming over IP duurt bijna altijd langer dan het schrijven van het plan!"
                }
            },
            {
                "title": "2. Background IP vs. Foreground IP scherp afbakenen",
                "durationSec": 80,
                "citation": "DESCA / RVO IP-Richtlijnen & Praktijk",
                "spokenText": "Het allerbelangrijkste begrippenpaar in de samenwerkingsovereenkomst is Background IP versus Foreground IP. Background IP is alles wat je vóór de start al bezat — je bestaande machineontwerp, klantdatasets of softwarebibliotheken. Dat blijft honderd procent eigendom van de inbrenger, en de partner krijgt alleen een beperkte, royalty-vrije licentie om er tijdens het MIT-project op voort te bouwen. Foreground IP zijn de splinternieuwe uitvindingen uit het project. Leg per werkpakket vast wie welk deel ontwikkelt en bezit!",
                "slide": {
                    "type": "rules-list",
                    "heading": "Background IP vs. Foreground IP in de Praktijk",
                    "subheading": "Voorkom 'besmetting' van je bestaande kroonjuwelen",
                    "items": [
                        {"label": "Background IP (Bestaand)", "value": "Blijft 100% eigen", "note": "Leg expliciet vast in Bijlage A; beperkt projectgebruiksrecht voor partner.", "tone": "primary"},
                        {"label": "Foreground: Creator-owns", "value": "Meestal beste optie", "note": "Partner A bezit nieuwe hardware, Partner B nieuwe AI-code + cross-licentie.", "tone": "success"},
                        {"label": "Foreground: Joint IP (50/50)", "value": "Pas op! Knelpunt", "note": "Zonder gebruiksclausule blokkeert art. 3:166 BW eenzijdige exploitatie!", "tone": "danger"}
                    ],
                    "callout": "Tip: noteer in Bijlage A exact welke codebases, octrooien en recepturen als Background zijn uitgesloten van gezamenlijke eigendom."
                }
            },
            {
                "title": "3. Commerciële exploitatie zónder het mededingingsrecht te breken",
                "durationSec": 75,
                "citation": "AGVV art. 25 & Mededingingsrecht (art. 101 VWEU)",
                "spokenText": "Wanneer beide partners hun nieuwe product straks op de markt zetten, liggen twee juridische mijnenvelden op de loer. Ten eerste het staatssteunrecht: als de grote partner alle nieuw ontstane rechten voor één euro mag claimen, is het geen daadwerkelijke samenwerking meer en vervalt de vijfendertig procent subsidie. Ten tweede het mededingingsrecht: je mag géén minimumverkoopprijzen of harde geografische klantenverdeling opleggen. Wat wél mag: marktconforme cross-licenties per technisch toepassingsdomein — bijvoorbeeld Partner A in verpakkingsmachines en Partner B in zorgsystemen.",
                "slide": {
                    "type": "signals",
                    "heading": "Exploitatie-afspraken: Wat mag wel en wat is verboden?",
                    "subheading": "Zowel AGVV-staatssteunregels als mededingingsregels respecteren",
                    "items": [
                        {"label": "Vaste verkoopprijs", "value": "Verboden (Kartel)", "note": "Prijsafspraken tussen ondernemingen zijn nietig onder art. 101 VWEU.", "tone": "danger"},
                        {"label": "Eenzijdige IP-roof voor €1", "value": "Breekt AGVV-steun", "note": "Geen evenwichtig gedeeld risico/resultaat meer → subsidie in gevaar.", "tone": "danger"},
                        {"label": "Cross-licentie / Field-of-use", "value": "Marktconform & slim", "note": "Beide partners behouden volwaardig commercieel perspectief in eigen domein.", "tone": "success"}
                    ],
                    "callout": "Goede richtlijn: elk bedrijf moet zelfstandig kunnen verdienen aan het MIT-resultaat zónder de ander onredelijk te blokkeren."
                }
            },
            {
                "title": "4. Aansprakelijkheid, vrijwaring & de penvoerder-clausule",
                "durationSec": 75,
                "citation": "Boek 6 BW & RVO Voorschot-terugvordering",
                "spokenText": "Wat gebeurt er als het project mislukt of als de overheid een deel van de subsidie terugvordert? In principe hebben partners richting elkaar een inspanningsverplichting: als een algoritme technisch toch niet blijkt te werken, is Partner B niet schadeplichtig richting Partner A. Maar anders ligt dat bij administratieve fouten! Als Partner B urenstaten kwijtraakt waardoor de provincie twintigduizend euro voorschot terughaalt bij de penvoerder, moet in de overeenkomst staan dat Partner B die schade en rente persoonlijk aan de penvoerder vergoedt.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Aansprakelijkheid & Subsidievrijwaring Contractueel Borgen",
                    "subheading": "Scheid technisch ontwikkelrisico van verwijtbare subsidiefouten",
                    "items": [
                        {"label": "Technisch R&D-risico", "value": "Inspanningsplicht", "note": "Geen garantie op commercieel succes; onderlinge gevolgschade uitsluiten.", "tone": "neutral"},
                        {"label": "Algemene aansprakelijkheid", "value": "Gecapt (bijv. eigen aandeel)", "note": "Beperk schadeclaims tussen partners tot maximaal eigen projectbegroting.", "tone": "primary"},
                        {"label": "Subsidie-terugvordering", "value": "100% Verhaalrecht", "note": "De veroorzakende partner vrijwaart de penvoerder/partners bij uren- of OiM-fouten.", "tone": "danger"},
                        {"label": "Doorbetaling voorschot", "value": "≤ 10 werkdagen", "note": "Penvoerder stort ontvangen subsidietermijnen onverwijld door naar partners.", "tone": "success"}
                    ],
                    "callout": "Zonder expliciete subsidievrijwaring draait een penvoerder vaak als aanspreekpunt als eerste op voor de incasso van een slordige partner."
                }
            },
            {
                "title": "5. Geheimhouding (NDA) & de cruciale Exit-/Faillissementsclausule",
                "durationSec": 75,
                "citation": "Faillissementswet & Continuïteitsclausules R&D",
                "spokenText": "Vergeet tot slot de geheimhouding en het rampscenario niet. Spreek vijf jaar geheimhouding af over gedeelde broncodes en klantdata, met ruimte voor verplichte rapportage aan RVO of de provincie. En schrijf een heldere exit- en faillissementsclausule: mocht één van de partners tijdens de twee jaar projectduur failliet gaan of afhaken, dan behoudt de overblijvende partner een niet-exclusief gebruiksrecht op het reeds ontwikkelde werk om het project met een vervangende onafhankelijke mkb-partner alsnog veilig te kunnen voltooien.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top 3 Contractfouten die bij Groei of Exit Pijn Doen",
                    "subheading": "Wat een advocaat of specialist altijd meteen checkt in een concept-CA",
                    "items": [
                        {"label": "#1 Onbeperkt Joint IP", "value": "Veto-patstelling", "note": "Elke partner kan verkoop of licentie aan derden blokkeren zonder slotformule.", "tone": "danger"},
                        {"label": "#2 Geen Exit-toegang", "value": "Code in boedel", "note": "Bij faillissement partner raakt project geblokkeerd en vervalt subsidie.", "tone": "danger"},
                        {"label": "#3 Te laat getekend", "value": "Na 15 september", "note": "Ontbrekende handtekening op de CA maakt de aanvraag onvolledig!", "tone": "warning"}
                    ],
                    "callout": "Tip: laat alle KvK-bevoegde bestuurders digitaal (of nat) tekenen uiterlijk één week vóór de sluiting op 15 september."
                }
            },
            {
                "title": "6. Specialistische checkworkflow voor de Consortium Agreement",
                "durationSec": 70,
                "citation": "Subvention Academy Juridische Checklist MIT",
                "spokenText": "Tot slot de praktische route voor een waterdicht contract. Stap één: start in juli met een RVO- of DESCA-gebaseerd template en laat elke partner eerst zijn Background IP inventariseren. Stap twee: kies waar mogelijk voor gescheiden Foreground IP met heldere cross-licenties. Stap drie: bouw de vrijwaringsclausule voor de penvoerder, vijf jaar geheimhouding en de faillissementsexit in. En stap vier: check het KvK-uittreksel van álle partners vóór ondertekening zodat de juiste bestuurders tekenen.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Staps Juridische Aanpak Consortium Agreement",
                    "subheading": "Van template in juli tot rechtsgeldig getekende bijlage in september",
                    "items": [
                        {"label": "1. Background IP-lijst (Jul)", "value": "Bijlage A vullen", "note": "Inventariseer bestaande software, patenten en data die eigendom blijven.", "tone": "primary"},
                        {"label": "2. Foreground & Licenties", "value": "Geen 50/50-valkuil", "note": "Wijs eigendom per creator toe + marktconforme field-of-use licenties.", "tone": "success"},
                        {"label": "3. Vrijwaring & Exit (Aug)", "value": "Risicodekking", "note": "Regel voorschotdoorstorting, terugvorderingsverhaal en vervangingsrecht.", "tone": "warning"},
                        {"label": "4. KvK-Sign Check (≤10 Sep)", "value": "Rechtsgeldig", "note": "Controleer gezamenlijke vs. zelfstandige tekenbevoegdheid van elke partner.", "tone": "neutral"}
                    ],
                    "callout": "Goede afspraken vooraf zorgen dat beide mkb'ers ook bij commercieel succes partners blijven in plaats van tegenstanders."
                }
            }
        ],
        "quiz": [
            {
                "question": "Wat is het grootste juridische nadeel van klakkeloos kiezen voor '50/50 gezamenlijk eigendom' (Joint IP) op alle nieuwe projectresultaten zonder aanvullende afspraken?",
                "options": [
                    "Dat het eigendom automatisch naar RVO gaat",
                    "Dat onder Nederlands goederenrecht (gemeenschap) mede-eigenaren elkaar kunnen blokkeren bij zelfstandige commerciële exploitatie, licentieverlening of bedrijfsoverdracht",
                    "Dat 50/50 eigendom verboden is voor mkb-ondernemingen",
                    "Dat de subsidie dan wordt gehalveerd naar 17,5%"
                ],
                "correct": 1,
                "explanation": "Bij onverdeelde mede-eigendom (art. 3:166 BW) is voor veel beschikkingshandelingen of derdenlicenties instemming van de mede-eigenaar vereist; gescheiden Foreground IP met gerichte cross-licenties voorkomt patstellingen.",
                "citation": "Boek 3 BW (art. 3:166) & IP-praktijk MIT R&D"
            },
            {
                "question": "Hoe verhoudt 'Background IP' zich juridisch tot 'Foreground IP' in een gezonde MIT R&D-samenwerkingsovereenkomst?",
                "options": [
                    "Alle Background IP wordt automatisch eigendom van de penvoerder",
                    "Background IP blijft 100% eigendom van de inbrengende partij (met beperkt gebruiksrecht voor projectuitvoering); Foreground IP omvat de nieuw ontwikkelde resultaten uit het project",
                    "Zowel Background als Foreground IP wordt altijd open-source gepubliceerd",
                    "Background IP mag niet gebruikt worden tijdens het R&D-project"
                ],
                "correct": 1,
                "explanation": "Partners behouden volledig eigendom over hun meegebrachte Background IP en verlenen elkaar slechts toegang voor het uitvoeren van de gezamenlijke R&D (en zo nodig om eigen Foreground te exploiteren).",
                "citation": "RVO & DESCA Consortium Agreement"
            },
            {
                "question": "Welke bepaling in een samenwerkingsovereenkomst zou zowel het mededingingsrecht schenden als de MIT-subsidie in gevaar kunnen brengen?",
                "options": [
                    "Een geheimhoudingstermijn van 5 jaar na projecteinde",
                    "Vaste minimumverkoopprijzen of klantverdeling afspreken, of één partner dwingen alle nieuw ontwikkelde IP zonder marktconforme vergoeding af te staan",
                    "Afspreken dat de penvoerder voorschotten binnen 10 werkdagen doorbetaalt",
                    "Het vastleggen van maandelijkse voortgangsoverleggen"
                ],
                "correct": 1,
                "explanation": "Prijsafspraken en harde marktverdeling schenden art. 101 VWEU, en een eenzijdige IP-overdracht zonder daadwerkelijke risicodeling en waardecreatie tast de vereiste AGVV-samenwerking aan.",
                "citation": "Art. 101 VWEU & AGVV art. 25"
            },
            {
                "question": "Waarom is een specifieke vrijwaringsclausule voor subsidiekortingen in de Consortium Agreement onmisbaar voor de penvoerder?",
                "options": [
                    "Omdat de penvoerder persoonlijk garantie moet geven aan RVO voor een werkend product",
                    "Omdat RVO/provincies voorschotten uitbetalen aan (en terugvorderen via) de penvoerder; bij uren- of OiM-verzuim van Partner B moet de penvoerder intern 100% kunnen verhalen op Partner B",
                    "Omdat de penvoerder anders geen WBSO meer mag aanvragen",
                    "Omdat het anders geen groot project mag zijn"
                ],
                "correct": 1,
                "explanation": "Met een interne vrijwaring blijft de schade van een subsidiekorting door verwijtbaar handelen of gebrekkige administratie van één partner ook intern voor rekening van die partner.",
                "citation": "Aansprakelijkheid & Penvoerdersmandaat MIT"
            },
            {
                "question": "Wat behoort een goede Exit- en Faillissementsclausule in een MIT R&D-consortiumcontract te regelen?",
                "options": [
                    "Dat het hele consortium bij ziekte van één medewerker automatisch ontbonden wordt",
                    "Dat bij uitval of faillissement van een partner de overblijvende partner toegangsrechten behoudt tot de projectresultaten om met een vervangende onafhankelijke mkb-partner het project af te ronden",
                    "Dat de failliete partner 200% boete betaalt aan de provincie",
                    "Dat de samenwerkingsovereenkomst na een faillissement geheim blijft voor RVO"
                ],
                "correct": 1,
                "explanation": "Zonder toegangs- en continuïteitsrechten bij uitval/faillissement raakt de overblijvende partner vast in het project en voldoet het consortium bovendien niet langer aan de ≥2-mkb'ers eis.",
                "citation": "Continuïteitsclausules Consortium Agreement"
            },
            {
                "question": "Wanneer moet je idealiter beginnen met het opstellen en uitonderhandelen van de Consortium Agreement voor de september-tender?",
                "options": [
                    "Pas nadat de verleningsbeschikking in december is ontvangen",
                    "Al in juli, omdat IP- en exploitatieonderhandelingen tussen mkb-directeuren vaak 3–5 weken duren en de getekende CA vóór indiening (15 sep) gereed moet zijn",
                    "Op 14 september om 20:00 uur via een standaard Whatsapp-akkoord",
                    "Pas tijdens de eindvaststelling twee jaar later"
                ],
                "correct": 1,
                "explanation": "Bij de meeste MIT-loketten is een rechtsgeldig ondertekende CA een verplichte indieningsbijlage. Vroeg in juli beginnen voorkomt stress en halfbakken 50/50-clausules.",
                "citation": "Subvention Academy Tender-aanpak"
            }
        ],
        "onePager": [
            {"title": "Verplicht Bij Indiening", "body": "Zorg dat de Consortium Agreement rechtsgeldig door alle KvK-bevoegde partners getekend is vóór 15 september."},
            {"title": "Background IP", "body": "Bestaande code, patenten en data blijven 100% van de inbrenger (apart opnemen in Bijlage A)."},
            {"title": "Foreground IP", "body": "Liefst 'IP volgt creator' + gerichte cross-licenties; vermijd ongeregeld 50/50 Joint IP (art. 3:166 BW)."},
            {"title": "Mededinging & AGVV", "body": "Geen prijsafspraken of eenzijdige IP-roof voor €1; beide partners moeten volwaardig kunnen exploiteren."},
            {"title": "Penvoerder & Cashflow", "body": "Verplicht de penvoerder ontvangen voorschotten binnen bijv. 10 werkdagen door te storten naar de partners."},
            {"title": "Subsidievrijwaring", "body": "Partner die door slordige uren of fraude een korting veroorzaakt vergoedt dat intern 100% aan het consortium."},
            {"title": "Geheimhouding (NDA)", "body": "Meestal 5 jaar geheimhouding op vertrouwelijke data/code met uitzondering voor RVO-/provincietoezicht."},
            {"title": "Exit & Faillissement", "body": "Borg toegangsrechten op resultaten zodat het project bij uitval door kan met een vervangend mkb-partner."}
        ]
    },
    {
        "id": 113,
        "code": "Module 113",
        "scheme": "MIT R&D",
        "track": "MIT R&D: Begroting, Consortium & Praktijk",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Kwaliteitstender (9 jun – 15 sep)",
        "title": "Stapelen van MIT R&D met WBSO (Binnen AGVV-Plafond): Rekenmodel",
        "durationSec": 465,
        "durationLabel": "7:45",
        "estManualReadMin": 65,
        "teams": ["IT", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Samenloop MIT & WBSO 2026, AGVV (EU) nr. 651/2014 art. 25 lid 5 & lid 6 & Handleiding WBSO 2026",
        "legalBasis": "AGVV (EU) nr. 651/2014 art. 25 lid 5 & 6 (basisintensiteit + mkb- + samenwerkingsopslag); Kaderbesluit EZK/LNV samenloopregels & WVA (WBSO)",
        "context": {
            "policyWhy": "WBSO (fiscale loonkostenkorting van 36%/50%/16%) en MIT R&D (35% cash-subsidie) zijn Nederlands krachtigste combinatie voor innovatief mkb. Tegelijkertijd gelden in het Europese staatssteunkader (AGVV art. 25) en de Nederlandse samenloopregels maximale steunintensiteiten (50% tot 80%). Wie blind 35% MIT plus 36%/50% WBSO op dezelfde uren boekt zonder rekenmodel riskeert bij vaststelling korting of terugvordering.",
            "clientSignals": [
                "\"Wij krijgen 35% MIT R&D én 50% starters-WBSO, dus we krijgen 85% van onze eigen loonkosten vergoed!\" → PAS OP! Bij experimentele ontwikkeling geldt voor Klein MKB een maximum van 60% (Middelgroot MKB: 50%) — 85% kan alleen als een kostendeel onder Industrieel Onderzoek (max. 80%) valt of wordt anders bij vaststelling gekort!",
                "\"Hoe hoog zijn de AGVV-plafonds voor MIT R&D-consortia eigenlijk precies?\" → Experimentele ontwikkeling: 60% voor Klein MKB (<50 fte) en 50% voor Middelgroot MKB (50–249 fte). Industrieel onderzoek: 80% (Klein) en 75% (Middelgroot).",
                "\"Ons bedrijf zit met de eigen S&O-loonsom al ver boven de eerste WBSO-schijf (€391.020 -> slechts 16% WBSO in de tweede schijf). Hoe pakt dat uit met 35% MIT?\" → SUPER GUNSTIG! 16% WBSO + 35% MIT = 51%, wat bij Klein MKB (max. 60%) volledig binnen het plafond past!",
                "\"Tellen materialen, apparatuur-afschrijving en derdenkosten in het MIT-project eigenlijk mee in de noemer van het projectplafond?\" → JA! Op derdenkosten (bijv. TNO) en materialen zit géén WBSO, waardoor het gewogen steunpercentage over het hele project lager uitvalt (of per werkpakket wordt getoetst!).",
                "\"Mogen we WBSO achteraf of in het tweede jaar nog aanpassen als we zien dat we over de 60% heen schieten?\" → WBSO kun je niet met terugwerkende kracht verhogen, wél verantwoorde correcties/afstemming in realisatie-uren doen — maar je stuurt de uren- en materiaaltoerekening bij voorkeur vóór de tender al slim!",
                "\"Geldt het samenloopmaximum per individuele partner of voor het hele consortium als één gemiddelde?\" → Altijd per individuele onderneming én per projectcategorie (Industrieel onderzoek vs. Experimentele ontwikkeling)!"
            ],
            "practiceCases": [
                {
                    "label": "Casus A — Klein MKB in Experimentele Ontwikkeling (60%-plafond)",
                    "title": "Slim balanceren tussen eigen uren (35% + WBSO) en derden/materialen (35%)",
                    "sector": "IT / Industrie (22 fte — Klein MKB)",
                    "investment": "Partner A heeft €300.000 MIT-kosten: €180.000 eigen S&O-personeel (IKS) + €120.000 derden & prototype-onderdelen; WBSO-effect op die loonkosten ≈ 36% × €135.000 S&O-grondslag = €48.600",
                    "calculation": "MIT R&D (35% × €300.000) = €105.000. Totale steun (MIT + WBSO) = €105.000 + €48.600 = €153.600 over €300.000 totale kosten = 51,2% totale steunintensiteit (≤60% AGVV-plafond voor Klein MKB!). NB: toets ook per kostenbasis volgens regionale RVO-instructie!",
                    "outcome": "€153.600 gecombineerd financieel voordeel (51,2%) zonder een euro te verliezen aan AGVV-aftopping."
                },
                {
                    "label": "Casus B — Middelgroot MKB met starters- of 1e-schijf WBSO (50%-plafond knip)",
                    "title": "Voorkomen van aftopping bij een middelgrote machinebouwer (85 fte)",
                    "sector": "Industrie (85 fte — Middelgroot MKB)",
                    "investment": "Partner B (85 fte) begroot €250.000: €230.000 eigen S&O-uren + €20.000 materiaal in uitsluitend Experimentele Ontwikkeling (AGVV max = 50% = €125.000)",
                    "calculation": "MIT R&D = 35% × €250.000 = €87.500. WBSO op eigen uren (36% over ~€175k grondslag) = €63.000. Som = €150.500 (60,2% > 50% plafond!). Zonder ingreep wordt €25.500 gekort! Oplossing: (1) splits vroege onderzoeks-WP als onderbouwd Industrieel Onderzoek (max. 75%!), of (2) laat Partner B meer materialen/TNO dragen (geen WBSO) en wijs extra eigen S&O-uren toe aan Klein-MKB partner A (60%-plafond!).",
                    "outcome": "Strategische allocatie tussen partners en categorieën bespaart direct €25.500 aan subsidie voor het consortium."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Het verschil tussen 50% (Middelgroot MKB) en 60% (Klein MKB) over het hoofd zien",
                    "risk": "Een bedrijf van 60 fte denkt net als kleine mkb'ers tot 60% te mogen stapelen, maar voor Middelgroot MKB (50–249 fte) geldt bij Experimentele Ontwikkeling met samenwerking slechts 25% + 10% + 15% = 50% max!",
                    "recovery": "Bereken per partner apart het exacte AGVV-plafond op basis van diens MKB-categorie (Klein vs. Middelgroot) en de R&D-fase (Industrieel vs. Experimenteel)."
                },
                {
                    "rank": "#2",
                    "title": "Niet onderkennen welk deel van het project 'Industrieel onderzoek' vs. 'Experimentele ontwikkeling' is",
                    "risk": "Als een project als 100% Experimentele ontwikkeling (50%/60%) wordt ingediend terwijl werkpakket 1 feitelijk funderend Industrieel onderzoek (75%/80%) is, gooi je onnodig 20–25 procentpunt staatssteunruimte weg.",
                    "recovery": "Splits in zowel de RVO-staatssteunanalyse als de werkpakketten scherp tussen WP1/WP2 Industrieel onderzoek (TRL 4–5, kennisverwerving) en WP3/WP4 Experimentele ontwikkeling (TRL 5–7, prototypebouw)."
                },
                {
                    "rank": "#3",
                    "title": "Vergeten de WBSO-verklaring en MIT-kostenbasis op dezelfde periodes/uren te melden bij vaststelling",
                    "risk": "Bij controle blijkt vaak dat een bedrijf de WBSO-realisatie én de MIT-uren zonder onderlinge afstemming heeft opgegeven, wat leidt tot onverwachte verrekening bij eindvaststelling.",
                    "recovery": "Maak al tijdens de tenderfase één geïntegreerd Excel-'Stapelingsmodel' (MIT + WBSO + eventuele derden/materialen) per jaar en per partner."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Partner-MKB & WBSO-schijf checken", "detail": "Stel per partner vast: Klein (<50 fte) of Middelgroot (50–249 fte), én of zij in de 36%, 50% (starter) of 16% (2e) WBSO-schijf zitten."},
                {"step": "2. Werkpakketten AGVV-classificeren", "detail": "Beoordeel per werkpakket of sprake is van Industrieel onderzoek (max. 75%–80%) of Experimentele ontwikkeling (max. 50%–60%)."},
                {"step": "3. Stapelingsmatrix doorrekenen", "detail": "Reken MIT (35%) + WBSO-voordeel per partner door en check tegen het exacte AGVV-plafond (inclusief materialen en derdenkosten)."},
                {"step": "4. Hefbomen benutten bij overschrijding", "detail": "Schuif bij >plafond (waar reëel) materialen/derden naar de Middelgrote partner en S&O-uren naar de Klein-MKB of 2e-schijf partner."}
            ],
            "nlBestPractice": "De allerslimste stapelingshefboom binnen een MIT R&D-consortium met één klein (<50 fte) en één middelgroot (50–249 fte) bedrijf: laat het middelgrote bedrijf (50%-plafond) relatief meer testapparatuur, materialen en externe TNO-facturen dragen (35% MIT, 0% WBSO) en laat het kleine bedrijf (60%-plafond) de eigen S&O-uren uitvoeren (35% MIT + ~25% effectief WBSO)!",
            "stackingLinks": [
                {"label": "Alles over de algemene WBSO + MIT stapelingsregels in Module 65", "relation": "Combineren", "targetModuleId": 65},
                {"label": "Waarom de Klein vs. Middelgroot MKB-toets uit Module 108 dit plafond bepaalt", "relation": "Combineren", "targetModuleId": 108},
                {"label": "De onderliggende MIT R&D-begroting (forfait vs. IKS & derden) opstellen", "relation": "Combineren", "targetModuleId": 111}
            ]
        },
        "scenes": [
            {
                "title": "1. Waarom MIT R&D + WBSO Nederlands gouden duo is — met één grens",
                "durationSec": 75,
                "citation": "RVO Samenloop MIT & WBSO & AGVV art. 25",
                "spokenText": "Een van de mooiste voordelen voor Nederlandse innovatieve mkb-ers is dat je de vijfendertig procent cash-subsidie uit MIT R&D mag combineren met de fiscale S&O-afdrachtvermindering uit de WBSO. Maar er zit een belangrijk Europees plafond op: de maximale steunintensiteit uit artikel vijfentwintig van de Algemene Groepsvrijstellingsverordening, kortweg AGVV! Hoewel WBSO strikt genomen generiek fiscaal beleid is, toetst Nederland bij samenloop met MIT of het totale steunvoordeel niet boven dat AGVV-plafond uitschiet.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "AGVV-Plafonds voor Samenwerkingsprojecten (art. 25 lid 5 & 6)",
                    "subheading": "Inclusief +15% samenwerkingsopslag tussen onafhankelijke mkb'ers!",
                    "items": [
                        {"label": "Experimenteel · Middelgroot", "value": "Max. 50%", "note": "25% basis + 10% middelgroot MKB + 15% samenwerking = 50%.", "tone": "danger"},
                        {"label": "Experimenteel · Klein MKB", "value": "Max. 60%", "note": "25% basis + 20% klein MKB + 15% samenwerking = 60%.", "tone": "warning"},
                        {"label": "Industrieel · Middelgroot", "value": "Max. 75%", "note": "50% basis + 10% middelgroot MKB + 15% samenwerking = 75%.", "tone": "primary"},
                        {"label": "Industrieel · Klein MKB", "value": "Max. 80%", "note": "50% basis + 20% klein MKB + 15% samenwerking (afgetopt op 80% max!).", "tone": "success"}
                    ],
                    "callout": "Let op: de +15% samenwerkingstoeslag geldt dankzij de onafhankelijke samenwerking in MIT R&D — mits daadwerkelijke samenwerking!"
                }
            },
            {
                "title": "2. De rekensom: Hoe werkt MIT (35%) + WBSO (36%/50%/16%)?",
                "durationSec": 80,
                "citation": "Handleiding WBSO 2026 & Kaderbesluit Samenloop",
                "spokenText": "Laten we het stapelingsrekenmodel concreet doorrekenen voor een eigen R&D-uur. Stel dat één uur in de MIT-begroting via IKS op negentig euro staat (vijfendertig procent subsidie is eenendertig euro vijftig), terwijl het directe uurloon vijftig euro is. In de WBSO tel je dat directe S&O-uurloon plus tien euro kostenforfait tot zestig euro grondslag, maal zesendertig procent is eenentwintig euro zestig WBSO-voordeel. Samen ontvang je dus drieënvijftig euro tien op die negentig euro — dat is negenenvijftig procent!",
                "slide": {
                    "type": "case-math",
                    "heading": "Uurniveau-Rekensom: IKS (€90) + WBSO (36% op €60)",
                    "subheading": "Waarom één eigen uur bij IKS vaak wél nét binnen 60% blijft maar over 50% schiet",
                    "items": [
                        {"label": "MIT-grondslag (IKS)", "value": "€90,00 / uur", "note": "35% directe cash-subsidie uit MIT R&D = €31,50 per uur.", "tone": "primary"},
                        {"label": "WBSO-grondslag (1e schijf)", "value": "€60,00 / uur", "note": "€50 direct S&O-loon + €10 forfait × 36% (1e schijf) = €21,60 voordeel.", "tone": "success"},
                        {"label": "Gecombineerde steun", "value": "€53,10 / €90,00", "note": "Effectief 59,0% op een IKS-uur (of >60% bij starters-WBSO 50% of €60-forfait!).", "tone": "warning"},
                        {"label": "Oordeel Klein vs. Middelgroot", "value": "59% ≤ 60% / > 50%", "note": "Klein MKB past (≤60%); Middelgroot MKB (max 50%) vereist aanpassing!", "tone": "danger"}
                    ],
                    "callout": "Bij het €60-forfaitair uurtarief (€21 MIT + ~€21,60 WBSO = ~71%) schiet ook een Klein MKB op pure uren boven de 60%!"
                }
            },
            {
                "title": "3. Hefboom 1: Gebruik materialen & derdenkosten in het projecttotaal",
                "durationSec": 75,
                "citation": "Projectmix Optimalisatie Adviespraktijk",
                "spokenText": "Hoe los je zo'n dreigende overschrijding van het vijftig- of zestigprocentsplafond elegant op zonder geld weg te gooien? Kijk naar de samenstelling van de begroting! Op verbruiksmaterialen, prototype-onderdelen en facturen van ingehuurde derden zoals TNO ontvang je uitsluitend vijfendertig procent MIT R&D — daar zit nul euro WBSO op. Wanneer een klein mkb-bedrijf honderdtachtigduizend euro eigen uren combineert met honderdtwintigduizend euro derdenkosten en materialen, daalt het projectgemiddelde van die hele partner naar eenenvijftigkomma twee procent!",
                "slide": {
                    "type": "case-math",
                    "heading": "Hefboom 1: Derden & Materialen trekken gemiddelde omlaag",
                    "subheading": "Klein MKB (€300k project: €180k uren + €120k derden/materiaal)",
                    "items": [
                        {"label": "MIT R&D (35% × €300k)", "value": "€105.000", "note": "35% cash op zowel de €180k loonuren als de €120k derden/materialen.", "tone": "primary"},
                        {"label": "WBSO (36% over €135k S&O)", "value": "€48.600", "note": "Alleen over de eigen S&O-loonkosten + forfait (€0 op derden/materialen).", "tone": "success"},
                        {"label": "Totale steun over €300k", "value": "€153.600 (51,2%)", "note": "51,2% blijft keurig onder de 60% AGVV-grens voor Klein MKB!", "tone": "success"}
                    ],
                    "callout": "Let op: toets bij elk regionaal loket of de cumulatieberekening op projectniveau óf per specifieke kostensoort wordt uitgevoerd!"
                }
            },
            {
                "title": "4. Hefboom 2 & 3: Industrieel Onderzoek & Tweede WBSO-schijf",
                "durationSec": 75,
                "citation": "AGVV art. 25 lid 2 & WBSO Schijventarief 2026",
                "spokenText": "Er zijn nog twee krachtige hefbomen die elke ervaren subsidieadviseur kent. Hefboom twee: bevat werkpakket één of twee écht onderzoek naar nieuwe fysische principes of funderend onderzoek op TRL vier tot vijf? Kwalificeer dat werkpakket dan als Industrieel Onderzoek! Daarop springt het AGVV-plafond naar vijfenzeventig of zelfs tachtig procent! En hefboom drie: grote R&D-teams die boven de eerste WBSO-schijf van driehonderdeenennegentigduizend twintig euro zitten, krijgen in de tweede schijf nog maar zestien procent WBSO — dus vijfendertig plus zestien is slechts eenenvijftig procent!",
                "slide": {
                    "type": "rules-list",
                    "heading": "Drie Legale Optimalisatiehefbomen bij Dreigende Aftopping",
                    "subheading": "Stuur vóór indiening zodat je achteraf niets hoeft in te leveren",
                    "items": [
                        {"label": "Hefboom 1: Partner-allocatie", "value": "50% vs. 60%", "note": "Schuif materialen/TNO naar Middelgrote partner (50%) en uren naar Klein MKB (60%).", "tone": "primary"},
                        {"label": "Hefboom 2: Industrieel O&O", "value": "Max. 75% – 80%", "note": "Onderbouw vroege TRL 4–5 kennisverwerving als Industrieel onderzoek in steunformulier.", "tone": "success"},
                        {"label": "Hefboom 3: 2e WBSO-schijf", "value": "35% + 16% = 51%", "note": "Boven €391.020 S&O-grondslag zakt WBSO naar 16% → ruime marge!", "tone": "neutral"}
                    ],
                    "callout": "Als zelfs na alle optimalisaties de totale steun boven het AGVV-plafond blijft, meld je dat transparant en begrens je één van beide regelingen."
                }
            },
            {
                "title": "5. Top 3 valkuilen bij stapeling MIT R&D en WBSO",
                "durationSec": 75,
                "citation": "Vaststellings- & Controlepraktijk RVO",
                "spokenText": "Waar gaat het bij stapelen in de praktijk mis? Valkuil één: de klant vraagt MIT R&D aan als middelgroot bedrijf van zeventig fte en vergeet dat zijn maximum vijftig procent is in plaats van zestig. Valkuil twee: in de staatssteunanalyse gemakzuchtig alles aanvinken als Experimentele Ontwikkeling terwijl de helft van het project Industrieel Onderzoek is. En valkuil drie: vergeten om in de uiteindelijke WBSO- én MIT-verantwoording exact hetzelfde aantal S&O-uren te matchen zonder dubbeltellingen.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top 3 Stapelingsvalkuilen (MIT R&D + WBSO)",
                    "subheading": "Fouten die leiden tot vervelende correcties bij eindvaststelling",
                    "items": [
                        {"label": "#1 60% aannemen bij 80 fte", "value": "Fout plafond!", "note": "Middelgroot MKB (50–249 fte) heeft bij samenwerking max. 50%, niet 60%.", "tone": "danger"},
                        {"label": "#2 Alles = Experimenteel", "value": "20% ruimte weg", "note": "Vergeet niet WP1 als Industrieel Onderzoek (max. 75%–80%) te motiveren indien terecht.", "tone": "warning"},
                        {"label": "#3 Ongecoördineerde admins", "value": "Mismatch WBSO/MIT", "note": "Verkeerde S&O-opgave veroorzaakt korting op MIT-eindafrekening of WBSO-boete.", "tone": "danger"}
                    ],
                    "callout": "Beheer WBSO én MIT R&D bij dezelfde klant bij voorkeur in één geïntegreerd urenregistratie-overzicht."
                }
            },
            {
                "title": "6. Stapelingsworkflow in vier stappen voor elk consortium",
                "durationSec": 70,
                "citation": "Subvention Academy Rekenprotocol MIT + WBSO",
                "spokenText": "Gebruik bij elke nieuwe MIT R&D-opdracht altijd dit vaste rekenprotocol. Stap één: stel voor iedere partner de MKB-klasse — klein of middelgroot — én zijn effectieve WBSO-tarief vast. Stap twee: classificeer per werkpakket of de inhoud Industrieel Onderzoek of Experimentele Ontwikkeling betreft. Stap drie: draai de Excel-stapelingsberekening en benut de hefbomen voor uren versus materialen. En stap vier: neem het resultaat mee in de jaarlijkse WBSO-realisatiemelding én de MIT-vaststelling.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Staps Rekenmodel voor Optimale MIT + WBSO Stapeling",
                    "subheading": "Maximaal legaal voordeel zonder terugvordering achteraf",
                    "items": [
                        {"label": "1. Profiel per Partner", "value": "Klein/Middel + WBSO%", "note": "Bepaal AGVV-categorie en of 50% (starter), 36% (1e) of 16% (2e schijf) geldt.", "tone": "primary"},
                        {"label": "2. WP-Classificatie", "value": "Industr. vs. Experim.", "note": "Benoem onderbouwd welk WP Industrieel onderzoek (75–80%) vs. Experimenteel (50–60%) is.", "tone": "success"},
                        {"label": "3. Hefboom-optimalisatie", "value": "Uren vs. Materialen", "note": "Balanceer kosten binnen het consortium tot elke partner ≤ zijn AGVV-maximum zit.", "tone": "warning"},
                        {"label": "4. Synchronisatie Admin", "value": "WBSO + MIT Match", "note": "Stem S&O-realisatiemelding (uiterlijk 31 mrt) af op MIT-voortgang en vaststelling.", "tone": "neutral"}
                    ],
                    "callout": "Een strak vooraf doorgerekend stapelingsmodel levert een mkb-er al snel €20.000 tot €50.000 extra netto voordeel op!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Wat is het maximale AGVV-steunpercentage (inclusief mkb- en samenwerkingsopslag) voor Experimentele Ontwikkeling binnen een MIT R&D-consortium?",
                "options": [
                    "Altijd 35% voor zowel klein als middelgroot mkb",
                    "60% voor Klein MKB (<50 fte) en 50% voor Middelgroot MKB (50–249 fte)",
                    "80% voor elk mkb-bedrijf ongeacht de grootte",
                    "40% voor Klein MKB en 30% voor Middelgroot MKB"
                ],
                "correct": 1,
                "explanation": "Onder AGVV art. 25 geldt voor Experimentele ontwikkeling: 25% basis + 15% samenwerking + 20% Klein MKB (= 60%) óf + 10% Middelgroot MKB (= 50%).",
                "citation": "AGVV (EU) 651/2014 art. 25 lid 5 & 6"
            },
            {
                "question": "Hoe hoog stijgen de AGVV-plafonds voor een MIT R&D-werkpakket dat inhoudelijk aantoonbaar kwalificeert als 'Industrieel onderzoek'?",
                "options": [
                    "Blijven gelijk op 50% en 60%",
                    "Stijgen naar maximaal 80% voor Klein MKB en 75% voor Middelgroot MKB",
                    "Dalend naar 25% omdat het vroeger onderzoek is",
                    "100% zonder bovengrens"
                ],
                "correct": 1,
                "explanation": "Voor Industrieel onderzoek geldt onder AGVV art. 25 een basispercentage van 50%. Met +15% samenwerking en +10% middelgroot (= 75%) of +20% klein (= 85%, afgetopt op wettelijk maximum 80%) is de steunruimte veel groter.",
                "citation": "AGVV art. 25 lid 5 & 6"
            },
            {
                "question": "Een Middelgroot MKB-bedrijf (85 fte) werkt mee aan een experimenteel ontwikkelingsproject (plafond 50%). De partner heeft 35% MIT R&D én 36% WBSO op €230.000 eigen loonkosten. Wat is een slimme oplossing in een consortium met een Klein MKB-partner (<50 fte)?",
                "options": [
                    "Geen WBSO meer aanvragen voor het hele consortium",
                    "Waar inhoudelijk reëel laat het Middelgrote bedrijf relatief meer materialen/apparatuur-afschrijving en derdenkosten dragen (35% MIT, 0% WBSO) en het Kleine MKB (60%-plafond) meer eigen uren",
                    "Het Middelgrote bedrijf tijdelijk splitsen in twee BV's van 42 fte",
                    "Alleen het voorschot van RVO weigeren"
                ],
                "correct": 1,
                "explanation": "Omdat op materialen en derdenkosten geen WBSO rust (35% MIT totaal) en Klein MKB een hoger 60%-plafond heeft, benut slimme taakverdeling + evt. Industrieel Onderzoek de volledige steun zonder aftopping.",
                "citation": "Strategische Stapeling MIT + WBSO"
            },
            {
                "question": "Waarom is de tweede schijf van de WBSO (16% boven €391.020 S&O-grondslag) in combinatie met MIT R&D zo comfortabel qua AGVV-plafond?",
                "options": [
                    "Omdat de tweede schijf pas vanaf €5 miljoen omzet geldt",
                    "Omdat 35% MIT R&D + 16% WBSO = 51% bedraagt, wat voor Klein MKB ruim binnen de 60%-grens blijft (en zelfs met derden/materialen makkelijk onder 50% valt)",
                    "Omdat 16% WBSO buiten Nederland niet wordt meegerekend",
                    "Omdat MIT R&D in de tweede schijf 50% uitkeert"
                ],
                "correct": 1,
                "explanation": "Waar 35% + 36% of 35% + 50% (starters) al snel boven 50%–60% uitschiet, levert stapeling op uren in de 16%-schijf in totaal maar ~51% op, wat vrijwel probleemloos past.",
                "citation": "WBSO 2026 & MIT Samenloop"
            },
            {
                "question": "Hoe moet het AGVV-maximum bij MIT R&D + WBSO worden getoetst binnen een consortium van drie bedrijven?",
                "options": [
                    "Over het totaal gemiddelde van de drie partners samen, ook al zit één partner op 75%",
                    "Per afzonderlijke deelnemende onderneming (op basis van haar eigen Klein vs. Middelgroot status en haar R&D-activiteiten)",
                    "Uitsluitend bij de penvoerder van het consortium",
                    "Alleen bij projecten boven de €500.000"
                ],
                "correct": 1,
                "explanation": "Staatssteunplafonds onder de AGVV gelden per individuele begunstigde onderneming — niet als geaggregeerd consortiumgemiddelde.",
                "citation": "AGVV art. 8 & art. 25"
            },
            {
                "question": "Welke fout maken ondernemers vaak tussen het einde van het boekjaar en 31 maart als zij MIT R&D combineren met WBSO?",
                "options": [
                    "Zij vragen vooraf geen eHerkenning aan",
                    "Zij melden hun WBSO-realisatie uiterlijk 31 maart zonder afstemming op het MIT-urenoverzicht, wat tot discrepanties en correcties bij de MIT-vaststelling kan leiden",
                    "Zij betalen geen loonheffing in januari",
                    "Zij sturen een factuur naar de Belastingdienst"
                ],
                "correct": 1,
                "explanation": "De jaarlijkse WBSO-mededeling van gerealiseerde S&O-uren (uiterlijk 31 maart) moet naadloos aansluiten op de urenstaten die bij het MIT-loket voor hetzelfde project worden verantwoord.",
                "citation": "Administratiesynchronisatie WBSO & MIT"
            }
        ],
        "onePager": [
            {"title": "Experimentele Plafonds", "body": "Klein MKB (<50 fte): max. 60% (25+20+15). Middelgroot (50–249 fte): max. 50% (25+10+15)."},
            {"title": "Industrieel Onderzoek", "body": "Klein MKB: max. 80% (cap). Middelgroot: max. 75% (50+10+15) — benoem WP1/WP2 terecht als zodanig!"},
            {"title": "35% MIT + 36%/50% WBSO", "body": "Op pure loonkosten loopt 35% + 36% (1e schijf) of 50% (starter) snel op tot >60% — stuur vooraf bij!"},
            {"title": "Derden/Materiaal Hefboom", "body": "Materialen, apparatuur-afschrijving en derdenkosten krijgen 35% MIT + 0% WBSO, wat de mix verlaagt."},
            {"title": "Partner-Allocatie", "body": "Laat middelgrote partners (50%-cap) relatief meer derden/hardware dragen en kleine mkb'ers (60%-cap) meer uren."},
            {"title": "2e WBSO-Schijf (16%)", "body": "Boven €391.020 S&O-grondslag is 35% MIT + 16% WBSO = 51% zeer eenvoudig binnen het plafond te houden."},
            {"title": "Toetsing per Partner", "body": "Elke partner wordt individueel getoetst op zijn eigen Klein/Middelgroot-categorie en steunintensiteit."},
            {"title": "Admin Synchroniseren", "body": "Stem de jaarlijkse WBSO-realisatiemelding (≤31 mrt) één-op-één af op de MIT-urenadministratie."}
        ]
    },
])

MODULES.extend([
    {
        "id": 114,
        "code": "Module 114",
        "scheme": "MIT R&D",
        "track": "MIT R&D: Begroting, Consortium & Praktijk",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Kwaliteitstender (9 jun – 15 sep)",
        "title": "Van Tender-Indiening tot Beschikking: Beoordelingscommissie, Ranking & Bezwaar",
        "durationSec": 405,
        "durationLabel": "6:45",
        "estManualReadMin": 55,
        "teams": ["IT", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO MIT R&D-Samenwerkingsprojecten & Provinciale Tenders 2026",
        "legalBasis": "Regeling nationale EZK- en LNV-subsidies §3.16a · Kwaliteitstender",
        "context": {
            "policyWhy": "Omdat MIT R&D-samenwerkingsprojecten via een tender met budgetplafond worden verdeeld, bepaalt een onafhankelijke adviescommissie de kwalitatieve rangschikking op Technologische vernieuwing, Economisch perspectief en Samenwerking. Begrip van deze puntentoekenning — plus de strikte drempelscores per criterium en het Awb-bezwaarproces — maakt voor adviseurs het verschil tussen net buiten de boot vallen of een beschikking tot €350.000.",
            "clientSignals": [
                "\"We scoren heel hoog op technologie, maar ons verdienmodel schrijven we maar in één alinea\" → Fataal! Alle drie de tender-criteria kennen vaak een minimale drempelscore en wegen zwaar mee in de ranking!",
                "\"De sluitingsdatum van de tender is 15 september om 17:00 uur; we uploaden wel om 16:45 uur\" → Hoog risico! Bij eHerkenning-wachtrij of ontbrekende partnermachtiging ben je onherroepelijk te laat.",
                "\"We hebben 66 van de 100 punten gehaald, net onder de budgetgrens — kunnen we direct bezwaar maken?\" → Alleen feitelijke missers of motiveringsgebreken in de beoordeling maken kans in bezwaar.",
                "\"Mag het consortium al starten met ontwikkelen op 16 september, de dag na indiening?\" → Op eigen risico na ontvangstbevestiging mag starten (tenzij regiopraktijk anders voorschrijft), maar houd rekening met afwijzing in ranking.",
                "\"Wanneer volgt de officiële beslissing na 15 september?\" → Gemiddeld binnen 13 weken (eind november / december) komt de beschikking en voorschotbetaling.",
                "\"We zijn buiten de prijzen gevallen in de regionale tender — heeft opnieuw schrijven zin?\" → Ja! Vraag direct het juryrapport en het exacte puntenoverzicht op als basis voor een scherpere ronde in het voorjaar/zomer 2027."
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Afwijzing door Ondermaatse Marktparagraaf",
                    "title": "Smart-Sensor Consortium (€240.000 subsidie) scoort 82/100 op techniek maar 2/10 op economie",
                    "sector": "Industrie + IT (MKB)",
                    "investment": "€685.000 totale R&D-begroting (35% tender)",
                    "calculation": "Criterium Economisch perspectief scoort onder minimumdrempel ondanks sterke techniek → totale afwijzing",
                    "outcome": "Herindiening met concrete TAM/SAM-klantinterviews en terugverdienberekening stijgt 22 punten en wint beschikking."
                },
                {
                    "label": "Casus B · Geslaagde Rangschikking in de AI-Tender",
                    "title": "Vision-AI Inspectietool (€160.000 subsidie, Klein R&D-project)",
                    "sector": "IT + Maakindustrie",
                    "investment": "€457.000 begroot (2 onafhankelijke mkb-partners)",
                    "calculation": "Totaalscore 86/100 (Techniek 29/35, Economie 28/35, Samenwerking 29/30) eindigt in top 15% van tender",
                    "outcome": "Beschikking binnen 12 weken inclusief automatische voorschottermijnen tijdens het 2-jarige project."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Drempelscore missen op Economie of Samenwerking",
                    "risk": "Een eenzijdig technisch plan met zwakke markt- of rolverdelingsonderbouwing valt direct af zodra één criterium onder het minimum scoort.",
                    "recovery": "Laat een niet-technische meelezer apart de puntenwaardigheid toetsen van (1) economische waarde, (2) vermarkting en (3) complementaire partnerrollen."
                },
                {
                    "rank": "#2",
                    "title": "Op de slotdag om 16:50 uur vastlopen op machtiging",
                    "risk": "Bij een consortium moet elke deelnemende mkb-partner getekende MKB-verklaringen en machtigingen aanleveren; één ontbrekende handtekening om 17:00 uur leidt tot niet-ontvankelijkheid.",
                    "recovery": "Hanteer een interne indieningsdeadline 3 werkdagen vóór 15 september (17:00 uur) en upload alle partnerverklaringen als eerste."
                },
                {
                    "rank": "#3",
                    "title": "Startkosten opvoeren vóór de officiële indieningsdatum",
                    "risk": "Uren of facturen gemaakt vóór het moment van indiening zijn volledig niet-subsidiabel en verlagen de goed te keuren begroting.",
                    "recovery": "Start het projectboekhoudnummer pas officieel op de dag ná indieningsbevestiging en zet WBSO parallel als vangnet."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Pre-audit Scorematrix", "detail": "Loop alle drie de beoordelingscriteria na met een interne proefscoring vóór definitieve redactie."},
                {"step": "2. Compleetheid 3 dagen vooraf", "detail": "Verzamel MKB-verklaringen, consortiumakkoord (concept) en penvoerdersmachtiging vóór de slotweek."},
                {"step": "3. Startmoment bewaken", "detail": "Leg expliciet vast dat projectkosten pas ná indieningsbevestiging starten (op eigen risico tot beschikking)."},
                {"step": "4. Beschikking / Bezwaar", "detail": "Check direct de puntentabel na 13 weken; bij afwijzing <6 weken jurybeoordeling toetsen op feitelijke missers."}
            ],
            "nlBestPractice": "Vraag bij elke afwijzing altijd onmiddellijk het volledige beoordelingsverslag met scores per deelcriterium op bij RVO of het regionale loket. Zo wordt direct zichtbaar of het consortium is gesneuveld op een harde drempel, budgetuitputting of een misverstand dat in een herhaalde tender eenvoudig te herstellen is.",
            "stackingLinks": [
                {"label": "De 3 RVO-rankingcriteria in detail uitwerken", "relation": "Vervolgstap", "targetModuleId": 109},
                {"label": "MKB-verklaring & verbonden ondernemingen doorrekenen", "relation": "Combineren", "targetModuleId": 108},
                {"label": "Projectbeheer, voortgang & vaststelling na beschikking", "relation": "Vervolgstap", "targetModuleId": 115}
            ]
        },
        "scenes": [
            {
                "title": "1. Hoe de Tendercommissie Oordeelt (Geen Loting!)",
                "durationSec": 65,
                "citation": "RVO MIT R&D Beoordelingskader 2026",
                "spokenText": "Welkom bij Module 114 over de tenderbeoordeling en beschikking bij MIT R&D. Anders dan bij MIT Haalbaarheid speelt snelheid van indienen in de zomer geen rol: tussen negen juni en vijftien september krijgt iedere aanvraag een cijfer van een onafhankelijke adviescommissie. De beste projecten verdelen het beschikbare budget van boven naar beneden.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "MIT R&D Tenderproces 2026",
                    "subheading": "Van zomerse indiening naar kwalitatieve rangschikking",
                    "items": [
                        {"label": "Indienvenster", "value": "9 jun – 15 sep", "note": "Alle aanvragen binnen venster concurreren op kwaliteit", "tone": "primary"},
                        {"label": "Beslistermijn", "value": "~13 weken", "note": "Beschikking volgt doorgaans in november/december", "tone": "warning"},
                        {"label": "Awb-bezwaar", "value": "6 weken", "note": "Alleen kansrijk bij aantoonbare feitelijke oordelen", "tone": "error"}
                    ],
                    "callout": "Kwaliteit wint van snelheid — maar zorg dat alle handtekeningen dagen vóór 15 september compleet zijn."
                }
            },
            {
                "title": "2. Drempelscores: Waarom Techniek Alleen Niet Wint",
                "durationSec": 70,
                "citation": "Regeling nationale EZK- en LNV-subsidies",
                "spokenText": "Een verraderlijke valkuil in de jurykamer is de minimumdrempel per hoofdcriterium. Zelfs als jullie technologie zevenentwintig op dertig scoort, valt het hele project zonder pardon af als de onderbouwing van het economisch perspectief of de samenwerking onder het minimum duikt. Verkoop het verdienmodel, de markt omvang en de rollen dus met evenveel aandacht als de techniek.",
                "slide": {
                    "type": "rules-list",
                    "heading": "De 3 Beoordelingspilaren van de Commissie",
                    "subheading": "Elke pijler telt mee én kent een eigen ondergrens",
                    "items": [
                        {"label": "1. Technologische vernieuwing", "value": "Drempel + Punt", "note": "Wat is écht nieuw en technisch risicovol voor Nederland?", "tone": "primary"},
                        {"label": "2. Economisch perspectief", "value": "Drempel + Punt", "note": "Marktomvang, businesscase en verdienpotentieel na 2 jaar", "tone": "success"},
                        {"label": "3. Kwaliteit samenwerking", "value": "Drempel + Punt", "note": "Complementaire bijdrage van minimaal 2 onafhankelijke mkb'ers", "tone": "warning"}
                    ],
                    "callout": "Geef in het projectplan elk van de drie criteria exact één zichtbaar, kwantitatief onderbouwd hoofdstuk."
                }
            },
            {
                "title": "3. De Startdatum-Regel (Geen Kosten Vóór Indiening)",
                "durationSec": 65,
                "citation": "Art. 1.6 Kaderbesluit nationale EZK- en LNV-subsidies",
                "spokenText": "Wanneer mogen de partners aan de slag met ontwikkelen? Net als bij andere EU-gebaseerde regelingen zijn uren en kosten gemaakt vóór de dag van indiening altijd uitgesloten. Ná ontvangst van de digitale bevestiging mag het consortium op eigen risico starten, maar realiseer je goed: eindig je net onder de budgetgrens, dan blijven alle gemaakte kosten voor eigen rekening.",
                "slide": {
                    "type": "signals",
                    "heading": "Startmoment & Financiële Dekking",
                    "subheading": "Wat adviseurs met het consortium moeten afspreken",
                    "items": [
                        {"label": "Vóór 15 sep indiening", "value": "❌ €0 subsidiabel", "note": "Alleen voorbereidingskosten buiten de MIT-begroting", "tone": "error"},
                        {"label": "Ná ontvangstbevestiging", "value": "Eigen risico", "note": "Uren mogen starten, risico bij lage ranking", "tone": "warning"},
                        {"label": "WBSO als basis", "value": "Aanvullend zeker", "note": "Zet WBSO alvast parallel aan als bodemzekerheid", "tone": "success"}
                    ],
                    "callout": "Laat penvoerder en partner expliciet besluiten of zij voor de beschikking op eigen risico beginnen."
                }
            },
            {
                "title": "4. Rekencasus: Herindiening vs. AI-Tender Topscore",
                "durationSec": 70,
                "citation": "Subvention MIT Tenderpraktijk 2026",
                "spokenText": "In onze praktijk scoorde een sensortraject tweeëntachtig procent op techniek maar kreeg het een twee voor economie: resultaat was nul euro. Door voor de volgende ronde klantinterviews en een harde terugverdienberekening toe te voegen, steeg het consortium met tweeëntwintig punten naar de winnende top. En in de AI-tender haalde een vision-consortium maar liefst zesentachtig op honderd.",
                "slide": {
                    "type": "case-math",
                    "heading": "Casus: Ranking Kantelen met Economie",
                    "subheading": "Waarom 22 punten winst direct €160k–€240k oplevert",
                    "items": [
                        {"label": "Eerste ronde (afgewezen)", "value": "2/10 Economie", "note": "Sterke techniek zakte door ontbrekend verdienmodel", "tone": "error"},
                        {"label": "Herziene aanvraag", "value": "+22 punten", "note": "Met klantvalidatie, marktomvang & IP-plan", "tone": "primary"},
                        {"label": "AI-Tender Vision-AI", "value": "86 / 100", "note": "€160.000 cash binnen 12 wkn beschikt", "tone": "success"}
                    ],
                    "callout": "Behandel de adviescommissie als een kritische investeerder, niet alleen als een ingenieur."
                }
            },
            {
                "title": "5. Afwijzing, Bezwaar & Herstelstrategie",
                "durationSec": 65,
                "citation": "Algemene wet bestuursrecht · RVO Bezwaar MIT",
                "spokenText": "Valt een beschikking toch negatief uit? Maak dan scherp onderscheid tussen twee situaties. Ligt de afwijzing simpelweg aan een tekort aan tenderbudget terwijl jullie beoordeling inhoudelijk klopt, dan heeft bezwaar meestal weinig zin en bereid je direct voor op de volgende tender. Alleen bij aantoonbare feitelijke leesfouten in het juryrapport loont een Awb-bezwaar binnen zes weken.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top 3 Valkuilen Rond Tender & Beschikking",
                    "subheading": "Voorkom onnodig verlies of kansloos procederen",
                    "items": [
                        {"label": "Valkuil #1", "value": "Zwakkere markttekst", "note": "Onder drempelscore op economie maakt totaalscore waardeloos", "tone": "error"},
                        {"label": "Valkuil #2", "value": "Slotminuut-stress", "note": "Missende partnermachtiging op 15 sep om 17:00 uur", "tone": "warning"},
                        {"label": "Valkuil #3", "value": "Kansloos bezwaar", "note": "Bezwaar zonder feitelijke leesfout kost tijd zonder succes", "tone": "error"}
                    ],
                    "callout": "Check bij elke afwijzing het juryrapport op harde leesfouten binnen 1 week na ontvangst."
                }
            },
            {
                "title": "6. 4-Stappen Plan Richting Tender-Succes",
                "durationSec": 70,
                "citation": "Subvention Kwaliteitsproces MIT R&D",
                "spokenText": "Onze vierstappenaanpak richting de beschikking is eenvoudig: voer altijd een interne proefscoring uit over alle drie de criteria, verzamel uiterlijk drie werkdagen vóór vijftien september alle ondertekende partnerverklaringen, spreek scherp het startmoment na indieningsdatum af en toets ná dertien weken direct de puntentabel. Zo lever je topaanvragen af die de rangschikking aanvoeren.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Tender-Workflow",
                    "subheading": "Van interne proefscore naar beschikking zonder verrassingen",
                    "items": [
                        {"label": "1. Proefscoring", "value": "Alle 3 criteria", "note": "Toets vooraf op techniek, economie & samenwerking", "tone": "primary"},
                        {"label": "2. Slotweek-check", "value": "-3 werkdagen", "note": "Alle MKB-verklaringen & eH3 vroegtijdig compleet", "tone": "warning"},
                        {"label": "3. Beschikkingsreview", "value": "Week 13", "note": "Juryrapport gebruiken voor start of scherpere herziening", "tone": "success"}
                    ],
                    "callout": "Een vroege dry-run van de 3 criteria verhoogt de slagingskans in de tender spectaculair."
                }
            }
        ],
        "quiz": [
            {
                "question": "Hoe wordt bepaald welke MIT R&D-samenwerkingsprojecten subsidie ontvangen binnen het beschikbare tenderbudget?",
                "options": [
                    "Op volgorde van binnenkomst: wie op 9 juni om 09:00 indient wint",
                    "Via een loting onder alle volledige aanvragen",
                    "Via kwalitatieve rangschikking door een beoordelingscommissie op 3 criteria (met minimumeisen)",
                    "Uitsluitend op basis van het kleinste gevraagde subsidiebedrag"
                ],
                "correct": 2,
                "explanation": "MIT R&D-samenwerking is een kwaliteitstender waarbij alle tijdig ontvangen aanvragen inhoudelijk worden gescoord en gerangschikt.",
                "citation": "RVO MIT R&D 2026"
            },
            {
                "question": "Wat gebeurt er als een MIT R&D-aanvraag 85% scoort op 'Technologische vernieuwing', maar onder de minimumdrempel op 'Economisch perspectief'?",
                "options": [
                    "De technologie compenseert dat volledig zodat de subsidie toch wordt verleend",
                    "De aanvraag wordt afgewezen omdat elk hoofdcriterium afzonderlijk minimaal voldoende moet scoren",
                    "De subsidie wordt verlaagd van 35% naar 20%",
                    "RVO nodigt het consortium automatisch uit voor een mondelinge toelichting"
                ],
                "correct": 1,
                "explanation": "Zowel technologische vernieuwing, economisch perspectief als kwaliteit van samenwerking kennen een minimumniveau; zakken op één onderdeel betekent afwijzing.",
                "citation": "Regeling nationale EZK- en LNV-subsidies"
            },
            {
                "question": "Vanaf welk moment mogen uren en kosten binnen een MIT R&D-project als subsidiabel worden opgevoerd?",
                "options": [
                    "Vanaf 1 januari van het kalenderjaar",
                    "Vanaf het moment na formele indiening van de aanvraag (op eigen risico zolang nog geen beschikking binnen is)",
                    "Pas na definitieve vaststelling na 2 jaar",
                    "Al vanaf het eerste kennismakingsgesprek tussen partners"
                ],
                "correct": 1,
                "explanation": "Projectkosten gemaakt vóór indiening zijn niet subsidiabel. Na indiening starten is op eigen risico; bij beschikking gelden die kosten wél als subsidiabel.",
                "citation": "Kaderbesluit EZK- en LNV-subsidies"
            },
            {
                "question": "Waarom adviseren we om een MIT R&D-consortium uiterlijk 3 werkdagen vóór 15 september (17:00 uur) volledig te uploaden?",
                "options": [
                    "Omdat de tender dan meer punten geeft",
                    "Omdat alle partners hun MKB-verklaring, machtigingen en consortiumakkoord moeten ondertekenen en portaaldrukte op dag-slot onherroepelijk tot uitsluiting leidt",
                    "Omdat RVO na 12 september geen WBSO meer toestaat",
                    "Alleen om een hoger voorschot te krijgen"
                ],
                "correct": 1,
                "explanation": "Eén ontbrekende handtekening of machtiging van een consortiumpartner om 17:00 op de sluitingsdag maakt de indiening te laat of onvolledig.",
                "citation": "RVO Loketpraktijk MIT R&D 2026"
            },
            {
                "question": "Wanneer heeft een formeel Awb-bezwaarschrift tegen een MIT R&D-afwijzing (binnen 6 weken) reële kans van slagen?",
                "options": [
                    "Altijd als het consortium €10.000 minder subsidie vraagt",
                    "Als er aantoonbare feitelijke fouten of motiveringsgebreken staan in de interpretatie door de adviescommissie (niet enkel bij budgetuitputting)",
                    "Als de klant bereid is een extra partner toe te voegen in bezwaar",
                    "Bezwaar indienen kan binnen MIT R&D wettelijk niet"
                ],
                "correct": 1,
                "explanation": "Nieuwe feiten of bezuinigen helpt niet in bezwaar tegen een tender; alleen aantoonbare beoordelingsmissers op basis van het oorspronkelijke plan geven kans.",
                "citation": "Algemene wet bestuursrecht & RVO"
            },
            {
                "question": "Hoe lang duurt het na sluiting van de tender (15 september) gemiddeld voordat de formele beschikking wordt afgegeven?",
                "options": [
                    "Binnen 48 uur",
                    "Circa 13 weken",
                    "Na afloop van het project na 2 jaar",
                    "Pas in juni van het volgende jaar"
                ],
                "correct": 1,
                "explanation": "De beoordelingscommissie en het loket (RVO of regio) hanteren gemiddeld een beslistermijn van circa 13 weken na sluiting van de tender.",
                "citation": "RVO MIT R&D 2026"
            }
        ],
        "onePager": [
            {"title": "Kwaliteitstender", "body": "Sluiting 15 sep (17:00); geen loting of wie eerst komt, maar ranking op kwaliteit."},
            {"title": "3 Drempelcriteria", "body": "Technologische vernieuwing, Economisch perspectief & Samenwerking vereisen elk een minimumscore."},
            {"title": "Markt & Verdienmodel", "body": "Onderschat de economische paragraaf nooit; kwantificeer marktvraag en terugverdienpotentieel."},
            {"title": "Slotweek Buffer", "body": "Zorg dat penvoerder + partners uiterlijk 3 werkdagen voor sluiting alle MKB-verklaringen compleet hebben."},
            {"title": "Start na Indiening", "body": "Kosten vóór indiening zijn 0% subsidiabel; starten ná indiening kan op eigen risico."},
            {"title": "13 Weken Besluit", "body": "Na ~13 weken volgt de beschikking of puntentabel van de adviescommissie."},
            {"title": "Bezwaar (6 Weken)", "body": "Alleen zinvol bij aantoonbare feitelijke leesfouten; anders direct aanscherpen voor nieuwe ronde."},
            {"title": "WBSO-Vangnet", "body": "Draai WBSO parallel als zekere basis terwijl de MIT-tenderbeoordeling loopt."}
        ]
    },
    {
        "id": 115,
        "code": "Module 115",
        "scheme": "MIT R&D",
        "track": "MIT R&D: Begroting, Consortium & Praktijk",
        "level": "Basis",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Kwaliteitstender (9 jun – 15 sep)",
        "title": "Projectbeheer (2-Jaars Looptijd), Voortgangsrapportages, Partnerwijziging & Vaststelling",
        "durationSec": 395,
        "durationLabel": "6:35",
        "estManualReadMin": 50,
        "teams": ["IT", "Industrie", "Agrarisch", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO Handleiding Projectbeheer & Vaststelling MIT R&D 2026",
        "legalBasis": "Kaderbesluit nationale EZK- en LNV-subsidies Hfdst. 6–8 · Vaststelling",
        "context": {
            "policyWhy": "Na de vreugde over een MIT R&D-beschikking begint de uitvoeringsdiscipline. Een project kent een standaardlooptijd van maximaal twee jaar, kent voorschotbetalingen (doorgaans tot 80%–90%), en stelt strikte eisen aan urenregistratie, financiële administratie en tijdige melding van afwijkingen. Onverwacht uitvallen van een partner of een uitgelopen planning zonder voorafgaand wijzigingsverzoek kan leiden tot korting of volledige terugvordering bij eindvaststelling.",
            "clientSignals": [
                "\"Eén van de twee mkb-partners wil halverwege het project stoppen — blijft ons project dan gewoon geldig?\" → Alarm! Zonder vervangende onafhankelijke mkb-partner vervalt de verplichte samenwerkingsgrondslag en kan RVO de hele subsidie terugvorderen!",
                "\"We merken dat we 4 maanden vertraging hebben door levering van prototypes; we werken gewoon wat langer door\" → Fataal zonder formeel uitstelverzoek vóórdat de einddatum verstrijkt!",
                "\"We hebben voor €120.000 beschikt maar houden uren bij op bierviltjes — straks bij vaststelling schatten we wel\" → Afgekeurd! RVO eist verifieerbare urenregistratie per dag/werknemer/project en bewijs van bankafschriften.",
                "\"Wanneer moeten we een controleverklaring van een accountant meeleveren bij vaststelling?\" → Let op de grens van €125.000 (provinciaal soms lager — check altijd de eigen beschikking)!",
                "\"Mogen we budget tussen werkpakketten of partners onderling schuiven?\" → Alleen binnen de toegestane afwijkingsmarges uit de beschikking of via voorafgaande goedkeuring door RVO!",
                "\"Na afloop blijkt de techniek niet commercieel haalbaar, moeten we de 35% dan terugbetalen?\" → Nee! MIT R&D kent geen resultaatverplichting maar een inspanningsverplichting, mits je de R&D netjes aantoonbaar hebt uitgevoerd."
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Partneruitval Opgelost met Vervanging + Wijzigingsverzoek",
                    "title": "Agritech-consortium (3 partners): Hardwarepartner failliet in maand 11",
                    "sector": "Agrarisch + Mechatronica",
                    "investment": "€480.000 projectbegroting (€168.000 subsidie)",
                    "calculation": "Direct wijzigingsverzoek + toetreding vervangende onafhankelijke MKB-machinebouwer (<70% kostengrens)",
                    "outcome": "Consortium behoudt samenwerkingsstatus en 100% van reeds gemaakte én resterende kosten worden vastgesteld."
                },
                {
                    "label": "Casus B · Uren- en Vaststellingsaudit bij Klein R&D (€140.000)",
                    "title": "Software + Industrie AI-koppeling afgerond na 22 maanden",
                    "sector": "IT + Industrie",
                    "investment": "€400.000 gerealiseerde kosten (€140.000 subsidie ≥ €125k grens)",
                    "calculation": "Sluitende tijdregistratie + betaalbewijzen + accountantsverklaring (omdat subsidie ≥ €125.000)",
                    "outcome": "Snelle vaststelling binnen 13 weken en uitbetaling van de resterende slottermijn (€28.000)."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Uitloop boven 2 jaar zonder voorafgaand uitstelverzoek",
                    "risk": "Kosten en uren gemaakt ná de officiële einddatum van de beschikking zijn €0 subsidiabel, zelfs als de vertraging aantoonbaar buiten de schuld van de klant lag.",
                    "recovery": "Dien minimaal 4 weken vóór de einddatum via Mijn RVO of het regionale loket een gemotiveerd verlengingsverzoek (max. +6 tot +12 maanden) in."
                },
                {
                    "rank": "#2",
                    "title": "Zonder akkoord een partner wijzigen of schuiven met budget",
                    "risk": "Als een partner uitvalt en de overblijver komt boven 70% van de kosten (of er blijft maar 1 partner over), vervalt de gehele subsidiegrondslag.",
                    "recovery": "Meld dreigende partnerwisselingen per direct als wijzigingsverzoek inclusief MKB-check van de nieuwe partner."
                },
                {
                    "rank": "#3",
                    "title": "Accountantsverklaring (>= €125k) vergeten in de begroting",
                    "risk": "Vaststellingsaanvragen zonder verplichte controleverklaring worden stilgelegd en leveren hoge spoed-auditkosten op bij het einde van het project.",
                    "recovery": "Check bij de kick-off meteen of de beschikte subsidie ≥ €125.000 is (of provinciale drempel) en schakel tijdig een accountant in."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Kick-off & Admin-inrichting", "detail": "Richt direct een aparte projectcode in voor uren (per medewerker/dag) en factuur/betaalbewijzen (alle partners)."},
                {"step": "2. Kwartaal- & Voortgangscheck", "detail": "Monitor uitnutting, werkpakketten en partnerbalans (70%-grens!) vóór de jaarlijkse voortgangsrapportage."},
                {"step": "3. Meldingsplicht wijzigingen", "detail": "Dien bij uitloop, partnerwissel of scope-wijziging altijd vóóraf een formeel wijzigingsverzoek in."},
                {"step": "4. Vaststelling (< 13 wkn na eind)", "detail": "Stel eindrapport, kostenoverzicht en eventuele controleverklaring (≥€125k) samen en dien tijdig in."}
            ],
            "nlBestPractice": "Organiseer voor elke MIT R&D-klant één uur na ontvangst van de beschikking een verplichte 'Kick-off Administratie & Vaststelling' met alle partners en hun boekhouders. Dat ene uurtje voorkomt 95% van de latere vaststellingskortingen en bespaart de adviseur weken aan herstelwerk over twee jaar.",
            "stackingLinks": [
                {"label": "Van tender-indiening tot beschikking en bezwaar", "relation": "Alternatief", "targetModuleId": 114},
                {"label": "Eigen uren, tariefvormen & derdenkosten in de begroting", "relation": "Combineren", "targetModuleId": 111},
                {"label": "Samenwerkingsovereenkomst (IP & aansprakelijkheid) vastleggen", "relation": "Vervolgstap", "targetModuleId": 112}
            ]
        },
        "scenes": [
            {
                "title": "1. Beschikking Binnen: Nu Start de Uitvoeringsplicht",
                "durationSec": 65,
                "citation": "Kaderbesluit nationale EZK- en LNV-subsidies",
                "spokenText": "Welkom bij Module 115 over projectbeheer en vaststelling bij MIT R&D. Met de beschikking op zak heb je twee jaar om de technische innovatie uit te voeren. Goed om je klant gerust te stellen: het is een inspanningsverplichting, geen verplichte winstgarantie. Maar de voorwaarden aan tijdregistratie, voorschotten en melding van wijzigingen zijn wél keihard.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Kaders Projectuitvoering MIT R&D",
                    "subheading": "Wat de beschikking eist gedurende de 2-jarige looptijd",
                    "items": [
                        {"label": "Standaard looptijd", "value": "2 jaar", "note": "Verlenging mogelijk, maar alleen na verzoek VOORAF", "tone": "primary"},
                        {"label": "Resultaatplicht?", "value": "Inspanning", "note": "Technisch falen mag, slechte administratie niet", "tone": "success"},
                        {"label": "Controleverklaring", "value": "≥ €125.000", "note": "Let ook op provinciale drempels in je eigen beschikking", "tone": "warning"}
                    ],
                    "callout": "Lees bij ontvangst van de beschikking eerst de meldings- en vaststellingstermijn."
                }
            },
            {
                "title": "2. Verplichte Administratie & De Voorschotstroom",
                "durationSec": 65,
                "citation": "RVO Projectadministratie MIT R&D 2026",
                "spokenText": "Hoe voorkom je korting bij vaststelling? RVO vraagt drie dingen van elke partner in het consortium: een sluitende urenregistratie op project- en werknemersniveau, originele facturen met aantoonbare bankbetaling voor derdenkosten en een actuele voortgangsrapportage. Voorschotten lopen in tranches mee tot circa tachtig of negentig procent; de laatste tien procent komt pas na goedkeuring van de eindvaststelling.",
                "slide": {
                    "type": "rules-list",
                    "heading": "4 Pijlers van een Auditproof MIT-Dossier",
                    "subheading": "Geldig voor zowel de penvoerder als alle medepartners",
                    "items": [
                        {"label": "Urenadministratie", "value": "Dagelijks/Project", "note": "Direct per S&O-medewerker aansluitend aan loonstaat", "tone": "primary"},
                        {"label": "Derden & Materiaal", "value": "Factuur + Bank", "note": "Betaalbewijs verplicht; geen contante/intercompany opslagen", "tone": "warning"},
                        {"label": "Voortgangsrapport", "value": "Jaarlijks / Tussen", "note": "Koppelt budgetuitnutting aan technische mijlpalen", "tone": "success"}
                    ],
                    "callout": "Synchroniseer MIT-urenadministratie elk kwartaal met de WBSO-administratie."
                }
            },
            {
                "title": "3. Partnerwijziging & Uitstel: Vooraf Melden is Heilig",
                "durationSec": 70,
                "citation": "RVO Wijzigingenbeleid MIT R&D",
                "spokenText": "In twee jaar tijd kan er veel veranderen: een partner valt weg, een prototype duurt vier maanden langer of de kosten verplaatsen tussen partners. Meld elke wezenlijke wijziging altijd vooraf bij het loket via een officieel wijzigingsverzoek. Laat nooit één partner geruisloos wegvallen waardoor het consortium niet meer uit twee onafhankelijke mkb-ers bestaat of boven de zeventig procent uitkomt!",
                "slide": {
                    "type": "signals",
                    "heading": "Wanneer Verplicht Wijziging Aanvragen?",
                    "subheading": "Signalen die direct een melding via Mijn RVO vereisen",
                    "items": [
                        {"label": "Einddatum dreigt", "value": "Uitstel vragen", "note": "Minimaal 4 weken vóór einddatum verlenging aanvragen", "tone": "warning"},
                        {"label": "Partner valt uit", "value": "Vervanger zoeken", "note": "Nieuwe onafhankelijke MKB-partner nodig voor samenwerkingsgrond", "tone": "error"},
                        {"label": "Verschuiving >70%", "value": "Herbalanceren", "note": "Bewaar 70%-maximum per partner tot en met de eindafrekening", "tone": "primary"}
                    ],
                    "callout": "Kosten gemaakt ná de oorspronkelijke einddatum zonder uitstelgoedkeuring leveren €0 subsidie op."
                }
            },
            {
                "title": "4. Praktijkcasus: Partnerfaillissement & Vaststelling",
                "durationSec": 70,
                "citation": "Subvention Projectbeheer 2026",
                "spokenText": "Neem een agritech-consortium waarbij een hardwarepartner in maand elf failliet ging. Door meteen een wijzigingsverzoek in te dienen én een vervangende onafhankelijke machinebouwer te contracteren binnen de zeventig-procent-grens, bleef de volle honderdachtenzestigduizend euro subsidie in tact. In een andere case zorgde sluitende tijdregistratie met accountantsverklaring voor uitbetaling van de slottermijn binnen dertien weken.",
                "slide": {
                    "type": "case-math",
                    "heading": "Casussen: Herstel & Auditproof Vaststelling",
                    "subheading": "Waarom actieve begeleiding na beschikking geld oplevert",
                    "items": [
                        {"label": "Agritech-faillissement", "value": "€168.000 gered", "note": "Snelle vervanging partner via voorafgaand wijzigingsverzoek", "tone": "success"},
                        {"label": "AI-Klein R&D (€140k)", "value": "€28.000 slot", "note": "Vastgesteld <13 wkn incl. verplichte controleverklaring", "tone": "primary"},
                        {"label": "Verplicht deadline-venster", "value": "< 13 wkn na eind", "note": "Eindrapport + financieel verslag indienen bij RVO", "tone": "warning"}
                    ],
                    "callout": "Zet vaststelling niet op het laatst: begin 6 weken vóór einddatum met kostenverzameling."
                }
            },
            {
                "title": "5. Top 3 Valkuilen bij Eindvaststelling",
                "durationSec": 65,
                "citation": "RVO Vaststellingsaudits MIT R&D",
                "spokenText": "Wat ziet RVO het vaakst misgaan bij het indienen van het eindrapport? Nummer één is stilzwijgend over de einddatum heen werken zonder verlenging. Nummer twee is een slordige partnerverhouding waarbij de penvoerder ongemerkt op achtenzeventig procent van de kosten eindigt. En nummer drie is vergeten dat bij grotere projecten vanaf honderdvijfentwintigduizend euro een accountantsverklaring verplicht is.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top 3 Valkuilen Projectbeheer & Vaststelling",
                    "subheading": "Bescherm het voorschot tegen terugvordering",
                    "items": [
                        {"label": "Valkuil #1", "value": "Over einddatum", "note": "Uren na formele einddatum zonder uitstel tellen niet mee", "tone": "error"},
                        {"label": "Valkuil #2", "value": "Partner > 70%", "note": "Overschrijding van het partnerplafond bij afrekening", "tone": "error"},
                        {"label": "Valkuil #3", "value": "Geen controleverklaring", "note": "Verplichting vanaf €125k (of lager in regio) vergeten", "tone": "warning"}
                    ],
                    "callout": "Controleer elk halfjaar de werkelijke kostenverdeling tussen penvoerder en partners."
                }
            },
            {
                "title": "6. 4-Stappen Beheerprotocol voor Adviseurs",
                "durationSec": 65,
                "citation": "Subvention Projectbeheer Standaard",
                "spokenText": "Hanteer vanaf de beschikking een simpel vier-stappen ritme: begin met een gezamenlijke administratie-kick-off, doe ieder halfjaar een voortgangs- en kostentoets op die zeventig procent en voortgang, stuur bij afwijkingen direct vooraf een wijzigingsverzoek en rond binnen dertien weken na het project keurig de vaststelling af. Zo behouden alle partners hun maximale subsidie.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Projectbeheer Cycle",
                    "subheading": "Van beschikking naar probleemloze uitbetaling slottermijn",
                    "items": [
                        {"label": "1. Kick-off Admin", "value": "Week 1", "note": "Projectcode uren/facturen bij alle partners inrichten", "tone": "primary"},
                        {"label": "2. Halfjaar-check", "value": "Balans & Mijlpalen", "note": "Bewaken 70%-partnergrens en voortgangsrapportage", "tone": "warning"},
                        {"label": "3. Eindvaststelling", "value": "< 13 wkn", "note": "Eindverslag, kostenoverzicht en evt. accountant indienen", "tone": "success"}
                    ],
                    "callout": "Een uurtje administratieve kick-off voorkomt maanden ellende bij eindafrekening."
                }
            }
        ],
        "quiz": [
            {
                "question": "Hoeveel tijd heeft een MIT R&D-consortium na afloop van het project doorgaans om de aanvraag tot vaststelling in te dienen (en wanneer is meestal een controleverklaring nodig)?",
                "options": [
                    "Binnen 13 weken na de einddatum; vanaf €125.000 subsidie geldt doorgaans een controleverklaring (check beschikking voor provinciale uitzonderingen)",
                    "Binnen 2 jaar na de einddatum; nooit een controleverklaring nodig",
                    "Binnen 2 weken na einde project; verplicht vanaf €25.000",
                    "Er is geen eindvaststelling als de techniek niet op de markt komt"
                ],
                "correct": 0,
                "explanation": "De vaststellingsaanvraag moet standaard binnen 13 weken na afloop van het project worden ingediend; vanaf €125.000 subsidie is landelijk een accountantsproduct verplicht (sommige regio's hanteren andere grenzen).",
                "citation": "RVO Vaststelling MIT R&D 2026"
            },
            {
                "question": "Wat gebeurt er als een van de twee mkb-partners uit een MIT R&D-consortium halverwege stopt en het andere bedrijf zonder melding in zijn eentje het project afmaakt?",
                "options": [
                    "Niets, de overblijver krijgt gewoon alle subsidie uitbetaald",
                    "De wettelijke eis van samenwerking (min. 2 onafhankelijke mkb'ers) vervalt, waardoor RVO de volledige subsidie kan intrekken en voorschotten kan terugvorderen",
                    "Alleen het gedeelte van de gestopte partner wordt geschrapt",
                    "De termijn wordt automatisch verdubbeld"
                ],
                "correct": 1,
                "explanation": "Samenwerking tussen minstens twee onafhankelijke mkb'ers is een kernvoorwaarde; zonder tijdige vervangende partner en goedkeuring vervalt de subsidiegrondslag.",
                "citation": "RVO Projectwijzigingen MIT R&D"
            },
            {
                "question": "De bouw van een prototype loopt 4 maanden vertraging op voorbij de einddatum in de beschikking. Wat moet het consortium doen?",
                "options": [
                    "Gewoon doorwerken en achteraf bij vaststelling uitleggen waarom het langer duurde",
                    "Vóórdat de einddatum verstrijkt via het loket een gemotiveerd uitstel-/verlengingsverzoek indienen",
                    "Alle uren na de einddatum verplaatsen naar data vóór de einddatum",
                    "Een nieuwe MIT Haalbaarheid aanvragen"
                ],
                "correct": 1,
                "explanation": "Kosten gemaakt na de formele einddatum tellen alleen mee als vóóraf door RVO of het regionale loket schriftelijk verlenging is verleend.",
                "citation": "Kaderbesluit nationale EZK- en LNV-subsidies"
            },
            {
                "question": "Na 2 jaar onderzoek blijkt de beoogde AI-machine technisch onhaalbaar voor de markt. Moet de ondernemer het MIT R&D-subsidiebedrag terugbetalen?",
                "options": [
                    "Ja, 100% terugbetaling bij een mislukt R&D-traject",
                    "Ja, 50% boete over de kosten",
                    "Nee, MIT R&D kent een inspanningsverplichting (geen resultaatverplichting), mits alle uren/kosten aantoonbaar volgens het plan zijn uitgevoerd",
                    "Alleen als er WBSO is gebruikt"
                ],
                "correct": 2,
                "explanation": "R&D kent technisch risico; zolang het onderzoek volgens plan is uitgevoerd en netjes geadministreerd, wordt bij technisch falen niet teruggevorderd.",
                "citation": "Handleiding MIT R&D 2026"
            },
            {
                "question": "Wat is het grootste risico als een penvoerder €20.000 meer kosten maakt terwijl de partner €30.000 minder uitgeeft dan begroot?",
                "options": [
                    "Dat het aandeel van de penvoerder bij eindvaststelling boven de maximale 70%-grens per partner uitkomt",
                    "Dat het WBSO-tarief stijgt van 36% naar 50%",
                    "Dat de BREEAM-score vervalt",
                    "Er is nooit een maximum kostenaandeel per partner bij vaststelling"
                ],
                "correct": 0,
                "explanation": "Ook bij de eindvaststelling toetst RVO of geen enkele partner meer dan 70% van de subsidiabele kosten voor zijn rekening heeft genomen.",
                "citation": "RVO MIT R&D Voorwaarden 2026"
            },
            {
                "question": "Welke bewijsstukken zijn onmisbaar om ingehuurde derdenkosten bij eindvaststelling goedgekeurd te krijgen?",
                "options": [
                    "Alleen een offerte van de leverancier",
                    "De factuur op naam van de partner én het daadwerkelijke bankafschrift / betaalbewijs dat de factuur is voldaan",
                    "Een interne schatting in Excel",
                    "Een mailtje van de accountant na einddatum"
                ],
                "correct": 1,
                "explanation": "Bij vaststelling moeten zowel facturen als bijbehorende betaalbewijzen sluitend aantonen dat de derdenkosten daadwerkelijk zijn betaald.",
                "citation": "RVO Administratieve Verplichtingen 2026"
            }
        ],
        "onePager": [
            {"title": "2 Jaar Looptijd", "body": "Standaard looptijd 24 maanden; verlenging altijd vooraf aanvragen vóór einddatum."},
            {"title": "Inspanningsverplichting", "body": "Mislukte R&D hoeft niet terugbetaald, mits volgens plan uitgevoerd en correct geadministreerd."},
            {"title": "Uren- & Bankbewijs", "body": "Sluitende dag-/projecturen en facturen met bankafschrift voor elke deelnemende partner."},
            {"title": "Partneruitval? Direct Melden", "body": "Vervangende onafhankelijke MKB-partner nodig + wijzigingsverzoek om subsidieverval te voorkomen."},
            {"title": "70%-Balans Bewaken", "body": "Controleer ook bij nacalculatie dat geen enkele partner > 70% van de gerealiseerde kosten draagt."},
            {"title": "Voorschotten (~80–90%)", "body": "Uitbetaling in voorschottermijnen; laatste slottermijn volgt na formele vaststelling."},
            {"title": "Controleverklaring", "body": "Let op grens van €125.000 subsidie (of provinciale eis in beschikking) voor accountantscontrole."},
            {"title": "Vaststelling < 13 Weken", "body": "Eindrapport + financiële eindafrekening binnen 13 weken na projecteinde indienen."}
        ]
    },
    {
        "id": 116,
        "code": "Module 116",
        "scheme": "MIT R&D",
        "track": "MIT R&D: Begroting, Consortium & Praktijk",
        "level": "Verdieping",
        "schemeType": "Subsidie (Direct cash)",
        "allocationType": "Kwaliteitstender (9 jun – 15 sep)",
        "title": "Praktijkcases MIT R&D: IT + Machinebouw, Agritech & Medtech/Chemie",
        "durationSec": 420,
        "durationLabel": "7:00",
        "estManualReadMin": 60,
        "teams": ["IT", "Industrie", "Agrarisch", "Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Subvention MIT R&D Portfolio 2026 & Topsector KIA Praktijkvoorbeelden",
        "legalBasis": "Regeling nationale EZK- en LNV-subsidies · MIT R&D Casuïstiek",
        "context": {
            "policyWhy": "Subsidieadviseurs moeten niet alleen de juridische regels kennen, maar ook direct herkennen welke sectorkoppelingen in de RVO-praktijk hoog scoren in de tender. Combinaties van IT/AI met maakindustrie, robotisering in de agrifood en hoogwaardige medtech/biobased chemie bewijzen bij uitstek complementaire samenwerking en leveren zowel MIT R&D (35%) als hoge aanvullende WBSO- en doorontwikkelingswaarde (DEI+).",
            "clientSignals": [
                "\"Wij bouwen industriële verpakkingsmachines en werken voor AI-kwaliteitscontrole samen met een softwarehuis\" → Schoolvoorbeeld MIT R&D Klein (€50k–€200k) of AI-tender!",
                "\"Een kwekerij en een drone-/sensorbouwer willen samen ziektes vroeg opsporen met hyperspectrale camera's\" → Perfecte Topsector Agri&Food + HTSM-match voor MIT R&D!",
                "\"Twee biobased startups ontwikkelen samen een nieuwe enzymatische scheidingstechniek uit reststromen\" → Toets zorgvuldig onafhankelijkheid én scheid onderzoeks- vs. testuren voor MIT Groot (€200k–€350k)!",
                "\"Ons medtech-bedrijf zoekt €1,2 miljoen subsidie voor een klinische productielijn\" → MIT R&D stopt bij €350k (Groot); kijk direct naar WBSO + DEI+ of Europese EIC/Eurostars!",
                "\"Een van de drie consortiumpartners is een universiteit of hogeschool\" → Let op: universiteiten mogen binnen MIT R&D géén directe consortiumpartner met subsidie zijn (wel inhuren als derdenkosten zonder opslag!).",
                "\"Na de MIT R&D willen we de eerste grote praktijkinstallatie bij een fabriek testen\" → Ideale doorstroming op de TRL-ladder van MIT R&D (TRL 4–7) naar DEI+ Pilot/Demo (TRL 6–8)!"
            ],
            "practiceCases": [
                {
                    "label": "Casus A · IT + Maakindustrie (Klein R&D)",
                    "title": "Vision-AI & robotarm voor circulaire kunststofsortering (€500.000 kosten)",
                    "sector": "IT + Industrie (2 onafhankelijke MKB'ers)",
                    "investment": "€300.000 Machinebouwer (60%) + €200.000 AI-bedrijf (40%)",
                    "calculation": "35% MIT R&D = €175.000 (€105k + €70k) + ~€110.000 WBSO op eigen S&O-uren (binnen 60% AGVV-cap)",
                    "outcome": "€285.000 totale steun (57% effectief) zonder verboden staatssteunoverschrijding."
                },
                {
                    "label": "Casus B · Agritech + Medtech/Chemie Groot R&D",
                    "title": "Precisiespuitrobot & biobased sensoren (€900.000 ontwikkelbudget)",
                    "sector": "Agrarisch + Hightech Chemie (3 onafhankelijke MKB'ers)",
                    "investment": "Partner A €420k (46,7%), Partner B €280k (31,1%), Partner C €200k (22,2%)",
                    "calculation": "35% MIT R&D Groot = €315.000 subsidie + derdenopdracht Wageningen UR (€90.000 binnen cap)",
                    "outcome": "Hoog scorend KIA-dossier dat na 2 jaar rechtstreeks doorstroomt naar DEI+ demonstratie."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1",
                    "title": "Kennisinstelling opnemen als gesubsidieerde consortiumpartner",
                    "risk": "Universiteiten en TO2-instellingen zijn in MIT R&D uitgesloten als reguliere subsidiabele consortiumpartner, waardoor het hele plan onontvankelijk kan zijn.",
                    "recovery": "Neem alleen minimaal 2 onafhankelijke mkb'ers als consortiumpartner op en besteed specialistisch onderzoek aan de universiteit uit als derdenkosten."
                },
                {
                    "rank": "#2",
                    "title": "Projectkosten te klein of te groot voor gekozen schaal",
                    "risk": "Een aanvraag van €195.000 in Groot R&D (€200k–€350k) of €210.000 in Klein R&D (€50k–€200k) valt direct buiten de schaalgrenzen.",
                    "recovery": "Stel vooraf de netto subsidiabele kosten scherp af (Klein: €143k–€571k kosten; Groot: €572k–€1.000k kosten bij 35%)."
                },
                {
                    "rank": "#3",
                    "title": "Vergeten de vervolgroute (TRL 7–8) mee te schetsen",
                    "risk": "Een R&D-project dat zonder schaalvervolg blijft hangen scoort lager op economisch perspectief en duurzaam verdienpotentieel.",
                    "recovery": "Neem in het implementatiehoofdstuk expliciet een 3-jarenplan op na afloop (bijv. opschaling via DEI+, VEKI of commerciële uitrol)."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Complementaire match bouwen", "detail": "Verbind minstens 2 mkb'ers uit verschillende schakels (bijv. software/AI + hardware/agrariër)."},
                {"step": "2. Kennisinstelling positioneren", "detail": "Zet hogeschool/universiteit op de juiste manier in via derdenkosten of adviesraad (niet als subsidiepartner)."},
                {"step": "3. Schaalkeuze Klein vs. Groot", "detail": "Bereken bij 35% exact of €50k–€200k (Klein) of €200k–€350k (Groot) de beste slaagkans en begroting biedt."},
                {"step": "4. TRL-Doorstroomroute tekenen", "detail": "Positioneer MIT R&D tussen WBSO (dagelijkse uren) en DEI+/VEKI (vervolgdemoschaal) voor maximaal klantrendement."}
            ],
            "nlBestPractice": "Kijk bij elk WBSO-klantbezoek in IT of maakindustrie naar de vraag 'Welke klant, leverancier of zustersector mist deze module nog voor zijn eigen innovatie?'. Vaak levert één gerichte koppeling tussen twee Subvention-klanten een kant-en-klaar MIT R&D-consortium op.",
            "stackingLinks": [
                {"label": "MIT R&D Basis: Klein vs. Groot & Zomer Tender 2026", "relation": "Alternatief", "targetModuleId": 105},
                {"label": "Stapelen van MIT R&D met WBSO binnen AGVV", "relation": "Combineren", "targetModuleId": 113},
                {"label": "Doorgroeien van TRL 4–7 naar DEI+ Pilot/Demo (TRL 6–8)", "relation": "Vervolgstap", "targetModuleId": 81}
            ]
        },
        "scenes": [
            {
                "title": "1. Waarom Cross-Sectorale Consortia Winnen",
                "durationSec": 70,
                "citation": "RVO MIT R&D Praktijk 2026 & Topsectoren",
                "spokenText": "Welkom bij Module 116, ons slotoverzicht vol concrete Nederlandse praktijkcases voor MIT R&D. Waar twee bedrijven uit exact dezelfde sector snel verdacht worden van simpel uitbesteed werk, scoren combinaties zoals een AI-specialist met een machinebouwer of een biobased chemiebedrijf met een agrarische verwerker steevast bovenaan in de tender.",
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Sterke Sectorkoppelingen MIT R&D",
                    "subheading": "Waarom complementaire ketens hoger ranken in de tender",
                    "items": [
                        {"label": "IT + Machinebouw", "value": "Klein / AI", "note": "Algoritmes gecombineerd met fysieke machinebesturing", "tone": "primary"},
                        {"label": "Agritech + Sensoren", "value": "Agri&Food", "note": "Precisielandbouw, vision-drones en gewasreductie", "tone": "success"},
                        {"label": "Medtech / Chemie", "value": "Groot R&D", "note": "Biobased processen, diagnostiek & schaalbare productie", "tone": "warning"}
                    ],
                    "callout": "Zoek steeds twee schakels met complementair intellectueel eigendom en een gezamenlijk eindproduct."
                }
            },
            {
                "title": "2. Rol van Kennisinstellingen & Schaalkeuzes",
                "durationSec": 70,
                "citation": "Regeling nationale EZK- en LNV-subsidies §3.16a",
                "spokenText": "Let bij deze praktijkcases op een veelgemaakte ontwerpfout: mag een universiteit of TNO meedoen in een MIT R&D-samenwerking? Niet als directe gesubsidieerde consortiumpartner — MIT is er uitsluitend voor het mkb. Je mag die kennisinstelling wél uitstekend inhuren als betaalde derdenopdracht, waarmee de twee mkb-partners ook wetenschappelijk op topniveau scoren.",
                "slide": {
                    "type": "rules-list",
                    "heading": "Schaalbandbreedtes & Kennisinstellingen",
                    "subheading": "Exacte kostenomvang en rolverdeling in 2026",
                    "items": [
                        {"label": "Klein R&D (35%)", "value": "€50k – €200k", "note": "Totale projectkosten ca. €143.000 tot €571.000", "tone": "primary"},
                        {"label": "Groot R&D (35%)", "value": "€200k – €350k", "note": "Totale projectkosten ca. €572.000 tot €1.000.000", "tone": "success"},
                        {"label": "Universiteit / TO2", "value": "Alleen derden", "note": "Inhuren op factuur toegestaan; geen directe consortiumpartner", "tone": "error"}
                    ],
                    "callout": "Kies bij een projectbegroting rond €570.000 scherp tussen het plafond van Klein of start van Groot."
                }
            },
            {
                "title": "3. Casus A: IT + Maakindustrie (Circulaire Robot)",
                "durationSec": 70,
                "citation": "Subvention Adviespraktijk IT & Industrie",
                "spokenText": "In Casus A bouwen een AI-softwarebedrijf en een machinebouwer samen een vision-gestuurde sorteerrobot voor kunststofafval. Totale projectkosten: vijfhonderdduizend euro, netjes zestig om veertig procent verdeeld. Vijfendertig procent MIT geeft honderdvijfenzeventigduizend euro cash, en op de eigen uren pakken beide partners samen nog circa honderdtienduizend euro WBSO-voordeel binnen de AGVV-grens.",
                "slide": {
                    "type": "case-math",
                    "heading": "Casus A: AI-Sorteerrobot (Klein R&D)",
                    "subheading": "€500k project van AI-specialist (40%) + Machinebouwer (60%)",
                    "items": [
                        {"label": "MIT R&D (35%)", "value": "€175.000", "note": "Machinebouwer €105k + AI-partner €70k (onder 70%-grens)", "tone": "primary"},
                        {"label": "Aanvullende WBSO", "value": "~€110.000", "note": "Loonheffingskorting binnen het 60% AGVV-steunplafond", "tone": "success"},
                        {"label": "Effectieve steun", "value": "€285.000 (57%)", "note": "Geen terugbetaling bij mislukt commercieel vervolg", "tone": "success"}
                    ],
                    "callout": "Combinatie van hardware en AI-software geeft maximale score op vernieuwing én samenwerking."
                }
            },
            {
                "title": "4. Casus B: Agritech & Biobased Groot R&D",
                "durationSec": 70,
                "citation": "Subvention Agri&Food / HTSM Cases 2026",
                "spokenText": "In Casus B werken drie onafhankelijke mkb'ers in agritech en biobased chemie samen aan een precisiespuitrobot met biologische gewassensoren. Totale begroting: negenhonderdduizend euro, verdeeld in zesenveertig, éénendertig en tweeëntwintig procent, plus een gerichte onderzoeksopdracht aan Wageningen UR van negentigduizend euro. Resultaat: driehonderdvijftienduizend euro MIT Groot-subsidie én een directe opstap richting DEI+.",
                "slide": {
                    "type": "signals",
                    "heading": "Casus B: Agritech Groot R&D (€315.000)",
                    "subheading": "3 MKB-partners + Wageningen UR als derdenopdracht",
                    "items": [
                        {"label": "Kostenbalans", "value": "47 / 31 / 22%", "note": "Ruim onder de 70%-limiet voor elke afzonderlijke partner", "tone": "success"},
                        {"label": "WUR-opdracht", "value": "€90.000 derden", "note": "Wetenschappelijke validatie zonder partnerprobleem", "tone": "primary"},
                        {"label": "TRL-Vervolg", "value": "Naar DEI+ / VEKI", "note": "Doorontwikkelen van TRL 7 naar eerste praktijkdemo", "tone": "warning"}
                    ],
                    "callout": "Schets in het tenderplan altijd al het commerciële en subsidietechnische vervolg na jaar 2."
                }
            },
            {
                "title": "5. Valkuilen bij Multi-Partner Projectontwerp",
                "durationSec": 65,
                "citation": "RVO Praktijkervaringen MIT R&D",
                "spokenText": "Let bij zulke consortia op drie ontwerpvalkuilen die wij wekelijks in de RVO-praktijk zien: ten eerste een universiteit direct op het aanvraagformulier als partner zetten, ten tweede precies rond de grens van tweehonderdduizend euro subsidie buiten Klein of Groot vallen door afrondingen, en ten derde een te vaag einddoel na twee jaar zonder concreet schaalvervolg. Met de juiste indeling vermijd je alle drie.",
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top 3 Valkuilen Praktijkontwerp MIT R&D",
                    "subheading": "Voorkom diskwalificatie bij opzetten van het consortium",
                    "items": [
                        {"label": "Valkuil #1", "value": "Uni als partner", "note": "Kennisinstelling mag uitsluitend via derdenfactuur meedoen", "tone": "error"},
                        {"label": "Valkuil #2", "value": "Schaalgat €200k", "note": "Net onder €200k in Groot of boven €200k in Klein indienen", "tone": "warning"},
                        {"label": "Valkuil #3", "value": "Geen opschaalpad", "note": "Onduidelijk verdienmodel na afloop van het 2-jarig onderzoek", "tone": "error"}
                    ],
                    "callout": "Controleer de schaalgrenzen (€50k–€200k vs. €200k–€350k) op basis van de exacte subsidiabele begroting."
                }
            },
            {
                "title": "6. Hoe Subvention Klanten Actief Verbindt",
                "durationSec": 75,
                "citation": "Subvention Cross-Selling & TRL-Advies",
                "spokenText": "Daarmee heb je het volledige palet van WBSO en MIT R&D onder de knie. Gebruik jouw overzicht actief bij ieder klantgesprek: zie je een softwareklant én een machinebouwer in je eigen portefeuille die samen een technisch knelpunt oplossen? Breng ze bij elkaar, positioneer kennisinstellingen netjes als betaalde derdenkosten, reken Klein versus Groot én WBSO-stapeling door en leg direct de route naar DEI+ open.",
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Subvention Matchmaking-Routine (TRL 3 → 8)",
                    "subheading": "Van individuele WBSO-klant naar winnend MIT R&D-consortium",
                    "items": [
                        {"label": "1. Match spotten", "value": "IT + Hardware", "note": "Verbind complementaire mkb-klanten in je eigen portefeuille", "tone": "primary"},
                        {"label": "2. Structuur & Schaal", "value": "Klein vs. Groot", "note": "Keninstelling als derden; check 70%-grens & WBSO", "tone": "warning"},
                        {"label": "3. Vervolgroute", "value": "DEI+ / Innovatiebox", "note": "Koppel 2-jarig R&D-succes direct aan praktijkdemo en 9% Vpb", "tone": "success"}
                    ],
                    "callout": "Goed advies verbindt niet alleen regelingen, maar ook de juiste mkb-bedrijven aan elkaar."
                }
            }
        ],
        "quiz": [
            {
                "question": "Een machinebouwer en een softwarebedrijf willen samenwerken met een Nederlandse universiteit in een MIT R&D-project. Hoe mag de universiteit deelnemen?",
                "options": [
                    "Als volwaardige derde consortiumpartner die zelf 35% subsidie ontvangt",
                    "Alleen als ingehuurde kennisinstelling (derdenkosten op factuurbasis) voor een van de mkb-partners, niet als subsidieontvangende consortiumpartner",
                    "Universiteiten zijn volledig verboden in elk deel van MIT R&D, ook als opdrachtnemer",
                    "Uitsluitend als penvoerder van het project"
                ],
                "correct": 1,
                "explanation": "Alleen mkb-ondernemingen kunnen consortiumpartner zijn in MIT R&D; kennisinstellingen mogen wel tegen marktconforme/directe derdenkosten worden ingehuurd.",
                "citation": "Regeling nationale EZK- en LNV-subsidies §3.16a"
            },
            {
                "question": "Bij een totale projectbegroting van €500.000 (35% MIT R&D = €175.000) in Casus A (AI-sorteerrobot), in welk loket/schaal valt het project?",
                "options": [
                    "MIT Haalbaarheid",
                    "MIT R&D Klein (€50.000 – €200.000 subsidie)",
                    "MIT R&D Groot (€200.000 – €350.000 subsidie)",
                    "DEI+ Demonstratieprojecten"
                ],
                "correct": 1,
                "explanation": "€175.000 subsidie ligt tussen €50.000 en €200.000 en behoort daarmee tot een Klein R&D-samenwerkingsproject.",
                "citation": "RVO MIT R&D 2026"
            },
            {
                "question": "Wat is de minimale totale projectbegroting die nodig is om in de hoogste schaal 'MIT R&D Groot' (€200.000 – €350.000 bij 35%) mee te doen?",
                "options": [
                    "€200.000 totale projectkosten",
                    "Circa €571.429 aan totale subsidiabele projectkosten (35% = €200.000)",
                    "€1.000.000 minimaal",
                    "€350.000 totale kosten"
                ],
                "correct": 1,
                "explanation": "Omdat het subsidiepercentage 35% bedraagt, vereist de ondergrens van €200.000 subsidie minimaal €571.429 aan subsidiabele kosten.",
                "citation": "RVO MIT R&D Begroting 2026"
            },
            {
                "question": "Welke combinatie van twee Nederlandse mkb-partners scoort doorgaans het sterkst op 'Complementariteit & Vernieuwing' in een MIT R&D-tender?",
                "options": [
                    "Twee dochterbedrijven van dezelfde DGA",
                    "Twee concurrerende dakdekkers die standaardpanelen leggen",
                    "Een IT-/AI-specialist (algoritmes/data) en een industriële machinebouwer of agritech-producent met eigen domeinkennis",
                    "Eén eenmanszaak en een basisschool"
                ],
                "correct": 2,
                "explanation": "Onafhankelijke mkb'ers die verschillende disciplines (zoals software/AI en mechatronica/agritech) bundelen laten de sterkste complementaire vernieuwing zien.",
                "citation": "RVO Beoordelingspraktijk MIT R&D"
            },
            {
                "question": "Als een mkb-consortium uit Casus A (IT + Machinebouw) ná het 2-jarige MIT R&D-project klaar is op TRL 7 voor de eerste grote praktijktest bij een afvalverwerker, welke regeling is dan de logische vervolgstap?",
                "options": [
                    "MIT Haalbaarheid (TRL 3–4)",
                    "DEI+ Pilot- of Demonstratieproject (TRL 6–8) voor energie-/klimaatinnovatie",
                    "DUMAVA voor scholen",
                    "Nog een keer exact hetzelfde MIT Haalbaarheid aanvragen"
                ],
                "correct": 1,
                "explanation": "Op de Nederlandse TRL-ladder volgt na de R&D-ontwikkeling (MIT R&D, TRL 4–7) de praktijkschaal-test via DEI+ (TRL 6–8).",
                "citation": "Subvention TRL-Ladder 2026"
            },
            {
                "question": "Hoe verhoudt de totale effectieve steun zich in Casus A wanneer €175.000 MIT R&D (35%) wordt gecombineerd met ca. €110.000 WBSO-voordeel op €500.000 kosten?",
                "options": [
                    "Dat is verboden omdat MIT R&D en WBSO nooit samen mogen",
                    "Het levert €285.000 (57%) totale steun op, mits de som per partner binnen de relevante AGVV-steunplafonds (bijv. 50%/60% experimentele ontwikkeling) blijft",
                    "De WBSO wordt automatisch gekort tot nul",
                    "De subsidie moet na 1 jaar worden terugbetaald"
                ],
                "correct": 1,
                "explanation": "WBSO en MIT R&D zijn uitstekend combineerbaar zolang per mkb-partner het cumulatieve AGVV-staatssteunmaximum wordt gerespecteerd.",
                "citation": "RVO & Europese Staatssteun (AGVV art. 25)"
            }
        ],
        "onePager": [
            {"title": "Winnende Combinaties", "body": "IT/AI + Maakindustrie, Agritech + Sensoren en Biobased Chemie + Verwerker ranken bovenaan."},
            {"title": "Universiteit / TO2", "body": "Inhuren op derdenfactuur is toegestaan; nooit opvoeren als directe consortiumpartner."},
            {"title": "Klein vs. Groot (35%)", "body": "Klein (€50k–€200k subsidie ≈ €143k–€571k kosten); Groot (€200k–€350k ≈ €572k–€1M)."},
            {"title": "Consortium-Balans", "body": "Minimaal 2 onafhankelijke mkb'ers en geen enkele partner > 70% van de subsidiabele kosten."},
            {"title": "WBSO-Combinatie", "body": "Stapel MIT R&D (35%) met WBSO (36%/50%) en bewaak per partner het AGVV-steunplafond."},
            {"title": "TRL-Vervolg (DEI+)", "body": "Schets in het tenderplan de doorgroei van TRL 7 naar een DEI+ praktijkdemonstratie of marktuitrol."},
            {"title": "9% Innovatiebox", "body": "Door de parallelle WBSO-verklaring behouden partners ook toegang tot de 9% Innovatiebox op winst."},
            {"title": "Portefeuille-Match", "body": "Koppel actief twee niet-verbonden mkb-klanten in jouw Subvention-portefeuille tot een nieuw consortium."}
        ]
    }
])

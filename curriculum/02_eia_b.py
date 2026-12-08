"""Subvention Academy — Curriculum Pack 2: EIA Verdieping, Cat. B–F & Proces (Modules 16–30).

Bevat 15 diepgaande adviesmodules (ID 16 t/m 30) over Categorie B (Processen deel 2),
Categorie C–F (Transport, Duurzame Energie, Netbalancering, Energietransitie) en
het volledige RVO-Portaal-, Bewijslast-, Audit- en Jaarovergangsproces voor 2026.
"""

MODULES = []

MODULES.extend([
    {
        "id": 16,
        "code": "Module 16",
        "scheme": "EIA",
        "track": "Cat. B · Processen (Deel 2)",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Datacenters & Serverruimten (Cat. B): Vrije Koeling, Direct-to-Chip & PUE",
        "durationSec": 420,
        "durationLabel": "7:00",
        "estManualReadMin": 60,
        "teams": ["IT", "Industrie", "Vastgoed"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026 (versie 05-03-2026), Cat. B Processen (codes 220219, 220221, 320000, 420000)",
        "legalBasis": "Art. 3.42 Wet IB 2001; Uitvoeringsregeling EIA 2001 (Stcrt. 2025, 43281), Bijlage Cat. B",
        "context": {
            "policyWhy": (
                "Datacenters en bedrijfsserverruimten verbruiken continu veel elektriciteit voor zowel IT-apparatuur als mechanische koeling. "
                "Door de explosieve groei van AI- en GPU-clusters stijgt de vermogensdichtheid per rack tot boven de 30 kW, waardoor luchtkoeling tekortschiet. "
                "De overheid plaatst koel- en energiebesparingsinvesteringen voor datacenters en serverruimten expliciet in Categorie B (Processen) van de Energielijst 2026 "
                "om vrije koeling, rackkoeling, Direct-to-Chip-vloeistofkoeling en restwarmtebenutting fiscaal aan te jagen via 40% EIA."
            ),
            "clientSignals": [
                "\"We bouwen een nieuwe kantoorvleugel met daarin een afgesloten serverruimte\" → Direct toetsen onder Cat. B (Processen), níet Cat. A (Bedrijfsgebouwen), en check vrije koeling (220219).",
                "\"Onze AI-racks gaan naar 45 kW per kast en krijgen Direct-to-Chip koeling\" → Onderzoek eerst specifieke code 220221 (energiezuinige rackkoeling) voordat je uitwijkt naar 420000.",
                "\"We willen onze PUE verlagen van 1,55 naar 1,18 met nieuwe koelers\" → Bereken exact de koelbesparing per deelinstallatie en bewaak de 3-maanden meldtermijn na opdracht.",
                "\"De serverruimte krijgt een adiabatisch koelsysteem naast de bestaande chillers\" → Check of het bestaande datacenter onder code 220219 (vrije koeling) kwalificeert.",
                "\"We leveren de restwarmte van de racks terug aan een warmtenet of kantoor-WKO\" → Splits warmteafgifte en opslag; check samenloop met 260405 en VEKI/DEI+.",
                "\"De IT-apparatuur en nieuwe servers zitten ook in de hoofdofferte\" → Direct schrappen uit de EIA-grondslag: servers, switches en UPS-noodstroom voor IT-continuïteit zijn uitgesloten onder 220219/220221."
            ],
            "practiceCases": [
                {
                    "label": "Praktijkcasus A · Bestaand datacenter",
                    "title": "Retrofit vrije buitenluchtkoeling en koude-gangafsluiting in regionaal datacenter",
                    "sector": "IT & Colocatie (Vpb-tarief 25,8%)",
                    "investment": "€420.000 (code 220219, besteld op 14-04-2026)",
                    "calculation": "40% EIA-aftrek = €168.000 extra winstaftrek × 25,8% Vpb (PUE daalt van 1,52 naar 1,22)",
                    "outcome": "€43.344 netto belastingvoordeel (~10,32% van de investering) bovenop reguliere afschrijving en circa 620.000 kWh stroombesparing per jaar."
                },
                {
                    "label": "Praktijkcasus B · GPU-cluster vloeistofkoeling",
                    "title": "Direct-to-Chip rackkoeling en vloeistofdistributie voor AI-rekencluster",
                    "sector": "IT-dienstverlening & High Performance Computing (Vpb-tarief 25,8%)",
                    "investment": "€280.000 voor CDU-units, manifolds en koelplaten (code 220221, excl. €950.000 GPU-servers)",
                    "calculation": "40% EIA over €280.000 = €112.000 extra winstaftrek × 25,8% Vpb (servers uitgesloten)",
                    "outcome": "€28.896 netto belastingvoordeel via tijdige melding binnen 3 maanden na opdrachtbevestiging van de koelinstallatie."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Topvalkuil #1",
                    "title": "IT-hardware of algemene bouwkosten meemeldden onder koelcodes",
                    "risk": "RVO schrapt bij technische controle genadeloos servers, racks zelf, verhoogde vloeren, brandblusinstallaties en noodstroomaggregaten, waardoor soms ook de minimumdrempel of het vertrouwen in het dossier sneuvelt.",
                    "recovery": "Laat de installateur en leverancier vóór opdrachtbevestiging de offerte opsplitsen in zuivere koel-/WTW-componenten en niet-subsidiabele IT- of bouwkosten."
                },
                {
                    "rank": "Topvalkuil #2",
                    "title": "Datacenter onterecht als gebouwinstallatie in Cat. A proberen te melden",
                    "risk": "Adviseurs zoeken onder klimaatinstallaties in Cat. A (Bedrijfsgebouwen), waar comfortkoeling andere normen en uitsluitingen heeft of helemaal niet op de lijst staat.",
                    "recovery": "Volg de vaste Energielijst-indeling: serverruimten (voetnoot 13) en datacenters vallen altijd onder Cat. B (Processen), codes 220219, 220221 of generiek 320000/420000."
                },
                {
                    "rank": "Topvalkuil #3",
                    "title": "Nieuwbouw-datacenter melden onder 220219 (dat alleen voor bestaande datacenters geldt)",
                    "risk": "Code 220219 geldt voor vrije koeling van serverruimten of *bestaande* datacenters; bij een nieuw groot datacenter wijst RVO 220219 af als de code-eis niet aansluit.",
                    "recovery": "Toets bij nieuwbouw eerst of componenten onder 220221 (rackkoeling) passen en reken anders vooraf een sluitende TVT-onderbouwing (5–15 jaar) onder 420000 door."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Functie & categorie bepalen", "detail": "Stel vast of sprake is van een serverruimte (voetnoot 13: primaire ICT-functie) of (bestaand/nieuw) datacenter onder Categorie B (Processen)."},
                {"step": "2. Specifieke vs. generieke code checken", "detail": "Toets eerst specifieke [W]-codes 220219 (vrije koeling) en 220221 (rackkoeling); gebruik pas 320000/420000 bij innovatieve Direct-to-Chip- of immersiesystemen zonder specifieke dekking."},
                {"step": "3. Koel- en PUE-offerte splitsen", "detail": "Isoleer koelmachines, warmtewisselaars, CDU's, leidingwerk en regeltechniek scherp van IT-racks, servers, UPS en algemene bouwkundige voorzieningen."},
                {"step": "4. Bewijslast borgen & melden", "detail": "Verzamel datasheets (inlaattemperatuur, vrije-koelingsuren, PUE-berekening) en dien binnen 3 maanden na opdrachtbevestiging in via Mijn RVO."}
            ],
            "nlBestPractice": (
                "Nederland kent meer dan 90% van het jaar buitentemperaturen onder 21 °C, waardoor vrije koeling in combinatie met verhoogde "
                "ASHRAE-inlaattemperaturen (tot 27 °C) en hot/cold-aisle containment enorme besparingen oplevert. Vraag de installateur altijd om "
                "een gesplitste stuklijst én een jaarbelastingsduurkromme met vrije-koelingsuren, zodat RVO-technici de EIA-toets zonder vragenbrief kunnen afhandelen."
            ),
            "stackingLinks": [
                {"label": "Basispakket Energielijst & 3-maanden termijn (EIA)", "relation": "Vervolgstap", "targetModuleId": 1},
                {"label": "Generieke procescode 320000 & 420000 berekenen", "relation": "Combineren", "targetModuleId": 18},
                {"label": "Energie-efficiënte IT-koeling & circulaire restwarmte onder MIA\\Vamil", "relation": "Alternatief", "targetModuleId": 31}
            ]
        },
        "scenes": [
            {
                "title": "1. Waarom Datacenters in Categorie B Vallen",
                "durationSec": 65,
                "citation": "Brochure EIA – Energielijst 2026, Inleiding Categorieën & voetnoot 13",
                "spokenText": (
                    "Welkom bij module zestien over datacenters en serverruimten. Een veelgemaakte fout in de adviespraktijk is het zoeken naar koelinstallaties "
                    "in Categorie A voor bedrijfsgebouwen. De Energielijst 2026 bepaalt echter heel expliciet dat investeringen voor datacenters en serverruimten "
                    "altijd onder Categorie B, Processen, vallen. Waarom is dat belangrijk? In een datacenter is warmteafvoer geen comfortkoeling voor mensen, "
                    "maar een continu industrieel proces rond ICT-apparatuur. Voetnoot dertien definieert een serverruimte als een ruimte met als primaire functie "
                    "het huisvesten en laten functioneren van ICT-apparatuur. Die processtatus opent de deur naar specifieke codes én generieke procescodes."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Datacenters & Serverruimten in EIA 2026",
                    "subheading": "Altijd beoordelen onder Categorie B · Processen (niet Cat. A)",
                    "items": [
                        {"label": "EIA-aftrek 2026", "value": "40%", "note": "~10,3% netto bij 25,8% Vpb", "tone": "primary"},
                        {"label": "Categorie", "value": "Cat. B", "note": "Processen (voetnoot 13 ICT)", "tone": "success"},
                        {"label": "Kern-codes", "value": "220219 / 220221", "note": "Vrije koeling & Rackkoeling", "tone": "primary"},
                        {"label": "Maatwerk-route", "value": "320000 / 420000", "note": "Mits TVT tussen 5 en 15 jaar", "tone": "neutral"}
                    ],
                    "callout": "Servers, IT-racks en noodstroom voor ICT-continuïteit zijn altijd uitgesloten van de EIA-grondslag."
                }
            },
            {
                "title": "2. Specifieke Codes: 220219 en 220221",
                "durationSec": 75,
                "citation": "Energielijst 2026, codes 220219 en 220221 [W]",
                "spokenText": (
                    "Laten we naar de twee belangrijkste specifieke datacentercodes kijken. Code tweehonderdtweeëntwintig-nul-negentien ziet op vrije koeling "
                    "van serverruimten of van bestaande datacenters. In het Nederlandse klimaat kan vrije koeling met buitenlucht, eventueel ondersteund door "
                    "adiabatische verdamping en hot- of cold-aisle containment, het mechanische compressorverbruik drastisch terugdringen. Let op het woord "
                    "'bestaande' bij grote datacenters: bij een volledig nieuw datacenter past deze code dus niet zomaar. Code tweehonderdtweeëntwintig-nul-eenentwintig "
                    "richt zich op energiezuinige rackkoeling: denk aan in-row koelers, achterdeurwarmtewisselaars en vloeistofkoeling direct aan of in de serverracks."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Specifieke Datacentercodes op de Energielijst 2026",
                    "subheading": "Specifieke codes hebben altijd voorrang op generieke codes",
                    "items": [
                        {"label": "Code 220219 · Vrije koeling", "value": "Serverruimte of bestaand DC", "note": "Buitenluchtkleppen, indirecte vrije koeling en koude/warme gangafsluiting.", "tone": "success"},
                        {"label": "Code 220221 [W] · Rackkoeling", "value": "In-row / Rear-door / Vloeistof", "note": "Koeling direct bij de warmtebron in het rack voorkomt menging van luchtstromen.", "tone": "success"},
                        {"label": "Uitgesloten onderdelen", "value": "IT & Noodstroom", "note": "Racks zelf, servers, switches, vloerluiken en diesel-noodstroom tellen niet mee.", "tone": "error"},
                        {"label": "Voorrangsregel [W]", "value": "Verplicht eerst toetsen", "note": "Past de installatie onder 220219 of 220221, dan mag 320000/420000 nooit.", "tone": "warning"}
                    ],
                    "callout": "Vraag bij rackkoeling 220221 vooraf de volledige stuklijst op bij de koelingsleverancier."
                }
            },
            {
                "title": "3. Direct-to-Chip, Immersiekoeling & PUE-Daling",
                "durationSec": 75,
                "citation": "Energielijst 2026, codes 220221, 320000 en 420000; RVO PUE-toetsing",
                "spokenText": (
                    "Door AI-rekenkracht stijgt de warmtebelasting per rack razendsnel. Bij Direct-to-Chip vloeistofkoeling of immersiekoeling draait "
                    "vloeistof op dertig tot vijfenveertig graden Celsius, waardoor mechanische chillers bijna het hele jaar uit kunnen blijven en de "
                    "Power Usage Effectiveness, de PUE, zakt richting één komma één. Hoe meld je dat correct? Check eerst of de koeldistributie-unit "
                    "en rack-manifolds onder code tweeëntwintig-nul-twee-eenentwintig passen. Lukt dat bij een compleet nieuw systeem niet omdat het maatwerk "
                    "is, dan biedt generieke code vierhonderdtwintig-duizend uitkomst. Let wel op: je moet dan de PUE-verbetering ten opzichte van een "
                    "branchegangbaar datacenter en een terugverdientijd van vijf tot vijftien jaar aantonen."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Direct-to-Chip & PUE-verbetering in de Adviespraktijk",
                    "subheading": "Hoe lagere PUE en hogere watertemperaturen fiscaal kwalificeren",
                    "items": [
                        {"label": "PUE < 1,20 door vloeistof", "value": "Minder ventilator- & chillerlast", "note": "Directe warmteafvoer aan CPU/GPU verhoogt vrije-koelingsuren tot >95% per jaar.", "tone": "primary"},
                        {"label": "Direct-to-Chip (CDU + cold plates)", "value": "Check 220221 vs. 420000", "note": "Rack-gebonden vloeistofkoeling valt vaak onder 220221; totaal-loop nieuw onder 420000.", "tone": "success"},
                        {"label": "Restwarmte op 40–50 °C", "value": "Uitkoppeling naar warmtenet", "note": "Hogere koelwatertemperatuur maakt koppeling met warmtepomp of warmtenet rendabel.", "tone": "primary"},
                        {"label": "Strenge referentie bij 420000", "value": "Branchegangbaar nieuw DC", "note": "RVO vergelijkt met een modern referentiedatacenter, niet met een verouderde hal.", "tone": "warning"}
                    ],
                    "callout": "Een lagere PUE is op zichzelf géén EIA-code; het moet altijd gekoppeld zijn aan een specifieke of generieke code."
                }
            },
            {
                "title": "4. Praktijkrekenen: Splitsing IT vs. Koeltechniek",
                "durationSec": 70,
                "citation": "Brochure EIA 2026; Belastingdienst Vpb-tarief 25,8%",
                "spokenText": (
                    "In de praktijk komen we vaak turnkey-offertes tegen waarin een GPU-cluster als één totaalpakket wordt verkocht. Stel dat een klant "
                    "één komma drieëntwintig miljoen euro investeert in een nieuw AI-cluster, waarvan tweehonderdtachtigduizend euro zit in Direct-to-Chip "
                    "rackkoeling en CDU-units onder code tweehonderdtweeëntwintig-nul-eenentwintig, en negenhonderdvijftigduizend euro in de servers zelf. "
                    "Alleen het koelgedeelte van tweehonderdtachtigduizend euro komt in aanmerking voor EIA. Dat levert veertig procent aftrek op, dus "
                    "honderdtwaalfduizend euro extra winstaftrek, ofwel achtentwintigduizend achthonderdzesennegentig euro netto Vpb-voordeel. Laat "
                    "leveranciers daarom altijd een aparte post of aparte opdrachtbevestiging voor de koelinfrastructuur opstellen."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekenvoorbeeld: AI-Cluster Turnkey Offerte Splitsen",
                    "subheading": "Alleen de koelinfrastructuur vormt de EIA-grondslag",
                    "items": [
                        {"label": "Totale cluster-offerte", "value": "€1.230.000", "note": "Turnkey GPU-racks + Direct-to-Chip koeling.", "tone": "neutral"},
                        {"label": "Uitgesloten IT-servers", "value": "- €950.000", "note": "Servers, GPU's en netwerkswitches vallen buiten EIA.", "tone": "error"},
                        {"label": "EIA-grondslag (220221)", "value": "€280.000", "note": "CDU's, manifolds, pompen, warmtewisselaars & leidingen.", "tone": "primary"},
                        {"label": "40% EIA-aftrek → Netto", "value": "€28.896 netto", "note": "€112.000 extra aftrek × 25,8% Vpb (+ KIA check).", "tone": "success"}
                    ],
                    "callout": "Altijd vooraf de stuklijst splitsen zodat de besteldatum van de koelinstallatie helder vastligt."
                }
            },
            {
                "title": "5. Topvalkuilen bij Datacenter-Aanvragen",
                "durationSec": 65,
                "citation": "RVO Beoordelingspraktijk EIA; Energielijst 2026",
                "spokenText": (
                    "Wat gaat er bij datacenterdossiers het vaakst mis in de controle bij RVO? Ten eerste: het vergeten van de eis 'bestaand datacenter' "
                    "bij code tweehonderdtweeëntwintig-nul-negentien als het om een groot nieuw datacenter gaat. Ten tweede: onduidelijkheid over de exacte "
                    "luchtstroomscheiding of het ontbreken van vrije-koelingsuren in de onderbouwing. En ten derde: het meenemen van koelinstallaties voor "
                    "kantoorruimten die naast de serverruimte liggen. Als één koelmachine zowel de kantoortuin als de serverruimte koelt, eist RVO een "
                    "zuivere vermogens- of kostensplitsing, omdat kantoorcomfortkoeling op een andere manier wordt beoordeeld dan proceskoeling."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "3 Fatale Valkuilen bij Datacenter-Meldingen",
                    "subheading": "Voorkom vragenbrieven en gedeeltelijke afwijzingen",
                    "items": [
                        {"label": "Valkuil 1 · Nieuwbouw op 220219", "value": "Afgewezen bij groot nieuw DC", "note": "220219 geldt voor serverruimten en *bestaande* datacenters; nieuwbouw checkt 220221 of 420000.", "tone": "error"},
                        {"label": "Valkuil 2 · Gemengd kantoor/ICT", "value": "Comfortkoeling uitgesloten", "note": "Splits koelvermogen strikt als een chiller ook kantoorvloeren meekoelt.", "tone": "warning"},
                        {"label": "Valkuil 3 · Restwarmte > 150 m³", "value": "Buffervat-plafond", "note": "Warmteopslagvaten groter dan 150 m³ zijn uitgesloten tenzij in specifieke code opgenomen.", "tone": "warning"}
                    ],
                    "callout": "Leg PUE-simulatie en gescheiden koudwatercircuits vast vóórdat de aanvraag naar RVO gaat."
                }
            },
            {
                "title": "6. Adviesworkflow & Restwarmte-Kansen",
                "durationSec": 70,
                "citation": "Energielijst 2026 Cat. B & E; Subvention Adviesprotocol",
                "spokenText": (
                    "Tot slot de optimale adviesroute voor datacenters in tweeduizendzesentwintig. Begin met het checken van de functie en bouwstatus: "
                    "serverruimte, bestaand datacenter of nieuwbouw. Toets vervolgens de specifieke codes tweehonderdtweeëntwintig-nul-negentien en "
                    "eenentwintig. Kijk daarna direct verder dan de koeling zelf: koppelt het datacenter laagwaardige restwarmte uit naar een gebouw of "
                    "lokaal warmtenet? Dan komen warmtepompen, warmtewisselaars of opslag van overtollige warmte onder Categorie E weer in beeld, of kun "
                    "je voor grote industriële warmtenetkoppelingen zelfs kijken of een directe subsidie zoals DEI plus of VEKI interessanter is."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Van Serverruimte naar Warmte-Hub: Adviesstappen",
                    "subheading": "Stapelen en afbakenen van koeling en restwarmtebenutting",
                    "items": [
                        {"label": "Stap 1 · Codekeuze", "value": "220219 / 220221 / 420000", "note": "Bepaal per koelcomponent de juiste Cat. B-code en bewaak 3-maanden termijn.", "tone": "primary"},
                        {"label": "Stap 2 · Restwarmte", "value": "WTW & Warmtenet", "note": "Toets restwarmte-uitkoppeling apart of combineer met warmtelevering.", "tone": "success"},
                        {"label": "Stap 3 · Alternatieven", "value": "EIA vs. MIA\\Vamil / DEI+", "note": "Check bij innovatieve pilots of DEI+ (Module 81) of MIA (Module 31) meer biedt.", "tone": "neutral"},
                        {"label": "Stap 4 · Audit-dossier", "value": "Datasheets + PUE-bewijs", "note": "Voeg ASHRAE-setpoints, leidingschema's en gesplitste offertes bij.", "tone": "primary"}
                    ],
                    "callout": "Restwarmtelevering aan de omgeving opent vaak extra EIA- of DEI+-kansen naast de datacenterkoeling."
                }
            }
        ],
        "quiz": [
            {
                "question": "Onder welke hoofdcategorie van de Energielijst 2026 vallen investeringen voor koeling van datacenters en serverruimten?",
                "options": [
                    "Categorie A · Bedrijfsgebouwen",
                    "Categorie B · Processen",
                    "Categorie E · Energiebalancering"
                ],
                "correct": 1,
                "explanation": "De Energielijst 2026 plaatst bedrijfsmiddelen voor tuinbouwkassen, daglichtloze teeltruimten, datacenters en serverruimten expliciet onder Categorie B (Processen).",
                "citation": "Brochure EIA – Energielijst 2026, Overzicht categorieën"
            },
            {
                "question": "Een bedrijf bestelt een turnkey AI-rackoplossing van €800.000: €620.000 voor GPU-servers en racks, en €180.000 voor Direct-to-Chip rackkoeling onder code 220221. Welk bedrag komt in aanmerking voor EIA?",
                "options": [
                    "Het volledige bedrag van €800.000",
                    "Alleen €180.000 voor de energiezuinige rackkoeling en bijbehorende leiding-/CDU-componenten",
                    "Niets, want Direct-to-Chip koeling is altijd uitgesloten van EIA"
                ],
                "correct": 1,
                "explanation": "IT-apparatuur (servers, GPU's, switches) komt niet in aanmerking. Alleen het gesplitste koelgedeelte (€180.000) kwalificeert onder code 220221 (mits technisch passend).",
                "citation": "Energielijst 2026, code 220221"
            },
            {
                "question": "Wanneer moet je voorzichtig zijn met het melden van vrije koeling onder code 220219?",
                "options": [
                    "Bij een volledig nieuw te bouwen groot datacenter (dat geen serverruimte in een bestaand pand en geen bestaand datacenter is)",
                    "Bij een bestaande serverruimte in een kantoorpand",
                    "Wanneer het bedrijf vennootschapsbelasting betaalt"
                ],
                "correct": 0,
                "explanation": "Code 220219 is bestemd voor vrije koeling van serverruimten of *bestaande* datacenters. Voor een nieuw datacenter checkt men 220221 of de generieke nieuwbouwcode 420000.",
                "citation": "Energielijst 2026, code 220219"
            },
            {
                "question": "Wat gebeurt er als een datacenter een geavanceerde vloeistofkoeling installeert die aantoonbaar onder specifieke code 220221 valt, maar de adviseur deze liever onder generieke code 420000 meldt?",
                "options": [
                    "Dat mag vrij gekozen worden zolang de TVT tussen 5 en 15 jaar ligt",
                    "Dat is niet toegestaan: als een investering onder een specifieke [W]-code valt, is generiek melden verboden",
                    "Dat mag alleen als het investeringsbedrag hoger is dan €250.000"
                ],
                "correct": 1,
                "explanation": "Volgens de EIA-regels mag een investering die naar aard, gebruik en toepassing overeenkomt met een specifieke [W]-code niet worden gemeld onder een generieke code (320000/420000).",
                "citation": "Brochure EIA 2026, Generiek omschreven bedrijfsmiddelen"
            },
            {
                "question": "Een koelmachine koelt voor 70% de serverruimte en voor 30% een aangrenzend kantoor. Hoe gaat RVO hiermee om bij de EIA-beoordeling?",
                "options": [
                    "De hele koelmachine wordt goedgekeurd onder 220219",
                    "Alleen het toerekenbare procesgedeelte voor de serverruimte kan worden meegenomen; kantoorcomfortkoeling wordt uitgesplitst",
                    "De koelmachine krijgt 2x zoveel aftrek wegens dubbel gebruik"
                ],
                "correct": 1,
                "explanation": "Alleen het energie-investeringsdeel voor de kwalificerende serverruimtefunctie (voetnoot 13) hoort onder Cat. B; comfortkoeling voor kantoren valt buiten deze code.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/220219"
            },
            {
                "question": "Hoeveel netto Vpb-voordeel levert €420.000 goedgekeurde EIA-investering op bij 40% EIA en het reguliere Vpb-tarief van 25,8%?",
                "options": [
                    "€168.000 netto belastingverlaging",
                    "€43.344 netto belastingverlaging",
                    "€108.360 netto belastingverlaging"
                ],
                "correct": 1,
                "explanation": "40% × €420.000 = €168.000 extra winstaftrek. Vermenigvuldigd met 25,8% Vpb geeft dat €43.344 netto belastingvoordeel (~10,32%).",
                "citation": "Brochure EIA – Energielijst 2026, §1.1"
            }
        ],
        "onePager": [
            {"title": "Altijd Categorie B", "body": "Datacenters en serverruimten (voetnoot 13) vallen onder Processen (Cat. B), nooit onder Bedrijfsgebouwen (Cat. A)."},
            {"title": "Code 220219 (Vrije Koeling)", "body": "Voor serverruimten of bestaande datacenters; benut buitenlucht en verlaagt mechanische koeldraaiuren drastisch."},
            {"title": "Code 220221 [W] (Rackkoeling)", "body": "Energiezuinige rackkoeling (in-row, rear-door of directe vloeistofkoeling aan racks). Voorrang boven 320000/420000."},
            {"title": "Direct-to-Chip & PUE", "body": "Valt DLC/immersie buiten 220221 bij nieuwbouw? Toets dan generiek onder 420000 (TVT 5–15 jaar t.o.v. modern referentie-DC)."},
            {"title": "Harde Uitsluitingen", "body": "Servers, GPU's, netwerkswitches, IT-racks zelf, brandblussers en diesel-noodstroom tellen nooit mee in de EIA-grondslag."},
            {"title": "Splitsingsplicht Kantoor", "body": "Koelt een installatie zowel ICT als kantoor? Splits de investeringskosten zuiver op voor RVO."},
            {"title": "Restwarmte Benutten", "body": "Koppeling van 40–50 °C vloeistofkoeling aan gebouwverwarming of warmtenet biedt kansen voor WTW/opslag of DEI+/VEKI."},
            {"title": "Bewijslast Dossier", "body": "Bewaar gesplitste stuklijst, koelschema's, PUE-berekening en getekende opdrachtbevestiging (3-mnd termijn!)."}
        ]
    },
    {
        "id": 17,
        "code": "Module 17",
        "scheme": "EIA",
        "track": "Cat. B · Processen (Deel 2)",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Perslucht, Frequentieregelaars, Hoogrendementsmotoren & Stoomsystemen",
        "durationSec": 450,
        "durationLabel": "7:30",
        "estManualReadMin": 60,
        "teams": ["Industrie", "Agrarisch", "Vastgoed"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026 (versie 05-03-2026); Wijzigingen Energielijst 2026 (codes 220602, 240606, 220409, 270102, 270104)",
        "legalBasis": "Art. 3.42 Wet IB 2001; Uitvoeringsregeling EIA 2001 (Stcrt. 2025, 43281); Wet milieubeheer EML-samenloop",
        "context": {
            "policyWhy": (
                "Aandrijfsystemen (elektromotoren, pompen, ventilatoren en persluchtcompressoren) en industriële stoomnetten vormen het kloppend hart "
                "van de Nederlandse maak- en voedingsindustrie én het grootste deel van het industriële elektriciteits- en gasverbruik. "
                "In de Energielijst 2026 heeft RVO de eisen verder aangescherpt naar de top van de markt: hoogrendementsmotoren en droogloper-circulatiepompen "
                "moeten minimaal voldoen aan de IE5-klasse, terwijl stoomrecompressie, elektrische stoomopwekking en procesisolatie juist extra worden gestimuleerd."
            ),
            "clientSignals": [
                "\"We kopen een nieuwe IE4-motor met losse frequentieregelaar voor onze transportband\" → Let op: code 220602 eist in 2026 minimaal IE5; IE4 valt buiten 220602!",
                "\"We willen al onze circulatiepompen in de fabriek vernieuwen\" → Check de 2026-aanscherping: drooglopers moeten voortaan aan IE5 voldoen.",
                "\"Onze compressoren draaien dag en nacht op 8 bar en blazen veel warmte af\" → Onderzoek drukverlaging/toerenregeling en vooral compressor-warmteterugwinning.",
                "\"We zetten een nieuwe frequentieregelaar op een bestaande oude IE2-motor\" → Een losse regelaar zonder IE5-motor past niet onder 220602; check wel 240606 (remenergie) of 320000 (TVT 5–15 jaar).",
                "\"We vervangen onze oude gasstoomketel deels door een elektrische stoomketel of damprecompressie\" → Check code 270104 (e-stoom) en 270102 (MVR/TVR stoomrecompressie) of VEKI.",
                "\"De stoomleidingen en afsluiters in onze bestaande hal worden opnieuw geïsoleerd\" → Direct toetsen aan code 220409 (procesisolatie bestaande installaties + R-waarde eis!)."
            ],
            "practiceCases": [
                {
                    "label": "Praktijkcasus A · IE5-aandrijvingen",
                    "title": "Vervanging van 6 procespompen met IE5-elektromotoren en frequentieregelaars",
                    "sector": "Voedingsmiddelenindustrie (Vpb-tarief 25,8%)",
                    "investment": "€95.000 voor 6 IE5-motoren incl. geïntegreerde toerenregeling (code 220602)",
                    "calculation": "40% EIA-aftrek = €38.000 extra winstaftrek × 25,8% Vpb",
                    "outcome": "€9.804 netto belastingvoordeel, naast 24% minder stroomverbruik op de pomplijn."
                },
                {
                    "label": "Praktijkcasus B · Stoomrecompressie & procesisolatie",
                    "title": "Mechanische damprecompressie (MVR) gecombineerd met stoomleidingisolatie",
                    "sector": "Zuivel- en papierverwerking (Vpb-tarief 25,8%)",
                    "investment": "€580.000 MVR-stoomcompressor (270102) + €45.000 R-waarde procesisolatie (220409) = €625.000",
                    "calculation": "40% EIA over €625.000 = €250.000 extra aftrek × 25,8% Vpb (check alternatief VEKI Module 67)",
                    "outcome": "€64.500 netto fiscaal voordeel en ~480.000 Nm³ aardgasbesparing per jaar."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Topvalkuil #1",
                    "title": "IE3- of IE4-motoren aanvragen onder code 220602",
                    "risk": "Code 220602 eist in 2026 onverbiddelijk minimaal efficiency-klasse IE5 conform NEN-EN-IEC 60034-30-1/2 (max 1.000 kW). IE4-motoren of wormwielreductoren worden direct afgewezen.",
                    "recovery": "Check vóór bestelling het typeplaatje en testcertificaat van de motor op IE5-classificatie en vraag bij een geïntegreerde reductor om een tandwiel- of planetaire reductor (géén wormwiel)."
                },
                {
                    "rank": "Topvalkuil #2",
                    "title": "Nieuwbouw-stoomleidingisolatie melden onder code 220409",
                    "risk": "Code 220409 geldt uitsluitend voor het isoleren van *bestaande* procesinstallaties; isolatie op nieuw geplaatste leidingen wordt door RVO afgewezen.",
                    "recovery": "Gebruik 220409 alleen bij na-isolatie van bestaande installaties met de vereiste minimale R-waarde per temperatuur- en diameterklasse."
                },
                {
                    "rank": "Topvalkuil #3",
                    "title": "Losse frequentieregelaar of fossiele stoomketel proberen te melden",
                    "risk": "Een losse frequentieregelaar op een bestaande motor staat niet als algemene code op de lijst, en nieuwe fossiele stoomketels zijn uitgesloten (net als elektrische heftrucks bij remenergie 240606).",
                    "recovery": "Koppel de frequentieregelaar aan een nieuwe IE5-motor (220602), of meld een systeem voor remenergie-teruglevering (240606), of onderzoek voor maatwerk 320000 (TVT 5–15 jr)."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Aandrijvingen scannen op IE5", "detail": "Controleer bij motoren en circulatiepompen altijd de exacte IE-klasse (IE5 vereist!), het vermogen (≤ 1.000 kW) en het type reductor (geen wormwiel)."},
                {"step": "2. Perslucht & remenergie beoordelen", "detail": "Scheid compressorwarmteterugwinning, persluchtdroger/systeem en regeneratieve remenergie (240606) van regulier onderhoud of heftrucks."},
                {"step": "3. Stoomsysteem opsplitsen", "detail": "Onderscheid procesisolatie bestaand (220409 + R-waarde), stoomrecompressie (270102) en elektrische stoomopwekking (270104) van fossiele ketels."},
                {"step": "4. EIA vs. VEKI/DEI+ afwegen", "detail": "Vergelijk bij grote stoom- en proceselektrificatieprojecten (>€100k) of de directe VEKI-subsidie (Module 67) meer oplevert dan 40% EIA."}
            ],
            "nlBestPractice": (
                "Kijk bij industriële klanten niet alleen naar de losse motor of compressor, maar naar de samenhang met de Erkende Maatregelenlijst (EML) "
                "en de vierjaarlijkse energiebesparingsplicht. Dat een maatregel wettelijk verplicht is onder de EML betekent niet automatisch dat EIA "
                "vervalt — wél moet de techniek in 2026 aan de veel strengere Energielijst-eis (zoals IE5 of minimale R-waarde) voldoen."
            ),
            "stackingLinks": [
                {"label": "Generieke procescodes 320000 & 420000 (maatwerk TVT)", "relation": "Combineren", "targetModuleId": 18},
                {"label": "VEKI: directe capex-subsidie voor MKB-energiebesparing", "relation": "Alternatief", "targetModuleId": 67},
                {"label": "Bewijslast & datasheets voor RVO-dossieropbouw", "relation": "Vervolgstap", "targetModuleId": 27}
            ]
        },
        "scenes": [
            {
                "title": "1. Aanscherping 2026: IE5 als Nieuwe Standaard",
                "durationSec": 75,
                "citation": "Energielijst 2026, code 220602 [W]; Wijzigingen Energielijst 2026",
                "spokenText": (
                    "In productiebedrijven zijn elektromotoren, pompen en ventilatoren verantwoordelijk voor bijna zeventig procent van het stroomverbruik. "
                    "Daarom zie je in de Energielijst tweeduizendzesentwintig een stevige kwaliteitsdrempel. Onder code tweeëntwintig-nul-zes-nul-twee voor "
                    "hoogrendements-elektromotoren geldt niet langer IE4, maar minimaal de IE5 efficiency-klasse conform NEN-EN-IEC zestig-nul-vierendertig, "
                    "tot een vermogen van maximaal duizend kilowatt. Ook bij energiezuinige droogloper-circulatiepompen is de eis in tweeduizendzesentwintig "
                    "opgetrokken naar IE5. Een geïntegreerde frequentieregelaar en reductor mogen meedoen, maar let op de uitzondering: een wormwielreductor is uitgesloten."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Motoren & Pompen: De Harde IE5-Norm in 2026",
                    "subheading": "Code 220602 [W] en circulatiepompen aangescherpt naar marktkoploper",
                    "items": [
                        {"label": "Min. efficiency-klasse", "value": "IE5", "note": "IE3 en IE4 zijn in 2026 niet genoeg voor 220602.", "tone": "primary"},
                        {"label": "Max. motorvermogen", "value": "1.000 kW", "note": "Aangesloten op elektriciteitsnet (NEN-EN-IEC 60034-30-1/2).", "tone": "neutral"},
                        {"label": "Toerenregeling", "value": "Optioneel mee", "note": "Frequentieregelaar mag mee als onderdeel van de IE5-aandrijving.", "tone": "success"},
                        {"label": "Reductor-valkuil", "value": "Geen wormwiel", "note": "Wormwielreductor verlaagt rendement en is expliciet uitgesloten.", "tone": "error"}
                    ],
                    "callout": "Check bij elke offerte of het motor-datasheet expliciet 'IE5' vermeldt; 'IE4' leidt tot afwijzing."
                }
            },
            {
                "title": "2. Frequentieregelaars & Remenergie (240606)",
                "durationSec": 75,
                "citation": "Energielijst 2026, codes 220602, 240606 [W] en 320000",
                "spokenText": (
                    "Adviseurs vragen vaak: kan ik een losse frequentieregelaar melden die op een bestaande pomp of ventilator wordt gezet? Het eerlijke "
                    "antwoord is: zelden onder een specifieke code. Onder code tweeëntwintig-nul-zes-nul-twee hoort de regelaar namelijk bij een nieuwe "
                    "IE5-elektromotor. Staat een losse frequentieregelaar op zichzelf bij een groot proces? Dan moet je aantonen dat er geen specifieke code "
                    "van toepassing is en de terugverdientijd van vijf tot vijftien jaar halen onder code driehonderdtwintigduizend — wat bij kleine regelaars "
                    "vaak lastig is omdat ze zich te snel terugverdienen! Een sterk specifiek alternatief bij kranen, liften en persen is code vierentwintig-nul-zes-nul-zes "
                    "voor teruglevervoorzieningen van remenergie, inclusief vliegwiel of supercondensator — al zijn elektrische heftrucks daarvan uitgesloten."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Frequentieregelaars & Remenergie onder EIA 2026",
                    "subheading": "Wanneer kwalificeert toeren- en vermogenselektronica wél?",
                    "items": [
                        {"label": "Regelaar + nieuwe IE5-motor", "value": "Code 220602 [W]", "note": "De hele nieuwe aandrijfeenheid kwalificeert direct voor 40% EIA.", "tone": "success"},
                        {"label": "Remenergie-teruglevering", "value": "Code 240606 [W]", "note": "Voor kranen, persen & motoren (incl. vliegwiel/supercondensator), géén heftrucks.", "tone": "success"},
                        {"label": "Losse regelaar bestaand", "value": "Toets 320000 (TVT)", "note": "Alleen haalbaar als TVT ≥ 5 jaar met RVO-stroomprijzen; kortere TVT (<5 jr) is uitgesloten!", "tone": "warning"},
                        {"label": "Gelijkstroommotoren", "value": "Toelichting 220602", "note": "DC-motoren kunnen eventueel gemeld worden onder 320000 of 420000.", "tone": "neutral"}
                    ],
                    "callout": "Een losse frequentieregelaar op een pomp met TVT van 2 jaar wordt afgewezen onder 320000."
                }
            },
            {
                "title": "3. Perslucht: Compressoren, WTW & Drukbeheer",
                "durationSec": 75,
                "citation": "Brochure EIA – Energielijst 2026, Cat. B Processen",
                "spokenText": (
                    "Perslucht is de duurste energiedrager in de fabriek, omdat ruim tachtig procent van de elektrische energie verloren gaat als warmte. "
                    "Toch krijgt een standaard schroefcompressor zonder extra voorzieningen géén EIA. Waar zit de EIA-winst bij perslucht dan wél? Ten "
                    "eerste in warmteterugwinning op de compressor, waarbij de compressiewarmte via een warmtewisselaar wordt benut voor ruimteverwarming, "
                    "proceswater of droogprocessen. Ten tweede in energiezuinige adsorptiedrogers met geïntegreerde warmtepomp — nieuw op de Energielijst "
                    "tweeduizendzesentwintig! En ten derde in het vervangen van persluchtaandrijvingen door directe elektrische IE5-aandrijvingen."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Waar Zit de EIA-Ruimte bij Persluchtinstallaties?",
                    "subheading": "Van verloren compressiewarmte naar kwalificerende investeringen",
                    "items": [
                        {"label": "Compressor-warmteterugwinning", "value": "Warmtewisselaar + benutting", "note": "Kwalificeert als de teruggewonnen warmte aantoonbaar gas of stroom bespaart.", "tone": "success"},
                        {"label": "Nieuw 2026: Adsorptiedroger", "value": "Met geïntegreerde warmtepomp", "note": "Nieuw opgenomen op de Energielijst 2026 voor energiezuinige luchtdroging.", "tone": "primary"},
                        {"label": "Perslucht vervangen door elektro", "value": "IE5-aandrijving (220602)", "note": "Pneumatische actuatoren ombouwen naar elektrische servo/IE5 bespaart >60% energie.", "tone": "success"},
                        {"label": "Alleen lekverlies repareren", "value": "Geen EIA (onderhoud)", "note": "Onderhoud en losse lekreparaties zijn wettelijk verplicht en uitgesloten van EIA.", "tone": "error"}
                    ],
                    "callout": "Meld nooit alleen een 'nieuwe schroefcompressor'; zoom in op WTW, warmtepompdroger of IE5-motor."
                }
            },
            {
                "title": "4. Stoomsystemen: Isolatie, MVR & E-Boilers",
                "durationSec": 80,
                "citation": "Energielijst 2026, codes 220409, 270102 [W] en 270104 [W]",
                "spokenText": (
                    "Dan de industriële stoomsystemen, waar drie specifieke codes centraal staan. Ten eerste code tweehonderdtweeëntwintig-nul-vier-nul-negen: "
                    "isolatie van bestaande procesinstallaties. Let op twee harde eisen: het moet om een *bestaande* installatie gaan — nieuwbouw is uitgesloten — "
                    "én het isolatiemateriaal moet voldoen aan de minimale R-waarde voor die leidingdiameter en procestemperatuur. Ten tweede code tweehonderdzeventig-nul-één-nul-twee: "
                    "stoomrecompressie, oftewel mechanische of thermische damprecompressie om reststoom op te waarderen naar hogere druk en temperatuur. En ten derde "
                    "code tweehonderdzeventig-nul-één-nul-vier: elektrische toestellen voor processtoom of thermische olie, als schoon alternatief voor aardgas."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Stoomsystemen in EIA 2026 · Case MVR + Procesisolatie",
                    "subheading": "Combinatie van procesisolatie (220409) en stoomrecompressie (270102)",
                    "items": [
                        {"label": "MVR-dampcompressor (270102)", "value": "€580.000", "note": "Waardeert 1,2 bar afdamp op naar 4,5 bar processtoom.", "tone": "primary"},
                        {"label": "Bestaande isolatie (220409)", "value": "€45.000", "note": "Matrassen op afsluiters en leidingen conform R-waarde tabel.", "tone": "primary"},
                        {"label": "Fossiele back-up stoomketel", "value": "€0 subsidiabel", "note": "Fossiele ketels voor verwarming komen niet in aanmerking.", "tone": "error"},
                        {"label": "Totaal EIA → Netto voordeel", "value": "€64.500 netto", "note": "40% × €625.000 = €250.000 aftrek × 25,8% Vpb.", "tone": "success"}
                    ],
                    "callout": "Check bij e-boilers (270104) > 100 kWe ook code 260301 (Power-to-Heat met deelmarktkoppeling)."
                }
            },
            {
                "title": "5. Valkuilen bij Motoren, Perslucht & Stoom",
                "durationSec": 70,
                "citation": "Brochure EIA 2026; Wijzigingen Energielijst 2026",
                "spokenText": (
                    "Waar struikelen adviseurs in deze categorie het vaakst over? Allereerst het vergeten dat de aanscherpingen van één januari tweeduizendzesentwintig "
                    "hard werken: een IE4-pomp die in tweeduizendvijfentwintig nog mocht, wordt bij bestelling in tweeduizendzesentwintig onherroepelijk afgewezen. "
                    "Ten tweede het verwarren van een losse onderhoudsklus — zoals het vervangen van een paar versleten condenspotten — met een energie-investering: "
                    "onderhoudskosten zijn altijd uitgesloten van EIA. Ten derde vergeten adviseurs bij grote stoomprojecten om te checken of de VEKI-subsidie "
                    "met dertig tot vijftig procent directe investeringssubsidie niet veel hoger uitvalt dan tien komma drie procent netto EIA-voordeel."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "3 Kritieke Risico's in Perslucht- en Stoomdossiers",
                    "subheading": "Behoed klanten voor misgelopen aftrek of verkeerde regelingkeuze",
                    "items": [
                        {"label": "Valkuil 1 · Oude 2025-norm", "value": "IE4 i.p.v. IE5", "note": "Elke jaarwisseling schuiven eisen op; toets altijd aan Energielijst van het besteljaar.", "tone": "error"},
                        {"label": "Valkuil 2 · Onderhoud vs. Vervanging", "value": "Condenspotten/revisie", "note": "Regulier onderhoud en vervanging van slijtdelen vallen buiten fiscale investeringsaftrek.", "tone": "warning"},
                        {"label": "Valkuil 3 · EIA i.p.v. VEKI", "value": "10,3% vs. 30–50% cash", "note": "Bij hoge capex-projecten levert VEKI (Module 67) vaak veel meer op dan EIA.", "tone": "warning"}
                    ],
                    "callout": "Vergelijk bij proceselektrificatie en stoom altijd eerst VEKI/DEI+ vóór de onomkeerbare opdracht."
                }
            },
            {
                "title": "6. Advieschecklist & Kwaliteitsborging",
                "durationSec": 75,
                "citation": "RVO.nl/eia; Stcrt. 2025, 43281",
                "spokenText": (
                    "Tot slot een praktische checklist voor elk industrieel investeringsgesprek. Vraag bij motoren en pompen altijd het datasheet met de "
                    "IE5-verklaring op. Controleer bij perslucht of warmteterugwinning is meegenomen en of de warmte aantoonbaar nuttig wordt gebruikt. "
                    "Laat bij bestaande stoomleidingisolatie door de isolateur per leidingdiameter en mediumtemperatuur de exacte R-waarde in een tabel "
                    "vastleggen. En bedenk: als een project uit meerdere onderdelen bestaat die elk minstens tweeduizend vijfhonderd euro kosten, dien je "
                    "per bedrijfsmiddel of functioneel geheel tijdig binnen drie maanden na bestelling de melding in."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappenplan Industrie-Advies: Motoren, Lucht & Stoom",
                    "subheading": "Van technische intake tot foutloze RVO-melding",
                    "items": [
                        {"label": "1. IE5 & Reductor-check", "value": "Datasheet opvragen", "note": "Bevestig IE5-klasse (≤1.000 kW) en sluit wormwielreductoren uit.", "tone": "primary"},
                        {"label": "2. R-waarde & Procescheck", "value": "Isolatietabel 220409", "note": "Leg temperatuur, buisdiameter en behaalde R-waarde per meter vast.", "tone": "success"},
                        {"label": "3. Regelingvergelijking", "value": "EIA vs. VEKI / DEI+", "note": "Reken netto Vpb-effect (10,3%) af tegen directe VEKI-subsidie.", "tone": "neutral"},
                        {"label": "4. Drempel & Termijn", "value": "≥ €2.500 & ≤ 3 mnd", "note": "Splits onderhoudskosten af en meld binnen 3 maanden na opdracht.", "tone": "primary"}
                    ],
                    "callout": "Een complete stuklijst met IE5-certificaat of R-waardetabel voorkomt 90% van de RVO-vragenbrieven."
                }
            }
        ],
        "quiz": [
            {
                "question": "Aan welke minimale rendementseis moet een nieuwe netgekoppelde elektromotor (≤ 1.000 kW) in 2026 voldoen voor code 220602 (HR-elektromotor)?",
                "options": [
                    "Minimaal IE3-klasse",
                    "Minimaal IE4-klasse",
                    "Minimaal IE5-klasse conform NEN-EN-IEC 60034-30-1/2"
                ],
                "correct": 2,
                "explanation": "Code 220602 eist in 2026 minimaal de IE5 efficiency-klasse; ook bij droogloper-circulatiepompen is de eis in 2026 aangescherpt naar IE5.",
                "citation": "Energielijst 2026, code 220602 [W]"
            },
            {
                "question": "Welke geïntegreerde overbrenging is expliciet uitgesloten onder code 220602 (HR-elektromotor)?",
                "options": [
                    "Planetaire reductor",
                    "Wormwielreductor",
                    "Kegelwielreductor"
                ],
                "correct": 1,
                "explanation": "In code 220602 staat expliciet: '(eventueel) geïntegreerde reductor (niet zijnde wormwielreductor)' vanwege de lagere mechanische efficiëntie.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/220602"
            },
            {
                "question": "Een machinefabriek isoleert stoomleidingen en appendages op een splinternieuwe productielijn die nog in aanbouw is. Mag dit onder code 220409 worden gemeld?",
                "options": [
                    "Ja, als de R-waarde maar hoog genoeg is",
                    "Nee, code 220409 geldt uitsluitend voor het isoleren van bestaande procesinstallaties",
                    "Ja, maar alleen met een maximale aftrek van 20%"
                ],
                "correct": 1,
                "explanation": "Code 220409 is alleen bedoeld voor bestaande procesinstallaties. Nieuwe installaties worden geacht standaard geïsoleerd te zijn en komen onder 220409 niet in aanmerking.",
                "citation": "Energielijst 2026, code 220409"
            },
            {
                "question": "Welke investering is expliciet uitgesloten onder code 240606 (Teruglevervoorziening remenergie van elektrische motoren)?",
                "options": [
                    "Voorzieningen bij elektrische heftrucks",
                    "Supercondensatoren bij havenkranen",
                    "Vliegwielen bij industriële persen"
                ],
                "correct": 0,
                "explanation": "De toelichting bij code 240606 bepaalt uitdrukkelijk dat voorzieningen bij elektrische heftrucks niet in aanmerking komen.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/240606"
            },
            {
                "question": "Wat is het grootste risico als je een losse frequentieregelaar voor een bestaande pomp (met een terugverdientijd van 1,8 jaar) meldt onder generieke code 320000?",
                "options": [
                    "Geen risico, snelle terugverdientijd is juist beter",
                    "Afwijzing, omdat code 320000 een terugverdientijd van minimaal 5 jaar (en maximaal 15 jaar) vereist",
                    "De aftrek wordt automatisch verlaagd van 40% naar 20%"
                ],
                "correct": 1,
                "explanation": "Generieke codes 320000 en 420000 zijn bedoeld voor technieken die nog financiële stimulans nodig hebben: de TVT moet ten minste 5 jaar en maximaal 15 jaar bedragen.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/320000"
            },
            {
                "question": "Welke code gebruik je voor het opwaarderen van lagedruk-afvalstoom naar hogere temperatuur en druk met een mechanische dampcompressor (MVR)?",
                "options": [
                    "Code 270102 (Stoomrecompressie [W])",
                    "Code 251102 (Zonnepanelen)",
                    "Code 220219 (Vrije koeling)"
                ],
                "correct": 0,
                "explanation": "Code 270102 [W] in Categorie F dekt stoomrecompressie met een mechanische of thermische dampcompressor.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/270102"
            }
        ],
        "onePager": [
            {"title": "Code 220602 [W] (IE5)", "body": "HR-elektromotoren ≤ 1.000 kW moeten minimaal IE5 zijn; frequentieregelaar mag mee, wormwielreductor niet."},
            {"title": "Circulatiepompen 2026", "body": "Droogloper-circulatiepompen zijn in 2026 eveneens opgetrokken naar de IE5-norm."},
            {"title": "Code 240606 (Remenergie)", "body": "Teruglevering remenergie (vliegwiel/supercondensator/regelaar) kwalificeert, behalve voor elektrische heftrucks."},
            {"title": "Perslucht & WTW", "body": "Standaard compressoren vallen buiten EIA; focus op compressor-WTW en de nieuwe adsorptiedroger met warmtepomp."},
            {"title": "Code 220409 (Isolatie)", "body": "Uitsluitend voor bestaande procesleidingen/appendages; voldoe aan R-waarde tabel per diameter en temperatuur."},
            {"title": "Code 270102 & 270104", "body": "Stoomrecompressie (MVR/TVR) en elektrische processtoomopwekking vallen in Cat. F; fossiele ketels uitgesloten."},
            {"title": "Losse Regelaars & TVT", "body": "Losse frequentieregelaars op bestaande motoren hebben vaak TVT < 5 jaar en missen dan ook generieke code 320000."},
            {"title": "Alternatief VEKI", "body": "Vergelijk bij grote decarbonisatie-investeringen (>€100k) altijd eerst of VEKI (30–50% subsidie) gunstiger is dan EIA."}
        ]
    },
    {
        "id": 18,
        "code": "Module 18",
        "scheme": "EIA",
        "track": "Cat. B · Processen (Deel 2)",
        "level": "Specialist",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Generieke Procescode 320000 & 420000: Besparingsnorm (Nm³ aardgas eq./€) Berekenen",
        "durationSec": 480,
        "durationLabel": "8:00",
        "estManualReadMin": 75,
        "teams": ["Industrie", "Agrarisch", "IT", "Vastgoed"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026; RVO.nl/milieu-en-energielijst-2026/320000 en /420000; Berekenen terugverdientijd EIA",
        "legalBasis": "Art. 3.42 Wet IB 2001; Uitvoeringsregeling EIA 2001 (Stcrt. 2025, 43281), Cat. B generieke codes 320000 & 420000",
        "context": {
            "policyWhy": (
                "Niet elke energiebesparende innovatie in de industrie of tuinbouw past in een kant-en-klare [W]-code op de Energielijst. "
                "Om maatwerktechnologie niet af te remmen, kent Categorie B twee generieke vangnetcodes: 320000 (bestaande processen) en 420000 (nieuwe processen). "
                "Waar RVO voorheen toetste via een drempel in Nm³ aardgasequivalenten per geïnvesteerde euro (Nm³ a.e./€), rekent de Energielijst 2026 "
                "die besparingsnorm via verplichte RVO-energieprijstabellen om naar een keiharde terugverdientijd-bandbreedte van minimaal 5 tot maximaal 15 jaar."
            ),
            "clientSignals": [
                "\"Onze maatwerk-proceslijn staat niet met een eigen code op de Energielijst\" → Toets 320000 (vervanging) of 420000 (nieuw/uitbreiding) en bewijs dat geen [W]-code past.",
                "\"In een ouder adviesrapport van 2023 rekenden we nog met 0,48 Nm³ aardgas per euro\" → Licht het historische Nm³-equivalent toe én bouw de 2026-berekening direct om naar de RVO TVT-staffels (5–15 jaar)!",
                "\"We breiden onze bestaande fabriekslijn met 40% capaciteit uit en besparen energie\" → Splitsplicht! Vervangingsdeel onder 320000, capaciteitsuitbreiding onder 420000.",
                "\"Onze klant bespaart gas, maar gaat door elektrificatie meer kWh verbruiken\" → Saldeer de geldwaarde van beide energiedragers (gasbesparing minus extra stroomkosten) volgens de 2026-prijstabel.",
                "\"De terugverdientijd komt uit op 4,2 jaar volgens de offerte\" → Pas op: te rendabel (< 5 jaar) wordt afgewezen! Check of alle noodzakelijke installatiekosten correct zijn meegenomen en gebruik exact de RVO-staffelprijzen.",
                "\"We hebben voor het hele jaar €1,2 miljoen aan maatwerk-apparatuur, maar een deel past onder code 220602\" → Voorrangsregel: wat onder een specifieke [W]-code valt, móét apart onder die [W]-code."
            ],
            "practiceCases": [
                {
                    "label": "Praktijkcasus A · Code 320000 (Multi-fuel saldering)",
                    "title": "Vervanging gasgestookte droogoven door infrarood-inductielijn (bestaand proces)",
                    "sector": "Metaalbewerking (Inkoop: 2 mln kWh/jr & 140.000 Nm³/jr, Vpb 25,8%)",
                    "investment": "€350.000 (geen [W]-code toepasbaar; excl. btw & financiering)",
                    "calculation": "Besparing 45.000 Nm³ gas × €1,16 (≤170k Nm³) = €52.200 minus meerverbruik 80.000 kWh × €0,21 (50k–10M kWh) = €16.800 → €35.400/jr → TVT = €350.000 / €35.400 = 9,89 jaar (5–15 jr!)",
                    "outcome": "Goedgekeurd onder code 320000: 40% EIA = €140.000 aftrek → €36.120 netto Vpb-voordeel."
                },
                {
                    "label": "Praktijkcasus B · Code 420000 (Grensval 15 jaar & uitbreiding)",
                    "title": "Capaciteitsuitbreiding vries- en koelproces met niet-specifiek warmteterugwinconcept",
                    "sector": "Voedselverwerking (Inkoop: 4 mln kWh/jr, Vpb 25,8%)",
                    "investment": "€600.000 totaal (waarvan €35.000 niet-noodzakelijke vloerafwerking); besparing t.o.v. branche-standaard: 190.000 kWh/jr",
                    "calculation": "Met €600.000: €600.000 / (190.000 × €0,21 = €39.900) = 15,04 jaar → AFWIJZING! Na uitsluiten €35.000 niet-proceskosten: €565.000 / €39.900 = 14,16 jaar (≤ 15 jaar!)",
                    "outcome": "Zuivere grondslag €565.000 goedgekeurd onder 420000: 40% EIA = €226.000 aftrek → €58.308 netto voordeel."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Topvalkuil #1",
                    "title": "Generiek melden terwijl een specifieke [W]-code bestaat",
                    "risk": "RVO toetst streng op de voorrangsregel: als het bedrijfsmiddel naar aard, gebruik en toepassing past onder een [W]-code (bijv. een warmtepomp of HR-motor), wijst RVO 320000/420000 volledig af — ook als je daarmee een code-maximum wilde omzeilen.",
                    "recovery": "Doorzoek vóór de melding de hele Energielijst 2026 op trefwoorden en [W]-codes; gebruik 320000/420000 pas als geen [W]-code de techniek dekt (of bij een niet-[W] voorbeeldcode)."
                },
                {
                    "rank": "Topvalkuil #2",
                    "title": "Eigen contractenergieprijs gebruiken in plaats van de RVO-prijstabel",
                    "risk": "Adviseurs rekenen met de actuele spotprijs of een piektarief uit de energierekening van de klant, waardoor de TVT foutief uitkomt en RVO de berekening verwerpt.",
                    "recovery": "Gebruik altijd verplicht de genormeerde RVO-prijstabel 2026 op basis van de totale jaarlijkse inkoopomvang van de bedrijfsinrichting (kWh-staffel en Nm³-staffel)."
                },
                {
                    "rank": "Topvalkuil #3",
                    "title": "TVT lager dan 5 jaar of hoger dan 15 jaar — of verkeerde referentie bij nieuwbouw",
                    "risk": "Bij een TVT < 5 jaar vindt de overheid de investering uit zichzelf al rendabel genoeg (geen EIA); bij TVT > 15 jaar is de besparing per euro te laag. Bij 420000 een verouderde bestaande machine als referentie nemen leidt ook tot afwijzing.",
                    "recovery": "Gebruik bij 320000 het bestaande proces als referentie, bij 420000 het *branchegemiddeld gangbare energiegebruik voor vergelijkbare nieuwe processen*, en splits bij uitbreiding netjes op."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Negatieve [W]-check uitvoeren", "detail": "Sluit eerst schriftelijk uit dat het bedrijfsmiddel onder een specifieke [W]-code op de Energielijst 2026 valt."},
                {"step": "2. Processtatus & splitsing bepalen", "detail": "Stel vast of het vervanging (320000), uitbreiding/nieuwbouw (420000) of een mix is (vervangingsdeel op 320000, uitbreidingsdeel op 420000)."},
                {"step": "3. Besparings- & TVT-sheet bouwen", "detail": "Reken de fysieke besparing (kWh, Nm³, evt. Nm³ a.e./€ voor interne check) om met de verplichte 2026-inkoopstaffelprijzen en verifieer 5,0 ≤ TVT ≤ 15,0 jaar."},
                {"step": "4. Referentie & mechanisme documenteren", "detail": "Onderbouw welk van de 4 wettelijke mechanismen speelt (efficiëntie, isolatie, WTW, verlichting) en leg de referentie-installatie onderbouwd vast."}
            ],
            "nlBestPractice": (
                "In oudere handboeken en bij langlopende adviestrajecten kom je nog de klassieke besparingsnorm in Nm³ aardgasequivalenten per "
                "geïnvesteerde euro (historisch ca. 0,48 Nm³ a.e./€ voor bestaand en 0,30 Nm³ a.e./€ voor nieuw) tegen. In de 2026-praktijk toets "
                "je altijd eerst aan de actuele RVO-terugverdientijd-eis van 5 tot 15 jaar met de vier kWh- en Nm³-staffels — want RVO beoordeelt "
                "uitsluitend nog op basis van die formele 2026-tabel."
            ),
            "stackingLinks": [
                {"label": "Datacenters & Direct-to-Chip onder 220221 vs. 420000", "relation": "Combineren", "targetModuleId": 16},
                {"label": "Dossieropbouw & RVO-bewijslast voor maatwerkberekeningen", "relation": "Vervolgstap", "targetModuleId": 27},
                {"label": "Omgaan met RVO-vragenbrieven bij generieke codes", "relation": "Vervolgstap", "targetModuleId": 29}
            ]
        },
        "scenes": [
            {
                "title": "1. Rol van 320000 & 420000 + De Voorrangsregel",
                "durationSec": 75,
                "citation": "Brochure EIA 2026, Generiek omschreven bedrijfsmiddelen",
                "spokenText": (
                    "Welkom bij de specialistmodule over generieke procescodes driehonderdtwintigduizend en vierhonderdtwintigduizend. Deze codes zijn het "
                    "vangnet voor energiebesparend maatwerk in productieprocessen dat niet als specifieke techniek op de Energielijst staat. Maar let op "
                    "de allerbelangrijkste juridische regel: de voorrangsregel. Komt een bedrijfsmiddel naar aard, gebruik en toepassing overeen met een "
                    "specifieke code met het kenmerk blokhaak-W, zoals een HR-elektromotor of warmtepomp? Dan is het verboden om het onder een generieke "
                    "code te melden. Code driehonderdtwintigduizend is voor bestaande processen, vierhonderdtwintigduizend voor nieuwe processen en capaciteitsuitbreiding."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Generieke Procescodes: Structuur & Voorrangsregel",
                    "subheading": "Alleen als geen enkele specifieke [W]-code op de investering past",
                    "items": [
                        {"label": "Code 320000 [W] · Bestaand", "value": "Vervanging / aanpassing", "note": "Referentie = het bestaande proces in de eigen onderneming.", "tone": "primary"},
                        {"label": "Code 420000 [W] · Nieuw", "value": "Nieuwbouw / uitbreiding", "note": "Referentie = branchegemiddeld gangbaar nieuw proces.", "tone": "primary"},
                        {"label": "Splitsingsplicht uitbreiding", "value": "320000 + 420000", "note": "Bij capaciteitsuitbreiding gaat vervangingsdeel op 320000 en extra capaciteit op 420000.", "tone": "warning"},
                        {"label": "Verbod bij [W]-overlap", "value": "Harde afwijzing", "note": "Specifieke [W]-codes hebben altijd voorrang; uitwijken naar generiek mag nooit.", "tone": "error"}
                    ],
                    "callout": "Specifieke code zonder [W] biedt wél keuze: dat is slechts een voorbeeld binnen de generieke code."
                }
            },
            {
                "title": "2. Van Nm³ Aardgasequivalent/€ naar de 5–15 Jaar TVT-Norm",
                "durationSec": 85,
                "citation": "RVO.nl/milieu-en-energielijst-2026/320000 en /420000",
                "spokenText": (
                    "Hoe bereken je de besparingsnorm? Jarenlang rekende RVO met een minimale besparing in normaalkubieke meter aardgasequivalenten per "
                    "geïnvesteerde euro — bijvoorbeeld nul komma achtenveertig normaalkubieke meter per euro bij bestaande processen, waarbij elektriciteit "
                    "werd omgerekend naar primaire aardgasequivalenten. In tweeduizendzesentwintig heeft RVO diezelfde gedachte direct geformaliseerd in een "
                    "terugverdientijd-eis: de terugverdientijd van de investering moet ten minste vijf jaar en maximaal vijftien jaar bedragen. Verdient de "
                    "maatregel zich sneller dan vijf jaar terug? Dan heb je de EIA niet nodig. Duurt het langer dan vijftien jaar? Dan is de besparing per euro te klein."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Besparingsnorm 2026: De 5–15 Jaar TVT-Bandbreedte",
                    "subheading": "Doorontwikkeling van Nm³ aardgas eq./€ naar gestandaardiseerde TVT-toets",
                    "items": [
                        {"label": "Minimale TVT", "value": "5,0 jaar", "note": "Korter dan 5 jaar? Te rendabel → afgewezen voor EIA.", "tone": "warning"},
                        {"label": "Maximale TVT", "value": "15,0 jaar", "note": "Langer dan 15 jaar? Te weinig besparing/€ → afgewezen.", "tone": "error"},
                        {"label": "Formule TVT", "value": "Investering / €-besparing", "note": "Inclusief alle noodzakelijke inbedrijfstellingskosten, excl. financiering.", "tone": "primary"},
                        {"label": "Oudere Nm³ a.e.-norm", "value": "Omrekening historie", "note": "Vroegere Nm³ a.e./€-drempel is in 2026 verankerd in de vaste kWh/Nm³-prijstabel.", "tone": "neutral"}
                    ],
                    "callout": "De klassieke gedachte 'voldoende energiebesparing per geïnvesteerde euro' leeft 1-op-1 voort in het 15-jaarsplafond."
                }
            },
            {
                "title": "3. De Verplichte 2026 RVO-Energieprijstabellen",
                "durationSec": 80,
                "citation": "Energielijst 2026, codes 320000 & 420000 prijstabellen",
                "spokenText": (
                    "Cruciaal voor de berekening is dat je nooit het eigen energiecontract van de klant gebruikt, maar de vaste RVO-prijstabel tweeduizendzesentwintig "
                    "op basis van de jaarlijkse inkoopomvang van de bedrijfsinrichting. Voor elektriciteit gelden vier staffels: zestesentwintig cent tot tienduizend "
                    "kilowattuur, negenentwintig cent tot vijftigduizend, eenentwintig cent tussen vijftigduizend en tien miljoen kilowattuur, en zestien cent "
                    "daarboven. Voor aardgas gelden vier staffels: één euro zestien tot honderdzeventigduizend kuub, drieëntachtig cent tot één miljoen kuub, "
                    "tweeënzeventig cent tot tien miljoen en tweeënzestig cent daarboven. Bespaar je op gas én gebruik je extra stroom? Dan moet je beide bedragen salderen."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Verplichte RVO-Energieprijzen 2026 (Staffels Inrichting)",
                    "subheading": "Kies de staffel op basis van totale jaarlijkse inkoop van de locatie",
                    "items": [
                        {"label": "Elektra ≤ 50.000 kWh/jr", "value": "€0,26 (≤10k) / €0,29", "note": "Hoogste kWh-waardering voor kleinzakelijke inrichtingen.", "tone": "primary"},
                        {"label": "Elektra > 50.000 kWh/jr", "value": "€0,21 (≤10M) / €0,16", "note": "Middelgrote industrie (€0,21) vs. grootverbruikers >10 mln kWh (€0,16).", "tone": "primary"},
                        {"label": "Aardgas ≤ 1 mln Nm³/jr", "value": "€1,16 (≤170k) / €0,83", "note": "Staffel 1 tot 170.000 Nm³; staffel 2 van 170.000 tot 1 miljoen Nm³.", "tone": "success"},
                        {"label": "Aardgas > 1 mln Nm³/jr", "value": "€0,72 (≤10M) / €0,62", "note": "Andere energiedragers (bijv. stoom/diesel)? Gebruik marktgangbare prijs.", "tone": "neutral"}
                    ],
                    "callout": "Saldeer altijd álle energiedragers: gasbesparing minus eventueel extra kWh-verbruik bij elektrificatie!"
                }
            },
            {
                "title": "4. Rekencase: Multi-Fuel Saldering in 320000",
                "durationSec": 80,
                "citation": "RVO.nl/milieu-en-energielijst-2026/320000; Berekenen terugverdientijd EIA",
                "spokenText": (
                    "Laten we dit doorrekenen met een realistische metaalbewerkings-casus onder code driehonderdtwintigduizend. De klant vervangt een oude gasdroogoven "
                    "door een efficiënte infrarood-inductielijn voor driehonderdvijftigduizend euro. De locatie koopt jaarlijks honderdveertigduizend kuub gas en "
                    "twee miljoen kilowattuur stroom in. De nieuwe lijn bespaart vijfenveertigduizend kuub gas: dat is maal één euro zestien ruim tweeënvijftigduizend "
                    "tweehonderd euro. Maar door het elektrische systeem stijgt het stroomverbruik met tachtigduizend kilowattuur maal eenentwintig cent, dus "
                    "zestienduizend achthonderd euro extra kosten. De netto jaarlijkse besparing is vijfendertigduizend vierhonderd euro. Driehonderdvijftigduizend "
                    "gedeeld door vijfendertigduizend vierhonderd geeft een terugverdientijd van negen komma negenentachtig jaar: keurig tussen vijf en vijftien jaar!"
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekencase 320000: Gasbesparing vs. Stroomtoename",
                    "subheading": "Inrichting met 140.000 Nm³ gas en 2 mln kWh/jr inkoop",
                    "items": [
                        {"label": "Investering maatwerklijn", "value": "€350.000", "note": "Aanschaf + directe montage-/inbedrijfstellingskosten.", "tone": "neutral"},
                        {"label": "Gasbesparing (45.000 Nm³)", "value": "+ €52.200 / jr", "note": "Staffel ≤170.000 Nm³ → €1,16 per Nm³ aardgas.", "tone": "success"},
                        {"label": "Extra stroom (80.000 kWh)", "value": "- €16.800 / jr", "note": "Staffel 50k–10M kWh → €0,21 per kWh in mindering.", "tone": "warning"},
                        {"label": "TVT & EIA-uitkomst", "value": "9,89 jaar (Goedgekeurd)", "note": "€350k / €35,4k = 9,89 jr (5–15 jr) → €36.120 netto Vpb!", "tone": "primary"}
                    ],
                    "callout": "Zonder saldering van het extra stroomverbruik zou je een te korte TVT en een afwijzing riskeren."
                }
            },
            {
                "title": "5. Wat Mag NIET Meetellen in de Besparing?",
                "durationSec": 80,
                "citation": "Energielijst 2026, 320000 & 420000 uitsluitingen",
                "spokenText": (
                    "Let bij de energiebesparingsberekening op een reeks wettelijke uitsluitingen die vaak tot vragenbrieven leiden. Ten eerste: besparing door "
                    "een gewijzigde product- of grondstofspecificatie telt niet mee, bijvoorbeeld als een fabriek plots een droger halffabricaat inkoopt. "
                    "Ten tweede: groeibevorderende stoffen of voorzieningen voor levende organismen — denk aan de glastuinbouw — blijven buiten beschouwing. "
                    "Ten derde: de besparing moet gerealiseerd worden door vier benoemde routes: hogere energie-efficiëntie via betere apparatuur of regeltechniek, "
                    "vermindering van warmte- of koellast door isolatie, warmtehergebruik door warmteterugwinning, of efficiënte verlichting. Productiviteitswinst "
                    "of arbeidsbesparing telt dus níet in de teller van de TVT."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "4 Dodelijke Fouten in Generieke TVT-Berekeningen",
                    "subheading": "Alleen directe energiebesparing telt mee",
                    "items": [
                        {"label": "Fout 1 · Productspecificatie", "value": "Minder vocht in input", "note": "Besparing door andere grondstoffen of producten is wettelijk uitgesloten.", "tone": "error"},
                        {"label": "Fout 2 · Niet-energetische baten", "value": "Arbeid / onderhoud / CO₂", "note": "Minder personeelsuren of onderhoudskosten mogen niet in de TVT-teller.", "tone": "warning"},
                        {"label": "Fout 3 · Verkeerde referentie 420000", "value": "Oude lijn als baseline", "note": "Nieuwbouw moet worden afgezet tegen het *branchegemiddeld gangbaar nieuw proces*.", "tone": "error"},
                        {"label": "Fout 4 · Net buiten 15 jaar", "value": "Bijv. 15,04 jaar", "note": "Sluit niet-proceskosten (civiel/vloer) zuiver uit als die geen onderdeel zijn.", "tone": "warning"}
                    ],
                    "callout": "Zorg dat elke kWh en Nm³ in je berekening herleidbaar is tot thermodynamische of meetdata."
                }
            },
            {
                "title": "6. Bouwen van een RVO-Proof Besparingsmemo",
                "durationSec": 80,
                "citation": "RVO.nl/subsidies-financiering/eia/ondernemers/industrie",
                "spokenText": (
                    "Hoe lever je een aanvraag op driehonderdtwintigduizend of vierhonderdtwintigduizend zo aan dat RVO hem soepel goedkeurt? Schrijf voor "
                    "de aanvraag een beknopte, vlijmscherpe technische besparingsmemo van twee pagina's. Begin met de negatieve toets: waarom past geen enkele "
                    "specifieke code met blokhaak-W? Beschrijf vervolgens de referentie-installatie én de nieuwe installatie onder identieke productieomstandigheden. "
                    "Geef de volledige inkoopomvang van de locatie voor stroom en gas voor de juiste prijstabel-staffel, voer de salderingsberekening uit "
                    "en laat de TVT tussen vijf en vijftien jaar uitkomen. Voeg deze memo direct toe aan het dossier — dat voorkomt weken vertraging."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Structuur van de RVO-Proof Besparingsmemo",
                    "subheading": "Standaard bouwblok voor 320000 en 420000 dossiers",
                    "items": [
                        {"label": "Blok 1 · Code-uitsluiting", "value": "Geen [W]-code toepasbaar", "note": "Benoem waarom alternatieve specifieke codes afvallen.", "tone": "primary"},
                        {"label": "Blok 2 · Referentie & Scope", "value": "Gelijke productie-output", "note": "Vergelijk appels met appels (bestaand proces vs. nieuw branchegangbaar).", "tone": "success"},
                        {"label": "Blok 3 · RVO-Staffelberekening", "value": "Exacte 2026-prijstabel", "note": "Voeg jaarfactuur/inkoopomvang toe ter bewijs van de gekozen kWh/Nm³-staffel.", "tone": "primary"},
                        {"label": "Blok 4 · Kostenafbakening", "value": "Alleen noodzakelijke capex", "note": "Splits civiele randwerken/gebouwdelen af en toets 5 ≤ TVT ≤ 15 jaar.", "tone": "neutral"}
                    ],
                    "callout": "Een heldere 2-pagina besparingsmemo maakt het verschil tussen directe afgifte en een taaie vragenbrief."
                }
            }
        ],
        "quiz": [
            {
                "question": "Welke terugverdientijd (TVT) moet een maatwerkinvestering aantonen onder de generieke codes 320000 en 420000 in 2026?",
                "options": [
                    "Minder dan 5 jaar",
                    "Ten minste 5 jaar en maximaal 15 jaar",
                    "Ten minste 3 jaar en maximaal 20 jaar"
                ],
                "correct": 1,
                "explanation": "Voor zowel code 320000 (bestaande processen) als 420000 (nieuwe processen) geldt de eis dat de terugverdientijd minimaal 5 jaar en niet meer dan 15 jaar bedraagt.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/320000 en /420000"
            },
            {
                "question": "Een fabriek met een jaarlijkse elektriciteitsinkoop van 2.500.000 kWh berekent de stroombesparing onder code 320000. Welke kWh-prijs uit de 2026 RVO-tabel moet worden toegepast?",
                "options": [
                    "€0,29 per kWh",
                    "€0,21 per kWh",
                    "De actuele contractprijs van de energieleverancier"
                ],
                "correct": 1,
                "explanation": "In de 2026 RVO-tabel valt een inkoopomvang hoger dan 50.000 kWh en niet hoger dan 10 miljoen kWh in staffel 3: €0,21 per kWh.",
                "citation": "Energielijst 2026, tabel bij codes 320000 & 420000"
            },
            {
                "question": "Hoe wordt de investering gemeld als een bestaand productieproces wordt vervangen én tegelijkertijd met 50% capaciteit wordt uitgebreid?",
                "options": [
                    "Het geheel onder code 320000",
                    "Het geheel onder code 420000",
                    "Het vervangingsgedeelte onder code 320000 en het capaciteitsuitbreidingsgedeelte onder code 420000"
                ],
                "correct": 2,
                "explanation": "De toelichting bij 320000 en 420000 schrijft voor dat bij capaciteitsuitbreiding het vervangingsgedeelte onder 320000 valt en het uitbreidingsgedeelte onder 420000.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/320000"
            },
            {
                "question": "Een bedrijf bespaart met een elektrische oven 30.000 Nm³ aardgas per jaar, maar gaat 100.000 kWh meer elektriciteit verbruiken. Hoe wordt dit in de TVT-berekening verwerkt?",
                "options": [
                    "Alleen de gasbesparing telt mee; extra stroomverbruik mag je negeren",
                    "De financiële waarde van de gasbesparing en de extra elektriciteitskosten worden gesaldeerd op basis van de RVO-staffelprijzen",
                    "Elektrificatie mag nooit onder code 320000 worden gemeld"
                ],
                "correct": 1,
                "explanation": "Bij effect op meerdere energiedragers moet het saldo van de jaarlijkse kostenbesparing (besparing minus meerverbruik in €) worden gebruikt voor de TVT-berekening.",
                "citation": "Energielijst 2026, toelichting 320000 / 420000"
            },
            {
                "question": "Welke referentie geldt bij code 420000 (nieuwe processen) voor het bepalen van de jaarlijkse energiebesparing?",
                "options": [
                    "Het energiegebruik van de oudste nog draaiende machine bij het bedrijf zelf",
                    "Het in de betreffende branche gemiddeld gangbare energiegebruik bij soortgelijke voorzieningen voor vergelijkbare nieuwe processen",
                    "Het verbruik van de goedkoopste tweedehands machine op de markt"
                ],
                "correct": 1,
                "explanation": "Bij nieuwe processen (420000) is de verplichte referentie het in de branche gemiddeld gangbare energiegebruik voor vergelijkbare nieuwe processen.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/420000"
            },
            {
                "question": "Welke kostenpost mag je WEL meenemen in de investeringssom voor de terugverdientijdberekening van code 320000/420000?",
                "options": [
                    "Rentekosten van de banklening (financieringskosten)",
                    "Kosten die noodzakelijk zijn om het bedrijfsmiddel in gebruik te nemen (montage, aansluiting, inbedrijfstelling)",
                    "Een vijfjarig preventief onderhoudscontract"
                ],
                "correct": 1,
                "explanation": "Onder de investering vallen alle kosten die noodzakelijk zijn om het bedrijfsmiddel in gebruik te nemen. Financierings- en onderhoudskosten zijn uitgesloten.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/320000"
            }
        ],
        "onePager": [
            {"title": "Voorrangsregel [W]", "body": "Past het bedrijfsmiddel onder een specifieke [W]-code? Dan is generiek melden onder 320000/420000 verboden."},
            {"title": "320000 vs. 420000", "body": "320000 = bestaand proces (eigen lijn als referentie). 420000 = nieuw proces/uitbreiding (branchegangbaar nieuw als referentie)."},
            {"title": "Splitsen bij Uitbreiding", "body": "Bij capaciteitsuitbreiding splits je de kosten tussen het vervangingsdeel (320000) en het uitbreidingsdeel (420000)."},
            {"title": "TVT-Eis: 5 tot 15 Jaar", "body": "De formele 2026-norm opvolgend aan de klassieke Nm³ a.e./€-eis: TVT < 5 jaar of > 15 jaar leidt tot afwijzing."},
            {"title": "RVO-Elektra Staffels 2026", "body": "€0,26 (≤10k kWh), €0,29 (10k–50k), €0,21 (50k–10M) en €0,16 (>10M kWh) o.b.v. inkoopomvang inrichting."},
            {"title": "RVO-Gas Staffels 2026", "body": "€1,16 (≤170k Nm³), €0,83 (170k–1M), €0,72 (1M–10M) en €0,62 (>10M Nm³); overige dragers tegen marktprijs."},
            {"title": "Multi-Fuel Saldering", "body": "Combineer effecten op gas en stroom altijd in één netto jaarbesparing (€) vóór je deelt op de investering."},
            {"title": "Uitsluitingen TVT", "body": "Financiering, onderhoud, groeibevorderende middelen en besparing door andere grondstoffen tellen niet mee."}
        ]
    }
])

MODULES.extend([
    {
        "id": 19,
        "code": "Module 19",
        "scheme": "EIA",
        "track": "Cat. C–F · Transport, Opslag & Transitie",
        "level": "Basis",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Cat. C Transport: A-naar-B Vervoer vs. Mobiele Werktuigen (Cat. B)",
        "durationSec": 390,
        "durationLabel": "6:30",
        "estManualReadMin": 50,
        "teams": ["Industrie", "Agrarisch", "Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026 (versie 05-03-2026), Inleiding Cat. B/C & code 270106; Milieulijst 2026 E 3413 / D 3430",
        "legalBasis": "Art. 3.42 & 3.45 Wet IB 2001; Uitvoeringsregeling EIA 2001 (Stcrt. 2025, 43281), Cat. B, C en F",
        "context": {
            "policyWhy": (
                "In de logistiek, bouw en agrarische sector overlappen transport en productie vaak op één chassis of werktuig: denk aan een betonmixer, "
                "autolaadkraan, gewasspuit, elektrische graafmachine of intern magazijnvoertuig. De Energielijst 2026 trekt een scherpe scheidslijn tussen "
                "verplaatsing van goederen en personen van A naar B (Categorie C) enerzijds en productiewerkzaamheden (Categorie B / Cat. F 270106 / MIA E 3413) anderzijds. "
                "Wie die grens mist, kiest de verkeerde code of mist een veel hogere MIA/Vamil- of SSEB-route."
            ),
            "clientSignals": [
                "\"We kopen een elektrische bestelauto of personenauto op de zaak\" → Direct signaleren: personenauto's zijn wettelijk uitgesloten van EIA; check MIA\\Vamil alleen voor specifieke niche-voertuigen (bijv. zonnepanelen-auto 3111) of KIA.",
                "\"Ons bedrijf bestelt 5 elektrische heftrucks en reachtrucks voor in het magazijn\" → Gewone elektrische heftrucks zijn uitgesloten van zowel EIA (incl. 240606) als MIA E 3413; alleen KIA (28%) is toepasbaar.",
                "\"We schaffen een elektrisch mobiel werktuig zonder cabine/bestuurdersplaats aan, of bouwen een machine om naar elektrisch\" → Toets code 270106 (Cat. F Energietransitie) op de Energielijst 2026!",
                "\"Op een vrachtwagenchassis komt een elektrische autolaadkraan of betonpomp\" → Splits strikt: het A-naar-B rijdende voertuig is transport (Cat. C / AanZET / MIA), de productie-opbouw ter plaatse is een procesinvestering (Cat. B).",
                "\"We bouwen een elektrisch grondverzetwerktuig met vaste bestuurdersplaats voor buitenwerk\" → Check MIA\\Vamil code E 3413 (27% MIA + 75% Vamil, min. €25.000, in de open lucht) of SSEB als alternatief voor EIA.",
                "\"We besparen diesel door vrachten vaker via het spoor en slimmere routeplanning te sturen\" → Let op: intermodaal vervoer en routeoptimalisatie zijn onder Cat. C (340000/440000) expliciet uitgesloten."
            ],
            "practiceCases": [
                {
                    "label": "Praktijkcasus A · Werktuig vs. Transport",
                    "title": "Ombouw en aanschaf van elektrische mobiele werktuigen zonder bestuurdersplaats en kraanopbouw",
                    "sector": "Infra & GWW-aannemerij (Vpb-tarief 25,8%)",
                    "investment": "€190.000: €110.000 elektrisch mobiel werktuig zonder vaste bestuurdersplaats (code 270106) + €80.000 elektrische kraanopbouw op truck (procesdeel)",
                    "calculation": "Code 270106 (€110.000) kwalificeert direct voor 40% EIA = €44.000 aftrek; procesdeel (€80.000) separaat getoetst onder Cat. B/320000 of MIA",
                    "outcome": "Alleen op 270106 al €11.352 netto Vpb-voordeel, zonder dat de aanvraag sneuvelt op het transportverbod."
                },
                {
                    "label": "Praktijkcasus B · Heftruck vs. Buiten-AGV",
                    "title": "Vlootvernieuwing intern logistiek transport en automatisch geleid buitenvoertuig",
                    "sector": "Groothandel & Logistiek (Vpb-tarief 25,8%)",
                    "investment": "€160.000 voor 4 elektrische magazijnheftrucks + €120.000 voor 1 elektrische buiten-AGV zonder chauffeur",
                    "calculation": "4 heftrucks = €0 EIA / €0 MIA (uitgesloten in 240606 en E 3413; wel KIA check). Buiten-AGV = MIA D 3430 (36% MIA × €120k = €43.200 aftrek × 25,8% = €11.146 + Vamil)",
                    "outcome": "Door juiste categorisatie gaat de buiten-AGV naar MIA\\Vamil (Module 31) en voorkomt het kantoor een kansloze EIA-melding op heftrucks."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Topvalkuil #1",
                    "title": "Elektrische heftrucks of magazijn-reachtrucks melden onder EIA",
                    "risk": "Adviseurs denken dat 'elektrisch rijden = EIA', maar heftrucks staan niet op de Energielijst 2026 (zelfs remenergiecode 240606 sluit elektrische heftrucks uit) én ook MIA E 3413 sluit gewone heftrucks uit.",
                    "recovery": "Check bij heftrucks alleen of het gaat om een elektrische meeneemheftruck (MIA E 3413), een buiten-AGV (MIA D 3430) of 4x4-ruwterreinheftruck (SSEB), en pas anders KIA toe."
                },
                {
                    "rank": "Topvalkuil #2",
                    "title": "Productie-apparatuur op een vrachtwagen verwarren met Cat. C transport",
                    "risk": "Als een kraan, koelopbouw voor productieverwerking ter plaatse, betonmixer of landbouwspuit als 'transportmiddel' onder Cat. C wordt gemeld, klopt de categorie en TVT-referentie niet en volgt afwijzing.",
                    "recovery": "Volg de Energielijst-hoofdregel: A-naar-B vervoer = Cat. C; productiewerkzaamheden op een transportmiddel = Cat. B (Processen) of specifieke werktuigcode."
                },
                {
                    "rank": "Topvalkuil #3",
                    "title": "Personenauto's of indirecte besparing (routeplanning) meemeldden",
                    "risk": "Personenauto's en niet-beroepsvaartuigen zijn wettelijk uitgesloten van EIA (art. 3.45 Wet IB 2001). Ook route-optimalisatiesoftware en intermodaal vervoer vallen buiten Cat. C.",
                    "recovery": "Meld uitsluitend technische maatregelen aan het beroepstransportmiddel zelf (bijv. aerodynamica of bandenspanning) bij gelijke route en belading."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. A-naar-B toets uitvoeren", "detail": "Vraag wat de hoofdfunctie is: verplaatst het middel personen/goederen van A naar B (Cat. C), of verricht het productiewerkzaamheden (Cat. B / 270106)?"},
                {"step": "2. Wettelijke uitsluitingen filteren", "detail": "Filter direct personenauto's, pleziervaart, gewone heftrucks, magazijnvoertuigen en puur logistieke route-software eruit."},
                {"step": "3. EIA vs. MIA\\Vamil / SSEB / AanZET vergelijken", "detail": "Toets elektrische mobiele werktuigen met bestuurder aan MIA E 3413 (27% MIA + 75% Vamil), buiten-AGV aan D 3430 (36%) en trucks aan AanZET."},
                {"step": "4. Factuur splitsen bij opbouw", "detail": "Splits bij combinatietrucks (chassis + werkinstallatie) de opdrachtbevestiging zodat het kwalificerende deel zuiver meldbaar is."}
            ],
            "nlBestPractice": (
                "Sinds 2026 biedt code 270106 (Cat. F) verruimde mogelijkheden voor het ombouwen van een bestaand mobiel werktuig met fossiele "
                "motor naar een elektrisch werktuig zonder vaste bestuurdersplaats. Adviseer aannemers en hoveniers daarom om bij de mechanisatieleverancier "
                "expliciet onderscheid te maken tussen ombouw van bestaande werktuigen (EIA 270106) en aankoop van nieuwe machines met cabine (MIA E 3413)."
            ),
            "stackingLinks": [
                {"label": "Binnenvaart, koeltransport & aerodynamica onder Cat. C", "relation": "Vervolgstap", "targetModuleId": 20},
                {"label": "MIA\\Vamil voor mobiele elektrische werktuigen (E 3413 / D 3430)", "relation": "Alternatief", "targetModuleId": 31},
                {"label": "Laadinfrastructuur, SPRILA & batterijen achter laadpleinen", "relation": "Combineren", "targetModuleId": 24}
            ]
        },
        "scenes": [
            {
                "title": "1. De Gouden Scheidslijn: A-naar-B vs. Productie",
                "durationSec": 65,
                "citation": "Brochure EIA – Energielijst 2026, Inleiding Categorieën & voetnoot 2",
                "spokenText": (
                    "Welkom bij module negentien over Categorie C Transportmiddelen. In de praktijk worden vrachtwagens, werkbussen en mobiele machines "
                    "nogal eens op één hoop gegooid. De Energielijst tweeduizendzesentwintig trekt echter een vlijmscherpe grens. Er is alléén sprake "
                    "van Categorie C als een bedrijfsmiddel wordt toegepast om personen of goederen van punt A naar punt B te verplaatsen in het beroepsvervoer. "
                    "Wordt een apparaat óp een voertuig of vaartuig ingezet voor productiewerkzaamheden — denk aan een kraan, betonpomp, strooier of baggerinstallatie — "
                    "dan ziet RVO dat als een procesinvestering onder Categorie B, en dus niet als transport."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Categorie C vs. Categorie B: De Hoofdregel",
                    "subheading": "Functie van het bedrijfsmiddel bepaalt de categorie en eisen",
                    "items": [
                        {"label": "Categorie C (Transport)", "value": "A → B Vervoer", "note": "Alleen beroepsvervoer van personen of goederen (weg, water, spoor).", "tone": "primary"},
                        {"label": "Categorie B (Processen)", "value": "Productiewerkzaamheden", "note": "Apparatuur op een voertuig/vaartuig voor werk ter plaatse.", "tone": "success"},
                        {"label": "Personenauto's & Pleziervaart", "value": "Wettelijk uitgesloten", "note": "Art. 3.45 Wet IB 2001 sluit personenauto's en niet-beroepsvaart uit.", "tone": "error"},
                        {"label": "Indirecte besparing", "value": "Uitgesloten", "note": "Routeoptimalisatie en intermodaal vervoer tellen niet onder 340000/440000.", "tone": "warning"}
                    ],
                    "callout": "Vraag altijd: 'Verplaatst dit de lading van A naar B, of verricht het een bewerking op locatie?'"
                }
            },
            {
                "title": "2. Mobiele Werktuigen: EIA (270106) vs. MIA (E 3413)",
                "durationSec": 70,
                "citation": "Energielijst 2026, code 270106 [W]; Milieulijst 2026, E 3413 & D 3430",
                "spokenText": (
                    "Waar landen mobiele werktuigen dan wél in tweeduizendzesentwintig? Maak onderscheid op drie kenmerken: vaste bestuurdersplaats, binnen of buiten werken, "
                    "en nieuw of ombouw. Heeft het werktuig géén vaste bestuurdersplaats — zoals een op afstand bestuurbare rupsdumper of elektrisch maaiwerktuig — "
                    "dan kwalificeert het onder EIA-code tweehonderdzeventig-nul-één-nul-zes in Categorie F, inclusief de sinds tweeduizendzesentwintig verruimde ombouw van fossiel "
                    "naar elektrisch. Heeft het werktuig wél een vaste cabine en werkt het in de open lucht, zoals een elektrische shovel? Dan is EIA meestal geen optie, "
                    "maar ga je naar MIA code E drie-vier-één-drie met zevenentwintig procent MIA en vijfenzeventig procent Vamil."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Keuzematrix Mobiele Werktuigen 2026",
                    "subheading": "EIA (40%), MIA\\Vamil (27–36% + 75% Vamil) of geen fiscale regeling",
                    "items": [
                        {"label": "Geen vaste bestuurdersplaats", "value": "EIA · Code 270106 [W]", "note": "Nieuw én ombouw van fossiel naar elektrisch (40% EIA, ook binnenshuis).", "tone": "success"},
                        {"label": "Met cabine, in open lucht", "value": "MIA · Code E 3413", "note": "27% MIA + 75% Vamil (min. €25.000, 90% grondslag, geen loodaccu, incl. meeneemheftruck).", "tone": "primary"},
                        {"label": "Buiten-AGV zonder chauffeur", "value": "MIA · Code D 3430", "note": "36% MIA + 75% Vamil voor volledig elektrisch automatisch geleid buitenvoertuig.", "tone": "primary"},
                        {"label": "Gewone magazijn-heftruck", "value": "Geen EIA / Geen MIA", "note": "Expliciet uitgesloten van zowel EIA (240606) als MIA E 3413; check alleen KIA.", "tone": "error"}
                    ],
                    "callout": "Let op: binnenwerk in een loods sluit MIA E 3413 en D 3430 uit — alleen openlucht-inzet telt daar!"
                }
            },
            {
                "title": "3. De Heftruck-Valkuil & Uitzonderingen",
                "durationSec": 60,
                "citation": "Milieulijst 2026 E 3413; Energielijst 2026 code 240606; SSEB 2026",
                "spokenText": (
                    "Laten we even stilstaan bij de allergrootste tijdverspiller op een advieskantoor: de elektrische heftruck. Vrijwel elke maand belt een "
                    "logistieke klant die vier nieuwe lithium-ion heftrucks of reachtrucks heeft besteld en veertig procent EIA verwacht. Maar op de "
                    "Energielijst tweeduizendzesentwintig staat géén code voor heftrucks — en bij teruglevering van remenergie onder code vierentwintig-nul-zes-nul-zes "
                    "zijn elektrische heftrucks zelfs met naam uitgesloten. Ook onder MIA E drie-vier-één-drie zijn pallet-, reach- en heftrucks uitgesloten. "
                    "Alleen een elektrische *meeneemheftruck* achter een vrachtwagen telt wél onder E drie-vier-één-drie, en voor een ruwterrein-heftruck in de bouw bestaat SSEB."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Heftruck-Checklist: Wat Wel en Wat Niet Kan in 2026",
                    "subheading": "Bespaar klanten een teleurstelling door direct juist te kwalificeren",
                    "items": [
                        {"label": "Standaard elektro-heftruck / reachtruck", "value": "Alleen KIA (max 28%)", "note": "Geen EIA, geen MIA\\Vamil; telt wel mee voor reguliere kleinschaligheidsaftrek.", "tone": "warning"},
                        {"label": "Elektrische meeneemheftruck", "value": "MIA E 3413 mogelijk", "note": "Mits volledig elektrisch, geen loodaccu, ≥€25.000 en inzet in open lucht.", "tone": "success"},
                        {"label": "4x4 Ruwterreinheftruck (bouw)", "value": "SSEB Aanschaf checken", "note": "Specifieke bouwsubsidie (let op jaarbudgetplafond, overtekend najaar 2026).", "tone": "primary"},
                        {"label": "Remenergie-systeem heftruck", "value": "Uitgesloten in 240606", "note": "Teruglevervoorziening remenergie bij heftrucks is expliciet uitgezonderd.", "tone": "error"}
                    ],
                    "callout": "Meld een standaard vorkheftruck nooit onder EIA 320000 of 340000 — dat leidt gegarandeerd tot afwijzing."
                }
            },
            {
                "title": "4. Praktijkcase: Combinatietruck Splitsen (Cat. C vs. Cat. B)",
                "durationSec": 65,
                "citation": "Brochure EIA 2026; Belastingdienst Vpb 25,8%",
                "spokenText": (
                    "Hoe pak je een combinatietruck aan, bijvoorbeeld een aannemer die voor driehonderdtwintigduizend euro een chassis koopt en daarop voor "
                    "honderdtachtigduizend euro een geavanceerde elektrische asfalt- of kraanopbouw laat plaatsen die op batterijen ter plaatse werkt? "
                    "Als je vijf ton op één factuur voor 'vrachtwagen' indient onder Categorie C, gaat alles mis. Het rijdende A-naar-B-chassis toets je "
                    "apart op zero-emissie transportregelingen zoals AanZET of MIA voor zware bedrijfswagens. De elektrische productie-opbouw die ter plaatse "
                    "werkt, beoordeel je los als procesinvestering onder Categorie B of code tweehonderdzeventig-nul-één-nul-zes — en je laat de leverancier twee aparte orderregels opstellen."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Casus: Truckchassis (Cat. C) vs. Elektrische Opbouw (Cat. B)",
                    "subheading": "Splits de investeringsopdracht vóór ondertekening",
                    "items": [
                        {"label": "Rijdend truckchassis (A→B)", "value": "€320.000 (AanZET/MIA)", "note": "Valt onder transport: check zero-emissie trucksubsidie i.p.v. EIA.", "tone": "neutral"},
                        {"label": "Elektrische procesopbouw", "value": "€180.000 (Cat. B / 270106)", "note": "Productiewerk op locatie: elektrisch werktuig / procesvoorziening toetsen.", "tone": "primary"},
                        {"label": "EIA op kwalificerend deel", "value": "40% × €180.000 = €72.000", "note": "Voorbeeld bij kwalificatie proces-/werktuigdeel onder EIA.", "tone": "success"},
                        {"label": "Netto Vpb-besparing (25,8%)", "value": "€18.576 netto", "note": "Plus voorkomt afwijzing door verkeerde Cat. C-aanvraag.", "tone": "success"}
                    ],
                    "callout": "Een gecombineerde koopovereenkomst zonder kostenverdeling vertraagt zowel AanZET/MIA als EIA."
                }
            },
            {
                "title": "5. Generieke Transportcodes 340000 & 440000",
                "durationSec": 65,
                "citation": "RVO.nl/milieu-en-energielijst-2026/440000; Brochure EIA 2026",
                "spokenText": (
                    "Net als bij processen kent ook Categorie C twee generieke codes: driehonderdveertigduizend voor aanpassingen aan bestaande transportmiddelen "
                    "en vierhonderdveertigduizend voor technische voorzieningen aan nieuwe transportmiddelen. De eisen zijn vrijwel identiek aan Categorie B: "
                    "de terugverdientijd moet tussen vijf en vijftien jaar liggen, berekend tegen marktgangbare brandstofprijzen als het om diesel of LNG gaat, "
                    "of tegen de RVO-tabel bij stroom en gas. Maar let op een extra valkuil bij transport: de besparing moet worden berekend op basis van "
                    "dezelfde rij- of vaarroute, dezelfde goederen en maximale belading. Zogenaamde logistieke efficiëntie telt dus niet mee."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Valkuilen bij Generieke Transportcodes 340000 / 440000",
                    "subheading": "Strikte voorwaarden voor directe energiebesparing aan het voertuig",
                    "items": [
                        {"label": "Valkuil 1 · Route & Intermodaal", "value": "Indirect = uitgesloten", "note": "Overschakelen op spoor/water of routeplanningssysteem mag niet onder 340000/440000.", "tone": "error"},
                        {"label": "Valkuil 2 · Variabele belading", "value": "Norm = maximale belading", "note": "Besparing moet bewezen worden op identieke route, gelijke goederen en vollast.", "tone": "warning"},
                        {"label": "Valkuil 3 · Specifieke [W]-voorrang", "value": "Aerodynamica / Banden", "note": "Valt de maatregel onder 240906 of 241228? Dan is generiek melden verboden.", "tone": "error"}
                    ],
                    "callout": "Bij niet-aantoonbare route-onafhankelijke besparing volgt bij 340000/440000 vrijwel altijd een RVO-vragenbrief."
                }
            },
            {
                "title": "6. Integrale Mobiliteits-Advieskaart",
                "durationSec": 65,
                "citation": "Subvention Academy Adviesprotocol Mobiliteit 2026",
                "spokenText": (
                    "Samenvattend: bij elk transport- of machinevraagstuk doorloop je als adviseur vier vragen. Eén: is het verplaatsing van A naar B of "
                    "productiewerkzaamheid? Twee: gaat het om een uitgesloten voertuig zoals een personenauto, pleziervaartuig of standaard heftruck? Drie: "
                    "biedt een andere regeling — zoals MIA Vamil, SSEB of AanZET — meer financieel voordeel dan de tien komma drie procent netto EIA? En vier: "
                    "hoe splitsen we de investeringsbegroting tussen rijdend materieel, laadinfra en procesopbouw? In de volgende module duiken we diep in "
                    "de specifieke Cat. C-codes voor binnenvaart, koeltransport, bandenspanning en aerodynamica."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Beslisboom Mobiliteit & Werktuigen",
                    "subheading": "Altijd eerst regelingkeuze vóór het zetten van de handtekening",
                    "items": [
                        {"label": "1. Functiecheck", "value": "A→B (Cat. C) vs. Werk (Cat. B/F)", "note": "Scheid transportbeweging van productiewerkzaamheden ter plaatse.", "tone": "primary"},
                        {"label": "2. Uitsluitingsfilter", "value": "Auto / Heftruck / Route", "note": "Haal uitgesloten voertuigen en indirecte software direct uit het EIA-traject.", "tone": "error"},
                        {"label": "3. Regeling-optimum", "value": "EIA vs. MIA / SSEB / AanZET", "note": "Vergelijk netto % (EIA 10,3% vs. MIA 27–36% + Vamil vs. directe cash-subsidie).", "tone": "success"},
                        {"label": "4. Dossier & Order", "value": "Splits offerte + 3 mnd klok", "note": "Zet besteldata vast en voorkom onomkeerbare verkeerde meldingen.", "tone": "primary"}
                    ],
                    "callout": "MIA en EIA zijn voor hetzelfde bedrijfsmiddel onverenigbaar en achteraf niet om te zetten!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Wanneer valt een mobiel bedrijfsmiddel op wielen of op een schip volgens de Energielijst 2026 onder Categorie C (Transportmiddelen) in plaats van Categorie B?",
                "options": [
                    "Altijd zodra het een kenteken of vaartuigregistratie heeft",
                    "Alleen als het bedrijfsmiddel wordt toegepast om personen of goederen van A naar B te verplaatsen",
                    "Uitsluitend als het elektrisch wordt aangedreven"
                ],
                "correct": 1,
                "explanation": "Volgens de Energielijst 2026 is sprake van transport (Cat. C) bij verplaatsing van A naar B. Wordt het bedrijfsmiddel op het transportmiddel ingezet voor productiewerkzaamheden, dan is het Cat. B (Processen).",
                "citation": "Brochure EIA – Energielijst 2026, Inleiding Categorieën"
            },
            {
                "question": "Een aannemer koopt een op afstand bestuurbaar elektrisch rupswerktuig zonder vaste bestuurdersplaats (€65.000). Welke fiscale code past in 2026?",
                "options": [
                    "EIA-code 270106 [W] (Mobiel elektrisch werktuig zonder vaste bestuurdersplaats)",
                    "EIA-code 240606 (Remenergie)",
                    "Geen enkele regeling, want het heeft geen kenteken"
                ],
                "correct": 0,
                "explanation": "Code 270106 [W] op de Energielijst 2026 dekt specifiek mobiele elektrische werktuigen zonder vaste bestuurdersplaats (zowel nieuw als ombouw).",
                "citation": "RVO.nl/milieu-en-energielijst-2026/270106"
            },
            {
                "question": "Een groothandel investeert €120.000 in 3 nieuwe elektrische magazijn-reachtrucks en heftrucks. Welke subsidieroute is hiervoor beschikbaar?",
                "options": [
                    "40% EIA onder code 240606",
                    "27% MIA + 75% Vamil onder code E 3413",
                    "Geen EIA en geen reguliere MIA\\Vamil (wel eventueel KIA, mits binnen totaal-investeringsbandbreedte)"
                ],
                "correct": 2,
                "explanation": "Gewone elektrische heftrucks en reachtrucks voor magazijngebruik zijn uitgesloten van zowel EIA als MIA E 3413 (alleen meeneemheftrucks/buiten-AGV's/SSEB ruwterrein hebben uitzonderingen). KIA blijft wel mogelijk.",
                "citation": "Energielijst 2026 (240606); Milieulijst 2026 (E 3413)"
            },
            {
                "question": "Welke kostenbesparing is onder de generieke transportcodes 340000 en 440000 expliciet uitgesloten?",
                "options": [
                    "Aerodynamische maatregelen die brandstof besparen bij gelijke belading",
                    "Indirecte besparing door intermodaal vervoer (weg naar spoor) of routeoptimalisatie",
                    "Automatische meet- en regelapparatuur die direct brandstof op de motor bespaart"
                ],
                "correct": 1,
                "explanation": "De toelichting bij 340000/440000 sluit voorzieningen uit die het transportmiddel zelf niet energie-efficiënter maken, waaronder intermodaal vervoer en routeoptimalisatie.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/440000"
            },
            {
                "question": "Een hoveniersbedrijf bouwt een bestaande diesel-grondfrees (zonder bestuurdersplaats) om door de dieselmotor te vervangen door een elektromotor met accupakket. Komt dit in aanmerking voor EIA 2026?",
                "options": [
                    "Nee, ombouw van bestaande machines is altijd uitgesloten",
                    "Ja, mits de met fossiele brandstof aangedreven motor wordt vervangen door een elektromotor onder code 270106",
                    "Alleen als de machine een rijbewijsplichtig kenteken heeft"
                ],
                "correct": 1,
                "explanation": "Code 270106 (en verruimd in de wijzigingen voor 2026) staat expliciet toe dat bij ombouw de fossiele motor wordt vervangen door een elektromotor.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/270106; Wijzigingen 2026"
            },
            {
                "question": "Wat moet een transporteur bij berekening van de terugverdientijd onder code 440000 als uitgangspunt voor de besparing nemen?",
                "options": [
                    "Een gemiddeld halve belading op wisselende internationale ritten",
                    "Dezelfde rij- of vaarroute, dezelfde goederen en uitgaande van maximale belading",
                    "De besparing per kilometer inclusief winst op personeelskosten"
                ],
                "correct": 1,
                "explanation": "RVO schrijft voor 340000/440000 voor dat de energiebesparing gebaseerd is op dezelfde rij- of vaarroute, dezelfde goederen en maximale belading.",
                "citation": "Energielijst 2026, code 440000"
            }
        ],
        "onePager": [
            {"title": "Scheidslijn Cat. C vs. B", "body": "Cat. C = vervoer van A naar B in beroepsvervoer. Productiewerk op een voertuig/vaartuig = Cat. B (Processen)."},
            {"title": "Wettelijke Uitsluitingen", "body": "Personenauto's, niet-beroepsvaartuigen en standaard magazijnheftrucks komen niet in aanmerking voor EIA."},
            {"title": "Code 270106 [W] (Cat. F)", "body": "Mobiel elektrisch werktuig zonder vaste bestuurdersplaats (nieuw én ombouw fossiel → elektrisch)."},
            {"title": "MIA E 3413 & D 3430", "body": "Elektrische mobiele werktuigen met cabine of buiten-AGV in de open lucht gaan vaak naar MIA\\Vamil (27–36% MIA)."},
            {"title": "Meeneemheftruck vs. Heftruck", "body": "Standaard vork-/reachtrucks: geen EIA/MIA (wel KIA). Elektrische meeneemheftruck kan onder MIA E 3413."},
            {"title": "Splits Combinatietrucks", "body": "Scheid het A-naar-B truckchassis (AanZET/MIA) contractueel van elektrische procesopbouw (Cat. B / 270106)."},
            {"title": "Generiek 340000 / 440000", "body": "TVT 5–15 jaar verplicht; alleen directe besparing op gelijke route, gelijke goederen en maximale belading."},
            {"title": "Geen Routeoptimalisatie", "body": "Intermodaal vervoer en ritplanningssoftware zijn onder 340000 en 440000 uitdrukkelijk uitgesloten."}
        ]
    },
    {
        "id": 20,
        "code": "Module 20",
        "scheme": "EIA",
        "track": "Cat. C–F · Transport, Opslag & Transitie",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Binnenvaart, Koeltransport, Bandenspanning & Aerodynamica onder Cat. C",
        "durationSec": 420,
        "durationLabel": "7:00",
        "estManualReadMin": 60,
        "teams": ["Industrie", "Agrarisch", "Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026 (versie 05-03-2026); Wijzigingen 2026 (codes 240612, 240906, 241228, aerodynamische vrachtwagencabine)",
        "legalBasis": "Art. 3.42 & 3.45 Wet IB 2001; Uitvoeringsregeling EIA 2001 (Stcrt. 2025, 43281), Cat. C",
        "context": {
            "policyWhy": (
                "Hoewel vrachtwagens zelf zelden als geheel op de Energielijst staan, biedt Categorie C gerichte, laagdrempelige en hoogrentende "
                "kansen voor de Nederlandse binnenvaart-, transport- en agrosensectoren. In 2026 zijn juist de aerodynamische vrachtwagencabine en "
                "strenge emissieloze koeltransportregels actueel, naast bekende toppers als energiezuinige scheepsmotoren (240612), automatische "
                "bandenspanningregelsystemen (240906) en aerodynamische aanhangers (241228). Adviseurs die de code-maxima en uitsluitingen beheersen, scoren direct in de vloot."
            ),
            "clientSignals": [
                "\"Onze binnenvaartschipper vervangt de oude hoofdmotor door een energiezuinige motor of dieselelektrische aandrijving\" → Direct toetsen aan code 240612 (alleen bij vervanging in bestaand beroepsvaartuig!).",
                "\"We kopen 10 nieuwe koelopleggers met een elektrische koelunit én een ingebouwd dieselaggregaat als back-up\" → Alarm! Een koelinstallatie gecombineerd met dieselaggregaat is onder EIA uitgesloten.",
                "\"Onze trekkers en agrarische kippers krijgen automatische bandendrukwissels vanuit de cabine\" → Check code 240906 deel a (landbouw) of deel b (automatische correctie wegtransport, géén losse TPMS-sensor!).",
                "\"We bestellen gesloten aanhangers van €40.000 per stuk met afgeronde aerodynamische hoeken\" → Check code 241228: radius ≥ 15 cm, ≥ 10% frontaal oppervlak én let op het plafond van max €5.000 per aanhanger!",
                "\"Onze nieuwe trekkers hebben in 2026 een gecertificeerde verlengde aerodynamische vrachtwagencabine\" → Nieuw op de Energielijst 2026! Check de specifieke cabine-eisen vóór opdracht.",
                "\"We leggen een duurzame schroeftunnel of boegvorm aan op een nieuwbouw-binnenvaartschip\" → Toets generiek onder 440000 (TVT 5–15 jaar op gelijke vaarroute en vollast) of check MIA."
            ],
            "practiceCases": [
                {
                    "label": "Praktijkcasus A · Binnenvaart (240612)",
                    "title": "Vervanging hoofdmotor door energiezuinige scheepsmotor met elektromotor op de hoofdas",
                    "sector": "Binnenvaart beroepsgoederenvervoer (Vpb-tarief 25,8%)",
                    "investment": "€620.000 in bestaand 110m-binnenvaartschip (code 240612, besteld op 18-03-2026)",
                    "calculation": "40% EIA-aftrek = €248.000 extra winstaftrek × 25,8% Vpb (check afbakening met MIA\\Vamil voor Stage V/elektrisch)",
                    "outcome": "€63.984 netto belastingvoordeel via EIA (of kies vooraf bewust voor MIA\\Vamil bij waterstofaandrijving onder code 3321)."
                },
                {
                    "label": "Praktijkcasus B · Wegtransport vlootpakket",
                    "title": "Vlootvernieuwing met e-as koelunits, bandenspanningregelsystemen en aerodynamische aanhangers",
                    "sector": "Geconditioneerd wegtransport (Vpb-tarief 25,8%)",
                    "investment": "10 elektrische regeneratieve koelunits zonder dieselaggregaat (€280.000) + 10 systemen code 240906 (€42.000) + 5 aanhangers code 241228 (€175.000 factuur → max €5.000/stuk = €25.000 subsidiabel)",
                    "calculation": "Totale EIA-grondslag = €280.000 + €42.000 + €25.000 = €347.000 → 40% = €138.800 aftrek × 25,8% Vpb",
                    "outcome": "€35.810 netto fiscaal voordeel zonder afwijzing op het €5.000-plafond van code 241228."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Topvalkuil #1",
                    "title": "De volledige €35.000–€45.000 factuur van een aerodynamische aanhanger opgeven onder 241228",
                    "risk": "Code 241228 heeft een keihard maximum investeringsbedrag van €5.000 per aanhanger, én de samentelregel verbiedt om restkosten van die aanhanger via een andere code bij te melden.",
                    "recovery": "Begrens elke aanhanger onder 241228 strikt op €5.000 en verifieer op bouwtekening de 15 cm afrondingsradius en ≥10% frontaal oppervlak."
                },
                {
                    "rank": "Topvalkuil #2",
                    "title": "Diesel-hybride transportkoeling aanmelden als energiezuinige koelinstallatie",
                    "risk": "De Energielijst 2026 stelt expliciet: 'Een koelinstallatie gecombineerd met dieselaggregaat komt niet in aanmerking.' Zelfs een klein ingebouwd diesel-noodaggregaat op een e-koeltrailer blokkeert de hele post.",
                    "recovery": "Controleer de datasheet van de koelunit op 100% emissieloze/elektrische aandrijving (e-PTO, regeneratieve e-as of batterijpakket) zonder dieselmotor."
                },
                {
                    "rank": "Topvalkuil #3",
                    "title": "Nieuwbouw-scheepsmotor melden onder 240612 of los TPMS-systeem melden onder 240906",
                    "risk": "Code 240612 geldt uitsluitend bij *vervanging* in een bestaand schip (nieuwbouw niet!), en code 240906 vereist roterende persluchtaansluitingen die actief druk regelen — niet alleen een sensor die waarschuwt.",
                    "recovery": "Check bij scheepsmotoren het bouwjaar/vervangingsbewijs van het schip (en voor nieuwbouw MIA 3321/waterstof of 440000), en check bij banden de geïntegreerde luchtaansluiting."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Vlootlijst uitpluizen op deelcomponenten", "detail": "Loop bij transport- en scheepvaartklanten elk offerteblad na op cabine, koelunit, bandenregeling, aanhanger en scheepsmotor."},
                {"step": "2. Technische drempels & maxima toetsen", "detail": "Check 15 cm radius / €5.000-plafond (241228), automatische luchtdrukcorrectie (240906), vervangings-eis (240612) en 0% dieselaggregaat bij koeling."},
                {"step": "3. Vergelijk EIA met MIA\\Vamil (E 3110 / 3321)", "detail": "Toets bij volledige emissieloze koelopleggers of waterstofschepen of MIA\\Vamil over de hele eenheid hoger uitkomt dan EIA op deelcomponenten."},
                {"step": "4. Kenteken- & scheepsbewijs borgen", "detail": "Leg kentekens, ENI-nummer binnenvaartschip, technische tekeningen en opdrachtbevestigingen vast binnen de 3-maanden meldtermijn."}
            ],
            "nlBestPractice": (
                "Bij koeltransporteurs en binnenvaartrederijen zit de grootste winst in het vóór ondertekening naast elkaar leggen van EIA en MIA\\Vamil. "
                "Zo heeft een los koelblok (zonder dieselaggregaat) onder EIA 40% aftrek, terwijl een complete elektrische oplegger of waterstofaangedreven "
                "schip (MIA 3321) via MIA\\Vamil op een veel bredere investeringsgrondslag plus liquiditeitsvoordeel via 75% Vamil kan rekenen."
            ),
            "stackingLinks": [
                {"label": "A-naar-B Vervoer vs. Mobiele Werktuigen (Cat. B/C)", "relation": "Vervolgstap", "targetModuleId": 19},
                {"label": "MIA\\Vamil voor zero-emissie transport & waterstofschepen", "relation": "Alternatief", "targetModuleId": 31},
                {"label": "Dossieropbouw, datasheets & maxima-bewaking bij RVO", "relation": "Vervolgstap", "targetModuleId": 27}
            ]
        },
        "scenes": [
            {
                "title": "1. Specifieke Kansen binnen Categorie C",
                "durationSec": 65,
                "citation": "Brochure EIA – Energielijst 2026, Cat. C Transportmiddelen",
                "spokenText": (
                    "Welkom bij module twintig. Waar veel adviseurs denken dat er in Categorie C weinig te halen valt omdat gewone dieseltrucks en "
                    "personenauto's uitgesloten zijn, laten vier specifieke niches juist mooie belastingbesparingen zien: binnenvaart, elektrisch koeltransport, "
                    "bandenspanningregelsystemen en aerodynamica. Nieuw op de Energielijst tweeduizendzesentwintig is bovendien de aerodynamische vrachtwagencabine! "
                    "Let wel op een rode draad door heel Categorie C: het gaat vrijwel altijd om specifieke componenten met strakke maatvoering en soms harde investeringsmaxima."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "De 4 Topthema's in Categorie C (2026)",
                    "subheading": "Gerichte fiscale stimulans voor wegtransport, landbouwvervoer & binnenvaart",
                    "items": [
                        {"label": "Binnenvaart · 240612 [W]", "value": "Scheepsmotor vervanging", "note": "Alleen bij vervanging in bestaand beroepsvaartuig.", "tone": "primary"},
                        {"label": "Koeltransport (Elektrisch)", "value": "Geen dieselaggregaat!", "note": "Koelunit met dieselaggregaat is keihard uitgesloten in 2026.", "tone": "error"},
                        {"label": "Banden · 240906 [W]", "value": "Actief luchtdruksysteem", "note": "Landbouw (cabine-instelbaar) en wegtransport (automatische correctie).", "tone": "success"},
                        {"label": "Aerodynamica · 241228 [W]", "value": "Max €5.000 / aanhanger", "note": "Plus NIEUW 2026: Aerodynamische vrachtwagencabine [W].", "tone": "warning"}
                    ],
                    "callout": "Meld alleen het beroepsvervoer; pleziervaart en niet-beroepsmatige voertuigen zijn uitgesloten."
                }
            },
            {
                "title": "2. Binnenvaart: Code 240612, 440000 & MIA 3321",
                "durationSec": 75,
                "citation": "Energielijst 2026, code 240612 [W] en 440000; Milieulijst 2026 code 3321",
                "spokenText": (
                    "In de binnenvaart draait code vierentwintig-nul-zes-twaalf om de energiezuinige scheepsmotor, inclusief varianten met een elektromotor "
                    "op de hoofdas. De belangrijkste valkuil? De toelichting bepaalt uitdrukkelijk dat deze code uitsluitend geldt bij *vervanging* van "
                    "een scheepsmotor in een bestaand schip voor beroepsvervoer — nooit bij een nieuw te bouwen schip. Bij nieuwbouwschepen moet je uitwijken "
                    "naar generieke code vierhonderdveertigduizend voor extra voortstuwingsrendement, of naar de Milieulijst als het schip wordt uitgerust "
                    "met waterstofaandrijving onder code drie-drie-twee-één, of zuinige Stage V-certificering via MIA Vamil."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Binnenvaart in 2026: EIA vs. MIA\\Vamil",
                    "subheading": "Onderscheid tussen hermotorisering (bestaand) en nieuwbouw",
                    "items": [
                        {"label": "240612 [W] · Scheepsmotor", "value": "Alleen vervanging bestaand", "note": "Geldig voor beroepsvaart (a en b), incl. elektrische hoofdas-ondersteuning.", "tone": "success"},
                        {"label": "340000 / 440000 · Maatwerk", "value": "TVT 5–15 jr gelijke vaarroute", "note": "Bijv. romp-/schroefaanpassingen of WTW aan boord (mits vollast-referentie).", "tone": "primary"},
                        {"label": "MIA 3321 · Waterstofschip", "value": "Brandstofcel / H2-motor", "note": "Ingebouwde brandstofcel + elektromotor + accupakket loopt via MIA\\Vamil.", "tone": "neutral"},
                        {"label": "Niet-beroepsvaartuigen", "value": "Wettelijk uitgesloten", "note": "Recreatievaart en charter zonder beroepsvervoer krijgen géén EIA.", "tone": "error"}
                    ],
                    "callout": "Leg het ENI-nummer, oude motorgegevens en binnenvaart-exploitatievergunning direct in het dossier."
                }
            },
            {
                "title": "3. Koeltransport: De 0%-Diesel Eis",
                "durationSec": 70,
                "citation": "Brochure EIA – Energielijst 2026, Cat. C Koelinstallaties",
                "spokenText": (
                    "Geconditioneerd transport is een grote energiegebruiker, maar RVO stelt in tweeduizendzesentwintig een snoeiharde voorwaarde: "
                    "een koelinstallatie gecombineerd met een dieselaggregaat komt niet in aanmerking voor EIA! Veel vervoerders bestellen een moderne "
                    "elektrische koeltrailer die tijdens het rijden energie terugwint via een generator-as of zonnepanelen op het dak, maar laten voor de "
                    "zekerheid toch een klein diesel-noodaggregaat meebouwen. Zodra dat dieselaggregaat aanwezig is, vervalt het recht op EIA voor de hele "
                    "koelunit. Alleen volledig elektrisch aangedreven koelunits — eventueel met accupakket en walstroomaansluiting — kwalificeren."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Koeltransport: Elektrisch vs. Diesel-Hybride",
                    "subheading": "Waar RVO op afwijst bij koelopleggers en bakwagens",
                    "items": [
                        {"label": "100% Elektrische koelunit", "value": "e-As / Batterij / e-PTO", "note": "Volledig elektrisch zonder eigen verbrandingsmotor kwalificeert.", "tone": "success"},
                        {"label": "Met diesel-back-upaggregaat", "value": "Volledig uitgesloten", "note": "Ook een hybride koelmachine met ingebouwde dieselmotor wordt afgewezen.", "tone": "error"},
                        {"label": "Zonnepanelen op trailer", "value": "Koppelingscheck", "note": "Kleine PV-dakpanelen bij elektrische koeling verhogen autonomie zonder diesel.", "tone": "primary"},
                        {"label": "Complete e-koeltrailer", "value": "Check MIA\\Vamil alternatief", "note": "Soms pakt MIA\\Vamil voor de totale emissieloze oplegger gunstiger uit.", "tone": "warning"}
                    ],
                    "callout": "Check op het koelmachine-datasheet altijd het type aandrijving: geen dieselmotor = groen licht!"
                }
            },
            {
                "title": "4. Bandenspanning (240906) & Aerodynamica (241228 + Cabine)",
                "durationSec": 75,
                "citation": "Energielijst 2026, codes 240906 [W] en 241228 [W]; Wijzigingen 2026",
                "spokenText": (
                    "Dan twee prachtige vlootcodes met strenge technische details. Code vierentwintig-nul-negen-nul-zes voor bandenspanningregelsystemen "
                    "kent twee onderdelen. Onderdeel A is voor landbouwvoertuigen die vanuit de cabine schakelen tussen lage akkerdruk en hogere wegdruk. "
                    "Onderdeel B is voor het wegtransport en eist een *automatisch* controlerend én corrigerend systeem met roterende persluchtaansluitingen "
                    "en geïntegreerde ventielen — een simpel dashboardlampje dat alleen een lekke band meldt, volstaat dus niet! En bij code vierentwintig-twaalf-achtentwintig "
                    "voor aerodynamische aanhangers geldt behalve de afrondingsradius van vijftien centimeter het harde investeringsmaximum van vijfduizend euro per aanhanger."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekenvoorbeeld: Vlootpakket Cat. C incl. €5.000-Plafond",
                    "subheading": "10 e-koelunits + 10 bandensystemen + 5 aerodynamische aanhangers",
                    "items": [
                        {"label": "10x e-Koelunit (0% diesel)", "value": "€280.000", "note": "Regeneratieve e-as + LFP-koelbatterij volledig subsidiabel.", "tone": "success"},
                        {"label": "10x Bandenregeling (240906)", "value": "€42.000", "note": "Automatisch drukregelend met roterende aansluitingen.", "tone": "success"},
                        {"label": "5x Aanhanger (241228 cap)", "value": "€25.000 (max €5k/st)", "note": "Factuur €175.000, maar code-maximum begrenst grondslag op 5 × €5.000.", "tone": "warning"},
                        {"label": "40% EIA → Netto Vpb (25,8%)", "value": "€35.810 netto", "note": "40% × €347.000 = €138.800 aftrek × 25,8% Vpb.", "tone": "primary"}
                    ],
                    "callout": "Nieuw in 2026: Aerodynamische vrachtwagencabine [W] — combineer direct met vlootvernieuwing!"
                }
            },
            {
                "title": "5. Topvalkuilen bij Maxima & Technische Eisen",
                "durationSec": 70,
                "citation": "Brochure EIA 2026, Specifieke bedrijfsmiddelen & maxima",
                "spokenText": (
                    "Pas bij Categorie C vooral op de samentelregel voor maximumbedragen uit hoofdstuk één van de brochure. Als een code een maximum "
                    "investeringsbedrag bevat — zoals die vijfduizend euro per aanhanger onder vierentwintig-twaalf-achtentwintig — en onderdelen van dezelfde "
                    "investering óók onder een andere code zonder maximum zouden kunnen passen, dan blijft het plafond van vijfduizend euro gelden voor het "
                    "totaal aan meldingen! Ook bij de nieuwe aerodynamische vrachtwagencabine in tweeduizendzesentwintig moet het gecertificeerde "
                    "meerprijs- of cabinebedrag zuiver worden onderbouwd volgens de exacte voorwaarden van de Staatscourant-tekst."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "3 Specifieke Valkuilen in Cat. C Transportdossiers",
                    "subheading": "Strenge toetsing door RVO op maxima en definities",
                    "items": [
                        {"label": "Valkuil 1 · Maximum opsplitsen", "value": "241228 €5.000 omzeilen", "note": "Onderdelen van dezelfde aanhanger elders bijmelden breekt de plafondregel.", "tone": "error"},
                        {"label": "Valkuil 2 · Passief TPMS", "value": "Geen 240906 b.", "note": "Alleen druksensoren zonder automatische luchttoevoer/-correctie worden afgewezen.", "tone": "warning"},
                        {"label": "Valkuil 3 · Nieuwbouw op 240612", "value": "Verkeerde scheepscode", "note": "240612 geldt alléén bij vervanging van de motor in een bestaand schip.", "tone": "error"}
                    ],
                    "callout": "Vraag bij aerodynamische cabines en aanhangers altijd de maatvoeringstekening van de carrosseriebouwer op."
                }
            },
            {
                "title": "6. Adviesworkflow Transport & Binnenvaart",
                "durationSec": 70,
                "citation": "Subvention Academy Adviesprotocol Transport 2026",
                "spokenText": (
                    "Hoe maak je hier in één klantgesprek goud van? Vraag bij elke vervangingsinvestering in vrachtwagens, trailers, landbouwvoertuigen "
                    "of binnenvaartschepen de volledige configuratiespecificatie op vóór de order getekend wordt. Check de aerodynamische cabine, "
                    "de radius van de aanhangerhoeken, het automatische bandenspanningsregelsysteem en bij koeltrailers het ontbreken van een dieselaggregaat. "
                    "Leg per kenteken of ENI-scheepsnummer vast welke componenten onder Categorie C vallen, controleer de vergelijking met MIA Vamil en "
                    "zet de drie-maanden termijn direct in het CRM."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Van Offerte-Check naar Vloot-EIA",
                    "subheading": "Standaard werkwijze bij transport- en scheepvaartklanten",
                    "items": [
                        {"label": "1. Voertuigconfiguratie", "value": "Cabine, trailer, koeling, banden", "note": "Check alle 2026-specifieke codes per kenteken of ENI-nummer.", "tone": "primary"},
                        {"label": "2. Uitsluitings- & Cap-check", "value": "0% dieselkoel & €5k-cap", "note": "Filter hybride dieselkoeling uit en begrens 241228 op €5.000.", "tone": "warning"},
                        {"label": "3. MIA-vergelijking", "value": "E-trailer / H2-schip (3321)", "note": "Kies vóór bestelling tussen EIA-componenten of MIA\\Vamil totaalobject.", "tone": "success"},
                        {"label": "4. Tekeningen & Melding", "value": "3 maanden na order", "note": "Bewaar bouwtekeningen (radius ≥15 cm) en datasheets in RVO-dossier.", "tone": "primary"}
                    ],
                    "callout": "Juist bij grote vlootorders tikt het optellen van bandensystemen, cabines en e-koelunits aan tot tienduizenden euro's."
                }
            }
        ],
        "quiz": [
            {
                "question": "Wat is het maximale investeringsbedrag dat per aerodynamische aanhanger onder code 241228 in aanmerking komt voor EIA 2026?",
                "options": [
                    "€5.000 per aanhanger",
                    "€25.000 per aanhanger",
                    "Geen maximum, het volledige factuurbedrag telt mee"
                ],
                "correct": 0,
                "explanation": "Code 241228 bepaalt expliciet: 'Het maximum investeringsbedrag, dat voor Energie-investeringsaftrek in aanmerking komt, bedraagt € 5.000 per aanhanger.'",
                "citation": "RVO.nl/milieu-en-energielijst-2026/241228"
            },
            {
                "question": "Aan welke minimale geometrische eis moeten de afgeronde hoeken van een aerodynamische aanhanger onder code 241228 voldoen?",
                "options": [
                    "Radius ≥ 5 cm en ≥ 5% van het zijvlak",
                    "Radius ≥ 15 cm en ≥ 10% van het totale frontale oppervlak",
                    "Alleen een achterspoiler zonder afgeronde hoeken volstaat"
                ],
                "correct": 1,
                "explanation": "De voorzijde en zijkanten van de gesloten opbouw moeten aerodynamisch afgeronde hoeken hebben met een minimale radius van 15 cm die ten minste 10% van het frontale oppervlak beslaan.",
                "citation": "Energielijst 2026, code 241228 [W]"
            },
            {
                "question": "Een transportbedrijf koopt een elektrische koeloplegger die onderweg op de e-as laadt, maar wel beschikt over een ingebouwd dieselaggregaat als noodvoorziening. Kwalificeert deze koelunit voor EIA 2026?",
                "options": [
                    "Ja, mits het dieselaggregaat minder dan 20% van de draaiuren maakt",
                    "Nee, een koelinstallatie gecombineerd met een dieselaggregaat komt niet in aanmerking",
                    "Ja, maar alleen voor 50% van de aankoopprijs"
                ],
                "correct": 1,
                "explanation": "De Energielijst 2026 sluit een koelinstallatie gecombineerd met een dieselaggregaat uitdrukkelijk uit van EIA.",
                "citation": "Brochure EIA – Energielijst 2026, Cat. C"
            },
            {
                "question": "Welke voorwaarde geldt in 2026 voor code 240612 (Energiezuinige scheepsmotor)?",
                "options": [
                    "Alleen geldig bij vervanging van een scheepsmotor in een bestaand schip voor beroepsvervoer",
                    "Alleen geldig bij nieuwbouw van plezierjachten",
                    "Alleen geldig bij buitenboordmotoren onder 50 kW"
                ],
                "correct": 0,
                "explanation": "De toelichting op code 240612 bepaalt dat de energiezuinige scheepsmotor alleen in aanmerking komt bij vervanging van een scheepsmotor in een bestaand schip.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/240612"
            },
            {
                "question": "Voldoet een standaard TPMS-systeem dat de chauffeur waarschuwt bij te lage bandenspanning aan code 240906 (Bandenspanningregelsysteem) voor wegtransport?",
                "options": [
                    "Ja, iedere bandenspanningsmeter kwalificeert",
                    "Nee, onderdeel b eist een automatisch controlerend én corrigerend systeem met roterende persluchtaansluitingen en geïntegreerde ventielen",
                    "Ja, als het gecombineerd wordt met winterbanden"
                ],
                "correct": 1,
                "explanation": "Voor wegtransport eist code 240906 onder b. een automatische controle-unit, roterende persluchtaansluitingen en geïntegreerde ventielen die de bandendruk automatisch corrigeren.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/240906"
            },
            {
                "question": "Welke nieuwe investering is per 1 januari 2026 toegevoegd aan de Energielijst voor het wegtransport?",
                "options": [
                    "Standaard personenauto op benzine",
                    "Aerodynamische vrachtwagencabine",
                    "Standaard diesel-bestelbus"
                ],
                "correct": 1,
                "explanation": "RVO heeft per 2026 de aerodynamische vrachtwagencabine als nieuwe maatregel op de Energielijst opgenomen om de luchtweerstand van trucks te verlagen.",
                "citation": "Wijzigingen Energielijst 2026 | RVO.nl"
            }
        ],
        "onePager": [
            {"title": "Code 240612 [W] (Binnenvaart)", "body": "Energiezuinige scheepsmotor (incl. e-motor op hoofdas): alleen bij *vervanging* in een bestaand beroepsvaartuig."},
            {"title": "Koeltransport zonder Diesel", "body": "Alleen 100% elektrische koelunits (e-as/accu/e-PTO); elke combinatie met een dieselaggregaat is uitgesloten."},
            {"title": "Code 240906 [W] (Banden)", "body": "Landbouw: vanuit cabine instelbaar (a). Wegtransport: automatisch controleren én corrigeren via luchtaansluiting (b)."},
            {"title": "Code 241228 [W] (Aanhanger)", "body": "Gesloten aanhanger met eigen kenteken, hoekradius ≥ 15 cm (≥ 10% frontaal vlak) en max €5.000 per aanhanger."},
            {"title": "Nieuw 2026: Aero-Cabine", "body": "Aerodynamische vrachtwagencabine [W] nieuw toegevoegd om luchtweerstand van trekkers te verlagen."},
            {"title": "Cap-Samentelregel", "body": "Onderdelen van een gemaximeerde investering (zoals 241228) opsplitsen naar een andere code mag niet."},
            {"title": "Check MIA Alternatieven", "body": "Bij waterstofschepen (MIA 3321) of complete emissieloze koelopleggers biedt MIA\\Vamil vaak een bredere grondslag."},
            {"title": "Bewijslast Vlootdossiers", "body": "Bewaar kentekens/ENI, carrosserietekeningen (radius!), compressorschema en datasheets binnen de 3-mnd termijn."}
        ]
    },
    {
        "id": 21,
        "code": "Module 21",
        "scheme": "EIA",
        "track": "Cat. C–F · Transport, Opslag & Transitie",
        "level": "Basis",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Cat. D Duurzame Energie: Zon-PV (kleinverbruik vs. grootverbruik), PVT & Zonnecollectoren",
        "durationSec": 420,
        "durationLabel": "7:00",
        "estManualReadMin": 55,
        "teams": ["Vastgoed", "Agrarisch", "Industrie", "Wonen"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026 (versie 05-03-2026); RVO.nl/milieu-en-energielijst-2026/251102 en /250101; Milieulijst 1250",
        "legalBasis": "Art. 3.42 Wet IB 2001; Uitvoeringsregeling EIA 2001 (Stcrt. 2025, 43281), Cat. D; Omgevingswet afd. 5.1",
        "context": {
            "policyWhy": (
                "Door de afbouw en beëindiging van de salderingsregeling en oplopende terugleverkosten verandert de businesscase van zakelijke zonne-energie ingrijpend. "
                "Om kleinere en middelgrote MKB-daken wél rendabel te houden, heeft RVO in 2026 het maximum piekvermogen van code 251102 (Zonnepanelen) verhoogd tot "
                "100 kWp (minimaal 15 kWp). Tegelijk moeten adviseurs feilloos navigeren tussen kleinverbruik (≤ 3×80A) en grootverbruik (> 3×80A, SDE++-keuze), "
                "de strenge 'samenstel van voorzieningen'-regel, PVT-systemen en zonnecollectoren (250101)."
            ),
            "clientSignals": [
                "\"We plaatsen 230 zonnepanelen van 430 Wp (98,9 kWp) op ons MKB-bedrijfspand met een 3×80A aansluiting\" → Topfit voor code 251102! Kleinverbruik krijgt geen SDE++, maar zit onder de 2026-bovengrens van 100 kWp.",
                "\"We hebben al 40 kWp op ons dak en breiden nu uit met 75 kWp op dezelfde netaansluiting\" → Pas op: samenstel = 115 kWp (> 100 kWp)! De uitbreiding valt daardoor buiten code 251102.",
                "\"We hebben een grootverbruikersaansluiting (> 3×80A) en willen 90 kWp plaatsen: EIA of SDE++?\" → Reken door! Bij 90 kWp is EIA 251102 (direct 10,3% netto + 0% SDE-prijsrisico) vaak aantrekkelijker dan SDE++.",
                "\"We zetten zonnepanelen op een bedrijfsperceel in het weiland (grondgebonden PV)\" → Check vóór melden: een vereiste omgevingsvergunning (Omgevingswet afd. 5.1) moet al verleend zijn op het moment van aanmelding!",
                "\"We installeren 140 m² afgedekte zonnecollectoren met een buffervat om proceswater voor te verwarmen\" → Toets code 250101 (< 200 m² apertuuroppervlakte, buffervat ≤ 150 m³) en sluit ISDE uit!",
                "\"We overwegen PVT-panelen (stroom + warmte) gekoppeld aan onze warmtepomp\" → Splits/beoordeel zorgvuldig: check 250101/warmtepompcode, let op samenloopverbod met ISDE en de 15–100 kWp samenstelgrens voor PV."
            ],
            "practiceCases": [
                {
                    "label": "Praktijkcasus A · Kleinverbruik onder 100 kWp",
                    "title": "MKB-sportcentrum met 98,9 kWp zon-PV op 3×80A kleinverbruiksaansluiting",
                    "sector": "Sport, Leisure & Vastgoed (Vpb-tarief 25,8%)",
                    "investment": "€95.000 voor 230 panelen (98,9 kWp) incl. omvormers en montage (code 251102)",
                    "calculation": "40% EIA-aftrek = €38.000 extra winstaftrek × 25,8% Vpb (bovenop KIA indien totaal < KIA-plafond)",
                    "outcome": "€9.804 netto fiscaal voordeel; bij 240 panelen (103,2 kWp) was het hele systeem afgewezen wegens overschrijding van 100 kWp!"
                },
                {
                    "label": "Praktijkcasus B · Grootverbruik samenstelval > 100 kWp",
                    "title": "Uitbreiding 80 kWp PV naast reeds aanwezige 50 kWp op één grootverbruikersaansluiting",
                    "sector": "Logistiek & Koelopslag (Vpb-tarief 25,8%)",
                    "investment": "€78.000 uitbreiding (samenstel op netaansluiting = 50 + 80 = 130 kWp); paneelcomponenten bij circulaire variant €48.000",
                    "calculation": "EIA 251102 = €0 (samenstel 130 kWp > 100 kWp). Alternatief: SDE++ aanvragen óf circulaire panelen onder MIA\\Vamil 1250 (75% Vamil op alleen €48.000 panelen)",
                    "outcome": "Door de samenstelcheck vooraf te doen voorkomt de adviseur een kansloze 251102-claim en schakelt tijdig naar SDE++ of MIA\\Vamil 1250."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Topvalkuil #1",
                    "title": "Het 'samenstel van voorzieningen' over het hoofd zien bij uitbreidingen",
                    "risk": "Code 251102 telt álle PV-panelen op die op dezelfde openbare netaansluiting zijn aangesloten — inclusief oudere bestaande installaties! Komt het totaal boven 100 kWp, dan wordt de aanvraag afgewezen.",
                    "recovery": "Check altijd het huidige opgestelde kWp-vermogen per EAN-code/netaansluiting voordat je een PV-uitbreiding onder 251102 adviseert (of houd het totaal op ≤ 100 kWp)."
                },
                {
                    "rank": "Topvalkuil #2",
                    "title": "EIA 251102 combineren met SDE++ of omgevingsvergunning vergeten bij veld-PV",
                    "risk": "SDE++-gebruik sluit EIA 251102 volledig uit (zelfs als de SDE nog op €0 staat bij hoge stroomprijzen). En bij grondgebonden PV zonder verleende omgevingsvergunning op melddatum wijst RVO af.",
                    "recovery": "Maak bij grootverbruik vóór melding een harde keuze tussen EIA en SDE++, en dien bij vergunningplichtige grond-PV pas in zodra de vergunning definitief verleend is."
                },
                {
                    "rank": "Topvalkuil #3",
                    "title": "EIA 250101 (zonnecollectoren) stapelen met ISDE of vergeten dat woningdeel niet telt",
                    "risk": "Op hetzelfde bedrijfsmiddel is samenloop tussen EIA en ISDE verboden. En bij PV of zonnecollectoren op een (bedrijfs)woning zijn installaties die onderdeel van de privéwoning vormen uitgesloten.",
                    "recovery": "Gebruik bij woningen alleen EIA als de installatie een afzonderlijk bedrijfsmiddel is buiten de woning (of verhuurd/zakelijk geëxploiteerd), en kies vooraf tussen ISDE en EIA."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Aansluiting & EAN-samenstel checken", "detail": "Controleer kleinverbruik (≤3×80A) vs. grootverbruik (>3×80A) en tel bestaand + nieuw PV-vermogen per netaansluiting op (eis 251102: 15–100 kWp)."},
                {"step": "2. Vergelijking EIA vs. SDE++ / MIA 1250 / ISDE", "detail": "Reken tussen 15–100 kWp (grootverbruik) EIA vs. SDE++ door; check >100 kWp SDE++ of circulaire panelen onder MIA\\Vamil 1250; check bij zonthermie 250101 vs. ISDE."},
                {"step": "3. Vergunning & PVT-ontwerp toetsen", "detail": "Verifieer bij grondgebonden PV de reeds verleende omgevingsvergunning en splits bij PVT het thermische bron-/warmtepompdeel en het PV-deel zuiver."},
                {"step": "4. Slim combineren met batterij 251118", "detail": "Reken na afschaffing salderen direct door of het aftoppen op 99 kWp + batterij (251118) meer rendement geeft dan 120 kWp zonder EIA."}
            ],
            "nlBestPractice": (
                "Nu de maximale grens van code 251102 in 2026 is verhoogd naar 100 kWp en de salderingsregeling eindigt, zien we een slimme "
                "ontwerpstrategie ontstaan bij MKB-daken rond 100–115 kWp: door bewust te ontwerpen op 98–99 kWp met een gekoppelde batterij (code 251118) "
                "pakt de ondernemer op zowel de panelen als de batterij 40% EIA en maximaliseert hij direct eigen verbruik."
            ),
            "stackingLinks": [
                {"label": "Energieopslag achter duurzame opwekking (251118 vs. SCE)", "relation": "Combineren", "targetModuleId": 22},
                {"label": "ISDE zakelijk: zonneboilers & kleinzakelijke opwekking", "relation": "Alternatief", "targetModuleId": 117},
                {"label": "MIA\\Vamil circulaire zonnepanelen (code 1250)", "relation": "Alternatief", "targetModuleId": 31}
            ]
        },
        "scenes": [
            {
                "title": "1. Zon-PV in 2026: De Nieuwe 15–100 kWp Bandbreedte",
                "durationSec": 70,
                "citation": "RVO.nl/milieu-en-energielijst-2026/251102; Wijzigingen EIA 2026",
                "spokenText": (
                    "Welkom bij Categorie D, Duurzame Energie. Bij zonnepanelen onder code tweehonderdeenenvijftig-elf-nul-twee is in tweeduizendzesentwintig "
                    "iets heel belangrijks veranderd: het maximale gezamenlijke piekvermogen is verhoogd naar honderd kilowattpiek, met een ondergrens van "
                    "vijftien kilowattpiek. De overheid deed dat heel bewust omdat de salderingsregeling eindigt en terugleverkosten de terugverdientijd van "
                    "MKB-zonnedaken onder druk zetten. Let op: in code tweehonderdeenenvijftig-elf-nul-twee vallen zowel de panelen, omvormers, actief zonvolgsysteem "
                    "als de aanpassing van de netaansluiting mee binnen die tien komma drie procent netto EIA."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Zon-PV Code 251102 [W] · De 2026-Grenzen",
                    "subheading": "Bovengrens in 2026 opgetrokken naar 100 kWp voor MKB-rendement",
                    "items": [
                        {"label": "Minimaal piekvermogen", "value": "15 kWp", "note": "Onder 15 kWp geen EIA (check voorheen ISDE/KIA).", "tone": "warning"},
                        {"label": "Maximaal piekvermogen", "value": "100 kWp", "note": "Geldt voor *samenstel* op dezelfde openbare netaansluiting!", "tone": "primary"},
                        {"label": "Onderdelen mee", "value": "Panelen + omvormer + net", "note": "Inclusief aansluiting op elektriciteitsnet en evt. actief volgsysteem.", "tone": "success"},
                        {"label": "SDE++ samenloop", "value": "Uitgesloten", "note": "Gebruik van SDE++ op de installatie blokkeert EIA 251102.", "tone": "error"}
                    ],
                    "callout": "99 kWp op het dak + batterij (251118) is in 2026 vaak winstgevender dan 115 kWp zonder EIA!"
                }
            },
            {
                "title": "2. Kleinverbruik (≤3×80A) vs. Grootverbruik (>3×80A)",
                "durationSec": 75,
                "citation": "Energielijst 2026, code 251102 & 251117; Stimular / RVO SDE++",
                "spokenText": (
                    "Als adviseur moet je direct naar de hoofdaansluiting kijken. Op een kleinverbruikersaansluiting tot en met drie maal tachtig ampère "
                    "komt een ondernemer namelijk helemaal niet in aanmerking voor SDE plus plus — dus daar is EIA tweehonderdeenenvijftig-elf-nul-twee "
                    "tussen vijftien en honderd kilowattpiek dé hoofdprijs. Op een grootverbruikersaansluiting boven drie maal tachtig ampère ontstaat een "
                    "keuzemoment: onder de honderd kilowattpiek is EIA vaak directer en zekerder, omdat je bij hoge stroomprijzen onder SDE plus plus soms "
                    "nul euro uitgekeerd krijgt! Boven honderd kilowattpiek vervalt code twee-vijf-één-één-nul-twee, en kijk je naar SDE plus plus óf "
                    "circulaire zonnepanelen zonder cadmium en fluor onder MIA code twaalfvijftig."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Kleinverbruik vs. Grootverbruik: Strategische Keuzekaart",
                    "subheading": "Kies het juiste instrument op basis van aansluiting en kWp-samenstel",
                    "items": [
                        {"label": "Kleinverbruik (≤3×80A) · 15–100 kWp", "value": "EIA 251102 (40%)", "note": "SDE++ niet mogelijk; EIA biedt direct ~10,3% netto belastingvoordeel + KIA.", "tone": "success"},
                        {"label": "Grootverbruik (>3×80A) · 15–100 kWp", "value": "Kies EIA óf SDE++", "note": "EIA geeft directe zekerheid zonder 15-jarige SDE-beschikking of stroomprijs-afslag.", "tone": "primary"},
                        {"label": "Grootverbruik > 100 kWp", "value": "SDE++ óf MIA 1250", "note": "251102 vervalt boven 100 kWp; MIA 1250 dekt circulaire panelen (alleen paneelkosten).", "tone": "warning"},
                        {"label": "Code 251117 · Uitzondering", "value": "SDE 2016–2020 netkosten", "note": "Specifieke historische code voor netaansluiting met oude SDE > €0 beschikking.", "tone": "neutral"}
                    ],
                    "callout": "Let op bij MIA 1250: anders dan bij EIA 251102 tellen omvormers en montagekosten bij MIA 1250 NIET mee!"
                }
            },
            {
                "title": "3. Het Samenstel van Voorzieningen & Grondgebonden PV",
                "durationSec": 70,
                "citation": "RVO.nl/milieu-en-energielijst-2026/251102; Omgevingswet afd. 5.1",
                "spokenText": (
                    "Pas op voor twee veelvoorkomende struikelblokken in code tweehonderdeenenvijftig-elf-nul-twee. Ten eerste het begrip 'samenstel van "
                    "voorzieningen': dat omvat álle aanwezige zonnepanelen die via dezelfde elektriciteitsaansluiting op het openbare net zijn aangesloten. "
                    "Staat er op het dak al vijftig kilowattpiek en leg je zestig kilowattpiek bij, dan telt RVO dat op tot honderdtien kilowattpiek — en valt "
                    "je uitbreiding af! Ten tweede de vergunningseis: als voor grondgebonden zonnepanelen een omgevingsvergunning op grond van afdeling vijf punt één "
                    "van de Omgevingswet vereist is, dan moet die vergunning op het moment van aanmelden al verleend zijn."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "De 2 Grootste Struikelblokken onder Code 251102",
                    "subheading": "Samenstel op dezelfde EAN-aansluiting en omgevingsvergunning",
                    "items": [
                        {"label": "Valkuil 1 · Samenstel > 100 kWp", "value": "Oud + nieuw samen op EAN", "note": "50 kWp bestaand + 60 kWp nieuw op één aansluiting = 110 kWp → 0% EIA!", "tone": "error"},
                        {"label": "Valkuil 2 · Grondgebonden PV", "value": "Omgevingsvergunning vereist", "note": "Vergunning (Omgevingswet afd. 5.1) moet *al verleend zijn* bij de melding!", "tone": "error"},
                        {"label": "Valkuil 3 · Woning als privébezit", "value": "Geen afzonderlijk middel", "note": "PV op een woning kwalificeert alleen als zakelijk afzonderlijk bedrijfsmiddel.", "tone": "warning"}
                    ],
                    "callout": "Controleer altijd de volledige EAN-historie voordat je bij een vervolgfase opnieuw EIA 251102 meldt."
                }
            },
            {
                "title": "4. Zonnecollectoren (250101) & PVT-Systemen",
                "durationSec": 70,
                "citation": "RVO.nl/milieu-en-energielijst-2026/250101; Brochure EIA 2026",
                "spokenText": (
                    "Naast zonnestroom staat zonthermie op de lijst onder code tweehonderdvijftig-nul-één-nul-één: zonnecollectorsystemen voor het verwarmen "
                    "van water of lucht. Daar gelden twee routes: onder onderdeel A afgedekte zonnecollectoren met een totale apertuuroppervlakte van "
                    "minder dan tweehonderd vierkante meter — opnieuw gemeten over het samenstel! — en onder onderdeel B onafgedekte zonnecollectoren van "
                    "ten minste honderd vierkante meter. Restwarmteopslagvat en warmtewisselaar mogen mee. En wat bij PVT-panelen die zowel zonnestroom als "
                    "warmte voor een warmtepomp opwekken? Daar moet je de collectorgrenzen, warmtepomp-code-eisen en de vijftien-tot-honderd-kWp-PV-grens scherp naast elkaar leggen."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Zonnecollectoren (250101 [W]) & PVT-Combinaties",
                    "subheading": "Thermische opwekking voor proces, tapwater, lucht of warmtepompbron",
                    "items": [
                        {"label": "250101 a · Afgedekte collector", "value": "< 200 m² apertuur", "note": "Samenstel van nieuwe voorzieningen; incl. vat (max 150 m³) & wisselaar.", "tone": "success"},
                        {"label": "250101 b · Onafgedekte collector", "value": "≥ 100 m² apertuur", "note": "Voor bijv. zwembaden, agrarische droging of laagwaardige warmteopslag.", "tone": "primary"},
                        {"label": "PVT-panelen (PV + Thermisch)", "value": "Dubbel toetsen", "note": "Let op 15–100 kWp PV-grens, warmtepomp-maximum en koudemiddel (halogeenvrij!).", "tone": "warning"},
                        {"label": "Geen stapeling met ISDE", "value": "Kies EIA óf ISDE", "note": "Voor zakelijke zonneboilers mag ISDE en EIA niet op dezelfde installatie.", "tone": "error"}
                    ],
                    "callout": "Check bij zonnecollectoren altijd de definitieve apertuuroppervlakte uit het Solar Keymark-certificaat."
                }
            },
            {
                "title": "5. Rekencase: Bewust Dimensioneren op 98,9 kWp",
                "durationSec": 65,
                "citation": "Brochure EIA 2026; Belastingdienst Vpb 25,8%",
                "spokenText": (
                    "Kijk naar dit praktijkvoorbeeld voor een sport- en wellnesscentrum op een kleinverbruikersaansluiting. Het volledige dak biedt plaats "
                    "voor tweehonderdveertig panelen, oftewel honderddrie komma twee kilowattpiek. Maar op drieëntachtig vierkante meter minder leg je "
                    "tweehonderddertig panelen neer: achtennegentig komma negen kilowattpiek voor vijfennegentigduizend euro. Blijf je net onder honderd "
                    "kilowattpiek, dan levert code tweehonderdeenenvijftig-elf-nul-twee achtendertigduizend euro extra winstaftrek op, goed voor negenduizend "
                    "achthonderdvier euro netto belastingvoordeel — plus ruimte voor KIA! Met tien panelen extra had de klant dat hele voordeel verspeeld."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Design-to-Subsidy: 98,9 kWp vs. 103,2 kWp",
                    "subheading": "Waarom 10 panelen minder bijna €10.000 extra rendement oplevert",
                    "items": [
                        {"label": "Variant A · 240 panelen (103,2 kWp)", "value": "€0 EIA (boven 100 kWp)", "note": "Geen 251102 en geen SDE++ op 3×80A kleinverbruik.", "tone": "error"},
                        {"label": "Variant B · 230 panelen (98,9 kWp)", "value": "€95.000 onder 251102", "note": "Net onder 100 kWp-plafond → volledige investering subsidiabel.", "tone": "primary"},
                        {"label": "40% EIA-aftrek → Vpb 25,8%", "value": "€9.804 netto voordeel", "note": "€38.000 extra winstaftrek + lagere afschrijvingslast.", "tone": "success"},
                        {"label": "Combinatie-optie 251118", "value": "+ Bedrijfsbatterij", "note": "Op dezelfde aansluiting koppelen voor eigen verbruik en nogmaals 40% EIA.", "tone": "success"}
                    ],
                    "callout": "Adviseer installateurs en klanten altijd vóór de definitieve offerte een kWp-grens-check te doen."
                }
            },
            {
                "title": "6. Adviesworkflow Categorie D & Samenloop",
                "durationSec": 70,
                "citation": "Brochure EIA 2026, §1.3 & Cat. D",
                "spokenText": (
                    "Vat je adviesgesprek voor Categorie D altijd samen in vier vaste checks. Check één: meet het totale opgestelde piekvermogen op diezelfde "
                    "netaansluiting tussen de vijftien en honderd kilowattpiek? Check twee: wordt er voor de opwekinstallatie SDE plus plus, SCE of ISDE aangevraagd — "
                    "want die sluiten EIA onmiddellijk uit! Check drie: zijn eventueel vereiste omgevingsvergunningen al verleend voordat je op 'Verzenden' drukt? "
                    "En check vier: combineer het zonneproject direct met een eigenverbruiks-batterij onder code twee-vijf-één-één-achtien, waar we in de "
                    "volgende module diep op ingaan."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappenplan Zon-PV, PVT & Zonnecollectoren",
                    "subheading": "Van EAN-aansluitcheck naar maximale fiscale opbrengst",
                    "items": [
                        {"label": "1. EAN & Samenstelcheck", "value": "15–100 kWp / <200 m²", "note": "Tel alle bestaande + nieuwe panelen/collectoren op dezelfde netaansluiting.", "tone": "primary"},
                        {"label": "2. Uitsluitingskeuze", "value": "EIA vs. SDE++ / SCE / ISDE", "note": "Nooit dubbele opweksteun op dezelfde installatie; leg keuze schriftelijk vast.", "tone": "warning"},
                        {"label": "3. Vergunning & Certificaat", "value": "Omgevingswet / Solar Keymark", "note": "Controleer verleende vergunning (veld-PV) en m²-apertuuroppervlakte.", "tone": "success"},
                        {"label": "4. Opslag-koppeling", "value": "Doorrekenen met 251118", "note": "Benut eigen stroom na einde salderen via batterij onder 251118.", "tone": "primary"}
                    ],
                    "callout": "Een vroege ontwerpcheck bij 95–105 kWp levert klanten letterlijk duizenden euro's netto winst op."
                }
            }
        ],
        "quiz": [
            {
                "question": "Wat is in 2026 de minimale en maximale grens voor het gezamenlijke piekvermogen van zonnepanelen onder EIA-code 251102?",
                "options": [
                    "Minimaal 5 kW en maximaal 55 kW",
                    "Minimaal 15 kW en maximaal 100 kW",
                    "Minimaal 50 kW zonder maximum"
                ],
                "correct": 1,
                "explanation": "Voor 2026 geldt onder code 251102 een gezamenlijk piekvermogen van ten minste 15 kW en maximaal 100 kW.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/251102"
            },
            {
                "question": "Een bedrijf heeft reeds 45 kWp aan zonnepanelen op zijn grootverbruikersaansluiting en bestelt in 2026 nog eens 70 kWp bij op dezelfde aansluiting. Kan de uitbreiding van 70 kWp onder code 251102 worden gemeld?",
                "options": [
                    "Ja, want de nieuwe investering zelf (70 kWp) blijft onder 100 kWp",
                    "Nee, want voor het samenstel van voorzieningen op dezelfde aansluiting wordt 45 + 70 = 115 kWp bereikt, wat boven 100 kWp ligt",
                    "Ja, maar alleen met 20% EIA-aftrek"
                ],
                "correct": 1,
                "explanation": "Voor de 100 kW-grens van code 251102 telt het samenstel van alle PV-installaties die onderling via dezelfde elektriciteitsaansluiting met het net verbonden zijn.",
                "citation": "Energielijst 2026, code 251102"
            },
            {
                "question": "Een agrariër plaatst grondgebonden zonnepanelen (80 kWp) in een weiland naast de loods en moet hiervoor een omgevingsvergunning hebben. Wanneer moet die vergunning verleend zijn voor code 251102?",
                "options": [
                    "Vóór het indienen van de belastingaangifte Vpb",
                    "Ten tijde van de EIA-aanmelding bij RVO",
                    "Binnen 3 jaar na installatie"
                ],
                "correct": 1,
                "explanation": "Code 251102 vereist dat als een omgevingsvergunning (afdeling 5.1 Omgevingswet) nodig is voor grondgebonden zonnepanelen, deze al verleend is op het moment van de aanmelding.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/251102"
            },
            {
                "question": "Waarom is EIA-code 251102 vaak interessanter dan SDE++ voor een bedrijfspand met grootverbruikersaansluiting dat 85 kWp zonnepanelen plaatst?",
                "options": [
                    "Omdat je op grootverbruik zowel EIA als SDE++ mag stapelen",
                    "Omdat EIA direct zeker fiscaal voordeel (~10,3% netto) geeft zonder 15-jarige SDE-verplichting en zonder risico op nul-uitkering bij hoge stroomprijzen",
                    "Omdat SDE++ alleen geldt voor particuliere woningen"
                ],
                "correct": 1,
                "explanation": "EIA en SDE++ mogen niet gecombineerd worden; bij <100 kWp levert EIA direct zekerheid op, terwijl SDE++ bij hoge elektriciteitsprijzen soms nauwelijks uitkeert.",
                "citation": "Brochure EIA 2026; Stichting Stimular PV"
            },
            {
                "question": "Welke grens geldt voor afgedekte zonnecollectoren onder EIA-code 250101 onderdeel a?",
                "options": [
                    "Een totale apertuuroppervlakte van minder dan 200 m² (gemeten als samenstel van nieuwe voorzieningen)",
                    "Een totale apertuuroppervlakte van minimaal 500 m²",
                    "Alleen voor collectoren op particuliere daken"
                ],
                "correct": 0,
                "explanation": "Code 250101 onder a. geldt voor afgedekte zonnecollectoren met een totale apertuuroppervlakte van minder dan 200 m² (waarbij onafgedekte collectoren onder b. minimaal 100 m² moeten zijn).",
                "citation": "RVO.nl/milieu-en-energielijst-2026/250101"
            },
            {
                "question": "Wat is een belangrijk verschil tussen EIA-code 251102 en MIA\\Vamil-code 1250 voor zonnepanelen?",
                "options": [
                    "Onder MIA 1250 tellen omvormers, optimizers en montagerails ook mee",
                    "Onder MIA 1250 (circulaire cadmium-/fluorvrije panelen ≥15 kWp zonder 100 kWp-plafond) telt uitsluitend de aanschaf van de zonnepanelen zelf, niet omvormers en montage",
                    "MIA 1250 mag wel gecombineerd worden met EIA 251102 op dezelfde panelen"
                ],
                "correct": 1,
                "explanation": "Bij MIA\\Vamil 1250 komen alleen de circulaire zonnepanelen zelf in aanmerking; omvormers, optimizers en bevestigingsmaterialen zijn uitgesloten. Onder EIA 251102 tellen omvormer en aansluiting wél mee.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/1250 en /251102"
            }
        ],
        "onePager": [
            {"title": "Code 251102 [W] (Zon-PV)", "body": "In 2026 verruimd naar 15 kWp t/m 100 kWp (incl. omvormer, netaansluiting & actief volgsysteem)."},
            {"title": "Samenstel op Dezelfde EAN", "body": "Bestaande + nieuwe PV op één openbare aansluiting worden opgeteld voor het 100 kWp-maximum!"},
            {"title": "Klein- vs. Grootverbruik", "body": "≤ 3×80A: geen SDE++, dus EIA is hoofdroute. > 3×80A ≤ 100 kWp: reken EIA vs. SDE++ scherp door."},
            {"title": "SDE++-Uitsluiting", "body": "Gebruik van SDE++ op een PV-installatie blokkeert EIA 251102 volledig (uitzondering alleen oude SDE-netkosten 251117)."},
            {"title": "Veld-PV Vergunningseis", "body": "Vereiste omgevingsvergunning (Omgevingswet afd. 5.1) moet op moment van EIA-melding al verleend zijn."},
            {"title": "Code 250101 [W] (Zonthermie)", "body": "Afgedekt < 200 m² apertuur (a) of onafgedekt ≥ 100 m² (b), max 150 m³ vat; geen samenloop met ISDE."},
            {"title": "Alternatief MIA 1250", "body": "Voor daken > 100 kWp (zonder SDE++): cadmium-/fluorvrije retourpanelen via MIA 1250 (alleen paneelkosten!)."},
            {"title": "Slim Ontwerp 99 kWp + Accu", "body": "Aftoppen net onder 100 kWp in combinatie met batterij 251118 maximaliseert zowel EIA als eigen verbruik."}
        ]
    }
])

MODULES.extend([
    {
        "id": 22,
        "code": "Module 22",
        "scheme": "EIA",
        "track": "Cat. C–F · Transport, Opslag & Transitie",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Energieopslag bij Duurzame Opwekking (Code 251118, Cat. D) vs. SCE-uitsluiting",
        "durationSec": 450,
        "durationLabel": "7:30",
        "estManualReadMin": 60,
        "teams": ["Industrie", "Vastgoed", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026 (versie 05-03-2026), §1.3 SCE-uitsluiting & code 251118 [W]; RVO.nl/milieu-en-energielijst-2026/251118",
        "legalBasis": "Art. 3.42 Wet IB 2001; Uitvoeringsregeling EIA 2001 (Stcrt. 2025, 43281), Cat. D; Regeling SCE",
        "context": {
            "policyWhy": (
                "Nu de salderingsregeling afloopt en terugleverkosten op zonnige middagen oplopen, investeren ondernemers massaal in stationaire accu's naast hun zonnedak. "
                "Code 251118 in Categorie D is daar specifiek voor bedoeld: opslag van zelf duurzaam opgewekte elektriciteit achter dezelfde netaansluiting. "
                "Tegelijk moet de adviseur waken voor drie valkuilen: een losse batterij komt vrijwel nooit voor MIA\\Vamil in aanmerking, een accu zonder koppeling aan >15 kWp duurzame opwek "
                "valt uit 251118, én gebruik van EIA voor een opwekinstallatie sluit de Subsidieregeling Coöperatieve Energieopwekking (SCE) onmiddellijk uit."
            ),
            "clientSignals": [
                "\"We hebben 75 kWp zonnepanelen op ons bedrijfsdak en willen er een 100 kW / 215 kWh LFP-batterij naast zetten\" → Check direct code 251118: ≥5 kW, ≥15 kWh, >15 kWp duurzame opwek op dezelfde netaansluiting!",
                "\"We willen een losse bedrijfsbatterij kopen, maar hebben (nog) geen zonnepanelen of marktkoppeling\" → Alarm! 251118 valt af (>15 kWp ontbreekt), 260101 valt af (geen deelmarkt), en een losse batterij krijgt meestal geen MIA.",
                "\"Onze energiecoöperatie legt zonnepanelen met SCE-subsidie op een huurdak en wil ook EIA aanvragen\" → Stop! EIA gebruiken voor een duurzame stroomopwekinstallatie vernietigt het recht op SCE-subsidie.",
                "\"Kunnen we een gebruikte tweedehands containerbatterij of een goedkope lood-zuuraccu melden onder 251118?\" → Dubbel fout: tweedehands is uitgesloten van EIA en vloeibaar lood-zuur plus voertuigaccu's zijn in 251118 verboden.",
                "\"De batterij komt op het perceel naast het pand achter een andere EAN-meter dan de zonnepanelen\" → Afwijzingsgevaar: opwek en batterij moeten op *dezelfde* netaansluiting zijn aangesloten.",
                "\"Een klant in de bouw wil een verplaatsbare accu van 20 kVA voor bouwplaatswerk in plaats van een dieselaggregaat\" → Check MIA code A 4316 (2–30 kVA verplaatsbaar) versus EIA code 270406 (≥30 kW mobiel)."
            ],
            "practiceCases": [
                {
                    "label": "Praktijkcasus A · Opslag achter eigen PV (251118)",
                    "title": "LFP-bedrijfsbatterij gekoppeld aan 80 kWp zonnedak op agrarisch koelhuis",
                    "sector": "Agrarische koelopslag (Vpb-tarief 25,8%)",
                    "investment": "€115.000 voor 100 kW / 215 kWh stationaire LFP-batterij incl. omvormer & PGS 37-1 behuizing (code 251118)",
                    "calculation": "40% EIA-aftrek = €46.000 extra winstaftrek × 25,8% Vpb (gekoppelde PV > 15 kWp op zelfde aansluiting)",
                    "outcome": "€11.868 netto fiscaal voordeel plus vermeden terugleverkosten en hogere zelfconsumptie."
                },
                {
                    "label": "Praktijkcasus B · Coöperatie & SCE-uitsluiting",
                    "title": "Daksamenwerking tussen energiecoöperatie (SCE) en Vpb-plichtige ondernemer",
                    "sector": "Collectieve opwek & MKB-vastgoed (Vpb-tarief 25,8%)",
                    "investment": "€105.000 voor 95 kWp zon-PV + €90.000 voor 180 kWh accu op een gezamenlijke aansluiting",
                    "calculation": "Scenario SCE: 15-jaar exploitatiesubsidie vervalt als EIA op de opwekinstallatie wordt toegepast! Scenario B.V. zonder SCE: EIA op PV (251102) + batterij (251118) = 40% × €195k × 25,8% = €20.124 netto",
                    "outcome": "Door vooraf te kiezen tussen SCE (coöperatie) of EIA (Vpb-ondernemer) voorkomt de adviseur dat een SCE-beschikking wordt ingetrokken."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Topvalkuil #1",
                    "title": "EIA voor opwek combineren met SCE-subsidie of SDE++",
                    "risk": "De Brochure EIA 2026 stelt keihard: maakt u gebruik van EIA voor een duurzame elektriciteitsopwekinstallatie, dan heeft u géén recht op SCE-subsidie (en idem voor SDE++).",
                    "recovery": "Controleer bij elk coöperatief of collectief dakproject vóór enige bestelling of SCE/SDE++ is aangevraagd en reken eerst uit welk spoor meer netto contante waarde biedt."
                },
                {
                    "rank": "Topvalkuil #2",
                    "title": "Batterij en duurzame opwekinstallatie op verschillende EAN-aansluitingen",
                    "risk": "Code 251118 vereist dat de accu én de duurzame opwekinstallatie (> 15 kWp) via *dezelfde aansluiting* op het openbare net zijn aangesloten.",
                    "recovery": "Zorg in de installatietekening (en op het eendraadschema) dat batterij en PV/wind achter dezelfde hoofdaansluiting (EAN) zitten, of schakel naar 260101 (deelmarktkoppeling)."
                },
                {
                    "rank": "Topvalkuil #3",
                    "title": "Veronderstellen dat een afgewezen batterij wel onder MIA\\Vamil past",
                    "risk": "Een losse stationaire bedrijfsbatterij komt doorgaans níet voor MIA in aanmerking; alleen verplaatsbare bouw-/eventaccu's (2–30 kVA onder A 4316) staan daarop.",
                    "recovery": "Borg vóór aankoop dat de batterij óf onder 251118 (eigen opwek >15 kWp) óf onder 260101 (verplichte deelmarktkoppeling) voldoet."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Achterliggende opwek & EAN checken", "detail": "Verifieer dat de duurzame opwekinstallatie (> 15 kWp PV, wind of water) op dezelfde openbare netaansluiting zit als de batterij."},
                {"step": "2. Technische minimumnormen 251118 toetsen", "detail": "Check ≥ 5 kW vermogen, ≥ 15 kWh capaciteit, stationaire plaatsing en uitsluiting van vloeibaar lood-zuur en voertuigaccu's."},
                {"step": "3. SCE- & SDE++-samenloop uitsluiten", "detail": "Check of op de opwekinstallatie SCE of SDE++ rust of wordt aangevraagd; leg een eventuele coöperatieve structuur fiscaal scherp tegen het licht."},
                {"step": "4. Afweging 251118 (Cat. D) vs. 260101 (Cat. E)", "detail": "Wordt de accu naast eigen opwek óók actief op de onbalansmarkt ingezet? Kies de best passende en best bewijsbare code vóór melding."}
            ],
            "nlBestPractice": (
                "Vergeet bij stationaire LFP-batterijen boven 20 kWh nooit de praktische en verzekeringstechnische PGS 37-1 veiligheidsvereisten "
                "(opstelling, brandwerende scheiding of buitenkast) mee te nemen in de opdrachtbevestiging. Noodzakelijke veiligheids- en aansluitkosten "
                "om de batterij conform code 251118 in gebruik te nemen tellen mee in de EIA-grondslag, maar losse algemene gebouwverbouwingen niet."
            ),
            "stackingLinks": [
                {"label": "Cat. D Zon-PV (15–100 kWp) & Zonnecollectoren", "relation": "Combineren", "targetModuleId": 21},
                {"label": "Cat. E Bedrijfsbatterijen voor netbalancering (260101)", "relation": "Alternatief", "targetModuleId": 23},
                {"label": "MIA\\Vamil: wanneer wél mobiele accu A 4316 vs. losse batterij", "relation": "Alternatief", "targetModuleId": 31}
            ]
        },
        "scenes": [
            {
                "title": "1. Code 251118 in Categorie D: Opslag van Groene Stroom",
                "durationSec": 75,
                "citation": "RVO.nl/milieu-en-energielijst-2026/251118; Energielijst 2026 Cat. D",
                "spokenText": (
                    "Welkom bij module tweeëntwintig over energieopslag bij duurzame opwekking. Onder code tweehonderdeenenvijftig-elf-achtien in Categorie D "
                    "kunnen ondernemers een stationaire accu of batterij melden die duurzaam opgewekte elektriciteit opslaat. Daar gelden in tweeduizendzesentwintig "
                    "vier heldere technische eisen voor. De batterij heeft een vermogen van minimaal vijf kilowatt en een capaciteit van minimaal vijftien kilowattuur. "
                    "Hij moet elektrisch aangesloten zijn op een duurzame opwekinstallatie van meer dan vijftien kilowattpiek — zoals zonnepanelen — op exact "
                    "dezelfde netaansluiting. En zowel accu's met vloeibaar lood-zuur als voertuigaccu's zijn uitgesloten."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Eisenpakket Code 251118 [W] (Cat. D Opslag)",
                    "subheading": "Stationaire opslag achter duurzame opwekking op dezelfde aansluiting",
                    "items": [
                        {"label": "Minimaal vermogen", "value": "5 kW", "note": "Stationaire batterij (omvormer + beveiliging inbegrepen).", "tone": "primary"},
                        {"label": "Minimale capaciteit", "value": "15 kWh", "note": "Geen vloeibaar lood-zuur en geen voertuigaccu (LFP is standaard).", "tone": "primary"},
                        {"label": "Gekoppelde opwek", "value": "> 15 kWp", "note": "Zon-PV, wind of waterkracht op *dezelfde* netaansluiting.", "tone": "success"},
                        {"label": "Losse batterij & MIA", "value": "Meestal geen MIA", "note": "Zonder 251118 of 260101 is er voor vaste bedrijfsaccu's geen MIA-vangnet.", "tone": "error"}
                    ],
                    "callout": "251118 vereist géén softwarekoppeling aan een externe energiedeelmarkt — dat onderscheidt hem van 260101!"
                }
            },
            {
                "title": "2. 251118 vs. 260101 en Waarom een Losse Batterij Geen MIA Krijgt",
                "durationSec": 75,
                "citation": "Energielijst 2026 codes 251118 & 260101; Milieulijst 2026 A 4316",
                "spokenText": (
                    "Een klassieke denkfout bij adviseurs is: 'Als mijn klant de EIA-vereisten van code tweehonderdeenenvijftig-elf-achtien niet haalt, dan "
                    "melden we die batterij toch gewoon voor de MIA?' Mis! Een losse stationaire bedrijfsbatterij komt meestal helemaal niet voor MIA "
                    "in aanmerking. De Milieulijst kent namelijk enkel code A vier-drie-één-zes voor kleine *verplaatsbare* accu's tussen twee en dertig kVA "
                    "die op bouwplaatsen een dieselaggregaat vervangen — terwijl grotere mobiele containers vanaf dertig kilowatt weer onder EIA tweehonderdzeventig-vier-nul-zes vallen. "
                    "Voor een vaste bedrijfsbatterij heb je dus óf tweehonderdeenenvijftig-elf-achtien met eigen opwek nodig, óf tweehonderdzestig-één-nul-één met deelmarktkoppeling."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Batterij-Matrix: Cat. D (251118) vs. Cat. E (260101) vs. MIA",
                    "subheading": "Waar valt welk batterijproject fiscaal in 2026?",
                    "items": [
                        {"label": "251118 [W] · Cat. D", "value": "Bij eigen opwek > 15 kWp", "note": "40% EIA. Zelfde EAN-aansluiting vereist; focus op eigen verbruik groene stroom.", "tone": "success"},
                        {"label": "260101 [W] · Cat. E", "value": "Gekoppeld aan deelmarkt", "note": "40% EIA. Geen eigen PV vereist, wél verplichte software voor handel/congestie.", "tone": "primary"},
                        {"label": "270406 [W] · Cat. F", "value": "Mobiele container ≥ 30 kW", "note": "40% EIA voor verplaatsbare energieopslag (bouw/infra/events).", "tone": "neutral"},
                        {"label": "MIA A 4316 · Mobiel klein", "value": "2–30 kVA verplaatsbaar", "note": "Uitzondering! Losse *stationaire* bedrijfsbatterij krijgt bijna nooit MIA.", "tone": "warning"}
                    ],
                    "callout": "Check altijd het eendraadschema: zit de accu op dezelfde EAN als > 15 kWp PV? Dan is 251118 super eenvoudig."
                }
            },
            {
                "title": "3. De SCE-Uitsluiting & Coöperatieve Energieopwekking",
                "durationSec": 80,
                "citation": "Brochure EIA – Energielijst 2026, EIA en SCE",
                "spokenText": (
                    "Let bij samenwerkingsprojecten extra scherp op de wisselwerking met de Subsidieregeling Coöperatieve Energieopwekking, de SCE. "
                    "In de EIA-brochure tweeduizendzesentwintig staat een duidelijke waarschuwing: indien u gebruik maakt van de EIA voor een installatie "
                    "voor de opwekking van duurzame elektriciteit, dan heeft u géén recht op een SCE-subsidie. Daarbij speelt nog een tweede punt: zuivere "
                    "energiecoöperaties zonder winstoogmerk of zonder vennootschapsbelastingplicht hebben sowieso geen recht op EIA, omdat de EIA een "
                    "fiscale winstaftrek is voor IB- of Vpb-plichtige ondernemers. Controleer bij dakverhuur of een gezamenlijk energieproject dus altijd wie "
                    "investeert, wie Vpb betaalt en of er een SCE-beschikking op het dak ligt."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "SCE-Uitsluiting & Fiscale Positie bij Coöperaties",
                    "subheading": "Waarom EIA op opwek en SCE elkaar direct bijten",
                    "items": [
                        {"label": "Regel 1 · Harde uitsluiting", "value": "EIA op opwek = 0% SCE", "note": "Brochure EIA 2026 sluit SCE-subsidie uit zodra EIA voor opwek is benut.", "tone": "error"},
                        {"label": "Regel 2 · Non-profit / geen Vpb", "value": "Geen fiscale aftrek", "note": "Vrijgestelde verenigingen/coöperaties zonder Vpb-plicht kunnen EIA niet verzilveren.", "tone": "warning"},
                        {"label": "Regel 3 · Gedeeld dak / EAN", "value": "Splits contracten scherp", "note": "Houd SCE-opwek van coöperatie juridisch en fiscaal gescheiden van bedrijfs-B.V.", "tone": "primary"}
                    ],
                    "callout": "Vraag altijd vóór de offerte na of een dak al voor SCE of SDE++ is gereserveerd!"
                }
            },
            {
                "title": "4. Rekencase: 80 kWp Zon-PV + 215 kWh Accu na Salderen",
                "durationSec": 75,
                "citation": "Brochure EIA 2026; Belastingdienst Vpb 25,8%",
                "spokenText": (
                    "Bekijk deze agrarische casus uit tweeduizendzesentwintig. Een koel- en sorteerbedrijf met tachtig kilowattpiek zonnepanelen op een "
                    "kleinverbruikersaansluiting zonder SDE of SCE investeert honderdvijftienduizend euro in een honderd kilowatt / tweehonderdvijftien "
                    "kilowattuur LFP-batterij in een buitenbehuizing volgens PGS zevenendertig-één. De koelinstallatie draait vooral overdag, maar in "
                    "weekenden en piekuren werd veel zonnestroom tegen hoge terugleverkosten ingevoed. Omdat de batterij aan tachtig kilowattpiek duurzame "
                    "opwek op dezelfde aansluiting gekoppeld is, kwalificeert de volledige honderdvijftienduizend euro onder code tweehonderdeenenvijftig-elf-achtien: "
                    "zesenveertigduizend euro winstaftrek, goed voor elfduizend achthonderdachtenzestig euro netto belastingvoordeel."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekencase: LFP-Batterij achter 80 kWp Zonnedak (251118)",
                    "subheading": "Zelfverbruik optimaliseren zónder SDE++/SCE-conflict",
                    "items": [
                        {"label": "Bestaande PV (kleinverbruik)", "value": "80 kWp (geen SDE/SCE)", "note": "Ruim boven de 15 kWp-eis op dezelfde aansluiting.", "tone": "neutral"},
                        {"label": "Batterij-investering (251118)", "value": "€115.000", "note": "100 kW / 215 kWh LFP + inverter + PGS 37-1 buitenkast.", "tone": "primary"},
                        {"label": "40% EIA-aftrek", "value": "€46.000 winstaftrek", "note": "Bovenop reguliere afschrijving + eventueel KIA check.", "tone": "success"},
                        {"label": "Netto Vpb-besparing (25,8%)", "value": "€11.868 netto", "note": "~10,32% directe fiscale verlaging van de batterij-capex.", "tone": "success"}
                    ],
                    "callout": "Ook noodzakelijke aanpassingen aan de hoofdverdeler en PGS 37-1 opstelplaats horen bij het bedrijfsmiddel."
                }
            },
            {
                "title": "5. Bestaande Opwek of Uitbreiding: Technische Toets",
                "durationSec": 75,
                "citation": "RVO.nl/milieu-en-energielijst-2026/251118",
                "spokenText": (
                    "Een veelgestelde vraag op de adviesdesk: moet de duurzame opwekinstallatie nieuw zijn om code tweehonderdeenenvijftig-elf-achtien "
                    "te krijgen voor de batterij? Het antwoord is nee! De batterij zelf moet natuurlijk wel nieuw en niet eerder gebruikt zijn, maar de "
                    "zonnepanelen van meer dan vijftien kilowattpiek die op dezelfde netaansluiting liggen mogen al jaren op het dak liggen. Wel moet je "
                    "bij een RVO-vragenbrief met een eendraadschema of slimme-meterregistratie kunnen aantonen dat die opwekinstallatie inderdaad "
                    "elektrisch verbonden is achter dezelfde aansluiting, en dat de batterij daadwerkelijk bedoeld is voor opslag van die duurzaam opgewekte stroom."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Bewijslast & Technische Details Code 251118",
                    "subheading": "Wat RVO controleert bij opslag achter bestaande of nieuwe opwek",
                    "items": [
                        {"label": "Bestaand zonnedak (>15 kWp)", "value": "Toegestaan!", "note": "De PV-installatie hoeft niet nieuw te zijn; alleen de batterij moet nieuw zijn.", "tone": "success"},
                        {"label": "Nieuw zonnedak + batterij", "value": "2 aparte meldingen", "note": "Meld PV onder 251102 en batterij onder 251118 (ieder ≥ €2.500!).", "tone": "primary"},
                        {"label": "Vloeibaar lood-zuur / EV-accu", "value": "Uitgesloten", "note": "Gebruik LFP/Li-ion of natrium/flow-batterij; tweedehands EV-accu's mogen niet.", "tone": "error"},
                        {"label": "PGS 37-1 veiligheidsopslag", "value": "Meenemen in begroting", "note": "Brandwerende omkasting en aanpassing meterkast direct in offerte splitsen.", "tone": "neutral"}
                    ],
                    "callout": "Let bij nieuw zonnedak + batterij op de verschillende codes: 251102 (15–100 kWp) én 251118!"
                }
            },
            {
                "title": "6. Adviesworkflow: Van 251118 naar 260101",
                "durationSec": 70,
                "citation": "Brochure EIA 2026 Cat. D & E; Subvention Adviesprotocol",
                "spokenText": (
                    "Laten we afsluiten met de vaste adviesvolgorde voor elke bedrijfsbatterij. Vraag ten eerste naar de zonnepanelen op dezelfde aansluiting: "
                    "is er meer dan vijftien kilowattpiek aanwezig én wordt de accu echt voor opslag van die groene stroom ingezet? Dan is tweehonderdeenenvijftig-elf-achtien "
                    "vaak de schoonste route, zonder dat je een marktcontract hoeft aan te leveren. Check ten tweede of er geen SCE-subsidie op de opwekinstallatie "
                    "wordt verstoord. En ontbreekt eigen duurzame opwek, of gaat de ondernemer actief handelen op FCR of onbalans? Schakel dan direct door naar "
                    "Categorie E code tweehonderdzestig-één-nul-één — het onderwerp van de volgende module!"
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Beslispad Energieopslag: Cat. D (251118) vs. Cat. E (260101)",
                    "subheading": "Kies altijd vóór opdracht de meest zekere EIA-grondslag",
                    "items": [
                        {"label": "1. EAN-opwek check", "value": "> 15 kWp op zelfde net?", "note": "Ja + eigen verbruik → 251118 (Cat. D). Nee → ga naar 260101 (Cat. E).", "tone": "primary"},
                        {"label": "2. SCE / SDE++ controle", "value": "Geen dubbele opweksteun", "note": "EIA voor duurzame stroomopwek sluit recht op SCE-subsidie en SDE++ uit.", "tone": "error"},
                        {"label": "3. Techniekcheck accu", "value": "≥5 kW, ≥15 kWh, geen lood", "note": "Verifieer datasheet (nieuw!) en PGS 37-1 aansluitkosten.", "tone": "success"},
                        {"label": "4. Dubbele functie?", "value": "Opslag + onbalanshandel", "note": "Kies bij primaire deelmarkt-sturing bewust voor 260101 (Module 23).", "tone": "neutral"}
                    ],
                    "callout": "Zonder >15 kWp opwek én zonder deelmarktkoppeling valt een vaste bedrijfsbatterij buiten zowel EIA als MIA!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Aan welke minimale vermogens- en capaciteitseisen moet een stationaire batterij voldoen voor EIA-code 251118 (Cat. D)?",
                "options": [
                    "Minimaal 1 kW en 5 kWh",
                    "Minimaal 5 kW vermogen en 15 kWh capaciteit, en elektrisch aangesloten op een duurzame opwekinstallatie > 15 kWp op dezelfde aansluiting",
                    "Minimaal 50 kW en 100 kWh, ongeacht zonnepanelen"
                ],
                "correct": 1,
                "explanation": "Code 251118 vereist minimaal 5 kW en 15 kWh én een elektrische aansluiting op een duurzame opwekinstallatie (>15 kWp) via dezelfde netaansluiting.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/251118"
            },
            {
                "question": "Wat gebeurt er volgens de Brochure EIA 2026 als een onderneming of samenwerkingsverband gebruikmaakt van EIA voor een installatie voor de opwekking van duurzame elektriciteit naast de SCE?",
                "options": [
                    "De EIA wordt met 10% verlaagd",
                    "Het recht op een SCE-subsidie (Subsidieregeling Coöperatieve Energieopwekking) vervalt",
                    "Beide regelingen mogen zonder beperking gestapeld worden"
                ],
                "correct": 1,
                "explanation": "De Brochure EIA 2026 bepaalt uitdrukkelijk dat bij gebruik van EIA voor een installatie voor de opwekking van duurzame elektriciteit geen recht op SCE-subsidie bestaat.",
                "citation": "Brochure EIA – Energielijst 2026, EIA en SCE"
            },
            {
                "question": "Een groothandel koopt een losse stationaire 50 kW / 100 kWh LFP-batterij in een pand zonder zonnepanelen en zonder softwarekoppeling aan een energiedeelmarkt. Kan deze batterij onder de MIA\\Vamil worden gemeld als EIA niet lukt?",
                "options": [
                    "Ja, stationaire bedrijfsbatterijen staan standaard op de Milieulijst",
                    "Nee, een losse stationaire batterij komt meestal niet voor MIA in aanmerking (MIA A 4316 geldt alleen voor kleine verplaatsbare accu's 2–30 kVA)",
                    "Ja, onder code 1250"
                ],
                "correct": 1,
                "explanation": "Losse stationaire batterijen staan niet als algemene code op de Milieulijst 2026 (A 4316 is alleen voor verplaatsbare accu's van 2–30 kVA). Zonder 251118 of 260101 is geen EIA/MIA mogelijk.",
                "citation": "Milieulijst 2026 code A 4316 toelichting"
            },
            {
                "question": "Welke batterijtechnologieën zijn in 2026 expliciet uitgesloten onder code 251118?",
                "options": [
                    "Lithium-ijzerfosfaat (LFP) batterijen",
                    "Accu's met vloeibaar lood-zuur en accu's afkomstig uit of bedoeld als voertuigaccu",
                    "Stationaire batterijen geplaatst naast bestaande zonnepanelen"
                ],
                "correct": 1,
                "explanation": "Vloeibaar lood-zuur accu's en voertuigaccu's zijn uitgesloten van code 251118. Bestaande duurzame opwek (>15 kWp) op dezelfde aansluiting is daarentegen juist wél toegestaan.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/251118"
            },
            {
                "question": "Een bedrijf heeft een bedrijfshal met 60 kWp PV op EAN-aansluiting 1, en een los perceel aan de overkant van de straat met een aparte EAN-aansluiting 2 zonder zonnepanelen. De nieuwe batterij komt op aansluiting 2. Voldoet dit aan code 251118?",
                "options": [
                    "Ja, als beide gebouwen van dezelfde B.V. zijn",
                    "Nee, code 251118 vereist dat de batterij en de duurzame opwekinstallatie op dezelfde netaansluiting zitten",
                    "Ja, mits de batterij groter is dan 100 kWh"
                ],
                "correct": 1,
                "explanation": "De batterij en de opwekinstallatie (>15 kWp) moeten op dezelfde netaansluiting zijn aangesloten. Op aansluiting 2 kan de batterij alleen onder EIA komen via code 260101 (met deelmarktkoppeling).",
                "citation": "Energielijst 2026, code 251118"
            },
            {
                "question": "Hoe wordt een nieuw zonnedak van 80 kWp (zonder SDE++) samen met een nieuwe 120 kWh batterij in het RVO-portaal gemeld?",
                "options": [
                    "Als één gecombineerde melding onder code 251102",
                    "Als twee afzonderlijke bedrijfsmiddelen: de PV-installatie onder code 251102 en de batterij onder code 251118",
                    "Alles onder code 260101"
                ],
                "correct": 1,
                "explanation": "Zonnepanelen (251102) en energieopslag (251118) zijn afzonderlijke omschreven bedrijfsmiddelen en worden onder hun eigen code gemeld (beide mits ≥ €2.500).",
                "citation": "Energielijst 2026, codes 251102 & 251118"
            }
        ],
        "onePager": [
            {"title": "Code 251118 [W] (Cat. D)", "body": "Stationaire accu voor opslag van duurzaam opgewekte elektriciteit (40% EIA ≈ 10,3% netto Vpb)."},
            {"title": "Technische Ondergrens", "body": "Minimaal 5 kW vermogen en 15 kWh capaciteit; nieuwe batterij (geen lood-zuur of voertuigaccu)."},
            {"title": "Dezelfde Netaansluiting", "body": "Moet elektrisch gekoppeld zijn aan duurzame opwek (>15 kWp PV/wind/water) op *dezelfde* EAN-aansluiting."},
            {"title": "Losse Batterij = Geen MIA", "body": "Losse vaste bedrijfsaccu's staan niet op de Milieulijst (MIA A 4316 is uitsluitend mobiel 2–30 kVA)."},
            {"title": "SCE-Uitsluiting", "body": "Gebruik van EIA voor een duurzame elektriciteitsopwekinstallatie vernietigt het recht op SCE-subsidie."},
            {"title": "Geen Marktkoppeling Vereist", "body": "Anders dan 260101 vereist 251118 geen contractuele koppeling aan FCR/aFRR/onbalansmarkten."},
            {"title": "PGS 37-1 Meenemen", "body": "Noodzakelijke behuizing, omvormer en meterkastaanpassing horen bij de investeringsgrondslag."},
            {"title": "Bestaande PV Mag", "body": "De gekoppelde PV-installatie (>15 kWp) mag reeds jaren eerder zijn geplaatst; de accu zelf moet nieuw zijn."}
        ]
    },
    {
        "id": 23,
        "code": "Module 23",
        "scheme": "EIA",
        "track": "Cat. C–F · Transport, Opslag & Transitie",
        "level": "Basis",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Cat. E Netcongestie: Bedrijfsbatterijen voor Netbalancering (Code 260101)",
        "durationSec": 420,
        "durationLabel": "7:00",
        "estManualReadMin": 55,
        "teams": ["Industrie", "Vastgoed", "Agrarisch", "IT"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026 (versie 05-03-2026), Cat. E Energiebalancering code 260101 [W] [GEWIJZIGD]; RVO.nl/milieu-en-energielijst-2026/260101",
        "legalBasis": "Art. 3.42 Wet IB 2001; Uitvoeringsregeling EIA 2001 (Stcrt. 2025, 43281), Cat. E; Flex-e samenloop",
        "context": {
            "policyWhy": (
                "Netcongestie op het Nederlandse middenspannings- en hoogspanningsnet remt nieuwbouw, verduurzaming en bedrijfsuitbreiding. "
                "Om piekbelasting af te vlakken en overschotten aan wind- en zonnestroom op het net op te vangen, bevat Categorie E (Energiebalancering) "
                "de in 2026 gewijzigde code 260101 [W] voor stationaire opslag van overtollige elektrische energie. Anders dan bij 251118 is hier geen eigen "
                "zonnedak nodig, maar stelt RVO wel de keiharde eis dat de batterij via optimalisatiesoftware actief gekoppeld is aan een elektrische deelmarkt."
            ),
            "clientSignals": [
                "\"We krijgen geen verzwaring van de netbeheerder en plaatsen daarom een 400 kW batterij in ons bedrijfspand zonder zonnepanelen\" → Toets direct 260101, maar eis aantoonbare softwarekoppeling aan een elektrische deelmarkt!",
                "\"We zetten de accu alleen in voor onze eigen piekshaving en noodstroom; hij handelt nooit op het net\" → Alarm! Zonder koppeling aan een elektrische deelmarkt (en zonder >15 kWp PV voor 251118) wordt 260101 afgewezen!",
                "\"De batterij wordt aangestuurd door een aggregator op FCR, aFRR of passieve onbalans plus GOPACS\" → Perfect voor 260101! Zorg dat het EMS-/aggregatorcontract de marktkoppeling bewijst.",
                "\"We krijgen ook RVO Flex-e subsidie (investeringssubsidie netcongestie) voor deze batterij\" → Let op: een definitief vastgestelde investeringssubsidie (zoals Flex-e) wordt in mindering gebracht op de EIA-grondslag.",
                "\"We gebruiken een goedkopere lood-zuur batterijbank of nemen onze oude heftruckaccu's als stationaire buffer\" → Uitgesloten: vloeibaar lood-zuur en gebruikte accu's mogen niet onder 260101.",
                "\"De batterij-investering staat op naam van onze VOF én we kochten eerder dit jaar al een dure installatie in de werk-BV\" → Check naast 260101 ook de nieuwe 2026-samentelbepaling voor het €153 mln-maximum."
            ],
            "practiceCases": [
                {
                    "label": "Praktijkcasus A · Congestiebatterij (260101)",
                    "title": "Stand-alone 500 kW / 1.000 kWh LFP-batterij met aFRR-/onbalanskoppeling bij huurpand",
                    "sector": "Logistiek & Koeldistributie (Vpb-tarief 25,8%)",
                    "investment": "€380.000 voor batterijcontainer, omvormer, regelelektronica en deelmarkt-optimalisatiesoftware (code 260101)",
                    "calculation": "40% EIA-aftrek = €152.000 extra winstaftrek × 25,8% Vpb (geen eigen PV nodig)",
                    "outcome": "€39.216 netto fiscaal voordeel; bovendien jaarlijkse opbrengsten uit netbalancering die als exploitatie-inkomsten niet gekort worden."
                },
                {
                    "label": "Praktijkcasus B · Peak-shaving valkuil + Flex-e aftrek",
                    "title": "Productiebedrijf combineert Flex-e investeringssubsidie met netgekoppelde batterij",
                    "sector": "Kunststofverwerking (Vpb-tarief 25,8%)",
                    "investment": "€200.000 batterijsysteem + €50.000 definitief vastgestelde Flex-e investeringssubsidie",
                    "calculation": "Zonder deelmarkt-EMS = €0 EIA! Met aantoonbare deelmarkt-optimalisatiesoftware: grondslag €200.000 − €50.000 Flex-e = €150.000 → 40% EIA = €60.000 × 25,8% Vpb",
                    "outcome": "€15.480 netto EIA-voordeel bovenop de €50.000 Flex-e subsidie (en geen verboden dubbele steun over hetzelfde deel)."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Topvalkuil #1",
                    "title": "Batterij voor louter interne peak-shaving melden onder 260101",
                    "risk": "De toelichting bij 260101 is kristalhelder: 'Een accu/batterij die niet met software aan een elektrische deelmarkt gekoppeld is komt niet in aanmerking.'",
                    "recovery": "Sluit vóór aankoop of ingebruikname een contract met een erkende aggregator/EMS-partij voor deelname aan FCR, aFRR, passieve onbalans, EPEX of GOPACS — of schakel naar 251118 indien >15 kWp PV aanwezig is."
                },
                {
                    "rank": "Topvalkuil #2",
                    "title": "Investeringssubsidie (zoals Flex-e) niet in mindering brengen op EIA-aanvraag",
                    "risk": "Volgens de EIA-regels moet een definitief vastgestelde investeringssubsidie in mindering worden gebracht op de aanschafkosten; vergeten leidt tot correctie door Belastingdienst/RVO.",
                    "recovery": "Trek definitieve investeringssubsidies direct af van de te melden hoofdsom (exploitatiesubsidies of handelsopbrengsten blijven daarentegen buiten aftrek)."
                },
                {
                    "rank": "Topvalkuil #3",
                    "title": "Te laat handelen bij netcongestievertraging (3-jaars ingebruikname-eis)",
                    "risk": "Als een batterij is besteld maar door uitblijvende netverzwaring of vergunning niet binnen 3 jaar na aanvang van het investeringsjaar in gebruik wordt genomen, dreigt fictieve desinvesteringsbijtelling.",
                    "recovery": "Check vooraf de transportcapaciteit / congestievrije plaatsingsmogelijkheden achter de meter en vraag bij onvoorziene vertraging tijdig fiscaal uitstel aan."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Doel en netaansluiting analyseren", "detail": "Bepaal of de klant stuurt op eigen PV-opslag (251118) of op netbalancering/congestie via een elektrische deelmarkt (260101)."},
                {"step": "2. Technische + software-eis toetsen", "detail": "Verifieer ≥ 5 kW, ≥ 15 kWh, omvormer, regelelektronica, géén vloeibaar lood-zuur, én een schriftelijke specificatie van de deelmarkt-optimalisatiesoftware."},
                {"step": "3. Investeringssubsidies salderen", "detail": "Controleer Flex-e of regionale congestiesubsidies; breng definitieve investeringssubsidies in mindering op de EIA-grondslag."},
                {"step": "4. Dossier met aggregator-bewijs vullen", "detail": "Voeg EMS-datasheet, systeembeschrijving (automatisch in-/uitschakelen op deelmarkt) en getekende opdrachtbevestiging bij."}
            ],
            "nlBestPractice": (
                "Sinds 2026 staat code 260101 gemarkeerd als [GEWIJZIGD] op de Energielijst en kijkt RVO scherper dan ooit naar de daadwerkelijke "
                "aanwezigheid en werking van de optimalisatiesoftware. Neem bij de bestelling van het batterijpakket direct een aparte specificatieregel "
                "op voor het EMS / de marktcommunicatie-hardware en bewaar de (concept-)overeenkomst met de balanceringspartij in het EIA-auditdossier."
            ),
            "stackingLinks": [
                {"label": "Opslag achter eigen duurzame opwek (Code 251118, Cat. D)", "relation": "Alternatief", "targetModuleId": 22},
                {"label": "Laadinfrastructuur, Smart Charging, DC-Netten & EMS", "relation": "Combineren", "targetModuleId": 24},
                {"label": "Wijzigingen & fictieve desinvestering bij netcongestievertraging", "relation": "Vervolgstap", "targetModuleId": 28}
            ]
        },
        "scenes": [
            {
                "title": "1. Categorie E & Code 260101 [GEWIJZIGD in 2026]",
                "durationSec": 65,
                "citation": "Energielijst 2026, Cat. E code 260101 [W] [GEWIJZIGD]",
                "spokenText": (
                    "Welkom bij module drieëntwintig over netcongestie en Categorie E, Energiebalancering. In heel Nederland lopen bedrijven tegen "
                    "wachtlijsten aan bij de netbeheerder. Categorie E is specifiek ontworpen voor bedrijfsmiddelen die vraag en aanbod op het "
                    "elektriciteitsnet in balans houden en overtollige duurzame stroom tijdelijk opslaan of omzetten. De absolute koploper in Categorie E is "
                    "code tweehonderdzestig-één-nul-één: opslag van elektrische energie — in tweeduizendzesentwintig gemarkeerd als gewijzigd. "
                    "Het grote voordeel? Je hebt géén zonnepanelen nodig op het dak, zolang je voldoet aan de marktkoppelingseis."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Code 260101 [W] · Bedrijfsbatterijen onder Cat. E",
                    "subheading": "Netbalancering & congestiemanagement zonder verplichte eigen PV",
                    "items": [
                        {"label": "EIA-aftrek 2026", "value": "40%", "note": "~10,3% netto voordeel; losse batterij krijgt geen MIA.", "tone": "primary"},
                        {"label": "Min. vermogen & opslag", "value": "5 kW / 15 kWh", "note": "Accu of supercondensator (géén vloeibaar lood-zuur).", "tone": "success"},
                        {"label": "Verplichte software", "value": "Deelmarktkoppeling", "note": "Automatisch in-/uitschakelen afhankelijk van een elektrische deelmarkt.", "tone": "warning"},
                        {"label": "Eigen opwek nodig?", "value": "Nee (verschil met 251118)", "note": "Ideaal bij huurpand of grootverbruik zonder dakruimte.", "tone": "success"}
                    ],
                    "callout": "De nieuwe [GEWIJZIGD]-status in 2026 onderstreept de strenge RVO-toets op echte marktcommunicatie."
                }
            },
            {
                "title": "2. De Deelmarkt-Eis: Wat Telt Wel en Wat Niet?",
                "durationSec": 75,
                "citation": "RVO.nl/milieu-en-energielijst-2026/260101",
                "spokenText": (
                    "Laten we inzoomen op de zin waar in de praktijk de meeste aanvragen op stuklopen. Code tweehonderdzestig-één-nul-één eist stationaire "
                    "opslag van overtollige elektrische energie door het automatisch in- of uitschakelen afhankelijk van een elektrische deelmarkt. "
                    "Wat zijn elektrische deelmarkten? Denk aan de FCR-frequentiemarkt, aFRR-regelvermogen, passieve onbalanshandel, EPEX-intraday "
                    "of congestiemanagementplatforms zoals GOPACS. Koop je daarentegen een batterij die alleen interne pieken van je eigen machines "
                    "afvlakt of als noodstroom-UPS dient zonder koppeling met een elektriciteitsdeelmarkt? Dan wijst RVO je aanvraag onherroepelijk af!"
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "De Deelmarktkoppeling onder Code 260101",
                    "subheading": "Automatisch in- en uitschakelen op prijsprikkel of netbalanssignaal",
                    "items": [
                        {"label": "FCR / aFRR / Onbalansmarkt", "value": "Kwalificeert direct", "note": "Via erkende aggregator/BSP automatisch reageren op TenneT-balanssignalen.", "tone": "success"},
                        {"label": "EPEX / Intraday / GOPACS", "value": "Kwalificeert direct", "note": "Optimalisatiesoftware stuurt laden bij overschotten (lage/negatieve prijzen).", "tone": "success"},
                        {"label": "Alleen interne peak-shaving", "value": "AFGEWEZEN onder 260101", "note": "Zonder koppeling aan een elektrische deelmarkt geen EIA 260101.", "tone": "error"},
                        {"label": "Noodstroom / UPS-functie", "value": "Geen grondslag 260101", "note": "Noodstroomvoorziening voor bedrijfscontinuïteit is geen energiebalancering.", "tone": "error"}
                    ],
                    "callout": "Combineer gerust eigen peak-shaving én deelmarkthandel: als de deelmarkt-EMS maar actief stuurt!"
                }
            },
            {
                "title": "3. 251118 (Cat. D) vs. 260101 (Cat. E) naast Elkaar",
                "durationSec": 70,
                "citation": "Energielijst 2026 codes 251118 & 260101",
                "spokenText": (
                    "Veel adviseurs vragen zich af wanneer je kiest voor tweehonderdeenenvijftig-elf-achtien in Categorie D en wanneer voor tweehonderdzestig-één-nul-één "
                    "in Categorie E. Het onderscheid is glashelder. Gebruikt de ondernemer de batterij achter zijn eigen zonnepanelen van meer dan vijftien kilowattpiek "
                    "puur om eigen groene stroom naar de avonduren te verschuiven, zonder externe handelscontracten? Dan pak je tweehonderdeenenvijftig-elf-achtien. "
                    "Heeft de klant géén of te weinig eigen duurzame opwek, óf wordt de batterij aangestuurd door energiemarkt-optimalisatiesoftware op de "
                    "onbalans- of regelmarkt? Dan kies je tweehonderdzestig-één-nul-één."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Keuzehulp: 251118 (Cat. D) vs. 260101 (Cat. E)",
                    "subheading": "Beide geven 40% EIA vanaf 5 kW / 15 kWh — maar de voorwaarden verschillen",
                    "items": [
                        {"label": "Criterium 1 · Eigen opwek", "value": "251118: >15 kWp · 260101: Geen eis", "note": "Bij 251118 verplicht op dezelfde netaansluiting; bij 260101 niet vereist.", "tone": "primary"},
                        {"label": "Criterium 2 · Marktkoppeling", "value": "251118: Niet nodig · 260101: Verplicht", "note": "260101 vereist optimalisatiesoftware gekoppeld aan elektrische deelmarkt.", "tone": "warning"},
                        {"label": "Criterium 3 · Accutype", "value": "Beide: Geen lood-zuur", "note": "LFP/Li-ion of supercondensator; bij beide zijn gebruikte accu's verboden.", "tone": "neutral"},
                        {"label": "Criterium 4 · MIA-vangnet", "value": "Beide: Geen MIA voor vaste accu", "note": "Fouten in de codekeuze zijn dus niet op te vangen via MIA\\Vamil.", "tone": "error"}
                    ],
                    "callout": "Meld een batterij altijd onder de code die het primaire bedrijfsmodel én de bijbehorende contracten dekt."
                }
            },
            {
                "title": "4. Rekencase: Stand-Alone Batterij & Flex-e Samenloop",
                "durationSec": 75,
                "citation": "Brochure EIA 2026 §1.4 EIA en subsidies; RVO Flex-e",
                "spokenText": (
                    "Laten we rekenen met een praktijkcase waar netcongestiesubsidie en EIA samenkomen. Een kunststofverwerker bestelt een batterij van "
                    "tweehonderdduizend euro gekoppeld aan een onbalans-EMS onder code tweehonderdzestig-één-nul-één, en krijgt daarvoor vijftigduizend "
                    "euro Flex-e investeringssubsidie definitief toegekend. Hoe verwerk je dat in de EIA-aangifte? Volgens de Brochure EIA tweeduizendzesentwintig "
                    "moet een definitief vastgestelde investeringssubsidie in mindering worden gebracht op de aanschafkosten. De grondslag wordt dus "
                    "honderdvijftigduizend euro. Daarover pakt de klant veertig procent EIA, ofwel zestigduizend euro winstaftrek: ruim vijftienduizend vierhonderdtachtig "
                    "euro netto bovenop de Flex-e subsidie. Marktinkomsten uit onbalanshandel tellen natuurlijk níet als subsidie en worden niet afgetrokken!"
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekencase: Batterij 260101 + Flex-e Investeringssubsidie",
                    "subheading": "Hoe definitieve investeringssubsidies de EIA-grondslag verlagen",
                    "items": [
                        {"label": "Aanschafkosten batterij + EMS", "value": "€200.000", "note": "500 kWh LFP + inverter + deelmarkt-optimalisatiesoftware.", "tone": "neutral"},
                        {"label": "Definitieve Flex-e subsidie", "value": "- €50.000", "note": "Investeringssubsidie in mindering brengen op EIA-grondslag.", "tone": "warning"},
                        {"label": "Resterende EIA-grondslag", "value": "€150.000", "note": "40% EIA = €60.000 extra aftrek (handelsopbrengsten niet aftrekken!).", "tone": "primary"},
                        {"label": "Netto EIA naast Flex-e", "value": "€15.480 netto", "note": "€60.000 × 25,8% Vpb + €50.000 cash = €65.480 totaal voordeel.", "tone": "success"}
                    ],
                    "callout": "Is een investeringssubsidie nog niet definitief vastgesteld? Houd wel al rekening met de latere correctie."
                }
            },
            {
                "title": "5. Valkuilen bij Software, Lood-Zuur & Levertijd",
                "durationSec": 70,
                "citation": "RVO.nl/milieu-en-energielijst-2026/260101; Belastingdienst 3-jaarseis",
                "spokenText": (
                    "Drie risico's die je bij batterijdossiers direct moet dichtzetten. Eén: de batterij wordt zonder het woord 'optimalisatiesoftware' op de "
                    "opdrachtbevestiging besteld, waarna RVO een vragenbrief stuurt en twijfelt of de marktkoppeling wel is meebesteld. Twee: gebruik van "
                    "verkeerde accutechniek zoals vloeibaar lood-zuur of gereviseerde tweedehands EV-batterijpakketten, want alleen nieuw en niet-loodzuur mag. "
                    "En drie: netcongestievertraging bij de netbeheerder! Wordt de batterij meer dan drie jaar na aanvang van het investeringsjaar nog niet "
                    "in gebruik genomen, dan ziet de Belastingdienst dat als een fictieve desinvestering, tenzij je tijdig fiscaal uitstel aanvraagt."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "3 Auditrisico's bij Bedrijfsbatterijen (260101)",
                    "subheading": "Van softwarebewijs tot de fiscale 3-jaar ingebruikname-eis",
                    "items": [
                        {"label": "Risico 1 · Alleen hardware op order", "value": "Geen EMS-bewijs", "note": "Zet deelmarkt-optimalisatiesoftware expliciet als onderdeel in de koopovereenkomst.", "tone": "error"},
                        {"label": "Risico 2 · Tweedehands / Lood-zuur", "value": "Direct afgewezen", "note": "Second-life EV-packs (reeds gebruikt!) en vloeibaar lood-zuur vallen buiten EIA.", "tone": "error"},
                        {"label": "Risico 3 · Netbeheerder-vertraging", "value": "3-jaarseis Belastingdienst", "note": "Niet binnen 3 jaar in gebruik genomen? Vraag tijdig verlenging bij inspecteur.", "tone": "warning"}
                    ],
                    "callout": "Laat de klant checken of de batterij 'achter de meter' al direct in bedrijf kan zonder te wachten op verzwaring."
                }
            },
            {
                "title": "6. Stappenplan Batterij-Advies bij Netcongestie",
                "durationSec": 70,
                "citation": "RVO Wegwijzer Netcongestie; Brochure EIA 2026",
                "spokenText": (
                    "Tot slot jouw professionele stappenplan voor elke klant die belt over netcongestie en een bedrijfsbatterij. Stap één: check of de klant "
                    "primair op eigen zonnestroom stuurt — dan twee-vijf-één-één-achtien — of op netbalancering met marktsoftware — dan twee-zestig-één-nul-één. "
                    "Stap twee: verifieer dat het systeem nieuw is, minimaal vijf kilowatt en vijftien kilowattuur levert en geen vloeibaar lood-zuur gebruikt. "
                    "Stap drie: check of netcongestiesubsidies zoals Flex-e of SPRILA meelopen en verreken investeringssubsidies in de grondslag. En stap vier: "
                    "bewaar het EMS-contract, het eendraadschema en de getekende opdrachtbevestiging, en meld binnen drie maanden."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappenplan Batterij bij Netcongestie (260101)",
                    "subheading": "Zekerheid bij RVO én Belastingdienst",
                    "items": [
                        {"label": "1. Regeling & Codekeuze", "value": "260101 vs. 251118", "note": "Geen eigen PV >15 kWp? Dan móét de accu gekoppeld worden aan een deelmarkt.", "tone": "primary"},
                        {"label": "2. Contractuele EMS-eis", "value": "Aggregator / Deelmarkt", "note": "Leg automatische aansturing op FCR/aFRR/onbalans/GOPACS vooraf schriftelijk vast.", "tone": "success"},
                        {"label": "3. Subsidie- & Capex-check", "value": "Flex-e aftrek & PGS 37-1", "note": "Breng definitieve investeringssubsidies in mindering; splits bouwkundig werk.", "tone": "warning"},
                        {"label": "4. Termijn & 3-jaarseis", "value": "3 mnd melden / 3 jr bedrijf", "note": "Meld binnen 3 mnd na order en bewaak tijdige ingebruikname achter de meter.", "tone": "primary"}
                    ],
                    "callout": "Ook Categorie E biedt Power-to-Gas (260201) en Power-to-Heat (260301) als alternatieve flexibiliteit!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Wat is het cruciale verschil tussen code 251118 (Cat. D) en code 260101 (Cat. E) voor bedrijfsbatterijen in 2026?",
                "options": [
                    "Code 260101 vereist minimaal 1.000 kWh en code 251118 minimaal 15 kWh",
                    "Code 260101 vereist geen eigen duurzame opwek (>15 kWp), maar eist wél optimalisatiesoftware gekoppeld aan een elektrische deelmarkt",
                    "Code 260101 geeft 27% MIA en code 251118 geeft 40% EIA"
                ],
                "correct": 1,
                "explanation": "Code 260101 in Cat. E vereist automatische in- en uitschakeling afhankelijk van een elektrische deelmarkt via optimalisatiesoftware (eigen opwek >15 kWp is daar niet vereist, anders dan bij 251118).",
                "citation": "RVO.nl/milieu-en-energielijst-2026/260101"
            },
            {
                "question": "Een metaalbedrijf koopt een nieuwe 100 kW / 200 kWh LFP-batterij uitsluitend om tijdens productiepieken in de fabriek de eigen netaansluiting onder 3×80A te houden. Er liggen geen zonnepanelen en de batterij is niet gekoppeld aan een energiedeelmarkt. Komt deze batterij onder code 260101 in aanmerking?",
                "options": [
                    "Ja, piekafvlakking bij netcongestie valt altijd onder 260101",
                    "Nee, de toelichting bij 260101 bepaalt dat een batterij zonder softwarekoppeling aan een elektrische deelmarkt niet in aanmerking komt",
                    "Ja, maar alleen voor 20% aftrek"
                ],
                "correct": 1,
                "explanation": "De toelichting bij code 260101 vermeldt uitdrukkelijk dat een accu/batterij die niet met software aan een elektrische deelmarkt is gekoppeld, niet in aanmerking komt.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/260101"
            },
            {
                "question": "Een bedrijf krijgt voor zijn 260101-batterij (€250.000) een definitief vastgestelde Flex-e investeringssubsidie van €60.000 en verdient daarnaast jaarlijks €25.000 op de onbalansmarkt. Welke EIA-grondslag mag worden aangegeven?",
                "options": [
                    "€250.000 (subsidies tellen niet mee)",
                    "€190.000 (€250.000 minus €60.000 investeringssubsidie; marktinkomsten worden niet afgetrokken)",
                    "€165.000 (€250.000 minus €60.000 minus €25.000)"
                ],
                "correct": 1,
                "explanation": "Een definitief vastgestelde investeringssubsidie (zoals Flex-e) wordt in mindering gebracht op de aanschafkosten; handelsinkomsten en exploitatiesubsidies niet.",
                "citation": "Brochure EIA – Energielijst 2026, EIA en subsidies"
            },
            {
                "question": "Komt een duurzaamheidspionier die gereviseerde 'second-life' batterijen uit oude elektrische bussen inkoopt voor een stationaire congestiecontainer in aanmerking voor EIA 260101?",
                "options": [
                    "Ja, vanwege circulariteit krijgen second-life batterijen extra EIA",
                    "Nee, EIA geldt uitsluitend voor nieuwe, niet eerder gebruikte bedrijfsmiddelen",
                    "Ja, mits de batterijen opnieuw worden gespoten en CE-gekeurd"
                ],
                "correct": 1,
                "explanation": "Een van de wettelijke basisvoorwaarden van de EIA is dat het bedrijfsmiddel niet eerder is gebruikt; gereviseerde/second-life EV-accu's zijn daarom uitgesloten.",
                "citation": "Brochure EIA 2026; Belastingdienst EIA voorwaarden"
            },
            {
                "question": "Welke overige flexibiliteitsmaatregel in Categorie E (naast batterijen 260101) koppelt elektriciteitsoverschotten aan proceswarmte vanaf 100 kWe?",
                "options": [
                    "Code 260301 [W] · Conversie van elektrische energie naar warmte (Power-to-Heat) met optimalisatiesoftware",
                    "Code 220409 · Isolatie",
                    "Code 241228 · Aerodynamische aanhanger"
                ],
                "correct": 0,
                "explanation": "Code 260301 [W] (Power-to-Heat) geldt voor elektrische boilers ≥ 100 kWe gekoppeld met optimalisatiesoftware aan één of meer elektrische deelmarkten.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/260301"
            },
            {
                "question": "Welke van onderstaande onderdelen vallen onder de wettelijke omschrijving van code 260101 [W] (indien minimaal 5 kW / 15 kWh)?",
                "options": [
                    "Accu of supercondensator, stroom/spanningsomvormer, regelelektronica en optimalisatiesoftware",
                    "Alleen de losse batterijcellen zonder omvormer of software",
                    "Een diesel-noodstroomaggregaat naast de accu"
                ],
                "correct": 0,
                "explanation": "Code 260101 bestaat uit de accu(batterij) of supercondensator (≥5 kW / ≥15 kWh), stroom/spanningsomvormer, regelelektronica en optimalisatiesoftware.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/260101"
            }
        ],
        "onePager": [
            {"title": "Code 260101 [W] [GEWIJZIGD]", "body": "Stationaire opslag van elektrische energie in Cat. E (Energiebalancering): 40% EIA ≈ 10,3% netto Vpb."},
            {"title": "Technische Ondergrens", "body": "Accu of supercondensator met ≥ 5 kW vermogen en ≥ 15 kWh capaciteit, incl. inverter, regelelektronica en software."},
            {"title": "Verplichte Deelmarkt", "body": "Automatisch in-/uitschakelen op elektrische deelmarkt (FCR, aFRR, onbalans, EPEX, GOPACS) via optimalisatiesoftware."},
            {"title": "Peak-Shaving Alleen = Afwijzing", "body": "Zonder deelmarktkoppeling (en zonder >15 kWp PV onder 251118) wordt de batterij afgewezen."},
            {"title": "Second-Life & Lood-Zuur Uitgesloten", "body": "Alleen nieuwe, niet eerder gebruikte accu's zonder vloeibaar lood-zuur kwalificeren."},
            {"title": "Flex-e Investeringssubsidie", "body": "Definitieve investeringssubsidies verlagen de EIA-grondslag; opbrengsten uit energiehandel blijven ongemoeid."},
            {"title": "3-Jaarseis Ingebruikname", "body": "Netcongestievertraging > 3 jaar na start investeringsjaar kan leiden tot fictieve desinvesteringsbijtelling."},
            {"title": "Alternatief in Cat. E", "body": "Kijk bij grote warmte- of gasbehoefte ook naar Power-to-Heat (260301, ≥100 kWe) of Power-to-Gas (260201)."}
        ]
    },
    {
        "id": 24,
        "code": "Module 24",
        "scheme": "EIA",
        "track": "Cat. C–F · Transport, Opslag & Transitie",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Laadinfrastructuur, Smart Charging, DC-Netten & Slim Energiemanagement (EMS)",
        "durationSec": 450,
        "durationLabel": "7:30",
        "estManualReadMin": 60,
        "teams": ["Vastgoed", "Industrie", "IT", "Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026 (versie 05-03-2026); RVO.nl SPRILA/SPULA 2026; Energielijst codes 260101, 251118, 260301, 310000/320000",
        "legalBasis": "Art. 3.42 Wet IB 2001; Uitvoeringsregeling EIA 2001 (Stcrt. 2025, 43281); Subsidieregeling SPRILA/SPULA",
        "context": {
            "policyWhy": (
                "Elektrificatie van logistiek en wagenparken veroorzaakt een enorme vraag naar laadpleinen, slimme load-balancing (Smart Charging), "
                "lokale gelijkspanningsnetten (DC-microgrids) en energiemanagementsystemen (EMS). Veel klanten nemen automatisch aan dat laadpalen en "
                "laadsoftware op de Energielijst staan. In werkelijkheid is dat in 2026 genuanceerder: standaard laadpalen vallen buiten EIA (die gaan naar SPRILA/SPULA), "
                "terwijl de slimme opslag- en energiestuurcomponenten erachter onder strikte voorwaarden wél EIA-kansen bieden."
            ),
            "clientSignals": [
                "\"We leggen 12 reguliere AC-laadpalen op het personeelsparkeerterrein aan voor €45.000\" → Direct corrigeren: standaard laadpalen staan NIET op de Energielijst 2026 (check SPRILA of alleen KIA).",
                "\"We bouwen een e-truck laadplein met 4 snelladers, een zware trafo en een 600 kWh batterij\" → Splits de begroting! Laadpalen/trafo via SPRILA, de batterij + optimalisatiesoftware onder EIA 260101 of 251118!",
                "\"We schaffen voor €35.000 losse Smart Charging en EMS-monitoringsoftware aan voor ons bestaande wagenpark\" → Losse software zonder energiebesparend/balanserend bedrijfsmiddel krijgt geen EIA; alleen als integraal onderdeel van 260101/260301 of aantoonbare energiebesparing (310000/320000).",
                "\"We leggen een DC-gelijkspanningsnet aan tussen onze zonnepanelen, batterij en snelladers/productielijn om AC/DC-verliezen te schrappen\" → Check splitsing tussen laadpaaldeel (SPRILA) en directe energiebesparing door DC-koppeling (320000/420000 TVT 5–15 jaar of onderdeel 251118/260101).",
                "\"We krijgen SPRILA Aanschaf-subsidie voor het laadplein én voor de stationaire batterij daarop\" → Let op samenloop: controleer of SPRILA voor dat onderdeel stapeling met EIA uitsluit, of breng de definitieve SPRILA-subsidie op de batterij in mindering!",
                "\"We zetten een batterij in voor lokale activiteiten op de bouwplaats om daar e-materieel te laden\" → Kijk naar code 270406 (mobiele elektriciteitsvoorziening ≥ 30 kW onder EIA) of MIA A 4316 (2–30 kVA)."
            ],
            "practiceCases": [
                {
                    "label": "Praktijkcasus A · Laadplein SPRILA + EIA 260101",
                    "title": "E-truck laadplein met snelladers (SPRILA) en 400 kW / 800 kWh netbalans-batterij (EIA)",
                    "sector": "Transport & Distributie (Vpb-tarief 25,8%)",
                    "investment": "€550.000 totaal: €250.000 DC-snelladers/laadinfrastructuur (SPRILA) + €300.000 batterijcontainer met deelmarkt-EMS (260101)",
                    "calculation": "Snelladers = €0 EIA (SPRILA-spoor). Batterij €300.000 zonder SPRILA-batterijbijdrage onder 260101: 40% EIA = €120.000 aftrek × 25,8% Vpb",
                    "outcome": "€30.960 netto EIA-voordeel op de batterij naast de SPRILA-subsidie op de snelladers."
                },
                {
                    "label": "Praktijkcasus B · EMS-software schrapping voorkomen",
                    "title": "Bedrijfspand met 90 kWp zon-PV, laadpalen en gecombineerd EMS-platform",
                    "sector": "Groothandel & Utiliteitsvastgoed (Vpb-tarief 25,8%)",
                    "investment": "€180.000 LFP-batterij (251118) + €40.000 laadpaal-loadbalancing & facturatiesoftware",
                    "calculation": "Losse laadpaal- en backoffice-software (€40.000) wordt door RVO geschrapt; alléén regelelektronica en EMS die direct de batterij (251118) aansturen (€15.000) telt mee → €195.000 × 40% × 25,8%",
                    "outcome": "€20.124 netto EIA zonder vragenbrief of afwijzing wegens niet-kwalificerende laadpaalsoftware."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Topvalkuil #1",
                    "title": "Standaard laadpalen of snelladers melden als generieke EIA-investering",
                    "risk": "Laadpalen en laadpleinen staan niet op de Energielijst 2026 en verlagen het eigen energieverbruik niet in de zin van 310000/320000 (ze schakelen juist extra kWh-vraag bij!). RVO wijst 100% af.",
                    "recovery": "Routeer laadpalen altijd naar SPRILA (privaat), SPULA (publiek) of eventuele MIA/KIA-regels, en houd alleen kwalificerende energieopslag (251118/260101) in de EIA."
                },
                {
                    "rank": "Topvalkuil #2",
                    "title": "Backoffice-, betaal- en laaddashboard-software meenemen als 'EMS'",
                    "risk": "Onder codes 260101, 260201 en 260301 telt alléén *optimalisatiesoftware* mee die stuurt op elektrische deelmarkten; laadpas- en verrekeningssoftware wordt direct geschrapt.",
                    "recovery": "Laat de EMS-leverancier de markt-optimalisatiesoftware en stuurhardware afzonderlijk factureren van laadpaalmanagement en facturatiemodules."
                },
                {
                    "rank": "Topvalkuil #3",
                    "title": "Dubbele subsidie (SPRILA + EIA) op precies dezelfde batterij vergeten te toetsen",
                    "risk": "Sommige SPRILA-regelingen bieden óók subsidie op een stationaire batterij bij een zwaar-vervoer laadplein; niet aftrekken of strijdigheid met staatssteunregels leidt tot terugvordering.",
                    "recovery": "Check vooraf de actuele SPRILA-voorwaarden voor stapeling op batterijen en breng elke definitieve investeringssubsidie in mindering op de EIA-grondslag."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Laadplein ontleden in componenten", "detail": "Splits de projectbegroting in (a) laadpalen/kabels (SPRILA/SPULA), (b) batterij + EMS (260101/251118), en (c) gelijkspanningsnet/omvorming."},
                {"step": "2. EMS-scope juridisch afbakenen", "detail": "Check of het EMS onderdeel is van een verplichte deelmarktkoppeling (260101) of directe proces-/gebouwbesparing (310000/320000 met 5–15 jaar TVT)."},
                {"step": "3. DC-net onderbouwing toetsen", "detail": "Bereken bij een gelijkspanningsnet (DC-bus) of de bespaarde AC/DC-omzettingsverliezen zelfstandig de 5–15 jaar TVT halen onder 320000/420000."},
                {"step": "4. Samenloop SPRILA vs. EIA borgen", "detail": "Vraag SPRILA altijd vóór opdrachtverlening aan (stimuleringsvereiste!) en meld de batterij-EIA binnen 3 maanden ná opdrachtbevestiging."}
            ],
            "nlBestPractice": (
                "Bij zwaar elektrisch transport zie je steeds vaker een geïntegreerde combinatie van SPRILA (vóór opdracht aanvragen!) voor laadpalen "
                "én EIA (binnen 3 maanden ná opdracht!) voor de energieopslag (260101/251118) of mobiele bouwaccu (270406). Het cruciale tijdsverschil "
                "is het grootste geheim van de adviseur: SPRILA moet vóór opdrachtbevestiging binnen zijn, EIA juist binnen 3 maanden erna!"
            ),
            "stackingLinks": [
                {"label": "Cat. E Bedrijfsbatterijen voor netbalancering (260101)", "relation": "Combineren", "targetModuleId": 23},
                {"label": "Dossieropbouw: offertes splitsen & bewijslast (EIA)", "relation": "Vervolgstap", "targetModuleId": 27},
                {"label": "MIA\\Vamil: laadInfra / zero-emissie voertuigen vergelijken", "relation": "Alternatief", "targetModuleId": 31}
            ]
        },
        "scenes": [
            {
                "title": "1. Realiteitscheck 2026: Laadpalen Staan Niet op de Energielijst",
                "durationSec": 70,
                "citation": "Brochure EIA – Energielijst 2026; RVO.nl SPRILA/SPULA",
                "spokenText": (
                    "Welkom bij module vierentwintig over laadinfrastructuur, Smart Charging, DC-netten en EMS. Laten we meteen een hardnekkig misverstand "
                    "uit de wereld helpen: standaard laadpalen, wallboxen en reguliere laadpleinen staan níet als code op de Energielijst tweeduizendzesentwintig. "
                    "Je kunt een laadpaal ook niet via een generieke code melden, want een laadpaal verbruikt stroom in plaats van dat hij energie bespaart "
                    "in het gebouw of proces. Voor zakelijke laadpalen en snelladers wijzen we klanten door naar SPRILA voor privaat terrein of SPULA voor "
                    "publiek terrein — én naar reguliere KIA. Wáár zit dan de EIA-winst rondom een laadplein? In de energieopslag en slimme netsturing erachter!"
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Laadplein-Architectuur: Wat Hoort Waar in 2026?",
                    "subheading": "Scheid laadstations (SPRILA/SPULA) strikt van energieopslag (EIA)",
                    "items": [
                        {"label": "Laadpalen & Snelladers", "value": "Geen EIA → SPRILA/SPULA", "note": "Standaard laadinfra staat niet op Energielijst 2026.", "tone": "error"},
                        {"label": "Batterij + Deelmarkt-EMS", "value": "EIA 260101 (40%)", "note": "Laadplein-accu gekoppeld aan onbalans/congestiemarkt.", "tone": "success"},
                        {"label": "Batterij + Eigen PV (>15 kWp)", "value": "EIA 251118 (40%)", "note": "Opslag van lokale zonnestroom voor laden op piekuren.", "tone": "success"},
                        {"label": "Mobiele laadaccu (≥30 kW)", "value": "EIA 270406 (40%)", "note": "Verplaatsbare containerbatterij met zonnepanelen/inverter.", "tone": "primary"}
                    ],
                    "callout": "Let op de volgorde: SPRILA aanvragen VÓÓR de opdracht, EIA melden BINNEN 3 maanden NA de opdracht!"
                }
            },
            {
                "title": "2. Smart Charging & EMS: Wanneer Kwalificeert Software?",
                "durationSec": 75,
                "citation": "Energielijst 2026, definitie optimalisatiesoftware (voetnoot 14 bij 260101/260201/260301)",
                "spokenText": (
                    "Wanneer mag je een slim energiemanagementsysteem, een EMS, of Smart Charging-software wél meenemen in een EIA-aanvraag? Voetnoot veertien "
                    "bij de codes in Categorie E geeft het precieze antwoord. Alleen de benodigde optimalisatiesoftware die een koppeling met één of meer "
                    "elektrische deelmarkten tot stand brengt en het bedrijfsmiddel automatisch in- of uitschakelt om overtollige duurzame energie te benutten, "
                    "kwalificeert als onderdeel van codes tweehonderdzestig-één-nul-één, twee-nul-één of drie-nul-één. Losse laadpaal-loadbalancing, "
                    "laadpas-facturatiesoftware of een simpel energiedashboard voor inzicht zonder besparingsmaatregel komt dus niet in aanmerking."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "EMS & Smart Charging onder de EIA-Loep",
                    "subheading": "Verschil tussen optimalisatiesoftware (voetnoot 14) en gewone IT",
                    "items": [
                        {"label": "EMS gekoppeld aan deelmarkt", "value": "Wel onder 260101 / 260301", "note": "Optimalisatiesoftware (voetnoot 14) integraal onderdeel van batterij of P2H.", "tone": "success"},
                        {"label": "Meet- & regeltechniek proces", "value": "Toets 310000 / 320000", "note": "Alleen indien automatische regeling aantoonbaar kWh/Nm³ bespaart (TVT 5–15 jr).", "tone": "primary"},
                        {"label": "Laadpaal-backoffice & pasbeheer", "value": "Nooit EIA", "note": "Verrekening, toegangscontrole en dynamische laadverdeling tussen palen.", "tone": "error"},
                        {"label": "Los EMS-abonnement (SaaS)", "value": "Geen bedrijfsmiddel", "note": "Jaarlijkse licenties/exploitatiekosten zijn geen activeerbaar bedrijfsmiddel.", "tone": "error"}
                    ],
                    "callout": "Activeerbare aanschaf-/ontwikkelkosten van EMS-besturing tellen alleen mee binnen een kwalificerend bedrijfsmiddel."
                }
            },
            {
                "title": "3. Gelijkspanningsnetten (DC-Netten) & Conversiewinst",
                "durationSec": 75,
                "citation": "Energielijst 2026 codes 220602 (toelichting DC), 320000 & 420000",
                "spokenText": (
                    "Een steeds interessanter thema bij nieuwe bedrijfspanden, kassen en zware laadpleinen zijn lokale gelijkspanningsnetten, oftewel DC-microgrids. "
                    "Normaal wekt een zonnepaneel gelijkstroom op, zet dat om naar wisselstroom, en zet een DC-snellader of batterij het weer terug naar gelijkstroom — "
                    "met elke stap drie tot zeven procent omzettingsverlies. Hoe benader je een DC-net fiscaal in tweeduizendzesentwintig? Een compleet DC-net "
                    "heeft geen aparte algemene code, maar kan op twee manieren meedoen: als directe bekabeling binnen de omvang van code tweehonderdeenenvijftig-elf-achtien "
                    "of tweehonderdzestig-één-nul-één, óf voor gelijkspanningsmotoren en industriële DC-distributie via de generieke codes driehonderdtwintigduizend "
                    "en vierhonderdtwintigduizend — mits je de bespaarde omzettingsverliezen doorrekent naar een TVT van vijf tot vijftien jaar."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Gelijkspanningsnetten (DC-Netten) Fiscaal Beoordelen",
                    "subheading": "Waar bespaarde AC/DC-conversieverliezen wel en niet passen",
                    "items": [
                        {"label": "DC-bus PV ↔ Batterij", "value": "Check 251118 / 260101", "note": "Noodzakelijke directe DC-koppeling tussen opwek, omvormer en accu.", "tone": "success"},
                        {"label": "Gelijkstroommotoren (DC)", "value": "Toelichting 220602", "note": "Energielijst verwijst bij DC-motoren expliciet naar generieke code 320000/420000.", "tone": "primary"},
                        {"label": "Bedrijfs-DC-net in hal/kas", "value": "320000 / 420000 toets", "note": "Alleen haalbaar als bespaarde omzettings-kWh de TVT op 5–15 jaar zetten.", "tone": "warning"},
                        {"label": "DC-snellader zelf", "value": "SPRILA-traject", "note": "De laadpaal aan het eind van de DC-bus valt onder SPRILA, niet EIA.", "tone": "error"}
                    ],
                    "callout": "Laat een erkend elektrotechnisch bureau de vermeden kWh-conversieverliezen vóór opdracht kwantificeren."
                }
            },
            {
                "title": "4. Rekencase: Laadplein + Batterij + Power-to-Heat",
                "durationSec": 75,
                "citation": "RVO SPRILA 2026; Energielijst 2026 codes 260101 & 260301",
                "spokenText": (
                    "Kijk hoe een slimme subsidieadviseur een totaalproject van vijfhonderdvijftigduizend euro voor een transportbedrijf opknipt. De vier "
                    "DC-snelladers, verzwaring van het laadplein en de bijbehorende civiele graafwerken ter waarde van tweehonderdvijftigduizend euro "
                    "gaan vóór opdrachtverlening de SPRILA-aanvraag in. De losse containerbatterij van vierhonderd kilowatt en achthonderd kilowattuur "
                    "ter waarde van driehonderdduizend euro wordt met een aparte opdrachtbevestiging besteld, inclusief onbalans-optimalisatiesoftware "
                    "voor de deelmarkt. Op die driehonderdduizend euro claimt de klant binnen drie maanden ná bestelling veertig procent EIA onder code "
                    "tweehonderdzestig-één-nul-één: dat levert dertigduizend negenhonderdzestig euro netto op, bovenop SPRILA!"
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekencase: Combinatie SPRILA (Laders) + EIA 260101 (Batterij)",
                    "subheading": "Optimale regelingssplitsing bij een €550.000 e-truck laadplein",
                    "items": [
                        {"label": "DC-snelladers & laadinfra", "value": "€250.000 → SPRILA", "note": "Vóór opdracht aanvragen; 0% EIA op laadpalen zelf.", "tone": "neutral"},
                        {"label": "400 kW / 800 kWh accu + EMS", "value": "€300.000 → EIA 260101", "note": "Aparte order + deelmarkt-EMS → 40% EIA = €120.000 aftrek.", "tone": "primary"},
                        {"label": "Netto EIA-voordeel (25,8% Vpb)", "value": "€30.960 netto", "note": "Indien geen SPRILA-batterijsubsidie is benut op dezelfde accu.", "tone": "success"},
                        {"label": "Samenloop-correctie check", "value": "Aftrek bij SPRILA-accu", "note": "Wel SPRILA op de accu? Breng definitieve SPRILA-bijdrage in mindering.", "tone": "warning"}
                    ],
                    "callout": "Aparte opdrachtbevestigingen en aparte facturen voor laders vs. batterij voorkomen eindeloze RVO-discussies."
                }
            },
            {
                "title": "5. Valkuilen bij Timing & Samenloop",
                "durationSec": 75,
                "citation": "Brochure EIA 2026 §1.4; RVO SPRILA Voorwaarden",
                "spokenText": (
                    "Pas op voor drie grote valkuilen rondom laadpleinen en EMS. Ten eerste de tegengestelde klokken: voor SPRILA mag de klant nog géén "
                    "onherroepelijke verplichting zijn aangegaan vóór de aanvraag, terwijl je voor EIA juist pas kunt melden ná de besteldatum! Wie het "
                    "hele pakket op één dag tekent zonder SPRILA aan te vragen, verliest SPRILA meteen. Ten tweede: meenemen van verzwaring van de "
                    "laadpaalaansluiting in de EIA-aanvraag als er geen 251102, 251118 of 260101 aan hangt. En ten derde: SaaS-maandabonnementen voor "
                    "slim laden opvoeren als investeringskosten, terwijl alleen geactiveerde aanschafkosten meetellen."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "3 Fatale Fouten bij Laadpleinen & Slim Energiemanagement",
                    "subheading": "Bewaak het verschil tussen 'vóór opdracht' (SPRILA) en 'ná opdracht' (EIA)",
                    "items": [
                        {"label": "Fout 1 · Tegengestelde klok", "value": "Order getekend vóór SPRILA", "note": "SPRILA vereist aanvraag vóór verplichting; EIA binnen 3 maanden ná opdracht.", "tone": "error"},
                        {"label": "Fout 2 · SaaS-licenties melden", "value": "Maandelijkse EMS-fee", "note": "Lopende software-abonnementen zijn exploitatiekosten en nooit subsidiabel onder EIA.", "tone": "warning"},
                        {"label": "Fout 3 · Backoffice & betaalzuil", "value": "Verkeerde EMS-posten", "note": "Laadpasverwerking en parkeerbeheer worden bij controle altijd geschrapt.", "tone": "error"}
                    ],
                    "callout": "Houd de gouden kalender aan: eerst SPRILA indienen → daarna opdracht tekenen → binnen 3 mnd EIA melden."
                }
            },
            {
                "title": "6. Adviesworkflow Laadinfra, DC & EMS",
                "durationSec": 80,
                "citation": "Subvention Adviesprotocol Energie-Infra 2026",
                "spokenText": (
                    "Tot slot jouw adviesprotocol wanneer een klant zegt: 'We gaan ons terrein elektrificeren met laadpalen, een batterij en slim energiebeheer.' "
                    "Stap één: teken nog niets voordat de SPRILA- of SPULA-check op de laadinfra is afgerond. Stap twee: haal uit het totaalontwerp de "
                    "EIA-kandidaten naar voren, namelijk de batterij onder tweehonderdzestig-één-nul-één of tweehonderdeenenvijftig-elf-achtien, eventuele "
                    "zon-PV onder tweehonderdeenenvijftig-elf-nul-twee, en waar relevant Power-to-Heat onder tweehonderdzestig-drie-nul-één. Stap drie: "
                    "split offertes per bedrijfsmiddel inclusief de exacte deelmarkt-optimalisatiesoftware. En stap vier: leg zowel SPRILA-aftrek als "
                    "drie-maanden EIA-deadlines vast in het CRM."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappenplan Elektrificatie Terrein & Laadplein",
                    "subheading": "Maximale benutting van SPRILA, EIA 260101/251118 en KIA",
                    "items": [
                        {"label": "1. Stop-teken vóór order", "value": "Eerst SPRILA / SPULA", "note": "Voorkom verlies van directe laadinfra-subsidie door te vroeg tekenen.", "tone": "error"},
                        {"label": "2. Opslag & Opwek splitsen", "value": "251102 + 251118 / 260101", "note": "Zet batterij en PV op aparte orderregels met duidelijke specificaties.", "tone": "primary"},
                        {"label": "3. EMS & DC-scope toetsen", "value": "Voetnoot 14 / TVT-bewijs", "note": "Alleen deelmarkt-EMS of bewezen conversie-besparing opnemen.", "tone": "success"},
                        {"label": "4. Samenloop & Melding", "value": "Subsidie-aftrek + 3 mnd", "note": "Verreken eventuele investeringssubsidie op accu en meld op tijd.", "tone": "neutral"}
                    ],
                    "callout": "Goed gescheiden opdrachtbevestigingen maken het combineren van SPRILA en EIA probleemloos."
                }
            }
        ],
        "quiz": [
            {
                "question": "Een bedrijf installeert 10 zakelijke AC-laadpalen op het parkeerterrein (€35.000). Onder welke code van de Energielijst 2026 vallen deze standaard laadpalen?",
                "options": [
                    "Onder code 260101 (Energiebalancering)",
                    "Onder generieke code 310000 (Bedrijfsgebouwen)",
                    "Standaard laadpalen staan niet op de Energielijst 2026; hiervoor zijn o.a. SPRILA/SPULA en eventueel KIA bestemd"
                ],
                "correct": 2,
                "explanation": "Laadpalen en laadpleinen staan niet als bedrijfsmiddel op de Energielijst 2026 en besparen zelf geen energie in gebouw/proces. Voor laadinfra bestaan subsidies als SPRILA en SPULA.",
                "citation": "Energielijst 2026; Sollo / RVO SPRILA"
            },
            {
                "question": "Wanneer komt een Energy Management System (EMS) wél in aanmerking binnen een EIA-aanvraag onder codes 260101, 260201 of 260301?",
                "options": [
                    "Altijd, ook als het alleen een energie-inzichtdashboard of laadpas-facturatiesysteem is",
                    "Als optimalisatiesoftware (voetnoot 14) die de koppeling met één of meer elektrische deelmarkten tot stand brengt en het bedrijfsmiddel automatisch aanstuurt",
                    "Ook als het gaat om maandelijkse SaaS-abonnementskosten na ingebruikname"
                ],
                "correct": 1,
                "explanation": "Volgens voetnoot 14 van de Energielijst 2026 kwalificeert optimalisatiesoftware die de koppeling met elektrische deelmarkten regelt als onderdeel van codes 260101, 260201 en 260301.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/260301 en /260101"
            },
            {
                "question": "Een transportbedrijf wil zowel SPRILA (voor snelladers) als EIA 260101 (voor de bijbehorende batterij) benutten. Wat is de juiste contractvolgorde?",
                "options": [
                    "Eerst bestellen, dan binnen 3 maanden zowel SPRILA als EIA indienen",
                    "Eerst SPRILA-aanvraag indienen vóór het aangaan van verplichtingen, daarna de opdracht tekenen, en binnen 3 maanden ná opdracht EIA melden",
                    "Eerst EIA melden en een jaar later SPRILA aanvragen"
                ],
                "correct": 1,
                "explanation": "SPRILA vereist dat nog geen verplichting is aangegaan vóór indiening; EIA moet juist achteraf binnen 3 maanden ná de besteldatum worden gemeld.",
                "citation": "RVO SPRILA voorwaarden; Brochure EIA 2026"
            },
            {
                "question": "Hoe kunnen kosten voor een lokaal gelijkspanningsnet (DC-net) of gelijkstroommotoren eventueel voor EIA in aanmerking komen als ze niet onder een specifieke laadcode vallen?",
                "options": [
                    "Als bewezen directe energiebesparing (vermeden AC/DC-conversieverliezen) onder generieke codes 320000/420000 met TVT tussen 5 en 15 jaar, of als directe aansluiting bij 251118/260101",
                    "Nooit, gelijkstroom is verboden op de Energielijst",
                    "Alleen als het netwerk lager is dan 12 Volt"
                ],
                "correct": 0,
                "explanation": "Bijv. de toelichting bij 220602 noemt expliciet dat gelijkstroommotoren via 320000/420000 gemeld kunnen worden; voor een DC-net geldt eveneens de strenge TVT-toets (5–15 jr) of noodzakelijke batterijaansluiting.",
                "citation": "Energielijst 2026, codes 220602 & 320000/420000"
            },
            {
                "question": "Een bedrijf vraagt voor een laadplein-batterij zowel een definitieve investeringssubsidie (bijv. SPRILA/Flex-e) als EIA 260101 aan. Wat gebeurt er met het subsidiebedrag voor de EIA-berekening (voor zover samenloop is toegestaan)?",
                "options": [
                    "Niets, beide percentages worden over 100% van het aankoopbedrag berekend",
                    "De definitief vastgestelde investeringssubsidie wordt in mindering gebracht op de aanschafkosten voor de EIA",
                    "De EIA-aftrek verhoogt naar 50%"
                ],
                "correct": 1,
                "explanation": "Volgens de Brochure EIA 2026 wordt elke definitief vastgestelde investeringssubsidie op hetzelfde bedrijfsmiddel in mindering gebracht op de aanschaf- of voortbrengingskosten.",
                "citation": "Brochure EIA – Energielijst 2026, EIA en subsidies"
            },
            {
                "question": "Waarom valt 'Smart Charging' (het verdelen van beschikbaar laadvermogen over meerdere elektrische auto's) zonder batterij of teruglevering meestal niet onder generieke EIA-code 310000?",
                "options": [
                    "Omdat het laadvermogen te hoog is",
                    "Omdat dynamische vermogensverdeling over laadpalen geen energie bespaart in het gebouw, maar alleen piekbelasting van het laden spreidt",
                    "Omdat auto's op een oneven aantal laadpalen staan"
                ],
                "correct": 1,
                "explanation": "Load balancing verlaagt de totale laad-kWh niet; er treedt geen directe gebouw- of procesenergiebesparing op in de zin van 310000/320000. Alleen een deelmarkt-gekoppelde batterij (260101) of PV-opslag (251118) kwalificeert.",
                "citation": "Energielijst 2026, codes 310000, 260101 & 251118"
            }
        ],
        "onePager": [
            {"title": "Laadpalen ≠ EIA", "body": "Standaard laadpalen en snelladers staan niet op de Energielijst 2026; gebruik hiervoor SPRILA / SPULA en KIA."},
            {"title": "Batterij achter Laadplein", "body": "De stationaire accu achter het laadplein kan wél 40% EIA krijgen via code 260101 (deelmarkt) of 251118 (eigen PV >15 kWp)."},
            {"title": "EMS = Voetnoot 14", "body": "Alleen deelmarkt-optimalisatiesoftware binnen 260101/260201/260301 kwalificeert; laadpas-/factuur-SaaS wordt geschrapt."},
            {"title": "Tegengestelde Deadlines", "body": "SPRILA aanvragen VÓÓR het aangaan van verplichtingen; EIA melden BINNEN 3 maanden NA de besteldatum."},
            {"title": "DC-Netten (Gelijkspanning)", "body": "Alleen als onderdeel van PV/accu-aansluiting of via 320000/420000 mits bewezen conversiewinst (TVT 5–15 jaar)."},
            {"title": "Power-to-Heat (260301)", "body": "Elektrische procesboiler ≥ 100 kWe + optimalisatiesoftware gekoppeld aan elektrische deelmarkt = 40% EIA."},
            {"title": "Subsidie in Mindering", "body": "Definitieve investeringssubsidies op dezelfde accu (Flex-e / SPRILA) verlagen de EIA-grondslag (mits stapeling toegestaan)."},
            {"title": "Offerte Splitsen", "body": "Laat leveranciers laadinfrastructuur, accu, trafo en deelmarkt-EMS strikt op gescheiden factuurregels vastleggen."}
        ]
    }
])

MODULES.extend([
    {
        "id": 25,
        "code": "Module 25",
        "scheme": "EIA",
        "track": "Cat. C–F · Transport, Opslag & Transitie",
        "level": "Specialist",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Cat. F Energietransitie: Waterstof, Biogasopwerking, CCU/CCS & Warmtenetten",
        "durationSec": 510,
        "durationLabel": "8:30",
        "estManualReadMin": 80,
        "teams": ["Industrie", "Agrarisch", "Vastgoed"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026 (versie 05-03-2026), Cat. E/F (codes 260201, 270102, 270104, 270301, 270302, 270404); OWE/VEKI/DEI+ samenloop",
        "legalBasis": "Art. 3.42 Wet IB 2001; Uitvoeringsregeling EIA 2001 (Stcrt. 2025, 43281), Cat. E, F en G",
        "context": {
            "policyWhy": (
                "Categorie F (Energietransitie) en Power-to-Gas (260201) zijn gebouwd voor systeemdoorbraken die het aardgastijdperk beëindigen: "
                "groene waterstofproductie en -opslag, opwerking van ruw biogas naar groengas, CO₂-afvang voor hergebruik (CCU) of permanente opslag (CCS), "
                "CO₂-emissiereductieplannen (270302) en duurzame warmtenetten. Omdat dit miljoeneninvesteringen betreft waar ook grote subsidies "
                "als OWE, SDE++, VEKI en DEI+ op aangrijpen, maakt de specialist het verschil via staatssteunregie en nauwkeurige afbakening."
            ),
            "clientSignals": [
                "\"We bouwen een 2 MW PEM-elektrolyser en hebben ook de OWE-subsidie (hernieuwbare waterstof) aangevraagd\" → Stop-signaal! EIA en OWE sluiten elkaar op grond van de Brochure EIA 2026 uit.",
                "\"We kopen een waterstof-WKK of brandstofcel voor op ons bedrijventerrein\" → Let op Cat. F: brandstofcellen voor waterstof vallen onder 270404, en een WKK op andere brandstof dan waterstof komt niet meer in aanmerking!",
                "\"Onze vergister gaat het ruwe biogas opwerken tot groengas voor invoeding in het gasnet of bio-LNG\" → Toets biogasopwerking en eventuele biogene CO₂-afvang (CCU), én reken vooraf samenloop met SDE++ door.",
                "\"We vangen CO₂ af uit onze rookgassen voor levering aan glastuinbouwkassen (CCU) of transport naar Porthos (CCS)\" → Splits scherp: CCS-afvang onder 270301, CCU onder specifieke afvang/bind-codes en check SDE++.",
                "\"Onze fabriek wil via één overkoepelend CO₂-emissiereductieplan meerdere technieken voor EIA aanmelden\" → Direct code 270302 + Cat. G plan toetsen: ≥20% scope 1+2 reductie t.o.v. 2020, ≥1% per maatregel en plafond €300/ton CO₂/jr!",
                "\"We leggen een nieuw warmtenet aan met een 250 m³ buffervat om industriële restwarmte uit te koppelen\" → Pas op de algemene uitsluiting: warmteopslagvaten > 150 m³ zijn uitgesloten tenzij opgenomen in een specifieke code!"
            ],
            "practiceCases": [
                {
                    "label": "Praktijkcasus A · CO₂-Reductieplan (270302)",
                    "title": "Industriële warmte-integratie en proceselektrificatie via Cat. G Emissiereductieplan",
                    "sector": "Chemie & Procesindustrie (Vpb-tarief 25,8%)",
                    "investment": "€1.400.000 maatregel (bespaart 4.000 ton CO₂/jaar; totaalplan reduceert 32% scope 1+2 t.o.v. 2020)",
                    "calculation": "Plafond 270302 = €300/ton gereduceerde CO₂/jr → 4.000 × €300 = max €1.200.000 subsidiabel → 40% EIA = €480.000 aftrek × 25,8% Vpb",
                    "outcome": "€123.840 netto Vpb-voordeel (en check vooraf of VEKI of DEI+ meer oplevert dan het €300/ton EIA-plafond)."
                },
                {
                    "label": "Praktijkcasus B · Elektrolyser 260201 vs. OWE",
                    "title": "Power-to-Gas elektrolyser (2,5 MW) op bedrijventerrein met netcongestie",
                    "sector": "Energiehub & Waterstofproductie (Vpb-tarief 25,8%)",
                    "investment": "€3.200.000 voor elektrolyser, optimalisatiesoftware (deelmarkt), compressor en waterstofopslag (code 260201)",
                    "calculation": "Zonder OWE-subsidie onder 260201: 40% EIA = €1.280.000 aftrek × 25,8% Vpb = €330.240 netto. Mét OWE: €0 EIA (wettelijk uitgesloten!)",
                    "outcome": "Heldere keuze vooraf voorkomt mislopen van OWE-tender óf dubbele claim-afwijzing; let bij 260201 ook op de deelmarkt-optimalisatiesoftware."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Topvalkuil #1",
                    "title": "EIA stapelen met OWE (waterstof), SDE++ (investeringsdeel) of verkeerde subsidiecombinatie",
                    "risk": "De Brochure EIA 2026 verbiedt samenloop van EIA met OWE (Subsidieregeling opschaling/grootschalige productie volledig hernieuwbare waterstof via elektrolyse). Bij andere investeringssubsidies (VEKI/DEI+/WIS) moet de subsidie in mindering of kan samenloop verboden zijn.",
                    "recovery": "Maak bij elk Cat. F-project een staatssteun- en samenloopmatrix (EIA vs. OWE, SDE++, VEKI, DEI+) vóór ondertekening van de eerste order."
                },
                {
                    "rank": "Topvalkuil #2",
                    "title": "Het €300/ton CO₂-plafond of 20%-drempel van code 270302 over het hoofd zien",
                    "risk": "Onder code 270302 moet het hele emissiereductieplan samen minimaal 20% van de 2020-uitstoot reduceren, iedere losse maatregel ≥ 1% bijdragen en geldt max €300 per jaarlijks gereduceerde ton CO₂ (opwek en CCS tellen niet mee als investering onder 270302!).",
                    "recovery": "Reken het plan en het €300/ton-maximum per afzonderlijke maatregel door en meld maatregelen die onder specifieke codes zonder €300-cap passen liever rechtstreeks."
                },
                {
                    "rank": "Topvalkuil #3",
                    "title": "Fossiele WKK of warmtebuffer > 150 m³ zonder uitzondering melden",
                    "risk": "In Categorie F komt een warmtekrachtinstallatie op een andere brandstof dan waterstof niet in aanmerking, en warmteopslagvaten > 150 m³ zijn algemeen uitgesloten tenzij expliciet in een code toegelaten.",
                    "recovery": "Check bij warmteopslag de maximale vatgrootte (≤150 m³ of specifieke code 260405) en sluit aardgas-WKK's uit van Cat. F."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Transitieroute & code bepalen", "detail": "Kies het juiste spoor: waterstof (260201 / 270404), biogasopwerking, CCU/CCS (270301), reductieplan (270302) of restwarmte/warmtenet."},
                {"step": "2. Subsidie-optimum (EIA vs. VEKI/DEI+/OWE)", "detail": "Vergelijk 10,3% netto EIA met VEKI (30–50%), DEI+ (25–45%), WIS (warmtenetten) en OWE; check onverenigbaarheid en aftrekverplichtingen."},
                {"step": "3. Scope 1/2 en ton-CO₂-plafond rekenen", "detail": "Toets bij 270302 het Cat. G reductieplan op ≥20% totaalreductie (t.o.v. 2020), ≥1% per maatregel en het €300/ton CO₂-investeringsmaximum."},
                {"step": "4. Gefaseerd melden per opdrachtdatum", "detail": "Let op de 270302-toelichting: maatregelen uit één plan worden vaak in fasen besteld — elke bestelling krijgt een eigen 3-maanden meldklok!"}
            ],
            "nlBestPractice": (
                "Bij grote energieprojecten in Categorie F (zoals groengas, CO₂-afvang en warmtenetten) is de EIA zelden het enige instrument aan tafel. "
                "De sterkste advieskantoren starten met een cash-vs-fiscaal matrix: komt de installatie in aanmerking voor DEI+ (Module 81) of VEKI (Module 67) "
                "vóór opdrachtverlening, dan levert directe subsidie vaak 2 tot 4 keer zoveel op als EIA — of combineert men netinfrastructuur slim met EIA."
            ),
            "stackingLinks": [
                {"label": "VEKI: directe capex-subsidie voor CO₂-besparing (Module 67)", "relation": "Alternatief", "targetModuleId": 67},
                {"label": "DEI+: demonstratie & pilot energietransitie (Module 81)", "relation": "Alternatief", "targetModuleId": 81},
                {"label": "Generieke procescode 320000 & 420000 als alternatief naast 270302", "relation": "Combineren", "targetModuleId": 18}
            ]
        },
        "scenes": [
            {
                "title": "1. Categorie F & Energietransitie in 2026",
                "durationSec": 80,
                "citation": "Brochure EIA – Energielijst 2026, Categorie F & code 260201",
                "spokenText": (
                    "Welkom bij deze specialistmodule over Categorie F, Energietransitie. Waar Categorie B draait om efficiëntie binnen bestaande processen, "
                    "ondersteunt Categorie F — samen met Power-to-Gas uit Categorie E — de structurele omschakeling naar een aardgasvrij en CO₂-neutraal "
                    "energiesysteem. We behandelen vier grote pijlers: ten eerste de waterstofketen, van elektrolyse tot brandstofcel; ten tweede "
                    "biogasopwerking naar groengas; ten derde CO₂-afvang voor hergebruik of opslag plus het CO₂-emissiereductieplan; en ten vierde "
                    "duurzame warmtenetten en proceselektrificatie. Bij al deze miljoenenprojecten geldt: staatssteun- en samenloopregie is minstens zo belangrijk als de techniek."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "De 4 Pijlers van Transitie-EIA (Cat. E/F 2026)",
                    "subheading": "Systeemdoorbraken met hoge capex en strikte samenloopregels",
                    "items": [
                        {"label": "Waterstof (H₂)", "value": "260201 / 270404", "note": "Elektrolyser (Power-to-Gas), grondgebonden H₂-opslag & brandstofcel.", "tone": "primary"},
                        {"label": "Biogasopwerking", "value": "Groengas / Bio-LNG", "note": "Opwerken tot aardgaskwaliteit (+ check biogene CO₂-afvang & SDE++).", "tone": "success"},
                        {"label": "CCU / CCS & Plan", "value": "270301 / 270302", "note": "CO₂-afvang voor opslag/benutting & CO₂-emissiereductieplan (€300/ton).", "tone": "warning"},
                        {"label": "Warmtenetten & E-proces", "value": "270102 / 270104", "note": "MVR-stoom, elektrische thermische olie & restwarmte-uitkoppeling.", "tone": "primary"}
                    ],
                    "callout": "Vergelijk altijd vooraf of directe subsidies (VEKI, DEI+, WIS, OWE) beter uitpakken dan 10,3% netto EIA!"
                }
            },
            {
                "title": "2. Waterstof: 260201, 270404 & OWE-Uitsluiting",
                "durationSec": 85,
                "citation": "Energielijst 2026, codes 260201 [W] & 270404 [W]; Brochure EIA OWE-uitsluiting",
                "spokenText": (
                    "Laten we beginnen met waterstof. Onder code tweehonderdzestig-twee-nul-één kwalificeert de conversie van overtollige elektriciteit naar "
                    "waterstof: de elektrolyser, eventuele compressor en opslag, mits uitgerust met de verplichte optimalisatiesoftware gekoppeld aan een "
                    "elektrische deelmarkt. Voor waterstofopslag op land gelden zuiverheids- en drukeisen, en onder code tweehonderdzeventig-vier-nul-vier "
                    "valt het brandstofcelsysteem dat waterstof omzet in elektriciteit. Let op twee harde regels: een WKK-installatie die draait op een andere "
                    "brandstof dan waterstof is uitgesloten in Categorie F. En wie voor elektrolyse gebruikmaakt van de OWE-subsidie, verliest het recht op EIA!"
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Waterstof in EIA 2026: Van Elektrolyse tot Brandstofcel",
                    "subheading": "Strikte eisen aan deelmarktkoppeling, brandstofkeuze en OWE-samenloop",
                    "items": [
                        {"label": "260201 [W] · Power-to-Gas", "value": "Elektrolyser + EMS", "note": "Verplichte optimalisatiesoftware (voetnoot 14) voor deelmarkt-sturing.", "tone": "success"},
                        {"label": "270404 [W] · Brandstofcel H₂", "value": "Waterstof → elektriciteit", "note": "Brandstofcel + evt. reformer; H₂-WKK wel, aardgas-WKK uitgesloten in Cat. F.", "tone": "primary"},
                        {"label": "Grondgebonden H₂-opslag", "value": "Vloeibaar / zuiver H₂-gas", "note": "Specifieke eisen aan zuiverheidsgraad (ISO/druk) van opgeslagen waterstof.", "tone": "neutral"},
                        {"label": "OWE-subsidie samenloop", "value": "EIA uitgesloten!", "note": "Opschaling hernieuwbare waterstof via elektrolyse (OWE) blokkeert EIA.", "tone": "error"}
                    ],
                    "callout": "Middelgrote elektrolysers (< OWE-drempel of buiten OWE-tender) pakken via 260201 direct 40% EIA."
                }
            },
            {
                "title": "3. Biogasopwerking, CCU & CCS (270301)",
                "durationSec": 85,
                "citation": "Brochure EIA – Energielijst 2026, code 270301 [W] & CCU/biogas",
                "spokenText": (
                    "De tweede en derde pijler zijn biogasopwerking en koolstofafvang. Bij agrarische en rioolwatervergisters gaat ruw biogas steeds vaker "
                    "via membraan-, PSA- of aminewassers naar een opwerkinstallatie die groengas op aardgaskwaliteit of bio-LNG produceert. Daarbij komt "
                    "hoogzuivere biogene CO₂ vrij. Voor CO₂-afvang onderscheidt de Energielijst twee werelden: code tweehonderdzeventig-drie-nul-één voor "
                    "permanente opslag onder de grond, dus CCS, en specifieke apparatuur voor afvang en nuttige toepassing, dus CCU — bijvoorbeeld vloeibaar "
                    "gemaakte CO₂ voor bemesting in kassen. Check bij groengas altijd de wisselwerking met SDE plus plus voordat je op de EIA-knop drukt."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Biogasopwerking, CCU en CCS onder EIA 2026",
                    "subheading": "Groengas-invoeding en CO₂-afvang tussen EIA en SDE++",
                    "items": [
                        {"label": "Biogasopwerking → Groengas", "value": "Membraan / PSA / Bio-LNG", "note": "Zuivering van ruw biogas/RWZI-gas naar aardgaskwaliteit of brandstof.", "tone": "success"},
                        {"label": "CCS · Code 270301 [W]", "value": "Afvang permanente opslag", "note": "Compressie, droging & afvanginstallaties gericht op definitieve opslag.", "tone": "primary"},
                        {"label": "CCU · Nuttige toepassing", "value": "CO₂ afvangen / binden", "note": "Biogene of proces-CO₂ opwerken voor glastuinbouw of grondstofchemie.", "tone": "primary"},
                        {"label": "SDE++ & EIA-check", "value": "Regelingstekst leidend", "note": "Toets altijd of de opwerkings- of CCS-SDE-beschikking stapeling uitsluit.", "tone": "warning"}
                    ],
                    "callout": "Bij opwerking van biogas naar groengas zit de hoogste winst vaak in combinatie met biogene CCU voor de tuinbouw."
                }
            },
            {
                "title": "4. CO₂-Emissiereductieplan (270302) & Rekencase",
                "durationSec": 90,
                "citation": "RVO.nl/milieu-en-energielijst-2026/270302; Hoofdstuk G c.",
                "spokenText": (
                    "Een echte specialistenparel is code tweehonderdzeventig-drie-nul-twee: technische voorzieningen voor CO₂-emissiereductie bij bestaande "
                    "inrichtingen op basis van een Cat. G CO₂-emissiereductieplan. Let op de vier rekenregels. Eén: alle maatregelen samen moeten minimaal "
                    "twintig procent scope één en scope twee CO₂ besparen ten opzichte van tweeduizendtwintig. Twee: iedere losse maatregel moet minstens "
                    "één procent bijdragen. Drie: opwek van duurzame energie en CCS tellen wél mee voor het twintigprocentdoel, maar vallen zelf niet "
                    "onder deze code. Vier: het maximum investeringsbedrag is driehonderd euro per jaarlijks bespaarde ton CO₂! In een fabriek die vierduizend "
                    "ton bespaart op een maatregel van één komma vier miljoen, is maximaal één komma twee miljoen subsidiabel: toch bijna honderdvierentwintigduizend euro netto!"
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekencase Code 270302: Emissiereductieplan (€300/ton-Plafond)",
                    "subheading": "Plan haalt 32% scope 1+2 reductie t.o.v. 2020; losse maatregel >1%",
                    "items": [
                        {"label": "Investering maatregel X", "value": "€1.400.000", "note": "Individueel benoemd in het Cat. G CO₂-emissiereductieplan.", "tone": "neutral"},
                        {"label": "CO₂-besparing per jaar", "value": "4.000 ton CO₂/jr", "note": "Plafond 270302 = €300 × 4.000 ton = max €1.200.000 subsidiabel.", "tone": "warning"},
                        {"label": "EIA over gemaximeerde grondslag", "value": "40% × €1,2 mln = €480k", "note": "Let op: opwek & CCS mogen niet onder 270302 gemeld worden.", "tone": "primary"},
                        {"label": "Netto Vpb-besparing (25,8%)", "value": "€123.840 netto", "note": "Plus de kosten voor het opstellen van het plan (Cat. G) zijn apart meldbaar!", "tone": "success"}
                    ],
                    "callout": "Maatregelen uit een 270302-plan hoeven niet tegelijk besteld te worden — maar elke order heeft zijn eigen 3-mnd klok!"
                }
            },
            {
                "title": "5. Warmtenetten, Proceselektrificatie & Valkuilen",
                "durationSec": 85,
                "citation": "Brochure EIA 2026; Energielijst codes 270102, 270104 & warmtenetten",
                "spokenText": (
                    "Tot slot de vierde pijler: warmtenetten en industriële warmte-elektrificatie. Denk aan stoomrecompressie onder tweehonderdzeventig-één-nul-twee, "
                    "elektrische processtoom of thermische olie onder tweehonderdzeventig-één-nul-vier en koppelingen voor restwarmtelevering aan externe warmtenetten. "
                    "Let bij warmtenetten scherp op twee valkuilen uit de Energielijst tweeduizendzesentwintig: ten eerste zijn warmtebuffers of restwarmteopslagvaten "
                    "groter dan honderdvijftig kubieke meter algemeen uitgesloten, tenzij opgenomen in een specifieke code zoals tweehonderdzestig-vier-nul-vijf. "
                    "Ten tweede moet een toegekende investeringssubsidie zoals WIS, VEKI of DEI plus op de aanschafkosten in mindering worden gebracht of kan deze stapeling verbieden."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "3 Grote Valkuilen in Cat. F Transitiedossiers",
                    "subheading": "Staatssteun, buffervaten en gefaseerde bestelmomenten",
                    "items": [
                        {"label": "Valkuil 1 · Buffervat > 150 m³", "value": "Algemeen uitgesloten", "note": "Check altijd het maximale volume of een expliciete uitzonderingscode (bijv. 260405).", "tone": "error"},
                        {"label": "Valkuil 2 · Fout in 270302-scope", "value": "20% / 1% / €300-cap", "note": "Vergeten van 2020-referentiejaar of €300/ton-cap leidt tot forse bijstelling.", "tone": "warning"},
                        {"label": "Valkuil 3 · Vergeten meldingstermijn", "value": "Deelorders uit één plan", "note": "Ook bij een meerjarig 270302-plan loopt voor elke nieuwe order een eigen 3-mnd klok.", "tone": "error"}
                    ],
                    "callout": "De kosten voor het opstellen van het CO₂-emissiereductieplan zelf vallen óók onder de EIA (Hoofdstuk G onder c.)!"
                }
            },
            {
                "title": "6. Integrale Subsidieregie voor Cat. F Projecten",
                "durationSec": 85,
                "citation": "Subvention Academy Staatssteunmatrix 2026 (EIA / VEKI / DEI+ / OWE)",
                "spokenText": (
                    "Hoe adviseer je een directie over zo'n transitieproject? Zet altijd drie scenario's naast elkaar voordat de eerste handtekening wordt gezet. "
                    "Scenario één: volledige EIA onder Categorie F of tweehonderdzestig-twee-nul-één voor tien komma drie procent netto zekerheid zonder tenderonzekerheid. "
                    "Scenario twee: een directe subsidieaanvraag zoals VEKI voor bewezen CO₂-reductie in het MKB of DEI plus voor pilot- en demonstratieprojecten, "
                    "die soms wel dertig tot vijfenveertig procent directe cash oplevert. En scenario drie: een gefaseerde projectstructuur waarbij subsidieloze "
                    "onderdelen op EIA leunen en kernonderdelen via DEI plus of SDE plus plus lopen. Dát is het werk van de echte subsidiestrateeg."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Strategische Regiekaart Energietransitie (Cat. F)",
                    "subheading": "Altijd vooraf de optimale mix tussen fiscaal en cash-subsidies",
                    "items": [
                        {"label": "1. Baseline & Plan", "value": "Cat. G CO₂-plan / Haalbaarheid", "note": "Stel 2020-emissies vast en borg advieskosten onder Cat. G binnen 3 mnd.", "tone": "primary"},
                        {"label": "2. Cash vs. Fiscaal", "value": "VEKI / DEI+ / OWE vs. EIA", "note": "Vergelijk directe subsidie-% met 10,3% EIA en check staatssteun-uitsluitingen.", "tone": "success"},
                        {"label": "3. Codes & Maxima", "value": "260201 / 270301 / 270302", "note": "Toets deelmarktkoppeling, €300/ton-plafond en 150 m³ buffergrens.", "tone": "warning"},
                        {"label": "4. Deelorder-kalender", "value": "3 maanden per verplichting", "note": "Meld elke deelopdracht uit het transitieplan stipt binnen 3 maanden na order.", "tone": "primary"}
                    ],
                    "callout": "Wie OWE, SDE++, VEKI en DEI+ vóór bestelling naast EIA legt, voorkomt miljoenen aan gemiste steun."
                }
            }
        ],
        "quiz": [
            {
                "question": "Wat gebeurt er als een onderneming voor een waterstof-elektrolyser gebruikmaakt van de OWE-subsidie (Opschaling volledig hernieuwbare waterstofproductie via elektrolyse)?",
                "options": [
                    "De OWE-subsidie wordt verhoogd met 10%",
                    "De installatie komt niet in aanmerking voor Energie-investeringsaftrek (EIA)",
                    "EIA mag nog over 50% van de kosten worden aangevraagd"
                ],
                "correct": 1,
                "explanation": "De Brochure EIA 2026 bepaalt expliciet dat samenloop tussen EIA en de OWE-subsidieregeling voor hernieuwbare waterstofproductie via elektrolyse is uitgesloten.",
                "citation": "Brochure EIA – Energielijst 2026, EIA en OWE"
            },
            {
                "question": "Welke maximale investering komt in aanmerking onder code 270302 (Technische voorzieningen voor CO₂-emissiereductie bij bestaande inrichtingen)?",
                "options": [
                    "€100 per ton gereduceerde CO₂-emissie per jaar",
                    "€300 per ton gereduceerde CO₂-emissie per jaar van de gemelde voorziening",
                    "Er geldt geen maximum per ton CO₂"
                ],
                "correct": 1,
                "explanation": "Code 270302 hanteert een maximum investeringsbedrag van €300 per ton gereduceerde CO₂-emissie per jaar voor de gemelde technische voorziening.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/270302"
            },
            {
                "question": "Aan welke minimale emissiereductie-eisen (t.o.v. 2020) moet een CO₂-emissiereductieplan onder code 270302 voldoen?",
                "options": [
                    "Gezamenlijk ten minste 20% scope 1 en 2 reductie t.o.v. 2020, en elke afzonderlijke voorziening ten minste 1%",
                    "Gezamenlijk ten minste 5% scope 3 reductie",
                    "Alleen scope 1 reductie van minimaal 50%"
                ],
                "correct": 0,
                "explanation": "Code 270302 eist dat het plan gezamenlijk ten minste 20% van de scope 1 en 2 emissie van 2020 reduceert en iedere afzonderlijke voorziening minimaal 1%.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/270302"
            },
            {
                "question": "Mogen duurzame energieopwekking en CCS (CO₂-afvang en -opslag) worden gebruikt om aan het 20%-reductiedoel van het plan bij code 270302 te komen, en mogen ze onder 270302 zelf worden gemeld?",
                "options": [
                    "Ze mogen meetellen voor het 20%-doel én ook onder code 270302 worden gemeld",
                    "Hun bijdrage mag wel meetellen voor het behalen van de 20% emissiereductie, maar de investering zelf komt niet onder code 270302 in aanmerking",
                    "Ze mogen niet meetellen voor het plan en zijn volledig verboden"
                ],
                "correct": 1,
                "explanation": "Volgens de wettekst van 270302 mag de reductiebijdrage van opwek en CCS wel worden meegenomen in het plan, maar komen deze investeringen zelf niet onder code 270302 in aanmerking.",
                "citation": "RVO.nl/milieu-en-energielijst-2026/270302"
            },
            {
                "question": "Wat is volgens de algemene uitsluitingen in de Energielijst 2026 het maximale volume van een warmtebuffer of (rest)warmteopslagvat (tenzij opgenomen in een specifiek omschreven bedrijfsmiddel)?",
                "options": [
                    "Maximaal 50 m³",
                    "Maximaal 150 m³",
                    "Maximaal 1.000 m³"
                ],
                "correct": 1,
                "explanation": "Kosten voor een warmtebuffer of (rest)warmteopslagvat met een inhoud groter dan 150 m³ komen niet in aanmerking, tenzij het vat onderdeel is van een specifiek omschreven bedrijfsmiddel.",
                "citation": "Brochure EIA – Energielijst 2026, Kosten die niet in aanmerking komen"
            },
            {
                "question": "Hoe zit het met warmtekrachtinstallaties (WKK) in Categorie F op de Energielijst 2026?",
                "options": [
                    "Een aardgas-WKK krijgt in Cat. F 40% EIA",
                    "Een WKK gestookt op een brandstof anders dan waterstof komt onder deze categorie niet in aanmerking voor EIA",
                    "Alleen kolen-WKK's zijn uitgesloten"
                ],
                "correct": 1,
                "explanation": "De Energielijst 2026 bepaalt bij Categorie F uitdrukkelijk dat een warmtekrachtinstallatie gestookt op een brandstof anders dan waterstof niet voor EIA in aanmerking komt.",
                "citation": "Brochure EIA – Energielijst 2026, Cat. F"
            }
        ],
        "onePager": [
            {"title": "Waterstof (260201 / 270404)", "body": "Power-to-Gas elektrolyser met deelmarkt-EMS (260201) & brandstofcel op H₂ (270404). WKK mag alleen op H₂."},
            {"title": "OWE-Uitsluiting", "body": "Gebruik van OWE-subsidie voor hernieuwbare waterstofproductie via elektrolyse sluit EIA volledig uit."},
            {"title": "Biogasopwerking & CCU/CCS", "body": "Groengas-opwerking, CCS (270301) en biogene CCU-afvang; let altijd scherp op samenloop met SDE++."},
            {"title": "Code 270302 (CO₂-Plan)", "body": "Min. 20% gezamenlijke scope 1+2 reductie t.o.v. 2020, min. 1% per maatregel, max €300/ton CO₂/jaar."},
            {"title": "Opwek & CCS in 270302", "body": "Mogen wél meegeteld worden voor het 20%-reductiedoel, maar vallen als investering zelf buiten code 270302."},
            {"title": "Gefaseerde Bestellingen", "body": "Onderdelen van één 270302-plan mogen in verschillende jaren worden besteld: voor elke opdracht loopt een 3-mnd klok!"},
            {"title": "Buffervat-Plafond (150 m³)", "body": "Warmtebuffers > 150 m³ zijn uitgesloten tenzij expliciet toegestaan onder een specifieke code (zoals 260405)."},
            {"title": "Staatssteunregie", "body": "Vergelijk altijd vooraf VEKI (Module 67), DEI+ (Module 81) en WIS met 10,3% netto EIA."}
        ]
    },
    {
        "id": 26,
        "code": "Module 26",
        "scheme": "EIA",
        "track": "RVO-Portaal, Bewijslast & Audit",
        "level": "Basis",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "RVO-Portaal Stap-voor-Stap: eHerkenning (eH3), Ketenmachtiging & Besteljaar-keuze",
        "durationSec": 390,
        "durationLabel": "6:30",
        "estManualReadMin": 50,
        "teams": ["Alle teams", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO.nl/subsidies-financiering/eia/ondernemers/aanvragen; Brochure EIA – Energielijst 2026 (§2.1 Digitaal aanvragen)",
        "legalBasis": "Uitvoeringsregeling EIA 2001, art. 3 (elektronische melding); Algemene wet bestuursrecht (Awb) elektronisch verkeer",
        "context": {
            "policyWhy": (
                "Een inhoudelijk perfect EIA-dossier verliest alsnog zijn volledige waarde als het te laat of verkeerd in Mijn RVO wordt ingediend. "
                "De laatste week van een kwartaal of de laatste dagen van de 3-maanden termijn zijn berucht door inlogfouten met eHerkenning, misverstanden "
                "over ketenmachtigingen bij intermediairs, vergeten notificaties van noreply@rvo.nl en het kiezen van het verkeerde jaarformulier. "
                "Deze basismodule maakt elk teamlid en secretariaatsmedewerker 100% foutloos vaardig in het RVO-portaal."
            ),
            "clientSignals": [
                "\"We hebben alleen eHerkenning niveau 1 of DigiD van de directeur\" → Direct regelen: een papieren melding bestaat niet en RVO vereist minimaal eH2+ (kantoorstandaard: eH3) met machtiging 'RVO-diensten op niveau eH2+'.",
                "\"Ik ben intermediair en log met een ketenmachtiging van de klant in om een nieuwe EIA-aanvraag te starten, maar krijg een foutmelding\" → Stop! RVO schrijft voor: gebruik als intermediair voor een *nieuwe* aanvraag uw *eigen* eHerkenningsmiddel en géén ketenmachtiging!",
                "\"We bestellen op 20 december 2026, maar melden pas in februari 2027 — dus ik pak het formulier 2027\" → Fataal risico! Kies in het portaal altijd het formulier van het *besteljaar* (dus EIA 2026).",
                "\"De aanvraag gaat namens onze VOF of maatschap, maar iedere maat wil apart voor zijn eigen aandeel melden\" → Fout: een VOF of maatschap dient één gezamenlijke melding in op naam van het samenwerkingsverband!",
                "\"De adviseur die de aanvraag vorig jaar indiende is uit dienst, en nu hebben we de RVO-vragenbrief gemist\" → Gebruik altijd een algemeen teame-mailadres in het formulier en whitelist noreply@rvo.nl.",
                "\"Er staat 'verzonden' in concept, maar we hebben geen ontvangstbevestiging per mail gehad\" → Alarmerend: pas na definitief verzenden ontvangt u binnen enkele uren een e-mail met referentienummer — check onmiddellijk of het niet in concept is blijven hangen!"
            ],
            "practiceCases": [
                {
                    "label": "Praktijkcasus A · Ketenmachtiging-blokkade op dag 89",
                    "title": "Intermediair krijgt machtigingsfout op laatste dag van de 3-maanden termijn",
                    "sector": "Subsidieadvies & Secretariaat (Bouwklant Vpb 25,8%)",
                    "investment": "€185.000 elektrische warmtepomp (besteld op 12-03-2026; deadline 12-06-2026)",
                    "calculation": "Met ketenmachtiging: blokkade 'U heeft geen machtigingen voor deze dienst'. Herstel met eigen eH3-middel intermediair + klant-KvK = 40% × €185k × 25,8%",
                    "outcome": "€19.092 netto EIA-voordeel gered vóór middernacht door direct over te schakelen op eigen kantoor-eHerkenning."
                },
                {
                    "label": "Praktijkcasus B · VOF & Besteljaar-keuze",
                    "title": "Gezamenlijke melding voor een VOF die in december bestelt en in Q1 meldt",
                    "sector": "Agrarische VOF (2 vennoten, IB-tarief)",
                    "investment": "€68.000 melkvoorkoeler/WTW (220216), opdracht getekend op 18-12-2026, gemeld op 10-02-2027",
                    "calculation": "Één gezamenlijke melding op KvK van de VOF + keuze voor formulier 'EIA 2026' (40% = €27.200 aftrek verdeeld over de vennoten naar winstverdeling)",
                    "outcome": "Geen afwijzing op gesplitste privé-aanvragen en juiste toepassing van de 2026-Energielijst."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Topvalkuil #1",
                    "title": "Als intermediair een nieuwe EIA-aanvraag willen doen met een ketenmachtiging",
                    "risk": "Op de RVO-aanvraagpagina staat het letterlijk: 'Bent u een intermediair? Gebruik uw eigen eHerkenningsmiddel voor een nieuwe aanvraag en geen ketenmachtiging.' Ketenmachtigingen leveren bij nieuwe aanvragen toegangsblokkades op.",
                    "recovery": "Log voor nieuwe meldingen in met het eigen eHerkenningsmiddel van het advieskantoor (eH2+/eH3), voer het KvK-nummer van de ondernemer in en archiveer de getekende klantvolmacht."
                },
                {
                    "rank": "Topvalkuil #2",
                    "title": "Verkeerd aanvraagjaar kiezen bij melding in Q1 na decemberbestelling",
                    "risk": "Wie in januari–maart 2027 een order uit december 2026 meldt op het formulier 'EIA 2027', toetst aan een verkeerde Energielijst en kan na afloop van de 3 maanden het besteljaar niet meer corrigeren.",
                    "recovery": "Controleer tweemaal vóór invullen: het jaar op het RVO-formulier moet exact gelijk zijn aan het kalenderjaar van de besteldatum (of kwartaal van voortbrengingskosten)."
                },
                {
                    "rank": "Topvalkuil #3",
                    "title": "Persoonlijk e-mailadres opgeven & referentienummer niet vastleggen",
                    "risk": "RVO stuurt geen bijlagen per e-mail, alleen een notificatie van noreply@rvo.nl dat er een bericht of vragenbrief klaarstaat in het portaal. Belandt die mail in de spam of bij een vertrokken medewerker, dan verloopt de reactietermijn.",
                    "recovery": "Gebruik altijd een gedeelde teammailbox (bijv. subsidies@...), zet noreply@rvo.nl op de veilige lijst en sla direct de PDF-bevestiging met referentienummer op."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Toegang & eHerkenning verifiëren", "detail": "Controleer of de indiener beschikt over minimaal eH2+ (bij voorkeur eH3) met de machtiging 'RVO-diensten op niveau eH2+'."},
                {"step": "2. Eigen middel vs. klant-login bepalen", "detail": "Logt de ondernemer zelf in (eigen eH2+/eH3) of dient het kantoor als intermediair in (eigen kantoor-eH + klant-KvK, géén ketenmachtiging bij nieuwe aanvraag)?"},
                {"step": "3. Besteljaarformulier & rechtsvorm kiezen", "detail": "Selecteer het aanvraagformulier van het besteljaar (2026) en dien voor een VOF/maatschap één gezamenlijke melding in op samenwerkings-KvK."},
                {"step": "4. Bevestiging & berichtenbox borgen", "detail": "Verifieer binnen enkele uren de ontvangstbevestiging met referentienummer en log dat nummer plus de deadline voor de 8-wekentoets in het CRM."}
            ],
            "nlBestPractice": (
                "Richt op elk subsidiekantoor een vast '4-ogen portaalprotocol' in: medewerker A zet de EIA-aanvraag klaar in Mijn RVO en controleert het "
                "formulierjaar (besteljaar), de code, het bedrag en het algemene teame-mailadres; medewerker B controleert de concept-PDF en bewaart "
                "binnen 24 uur de officiële indieningsbevestiging met referentienummer in het klantdossier."
            ),
            "stackingLinks": [
                {"label": "Dossieropbouw, datasheets & bewijslast vóór indiening", "relation": "Vervolgstap", "targetModuleId": 27},
                {"label": "Omgaan met RVO-vragenbrieven & bezwaarprocedures", "relation": "Vervolgstap", "targetModuleId": 29},
                {"label": "Jaarovergang 2026 → 2027: decemberorders & Q1-portaal", "relation": "Combineren", "targetModuleId": 30}
            ]
        },
        "scenes": [
            {
                "title": "1. Alleen Digitaal via Mijn RVO & eHerkenning (eH2+ / eH3)",
                "durationSec": 65,
                "citation": "Brochure EIA 2026, §2.1.1; RVO.nl/eia/ondernemers/aanvragen",
                "spokenText": (
                    "Welkom bij module zesentwintig over het RVO-portaal. Onthoud meteen regel één: EIA melden kan uitsluitend digitaal via het aanvraagportaal "
                    "van RVO; een aanvraag op papier of per e-mail wordt nooit in behandeling genomen. Om in te loggen heb je eHerkenning nodig met minimaal "
                    "betrouwbaarheidsniveau twee-plus én de specifieke machtiging 'RVO-diensten op niveau eH2-plus'. Omdat de Belastingdienst en steeds meer "
                    "overheidsdiensten niveau eH3 vereisen, raden we in de kantoorpraktijk altijd direct eHerkenning niveau drie aan: daarmee zit je voor RVO én fiscaal altijd goed."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Toegang tot het RVO-Portaal (EIA 2026)",
                    "subheading": "Alleen digitale meldingen zijn rechtsgeldig",
                    "items": [
                        {"label": "Minimaal vereist", "value": "eHerkenning eH2+", "note": "Met dienst-machtiging 'RVO-diensten op niveau eH2+'.", "tone": "primary"},
                        {"label": "Kantoorstandaard", "value": "eHerkenning eH3", "note": "Aanbevolen i.v.m. Belastingdienst-portalen en toekomstige normen.", "tone": "success"},
                        {"label": "Papier / E-mail / DigiD", "value": "Niet geaccepteerd", "note": "Zonder geldig eH-middel kun je geen EIA-verzoek indienen.", "tone": "error"},
                        {"label": "Streeftermijn RVO", "value": "~8 weken", "note": "Beslissing volgt normaal binnen 8 weken na digitale ontvangst.", "tone": "neutral"}
                    ],
                    "callout": "Regel eHerkenning (min. eH2+/eH3) direct bij klant-onboarding — aanvraag bij leveranciers duurt vaak 1–2 weken!"
                }
            },
            {
                "title": "2. De Intermediair-Regel: Eigen eH vs. Ketenmachtiging",
                "durationSec": 70,
                "citation": "RVO.nl Stappenplan EIA aanvragen",
                "spokenText": (
                    "Dit is dé gouden portaaltip die talloze last-minute crises voorkomt. Op de officiële RVO-pagina voor EIA-aanvragen staat een waarschuwing "
                    "die veel junior-adviseurs missen: 'Bent u een intermediair? Gebruik uw eigen eHerkenningsmiddel voor een nieuwe aanvraag en géén ketenmachtiging.' "
                    "Wat betekent dat praktisch? Als advieskantoor log je bij het starten van een nieuwe EIA-melding gewoon in met je eigen kantoor-eHerkenning. "
                    "Binnen het formulier geef je vervolgens aan dat je namens een klant aanvraagt en vul je het KvK-nummer van de klant in — met natuurlijk een "
                    "getekende machtiging in je eigen dossier. Krijg je de foutmelding 'geen machtigingen voor deze dienst', dan ben je vaak met een ketenmachtiging ingelogd."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Intermediairs in Mijn RVO: Eigen eH vs. Ketenmachtiging",
                    "subheading": "Voorkom de beruchte machtigingsblokkade op dag 89",
                    "items": [
                        {"label": "Nieuwe EIA-aanvraag (intermediair)", "value": "Eigen eH-middel!", "note": "Log in met eigen kantoor-eH (eH2+/eH3) en vul klant-KvK in — GEEN ketenmachtiging.", "tone": "success"},
                        {"label": "Inloggen met ketenmachtiging", "value": "Vaak foutmelding", "note": "RVO waarschuwt expliciet tegen ketenmachtiging bij een nieuwe aanvraag.", "tone": "error"},
                        {"label": "Ondernemer dient zelf in", "value": "Eigen eH2+ / eH3", "note": "Bedrijfsbestuurder of gemachtigde medewerker op KvK-niveau van onderneming.", "tone": "primary"},
                        {"label": "Beheren na indiening", "value": "Referentienummer", "note": "Via 'Aanvraag beheren' + referentienummer zie je status en vragenbrieven.", "tone": "neutral"}
                    ],
                    "callout": "Zorg dat elke adviseur op het kantoor een eigen eH3-bevoegdheid op naam van het advieskantoor heeft!"
                }
            },
            {
                "title": "3. Besteljaar-Keuze, VOF & Maatschappen",
                "durationSec": 65,
                "citation": "Brochure EIA 2026, Maatschappen/VOF & Besteljaar",
                "spokenText": (
                    "In het startscherm van het aanvraagformulier liggen twee klassieke fouten op de loer. Ten eerste de besteljaar-keuze: je moet in het portaal "
                    "altijd het formulier kiezen van het kalenderjaar waarin de bestelling of koopovereenkomst is getekend — dus niet het jaar waarin de "
                    "machine geleverd wordt en ook niet het jaar waarin je het formulier invult! Bestel je op drieëntwintig december tweeduizendzesentwintig en "
                    "meld je in februari tweeduizendzevenentwintig, dan pak je het formulier EIA tweeduizendzesentwintig. Ten tweede bij een VOF of maatschap: "
                    "daar doe je één gezamenlijke melding namens het samenwerkingsverband, nooit losse meldingen per vennoot."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Cruciale Formulierkeuzes: Besteljaar & Rechtsvorm",
                    "subheading": "Twee klikken die over goed- of afkeuring beslissen",
                    "items": [
                        {"label": "Formulierjaar kiezen", "value": "Altijd Besteljaar!", "note": "Dec 2026 besteld + Feb 2027 gemeld = verplicht formulier 'EIA 2026'.", "tone": "primary"},
                        {"label": "Voortbrengingskosten", "value": "Jaar van kostenmaken", "note": "Eigen bouw? Kies het jaar waarin de kwartaalkosten gemaakt zijn.", "tone": "neutral"},
                        {"label": "VOF / Maatschap", "value": "1 Gezamenlijke melding", "note": "Op KvK van de VOF/maatschap; iedere maat claimt zijn winstaandeel in IB.", "tone": "success"},
                        {"label": "2026 Samentelbepaling", "value": "Max €153 mln totaal", "note": "Eigen onderneming + aandeel in VOF/maatschap tellen sinds 2026 samen voor €153 mln.", "tone": "warning"}
                    ],
                    "callout": "Dubbelcheck vóór verzenden altijd of het juiste kalenderjaar bovenaan het RVO-portaalformulier staat."
                }
            },
            {
                "title": "4. Praktijkcase: Intermediair redt Deadline op Dag 89",
                "durationSec": 65,
                "citation": "RVO.nl Stappenplan EIA aanvragen; Belastingdienst Vpb 25,8%",
                "spokenText": (
                    "Even een realistisch scenario van de werkvloer. Op twaalf maart tekent een bouwondernemer een order voor een elektrische warmtepomp "
                    "van honderdvijfentachtigduizend euro. Op twaalf juni — precies dag negentig van de termijn — probeert de adviseur om vier uur 's middags "
                    "in te dienen met een ketenmachtiging en krijgt direct een rode foutmelding: geen geldige machtigingen voor deze dienst. Paniek op "
                    "kantoor! De senior adviseur herkent de RVO-regel meteen: uitloggen, opnieuw inloggen met het eigen kantoor-eHerkenningsmiddel op niveau eH3, "
                    "KvK-nummer van de bouwondernemer invullen, code selecteren en verzenden vóór middernacht. Resultaat: negentienduizend tweeennegentig euro netto voordeel gered!"
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Reddingsoperatie Dag 89: Ketenmachtiging → Eigen eH3",
                    "subheading": "Waarom kennis van het RVO-portaal direct €19.092 oplevert",
                    "items": [
                        {"label": "Orderdatum warmtepomp", "value": "12 maart 2026", "note": "Fatale 3-maanden einddatum: 12 juni 2026 (23:59 uur).", "tone": "warning"},
                        {"label": "Poging 1 (Ketenmachtiging)", "value": "Blokkade in Mijn RVO", "note": "'Geen machtigingen voor deze dienst' bij opstarten nieuwe aanvraag.", "tone": "error"},
                        {"label": "Herstel (Eigen kantoor-eH3)", "value": "Ingediend op 12-06-2026", "note": "Inloggen met eigen intermediair-eH3 + klant-KvK → ontvangstbevestiging!", "tone": "success"},
                        {"label": "Gered EIA-voordeel (25,8%)", "value": "€19.092 netto", "note": "40% × €185.000 = €74.000 aftrek × 25,8% Vpb.", "tone": "primary"}
                    ],
                    "callout": "Test je kantoor-eHerkenning nooit pas op dag 89; dien uiterlijk in week 10 in!"
                }
            },
            {
                "title": "5. Berichtenbox, noreply@rvo.nl & Concept-Valkuilen",
                "durationSec": 65,
                "citation": "RVO.nl Na uw aanvraag; Brochure EIA 2026",
                "spokenText": (
                    "Na het invullen drukken mensen soms op 'Opslaan als concept' in plaats van definitief 'Verzenden', of ze zien een ontvangstbevestiging "
                    "over het hoofd. Zodra je écht hebt ingediend, stuurt RVO binnen enkele uren een e-mail met een uniek referentienummer. Krijg je geen "
                    "mail? Check dan meteen of de aanvraag niet in concept is blijven staan! En let op het officiële advies van RVO zelf: vul een algemeen "
                    "e-mailadres in waar meerdere collega's bij kunnen, en markeer noreply-apestaartje-rvo-punt-nl als betrouwbaar afzenderadres, zodat "
                    "een vragenbrief of beslissing nooit ongelezen in een persoonlijke spamfolder verdwijnt."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "3 Portaalvalkuilen Ná het Invullen",
                    "subheading": "Waarom verzending en berichtenbox-monitoring essentieel zijn",
                    "items": [
                        {"label": "Valkuil 1 · Blijven hangen in concept", "value": "Geen indiening = te laat!", "note": "Alleen een ontvangen referentienummer per mail bewijst tijdige indiening.", "tone": "error"},
                        {"label": "Valkuil 2 · Persoonlijk mailadres", "value": "Ziekte / uitdiensttreding", "note": "Gebruik altijd een algemene teammailbox (subsidies@...) met meerdere lezers.", "tone": "warning"},
                        {"label": "Valkuil 3 · Spamfilter blokkeert RVO", "value": "Gemiste vragenbrief", "note": "Whitelist noreply@rvo.nl; berichten staan alleen in het portaal, niet in de mailtekst!", "tone": "error"}
                    ],
                    "callout": "Geen bevestigingsmail met referentienummer binnen 4 uur? Direct inloggen in Mijn RVO en status checken!"
                }
            },
            {
                "title": "6. Standaard Portaal-SOP voor Elk Kantoor",
                "durationSec": 60,
                "citation": "Subvention Academy Secretariaat & Adviesprotocol 2026",
                "spokenText": (
                    "Laten we deze basismodule afsluiten met de vaste vierstaps-werkwijze voor jouw kantoor en secretariaat. Stap één: controleer bij nieuwe "
                    "klanten in week één meteen of eigen eHerkenning niveau twee-plus of drie actief is. Stap twee: gebruik als intermediair bij elke nieuwe "
                    "aanvraag altijd je eigen eHerkenning en selecteer het besteljaarformulier. Stap drie: vul de gezamenlijke teammailbox in en voer de "
                    "juiste code, omschrijving en gesplitste kosten in. En stap vier: download direct het indieningsbewijs, noteer het referentienummer "
                    "in het CRM en plan na acht weken een check in voor de EIA-verklaring."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Portaal-SOP: In 4 Stappen Foutloos Indienen",
                    "subheading": "Van login tot archiefdossier met referentienummer",
                    "items": [
                        {"label": "1. Login & Machtiging", "value": "Eigen kantoor-eH3", "note": "Geen ketenmachtiging bij nieuwe aanvraag; bewaar getekende volmacht in dossier.", "tone": "primary"},
                        {"label": "2. Jaar & Rechtsvorm", "value": "Besteljaar + VOF/B.V.", "note": "Kies het formulier van het besteljaar en dien als VOF 1 gezamenlijke melding in.", "tone": "success"},
                        {"label": "3. Mailbox & Verzendcheck", "value": "Teammadres + ref.nr.", "note": "Whitelist noreply@rvo.nl en bevestig verzending via ontvangstbevestiging.", "tone": "warning"},
                        {"label": "4. CRM-opvolging", "value": "8-weken RVO-klok", "note": "Archiveer de ingediende PDF en controleer portaalstatus vóór week 8.", "tone": "primary"}
                    ],
                    "callout": "Een strak portaalprotocol voorkomt 100% van alle vormfouten en termijnoverschrijdingen."
                }
            }
        ],
        "quiz": [
            {
                "question": "Welk minimaal eHerkenningsniveau (en machtiging) vereist RVO voor het digitaal indienen van een EIA-aanvraag?",
                "options": [
                    "DigiD met sms-controle",
                    "eHerkenning niveau 1",
                    "Minimaal eHerkenning niveau 2+ (eH2+) met machtiging 'RVO-diensten op niveau eH2+' (in de praktijk vaak eH3)"
                ],
                "correct": 2,
                "explanation": "RVO vereist voor EIA-aanvragen minimaal eHerkenning niveau 2+ met de machtiging RVO-diensten op niveau eH2+. Veel kantoren gebruiken standaard eH3 zodat ze ook bij de Belastingdienst terechtkunnen.",
                "citation": "RVO.nl/subsidies-financiering/eia/ondernemers"
            },
            {
                "question": "Wat schrijft RVO voor aan een intermediair (subsidieadviseur of accountant) die een NIEUWE EIA-aanvraag namens een klant indient?",
                "options": [
                    "Verplicht een ketenmachtiging van de klant gebruiken bij het starten van de nieuwe aanvraag",
                    "Het eigen eHerkenningsmiddel van de intermediair gebruiken voor de nieuwe aanvraag en geen ketenmachtiging",
                    "De aanvraag per aangetekende brief op papier opsturen"
                ],
                "correct": 1,
                "explanation": "Het officiële stappenplan van RVO bepaalt uitdrukkelijk: 'Bent u een intermediair? Gebruik uw eigen eHerkenningsmiddel voor een nieuwe aanvraag en geen ketenmachtiging.'",
                "citation": "RVO.nl/subsidies-financiering/eia/ondernemers/aanvragen"
            },
            {
                "question": "Een bedrijf bestelt op 22 december 2026 een machine en meldt deze op 12 februari 2027 digitaal bij RVO. Welk aanvraagformulier moet in het portaal worden gekozen?",
                "options": [
                    "Het formulier EIA 2027 (want het is februari 2027)",
                    "Het formulier EIA 2026 (want de besteldatum bepaalt het formulierjaar en de toepasselijke Energielijst)",
                    "Het maakt niet uit welk jaarformulier je kiest"
                ],
                "correct": 1,
                "explanation": "In het RVO-portaal kiest u altijd het aanvraagformulier van het jaar waarin de investering is besteld (de koopovereenkomst is getekend): in dit geval dus EIA 2026.",
                "citation": "Brochure EIA 2026; RVO.nl/eia"
            },
            {
                "question": "Hoe moet een Vennootschap onder Firma (VOF) met drie vennoten een energie-investering voor de EIA bij RVO melden?",
                "options": [
                    "Iedere vennoot dient afzonderlijk voor zijn 1/3-aandeel een melding in op zijn privé-BSN/eHerkenning",
                    "De VOF dient één gezamenlijke melding in op naam van het samenwerkingsverband",
                    "Een VOF komt niet in aanmerking voor EIA"
                ],
                "correct": 1,
                "explanation": "Bij samenwerkingsverbanden zoals een VOF of maatschap wordt één gezamenlijke melding bij RVO ingestuurd op naam van het samenwerkingsverband.",
                "citation": "Brochure EIA – Energielijst 2026, Maatschappen en firma's"
            },
            {
                "question": "Waarom adviseert RVO nadrukkelijk om een algemeen e-mailadres in de aanvraag in te vullen en noreply@rvo.nl op de veilige lijst te zetten?",
                "options": [
                    "Omdat RVO fysieke post alleen op algemene mailadressen verwerkt",
                    "Omdat notificaties over vragenbrieven en beslissingen in het portaal via noreply@rvo.nl komen en anders in een spambox of bij één afwezige medewerker onopgemerkt blijven",
                    "Omdat persoonlijke mailadressen technisch geblokkeerd zijn"
                ],
                "correct": 1,
                "explanation": "Als een bericht (bijv. vragenbrief met korte termijn) klaarstaat in het portaal, verstuurt noreply@rvo.nl enkel een notificatiemail. Een algemene inbox met meerdere lezers voorkomt gemiste deadlines.",
                "citation": "RVO.nl/subsidies-financiering/eia/ondernemers/aanvragen"
            },
            {
                "question": "Hoe weet je na het klikken in Mijn RVO zeker dat een EIA-aanvraag daadwerkelijk is ingediend en niet als concept is blijven staan?",
                "options": [
                    "Alleen door het afsluiten van de browser",
                    "Je ontvangt binnen enkele uren per e-mail een officiële ontvangstbevestiging met een referentienummer",
                    "RVO belt binnen een dag ter bevestiging"
                ],
                "correct": 1,
                "explanation": "Kort na verzending stuurt RVO een ontvangstbevestiging per e-mail met een referentienummer. Ontbreekt die e-mail na enkele uren, controleer dan direct of het formulier nog in concept staat.",
                "citation": "RVO.nl/subsidies-financiering/eia/ondernemers/aanvragen"
            }
        ],
        "onePager": [
            {"title": "Alleen Digitaal (Mijn RVO)", "body": "Papieren of gemailde aanvragen worden niet geaccepteerd; altijd via het digitale RVO-portaal melden."},
            {"title": "eHerkenning eH2+ / eH3", "body": "Wettelijk minimum is eH2+ ('RVO-diensten op niveau eH2+'); kantoorstandaard is eH3 i.v.m. Belastingdienst."},
            {"title": "Intermediair = Eigen eH", "body": "Gebruik voor een *nieuwe* EIA-aanvraag uw eigen kantoor-eH en klant-KvK — GEEN ketenmachtiging!"},
            {"title": "Besteljaar = Formulierjaar", "body": "Kies altijd het aanvraagformulier van het jaar van opdrachtbevestiging (bijv. dec 2026 order = formulier 2026)."},
            {"title": "VOF & Maatschap", "body": "Dien één gezamenlijke melding in namens het samenwerkingsverband (let op 2026 samentelling voor €153 mln)."},
            {"title": "Algemene Teammailbox", "body": "Vul een gedeeld teame-mailadres in en whitelist noreply@rvo.nl zodat portalnotificaties nooit verdwijnen."},
            {"title": "Referentienummer Check", "body": "Binnen enkele uren moet een mail met referentienummer binnenkomen; geen mail = check conceptstatus!"},
            {"title": "8-Weken Beslistermijn", "body": "RVO geeft doorgaans binnen 8 weken de EIA-verklaring (of stuurt tussentijds een vragenbrief via portaal)."}
        ]
    },
    {
        "id": 27,
        "code": "Module 27",
        "scheme": "EIA",
        "track": "RVO-Portaal, Bewijslast & Audit",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Dossieropbouw & Bewijslast: Datasheets, Offerte, Opdrachtbevestiging & Technische Toets",
        "durationSec": 450,
        "durationLabel": "7:30",
        "estManualReadMin": 60,
        "teams": ["Alle teams", "Secretariaat", "Industrie", "Vastgoed"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026 (§1 & §2); RVO.nl EIA controle; Belastingdienst Beoordeling aangifte",
        "legalBasis": "Art. 3.42 & 3.45 Wet IB 2001; Uitvoeringsregeling EIA 2001; Algemene wet inzake rijksbelastingen (AWR) administratieplicht",
        "context": {
            "policyWhy": (
                "Een EIA-verklaring van RVO is pas de helft van het spel. RVO controleert zowel bij binnenkomst als steekproefsgewijs of de techniek "
                "tot op de letter voldoet aan de Energielijst, en vervolgens toetst de inspecteur van de Belastingdienst bij de definitieve aanslag IB/Vpb "
                "de boekhouding: besteldatum, betalingsdatum, ingebruikname, subsidies, nieuwe staat en interne winstopslagen. Een waterdicht auditdossier "
                "voorkomt zowel technische afwijzing door RVO als pijnlijke fiscale correcties jaren later."
            ),
            "clientSignals": [
                "\"We hebben alleen een ongetekende offerte van de leverancier en een aanbetalingsfactuur van drie maanden later\" → Alarm! Zonder bewijs van de exacte verplichtingendatum (opdrachtbevestiging, mailakkoord of betaling) kan RVO of de fiscus de tijdigheid betwisten.",
                "\"De offerte bevat één totaalbedrag voor installatie, sloopwerk, 5 jaar onderhoud en nieuwe vloer\" → Direct laten uitsplitsen! Onderhoud, grond, sloop en algemene bouwkosten zijn verboden in de EIA-grondslag.",
                "\"Onze werk-BV koopt de machine via onze eigen zuster-BV binnen dezelfde fiscale eenheid met 15% projectopslag\" → Let op de Brochure EIA 2026: opslagen voor winst en risico binnen een fiscale eenheid komen NIET in aanmerking!",
                "\"We bouwen de installatie zelf met eigen monteurs en componenten uit ons magazijn\" → Schakel over op voortbrengingskosten! Leg uren en magazijnbonnen per kwartaal vast — en let op de vervroegde termijn bij ingebruikname in datzelfde kwartaal!",
                "\"De machine is besteld met 20 weken levertijd, maar de leverancier levert een demo-apparaat dat 2 maanden op een beurs draaide\" → Fataal risico: alleen nieuwe, niet eerder gebruikte bedrijfsmiddelen kwalificeren voor EIA!",
                "\"RVO geeft toch de EIA-verklaring af? Dan kan de Belastingdienst het bedrag niet meer afkeuren\" → Misvatting! RVO toetst techniek en tijdigheid; de Belastingdienst toetst betaling, ingebruikname, ondernemerschap en boekhouding."
            ],
            "practiceCases": [
                {
                    "label": "Praktijkcasus A · Fiscale eenheid & onderhoud",
                    "title": "Uitsplitsing van interne winstopslag en meerjarig servicecontract uit installatie-order",
                    "sector": "Fiscale eenheid Vastgoed & Installatietechniek (Vpb 25,8%)",
                    "investment": "€240.000 factuur van zuster-BV binnen fiscale eenheid (incl. €25.000 interne winst/risico-opslag en €15.000 5-jarig onderhoudscontract)",
                    "calculation": "Zuivere EIA-grondslag = €240.000 − €25.000 (interne opslag) − €15.000 (onderhoud) = €200.000 → 40% EIA = €80.000 × 25,8% Vpb",
                    "outcome": "€20.640 netto Vpb-voordeel dat moeiteloos door zowel RVO- als Belastingdienstcontrole komt."
                },
                {
                    "label": "Praktijkcasus B · Voortbrengingskosten & Ingebruikname",
                    "title": "Eigen bouw van WTW-warmtewisselaarsysteem met versnelde ingebruikname in Q3",
                    "sector": "Machinebouw & Metaal (Vpb 25,8%)",
                    "investment": "€90.000 eigen uren & componenten in Q2 2026 + €50.000 in Q3 2026; ingebruikname midden in Q3 op 20-08-2026",
                    "calculation": "Q2-voortbrengingskosten melden uiterlijk 30-09-2026 (3 mnd na einde Q2). Door ingebruikname op 20-08-2026 moeten Q3-kosten binnen 3 mnd ná ingebruikname (20-11-2026) gemeld worden i.p.v. 31-12-2026!",
                    "outcome": "Volledige €140.000 tijdig gemeld → 40% EIA = €56.000 aftrek → €14.448 netto voordeel veiliggesteld."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Topvalkuil #1",
                    "title": "Mondelinge order of aanbetaling vergeten bij bepalen van de besteldatum",
                    "risk": "Een mondelinge of per e-mail gegeven opdracht (of eerdere aanbetaling) vormt civielrechtelijk al de koopovereenkomst; later een formeel PDF-contract opmaken verschuift de startdatum van de 3-maanden klok níet.",
                    "recovery": "Reconstrueer bij elke intake de allereerste schriftelijke of e-mailbevestiging plus eventuele aanbetalingsdatum en start de 3-maanden telling vanaf dat vroegste moment."
                },
                {
                    "rank": "Topvalkuil #2",
                    "title": "Niet-subsidiabele posten of interne fiscale-eenheidsmarges laten zitten in de hoofdsom",
                    "risk": "Onderhoudscontracten, vergunningsleges, grond, sloop, financieringskosten en interne winst-/risico-opslagen binnen een fiscale eenheid zijn verboden in de grondslag.",
                    "recovery": "Maak in Excel een transparante aansluitingstabel van totaalofferte naar geschoonde EIA-grondslag (per factuurregel herleidbaar)."
                },
                {
                    "rank": "Topvalkuil #3",
                    "title": "Bij voortbrengingskosten uitgaan van kwartaaleinde als het middel al in dat kwartaal draait",
                    "risk": "De hoofdregel voor voortbrengingskosten is 3 maanden na einde kwartaal, MAAR wordt het bedrijfsmiddel in de loop van dat kwartaal in gebruik genomen, dan geldt 3 maanden ná de datum van ingebruikname!",
                    "recovery": "Registreer bij eigen bouw naast kwartaalkosten ook direct de datum van eerste ingebruikname en stel de vroegste van beide deadlines in."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Aankoopbewijs & eerste verplichting checken", "detail": "Verzamel getekende opdrachtbevestiging, koopcontract, e-mailakkoord én bewijs dat het geen gebruikt/demo-bedrijfsmiddel betreft."},
                {"step": "2. Technische bewijsmap samenstellen", "detail": "Bundel fabrikant-datasheets met exacte normwaarden (IE5, R-waarde, kWp, COP, halogeenvrij koudemiddel, EMS-schema, vergunning)."},
                {"step": "3. Kostenbegroting opschonen & aansluiten", "detail": "Verwijder btw (indien verrekenbaar), onderhoud, financiering, grond, leges en interne fiscale-eenheidsmarges; bewaar montage- & aansluitkosten."},
                {"step": "4. Dossier-archivering voor Belastingdienst", "detail": "Archiveer na ontvangst van de RVO-EIA-verklaring ook de facturen, betalingsbewijzen en datum van ingebruikname voor de belastingaangifte."}
            ],
            "nlBestPractice": (
                "Richt in uw adviesdossier standaard één 'Audit-Proof EIA-Index' in met vijf genummerde tabbladen: (1) Verplichtingen & Besteldatum, "
                "(2) Technische Datasheets & Code-toets, (3) Geschoonde Kostenopstelling & Facturen, (4) Vergunningen & Berekeningen (zoals TVT), en "
                "(5) RVO-Bevestiging, EIA-verklaring & Ingebruikname. Bij een controlebezoek of Belastingdienst-vragenbrief is het dossier in vijf minuten leverbaar."
            ),
            "stackingLinks": [
                {"label": "RVO-Portaal: eHerkenning, ketenmachtiging & besteljaar", "relation": "Combineren", "targetModuleId": 26},
                {"label": "Wijzigingen, meerwerk & desinvesteringsbijtelling", "relation": "Vervolgstap", "targetModuleId": 28},
                {"label": "Omgaan met RVO-vragenbrieven & bezwaarprocedures", "relation": "Vervolgstap", "targetModuleId": 29}
            ]
        },
        "scenes": [
            {
                "title": "1. De Tweefasentoets: RVO vs. Belastingdienst",
                "durationSec": 70,
                "citation": "Brochure EIA 2026; RVO.nl EIA aanvragen & Belastingdienst",
                "spokenText": (
                    "Welkom bij module zevenentwintig over dossieropbouw en bewijslast. Een cruciaal inzicht voor elke adviseur is dat de controle op "
                    "de EIA uit twee gescheiden fases bestaat. Fase één ligt bij RVO: binnen circa acht weken controleert RVO technisch en financieel "
                    "of het bedrijfsmiddel op de Energielijst staat, nieuw lijkt en tijdig is gemeld, en geeft dan de EIA-verklaring af. Fase twee ligt "
                    "bij de inspecteur van de Belastingdienst bij het vaststellen van de aanslag IB of Vpb. De inspecteur toetst de boekhouding: klopt het "
                    "tijdstip van aangaan van de verplichting, wanneer is er betaald, wanneer is het in gebruik genomen en zijn er winstopslagen of desinvesteringen?"
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Tweefasen-Toets bij EIA: RVO en Belastingdienst",
                    "subheading": "Een RVO-EIA-verklaring ontslaat niet van fiscale dossierplicht!",
                    "items": [
                        {"label": "Toets 1 · RVO (~8 wkn)", "value": "Techniek & Tijdigheid", "note": "Code-omschrijving, drempel €2.500, TVT/plan en 3-maanden melding.", "tone": "primary"},
                        {"label": "Resultaat RVO", "value": "EIA-verklaring", "note": "Vastgesteld kwalificerend bedrag als ingang voor de aangifte.", "tone": "success"},
                        {"label": "Toets 2 · Belastingdienst", "value": "Fiscale Boekhouding", "note": "Betalingsdata, ingebruikname (≤3 jr), niet gebruikt, fiscale eenheid.", "tone": "warning"},
                        {"label": "Bewaarplicht AWR", "value": "Minimaal 7 jaar", "note": "Bewaar alle bewijsstukken voor eventuele boekenonderzoeken achteraf.", "tone": "neutral"}
                    ],
                    "callout": "De Belastingdienst kan ondanks een RVO-verklaring de aftrek corrigeren als betaling, ingebruikname of nieuwheid niet klopt!"
                }
            },
            {
                "title": "2. Offerte vs. Opdrachtbevestiging & De Eerste Verplichting",
                "durationSec": 75,
                "citation": "RVO.nl/eia/ondernemers; Belastingdienst Tijdstip investering",
                "spokenText": (
                    "De belangrijkste datum in het hele dossier is de verplichtingendatum. Een offerte is nog géén verplichting en mag niet als besteldatum "
                    "worden opgevoerd. Pas op het moment dat de klant een koopovereenkomst tekent, een opdrachtbevestiging terugstuurt of schriftelijk per "
                    "e-mail een bindende bestelling plaatst, gaat de drie-maanden klok lopen. Let op een valkuil: soms spreken een installateur en ondernemer "
                    "eerst mondeling of per WhatsApp een opdracht af en stuurt de installateur al een aanbetalingsfactuur, terwijl de formele offerte pas "
                    "weken later getekend wordt. De fiscus kijkt naar het vroegste aantoonbare verplichtingenmoment — check dus ook e-mails en aanbetalingen!"
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Bewijskracht van Documenten voor de Besteldatum",
                    "subheading": "Wat RVO en fiscus accepteren (en wat juist risicovol is)",
                    "items": [
                        {"label": "Getekende opdrachtbevestiging", "value": "Topbewijs #1", "note": "Met handtekeningdatum of digitaal ondertekend tijdstempel (DocuSign/etc.).", "tone": "success"},
                        {"label": "E-mailakkoord op definitieve offerte", "value": "Bindende verplichting", "note": "Telt als startdatum 3-mnd klok als hiermee de koop tot stand komt.", "tone": "primary"},
                        {"label": "Niet-getekende offerte alleen", "value": "Onvoldoende bewijs", "note": "Bewijst geen aangegane verplichting; leidt tot vragenbrief bij RVO.", "tone": "error"},
                        {"label": "Eerdere aanbetalingsfactuur", "value": "Waarschuwingssignaal", "note": "Kan aantonen dat de order al eerder mondeling of schriftelijk was verstrekt!", "tone": "warning"}
                    ],
                    "callout": "Vraag bij intake altijd: 'Wanneer hebben jullie voor het eerst ja gezegd, getekend of aanbetaald?'"
                }
            },
            {
                "title": "3. Technische Bewijslast: Datasheets & Specifieke Eisen",
                "durationSec": 80,
                "citation": "Brochure EIA – Energielijst 2026; RVO Technische controle",
                "spokenText": (
                    "Voor een vlekkeloze technische toets moet het dossier aantonen dat het bedrijfsmiddel aan álle eisen van de gekozen code voldoet. "
                    "Bij een elektromotor betekent dat de datasheet met IE5-certificering en reductorsoort. Bij een warmtepomp het halogeenvrije koudemiddel "
                    "en de COP-waarden volgens EN veertienduizend vijfhonderdelf. Bij procesisolatie de R-waardetabel per buisdiameter. Bij batterijen "
                    "het datasheet met kW, kWh en LFP-chemie plus het bewijs van marktkoppeling of het eendraadschema van de gekoppelde PV-installatie. "
                    "En bij grondgebonden zon-PV: de verleende omgevingsvergunning zelf, gedateerd vóór de melding!"
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Technische Bewijsstukken per Codefamilie",
                    "subheading": "Zorg dat elke wettelijke [W]-eis aantoonbaar in de bijlage staat",
                    "items": [
                        {"label": "Motoren & Pompen (220602)", "value": "IE5-datasheet", "note": "Fabrieksblad met IE5-verklaring (≤1.000 kW) en type reductor (geen wormwiel).", "tone": "primary"},
                        {"label": "Warmtepompen & Koeling", "value": "Halogeenvrij + COP/PUE", "note": "Koudemiddel R290/R744/NH₃ (2026-eis!) + ASHRAE/PUE-data voor datacenters.", "tone": "success"},
                        {"label": "Zon & Batterij (251102/18 / 260101)", "value": "EAN-schema + EMS + Vergunning", "note": "Eendraadschema samenstel kWp, deelmarktcontract en verleende veld-PV vergunning.", "tone": "primary"},
                        {"label": "Generiek (320000/420000)", "value": "TVT-memo + Factuurinkoop", "note": "Onderbouwde energieberekening (5–15 jr) en bewijs van kWh/Nm³-staffel.", "tone": "warning"}
                    ],
                    "callout": "Schrijf al bij het invullen van het RVO-formulier de exacte typeaanduiding en normwaarden uit de datasheet over."
                }
            },
            {
                "title": "4. Kostenopschoning, Fiscale Eenheid & Casus",
                "durationSec": 75,
                "citation": "Brochure EIA 2026, Kosten die niet in aanmerking komen",
                "spokenText": (
                    "Kijk nu scherp naar de financiële kant, want daar sluipen fouten in bij gecombineerde facturen. Wat hoort wél bij de aanschafkosten? "
                    "De aanschafprijs van het nieuwe bedrijfsmiddel plus directe kosten die noodzakelijk zijn om het in gebruik te nemen, zoals transport, "
                    "montage, hijskosten, verdeler-aanpassing en inbedrijfstelling — exclusief aftrekbare btw. Wat moet er onverbiddelijk uit? Grond, "
                    "sloop, algemene gebouwrenovatie, onderhouds- en servicecontracten, financieringskosten, vergunningen en — heel belangrijk! — opslagen "
                    "voor winst en risico bij opdrachten binnen een fiscale eenheid. Bij een factuur van tweehonderdveertigduizend euro waarin vijfentwintigduizend "
                    "interne opslag en vijftienduizend onderhoud zit, blijft precies tweehonderdduizend euro over."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekencase: Offerte Opschonen naar Zuivere EIA-Grondslag",
                    "subheading": "Correctie voor fiscale eenheid en meerjarig onderhoudscontract",
                    "items": [
                        {"label": "Bruto factuur van zuster-BV", "value": "€240.000", "note": "Factuur binnen dezelfde fiscale eenheid (excl. btw).", "tone": "neutral"},
                        {"label": "Interne winst- en risico-opslag", "value": "- €25.000", "note": "Wettelijk uitgesloten binnen fiscale eenheid (Brochure 2026).", "tone": "error"},
                        {"label": "5-jarig onderhoudscontract", "value": "- €15.000", "note": "Onderhoudskosten zijn altijd uitgesloten van EIA.", "tone": "error"},
                        {"label": "Zuivere grondslag → Netto Vpb", "value": "€200.000 → €20.640", "note": "40% × €200.000 = €80.000 aftrek × 25,8% Vpb.", "tone": "success"}
                    ],
                    "callout": "Laat noodzakelijke aansluit- en montagekosten wél op de factuur staan — die verhogen juist legaal je EIA!"
                }
            },
            {
                "title": "5. Voortbrengingskosten & Nieuwheidseis (Geen Demo/Occasion)",
                "durationSec": 75,
                "citation": "RVO.nl EIA aanvragen (Voortbrengingskosten); Brochure EIA 2026",
                "spokenText": (
                    "Twee subtiele valkuilen uit de praktijk verdienen extra aandacht. Ten eerste *voortbrengingskosten*: als een klant met eigen personeel "
                    "en eigen materialen zelf een energiebesparende installatie bouwt, geldt de termijn van drie maanden ná afloop van het kalenderkwartaal "
                    "waarin die kosten zijn gemaakt. Maar let op de uitzondering in het RVO-stappenplan: wordt de installatie al tijdens dat kwartaal in "
                    "gebruik genomen, dan loopt de termijn vanaf de datum van ingebruikname — dus drie maanden ná twintig augustus in plaats van eenendertig december! "
                    "Ten tweede de nieuwheidseis: een showmodel, beursdemo of eerder door een andere onderneming ingezet onderdeel verliest alle EIA-recht."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "3 Ondergeschatte Dossiervalkuilen",
                    "subheading": "Voortbrengingskosten, demo-apparaten en niet-aftrekbare btw",
                    "items": [
                        {"label": "Valkuil 1 · Eigen bouw in gebruik in Q", "value": "Verkorte 3-mnd klok!", "note": "Ingebruikname midden in Q3? Meld binnen 3 mnd ná ingebruiknamedatum!", "tone": "error"},
                        {"label": "Valkuil 2 · Demo / Showmodel", "value": "Eerder gebruikt = €0 EIA", "note": "Een kort gebruikte demonstratiemachine voldoet niet aan 'niet eerder gebruikt'.", "tone": "error"},
                        {"label": "Valkuil 3 · Vrijgestelde btw-ondernemer", "value": "Niet-verrekenbare btw mee", "note": "Let op: bij btw-vrijgestelde Vpb-plichtige sectoren hoort niet-aftrekbare btw bij kostprijs!", "tone": "warning"}
                    ],
                    "callout": "Vraag bij eigen bouw een maandelijkse uren- en magazijnstaten export aan én leg de exacte ingebruiknamedatum vast."
                }
            },
            {
                "title": "6. Het 5-Tabbladen Audit-Proof EIA Dossier",
                "durationSec": 75,
                "citation": "Subvention Academy Kwaliteitsstandaard 2026",
                "spokenText": (
                    "Sluit elk EIA-dossier af met ons vijf-tabbladen auditprotocol zodat zowel een RVO-controlebezoek als een belastinginspecteur "
                    "jaren later direct overtuigd is. Tabblad één bevat de getekende opdrachtbevestiging en eventuele e-mails waaruit de eerste verplichting "
                    "blijkt. Tabblad twee bundelt de technische datasheets, normverklaringen en eendraadschema's. Tabblad drie toont de opgeschoonde "
                    "investeringssheet met aansluiting op offertes en facturen. Tabblad vier bevat specifieke vergunningen en TVT- of CO₂-berekeningen. "
                    "En tabblad vijf bewaart het RVO-indieningsbewijs, de EIA-verklaring én het latere bewijs van betaling en ingebruikname."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "De 5 Tabbladen van een Audit-Proof EIA-Dossier",
                    "subheading": "Volledige bewijsvoering voor RVO én Belastingdienst",
                    "items": [
                        {"label": "Tab 1 · Verplichting", "value": "Order + e-mailakkoord", "note": "Bewijst onweerlegbare besteldatum en nieuwheid (geen tweedehands/demo).", "tone": "primary"},
                        {"label": "Tab 2 · Techniek", "value": "Datasheets + normbewijs", "note": "IE5, COP, koudemiddel, R-waarde, EMS-specificatie, schema's.", "tone": "success"},
                        {"label": "Tab 3 · Financieel", "value": "Geschoonde factuursheet", "note": "Aansluiting excl. onderhoud, grond, financiering & fiscale-eenheidsmarge.", "tone": "primary"},
                        {"label": "Tab 4/5 · Plan & Audit", "value": "TVT/Vergunning + Verklaring", "note": "RVO-verklaring, referentienummer, betaalbewijs & datum ingebruikname.", "tone": "neutral"}
                    ],
                    "callout": "Een gestandaardiseerd 5-tabbladendossier bespaart uren werk bij een latere RVO-vragenbrief of boekenonderzoek."
                }
            }
        ],
        "quiz": [
            {
                "question": "Een dochter-BV koopt binnen dezelfde fiscale eenheid een energiebesparende koelinstallatie via haar zuster-BV voor €200.000, inclusief €20.000 interne winst- en risico-opslag. Wat geldt voor die €20.000 opslag onder EIA 2026?",
                "options": [
                    "Die hoort bij de normale aanschafkosten",
                    "Opslagen voor winst en risico bij opdrachten binnen een fiscale eenheid komen niet in aanmerking voor EIA",
                    "Die mag voor de helft worden meegenomen"
                ],
                "correct": 1,
                "explanation": "De Brochure EIA 2026 sluit opslagen voor winst en risico bij opdrachten binnen een fiscale eenheid expliciet uit van EIA.",
                "citation": "Brochure EIA – Energielijst 2026, Kosten die niet in aanmerking komen"
            },
            {
                "question": "Een machinebouwer maakt via eigen monteurs (voortbrengingskosten) in Q3 2026 een warmtewisselaar en neemt deze al in gebruik op 20 augustus 2026. Wat is de uiterste melddatum voor de Q3-voortbrengingskosten?",
                "options": [
                    "31 december 2026 (3 maanden na einde Q3)",
                    "20 november 2026 (3 maanden na de datum van ingebruikname tijdens het kwartaal)",
                    "20 augustus 2027"
                ],
                "correct": 1,
                "explanation": "Voor voortbrengingskosten geldt 3 maanden na einde kwartaal, tenzij het bedrijfsmiddel in de loop van dat kwartaal in gebruik wordt genomen: dan moet binnen 3 maanden na ingebruikname gemeld worden.",
                "citation": "RVO.nl/subsidies-financiering/eia/ondernemers/aanvragen"
            },
            {
                "question": "Wat controleert de Belastingdienst (inspecteur) bij de aangifte IB/Vpb nádat RVO al een positieve EIA-verklaring heeft afgegeven?",
                "options": [
                    "Niets meer; met een RVO-verklaring staat de aftrek volledig vast",
                    "Onder meer betaling, ingebruikname binnen 3 jaar, juist investeringsbedrag (subsidies/onderhoud), nieuwheid en eventuele desinvesteringen",
                    "Alleen of de machine groen geverfd is"
                ],
                "correct": 1,
                "explanation": "De belastinginspecteur beoordeelt de fiscale aangifte en jaarstukken (o.a. betaling, ingebruikname, subsidies, nieuwheid en desinvesteringen) en stelt uiteindelijk de aanslag vast.",
                "citation": "Brochure EIA 2026; Belastingdienst Beoordeling aangifte"
            },
            {
                "question": "Een ondernemer koopt een vrijwel nieuw beurs-demonstratiemodel van een elektrische warmtepomp met slechts 40 draaiuren en 25% korting. Komt deze voor EIA 2026 in aanmerking?",
                "options": [
                    "Ja, mits de korting van de prijs wordt afgetrokken",
                    "Nee, alleen nieuwe, niet eerder gebruikte bedrijfsmiddelen komen in aanmerking voor EIA",
                    "Ja, als het demonstratiemodel jonger is dan 6 maanden"
                ],
                "correct": 1,
                "explanation": "Een wettelijke hoofdeis van de EIA is dat het bedrijfsmiddel niet eerder is gebruikt; demonstratie- en showmodellen die al in gebruik zijn geweest vallen daarbuiten.",
                "citation": "Brochure EIA 2026; Belastingdienst Voorwaarden EIA"
            },
            {
                "question": "Welke documenten mogen géén rol spelen bij het bepalen van de startdatum van de 3-maanden meldtermijn voor aanschafkosten?",
                "options": [
                    "De datum van ondertekening van de koopovereenkomst of opdrachtbevestiging",
                    "De offerte-, leverings-, installatie-, factuur- of betaaldatum (voor zover later dan de bestelling)",
                    "De datum van een bindend schriftelijk bestelakkoord per e-mail"
                ],
                "correct": 1,
                "explanation": "De meldtermijn voor aanschafkosten start uitsluitend bij het aangaan van de verplichting (besteldatum/koopovereenkomst), niet bij offerte, levering, installatie of factuur.",
                "citation": "RVO.nl/subsidies-financiering/eia/ondernemers"
            },
            {
                "question": "Welk van onderstaande kostenposten hoort WEL thuis in de kwalificerende EIA-grondslag van een koelinstallatie?",
                "options": [
                    "Het meegekochte 5-jarig preventieve onderhoudsabonnement",
                    "De noodzakelijke montage-, leiding- en inbedrijfstellingskosten om de koelinstallatie in gebruik te nemen",
                    "De kosten van de bouwvergunning (leges) en aankoop van het perceel grond"
                ],
                "correct": 1,
                "explanation": "Alle noodzakelijke kosten om het bedrijfsmiddel bedrijfsklaar in gebruik te nemen (montage, aansluiting, inbedrijfstelling) tellen mee; onderhoud, vergunningen en grond zijn uitgesloten.",
                "citation": "Brochure EIA 2026; RVO Energielijst toelichting"
            }
        ],
        "onePager": [
            {"title": "Tweefasen-Toets", "body": "RVO beoordeelt techniek & tijdigheid (EIA-verklaring); Belastingdienst beoordeelt betaling, ingebruikname & aangifte."},
            {"title": "Eerste Verplichting Telt", "body": "Getekende opdrachtbevestiging of bindend mailakkoord start de 3-mnd klok; niet offerte, levering of factuur."},
            {"title": "Nieuw & Ongebruikt", "body": "Tweedehands machines, second-life accu's en eerder gedraaide beursdemo's zijn uitgesloten van EIA."},
            {"title": "Technische Datasheets", "body": "Bewaar IE5-certificaten, halogeenvrije koudemiddeldata, COP, R-waarden, PUE-schema's en verleende vergunningen."},
            {"title": "Uitgesloten Kostenposten", "body": "Schrap onderhoudscontracten, grond, sloop, financiering, publiekrechtelijke vergunningen en fossiele ketels."},
            {"title": "Fiscale Eenheid Let Op", "body": "Interne opslagen voor winst en risico bij opdrachten binnen een fiscale eenheid komen niet in aanmerking."},
            {"title": "Voortbrengingskosten-Uitzondering", "body": "Melden ≤ 3 mnd na einde kwartaal, tenzij in dat kwartaal in gebruik genomen → dan ≤ 3 mnd ná ingebruiknamedatum!"},
            {"title": "5-Tabbladen Dossier", "body": "Orderbewijs + Datasheets + Geschoonde kosten + Berekening/vergunning + RVO-verklaring & betaalbewijs."}
        ]
    }
])

MODULES.extend([
    {
        "id": 28,
        "code": "Module 28",
        "scheme": "EIA",
        "track": "RVO-Portaal, Bewijslast & Audit",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Wijzigingen, Meerwerk, Annulering & Desinvesteringsbijtelling binnen 5 Jaar",
        "durationSec": 450,
        "durationLabel": "7:30",
        "estManualReadMin": 60,
        "teams": ["Alle teams", "Secretariaat", "Vastgoed", "Industrie"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Belastingdienst Desinvesteringsbijtelling & Voorwaarden investeringsregelingen; Brochure EIA 2026 (§1 & §2)",
        "legalBasis": "Art. 3.47 Wet IB 2001 (Desinvesteringsbijtelling); Art. 8 Wet Vpb 1969; Uitvoeringsregeling EIA 2001",
        "context": {
            "policyWhy": (
                "Een investeringsproject verloopt zelden precies zoals op dag één begroot: er komt meerwerk bij, een machine valt duurder uit, "
                "een order wordt geannuleerd of een pand wordt binnen vijf jaar verkocht. Zowel RVO als de Belastingdienst stelt hieraan harde fiscale regels. "
                "Meerwerk na opdrachtverlening heeft een eigen 3-maanden klok, een EIA-melding mag nooit achteraf naar MIA worden omgezet, en wie "
                "een bedrijfsmiddel binnen 5 jaar vervreemdt (of niet binnen 3 jaar in gebruik neemt!) krijgt de desinvesteringsbijtelling voor zijn kiezen."
            ),
            "clientSignals": [
                "\"We hadden in maart €200.000 gemeld, maar in september tekenen we €45.000 extra meerwerk voor leidingen en trafo\" → Alarm! Meerwerk ná de hoofdopdracht heeft een eigen besteldatum en eigen 3-maanden meldtermijn!",
                "\"De totale investering valt €20.000 lager uit of gaat helemaal niet door\" → Corrigeer het bedrag in de aangifte IB/Vpb naar de werkelijke kosten (of €0 bij annulering); claim nooit EIA over geannuleerde kosten.",
                "\"We hebben voor de batterij EIA gemeld, maar achteraf blijkt dat hij eigenlijk beter onder MIA past — kunnen we switchen?\" → Nee! De Brochure EIA 2026 verbiedt omzetten achteraf naar een andere regeling.",
                "\"De klant kocht in 2026 een warmtepomp met €150.000 EIA-grondslag en verkoopt in 2029 de hele onderneming of machine\" → Reken de desinvesteringsbijtelling uit! Vervreemding binnen 5 jaar (t/m 31-12-2030) kost 40% bijtelling over de verkoopprijs!",
                "\"Onze klant bestelde in 2026 een installatie, maar door netcongestie staat hij begin 2029 nog ongebruikt in de loods\" → Dreiging van fictieve desinvesteringsbijtelling na 3 jaar! Vraag tijdig fiscaal uitstel aan bij de inspecteur.",
                "\"De klant betaalde nog niet alle termijnen binnen 12 maanden na tekenen\" → Check de 12-maanden betalings-/ingebruiknameregel in art. 3.47 Wet IB 2001 om onbedoelde fictieve desinvestering te voorkomen."
            ],
            "practiceCases": [
                {
                    "label": "Praktijkcasus A · Vervreemding binnen 5 jaar",
                    "title": "Verkoop bedrijfsmiddel in jaar 4 leidt tot fiscale desinvesteringsbijtelling",
                    "sector": "Industrie & Productie (Vpb-tarief 25,8%)",
                    "investment": "€150.000 installatie besteld op 15-05-2026 (40% EIA = €60.000 aftrek → €15.480 Vpb-voordeel). Verkoop aan derde op 01-03-2029 voor €95.000",
                    "calculation": "5-jaarstermijn loopt van 01-01-2026 t/m 31-12-2030. Verkoopprijs €95.000 (> €2.900 drempel) → bijtelling in 2029 = 40% × €95.000 = €38.000 winstbijtelling × 25,8% Vpb",
                    "outcome": "€9.804 extra Vpb verschuldigd in 2029! Wachten met overdracht tot na 31-12-2030 had de volledige €9.804 bespaard."
                },
                {
                    "label": "Praktijkcasus B · Meerwerk & Plafondsamentelling",
                    "title": "Meerwerkopdracht bij gemaximeerde code + tijdige vervolgmelding",
                    "sector": "Vastgoed & Installatie (Vpb-tarief 25,8%)",
                    "investment": "Basismelding maart 2026: €180.000. Aanvullende meerwerkorder september 2026: €45.000 (code zonder maximum bereikt)",
                    "calculation": "Meerwerk (€45.000) afzonderlijk gemeld binnen 3 mnd na september-opdracht (december 2026) → 40% × €45.000 = €18.000 extra aftrek × 25,8% Vpb",
                    "outcome": "€4.644 extra netto Vpb-voordeel behouden door meerwerk als aparte verplichting tijdig bij RVO te melden."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Topvalkuil #1",
                    "title": "Denken dat de 5-jaarstermijn pas begint bij de aankoopdag of levering",
                    "risk": "De wettelijke 5-jaarstermijn voor desinvesteringsbijtelling start op *1 januari van het kalenderjaar waarin de investering is gedaan* (dus ongeacht of je in januari of december bestelde).",
                    "recovery": "Tel bij elke verkoop, inbreng in nieuwe B.V. of staking binnen 5 kalenderjaren (bijv. 2026 t/m 31-12-2030) nauwkeurig terug naar 1 januari van het investeringsjaar."
                },
                {
                    "rank": "Topvalkuil #2",
                    "title": "Meerwerk automatisch bij de oorspronkelijke EIA-verklaring willen optellen",
                    "risk": "Als de EIA-verklaring op €200.000 staat en je geeft later €40.000 meerwerkopdracht zonder nieuwe RVO-melding binnen 3 maanden, mag de Belastingdienst alleen het bedrag op de RVO-verklaring aftrekken.",
                    "recovery": "Meld elk substantieel meerwerk (≥ €2.500 of behorend tot hetzelfde project) binnen 3 maanden ná de meerwerkopdracht als aanvullende melding onder verwijzing naar het hoofdproject."
                },
                {
                    "rank": "Topvalkuil #3",
                    "title": "Fictieve desinvestering negeren bij vertraagde ingebruikname (> 3 jaar)",
                    "risk": "Neem je het bedrijfsmiddel niet binnen 3 jaar na aanvang van het investeringsjaar in gebruik (bijv. door netcongestie of lange bouwvertraging), dan volgt 40% fictieve desinvesteringsbijtelling over de hele aftrek.",
                    "recovery": "Bewaar bewijs van overmacht en vraag vóór het verstrijken van het 3e jaar formeel verlenging van de ingebruiknametermijn aan bij de Belastingdienst."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Meerwerk-signaal inbouwen", "detail": "Instrueer de projectleider: elk getekend meerwerkcontract ná de basisorder triggert direct een nieuwe 3-maanden RVO-meldcheck (en toets code-maxima!)."},
                {"step": "2. Annulering / minderwerk fiscaal verwerken", "detail": "Pas in de Vpb/IB-aangifte de claim aan naar het lager gerealiseerde factuurbedrag; informeer RVO conform aanvraagvoorwaarden indien nodig."},
                {"step": "3. Desinvesteringscheck bij M&A en verkoop", "detail": "Screen bij elke bedrijfsoverdracht, herstructurering of machineverkoop de activastaat over de afgelopen 5 kalenderjaren op genoten EIA/MIA/KIA."},
                {"step": "4. 3-Jaars ingebruikname monitoren", "detail": "Controleer jaarlijks of bestelde EIA-investeringen daadwerkelijk zijn betaald (≤12 mnd) en in gebruik zijn genomen (≤3 jaar vanaf 1 januari investeringsjaar)."}
            ],
            "nlBestPractice": (
                "Advieskantoren en accountants missen bij bedrijfsoverdrachten of herstructureringen in jaar 3 of 4 vaak het EIA-register uit de jaarrekening. "
                "Bouw in uw jaarrekeningcontrole een vast 'Desinvesterings-Alert (5 jaar)' in: controleer vóór elke activa-verkoop of juridische splitsing "
                "of het object jonger is dan vijf kalenderjaren — en plan de overdrachtsdatum zo mogelijk ná 31 december van jaar vijf."
            ),
            "stackingLinks": [
                {"label": "Dossieropbouw, orderdatum & bewijslast bij RVO", "relation": "Combineren", "targetModuleId": 27},
                {"label": "Omgaan met RVO-vragenbrieven & bezwaarprocedures", "relation": "Vervolgstap", "targetModuleId": 29},
                {"label": "MIA\\Vamil: identieke 5-jaars desinvesteringsbijtelling", "relation": "Alternatief", "targetModuleId": 31}
            ]
        },
        "scenes": [
            {
                "title": "1. Meerwerk & Projectwijzigingen na Opdracht",
                "durationSec": 75,
                "citation": "Brochure EIA 2026; RVO.nl EIA voorwaarden & code-maxima",
                "spokenText": (
                    "Welkom bij module achtentwintig over wijzigingen, annuleringen en de desinvesteringsbijtelling. Stel: in maart tekent jouw klant een "
                    "contract voor tweehonderdduizend euro, wat netjes binnen drie maanden bij RVO wordt gemeld. In september besluit de klant tot "
                    "vijfenveertigduizend euro aan extra aanpassingen op hetzelfde systeem. Hoe werkt dat? De Belastingdienst kan nooit méér EIA-aftrek "
                    "verlenen dan het bedrag op de afgegeven RVO-verklaring! Voor nieuw overeengekomen meerwerk geldt daarom een eigen besteldatum en "
                    "een eigen drie-maanden meldtermijn. Let bovendien op: geldt er voor die code een maximumbedrag, dan telt het maximum voor alle meldingen opgeteld."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Spelregels voor Meerwerk, Minderwerk & Annulering",
                    "subheading": "Waarom mutaties na de eerste bestelling direct actie vereisen",
                    "items": [
                        {"label": "Meerwerk ná eerste order", "value": "Eigen 3-mnd meldklok!", "note": "Nieuwe besteldatum = nieuw meldverzoek binnen 3 maanden (ook bij apart onderdeel).", "tone": "primary"},
                        {"label": "Maximumbedrag op code", "value": "Samentelling alle meldingen", "note": "Code-maxima gelden altijd voor basis- én meerwerkmeldingen samen.", "tone": "warning"},
                        {"label": "Minderwerk / lagere factuur", "value": "Claim alleen werkelijk bedrag", "note": "In de IB/Vpb-aangifte pas je EIA alleen toe over de daadwerkelijk gemaakte kosten.", "tone": "success"},
                        {"label": "Switch naar MIA achteraf", "value": "Streng verboden!", "note": "Een gedane EIA-melding kan nooit achteraf worden omgezet naar MIA\\Vamil.", "tone": "error"}
                    ],
                    "callout": "Meldt een projectleider halverwege het jaar meerwerk? Start meteen de 3-maanden deadline in het CRM!"
                }
            },
            {
                "title": "2. Annulering, Minderkosten & Onomkeerbaarheid",
                "durationSec": 70,
                "citation": "Brochure EIA 2026, EIA en MIA; Belastingdienst Investeringsaftrek",
                "spokenText": (
                    "Wat als een investering na de EIA-melding uiteindelijk goedkoper uitvalt of zelfs helemaal wordt geannuleerd? Gaat de order niet door, "
                    "dan vindt de investering fiscaal niet plaats en mag de ondernemer uiteraard nul euro EIA aftrekken in zijn aangifte — ook al ligt er "
                    "al een EIA-verklaring van RVO. Valt de factuur twintig procent lager uit door onderhandeling, dan geldt de aftrek alleen over dat "
                    "lagere werkelijk betaalde bedrag. Een veelgevraagde maar pijnlijke waarschuwing: blijkt na melding dat de investering toch onder MIA "
                    "had moeten zitten, dan is omzetten achteraf onmogelijk."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Afhandeling bij Annulering & Lagere Realisatie",
                    "subheading": "Wat RVO en Belastingdienst verwachten bij krimp of cancel",
                    "items": [
                        {"label": "Order geannuleerd na melding", "value": "€0 aftrek in aangifte", "note": "RVO-verklaring schept geen zelfstandig recht zonder daadwerkelijke investering.", "tone": "warning"},
                        {"label": "Prijsverlaging / korting", "value": "Netto betaalde prijs telt", "note": "Claim 40% over de lagere gerealiseerde aanschafkosten (mits ≥ €2.500).", "tone": "primary"},
                        {"label": "Code niet gewijzigd, leverancier wel", "value": "Nieuwe order checken", "note": "Wordt een order geannuleerd en opnieuw elders besteld? Nieuwe melding nodig!", "tone": "error"},
                        {"label": "Foutieve keuze EIA vs. MIA", "value": "Niet om te zetten", "note": "Eenmaal gemeld als EIA kan de aanvraag niet omgezet worden naar MIA\\Vamil.", "tone": "error"}
                    ],
                    "callout": "Wisselen van leverancier na annulering? Dat is een nieuwe koopovereenkomst — dus opnieuw melden binnen 3 mnd!"
                }
            },
            {
                "title": "3. Desinvesteringsbijtelling binnen 5 Jaar (Art. 3.47 IB)",
                "durationSec": 80,
                "citation": "Belastingdienst Desinvesteringsbijtelling; Art. 3.47 Wet IB 2001",
                "spokenText": (
                    "Nu het beruchte fiscale mechanisme dat bij bedrijfsovernames vaak voor onaangename verrassingen zorgt: de desinvesteringsbijtelling. "
                    "Verkoopt, schenkt of vervreemdt een ondernemer een bedrijfsmiddel waarvoor hij EIA heeft genoten binnen vijf jaar ná het begin van het "
                    "kalenderjaar waarin de investering is gedaan — en bedragen de desinvesteringen in dat jaar meer dan het drempelbedrag van tweeduizend "
                    "negenhonderd euro — dan moet hij een percentage van de overdrachtsprijs weer bij zijn winst optellen! Voor EIA geldt exact hetzelfde "
                    "percentage als genoten, dus veertig procent over de verkoopprijs, gemaximeerd op het ooit genoten EIA-aftrekbedrag."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Desinvesteringsbijtelling in Kerncijfers (Art. 3.47 Wet IB)",
                    "subheading": "Terugname van genoten EIA bij afstoten binnen 5 kalenderjaren",
                    "items": [
                        {"label": "5-Jaarstermijn", "value": "Vanaf 1 jan jaar X", "note": "Voor order in 2026 loopt de desinvesteringsperiode t/m 31-12-2030!", "tone": "primary"},
                        {"label": "Drempelbedrag 2026", "value": "> €2.900 per jaar", "note": "Alleen bij totale desinvesteringen boven het wettelijk grensbedrag.", "tone": "neutral"},
                        {"label": "Bijtellingspercentage", "value": "40% × Verkoopprijs", "note": "Exact het genoten EIA-%, nooit hoger dan de oorspronkelijke aftrek.", "tone": "error"},
                        {"label": "Ook bij staking / >70% verhuur", "value": "Gelijk aan verkoop", "note": "Overdracht, inbreng, stakingswinst of verhuur aan buitenland telt ook!", "tone": "warning"}
                    ],
                    "callout": "Een verkoop op 2 januari van jaar 6 (bijv. 02-01-2031 voor een 2026-order) voorkomt de hele bijtelling!"
                }
            },
            {
                "title": "4. Rekencase: Verkoop in Jaar 4 vs. Wachten tot Jaar 6",
                "durationSec": 75,
                "citation": "Art. 3.47 Wet IB 2001; Belastingdienst Vpb 25,8%",
                "spokenText": (
                    "Laten we dit scherp doorrekenen. Op vijftien mei tweeduizendzesentwintig bestelt een fabriek een energiebesparende installatie voor "
                    "honderdvijftigduizend euro. De klant trekt veertig procent EIA af: zestigduizend euro, wat vijftienduizend vierhonderdtachtig euro "
                    "netto Vpb scheelt. Op één maart tweeduizendnegenentwintig verkoopt hij deze installatie voor vijfennegentigduizend euro aan een derde. "
                    "Omdat één maart tweeduizendnegenentwintig binnen de vijfjaarsperiode één januari tweeduizendzesentwintig tot en met eenendertig december "
                    "tweeduizenddertig valt, moet de klant veertig procent over vijfennegentigduizend euro — dus achtendertigduizend euro — bij de winst "
                    "optellen, goed voor negenduizend achthonderdvier euro extra vennootschapsbelasting!"
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekencase: Desinvestering in 2029 op een 2026-Order",
                    "subheading": "Investering €150k (2026) → Verkoop €95k (01-03-2029) → Bijtelling",
                    "items": [
                        {"label": "EIA genoten in 2026", "value": "€60.000 aftrek (€15.480)", "note": "40% × €150.000 besteld op 15-05-2026 (5-jaarsperiode t/m 31-12-2030).", "tone": "primary"},
                        {"label": "Verkoopprijs op 01-03-2029", "value": "€95.000 (binnen 5 jaar)", "note": "Boven drempel €2.900; resterende 5-jaarstermijn niet verstreken.", "tone": "warning"},
                        {"label": "Desinvesteringsbijtelling", "value": "+ €38.000 bij winst", "note": "40% × €95.000 (is lager dan het €60.000 plafond van oorspronkelijke aftrek).", "tone": "error"},
                        {"label": "Extra Vpb-heffing (25,8%)", "value": "€9.804 te betalen", "note": "Verkoop ná 31-12-2030 had €0 bijtelling opgeleverd!", "tone": "success"}
                    ],
                    "callout": "Check bij elke geplande activaverkoop eerst de 1-januari datum van het 5e kalenderjaar!"
                }
            },
            {
                "title": "5. Fictieve Desinvestering: 3 Jaar Ingebruikname & 12 Maanden Betaling",
                "durationSec": 75,
                "citation": "Belastingdienst Voorwaarden investeringsregelingen; Art. 3.47 Wet IB 2001",
                "spokenText": (
                    "Er bestaat nóg een valkuil waar je als adviseur op moet jagen zonder dat er iets verkocht wordt: de *fictieve* desinvestering! "
                    "Op de website van de Belastingdienst staat een snoeiharde regel: als een ondernemer het bedrijfsmiddel niet binnen drie jaar na aanvang "
                    "van het investeringsjaar in gebruik neemt, is er sprake van een fictieve desinvestering en moet de genoten EIA worden teruggedraaid. "
                    "Hetzelfde dreigt als aan het einde van het twaalfmaands-betalingsvenster niet tijdig is betaald zonder ingebruikname. Bij extreme "
                    "levertijden of netcongestie moet je daarom tijdig — vóór het verstrijken van het derde jaar — formeel uitstel vragen bij de inspecteur."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Fictieve Desinvestering: 3 Gevaarlijke Triggers",
                    "subheading": "Terugname van EIA zonder dat het bedrijfsmiddel is verkocht",
                    "items": [
                        {"label": "Trigger 1 · Niet in gebruik ≤ 3 jr", "value": "100% EIA-bijtelling", "note": "Niet in gebruik genomen binnen 3 jaar na 1 jan investeringsjaar (tenzij uitstel).", "tone": "error"},
                        {"label": "Trigger 2 · Niet betaald ≤ 12 mnd", "value": "Zonder ingebruikname", "note": "Niet betaald binnen 12 mnd na aangaan verplichting én nog niet in gebruik.", "tone": "warning"},
                        {"label": "Trigger 3 · Bestemmingswijziging", "value": ">70% verhuur / privé", "note": "Bedrijfsmiddel wordt duurzaam verhuurd of naar privé overgebracht binnen 5 jaar.", "tone": "error"}
                    ],
                    "callout": "Netcongestie? Vraag tijdig een goedkeurend uitstelbesluit aan bij de Belastingdienst wegens bijzondere omstandigheden!"
                }
            },
            {
                "title": "6. Contract- & Jaarwerk-Monitoring",
                "durationSec": 75,
                "citation": "Subvention Academy Audit & Jaarwerk Protocol",
                "spokenText": (
                    "Hoe borg je dit in je adviespraktijk? Zet drie controles in de jaarrekeningcyclus. Controle één: check alle meerwerkopdrachten in "
                    "de projectadministratie en meld nieuw meerwerk binnen drie maanden bij RVO. Controle twee: bewaak in het activaregister de drie-jaars "
                    "ingebruiknameklok voor alle nog onderhanden EIA-investeringen, zeker bij netcongestieprojecten. En controle drie: maak een "
                    "vijf-jaars desinvesteringskalender per ondernemer zodat adviseurs en accountants bij verkoop of herstructurering vooraf zien wanneer "
                    "de veilige datum na vijf kalenderjaren ingaat."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Jaarcyclus: Grip op Mutaties & Desinvestering",
                    "subheading": "Voorkom verrassingen bij meerwerk, netcongestie en verkoop",
                    "items": [
                        {"label": "1. Meerwerk-intake", "value": "Eigen 3-mnd klok", "note": "Elke wijzigingsopdracht direct melden binnen 3 mnd en toetsen aan code-maxima.", "tone": "primary"},
                        {"label": "2. Aangifte-aansluiting", "value": "Werkelijke betaalde capex", "note": "Annuleringen en lagere facturen scherp aanpassen in aangifte IB/Vpb.", "tone": "success"},
                        {"label": "3. Onderhanden werk-scan", "value": "3-jaars ingebruikname", "note": "Dreigt vertraging >3 jaar? Vraag tijdig verlenging aan bij Belastingdienst.", "tone": "warning"},
                        {"label": "4. M&A / Verkoopfilter", "value": "5-jaarskalender", "note": "Toets verkoop en herstructurering aan 1 jan jaar X t/m 31 dec jaar X+4.", "tone": "primary"}
                    ],
                    "callout": "Goede advisering stopt niet bij de EIA-verklaring, maar beschermt de aftrek vijf jaar lang."
                }
            }
        ],
        "quiz": [
            {
                "question": "Een ondernemer tekent in maart 2026 voor €150.000 (gemeld voor EIA). In september 2026 tekent hij een aanvullende meerwerkopdracht van €40.000. Hoe moet dit meerwerk worden behandeld voor de EIA?",
                "options": [
                    "Dat mag zonder melding aan RVO worden opgeteld in de aangifte Vpb",
                    "Voor het meerwerk geldt de september-opdrachtdatum als eigen besteldatum en moet binnen 3 maanden een nieuwe/aanvullende RVO-melding worden gedaan",
                    "Meerwerk komt nooit voor EIA in aanmerking"
                ],
                "correct": 1,
                "explanation": "De Belastingdienst accepteert alleen aftrek tot het op de RVO-verklaring vermelde bedrag. Nieuw overeengekomen meerwerk ná de basisopdracht heeft een eigen 3-maanden meldtermijn.",
                "citation": "Brochure EIA 2026; Belastingdienst Beoordeling aangifte"
            },
            {
                "question": "Wanneer eindigt de wettelijke 5-jaarstermijn voor de desinvesteringsbijtelling voor een investering die is besteld op 20 november 2026?",
                "options": [
                    "Op 20 november 2031",
                    "Op 31 december 2030 (5 jaar vanaf het begin van het kalenderjaar van investering: 1 januari 2026 t/m 31 december 2030)",
                    "Op 1 januari 2032"
                ],
                "correct": 1,
                "explanation": "De 5-jaarstermijn uit art. 3.47 Wet IB 2001 begint op 1 januari van het kalenderjaar waarin de investering is gedaan (1-1-2026), en eindigt dus na 5 volle kalenderjaren op 31-12-2030.",
                "citation": "Art. 3.47 Wet IB 2001; Belastingdienst Desinvesteringsbijtelling"
            },
            {
                "question": "Een ondernemer heeft in 2026 op een bedrijfsmiddel van €200.000 40% EIA (€80.000) genoten. In 2029 verkoopt hij het bedrijfsmiddel aan een derde voor €110.000. Hoe hoog is de desinvesteringsbijtelling in 2029?",
                "options": [
                    "€110.000",
                    "€44.000 (40% van de overdrachtsprijs van €110.000)",
                    "€80.000 (altijd de volledige oorspronkelijke aftrek)"
                ],
                "correct": 1,
                "explanation": "Bij vervreemding binnen 5 jaar bedraagt de desinvesteringsbijtelling het oorspronkelijke aftrekpercentage (40%) over de overdrachtsprijs (€110.000) = €44.000 (gemaximeerd op €80.000).",
                "citation": "Art. 3.47 Wet IB 2001; Belastingdienst"
            },
            {
                "question": "Wat gebeurt er fiscaal als een voor EIA gemelde installatie als gevolg van netcongestie niet binnen 3 jaar na het begin van het investeringsjaar in gebruik wordt genomen (zonder uitstel)?",
                "options": [
                    "De termijn schuift vanzelf op naar 10 jaar",
                    "Er is sprake van een fictieve desinvestering, waardoor de Belastingdienst de genoten EIA via de desinvesteringsbijtelling terugneemt",
                    "RVO verlengt automatisch de verklaring"
                ],
                "correct": 1,
                "explanation": "De Belastingdienst bepaalt dat als u de investering niet binnen 3 jaar in gebruik neemt, sprake is van een (fictieve) desinvestering, tenzij tijdig verlenging wegens bijzondere omstandigheden wordt gevraagd.",
                "citation": "Belastingdienst Voorwaarden investeringsregelingen"
            },
            {
                "question": "Een klant ontdekt 4 maanden na het indienen van een EIA-melding dat MIA\\Vamil eigenlijk een hoger belastingvoordeel had opgeleverd. Kan de klant de RVO-melding omzetten van EIA naar MIA?",
                "options": [
                    "Ja, zolang de belastingaangifte nog niet is ingediend",
                    "Nee, u kunt een melding niet achteraf omzetten naar een andere regeling",
                    "Ja, tegen betaling van €500 administratiekosten bij RVO"
                ],
                "correct": 1,
                "explanation": "Volgens de Brochure EIA 2026 moet u tijdig melden voor de juiste regeling en kunt u een melding niet achteraf omzetten naar een andere regeling (zoals MIA).",
                "citation": "Brochure EIA – Energielijst 2026, EIA en MIA"
            },
            {
                "question": "Wat moet er gebeuren als een besteld bedrijfsmiddel wordt geannuleerd nadat RVO de EIA-verklaring al heeft afgegeven?",
                "options": [
                    "De ondernemer mag de 40% EIA gewoon aftrekken op basis van de RVO-verklaring",
                    "Er mag geen EIA worden geclaimd in de belastingaangifte omdat er geen werkelijke investering en betaling heeft plaatsgevonden",
                    "De verklaring mag worden doorgeschoven naar een ander willekeurig bedrijf"
                ],
                "correct": 1,
                "explanation": "Een EIA-verklaring van RVO geeft alleen recht op aftrek als de investering daadwerkelijk is aangegaan, betaald en in gebruik genomen; bij annulering is de aftrek €0.",
                "citation": "Brochure EIA 2026; Belastingdienst Beoordeling aangifte"
            }
        ],
        "onePager": [
            {"title": "Meerwerk = Nieuwe Order", "body": "Extra werk ná de oorspronkelijke bestelling kent een eigen besteldatum en eigen 3-maanden meldklok."},
            {"title": "Maxima Samentellen", "body": "Code-maxima gelden altijd voor de totale investering inclusief alle aanvullende meerwerkmeldingen."},
            {"title": "Geen Switch EIA ↔ MIA", "body": "Eenmaal gemeld voor EIA kun je nooit achteraf overstappen naar MIA\\Vamil (of andersom)."},
            {"title": "Annulering / Minderwerk", "body": "Claim in de aangifte IB/Vpb uitsluitend de werkelijk gerealiseerde en betaalde investeringskosten."},
            {"title": "5-Jaars Desinvestering", "body": "Bij vervreemding binnen 5 jaar vanaf 1 jan investeringsjaar (drempel >€2.900): 40% over verkoopprijs bijtellen."},
            {"title": "Fictieve Desinvestering (3 Jr)", "body": "Niet binnen 3 jaar in gebruik genomen (of niet betaald ≤12 mnd)? Dan neemt de fiscus de EIA terug!"},
            {"title": "Uitstel Netcongestie", "body": "Vraag bij vertraging buiten schuld (zoals netverzwaring) vóór verstrijken jaar 3 verlenging bij de inspecteur."},
            {"title": "M&A / Herstructurering", "body": "Check altijd het 5-jaarsregister vóór elke overdracht of staking — één maand wachten kan duizenden euro's schelen."}
        ]
    },
    {
        "id": 29,
        "code": "Module 29",
        "scheme": "EIA",
        "track": "RVO-Portaal, Bewijslast & Audit",
        "level": "Specialist",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Omgaan met RVO-Vragenbrieven, Aanvullingstermijnen & Bezwaarprocedures",
        "durationSec": 480,
        "durationLabel": "8:00",
        "estManualReadMin": 75,
        "teams": ["Alle teams", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "RVO.nl/subsidies-financiering/eia/ondernemers/aanvragen; Brochure EIA 2026; Algemene wet bestuursrecht (Awb)",
        "legalBasis": "Algemene wet bestuursrecht (Awb art. 4:5, art. 6:7 fatale bezwaartermijn 6 weken, art. 7:2 hoorplicht); Wet IB 2001",
        "context": {
            "policyWhy": (
                "Bij complexe generieke aanvragen (320000/420000), grote energieprojecten of twijfel over besteldata stuurt RVO regelmatig "
                "een verzoek om aanvullende informatie (de zogeheten vragenbrief) of legt een (gedeeltelijke) afwijzing op. "
                "Wie te laat op een vragenbrief reageert riskeert buiten-behandeling-stelling (art. 4:5 Awb), en wie de fatale bezwaartermijn van "
                "6 weken mist — of denkt dat je wel bij de Belastingdienst kunt klagen over een afgewezen RVO-verklaring — verliest definitief zijn rechten."
            ),
            "clientSignals": [
                "\"We kregen een mail van noreply@rvo.nl dat er een vragenbrief klaarstaat met 2 weken reactietijd, maar de leverancier heeft nog 3 weken nodig\" → Direct vóór afloop van die termijn schriftelijk en gemotiveerd uitstel aanvragen in Mijn RVO!",
                "\"RVO heeft onze aanvraag buiten behandeling gesteld omdat bijlagen ontbraken\" → Check direct binnen 6 weken na verzenddatum de bezwaarmogelijkheid (ex art. 4:5 Awb) en lever alle stukken alsnog volledig aan.",
                "\"We hebben gisteren een gedeeltelijk afwijzende EIA-verklaring ontvangen; de accountant wil het volgend jaar wel met de Belastingdienst uitvechten\" → Fout! De Belastingdienst is gebonden aan de RVO-verklaring; bezwaar tegen een RVO-besluit móét binnen 6 weken bij RVO zelf!",
                "\"De verzenddatum van de afwijzing was 1 oktober en het is nu 5 november — we hebben niet genoeg tijd voor een volledige technische tegenexpertise\" → Dien vandaag nog een pro-forma bezwaarschrift in vóór 12 november om de fatale 6-wekentermijn te redden!",
                "\"RVO wijst €90.000 montagekosten af op een verzamelfactuur omdat ze niet zien welk deel bij de energiebesparende installatie hoort\" → Vraag de installateur om een gespecificeerde kostenopstelling + ondertekende verklaring en lever deze aan in bezwaar.",
                "\"Ook in bezwaar houdt RVO voet bij stuk over de interpretatie van een [W]-code\" → Beoordeel samen met jurist/specialist het beroep bij het College van Beroep voor het bedrijfsleven (CBb) binnen 6 weken."
            ],
            "practiceCases": [
                {
                    "label": "Praktijkcasus A · Vragenbrief & Uitstelverzoek",
                    "title": "Generieke 320000-aanvraag gered door tijdig uitstel en meetvalidatie",
                    "sector": "Voedingsindustrie (Vpb-tarief 25,8%)",
                    "investment": "€410.000 maatwerkoplossing onder 320000 (vragenbrief RVO op 15-06-2026; reactietermijn 29-06-2026)",
                    "calculation": "Leverancier kon pas op 10-07-2026 referentiemeting aanleveren → adviseur vraagt op 22-06-2026 gemotiveerd uitstel → RVO verleent 3 weken uitstel → goedkeuring €410.000 × 40% × 25,8% Vpb",
                    "outcome": "€42.312 netto EIA-voordeel behouden door niet te gokken op een onvolledig antwoord op 29 juni."
                },
                {
                    "label": "Praktijkcasus B · Pro-forma bezwaar binnen 6 weken",
                    "title": "Herstel van afgewezen montage- en aansluitkosten via pro-forma bezwaarschrift",
                    "sector": "Metaalbewerking (Vpb-tarief 25,8%)",
                    "investment": "€90.000 montagekosten geschrapt in beschikking van 01-10-2026 (uiterste bezwaardatum 12-11-2026)",
                    "calculation": "Pro-forma bezwaar ingediend op 04-11-2026 → aanvultermijn benut met gesplitste factuurverklaring van 02-12-2026 → RVO herziet besluit volledig → €90.000 × 40% × 25,8% Vpb",
                    "outcome": "€9.288 netto belastingvoordeel volledig teruggehaald in bezwaar (zonder gang naar de rechter)."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Topvalkuil #1",
                    "title": "Denken dat je in de IB/Vpb-bezwaarfase bij de Belastingdienst kunt opkomen tegen een RVO-afwijzing",
                    "risk": "De Brochure EIA en het fiscale recht zijn glashelder: in het fiscale bezwaar tegen de Belastingdienst kunt u géén bezwaar maken tegen het besluit (de EIA-verklaring of afwijzing) dat RVO heeft genomen!",
                    "recovery": "Volg strikt de twee gescheiden sporen: technische/tijdigheidsgeschillen over de verklaring altijd binnen 6 weken bij RVO aanvechten; fiscale winst-/betalingsgeschillen bij de Belastingdienst."
                },
                {
                    "rank": "Topvalkuil #2",
                    "title": "De fatale 6-wekentermijn voor bezwaar laten verstrijken door te wachten op rapporten",
                    "risk": "Een te laat ingediend bezwaarschrift (ook één dag te laat!) wordt zonder inhoudelijke beoordeling niet-ontvankelijk verklaard onder de Awb.",
                    "recovery": "Dien bij dreigend tijdgebrek altijd een kort pro-forma bezwaarschrift in (eventueel digitaal/aangetekend) vóór week 6 en vraag daarin om een redelijke termijn voor de inhoudelijke gronden."
                },
                {
                    "rank": "Topvalkuil #3",
                    "title": "Een RVO-vragenbrief beantwoorden met vage marketingbrochures of tegenstrijdige mailtjes",
                    "risk": "RVO-beoordelaars zijn technisch onderlegd en prikken direct door verkooppraatjes heen; onvolledige antwoorden op een art. 4:5 Awb herstelverzuim leiden tot buiten-behandeling-stelling.",
                    "recovery": "Beantwoord iedere RVO-vraag genummerd, één-op-één met harde datasheets, berekeningen of getekende opdrachten — en vraag tijdig uitstel als bewijs nog in bewerking is."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. Portaalbericht direct openen", "detail": "Log na elke noreply@rvo.nl-notificatie dezelfde werkdag in via Mijn RVO, noteer de reactiedeadline en stuur een scan naar de verantwoordelijke adviseur."},
                {"step": "2. Vragenbrief punt-voor-punt analyseren", "detail": "Koppel elke vraag aan de exacte wettelijke eis van de Energielijst-code; vraag zo nodig vóór afloop van de reactietermijn gemotiveerd uitstel aan."},
                {"step": "3. Beschikking controleren op 6-wekenklok", "detail": "Vergelijk het goedgekeurde bedrag op de EIA-verklaring met de melding; schrijf bij afwijking direct de fatale bezwaartermijn (verzenddatum + 6 weken) in de agenda."},
                {"step": "4. Pro-forma bezwaar, gronden & hoorzitting", "detail": "Dien bij afwijzing tijdig (desnoods pro-forma) bezwaar bij RVO in, onderbouw met nieuw technisch/financieel bewijs en benut het wettelijke recht op een hoorzitting."}
            ],
            "nlBestPractice": (
                "Laat een bezwaarschrift tegen een afwijzende RVO-beschikking altijd samen opstellen door een technisch subsidie-adviseur én een jurist "
                "bestuursrecht: de techneut weerlegt de code-interpretatie met meetdata en schema's, terwijl de jurist toetst op het motiveringsbeginsel, "
                "het vertrouwensbeginsel (RVO-toelichting) en eventueel vervolgberoep bij het College van Beroep voor het bedrijfsleven (CBb)."
            ),
            "stackingLinks": [
                {"label": "RVO-Portaal: referentienummer & mailboxhygiëne", "relation": "Combineren", "targetModuleId": 26},
                {"label": "Dossieropbouw: vragenbrieven vooraf voorkomen", "relation": "Combineren", "targetModuleId": 27},
                {"label": "Jaarovergang 2026 → 2027 & foutief formulier herstellen", "relation": "Vervolgstap", "targetModuleId": 30}
            ]
        },
        "scenes": [
            {
                "title": "1. De RVO-Vragenbrief & Hersteltermijn (Art. 4:5 Awb)",
                "durationSec": 80,
                "citation": "RVO.nl EIA aanvragen; Algemene wet bestuursrecht art. 4:5",
                "spokenText": (
                    "Welkom bij de specialistmodule over RVO-vragenbrieven en bezwaarprocedures. Na het indienen van je EIA-aanvraag streeft RVO ernaar "
                    "binnen acht weken een beslissing te nemen. Maar bij twijfel over de technische eisen, de besteldatum of een generieke terugverdientijd "
                    "stuurt RVO een verzoek om aanvullende informatie — in de praktijk de vragenbrief genoemd. Die brief belandt in het RVO-portaal, "
                    "met alleen een notificatie van noreply-apestaartje-rvo-punt-nl. De reactietermijn is vaak kort: twee tot vier weken. Reageer je niet "
                    "of onvolledig, dan kan RVO de aanvraag buiten behandeling stellen op grond van artikel vier punt vijf van de Algemene wet bestuursrecht!"
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Vragenbrief & Herstelverzuim in Mijn RVO",
                    "subheading": "Snelle en precieze actie voorkomt buiten-behandeling-stelling",
                    "items": [
                        {"label": "Notificatiekanaal", "value": "Portaal + noreply@rvo.nl", "note": "De inhoud staat alleen in Mijn RVO; check onmiddellijk bij melding.", "tone": "primary"},
                        {"label": "Reactietermijn", "value": "Vaak 2–4 weken", "note": "Strikte termijn op grond van art. 4:5 Awb herstelverzuim.", "tone": "warning"},
                        {"label": "Te laat reageren", "value": "Buiten behandeling", "note": "Aanvraag wordt niet meer inhoudelijk beoordeeld (100% verlies!).", "tone": "error"},
                        {"label": "Oplossing bij tijdgebrek", "value": "Tijdig uitstel vragen!", "note": "Vraag vóór de einddatum gemotiveerd 2–4 weken extra termijn aan.", "tone": "success"}
                    ],
                    "callout": "Vraag uitstel altijd minimaal 3 werkdagen VÓÓR de einddatum aan met opgave van concrete reden."
                }
            },
            {
                "title": "2. Hoe Beantwoord Je een Technische Vragenbrief Effectief?",
                "durationSec": 80,
                "citation": "RVO Beoordelingspraktijk EIA 2026",
                "spokenText": (
                    "Veel adviseurs maken de fout om een vragenbrief te beantwoorden met een algemeen verkoopverhaal of door twintig losse offertes "
                    "ongeordend te uploaden. De RVO-adviseur zoekt echter een chirurgisch antwoord op de exacte zin uit de Energielijst die hij betwijfelt. "
                    "Werk daarom altijd met een genummerde reactiebrief: citeer letterlijk vraag één van RVO, geef een kort feitelijk antwoord, en "
                    "verwijs naar precies één gemarkeerde bijlage — bijvoorbeeld het pagina- en regelnummer op de datasheet of het eendraadschema. "
                    "Bel ook gerust even met de behandelaar als een vraag niet eenduidig is: dat voorkomt langs elkaar heen schrijven."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Gouden Regels bij het Beantwoorden van RVO-Vragenbrieven",
                    "subheading": "Denk als de RVO-techneut aan de andere kant van de tafel",
                    "items": [
                        {"label": "1. Vraag-voor-vraag structuur", "value": "1-op-1 genummerd", "note": "Beantwoord exact elke deelvraag; sla geen enkel subpunt over.", "tone": "primary"},
                        {"label": "2. Technische bewijsvoering", "value": "Datasheets, geen folders", "note": "Lever gecertificeerde specs (IE5, R-waarde, EMS, kWp-totaal), geen reclame.", "tone": "success"},
                        {"label": "3. Zuivere factuurkoppeling", "value": "Excel-aansluiting", "note": "Verbind factuurregels direct met de gemelde investeringssom zonder ruis.", "tone": "primary"},
                        {"label": "4. Vooroverleg behandelaar", "value": "Bel bij onduidelijkheid", "note": "Korte telefonische afstemming voorkomt een tweede vragenronde of afwijzing.", "tone": "neutral"}
                    ],
                    "callout": "Leg na verzending direct een bevestigings-PDF van uw antwoord vast met datum- en tijdstempel."
                }
            },
            {
                "title": "3. De 6-Weken Bezwaartermijn & Pro-Forma Bezwaar",
                "durationSec": 85,
                "citation": "Algemene wet bestuursrecht art. 6:7 & 7:2; RVO.nl EIA aanvragen",
                "spokenText": (
                    "Wat als RVO ondanks jouw toelichting een afwijzende beschikking stuurt, of slechts de helft van het bedrag goedkeurt op de EIA-verklaring? "
                    "Dan begint op grond van de Algemene wet bestuursrecht een keiharde, fatale bezwaartermijn van zes weken na de verzenddatum van het besluit. "
                    "Let op: één dag te laat is definitief niet-ontvankelijk! Heb je zes weken niet genoeg om bijvoorbeeld een nieuwe leveranciersverklaring "
                    "of onafhankelijke energieberekening op te stellen? Dien dan binnen die zes weken een beknopt pro-forma bezwaarschrift in. Daarmee zet "
                    "je de termijn veilig vast, waarna RVO een aanvullende termijn geeft voor de gronden en je kunt vragen om een formele hoorzitting."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Awb-Bezwaarprocedure bij RVO (6 Weken Fataal)",
                    "subheading": "Pro-forma bezwaar, aanvullende gronden, hoorzitting en beroep CBb",
                    "items": [
                        {"label": "Fatale bezwaartermijn", "value": "6 weken na verzenddatum", "note": "Kijk naar de datum op de RVO-beslissing (niet de dag van lezen!).", "tone": "error"},
                        {"label": "Pro-forma bezwaarschrift", "value": "Termijn veiligstellen", "note": "Korte brief 'ik maak bezwaar, gronden volgen' → RVO geeft aanvultermijn.", "tone": "success"},
                        {"label": "Hoorzitting (art. 7:2 Awb)", "value": "Persoonlijk toelichten", "note": "Leg technisch complexe cases mondeling uit aan de bezwaarcommissie van RVO.", "tone": "primary"},
                        {"label": "Vervolgstap bij afwijzing", "value": "Beroep bij CBb (6 wkn)", "note": "College van Beroep voor het bedrijfsleven oordeelt in hoogste instantie.", "tone": "neutral"}
                    ],
                    "callout": "Vergeet bij het indienen namens een klant nooit een door de klant ondertekende bezwaarvolmacht mee te sturen!"
                }
            },
            {
                "title": "4. Scheiding van Rechtsgangen: RVO vs. Belastingdienst",
                "durationSec": 80,
                "citation": "Brochure EIA §2.2.2; Wet IB 2001 / Awb bevoegdheidsverdeling",
                "spokenText": (
                    "Dit is het meest onderschatte juridische punt in heel de EIA-praktijk: de strikte scheiding van rechtsgangen tussen RVO en de Belastingdienst. "
                    "Veel accountants denken: 'Ach, RVO wees het af, dus dan vechten we dat later wel aan als de Belastingdienst de definitieve Vpb-aanslag oplegt.' "
                    "Dat werkt níet! De Brochure EIA stelt het ondubbelzinnig: in de fiscale bezwaar- en beroepsprocedure tegen de aanslag van de Belastingdienst "
                    "kun je géén bezwaar maken tegen het besluit dat je van RVO hebt ontvangen. De inspecteur is gebonden aan het wel of niet bestaan van de "
                    "RVO-EIA-verklaring. Technische kwalificatie en tijdige RVO-melding móéten dus altijd binnen zes weken bij RVO worden aangevochten!"
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Kritieke Bevoegdheidsverdeling: RVO vs. Belastingdienst",
                    "subheading": "Kies voor elk geschil het juiste loket — anders staat je klant machteloos",
                    "items": [
                        {"label": "Geschil over code / techniek / tijdige RVO-melding", "value": "Alleen bezwaar bij RVO!", "note": "Binnen 6 wkn bij RVO (daarna CBb). Belastinginspecteur mag RVO-afwijzing niet passeren.", "tone": "error"},
                        {"label": "Geschil over aanslag / betaling / 5-jr bijtelling", "value": "Bezwaar bij Belastingdienst", "note": "Fiscale bezwaarprocedure (6 wkn na aanslag) over o.a. ondernemerschap & desinvestering.", "tone": "primary"},
                        {"label": "Foutieve wisseltruc", "value": "Wachten op Vpb-aanslag", "note": "Wie RVO-bezwaar mist en wacht op de Vpb-aanslag, staat bij de inspecteur met lege handen.", "tone": "error"}
                    ],
                    "callout": "RVO gaat over de EIA-verklaring (Energielijst & 3-mnd melding); de Belastingdienst gaat over de belastingaangifte."
                }
            },
            {
                "title": "5. Rekencase: Herstel van €90.000 Afgewezen Montagekosten",
                "durationSec": 80,
                "citation": "Awb Bezwaarpraktijk RVO; Belastingdienst Vpb 25,8%",
                "spokenText": (
                    "Kijk hoe een goed georganiseerd bezwaar direct cash oplevert. Een metaalbedrijf krijgt op één oktober tweeduizendzesentwintig een "
                    "gedeeltelijke EIA-verklaring: RVO keurt de machine van driehonderdduizend euro goed, maar wijst negentigduizend euro aan leiding- en "
                    "montagekosten af omdat op de verzamelfactuur alleen 'diversen en bouwplaats' stond. Op vier november — acht dagen vóór het verlopen "
                    "van de fatale termijn op twaalf november — dient de adviseur een pro-forma bezwaarschrift in. Vervolgens levert de installateur een "
                    "gespecificeerde uren- en materialenstaat waaruit blijkt dat alle negentigduizend euro noodzakelijke aansluitkosten zijn. RVO herziet "
                    "het besluit en kent ruim negenduizend tweehonderdachtentachtig euro netto Vpb-voordeel alsnog toe!"
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Praktijkcase: Pro-Forma Bezwaar Redt €9.288 Netto",
                    "subheading": "Gedeeltelijke afwijzing wegens onduidelijke verzamelfactuur hersteld",
                    "items": [
                        {"label": "Verzenddatum RVO-besluit", "value": "01 oktober 2026", "note": "Machine €300k goed, maar €90k montagekosten geschrapt.", "tone": "warning"},
                        {"label": "Fatale bezwaartermijn", "value": "12 november 2026", "note": "6 weken na verzenddatum → pro-forma ingediend op 04-11-2026.", "tone": "primary"},
                        {"label": "Aanvulling gronden (02-12)", "value": "Gesplitste montage-staat", "note": "Onderbouwing dat alle €90k nodig was voor inbedrijfstelling machine.", "tone": "success"},
                        {"label": "Resultaat herziening", "value": "+ €9.288 netto Vpb", "note": "40% × €90.000 = €36.000 extra aftrek × 25,8% Vpb volledig hersteld.", "tone": "success"}
                    ],
                    "callout": "Accepteer een gedeeltelijke EIA-verklaring nooit blindelings; analyseer altijd of het geschrapte deel herstelbaar is."
                }
            },
            {
                "title": "6. Escalatie-Draaiboek voor Advieskantoren",
                "durationSec": 75,
                "citation": "Subvention Academy Kwaliteits- & Escalatieprotocol 2026",
                "spokenText": (
                    "Sluit deze specialistmodule af met een vast vierstappen-escalatiedraaiboek voor het hele team. Stap één: iedere notificatie van RVO "
                    "komt binnen via de gedeelde teammailbox en wordt binnen vierentwintig uur beoordeeld op deadline. Stap twee: bij vragenbrieven "
                    "antwoorden we chirurgisch met datasheets, óf vragen we ruim vóór de einddatum gemotiveerd uitstel aan. Stap drie: elke gedeeltelijke "
                    "of volledige afwijzing triggert automatisch een zes-weken bezwaartelling in het CRM, met standaard een pro-forma bezwaar als de bewijsgaring "
                    "langer duurt. En stap vier: vergeet nooit dat bezwaar bij de Belastingdienst een mislukte RVO-aanvraag niet kan repareren."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Escalatiedraaiboek RVO-Vragenbrieven & Bezwaar",
                    "subheading": "Zero-missers aanpak voor secretariaat, adviseurs & juristen",
                    "items": [
                        {"label": "1. Dag-1 Triage", "value": "24-uurs check portaal", "note": "Lees RVO-bericht direct bij notificatie; noteer reactie- of bezwaardeadline.", "tone": "primary"},
                        {"label": "2. Vragenbrief-respons", "value": "1-op-1 of tijdig uitstel", "note": "Lever exact gevraagd technisch bewijs of vraag uitstel vóór art. 4:5 vervaldatum.", "tone": "success"},
                        {"label": "3. Bezwaar bij RVO", "value": "≤ 6 weken (pro-forma)", "note": "Stuur volmacht mee, vul gronden aan en benut de hoorzitting (art. 7:2 Awb).", "tone": "warning"},
                        {"label": "4. Juiste rechtsgang", "value": "RVO/CBb vs. Inspecteur", "note": "Houd technisch RVO-spoor strikt gescheiden van fiscaal Belastingdienst-spoor.", "tone": "primary"}
                    ],
                    "callout": "Met tijdige triage, pro-forma bezwaar en onderbouwde hoorzittingen draai je veel onterechte kortingen terug."
                }
            }
        ],
        "quiz": [
            {
                "question": "Binnen welke wettelijke termijn moet een ondernemer bezwaar maken als hij het niet eens is met een (gedeeltelijk) afwijzende EIA-beslissing van RVO?",
                "options": [
                    "Binnen 2 weken na ontvangst",
                    "Binnen 6 weken na de verzenddatum van de beslissing",
                    "Op het moment dat hij aangifte Vpb doet, dus vaak een jaar later"
                ],
                "correct": 1,
                "explanation": "Op grond van de Algemene wet bestuursrecht (Awb art. 6:7) geldt voor een bezwaarschrift tegen een RVO-beslissing een fatale termijn van 6 weken na de verzenddatum.",
                "citation": "RVO.nl/subsidies-financiering/eia/ondernemers/aanvragen; Awb art. 6:7"
            },
            {
                "question": "Een klant heeft te laat gereageerd op een herstelverzoek (vragenbrief) en RVO heeft de aanvraag afgewezen. De boekhouder zegt: 'We claimen het gewoon in de Vpb-aangifte en gaan in bezwaar bij de Belastingdienst.' Klopt dat?",
                "options": [
                    "Ja, de Belastingdienst mag het besluit van RVO zelf overdoen",
                    "Nee, in de fiscale bezwaarprocedure bij de Belastingdienst kunt u geen bezwaar maken tegen het besluit dat u van RVO heeft ontvangen",
                    "Ja, zolang de machine maar nieuw was"
                ],
                "correct": 1,
                "explanation": "RVO-besluiten over de EIA-verklaring staan op eigen bestuursrechtelijke benen: in het fiscale bezwaar tegen de Belastingdienst kan niet tegen een RVO-beslissing worden opgekomen.",
                "citation": "Brochure EIA 2026, §2.2.2 Beoordeling van uw aangifte"
            },
            {
                "question": "Wat is de beste actie als een klant op dag 35 van de 6-weken bezwaartermijn nog wacht op essentiële meetgegevens van een machinefabrikant?",
                "options": [
                    "Wachten tot de gegevens binnen zijn op dag 50 en dan pas het bezwaarschrift sturen",
                    "Vóór dag 42 (binnen 6 weken) een pro-forma bezwaarschrift indienen bij RVO en om een termijn vragen voor het aanvullen van de inhoudelijke gronden",
                    "Een nieuwe EIA-aanvraag voor hetzelfde bedrijfsmiddel indienen"
                ],
                "correct": 1,
                "explanation": "De 6-wekentermijn is fataal. Met een tijdig pro-forma bezwaarschrift (inclusief volmacht) stelt u de termijn veilig en verleent RVO een redelijke aanvultermijn voor de onderbouwing.",
                "citation": "Algemene wet bestuursrecht art. 6:6 & 6:7"
            },
            {
                "question": "Wat riskeert een aanvrager als hij helemaal niet of te laat reageert op een RVO-vragenbrief (verzoek om aanvullende informatie) zonder uitstel te hebben aangevraagd?",
                "options": [
                    "RVO kent automatisch de helft van de aftrek toe",
                    "RVO kan de aanvraag buiten behandeling stellen (art. 4:5 Awb) of afwijzen",
                    "De termijn wordt automatisch met 3 maanden verlengd"
                ],
                "correct": 1,
                "explanation": "Als binnen de gestelde termijn van de vragenbrief (en zonder verleend uitstel) geen toereikende informatie volgt, kan RVO besluiten de aanvraag buiten behandeling te laten of af te wijzen.",
                "citation": "Awb art. 4:5; RVO.nl EIA controle"
            },
            {
                "question": "Welke instantie behandelt een beroepschrift als RVO het bezwaar tegen een afwijzende EIA-beschikking ongegrond verklaart?",
                "options": [
                    "De rechtbank sector belastingrecht",
                    "Het College van Beroep voor het bedrijfsleven (CBb)",
                    "De Tweede Kamer"
                ],
                "correct": 1,
                "explanation": "Het College van Beroep voor het bedrijfsleven (CBb) is de bevoegde bestuursrechter in geschillen over besluiten van RVO op grond van economische en subsidiewetgeving zoals EIA.",
                "citation": "Algemene wet bestuursrecht; CBb-jurisprudentie EIA"
            },
            {
                "question": "Wat moet een intermediair of adviseur altijd meesturen wanneer hij namens een ondernemer bezwaar indient tegen een RVO-beslissing?",
                "options": [
                    "Een kopie van het paspoort van de boekhouder",
                    "Een door de ondernemer (bevoegd bestuurder) ondertekende machtiging voor de bezwaarprocedure (indien niet al in dossier)",
                    "Een bankgarantie ter hoogte van 10% van de investering"
                ],
                "correct": 1,
                "explanation": "Op grond van art. 2:1 Awb kan RVO een schriftelijke machtiging verlangen waaruit blijkt dat de gemachtigde bevoegd is namens de ondernemer bezwaar in te dienen en te worden gehoord.",
                "citation": "Algemene wet bestuursrecht art. 2:1"
            }
        ],
        "onePager": [
            {"title": "RVO-Vragenbrief (Art. 4:5 Awb)", "body": "Notificatie via noreply@rvo.nl; strikte reactietermijn (vaak 2–4 wkn). Niet reageren = buiten behandeling!"},
            {"title": "Tijdig Uitstel Aanvragen", "body": "Redt de leverancier de deadline niet? Vraag minimaal enkele dagen VÓÓR einddatum gemotiveerd uitstel aan."},
            {"title": "1-op-1 Antwoordstructuur", "body": "Beantwoord elke vraag genummerd met datasheets, schema's en factuuraansluiting (geen marketingfolders)."},
            {"title": "Fatale Bezwaartermijn: 6 Weken", "body": "Bezwaar bij RVO moet binnen 6 weken na de verzenddatum van het besluit binnen zijn; 1 dag te laat = verval!"},
            {"title": "Pro-Forma Bezwaarschrift", "body": "Stelt de 6-wekentermijn veilig als technisch/financieel tegenbewijs nog wordt verzameld (volmacht meesturen!)."},
            {"title": "Hoorzitting & Beroep CBb", "body": "Gebruik de hoorzitting (art. 7:2 Awb) voor mondelinge uitleg; daarna eventueel beroep bij het CBb."},
            {"title": "Gescheiden Rechtsgangen", "body": "Tegen RVO-afwijzingen kun je géén bezwaar maken bij de Belastingdienst tijdens de fiscale aanslagprocedure!"},
            {"title": "Altijd Controleren", "body": "Check ook een positieve EIA-verklaring op het exact goedgekeurde bedrag — soms zijn ten onrechte posten geschrapt."}
        ]
    },
    {
        "id": 30,
        "code": "Module 30",
        "scheme": "EIA",
        "track": "RVO-Portaal, Bewijslast & Audit",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Jaarovergang EIA 2026 → 2027: Bestellen in December, Melden in Q1 & Codewijzigingen",
        "durationSec": 450,
        "durationLabel": "7:30",
        "estManualReadMin": 65,
        "teams": ["Alle teams", "Secretariaat", "Industrie", "Vastgoed"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026; RVO.nl/eia/energielijst (wijzigingen & voorstellen 2027); Belastingplan 2027 (voorstel 45,5%)",
        "legalBasis": "Art. 3.42 Wet IB 2001; Uitvoeringsregeling EIA 2001 (jaarlijkse Staatscourant-wijziging); Belastingplan 2027",
        "context": {
            "policyWhy": (
                "December is traditioneel de drukste en risicovolste maand voor subsidieadviseurs. Enerzijds bepaalt een handtekening vóór 31 december 2026 "
                "dat de Energielijst 2026 én het 2026-tarief van 40% gelden — ook als levering en melding pas in Q1 2027 plaatsvinden. Anderzijds publiceren "
                "RVO en de ministeries eind december de gewijzigde Energielijst 2027 in de Staatscourant én ligt voor 2027 het voorstel tot verhoging naar 45,5% EIA voor. "
                "Een adviesfout bij de jaarovergang — zoals in Q1 2027 per ongeluk het verkeerde portaalformulier kiezen — is direct fataal."
            ),
            "clientSignals": [
                "\"We tekenen op 22 december 2026 de koopovereenkomst, de levering is in mei 2027 — kunnen we de melding in februari 2027 onder EIA 2027 doen?\" → Stop! Besteldatum = 2026 → verplicht melden onder formulier 'EIA 2026' uiterlijk op 22 maart 2027!",
                "\"Ik hoorde dat de EIA in 2027 mogelijk stijgt van 40% naar 45,5%: moeten we alles uitstellen naar januari 2027?\" → Niet blind uitstellen! Check eerst de nieuwe Energielijst 2027 in de Staatscourant: vervalt of verscherpt de code per 1-1-2027 (zoals bijv. eerdere koudemiddel- of IE5-aanscherpingen), dan kost uitstellen de héle aftrek!",
                "\"We hebben eind december 2026 nog geen definitieve offerte, maar maken wel alvast op 29 december een 'pro-forma aanbetaling'\" → Gevaarlijk fiscaal spel! Alleen een echte bindende verplichting (koopovereenkomst) vóór 31-12 bepaalt het investeringsjaar 2026.",
                "\"De klant bouwt in Q4 2026 zelf een installatie (voortbrengingskosten) en koopt in Q1 2027 de rest aan\" → Splits Q4 2026 kosten (melden uiterlijk 31-03-2027 op formulier 2026!) van Q1 2027 kosten (formulier 2027).",
                "\"We willen onze innovatieve techniek volgend jaar wél op de Energielijst hebben\" → Houd voor de Energielijst van het volgende jaar altijd de jaarlijkse voorsteldeadline (1 september) bij RVO in de gaten!",
                "\"In januari 2027 is er pas geld op de rekening om de installatie af te rekenen; telt hij dan wel nog als 2026-investering?\" → Ja, het aangaan van de verplichting (orderdatum in 2026) bepaalt het investeringsjaar voor de EIA, zolang betaling en ingebruikname tijdig volgen!"
            ],
            "practiceCases": [
                {
                    "label": "Praktijkcasus A · December-order → Q1-melding",
                    "title": "Order op 23 december 2026, levering mei 2027, melding februari 2027 op formulier 2026",
                    "sector": "Voedselverwerking (Vpb-tarief 25,8%)",
                    "investment": "€250.000 warmtepomp / WTW-installatie besteld op 23-12-2026 (factuur & levering mei 2027)",
                    "calculation": "Uiterste melddatum = 23-03-2027 (Q1 2027). Keuze in Mijn RVO = verplicht formulier 'EIA 2026' → 40% EIA = €100.000 aftrek × 25,8% Vpb",
                    "outcome": "€25.800 netto belastingvoordeel in het 2026-fiscale jaar veiliggesteld zonder afwijzing op verkeerd formulierjaar."
                },
                {
                    "label": "Praktijkcasus B · Strategisch Splitsen Dec 2026 vs. Jan 2027",
                    "title": "Aangescherpte techniek in december 2026 bestellen vs. stabiele code in januari 2027",
                    "sector": "Logistiek & Productie (Vpb-tarief 25,8%)",
                    "investment": "€150.000 deel A (code verscherpt/vervalt per 01-01-2027) + €250.000 deel B (stabiele code, bij verhoging EIA naar 45,5% per 01-01-2027)",
                    "calculation": "Deel A in dec 2026 bestellen = zekerheid op 40% (€15.480 netto). Deel B uitstellen naar jan 2027 bij definitieve 45,5%: 45,5% × €250k = €113.750 aftrek (i.p.v. €100k) = +€3.548 extra netto voordeel!",
                    "outcome": "Weloverwogen jaareinde-advies (rekening houdend met codewijzigingen, Eerste Kamer-besluit, KIA-schijven en leveranciersprijzen) levert duizenden euro's extra op."
                }
            ],
            "pitfalls": [
                {
                    "rank": "Topvalkuil #1",
                    "title": "In Q1 2027 voor een december-2026-bestelling het formulier 'EIA 2027' kiezen",
                    "risk": "Omdat Mijn RVO vanaf januari ook de 2027-formulieren toont, klikken adviseurs in februari automatisch op het actuele jaar 2027 — maar RVO toetst dan aan de verkeerde Energielijst en kan de melding afwijzen.",
                    "recovery": "Controleer bij elke Q1-melding vóór verzending of de besteldatum in 2026 lag; selecteer dan verplicht het formulier 'EIA 2026'."
                },
                {
                    "rank": "Topvalkuil #2",
                    "title": "Blind uitstellen naar januari 2027 voor een hoger percentage zonder de Energielijst 2027 te checken",
                    "risk": "Zoals in 2026 gebeurde met fossiele cv-ketels, IE5-circulatiepompen, halogeenvrije koudemiddelen en warmtepomp-maxima, worden elk jaar per 1 januari eisen aangescherpt of codes geschrapt in de Staatscourant.",
                    "recovery": "Raadpleeg eind december de publicatie van de Energielijst 2027 in de Staatscourant / RVO-nieuwsbericht voordat je adviseert een bestelling over de jaarwisseling heen te tillen."
                },
                {
                    "rank": "Topvalkuil #3",
                    "title": "Vergeten dat ook de KIA-schijven en 2026-winstpositie meespelen bij december vs. januari",
                    "risk": "Een investering verschuiven van 2026 naar 2027 kan het totale KIA-investeringsvolume over de drempel of de hoge KIA-afbouwschijf tillen, of een winstgevend 2026-jaar missen terwijl 2027 verlieslatend is.",
                    "recovery": "Stem het bestelmoment in december altijd af met de accountant/fiscalist op zowel Vpb/IB-winstdruk, KIA-schijven als mogelijke prijsindexaties per 1 januari."
                }
            ],
            "advisoryWorkflow": [
                {"step": "1. December-pijplijn inventariseren", "detail": "Loop begin december alle lopende offertes na en inventariseer welke codes in 2027 dreigen te verscherpen of vervallen."},
                {"step": "2. Besteljaar-strategie afstemmen", "detail": "Weeg vóór 31 december af: zekerheid Energielijst 2026 (40%) + 2026-winst/KIA versus eventuele 2027-verruiming (45,5%-voorstel na definitieve wetgeving)."},
                {"step": "3. Q1-portaalprotocol handhaven", "detail": "Label alle december-orders in het CRM met 'MELDEN OP FORMULIER EIA 2026' en bewaak de 3-maanden einddata in januari–maart."},
                {"step": "4. Klanten informeren over Staatscourant & 1-septemberloket", "detail": "Informeer klanten tijdig over de definitieve Energielijst 2027 (eind december) en de deadline van 1 september voor nieuwe codevoorstellen."}
            ],
            "nlBestPractice": (
                "Maak in de eerste week van december op kantoor een speciale 'Jaarovergang-EIA Sprintlijst' voor alle adviseurs en het secretariaat. "
                "Markeer offertes met risico op codeverscherping (tekenen vóór 31-12-2026!) in rood en label alle in december getekende orders direct in "
                "het CRM als 'Q1-melding op 2026-formulier', zodat niemand in februari per ongeluk op de 2027-knop drukt."
            ),
            "stackingLinks": [
                {"label": "EIA 2026 spelregels, €460 mln budget & 2026 samentelbepaling", "relation": "Combineren", "targetModuleId": 1},
                {"label": "RVO-Portaal stap-voor-stap & formulierjaar-keuze", "relation": "Combineren", "targetModuleId": 26},
                {"label": "Wijzigingen, meerwerk & 3-jaars ingebruikname vanaf 1 jan", "relation": "Vervolgstap", "targetModuleId": 28}
            ]
        },
        "scenes": [
            {
                "title": "1. De Gouden December-Regel: Besteldatum Bepaalt Alles",
                "durationSec": 75,
                "citation": "RVO.nl/subsidies-financiering/eia/energielijst; Brochure EIA 2026",
                "spokenText": (
                    "Welkom bij module dertig over de jaarovergang tweeduizendzesentwintig naar tweeduizendzevenentwintig. In december staat elke "
                    "subsidieadvies-telefoon roodgloeiend. Onthoud daarom één onveranderlijke hoofdregel: het kalenderjaar waarin de koopovereenkomst wordt "
                    "getekend of de bestelling wordt geplaatst, bepaalt de toepasselijke Energielijst, het aftrekpercentage en het investeringsplafond! "
                    "Bestel je op drieëntwintig december tweeduizendzesentwintig? Dan geldt de Energielijst tweeduizendzesentwintig en het veertigprocents-tarief — "
                    "óók als de machine pas in de zomer van tweeduizendzevenentwintig geleverd wordt en je de melding pas in februari tweeduizendzevenentwintig doet."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Jaarovergang 2026 → 2027: Wat Bepaalt het Besteljaar?",
                    "subheading": "Datum van opdrachtbevestiging zet de fiscale regels onherroepelijk vast",
                    "items": [
                        {"label": "Toepasselijke Energielijst", "value": "Jaar van bestelling", "note": "Order 23-12-2026 = Energielijst 2026 (ook bij levering in 2027).", "tone": "primary"},
                        {"label": "EIA-% & Plafond 2026", "value": "40% · €460 mln budget", "note": "Incl. €153 mln plafond met 2026 VOF-samentelbepaling.", "tone": "success"},
                        {"label": "Melden in Q1 2027", "value": "Formulier EIA 2026!", "note": "In Mijn RVO móét je het formulier van het besteljaar kiezen.", "tone": "warning"},
                        {"label": "Uiterste melddatum", "value": "Order + 3 maanden", "note": "Besteld 23-12-2026 → melden uiterlijk 23-03-2027 (ook schrikkeljaren checken!).", "tone": "neutral"}
                    ],
                    "callout": "Factuurdatum en leveringsdatum in 2027 veranderen niets aan het investeringsjaar 2026 voor de EIA!"
                }
            },
            {
                "title": "2. Melden in Q1: De Portaalval van het Verkeerde Jaar",
                "durationSec": 70,
                "citation": "RVO.nl Mijn RVO; Brochure EIA 2026 §2.1",
                "spokenText": (
                    "Zodra de champagne van Oud en Nieuw is opgeruimd, opent in Mijn RVO het nieuwe aanvraagformulier voor tweeduizendzevenentwintig naast "
                    "het formulier voor tweeduizendzesentwintig. En precies daar gaat het in januari, februari en maart vaak mis! Een collega krijgt "
                    "een december-order op zijn bureau, logt in bij RVO en kiest routinematig het bovenste nieuwe formulier van het lopende jaar. "
                    "Gevolg: RVO toetst aan een andere Energielijst, ziet een besteldatum uit december in een verkeerd jaarformulier en wijst af of vraagt "
                    "herstel — wat na verstrijken van de drie maanden fataal kan zijn. Label decemberorders in het CRM daarom keihard als 2026-formulier!"
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "De 3 Grootste Q1-Valkuilen bij Decemberorders",
                    "subheading": "Voorkom onherstelbare formulier- en termijnfouten in januari–maart",
                    "items": [
                        {"label": "Valkuil 1 · Verkeerd portaaljaar", "value": "2027 i.p.v. 2026 kiezen", "note": "Bestelling in dec 2026 moet in Q1 2027 verplicht op formulier 'EIA 2026'.", "tone": "error"},
                        {"label": "Valkuil 2 · Korte februarimaand", "value": "30-11 → 28-02 (geen 30-02!)", "note": "Order 30 nov eindigt op laatste dag februari (28 feb); check kalender precies!", "tone": "warning"},
                        {"label": "Valkuil 3 · Voortbrenging Q4 vs Q1", "value": "Kwartaalgrens 31-12", "note": "Eigen bouwkosten uit Q4 2026 (formulier 2026) splitsen van Q1 2027 (formulier 2027).", "tone": "warning"}
                    ],
                    "callout": "Let op einde november: een bestelling op 29 of 30 november heeft als uiterste melddatum 28 februari!"
                }
            },
            {
                "title": "3. Codewijzigingen Eind December & Voorstellen voor de Lijst",
                "durationSec": 75,
                "citation": "RVO.nl/eia/energielijst; Wijzigingen Energielijst 2026; Staatscourant",
                "spokenText": (
                    "Waarom is de jaarwisseling inhoudelijk zo spannend? Elk jaar wordt de Energielijst aangepast via een wijziging van de Uitvoeringsregeling "
                    "EIA tweeduizendéén in de Staatscourant, traditiegetrouw gepubliceerd eind december. Bedrijfsmiddelen vallen af, eisen worden aangescherpt "
                    "of nieuwe technieken komen erbij. Kijk maar naar de les van één januari tweeduizendzesentwintig: fossiele cv-ketels als hoofdverwarming "
                    "verdwenen, circulatiepompen schoten omhoog naar IE5, warmtepompen kregen maximale investeringsbedragen én verplichte halogeenvrije koudemiddelen, "
                    "terwijl zon-PV juist werd verruimd naar honderd kilowattpiek. Voor innovatieve leveranciers geldt bovendien: voorstellen voor de volgende lijst moeten vóór één september binnen zijn."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Hoe Codewijzigingen Jaarlijks Werken (Les uit 2025 → 2026)",
                    "subheading": "Waarom eind december de Staatscourant doorslaggevend is",
                    "items": [
                        {"label": "Publicatie Energielijst 2027", "value": "Eind december 2026", "note": "Officiële Staatscourant-publicatie (wijziging Uitvoeringsregeling EIA 2001).", "tone": "primary"},
                        {"label": "Voorbeelden aanscherping 2026", "value": "IE5 / Halogeenvrij / Caps", "note": "Fossiele ketels weg; max investering warmtepomp; halogeenvrij verplicht.", "tone": "warning"},
                        {"label": "Voorbeelden verruiming 2026", "value": "PV ≤100 kWp / Aero-cabine", "note": "Ook adsorptiedrogers met WP, bio-isolatie en ombouw werktuigen verruimd.", "tone": "success"},
                        {"label": "Leveranciersvoorstel", "value": "Deadline 1 september", "note": "Nieuwe marktbrede techniek voordragen kan jaarlijks t/m 1 september.", "tone": "neutral"}
                    ],
                    "callout": "RVO organiseert bovendien in februari 2027 de jaarlijkse informatiebijeenkomst voor adviseurs over de nieuwe lijst."
                }
            },
            {
                "title": "4. Strategische Beslissing: Dec 2026 vs. Jan 2027 (Belastingplan 2027)",
                "durationSec": 80,
                "citation": "Belastingplan 2027 (voorstel 45,5% EIA); Brochure EIA 2026",
                "spokenText": (
                    "In december tweeduizendzesentwintig speelt een bijzondere strategische afweging. Enerzijds geldt in tweeduizendzesentwintig het vaste "
                    "percentage van veertig procent. Anderzijds ligt in het Belastingplan tweeduizendzevenentwintig het voorstel om de EIA per één januari "
                    "tweeduizendzevenentwintig te verhogen naar vijfenveertig komma vijf procent, afhankelijk van definitieve goedkeuring in december door "
                    "de Eerste Kamer. Moet jouw klant dan wachten tot januari? Alleen als je zeker weet — na controle van de Energielijst tweeduizendzevenentwintig — "
                    "dat de techniek zijn code en eisen behoudt, de leverancier de prijs niet verhoogt, en de verplaatsing fiscaal past binnen de winst en KIA-schijven!"
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Beslismatrix Jaareinde: Tekenen in Dec 2026 vs. Jan 2027",
                    "subheading": "Weeg tariefswinst (40% → 45,5% voorstel) af tegen coderisico & fiscaliteit",
                    "items": [
                        {"label": "Teken vóór 31-12-2026 als...", "value": "Code dreigt te vervallen", "note": "Of eisen worden in 2027 strenger (koudemiddel, IE-klasse, maximumbedrag).", "tone": "error"},
                        {"label": "Teken vóór 31-12-2026 als...", "value": "Hoge winst in 2026", "note": "Klant wil dit jaar belastingdruk verlagen of 2026 KIA-schijf optimaliseren.", "tone": "primary"},
                        {"label": "Overweeg 02-01-2027 als...", "value": "Code zeker + 45,5% aangenomen", "note": "Geen prijsstijging 1 jan + 5,5%-punt extra aftrek levert voordeel op in 2027.", "tone": "success"},
                        {"label": "Pas op voor schijncontracten", "value": "Alleen echte datum telt", "note": "Antedateren of schijnorders rond Oud en Nieuw zijn fiscaal strafbaar!", "tone": "error"}
                    ],
                    "callout": "Controleer in december altijd de Eerste Kamer-stemming over Belastingplan 2027 én de nieuwe Energielijst!"
                }
            },
            {
                "title": "5. Rekencase: Gedeeltelijke Jaarovergang-Splitsing (€400.000)",
                "durationSec": 75,
                "citation": "Brochure EIA 2026; Belastingplan 2027 voorstel; Vpb 25,8%",
                "spokenText": (
                    "Bekijk deze elegante jaareinde-strategie voor een logistiek bedrijf dat vierhonderdduizend euro wil investeren. Deel A van "
                    "honderdvijftigduizend euro betreft een techniek waarvan het maximum of de eisen per één januari tweeduizendzevenentwintig strenger worden. "
                    "Deel B van tweehonderdvijftigduizend euro betreft een stabiele code die blijft bestaan en in tweeduizendzevenentwintig meeprofiteert "
                    "als de voorgestelde verhoging naar vijfenveertig komma vijf procent definitief wordt. Door Deel A nog in december tweeduizendzesentwintig "
                    "te bestellen, is vijftienduizend vierhonderdtachtig euro netto veilig. En door Deel B naar twee januari tweeduizendzevenentwintig te schuiven, "
                    "stijgt het netto Vpb-voordeel met ruim drieduizend vijfhonderd achtenveertig euro extra!"
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekencase: Slim Splitsen Dec 2026 vs. Jan 2027",
                    "subheading": "€150k risico-code in dec 2026 + €250k stabiele code in jan 2027",
                    "items": [
                        {"label": "Deel A (dec 2026 besteld)", "value": "€150.000 → 40% EIA", "note": "Codezekerheid 2026 veiliggesteld; melden in Q1 2027 op formulier 2026 (€15.480 netto).", "tone": "primary"},
                        {"label": "Deel B (indien 40% in 2026)", "value": "€100.000 aftrek (€25.800)", "note": "Baseline bij bestellen in december 2026 (25,8% Vpb).", "tone": "neutral"},
                        {"label": "Deel B (jan 2027 bij 45,5%)", "value": "€113.750 aftrek (€29.348)", "note": "Indien definitief 45,5% in Belastingplan 2027 en code ongewijzigd.", "tone": "success"},
                        {"label": "Totale strategische meerwinst", "value": "+ €3.548 extra netto", "note": "Bovendien gespreid over twee KIA-investeringsjaren (check KIA-schijven!).", "tone": "success"}
                    ],
                    "callout": "Spreiden over december en januari kan óók duizenden euro's extra KIA opleveren!"
                }
            },
            {
                "title": "6. De Jaarovergang-Checklist voor Team & Secretariaat",
                "durationSec": 75,
                "citation": "Subvention Academy Jaarovergang Protocol 2026 → 2027",
                "spokenText": (
                    "Laten we deze laatste module van Pack twee afsluiten met een strakke jaarovergang-checklist. Één: inventariseer begin december alle "
                    "openstaande klantoffertes en toets ze aan mogelijke codewijzigingen. Twee: plan een kort akkoordgesprek met de accountant over winstdruk, "
                    "KIA-schijven en het Belastingplan voor tweeduizendzevenentwintig. Drie: check bij iedere decemberorder dat een getekende koopovereenkomst "
                    "vóór eenendertig december wordt gearchiveerd zonder antedatering. En vier: start in januari direct met het wegwerken van de decemberorders "
                    "op het formulier EIA tweeduizendzesentwintig binnen de drie-maanden termijn."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Weken Actieplan Jaarovergang EIA 2026 → 2027",
                    "subheading": "Van december-triage naar foutloze Q1-indiening",
                    "items": [
                        {"label": "Week 1–2 dec · Pijplijnscan", "value": "Offertes & risicocodes", "note": "Identificeer investeringen die vóór 31-12 getekend moeten worden.", "tone": "primary"},
                        {"label": "Week 3 dec · Fiscalist-check", "value": "KIA + Winst + 45,5%-status", "note": "Check Eerste Kamer-stemming & Staatscourant Energielijst 2027.", "tone": "warning"},
                        {"label": "31 dec · Contractborging", "value": "Echte besteldatum 2026", "note": "Archiveer digitaal tijdstempel van getekende opdrachtbevestigingen.", "tone": "success"},
                        {"label": "Q1 2027 · Portaalactie", "value": "Formulier EIA 2026!", "note": "Meld december-orders binnen 3 mnd op het 2026-formulier in Mijn RVO.", "tone": "primary"}
                    ],
                    "callout": "Gefeliciteerd — met Modules 16 t/m 30 beheers je nu de volledige praktijk van EIA Cat. B–F én het RVO-proces!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Een bedrijf tekent op 28 december 2026 de koopovereenkomst voor een warmtepomp die pas in juni 2027 wordt geleverd en gefactureerd. De adviseur meldt op 10 maart 2027. Welke Energielijst en welk formulierjaar gelden?",
                "options": [
                    "Energielijst 2027 en formulier EIA 2027 (vanwege melding en levering in 2027)",
                    "Energielijst 2026 en formulier EIA 2026 (want de besteldatum in 2026 is bepalend)",
                    "De klant mag kiezen tussen 2026 en 2027"
                ],
                "correct": 1,
                "explanation": "Voor zowel de toepasselijke Energielijst, het aftrekpercentage als het aanvraagformulier in Mijn RVO geldt het jaar waarin de bestelling/koopovereenkomst is getekend (2026).",
                "citation": "RVO.nl/subsidies-financiering/eia/energielijst"
            },
            {
                "question": "Een aannemer bestelt op 30 november 2026 een machine onder code 270106. Wat is de uiterste melddatum bij RVO (uitgaande van 28 dagen in februari 2027)?",
                "options": [
                    "30 maart 2027",
                    "28 februari 2027 (3 maanden na 30 november valt op de laatste dag van februari)",
                    "2 maart 2027"
                ],
                "correct": 1,
                "explanation": "De termijn van 3 maanden na 30 november eindigt op de laatste dag van de derde maand daarna: 28 februari 2027 (in een niet-schrikkeljaar).",
                "citation": "RVO.nl/subsidies-financiering/eia/ondernemers; Algemene termijnenwet"
            },
            {
                "question": "Wanneer wordt een jaarlijkse nieuwe Energielijst (zoals de Energielijst 2027) door de overheid doorgaans officieel bekendgemaakt?",
                "options": [
                    "Pas op 1 maart van het nieuwe jaar met terugwerkende kracht",
                    "Eind december in de Staatscourant (als wijziging van de Uitvoeringsregeling energie-investeringsaftrek 2001)",
                    "In mei tijdens de voorjaarsnota"
                ],
                "correct": 1,
                "explanation": "RVO geeft aan dat de nieuwe Energielijst meestal eind december officieel bekend wordt gemaakt in de Staatscourant via wijziging van de Uitvoeringsregeling EIA 2001.",
                "citation": "RVO.nl/subsidies-financiering/eia/energielijst"
            },
            {
                "question": "Tot welke datum kunnen leveranciers of ondernemers een voorstel indienen bij RVO om een nieuw bedrijfsmiddel op te nemen op de Energielijst 2027?",
                "options": [
                    "Tot en met 1 september 2026",
                    "Tot en met 31 december 2026",
                    "Het hele jaar 2027 door met terugwerkende kracht"
                ],
                "correct": 0,
                "explanation": "RVO hanteert jaarlijks 1 september als sluitingsdatum voor het indienen van voorstellen tot aanvulling of wijziging van de Energielijst voor het volgende kalenderjaar.",
                "citation": "RVO.nl/subsidies-financiering/eia/energielijst"
            },
            {
                "question": "Wat is het grootste risico als je een klant in december 2026 adviseert om te wachten met bestellen tot januari 2027 (bijv. vanwege een voorgestelde tariefsverhoging naar 45,5% in het Belastingplan 2027)?",
                "options": [
                    "Er is geen enkel risico, alle codes blijven altijd identiek",
                    "Per 1 januari kan de specifieke code op de nieuwe Energielijst zijn vervallen of technisch aangescherpt, of kan een KIA-/winstnadeel en prijsstijging het tariefvoordeel tenietdoen",
                    "RVO sluit in januari het digitale aanvraagportaal"
                ],
                "correct": 1,
                "explanation": "Elke jaarwisseling kunnen codes verdwijnen of strenger worden (zoals bij IE5, halogeenvrij of warmtepomp-maxima in 2026). Wachten zonder controle van de Energielijst 2027 en fiscale KIA/winstpositie is risicovol.",
                "citation": "Wijzigingen Energielijst 2026; Belastingplan 2027"
            },
            {
                "question": "Een ondernemer bouwt zelf een energiebesparende installatie (voortbrengingskosten): hij maakt €40.000 kosten in Q4 2026 en €60.000 kosten in Q1 2027 (ingebruikname april 2027). Hoe moet hij dit melden?",
                "options": [
                    "Alles samen in mei 2027 op het formulier 2027",
                    "De Q4 2026 voortbrengingskosten uiterlijk 31 maart 2027 op het formulier EIA 2026, en de Q1 2027 kosten uiterlijk 30 juni 2027 op het formulier EIA 2027",
                    "Alleen het gedeelte van Q1 2027 mag worden gemeld"
                ],
                "correct": 1,
                "explanation": "Voortbrengingskosten worden per kalenderkwartaal binnen 3 maanden na einde kwartaal gemeld op het formulier van het jaar waarin die kosten zijn gemaakt (2026 resp. 2027).",
                "citation": "RVO.nl/subsidies-financiering/eia/ondernemers/aanvragen"
            }
        ],
        "onePager": [
            {"title": "Besteljaar = Regeljaar", "body": "Datum van getekende opdrachtbevestiging bepaalt de Energielijst, het EIA-% en het plafond — nooit lever- of factuurdatum."},
            {"title": "Melden in Q1 = Formulier 2026", "body": "In dec 2026 besteld, in Q1 2027 gemeld? Kies in Mijn RVO verplicht het formulier 'EIA 2026'!"},
            {"title": "Staatscourant Eind December", "body": "Energielijst 2027 wordt eind december gepubliceerd; check afvallende of verscherpte codes vóór de jaarwisseling."},
            {"title": "Belastingplan 2027 (45,5%)", "body": "Check in december de definitieve wetgeving (voorstel 40% → 45,5% per 1-1-2027) voordat je orders doorschuift."},
            {"title": "Korte Februarimaand Let Op", "body": "Order op 29/30 november 2026 heeft uiterste melddatum op 28 februari 2027 (niet in maart!)."},
            {"title": "Voortbrengingskosten Q4 vs. Q1", "body": "Q4-kosten melden t/m 31 maart op formulier 2026; Q1-kosten melden t/m 30 juni op formulier 2027."},
            {"title": "1-September Voorsteldeadline", "body": "Leveranciersvoorstellen voor opname van nieuwe technieken op de volgende Energielijst moeten vóór 1 september binnen zijn."},
            {"title": "Fiscaal Verboden Antedateren", "body": "Maak nooit schijncontracten rond Oud en Nieuw; alleen de echte, aantoonbare besteldatum telt voor RVO en fiscus."}
        ]
    }
])

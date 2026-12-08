"""Subvention Academy Curriculum Pack 1: EIA 2026 Deel 1 (Modules 1..15)."""

MODULES = []

MODULES.extend([
    {
        "id": 1,
        "code": "Module 1",
        "scheme": "EIA",
        "track": "Fiscale Basis & Termijnen",
        "level": "Basis",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "EIA 2026: Spelregels, 40% Aftrek, €460 mln Budget & Samentelbepaling",
        "durationSec": 420,
        "durationLabel": "7:00",
        "estManualReadMin": 55,
        "teams": ["Alle teams", "Vastgoed", "Wonen", "Industrie", "Agrarisch", "IT", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026 (versie 05-03-2026), §1.1–1.4; Belastingdienst EIA 2026",
        "legalBasis": "Art. 3.42 Wet IB 2001; Art. 8 lid 1 Wet Vpb 1969; Uitvoeringsregeling energie-investeringsaftrek 2001 (Stcrt. 2025/2026)",
        "context": {
            "policyWhy": (
                "De Energie-investeringsaftrek (EIA) verlaagt via de inkomsten- of vennootschapsbelasting de netto "
                "investeringsdrempel voor ondernemers die kiezen voor bewezen energiebesparende technieken of duurzame "
                "energieopwekking met een langere terugverdientijd. Voor 2026 heeft het kabinet het beschikbare budget "
                "verhoogd van €431 miljoen naar €460 miljoen, zodat koplopers versneld van aardgas en fossiele pieklasten afstappen."
            ),
            "clientSignals": [
                '"We bestellen volgende week een nieuwe koelinstallatie of warmtepomp" → Toets vóór ondertekening direct op de Energielijst 2026 en vergelijk met ISDE of MIA\\Vamil.',
                '"We draaien dit jaar nog met aanloopverlies, dus fiscale aftrek heeft geen zin" → Check verliesverrekening (1 jaar carry-back en onbeperkt carry-forward) versus een cash-subsidie zoals ISDE.',
                '"We investeren zowel vanuit onze werk-BV als vanuit onze gezamenlijke VOF" → Waarschuw direct voor de nieuwe 2026-samentelbepaling voor het jaarmaximum van €153 miljoen.',
                '"De nieuwe machine staat al twee weken proef te draaien als demo" → Verifieer of het juridisch nog als een nieuw, niet eerder gebruikt bedrijfsmiddel kwalificeert.',
                '"We kopen zes kleine energiezuinige motoren van elk €600" → Controleer of ze functioneel één bedrijfsmiddel vormen om samen boven de drempel van €2.500 uit te komen.',
                '"We krijgen de factuur toch pas bij oplevering in het najaar?" → Corrigeer direct: voor de RVO-termijn telt de bestel- of koopdatum, nooit de factuurdatum.'
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Vennootschapsbelasting (25,8%-tarief)",
                    "title": "Industriële koel- en warmteterugwininstallatie bij voedingsproducent",
                    "sector": "Industrie (BV, winst > €200.000, Vpb-tarief 25,8%)",
                    "investment": "€300.000 besteld op 10-02-2026 (nieuw bedrijfsmiddel, code Energielijst 2026)",
                    "calculation": "40% EIA-aftrek = €120.000 extra winstaftrek × 25,8% Vpb-tarief",
                    "outcome": "€30.960 netto belastingvoordeel (~10,32% van de investering) bovenop reguliere afschrijving en eventuele KIA."
                },
                {
                    "label": "Casus B · Inkomstenbelasting (eenmanszaak met MKB-winstvrijstelling)",
                    "title": "Warmteterugwinning op bakkerijovens bij zelfstandig bakker",
                    "sector": "MKB / Voeding (IB-ondernemer in hoogste schijf 49,5%)",
                    "investment": "€45.000 besteld op 14-04-2026",
                    "calculation": "40% EIA = €18.000 aftrek × effectief IB-tarief na 12,7% MKB-winstvrijstelling (49,5% × 87,3% ≈ 43,21%)",
                    "outcome": "€7.778 netto IB-voordeel (~17,28% netto voordeel), plus extra winstaftrek via KIA in hetzelfde jaar."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Fatale valkuil",
                    "title": "Bestelling onder €2.500 per bedrijfsmiddel of gebruikt materieel melden",
                    "risk": "Tweedehands of eerder in gebruik genomen bedrijfsmiddelen zijn wettelijk uitgesloten (art. 3.42 Wet IB 2001), en losse aankopen onder €2.500 zonder functionele samenhang worden door RVO afgewezen.",
                    "recovery": "Geen herstel achteraf bij tweedehands aankoop. Bij samenhangende componenten vóór bestelling één geïntegreerde opdrachtbevestiging laten opstellen zodat de functionele eenheid boven €2.500 uitkomt."
                },
                {
                    "rank": "#2 Veelgemaakte fout",
                    "title": "Eigen vermogen- of winsttoets overslaan bij start-ups en vastgoed-BV's",
                    "risk": "Een onderneming met structurele verliezen of een stichting zonder Vpb-plicht verzilvert de 40% aftrek niet direct, waardoor cash-subsidies (ISDE/VEKI/DUMAVA) onbenut blijven.",
                    "recovery": "Maak vóór bestelling een meerjarige fiscale winstprognose met de accountant en vergelijk directe cash-regelingen; overweeg bij non-profit eventueel operational lease via een Vpb-plichtige lessor."
                },
                {
                    "rank": "#3 Dossier- en auditrisico",
                    "title": "Onjuiste kostentoerekening (grond, onderhoud, fooi of eigen uren zonder urenstaat)",
                    "risk": "Onderhoudscontracten, grondkosten, verwijderingskosten, financieringskosten en opslagen binnen een fiscale eenheid zijn niet subsidiabel; meemelden leidt tot correctie of boete.",
                    "recovery": "Laat de leverancier op de opdrachtbevestiging en eindfactuur een zuivere splitsing maken tussen aanschaf/montage van het bedrijfsmiddel en uitgesloten posten zoals onderhoud."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Fiscale subject- en winstcheck",
                    "detail": "Stel vast of de investeerder IB- of Vpb-plichtig ondernemer is, bepaal het marginale belastingtarief en toets of het om nieuwe, niet eerder gebruikte bedrijfsmiddelen gaat."
                },
                {
                    "step": "2. Drempel- en plafondtoets (2026-regels)",
                    "detail": "Check het minimum van €2.500 per bedrijfsmiddel en tel bij groepen of VOF-participaties alle 2026-investeringen op voor het maximum van €153 miljoen."
                },
                {
                    "step": "3. Vergelijk alternatieven vóór opdracht",
                    "detail": "Zet 40% EIA (~10,3% Vpb-voordeel) naast eventuele ISDE-, MIA\\Vamil- of VEKI-routes voordat de klant een handtekening zet."
                },
                {
                    "step": "4. Klok starten en RVO-melding indienen",
                    "detail": "Leg de exacte opdrachtdatum vast in het CRM, verzamel offertes en datasheets en dien binnen 3 maanden digitaal in via Mijn RVO met eHerkenning eH3."
                }
            ],
            "nlBestPractice": (
                "Bouw in het CRM bij ieder investeringsdossier een verplichte 'EIA-poortcheck' in vóór de klant tekent: "
                "leg fiscale entiteit (BV, IB of VOF), verwacht tarief (19%/25,8% Vpb of IB), netto investeringssom zonder "
                "onderhoud en de getekende opdrachtdatum direct vast met automatische herinnering op week 6 en week 10."
            ),
            "stackingLinks": [
                {"label": "Bewaking 3-maanden termijn & voortbrengingskosten", "relation": "Vervolgstap", "targetModuleId": 2},
                {"label": "Afweging EIA vs. KIA, MIA\\Vamil, ISDE, SCE & VEKI", "relation": "Alternatief", "targetModuleId": 4},
                {"label": "Samentelbepaling VOF, maatschap & fiscale eenheid", "relation": "Combineren", "targetModuleId": 5}
            ]
        },
        "scenes": [
            {
                "title": "1. Introductie & Kernvoordeel EIA 2026",
                "durationSec": 65,
                "citation": "Brochure EIA – Energielijst 2026, §1.1; Art. 3.42 Wet IB 2001",
                "spokenText": (
                    "Welkom bij de eerste module van de Subvention Academy over de Energie-investeringsaftrek, kortweg EIA, voor 2026. "
                    "Met de EIA mogen ondernemers die inkomsten- of vennootschapsbelasting betalen, veertig procent van een energiebesparende "
                    "investering extra aftrekken van hun fiscale winst, bovenop de gewone afschrijving. Bij het hoge vennootschapsbelastingtarief "
                    "van vijfentwintig komma acht procent levert dat netto zo'n tien komma drie procent voordeel op. Voor 2026 heeft de overheid "
                    "het beschikbare budget verhoogd naar vierhonderdzestig miljoen euro."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Energie-investeringsaftrek (EIA) 2026 in één oogopslag",
                    "subheading": "Fiscale winstaftrek voor IB- en Vpb-ondernemers · RVO & Belastingdienst",
                    "items": [
                        {"label": "Aftrekpercentage 2026", "value": "40%", "note": "Extra winstaftrek bovenop reguliere afschrijving", "tone": "primary"},
                        {"label": "Netto Vpb-voordeel", "value": "~10,3%", "note": "Bij 25,8% Vpb-tarief (7,6% bij 19% eerste schijf)", "tone": "success"},
                        {"label": "Rijksbudget 2026", "value": "€460 mln", "note": "Verhoogd t.o.v. €431 mln in 2025", "tone": "info"},
                        {"label": "Min. / Max. per jaar", "value": "€2.500 – €153 mln", "note": "Minimaal per bedrijfsmiddel; max per ondernemer", "tone": "neutral"}
                    ],
                    "callout": "Let op: EIA is géén cash-subsidie maar winstaftrek — fiscale winst (of carry-back/forward) is dus bepalend."
                }
            },
            {
                "title": "2. Drempels, Uitsluitingen & Samentelbepaling 2026",
                "durationSec": 75,
                "citation": "Belastingdienst EIA 2026; Brochure EIA 2026, §1.2–1.3",
                "spokenText": (
                    "Wanneer mag een klant de EIA toepassen? Allereerst moet het gaan om een nieuw, niet eerder gebruikt bedrijfsmiddel "
                    "dat op de Energielijst 2026 staat of voldoet aan een generieke besparingsnorm. Het minimale investeringsbedrag is "
                    "tweeduizend vijfhonderd euro per bedrijfsmiddel, en het jaarplafond ligt op honderddrieënvijftig miljoen euro. Let "
                    "scherp op de nieuwe samentelbepaling per één januari 2026: investeert een ondernemer zowel via zijn eigen onderneming "
                    "als via een samenwerkingsverband zoals een VOF of maatschap, dan worden beide investeringen voortaan bij elkaar opgeteld "
                    "voor dat maximum."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Wettelijke voorwaarden & aanscherping per 1 januari 2026",
                    "subheading": "Minimum, maximum en uitgesloten kostenposten",
                    "items": [
                        {"label": "Nieuw bedrijfsmiddel", "value": "Niet eerder gebruikt", "note": "Tweedehands of eerder elders gebruikt materieel is uitgesloten", "tone": "warning"},
                        {"label": "Ondergrens €2.500", "value": "Per bedrijfsmiddel", "note": "Meerdere aankopen alleen samenvoegen bij functionele eenheid", "tone": "primary"},
                        {"label": "Samentelbepaling 2026", "value": "Max. €153 mln totaal", "note": "Eigen onderneming + aandeel in VOF/maatschap samengeteld", "tone": "error"},
                        {"label": "Uitgesloten kosten", "value": "Grond, onderhoud, woning", "note": "Ook opslagen binnen fiscale eenheid en personenauto's uitgesloten", "tone": "neutral"}
                    ],
                    "callout": "Check altijd het 2026-totaal als een DGA of agrariër zowel in een BV/eenmanszaak als in een VOF investeert."
                }
            },
            {
                "title": "3. Klantgesprek-signalen in de Adviespraktijk",
                "durationSec": 70,
                "citation": "Subvention Adviespraktijk; Brochure EIA 2026 §1.4 & §2.1",
                "spokenText": (
                    "In klantgesprekken hoor je signalen die direct om een fiscale check vragen. Zegt een klant dat ze volgende week een "
                    "warmtepomp bestellen, dan moet je vóór het tekenen kiezen tussen EIA en ISDE. Hoort je een directeur zeggen dat zijn "
                    "BV dit jaar weinig winst maakt, reken dan uit of verliesverrekening voldoende snel waarde oplevert of dat een cash-subsidie "
                    "slimmer is. En beweert de controller dat factuurdatums leidend zijn voor de aanvraag, grijp dan meteen in omdat alleen "
                    "de opdrachtdatum de klok start."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Herken deze 4 signalen direct tijdens een klantgesprek",
                    "subheading": "Van losse opmerking naar gerichte fiscale actie",
                    "items": [
                        {"label": "\"We tekenen maandag de offerte\"", "value": "Keuzemoment EIA vs. ISDE", "note": "ISDE móét vóór tekenen; EIA binnen 3 mnd na bestelling", "tone": "warning"},
                        {"label": "\"Dit jaar draaien we verlies\"", "value": "Carry-back / Carry-forward", "note": "Toets liquiditeitseffect t.o.v. directe cash-subsidie", "tone": "info"},
                        {"label": "\"BV én VOF kopen samen in\"", "value": "Samentelbepaling checken", "note": "Voorkom overschrijding €153 mln of dubbele melding", "tone": "error"},
                        {"label": "\"Factuur volgt pas in Q4\"", "value": "Besteldatum telt!", "note": "Wachten op de factuur leidt vrijwel altijd tot afwijzing", "tone": "primary"}
                    ],
                    "callout": "Vraag in het eerste intakegesprek altijd naar getekende offertes, groepsstructuur en fiscale winstverwachting."
                }
            },
            {
                "title": "4. Praktijkrekenvoorbeelden: BV vs. Eenmanszaak",
                "durationSec": 70,
                "citation": "Belastingdienst Tarieven 2026; Art. 3.42 Wet IB 2001",
                "spokenText": (
                    "Hoe pakt die veertig procent aftrek uit in harde euro's? Neem een voedingsmiddelenbedrijf in de BV dat driehonderdduizend "
                    "euro investeert in een industriële koelinstallatie met warmteterugwinning. Veertig procent aftrek geeft honderdtwintigduizend "
                    "euro extra aftrekpost. Tegen het hoge vennootschapsbelastingtarief van vijfentwintig komma acht procent bespaart de klant "
                    "dertigduizend negenhonderdzestig euro netto, bovenop normale afschrijving. Bij een IB-ondernemer in de hoogste schijf met "
                    "MKB-winstvrijstelling loopt het netto voordeel op tot ruim zeventien procent van de investering."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekenvoorbeeld: BV (25,8% Vpb) vs. IB-ondernemer",
                    "subheading": "Netto belastingvoordeel verschilt sterk per rechtsvorm en schijf",
                    "items": [
                        {"label": "Casus A · BV-investering", "value": "€300.000", "note": "Industriële koel- en WTW-installatie (winst > €200k)", "tone": "neutral"},
                        {"label": "EIA-grondslag (40%)", "value": "€120.000 aftrek", "note": "Netto Vpb-besparing à 25,8% = €30.960 (~10,32%)", "tone": "success"},
                        {"label": "Casus B · IB-eenmanszaak", "value": "€45.000", "note": "Oven-WTW in hoogste schijf (49,5% na 12,7% MKB-vrijst.)", "tone": "neutral"},
                        {"label": "Netto IB-besparing", "value": "€7.778 (~17,3%)", "note": "Extra aantrekkelijk i.c.m. KIA voor kleinere investeringen", "tone": "primary"}
                    ],
                    "callout": "Let bij winst < €200.000 in de BV op het 19%-tarief (7,6% netto EIA): soms is Vpb-verschuiving of ISDE gunstiger."
                }
            },
            {
                "title": "5. Top-3 Valkuilen & Herstelkansen",
                "durationSec": 70,
                "citation": "RVO Jaarverslag EIA; Uitvoeringsregeling EIA 2001",
                "spokenText": (
                    "Waar gaat het in de praktijk het vaakst mis? De nummer één valkuil is het melden van tweedehands apparatuur of losse "
                    "aankopen onder de drempel van tweeduizend vijfhonderd euro. Tweedehands is nooit te herstellen. Een tweede fout is adviseren "
                    "zonder winsttoets bij een stichting of verlieslatende start-up, waardoor het fiscale voordeel verdampt. En als derde zien we "
                    "regelmatig facturen waarin onderhoudscontracten, grondwerk of interne marge binnen een fiscale eenheid zijn meegerekend."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Valkuilen bij aanvang van het EIA-traject",
                    "subheading": "Voorkom afwijzing en naheffing door tijdige dossiercontrole",
                    "items": [
                        {"label": "#1 Tweedehands / < €2.500", "value": "Wettelijk uitgesloten", "note": "Gebruikte middelen vervallen altijd; losse delen bundelen vóór order", "tone": "error"},
                        {"label": "#2 Geen fiscale winst", "value": "Stichting / Verlies-BV", "note": "Zonder IB/Vpb-plicht vervalt recht; check cash-regelingen eerst", "tone": "warning"},
                        {"label": "#3 Niet-subsidiabele kosten", "value": "Onderhoud & grond", "note": "Laat offertes en facturen splitsen in hardware/montage vs. service", "tone": "warning"}
                    ],
                    "callout": "Let op desinvesteringsbijtelling: vervreemding of uit gebruik nemen binnen 5 jaar leidt tot terugbetaling naar rato."
                }
            },
            {
                "title": "6. Adviesworkflow & Vervolgmodules",
                "durationSec": 70,
                "citation": "Subvention Kwaliteitshandboek EIA 2026",
                "spokenText": (
                    "Hoe borg je een vlekkeloze EIA-advisering? Doorloop altijd vier vaste stappen: doe eerst de winst- en subjectcheck, controleer "
                    "de ondergrens en het 2026-maximum inclusief eventuele VOF-participaties, leg de netto opbrengst naast ISDE of MIA en start "
                    "direct na opdrachtbevestiging de drie-maanden teller in het CRM. In de volgende module duiken we diep in die fatale "
                    "meldtermijn, voortbrengingskosten en meerwerk. Succes met de zes praktijkvragen!"
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "Subvention 4-stappenworkflow & aansluitende modules",
                    "subheading": "Van intake tot RVO-verklaring en belastingaangifte",
                    "items": [
                        {"label": "Stap 1 · Subject & Nieuw-check", "value": "IB/Vpb + Nieuwstaat", "note": "Controleer belastingplicht, tarief en nieuw-eis vóór opdracht", "tone": "primary"},
                        {"label": "Stap 2 · Drempel & Plafond", "value": "€2.500 – €153 mln", "note": "Toets functionele eenheid en 2026 VOF-samentelling", "tone": "info"},
                        {"label": "Stap 3 · Regelingkeuze", "value": "EIA vs. ISDE / MIA", "note": "Vergelijk netto contante waarde en aanvraagmoment", "tone": "success"},
                        {"label": "Stap 4 · CRM-klok & Portaal", "value": "Binnen 3 maanden", "note": "Vervolg: Module 2 (Termijnen), Module 4 (Samenloop), Module 5 (VOF)", "tone": "neutral"}
                    ],
                    "callout": "Vergeet niet: na de RVO-verklaring verwerkt de fiscalist of accountant de EIA actief in de IB- of Vpb-aangifte."
                }
            }
        ],
        "quiz": [
            {
                "question": "Een winstgevende productie-BV (Vpb-tarief 25,8%) koopt op 12 maart 2026 een nieuwe energiezuinige installatie voor €150.000 excl. btw en een los onderhoudscontract van €15.000. Hoeveel netto Vpb-voordeel levert de EIA 2026 op?",
                "options": [
                    "€15.480 netto Vpb-voordeel",
                    "€17.028 netto Vpb-voordeel",
                    "€60.000 netto Vpb-voordeel",
                    "€11.400 netto Vpb-voordeel"
                ],
                "correct": 0,
                "explanation": "Onderhoudscontracten komen niet in aanmerking voor EIA. Over €150.000 geldt 40% aftrek = €60.000 extra winstaftrek. Tegen 25,8% Vpb is het netto voordeel €60.000 × 25,8% = €15.480.",
                "citation": "Brochure EIA 2026, §1.1 & §1.3; Art. 3.42 Wet IB 2001"
            },
            {
                "question": "Een ondernemer heeft een eigen eenmanszaak én is voor 50% vennoot in een VOF. Beide entiteiten doen in 2026 grote energie-investeringen. Welke nieuwe regel geldt sinds 1 januari 2026?",
                "options": [
                    "Een VOF is per 2026 volledig uitgesloten van EIA-aftrek.",
                    "Investeringen in de eigen onderneming en het samenwerkingsverband worden bij elkaar opgeteld voor het maximum van €153 miljoen.",
                    "De VOF mag haar eigen plafond van €153 miljoen apart gebruiken naast dat van de eenmanszaak.",
                    "Alleen het hoogste van de twee investeringsbedragen telt mee voor de aangifte."
                ],
                "correct": 1,
                "explanation": "Per 1 januari 2026 geldt de nieuwe samentelbepaling: investeringen in een eigen onderneming en een gezamenlijk bedrijf (VOF/maatschap) worden per belastingplichtige samengeteld voor het jaarmaximum van €153 miljoen.",
                "citation": "Belastingdienst EIA 2026; Belastingplan 2026"
            },
            {
                "question": "Een ziekenhuis (stichting zonder Vpb-plicht) investeert €80.000 in energiezuinige klimaattechniek. Wat is jouw advies over de EIA 2026?",
                "options": [
                    "Gewoon aanvragen via Mijn RVO; RVO betaalt de 10,3% rechtstreeks uit als subsidie.",
                    "EIA is hier niet direct toepasbaar omdat de stichting geen IB/Vpb-ondernemer is; verwijs naar DUMAVA of overweeg operational lease via een Vpb-plichtige partij.",
                    "Gebruik de winstaftrek via de btw-aangifte van het ziekenhuis.",
                    "Dien de aanvraag in onder code 310000 met terugwerkende kracht."
                ],
                "correct": 1,
                "explanation": "Alleen ondernemers die inkomsten- of vennootschapsbelasting betalen kunnen EIA aftrekken. Maatschappelijk vastgoed zonder Vpb-plicht kijkt eerst naar DUMAVA (of operational lease via een Vpb-plichtige lessor).",
                "citation": "Art. 3.42 Wet IB 2001; Brochure EIA 2026 §1.1"
            },
            {
                "question": "Een melkveehouder koopt in één maand bij drie verschillende leveranciers losse energiebesparende componenten van €1.200, €1.400 en €900, zonder onderlinge technische koppeling. Komt dit in aanmerking voor EIA?",
                "options": [
                    "Ja, omdat het totaal €3.500 bedraagt en daarmee boven €2.500 ligt.",
                    "Nee, elk zelfstandig bedrijfsmiddel moet afzonderlijk minimaal €2.500 kosten.",
                    "Ja, mits alle drie binnen 3 maanden op één RVO-formulier worden ingediend.",
                    "Alleen als de boer in een VOF zit."
                ],
                "correct": 1,
                "explanation": "De drempel van €2.500 geldt per zelfstandig bedrijfsmiddel. Losse bedrijfsmiddelen zonder functionele samenhang mogen niet worden opgeteld om de €2.500-drempel te halen.",
                "citation": "Brochure EIA 2026, §1.2; Art. 3.42 Wet IB 2001"
            },
            {
                "question": "Een bedrijf verkoopt een met EIA gemelde warmtepomp na 3,5 jaar door aan een derde partij. Wat gebeurt er fiscaal?",
                "options": [
                    "Niets, want de 3-maanden meldingstermijn is destijds gehaald.",
                    "De Belastingdienst legt een desinvesteringsbijtelling op omdat het bedrijfsmiddel binnen 5 jaar wordt vervreemd.",
                    "De koper mag opnieuw 40% EIA claimen over de restwaarde.",
                    "RVO trekt de originele verklaring met boete van 100% in."
                ],
                "correct": 1,
                "explanation": "Wordt een bedrijfsmiddel binnen vijf jaar na aanvang van het investeringsjaar vervreemd of buiten gebruik gesteld, dan volgt een desinvesteringsbijtelling over de overdrachtsprijs (art. 3.47 Wet IB 2001).",
                "citation": "Art. 3.47 Wet IB 2001; Belastingdienst Desinvesteringsbijtelling"
            },
            {
                "question": "Een metaalbedrijf koopt een jong-gebruikte demonstratiemachine die zes maanden lang in de productiehal van de fabrikant is gebruikt voor eigen proefseries. Komt deze voor EIA 2026 in aanmerking?",
                "options": [
                    "Ja, mits de korting minstens 20% onder de catalogusprijs ligt.",
                    "Nee, want het bedrijfsmiddel is al eerder gebruikt en voldoet niet aan het nieuw-vereiste.",
                    "Ja, omdat het binnen Nederland blijft staan.",
                    "Alleen via een generieke maatwerkcode in Categorie B."
                ],
                "correct": 1,
                "explanation": "Voor EIA komen uitsluitend niet eerder gebruikte bedrijfsmiddelen in aanmerking. Zodra een machine feitelijk in gebruik is geweest, is EIA wettelijk uitgesloten.",
                "citation": "Brochure EIA 2026, §1.3 (Uitgesloten kosten)"
            }
        ],
        "onePager": [
            {"title": "1. Kernvoordeel 2026", "body": "40% extra aftrek van de fiscale winst bovenop reguliere afschrijving. Netto ca. 10,3% bij 25,8% Vpb en 7,6% bij 19% Vpb."},
            {"title": "2. Budget & Looptijd", "body": "Het 2026-budget bedraagt €460 miljoen (2025: €431 miljoen). Open loket met achteraf melden via Mijn RVO."},
            {"title": "3. Bandbreedte", "body": "Minimaal €2.500 per bedrijfsmiddel en maximaal €153 miljoen per ondernemer per kalenderjaar."},
            {"title": "4. Samentelbepaling 2026", "body": "Nieuw per 1-1-2026: investeringen in eigen bedrijf en VOF/maatschap worden per ondernemer opgeteld voor het €153 mln maximum."},
            {"title": "5. Nieuw-eis & Uitgesloten", "body": "Alleen nieuwe, ongebruikte bedrijfsmiddelen. Grond, woningen, onderhoud, vergunningen, financiering en interne fiscale-eenheid-marges vallen buiten de grondslag."},
            {"title": "6. Verliesjaren & Desinvestering", "body": "Bij fiscaal verlies schuift voordeel mee via carry-back (1 jr) of carry-forward. Verkoop binnen 5 jaar triggert desinvesteringsbijtelling."},
            {"title": "7. Melding & Bewijs", "body": "Binnen 3 maanden na besteldatum melden met eHerkenning eH3. Bewaar opdrachtbevestiging, datasheets, factuur en betaalbewijs."},
            {"title": "8. Eerste Klantcheck", "body": "Check altijd vóór tekenen: IB/Vpb-plicht, winstruimte, alternatieven (ISDE/MIA/VEKI) en exacte opdrachtdatum."}
        ]
    },
    {
        "id": 2,
        "code": "Module 2",
        "scheme": "EIA",
        "track": "Fiscale Basis & Termijnen",
        "level": "Basis",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Fatale 3-Maanden Termijn: Besteldatum vs. Voortbrengingskosten & Meerwerk",
        "durationSec": 450,
        "durationLabel": "7:30",
        "estManualReadMin": 60,
        "teams": ["Alle teams", "Secretariaat", "Industrie", "Vastgoed", "Agrarisch", "IT"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026 (versie 05-03-2026), §2.1 & §2.1.2; RVO.nl/eia/aanvragen",
        "legalBasis": "Art. 3.42 lid 5 Wet IB 2001; Art. 2 lid 1 Uitvoeringsregeling EIA 2001",
        "context": {
            "policyWhy": (
                "De 3-maanden meldingstermijn is een wettelijke vervaltermijn bedoeld om RVO en het Ministerie van Financiën "
                "actueel zicht te geven op het budgetbeslag van €460 miljoen gedurende het lopende jaar en schijnconstructies "
                "achteraf te voorkomen. Voor adviseurs en het secretariaat vormt termijnbewaking het scherpste beroepsrisico: "
                "één dag te laat melden betekent bij RVO onherroepelijk nul euro aftrek."
            ),
            "clientSignals": [
                '"De installateur komt pas over vier maanden leveren, dus we hebben alle tijd" → Grijp meteen in: de datum van opdrachtbevestiging of getekende koopovereenkomst start de 3-maanden klok.',
                '"We bouwen de proceslijn helemaal zelf met onze eigen technische dienst" → Splits in voortbrengingskosten: melden binnen 3 maanden ná afloop van elk kalenderkwartaal waarin kosten vallen.',
                '"Er is onderweg voor €45.000 aan extra appendages en leidingwerk bijbesteld" → Behandel meerwerk als nieuwe verplichting: apart melden binnen 3 maanden na de meerwerkopdracht.',
                '"We hebben op 18 december 2025 getekend en melden nu in februari 2026" → Kies in Mijn RVO het formulier van het besteljaar 2025, níet 2026!',
                '"We tekenen een turnkey-contract voor een complete nieuwe fabriekshal van €18 miljoen" → Neem vóór tekenen contact op met RVO voor een termijn- en deelmeldingafspraak (§2.1.2).',
                '"De offerte is onder voorbehoud van financiering getekend" → Onderzoek direct of sprake is van een ontbindende of opschortende voorwaarde, want een ontbindende voorwaarde laat de klok wél direct lopen!'
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Aanschafkosten vs. December-overgang",
                    "title": "Aanschaf warmtepompsysteem met bestelling eind december en meerwerk in voorjaar",
                    "sector": "Logistiek & Vastgoed (BV, 25,8% Vpb)",
                    "investment": "Hoofdopdracht €180.000 getekend op 19-12-2025; meerwerk €32.000 op 04-03-2026",
                    "calculation": "Melding 1: vóór 19-03-2026 op formulier 2025 (€180.000). Melding 2 (meerwerk): vóór 04-06-2026 op formulier 2026 (€32.000)",
                    "outcome": "€84.800 EIA-aftrek behouden (€21.878 netto Vpb-voordeel) verdeeld over de juiste besteljaren zonder afwijzing."
                },
                {
                    "label": "Casus B · Voortbrengingskosten in eigen beheer",
                    "title": "Eigenbouw restwarmte-wisselaarsysteem door interne technische dienst",
                    "sector": "Procesindustrie (BV, 25,8% Vpb)",
                    "investment": "Q1 2026: €65.000 (uren + componenten) · Q2 2026: €95.000",
                    "calculation": "Q1-kosten melden uiterlijk 30-06-2026 (3 mnd na 31 mrt); Q2-kosten uiterlijk 30-09-2026 (3 mnd na 30 jun)",
                    "outcome": "€160.000 totaal gemeld via twee tijdige kwartaalmeldingen → €64.000 EIA-aftrek (€16.512 netto Vpb-voordeel)."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Fatale valkuil",
                    "title": "Wachten op de factuur- of opleverdatum bij aanschafkosten",
                    "risk": "Zodra een klant een offerte voor akkoord ondertekent, per e-mail akkoord geeft of een koopovereenkomst sluit, gaat de 3-maanden vervaltermijn lopen. RVO kent geen coulance.",
                    "recovery": "Na verstrijken van 3 maanden is EIA voor die investering definitief verloren. Controleer bij twijfel of het om voortbrengingskosten gaat of dat opschortende voorwaarden de verplichting nog uitstelden."
                },
                {
                    "rank": "#2 Veelgemaakte fout",
                    "title": "Verkeerd kalenderjaarformulier kiezen bij jaarwisseling",
                    "risk": "Een bestelling op 20 december 2025 die op 15 februari 2026 op het 2026-formulier wordt gemeld, wordt op de verkeerde Energielijst getoetst en door de Belastingdienst/RVO gecorrigeerd.",
                    "recovery": "Trek bij foutief ingediend jaar direct vóór ommekomst van de 3 maanden de foute melding in en dien alsnog op het juiste besteljaarformulier in."
                },
                {
                    "rank": "#3 Dossier- en auditrisico",
                    "title": "Aanschaf vermommen als voortbrengingskosten of meerwerk vergeten",
                    "risk": "Een kant-en-klare installatie die bij één leverancier op bestelling wordt gekocht, kwalificeert fiscaal als aanschaf en niet als eigen voortbrenging; kwartaalmelding komt dan vaak te laat.",
                    "recovery": "Documenteer vooraf scherp: één leverancier levert en monteert = aanschafdatum; eigen bouw/engineering met losse deelinkopen = voortbrengingskosten."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Classificeer kostensoort: aanschaf vs. voortbrenging",
                    "detail": "Bepaal aan de hand van contracten en ureninzet of er sprake is van aankoop bij derden (besteldatum) of zelfvervaardiging (kwartaalsystematiek)."
                },
                {
                    "step": "2. Analyseer voorwaarden in het contract",
                    "detail": "Toets op ontbindende versus opschortende voorwaarden (zoals vergunning of financiering); alleen een opschortende voorwaarde schort het aangaan van de verplichting op."
                },
                {
                    "step": "3. Bereken de harde deadline & kies juist jaarformulier",
                    "detail": "Tel exact 3 kalendermaanden op bij de besteldatum (bijv. 30 nov → 28 feb) of kwartaaleinde en selecteer het portaalformulier van het besteljaar."
                },
                {
                    "step": "4. Monitor meerwerk, wijzigingen en turnkey-afspraken",
                    "detail": "Check na elke bouwvergadering op meerwerk (> €2.500 of substantieel) zodat een aanvullende melding tijdig binnen 3 maanden wordt ingediend."
                }
            ],
            "nlBestPractice": (
                "Vraag bij iedere nieuwe klant standaard het getekende akkoord-e-mailtje of de inkooporder op, niet alleen de "
                "later ontvangen orderbevestiging van de leverancier. Leg voor december-orders altijd een verplichte tweede "
                "vier-ogen check op het juiste jaarformulier in Mijn RVO vast."
            ),
            "stackingLinks": [
                {"label": "EIA 2026 basisregels, drempels & samentelbepaling", "relation": "Vervolgstap", "targetModuleId": 1},
                {"label": "EP-U Maatwerkadvies vóór eerste verplichting bij 210000", "relation": "Combineren", "targetModuleId": 7},
                {"label": "Foutloos melden in RVO-portaal (eH3 & jaarovergang)", "relation": "Vervolgstap", "targetModuleId": 25}
            ]
        },
        "scenes": [
            {
                "title": "1. De Fatale Vervaltermijn uitgelegd",
                "durationSec": 70,
                "citation": "Art. 3.42 lid 5 Wet IB 2001; Brochure EIA 2026, §2.1",
                "spokenText": (
                    "De duurste en meest voorkomende fout in de subsidiepraktijk is te laat melden bij RVO. De drie-maanden termijn is "
                    "namelijk een keiharde wettelijke vervaltermijn zonder pardonregeling. Gaat de termijn op tien mei om middernacht voorbij "
                    "en meldt de klant op elf mei, dan is de volledige veertig procent aftrek definitief verloren. Daarom moet jij als "
                    "adviseur of backoffice-medewerker de exacte juridische startdatum van elke verplichting feilloos kunnen aanwijzen."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Tijdslijn: wat start de fatale 3-maanden klok?",
                    "subheading": "Alleen het juridisch aangaan van de verplichting telt",
                    "items": [
                        {"label": "Offerte ontvangen", "value": "Telt NIET", "note": "Vrijblijvend voorstel zonder akkoord start geen termijn", "tone": "neutral"},
                        {"label": "Opdracht / Koopcontract", "value": "START KLOK", "note": "Schriftelijk, digitaal of per e-mail akkoord = dag 0", "tone": "primary"},
                        {"label": "Levering / Montage", "value": "Telt NIET", "note": "Vaak ligt dit al ná de 3-maanden deadline", "tone": "error"},
                        {"label": "Factuur / Betaling", "value": "Telt NIET", "note": "Betalingsmoment heeft geen invloed op melddatum", "tone": "error"}
                    ],
                    "callout": "Let op: 3 maanden vanaf 30 november eindigt op de laatste dag van februari (28 februari in 2026/2027)!"
                }
            },
            {
                "title": "2. Aanschafkosten vs. Voortbrengingskosten",
                "durationSec": 80,
                "citation": "Brochure EIA 2026, §2.1; Besluit Investeringsaftrek",
                "spokenText": (
                    "We maken altijd scherp onderscheid tussen aanschafkosten en voortbrengingskosten. Bij aanschaf bestelt de klant een "
                    "installatie bij een leverancier en moet de melding binnen drie maanden na die besteldatum binnen zijn. Maar bouwt "
                    "een fabriek een installatie grotendeels in eigen beheer met eigen monteurs en los ingekochte onderdelen? Dan spreken we "
                    "van voortbrengingskosten. Die meld je per kalenderkwartaal, uiterlijk binnen drie maanden na afloop van het kwartaal "
                    "waarin de kosten zijn gemaakt."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Aanschafkosten versus Voortbrengingskosten",
                    "subheading": "Twee wettelijke regimes voor de 3-maanden meldingstermijn",
                    "items": [
                        {"label": "Aanschafkosten", "value": "3 mnd na opdracht", "note": "Binnen 3 maanden na sluiten koopcontract of orderbevestiging", "tone": "primary"},
                        {"label": "Voortbrengingskosten", "value": "3 mnd na kwartaaleinde", "note": "Q1 vóór 1 juli, Q2 vóór 1 okt, Q3 vóór 1 jan, Q4 vóór 1 apr", "tone": "info"},
                        {"label": "Hybride projecten", "value": "Splitsen per component", "note": "Ingekocht hoofdsysteem = aanschaf; eigen arbeid/bouw = voortbrenging", "tone": "warning"},
                        {"label": "Turnkey / Mega-project", "value": "Vooroverleg RVO (§2.1.2)", "note": "Bij langlopende turnkey-contracten vooraf afspraak maken met RVO", "tone": "neutral"}
                    ],
                    "callout": "Een complete installatie laten bouwen door één hoofdaannemer blijft fiscaal aanschaf — géén eigen voortbrenging!"
                }
            },
            {
                "title": "3. Opschortende vs. Ontbindende Voorwaarden",
                "durationSec": 75,
                "citation": "Hoge Raad Jurisprudentie Investeringsaftrek; Brochure EIA §2.1",
                "spokenText": (
                    "Soms zegt een klant: we hebben wel getekend, maar onder voorbehoud van vergunning of bankfinanciering. Pas dan heel "
                    "goed op het juridische verschil. Bij een ontbindende voorwaarde komt de koopovereenkomst direct tot stand en loopt "
                    "de drie-maanden termijn dus meteen vanaf de handtekening. Alleen bij een zuivere opschortende voorwaarde komt de "
                    "verplichting pas tot stand op de dag dat die voorwaarde wordt vervuld. Controleer dus altijd de exacte tekst."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Contractclausules & Praktijksignalen in de gaten houden",
                    "subheading": "Kleine juridische woorden bepalen het verschil tussen toekenning en afwijzing",
                    "items": [
                        {"label": "Ontbindend voorbehoud", "value": "Verplichting ontstaat direct", "note": "Klok start op tekendatum; wacht nooit op de vergunning!", "tone": "error"},
                        {"label": "Opschortend voorbehoud", "value": "Verplichting uitgesteld", "note": "Pas na schriftelijke vervulling (bijv. definitief akkoord bank)", "tone": "success"},
                        {"label": "Order in december", "value": "Kies oud besteljaar", "note": "Besteld 19-12-2025, gemeld 10-02-2026 → formulier 2025 kiezen", "tone": "warning"},
                        {"label": "Raamovereenkomst", "value": "Per deelopdracht melden", "note": "Pas bij bindende afroeporder ontstaat een meldplichtige investering", "tone": "info"}
                    ],
                    "callout": "Bij twijfel over ontbindend vs. opschortend: altijd melden binnen 3 mnd na de eerste tekendatum (veilige route)."
                }
            },
            {
                "title": "4. Meerwerk, Mindere Kosten & Jaarovergang doorrekenen",
                "durationSec": 80,
                "citation": "Brochure EIA 2026, §2.1.2; RVO FAQ Meerwerk",
                "spokenText": (
                    "Wat als tijdens de bouw het bedrag verandert? Stel, een bedrijf bestelt op negentien december tweeduizend vijfentwintig "
                    "een warmtepomp voor honderdtachtigduizend euro. Die melding gaat uiterlijk negentien maart op het formulier van tweeduizend "
                    "vijfentwintig naar RVO. In maart blijkt tweendertigduizend euro extra leidingwerk nodig. Dat meerwerk is een nieuwe "
                    "verplichting: je meldt het los binnen drie maanden op het formulier van tweeduizend zesentwintig. Valt de eindfactuur "
                    "juist lager uit, dan geef je simpelweg het lagere werkelijke bedrag aan bij de belastingaangifte."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Casus: Decemberorder (€180k) + Voorjaarsmeerwerk (€32k)",
                    "subheading": "Correcte splitsing voorkomt afwijzing op verkeerde Energielijst",
                    "items": [
                        {"label": "Hoofdorder 19-12-2025", "value": "€180.000", "note": "Deadline 19-03-2026 op portaalformulier Energielijst 2025", "tone": "primary"},
                        {"label": "Meerwerkorder 04-03-2026", "value": "€32.000", "note": "Apart melden vóór 04-06-2026 op formulier Energielijst 2026", "tone": "info"},
                        {"label": "Totaal gemelde grondslag", "value": "€212.000", "note": "40% EIA = €84.800 aftrek → €21.878 netto Vpb (25,8%)", "tone": "success"},
                        {"label": "Minderwerk achteraf", "value": "Geen nieuwe melding", "note": "Lagere werkelijke kosten direct verwerken in Vpb/IB-aangifte", "tone": "neutral"}
                    ],
                    "callout": "Let op: meerwerk zelf moet ook aan de code-omschrijving én bij een nieuw bedrijfsmiddel aan de €2.500-eis voldoen."
                }
            },
            {
                "title": "5. Top-3 Termijnvalkuilen bij Adviseurs & Backoffice",
                "durationSec": 75,
                "citation": "RVO Bezwaar- en Beroepspraktijk EIA",
                "spokenText": (
                    "De drie gevaarlijkste valkuilen rondom termijnen zetten we scherp op een rij. Op één: vertrouwen op een factuurdatum "
                    "terwijl de verkoper drie maanden eerder al een mailtje met 'akkoord, ga maar bestellen' ontving. Op twee: een decemberorder "
                    "in februari op het nieuwe jaarformulier indienen, waarmee je toetst aan een mogelijk strengere lijst. En op drie: "
                    "omvangrijke meerwerkofficieel ongemeld laten terwijl de oorspronkelijke investering twintig procent is gestegen."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Termijnvalkuilen die direct aftrek kosten",
                    "subheading": "Waar RVO en Belastingdienst onverbiddelijk op afwijzen",
                    "items": [
                        {"label": "#1 E-mail akkoord negeren", "value": "Verborgen besteldatum", "note": "Ook een korte akkoord-mail geldt als bindende verplichting", "tone": "error"},
                        {"label": "#2 Verkeerd jaartal kiezen", "value": "Besteljaar ≠ Meldjaar", "note": "Dec-order melden in jan/feb moet op formulier vorig jaar", "tone": "warning"},
                        {"label": "#3 Meerwerk overslaan", "value": "Aftrek blijft steken", "note": "Zonder tijdige 2e melding geeft RVO maximaal eerste bedrag af", "tone": "warning"}
                    ],
                    "callout": "Een RVO-verklaring geldt als maximum: je mag bij aangifte minder claimen dan verklaard, maar nooit méér."
                }
            },
            {
                "title": "6. CRM-Bewaking & Checklist voor het Secretariaat",
                "durationSec": 80,
                "citation": "Subvention Procesprotocol Termijnbewaking",
                "spokenText": (
                    "Met een strak proces mis je nooit een deadline. Classificeer bij intake eerst of sprake is van aanschaf of eigen "
                    "voortbrenging. Lees eventuele voorbehouden na in het contract, bereken de uiterste datum en vul direct een wekelijks "
                    "signaal in tot de RVO-ontvangstbevestiging binnen is. Vergeet na elke bouwfase niet te vragen of er meerwerkopdrachten "
                    "zijn getekend. Test jezelf nu met de zes scenario-vragen!"
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Termijnbewaking (Adviseur & Secretariaat)",
                    "subheading": "Nul gemiste deadlines dankzij dubbele datumborging",
                    "items": [
                        {"label": "Stap 1 · Type bepalen", "value": "Aanschaf vs. Eigenbouw", "note": "Check leverancierscontracten en ureninzet eigen personeel", "tone": "primary"},
                        {"label": "Stap 2 · Juridische dag 0", "value": "Eerste bindende akkoord", "note": "Vraag naar e-mails, PO's en opschortende voorwaarden", "tone": "info"},
                        {"label": "Stap 3 · Formulierjaar", "value": "Jaar van verplichting", "note": "Bij jaarovergang dec/jan altijd vorig jaar selecteren", "tone": "warning"},
                        {"label": "Stap 4 · Meerwerk-check", "value": "Doorlopend tot oplevering", "note": "Vervolg: Module 7 (MWA-volgorde) & Module 25 (RVO-portaal)", "tone": "success"}
                    ],
                    "callout": "Bewaar altijd de PDF-ontvangstbevestiging van Mijn RVO met tijdstempel als sluitend bewijs in het dossier."
                }
            }
        ],
        "quiz": [
            {
                "question": "Een aannemer mailt op 14 april 2026: 'Akkoord met offerte #402 van €95.000 voor de warmtepomp, stuur de formele opdrachtbevestiging maar op.' Die formele bevestiging wordt op 28 april 2026 getekend, levering is op 10 juli. Wat is de veiligste uiterste RVO-melddatum?",
                "options": [
                    "10 oktober 2026 (3 maanden na levering)",
                    "14 juli 2026 (3 maanden na het schriftelijke akkoord per e-mail)",
                    "28 juli 2026 (3 maanden na ondertekening orderbevestiging)",
                    "30 september 2026 (3 maanden na kwartaaleinde Q2)"
                ],
                "correct": 1,
                "explanation": "Een onvoorwaardelijk schriftelijk akkoord per e-mail op een concrete offerte vormt juridisch al de verbintenis. De veiligste en RVO-bestendige vervaldatum is daarom 14 juli 2026.",
                "citation": "Brochure EIA 2026, §2.1; Art. 3.42 Wet IB 2001"
            },
            {
                "question": "Een koelhuis bouwt in eigen beheer een energiezuinige ammoniak-verdeelleiding. In Q1 2026 (jan–mrt) zijn €42.000 aan eigen uren en losse appendages geboekt; in Q2 2026 €58.000. Wanneer moeten deze voortbrengingskosten uiterlijk gemeld worden?",
                "options": [
                    "Binnen 3 maanden na de startdatum van de bouw voor het hele project tegelijk",
                    "Q1-kosten uiterlijk 30 juni 2026; Q2-kosten uiterlijk 30 september 2026",
                    "Alle kosten in één keer uiterlijk 31 december 2026",
                    "Binnen 3 maanden na indienstname van de leiding"
                ],
                "correct": 1,
                "explanation": "Voor voortbrengingskosten geldt de kwartaalregel: melden binnen 3 maanden na afloop van elk kalenderkwartaal waarin de kosten zijn gemaakt.",
                "citation": "Art. 3.42 lid 5 Wet IB 2001; Brochure EIA 2026 §2.1"
            },
            {
                "question": "Een machinebouwer tekent op 22 december 2025 een koopovereenkomst voor een warmtewisselaar (€110.000). De adviseur dient de melding op 10 februari 2026 in via Mijn RVO. Welk formulierjaar moet hij kiezen?",
                "options": [
                    "Formulier 2026, want de aanvraag wordt in 2026 ingediend.",
                    "Formulier 2025, omdat de verplichting in 2025 is aangegaan.",
                    "Beide jaren, en RVO kiest automatisch de gunstigste Energielijst.",
                    "Formulier 2026, mits de levering in 2026 plaatsvindt."
                ],
                "correct": 1,
                "explanation": "Het jaar waarin de verplichting wordt aangegaan (besteldatum 22-12-2025) bepaalt zowel het toepasselijke formulierjaar als welke jaargang van de Energielijst geldt.",
                "citation": "Brochure EIA 2026, §2.1.1"
            },
            {
                "question": "Een bedrijf bestelt een productielijn onder de clausule: 'Deze koopovereenkomst geldt onder de ontbindende voorwaarde dat de omgevingsvergunning vóór 1 augustus wordt verleend.' Wanneer begint de 3-maanden termijn?",
                "options": [
                    "Op de dag van ondertekening van de koopovereenkomst",
                    "Pas op de dag dat de omgevingsvergunning onherroepelijk is verleend",
                    "Op 1 augustus als de ontbindende voorwaarde is vervallen",
                    "Pas bij het betalen van de eerste aanbetaling"
                ],
                "correct": 0,
                "explanation": "Bij een ontbindende voorwaarde komt de verplichting direct bij ondertekening tot stand (en vervalt pas als niet wordt vergund). Alleen een opschortende voorwaarde schort de verplichting op.",
                "citation": "Belastingdienst / Hoge Raad jurisprudentie verplichtingenaangaan"
            },
            {
                "question": "Na een tijdige melding voor €120.000 wordt tijdens de bouw €28.000 aan aanvullend meerwerk voor energiezuinige componenten besteld, en uiteindelijk valt één post €5.000 lager uit. Wat moet de klant doen?",
                "options": [
                    "Niets aanpassen; RVO verhoogt de verklaring automatisch zodra de eindfactuur wordt opgestuurd.",
                    "Het meerwerk binnen 3 maanden na de meerwerkopdracht apart melden bij RVO; het €5.000 minderwerk hoeft niet opnieuw gemeld maar wordt bij de aangifte verwerkt.",
                    "Alleen het minderwerk apart melden binnen 3 maanden.",
                    "De hele oorspronkelijke melding intrekken en één nieuw totaalbedrag indienen."
                ],
                "correct": 1,
                "explanation": "Voor meerwerk ontstaat een nieuwe verplichting die binnen 3 maanden apart gemeld moet worden om extra EIA te krijgen. Lagere werkelijke kosten geef je zonder extra RVO-melding gewoon lager op bij de belastingaangifte.",
                "citation": "Brochure EIA 2026, §2.1 & RVO Praktijkregels"
            },
            {
                "question": "Een opdrachtbevestiging is getekend op 30 november 2026. Op welke datum verstrijkt de 3-maanden meldingstermijn uiterlijk?",
                "options": [
                    "28 februari 2027",
                    "2 maart 2027",
                    "1 maart 2027",
                    "30 maart 2027"
                ],
                "correct": 0,
                "explanation": "De termijn bedraagt 3 kalendermaanden. Heeft de derde maand geen 30e dag (februari 2027 heeft 28 dagen), dan eindigt de termijn op de laatste dag van die maand: 28 februari 2027.",
                "citation": "Algemene termijnenwet & Brochure EIA 2026 §2.1"
            }
        ],
        "onePager": [
            {"title": "1. Aanschafkosten", "body": "Melden binnen 3 kalendermaanden ná besteldatum, orderbevestiging of bindend akkoord per e-mail."},
            {"title": "2. Voortbrengingskosten", "body": "Eigen bouw/assemblage: melden binnen 3 maanden ná afloop van elk kalenderkwartaal waarin kosten zijn gemaakt."},
            {"title": "3. Verboden Datums", "body": "Factuur-, lever-, oplever-, installatie- en betaaldatum zijn nooit bepalend voor het startmoment van de 3-maanden klok."},
            {"title": "4. Jaarwisseling", "body": "Bestelling in december en melding in jan/feb/mrt? Kies in Mijn RVO altijd het formulier van het besteljaar."},
            {"title": "5. Ontbindend vs. Opschortend", "body": "Ontbindend voorbehoud start de termijn direct; alleen een zuiver opschortende voorwaarde stelt de verplichting uit."},
            {"title": "6. Meerwerk & Minderwerk", "body": "Meerwerk binnen 3 maanden apart melden als nieuwe verplichting. Minderwerk zonder hermelding lager opvoeren bij belastingaangifte."},
            {"title": "7. Turnkey-projecten", "body": "Bij complexe turnkey- of mega-contracten altijd vooraf afstemmen met RVO (§2.1.2) over deel- en termijnmeldingen."},
            {"title": "8. Dossierbewijs", "body": "Bewaar getekende offerte/PO, e-mailakkoord met datum en de RVO-ontvangstbevestiging met tijdstempel 7 jaar."}
        ]
    },
    {
        "id": 3,
        "code": "Module 3",
        "scheme": "EIA",
        "track": "Fiscale Basis & Termijnen",
        "level": "Basis",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Energielijst lezen: Specifieke [W]-codes vs. Generieke Maatwerkcodes (310000–450000)",
        "durationSec": 440,
        "durationLabel": "7:20",
        "estManualReadMin": 65,
        "teams": ["Alle teams", "Industrie", "Vastgoed", "Agrarisch", "IT"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026 (versie 05-03-2026), Hoofdstuk 3; RVO.nl/milieu-en-energielijst-2026",
        "legalBasis": "Uitvoeringsregeling energie-investeringsaftrek 2001, Bijlage (Energielijst 2026), Art. 3.42 Wet IB 2001",
        "context": {
            "policyWhy": (
                "De Energielijst 2026 is jaarlijks de wettelijke poortwachter van de EIA. Alleen investeringen die exact passen in een "
                "specifieke code-omschrijving of voldoen aan de terugverdientijd- en energiebesparingseisen van een generieke maatwerkcode "
                "krijgen een RVO-verklaring. Doordat technieken jaarlijks worden aangescherpt (zoals in 2026 naar IE5-motoren en "
                "halogeenvrije warmtepompen) is blind vertrouwen op oude lijsten levensgevaarlijk."
            ),
            "clientSignals": [
                '"De leverancier zegt dat hun warmtepomp altijd EIA krijgt" → Vertrouw nooit op een verkoopbrochure; toets het datasheet vóór bestelling op de exacte [W]-code van 2026.',
                '"Ons systeem staat niet letterlijk op de lijst, maar bespaart enorm veel gas" → Onderzoek direct generieke maatwerkcode 310000/410000 (gebouw) of 320000/420000 (proces).',
                '"Ons triple glas heeft Ug = 0,8 W/m²K in plaats van 0,7; kunnen we dan maar onder 310000 melden?" → Nee! Wat naar aard overeenkomt met een specifieke code is verboden onder een generieke code.',
                '"We betalen maar €0,11 per kWh, dus de terugverdientijd is 28 jaar" → Toets met de vaste RVO-energieprijzen uit code 310000/320000, niet met het actuele contracttarief!',
                '"We bouwen een compleet nieuwe fabriekshal en vragen 320000 aan" → Let op het verschil tussen bestaand (310000/320000) en nieuw/capaciteitsuitbreiding (410000/420000).',
                '"De adviseur van vorig jaar gebruikte code 211104 voor elke luchtwarmtepomp" → Controleer elk jaar opnieuw: in 2026 zijn codes hernummerd (211107) en koudemiddeleisen aangescherpt.'
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Generieke procescode 320000 (TVT 5–15 jaar)",
                    "title": "Maatwerk warmterecuperatie op bestaande industriële droogtunnel",
                    "sector": "Industrie (Inkoop 250.000 Nm³ gas/jaar → RVO-normprijs €0,83/Nm³)",
                    "investment": "€140.000 investering (niet specifiek omschreven als [W]-code op de lijst)",
                    "calculation": "Besparing 18.000 Nm³/jr × €0,83 (vaste RVO-prijs) = €14.940/jr → TVT = €140.000 / €14.940 = 9,37 jaar (binnen 5–15 jaar)",
                    "outcome": "Goedgekeurd onder 320000: 40% EIA = €56.000 aftrek → €14.448 netto Vpb-voordeel (25,8%)."
                },
                {
                    "label": "Casus B · Afgekeurde uitwijk van specifieke [W]-code naar generiek",
                    "title": "Vervanging ventilatoren met IE4-motoren i.p.v. verplichte IE5-norm",
                    "sector": "Logistiek bedrijfspand (Vpb-plichtig)",
                    "investment": "€38.000 ventilatie-aandrijvingen (op Energielijst 2026 staat specifieke [W]-eis ≥ IE5)",
                    "calculation": "Adviseur wil alsnog via code 310000 melden; RVO toetst dat het bedrijfsmiddel naar aard onder de specifieke code valt",
                    "outcome": "€0 voordeel (volledige afwijzing); met IE5-keuze vooraf (+€3.500 meerprijs) was €10.733 bruto / €4.274 netto behouden."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Fatale valkuil",
                    "title": "Net-niet-[W]-techniek proberen te redden via generieke code 310000/320000",
                    "risk": "De wettekst verbiedt expliciet om een investering die naar aard, gebruik en toepassing overeenkomt met een specifieke omschrijving (zoals een warmtepomp of glas) generiek te melden als zij één eis mist.",
                    "recovery": "Afwijzing door RVO is niet herstelbaar als de bestelling al geplaatst is. Alleen vóór bestelling bijsturen naar een component of type dat wél aan alle [W]-eisen voldoet."
                },
                {
                    "rank": "#2 Veelgemaakte fout",
                    "title": "Terugverdientijd berekenen met eigen energiecontractprijs of buiten bandbreedte",
                    "risk": "Onder 310000/410000 geldt een TVT van 5–25 jaar en onder 320000/420000 een TVT van 5–15 jaar, verplicht gerekend met RVO's gestaffelde normprijzen (€0,16–€0,29/kWh; €0,62–€1,16/Nm³).",
                    "recovery": "Herbereken tijdens bezwaar of aanvraag direct met de RVO-tabel uit de Energielijst 2026; let op dat < 5 jaar TVT (EML-verplicht!) uitgesloten blijft."
                },
                {
                    "rank": "#3 Dossier- en auditrisico",
                    "title": "Bestanddelen en maximumplafonds per code negeren",
                    "risk": "Een specifieke code bepaalt exact wat wel ('en bestaande uit:') en niet ('eventueel') meetelt en kent vaak een plafond in €/kW of €/m². Overig leidingwerk meemelden leidt tot gedeeltelijke afwijzing.",
                    "recovery": "Gebruik altijd de 'bestaande uit'-lijst op rvo.nl/milieu-en-energielijst-2026 als factuurcheck voordat de declaratie naar RVO gaat."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Bepaal categorie (A t/m G) en nieuw vs. bestaand",
                    "detail": "Plaats het project in de juiste hoofdcategorie (Gebouw A, Proces B, Transport C, Duurzaam D, Balancering E, Transitie F, Advies G) en bepaal vervanging vs. nieuwbouw."
                },
                {
                    "step": "2. Zoek eerst op specifieke [W]-codes en toets datasheets",
                    "detail": "Controleer of het middel specifiek omschreven is; vink elk technisch criterium (SCOP, Ug, koudemiddel, IE5, LM-79-19) en elk bestanddeel af op het fabrikantdatasheet."
                },
                {
                    "step": "3. Alleen indien niet specifiek omschreven: generieke route",
                    "detail": "Check 310000–450000 (of codes zonder [W]), toets historisch verbruik of branchestandaard en reken de TVT uit met de RVO-prijstabel 2026."
                },
                {
                    "step": "4. Controleer de 2026-wijzigingenlijst & bewijsvoering",
                    "detail": "Verifieer de wijzigingen per 1-1-2026 (o.a. halogeenvrij, IE5, vervallen cv-ketel) en archiveer berekeningen en datasheets bij het melddossier."
                }
            ],
            "nlBestPractice": (
                "Sla bij elke [W]-aanvraag een afgevinkte 'Code-checklist PDF' op in het klantdossier waarin naast het officiële "
                "fabrikantdatasheet exact staat aangegeven welk regelnummer van de RVO-codeomschrijving 2026 door welk technisch "
                "getal wordt bewezen — dat halveert de doorlooptijd bij een RVO-vragenbrief."
            ),
            "stackingLinks": [
                {"label": "Specifieke vs. pakketmelding in bedrijfsgebouwen (210000)", "relation": "Vervolgstap", "targetModuleId": 6},
                {"label": "Afbakening Cat. B Processen vs. Cat. A Gebouwen", "relation": "Vervolgstap", "targetModuleId": 12},
                {"label": "Milieulijst MIA\\Vamil 2026 naast Energielijst leggen", "relation": "Alternatief", "targetModuleId": 31}
            ]
        },
        "scenes": [
            {
                "title": "1. Structuur van de Energielijst 2026 (Cat. A t/m G)",
                "durationSec": 70,
                "citation": "Brochure EIA – Energielijst 2026, Hoofdstuk 3",
                "spokenText": (
                    "De Energielijst 2026 is het officiële handboek van RVO en telt zeven overzichtelijke categorieën: A voor bedrijfsgebouwen, "
                    "B voor processen, C voor transportmiddelen, D voor duurzame energie, E voor energiebalancering, F voor energietransitie "
                    "en G voor energieadvies, EP-U maatwerkadvies en de blowerdoortest. Let op een gouden regel bij het zoeken: check altijd "
                    "de jaargang die hoort bij de besteldatum en controleer de lijst met tweeduizend zesentwintig wijzigingen, want codes "
                    "worden elk jaar aangescherpt of geschrapt."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "De 7 Categorieën van de Energielijst 2026",
                    "subheading": "Systematisch navigeren in hoofdstuk 3 van de Brochure EIA",
                    "items": [
                        {"label": "Cat. A & G · Gebouwen", "value": "21xxxx & 27xxxx", "note": "Gebouwschil, warmtepompen, 210000, MWA & blowerdoortest", "tone": "primary"},
                        {"label": "Cat. B · Processen", "value": "22xxxx / 320000", "note": "Industrie, koeling, kassen, datacenters & teeltruimten", "tone": "info"},
                        {"label": "Cat. C · Transport", "value": "23xxxx", "note": "Vervoer van A naar B (let op: werkmaterieel is vaak Cat. B!)", "tone": "neutral"},
                        {"label": "Cat. D, E & F · Energie", "value": "25xxxx – 26xxxx", "note": "Duurzame opwek, accu's, Power-to-heat & transitie", "tone": "success"}
                    ],
                    "callout": "Jaarwijziging 2026: o.a. IE5-motoren verplicht (IE4 vervalt), cv-ketels als hoofdverwarming geschrapt, nieuwe biobased codes."
                }
            },
            {
                "title": "2. Specifieke [W]-codes vs. Generieke Maatwerkcodes",
                "durationSec": 80,
                "citation": "Brochure EIA 2026, §3 Inleiding (Specifiek vs. Generiek)",
                "spokenText": (
                    "Op de lijst zie je achter bijna elke specifieke code de letter W tussen blokhaken staan. Dat betekent dat het om een "
                    "wettelijk afgebakend bedrijfsmiddel gaat: iedere millimeter, SCOP-waarde of koudemiddeleis in die tekst is bindend. "
                    "Voldoet een innovatieve oplossing die niet op de lijst staat wél aan energiebesparing? Dan gebruik je een van de "
                    "generieke maatwerkcodes, zoals driehonderdtienduizend voor bestaande gebouwen of driehonderdtwintigduizend voor "
                    "bestaande processen. Maar een net-niet W-investering generiek melden is streng verboden."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Specifieke [W]-code of Generieke Maatwerkcode?",
                    "subheading": "310000 / 410000 (Gebouwen) vs. 320000 / 420000 (Processen) vs. 340000 / 440000 / 450000",
                    "items": [
                        {"label": "[W]-code (Specifiek)", "value": "Exacte tech-eisen", "note": "Datasheet moet 100% matchen; meestal geen losse TVT-berekening nodig", "tone": "primary"},
                        {"label": "310000 / 410000 (Cat. A)", "value": "TVT 5 – 25 jaar", "note": "Bestaande (310000) vs. nieuwe gebouwen (410000) op RVO-normprijzen", "tone": "info"},
                        {"label": "320000 / 420000 (Cat. B)", "value": "TVT 5 – 15 jaar", "note": "Bestaande processen (320000) vs. nieuwe/uitbreiding (420000)", "tone": "info"},
                        {"label": "Harde uitsluitingsregel", "value": "Geen ontsnapping!", "note": "Wat naar aard past onder een specifieke code mag nooit naar 310k/320k", "tone": "error"}
                    ],
                    "callout": "Codes zonder [W] in de Energielijst zijn illustratieve voorbeelden van generieke maatwerkcodes (zoals 340000/440000/450000)."
                }
            },
            {
                "title": "3. Hoe lees je 'Bestemd voor', 'Bestaande uit' en Maximumbedragen?",
                "durationSec": 75,
                "citation": "Brochure EIA 2026, §3 Leeswijzer; Code 210403/220212",
                "spokenText": (
                    "Een veelgemaakte beginnersfout is alleen de titel van een code lezen. Een EIA-code bestaat uit vier verplichte lagen. "
                    "Eerst 'Bestemd voor': klopt het gebruiksdoel wel? Daarna 'en bestaande uit': alles wat daar staat telt mee, eventuele "
                    "tussen haakjes geplaatste posten alleen als ze expliciet genoemd zijn. Vervolgens staan er harde technische eisen en "
                    "vaak een maximum investeringsbedrag per vierkante meter of per kilowatt. Zelfs als je de rest apart zou willen melden, "
                    "blijft dat codeplafond gelden voor de hele investering."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "De 4 lagen van een [W]-code lezen vóór je bestelt",
                    "subheading": "Waar RVO technisch en financieel op toetst",
                    "items": [
                        {"label": "1. 'Bestemd voor'", "value": "Doel & contextcheck", "note": "Bijv. uitsluiting van woningen of koel/vriesruimten bij dakisolatie", "tone": "primary"},
                        {"label": "2. 'En bestaande uit'", "value": "Limitatieve opsomming", "note": "Niet-genoemde leidingen, ketels of civiele kosten vallen af", "tone": "info"},
                        {"label": "3. '(Eventueel)'-posten", "value": "Alleen als aanwezig", "note": "Bijv. opslagvat of regelsoftware; check voetnoten en normen (NEN-EN)", "tone": "neutral"},
                        {"label": "4. Maximumplafond", "value": "€/kW of €/m² limiet", "note": "Opsplitsen onder een tweede code om plafond te omzeilen is verboden", "tone": "error"}
                    ],
                    "callout": "Check altijd of bij een nieuw proces (420000) niet eigenlijk deels vervanging (320000) plaatsvindt."
                }
            },
            {
                "title": "4. Rekenvoorbeeld Generieke Code 320000 met RVO-prijstabel",
                "durationSec": 75,
                "citation": "RVO.nl/milieu-en-energielijst-2026/320000 & Berekenen TVT EIA",
                "spokenText": (
                    "Laten we de terugverdientijd van een generieke code doorrekenen. Een fabriek investeert honderdveertigduizend euro in "
                    "een maatwerk-warmteterugwinning op een bestaande droogtunnel die niet specifiek op de lijst staat. Het bedrijf verbruikt "
                    "tweehonderdvijftigduizend kuub aardgas per jaar. In de RVO-tabel valt dat in de schijf van drieëntachtig cent per kuub. "
                    "Met achttienduizend kuub besparing is dat veertienduizend negenhonderdveertig euro per jaar, wat een terugverdientijd geeft "
                    "van negen komma vier jaar. Keurig tussen vijf en vijftien jaar onder code driehonderdtwintigduizend!"
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "TVT-berekening onder generieke procescode 320000 (2026)",
                    "subheading": "Verplicht rekenen met gestaffelde RVO-energieprijzen (niet eigen tarief!)",
                    "items": [
                        {"label": "RVO-gasprijs 2026", "value": "€0,83 / Nm³", "note": "Staffel 170k–1M Nm³/jr (€1,16 ≤170k · €0,72 1–10M · €0,62 >10M)", "tone": "info"},
                        {"label": "RVO-elektraprijs 2026", "value": "€0,21 / kWh", "note": "Staffel 50k–10M kWh/jr (€0,26 ≤10k · €0,29 10–50k · €0,16 >10M)", "tone": "neutral"},
                        {"label": "Maatwerk WTW (€140k)", "value": "TVT = 9,37 jaar", "note": "18.000 Nm³ × €0,83 = €14.940/jr → binnen bandbreedte 5–15 jaar", "tone": "success"},
                        {"label": "Netto EIA-opbrengst", "value": "€14.448 (25,8% Vpb)", "note": "40% aftrek = €56.000 grondslagvermindering", "tone": "primary"}
                    ],
                    "callout": "Bespaart een techniek zowel gas als stroom? Tel dan beide kostenbesparingen op in één TVT-berekening!"
                }
            },
            {
                "title": "5. Top-3 Valkuilen bij het Lezen van de Energielijst",
                "durationSec": 70,
                "citation": "Brochure EIA 2026, §3; RVO Wijzigingen 2026",
                "spokenText": (
                    "Pas op voor drie hardnekkige valkuilen op de Energielijst. De eerste kennen we nu: een techniek die net niet aan de "
                    "specifieke W-eisen voldoet tóch onder driehonderdtienduizend of driehonderdtwintigduizend proberen te schuiven. Dat wordt "
                    "altijd afgewezen. Ten tweede: rekenen met het eigen energiecontract of vergeten dat onder vijf jaar terugverdientijd "
                    "de Erkende Maatregelenlijst geldt. En ten derde: verouderde brochures gebruiken terwijl een code in tweeduizend "
                    "zesentwintig is aangepast."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Fouten bij codekeuze & technische toetsing",
                    "subheading": "Waarom RVO meldingen op code-niveau afwijst",
                    "items": [
                        {"label": "#1 Uitwijken naar generiek", "value": "Wettelijk verboden", "note": "Bijv. HR+++ glas met Ug = 0,8 melden onder 310000 wordt afgewezen", "tone": "error"},
                        {"label": "#2 Verkeerde energieprijs", "value": "Eigen tarief gebruikt", "note": "Gebruik uitsluitend RVO-normprijzen 2026 en toets TVT ≥ 5 jaar (EML-grens)", "tone": "warning"},
                        {"label": "#3 Oude brochure 2024/2025", "value": "Aangescherpte 2026-eis", "note": "O.a. HFK-koudemiddel uitgesloten bij L/W-warmtepomp & IE4 vervallen", "tone": "warning"}
                    ],
                    "callout": "Let bij nieuwbouwprocessen (420000) extra op: referentie is het branchegemiddelde, géén eigen oud verbruik!"
                }
            },
            {
                "title": "6. Praktische Code-Checklist voor Elk Adviesdossier",
                "durationSec": 70,
                "citation": "Subvention Technisch Dossierprotocol EIA 2026",
                "spokenText": (
                    "Rond elk technisch advies af met vier heldere stappen. Bepaal eerst de hoofdcategorie en of het gaat om een bestaand of "
                    "nieuw bedrijfsmiddel. Zoek daarna altijd eerst naar een specifieke W-code en leg elk vereist meetcijfer naast het "
                    "datasheet van de fabrikant. Alleen als er géén specifieke code bestaat, open je het generieke spoor en reken je met "
                    "de RVO-prijzen. Kijk hierna direct naar samenloop met MIA, ISDE en VEKI in de volgende module."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Code-verificatie op de Energielijst 2026",
                    "subheading": "Van klantofferte naar sluitend technisch bewijs",
                    "items": [
                        {"label": "Stap 1 · Categorie & Status", "value": "A–G + Nieuw/Bestaand", "note": "Bestaand (310k/320k) vs. nieuw/uitbreiding (410k/420k)", "tone": "primary"},
                        {"label": "Stap 2 · [W]-code Check", "value": "Datasheet 1-op-1", "note": "Vink elke technische eis, NEN-norm en bestanddeel vooraf af", "tone": "info"},
                        {"label": "Stap 3 · Generieke route", "value": "5–25 jr / 5–15 jr", "note": "Alleen als middel naar aard niet specifiek omschreven is", "tone": "success"},
                        {"label": "Stap 4 · Versiecheck 2026", "value": "Geen oude lijst", "note": "Vervolg: Module 6 (210000), Module 12 (Cat. B), Module 31 (MIA)", "tone": "neutral"}
                    ],
                    "callout": "Twijfel je tussen specifiek of generiek bij een grensgeval? Leg het vooraf schriftelijk voor aan RVO (eia@rvo.nl)."
                }
            }
        ],
        "quiz": [
            {
                "question": "Een kantoorpand vervangt enkel glas door HR+++ beglazing met een Ug-waarde van 0,80 W/m²K. Code 210402 vereist echter Ug ≤ 0,70 W/m²K. Mag de adviseur dit glas dan maar melden onder de generieke code 310000 (TVT 5–25 jaar)?",
                "options": [
                    "Ja, zolang de terugverdientijd op basis van RVO-normprijzen tussen 5 en 25 jaar uitkomt.",
                    "Nee, een bedrijfsmiddel dat naar aard, gebruik en toepassing overeenkomt met een specifieke [W]-code mag nooit onder een generieke code worden gemeld.",
                    "Ja, mits de klant een blowerdoortest laat uitvoeren.",
                    "Alleen voor het gedeelte boven €400/m²."
                ],
                "correct": 1,
                "explanation": "De Energielijst bepaalt uitdrukkelijk dat investeringen die naar aard, gebruik en toepassing overeenkomen met een specifiek omschreven bedrijfsmiddel niet als generiek bedrijfsmiddel mogen worden gemeld.",
                "citation": "Brochure EIA 2026, Hoofdstuk 3 (Generiek omschreven bedrijfsmiddelen)"
            },
            {
                "question": "Welke bandbreedte voor de terugverdientijd (TVT) geldt in 2026 voor de generieke procescode 320000 versus de generieke gebouwcode 310000?",
                "options": [
                    "Beide hebben een verplichte TVT van 5 tot 25 jaar.",
                    "320000 (processen) vereist een TVT van 5 tot 15 jaar; 310000 (bedrijfsgebouwen) vereist een TVT van 5 tot 25 jaar.",
                    "320000 vereist een TVT van 3 tot 10 jaar; 310000 van 5 tot 15 jaar.",
                    "Generieke codes kennen geen bovengrens, alleen een ondergrens van 5 jaar."
                ],
                "correct": 1,
                "explanation": "In de Energielijst 2026 geldt voor generieke gebouwcodes (310000/410000) een terugverdientijd van 5 tot 25 jaar, en voor generieke procescodes (320000/420000) een terugverdientijd van 5 tot 15 jaar.",
                "citation": "RVO Milieu- en Energielijst 2026, codes 310000 & 320000"
            },
            {
                "question": "Een fabriek bespaart met een maatwerk-procesinvestering (€100.000) onder code 320000 jaarlijks 80.000 kWh stroom. Het eigen energiecontract is slechts €0,10/kWh. Hoeveel bedraagt het inkoopvolume van de inrichting: 1.200.000 kWh/jaar. Welke elektraprijs en TVT gelden voor de RVO-toets?",
                "options": [
                    "Eigen tarief €0,10/kWh → TVT = 12,5 jaar (toelaatbaar).",
                    "RVO-normprijs €0,21/kWh (staffel 50k–10M kWh) → besparing €16.800/jr → TVT = 5,95 jaar (toelaatbaar binnen 5–15 jaar).",
                    "RVO-normprijs €0,29/kWh → TVT = 4,31 jaar (afgewezen want < 5 jaar).",
                    "RVO-normprijs €0,16/kWh → TVT = 7,81 jaar."
                ],
                "correct": 1,
                "explanation": "Bij een inkoopomvang tussen 50.000 en 10 miljoen kWh hanteert code 320000 de vaste RVO-normprijs van €0,21/kWh. 80.000 × €0,21 = €16.800/jaar; €100.000 / €16.800 = 5,95 jaar (tussen 5 en 15 jaar).",
                "citation": "RVO Milieu- en Energielijst 2026, code 320000 (Energieprijzentabel)"
            },
            {
                "question": "Een bestaande productielijn wordt uitgebreid waardoor de productiecapaciteit met 40% stijgt, en er wordt een energiebesparend regelsysteem geïnstalleerd dat niet specifiek op de lijst staat. Welke generieke code is van toepassing voor het uitbreidingsgedeelte?",
                "options": [
                    "Code 310000",
                    "Code 420000 (nieuwe processen / capaciteitsuitbreiding)",
                    "Code 320000 (bestaande processen)",
                    "Code 450000"
                ],
                "correct": 1,
                "explanation": "Volgens de toelichting bij 320000 en 420000 geldt bij vervanging code 320000 (referentie historisch verbruik) en bij capaciteitsuitbreiding van een proces code 420000 (referentie branchegemiddeld energiegebruik).",
                "citation": "RVO Milieu- en Energielijst 2026, toelichting 320000 & 420000"
            },
            {
                "question": "Wat verandert er op de Energielijst 2026 voor elektrische motoren en circulatiepompen ten opzichte van voorgaande jaren?",
                "options": [
                    "IE3-motoren komen terug op de lijst door de netcongestie.",
                    "Alleen motoren en drooglopende circulatiepompen met minimaal efficiëntieklasse IE5 komen nog in aanmerking; IE4 valt onder de verplichte maatregelen.",
                    "Alleen motoren boven 500 kW zijn nog toegestaan.",
                    "Motoren worden voortaan uitsluitend onder MIA\\Vamil ondersteund."
                ],
                "correct": 1,
                "explanation": "In 2026 is de eis verhoogd naar IE5 omdat IE4-motoren inmiddels onder de wettelijk verplichte energiebesparingsmaatregelen (EML) vallen.",
                "citation": "RVO Wijzigingen Energielijst 2026"
            },
            {
                "question": "Waarom staat in de toelichting van sommige specifieke codes met een investeringsplafond (zoals €/kW of €/m²) dat opsplitsen onder een tweede code niet helpt?",
                "options": [
                    "Omdat de tweede code altijd een lager aftrekpercentage van 20% heeft.",
                    "Omdat RVO bij het overschrijden van het specifieke maximum het maximumbedrag blijft toepassen op het totaal van alle meldingen voor die investering.",
                    "Omdat je maar één RVO-melding per jaar mag indienen.",
                    "Omdat alle €-plafonds automatisch vervallen zodra de investering boven €100.000 komt."
                ],
                "correct": 1,
                "explanation": "De Brochure EIA 2026 bepaalt dat wanneer onderdelen ook onder een andere code zouden kunnen vallen, het maximum investeringsbedrag van de specifieke code nog steeds op de totale investering van toepassing blijft.",
                "citation": "Brochure EIA 2026, Hoofdstuk 3 (Specifiek omschreven bedrijfsmiddelen)"
            }
        ],
        "onePager": [
            {"title": "1. Zeven Categorieën", "body": "A Gebouwen, B Processen, C Transport, D Duurzame energie, E Balancering, F Transitie, G Advies/MWA/Blowerdoortest."},
            {"title": "2. Specifieke [W]-codes", "body": "Wettelijk afgebakende eisen: elke technische norm (Ug, SCOP, IE5, koudemiddel) moet 1-op-1 op het datasheet staan."},
            {"title": "3. Generieke Maatwerkcodes", "body": "310000/410000 (gebouwen: TVT 5–25 jr), 320000/420000 (processen: TVT 5–15 jr), 340000/440000/450000."},
            {"title": "4. Verbod op Ontwijken", "body": "Een bedrijfsmiddel dat naar aard onder een [W]-code valt maar een eis mist, mag NOOIT onder een generieke code gemeld worden."},
            {"title": "5. RVO-Normprijzen 2026", "body": "TVT verplicht rekenen met vaste RVO-prijzen (€0,62–€1,16/Nm³ gas; €0,16–€0,29/kWh elektra) — nooit je eigen tarief."},
            {"title": "6. Vervanging vs. Uitbreiding", "body": "Vervanging = 310000/320000 (historisch verbruik); nieuwbouw of capaciteitsuitbreiding = 410000/420000 (branchestandaard)."},
            {"title": "7. 2026-Aanscherpingen", "body": "IE5-motoren (IE4 vervallen), cv-ketel hoofdverwarming geschrapt, warmtepompen halogeenvrij en met €/kW-plafonds."},
            {"title": "8. Leesvolgorde Code", "body": "Check altijd: (1) Bestemd voor, (2) Bestaande uit, (3) Eventueel, (4) Technische normen, (5) Maximumbedrag."}
        ]
    }
])

MODULES.extend([
    {
        "id": 4,
        "code": "Module 4",
        "scheme": "EIA",
        "track": "Fiscale Basis & Termijnen",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Fiscale Samenloop EIA: KIA, MIA\\Vamil, ISDE, SCE & VEKI Afwegingskader",
        "durationSec": 465,
        "durationLabel": "7:45",
        "estManualReadMin": 70,
        "teams": ["Alle teams", "Industrie", "Vastgoed", "Agrarisch", "IT", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026, §1.4; Belastingdienst KIA 2026; RVO Handleiding VEKI & ISDE 2026",
        "legalBasis": "Art. 3.41, 3.42 & 3.45 Wet IB 2001; Art. 4.5.2 Regeling nationale EZK- en LNV-subsidies (ISDE/VEKI)",
        "context": {
            "policyWhy": (
                "Ondernemers vragen vaak of zij investeringsaftrek en klimaatsubsidies mogen stapelen. De wetgever beperkt dubbele "
                "staatssteun en cumulatie van fiscale instrumenten via strikte anti-samenloopregels in de Wet IB 2001 en de RVO-subsidies. "
                "Een adviseur die vóór de opdrachtbevestiging alle relevante regelingen (KIA, MIA\\Vamil, ISDE, SCE en VEKI) naast elkaar "
                "doorrekent, bespaart de klant tienduizenden euro's netto en voorkomt onomkeerbare verkeerde RVO-meldingen."
            ),
            "clientSignals": [
                '"Kunnen we naast EIA ook de gewone investeringsaftrek (KIA) meepakken?" → Ja! EIA en KIA zijn op hetzelfde bedrijfsmiddel stapelbaar binnen de KIA-schijven (t/m €398.236 in 2026).',
                '"Deze circulaire machine staat zowel op de Energielijst als op de Milieulijst" → Maak vóór melding een keuzeberekening tussen 40% EIA en MIA\\Vamil (27–45% + 75% Vamil); wisselen achteraf is verboden!',
                '"We hebben gisteren de koopovereenkomst voor een 60 kWth warmtepomp al getekend, willen jullie ISDE aanvragen?" → Zakelijke ISDE vervalt na tekenen; schakel direct over naar EIA binnen 3 maanden!',
                '"Onze energiecoöperatie wil SCE-subsidie én EIA op hetzelfde zonnedak" → Waarschuw direct: EIA op duurzame elektriciteitsopwekking sluit het recht op SCE volledig uit.',
                '"We ontvangen een definitieve VEKI-subsidiebeschikking voor een industriële warmtepomp" → Breng de vastgestelde investeringssubsidie eerst in mindering op de grondslag voordat je eventuele EIA toetst.',
                '"Hoe zit het met SDE++-exploitatiesubsidie op duurzame warmte naast EIA?" → Exploitatiesubsidies breng je niet in mindering op de investering, al sluiten specifieke codes soms SDE-projecten uit.'
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Afweging EIA + KIA vs. ISDE Zakelijk",
                    "title": "65 kWth halogeenvrije water-water warmtepomp bij MKB-kantoor",
                    "sector": "Vastgoed / Zakelijke dienstverlening (BV, winst in 25,8% Vpb, totaal jaarlijks KIA-investeringsvolume €65.000)",
                    "investment": "€65.000 besteld in 2026 (vóór bestelling vergeleken: ISDE-meldcodebedrag ca. €14.500 vs. EIA)",
                    "calculation": "Route EIA+KIA: 40% EIA (€26.000) + 28% KIA (€18.200) = €44.200 aftrek × 25,8% Vpb = €11.404. Route ISDE+KIA: €14.500 cash ISDE + 28% KIA over restant (€50.500 × 28% × 25,8% = €3.648) = €18.148",
                    "outcome": "Vóór bestelling wint ISDE+KIA (€18.148 vs. €11.404). Was de opdracht echter al getekend, dan redt EIA+KIA nog €11.404!"
                },
                {
                    "label": "Casus B · VEKI-subsidie en restantgrondslag voor EIA",
                    "title": "Industriële hoge-temperatuur warmtepomp (TVT 7,5 jaar) bij voedingsbedrijf",
                    "sector": "Industrie (Middelgrote onderneming, 25,8% Vpb)",
                    "investment": "€1.200.000 totaal (€900.000 subsidiabele meerkosten voor VEKI à 40% = €360.000 VEKI-beschikking)",
                    "calculation": "Restant-investering voor EIA: €1.200.000 − €360.000 (vastgestelde VEKI) = €840.000 × 40% EIA × 25,8% Vpb",
                    "outcome": "€360.000 directe VEKI-cash + €86.688 netto EIA-voordeel over het ongesubsidieerde deel (mits binnen AGVV-steunplafond!)."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Fatale valkuil",
                    "title": "Verkeerde melding indienen tussen EIA en MIA\\Vamil (geen omzetting mogelijk)",
                    "risk": "Wanneer een techniek op beide lijsten staat (bijv. energiezuinig én circulair/emissieloos) en per ongeluk EIA wordt gemeld terwijl MIA (36% of 45%) + 75% Vamil hoger uitpakt, verbiedt RVO omzetting achteraf.",
                    "recovery": "Geen herstel na verstrijken 3 maanden of na keuze-acceptatie. Alleen vóór melding: maak een contante-waardemodel van EIA vs. MIA\\Vamil of splits waar mogelijk in twee afzonderlijke bedrijfsmiddelen."
                },
                {
                    "rank": "#2 Veelgemaakte fout",
                    "title": "ISDE-aanvraag indienen nadat de offerte al getekend is",
                    "risk": "Zakelijke ISDE eist aanvraag vóór koopovereenkomst/opdrachtbevestiging; tekenen vóór indiening leidt tot 100% afwijzing én tijdverlies richting de 3-maanden EIA-klok.",
                    "recovery": "Als al getekend is, direct stoppen met ISDE en binnen 3 maanden na opdrachtdatum alsnog EIA melden (mits op Energielijst 2026)."
                },
                {
                    "rank": "#3 Dossier- en auditrisico",
                    "title": "Investeringssubsidie (VEKI/provincie) vergeten af te trekken van EIA-grondslag",
                    "risk": "Een definitief vastgestelde investeringssubsidie moet verplicht in mindering op de investeringssom voor EIA (Brochure §1.4). Het brutobedrag melden leidt tot fiscale navordering.",
                    "recovery": "Corrigeer bij het ontvangen van een definitieve subsidievaststelling het gemelde bedrag in de Vpb/IB-aangifte (alleen bij investeringssubsidie, niet bij exploitatiesubsidie zoals SDE++)."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Regelingen-radar vóór ondertekening",
                    "detail": "Inventariseer vóór elke handtekening alle mogelijke routes: ISDE, VEKI, DEI+, DUMAVA, MIA\\Vamil, EIA, KIA en regionale subsidies."
                },
                {
                    "step": "2. Kwantitatieve netto-contante-waarde-vergelijking",
                    "detail": "Reken netto Vpb/IB-voordeel (incl. KIA-schijf 2026 en Vamil-liquiditeitswinst) door naast directe cash-subsidies en controleer TVT (>5 jaar voor VEKI)."
                },
                {
                    "step": "3. Toets verboden combinaties & grondslagvermindering",
                    "detail": "Sluit dubbelclaim uit (EIA ≠ MIA, EIA ≠ ISDE, EIA ≠ SCE) en verlaag de EIA-grondslag met eventuele vastgestelde investeringssubsidies."
                },
                {
                    "step": "4. Volgorde van indiening borgen",
                    "detail": "Vooraf-subsidies (ISDE, VEKI, DEI+, DUMAVA) altijd vóór tekenen indienen; daarna pas tekenen en eventueel resterende/gecombineerde EIA binnen 3 maanden melden."
                }
            ],
            "nlBestPractice": (
                "Gebruik vóór ieder adviestraject de Subvention Samenloop-Rekentool: plaats in één overzicht naast elkaar wat (1) EIA+KIA, "
                "(2) MIA\\Vamil+KIA, (3) ISDE+KIA en (4) VEKI+restant-EIA opleveren aan netto contante waarde ná belasting en "
                "arbeidsinspanning, en laat de klant dat afwegingsmemo per e-mail accorderen."
            ),
            "stackingLinks": [
                {"label": "MIA\\Vamil 2026: 27–45% aftrek & 75% Vamil", "relation": "Alternatief", "targetModuleId": 31},
                {"label": "ISDE Zakelijk 2026: vóór opdracht tekenen aanvragen", "relation": "Alternatief", "targetModuleId": 117},
                {"label": "VEKI 2026: bewezen CO2-investeringen (TVT > 5 jaar)", "relation": "Combineren", "targetModuleId": 67}
            ]
        },
        "scenes": [
            {
                "title": "1. De Gouden Samenloopmatrix van 2026",
                "durationSec": 75,
                "citation": "Brochure EIA 2026, §1.4; Art. 3.45 Wet IB 2001",
                "spokenText": (
                    "Als adviseur krijg je bijna elke week de vraag: mogen we deze subsidie stapelen met de EIA? Het antwoord begint met "
                    "een strakke matrix. Combineren met de Kleinschaligheidsinvesteringsaftrek, de KIA, mag op hetzelfde bedrijfsmiddel "
                    "wél. Combineren met de Milieu-investeringsaftrek, de MIA, is voor hetzelfde bedrijfsmiddel uitgesloten. Ook met "
                    "zakelijke ISDE voor dezelfde warmtepomp of met SCE-subsidie op dezelfde stroomopwekinstallatie is stapeling verboden."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Samenloopmatrix EIA 2026 op één bedrijfsmiddel",
                    "subheading": "Wat mag wél samen en wat sluit elkaar wettelijk uit?",
                    "items": [
                        {"label": "EIA + KIA (2026)", "value": "TOEGESTAAN", "note": "Binnen KIA-schijven (€2.901–€398.236); max 28% / €20.072", "tone": "success"},
                        {"label": "EIA + MIA\\Vamil", "value": "VERBODEN", "note": "Kiezen vóór melding óf kosten zuiver splitsen per bedrijfsmiddel", "tone": "error"},
                        {"label": "EIA + ISDE Zakelijk", "value": "VERBODEN", "note": "Nooit samen op zelfde object; ISDE vóór koop, EIA binnen 3 mnd ná", "tone": "error"},
                        {"label": "EIA + SCE (stroomopwek)", "value": "VERBODEN", "note": "Gebruik van EIA laat recht op SCE volledig vervallen", "tone": "warning"}
                    ],
                    "callout": "Belangrijk: na een ingediende EIA- of MIA-melding staat de keuze vast — achteraf omzetten bij RVO is onmogelijk."
                }
            },
            {
                "title": "2. EIA vs. MIA\\Vamil & Kia-tafel van 2026",
                "durationSec": 80,
                "citation": "Belastingdienst KIA 2026; Brochure EIA 2026 §1.4; Milieulijst 2026",
                "spokenText": (
                    "Waarom is kiezen tussen EIA en MIA\\Vamil zo belangrijk? EIA levert veertig procent aftrek op, goed voor tien komma "
                    "drie procent netto Vpb-voordeel. Bij MIA varieert de aftrek in 2026 van zevenentwintig tot vijfenveertig procent, "
                    "vaak aangevuld met vijfenzeventig procent willekeurige afschrijving via Vamil, wat een rentevoordeel geeft en samen "
                    "ruim veertien procent netto kan halen. Voor de KIA geldt in 2026 een maximale aftrek van twintigduizend tweeënzeventig "
                    "euro bij investeringen tussen eenenzeventigduizend en honderdtweeëndertigduizend euro."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Fiscale afweging: EIA vs. MIA\\Vamil + KIA 2026-schijven",
                    "subheading": "Altijd netto contante waarde en liquide werkkapitaal vergelijken",
                    "items": [
                        {"label": "EIA 2026", "value": "40% aftrek (~10,3%)", "note": "Sterk bij pure energiebesparing; onbeperkt binnen €153 mln", "tone": "primary"},
                        {"label": "MIA\\Vamil 2026", "value": "27–45% + 75% Vamil", "note": "Kan >14% netto opleveren, maar budgetbeperkt en max €25 mln/jr", "tone": "info"},
                        {"label": "KIA 2026 (extra)", "value": "Tot €20.072 aftrek", "note": "28% tot €71.683; vast €20.072 tot €132.746; afbouw tot €398.236", "tone": "success"},
                        {"label": "Splitsingsoptie", "value": "Twee bedrijfsmiddelen", "note": "Alleen als objecten zelfstandig functioneren (bijv. gebouw vs. proces)", "tone": "neutral"}
                    ],
                    "callout": "Let op: bij financiële lease mag de lessee EIA en KIA toepassen; bij operational lease alleen de lessor!"
                }
            },
            {
                "title": "3. Timing-redding bij ISDE & Samenloop met VEKI/SDE++",
                "durationSec": 80,
                "citation": "Brochure EIA 2026, §1.4; RVO VEKI & ISDE 2026",
                "spokenText": (
                    "Kijk bij zakelijke subsidies scherp naar twee situaties in klantgesprekken. Eén: belt een klant dat hij gisteren een "
                    "warmtepomp heeft besteld en nu ISDE wil, dan ben je voor zakelijke ISDE te laat, maar kun je de investering vaak "
                    "nog binnen drie maanden redden met EIA. Twee: krijgt een industriële klant een definitieve VEKI-investeringssubsidie "
                    "toegekend? Dan breng je die cash-subsidie eerst in mindering op de investeringssom vóór je EIA toepast. Een "
                    "exploitatiesubsidie zoals SDE++ breng je níet in mindering op de aanschafkosten."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Cash-subsidies vs. EIA: Investering vs. Exploitatie",
                    "subheading": "Volgorde van tekenen en grondslagvermindering in de praktijk",
                    "items": [
                        {"label": "ISDE al getekend?", "value": "Redding via EIA (<3 mnd)", "note": "ISDE vervalt bij tekenen vooraf; EIA-klok loopt dan nog", "tone": "warning"},
                        {"label": "VEKI / DEI+ vastgesteld", "value": "Aftrekken van grondslag", "note": "EIA geldt alleen over ongesubsidieerde restantkosten (check AGVV!)", "tone": "info"},
                        {"label": "SDE++ (exploitatiesubsidie)", "value": "Geen grondslagkorting", "note": "Exploitatiesubsidies verlagen aanschafkosten niet (let op code-eisen)", "tone": "success"},
                        {"label": "Energiecoöperatie + SCE", "value": "Keuze vóór opdracht", "note": "EIA op duurzame stroomopwek sluit SCE voor dat object uit", "tone": "error"}
                    ],
                    "callout": "Bij VEKI (TVT > 5 jaar) geldt een steunplafond onder de AGVV: toets of restant-EIA geen staatssteunoverschrijding geeft."
                }
            },
            {
                "title": "4. Rekenvoorbeeld: €65.000 Warmtepomp (ISDE+KIA vs. EIA+KIA)",
                "durationSec": 80,
                "citation": "Belastingdienst EIA/KIA 2026; RVO ISDE Zakelijk 2026",
                "spokenText": (
                    "Laten we een concrete warmtepomp van vijfenzestigduizend euro doorrekenen bij een BV met winst in het hoge tarief. "
                    "Kies je vóór het tekenen voor ISDE zakelijk met ongeveer veertienduizend vijfhonderd euro cash-subsidie, dan verlaagt "
                    "die investeringssubsidie je KIA-grondslag naar vijftigduizend vijfhonderd euro, wat nog drieduizend zeshonderdachtenveertig "
                    "euro KIA-voordeel oplevert: samen ruim achttienduizend euro netto. Kies je voor EIA plus KIA, dan pak je veertig "
                    "procent EIA plus achtentwintig procent KIA over het volle bedrag, goed voor elfduizend vierhonderdvier euro netto."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Keuzeberekening: €65.000 warmtepomp (25,8% Vpb + 28% KIA)",
                    "subheading": "Directe ISDE-subsidie versus fiscale stapeling EIA + KIA",
                    "items": [
                        {"label": "Route 1 · EIA + KIA", "value": "€11.404 netto", "note": "40% EIA (€26.000) + 28% KIA (€18.200) = €44.200 × 25,8%", "tone": "info"},
                        {"label": "Route 2 · ISDE + KIA", "value": "€18.148 netto", "note": "€14.500 cash + 28% KIA over €50.500 (€3.648 Vpb-voordeel)", "tone": "success"},
                        {"label": "Verschil bij tijdige intake", "value": "+€6.744 voor ISDE", "note": "Alleen haalbaar als aanvraag vóór opdrachtbevestiging gebeurt!", "tone": "primary"},
                        {"label": "Casus B · VEKI (€360k) + EIA", "value": "€86.688 extra EIA", "note": "€1,2 mln − €360k VEKI = €840k restant × 40% × 25,8%", "tone": "neutral"}
                    ],
                    "callout": "Let op: bij lage of nul-winst in het investeringsjaar groeit de voorsprong van directe cash (ISDE/VEKI) nog verder!"
                }
            },
            {
                "title": "5. Top-3 Samenloopvalkuilen voor Adviseurs",
                "durationSec": 75,
                "citation": "Brochure EIA 2026 §1.4; Art. 3.45 Wet IB 2001",
                "spokenText": (
                    "Pas op voor drie kostbare samenloopfouten. Op één: per ongeluk EIA aanvragen terwijl MIA met vijfenveertig procent "
                    "plus Vamil veel meer had opgeleverd — eenmaal gemeld mag je niet meer wisselen. Op twee: een zakelijke klant aan "
                    "ISDE laten beginnen terwijl de offerte allang ondertekend was, waardoor de drie-maanden EIA-klok ongemerkt weg tikt. "
                    "En op drie: een provinciale of VEKI-investeringssubsidie vergeten af te trekken van het gemelde EIA-investeringsbedrag."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Samenloopvalkuilen die duizenden euro's kosten",
                    "subheading": "Waarom vooraf rekenen verplicht is vóór elke digitale indiening",
                    "items": [
                        {"label": "#1 EIA i.p.v. MIA gemeld", "value": "Geen omzetting mogelijk", "note": "RVO staat na melding geen wisseling meer toe tussen EIA en MIA", "tone": "error"},
                        {"label": "#2 Te laat met ISDE → EIA te laat", "value": "Dubbel verlies", "note": "Check bij elke ISDE-intake meteen of er al getekend is!", "tone": "warning"},
                        {"label": "#3 Brutokosten bij VEKI melden", "value": "Fiscale correctie", "note": "Vastgestelde investeringssubsidie altijd aftrekken van grondslag", "tone": "warning"}
                    ],
                    "callout": "Staat een post op zowel de Energie- als Milieulijst? Maak altijd eerst de Excel-vergelijking met Vamil-rentewinst."
                }
            },
            {
                "title": "6. Afwegingsworkflow & Cross-Regeling Koppeling",
                "durationSec": 75,
                "citation": "Subvention Samenloopprotocol 2026",
                "spokenText": (
                    "Werk daarom in vier vaste stappen bij elk project met meerdere regelingen. Zet vóór de opdracht alle opties naast elkaar, "
                    "reken het netto voordeel inclusief KIA-schijven en fiscale winst door, borg de indieningsvolgorde — eerst vooraf-subsidies "
                    "zoals ISDE of VEKI, dan pas tekenen en tot slot EIA — en documenteer de keuze per e-mail. In module vijf gaan we dieper "
                    "in op de complexe rechtsvormregels van VOF, maatschap en fiscale eenheid."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Afwegingskader bij Fiscale Samenloop",
                    "subheading": "Altijd de hoogste netto contante waarde zonder nalevingsrisico",
                    "items": [
                        {"label": "Stap 1 · Regelingenscan", "value": "Vóór ondertekening", "note": "Check ISDE, VEKI, DEI+, MIA\\Vamil, EIA, KIA en SCE tegelijk", "tone": "primary"},
                        {"label": "Stap 2 · Netto NCW-som", "value": "Incl. KIA & tarief", "note": "Reken 19%/25,8% Vpb of IB-schijf en eventuele Vamil mee", "tone": "info"},
                        {"label": "Stap 3 · Volgorde borgen", "value": "Cash vóór tekenen", "note": "ISDE/VEKI/DUMAVA eerst indienen; daarna pas bestelling & EIA", "tone": "success"},
                        {"label": "Stap 4 · Grondslag & Vervolg", "value": "Netto kosten melden", "note": "Vervolg: Module 31 (MIA\\Vamil), Module 67 (VEKI), Module 117 (ISDE)", "tone": "neutral"}
                    ],
                    "callout": "KIA wordt als extra jaarbedrag door de belastingadviseur verwerkt; RVO geeft alleen een EIA- of MIA-verklaring af."
                }
            }
        ],
        "quiz": [
            {
                "question": "Een bedrijf bestelt op 5 mei 2026 een warmtepomp voor €80.000. De klant belt op 25 mei 2026 en vraagt om ISDE Zakelijk aan te vragen én eventueel EIA te stapelen. Wat is het juiste advies?",
                "options": [
                    "Beide aanvragen indienen; RVO verrekent ze automatisch.",
                    "ISDE Zakelijk is uitgesloten omdat de opdracht al op 5 mei is getekend én samenloop met EIA verboden is; dien uiterlijk 5 augustus 2026 een EIA-melding in.",
                    "Alleen ISDE Zakelijk indienen omdat er minder dan een maand verstreken is.",
                    "MIA\\Vamil aanvragen naast ISDE om het verlies te compenseren."
                ],
                "correct": 1,
                "explanation": "ISDE Zakelijk moet altijd vóór het aangaan van de verplichting worden aangevraagd en mag nooit worden gecombineerd met EIA. Omdat de opdracht op 5 mei is getekend, kan de adviseur de klant nog binnen 3 maanden (uiterlijk 5 augustus) via EIA bedienen.",
                "citation": "Brochure EIA 2026 §1.4; RVO ISDE Zakelijk 2026"
            },
            {
                "question": "Een ondernemer investeert in 2026 in totaal €100.000 in één nieuwe energiezuinige koelinstallatie (code 220212) en doet verder geen andere investeringen dat jaar. Hoeveel fiscale aftrek krijgt hij via EIA én KIA samen?",
                "options": [
                    "Alleen €40.000 EIA; KIA mag niet worden gestapeld met EIA.",
                    "€40.000 EIA + €20.072 KIA = €60.072 extra winstaftrek (bovenop afschrijving).",
                    "€40.000 EIA + €28.000 KIA = €68.000 extra winstaftrek.",
                    "€20.072 KIA + €20.000 resterende EIA = €40.072."
                ],
                "correct": 1,
                "explanation": "EIA en KIA zijn volledig combineerbaar op hetzelfde bedrijfsmiddel. Bij €100.000 investeringen bedraagt de EIA 40% (€40.000) en valt de KIA 2026 in de vaste schijf (€71.684 t/m €132.746) van €20.072, samen €60.072 aftrek.",
                "citation": "Belastingdienst EIA & KIA-tabel 2026; Art. 3.41 & 3.42 Wet IB 2001"
            },
            {
                "question": "Een installatie staat zowel op de Energielijst (40% EIA) als op de Milieulijst (45% MIA + 75% Vamil). De adviseur meldt per ongeluk aan voor EIA. Twee weken later — nog binnen de 3 maanden — wil hij wisselen naar MIA\\Vamil. Mag dit?",
                "options": [
                    "Ja, zolang het binnen 3 maanden na de besteldatum gebeurt mag je onbeperkt switchen.",
                    "Nee, RVO staat in principe geen omzetting achteraf naar een andere regeling toe (behalve bij eventuele tijdige intrekking vóór behandeling, maar formeel kiest men onherroepelijk per melding; splitsing per zelfstandig onderdeel moet vooraf).",
                    "Ja, als de Belastingdienst schriftelijk akkoord geeft bij de Vpb-aangifte.",
                    "Nee, maar je mag alsnog 45% MIA bijtellen tot een maximum van 85%."
                ],
                "correct": 1,
                "explanation": "Brochure EIA 2026 (§1.4) benadrukt expliciet: meld een investering tijdig voor de juiste regeling, want je kunt een eenmaal gedane melding niet achteraf omzetten naar een andere regeling.",
                "citation": "Brochure EIA 2026, §1.4 (EIA en MIA)"
            },
            {
                "question": "Een metaalbedrijf ontvangt voor een investering van €500.000 een definitieve VEKI-investeringssubsidie van €175.000. Er is verder geen samenloopverbod voor het restant binnen het AGVV-plafond. Over welk bedrag mag EIA worden berekend?",
                "options": [
                    "Over de volledige €500.000, want fiscale aftrek staat los van cash-subsidies.",
                    "Over €325.000 (€500.000 minus de definitief vastgestelde investeringssubsidie van €175.000).",
                    "Over €175.000.",
                    "Over €0, want na VEKI is EIA nooit meer mogelijk over het restant."
                ],
                "correct": 1,
                "explanation": "Als via een andere regeling een definitief vastgestelde investeringssubsidie wordt ontvangen, moet dat subsidiebedrag in mindering worden gebracht op de aanschaf- of voortbrengingskosten voor EIA (rekening houdend met staatssteunregels).",
                "citation": "Brochure EIA 2026, §1.4 (EIA en subsidies)"
            },
            {
                "question": "Een groot glastuinbouwbedrijf investeert in een duurzame warmteopwekker en ontvangt daarvoor SDE++ (exploitatiesubsidie per opgewekte kWh/GJ). Moet deze SDE++-subsidie in mindering worden gebracht op de EIA-investeringskosten (mits het bedrijfsmiddel zelf op de Energielijst staat zonder SDE-uitsluiting)?",
                "options": [
                    "Ja, elke toekomstige SDE++-uitkering moet contant gemaakt en afgetrokken worden.",
                    "Nee, een exploitatiesubsidie hoeft in de basis niet in mindering te worden gebracht op de aanschaf- of voortbrengingskosten, al moet je per specifieke code wel eventuele code-uitsluitingen controleren.",
                    "Alleen in het eerste jaar na ingebruikname.",
                    "Nee, want SDE++ mag altijd onbeperkt gecombineerd worden met SCE én EIA."
                ],
                "correct": 1,
                "explanation": "Brochure EIA 2026 §1.4 maakt het principiële onderscheid tussen investeringssubsidies (wel in mindering brengen) en exploitatiesubsidies (hoeven niet in mindering te worden gebracht), behoudens expliciete code-uitsluitingen.",
                "citation": "Brochure EIA 2026, §1.4 (EIA en subsidies)"
            },
            {
                "question": "Een lokale ondernemer wil met collega-ondernemers op een bedrijventerrein een collectief zonnedak realiseren via de SCE-regeling (Subsidieregeling Coöperatieve Energieopwekking). Mag de coöperatie voor dezelfde zonnepanelen ook de EIA toepassen?",
                "options": [
                    "Ja, mits de panelen onder 100 kWp blijven.",
                    "Nee, indien gebruik wordt gemaakt van EIA voor duurzame elektriciteitsopwekking vervalt het recht op SCE-subsidie volledig.",
                    "Alleen voor de omvormers en bekabeling.",
                    "Ja, zolang de SCE-beschikking lager is dan €50.000."
                ],
                "correct": 1,
                "explanation": "Wie gebruik maakt van EIA voor een installatie voor de opwekking van duurzame elektriciteit, heeft wettelijk geen recht op SCE-subsidie op diezelfde installatie.",
                "citation": "Brochure EIA 2026, §1.4 (EIA en SCE)"
            }
        ],
        "onePager": [
            {"title": "1. EIA + KIA Mag Wél", "body": "EIA en KIA (2026 max €20.072; afbouw tot €398.236) mogen samen op hetzelfde bedrijfsmiddel worden toegepast."},
            {"title": "2. EIA ≠ MIA\\Vamil", "body": "Nooit combineren op één bedrijfsmiddel. Vooraf kiezen via netto-contante-waardecalculatie; wisselen achteraf mag niet."},
            {"title": "3. EIA ≠ ISDE Zakelijk", "body": "Dubbel verboden. ISDE vereist aanvraag vóór koop; als al getekend is kan EIA (<3 mnd) nog redding bieden."},
            {"title": "4. EIA ≠ SCE (Stroom)", "body": "Gebruik van EIA voor een duurzame stroomopwekinstallatie doet het recht op SCE-subsidie volledig vervallen."},
            {"title": "5. Investeringssubsidies (VEKI)", "body": "Vastgestelde investeringssubsidies (zoals VEKI of provinciaal) altijd eerst aftrekken van de EIA-investeringsgrondslag."},
            {"title": "6. Exploitatiesubsidies (SDE++)", "body": "Exploitatiesubsidies verlagen de aanschafkosten niet, maar check per Energielijst-code op eventuele expliciete uitsluitingen."},
            {"title": "7. Leasevorm is Beslissend", "body": "Financial lease: lessee krijgt EIA + KIA. Operational lease: juridisch eigenaar (lessor) vraagt EIA aan en verrekent via leasetermijn."},
            {"title": "8. Vaste Adviesvolgorde", "body": "1) Regelingen vergelijken, 2) Cash-subsidies vóór tekenen indienen, 3) Contract tekenen, 4) EIA binnen 3 mnd melden."}
        ]
    },
    {
        "id": 5,
        "code": "Module 5",
        "scheme": "EIA",
        "track": "Fiscale Basis & Termijnen",
        "level": "Specialist",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "EIA in VOF, Maatschap, BV & Fiscale Eenheid (Samentelbepaling 2026)",
        "durationSec": 480,
        "durationLabel": "8:00",
        "estManualReadMin": 75,
        "teams": ["Alle teams", "Agrarisch", "Vastgoed", "Industrie", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA 2026, §1.2–1.3 & §2.1.1; Belastingplan 2026 (Samentelbepaling)",
        "legalBasis": "Art. 3.42 lid 3–4 Wet IB 2001; Art. 15 Wet Vpb 1969; Uitvoeringsregeling EIA 2001",
        "context": {
            "policyWhy": (
                "Tot en met 2025 bestond een fiscale maas: een ondernemer met een eigen onderneming én participaties in een VOF of "
                "maatschap kon per samenwerkingsverband opnieuw het jaarmaximum benutten. Per 1 januari 2026 sluit de wetgever die "
                "route via de samentelbepaling (€153 miljoen per belastingplichtige over eigen bedrijf én samenwerkingsverbanden heen). "
                "Daarnaast vereisen fiscale eenheden en VOF-structuren strikte aandacht voor RVO-tenaamstelling, eHerkenning en interne winstopslagen."
            ),
            "clientSignals": [
                '"We zitten met drie broers in een agrarische maatschap: moet iedere maat apart bij RVO melden?" → Nee, namens de VOF of maatschap wordt één gezamenlijke RVO-melding op het samenwerkingsverband ingediend!',
                '"Mijn holding heeft al €110 miljoen gemeld, en onze gezamenlijke project-VOF investeert nu €60 miljoen" → Let op het 50%-aandeel (€30 mln) plus €110 mln = €140 mln, én toets het €153 mln-plafond per deelnemer via de 2026 samentelbepaling!',
                '"Dochter-BV A laat onze eigen installatie-BV B binnen dezelfde fiscale eenheid bouwen inclusief 12% winstopslag" → Die interne winst- en risico-opslag binnen een fiscale eenheid is uitgesloten van EIA!',
                '"We hebben een warmtepomp gekocht op naam van de werk-BV, maar de eHerkenning staat alleen op de holding" → Werk met een geldige ketenmachtiging of laat de investerende entiteit met eigen eH3 indienen.',
                '"Een van de twee VOF-vennoten stapt na twee jaar uit en de andere zet de onderneming voort" → Beoordeel vooraf de gevolgen voor de desinvesteringsbijtelling en eventuele geruisloze doorschuiffaciliteiten.',
                '"Onze buitenvennoot in de maatschap verhuurt alleen een hal aan derden voor >70%" → Toets op ' + "'ter beschikking stellen'" + ' voor gebruik door derden (art. 3.45 Wet IB): bedrijfsmiddelen bestemd voor verhuur (≥70%) zijn uitgesloten!'
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Samentelbepaling 2026 (BV + 50% VOF-participatie)",
                    "title": "Grootschalige energieopslag en proceselektrificatie via werk-BV en energie-VOF",
                    "sector": "Industrie / Energie (DGA-structuur met werk-BV + 50%-deelname in project-VOF)",
                    "investment": "Werk-BV investeert €125 mln; project-VOF (50/50) investeert €80 mln in 2026 (€40 mln aandeel werk-BV)",
                    "calculation": "Samentelbepaling 2026: €125 mln (eigen) + €40 mln (50% VOF) = €165 mln → plafond is €153 mln, dus €12 mln boven maximum voor de werk-BV",
                    "outcome": "Advies: €12 mln verschuiven naar begin 2027 (waar bovendien 45,5% wordt voorgesteld) behoudt €4,8 mln aftrekpost (€1,24 mln Vpb)!"
                },
                {
                    "label": "Casus B · Fiscale eenheid Vpb & interne bouwfactuur",
                    "title": "Installatiedochter bouwt WKO-warmtepompsysteem voor vastgoeddochter in fiscale eenheid",
                    "sector": "Vastgoed & Techniek (Fiscale eenheid art. 15 Wet Vpb 1969)",
                    "investment": "Interne factuur €240.000 waarvan €205.000 directe derden/voortbrengingskosten en €35.000 interne winst-/risico-opslag",
                    "calculation": "Alleen zuivere kostprijs (€205.000) subsidiabel voor EIA; interne winstopslag (€35.000) wordt geschrapt",
                    "outcome": "Melding ingediend voor €205.000 op naam van de afnemende/investerende BV → €82.000 EIA (€21.156 Vpb) zonder fiscale correctie."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Fatale valkuil",
                    "title": "Samentelbepaling 2026 missen bij stapeling eigen onderneming + VOF/maatschap",
                    "risk": "Per 1 januari 2026 telt de Belastingdienst eigen investeringen en het evenredige aandeel in VOF/maatschap op voor het maximum van €153 miljoen. Overschrijding wordt bij aanslag gecorrigeerd.",
                    "recovery": "Monitor het groeps- en participatietotaal per belastingplichtige gedurende het jaar en spreid orders boven €153 miljoen waar mogelijk naar januari 2027."
                },
                {
                    "rank": "#2 Veelgemaakte fout",
                    "title": "Verkeerde KvK-entiteit melden of interne winstopslagen binnen fiscale eenheid claimen",
                    "risk": "Melden op een holding die niet investeert of zonder ketenmachtiging veroorzaakt foutieve tenaamstelling op de RVO-verklaring; interne winstopslagen binnen een fiscale eenheid zijn wettelijk uitgesloten.",
                    "recovery": "Laat altijd de economisch eigenaar/investerende BV melden via eigen eH3 of intermediair-ketenmachtiging, en sluit interne opslagen uit vóór indiening."
                },
                {
                    "rank": "#3 Dossier- en auditrisico",
                    "title": "Verhuuruitzondering (>70% terbeschikkingstelling aan derden) negeren bij vastgoed-BV",
                    "risk": "Bedrijfsmiddelen die hoofdzakelijk (≥70%) bestemd zijn om ter beschikking te worden gesteld aan derden (zoals een verhuurde loods zonder eigen bedrijfsuitoefening) zijn uitgesloten van investeringsaftrek!",
                    "recovery": "Check vooraf art. 3.45 lid 2 Wet IB 2001: bij verhuur binnen fiscale eenheid of bij kortdurende/gebouwgeïntegreerde terbeschikkingstelling gelden specifieke fiscale regels (laat altijd fiscalist mee-toetsen)."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Organogram & fiscale eenheid in kaart brengen",
                    "detail": "Teken bij intake alle entiteiten uit (eenmanszaak, VOF/maatschap, BV's, fiscale eenheid Vpb) en bepaal wie economisch eigenaar wordt."
                },
                {
                    "step": "2. Samentelling & €153 mln-plafond toetsen (2026)",
                    "detail": "Tel per belastingplichtige de eigen investeringen én het winst-/investeringsaandeel in samenwerkingsverbanden op en check de €2.500-drempel."
                },
                {
                    "step": "3. Interne facturen zuiveren & verhuurtoets uitvoeren",
                    "detail": "Schrap winst- en risico-opslagen binnen een fiscale eenheid en controleer of het bedrijfsmiddel niet >70% aan derden wordt verhuurd."
                },
                {
                    "step": "4. Juiste RVO-indiener & eHerkenning koppelen",
                    "detail": "VOF/maatschap dient één gezamenlijke melding in op KvK van de VOF; vennoten/maten verwerken hun aandeel vervolgens in de eigen aangifte."
                }
            ],
            "nlBestPractice": (
                "Vraag bij iedere agro-, energie- of vastgoedklant met meerdere BV's of een maatschap standaard het KvK-uittreksel "
                "én het fiscale-eenheidsoverzicht op voordat je één melding aanmaakt. Noteer in Mijn RVO altijd het exacte KvK-nummer "
                "van de vennootschap die de factuur betaalt en economisch eigenaar is."
            ),
            "stackingLinks": [
                {"label": "Basisregels EIA 2026: €153 mln plafond & drempels", "relation": "Combineren", "targetModuleId": 1},
                {"label": "KIA 2026 in VOF & samenwerkingsverband (samenloop)", "relation": "Combineren", "targetModuleId": 4},
                {"label": "RVO-portaal, eHerkenning eH3 & ketenmachtiging in praktijk", "relation": "Vervolgstap", "targetModuleId": 25}
            ]
        },
        "scenes": [
            {
                "title": "1. Waarom Rechtsvorm en Samentelling in 2026 Cruciaal zijn",
                "durationSec": 75,
                "citation": "Belastingplan 2026; Art. 3.42 Wet IB 2001",
                "spokenText": (
                    "Veel van onze klanten ondernemen niet vanuit één simpel bedrijfje, maar vanuit een VOF, een agrarische maatschap "
                    "of een holding met meerdere werk-BV's. Tot eind tweeduizend vijfentwintig kon een investeerder het plafond van "
                    "honderddrieënvijftig miljoen euro per apart samenwerkingsverband opnieuw benutten. Sinds één januari tweeduizend "
                    "zesentwintig geldt de samentelbepaling: eigen investeringen en het aandeel in een VOF of maatschap worden bij één "
                    "belastingplichtige bij elkaar opgeteld."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Rechtsvormen & Nieuwe Samentelbepaling per 1-1-2026",
                    "subheading": "Hoe RVO en Belastingdienst VOF, maatschap, BV en fiscale eenheid toetsen",
                    "items": [
                        {"label": "VOF / Maatschap melden", "value": "1 gezamenlijke melding", "note": "Op KvK-nummer van de VOF; daarna toerekening aan vennoten", "tone": "primary"},
                        {"label": "Samentelbepaling 2026", "value": "Eigen + VOF samen", "note": "Per belastingplichtige opgeteld voor max €153 mln/jaar", "tone": "warning"},
                        {"label": "Fiscale Eenheid Vpb", "value": "1 belastingplichtige", "note": "Geen interne winstopslag subsidiabel; plafond geldt voor eenheid", "tone": "error"},
                        {"label": "Verhuuruitzondering", "value": "Max < 70% derden", "note": "Art. 3.45 Wet IB: grotendeels aan derden verhuren sluit EIA uit", "tone": "info"}
                    ],
                    "callout": "Let op: bij een fiscale eenheid wordt elk afzonderlijk lid wél geacht op haar eigen investeringsnaam bij RVO te melden (of via ketenmachtiging)."
                }
            },
            {
                "title": "2. VOF & Maatschap: één RVO-melding, toerekening per vennoot",
                "durationSec": 85,
                "citation": "Brochure EIA 2026, §2.1.1; Art. 3.42 Wet IB 2001",
                "spokenText": (
                    "Hoe werkt het precies in een VOF of maatschap? De inkoop vindt plaats door het samenwerkingsverband en in het "
                    "RVO-portaal dient de VOF één gezamenlijke melding in met haar eigen KvK-nummer en eHerkenning. RVO geeft één "
                    "verklaring af op naam van het samenwerkingsverband. Vervolgens verwerkt iedere maat of vennoot zijn of haar "
                    "aandeel in de eigen aangifte inkomsten- of vennootschapsbelasting. Ook de drempel van tweeduizend vijfhonderd "
                    "euro wordt op het samenwerkingsverband zelf getoetst."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Spelregels voor VOF, Maatschap & Samenwerkingsverbanden",
                    "subheading": "Van gezamenlijke inkoop naar individuele belastingaangifte",
                    "items": [
                        {"label": "Indienen bij RVO", "value": "Op naam van VOF", "note": "Één gezamenlijke melding volstaat voor alle vennoten/maten samen", "tone": "primary"},
                        {"label": "Ondergrens €2.500", "value": "Op VOF-niveau", "note": "Investering van €4.000 door 50/50-VOF haalt de €2.500-eis wél", "tone": "success"},
                        {"label": "Toerekening aftrek", "value": "Naar winst-/inbrengdeel", "note": "Elke vennoot (IB of BV) claimt zijn deel in de eigen aangifte", "tone": "info"},
                        {"label": "Verplichting & KIA", "value": "Samentelling KIA opletten!", "note": "KIA kent al langer een strenge samentelregel op het lage €398k-plafond", "tone": "warning"}
                    ],
                    "callout": "Als een vennoot een persoonlijke BV is, let dan extra op het Vpb-tariefsverschil tussen de maten!"
                }
            },
            {
                "title": "3. Fiscale Eenheid Vpb & Interne Bouwopdrachten",
                "durationSec": 80,
                "citation": "Brochure EIA 2026, §1.3; Art. 15 Wet Vpb 1969",
                "spokenText": (
                    "Bij een holdingstructuur met een fiscale eenheid voor de vennootschapsbelasting komen twee specifieke risico's kijken. "
                    "Ten eerste mag voor de EIA de winst- en risico-opslag die een installatiedochter doorberekent aan een zuster-BV "
                    "binnen dezelfde fiscale eenheid niet worden meegerekend in de investeringskosten. Alleen de zuivere kostprijs telt. "
                    "Ten tweede moet de investering voor de verhuuruitzondering binnen het eigen bedrijf of binnen de fiscale eenheid "
                    "worden gebruikt, dus niet worden verhuurd aan derden."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Signalen bij Groepsstructuren, Fiscale Eenheid & Verhuur",
                    "subheading": "Waarom het organogram altijd op tafel moet vóór de melding",
                    "items": [
                        {"label": "Zuster-BV bouwt installatie", "value": "Interne marge schrappen", "note": "Winst- en risico-opslag binnen fiscale eenheid is niet subsidiabel", "tone": "error"},
                        {"label": "Verhuur aan niet-gevoegde BV", "value": "Check 70%-verhuurgrens", "note": "Ter beschikking stellen aan derden (≥70%) sluit EIA uit (art. 3.45)", "tone": "warning"},
                        {"label": "Holding meldt voor werk-BV", "value": "Ketenmachtiging nodig", "note": "Zonder juiste machtiging staat verkeerd KvK-nummer op verklaring", "tone": "info"},
                        {"label": "Buitenvennoot / CV-structuur", "value": "Samentellen vanaf 2026", "note": "Evenredig deel in project-CV/VOF telt mee voor €153 mln-plafond", "tone": "primary"}
                    ],
                    "callout": "Een vastgoed-BV die een pand mét duurzame installaties verhuurt aan derden buiten fiscale eenheid kan EIA kwijtraken!"
                }
            },
            {
                "title": "4. Rekenvoorbeeld Samentelbepaling 2026 & Interne Factuur",
                "durationSec": 85,
                "citation": "Belastingdienst EIA 2026; Brochure EIA §1.2–1.3",
                "spokenText": (
                    "Laten we dit scherp doorrekenen. Stel, een energie-intensieve werk-BV investeert in tweeduizend zesentwintig zelf "
                    "honderdvijfentwintig miljoen euro in proceselektrificatie en neemt daarnaast voor vijftig procent deel in een "
                    "project-VOF die voor tachtig miljoen euro batterijen plaatst. Het aandeel van de werk-BV is veertig miljoen, wat "
                    "samen honderdvijfenzestig miljoen oplevert. Door de samentelbepaling valt twaalf miljoen boven het plafond van "
                    "honderddrieënvijftig miljoen. Door die twaalf miljoen door te schuiven naar januari behoudt de klant ruim een miljoen Vpb-voordeel."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Casusberekening: Plafond 2026 (€153 mln) & Interne Kostprijs",
                    "subheading": "Hoe 2026-samentelling en fiscale-eenheidsregels in euro's uitpakken",
                    "items": [
                        {"label": "Casus A · Eigen + 50% VOF", "value": "€125 mln + €40 mln", "note": "Totaal €165 mln → €12 mln overschrijding van €153 mln-plafond", "tone": "warning"},
                        {"label": "Optimalisatie naar 2027", "value": "€1,24 mln Vpb behouden", "note": "€12 mln order verplaatsen naar 2027 redt €4,8 mln aftrekpost", "tone": "success"},
                        {"label": "Casus B · Interne factuur FE", "value": "€240k incl. €35k marge", "note": "Alleen zuivere kostprijs (€205k) telt voor EIA", "tone": "info"},
                        {"label": "Netto Vpb op €205.000", "value": "€21.156 netto", "note": "40% × €205.000 = €82.000 aftrek tegen 25,8% Vpb", "tone": "primary"}
                    ],
                    "callout": "Vergeet bij het verschuiven van orders naar 2027 nooit dat het om de besteldatum gaat (niet de betaaldatum!)."
                }
            },
            {
                "title": "5. Top-3 Juridische Valkuilen bij Complexe Entiteiten",
                "durationSec": 80,
                "citation": "Art. 3.42, 3.45 & 3.47 Wet IB 2001; RVO Praktijk",
                "spokenText": (
                    "Drie valkuilen komen bij vennootschappen en VOF's het vaakst terug. Op één: blind uitgaan van aparte plafonds per "
                    "VOF en daardoor boven de honderddrieënvijftig miljoen uitkomen. Op twee: een interne bouwfactuur binnen een fiscale "
                    "eenheid inclusief winstopslag melden of de melding op het KvK van de verkeerde zuster-BV zetten. En op drie: de "
                    "verhuuruitzondering vergeten bij een losse vastgoed-BV die aan externe huurders verhuurt en dus géén recht heeft."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Fiscale & Juridische Valkuilen bij Structuren",
                    "subheading": "Voorkom correcties bij de Belastingdienst-aanslag",
                    "items": [
                        {"label": "#1 Plafondoverschrijding VOF", "value": "Nieuw 2026 risico", "note": "Eigen onderneming + VOF-aandeel worden samengeteld tot €153 mln", "tone": "error"},
                        {"label": "#2 Verkeerd KvK / winstopslag", "value": "Ongeldige verklaring", "note": "Altijd investerende BV met ketenmachtiging; interne marge eruit", "tone": "warning"},
                        {"label": "#3 Verhuur ≥ 70% aan derden", "value": "Art. 3.45 uitsluiting", "note": "Losse verhuur-BV zonder fiscale eenheid met huurder valt af!", "tone": "error"}
                    ],
                    "callout": "Let ook op: een vastgoed-BV die een bestaand gebouw zelf verduurzaamt maar wel zelf exploiteert (bijv. hotel/logies) mag wél!"
                }
            },
            {
                "title": "6. Adviesworkflow & Dossierborging per Rechtsvorm",
                "durationSec": 75,
                "citation": "Subvention Fiscaal-Juridisch Kwaliteitsprotocol",
                "spokenText": (
                    "Borg dit met een strak vier-stappenprotocol. Vraag bij intake het organogram, de KvK-nummers en een eventuele "
                    "fiscale-eenheidsbeschikking op. Tel bij grote investeerders alle 2026-projecten inclusief VOF-participaties op. "
                    "Zuiver interne facturen van winstopslagen en toets verhuur aan derden. En zorg tenslotte dat Mijn RVO wordt benaderd "
                    "via de juiste eHerkenning of ketenmachtiging. Nu ben je klaar voor de zes specialistische casusvragen!"
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Groeps- & Rechtsvormcheck voor Specialisten",
                    "subheading": "Sluitende afstemming tussen adviseur, fiscalist en backoffice",
                    "items": [
                        {"label": "Stap 1 · Organogram & KvK", "value": "Wie is eigenaar?", "note": "Stel vast welke BV of VOF economisch eigenaar wordt", "tone": "primary"},
                        {"label": "Stap 2 · Samenteltoets", "value": "Max €153 mln (2026)", "note": "Tel eigen bedrijf en participaties in VOF/maatschap op", "tone": "warning"},
                        {"label": "Stap 3 · Zuiveren & Verhuur", "value": "Geen marge / <70%", "note": "Schrap fiscale-eenheidswinstopslag en check art. 3.45 verhuur", "tone": "info"},
                        {"label": "Stap 4 · eH3 & Ketenmachtiging", "value": "Juiste indiener", "note": "Vervolg: Module 1 (Basis), Module 4 (KIA) & Module 25 (Portaal)", "tone": "success"}
                    ],
                    "callout": "Bij een VOF altijd de getekende maatschaps-/VOF-akte opvragen om de winst- en investeringsverdeling te documenteren."
                }
            }
        ],
        "quiz": [
            {
                "question": "Een vof met twee gelijke vennoten (50/50) koopt in 2026 een energiebesparende installatie van €4.200. Vennoot A en Vennoot B vragen zich af of dit wel kan omdat €4.200 gedeeld door 2 slechts €2.100 per vennoot is. Wat geldt voor de €2.500-drempel en de melding?",
                "options": [
                    "Geen EIA mogelijk omdat iedere vennoot onder €2.500 blijft.",
                    "Wel EIA mogelijk: de VOF dient één gezamenlijke melding in voor €4.200 (boven €2.500), en iedere vennoot claimt zijn aandeel (€2.100 × 40%) in de eigen aangifte.",
                    "Iedere vennoot moet apart een RVO-melding indienen van €2.100.",
                    "Alleen Vennoot A mag alles op zijn eigen eenmanszaak melden."
                ],
                "correct": 1,
                "explanation": "Voor een VOF of maatschap wordt één gezamenlijke RVO-melding ingediend voor het samenwerkingsverband en wordt de €2.500-drempel op de totale investering van de VOF getoetst. De toerekening volgt daarna in de persoonlijke aangifte.",
                "citation": "Brochure EIA 2026, §2.1.1; Art. 3.42 Wet IB 2001"
            },
            {
                "question": "Per 1 januari 2026 geldt de nieuwe samentelbepaling voor de EIA. Een holding-BV heeft in 2026 al €130 miljoen aan energie-investeringen gedaan. Daarnaast investeert een maatschap waarin deze BV voor 40% deelneemt €75 miljoen. Welk bedrag overschrijdt bij de BV het EIA-maximum?",
                "options": [
                    "€0, want het maximum van €153 miljoen geldt per entiteit afzonderlijk.",
                    "€7 miljoen (€130 mln eigen + 40% × €75 mln = €160 mln minus het plafond van €153 mln).",
                    "€52 miljoen (€130 mln + €75 mln minus €153 mln).",
                    "€75 miljoen, omdat maatschappen vanaf 2026 zijn uitgesloten."
                ],
                "correct": 1,
                "explanation": "Sinds 1-1-2026 telt per belastingplichtige het evenredige aandeel in een samenwerkingsverband mee: €130 mln + (40% × €75 mln = €30 mln) = €160 mln. Dat overschrijdt het €153 mln-plafond met €7 miljoen.",
                "citation": "Belastingdienst EIA 2026; Belastingplan 2026"
            },
            {
                "question": "Werk-BV X en Installatie-BV Y vormen samen een fiscale eenheid voor de Vpb (art. 15 Wet Vpb 1969). BV Y levert een warmtepompsysteem aan BV X voor €300.000, waarin €40.000 interne winst- en risico-opslag zit. Voor welk bedrag komt dit in aanmerking voor EIA?",
                "options": [
                    "€300.000, omdat een zakelijke verkoopprijs tussen BV's verplicht is.",
                    "€260.000, want opslagen voor winst en risico bij opdrachten binnen een fiscale eenheid komen niet in aanmerking voor EIA.",
                    "€0, omdat transacties binnen een fiscale eenheid volledig zijn uitgesloten van EIA.",
                    "€280.000, omdat 50% van de interne opslag wel telt."
                ],
                "correct": 1,
                "explanation": "Brochure EIA 2026 (§1.3) bepaalt expliciet dat opslagen voor winst en risico bij opdrachten binnen een fiscale eenheid niet voor EIA in aanmerking komen.",
                "citation": "Brochure EIA 2026, §1.3 (Kosten die niet in aanmerking komen)"
            },
            {
                "question": "Een vastgoedbelegger (losse BV zonder fiscale eenheid met de huurders) verhuurt een bedrijfspand 100% voor langere tijd aan een logistieke derde partij en investeert in een nieuwe koelinstallatie in dat pand. Komt de verhuur-BV voor EIA in aanmerking?",
                "options": [
                    "Ja, iedere Vpb-plichtige BV krijgt EIA ongeacht verhuur.",
                    "Nee, bedrijfsmiddelen die hoofdzakelijk (≥70%) bestemd zijn om ter beschikking te worden gesteld aan derden zijn uitgesloten van investeringsaftrek (art. 3.45 Wet IB 2001).",
                    "Ja, mits de huurder afziet van zijn eigen claim.",
                    "Alleen als het pand energielabel A+++ haalt."
                ],
                "correct": 1,
                "explanation": "Op grond van art. 3.45 Wet IB 2001 zijn bedrijfsmiddelen die zijn bestemd om hoofdzakelijk (70% of meer) ter beschikking te worden gesteld (verhuurd) aan derden uitgesloten van EIA/MIA/KIA, behoudens specifieke uitzonderingen zoals kortdurende verhuur of verhuur binnen dezelfde fiscale eenheid.",
                "citation": "Art. 3.45 lid 2 Wet IB 2001; Belastingdienst Verhuuruitzondering"
            },
            {
                "question": "Hoe moet een intermediair of adviseur een EIA-melding indienen voor een werkmaatschappij binnen een grotere BV-structuur?",
                "options": [
                    "Met het persoonlijke DigiD van de directeur.",
                    "Via Mijn RVO met een eigen eHerkenningsmiddel (eH3) van de intermediair plus een geldige ketenmachtiging afgegeven door de investerende BV (of de BV zelf met eigen eH3).",
                    "Op het eHerkenningsmiddel van de werk-BV dat de directeur op een stickje meestuurt.",
                    "Per aangetekende brief als de werk-BV geen eigen eHerkenning heeft."
                ],
                "correct": 1,
                "explanation": "Alleen digitaal aanvragen met eHerkenning is toegestaan. Een intermediair gebruikt zijn eigen eHerkenningsmiddel (niveau eH2+/eH3) met geldige ketenmachtiging op het KvK-nummer van de investerende entiteit.",
                "citation": "Brochure EIA 2026, §2.1.1; RVO.nl/eia/aanvragen"
            },
            {
                "question": "Drie broers hebben samen een melkveehouderij-VOF die in 2026 investeert in energiezuinige melkkoeling (code 220216). Wat gebeurt er in Mijn RVO als per abuis drie losse meldingen voor elk één derde van het bedrag worden ingediend?",
                "options": [
                    "Geen probleem, RVO telt de drie meldingen vanzelf op.",
                    "Foutief en risicovol: bij één investering van het samenwerkingsverband hoort één gezamenlijke melding op KvK van de VOF; losse deelmeldingen op privé-namen missen de juiste juridische grondslag en kunnen onder de €2.500-drempel zakken.",
                    "RVO kent elke broer 40% toe over het totaalbedrag.",
                    "De VOF krijgt dan automatisch 3× zoveel voordeel."
                ],
                "correct": 1,
                "explanation": "De VOF is het samenwerkingsverband dat de investering aangaat; RVO schrijft één gezamenlijke melding op naam van de VOF voor, waarna de toerekening fiscaal via de VOF-winstverdeling loopt.",
                "citation": "Brochure EIA 2026, §2.1.1 (Maatschappen en firma's)"
            }
        ],
        "onePager": [
            {"title": "1. Samentelbepaling 2026", "body": "Nieuw per 1-1-2026: eigen investeringen + aandeel in VOF/maatschap worden per belastingplichtige opgeteld voor max €153 mln."},
            {"title": "2. VOF & Maatschap", "body": "1 gezamenlijke melding op KvK van de VOF; drempel €2.500 geldt voor de VOF-investering. Aftrek wordt toegerekend aan maten/vennoten."},
            {"title": "3. Fiscale Eenheid Vpb", "body": "Vormt samen 1 belastingplichtige voor het €153 mln-plafond; melding in Mijn RVO staat op de investerende BV (via eH3/ketenmachtiging)."},
            {"title": "4. Interne Facturen FE", "body": "Opslagen voor winst en risico bij leveringen tussen BV's binnen dezelfde fiscale eenheid zijn uitgesloten van EIA."},
            {"title": "5. Verhuuruitzondering", "body": "Bedrijfsmiddelen bestemd om ≥70% aan derden ter beschikking te stellen (art. 3.45 Wet IB) zijn uitgesloten — toets verhuurconstructies vooraf!"},
            {"title": "6. KIA-Verschil", "body": "Pas op: de KIA kent een aparte, veel lagere samentelbepaling in VOF/maatschap (€398.236-plafond) — stem af met de fiscalist."},
            {"title": "7. Ketenmachtiging", "body": "Gebruik nooit iemand anders' inlogmiddel; dien in met eigen eH3 + ketenmachtiging op het juiste investerende KvK-nummer."},
            {"title": "8. Intake-Stukken", "body": "Vraag bij intake altijd: organogram, KvK-uittreksels, VOF/maatschapsakte en eventuele beschikking fiscale eenheid."}
        ]
    },
    {
        "id": 6,
        "code": "Module 6",
        "scheme": "EIA",
        "track": "Cat. A & G · Bedrijfsgebouwen",
        "level": "Basis",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Bestaande Bedrijfsgebouwen: Pakketmelding Code 210000 & 210001 (€85/m²/labelsprong)",
        "durationSec": 460,
        "durationLabel": "7:40",
        "estManualReadMin": 65,
        "teams": ["Vastgoed", "Wonen", "Alle teams", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026, Cat. A Codes 210000 & 210001; RVO.nl/milieu-en-energielijst-2026/210000",
        "legalBasis": "Uitvoeringsregeling energie-investeringsaftrek 2001, Categorie A (210000/210001); ISSO 75.1 / NTA 8800",
        "context": {
            "policyWhy": (
                "Bij grootschalige renovatie van bestaande utiliteitsgebouwen (kantoren, winkels, bedrijfshallen, zorg of logies) "
                "lopen losse maatregelen zoals standaard LED-verlichting, kierdichting of HR++-glas vaak vast op afzonderlijke "
                "[W]-eisen. Met de pakketmeldingen 210000 (algemene labelsprong) en 210001 (Renovatiestandaard) stimuleert RVO een "
                "integrale verduurzaming volgens ISSO 75.1, beloond tot €85 per m² gebruiksoppervlak per gerealiseerde labelsprong."
            ),
            "clientSignals": [
                '"We strippen een oud kantoor van 2.000 m² van label D naar label A — inclusief LED, gevelisolatie en klimaat" → Reken direct code 210000 door (3 sprongen × €85/m² = max €255/m² = €510.000)!',
                '"Ons gebouw heeft al energielabel A, dus we kunnen geen labelsprong meer maken?" → Onjuist! In de toelichting bij 210000/210001 geldt ook een sprong van A naar A+ (en naar A++/A+++) als volwaardige labelsprong.',
                '"We willen eerst de warmtepomp los melden onder 211106 en de rest onder 210000" → Pas op! Een maatregel die je apart meldt, telt níet meer mee voor de labelsprong onder 210000.',
                '"Wat is het verschil tussen 210000 en 210001?" → Code 210001 geldt specifiek als het einddoel de Renovatiestandaard haalt (A+++, of A++ voor gezondheidszorg met bed, logies en sport).',
                '"We moeten van label C naar een totaalverbetering: tellen de kosten van het EP-U maatwerkadvies en de blowerdoortest mee in dat €85/m²-plafond?" → Nee, Hoofdstuk G-advieskosten en de blowerdoortest vallen buiten het €85/m²-plafond!',
                '"We hebben de isolatie vorige week al besteld en laten volgende week het maatwerkadvies maken" → Fataal voor 210000! Alle verplichtingen ná de opsteldatum van het EP-U MWA tellen pas mee; schakel voor die bestelling over op losse specifieke codes.'
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Integrale kantoorrenovatie onder code 210000",
                    "title": "Renovatie 2.000 m² kantoorgebouw van label D naar label A (3 labelsprongen)",
                    "sector": "Vastgoed / Zakelijke dienstverlening (BV, 25,8% Vpb)",
                    "investment": "€483.500 totaalpakket (isolatie, HR++-glas, LED+daglichtregeling, ventilatie, warmtepomp) + €4.500 EP-U MWA & blowerdoortest",
                    "calculation": "Plafond 210000: 2.000 m² × 3 labelsprongen (D→C→B→A) × €85/m² = €510.000 (> €483.500, dus volledige pakket past!) + €4.500 advieskosten buiten plafond = €488.000 × 40% × 25,8%",
                    "outcome": "€50.362 netto Vpb-voordeel (~€49.897 op het pakket + €464 op advies/blowerdoortest), inclusief maatregelen zonder losse [W]-code!"
                },
                {
                    "label": "Casus B · Pakketmelding 210000 vs. losse specifieke codes + MIA\\Vamil",
                    "title": "Logistiek centrum 4.000 m² (label C → B = 1 sprong) met €620.000 dakisolatie & WKO-warmtepomp",
                    "sector": "Logistiek Vastgoed (BV, 25,8% Vpb)",
                    "investment": "€620.000 (€340.000 gebouwgebonden pakket + €280.000 installaties)",
                    "calculation": "Code 210000 plafond: 4.000 m² × 1 sprong × €85 = max €340.000 grondslag (€35.088 Vpb). Alternatief losse codes: 210403 dakisolatie (€200k) + 211106/251201 WKO-warmtepomp (€280k) = €480.000 grondslag (€49.536 Vpb)",
                    "outcome": "Bij slechts 1 labelsprong in een duur pand winnen de losse specifieke codes (en check MIA BREEAM/GPR) met +€14.448 extra netto voordeel!"
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Fatale valkuil",
                    "title": "Dubbelmelding of opsplitsing waardoor een maatregel niet meer voor de labelsprong telt",
                    "risk": "Maatregelen mogen nooit én onder 210000/210001 én onder een losse code worden gemeld. Als de warmtepomp apart wordt gemeld, telt hij niet mee in de nieuwe labelsprongberekening van 210000 — waardoor de sprong vaak inzakt!",
                    "recovery": "Maak vóór de eerste melding een volledige afweging: óf alles in 210000/210001 (mits het €85/m²/sprong-plafond hoog genoeg is), óf bewust geen 210000 en alleen losse specifieke codes."
                },
                {
                    "rank": "#2 Veelgemaakte fout",
                    "title": "Te laag plafond vergeten bij grote gebouwen met slechts 1 labelsprong (of label A → A+)",
                    "risk": "Bij 1.000 m² en slechts 1 labelsprong is het plafond €85.000. Kost de renovatie €250.000, dan valt €165.000 buiten de boot terwijl specifieke codes (bijv. 210402/211106) vaak veel hoger reiken.",
                    "recovery": "Bereken altijd vooraf de benutte investeringsruimte: (m² gebruiksoppervlak × aantal labelsprongen × €85) versus som van specifieke [W]-codes."
                },
                {
                    "rank": "#3 Dossier- en auditrisico",
                    "title": "Verouderd energielabel of verkeerd eindlabel zonder officiële EP-U registratie",
                    "risk": "Voor 210000 en 210001 is zowel een beginlabel (of aantoonbare uitgangssituatie in EP-U MWA) als een nieuw geregistreerd energielabel na oplevering vereist; ook moet de sprong inclusief A→A+ feitelijk worden gehaald.",
                    "recovery": "Leg vóór de verbouwing de uitgangssituatie door een gecertificeerd EP-U-adviseur vast en laat na afronding direct het definitieve energielabel registreren."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Gebruiksoppervlak (m²) en beoogde labelsprong berekenen",
                    "detail": "Bepaal conform BAG/EP-U het gebruiksoppervlak, het huidige energielabel en het aantal labelsprongen (let op: A→A+, A+→A++, A++→A+++ tellen elk als 1 sprong)."
                },
                {
                    "step": "2. Reken plafond €85/m²/sprong naast losse specifieke codes",
                    "detail": "Vergelijk (m² × sprongen × €85) met wat losse codes (isolatie, HR+++ glas, warmtepomp, WKO) en evt. MIA\\Vamil (BREEAM/GPR) samen opleveren."
                },
                {
                    "step": "3. Kies 210000 of 210001 (Renovatiestandaard)",
                    "detail": "Wordt de Renovatiestandaard gehaald (A+++, of A++ voor zorg-met-bed, logies, sport), gebruik dan 210001; anders 210000."
                },
                {
                    "step": "4. Bewaak volgorde EP-U MWA & afzonderlijke advieskosten",
                    "detail": "Zorg dat het EP-U maatwerkadvies gedateerd is vóór de allereerste investeringsverplichting en meld MWA + blowerdoortest apart als advieskosten."
                }
            ],
            "nlBestPractice": (
                "Bouw voor elke vastgoedrenovatie een keuzesheet '210000 Pakket vs. Specifieke Codes': zet naast elkaar (1) het totale "
                "plafond €85/m²/sprong, (2) welke maatregelen in het project geen losse [W]-code hebben (zoals LED of HR++-glas) en "
                "(3) de datum waarop het getekende EP-U maatwerkadvies uiterlijk opgeleverd moet zijn."
            ),
            "stackingLinks": [
                {"label": "Fatale volgorde EP-U Maatwerkadvies (MWA) & energielabel", "relation": "Vervolgstap", "targetModuleId": 7},
                {"label": "Warmtepompen, schilisolatie & blowerdoortest als losse route", "relation": "Alternatief", "targetModuleId": 9},
                {"label": "DUMAVA 2026: als maatschappelijk vastgoed niet Vpb-plichtig is", "relation": "Alternatief", "targetModuleId": 129}
            ]
        },
        "scenes": [
            {
                "title": "1. De Kracht van Pakketmeldingen 210000 & 210001",
                "durationSec": 75,
                "citation": "Brochure EIA 2026, Cat. A Codes 210000 & 210001",
                "spokenText": (
                    "Renoveert een klant een bestaand bedrijfsgebouw? Dan zijn codes tweehonderdtienduizend en tweehonderdtienduizend-één "
                    "vaak echte goudmijnen. In plaats van dat elk schroefje of elke armatuur aan een strenge losse W-code moet voldoen, "
                    "meld je het hele verduurzamingspakket in één keer op basis van een aangetoonde energielabelsprong volgens ISSO "
                    "vijfenzeventig punt één. Het maximum investeringsbedrag is vijfentachtig euro per vierkante meter gebruiksoppervlak, "
                    "vermenigvuldigd met elke behaalde labelsprong."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Code 210000 & 210001 (Renovatiestandaard) in cijfers",
                    "subheading": "Integrale pakketmelding voor bestaande utiliteitsgebouwen (ISSO 75.1)",
                    "items": [
                        {"label": "Plafond per labelsprong", "value": "€85 / m²", "note": "Per m² gebruiksoppervlak (GO) × aantal gerealiseerde labelsprongen", "tone": "primary"},
                        {"label": "Label A → A+ (e.v.)", "value": "Telt volledig mee!", "note": "Ook A→A+, A+→A++ en A++→A+++ tellen als aparte sprongen", "tone": "success"},
                        {"label": "Code 210001 doel", "value": "Renovatiestandaard", "note": "A++ voor zorg met bed, logies & sport; A+++ voor alle overige functies", "tone": "info"},
                        {"label": "MWA & Blowerdoortest", "value": "Buiten €85-plafond", "note": "Advieskosten onder Hoofdstuk G tellen niet mee in het €85/m²-maximum", "tone": "neutral"}
                    ],
                    "callout": "Groot voordeel: maatregelen zonder eigen [W]-code (zoals standaard LED of kierdichting) mogen onder 210000 wél mee!"
                }
            },
            {
                "title": "2. Spelregels: Pakket versus Specifieke Codes & Zonnepanelen",
                "durationSec": 80,
                "citation": "RVO.nl/milieu-en-energielijst-2026/210000 & 210001",
                "spokenText": (
                    "Er geldt één ijzeren spelregel bij code tweehonderdtienduizend: je mag een maatregel nooit dubbel melden én onder "
                    "de pakketcode én onder een specifieke code. En let op het omgekeerde effect: haal je bijvoorbeeld een warmtepomp uit "
                    "het pakket om hem apart onder zijn eigen code te melden, dan telt die warmtepomp bij RVO níet meer mee voor het "
                    "berekenen van de labelsprong! Je moet dus vooraf rekenen welke route het hoogste totaalbedrag oplevert."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Keuzeregels tussen Pakketmelding en Specifieke Codes",
                    "subheading": "Voorkom dubbelmelding en verlies van labelsprongen",
                    "items": [
                        {"label": "Verbod op dubbelmelding", "value": "Of 210000, of specifiek", "note": "Eenzelfde maatregel kan nooit twee keer in aanmerking komen", "tone": "error"},
                        {"label": "Effect op labelsprong", "value": "Alleen pakket telt mee", "note": "Apart gemelde maatregelen tellen niet mee voor de sprong onder 210k", "tone": "warning"},
                        {"label": "Zonnepanelen / opwek", "value": "Let op max & aftrek", "note": "Toets opwek apart (of binnen MWA-sprong) vs. specifieke code 251102", "tone": "info"},
                        {"label": "Uitsluitend bestaand", "value": "Geen nieuwbouw", "note": "Sloop tot fundering en nieuwbouw = uitgesloten van 210000/210001", "tone": "neutral"}
                    ],
                    "callout": "Let op bij 210001: behaal je label A++ als zorggebouw met bed, logies of sport, dan voldoe je aan de Renovatiestandaard!"
                }
            },
            {
                "title": "3. Wanneer kies je 210000 en wanneer losse codes?",
                "durationSec": 75,
                "citation": "Subvention Vastgoedadvies; Energielijst 2026 Cat. A",
                "spokenText": (
                    "In het klantgesprek herken je snel welke route wint. Wil een belegger een oud kantoor met veel goedkope schil-, "
                    "verlichtings- en regelmaatregelen drie of vier labels omhoog tillen? Dan wint pakketcode tweehonderdtienduizend met "
                    "vlag en wimpel. Maar gaat het om een grote loods waar maar één labelsprong wordt gehaald terwijl een dure WKO of "
                    "zonwering-met-triple-glas geplaatst wordt? Dan komt het plafond van vijfentachtig euro per meter vaak veel te laag uit."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Beslissignalen: Pakket 210000/210001 vs. Losse [W]-codes",
                    "subheading": "In 30 seconden de winnende vastgoedroute inschatten",
                    "items": [
                        {"label": "3+ labelsprongen (D→A+)", "value": "Kies 210000 / 210001", "note": "4 sprongen × €85 = €340/m² ruimte incl. niet-[W]-posten zoals LED", "tone": "success"},
                        {"label": "1 labelsprong + dure WKO", "value": "Check losse codes!", "note": "1 × €85/m² is te krap voor diepe investeringen; losse codes vaak hoger", "tone": "warning"},
                        {"label": "Al besteld vóór MWA?", "value": "Noodroute losse codes", "note": "Investering vóór MWA-datum is uitgesloten van 210000 (wel evt. losse code)", "tone": "error"},
                        {"label": "Circulair/BREEAM-nieuwbouw", "value": "Check MIA\\Vamil (31)", "note": "Bij nieuwbouw of zeer duurzame bouw levert MIA vaak >14% op", "tone": "info"}
                    ],
                    "callout": "Vergeet niet: als een maatregel (zoals standaard LED) geen [W]-code heeft, kan die soms wel onder 210000 óf via 310000."
                }
            },
            {
                "title": "4. Rekenvoorbeeld: 2.000 m² Kantoor (D → A) vs. 1-Sprong Loods",
                "durationSec": 80,
                "citation": "Brochure EIA 2026, Code 210000; ISSO 75.1",
                "spokenText": (
                    "Reken altijd twee scenario's naast elkaar. In casus A renoveert een eigenaar een kantoor van tweeduizend vierkante "
                    "meter van label D naar label A: dat zijn drie sprongen. Tweeduizend maal drie maal vijfentachtig euro geeft een plafond "
                    "van vijfhonderdtienduizend euro. De totale verbouwing van vierhonderddrieëntachtigduizend vijfhonderd euro past er "
                    "volledig in, en levert vijftigduizend driehonderdtweeënzestig euro netto op. In casus B, bij slechts één sprong "
                    "in een grote loods, winnen de losse codes met ruim veertienduizend euro voorsprong."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekenvoorbeeld: Pakket 210000 (3 sprongen) vs. 1 Sprong",
                    "subheading": "Waarom vooraf vergelijken tienduizenden euro's verschil maakt",
                    "items": [
                        {"label": "Casus A · 2.000 m² (D → A)", "value": "Max €510.000 plafond", "note": "2.000 m² × 3 sprongen × €85 = €510k (investering €483,5k past 100%)", "tone": "success"},
                        {"label": "Casus A · Netto Vpb-winst", "value": "€50.362 netto", "note": "Incl. €4.500 MWA + blowerdoortest buiten het €85/m²-plafond", "tone": "primary"},
                        {"label": "Casus B · 4.000 m² (C → B)", "value": "Max €340.000 onder 210k", "note": "1 sprong beperkt €620k-investering tot €35.088 Vpb-voordeel", "tone": "warning"},
                        {"label": "Casus B · Losse [W]-codes", "value": "€49.536 netto (+€14,4k)", "note": "Dakisolatie 210403 (€200k) + WKO/WP (€280k) = €480k grondslag", "tone": "info"}
                    ],
                    "callout": "Tel labelsprongen nauwkeurig: G→F→E→D→C→B→A→A+→A++→A+++! A naar A+ telt officieel als één extra sprong."
                }
            },
            {
                "title": "5. Top-3 Valkuilen bij Code 210000 & 210001",
                "durationSec": 75,
                "citation": "RVO.nl/milieu-en-energielijst-2026/210000 & 210001",
                "spokenText": (
                    "Pas op voor drie klassieke valkuilen bij pakketmeldingen. Op één: één deelmaatregel apart onder een specifieke "
                    "W-code melden en daardoor de resterende labelsprong in 210000 onderuit halen. Op twee: zonder rekenvergelijking "
                    "voor 210000 kiezen terwijl losse specifieke codes bij één labelsprong veel ruimer uitpakken. En op drie: starten "
                    "met bestellen voordat het EP-U maatwerkadvies op papier staat — waar we in de volgende module volledig op inzoomen."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Valkuilen bij Pakketmelding 210000 & 210001",
                    "subheading": "Voorkom verlies van labelsprongen of afwijzing van het hele pakket",
                    "items": [
                        {"label": "#1 Pakket & los mixen", "value": "Sprong verdwijnt", "note": "Apart gemelde maatregel telt niet meer mee voor 210000-labelwinst", "tone": "error"},
                        {"label": "#2 Plafond niet vergeleken", "value": "Te laag maximum", "note": "1 sprong à €85/m² kapt vaak af; check altijd som van losse codes", "tone": "warning"},
                        {"label": "#3 Opdracht vóór MWA-datum", "value": "Volledig uitgesloten", "note": "Verplichtingen vóór opsteldatum EP-U MWA tellen nooit mee!", "tone": "error"}
                    ],
                    "callout": "Let op: de definitieve energielabelregistratie na oplevering moet aantonen dat de beloofde sprong echt gehaald is."
                }
            },
            {
                "title": "6. Adviesworkflow & Doorstart naar EP-U MWA (Module 7)",
                "durationSec": 75,
                "citation": "Subvention Vastgoedproces EIA 2026",
                "spokenText": (
                    "De vaste aanpak voor elke renovatie van een bestaand bedrijfsgebouw bestaat uit vier stappen. Stel eerst het exacte "
                    "gebruiksoppervlak en startlabel vast. Reken daarna direct het pakketplafond van vijfentachtig euro per meter per "
                    "labelsprong uit naast de losse specifieke codes en eventueel MIA voor duurzaam vastgoed. Kies vervolgens tussen "
                    "code tweehonderdtienduizend en tweehonderdtienduizend-één, en zorg dat het maatwerkadvies vóór de allereerste "
                    "opdrachtbevestiging klaarligt."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Renovatiekeuze (210000 / 210001)",
                    "subheading": "Optimale balans tussen pakketvrijheid en investeringsruimte",
                    "items": [
                        {"label": "Stap 1 · Startlabel & GO (m²)", "value": "ISSO 75.1 meting", "note": "Check exact m² gebruiksoppervlak en beginlabel (incl. A→A+)", "tone": "primary"},
                        {"label": "Stap 2 · Plafond vs. Los", "value": "m² × sprong × €85", "note": "Vergelijk netto EIA-ruimte met losse [W]-codes en MIA\\Vamil", "tone": "info"},
                        {"label": "Stap 3 · Codekeuze", "value": "210000 vs. 210001", "note": "210001 bij behalen Renovatiestandaard (A++ zorg/logies/sport; A+++ rest)", "tone": "success"},
                        {"label": "Stap 4 · MWA eerst!", "value": "Vóór eerste order", "note": "Vervolg: Module 7 (MWA-volgorde), Module 9 (Schil) & Module 129 (DUMAVA)", "tone": "neutral"}
                    ],
                    "callout": "Is het gebouw maatschappelijk vastgoed (school, stichting, cultuur)? Check dan eerst DUMAVA (Module 129)!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Een bestaande winkelruimte van 1.200 m² gebruiksoppervlak verbetert via een opgesteld EP-U maatwerkadvies van energielabel A naar energielabel A++. Hoeveel labelsprongen telt RVO voor het €85/m²-plafond onder code 210000?",
                "options": [
                    "0 labelsprongen, omdat label A al het eindniveau is voor EIA.",
                    "1 labelsprong, omdat plussen na label A als één collectieve stap gelden.",
                    "2 labelsprongen (A → A+ geldt als 1 sprong, en A+ → A++ als de 2e sprong → max €204.000).",
                    "3 labelsprongen."
                ],
                "correct": 2,
                "explanation": "In de toelichting bij 210000 en 210001 bevestigt RVO dat een verbetering van A naar A+ ook als een labelsprong geldt. Van A naar A++ zijn dus 2 sprongen: 1.200 × 2 × €85 = €204.000 maximum.",
                "citation": "RVO Milieu- en Energielijst 2026, codes 210000 & 210001"
            },
            {
                "question": "Voor welke bestaande utiliteitsgebouwen geldt onder code 210001 (Renovatiestandaard) energielabel A++ als te behalen eindniveau in plaats van A+++?",
                "options": [
                    "Voor kantoren en winkels gebouwd vóór 1995.",
                    "Voor gebouwen met hoofdgebruiksfunctie gezondheidszorg met bed, logies of sport.",
                    "Voor alle bedrijfshallen en magazijnen zonder koelinstallatie.",
                    "Voor monumentale panden van een stichting."
                ],
                "correct": 1,
                "explanation": "De toelichting bij code 210001 bepaalt dat de Renovatiestandaard A++ is voor gezondheidszorg met bed, logies en sport; voor alle andere hoofdgebruiksfuncties geldt A+++.",
                "citation": "RVO Milieu- en Energielijst 2026, toelichting code 210001"
            },
            {
                "question": "Een renovatieproject van €300.000 bestaat uit €180.000 voor gevelisolatie en HR++ glas en €120.000 voor een halogeenvrije warmtepomp. De klant wil de warmtepomp apart melden onder code 211106 en de schil onder code 210000. Waarom is dit een gevaarlijke keuze?",
                "options": [
                    "Omdat de EIA bij gesplitste melding daalt van 40% naar 20%.",
                    "Omdat een apart gemelde maatregel niet meer meetelt voor de gerealiseerde labelsprong onder 210000, én HR++ glas (zonder HR+++ Ug ≤ 0,7) buiten 210000 geen eigen [W]-code heeft.",
                    "Omdat RVO maximaal één melding per gebouw per jaar toestaat.",
                    "Omdat een warmtepomp nooit onder code 210000 mag vallen."
                ],
                "correct": 1,
                "explanation": "Een apart gemelde maatregel onder een specifieke code telt niet meer mee in de labelsprong van code 210000. Daardoor daalt het aantal sprongen en daarmee het €85/m²-plafond voor het resterende pakket.",
                "citation": "RVO Milieu- en Energielijst 2026, toelichting code 210000"
            },
            {
                "question": "Een gebouw van 1.500 m² gaat van label C naar A+ (3 sprongen: C→B→A→A+). De renovatie kost €360.000, plus €6.500 voor het vooraf opgestelde EP-U MWA en €2.500 voor een blowerdoortest (Hoofdstuk G). Wat is het maximale investeringsbedrag dat voor EIA in aanmerking komt?",
                "options": [
                    "€382.500 voor renovatie, inclusief de €9.000 advies- en testkosten.",
                    "€360.000 voor de renovatie (past onder €382.500 plafond) plus €9.000 voor EP-U MWA & blowerdoortest buiten het plafond = €369.000.",
                    "€382.500 minus €9.000 = €373.500.",
                    "€127.500 (maximaal €85 per m² ongeacht het aantal sprongen)."
                ],
                "correct": 1,
                "explanation": "Het pakketplafond is 1.500 × 3 × €85 = €382.500, dus alle €360.000 renovatiekosten passen erin. De kosten van het EP-U maatwerkadvies en een blowerdoortest (Hoofdstuk G) worden apart gemeld en tellen niet mee in het €85/m²-maximum.",
                "citation": "RVO Milieu- en Energielijst 2026, codes 210000 & Hoofdstuk G"
            },
            {
                "question": "Een oud bedrijfspand wordt tot op de kale fundering gesloopt en op dezelfde plek wordt een volledig nieuw energielabel A+++-kantoor gebouwd. Mag deze investering worden gemeld onder code 210001?",
                "options": [
                    "Ja, mits er een EP-U maatwerkadvies op de tekening is gebaseerd.",
                    "Nee, code 210000 en 210001 gelden uitsluitend voor het verbeteren van bestaande bedrijfsgebouwen; sloop tot op de fundamenten en nieuwbouw zijn uitgesloten.",
                    "Ja, tegen het halve plafond van €42,50/m².",
                    "Alleen voor de installatietechniek, niet voor het casco."
                ],
                "correct": 1,
                "explanation": "Zowel 210000 als 210001 zien uitsluitend op het verbeteren van bestaande bedrijfsgebouwen. Sloop tot de fundamenten geldt fiscaal en voor RVO als nieuwbouw.",
                "citation": "Brochure EIA 2026, Cat. A (210000/210001 & 310000/410000)"
            },
            {
                "question": "Een bedrijfshal van 5.000 m² gaat van energielabel D naar C (1 labelsprong) door een nieuw dak met biobased isolatie (€320.000) en nieuwe triple beglazing met buitenzonwering (€240.000). Wat is slimmer: melden onder 210000 of via losse specifieke codes (210404 + 210400)?",
                "options": [
                    "Code 210000 is altijd slimmer bij grote bedrijfshallen.",
                    "Losse specifieke codes zijn veel slimmer: 210000 wordt gekapt op 5.000 × 1 × €85 = €425.000, terwijl de specifieke codes (mits binnen €/m²-plafond) tot €560.000 grondslag kunnen gaan.",
                    "Beide tegelijk aanvragen en kijken welke RVO als hoogste goedkeurt.",
                    "Code 210001 aanvragen zonder label A+++ te halen."
                ],
                "correct": 1,
                "explanation": "Bij slechts 1 labelsprong begrenst code 210000 het bedrag op €425.000. Bij aparte melding onder 210404 (biobased isolatie max €75/m²) en 210400 (HR+++ glas + zonwering max €750/m²) is het totale subsidiabele bedrag substantieel hoger.",
                "citation": "RVO Milieu- en Energielijst 2026, codes 210000, 210400 & 210404"
            }
        ],
        "onePager": [
            {"title": "1. Doel 210000 & 210001", "body": "Integrale pakketmelding voor verduurzaming van bestaande bedrijfsgebouwen op basis van een ISSO 75.1 energielabelsprong."},
            {"title": "2. Plafond €85/m²/sprong", "body": "Max investeringsbedrag = gebruiksoppervlak (m²) × aantal gerealiseerde labelsprongen × €85. A→A+ telt ook als volwaardige sprong."},
            {"title": "3. Renovatiestandaard 210001", "body": "Specifieke pakketcode bij behalen eindlabel A+++ (of A++ voor gezondheidszorg met bed, logies en sport)."},
            {"title": "4. Voordeel van het Pakket", "body": "Ook maatregelen zonder losse [W]-code (zoals standaard LED, HR++-glas, kierdichting) mogen mee in de grondslag van 210000/210001."},
            {"title": "5. Geen Dubbelmelding", "body": "Een maatregel in 210000/210001 mag nooit ook los gemeld worden — en een apart gemelde maatregel telt niet mee voor de labelsprong."},
            {"title": "6. EP-U MWA Vóór Opdracht", "body": "Het EP-U maatwerkadvies MOET opgesteld zijn vóórdat de allereerste investeringsverplichting is aangegaan."},
            {"title": "7. Advies & Blowerdoortest", "body": "Kosten voor EP-U MWA en een blowerdoortest (Hoofdstuk G) vallen apart en tellen niet mee in het €85/m²-maximum."},
            {"title": "8. Altijd Vergelijken", "body": "Zet vóór opdracht altijd (m² × sprongen × €85) af tegen de som van losse [W]-codes (en MIA\\Vamil bij BREEAM/GPR)."}
        ]
    }
])

MODULES.extend([
    {
        "id": 7,
        "code": "Module 7",
        "scheme": "EIA",
        "track": "Cat. A & G · Bedrijfsgebouwen",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Fatale Volgorde EP-U Maatwerkadvies (MWA) & Energielabel bij Renovatie",
        "durationSec": 435,
        "durationLabel": "7:15",
        "estManualReadMin": 60,
        "teams": ["Vastgoed", "Wonen", "Alle teams", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026, Cat. A (210000/210001) & Hoofdstuk G; ISSO 75.1 / BRL 9500-U",
        "legalBasis": "Uitvoeringsregeling EIA 2001, Codes 210000, 210001 & Hoofdstuk G; Besluit bouwwerken leefomgeving (NTA 8800)",
        "context": {
            "policyWhy": (
                "Bij pakketmeldingen in bestaande bedrijfsgebouwen (210000 en 210001) wil RVO vóór aanvang van de renovatie zeker "
                "weten dat de beoogde labelsprong op een onafhankelijke, erkende nulmeting volgens ISSO 75.1 berust. Daarom geldt "
                "een keiharde chronologische eis: het EP-U maatwerkadvies (MWA) moet zijn opgesteld voordat de eerste "
                "investeringsverplichting wordt aangegaan, terwijl Hoofdstuk G de advieskosten zelf fiscaal meebeloonbaar maakt."
            ),
            "clientSignals": [
                '"We hebben de isolatie en het glas vorige week vast besteld; volgende week komt de EP-U adviseur" → Alarm! Elke investering vóór de opsteldatum van het EP-U MWA is uitgesloten van code 210000/210001.',
                '"Is een simpel energielabel of een quickscan van de installateur voldoende voor 210000?" → Nee, RVO eist een formeel Energieprestatieadvies Utiliteit (EP-U MWA) conform BRL 9500-U / ISSO 75.1 door een gecertificeerd adviseur.',
                '"Wat als het EP-U MWA nog in concept is, maar we vandaag moeten tekenen voor de levertijd?" → Wacht op de definitieve getekende versie met formele opsteldatum of teken pas onder zuiver opschortende voorwaarde.',
                '"Kunnen we de factuur van €4.800 voor het EP-U maatwerkadvies zelf ook onder de EIA melden?" → Ja! Via Hoofdstuk G (advieskosten) mits binnen 3 maanden gekoppeld aan de uitgevoerde energie-investering en buiten het €85/m²-plafond.',
                '"Na oplevering blijkt het pand toch op label B uit te komen in plaats van de begrote label A+" → Bereken direct het lagere plafond (€85 × m² × werkelijke sprongen) voor de definitieve Vpb-aangifte.',
                '"Ons kantoor heeft nog label F en moet wettelijk naar label C: mogen die verplichte stappen wel in 210000?" → Ja! Code 210000 kijkt naar de gerealiseerde labelsprong op basis van het MWA, ook als u daarmee gelijk aan label C voldoet.'
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Correcte EP-U MWA volgorde + Hoofdstuk G advieskosten",
                    "title": "Gefaseerde kantoorrenovatie 1.800 m² met MWA vóór eerste bouworder",
                    "sector": "Zakelijk Vastgoed (BV, 25,8% Vpb)",
                    "investment": "EP-U MWA (€5.500, gereed 02-02-2026) → pakketorder €420.000 getekend 18-02-2026 (label E → A = 4 sprongen)",
                    "calculation": "Plafond 210000: 1.800 m² × 4 × €85 = €612.000 (alles past). Advieskosten Hoofdstuk G: €5.500 apart erbij. Totaal €425.500 × 40% × 25,8%",
                    "outcome": "€43.912 netto Vpb-voordeel; de €5.500 MWA-kosten leveren netto €568 extra op en borgen €43.344 op de renovatie."
                },
                {
                    "label": "Casus B · Fatale volgordefout en schadebeperking",
                    "title": "Bedrijfshal 2.400 m² tekent dakisolatie (€140k) op 10 mrt, EP-U MWA pas 24 mrt",
                    "sector": "Logistiek & Opslag (BV, 25,8% Vpb)",
                    "investment": "€140.000 dakisolatie (getekend 10-03-2026) + €190.000 installaties (getekend 05-04-2026), MWA opgesteld 24-03-2026",
                    "calculation": "Dakisolatie (€140k) is voor 210000 volledig verloren omdat verplichting vóór 24-03 ligt. Schadebeperking: meld dakisolatie los onder specifieke code 210403 (max €50/m² × 2.400 m² = €120k!) en overige €190k onder 210000 op basis van resterende sprong.",
                    "outcome": "Via snelle splitsing toch nog €120k (210403) + resterende sprong behouden in plaats van volledig verlies van €140.000!"
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Fatale valkuil",
                    "title": "Eerste aannemingsovereenkomst of deelorder tekenen vóór datum EP-U MWA",
                    "risk": "RVO toetst streng op data: elke verplichting die dateert van vóór de opsteldatum van het definitieve EP-U MWA wordt uitgesloten onder code 210000 en 210001.",
                    "recovery": "Als een deelorder al getekend is vóór het MWA: onderzoek binnen 3 maanden of die post alsnog onder een losse specifieke [W]-code (zoals 210403 of 211106) gemeld kan worden — en laat die dan uit het 210000-pakket."
                },
                {
                    "rank": "#2 Veelgemaakte fout",
                    "title": "Geen gecertificeerde BRL 9500-U / EP-U rapportage of ontbrekend eindlabel",
                    "risk": "Een commerciële offerte of technisch installatieplan geldt niet als EP-U maatwerkadvies; bovendien moet na realisatie een definitief geregistreerd energielabel in EP-online de sprong bewijzen.",
                    "recovery": "Controleer vóór de melding het BRL 9500-U certificaatnummer van het adviesbureau en leg een contractuele verplichting voor het eindlabel vast."
                },
                {
                    "rank": "#3 Dossier- en auditrisico",
                    "title": "Advieskosten melden zonder dat de energie-investering binnen termijn volgt",
                    "risk": "Onder Hoofdstuk G zijn energieadvies-, EP-U MWA- en CO2-reductieplankosten alleen subsidiabel als daadwerkelijk in minstens één geadviseerde energie-investering wordt geïnvesteerd en gemeld.",
                    "recovery": "Dien de advieskosten tegelijk met of gekoppeld aan de eerste uitgevoerde EIA-investering in via Mijn RVO, nooit als losse factuur zonder vervolgorder."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Direct een bouwstop op tekenen zetten bij renovatie-intake",
                    "detail": "Waarschuw de klant in het eerste gesprek dat géén enkele offerte of koopovereenkomst getekend mag worden zolang het EP-U MWA nog niet definitief is opgeleverd."
                },
                {
                    "step": "2. Controleer kwalificatie EP-U adviseur & beginlabel",
                    "detail": "Verifieer BRL 9500-U certificering, ISSO 75.1-methodiek, exacte m² gebruiksoppervlak en het geregistreerde beginlabel."
                },
                {
                    "step": "3. Archiveer opsteldatum MWA als 'Poort 0' vóór eerste order",
                    "detail": "Sla het gedateerde EP-U MWA op in het CRM en geef pas daarna schriftelijk groen licht om aannemer en installateurs te contracteren."
                },
                {
                    "step": "4. Meld advieskosten (Hoofdstuk G) mee & borg eindlabel",
                    "detail": "Meld MWA en eventuele blowerdoortest als Hoofdstuk G-advieskosten buiten het €85/m²-plafond en plan het definitieve eindlabel bij oplevering."
                }
            ],
            "nlBestPractice": (
                "Stuur bij iedere vastgoedklant die een renovatie overweegt direct op dag 1 een 'Rode Vlag Mail': 'Teken nog niets — "
                "eerst het EP-U maatwerkadvies op datum X, pas vanaf datum X+1 de offertes tekenen.' Koppel je vaste gecertificeerde "
                "EP-U-partner direct zodat dit binnen 2 tot 3 weken strak in het projectschema past."
            ),
            "stackingLinks": [
                {"label": "Pakketmelding 210000 & 210001 (€85/m²/labelsprong)", "relation": "Combineren", "targetModuleId": 6},
                {"label": "Schilisolatie, HR+++ glas & blowerdoortest (Cat. A & G)", "relation": "Vervolgstap", "targetModuleId": 9},
                {"label": "3-maanden termijn bewaken na goedkeuring MWA", "relation": "Combineren", "targetModuleId": 2}
            ]
        },
        "scenes": [
            {
                "title": "1. Waarom de Volgorde bij Code 210000/210001 Fataal is",
                "durationSec": 70,
                "citation": "RVO Milieu- en Energielijst 2026, Codes 210000 & 210001",
                "spokenText": (
                    "Als er één volgordefout is die een complete renovatie-EIA van vijftigduizend euro in één klap wegvaagt, dan is het "
                    "te vroeg tekenen bij code tweehonderdtienduizend. RVO stelt namelijk één spijkerharde voorwaarde: het Energieprestatieadvies "
                    "Utiliteit maatwerkadvies — kortweg EP-U MWA — moet zijn opgesteld vóórdat de allereerste investeringsverplichting is "
                    "aangegaan. Zodra een datum op een getekende offerte eerder ligt dan de datum op het MWA, valt die post af."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "De Onwrikbare Chronologie van EP-U MWA (ISSO 75.1)",
                    "subheading": "Strikte volgorde bij code 210000, 210001 en Hoofdstuk G",
                    "items": [
                        {"label": "Stap 1 · Beginlabel & MWA", "value": "Dag 0 (Vóór order)", "note": "EP-U MWA opgesteld conform ISSO 75.1 door BRL 9500-U adviseur", "tone": "primary"},
                        {"label": "Stap 2 · Eerste order", "value": "Pas vanaf Dag 1+", "note": "Elke verplichting vóór MWA-datum is uitgesloten voor 210k/210001", "tone": "error"},
                        {"label": "Stap 3 · RVO-melding", "value": "Binnen 3 maanden", "note": "Na elke deelorder of totaalcontract; incl. MWA onder Hoofdstuk G", "tone": "info"},
                        {"label": "Stap 4 · Eindlabel EP-U", "value": "Na oplevering", "note": "Officieel afgemeld nieuw energielabel bewijst behaalde sprongen", "tone": "success"}
                    ],
                    "callout": "MWA-advieskosten (Hoofdstuk G) vallen buiten het €85/m²/labelsprong-plafond en leveren óók 40% EIA op!"
                }
            },
            {
                "title": "2. Waar moet het EP-U MWA & Hoofdstuk G aan voldoen?",
                "durationSec": 75,
                "citation": "Brochure EIA 2026, Hoofdstuk G; ISSO 75.1 / BRL 9500-U",
                "spokenText": (
                    "Niet ieder rapport mag zich een maatwerkadvies noemen. Het rapport moet worden opgesteld door een gecertificeerd "
                    "adviseur onder BRL vijfennegentighonderd-U volgens methodiek ISSO vijfenzeventig punt één en laat exact de oude en "
                    "nieuwe energieprestatie zien. Onder Hoofdstuk G van de Energielijst vallen overigens naast het EP-U maatwerkadvies ook "
                    "een breder energieadvies, een CO2-emissiereductieplan en de blowerdoortest — mits de geadviseerde investeringen "
                    "ook daadwerkelijk uitgevoerd en gemeld worden."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Eisen aan EP-U MWA & Advieskosten onder Hoofdstuk G",
                    "subheading": "Kwaliteit, certificering en fiscale voorwaarden",
                    "items": [
                        {"label": "Certificering", "value": "BRL 9500-U / ISSO 75.1", "note": "Installatie-offerte of interne energiecalculatie is ongeldig", "tone": "primary"},
                        {"label": "Inhoud MWA", "value": "Nulmeting + pakket", "note": "Vermeldt beginlabel, maatregelen en verwacht nieuw energielabel", "tone": "info"},
                        {"label": "Hoofdstuk G scope", "value": "MWA, CO2-plan, Test", "note": "Energieadvies, EP-U MWA, CO2-emissiereductieplan & blowerdoortest", "tone": "success"},
                        {"label": "Uitvoeringsvoorwaarde", "value": "Gekoppeld aan order", "note": "Los advies zonder uitgevoerde EIA-investering krijgt géén aftrek", "tone": "warning"}
                    ],
                    "callout": "Let op: bij het aanvragen van Hoofdstuk G-kosten geldt de koppeling aan de 3-maanden melding van de uitgevoerde investering."
                }
            },
            {
                "title": "3. Herken de Volgorde-Risico's in Bouwteams",
                "durationSec": 70,
                "citation": "Subvention Vastgoedadviespraktijk; RVO Toelichting 210000",
                "spokenText": (
                    "In echte renovatieprojecten gaat de volgorde bijna altijd mis door goedbedoelde snelheid. De directie wil voor de "
                    "bouwvak alvast het dak of het triple glas bestellen, terwijl het maatwerkadvies nog bij de energieadviseur ligt voor "
                    "een laatste controle. Herken dat signaal direct aan tafel: geef aan dat zelfs een vooruitbestelling van één "
                    "component onder een pakketmelding het hele budget voor die component blokkeert, tenzij die los op een W-code past."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Praktijksignalen in Renovatie- & Bouwteamgesprekken",
                    "subheading": "Grijp in voordat een snelle deelorder de pakketmelding ondermijnt",
                    "items": [
                        {"label": "\"MWA ligt nog in concept\"", "value": "NIET tekenen!", "note": "Conceptdatum telt niet; alleen definitief gereed/gedateerd MWA", "tone": "error"},
                        {"label": "\"Alvast dak besteld, MWA volgt\"", "value": "Splits direct af", "note": "Post vóór MWA eruit halen en evt. onder 210403 melden (<3 mnd)", "tone": "warning"},
                        {"label": "\"We doen dit voor label-C plicht\"", "value": "Past wel in 210000", "note": "Labelsprong E→C of beter onder 210000 blijft mogelijk met tijdig MWA", "tone": "success"},
                        {"label": "\"Eindlabel vergeten te registreren\"", "value": "Auditrisico!", "note": "Zonder nieuw geregistreerd energielabel ontbreekt bewijs bij RVO", "tone": "info"}
                    ],
                    "callout": "Tip: laat de EP-U adviseur het concept-MWA eerst snel definitief maken en zet eventuele latere optimalisaties in een addendum."
                }
            },
            {
                "title": "4. Rekenvoorbeeld: Tijdig MWA vs. Schadebeperking bij Fout",
                "durationSec": 75,
                "citation": "RVO Milieu- en Energielijst 2026, Codes 210000 & 210403",
                "spokenText": (
                    "Kijk naar twee praktijkgevallen. In casus A is het maatwerkadvies op twee februari tweeduizend zesentwintig definitief "
                    "opgeleverd, en tekent de klant zestien dagen later voor vierhonderdtwintigduizend euro. Alle vier labelsprongen en de "
                    "vijfenvijftighonderd euro advieskosten tellen volledig mee: goed voor bijna vierenveertigduizend euro netto voordeel. "
                    "In casus B tekende een hal te vroeg voor dakisolatie. Door snel te schakelen naar de specifieke isolatiecode "
                    "tweehonderdvierduizend-drie redden we alsnog honderdtwintigduizend euro grondslag."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekenvoorbeeld: Strakke MWA-regie vs. Snelle Noodsplitsing",
                    "subheading": "Hoe tijdige detectie tienduizenden euro's redt",
                    "items": [
                        {"label": "Casus A · MWA 02-02 → Order 18-02", "value": "€425.500 grondslag", "note": "€420k pakket (1.800 m², 4 sprongen) + €5,5k MWA Hoofdstuk G", "tone": "success"},
                        {"label": "Casus A · Netto Vpb-opbrengst", "value": "€43.912 netto", "note": "40% × €425.500 × 25,8% Vpb — volledig zonder plafondverlies", "tone": "primary"},
                        {"label": "Casus B · Order 10-03, MWA 24-03", "value": "Dak uit 210000 gezet", "note": "€140k dak vóór MWA is uitgesloten van pakketmelding 210000", "tone": "error"},
                        {"label": "Casus B · Reddingsactie 210403", "value": "€120.000 gered", "note": "Los gemeld op 210403 (€50/m² × 2.400 m²) + rest in 210000", "tone": "warning"}
                    ],
                    "callout": "Let op: bij het los melden van de dakisolatie telt die dakisolatie natuurlijk niet meer voor de MWA-labelsprong!"
                }
            },
            {
                "title": "5. Top-3 Valkuilen bij EP-U MWA & Energielabels",
                "durationSec": 70,
                "citation": "RVO Toetsingskader 210000/210001 & Hoofdstuk G",
                "spokenText": (
                    "De drie klassieke missers bij maatwerkadvies en labelsprongen zijn glashelder. Op één: één vroege deelorder tekenen "
                    "vóór de datum van het maatwerkadvies, waardoor dat onderdeel voor tweehonderdtienduizend direct afvalt. Op twee: een "
                    "onbevoegd rapport indienen dat niet onder BRL vijfennegentighonderd-U is geregistreerd of het eindlabel na oplevering "
                    "vergeten. En op drie: Hoofdstuk G-advieskosten los proberen te melden terwijl het renovatieplan in de la blijft."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Valkuilen rond EP-U Maatwerkadvies & Eindlabel",
                    "subheading": "Waarom RVO bij controle direct naar opstel- en registratiedata kijkt",
                    "items": [
                        {"label": "#1 Order vóór MWA-datum", "value": "Uitgesloten van 210k", "note": "Alleen opdrachten ná opsteldatum van het definitieve MWA tellen", "tone": "error"},
                        {"label": "#2 Geen BRL 9500-U / eindlabel", "value": "Bewijs onvoldoende", "note": "Zonder erkend MWA en geregistreerd nieuw label volgt correctie", "tone": "warning"},
                        {"label": "#3 Advies zonder uitvoering", "value": "Hoofdstuk G vervalt", "note": "Advieskosten zijn alleen subsidiabel als geadviseerde investering volgt", "tone": "warning"}
                    ],
                    "callout": "Bewaar het oorspronkelijke, ondertekende MWA met ongewijzigde datum altijd als bewijsstuk naast latere revisies."
                }
            },
            {
                "title": "6. Bouwteam-Protocol & Volgordeborging",
                "durationSec": 75,
                "citation": "Subvention Vastgoedproces EP-U MWA",
                "spokenText": (
                    "Breng daarom altijd rust en volgorde in het renovatietraject met vier stappen. Zet direct bij intake een voorlopige "
                    "tekenstop op orders, check of het adviesbureau gecertificeerd is onder BRL vijfennegentighonderd-U, wacht met het "
                    "verstrekken van de eerste bouw- of installatieopdracht totdat het definitieve MWA op datum ligt, en meld vervolgens "
                    "zowel de renovatie als het maatwerkadvies op tijd. In de volgende module pakken we de gebouwgebonden warmtepompen."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Protocol voor Foutloze EP-U Volgorde",
                    "subheading": "Van intake-tekenstop naar rechtsgeldig eindlabel",
                    "items": [
                        {"label": "Stap 1 · Tekenstop afkondigen", "value": "Dag 1 in intake", "note": "Klant ondertekent niets vóór definitieve datum EP-U MWA", "tone": "error"},
                        {"label": "Stap 2 · EP-U & Beginlabel", "value": "BRL 9500-U check", "note": "Zorg voor erkend bureau en vastgelegde ISSO 75.1 uitgangssituatie", "tone": "primary"},
                        {"label": "Stap 3 · Groen licht voor orders", "value": "MWA-datum < Orderdatum", "note": "Pas na oplevering MWA offertes tekenen en 3-mnd klok starten", "tone": "success"},
                        {"label": "Stap 4 · Hoofdstuk G + Eindlabel", "value": "Buiten €85-plafond", "note": "Vervolg: Module 6 (210000), Module 8 (Warmtepompen) & Module 9 (Schil)", "tone": "info"}
                    ],
                    "callout": "Wordt het definitieve energielabel bij oplevering lager dan gepland? Pas de EIA-claim bij de Vpb-aangifte direct aan!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Een vastgoedeigenaar tekent op 1 maart 2026 de koopovereenkomst voor nieuwe HR+++ beglazing (€90.000). Op 18 maart 2026 levert een gecertificeerd adviseur het EP-U maatwerkadvies op, en op 2 april wordt de rest van het pakket (€210.000) besteld. Wat mag onder pakketcode 210000 worden gemeld?",
                "options": [
                    "De hele €300.000, omdat alle opdrachten binnen 3 maanden na het MWA liggen.",
                    "Alleen de €210.000 die op 2 april (ná de opsteldatum van het EP-U MWA) is besteld; de €90.000 van 1 maart is uitgesloten onder code 210000.",
                    "Alleen €90.000, omdat die eerst was besteld.",
                    "Niets, want één eerdere bestelling maakt het hele gebouw ongeschikt voor code 210000."
                ],
                "correct": 1,
                "explanation": "Investeringsverplichtingen aangegaan vóór de opsteldatum van het EP-U MWA zijn uitgesloten van code 210000/210001. De vervolgopdrachten ná 18 maart tellen wél mee; de beglazing van 1 maart zou eventueel nog apart onder code 210402 (<3 mnd) kunnen worden bekeken.",
                "citation": "RVO Milieu- en Energielijst 2026, toelichting code 210000 & 210001"
            },
            {
                "question": "Een kantoorgebouw van 1.000 m² gaat onder code 210000 met 2 labelsprongen omhoog (max €170.000). De renovatie kost precies €170.000 en het vooraf opgestelde EP-U maatwerkadvies kost €4.000. Hoe worden die €4.000 advieskosten behandeld?",
                "options": [
                    "Die vallen buiten de EIA omdat het €85/m²-plafond al volledig benut is.",
                    "Die mogen onder Hoofdstuk G als advieskosten bovenop het maximum worden gemeld, dus totaal €174.000 grondslag.",
                    "Die verlagen de €170.000 naar €166.000.",
                    "Advieskosten geven alleen recht op MIA\\Vamil, nooit op EIA."
                ],
                "correct": 1,
                "explanation": "De kosten van een EP-U maatwerkadvies (en een blowerdoortest) uit Hoofdstuk G worden gemeld als advieskosten en worden expliciet niet meegerekend in het gemaximeerde €85/m²-investeringsbedrag.",
                "citation": "Brochure EIA 2026, Hoofdstuk G & toelichting code 210000"
            },
            {
                "question": "Een aannemer maakt in Excel zelf een warmteverliesberekening en energieraming vóór de renovatie van een bedrijfspand. Is dat voldoende als basis voor code 210000?",
                "options": [
                    "Ja, zolang de aannemer de berekening ondertekent.",
                    "Nee, code 210000 vereist een formeel EP-U maatwerkadvies opgesteld volgens ISSO 75.1 door een daartoe gecertificeerd (BRL 9500-U) adviseur.",
                    "Ja, mits het gebouw kleiner is dan 2.500 m².",
                    "Alleen als een accountant de besparing mee-ondertekent."
                ],
                "correct": 1,
                "explanation": "Code 210000/210001 schrijft een formeel energieprestatieadvies utiliteit (EP-U MWA) conform ISSO 75.1 voor, opgesteld door een gecertificeerde EP-U-adviseur (BRL 9500-U).",
                "citation": "Brochure EIA 2026, code 210000 & Hoofdstuk G"
            },
            {
                "question": "Een ondernemer laat een uitgebreid EP-U maatwerkadvies en een CO2-emissiereductieplan maken (€7.500), maar besluit door stijgende rente om voorlopig géén enkele fysieke energie-investering te bestellen. Mag hij de €7.500 wél onder Hoofdstuk G voor EIA melden?",
                "options": [
                    "Ja, Hoofdstuk G staat altijd los van fysieke investeringen.",
                    "Nee, advieskosten onder Hoofdstuk G komen pas voor EIA in aanmerking indien er ook daadwerkelijk in minstens één geadviseerde energie-investering wordt geïnvesteerd en gemeld.",
                    "Ja, maar tegen 20% in plaats van 40% aftrek.",
                    "Alleen als de gemeente het rapport goedkeurt."
                ],
                "correct": 1,
                "explanation": "Onder Hoofdstuk G zijn energieadvieskosten gekoppeld aan de uitvoering: alleen als er daadwerkelijk wordt geïnvesteerd in een bijbehorende energie-investering komen de advieskosten via EIA in aanmerking.",
                "citation": "Brochure EIA 2026, Hoofdstuk G (Voorwaarden advieskosten)"
            },
            {
                "question": "Bij oplevering van een renovatieproject (begroot van label E naar label A = 4 sprongen op 2.000 m²) blijkt uit het officiële definitieve energielabel dat de feitelijke eindscore op label B is blijven steken (3 sprongen). Wat betekent dit voor de EIA?",
                "options": [
                    "Niets, de vooraf begrote labelsprong in het MWA blijft bindend.",
                    "Het maximumbedrag onder code 210000 zakt van 4 naar 3 gerealiseerde labelsprongen (van €680.000 naar €510.000), wat in de belastingaangifte verwerkt moet worden.",
                    "De hele EIA-verklaring wordt automatisch teruggevorderd naar €0.",
                    "De klant mag het ontbrekende label alsnog met een losse schatting verhogen."
                ],
                "correct": 1,
                "explanation": "Het plafond van €85/m² geldt per gerealiseerde labelsprong, aangetoond door het nieuwe energielabel na uitvoering. Bij 3 in plaats van 4 sprongen geldt het lagere maximum (2.000 × 3 × €85 = €510.000).",
                "citation": "RVO Milieu- en Energielijst 2026, code 210000"
            },
            {
                "question": "Een oud kantoor van 1.500 m² heeft energielabel E en moet voldoen aan de wettelijke label C-verplichting. De eigenaar laat een EP-U MWA opstellen en renoveert het pand vervolgens naar label A. Is code 210000 toegestaan nu label C wettelijk verplicht is?",
                "options": [
                    "Nee, een gebouw met een wettelijke label C-plicht is uitgesloten van code 210000.",
                    "Ja, mits het EP-U MWA vóór de eerste investeringsverplichting is opgesteld en aan de voorwaarden van 210000 is voldaan, komen de gemaakte labelsprongen in aanmerking.",
                    "Alleen voor het stuk van label C naar label A, nooit voor label E naar C.",
                    "Alleen via generieke code 310000."
                ],
                "correct": 1,
                "explanation": "In tegenstelling tot regelingen zoals VEKI (die EML-maatregelen uitsluiten) komt onder EIA pakketcode 210000 de volledige behaalde labelsprong (bijv. E→A) in aanmerking mits tijdig onderbouwd door het EP-U MWA.",
                "citation": "RVO Milieu- en Energielijst 2026, code 210000"
            }
        ],
        "onePager": [
            {"title": "1. IJzeren Chronologie", "body": "Eerst het definitieve EP-U maatwerkadvies (MWA), daarna pas de allereerste offerte/koopovereenkomst tekenen."},
            {"title": "2. Gevolg van Te Vroeg Tekenen", "body": "Elke verplichting gedateerd vóór de opsteldatum van het EP-U MWA is definitief uitgesloten van code 210000/210001."},
            {"title": "3. Kwaliteitseis MWA", "body": "Moet zijn opgesteld volgens ISSO 75.1 door een BRL 9500-U gecertificeerd adviseur — geen losse installateursofferte."},
            {"title": "4. Hoofdstuk G Advieskosten", "body": "EP-U MWA, energieadvies, CO2-emissiereductieplan en blowerdoortest kunnen onder Hoofdstuk G worden gemeld."},
            {"title": "5. Buiten €85/m²-Plafond", "body": "Advieskosten en blowerdoortest (Hoofdstuk G) worden níet meegeteld in het €85/m²/labelsprong-plafond van 210000."},
            {"title": "6. Uitvoeringseisen G", "body": "Hoofdstuk G-kosten worden alleen vergoed als minstens één geadviseerde energie-investering ook daadwerkelijk wordt gemeld."},
            {"title": "7. Eindlabel als Bewijs", "body": "Na oplevering is een geregistreerd nieuw energielabel verplicht; bij minder gerealiseerde sprongen daalt het plafond."},
            {"title": "8. Nooduitgang bij Fout", "body": "Is één post al vóór MWA besteld? Check binnen 3 mnd of die onder een losse [W]-code (zoals 210403) gered kan worden."}
        ]
    },
    {
        "id": 8,
        "code": "Module 8",
        "scheme": "EIA",
        "track": "Cat. A & G · Bedrijfsgebouwen",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Warmtepompen in Gebouwen (Cat. A): Lucht-water, Water-water, Bodem & WKO",
        "durationSec": 470,
        "durationLabel": "7:50",
        "estManualReadMin": 70,
        "teams": ["Vastgoed", "Wonen", "Industrie", "Agrarisch"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026, Codes 211102, 211103, 211106, 211107, 211108, 251201, 251202 & 270204",
        "legalBasis": "Uitvoeringsregeling EIA 2001 (Energielijst 2026), Categorie A & D; NEN-EN 14825 (SCOP)",
        "context": {
            "policyWhy": (
                "Het gasloos maken van bedrijfsgebouwen is een speerpunt in het Klimaatakkoord, maar door aangescherpte Europese "
                "F-gassenregels en stijgende milieueisen stuurt RVO sinds 2026 nadrukkelijk op natuurlijke, halogeenvrije koudemiddelen "
                "(zoals propaan R290, CO2 R744 of ammoniak R717) en hoge seizoensrendementen (SCOP). Tegelijk zijn er in 2026 nieuwe "
                "maximumbedragen per kW ingevoerd voor álle warmtepompen, terwijl fosiele cv-ketels als hoofdverwarming volledig geschrapt zijn."
            ),
            "clientSignals": [
                '"We plaatsen een nieuwe lucht-waterwarmtepomp met R32 of R410A op ons kantoorpand" → Alarm in 2026! Code 211107 eist in 2026 uitsluitend halogeenvrij koudemiddel (zoals R290); R32 is uitgesloten!',
                '"We bouwen een splinternieuw bedrijfspand met een water-waterwarmtepomp op een gesloten bodembron" → Goed nieuws 2026: halogeenvrije watergerelateerde warmtepompen (211106) zijn uitgebreid naar nieuwbouw!',
                '"Hoe melden we een WKO-systeem inclusief een grote water-waterwarmtepomp?" → Altijd splitsen in twee codes: de bron/WKO onder 251201 (of 251202 grondwarmtewisselaar) en de warmtepomp apart onder 211103 of 211106.',
                '"Onze lucht-waterwarmtepomp kost €180.000 bij 60 kW thermisch vermogen" → Let op het nieuwe 2026-plafond onder 211107 van max €2.000/kW (= €120.000 grondslag, €60k wordt gekapt!).',
                '"De nieuwe warmtepomp is een grote hybride installatie samen met een nieuwe gas-cv-ketel als hoofdverwarming" → Let op: in 2026 is de cv-ketel als hoofdverwarming van de Energielijst geschrapt en niet subsidiabel.',
                '"We plaatsen 8 kleine split-warmtepompen in losse huurwoningen op eigen erf" → Individuele woningverwarming is uitgesloten; alleen bedrijfsgebouwen of collectieve systemen voor meerdere woningen tellen!'
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Lucht/waterwarmtepomp (211107) met €2.000/kW-plafond vs. ISDE",
                    "title": "80 kW halogeenvrije lucht/waterwarmtepomp (R290, SCOP 4,3) bij bestaand kantoor",
                    "sector": "Zakelijke dienstverlening (BV, 25,8% Vpb)",
                    "investment": "€190.000 totaal (warmtepomp + buffervat + installatie op dak)",
                    "calculation": "Code 211107 vereist SCOP ≥ 4,0 en halogeenvrij (R290 voldoet), maar max = 80 kW × €2.000/kW = €160.000 (van €190k wordt €30k afgetopt). 40% × €160.000 × 25,8% Vpb",
                    "outcome": "€16.512 netto Vpb-voordeel via EIA (of check vóór bestelling nog even of ISDE Zakelijk op het exacte kW-meldcodebedrag lager of hoger uitvalt!)."
                },
                {
                    "label": "Casus B · WKO-bron (251201) + Watergerelateerde halogeenvrije warmtepomp (211106)",
                    "title": "Nieuwbouw bedrijfsverzamelgebouw met open WKO-doublet en 150 kW halogeenvrije WP",
                    "sector": "Bedrijfsvastgoed / Nieuwbouw (BV, 25,8% Vpb)",
                    "investment": "€290.000 WKO-bronsysteem + €310.000 water/water warmtepomp (SCOP 5,1, halogeenvrij)",
                    "calculation": "Splitsing verplicht: WKO-bron €290.000 onder 251201 + warmtepomp €310.000 onder 211106 (max €3.000/kW × 150 kW = €450.000 → €310k past volledig!). Totaal €600.000 × 40% × 25,8%",
                    "outcome": "€61.920 netto Vpb-voordeel; dankzij de 2026-verruiming geldt 211106 met halogeenvrij koudemiddel nu ook bij nieuwbouw."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Fatale valkuil",
                    "title": "HFK-koudemiddel (R32, R410A, R134a) bij lucht/waterwarmtepomp of warmtepompboiler",
                    "risk": "Per 1 januari 2026 komen lucht/waterwarmtepompen (211107) en warmtepompboilers (211102) uitsluitend nog in aanmerking met een halogeenvrij koudemiddel (zoals R290, R744, R717 of R600a). HFK-toestellen worden afgewezen.",
                    "recovery": "Na opdrachtbevestiging van een R32-unit is EIA op 211107 onmogelijk (en uitwijken naar 310000 is verboden!). Alleen vóór bestelling een halogeenvrij alternatief kiezen — of vóór bestelling checken of ISDE Zakelijk het R32-toestel nog wél steunt."
                },
                {
                    "rank": "#2 Veelgemaakte fout",
                    "title": "WKO-systeem of warmtebuffer (>150 m³) foutief op één code of met woningen melden",
                    "risk": "Een WKO-installatie en de bijbehorende warmtepomp moeten apart gemeld worden (251201 + 211103/211106). Een warmtepomp voor één individuele woning is uitgesloten, en warmtebuffers >150 m³ vallen af tenzij expliciet in code genoemd.",
                    "recovery": "Splits de WKO-bronfactuur en warmtepompfactuur zuiver vóór indiening en controleer de verplichte collectieve bestemming bij woongebouwen (≥2 woningen / centraal systeem)."
                },
                {
                    "rank": "#3 Dossier- en auditrisico",
                    "title": "Ontbrekende SCOP-testnorm (NEN-EN 14825) of verkeerd kW-vermogen bij plafond",
                    "risk": "RVO toetst SCOP bij gestandaardiseerde condities (NEN-EN 14825, meestal 35°C of 55°C laag/midden temperatuur). Leveranciersbrochures geven soms een geoptimaliseerde punt-COP in plaats van de vereiste seizoens-SCOP.",
                    "recovery": "Vraag altijd het gecertificeerde NEN-EN 14825 / Eurovent-testrapport én het nominale verwarmingsvermogen in kW op vóór de bestelling."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Toets halogeenvrij koudemiddel & SCOP-norm (2026)",
                    "detail": "Check het koudemiddeltype (R290/R744/R717 = halogeenvrij) en verifieer de officiële SCOP conform NEN-EN 14825 (≥4,0 voor 211107/211108; ≥4,5 voor 211106; ≥5,2/6,2 voor 211103)."
                },
                {
                    "step": "2. Bereken het 2026 €/kW-maximum & splits WKO",
                    "detail": "Toets het maximum (€1.400 / €2.000 / €2.250 / €3.000 per kW) en splits bij WKO/grondwarmtewisselaar de bron (251201/251202) van de warmtepomp."
                },
                {
                    "step": "3. Vergelijk EIA vóór tekenen met ISDE Zakelijk",
                    "detail": "Als de opdracht nog niet getekend is: zet 40% EIA (~10,3% netto Vpb) af tegen het cash ISDE-meldcodebedrag per kW."
                },
                {
                    "step": "4. Check afgiftesysteem, nieuwbouwstatus & collectief wonen",
                    "detail": "Controleer of de warmtepomp nieuw (211106/270204) of bestaand (211107) betreft en leg datasheets en kW-opgave vast in het dossier."
                }
            ],
            "nlBestPractice": (
                "Maak met elke installatieklant vóór opdrachtbevestiging één technische 'Warmtepomp-2026 Pre-Check': vink in één "
                "minuut (1) koudemiddel = halogeenvrij, (2) SCOP volgens NEN-EN 14825, (3) kW-plafond (€/kW) en (4) vergelijking "
                "met ISDE Zakelijk af — daarmee voorkom je de #1 afwijzing op R32-units in 2026."
            ),
            "stackingLinks": [
                {"label": "ISDE Zakelijk 2026 vs. EIA bij warmtepompen (vóór tekenen)", "relation": "Alternatief", "targetModuleId": 117},
                {"label": "Industriële warmtepompen (Cat. B, code 221103) & proceswarmte", "relation": "Alternatief", "targetModuleId": 14},
                {"label": "Pakketmelding 210000: wanneer past een R32-unit wél?", "relation": "Alternatief", "targetModuleId": 6}
            ]
        },
        "scenes": [
            {
                "title": "1. Grote 2026-Aanscherping voor Gebouwwarmtepompen",
                "durationSec": 80,
                "citation": "RVO Wijzigingen Energielijst 2026; Codes 211102–211108",
                "spokenText": (
                    "Wie in tweeduizend zesentwintig denkt dat elke warmtepomp automatisch EIA krijgt, komt bedrogen uit. Per één "
                    "januari tweeduizend zesentwintig gelden drie grote veranderingen. Ten eerste krijgen lucht-waterwarmtepompen en "
                    "warmtepompboilers alleen nog EIA als ze een halogeenvrij koudemiddel gebruiken, zoals propaan R-tweehonderdnegentig "
                    "of CO2. Populaire HFK-units met R-tweeëndertig vallen dus af. Ten tweede heeft nu elk type warmtepomp een eigen "
                    "maximum investeringsbedrag per kilowatt, en ten derde zijn gasketels als hoofdverwarming helemaal geschrapt."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Warmtepompcodes Categorie A op de Energielijst 2026",
                    "subheading": "Minimum SCOP-eisen en nieuwe kW-plafonds per type",
                    "items": [
                        {"label": "211107 · Lucht/water", "value": "SCOP ≥ 4,0 · €2.000/kW", "note": "Verplicht halogeenvrij koudemiddel (bestaande bouw / collectief)", "tone": "warning"},
                        {"label": "211106 · Watergerelateerd", "value": "SCOP ≥ 4,5 · €3.000/kW", "note": "Halogeenvrij — in 2026 ook uitgebreid naar nieuwbouw!", "tone": "success"},
                        {"label": "211103 · Bodem (gesl./open)", "value": "SCOP ≥ 5,2 / 6,2 · €2.250/kW", "note": "Watergerelateerde WP met gesloten (≥5,2) of open bodembron (≥6,2)", "tone": "primary"},
                        {"label": "211108 · Lucht/lucht >12 kW", "value": "SCOP ≥ 4,0 · €1.400/kW", "note": "Plus 211102 Warmtepompboiler halogeenvrij (COP ≥ 3,0)", "tone": "info"}
                    ],
                    "callout": "Nieuw 2026: alle warmtepompen hebben nu een €/kW-plafond; een warmtepomp in een individuele woning blijft uitgesloten!"
                }
            },
            {
                "title": "2. Bodem, Grondwarmtewisselaar & WKO-splitsing (251201/251202)",
                "durationSec": 80,
                "citation": "RVO.nl/milieu-en-energielijst-2026/251201 & 251202; 270204",
                "spokenText": (
                    "Bij bodemenergiesystemen maken adviseurs vaak een fout in de melding. De ondergrondse WKO-bron valt onder code "
                    "twee-vijf-één-twee-nul-één en een gesloten grondwarmtewisselaar onder twee-vijf-één-twee-nul-twee. Maar de "
                    "bovengrondse warmtepomp zelf móét je apart melden onder code tweehonderdelf-duizend-drie of halogeenvrij onder "
                    "tweehonderdelf-duizend-zes. En nieuw voor tweeduizend zesentwintig is dat collectieve energiesystemen voor nieuwe "
                    "bedrijfsgebouwen en woningen onder code twee-zeven-nul-twee-nul-vier met halogeenvrije warmtepompen óók mogelijk zijn."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "WKO, Grondwarmtewisselaar & Collectieve Systemen (2026)",
                    "subheading": "Verplichte codesplitsing tussen ondergrond en opwekker",
                    "items": [
                        {"label": "251201 · WKO-bron", "value": "Open grondwaterbron", "note": "Bronputten + grondwaterpomp; warmtepomp apart onder 211103/211106", "tone": "primary"},
                        {"label": "251202 · Grondwisselaar", "value": "Gesloten bodemlus", "note": "Bodemwarmtewisselaar; indien voor 1 woning uitgesloten (collectief wel)", "tone": "info"},
                        {"label": "270204 · Collectief systeem", "value": "Ook nieuwbouw 2026", "note": "Verwarmen/koelen nieuwe gebouwen & woningen met halogeenvrije WP", "tone": "success"},
                        {"label": "Buffervat > 150 m³", "value": "Algemene uitsluiting", "note": "Grote opslagvaten >150 m³ uitgesloten tenzij in specifieke code genoemd", "tone": "neutral"}
                    ],
                    "callout": "Gebruik je een WKO primair om industriële afvalwarmte op te slaan? Check dan code 260405 (opslag overtollige warmte)!"
                }
            },
            {
                "title": "3. Beslissignalen: R32-valkuil, Nieuwbouw & ISDE-afweging",
                "durationSec": 75,
                "citation": "Brochure EIA 2026; RVO ISDE Zakelijk 2026",
                "spokenText": (
                    "Let in gesprekken met installateurs en vastgoedklanten op deze cruciale signalen. Staat op de offerte koudemiddel "
                    "R-tweeëndertig of R-vierhonderdtien-A voor een lucht-waterwarmtepomp? Dan is tweehonderdelf-duizend-zeven in "
                    "tweeduizend zesentwintig direct geblokkeerd. Soms kun je vóór bestelling nog uitwijken naar een R-tweehonderdnegentig "
                    "propaanmachine, óf vóór ondertekening checken of zakelijke ISDE dat toestel wel vergoedt, óf hem opnemen in een "
                    "tijdig onderbouwd maatwerkpakket tweehonderdtienduizend."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "4 Kritieke Warmtepompsignalen vóór de Klant Tekent",
                    "subheading": "Voorkom afwijzing op koudemiddel, nieuwbouw of woninggebruik",
                    "items": [
                        {"label": "Koudemiddel R32 / R410A", "value": "Verboden op 211107/02", "note": "Wissel naar propaan (R290) vóór order of check ISDE/pakket 210000", "tone": "error"},
                        {"label": "Nieuwbouw utiliteit", "value": "211106 / 270204 checken", "note": "211107 is voor bestaande bouw; halogeenvrije water-WP wél nieuwbouw", "tone": "info"},
                        {"label": "Vrijstaande bedrijfswoning", "value": "Uitgesloten!", "note": "Individuele woning telt niet; pas bij collectief meerdere gebouwen/woningen", "tone": "warning"},
                        {"label": "Nog niet getekend?", "value": "Altijd EIA vs. ISDE", "note": "ISDE geeft soms meer cash per kWth, vooral bij lage winst of R32-unit", "tone": "success"}
                    ],
                    "callout": "Een lucht/lucht-warmtepomp (>12 kW, 211108) komt níet in aanmerking voor ISDE — daar is EIA de enige landelijke route!"
                }
            },
            {
                "title": "4. Rekenvoorbeeld: €190k Lucht/Water (211107) & €600k WKO (251201+211106)",
                "durationSec": 80,
                "citation": "RVO Milieu- en Energielijst 2026, Codes 211107, 211106 & 251201",
                "spokenText": (
                    "Reken twee typische vastgoedcasussen na. In casus A koopt een kantoor een propaan lucht-waterwarmtepomp van tachtig "
                    "kilowatt voor honderdnegentigduizend euro. Door het plafond van tweeduizend euro per kilowatt onder code "
                    "tweehonderdelf-duizend-zeven telt maximaal honderdzestigduizend euro mee: goed voor zestien­duizend vijfhonderdtwaalf "
                    "euro netto Vpb. In casus B, een nieuwbouwpand met WKO en waterwarmtepomp van honderdvijftig kilowatt, splitsen we "
                    "de bron en de warmtepomp en benutten de volle zeshonderdduizend euro voor ruim eenenzestigduizend euro netto."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekenvoorbeeld: €/kW-Plafond (211107) & WKO-Splitsing (211106)",
                    "subheading": "Waarom vermogensopgave (kW) en koudemiddel het netto voordeel bepalen",
                    "items": [
                        {"label": "Casus A · 80 kW R290 (211107)", "value": "Max €160.000 grondslag", "note": "Investering €190k afgetopt op 80 × €2.000/kW → €16.512 Vpb", "tone": "warning"},
                        {"label": "Casus B · WKO-bron (251201)", "value": "€290.000 volledig", "note": "Aparte bronmelding zonder kW-cap op putten en grondwaterpomp", "tone": "info"},
                        {"label": "Casus B · 150 kW WP (211106)", "value": "€310.000 (cap €450k)", "note": "150 kW × €3.000/kW = €450k plafond → volledige €310k past", "tone": "success"},
                        {"label": "Casus B · Totaal netto Vpb", "value": "€61.920 netto", "note": "€600.000 × 40% EIA × 25,8% Vpb-tarief", "tone": "primary"}
                    ],
                    "callout": "Controleer altijd of het nominale thermische kW-vermogen op de factuur overeenkomt met het Eurovent/NEN-EN 14825 datasheet!"
                }
            },
            {
                "title": "5. Top-3 Valkuilen bij Gebouwwarmtepompen in 2026",
                "durationSec": 80,
                "citation": "RVO Wijzigingen Energielijst 2026; Codes 211102–211108",
                "spokenText": (
                    "Drie valkuilen zien we continu bij warmtepompen in gebouwen. Op één: een offerte met HFK-koudemiddel zoals R-tweeëndertig "
                    "tekenen en er na levering achter komen dat code tweehonderdelf-duizend-zeven in tweeduizend zesentwintig halogeenvrij "
                    "eist. Op twee: een WKO-bron en een warmtepomp onder één verkeerde code proppen of een losse bedrijfswoning meenemen. "
                    "En op drie: een brochure-COP bij zeven graden aanzien voor de verplichte seizoens-SCOP volgens NEN-EN 14825."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Valkuilen bij Warmtepompen in Bedrijfsgebouwen",
                    "subheading": "Waarom 2026 extra technische discipline vóór bestelling vereist",
                    "items": [
                        {"label": "#1 HFK-koudemiddel (R32)", "value": "Directe afwijzing", "note": "211107 & 211102 eisen sinds 2026 halogeenvrij; geen 310k-ontwijking", "tone": "error"},
                        {"label": "#2 WKO niet gesplitst / woning", "value": "Foute code / uitsluiting", "note": "WKO = 251201, WP apart = 211103/211106; nooit individuele woning", "tone": "warning"},
                        {"label": "#3 Punt-COP i.p.v. SCOP", "value": "Norm-eis gemist", "note": "SCOP verplicht aantonen volgens NEN-EN 14825 (geen +7°C piek-COP)", "tone": "warning"}
                    ],
                    "callout": "Let op bij hybride installaties: kosten voor een nieuwe aardgasketel als hoofdverwarming tellen in 2026 niet meer mee!"
                }
            },
            {
                "title": "6. Warmtepomp-Adviesworkflow & Verwijzingen",
                "durationSec": 75,
                "citation": "Subvention Technisch Adviesprotocol Cat. A",
                "spokenText": (
                    "Pas daarom bij iedere warmtepomp-aanvraag deze vier checks toe voordat de klant tekent. Toets eerst koudemiddel en "
                    "NEN-EN 14825-SCOP op het officiële datasheet. Bereken daarna het nieuwe kW-plafond en splits bij bodemenergie de "
                    "bron van de warmtepomp. Zet ten derde EIA altijd vóór de handtekening naast ISDE Zakelijk. En check bij "
                    "industriële proceswarmte altijd even de aparte procescode in Categorie B. Nu door naar schilisolatie en blowerdoortest!"
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Warmtepompcheck (Cat. A, 2026)",
                    "subheading": "Van datasheet-controle tot optimale EIA- of ISDE-route",
                    "items": [
                        {"label": "Stap 1 · Koudemiddel & SCOP", "value": "Halogeenvrij + SCOP", "note": "Check R290/R744/R717 en exacte NEN-EN 14825 waarde (4,0 / 4,5 / 5,2+)", "tone": "primary"},
                        {"label": "Stap 2 · Plafond & Splitsing", "value": "€/kW + WKO los", "note": "Toets €1.400–€3.000/kW en splits 251201/251202 van 211103/211106", "tone": "info"},
                        {"label": "Stap 3 · EIA vs. ISDE (117)", "value": "Vóór ondertekening", "note": "Vergelijk netto EIA met ISDE-meldcode (lucht/lucht >12 kW alleen EIA)", "tone": "success"},
                        {"label": "Stap 4 · Gebouw vs. Proces", "value": "Cat. A of Cat. B", "note": "Vervolg: Module 9 (Schil/Blowerdoor), Module 14 (221103) & Module 117 (ISDE)", "tone": "neutral"}
                    ],
                    "callout": "Zit er een collectieve warmtelevering naar nieuwe woningen of bedrijven? Check dan nieuw 2026-artikel 270204!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Een groothandel wil in juli 2026 een nieuwe lucht/waterwarmtepomp (50 kW, SCOP 4,4) bestellen met het koudemiddel R32 om het bestaande magazijn te verwarmen. Komt deze warmtepomp onder code 211107 in aanmerking voor EIA 2026?",
                "options": [
                    "Ja, want SCOP 4,4 ligt ruim boven de minimum-eis van 4,0.",
                    "Nee, code 211107 vereist in 2026 een halogeenvrij koudemiddel (zoals R290/propaan); R32 is een halogeenhoudend HFK-koudemiddel.",
                    "Alleen voor 50% van de investeringskosten.",
                    "Ja, mits de ondernemer de warmtepomp meldt onder de generieke code 310000."
                ],
                "correct": 1,
                "explanation": "Sinds de Energielijst 2026 komen lucht/waterwarmtepompen (211107) en warmtepompboilers (211102) uitsluitend nog voor EIA in aanmerking bij toepassing van een halogeenvrij koudemiddel. Uitwijken naar 310000 is verboden.",
                "citation": "RVO Wijzigingen Energielijst 2026 & code 211107"
            },
            {
                "question": "Een bedrijf bouwt een nieuw distributiecentrum met een gesloten WKO/grondwarmtewisselaar (€180.000) en een halogeenvrije water-waterwarmtepomp van 100 kW (€250.000, SCOP 4,8). Hoe moet dit in 2026 worden gemeld?",
                "options": [
                    "Beide samen als één bedrag (€430.000) onder code 251201.",
                    "De grondwarmtewisselaar/WKO melden onder code 251202 (of 251201) en de halogeenvrije water-waterwarmtepomp apart onder code 211106 (past onder max 100 × €3.000/kW = €300.000).",
                    "Nieuwbouw komt nooit in aanmerking voor warmtepompen onder EIA.",
                    "Alleen melden onder 211107 tot max €200.000."
                ],
                "correct": 1,
                "explanation": "RVO schrijft voor dat bij een WKO of grondwarmtewisselaar de warmtepomp apart moet worden gemeld onder 211103 of 211106. Nieuw in 2026 is dat halogeenvrije vloeistofgerelateerde warmtepompen (211106) ook in nieuwe bedrijfsgebouwen kwalificeren.",
                "citation": "RVO Milieu- en Energielijst 2026, codes 251201, 251202 & 211106"
            },
            {
                "question": "Een installateur biedt een halogeenvrije lucht/waterwarmtepomp (211107) van 40 kW aan voor €110.000 inclusief volledige montage en aanpassingen. Wat is het maximale investeringsbedrag dat in 2026 onder code 211107 voor EIA meetelt?",
                "options": [
                    "€110.000",
                    "€80.000 (het 2026-maximum onder code 211107 bedraagt €2.000 per kW × 40 kW)",
                    "€120.000 (max €3.000 per kW)",
                    "€56.000 (max €1.400 per kW)"
                ],
                "correct": 1,
                "explanation": "Voor lucht/waterwarmtepompen onder code 211107 geldt in 2026 een maximum investeringsbedrag van €2.000 per kW thermisch vermogen (40 × €2.000 = €80.000).",
                "citation": "Energielijst 2026, code 211107"
            },
            {
                "question": "Een kantoorpand installeert een lucht/luchtwarmtepomp (VRF-systeem) van 45 kW met SCOP 4,2 voor €55.000. De klant vraagt of hij hiervoor beter ISDE Zakelijk kan kiezen in plaats van EIA.",
                "options": [
                    "Ja, ISDE Zakelijk geeft bij lucht/lucht-warmtepompen altijd het hoogste cash-voordeel.",
                    "Nee, lucht/lucht-warmtepompen (airco/VRF) zijn uitgesloten van ISDE Zakelijk; EIA code 211108 (>12 kW, SCOP ≥ 4,0, max €1.400/kW = €63.000) is hier de aangewezen route.",
                    "Beide zijn uitgesloten omdat lucht/lucht onder comfortkoeling valt.",
                    "Alleen als het vermogen onder 12 kW ligt."
                ],
                "correct": 1,
                "explanation": "ISDE kent géén subsidie voor lucht/lucht-warmtepompen. Via EIA code 211108 komen lucht/lucht-warmtepompen >12 kW met SCOP ≥ 4,0 wél in aanmerking tot max €1.400/kW.",
                "citation": "Energielijst 2026, code 211108; RVO ISDE Voorwaarden"
            },
            {
                "question": "Een directeur-grootaandeelhouder laat op zijn vrijstaande privéwoning (naast de loods van de BV) een bodemwarmtepomp plaatsen en betaalt die vanaf de BV-rekening. Komt deze warmtepomp via code 211103 voor EIA in aanmerking?",
                "options": [
                    "Ja, want de BV is Vpb-plichtig en het pand staat op hetzelfde erf.",
                    "Nee, warmtepompen en WKO-systemen voor het verwarmen van één individuele woning zijn uitgesloten (alleen collectieve systemen voor meerdere woningen of bedrijfsgebouwen tellen).",
                    "Ja, zolang de DGA huur betaalt aan de BV.",
                    "Alleen als het een halogeenvrije warmtepomp is."
                ],
                "correct": 1,
                "explanation": "De Energielijst sluit kosten voor individuele woningen expliciet uit: warmtepompen en WKO's in of voor één woning komen niet in aanmerking voor EIA (wel bijv. particulier ISDE).",
                "citation": "RVO Milieu- en Energielijst 2026, toelichting 211103, 211106 & 251201"
            },
            {
                "question": "Een bedrijf vervangt een oude gasgestookte ketel door een hybride opstelling bestaande uit een nieuwe halogeenvrije lucht/waterwarmtepomp (€45.000) én een nieuwe hr-gasketel als hoofdverwarming (€18.000). Welk deel mag in 2026 voor EIA worden gemeld?",
                "options": [
                    "De hele €63.000 als hybride warmteopwekker.",
                    "Alleen de €45.000 voor de kwalificerende warmtepomp (mits SCOP ≥ 4,0 en binnen €2.000/kW); een nieuwe fossiele cv-ketel als hoofdverwarming is in 2026 uitgesloten.",
                    "Alleen de gasketel van €18.000.",
                    "Niets, want een hybride opstelling sluit ook de warmtepomp uit."
                ],
                "correct": 1,
                "explanation": "In de Energielijst 2026 zijn met fossiele brandstoffen gestookte verwarmingsketels bestemd als hoofdverwarming volledig uitgesloten. De kwalificerende halogeenvrije warmtepomp zelf kan wél onder 211107 worden gemeld.",
                "citation": "Brochure EIA 2026, §1.3 & Wijzigingen Energielijst 2026"
            }
        ],
        "onePager": [
            {"title": "1. Eis 2026: Halogeenvrij!", "body": "Lucht/waterwarmtepompen (211107), watergerelateerde WP (211106) en warmtepompboilers (211102) eisen halogeenvrij koudemiddel (bijv. R290/R744)."},
            {"title": "2. SCOP & kW-Plafonds 2026", "body": "211103 Bodem (SCOP ≥5,2/6,2 · max €2.250/kW) · 211106 Water halogeenvrij (≥4,5 · €3.000/kW) · 211107 L/W (≥4,0 · €2.000/kW)."},
            {"title": "3. Lucht/Lucht & Boilers", "body": "211108 Lucht/lucht >12 kW (SCOP ≥4,0 · max €1.400/kW; geen ISDE mogelijk!). 211102 Warmtepompboiler halogeenvrij (COP ≥3,0)."},
            {"title": "4. WKO Altijd Splitsen", "body": "Meld een WKO (251201) of grondwarmtewisselaar (251202) altijd los van de warmtepomp zelf (211103 of 211106)."},
            {"title": "5. Nieuwbouw Verruimd", "body": "In 2026 kwalificeren halogeenvrije watergerelateerde warmtepompen (211106) en collectieve systemen (270204) nu ook voor nieuwbouw."},
            {"title": "6. Geen Woningen & Cv-ketels", "body": "Warmtepompen voor één woning en fossiele cv-ketels als hoofdverwarming zijn uitgesloten van EIA 2026."},
            {"title": "7. Testnorm NEN-EN 14825", "body": "Gebruik nooit een losse +7°C piek-COP uit een folder; eis het officiële NEN-EN 14825 SCOP-datasheet vóór bestelling."},
            {"title": "8. Vergelijk met ISDE", "body": "Voor water/lucht-waterwarmtepompen vóór tekenen altijd EIA (40% aftrek) vergelijken met zakelijke ISDE-cash."}
        ]
    },
    {
        "id": 9,
        "code": "Module 9",
        "scheme": "EIA",
        "track": "Cat. A & G · Bedrijfsgebouwen",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Schilisolatie, HR+++ Beglazing & Luchtdichtheid / Blowerdoortest (Cat. A & G)",
        "durationSec": 455,
        "durationLabel": "7:35",
        "estManualReadMin": 65,
        "teams": ["Vastgoed", "Wonen", "Industrie", "Secretariaat"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026, Codes 210400, 210402, 210403, 210404 & Hoofdstuk G",
        "legalBasis": "Uitvoeringsregeling EIA 2001 (Energielijst 2026), Cat. A & G; NEN-EN 673:2011 (Ug); EN 16575:2014",
        "context": {
            "policyWhy": (
                "Een warmtepomp in een tochtige hal met enkel glas of ongeïsoleerd dak is dweilen met de kraan open. Daarom heeft RVO "
                "voor 2026 het schilpakket in Categorie A fors vernieuwd: naast traditionele isolatie van daken en wanden (210403) zijn "
                "bestaande vloeren én biobased isolatiematerialen (210404, tot €75/m²) toegevoegd, evenals HR+++ glas met kwalificerende "
                "buitenzonwering (210400, tot €750/m²). De blowerdoortest uit Hoofdstuk G borgt bovendien de luchtdichtheid."
            ),
            "clientSignals": [
                '"We bouwen een nieuw bedrijfsgebouw met extra dikke PIR-dakisolatie van Rc 7,0" → Let op! Codes 210403 en 210404 gelden uitsluitend voor bestaande constructies; isolatie in nieuwbouw is uitgesloten!',
                '"We willen hennep- of houtvezelisolatie gebruiken op het dak van onze bestaande loods" → Top in 2026! Check nieuwe code 210404 (biobased isolatie, max €75/m², 50% hoger dan €50/m² regulier!).',
                '"We laten onze spouwmuren volblazen met parels" → Opgelet onder 210403c: spouwmuurisolatie is voor EIA expliciet uitgesloten (tenzij als onderdeel in pakketcode 210000)!',
                '"We plaatsen HR+++ glas samen met elektrische buitenscreens tegen de zomerhitte" → Gebruik nieuwe 2026-code 210400 (max €750/m² glas i.p.v. €400/m² onder 210402) als aan buitenzonwering-eisen wordt voldaan.',
                '"Onze vloer in de werkplaats wordt opgebroken en vervangen door een geïsoleerde vloer" → Nieuw in 2026! Het vervangen van een bestaande vloer door een geïsoleerde vloer kwalificeert onder 210403d (max €50/m²).',
                '"De aannemer doet een blowerdoortest om luchtlekken op te sporen; valt dat onder het m²-plafond?" → Nee! Een blowerdoortest die voldoet aan Hoofdstuk G meld je als advieskosten buiten de m²-maxima van schilcodes.'
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Biobased dakisolatie (210404) + HR+++ glas met screens (210400) + Blowerdoortest",
                    "title": "Schilverduurzaming bestaand kantoor- en showroompand (1.600 m² dak, 220 m² gevelglas)",
                    "sector": "Groothandel / Utiliteit (BV, 25,8% Vpb)",
                    "investment": "€118.000 biobased dakisolatie (ΔR 3,5 → R 5,8; MKI ≤ 0,85) + €155.000 HR+++ glas (Ug 0,6) met volledige screens + €3.200 blowerdoortest",
                    "calculation": "Dak 210404: 1.600 × €75 = €120k plafond (€118k past!). Glas+screens 210400: 220 × €750 = €165k plafond (€155k past!). Blowerdoor Hoofdstuk G: €3.200 buiten plafonds. Totaal €276.200 × 40% × 25,8%",
                    "outcome": "€28.504 netto Vpb-voordeel; overstap van regulier naar biobased leverde €38.000 extra dakgrondslag op (€3.922 netto extra)!"
                },
                {
                    "label": "Casus B · Reguliere dakisolatie met witte dakbedekking (210403b) vs. koelruimte-uitsluiting",
                    "title": "Dakrenovatie 3.000 m² bestaande hal met reflecterend wit dak en kierdichting",
                    "sector": "Productiebedrijf (niet zijnde koel-/vriesruimte, BV 25,8%)",
                    "investment": "€175.000 dakisolatie (oude R 1,5 → nieuwe R 5,2, ΔR = 3,7 m²K/W) inclusief witte reflecterende dakbedekking",
                    "calculation": "Code 210403b vereist ΔR ≥ 2,00 én totaal R ≥ 5,00 (voldaan!); plafond = 3.000 m² × €60/m² = €180.000 (> €175.000, dus alles past). 40% × €175.000 × 25,8%",
                    "outcome": "€18.060 netto Vpb-voordeel; had men zwart bitumen gebruikt (max €50/m² = €150k), dan was €25.000 grondslag afgetopt."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Fatale valkuil",
                    "title": "Spouwmuurisolatie, nieuwbouwisolatie of koel-/vriescellen melden onder 210403",
                    "risk": "Code 210403 en 210404 sluiten nieuwbouw, spouwmuurisolatie (in wanden) en koel- of vriesruimten categorisch uit. Ook raamfolie, uitvalschermen en rolluiken vallen buiten 210400.",
                    "recovery": "Na opdrachtbevestiging voor spouwmuur- of nieuwbouwisolatie is 210403 niet meer te redden (bij bestaande bouw hooguit vóór alle bestellingen als pakket in 210000 als MWA vooraf ligt)."
                },
                {
                    "rank": "#2 Veelgemaakte fout",
                    "title": "Koudebruggen meenemen of R-waarden afronden i.p.v. Σ(d/λ) op 2 decimalen",
                    "risk": "RVO eist bij 210403/210404 de som van materiaallagen R = Σ(Rm) = Σ(d/λ) berekend op 2 decimalen zonder overgangsweerstanden (Rsi/Rse) of koudebruggen — een zwak geventileerde spouw >10 mm telt als exact 0,17 m²K/W!",
                    "recovery": "Laat de aannemer vóór het bestellen de zuivere Σ(d/λ)-berekening op 2 decimalen opstellen (zonder Rsi/Rse!), zodat je zeker weet dat ΔR ≥ 2,00 en eind-R ≥ 5,00 (dak) of ≥ 3,00 (vloer) gehaald worden."
                },
                {
                    "rank": "#3 Dossier- en auditrisico",
                    "title": "Ug-waarde verwarren met Uw-waarde of losse zonwering zonder glas melden",
                    "risk": "Codes 210402 en 210400 toetsen op de Ug-waarde van het glas zelf (≤ 0,7 W/m²K conform NEN-EN 673:2011) en vereisen een gespecificeerde glaslijst in m². Losse screens plaatsen zonder nieuw HR+++ glas is onder 210400 verboden.",
                    "recovery": "Vraag vóór de glasorder de officiële glaslijst met netto glasoppervlak (m²) en de NEN-EN 673 Ug-certificering op bij de glasleverancier."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Statuscheck: Bestaand gebouw & geen koel-/vriescel",
                    "detail": "Verifieer dat de constructie (dak, wand, plafond of te vervangen vloer) onderdeel is van een bestaand bedrijfsgebouw en niet dient als koel-/vriesruimte."
                },
                {
                    "step": "2. R-waarde & Biobased-toets (Σ d/λ op 2 decimalen)",
                    "detail": "Bereken ΔR ≥ 2,00 en totaal R (≥5,00 dak / ≥3,00 vloer) zonder Rsi/Rse en check bij biobased materiaal de ≥70%-eis (EN 16575) en MKI ≤ 0,85 (ISDE-lijst)."
                },
                {
                    "step": "3. Glas & Zonwering-check (210402 vs. 210400)",
                    "detail": "Toets Ug ≤ 0,7 W/m²K (NEN-EN 673), vraag een glaslijst op en check bij 210400 op kwalificerende buitenzonwering (lamellen ≥50%, luifels of screens)."
                },
                {
                    "step": "4. Voeg blowerdoortest (Hoofdstuk G) als aparte adviespost toe",
                    "detail": "Adviseer bij grotere schilrenovaties een Hoofdstuk G-blowerdoortest: verbetert de kierdichting én valt buiten het m²-plafond."
                }
            ],
            "nlBestPractice": (
                "Vraag bij iedere offerte voor dak-, gevel- of glasrenovatie meteen twee vaste stukken op voordat de klant tekent: "
                "(1) de laagopbouw-calculatie Σ(d/λ) op 2 decimalen (zonder Rsi/Rse!) inclusief witte dakbedekking of MKI-kaart voor "
                "biobased, en (2) een gedetailleerde glaslijst met netto m² en Ug ≤ 0,7 W/m²K."
            ),
            "stackingLinks": [
                {"label": "Pakketmelding 210000 als spouwmuur/HR++ mee moet", "relation": "Alternatief", "targetModuleId": 6},
                {"label": "EP-U MWA & Hoofdstuk G advieskostenregels", "relation": "Combineren", "targetModuleId": 7},
                {"label": "Koel- en vriescellen (Cat. B) vs. reguliere gebouwschil", "relation": "Alternatief", "targetModuleId": 11}
            ]
        },
        "scenes": [
            {
                "title": "1. Schilisolatie 2026: Regulier (210403) & Nieuw Biobased (210404)",
                "durationSec": 80,
                "citation": "RVO Milieu- en Energielijst 2026, Codes 210403 & 210404",
                "spokenText": (
                    "Ook voor de gebouwschil brengt tweeduizend zesentwintig prachtige kansen, maar wel met scherpe spelregels. Onder code "
                    "tweehonderdvierduizend-drie voor bestaande bedrijfsgebouwen kun je nu naast daken en wanden ook bestaande vloeren "
                    "isoleren met een verhoging van minstens twee komma nul vierkante meter Kelvin per Watt. Helemaal nieuw is code "
                    "tweehonderdvierduizend-vier voor biobased isolatie, met een plafond van maar liefst vijfenzeventig euro per "
                    "vierkante meter in plaats van vijftig euro bij reguliere dakisolatie."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Schilisolatie 2026: Codes 210403 & 210404 (Alleen Bestaand!)",
                    "subheading": "Minimale ΔR +2,00 m²K/W en exacte m²-maxima per constructiedeel",
                    "items": [
                        {"label": "210403a/b · Daken/plafonds", "value": "€50 / €60 per m²", "note": "ΔR ≥ 2,00 en totaal R ≥ 5,00 (€60/m² met witte dakbedekking)", "tone": "primary"},
                        {"label": "210403c · Bestaande wanden", "value": "Max €70 / m²", "note": "ΔR ≥ 2,00 m²K/W; let op: spouwmuurisolatie is uitgesloten!", "tone": "warning"},
                        {"label": "210403d · Vloeren (NIEUW)", "value": "Max €50 / m²", "note": "ΔR ≥ 2,00 en totaal R ≥ 3,00 (ook vervanging bestaande vloer)", "tone": "info"},
                        {"label": "210404 · Biobased (NIEUW)", "value": "Max €75 / m²", "note": "≥70% massa biobased (EN 16575) en MKI ≤ 0,85 (ISDE-lijst OK)", "tone": "success"}
                    ],
                    "callout": "Let op: de bestaande constructie (wand/dak/plafond) moet blijven bestaan; nieuwbouwisolatie valt nooit onder 210403/210404!"
                }
            },
            {
                "title": "2. HR+++ Beglazing & Buitenzonwering (210402 & Nieuw 210400)",
                "durationSec": 75,
                "citation": "RVO Milieu- en Energielijst 2026, Codes 210402 & 210400",
                "spokenText": (
                    "Voor beglazing zijn er twee belangrijke codes. Code tweehonderdvierduizend-twee geldt voor HR-drie-plus-, triple- "
                    "of vacuümglas met een Ug-waarde van nul komma zeven of lager, gemeten volgens NEN-EN zeshonderddrieënzeventig, tot "
                    "vierhonderd euro per vierkante meter glas. Nieuw in tweeduizend zesentwintig is code tweehonderdvierduizend: combineer "
                    "je dat glas met goedgekeurde buitenzonwering — zoals screens over het hele raam of vaste lamellen — dan stijgt het "
                    "maximum naar zevenhonderdvijftig euro per vierkante meter glas."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Isolerende Beglazing (210402) & Zonwering-combi (210400)",
                    "subheading": "Alleen Ug ≤ 0,7 W/m²K · Geen raamfolie, rolluiken of uitvalschermen",
                    "items": [
                        {"label": "210402 · HR+++ / Vacuümglas", "value": "Ug ≤ 0,7 · €400/m²", "note": "Conform NEN-EN 673:2011; kozijn en kierdichting eventueel inbegrepen", "tone": "primary"},
                        {"label": "210400 · Glas + Zonwering", "value": "Ug ≤ 0,7 · €750/m²", "note": "Nieuw 2026! Verlaagt koellast; bouw zowel in bestaand als nieuw pand", "tone": "success"},
                        {"label": "Toegestane zonwering", "value": "Luifels/lamellen/screens", "note": "Lamelluifels per verdieping, lamellen ≥50% of volledig dekkende screens", "tone": "info"},
                        {"label": "Uitgesloten zonwering", "value": "Geen folie / rolluiken", "note": "Ook overstekken, balkons, uitvalschermen & knikschermen uitgesloten", "tone": "error"}
                    ],
                    "callout": "Losse screens op bestaand glas plaatsen voldoet níet aan 210400; een gespecificeerde glaslijst in m² is verplicht!"
                }
            },
            {
                "title": "3. De Blowerdoortest onder Hoofdstuk G & Spouw-rekenregels",
                "durationSec": 75,
                "citation": "Brochure EIA 2026, Hoofdstuk G & Toelichting 210403/210404",
                "spokenText": (
                    "Bij isolatie en nieuw glas gaat nog veel energie verloren via verborgen kieren en aansluitdetails. Daarom moedigt RVO "
                    "de blowerdoortest aan onder Hoofdstuk G. Voldoet de test aan de eisen van Hoofdstuk G, dan meld je de kosten als "
                    "advieskosten en tellen ze níet mee in het maximum per vierkante meter van je isolatie of glas. Let ook scherp op de "
                    "rekenwijze van R-waarden: koudebruggen en overgangsweerstanden blijven buiten beschouwing, en een luchtspouw telt als "
                    "nul komma zeventien."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Technische Dossierregels: R-waarden & Blowerdoortest (Cat. G)",
                    "subheading": "Details die tijdens RVO-beoordeling het verschil maken",
                    "items": [
                        {"label": "Blowerdoortest (Cat. G)", "value": "Buiten m²-plafonds", "note": "Aantoonbare luchtdichtheidsmeting naast 210000, 210400, 210402–04", "tone": "success"},
                        {"label": "R-berekening = Σ(d/λ)", "value": "Op 2 decimalen exact", "note": "Zonder Rsi/Rse; zwak geventileerde spouw >10 mm = 0,17 m²K/W", "tone": "primary"},
                        {"label": "Spouwmuurisolatie", "value": "Uitgesloten in 210403", "note": "Alleen mee te nemen als onderdeel binnen pakketmelding 210000", "tone": "error"},
                        {"label": "Biobased bewijs (210404)", "value": "ISDE-lijst / NMD-kaart", "note": "Product in ISDE-biobased-database voldoet automatisch aan 210404!", "tone": "info"}
                    ],
                    "callout": "De biobased R-waarde-eisen van ISDE gelden overigens níet voor EIA 210404; voor EIA blijft de 210404 R-eis leidend."
                }
            },
            {
                "title": "4. Rekenvoorbeeld: Biobased Dak + HR+++/Screens vs. Wit Dak",
                "durationSec": 75,
                "citation": "RVO Milieu- en Energielijst 2026, Codes 210404, 210400 & 210403b",
                "spokenText": (
                    "Wat levert dat op in een praktijkcasus? Een groothandel isoleert zestienhonderd vierkante meter dak met biobased "
                    "houtvezel voor honderdachttienduizend euro, plaatst tweehonderdtwintig vierkante meter HR-drie-plus glas met screens "
                    "voor honderdvijfenvijftigduizend euro en laat voor drieduizend tweehonderd euro een blowerdoortest uitvoeren. Omdat "
                    "zowel het biobased plafond van vijfenzeventig euro als het glas-met-zonwering-plafond van zevenhonderdvijftig euro "
                    "hoog genoeg ligt, profiteert de klant over de volledige tweehonderdzesenzeventigduizend tweehonderd euro."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Casusberekening: Schilcombinatie 2026 (210404 + 210400 + Cat. G)",
                    "subheading": "Hoe nieuwe 2026-codes extra grondslag vrijspelen",
                    "items": [
                        {"label": "210404 · 1.600 m² biobased", "value": "€118.000 (cap €120k)", "note": "€75/m² vs. €50/m² regulier bespaart €38k aftopping (+€3,9k Vpb)", "tone": "success"},
                        {"label": "210400 · 220 m² glas+screens", "value": "€155.000 (cap €165k)", "note": "220 × €750/m² = €165k vs. €88k onder 210402 (+€67k grondslag)", "tone": "primary"},
                        {"label": "Hoofdstuk G · Blowerdoortest", "value": "€3.200 buiten cap", "note": "Volledig meegemeld als kwalificerende luchtdichtheidsadvieskosten", "tone": "info"},
                        {"label": "Totale netto Vpb-winst", "value": "€28.504 (25,8% Vpb)", "note": "Casus B (3.000 m² wit dak 210403b à €60/m²): €18.060 netto Vpb", "tone": "neutral"}
                    ],
                    "callout": "Let op: bij witte dakbedekking met biobased isolatie (210404b) mogen witte daklaag en oude isolatie niet-biobased zijn!"
                }
            },
            {
                "title": "5. Top-3 Valkuilen bij Schilisolatie & Beglazing",
                "durationSec": 75,
                "citation": "RVO Milieu- en Energielijst 2026, Codes 210400–210404",
                "spokenText": (
                    "Pas op voor deze drie schilvalkuilen. Nummer één: nieuwbouwisolatie, spouwmuurisolatie of koelcelisolatie proberen "
                    "aan te melden onder code tweehonderdvierduizend-drie — al die drie situaties zijn expliciet uitgesloten. Nummer twee: "
                    "de R-waarde berekenen inclusief binnen- en buitenovergangsweerstanden Rsi en Rse, waardoor de zuivere materiaal-delta-R "
                    "stiekem onder de verplichte twee komma nul duikt. En nummer drie: de Ug-eis van nul komma zeven verwarren met de "
                    "kozijnwaarde Uw of enkel zonwerende folie plakken."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Valkuilen bij Schil, Glas & Luchtdichtheid",
                    "subheading": "Waar RVO tijdens technische beoordeling direct op corrigeert",
                    "items": [
                        {"label": "#1 Spouw, nieuwbouw of koelcel", "value": "Wettelijk uitgesloten", "note": "210403/04 geldt alleen voor bestaande hallen/kantoren (niet koel/vries)", "tone": "error"},
                        {"label": "#2 Rsi/Rse meerekenen", "value": "Foute Σ(d/λ)-som", "note": "Rsi/Rse tellen niet mee; spouw >10 mm telt als 0,17 m²K/W op 2 dec.", "tone": "warning"},
                        {"label": "#3 Uw i.p.v. Ug / los screen", "value": "Afgewezen op norm", "note": "Ug ≤ 0,7 W/m²K (NEN-EN 673); geen losse screens of raamfolie", "tone": "warning"}
                    ],
                    "callout": "Vergeet nooit een gespecificeerde glaslijst (m² per raamtype) te bewaren: dat is het standaard bewijsstuk bij RVO."
                }
            },
            {
                "title": "6. Schil-Checklist & Samenloop met Pakketmelding 210000",
                "durationSec": 75,
                "citation": "Subvention Bouwfysische EIA-Checklist 2026",
                "spokenText": (
                    "Werk bij elk schiltraject met vier strakke controlepunten. Check eerst of het om een bestaand gebouw gaat zonder "
                    "koel- of vriesfunctie. Controleer daarna op twee decimalen de zuivere laagopbouw R-waarde en of biobased materiaal "
                    "haalt wat code tweehonderdvierduizend-vier eist. Vraag ten derde de officiële glaslijst en Ug-waarde op. En voeg tot "
                    "slot de blowerdoortest onder Hoofdstuk G toe. In module tien kijken we naar LED-verlichting en gebouwbeheersystemen."
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Schil- & Luchtdichtheidscheck (Cat. A & G)",
                    "subheading": "Optimale keuze tussen losse schilcodes en pakket 210000",
                    "items": [
                        {"label": "Stap 1 · Gebouwstatuscheck", "value": "Bestaand (geen koelcel)", "note": "Voor spouwmuur of HR++ (Ug >0,7) eventueel 210000 route toetsen", "tone": "primary"},
                        {"label": "Stap 2 · Σ(d/λ) & Biobased", "value": "ΔR ≥ 2,00 · MKI ≤ 0,85", "note": "Check op 2 decimalen en vergelijk €50/€60 vs. €75/m² biobased", "tone": "success"},
                        {"label": "Stap 3 · Glaslijst & Zonwering", "value": "Ug ≤ 0,7 · €400/€750", "note": "Toets NEN-EN 673 rapport en lamellen/screens onder 210400", "tone": "info"},
                        {"label": "Stap 4 · Blowerdoor (Cat. G)", "value": "Buiten m²-maxima", "note": "Vervolg: Module 6 (210000), Module 10 (LED/GBS) & Module 11 (Koelcel)", "tone": "neutral"}
                    ],
                    "callout": "Let op: bij witte dakbedekking (210403b/210404b) wordt de meerprijs voor warmtereflectie direct met +€10/m² of biobased beloond."
                }
            }
        ],
        "quiz": [
            {
                "question": "Een bedrijf isoleert 2.000 m² bestaand kantoordak met 140 mm houtvezel (biobased isolatiemateriaal dat op de ISDE-biobased-lijst staat en voldoet aan ΔR ≥ 2,00 en totaal R ≥ 5,00 m²K/W) en brengt witte dakbedekking aan. Wat is in 2026 het maximale investeringsbedrag onder code 210404?",
                "options": [
                    "€100.000 (max €50/m²)",
                    "€120.000 (max €60/m²)",
                    "€150.000 (code 210404 geldt tot max €75/m² te isoleren oppervlak)",
                    "€170.000 (max €85/m²)"
                ],
                "correct": 2,
                "explanation": "Code 210404 (nieuw in 2026: biobased isolatie voor bestaande constructies) hanteert een maximum investeringsbedrag van €75 per m² te isoleren oppervlak (2.000 × €75 = €150.000), ongeacht of het om dak, wand of vloer gaat.",
                "citation": "RVO Milieu- en Energielijst 2026, code 210404"
            },
            {
                "question": "Een eigenaar van een bestaand bedrijfsgebouw laat de luchtspouw (60 mm) van de gemetselde buitengevel volspuiten met HR++-parels (spouwmuurisolatie). Komt dit in aanmerking onder code 210403c (bestaande wanden)?",
                "options": [
                    "Ja, tot €70/m² als ΔR ≥ 2,00 m²K/W gehaald wordt.",
                    "Nee, spouwmuurisolatie is in de tekst van code 210403c expliciet uitgesloten.",
                    "Ja, mits uitgevoerd met een blowerdoortest.",
                    "Alleen als het om biobased vlokken gaat."
                ],
                "correct": 1,
                "explanation": "In code 210403 sub c (bestaande wanden) staat letterlijk: 'Spouwmuurisolatie komt niet in aanmerking.' (Spouwmuurisolatie kan alleen eventueel binnen een integraal pakket onder 210000 meelopen).",
                "citation": "RVO Milieu- en Energielijst 2026, code 210403 sub c"
            },
            {
                "question": "Een nieuwe bedrijfsvleugel krijgt 150 m² HR+++ beglazing (Ug = 0,6 W/m²K) gecombineerd met elektrische buitenzonwerende screens die het hele raamoppervlak afdekken (€98.000) én 80 m² verduisterende rolluiken aan de achtergevel (€24.000). Wat mag onder code 210400 worden gemeld?",
                "options": [
                    "€122.000 voor alle beglazing en rolluiken samen.",
                    "Alleen de €98.000 voor het HR+++ glas met bedienbare buitenscreens (past onder 150 × €750/m² = €112.500); rolluiken zijn onder 210400 uitgesloten.",
                    "Niets, want 210400 geldt alleen voor bestaande gebouwen.",
                    "Maximaal €60.000 (150 × €400/m²)."
                ],
                "correct": 1,
                "explanation": "Onder code 210400 geldt een plafond van €750/m² voor Ug ≤ 0,7 W/m²K glas gecombineerd met lamelluifels, lamellen ≥50% of volledig dekkende screens. Rolluiken, uitvalschermen, knikschermen en raamfolie zijn expliciet uitgesloten.",
                "citation": "RVO Milieu- en Energielijst 2026, code 210400"
            },
            {
                "question": "Hoe wordt de warmteweerstand R bij code 210403 berekend, en mag je de overgangsweerstanden (Rsi + Rse = 0,17 m²K/W) meerekenen om precies R = 5,00 m²K/W voor het dak te halen?",
                "options": [
                    "Ja, Rc-waarden zijn altijd inclusief Rsi, Rse en koudebruggen.",
                    "Nee, R = Σ(Rm) = Σ(d/λ) omvat alleen de materiaallagen en eventuele niet/zwak geventileerde spouw >10 mm (0,17 m²K/W); koudebruggen en overgangsweerstanden blijven buiten beschouwing.",
                    "Ja, maar alleen bij platte daken zonder witte bedekking.",
                    "R wordt afgerond op hele getallen (4,6 wordt 5)."
                ],
                "correct": 1,
                "explanation": "De toelichting bij 210403 schrijft voor dat de R-waarde op 2 decimalen nauwkeurig berekend wordt over de materiaallagen en spouwen (zwak/niet geventileerde spouw >10 mm = 0,17), waarbij koudebruggen en overgangsweerstanden geen invloed hebben.",
                "citation": "RVO Milieu- en Energielijst 2026, toelichting code 210403"
            },
            {
                "question": "Een bedrijf besteedt €40.000 aan dakisolatie (500 m² × €50/m² = max €25.000 onder 210403a) en laat aansluitend een gekwalificeerde blowerdoortest uitvoeren van €2.800 conform Hoofdstuk G. Hoeveel bedraagt de totale EIA-grondslag?",
                "options": [
                    "€25.000 (want de blowerdoortest zit al in het €50/m²-maximum verwerkt).",
                    "€27.800 (€25.000 voor het gemaximeerde dak plus €2.800 voor de blowerdoortest buiten het plafond om).",
                    "€42.800.",
                    "€22.200."
                ],
                "correct": 1,
                "explanation": "De toelichting bij 210403, 210404, 210402 en 210400 bevestigt dat de kosten voor een blowerdoortest die voldoet aan Hoofdstuk G als advieskosten kunnen worden gemeld en niet tot de gemaximeerde m²-bedragen behoren.",
                "citation": "RVO Milieu- en Energielijst 2026, codes 210403 & Hoofdstuk G"
            },
            {
                "question": "Een vleesverwerker isoleert de vloer en wanden van een bestaande vriescel (-20 °C) voor €95.000. Kan dit gemeld worden onder code 210403 (isolatie voor bestaande constructies)?",
                "options": [
                    "Ja, want de vriescel is een bestaande vloer en wand.",
                    "Nee, code 210403 (en 210404) geldt uitsluitend voor bedrijfsgebouwen 'anders dan koel- of vriesruimten'.",
                    "Alleen voor de vloer onder 210403d.",
                    "Ja, tot €70/m² wandoppervlak."
                ],
                "correct": 1,
                "explanation": "Alle onderdelen (a t/m d) van codes 210403 en 210404 sluiten koel- en vriesruimten uit ('anders dan koel- of vriesruimten'). Koel-/vriesruimten worden beoordeeld binnen specifieke koelcodes in Categorie B.",
                "citation": "RVO Milieu- en Energielijst 2026, code 210403 & 210404"
            }
        ],
        "onePager": [
            {"title": "1. Alleen Bestaande Schil", "body": "Isolatiecodes 210403 en 210404 gelden uitsluitend voor bestaande bedrijfsgebouwen (geen nieuwbouw, geen koel-/vriesruimten)."},
            {"title": "2. Daken, Wanden & Vloeren (210403)", "body": "ΔR ≥ 2,00 m²K/W. Max €50/m² dak (R≥5,00), €60/m² wit dak, €70/m² wand (géén spouw!), €50/m² vloer (nieuw 2026, R≥3,00)."},
            {"title": "3. Biobased 2026 (210404)", "body": "Nieuw 2026: biobased isolatie (≥70% massa EN 16575, MKI ≤ 0,85 / ISDE-lijst) biedt verhoogd plafond van €75/m²."},
            {"title": "4. Exacte R-Berekening", "body": "R = Σ(d/λ) op 2 decimalen nauwkeurig zonder Rsi/Rse en koudebruggen; zwak/niet geventileerde spouw >10 mm = 0,17 m²K/W."},
            {"title": "5. HR+++ / Vacuümglas (210402)", "body": "Ug ≤ 0,7 W/m²K conform NEN-EN 673:2011; max €400/m² glas (evt. incl. kozijn en kierdichting)."},
            {"title": "6. Glas + Zonwering (210400)", "body": "Nieuw 2026: Ug ≤ 0,7 glas mét lamelluifels, lamellen ≥50% of volledig dekkende screens → max €750/m² (geen folie/rolluik)."},
            {"title": "7. Blowerdoortest (Cat. G)", "body": "Kwalificerende luchtdichtheidsmeting wordt apart gemeld als advieskosten en telt níet mee in de m²-maxima."},
            {"title": "8. Dossierbewijs", "body": "Bewaar vóór bestelling: Σ(d/λ)-calculatie op 2 decimalen, ISDE/MKI-kaart (biobased), NEN-EN 673 certificaat en glaslijst."}
        ]
    }
])

MODULES.extend([
    {
        "id": 10,
        "code": "Module 10",
        "scheme": "EIA",
        "track": "Cat. A & G · Bedrijfsgebouwen",
        "level": "Basis",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "LED-Verlichtingssysteem, Daglichtregeling & Gebouwbeheersystemen (GBS)",
        "durationSec": 430,
        "durationLabel": "7:10",
        "estManualReadMin": 55,
        "teams": ["Vastgoed", "Wonen", "Industrie", "Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026, Codes 310000, 410000, 210000 & 210508; RVO EPBD GACS-richtlijn 2026",
        "legalBasis": "Uitvoeringsregeling EIA 2001, Categorie A (310000, 410000, 210000, 210508); Activiteitenbesluit / Bbl (EML & GACS)",
        "context": {
            "policyWhy": (
                "Standaard LED-verlichting in kantoren en bedrijfshallen is door korte terugverdientijden onder de Erkende Maatregelenlijst "
                "(EML) inmiddels gemeengoed en staat daarom sinds 2023 niet meer als aparte [W]-code op de Energielijst (m.u.v. podium- "
                "en tuinbouwbelichting). In 2026 focust RVO met generieke code 310000 en pakketcode 210000 uitsluitend nog op "
                "slimme daglicht- en aanwezigheidsregeling, geavanceerde gebouwautomatisering (GBS/GACS) en totaalrenovaties met TVT 5–25 jaar."
            ),
            "clientSignals": [
                '"We vervangen al onze TL-buizen in de loods door LED-armaturen; dat is toch altijd EIA?" → Let op: sinds 2023 bestaat er geen algemene LED-[W]-code meer; losse LED verdient zich meestal <5 jaar terug en valt dus af (EML-plicht)!',
                '"We combineren nieuwe LED-panelen met DALI-daglichtsensoren, aanwezigheidsdetectie en slimme aansturing" → Check code 310000! Dankzij het regeldeel kan de totale investering wél tussen 5 en 25 jaar TVT uitkomen.',
                '"We bouwen een nieuw theater/evenementenzaal met dimbare LED-spots en DMX-drivers" → Specifieke uitzondering! Check code 210508 (podium- en theaterbelichting, Power Factor ≥ 0,90; LED-schermen uitgesloten).',
                '"We installeren een compleet nieuw GACS / Gebouwbeheersysteem (GBS) met energiemanagementsysteem in ons kantoor" → Geen losse [W]-code, maar expliciet genoemd onder 310000a (automatische meet- en regelapparatuur), mits TVT 5–25 jaar!',
                '"Moeten we in 2026 niet verplicht een GACS installeren bij >290 kW klimaatvermogen?" → Klopt (EPBD vanaf 2026!), maar check toch op 310000: in tegenstelling tot VEKI mag een maatregel die onder EIA 310000 TVT 5–25 jaar haalt wél worden getoetst!',
                '"We verduurzamen ons hele kantoor van label D naar A inclusief nieuwe LED-verlichting en GBS" → Ideaal voor pakketcode 210000! Daarbij telt standaard LED en GBS gewoon mee binnen €85/m²/sprong zonder TVT-eis!'
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Slimme LED + Daglichtregeling & GACS onder generieke code 310000",
                    "title": "Intelligente verlichtingssturing & gebouwautomatisering (GACS) in bestaand kantoor",
                    "sector": "Zakelijke dienstverlening (BV, 25,8% Vpb, inkoop 240.000 kWh/jr → RVO-normprijs €0,21/kWh)",
                    "investment": "€95.000 totaal (armaturen met individuele sensoren, DALI-bus, daglichtregeling en GACS-koppeling klimaat)",
                    "calculation": "Aantoonbare besparing vs. historisch verbruik: 62.000 kWh/jr × €0,21 (RVO-tabel 2026) = €13.020/jr → TVT = €95.000 / €13.020 = 7,30 jaar (binnen 5–25 jaar onder 310000!)",
                    "outcome": "Goedgekeurd onder 310000: 40% EIA = €38.000 aftrek → €9.804 netto Vpb-voordeel."
                },
                {
                    "label": "Casus B · Kale 1-op-1 TL-naar-LED vervanging (afgewezen op TVT < 5 jaar)",
                    "title": "Simpele TL-omwisseling naar LED-buizen in logistieke hal zonder regeling",
                    "sector": "Logistiek (inkoop 40.000 kWh/jr → RVO-normprijs €0,29/kWh)",
                    "investment": "€28.000 LED-armaturen (1-op-1 vervanging bij 4.500 branduren/jaar)",
                    "calculation": "Besparing 36.000 kWh/jr × €0,29 = €10.440/jr → TVT = €28.000 / €10.440 = 2,68 jaar (< 5 jaar minimum van 310000!)",
                    "outcome": "€0 EIA-voordeel (afgewezen want TVT < 5 jaar en EML-verplicht). Alleen in een ruimer EP-U renovatiepakket (210000) was opname mogelijk geweest!"
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Fatale valkuil",
                    "title": "Standaard LED-verlichting melden zonder 5–25 jaar TVT-berekening of buiten pakket 210000",
                    "risk": "Omdat geen specifieke algemene LED-code meer bestaat, valt losse LED onder 310000 (sub d). Een standaard TL-vervanging heeft vaak een TVT van 2 tot 4 jaar op RVO-normprijzen en wordt daarom volledig afgewezen.",
                    "recovery": "Reken vóór bestelling de TVT op RVO-prijzen door: zit hij onder 5 jaar, kijk dan of het pand als totaalrenovatie onder pakketcode 210000 kan (met EP-U MWA vóór bestelling!)."
                },
                {
                    "rank": "#2 Veelgemaakte fout",
                    "title": "Losse GBS/EMS-rapportagedashboards zonder aansturing of nulmeting melden",
                    "risk": "Een passieve energiemeter of simpel dashboard (EBS) zonder daadwerkelijke automatische regeling van verlichting of klimaat realiseert vaak onvoldoende aantoonbare directe besparing t.o.v. historisch energiegebruik.",
                    "recovery": "Documenteer in het 310000-dossier exact welke kleppen, pompen, koelmachines of verlichtingszones het GBS/GACS automatisch aanstuurt en onderbouw de kWh/Nm³-besparing met historisch verbruik."
                },
                {
                    "rank": "#3 Dossier- en auditrisico",
                    "title": "Buitenverlichting, terreinverlichting of LED-videowalls melden onder 210508 of 310000",
                    "risk": "Code 210508 geldt uitsluitend voor spot-/floodlightarmaturen in podium- of theaterbelichting (géén LED-displays of schermen!); en openbare/buitenverlichting zonder aantoonbare 5–25 jaar bedrijfsgebouwbesparing valt buiten 310000.",
                    "recovery": "Sluit LED-schermen, gevelreclame en losse terreinverlichting met korte TVT (<5 jaar, EML!) bij offertecontrole meteen uit van de EIA-grondslag."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Check of verlichting/GBS in pakket 210000 past of los via 310000 gaat",
                    "detail": "Bij integrale renovatie met EP-U MWA vóór eerste order is opname in pakket 210000 het makkelijkst; anders geldt generieke route 310000 (bestaand) of 410000 (nieuw)."
                },
                {
                    "step": "2. Specifieke uitzonderingen checken (210508 theater / 220503 kas / 210801 LBK)",
                    "detail": "Toets of sprake is van podium-/theaterbelichting (210508, PF ≥ 0,90), tuinbouwbelichting (220503) of LBK-regeltechniek (max €5.000 onder 210800/210801)."
                },
                {
                    "step": "3. Bouw de verplichte RVO-TVT berekening (5–25 jaar) voor 310000",
                    "detail": "Neem alleen aantoonbare directe besparingen mee, pas de RVO-normprijzen 2026 (€0,16–€0,29/kWh; €0,62–€1,16/Nm³) toe en controleer of TVT ≥ 5,0 en ≤ 25,0 jaar is."
                },
                {
                    "step": "4. Archiveer historisch verbruik en regelarchitectuur",
                    "detail": "Bewaar 12–36 maanden historische meterdata, lichtplan/GACS-regelbeschrijving en lichtberekening vóór indiening binnen 3 maanden."
                }
            ],
            "nlBestPractice": (
                "Als een klant belt over LED-verlichting of een GBS/GACS, stel binnen 60 seconden drie vragen: (1) is er een bredere "
                "gebouwrenovatie gepland (zo ja → pakket 210000!), (2) zit er automatische daglicht-/aanwezigheidsregeling of actieve "
                "klimaatsturing bij, en (3) valt de RVO-terugverdientijd tussen 5 en 25 jaar?"
            ),
            "stackingLinks": [
                {"label": "Pakketmelding 210000: LED & GBS zonder TVT-eis meenemen", "relation": "Alternatief", "targetModuleId": 6},
                {"label": "Generieke codes 310000–450000 & RVO-prijstabel 2026", "relation": "Combineren", "targetModuleId": 3},
                {"label": "Glastuinbouw LED-groeibelichting (specifieke code 220503)", "relation": "Alternatief", "targetModuleId": 15}
            ]
        },
        "scenes": [
            {
                "title": "1. Waarom Algemene LED & GBS onder Generieke Code 310000 vallen",
                "durationSec": 70,
                "citation": "Brochure EIA 2026, Code 310000 & 210508",
                "spokenText": (
                    "Veel klanten vragen nog enthousiast: wij stappen over op LED-verlichting of een nieuw gebouwbeheersysteem, hoeveel "
                    "EIA levert dat op? Het eerlijke vakantwoord voor tweeduizend zesentwintig is scherp: algemene kantoor- of "
                    "loods-LED en gebouwbeheersystemen staan niet meer als aparte W-code op de Energielijst. De enige twee specifieke "
                    "LED-codes zijn podiumverlichting tweehonderdvijfduizend-acht en tuinbouwbelichting. Voor gewone gebouwen ben je "
                    "aangewezen op maatwerkcode driehonderdtienduizend of pakketcode tweehonderdtienduizend."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "EIA-Routes voor Verlichting, Daglichtregeling & GBS/GACS (2026)",
                    "subheading": "Geen losse LED- of GACS-code meer — wel twee serieuze opties",
                    "items": [
                        {"label": "Route 1 · Code 310000 (410k)", "value": "TVT 5 – 25 jaar", "note": "Sub a (automatische meet/regel/GACS) & sub d (efficiënte verlichting)", "tone": "primary"},
                        {"label": "Route 2 · Pakket 210000", "value": "Max €85/m²/sprong", "note": "In integraal EP-U MWA-pakket telt alle LED & GBS mee zonder TVT-eis", "tone": "success"},
                        {"label": "210508 · Podium / Theater", "value": "Power Factor ≥ 0,90", "note": "Alleen spot-/floodlightarmaturen + DMX driver (geen LED-schermen!)", "tone": "info"},
                        {"label": "210800/01 · LBK-regeling", "value": "Max €5.000 / LBK", "note": "Niet-geïntegreerde meet- en regeltechniek direct voor de LBK", "tone": "neutral"}
                    ],
                    "callout": "Let op: simpele TL-naar-LED vervanging verdient zich meestal < 5 jaar terug en valt dus onder de verplichte EML (geen 310000)!"
                }
            },
            {
                "title": "2. De 310000-Regels voor Daglichtregeling & GACS / GBS",
                "durationSec": 75,
                "citation": "RVO.nl/milieu-en-energielijst-2026/310000; RVO GACS-richtlijn 2026",
                "spokenText": (
                    "Wanneer lukt code driehonderdtienduizend wél bij verlichting en gebouwautomatisering? Code driehonderdtienduizend "
                    "noemt expliciet automatische meet- en regelapparatuur én efficiënte verlichting met regeling. Zodra je LED "
                    "combineert met slimme DALI-daglichtafhankelijke regeling, aanwezigheidsdetectie per werkplek en een actief "
                    "gebouwautomatiserings- en controlesysteem — een GACS — dat klimaat en licht koppelt, stijgt de investering en komt "
                    "de terugverdientijd vaak wél keurig tussen vijf en vijfentwintig jaar."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Voorwaarden onder Code 310000 (sub a & sub d)",
                    "subheading": "Hoe verlichting, daglichtregeling en GACS wél kwalificeren",
                    "items": [
                        {"label": "Bandbreedte TVT", "value": "5,0 tot 25,0 jaar", "note": "Verplicht berekend met RVO-normprijzen 2026 en historisch verbruik", "tone": "primary"},
                        {"label": "Actieve regeling (sub a)", "value": "GBS / GACS / EMS", "note": "Automatische aansturing van installaties; alleen passief meten is zwak", "tone": "info"},
                        {"label": "Verlichting (sub d)", "value": "Licht + regeling", "note": "Daglichtregeling, aanwezigheidsdetectie & dimbare armaturen", "tone": "success"},
                        {"label": "Minimum €2.500 & 5 jr", "value": "Geen EML < 5 jaar", "note": "Korte TVT (<5 jr) wordt als wettelijk gangbaar/EML-verplicht afgewezen", "tone": "warning"}
                    ],
                    "callout": "Gebruik bij combinatiebesparingen (elektra + gas via GACS) de opgetelde eurobesparing volgens de RVO-prijstabel!"
                }
            },
            {
                "title": "3. Klantsignalen: Kale LED vs. Slimme Sturing & Theater",
                "durationSec": 70,
                "citation": "Subvention Adviespraktijk; Brochure EIA 2026",
                "spokenText": (
                    "In het adviesgesprek hoor je binnen twee minuten of een verlichtings- of GBS-project kansrijk is. Wil een "
                    "magazijn alleen TL-bakken één-op-één vervangen bij drieduizend branduren per jaar? Dan ligt de terugverdientijd "
                    "rond drie jaar en kost een losse melding alleen maar frustratie. Maar gaat een kantoor naar een geïntegreerd GACS "
                    "of is er een bredere verbouwing met energielabelsprong? Dan win je duizenden euro's via driehonderdtienduizend of "
                    "pakket tweehonderdtienduizend."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Klantsignalen bij Verlichting, GACS & Energiemanagement",
                    "subheading": "Kansloze en kansrijke projecten direct uit elkaar houden",
                    "items": [
                        {"label": "\"1-op-1 TL naar LED in hal\"", "value": "Vrijwel altijd TVT <5 jr", "note": "Alleen kansrijk als het meeloopt in een totaalrenovatie (210000)", "tone": "error"},
                        {"label": "\"LED + daglicht + sensoren\"", "value": "Reken 310000 TVT door", "note": "Vaak tussen 5,5 en 11 jaar TVT → 40% EIA goed verdedigbaar", "tone": "success"},
                        {"label": "\"Nieuw GACS + klimaatsturing\"", "value": "310000 sub a checken", "note": "Onderbouw directe kWh- én Nm³-reductie t.o.v. historische meterdata", "tone": "primary"},
                        {"label": "\"LED-scherm / buitenterrein\"", "value": "Uitgesloten!", "note": "210508 sluit LED-displays uit; terreinverlichting zonder gebouw faalt", "tone": "warning"}
                    ],
                    "callout": "Let op bij een nieuw pand (410000): daar geldt geen eigen historisch verbruik, maar de branchestandaard — en GACS is in nieuwbouw per mei 2026 vaak wettelijk vereist!"
                }
            },
            {
                "title": "4. Rekenvoorbeeld: Slim GACS+LED (€95k) vs. Kale TL-wissel (€28k)",
                "durationSec": 75,
                "citation": "RVO Milieu- en Energielijst 2026, Code 310000",
                "spokenText": (
                    "Laten we beide situaties concreet doorrekenen op de tweeduizend zesentwintig-tabel van RVO. In casus A investeert "
                    "een kantoor vijfennegentigduizend euro in slimme LED-armaturen met DALI-daglichtsensoren en een GACS-koppeling. De "
                    "besparing is tweeënzestigduizend kilowattuur maal eenentwintig cent — dertienduizend twintig euro per jaar. De "
                    "terugverdientijd is zeven komma drie jaar: keurig in de bandbreedte en goed voor bijna tienduizend euro netto. In "
                    "casus B strandt de simpele TL-vervanging op twee komma zeven jaar."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "TVT-Rekenvoorbeeld 310000: Slim Systeem vs. Kale TL-vervanging",
                    "subheading": "Waarom de RVO-tabel 2026 bepaalt of je boven de 5-jaarsgrens uitkomt",
                    "items": [
                        {"label": "Casus A · LED + DALI + GACS", "value": "€95.000 · 62.000 kWh/jr", "note": "RVO-tarief (€0,21/kWh): €13.020/jr besparing → TVT = 7,30 jaar", "tone": "success"},
                        {"label": "Casus A · Netto EIA-voordeel", "value": "€9.804 netto Vpb", "note": "40% × €95.000 = €38.000 aftrek tegen 25,8% Vpb (plus evt. KIA!)", "tone": "primary"},
                        {"label": "Casus B · Simpele TL → LED", "value": "€28.000 · 36.000 kWh/jr", "note": "RVO-tarief (€0,29/kWh): €10.440/jr → TVT = 2,68 jaar (< 5 jr)", "tone": "error"},
                        {"label": "Casus B · Uitkomst", "value": "€0 via 310000", "note": "Alleen in EP-U MWA pakketcode 210000 (vóór tekenen) wél mee te nemen", "tone": "warning"}
                    ],
                    "callout": "Let op: bij veel bedrijven met een kleiner verbruik (10–50k kWh) is het RVO-tarief €0,29/kWh — dat maakt de TVT nóg korter!"
                }
            },
            {
                "title": "5. Top-3 Valkuilen bij Verlichting & Gebouwautomatisering",
                "durationSec": 70,
                "citation": "RVO Beoordelingspraktijk 310000 & 210508",
                "spokenText": (
                    "Pas op voor drie valkuilen bij verlichting en gebouwbeheersystemen. Op één: kale LED-vervanging indienen zonder "
                    "de vijf-tot-vijfentwintigjaar terugverdientijdcheck, wat leidt tot zekere afwijzing. Op twee: een simpel "
                    "energiemonitoring-dashboard aanmelden dat niets automatisch regelt en dus geen aantoonbare directe besparing "
                    "oplevert. En op drie: LED-displays, reclameverlichting of parkeerterreinverlichting proberen onder code "
                    "tweehonderdvijfduizend-acht of driehonderdtienduizend te schuiven."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Valkuilen bij LED, Daglichtregeling & GBS/GACS",
                    "subheading": "Waar RVO kritisch op doorvraagt bij generieke meldingen",
                    "items": [
                        {"label": "#1 TVT < 5 jaar op RVO-prijs", "value": "EML-afwijzing", "note": "Kale LED zonder sensoren/GACS verdient zich meestal in 2–4 jaar terug", "tone": "error"},
                        {"label": "#2 Passief EMS zonder sturing", "value": "Geen directe besparing", "note": "Onder 310000 moet de techniek zelf (automatisch) de besparing realiseren", "tone": "warning"},
                        {"label": "#3 Displays / buitenverlichting", "value": "Buiten scope", "note": "210508 sluit LED-schermen uit; buitenverlichting is vaak EML <5 jr", "tone": "warning"}
                    ],
                    "callout": "Vergeet niet: provinciale subsidies (zoals Noord-Holland EMS) bieden soms wél directe steun op energiemonitoring!"
                }
            },
            {
                "title": "6. Adviesworkflow & Dossierbewijs voor Verlichting/GBS",
                "durationSec": 70,
                "citation": "Subvention Dossierprotocol 310000 & 210000",
                "spokenText": (
                    "Doorloop bij iedere vraag over LED of GBS deze vier stappen. Check eerst of het project onderdeel kan zijn van een "
                    "integrale gebouwrenovatie onder code tweehonderdtienduizend. Toets daarna of een specifieke code zoals "
                    "theaterbelichting of losse luchtbehandelingskast-regeling van toepassing is. Reken vervolgens voor driehonderdtienduizend "
                    "de terugverdientijd exact door met de RVO-tabel en bewaar de historische jaarafrekeningen. Nu op naar koel- en "
                    "vriesinstallaties!"
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Protocol voor Verlichting & GBS/GACS (2026)",
                    "subheading": "Slim sturen tussen 210000, 210508 en 310000",
                    "items": [
                        {"label": "Stap 1 · Renovatie-scan", "value": "Kan het in 210000?", "note": "Pakketmelding met EP-U MWA vóór order redt ook LED met TVT < 5 jr", "tone": "success"},
                        {"label": "Stap 2 · Specifieke check", "value": "210508 / 210800 / 220503", "note": "Theaterbelichting (PF≥0,90), LBK-regeling (€5k) of tuinbouw-LED", "tone": "info"},
                        {"label": "Stap 3 · TVT 5–25 jaar (310k)", "value": "RVO-tabel 2026", "note": "Reken met €0,16–€0,29/kWh en €0,62–€1,16/Nm³ (nooit eigen tarief)", "tone": "primary"},
                        {"label": "Stap 4 · Bewijslast borgen", "value": "Meterdata + regelplan", "note": "Vervolg: Module 6 (210000), Module 11 (Klimaat) & Module 15 (Tuinbouw)", "tone": "neutral"}
                    ],
                    "callout": "Wil een agrariër groeibelichting in een kas? Dat valt nooit onder 310000 maar onder Categorie B code 220503!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Een metaalbedrijf vervangt in 2026 oude TL-buizen 1-op-1 door nieuwe LED-armaturen voor €35.000 (zonder daglicht- of aanwezigheidsregeling). De besparing op basis van de RVO-normprijs (€0,21/kWh) bedraagt €11.550 per jaar. Komt dit in aanmerking onder EIA 2026?",
                "options": [
                    "Ja, via een vaste LED-code in Categorie A.",
                    "Nee, de terugverdientijd bedraagt 3,03 jaar (< 5 jaar minimum van generieke code 310000) en er is geen aparte algemene LED-[W]-code meer.",
                    "Ja, mits de lampen een Power Factor ≥ 0,90 hebben.",
                    "Alleen voor 50% van de montagekosten."
                ],
                "correct": 1,
                "explanation": "Algemene LED-verlichting heeft geen eigen [W]-code meer en valt los onder 310000 (TVT 5–25 jaar). Met een TVT van €35.000 / €11.550 = 3,03 jaar valt het onder de 5-jaarsgrens en wordt het afgewezen.",
                "citation": "RVO Milieu- en Energielijst 2026, code 310000"
            },
            {
                "question": "Wanneer kan standaard LED-verlichting (met een kortere terugverdientijd dan 5 jaar) wél profiteren van 40% EIA-aftrek in 2026?",
                "options": [
                    "Als het bedrijf minder dan 50.000 kWh per jaar verbruikt.",
                    "Als de LED-verlichting onderdeel uitmaakt van een integraal renovatiepakket onder code 210000/210001 (met EP-U MWA opgesteld vóór de eerste verplichting) en bijdraagt aan de labelsprong.",
                    "Door de factuurdatum in twee kalenderjaren te knippen.",
                    "Via code 210508 voor kantoorgebouwen."
                ],
                "correct": 1,
                "explanation": "Onder pakketcode 210000 en 210001 geldt geen 5-jaar terugverdientijdseis per deelmaatregel: alle maatregelen uit het EP-U MWA die samen de labelsprong realiseren mogen mee binnen €85/m²/sprong.",
                "citation": "RVO Milieu- en Energielijst 2026, codes 210000 & 210001"
            },
            {
                "question": "Een ondernemer investeert €78.000 in een geïntegreerd Gebouwautomatiserings- en Controlesysteem (GACS) inclusief daglicht- en aanwezigheidssturing in een bestaand kantoor. Welke code past en welke voorwaarden gelden?",
                "options": [
                    "Specifieke code 210901 zonder terugverdientijdberekening.",
                    "Generieke code 310000 (sub a/d): aantoonbare directe energiebesparing t.o.v. historisch gebruik én een TVT tussen 5 en 25 jaar op RVO-normprijzen.",
                    "Code 320000 met een TVT tussen 5 en 15 jaar.",
                    "MIA\\Vamil biedt voor een los GACS altijd 45% aftrek."
                ],
                "correct": 1,
                "explanation": "Een GACS/GBS staat in 2026 niet als losse [W]-code op de lijst, maar valt onder 310000 (automatische meet- en regelapparatuur in bestaande bedrijfsgebouwen), mits een TVT van 5–25 jaar op RVO-normprijzen wordt aangetoond.",
                "citation": "RVO Milieu- en Energielijst 2026, code 310000"
            },
            {
                "question": "Een schouwburg koopt nieuwe dimbare LED-spots en DMX-drivers voor het podium (€60.000, Power Factor 0,94) én een groot LED-scherm voor in de foyer (€40.000). Wat komt in aanmerking onder code 210508?",
                "options": [
                    "De volledige €100.000.",
                    "Alleen de €60.000 voor de podiumspots en DMX-driver; LED-schermen en LED-displays zijn onder code 210508 expliciet uitgesloten.",
                    "Alleen het LED-scherm van €40.000.",
                    "Niets, want theaters zijn nooit Vpb-plichtig."
                ],
                "correct": 1,
                "explanation": "Code 210508 [W] (LED-belichtingssysteem voor podium- of theaterbelichting, PF ≥ 0,90) dekt alleen de spot-/floodlightarmaturen en DMX-driver en sluit LED-schermen en LED-displays uit.",
                "citation": "RVO Milieu- en Energielijst 2026, code 210508"
            },
            {
                "question": "Een eigenaar koopt een los Energieregistratie- en Bewakingssysteem (EBS) van €8.500 dat uitsluitend verbruiksgrafieken toont op een dashboard zonder installaties of verlichting aan te sturen. RVO vraagt om de directe energiebesparing te onderbouwen onder 310000. Wat is het risico?",
                "options": [
                    "Geen risico, elk dashboard levert automatisch 10% besparing op.",
                    "Hoog afwijzingsrisico: 310000 eist dat de besparing aantoonbaar het directe gevolg is van het bedrijfsmiddel; een puur passief rapportagesysteem zonder automatische aansturing kan dat meestal niet hard maken.",
                    "Het valt onder 210801 tot €5.000.",
                    "De TVT wordt dan automatisch op 10 jaar gesteld."
                ],
                "correct": 1,
                "explanation": "Code 310000 vereist dat de energiebesparing aantoonbaar het directe gevolg is van het gebruik van het bedrijfsmiddel (zoals automatische aansturing van installaties); zuiver passieve monitoring zonder sturing mist directe besparing.",
                "citation": "RVO Milieu- en Energielijst 2026, toelichting code 310000"
            },
            {
                "question": "Een nieuwe luchtbehandelingskast in een bestaand kantoor wordt gecombineerd met €8.000 aan niet-geïntegreerde meet- en regeltechniek speciaal voor die LBK. Hoeveel mag daarvan worden meegemeld onder code 210801?",
                "options": [
                    "De volledige €8.000 zonder limiet.",
                    "Maximaal €5.000 per luchtbehandelingskast voor niet-geïntegreerde meet- en regeltechniek onder code 210801.",
                    "€0, regeltechniek hoort nooit bij een LBK.",
                    "Maximaal €2.500."
                ],
                "correct": 1,
                "explanation": "In code 210801 (en 210800) is expliciet bepaald dat voor niet-geïntegreerde meet- en regeltechniek ten behoeve van de luchtbehandelingskast een maximum investeringsbedrag geldt van €5.000 per LBK.",
                "citation": "RVO Milieu- en Energielijst 2026, codes 210800 & 210801"
            }
        ],
        "onePager": [
            {"title": "1. Geen Losse LED-Code Meer", "body": "Algemene kantoor- en hal-LED staat sinds 2023 niet meer als specifieke [W]-code op de Energielijst (op 210508/220503 na)."},
            {"title": "2. Generieke Route 310000", "body": "Efficiënte verlichting met regeling en GBS/GACS vallen onder 310000 (bestaand) / 410000 (nieuw), mits TVT 5–25 jaar op RVO-prijzen."},
            {"title": "3. Waarom Kale LED Strandt", "body": "Simpele TL-naar-LED vervanging verdient zich vaak in 2–4 jaar terug (<5 jaar EML-grens) en wordt op 310000 afgewezen."},
            {"title": "4. Pakket 210000 als Redding", "body": "In een EP-U MWA pakket (vóór eerste order!) telt ook standaard LED & GBS gewoon mee binnen €85/m²/labelsprong."},
            {"title": "5. GACS & EPBD 2026", "body": "Actieve gebouwautomatisering (GACS/GBS) past onder 310000a mits directe besparing t.o.v. historisch verbruik wordt aangetoond."},
            {"title": "6. Podiumbelichting 210508", "body": "Specifieke code voor spot-/floodlightarmaturen + DMX driver (Power Factor ≥ 0,90). LED-schermen/displays zijn uitgesloten."},
            {"title": "7. LBK-Regeltechniek", "body": "Niet-geïntegreerde meet- en regeltechniek bij een LBK (210800/210801) kent een plafond van €5.000 per LBK."},
            {"title": "8. Dossierbewijs 310000", "body": "Bewaar 12–36 mnd historische meterdata, licht-/GACS-stuurplan en exacte RVO-prijstabelberekening (5–25 jaar)."}
        ]
    },
    {
        "id": 11,
        "code": "Module 11",
        "scheme": "EIA",
        "track": "Cat. A & G · Bedrijfsgebouwen",
        "level": "Specialist",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Koel-, Vries- & Klimaatinstallaties in Utiliteitsbouw (Natuurlijke Koudemiddelen)",
        "durationSec": 495,
        "durationLabel": "8:15",
        "estManualReadMin": 75,
        "teams": ["Vastgoed", "Industrie", "Agrarisch", "Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026, Codes 210800, 210801, 210804, 220212, 220223 & 220225",
        "legalBasis": "Uitvoeringsregeling EIA 2001 (Energielijst 2026), Cat. A & B; NEN-EN 13053:2019; EU F-gassenverordening 2024/573",
        "context": {
            "policyWhy": (
                "Koeling en luchtbehandeling slokken in utiliteitsgebouwen, supermarkten en koelhuizen tot wel 40–60% van het "
                "elektriciteitsverbruik op. In 2026 stuurt de Energielijst radicaal op twee sporen: volledig halogeenvrije/natuurlijke "
                "koudemiddelen (CO2/NH3/propaan onder 220212, 220223 en aangescherpt 220225) én circulair renoveren van bestaande "
                "luchtbehandelingskasten via de nieuwe EC-ventilatorencode 210804 naast hoog-rendement WTW-kasten (210800/210801)."
            ),
            "clientSignals": [
                '"We plaatsen een nieuwe koelinstallatie met R449A of R134a gekoppeld aan onze bestaande vriescentrale" → Fataal! Onder 220212 is halogeenvrij koudemiddel verplicht voor het gehele samenstel van onderling verbonden voorzieningen!',
                '"We vervangen in de supermarkt alleen nieuwe koelmeubelen met een kleine condensoreenheid op propaan" → Check de 2026-aanscherping op 220225: voor meubelen tellen alleen nog de verdampers (koeling zelf) en max 50 kW totaal per inrichting!',
                '"Onze 15 jaar oude luchtbehandelingskast (LBK) zelf is nog goed, maar de oude riemgedreven ventilatoren vreten stroom" → Nieuw in 2026! Code 210804 beloont circulair upgraden met direct aangedreven EC-ventilatoren tot €3 per m³/h!',
                '"We zetten een nieuwe LBK neer voor €120.000 inclusief alle luchtkanalen en roosters door het hele kantoor" → Let op onder 210800/210801: kanalen, roosters, brandkleppen, inregelen en adiabatische koeling zijn uitgesloten!',
                '"We installeren een transkritische CO2-koelinstallatie voor ons vriesmagazijn" → Gebruik code 220223 (max €2.000/kW incl. eventuele parallelcompressie, maar zonder kosten voor delen zonder CO2 en zonder ontdooisystemen als WTW).',
                '"De nieuwe stekkerklare koelvitrines voor onze bedrijfsrestaurantkosten €18.000" → Opgelet: een stekkerklaar koel- en/of vriesmeubel is onder 220212 expliciet uitgesloten van EIA!'
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Transkritische CO2-installatie (220223) + Circulaire LBK-upgrade (210804)",
                    "title": "Vervanging koelcentrale (120 kW R744) en EC-ventilatorupgrade op 4 bestaande LBK's",
                    "sector": "Food-logistiek & kantoor (BV, 25,8% Vpb)",
                    "investment": "€225.000 transkritische CO2-installatie (120 kW koelvermogen, excl. geïsoleerde cellen) + €52.000 EC-ventilatoren (4 × 8.000 m³/h = 32.000 m³/h)",
                    "calculation": "CO2 220223: max 120 kW × €2.000/kW = €240k plafond (€225k past volledig!). LBK 210804: max 32.000 m³/h × €3 = €96k plafond (€52k past!). Totaal €277.000 × 40% × 25,8%",
                    "outcome": "€28.586 netto Vpb-voordeel; dankzij circulaire code 210804 hoefden de nog goede LBK-kasten niet gesloopt te worden."
                },
                {
                    "label": "Casus B · Subkritische NH3/CO2-koelinstallatie (220212) met WTW en condensorcheck",
                    "title": "Ammoniak/CO2-cascadesysteem (180 kW) in voedingsmiddelen- en utiliteitspand",
                    "sector": "Agri-food & utiliteit (BV, 25,8% Vpb)",
                    "investment": "€410.000 installatie (€350.000 compressoren/condensors/WTW + €60.000 koelcellen/tunnels)",
                    "calculation": "Koel- en vriescellen/tunnels zijn uitgesloten onder 220212. Resterend: €350.000; plafond = 180 kW × €2.000/kW = €360.000 → €350.000 past! (40% × €350.000 × 25,8%)",
                    "outcome": "€36.120 netto Vpb-voordeel, mits het datasheet ΔT ≤ 8 K, ≤ 21 W/kW condensor en ΔT ≤ 3 K cascadewisselaar aantoont."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Fatale valkuil",
                    "title": "Één halogeenhoudend koudemiddel aanwezig in het 'samenstel van voorzieningen'",
                    "risk": "Onder code 220212 komt de héle installatie niet in aanmerking zodra ergens in de onderling verbonden koelmiddelenkringloop nog een halogeenhoudend koudemiddel (HFK) wordt toegepast.",
                    "recovery": "Geen herstel na orderbevestiging voor een hybride HFK-koppeling. Eis vóór opdracht dat de nieuwe installatie een volledig zelfstandig halogeenvrij circuit (NH3, CO2, propaan) vormt."
                },
                {
                    "rank": "#2 Veelgemaakte fout",
                    "title": "Uitgesloten onderdelen meemelden: luchtkanalen (LBK), koelcellen, stekkerklaar & meubelkasten",
                    "risk": "Bij LBK's (210800/01/04) vallen kanalen, roosters en adiabatische koeling af; bij koeling (220212/220223) vallen koelcellen, koeltunnels en stekkerklare meubelen af; en sinds 2026 tellen bij 220225 alleen de verdampers van meubelen mee.",
                    "recovery": "Laat de koel- of klimaatinstallateur de offerte altijd opdelen in subsidiabele componenten versus uitgesloten bouwkundige/kanaalposten."
                },
                {
                    "rank": "#3 Dossier- en auditrisico",
                    "title": "Ontwerpparameters (8K / 10K, 21 W/kW, weersafhankelijke regeling, NEN-EN 13053) missen",
                    "risk": "Code 220212 stelt keiharde ontwerpeisen (bijv. condensor ΔT ≤ 8 K bij ≥100 kW of ≤ 10 K bij <100 kW, ≤ 21 W/kW condensor, weersafhankelijk tot +13°C, ontdooien ≠ WTW). Zonder specificatieblad volgt afwijzing.",
                    "recovery": "Gebruik een '220212/210801 Ontwerpverklaring' die de koudetechnisch adviseur/installateur vóór bestelling op projectcondities ondertekent."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Scheid klimaat (210800/01/04) van koel-/vriesinstallaties (220212/23/25)",
                    "detail": "Bepaal of het gaat om gebouwventilatie/LBK (Cat. A) of proces-/ruimtekoeling ≤ +16 °C (Cat. B-codes 220212/220223/220225)."
                },
                {
                    "step": "2. Koudemiddel- en samenstelcheck uitvoeren",
                    "detail": "Verifieer dat alle koel-/vriesinstallaties uitsluitend halogeenvrije/natuurlijke koudemiddelen (NH3, CO2, R290) gebruiken zonder gekoppeld HFK-circuit."
                },
                {
                    "step": "3. Technische parameters & €/kW of €/m³/h-plafonds toetsen",
                    "detail": "Check 220212/220223 (max €2.000/kW; ΔT, W/kW), 220225 (max €3.000/kW; ≤50 kW totaal) en LBK 210800/01 (ηt ≥ 83%/78%) of 210804 (€3/m³/h)."
                },
                {
                    "step": "4. Facturen splitsen op uitsluitingen vóór RVO-melding",
                    "detail": "Haal luchtkanalen, roosters, koel-/vriescellen, stekkerklare meubelen en niet-CO2-onderdelen uit de aanvraagsom."
                }
            ],
            "nlBestPractice": (
                "Vraag bij elke koel- of LBK-offerte standaard twee bijlagen bij de installateur op vóór bestelling: (1) het koudeschema "
                "met expliciete ΔT-condensor (8 K / 10 K), specifiek condensorvermogen (≤ 21 W/kW) en koudemiddeltype, en (2) een "
                "gesplitste offerte zonder koelcelpanelen, kanalen of roosters."
            ),
            "stackingLinks": [
                {"label": "MIA\\Vamil 2026 bij duurzame gebouwen of specifieke koelcodes", "relation": "Alternatief", "targetModuleId": 31},
                {"label": "Industriële WTW & restwarmte uit koel-/vriesinstallaties", "relation": "Combineren", "targetModuleId": 13},
                {"label": "Datacenters & vrije koeling (Cat. B afbakening & 220219)", "relation": "Vervolgstap", "targetModuleId": 12}
            ]
        },
        "scenes": [
            {
                "title": "1. Natuurlijke Koudemiddelen & 2026-Koelcodes (220212, 220223, 220225)",
                "durationSec": 85,
                "citation": "RVO Milieu- en Energielijst 2026, Codes 220212, 220223 & 220225",
                "spokenText": (
                    "Koel- en vriesinstallaties in supermarkten, bedrijfshallen en logistiek verbruiken gigantisch veel stroom. Op de "
                    "Energielijst tweeduizend zesentwintig is één eis heilig: natuurlijke, halogeenvrije koudemiddelen zoals CO2, "
                    "ammoniak of propaan. Je hebt drie hoofdroutes: code twee-twee-nul-twee-twaalf voor subkritische installaties, code "
                    "twee-twee-nul-twee-drieëntwintig voor transkritische CO2 — beide gemaximeerd op tweeduizend euro per kilowatt "
                    "compressorvermogen — en twee-twee-nul-twee-vijfentwintig voor kleinere condensoreenheden tot vijftig kilowatt."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Koel- & Vriescodes Energielijst 2026 (Halogeenvrij verplicht!)",
                    "subheading": "Plafonds in €/kW en 2026-aanscherping voor condensoreenheden",
                    "items": [
                        {"label": "220212 · Subkritisch halogeenvrij", "value": "Max €2.000 / kW", "note": "Ruimten/processen ≤+16°C; géén HFK ergens in het samenstel!", "tone": "primary"},
                        {"label": "220223 · Transkritisch CO2", "value": "Max €2.000 / kW", "note": "Incl. parallelcompressie; excl. delen die geen CO2 bevatten", "tone": "info"},
                        {"label": "220225 · Condensoreenheid", "value": "Max €3.000 / kW", "note": "2026: max 50 kW per inrichting & alleen verdamperkosten in meubel", "tone": "warning"},
                        {"label": "Uitgesloten componenten", "value": "Cellen & stekkerklaar", "note": "Koel-/vriescellen, tunnels, stekkerklare meubels & ontdooi-WTW uitgesloten", "tone": "error"}
                    ],
                    "callout": "Let op 220225 in 2026: bij koel-/vriesmeubels komen alleen de verdampers nog in aanmerking (niet de meubelombouw zelf)!"
                }
            },
            {
                "title": "2. Strenge Technische Ontwerpeisen (8 K, 21 W/kW, +13°C)",
                "durationSec": 85,
                "citation": "RVO.nl/milieu-en-energielijst-2026/220212",
                "spokenText": (
                    "Waarom worden veel koelinstallaties bij controle toch afgewezen? Omdat code twee-twee-nul-twee-twaalf messcherpe "
                    "ontwerpcondities voorschrijft. Bij honderd kilowatt of meer mag het temperatuurverschil van de condensor maximaal "
                    "acht Kelvin zijn, en het opgenomen condensorvermogen hoogstens eenentwintig Watt per kilowatt. Ook moet een "
                    "weersafhankelijke condensatiedrukregeling tot minstens plus dertien graden buitenlucht aanwezig zijn, én minimaal "
                    "één frequentiegeregelde compressor. Tot slot telt ontdooiing van verdampers nooit als warmteterugwinning."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Checklist Ontwerpeisen Code 220212 (Subkritische Koeling)",
                    "subheading": "Alle technische eisen moeten aantoonbaar op het installatieontwerp staan",
                    "items": [
                        {"label": "Compressor & Expansie", "value": "Frequentieregeling", "note": "Min. 1 frequentie-/toerengeregelde compressor + elektronische expansie", "tone": "primary"},
                        {"label": "Condensor ΔT & Vermogen", "value": "≤ 8K / 10K · ≤ 21 W/kW", "note": "Max 8 K (≥100 kW) of 10 K (<100 kW) bij ≥ +13°C; max 21 W/kW", "tone": "info"},
                        {"label": "Drukregeling & Cascade", "value": "+13°C & ≤ 3 K wisselaar", "note": "Weersafhankelijke druk tot +13°C; cascade/koudedrager ≤ 3 K", "tone": "warning"},
                        {"label": "Adiabatisch & WTW", "value": "Pads OK, geen nevel", "note": "Adiabatische pads zonder aerosolen; verdamperontdooiing ≠ WTW", "tone": "neutral"}
                    ],
                    "callout": "Zit ergens in een onderling verbonden samenstel nog een HFK-circuit? Dan vervalt het recht voor de gehele installatie!"
                }
            },
            {
                "title": "3. Utiliteitsklimaat: LBK met WTW (210800/01) & Nieuw Circulair 210804",
                "durationSec": 85,
                "citation": "RVO Milieu- en Energielijst 2026, Codes 210800, 210801 & 210804",
                "spokenText": (
                    "Dan naar luchtbehandeling en klimaat in kantoren en bedrijfsgebouwen. Nieuwe luchtbehandelingskasten met "
                    "warmteterugwinning boven duizend kuub per uur vallen onder code twee-één-nul-achthonderd voor nieuwbouw — "
                    "minstens drieëntachtig procent thermisch rendement of Eurovent A-plus — en twee-één-nul-achthonderd-één voor "
                    "bestaande gebouwen. Helemaal nieuw in tweeduizend zesentwintig is code twee-één-nul-achthonderd-vier: oud kastwerk "
                    "behouden en alleen de ventilatoren vervangen door zuinige EC-ventilatoren, tot drie euro per kuub per uur!"
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Klimaat & Ventilatie Utiliteitsbouw: 210800, 210801 & Nieuw 210804",
                    "subheading": "Circulair upgraden van bestaande LBK's wordt in 2026 extra beloond",
                    "items": [
                        {"label": "210800 · Nieuwbouw LBK", "value": "ηt ≥ 83% / Eurovent A+", "note": ">1.000 m³/u; ≤ 250 Pa drukverlies, ≤ 1,4 m/s (NEN-EN 13053:2019)", "tone": "primary"},
                        {"label": "210801 · Bestaande LBK", "value": "ηt ≥ 78% / Eurovent A", "note": ">1.000 m³/u; ≤ 230 Pa, ≤ 1,6 m/s; max €5.000 voor losse regeltechniek", "tone": "info"},
                        {"label": "210804 · LBK-EC-upgrade", "value": "Max €3 / (m³/h) (NIEUW)", "note": "Direct aangedreven EC-ventilatoren (N ≥ +10 boven Ecodesign 2015)", "tone": "success"},
                        {"label": "Uitgesloten LBK-posten", "value": "Kanalen & roosters", "note": "Luchtkanalen, roosters, brandkleppen, inregelen en adiabatische koeling af", "tone": "error"}
                    ],
                    "callout": "Goed om te weten: eventuele WTW-toevoeging, drukschotten en inwendig coaten van de LBK vallen wél mee onder 210804!"
                }
            },
            {
                "title": "4. Rekenvoorbeeld: €225k CO2-Koeling + €52k EC-Upgrade",
                "durationSec": 80,
                "citation": "RVO Milieu- en Energielijst 2026, Codes 220223, 210804 & 220212",
                "spokenText": (
                    "Kijk wat de combinatie in de praktijk oplevert. Een food-logistiek bedrijf investeert tweehonderdvijfentwintigduizend "
                    "euro in een transkritische CO2-koelinstallatie van honderdtwintig kilowatt en vervangt in vier bestaande "
                    "luchtbehandelingskasten de ventilatoren voor tweeënvijftigduizend euro via EC-upgrade. Beide bedragen blijven keurig "
                    "onder hun maxima van respectievelijk tweehonderdveertigduizend en zesennegentigduizend euro. Netto pakt de klant "
                    "achtentwintigduizend vijfhonderdzesentachtig euro Vpb-voordeel zonder dat de oude kasten gesloopt hoefden te worden."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Casusberekening: Transkritisch CO2 (220223) + LBK-Upgrade (210804)",
                    "subheading": "Plafondcheck op kW en m³/h voorkomt verrassingen achteraf",
                    "items": [
                        {"label": "220223 · 120 kW CO2-koeling", "value": "€225.000 (cap €240k)", "note": "120 kW × €2.000/kW = €240k; volledig zonder koelcelpanelen", "tone": "primary"},
                        {"label": "210804 · 32.000 m³/h EC-fans", "value": "€52.000 (cap €96k)", "note": "32.000 m³/h × €3 = €96k plafond → circulaire upgrade 100% vergoed", "tone": "success"},
                        {"label": "Casus A · Totaal netto Vpb", "value": "€28.586 (25,8% Vpb)", "note": "€277.000 grondslag × 40% EIA × 25,8%", "tone": "info"},
                        {"label": "Casus B · 220212 (180 kW)", "value": "€36.120 netto Vpb", "note": "€410k totaal minus €60k koelcellen = €350k (cap €360k)", "tone": "neutral"}
                    ],
                    "callout": "Haal koel- en vriescellen (panelen/deuren) áltijd uit de offerte voordat je 220212 of 220223 indient!"
                }
            },
            {
                "title": "5. Top-3 Valkuilen bij Koeling & Klimaat in Utiliteitsbouw",
                "durationSec": 85,
                "citation": "RVO Beoordelingspraktijk Codes 210800–220225",
                "spokenText": (
                    "Pas op voor drie grote valkuilen in de koel- en klimaattechniek. Op één: één bestaand HFK-koudemiddelgedeelte "
                    "gekoppeld laten aan de nieuwe installatie, waarmee je onder code twee-twee-nul-twee-twaalf het recht op EIA "
                    "voor het hele samenstel verspeelt. Op twee: meebestellen van luchtkanalen, roosters, koelcellen of meubelombouw "
                    "en die niet uitsplitsen op de factuur. En op drie: de acht-Kelvin condensor-eis of minimale "
                    "NEN-EN 13053-kastprestaties pas ná bestelling opvragen."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Valkuilen bij Koel-, Vries- & Klimaatinstallaties",
                    "subheading": "Waarom het koudeschema en de factuursplitsing vóór bestelling klaar moeten zijn",
                    "items": [
                        {"label": "#1 Gekoppeld HFK-circuit", "value": "Hele samenstel vervalt", "note": "Nieuwe installatie mag geen halogeenhoudend koudemiddel in circuit hebben", "tone": "error"},
                        {"label": "#2 Kanalen / cellen / meubels", "value": "Uitgesloten onderdelen", "note": "Splits kanalen, roosters, cellen, stekkerklaar en meubelkast uit offerte", "tone": "warning"},
                        {"label": "#3 ΔT / W/kW / NEN-EN 13053", "value": "Ontwerpbewijs mist", "note": "Vraag condensor-ΔT (≤8K/10K), ≤21 W/kW en Eurovent A/A+ vooraf op", "tone": "warning"}
                    ],
                    "callout": "Let ook op: sinds 2026 mag onder 220225 het totale condensoreenheid-koelvermogen per inrichting max 50 kW bedragen!"
                }
            },
            {
                "title": "6. Specialist-Workflow voor Koel- & Klimaatprojecten",
                "durationSec": 80,
                "citation": "Subvention Technisch Adviesprotocol Koeling & HVAC",
                "spokenText": (
                    "Sluit elk koel- en klimaatdossier af met vier vaste controlepunten. Scheid eerst gebouwventilatie van koeling en "
                    "toets of de installatie volledig halogeenvrij draait. Laat daarna de installateur de kritieke normen — acht of tien "
                    "Kelvin, eenentwintig Watt per kilowatt en Eurovent-klasse — vooraf schriftelijk bevestigen. Splits vervolgens alle "
                    "uitgesloten onderdelen netjes uit de begroting en check bij koeling meteen of restwarmte elders nuttig te "
                    "benutten is. In module twaalf gaan we over naar Categorie B Processen!"
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Specialistencheck Koeling & Klimaat (2026)",
                    "subheading": "Van koudeschema en Eurovent-sheet naar sluitende EIA-melding",
                    "items": [
                        {"label": "Stap 1 · Scheiding & Koudemiddel", "value": "HVAC vs. Koel · 0% HFK", "note": "Bepaal 210800/01/04 vs. 220212/23/25 en eis volledig halogeenvrij circuit", "tone": "primary"},
                        {"label": "Stap 2 · Prestatie-attest", "value": "8K · 21W/kW · ηt ≥78/83%", "note": "Check NEN-EN 13053:2019 (LBK) en Verordening 2015/1095 (SEPR bij 220225)", "tone": "info"},
                        {"label": "Stap 3 · Kosten zuiveren", "value": "Excl. cellen & kanalen", "note": "Houd ook in de gaten: ontdooien ≠ WTW; max €2.000/€3.000/kW & €3/m³/h", "tone": "warning"},
                        {"label": "Stap 4 · Restwarmte koppelen", "value": "WTW benutten", "note": "Vervolg: Module 12 (Datacenters/Cat. B) & Module 13 (Industriële WTW)", "tone": "success"}
                    ],
                    "callout": "Heeft een melkveehouderij voorkoeling met warmtebenutting? Check dan specifieke agrarische code 220216!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Een groothandel investeert €320.000 in een nieuwe subkritische koelinstallatie (150 kW) op ammoniak/CO2, maar koppelt de koelleiding voor de voorkoelruimte rechtstreeks op één bestaande R404A-compressor. Komt de nieuwe installatie in aanmerking onder code 220212?",
                "options": [
                    "Ja, voor het percentage van het vermogen dat op CO2 draait.",
                    "Nee, code 220212 bepaalt dat wanneer ergens in het samenstel van onderling verbonden voorzieningen een halogeenhoudend koudemiddel wordt toegepast, de installatie niet voor EIA in aanmerking komt.",
                    "Ja, mits de oude R404A-compressor binnen 2 jaar wordt vervangen.",
                    "Alleen voor het buffervat en de verdampers."
                ],
                "correct": 1,
                "explanation": "Code 220212 sluit expliciet iedere koel- en/of vriesinstallatie uit waarbij in het samenstel van onderling verbonden voorzieningen een halogeenhoudend koudemiddel wordt toegepast.",
                "citation": "RVO Milieu- en Energielijst 2026, code 220212"
            },
            {
                "question": "Een koelhuis wil onder code 220212 naast de koelinstallatie (€280.000) ook het warmteterugwinningssysteem meemelden dat uitsluitend wordt gebruikt voor het ontdooien van de verdampers (€22.000), plus een geïsoleerde koelcel (€90.000). Wat mag worden gemeld?",
                "options": [
                    "De volledige €392.000.",
                    "Alleen €280.000 (binnen €2.000/kW); zowel koel- en/of vriescellen als systemen voor het ontdooien van verdampers (geen WTW!) zijn onder 220212 uitgesloten.",
                    "€302.000 (installatie + ontdooisysteem).",
                    "€370.000 (installatie + koelcel)."
                ],
                "correct": 1,
                "explanation": "Code 220212 sluit bij verdampers expliciet koel-/vriestunnels en koel-/vriescellen uit, en de toelichting stelt uitdrukkelijk dat systemen voor het ontdooien van verdampers niet worden gezien als warmteterugwinningssysteem.",
                "citation": "RVO Milieu- en Energielijst 2026, code 220212 (Toelichting)"
            },
            {
                "question": "Welke 2026-beperkingen gelden voor een energiezuinige koel- en/of vriescondensoreenheid onder code 220225?",
                "options": [
                    "Alleen de meubelombouw telt mee en er is geen vermogenslimiet.",
                    "Natuurlijk koudemiddel verplicht, max €3.000/kW voor de gehele investering, maximaal 50 kW totaal vermogen per inrichting, en bij koel-/vriesmeubelen tellen sinds 2026 alleen nog de verdampers (koeling zelf) mee.",
                    "Alleen HFK-koudemiddelen tot 100 kW zijn toegestaan.",
                    "Het maximum bedraagt €500 per m³ celinhoud."
                ],
                "correct": 1,
                "explanation": "Code 220225 vereist in 2026 natuurlijke koudemiddelen (o.a. SEPR ≥ 1,80 bij vries), max €3.000/kW over de hele investering, max 50 kW totaal per inrichting en bij meubelen uitsluitend nog de kosten van de verdampers.",
                "citation": "RVO Milieu- en Energielijst 2026, code 220225 & Wijzigingen 2026"
            },
            {
                "question": "Een vastgoedeigenaar vervangt in 2026 in 3 bestaande luchtbehandelingskasten de oude ventilatoren door direct aangedreven EC-ventilatoren van 10.000 m³/h per stuk (totaal 30.000 m³/h, efficiëntiegraad N ruim +10 boven Ecodesign 2015) voor €48.000, inclusief €12.000 aan nieuwe luchtkanalen en roosters op de verdieping. Wat komt onder nieuwe code 210804 in aanmerking?",
                "options": [
                    "De hele €60.000, want kanalen horen bij ventilatie.",
                    "€48.000 voor de EC-ventilatoren (past onder 30.000 × €3 = €90.000 plafond); het luchtkanaalsysteem (kanalen, roosters, inregelen) is onder 210804 uitgesloten.",
                    "€0, want alleen volledige vervanging van de gehele LBK krijgt EIA.",
                    "Maximaal €15.000 (€5.000 per LBK)."
                ],
                "correct": 1,
                "explanation": "De nieuwe circulaire code 210804 (Verduurzaming bestaande LBK) vergoedt EC-ventilatoren (≥1.000 m³/h, N ≥ +10) tot €3 per m³/h, maar sluit het luchtkanaalsysteem (kanalen, roosters, kleppen, inregelen) uit.",
                "citation": "RVO Milieu- en Energielijst 2026, code 210804"
            },
            {
                "question": "Een nieuwe luchtbehandelingskast (8.000 m³/h) wordt geplaatst in een splinternieuw kantoorpand. Welk thermisch rendement (ηt) vereist code 210800a (of alternatief Eurovent label)?",
                "options": [
                    "Minimaal 78% of Eurovent B.",
                    "Minimaal 83% (en drukverlies ≤ 250 Pa, luchtsnelheid ≤ 1,4 m/s) óf alternatief voorzien van Eurovent label A+ in wintercondities.",
                    "Minimaal 65% ongeacht het drukverlies.",
                    "Nieuwbouw-LBK's zijn in 2026 helemaal geschrapt."
                ],
                "correct": 1,
                "explanation": "Voor nieuwe bedrijfsgebouwen eist code 210800 sub a een thermisch rendement ηt ≥ 83% (≤ 250 Pa, ≤ 1,4 m/s) of sub c Eurovent label A+ (terwijl bestaande gebouwen onder 210801 op 78% / Eurovent A staan).",
                "citation": "RVO Milieu- en Energielijst 2026, codes 210800 & 210801"
            },
            {
                "question": "Een restaurant koopt vier stekkerklare koel- en vrieswerkbanken met propaan R290 voor in de keuken (€14.000 totaal). Komen die in aanmerking onder code 220212?",
                "options": [
                    "Ja, omdat propaan R290 een natuurlijk halogeenvrij koudemiddel is.",
                    "Nee, de toelichting bij code 220212 bepaalt expliciet dat een stekkerklaar koel- en/of vriesmeubel niet wordt beschouwd als een koel- en/of vriesinstallatie.",
                    "Ja, mits de keuken een aparte meter heeft.",
                    "Alleen als het totale vermogen groter is dan 10 kW."
                ],
                "correct": 1,
                "explanation": "In de toelichting bij 220212 staat nadrukkelijk dat stekkerklare koel- en/of vriesmeubels niet als koel-/vriesinstallatie voor deze code in aanmerking komen.",
                "citation": "RVO Milieu- en Energielijst 2026, code 220212 (Toelichting)"
            }
        ],
        "onePager": [
            {"title": "1. Halogeenvrij Samenstel", "body": "220212 & 220223 eisen volledig halogeenvrije koudemiddelen (NH3, CO2, propaan); één gekoppeld HFK-deel sluit alles uit!"},
            {"title": "2. Subkritisch 220212", "body": "Max €2.000/kW compressorkoelvermogen. Strenge ontwerpeis: ΔT condensor ≤8 K (≥100 kW) / ≤10 K (<100 kW), ≤21 W/kW, +13°C regeling."},
            {"title": "3. Transkritisch CO2 220223", "body": "Max €2.000/kW incl. parallelcompressie; excl. niet-CO2 installatiedelen en koel-/vriescellen."},
            {"title": "4. Condensoreenheid 220225", "body": "Natuurlijk koudemiddel, max €3.000/kW, max 50 kW totaal per inrichting. 2026: bij meubelen tellen alleen de verdampers."},
            {"title": "5. Uitgesloten bij Koeling", "body": "Koel-/vriescellen, koeltunnels, stekkerklare meubelen en verdamperontdooiing (telt niet als WTW) vallen af."},
            {"title": "6. LBK met WTW (210800/01)", "body": ">1.000 m³/h; nieuwbouw (210800): ηt ≥83% / Eurovent A+; bestaand (210801): ηt ≥78% / Eurovent A. Regeltechniek max €5.000."},
            {"title": "7. Circulaire LBK 210804", "body": "Nieuw 2026: vervang alleen oude ventilatoren door EC-ventilatoren (N ≥+10) tot €3 per m³/h (excl. luchtkanalen en roosters)."},
            {"title": "8. Contract-Check Vooraf", "body": "Vraag vóór tekenen altijd: koudeschema (ΔT & W/kW), Eurovent/NEN-EN 13053-blad en een zonder-cellen/kanalen gesplitste offerte."}
        ]
    },
    {
        "id": 12,
        "code": "Module 12",
        "scheme": "EIA",
        "track": "Cat. B · Processen (Deel 1)",
        "level": "Basis",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Cat. B Afbakening: Waarom Kassen, Teeltruimten & Datacenters géén Gebouwen zijn",
        "durationSec": 450,
        "durationLabel": "7:30",
        "estManualReadMin": 60,
        "teams": ["Industrie", "Agrarisch", "IT", "Vastgoed", "Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026, Hoofdstuk 3 Inleiding (Cat. A vs. Cat. B vs. Cat. C) & Code 220219",
        "legalBasis": "Uitvoeringsregeling EIA 2001, Categorie B Inleiding; Codes 220219, 320000 & 420000",
        "context": {
            "policyWhy": (
                "Fysiek lijkt een tuinbouwkas, verticale teeltfabriek of datacenterhal op een gebouw, maar fiscaal en energietechnisch "
                "bepaalt niet het menselijk verblijfsklimaat het energieprofiel — wél het productieproces (groei of rekenkracht). "
                "Daarom trekt RVO in de inleiding van Hoofdstuk 3 een keiharde grens: tuinbouwkassen, daglichtloze teeltruimten, "
                "datacenters, serverruimten en proceswerktuigen op voertuigen vallen expliciet onder Categorie B (Processen)."
            ),
            "clientSignals": [
                '"We bouwen een nieuw datacenter met adiabatische koeling — pakketcode 210000 of 310000 dus?" → Fout! Datacenters en serverruimten vallen onder Cat. B (Processen): check 220219 (vrije koeling) en 320000/420000 (TVT 5–15 jaar)!',
                '"Onze klant zet energiezuinige LED-groeibelichting en schermen in een nieuwe tuinbouwkas; dat zoeken we in Cat. A" → Fout spoor! Tuinbouwkassen en daglichtloze teeltruimten zijn Cat. B (codes 220403, 220503, 220304)!',
                '"We hebben een energiezuinige betonmixer of mobiele houtversnipperaar op een vrachtwagenchassis" → Let op Cat. B vs. Cat. C: als een bedrijfsmiddel op een transportmiddel wordt ingezet voor productiewerkzaamheden is het Cat. B (geen vervoer van A naar B)!',
                '"De nieuwe koeling in ons datacenter heeft een terugverdientijd van 18 jaar op RVO-normprijzen" → Waarschuwing bij generiek 320000/420000! In Cat. B is de maximale TVT 15 jaar (niet 25 jaar zoals in Cat. A)!',
                '"We bouwen een groot glastuinbouw- of datacentercomplex met ook een inpandig kantoorgedeelte van 900 m²" → Splits het gebouw in functies: het kantoorgebouwdeel hoort in Cat. A; de teelt- of servervloer hoort in Cat. B!',
                '"Onze serverkoeling bespaart enorm maar heeft een TVT van 7 jaar en hoge restwarmte voor het buurbedrijf" → Check naast EIA (Cat. B) direct of bij grote CO2-besparing met TVT > 5 jaar ook VEKI (Module 67) speelt!'
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Datacenter vrije koeling & restwarmte (Cat. B)",
                    "title": "Vrije koeling van bestaande serverruimten / datacenterhal (code 220219 + 320000)",
                    "sector": "IT / Cloud & Datacenters (BV, 25,8% Vpb)",
                    "investment": "€220.000 vrije koelingsinstallatie (buitenlucht-/waterzijdige vrije koeling conform 220219, PUE-reductie 1,55 → 1,28)",
                    "calculation": "Gemeld als Cat. B procesinvestering onder specifieke code 220219 (geen TVT-cap nodig): €220.000 × 40% EIA = €88.000 aftrek × 25,8% Vpb",
                    "outcome": "€22.704 netto Vpb-voordeel; had de adviseur gezocht onder Cat. A (210801/310000), dan was de datacentereis gemist of fout getoetst."
                },
                {
                    "label": "Casus B · Daglichtloze teeltruimte (Vertical Farm) vs. TVT-grens 15 jaar",
                    "title": "Klimaat- en warmteterugwinsysteem in daglichtloze vertical farm (geen gebouw)",
                    "sector": "Agrarisch / Hightech Teelt (BV, 25,8% Vpb)",
                    "investment": "€165.000 maatwerk-luchtbehandelingssysteem met vocht-/warmtehergebruik (niet specifiek omschreven)",
                    "calculation": "Wordt in Cat. B beoordeeld op branche-standaard onder 420000 (TVT-eis 5–15 jaar!). Besparing: 80.000 kWh/jr × €0,21 = €16.800/jr → TVT = 9,82 jaar (binnen 5–15 jaar; had dit 17 jaar geweest, dan paste 410000 niet maar viel het af onder 420000!)",
                    "outcome": "Goedgekeurd onder Cat. B (420000): €66.000 aftrek → €17.028 netto Vpb-voordeel."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Fatale valkuil",
                    "title": "Kassen, datacenters of teeltruimten onder Cat. A-codes (210000, 210403, 310000) melden",
                    "risk": "De inleiding van Hoofdstuk 3 sluit deze functies uit van gebouwcodes: een kas of datacenter heeft geen EP-U energielabel volgens Cat. A en valt niet onder 310000/410000.",
                    "recovery": "Als binnen 3 maanden na bestelling ontdekt wordt dat onder Cat. A is aangemeld, direct de melding corrigeren/intrekken en opnieuw indienen op de juiste Cat. B-code."
                },
                {
                    "rank": "#2 Veelgemaakte fout",
                    "title": "TVT-grens van 25 jaar uit Cat. A toepassen op maatwerk in Cat. B (max 15 jaar!)",
                    "risk": "Onder 310000/410000 (gebouwen) is de maximum TVT 25 jaar, maar onder 320000/420000 (processen) is de bovengrens slechts 15 jaar! Een berekening van 18 jaar TVT wordt onder 320000/420000 afgewezen.",
                    "recovery": "Toets bij datacenters en kassen altijd eerst op specifieke 22xxxx-codes (die hebben geen 15-jaar TVT-plafond!) voordat je naar 320000/420000 grijpt."
                },
                {
                    "rank": "#3 Dossier- en auditrisico",
                    "title": "Transportfunctie (Cat. C) verwarren met productiemiddel op voertuig (Cat. B)",
                    "risk": "Een apparaat dat op een vrachtwagen is gemonteerd voor productiewerkzaamheden ter plaatse (zoals een mobiele menger, pomp of houtversnipperaar) is géén transportmiddel (Cat. C) maar een procesinvestering (Cat. B).",
                    "recovery": "Splits bij mobiele werkmachines in de offerte duidelijk het voertuigchassis (indien Cat. C-kwalificerend) en de opgebouwde procesinstallatie (Cat. B)."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Voer de Cat. A vs. B vs. C-functietoets uit",
                    "detail": "Check of het project een tuinbouwkas, daglichtloze teeltruimte, datacenter, serverruimte of productiewerktuig op een voertuig betreft → direct labelen als Cat. B."
                },
                {
                    "step": "2. Splits gemengde bedrijfspanden op hoofdfunctie",
                    "detail": "Bij een datacenter of kas met aangebouwd kantoor of kantine: zet de procesvloer op Cat. B-codes en alleen het echte utiliteitskantoor op Cat. A."
                },
                {
                    "step": "3. Kies specifieke Cat. B-code (22xxxx) boven generiek 320000/420000",
                    "detail": "Zoek eerst naar 220219 (vrije koeling server/datacenter), 220304/220403/220503 (kassen) of 221103; gebruik 320k/420k alleen bij TVT 5–15 jaar."
                },
                {
                    "step": "4. Check samenloop VEKI (>5 jr TVT) voor industriële/IT-warmtehergebruik",
                    "detail": "Heeft een datacenter of procesinvestering >5 jaar TVT en hoge CO2-reductie (zoals restwarmte-uitkoppeling), leg dan ook VEKI 2026 (Module 67) ernaast."
                }
            ],
            "nlBestPractice": (
                "Stel bij iedere nieuwe IT-, agrarische of industriebriefing als eerste standaardvraag: 'Gaat de energie naar een "
                "menselijk verblijfsklimaat (Cat. A), naar een productie-/server-/teeltproces (Cat. B) of naar het verplaatsen "
                "van A naar B (Cat. C)?' — één vinkje voorkomt direct verkeerde codes en onjuiste TVT-grenzen."
            ),
            "stackingLinks": [
                {"label": "Industriële WTW, warmtewisselaars & restwarmtebenutting (Cat. B)", "relation": "Vervolgstap", "targetModuleId": 13},
                {"label": "Glastuinbouw & Agrarisch Cat. B (schermen, ontvochtiging, LED)", "relation": "Vervolgstap", "targetModuleId": 15},
                {"label": "VEKI 2026 naast Cat. B bij procesprojecten met TVT > 5 jaar", "relation": "Combineren", "targetModuleId": 67}
            ]
        },
        "scenes": [
            {
                "title": "1. De Grote Grens in Hoofdstuk 3: Gebouwen vs. Processen",
                "durationSec": 75,
                "citation": "Brochure EIA – Energielijst 2026, Hoofdstuk 3 Inleiding",
                "spokenText": (
                    "Welkom bij het derde spoor van dit curriculum: Categorie B, Processen. Eén zin in de inleiding van Hoofdstuk drie "
                    "van de Energielijst verrast bijna elke junior adviseur. Daar staat namelijk zwart-op-wit: investeringen in "
                    "bedrijfsmiddelen ten behoeve van tuinbouwkassen, daglichtloze teeltruimten, datacenters en serverruimten vallen "
                    "onder Categorie B Processen — expliciet níet onder Categorie A Bedrijfsgebouwen. Ook een productiewerktuig op een "
                    "vrachtwagen valt in Categorie B."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Waarom Kassen, Teeltruimten & Datacenters onder Cat. B vallen",
                    "subheading": "Functie bepaalt de categorie — niet hoe het bouwwerk er van buiten uitziet",
                    "items": [
                        {"label": "Tuinbouwkassen", "value": "Categorie B", "note": "Schermen, kas-ontvochtiging & groeibelichting (nooit Cat. A!)", "tone": "success"},
                        {"label": "Daglichtloze teeltruimte", "value": "Categorie B", "note": "Vertical farms, champignoncellen & meerlaagse kweekcellen", "tone": "info"},
                        {"label": "Datacenters & Servers", "value": "Categorie B", "note": "O.a. code 220219 (vrije koeling server/bestaande datacenters)", "tone": "primary"},
                        {"label": "Werk op transportmiddel", "value": "Cat. B (géén Cat. C)", "note": "Alleen vervoer van A naar B = Cat. C; productie op voertuig = Cat. B", "tone": "warning"}
                    ],
                    "callout": "Gevolg van deze afbakening: voor kassen en datacenters bestaan geen gebouwcodes zoals 210000, 210403 of 310000!"
                }
            },
            {
                "title": "2. Gevolgen voor Codes, TVT-Bandbreedte (5–15 jaar) & Gemengde Panden",
                "durationSec": 80,
                "citation": "RVO Milieu- en Energielijst 2026, Codes 320000, 420000 & 220219",
                "spokenText": (
                    "Wat zijn de praktische gevolgen als een project in Categorie B zit in plaats van Categorie A? Ten eerste mis je "
                    "specifieke procescodes als je alleen in tweehonderdtienduizend zoekt. Ten tweede is bij een generieke "
                    "maatwerkcode het speelveld strenger: bij gebouwen mag de terugverdientijd oplopen tot vijfentwintig jaar, maar "
                    "bij processen — codes driehonderdtwintigduizend en vierhonderdtwintigduizend — ligt de bovengrens op vijftien "
                    "jaar! En bij een gemengd pand met een kantoorgedeelte moet je de kosten netjes splitsen."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Verschillen tussen Cat. A (Gebouwen) en Cat. B (Processen)",
                    "subheading": "Waarom de afbakening direct doorwerkt in codekeuze en rekenregels",
                    "items": [
                        {"label": "Specifieke codereeks", "value": "22xxxx (i.p.v. 21xxxx)", "note": "Bijv. 220219 serverkoeling, 220403 schermen, 221103 warmtepomp", "tone": "primary"},
                        {"label": "Generieke TVT-grens", "value": "Max 15 jaar (i.p.v. 25)", "note": "320000 & 420000 eisen TVT tussen 5 en 15 jaar op RVO-normprijzen", "tone": "warning"},
                        {"label": "Gemengde panden", "value": "Functiesplitsing", "note": "Inpandig kantoor/kantine → Cat. A; datacenter/kasvloer → Cat. B", "tone": "info"},
                        {"label": "Pakket 210000/EP-U", "value": "Uitgesloten voor proces", "note": "Kassen en datacenters krijgen geen EP-U labelsprong onder 210000", "tone": "error"}
                    ],
                    "callout": "Let op bij 420000 (nieuwe processen, zoals een nieuwe vertical farm): je rekent t.o.v. het branchegemiddeld energiegebruik!"
                }
            },
            {
                "title": "3. Datacenters, Serverruimten & Agrarische Teeltcellen herkennen",
                "durationSec": 75,
                "citation": "RVO Milieu- en Energielijst 2026, Code 220219 & Categorie B",
                "spokenText": (
                    "Herken de praktijksignalen voor Categorie B direct in klantgesprekken. Belt een IT-bedrijf over de koeling van "
                    "een serverruimte? Kijk direct naar code twee-twee-nul-twee-negentien voor vrije koeling van serverruimten of "
                    "bestaande datacenters, en naar koel- en WTW-codes voor restwarmtebenutting richting het nabijgelegen kantoor. "
                    "En gaat het om een teler die zonder daglicht sla of aardbeien kweekt onder LED-lampen in een geïsoleerde hal? "
                    "Dat is een daglichtloze teeltruimte in Categorie B!"
                ),
                "slide": {
                    "type": "signals",
                    "heading": "4 Herkenningssignalen: Dit is Categorie B, géén Categorie A!",
                    "subheading": "Zet klanten vanaf minuut één op het juiste fiscale spoor",
                    "items": [
                        {"label": "\"Koeling van onze serverruimte\"", "value": "Code 220219 (Cat. B)", "note": "Vrije koeling serverruimte / bestaand datacenter (geen gebouw-LBK)", "tone": "primary"},
                        {"label": "\"Vertical farm in oude loods\"", "value": "Daglichtloze teeltruimte", "note": "Valt onder Cat. B (o.a. 220503 bij vervanging of 420000 bij nieuw)", "tone": "info"},
                        {"label": "\"Betonpomp op vrachtwagen\"", "value": "Cat. B (proces)", "note": "Productiemiddel op voertuig = Cat. B; chassis voor A-naar-B = Cat. C", "tone": "warning"},
                        {"label": "\"TVT = 7 jr + veel CO2-winst\"", "value": "Check ook VEKI (67)", "note": "Bij hoge investering & TVT > 5 jr in industrie/IT kan VEKI vooraf lonen", "tone": "success"}
                    ],
                    "callout": "Let bij 220219 goed op: nieuwe datacenters hebben specifieke PUE-/vrije-koelingseisen, terwijl 220219 specifiek 'bestaande datacenters' of 'serverruimten' noemt!"
                }
            },
            {
                "title": "4. Rekenvoorbeeld: €220k Datacenter-koeling & €165k Vertical Farm",
                "durationSec": 75,
                "citation": "RVO Milieu- en Energielijst 2026, Codes 220219 & 420000",
                "spokenText": (
                    "Bekijk hoe de rekensom uitvalt in Categorie B. Een IT-ondernemer investeert tweehonderdtwintigduizend euro in "
                    "vrije koeling voor een bestaand datacenter onder code twee-twee-nul-twee-negentien. Omdat dit een specifieke "
                    "procescode is, is geen terugverdientijdtoets nodig en levert dit tweeëntwintigduizend zevenhonderdvier euro netto "
                    "Vpb-voordeel op. In casus B bouwt een agrarische ondernemer een daglichtloze teeltruimte met maatwerk-luchtbehandeling "
                    "van honderdvijfenzestigduizend euro: negen komma acht jaar TVT past binnen vijf tot vijftien jaar!"
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Rekenvoorbeeld Categorie B: Datacenter (220219) & Vertical Farm (420000)",
                    "subheading": "Specifieke code zonder TVT-limiet versus generieke procescode (5–15 jaar)",
                    "items": [
                        {"label": "Casus A · Datacenter 220219", "value": "€220.000 investering", "note": "Vrije koeling serverruimte/bestaand datacenter; PUE 1,55 → 1,28", "tone": "primary"},
                        {"label": "Casus A · Netto Vpb-voordeel", "value": "€22.704 netto", "note": "40% × €220.000 = €88.000 aftrek × 25,8% Vpb (plus evt. KIA)", "tone": "success"},
                        {"label": "Casus B · Vertical Farm 420k", "value": "€165.000 · TVT 9,82 jr", "note": "80.000 kWh × €0,21 = €16.800/jr → binnen 5–15 jr (geen 25 jr!)", "tone": "info"},
                        {"label": "Casus B · Netto Vpb-opbrengst", "value": "€17.028 netto", "note": "40% × €165.000 × 25,8% Vpb-tarief", "tone": "neutral"}
                    ],
                    "callout": "Had Casus B een TVT van 18 jaar gehad, dan was de investering onder 420000 (max 15 jaar) afgewezen!"
                }
            },
            {
                "title": "5. Top-3 Afbakeningsvalkuilen tussen Cat. A, B en C",
                "durationSec": 75,
                "citation": "Brochure EIA 2026, Hoofdstuk 3; RVO Praktijk",
                "spokenText": (
                    "Drie klassieke fouten rond deze afbakening moet je meteen uitbannen. Op één: een kas of datacenter aanmelden onder "
                    "gebouwcode tweehonderdtienduizend of driehonderdtienduizend en zo de specifieke procescodes en regels missen. Op twee: "
                    "voor maatwerk in een proceshal rekenen met de gebouwnorm van vijfentwintig jaar terwijl Categorie B al bij vijftien jaar "
                    "stopt. En op drie: de volledige waarde van een bedrijfswagen inclusief een opgezet proceswerktuig onder één "
                    "transportcode proberen te schuiven."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Fouten bij de Categorie A / B / C-Afbakening",
                    "subheading": "Waarom verkeerd rubriceren leidt tot gemiste codes of afwijzing",
                    "items": [
                        {"label": "#1 Kas/Datacenter in Cat. A", "value": "Verkeerde hoofdcategorie", "note": "Kassen, teeltruimten en datacenters horen wettelijk in Cat. B!", "tone": "error"},
                        {"label": "#2 TVT 16–25 jaar in Cat. B", "value": "Overschrijdt 15-jr cap", "note": "320000 & 420000 kappen TVT af op 15 jaar (niet 25 jaar zoals 310k)", "tone": "warning"},
                        {"label": "#3 Opbouw ≠ Transport (Cat. C)", "value": "Splits chassis vs. proces", "note": "Productiewerkzaamheden op voertuig zijn Cat. B (vervoer A→B = Cat. C)", "tone": "warning"}
                    ],
                    "callout": "Let bij grote datacenters en kassen ook op: isolatie van een nieuw datacentercasco of een nieuwe kas is uitgesloten van 210403."
                }
            },
            {
                "title": "6. Categorie-Beslisboom & Vervolgmodules Processen",
                "durationSec": 70,
                "citation": "Subvention Advieskader Categorie B Processen",
                "spokenText": (
                    "Gebruik voortaan vier vaste stappen bij iedere niet-standaard bedrijfsruimte. Check eerst de hoofdfunctie: verblijf, "
                    "proces of vervoer. Splits gemengde panden netjes tussen het kantoor en de datacenter- of teeltvloer. Kies in "
                    "Categorie B altijd eerst de specifieke code boven generiek driehonderdtwintigduizend, en kijk bij terugverdientijden "
                    "boven vijf jaar meteen of VEKI ernaast past. In module dertien duiken we in industriële warmteterugwinning!"
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Categorie-Beslisboom (Cat. A vs. B vs. C)",
                    "subheading": "Direct de juiste hoofdcategorie en vervolgroute kiezen",
                    "items": [
                        {"label": "Stap 1 · Functietoets", "value": "Verblijf / Proces / Vervoer", "note": "Kassen, teeltruimten, datacenters & serverruimten = altijd Cat. B", "tone": "primary"},
                        {"label": "Stap 2 · Pand splitsen", "value": "Kantoor A vs. Vloer B", "note": "Alleen aparte utiliteitskantoren in Cat. A; productievloer in Cat. B", "tone": "info"},
                        {"label": "Stap 3 · Specifiek → 320k/420k", "value": "TVT 5–15 jr bij maatwerk", "note": "Check 220219/220403/220503 vóór 320000/420000 (bovengrens 15 jaar!)", "tone": "warning"},
                        {"label": "Stap 4 · VEKI-koppeling (67)", "value": "Bij TVT > 5 jr & CO2", "note": "Vervolg: Module 13 (WTW), Module 15 (Tuinbouw) & Module 67 (VEKI)", "tone": "success"}
                    ],
                    "callout": "In de volgende drie modules behandelen we de drie zwaarste Cat. B-pijlers: WTW, proceselektrificatie en glastuinbouw."
                }
            }
        ],
        "quiz": [
            {
                "question": "Een hightech teler investeert €350.000 in klimaatbeheersing en lichtsystemen in een volledig afgesloten, daglichtloze vertical farm binnen een oud bedrijfspand. In welke categorie van de Energielijst 2026 vallen deze bedrijfsmiddelen?",
                "options": [
                    "Categorie A (Bedrijfsgebouwen), omdat de teeltruimte in een bestaand bedrijfspand ligt.",
                    "Categorie B (Processen), omdat bedrijfsmiddelen voor tuinbouwkassen, daglichtloze teeltruimten, datacenters en serverruimten expliciet onder Categorie B vallen.",
                    "Categorie F (Energietransitie).",
                    "Categorie G (Energieadvies)."
                ],
                "correct": 1,
                "explanation": "De inleiding van Hoofdstuk 3 van de Energielijst 2026 bepaalt expliciet dat investeringen in bedrijfsmiddelen voor tuinbouwkassen, daglichtloze teeltruimten, datacenters en serverruimten onder Categorie B 'Processen' vallen.",
                "citation": "Brochure EIA – Energielijst 2026, Hoofdstuk 3 Inleiding"
            },
            {
                "question": "Een nieuwe serverruimte van een softwarebedrijf wordt voorzien van een vrij-koelingssysteem (€85.000, niet omschreven als kantoor-LBK). Onder welke code en categorie zoekt de adviseur primair?",
                "options": [
                    "Code 210801 (LBK in bestaande gebouwen, Categorie A).",
                    "Code 220219 (Vrije koeling van serverruimten of bestaande datacenters, Categorie B).",
                    "Code 210000 (Pakketmelding bedrijfsgebouwen, Categorie A).",
                    "Code 230101 (Categorie C)."
                ],
                "correct": 1,
                "explanation": "Serverruimten vallen onder Categorie B Processen; RVO heeft hiervoor specifieke code 220219 ('Vrije koeling van serverruimten of bestaande datacenters') opgenomen.",
                "citation": "RVO Milieu- en Energielijst 2026, Categorie B & code 220219"
            },
            {
                "question": "Een datacenter onderzoekt een maatwerkinvestering (niet specifiek op de Energielijst) met een berekende terugverdientijd van 19 jaar op de vaste RVO-normprijzen. De adviseur meldt dit aan onder code 320000. Wat gebeurt er?",
                "options": [
                    "Goedgekeurd, want voor gebouwen en datacenters geldt een maximum TVT van 25 jaar.",
                    "Afgewezen, want bij generieke procescodes (320000 en 420000) bedraagt de maximale toegestane terugverdientijd 15 jaar (in plaats van 25 jaar bij gebouwcodes 310000/410000).",
                    "Goedgekeurd tegen een lager aftrekpercentage van 20%.",
                    "Automatisch omgezet naar code 310000 door RVO."
                ],
                "correct": 1,
                "explanation": "Voor de generieke procescodes 320000 en 420000 geldt in 2026 een TVT-bandbreedte van 5 tot 15 jaar — scherper dan de 5 tot 25 jaar van gebouwcodes 310000/410000.",
                "citation": "RVO Milieu- en Energielijst 2026, codes 310000 & 320000"
            },
            {
                "question": "Een loonbedrijf koopt een zware houtversnipperaar met elektrische hulpaandrijving die permanent is gemonteerd op een vrachtwagen. Voor de opgebouwde versnipperingsmachine zelf moet worden bepaald of het Categorie B of C is. Wat is juist?",
                "options": [
                    "Categorie C (Transportmiddelen), omdat alles wat op wielen rijdt transport is.",
                    "Categorie B (Processen), omdat de opbouw op een transportmiddel wordt ingezet voor productiewerkzaamheden en niet voor vervoer van A naar B.",
                    "Categorie A (Bedrijfsgebouwen).",
                    "Uitgesloten omdat mobiele machines nooit EIA krijgen."
                ],
                "correct": 1,
                "explanation": "Volgens de afbakeningsregel in Hoofdstuk 3 is sprake van Categorie C bij vervoer van A naar B; wordt een bedrijfsmiddel op een transportmiddel ingezet voor productiewerkzaamheden, dan is dit Categorie B (Processen).",
                "citation": "Brochure EIA – Energielijst 2026, Hoofdstuk 3 Inleiding"
            },
            {
                "question": "Een datacentercampus bouwt een nieuw blok met daarin 3.500 m² servervloer én een fysiek gescheiden kantoorgebouwdeel van 800 m² waar HR+++ glas (Ug = 0,6) wordt geplaatst. Hoe moet de adviseur de verdeling tussen Categorie A en B aanpakken?",
                "options": [
                    "Alles verplicht onder Categorie B, waardoor het HR+++ kantoorglas wegvalt.",
                    "Functies splitsen: het HR+++ glas voor de echte kantoorfunctie valt onder Cat. A (210402), terwijl de serverkoeling en IT-procesinstallaties in de serverhal onder Cat. B vallen.",
                    "Alles onder pakketcode 210000 omdat er één hoofdaannemer is.",
                    "Beide delen als transportmiddel aanmerken."
                ],
                "correct": 1,
                "explanation": "Bij gemengde complexen worden utiliteitsbouwdelen (het kantoor voor menselijk verblijf) onder Categorie A beoordeeld en de specifieke datacenter-/procesinvesteringen onder Categorie B.",
                "citation": "Brochure EIA 2026, Hoofdstuk 3 Inleiding"
            },
            {
                "question": "Een industrieel procesbedrijf overweegt een bewezen warmtepomp-/elektrificatieproject met een investering van €1,5 miljoen en een terugverdientijd van 8 jaar. Welke extra regeling naast EIA moet de adviseur vóór het tekenen van de opdracht onderzoeken?",
                "options": [
                    "DUMAVA 2026",
                    "VEKI 2026 (Versnelde Klimaatinvesteringen Industrie, voor bewezen CO2-investeringen met TVT > 5 jaar)",
                    "MIT Haalbaarheid",
                    "SCE Coöperatieve Energieopwekking"
                ],
                "correct": 1,
                "explanation": "Voor bewezen technieken in de industrie (en datacenters/processen) met een terugverdientijd > 5 jaar biedt VEKI 2026 een forse directe cash-subsidie (30–50% + mkb-opslag over meerkosten) mits vóór opdrachtverstrekking aangevraagd.",
                "citation": "RVO Handleiding VEKI 2026 & Brochure EIA 2026 §1.4"
            }
        ],
        "onePager": [
            {"title": "1. De 4 Cat. B-Functies", "body": "Tuinbouwkassen, daglichtloze teeltruimten, datacenters en serverruimten vallen wettelijk in Categorie B (Processen), géén Cat. A."},
            {"title": "2. Proces op Voertuig ≠ Cat. C", "body": "Vervoer van A naar B = Cat. C; een bedrijfsmiddel op een voertuig voor productiewerkzaamheden = Cat. B."},
            {"title": "3. TVT-Grens 5–15 Jaar", "body": "Generieke procescodes 320000 en 420000 hebben een max TVT van 15 jaar (strenger dan 25 jaar bij gebouwen 310000/410000)."},
            {"title": "4. Geen 210000/EP-U voor Kassen", "body": "Pakketmelding 210000/210001 (labelsprong) is niet toepasbaar op kassen, teeltruimten of datacenters."},
            {"title": "5. Datacenters: Code 220219", "body": "Vrije koeling van serverruimten of bestaande datacenters heeft een eigen specifieke Cat. B-code zonder 15-jaar TVT-plafond."},
            {"title": "6. Gemengde Panden Splitsen", "body": "Scheid echte kantoor-/verblijfsfuncties (Cat. A) zuiver van teelt-, kas- of datacenterprocessen (Cat. B) in begroting en offerte."},
            {"title": "7. Nieuw vs. Bestaand Proces", "body": "Vervanging = 320000 (historisch verbruik); capaciteitsuitbreiding / nieuw proces = 420000 (branchestandaard)."},
            {"title": "8. Check VEKI bij TVT > 5 Jr", "body": "Heeft een proces- of datacenterproject >5 jaar TVT en veel CO2-winst? Toets vóór ondertekening altijd eerst VEKI (Module 67)."}
        ]
    }
])

MODULES.extend([
    {
        "id": 13,
        "code": "Module 13",
        "scheme": "EIA",
        "track": "Cat. B · Processen (Deel 1)",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Industriële Warmteterugwinning (WTW), Warmtewisselaars & Restwarmtebenutting",
        "durationSec": 460,
        "durationLabel": "7:40",
        "estManualReadMin": 65,
        "teams": ["Industrie", "Agrarisch", "Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026, Codes 210803, 221102, 220216, 260405, 320000 & 420000; Wijzigingen 2026",
        "legalBasis": "Uitvoeringsregeling EIA 2001 (Energielijst 2026), Cat. A, B & F; Art. 3.42 Wet IB 2001",
        "context": {
            "policyWhy": (
                "In de Nederlandse industrie en agro-food gaat tot een derde van alle ingekochte aardgasenergie verloren via hete "
                "rookgassen, condenswater, koelinstallaties en drooglucht. De Energielijst 2026 beloont zowel directe "
                "proces-warmteterugwinning (o.a. warmtewisselaars onder 320000/420000 en melkkoelings-WTW 220216) als "
                "bron-uitkoppeling voor gebouwen (210803), opslag van overtollige warmte (260405) en elektriciteitsopwekking uit restwarmte (221102)."
            ),
            "clientSignals": [
                '"We plaatsen een grote platenwarmtewisselaar om heet waswater uit onze ververij terug te winnen" → Geen losse universele [W]-code: reken generieke procescode 320000 (TVT 5–15 jaar op RVO-normprijzen)!',
                '"We koppelen de restwarmte van onze bakkerij-ovens of smederij af om het naastgelegen bedrijfspand te verwarmen" → Check specifieke code 210803 [W]: ≥70% afvalwarmte (evt. + duurzame warmte), maar zonder het afgiftenet!',
                '"We gebruiken een warmtewisselaar op de condensor van onze vriesinstallatie om warm water te maken" → Let op 210803 vs. 220212! Afvalwarmte uit koel- en vriesinstallaties is uitgesloten onder 210803, maar mag wél als onderdeel binnen koelcode 220212!',
                '"We zetten restwarmte van 140°C via een ORC of Kalinacyclus om in eigen elektriciteit" → Check 221102 (Cat. B Processen): in 2026 is de Kalinacyclus bij duurzame energie geschrapt, maar in Categorie B Processen behouden!',
                '"Onze fabriek slaat industriële restwarmte seizoensgebonden op in een groot buffervat van 220 m³" → Alarm §1.3! Warmtebuffers >150 m³ zijn uitgesloten tenzij opgenomen in een specifieke code zoals 260405 (opslag overtollige warmte)!',
                '"Een nieuwe warmtewisselaar op een nieuw proces verdient zich volgens ons eigen gastief in 4 jaar terug" → Toets altijd met de RVO-tabel 2026 (bij >10M Nm³ = €0,62/Nm³) én vergelijk bij TVT >5 jaar ook met VEKI (Module 67)!'
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Afvalwarmte-uitkoppeling (210803) + Warmteopslag (260405)",
                    "title": "Restwarmtetransport vanaf industriële bakovens naar lokaal bedrijfsgebouwennet",
                    "sector": "Voedingsindustrie (BV, 25,8% Vpb)",
                    "investment": "€145.000 bronswarmtewisselaar + geïsoleerde transportleiding + overdrachtswisselaar (210803; excl. €45k afgiftenet in kantoor) + €65.000 bufferopslag (260405)",
                    "calculation": "Afgiftenetten (radiatoren/vloerverwarming) komen onder 210803 niet in aanmerking. Wel: €145.000 (210803, ≥70% afvalwarmte) + €65.000 (260405) = €210.000 × 40% × 25,8%",
                    "outcome": "€21.672 netto Vpb-voordeel; had men het €45k-afgiftenet mee-gemeld onder 210803, dan was dit bij RVO geschrapt."
                },
                {
                    "label": "Casus B · Proces-WTW onder generieke code 320000 (TVT 5–15 jaar)",
                    "title": "Rookgascondensor & damp-warmtewisselaar op bestaande poedercoat-droogoven",
                    "sector": "Metaaloppervlaktebehandeling (inkoop 420.000 Nm³ gas/jr → RVO-prijs €0,83/Nm³)",
                    "investment": "€190.000 totale projectkosten (rvs-warmtewisselaar, rookgaskanaal-aanpassing en regelkleppen)",
                    "calculation": "Besparing 36.000 Nm³/jr × €0,83 = €29.880/jr → TVT = €190.000 / €29.880 = 6,36 jaar (tussen 5 en 15 jaar voor 320000!). 40% × €190.000 × 25,8%",
                    "outcome": "€19.608 netto Vpb-voordeel; onder de RVO-tabel bleef de TVT netjes boven 5,0 jaar (waar veel projecten bij te hoog gasverbruik onderuit zakken!)."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Fatale valkuil",
                    "title": "Restwarmte uit koel-/vriesinstallaties of gebouw-afgiftenetten melden onder 210803",
                    "risk": "Code 210803 sluit zowel afgiftenetten als systemen die afvalwarmte uit koel- of vriesinstallaties benutten expliciet uit. Ook moet minstens 70% van de energie-inhoud aantoonbaar afvalwarmte (of + duurzame warmte) zijn.",
                    "recovery": "Meld WTW op een koel-/vriesinstallatie als onderdeel binnen koelcode 220212/220223 (of via procescode 320000 indien aanpassingen buiten de koelinstallatie plaatsvinden en TVT 5–15 jr is)."
                },
                {
                    "rank": "#2 Veelgemaakte fout",
                    "title": "Warmtebuffer > 150 m³ onder generieke code 320000 of 210803 meenemen",
                    "risk": "In §1.3 van de Brochure EIA 2026 staat dat warmtebuffers groter dan 150 m³ uitgesloten zijn, tenzij expliciet opgenomen in een specifieke code (zoals opslag overtollige warmte 260405 of 251300).",
                    "recovery": "Zet grootschalige restwarmteopslag (>150 m³) nooit in 320000 maar toets vóór melding op code 260405 (Cat. F Energietransitie)."
                },
                {
                    "rank": "#3 Dossier- en auditrisico",
                    "title": "Kalinacyclus bij duurzame opwek melden of gasbesparing overschatten (> 5 jr eis)",
                    "risk": "In 2026 is de Kalinacyclus bij duurzame energie geschrapt en alleen nog onder procescode 221102 toegestaan. Bij generieke proces-WTW (320000) leidt te optimistische besparing tot TVT < 5 jaar → afwijzing!",
                    "recovery": "Onderbouw besparingen in 320000 conservatief en realistisch met procesmetingen en reken altijd exact met RVO's 2026 gas-/elektra-prijstabel."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Identificeer bron, afnemer & temperatuurniveau van restwarmte",
                    "detail": "Stel vast of het gaat om proces-naar-proces (320000/420000), proces-naar-gebouw (210803), melkkoeling (220216), koel-WTW (220212) of ORC/Kalina (221102)."
                },
                {
                    "step": "2. Controleer de 70%-grens en uitsluitingen (koelbron & afgiftenet)",
                    "detail": "Toets bij 210803 dat ≥70% uit kwalificerende afvalwarmte komt (geen koel-/vriesbron) en haal radiatoren/vloerverwarming uit de aanvraag."
                },
                {
                    "step": "3. Check bufferinhoud (>150 m³) en voer RVO-TVT berekening (5–15 jr) uit",
                    "detail": "Plaats grote restwarmtebuffers onder 260405 en toets generieke warmtewisselaars onder 320000/420000 aan de 5–15 jaar TVT-bandbreedte."
                },
                {
                    "step": "4. Vergelijk met VEKI 2026 (TVT > 5 jr) & DEI+ bij restwarmteprojecten",
                    "detail": "Voor omvangrijke industriële restwarmtekoppelingen met lange TVT (>5 jr) altijd vóór bestelling VEKI (Module 67) doorrekenen."
                }
            ],
            "nlBestPractice": (
                "Vraag bij iedere industriële warmtewisselaar-offerte meteen het P&ID-schema (Process & Instrumentation Diagram) op: "
                "daarop zie je in 10 seconden waar de warmte vandaan komt (proces vs. koeling), waar het afgiftenet begint en "
                "of er een buffervat groter dan 150 m³ tussen zit."
            ),
            "stackingLinks": [
                {"label": "Industriële warmtepompen om restwarmte op te waarderen (221103)", "relation": "Combineren", "targetModuleId": 14},
                {"label": "Koelinstallaties met externe WTW (code 220212)", "relation": "Combineren", "targetModuleId": 11},
                {"label": "VEKI 2026: grote industriële restwarmteprojecten (TVT > 5 jaar)", "relation": "Alternatief", "targetModuleId": 67}
            ]
        },
        "scenes": [
            {
                "title": "1. Waarom Industriële WTW in 2026 Vier Aparte Routes kent",
                "durationSec": 75,
                "citation": "Brochure EIA 2026, Codes 210803, 221102, 260405 & 320000",
                "spokenText": (
                    "In fabrieken verdwijnt ontzettend veel kostbare energie via schoorstenen, koeltorens en heet proceswater. "
                    "Toch bestaat er op de Energielijst niet één simpele verzamelcode 'warmtewisselaar'. Je moet scherp kiezen uit "
                    "vier routes: proces-naar-gebouw via afvalwarmtecode twee-één-nul-achthonderd-drie, elektriciteit opwekken uit "
                    "restwarmte via ORC of Kalina onder twee-twee-één-één-nul-twee, bufferopslag onder twee-zes-nul-vier-nul-vijf, "
                    "of proces-op-proces via generieke code driehonderdtwintigduizend."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "De 4 EIA-Routes voor Warmteterugwinning & Restwarmte (2026)",
                    "subheading": "Bron, bestemming en techniek bepalen de juiste code",
                    "items": [
                        {"label": "210803 · Afvalwarmte gebouw", "value": "≥ 70% afvalwarmte", "note": "Bronwisselaar + leiding + overdracht (excl. afgiftenet & koelbron)", "tone": "primary"},
                        {"label": "320000 / 420000 · Proces-WTW", "value": "TVT 5 – 15 jaar", "note": "Rookgascondensors & proceswisselaars op RVO-normprijzen", "tone": "info"},
                        {"label": "221102 · ORC / Kalinacyclus", "value": "Stroom uit warmte", "note": "2026: Kalina verviel elders, maar bleef behouden in Cat. B Processen!", "tone": "success"},
                        {"label": "260405 · Overtollige warmte", "value": "Seizoens-/dagopslag", "note": "Ook voor grotere buffers >150 m³ en restwarmte-WKO", "tone": "warning"}
                    ],
                    "callout": "Check bij warmtebuffers altijd §1.3: vaten > 150 m³ zijn uitgesloten tenzij opgenomen in een specifieke code (zoals 260405)!"
                }
            },
            {
                "title": "2. Specifieke Eisen: 210803 (Afvalwarmte) & Melkkoel-WTW (220216)",
                "durationSec": 80,
                "citation": "RVO.nl/milieu-en-energielijst-2026/210803 & 220216; Wijzigingen 2026",
                "spokenText": (
                    "Let bij code twee-één-nul-achthonderd-drie op drie strenge voorwaarden. Ten minste zeventig procent van de energie-inhoud "
                    "moet bestaan uit afvalwarmte — eventueel aangevuld met duurzame warmte. Afvalwarmte afkomstig uit een koel- of "
                    "vriesinstallatie is expliciet uitgesloten van deze code, en ook het afgiftenet in het gebouw zelf telt niet mee. "
                    "Bij veehouders heb je daarnaast code twee-twee-nul-twee-zestien voor melkkoeling met voorkoeler en "
                    "warmtewisselaar, waarbij in tweeduizend zesentwintig nieuw ook een koudebuffer meekomt."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Fijnmazige Eisen bij 210803, 220216 & ORC/Kalina (221102)",
                    "subheading": "Waar RVO op afkeurt als de kleine lettertjes worden overgeslagen",
                    "items": [
                        {"label": "210803 · 70%-criterium", "value": "Min. 70% restwarmte", "note": "Eventueel i.c.m. duurzame warmte; fossiele bijstook max 30%", "tone": "primary"},
                        {"label": "210803 · Uitsluitingen", "value": "Geen koeling / afgiftenet", "note": "Koel-/vrieswarmte hoort in 220212; radiatoren/vloerleiding zijn uitgesloten", "tone": "error"},
                        {"label": "220216 · Melkkoeling (2026)", "value": "WTW + Koudebuffer", "note": "Melkvoorkoeler + condensor-WTW + 2026 nieuw: koudebuffer (excl. tank/pomp)", "tone": "success"},
                        {"label": "221102 · ORC / Kalina", "value": "Alleen in Cat. B", "note": "Restwarmte omzetten in mechanische energie / elektriciteit", "tone": "info"}
                    ],
                    "callout": "Gebruik je de teruggewonnen warmte uit een industriële warmtewisselaar om op te waarderen naar hogere T? Combineer dan met code 221103!"
                }
            },
            {
                "title": "3. Signalen uit de Industrie & Landbouw",
                "durationSec": 75,
                "citation": "Subvention Industrieadvies; Energielijst 2026",
                "spokenText": (
                    "In fabrieksbezoeken herken je WTW-kansen direct aan stoompluimen, hete koelwaterafvoer of warme drooglucht. "
                    "Zegt een technisch manager: we zetten een rookgascondensor op een stoomketel of we winnen warmte terug uit "
                    "spoelwater, dan toets je direct generieke procescode driehonderdtwintigduizend op de vijf-tot-vijftienjaar "
                    "terugverdientijd. En als de directie meldt dat het systeem zich met hun dure piekstroom al in drie jaar terugverdient, "
                    "check dan direct met RVO's verplichte vaste normprijzen: die vallen vaak lager uit, waardoor de TVT boven vijf jaar klimt!"
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Praktijksignalen bij Industriële Warmteterugwinning",
                    "subheading": "Wanneer proces-WTW wél en níet binnen de RVO-grenzen past",
                    "items": [
                        {"label": "\"Rookgascondensor / spui-WTW\"", "value": "Toets 320000 (5–15 jr)", "note": "Reken met RVO-normgasprijs (€0,62–€1,16/Nm³) over 12+ mnd basis", "tone": "primary"},
                        {"label": "\"Eigen contract = 3,5 jr TVT\"", "value": "Check RVO-prijstabel!", "note": "Bij grootverbruik (1–10M Nm³) rekent RVO met €0,72/Nm³ → vaak >5 jr!", "tone": "success"},
                        {"label": "\"Warmte uit koelcentrale\"", "value": "Niet 210803 → 220212", "note": "Neem WTW op in koelcode 220212 (warmte benut buiten koelgrens)", "tone": "warning"},
                        {"label": "\"Buffervat van 220 m³\"", "value": "Code 260405 nodig", "note": "Zonder specifieke code zijn buffers >150 m³ wettelijk uitgesloten (§1.3)", "tone": "error"}
                    ],
                    "callout": "Let op: bij omvangrijke restwarmtenetten (> €500k en TVT > 5 jr) altijd vóór opdracht checken of VEKI 2026 meer oplevert!"
                }
            },
            {
                "title": "4. Rekenvoorbeeld: €210k Afvalwarmte-project & €190k Rookgas-WTW",
                "durationSec": 80,
                "citation": "RVO Milieu- en Energielijst 2026, Codes 210803, 260405 & 320000",
                "spokenText": (
                    "Bekijk de twee cijfervoorbeelden naast elkaar. In casus A koppelt een voedingsmiddelenbedrijf warmte van "
                    "bakovens uit naar een gebouw via tweehonderdtienduizend euro aan warmtewisselaar, transportleiding en bufferopslag "
                    "onder tweehonderdachtduizend-drie en tweehonderdzestigduizend-vierhonderdvijf. Het afgiftenet van vijfenveertigduizend "
                    "euro laten we buiten de melding, waarmee eenentwintigduizend zeshonderdtweeënzeventig euro netto Vpb wordt veiliggesteld. "
                    "In casus B scoort de poedercoat-WTW zes komma vier jaar TVT: negentienduizend zeshonderdacht euro netto."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Casusberekening: Restwarmte-uitkoppeling & Proces-WTW",
                    "subheading": "Zuivere grondslagsplitsing en TVT-toetsing op RVO-tarieven 2026",
                    "items": [
                        {"label": "Casus A · 210803 + 260405", "value": "€145k + €65k = €210k", "note": "Excl. €45k kantoor-afgiftenet (uitgesloten onder 210803)", "tone": "primary"},
                        {"label": "Casus A · Netto Vpb-voordeel", "value": "€21.672 netto", "note": "40% × €210.000 = €84.000 aftrek tegen 25,8% Vpb", "tone": "success"},
                        {"label": "Casus B · Droogoven-WTW 320k", "value": "€190.000 · TVT 6,36 jr", "note": "36.000 Nm³ × €0,83 (170k–1M schijf) = €29.880/jr → binnen 5–15 jr", "tone": "info"},
                        {"label": "Casus B · Netto Vpb-opbrengst", "value": "€19.608 netto", "note": "40% × €190.000 × 25,8% Vpb-tarief", "tone": "neutral"}
                    ],
                    "callout": "Als Casus B een nieuwe productielijn was geweest (uitbreiding capaciteit), dan geldt code 420000 met branchegemiddelde!"
                }
            },
            {
                "title": "5. Top-3 Valkuilen bij Warmtewisselaars & Restwarmte",
                "durationSec": 75,
                "citation": "Brochure EIA 2026, §1.3 & Codes 210803, 221102, 320000",
                "spokenText": (
                    "Pas op voor deze drie typische fouten bij industriële warmteterugwinning. Op één: afvalwarmte van een koel- "
                    "of vriescentrale óf gebouw-radiatoren meeclaimen onder tweehonderdachtduizend-drie — beide zijn daar expliciet "
                    "verboden. Op twee: een buffervat boven honderdvijftig kuub op een gewone WTW-melding zetten zonder naar "
                    "code twee-zes-nul-vier-nul-vijf te kijken. En op drie: de terugverdientijd van proces-WTW fout berekenen of "
                    "onder de vijf jaar laten duiken."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Valkuilen bij Industriële WTW & Restwarmte",
                    "subheading": "Waar RVO en Belastingdienst bij grote warmteprojecten op corrigeren",
                    "items": [
                        {"label": "#1 Koelwarmte/afgiftenet in 210803", "value": "Expliciet uitgesloten", "note": "Koeling-WTW hoort in 220212; vloerverwarming/radiatoren buiten 210803", "tone": "error"},
                        {"label": "#2 Warmtebuffer > 150 m³", "value": "Algemene uitsluiting §1.3", "note": "Alleen subsidiabel indien in specifieke code genoemd (bijv. 260405)", "tone": "warning"},
                        {"label": "#3 TVT < 5 jaar of > 15 jaar (320k)", "value": "Buiten bandbreedte", "note": "Gebruik RVO-staffel 2026; TVT <5 jr wordt als EML afgewezen", "tone": "warning"}
                    ],
                    "callout": "Let bij melkkoeling (220216) ook op: de melkkoeltank en melkpomp zelf komen niet in aanmerking, alleen de WTW- en bufferdelen!"
                }
            },
            {
                "title": "6. Adviesworkflow & Doorstart naar Proceselektrificatie",
                "durationSec": 75,
                "citation": "Subvention Industrieproces EIA 2026",
                "spokenText": (
                    "Werk elk restwarmteproject altijd af via vier heldere stappen. Breng eerst op het P&ID-schema de warmtebron en "
                    "de bestemming scherp in beeld. Check daarna de zeventigprocent-eis en haal koelbronnen en afgiftenetten uit "
                    "eventuele afvalwarmte-aanvragen. Controleer ten derde eventuele grote buffers en toets bij maatwerkwisselaars "
                    "de vijf-tot-vijftienjaar terugverdientijd. En check tot slot altijd VEKI. In module veertien gaan we naar "
                    "industriële warmtepompen en proceselektrificatie!"
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Restwarmte- & WTW-Workflow (Cat. B)",
                    "subheading": "Van P&ID-analyse tot optimale combinatie met warmtepompen en VEKI",
                    "items": [
                        {"label": "Stap 1 · Bron & Bestemming", "value": "P&ID-schema checken", "note": "Scheid 210803 (naar gebouw), 220212 (koel-WTW), 220216 & 320000", "tone": "primary"},
                        {"label": "Stap 2 · 70%-eis & Uitsluiting", "value": "Geen afgiftenet", "note": "Schrap radiatoren, vloerverwarming & melkpomp uit grondslag", "tone": "info"},
                        {"label": "Stap 3 · Buffer & TVT 5–15 jr", "value": "≤150 m³ of 260405", "note": "Reken maatwerk-WTW door met 2026 RVO-prijstabel (max 15 jaar)", "tone": "warning"},
                        {"label": "Stap 4 · Opwaarderen / VEKI", "value": "221103 & Module 67", "note": "Vervolg: Module 14 (Proceselektrificatie) & Module 67 (VEKI 2026)", "tone": "success"}
                    ],
                    "callout": "Restwarmte onder 50°C kan vaak pas nuttig worden gemaakt met een industriële warmtepomp — zie direct Module 14!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Een metaalgieterij koppelt restwarmte van haar smeltovens uit via een warmtewisselaar en een geïsoleerde transportleiding naar het eigen kantoorgebouw (100% gedekt door afvalwarmte). Tot de investering behoren: bronswarmtewisselaar (€55.000), transportleiding (€45.000), overdrachtswisselaar (€25.000) en nieuwe radiatoren/vloerverwarming in het kantoor (€40.000). Wat komt onder code 210803 in aanmerking?",
                "options": [
                    "De volledige €165.000.",
                    "€125.000 (bronswarmtewisselaar, transportleiding en overdrachtswisselaar); afgiftenetten in het gebouw komen onder code 210803 niet in aanmerking.",
                    "Alleen €55.000 voor de bronswarmtewisselaar.",
                    "€0, omdat fabrieksovens nooit onder 210803 vallen."
                ],
                "correct": 1,
                "explanation": "Code 210803 [W] dekt de warmtewisselaar bij de bron, transportleiding en overdrachtswisselaar naar het afgiftenet (mits ≥70% afvalwarmte/duurzaam), maar sluit het afgiftenet zelf uit.",
                "citation": "RVO Milieu- en Energielijst 2026, code 210803"
            },
            {
                "question": "Een vleesverwerker plaatst een warmtewisselaar op de ammoniak-koelinstallatie om met die restwarmte kantoorruimten te verwarmen en wil dit melden onder code 210803. Wat is juist?",
                "options": [
                    "Dat is de standaardroute onder code 210803.",
                    "Uitgesloten onder 210803: systemen die gebruik maken van afvalwarmte afkomstig van koel- en vriesinstallaties komen onder code 210803 niet in aanmerking (check koelcode 220212).",
                    "Alleen toegestaan voor de eerste €25.000.",
                    "Wel toegestaan als de koelinstallatie halogeenvrij is."
                ],
                "correct": 1,
                "explanation": "Code 210803 vermeldt letterlijk: 'Systemen die gebruik maken van afvalwarmte afkomstig van koel- en vriesinstallaties komen niet in aanmerking.' WTW bij koelinstallaties hoort binnen code 220212.",
                "citation": "RVO Milieu- en Energielijst 2026, code 210803"
            },
            {
                "question": "Een groot industrieel bedrijf bouwt naast de fabriek een ongekoppelde stalen warmwaterbuffer van 200 m³ voor een maatwerk-WTW onder generieke code 320000. Wat bepaalt de Brochure EIA 2026 over de omvang van warmtebuffers?",
                "options": [
                    "Alle buffers tot 500 m³ vallen automatisch onder 320000.",
                    "Kosten voor een warmtebuffer groter dan 150 m³ zijn uitgesloten van EIA, tenzij de buffer is opgenomen in een specifiek omschreven bedrijfsmiddel (zoals 260405).",
                    "Alleen kunststof buffers >150 m³ zijn uitgesloten.",
                    "Buffers >150 m³ krijgen 20% aftrek."
                ],
                "correct": 1,
                "explanation": "Hoofdstuk 1 (§1.3) van de Brochure EIA 2026 sluit warmtebuffers/restwarmteopslagvaten > 150 m³ uit, tenzij expliciet opgenomen in een specifiek omschreven bedrijfsmiddel (bijv. 260405).",
                "citation": "Brochure EIA 2026, §1.3 (Uitgesloten kosten)"
            },
            {
                "question": "Wat veranderde er in 2026 voor de Kalinacyclus (restwarmte naar mechanische energie/elektriciteit) op de Energielijst?",
                "options": [
                    "De Kalinacyclus werd in heel de Energielijst volledig geschrapt.",
                    "De Kalinacyclus verviel bij duurzame energie, maar bleef onder Categorie B (Processen, code 221102) behouden voor investeringen in industriële processen.",
                    "Alleen de ORC werd geschrapt terwijl Kalina uitgebreid werd naar gebouwen.",
                    "De Kalinacyclus ging over naar MIA\\Vamil."
                ],
                "correct": 1,
                "explanation": "Volgens RVO Wijzigingen Energielijst 2026 is de Kalinacyclus vervallen bij duurzame energie, maar nog wel terug te vinden onder code 221102 bij investeringen in processen (Categorie B).",
                "citation": "RVO Wijzigingen Energielijst 2026 & code 221102"
            },
            {
                "question": "Een melkveehouder investeert €32.000 in een energie-efficiënte melkvoorkoeler, warmtewisselaar tussen compressor en condensor, buffervat én een nieuwe koudebuffer voor lokale zonne-energie-opslag (code 220216), plus €45.000 voor een nieuwe melkkoeltank en melkpomp. Wat komt in aanmerking onder code 220216?",
                "options": [
                    "De volledige €77.000.",
                    "€32.000 (voorkoeler, warmtewisselaar, buffervat en de in 2026 nieuwe koudebuffer); de koelmachine/tank en de melkpomp zelf komen onder 220216 niet in aanmerking.",
                    "Alleen €45.000.",
                    "€0, want koudebuffers zijn in 2026 geschrapt."
                ],
                "correct": 1,
                "explanation": "Code 220216 dekt de melkvoorkoeler, WTW, buffervat en sinds 2026 nieuw ook de koudebuffer, maar de toelichting sluit de koelmachine en de melkpomp zelf (en installaties in de woning) expliciet uit.",
                "citation": "RVO Milieu- en Energielijst 2026, code 220216 & Wijzigingen 2026"
            },
            {
                "question": "Een chemisch bedrijf (jaarlijkse gasinkoop 5.000.000 Nm³ → RVO-normprijs €0,72/Nm³) investeert €270.000 in een maatwerk rookgaswarmtewisselaar (code 320000) die jaarlijks 40.000 Nm³ aardgas bespaart. Wordt de TVT-eis voor code 320000 gehaald?",
                "options": [
                    "Nee, want bij 5 mln Nm³ is de gasprijs €1,16/Nm³, waardoor TVT 5,8 jaar wordt.",
                    "Ja: 40.000 × €0,72 = €28.800/jr → TVT = €270.000 / €28.800 = 9,38 jaar (keurig tussen 5 en 15 jaar).",
                    "Nee, want onder 320000 geldt maximaal 7 jaar TVT.",
                    "Alleen als er ook stroom bespaard wordt."
                ],
                "correct": 1,
                "explanation": "In schijf 3 van de RVO-tabel (1 mln tot 10 mln Nm³/jaar) geldt €0,72/Nm³. De besparing is €28.800/jaar en de TVT is 9,38 jaar, keurig binnen de bandbreedte van 5–15 jaar van code 320000.",
                "citation": "RVO Milieu- en Energielijst 2026, code 320000"
            }
        ],
        "onePager": [
            {"title": "1. Vier Cat. B WTW-Routes", "body": "210803 (afvalwarmte naar gebouw), 320000/420000 (proces-WTW), 221102 (ORC/Kalina in proces) en 260405 (opslag overtollige warmte)."},
            {"title": "2. Code 210803 Eisen", "body": "Minimaal 70% afvalwarmte (+ evt. duurzame warmte). Bronwisselaar, leiding & overdrachtswisselaar; géén afgiftenetten en géén koel-/vriesbron!"},
            {"title": "3. Proces-WTW (320000/420000)", "body": "Maatwerkwisselaars (rookgascondensors, damp-/water-WTW) vereisen TVT tussen 5 en 15 jaar op vaste RVO-normprijzen 2026."},
            {"title": "4. Warmtebuffer > 150 m³", "body": "Buffers boven 150 m³ zijn onder §1.3 uitgesloten tenzij ondergebracht in een specifieke code zoals 260405 (opslag overtollige warmte)."},
            {"title": "5. ORC & Kalinacyclus 221102", "body": "Kalina verviel in 2026 bij duurzame energie maar bleef onder code 221102 wél behouden voor industriële processen (Cat. B)."},
            {"title": "6. Melkkoeling 220216 (2026)", "body": "Melkvoorkoeler + condensor-WTW + nieuw in 2026 koudebuffer; koelmachine/tank, melkpomp en woningdelen zijn uitgesloten."},
            {"title": "7. Koeling-WTW hoort in 220212", "body": "Warmteterugwinning op een koel-/vriesinstallatie moet binnen 220212 worden gemeld (verdamperontdooiing telt niet als WTW!)."},
            {"title": "8. P&ID & VEKI-Check", "body": "Gebruik altijd het P&ID-schema bij intake en toets bij grote restwarmteprojecten met TVT > 5 jaar ook VEKI 2026 vóór opdracht."}
        ]
    },
    {
        "id": 14,
        "code": "Module 14",
        "scheme": "EIA",
        "track": "Cat. B · Processen (Deel 1)",
        "level": "Verdieping",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Industriële Warmtepompen, Elektrische Boilers & Proceselektrificatie",
        "durationSec": 485,
        "durationLabel": "8:05",
        "estManualReadMin": 75,
        "teams": ["Industrie", "Agrarisch", "Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026, Codes 221103, 260301, 251300d & 270101; Wijzigingen Energielijst 2026",
        "legalBasis": "Uitvoeringsregeling EIA 2001 (Energielijst 2026), Cat. B, D & F; Art. 3.42 Wet IB 2001",
        "context": {
            "policyWhy": (
                "Elektrificatie van industriële warmte en droogprocessen vervangt aardgas direct door duurzame of flexibele stroom, "
                "en helpt bovendien om elektriciteitsoverschotten op het net op te vangen. In 2026 scherpt RVO het verschil scherp aan: "
                "industriële warmtepompen (221103), Power-to-heat e-boilers ≥100 kWe mét deelmarkt-optimalisatie (260301), kleine "
                "geïsoleerde e-boilers 200–1.000L (251300d) en nieuw in 2026 hybride ovens ≥200 kWe (270101) — terwijl een gewone "
                "elektrische weerstandsboiler zonder marktkoppeling volledig buiten de boot valt."
            ),
            "clientSignals": [
                '"We willen een standaard elektrische tapwaterboiler van 500 liter kopen ter vervanging van een kleine gasketel" → Check 251300d (nieuw 2026)! Alleen voor conversie van lokaal duurzaam opgewekte stroom naar warmte, met wandisolatie R ≥ 4 m²K/W (200–1.000 L); zónder duurzame opwek of markt valt hij af!',
                '"We plaatsen een grote e-boiler van 500 kWe om processtoom te maken op momenten met negatieve stroomprijzen" → Check code 260301 (Power-to-heat): ≥100 kWe én verplichte optimalisatiesoftware gekoppeld aan elektrische deelmarkten!',
                '"Onze industriële warmtepomp (221103) heeft een forse verzwaring van de netaansluiting nodig" → Goed nieuws! Onder 221103 komt ook de ' + "'noodzakelijke aanpassing van de elektriciteitsaansluiting'" + ' in aanmerking!',
                '"We schakelen met onze grote droogoven deels over op elektriciteit en houden nog één gasbrander als hybride piek" → Nieuw in 2026! Code 270101b ondersteunt nu ook hybride elektrische (droog)ovens of tunnels met ≥ 200 kWe elektrisch vermogen!',
                '"Onze 221103-warmtepomp koelt eigenlijk continu de hal en warmt bijproducten op — hij regelt op de koelvraag" → Alarm! Toelichting 221103: een installatie die altijd op de koelvraag regelt of ontvochtigt is géén warmtepomp (check 220212)!',
                '"We elektrificeren onze fabriek en investeren €2,2 miljoen met een terugverdientijd van 8 jaar" → Toets naast EIA direct VEKI 2026 (Module 67) vóór je tekent; 30–50% cash + mkb-opslag én evt. EIA op het restant!'
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Power-to-heat e-boiler (260301) + Industriële Warmtepomp (221103)",
                    "title": "600 kWe marktkoppelbare e-boiler en 450 kW halogeenvrije warmtepomp incl. trafo-aanpassing",
                    "sector": "Zuivel- & Drankenindustrie (BV, 25,8% Vpb)",
                    "investment": "€340.000 Power-to-heat e-boiler (600 kWe incl. optimalisatiesoftware onbalans-/EPEX-markt + buffer) + €480.000 proceswarmtepomp (221103, incl. €55k verzwaring aansluiting)",
                    "calculation": "Beide installaties voldoen volledig (≥100 kWe + deelmarktkoppeling bij 260301; halogeenvrij + proceswarmtevraag bij 221103). Totaal €820.000 × 40% × 25,8%",
                    "outcome": "€84.624 netto Vpb-voordeel; had het project TVT > 5 jaar op een nóg hogere investering gehad, dan was VEKI + restant-EIA vóór bestelling nog voordeliger geweest."
                },
                {
                    "label": "Casus B · Hybride droogoven (270101b nieuw 2026) vs. Afgewezen tapwaterboiler",
                    "title": "Ombouw bakkerij-/coating-droogtunnel naar 280 kWe hybride oven vs. reguliere 300L e-boiler",
                    "sector": "Industriële coating / Bakkerij (BV, 25,8% Vpb)",
                    "investment": "€410.000 hybride droogtunnel (280 kWe elektrisch + gaspiekmodule) en €6.500 gewone 300L elektrische tapwaterboiler zonder PV-sturing of marktkoppeling (R = 2,0 m²K/W)",
                    "calculation": "Hybride oven ≥200 kW past onder nieuw 2026-artikel 270101b (€410.000 × 40% × 25,8% = €42.312 Vpb). De losse tapwaterboiler valt af onder zowel 260301 (geen marktkoppeling) als 251300d (R < 4 m²K/W & geen hernieuwbare sturing).",
                    "outcome": "€42.312 netto Vpb op hybride oven; voorkom afkeuring door de €6.500 tapwaterboiler weg te laten of te vervangen door een 211102 warmtepompboiler!"
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Fatale valkuil",
                    "title": "Gewone elektrische boiler (zonder deelmarktkoppeling of R ≥ 4 PV-opslag) melden",
                    "risk": "RVO wijst reguliere elektrische weerstandsboilers (COP ≈ 1) zonder marktsoftware onverbiddelijk af omdat het simpelweg inefficiënte netbelasting is. Code 260301 eist ≥100 kWe + marktsoftware; 251300d eist 200–1.000L, R ≥ 4 m²K/W en hernieuwbare bron.",
                    "recovery": "Na orderbevestiging van een gewone tapwaterboiler is EIA niet te herstellen (beter vóór bestelling een halogeenvrije warmtepompboiler 211102 COP ≥ 3,0 of een R ≥ 4 PV-gekoppelde boiler kiezen)."
                },
                {
                    "rank": "#2 Veelgemaakte fout",
                    "title": "Installatie geregeld op koelvraag melden als warmtepomp 221103",
                    "risk": "De toelichting bij code 221103 stelt scherp: een installatie die altijd geregeld wordt op de koelvraag of als luchtontvochtiger dient, wordt níet als warmtepomp beoordeeld (maximaal als koelinstallatie 220212 onder strengere eisen).",
                    "recovery": "Check de regelstrategie in de besturingsomschrijving: is de primaire regeling warmtevraag (of gecombineerd met koelcode 220212 / kasontvochtiging 220304)? Kies direct de juiste code."
                },
                {
                    "rank": "#3 Dossier- en auditrisico",
                    "title": "VEKI 2026 vergeten vóór tekenen bij kapitaalintensieve proceselektrificatie",
                    "risk": "Grote industriële warmtepompen, e-boilers en hybride ovens hebben door het gas/stroomprijsverschil vaak een TVT > 5 jaar. Direct bestellen voor EIA betekent €0 VEKI (30–50% cash + mkb-opslag) terwijl VEKI juist vóór opdracht moet!",
                    "recovery": "Na ondertekening vervalt VEKI definitief. Bouw daarom voor alle industriële elektrificatie > €100.000 verplicht een VEKI-poortcheck in vóór bestelling."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Toets het soort warmte-opwekker & regelstrategie",
                    "detail": "Onderscheid warmtepomp 221103 (warmtevraag leidend, halogeenvrij), Power-to-heat 260301 (≥100 kWe + marktsoftware), kleine e-boiler 251300d (200–1.000L, R ≥ 4) en hybride oven 270101b (≥200 kWe)."
                },
                {
                    "step": "2. Voer verplichte VEKI-check (>5 jaar TVT) uit vóór ondertekening",
                    "detail": "Reken bij industriële elektrificatie eerst door of VEKI 2026 (30–50% + 10/20% mkb-opslag) haalbaar is en dien VEKI altijd in vóór de eerste verplichting."
                },
                {
                    "step": "3. Controleer bijkomende netaansluiting & halogeenvrije eisen",
                    "detail": "Breng onder 221103 en 270101 ook eventueel noodzakelijke aanpassingen aan de elektriciteitsaansluiting in kaart als die in de code genoemd zijn."
                },
                {
                    "step": "4. Archiveer marktcontract / PV-koppeling & koudemiddelattest",
                    "detail": "Bewaar bij 260301 de beschrijving van de deelmarkt-optimalisatiesoftware (EPEX/onbalans/FCR) en bij 221103 het halogeenvrije datasheet."
                }
            ],
            "nlBestPractice": (
                "Stel bij iedere industriële elektrificatieaanvraag een 'Elektrificatie-Kansenmatrix' op vóórdat de fabriek bestelt: "
                "zet de cash-route VEKI (TVT > 5 jaar) naast EIA over het restant, controleer of netverzwaringskosten in code 221103/270101 "
                "meelopen en check altijd of een e-boiler echte deelmarktkoppeling heeft."
            ),
            "stackingLinks": [
                {"label": "VEKI 2026: bewezen industriële CO2-investeringen (TVT > 5 jaar)", "relation": "Combineren", "targetModuleId": 67},
                {"label": "Gebouwwarmtepompen (Cat. A, 211103/211106/211107) afbakenen", "relation": "Alternatief", "targetModuleId": 8},
                {"label": "Industriële WTW als warmtebron vóór de warmtepomp (Module 13)", "relation": "Combineren", "targetModuleId": 13}
            ]
        },
        "scenes": [
            {
                "title": "1. Proceselektrificatie 2026: Warmtepompen, E-Boilers & Hybride Ovens",
                "durationSec": 80,
                "citation": "Brochure EIA 2026, Codes 221103, 260301, 251300d & 270101",
                "spokenText": (
                    "De industrie stapt in hoog tempo over van aardgas op elektriciteit. In tweeduizend zesentwintig zie je dat heel "
                    "duidelijk terug op de Energielijst met vier specifieke speerpunten: industriële warmtepompen onder code "
                    "twee-twee-één-één-nul-drie, grote elektrische Power-to-heat boilers vanaf honderd kilowatt onder code "
                    "twee-zes-nul-drie-nul-één, een gloednieuwe kleine geïsoleerde e-boiler voor duurzame stroomopslag onder "
                    "twee-vijf-één-drie-nul-nul, én nieuw dit jaar: hybride droogovens vanaf tweehonderd kilowatt elektrisch."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "4 Hoofdcodes voor Industriële Proceselektrificatie (2026)",
                    "subheading": "Van hoge-temperatuur warmtepomp tot hybride droogtunnel",
                    "items": [
                        {"label": "221103 · Proceswarmtepomp", "value": "Halogeenvrij", "note": "Compressie of ab-/adsorptie; incl. netaansluiting & kas-afgiftenet", "tone": "primary"},
                        {"label": "260301 · Power-to-heat", "value": "≥ 100 kWe + Markt", "note": "Elektrische boiler + optimalisatiesoftware op elektrische deelmarkt", "tone": "info"},
                        {"label": "251300d · Kleine e-boiler (NIEUW)", "value": "200–1.000L · R ≥ 4", "note": "Conversie lokaal duurzaam opgewekte stroom (wandisolatie R ≥ 4 m²K/W)", "tone": "success"},
                        {"label": "270101b · Hybride oven (NIEUW)", "value": "≥ 200 kWe elektrisch", "note": "Hybride (droog)oven/(droog)tunnel + aanpassing elektriciteitsaansluiting", "tone": "warning"}
                    ],
                    "callout": "Nieuw in 2026 ook verruimd: ombouw van bestaande mobiele werktuigen op fossiele brandstof naar elektrische aandrijving!"
                }
            },
            {
                "title": "2. De Keiharde Scheidslijn bij Elektrische Boilers & Warmtepompen",
                "durationSec": 85,
                "citation": "RVO.nl/milieu-en-energielijst-2026/260301, 251300 & 221103",
                "spokenText": (
                    "Pas ontzettend goed op met elektrische boilers, want die leiden vaak tot discussie met RVO. Een simpele elektrische "
                    "tapwaterboiler of een procesboiler die alleen maar op aanvraag stroom uit het net trekt, wordt onder Power-to-heat "
                    "twee-zes-nul-drie-nul-één afgewezen. Je móét optimalisatiesoftware hebben die automatisch schakelt op een "
                    "elektrische deelmarkt, zoals EPEX of onbalans. En bij industriële warmtepompen onder twee-twee-één-één-nul-drie "
                    "geldt: regelt hij altijd op de koelvraag, dan is het géén warmtepomp maar eventueel een koelinstallatie."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Afbakeningsregels: E-Boilers (260301 / 251300d) & Warmtepomp (221103)",
                    "subheading": "Waarom gewone weerstandsboilers en koelgeregelde machines afvallen",
                    "items": [
                        {"label": "Marktkoppeling 260301", "value": "EPEX / Onbalans / FCR", "note": "Software moet automatisch in-/uitschakelen op overtollige duurzame stroom", "tone": "primary"},
                        {"label": "Geen net-tapwaterboiler", "value": "Uitgesloten!", "note": "Alleen kleine PV-gekoppelde boiler (200–1.000L, R≥4) past in 251300d", "tone": "error"},
                        {"label": "Warmtepomp 221103 regeldoel", "value": "Warmtevraag leidend", "note": "Altijd geregeld op koelvraag of ontvochtiging = geen warmtepomp (zie 220212)", "tone": "warning"},
                        {"label": "Netverzwaring inbegrepen", "value": "Eventueel subsidiabel", "note": "Noodzakelijke aanpassing elektriciteitsaansluiting mag mee in 221103 & 270101", "tone": "success"}
                    ],
                    "callout": "Let bij 221103 ook op tuinbouwkassen: een laagtemperatuur-afgiftenet in een kas dat hoofdzakelijk door de WP wordt gevoed, telt wél mee!"
                }
            },
            {
                "title": "3. Proceselektrificatie vs. VEKI 2026: Cash vóór Fiscaal!",
                "durationSec": 80,
                "citation": "RVO Handleiding VEKI 2026 & Brochure EIA 2026 §1.4",
                "spokenText": (
                    "Bij grote industriële elektrificatie mag je nooit alleen naar EIA kijken. Omdat elektriciteit per energie-eenheid "
                    "vaak duurder is dan aardgas, hebben industriële warmtepompen, hybride ovens en e-boilers regelmatig een "
                    "terugverdientijd van méér dan vijf jaar. Dat maakt ze goud waard voor VEKI tweeduizend zesentwintig, waar dertig "
                    "tot vijftig procent directe cash-subsidie plus mkb-opslag klaarligt! Maar let op: VEKI moet vóór de handtekening "
                    "ingediend worden, en over het ongesubsidieerde restant toets je vervolgens pas op EIA."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "Beslissignalen bij Industriële Elektrificatie & VEKI-Samenloop",
                    "subheading": "Altijd de volgorde VEKI (vooraf) → Opdracht → Restant-EIA (achteraf) checken",
                    "items": [
                        {"label": "TVT > 5 jaar & niet-EML", "value": "VEKI 2026 eerst!", "note": "30–50% cash + 10/20% mkb-opslag; aanvragen strikt vóór bestelling", "tone": "success"},
                        {"label": "Al besteld? Geen paniek", "value": "EIA binnen 3 maanden", "note": "VEKI is dan vervallen, maar 40% EIA redt nog ~10,3% netto Vpb", "tone": "primary"},
                        {"label": "Nieuwe netverzwaring nodig", "value": "Check code-tekst", "note": "Bij 221103 en 270101 meenemen; check wel of verzwaring 'noodzakelijk' is", "tone": "info"},
                        {"label": "Waterstof-elektrolyse?", "value": "Aparte uitsluiting §1.4", "note": "Samenloop met OWE / waterstof-elektrolysesubsidies is verboden", "tone": "error"}
                    ],
                    "callout": "Vergeet nooit: een definitieve VEKI-investeringssubsidie wordt eerst in mindering gebracht vóór je over het restant EIA berekent!"
                }
            },
            {
                "title": "4. Rekenvoorbeeld: €820k Power-to-Heat + WP vs. €410k Hybride Oven",
                "durationSec": 80,
                "citation": "RVO Milieu- en Energielijst 2026, Codes 260301, 221103 & 270101",
                "spokenText": (
                    "Kijk hoe deze projecten uitpakken in de cijfers. In casus A investeert een zuivelfabriek driehonderdveertigduizend "
                    "euro in een zeshonderd-kilowatt marktkoppelbare e-boiler en vierhonderdtachtigduizend euro in een halogeenvrije "
                    "proceswarmtepomp inclusief vijfenvijftigduizend euro netverzwaring. Samen levert dat vierentachtigduizend "
                    "zeshonderdvierentwintig euro netto Vpb op. In casus B pakt een coatingbedrijf met de nieuwe tweeduizend "
                    "zesentwintig-code voor hybride droogtunnels ruim tweeënveertigduizend euro netto voordeel — maar een gewone "
                    "tapwaterboiler valt eruit."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Casusberekening: Power-to-Heat, Warmtepomp & Hybride Droogtunnel",
                    "subheading": "Waarom netaansluiting en marktsoftware grote invloed hebben",
                    "items": [
                        {"label": "Casus A · 600 kWe 260301", "value": "€340.000 grondslag", "note": "E-boiler + marktsoftware EPEX/onbalans + thermisch buffervat", "tone": "info"},
                        {"label": "Casus A · 450 kW 221103 + net", "value": "€480.000 grondslag", "note": "Incl. €55k noodzakelijke aanpassing elektriciteitsaansluiting → €84.624 Vpb totaal", "tone": "success"},
                        {"label": "Casus B · 280 kWe Hybride 270101b", "value": "€410.000 (NIEUW 2026)", "note": "Minimaal 200 kWe gehaald → €42.312 netto Vpb-voordeel", "tone": "primary"},
                        {"label": "Casus B · 300L Tapwaterboiler", "value": "€0 (Afgewezen)", "note": "Geen marktkoppeling (260301) en R < 4 / geen PV (251300d)", "tone": "error"}
                    ],
                    "callout": "Had Casus B voor tapwater een halogeenvrije warmtepompboiler (211102, COP ≥ 3,0) gekozen, dan was wél 40% EIA behouden!"
                }
            },
            {
                "title": "5. Top-3 Valkuilen bij Industriële Warmtepompen & Elektrificatie",
                "durationSec": 80,
                "citation": "Brochure EIA 2026, §1.4 & Codes 221103, 260301, 270101",
                "spokenText": (
                    "Pas op voor deze drie valkuilen bij industriële elektrificatie. Op één: een standaard elektrische boiler aanmelden "
                    "zonder deelmarktkoppeling of zonder vier-punts wandisolatie en duurzame opwek. Op twee: een warmtepomp onder "
                    "twee-twee-één-één-nul-drie indienen terwijl de besturing continu op de koelvraag stuurt. En op drie: de klant "
                    "een miljoenenorder voor een elektrische stoomboiler of hybride oven laten tekenen zonder vooraf VEKI tweeduizend "
                    "zesentwintig te toetsen, waardoor honderdduizenden euro's cash-subsidie wegvloeien."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Valkuilen bij Elektrische Boilers & Proceswarmtepompen",
                    "subheading": "Technische eisen en gemiste cash-subsidies voorkomen",
                    "items": [
                        {"label": "#1 E-boiler zonder markt / R≥4", "value": "Wordt afgewezen", "note": "260301 eist ≥100 kWe + deelmarktsoftware; 251300d eist PV + R≥4 (200–1.000L)", "tone": "error"},
                        {"label": "#2 Koelvraag-sturing bij 221103", "value": "Geen warmtepomp", "note": "Koelgeregelde machines vallen niet onder 221103 (check 220212)", "tone": "warning"},
                        {"label": "#3 Tekenen zonder VEKI-toets", "value": "Cash-verlies!", "note": "Bij TVT > 5 jr eerst VEKI indienen vóór opdracht; restant naar EIA", "tone": "error"}
                    ],
                    "callout": "Check ook bij netcongestie: een e-boiler + batterij kan soms ook via Energiebalancering (Cat. E, e.g. 260101) — zie EIA Deel 2!"
                }
            },
            {
                "title": "6. Elektrificatie-Checklist & Doorstart naar Glastuinbouw",
                "durationSec": 80,
                "citation": "Subvention Industrieproces Elektrificatie 2026",
                "spokenText": (
                    "Gebruik bij ieder elektrificatieproject vier vaste checkpunten. Bepaal eerst de exacte code: warmtepomp "
                    "twee-twee-één-één-nul-drie, Power-to-heat twee-zes-nul-drie-nul-één, geïsoleerde boiler of de nieuwe "
                    "hybride-ovencode. Toets vóór ondertekening áltijd VEKI als de terugverdientijd boven vijf jaar komt. Neem "
                    "noodzakelijke netverzwaringskosten mee waar de code dat toestaat, en documenteer software- en "
                    "koudemiddelbewijzen. In de laatste module van dit deel pakken we glastuinbouw en agrarisch onder Categorie B!"
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Elektrificatie-Protocol (Cat. B & F)",
                    "subheading": "Optimale combinatie van VEKI vooraf en EIA op hardware + netaansluiting",
                    "items": [
                        {"label": "Stap 1 · Code & Besturing", "value": "221103 / 260301 / 270101b", "note": "Check warmtevraagsturing (WP), ≥100 kWe markt (e-boiler) & ≥200 kWe (oven)", "tone": "primary"},
                        {"label": "Stap 2 · VEKI vóór tekenen (67)", "value": "Bij TVT > 5 jaar", "note": "Dien VEKI in vóór koopcontract; bereken restant-EIA over ongedekt deel", "tone": "success"},
                        {"label": "Stap 3 · Netverzwaring mee", "value": "Indien noodzakelijk", "note": "Neem trafo-/aansluitingskosten mee onder 221103 of 270101b", "tone": "info"},
                        {"label": "Stap 4 · Dossierbewijs", "value": "Software & Halogeenvrij", "note": "Vervolg: Module 15 (Tuinbouw), Module 67 (VEKI) & Module 20 (Batterijen)", "tone": "neutral"}
                    ],
                    "callout": "Let bij ab-/adsorptiewarmtepompen (221103b) op: de regenerator moet aangedreven worden door afvalwarmte of duurzame warmte!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Een metaalbedrijf plaatst in 2026 een elektrische stoomboiler van 250 kWe die continu op een vast leveringscontract draait om aardgas te vervangen, maar níet gekoppeld is aan een elektrische deelmarkt (zoals onbalans of EPEX). Komt deze boiler onder code 260301 in aanmerking voor EIA?",
                "options": [
                    "Ja, want het elektrisch vermogen ligt ruim boven het minimum van 100 kWe.",
                    "Nee, code 260301 vereist expliciet optimalisatiesoftware die de boiler koppelt aan één of meer elektrische deelmarkten om overtollige duurzame elektriciteit te benutten.",
                    "Ja, als het watervat kleiner is dan 150 m³.",
                    "Alleen als een groene stroomgarantie (GvO) wordt meegestuurd."
                ],
                "correct": 1,
                "explanation": "Code 260301 (Power to heat) vereist ≥ 100 kWe én optimalisatiesoftware voor koppeling met één of meer elektrische deelmarkten. Een niet-marktgekoppelde elektrische boiler komt onder 260301 niet in aanmerking.",
                "citation": "RVO Milieu- en Energielijst 2026, code 260301"
            },
            {
                "question": "Welke kleine elektrische boiler is in 2026 nieuw toegevoegd aan de Energielijst (onder code 251300 sub d), en welke harde eisen gelden daarvoor?",
                "options": [
                    "Elke keukenboiler tot 50 liter met energielabel A.",
                    "Een elektrische boiler van minimaal 200 liter en maximaal 1.000 liter met wandisolatiewaarde R ≥ 4 m²K/W, bestemd voor conversie van lokaal duurzaam opgewekte elektriciteit naar warmte.",
                    "Elke tapwaterboiler van 500 liter zonder verdere isolatie-eisen.",
                    "Alleen een gasgestookte boosterboiler."
                ],
                "correct": 1,
                "explanation": "Nieuw in 2026 onder code 251300d is de kleine hoogwaardig geïsoleerde elektrische boiler (200–1.000 liter, R ≥ 4 m²K/W) voor het opslaan van lokaal duurzaam opgewekte elektriciteit in warmte.",
                "citation": "RVO Milieu- en Energielijst 2026, code 251300d & Wijzigingen 2026"
            },
            {
                "question": "Een bakkerij schaft een hybride elektrische droogtunnel/oven aan (combinatie elektrisch en gas) met een elektrisch vermogen van 260 kWe (€380.000), inclusief €45.000 verzwaring van de elektriciteitsaansluiting. Komt dit in 2026 in aanmerking onder code 270101?",
                "options": [
                    "Nee, alleen 100% elektrische ovens zonder gasaansluiting mogen onder 270101.",
                    "Ja, sinds 2026 kwalificeren onder 270101b ook hybride elektrische (droog)ovens of (droog)tunnels met een elektrisch vermogen van minimaal 200 kW, inclusief eventuele noodzakelijke aanpassing van de elektriciteitsaansluiting.",
                    "Alleen de oven zelf, niet de aanpassing van de elektriciteitsaansluiting.",
                    "Nee, bakkerijovens zijn uitgesloten van Categorie F/B."
                ],
                "correct": 1,
                "explanation": "Op de Energielijst 2026 is code 270101 uitgebreid met sub b voor hybride elektrische (droog)ovens en (droog)tunnels ≥ 200 kW elektrisch vermogen, inclusief eventueel noodzakelijke aanpassingen aan de elektriciteitsaansluiting.",
                "citation": "RVO Milieu- en Energielijst 2026, code 270101b & Wijzigingen 2026"
            },
            {
                "question": "Een koelhuis installeert een halogeenvrije installatie die altijd geregeld wordt op de koelvraag van de productieruimten, waarbij de condensorwarmte nuttig wordt gebruikt voor proceswater. De adviseur meldt de installatie als industriële warmtepomp onder code 221103. Wat doet RVO?",
                "options": [
                    "RVO keurt 221103 goed omdat er warmte wordt afgegeven.",
                    "RVO beoordeelt de installatie niet als warmtepomp 221103: een installatie die altijd geregeld wordt op de koelvraag of als luchtontvochtiger dient is geen warmtepomp (eventueel wel een koelinstallatie onder 220212).",
                    "RVO verhoogt de aftrek naar 45%.",
                    "RVO keurt de helft goed onder 221103 en de helft onder 220212."
                ],
                "correct": 1,
                "explanation": "De toelichting bij code 221103 zegt letterlijk: 'Een installatie die altijd geregeld wordt op de koelvraag of dient als luchtontvochtiger wordt niet als warmtepomp beoordeeld. Het kan dan wel een koelinstallatie zijn. Zie code 220212.'",
                "citation": "RVO Milieu- en Energielijst 2026, code 221103 (Toelichting)"
            },
            {
                "question": "Een voedingsfabriek wil een €1,8 miljoen kostende industriële warmtepomp bestellen met een terugverdientijd van 7,5 jaar (berekend zonder subsidie). Welke combinatie en volgorde levert het hoogste financiële voordeel op?",
                "options": [
                    "Eerst bestellen, binnen 3 maanden EIA melden (€185.760 Vpb) en daarna VEKI aanvragen.",
                    "Vóór het tekenen van de opdrachtbevestiging eerst VEKI 2026 aanvragen (30–50% cash + evt. mkb-opslag over meerkosten), en ná definitieve toekenning toetsen of over de resterende ongesubsidieerde investering binnen AGVV-grenzen nog EIA mogelijk is.",
                    "Alleen ISDE Zakelijk aanvragen tot €1,8 miljoen.",
                    "EIA en MIA\\Vamil samen stapelen op de warmtepomp."
                ],
                "correct": 1,
                "explanation": "VEKI vereist aanvraag vóór onomkeerbare verplichtingen (bij TVT > 5 jaar en geen EML-maatregel) en levert 30–50% + mkb-opslag aan directe cash-subsidie op; over het niet-gesubsidieerde restant kan daarna (binnen staatssteunplafonds) EIA worden getoetst.",
                "citation": "RVO Handleiding VEKI 2026 & Brochure EIA 2026 §1.4"
            },
            {
                "question": "Een industriële wasserij krijgt op een bestaande elektrische warmtepomp onder code 221103 te maken met €65.000 kosten van de netbeheerder voor de noodzakelijke verzwaring van de elektriciteitsaansluiting om die warmtepomp te kunnen voeden. Mag deze post mee in de EIA-melding onder 221103?",
                "options": [
                    "Nee, netwerkkosten van een netbeheerder zijn altijd uitgesloten.",
                    "Ja, code 221103 noemt expliciet '(eventueel) noodzakelijke aanpassing van de elektriciteitsaansluiting' als onderdeel van het bedrijfsmiddel.",
                    "Alleen als het bedrijf minder dan 50 kW aansluitvermogen heeft.",
                    "Nee, alleen via code 260101 (batterijen)."
                ],
                "correct": 1,
                "explanation": "In de bestanddelenopsomming van code 221103 (en eveneens 270101) staat expliciet '(eventueel) noodzakelijke aanpassing van de elektriciteitsaansluiting' vermeld.",
                "citation": "RVO Milieu- en Energielijst 2026, codes 221103 & 270101"
            }
        ],
        "onePager": [
            {"title": "1. Proceswarmtepomp 221103", "body": "Halogeenvrije compressie- of ab-/adsorptiewarmtepomp in processen/kassen; incl. (evt.) netaansluiting & kas-afgiftenet."},
            {"title": "2. Koelvraag ≠ Warmtepomp", "body": "Een installatie die altijd op de koelvraag regelt of ontvochtigt valt niet onder 221103 (check 220212 koelinstallatie of 220304)."},
            {"title": "3. Power-to-Heat 260301", "body": "E-boiler ≥100 kWe + optimalisatiesoftware gekoppeld aan elektrische deelmarkten (EPEX/onbalans). Gewone e-boiler valt af!"},
            {"title": "4. Kleine E-Boiler 251300d", "body": "Nieuw 2026: 200–1.000L met wandisolatie R ≥4 m²K/W voor conversie van lokaal duurzaam opgewekte stroom naar warmte."},
            {"title": "5. Hybride Ovens 270101b", "body": "Nieuw 2026: hybride elektrische (droog)ovens of -tunnels ≥200 kWe elektrisch vermogen + noodzakelijke aanpassing netaansluiting."},
            {"title": "6. Ombouw Mobiel Werktuig", "body": "In 2026 uitgebreid: ook het ombouwen van bestaande fossiele mobiele werktuigen naar elektrisch komt voor EIA in aanmerking."},
            {"title": "7. VEKI Eerst bij TVT > 5 Jr", "body": "Bij grote proceselektrificatie (>5 jr TVT) altijd vóór tekenen VEKI aanvragen (30–50% cash + mkb) en restant toetsen op EIA."},
            {"title": "8. Dossierbewijs", "body": "Bewaar vóór bestelling: datasheet halogeenvrij koudemiddel, besturingsbeschrijving (warmtevraag), deelmarktcontract en netverzwaringsfactuur."}
        ]
    },
    {
        "id": 15,
        "code": "Module 15",
        "scheme": "EIA",
        "track": "Cat. B · Processen (Deel 1)",
        "level": "Specialist",
        "schemeType": "Fiscaal",
        "allocationType": "Open loket (achteraf melden)",
        "title": "Glastuinbouw & Agrarisch (Cat. B): Energieschermen, Ontvochtiging & LED-Groeibelichting",
        "durationSec": 500,
        "durationLabel": "8:20",
        "estManualReadMin": 80,
        "teams": ["Agrarisch", "Industrie", "Alle teams"],
        "reviewer": "M. Hendriks (08-12-2026)",
        "source": "Brochure EIA – Energielijst 2026, Codes 220403, 220304, 220503, 220909, 251106 & 210306; Wijzigingen 2026",
        "legalBasis": "Uitvoeringsregeling EIA 2001 (Energielijst 2026), Cat. A, B & D; LM-79-19; Verordening (EU) nr. 327/2011",
        "context": {
            "policyWhy": (
                "De Nederlandse glastuinbouw en agrarische bewaarsector vormen energie-intensieve koplopers waar warmteverlies, "
                "luchtvochtigheid en belichtingsuren de energierekening domineren. Omdat tuinbouwkassen en daglichtloze teeltruimten "
                "onder Categorie B (Processen) vallen, voorziet de Energielijst 2026 in specifieke agrarische technieken: meerlaagse "
                "energieschermen (220403), kasontvochtiging (220304), vervangende LED-groeibelichting ≥3,00 μmol/J (220503), "
                "dichroïsche zonnespiegels op kassen (251106) en aangescherpte bewaarloodsventilatoren (210306)."
            ),
            "clientSignals": [
                '"We willen voor een nieuwbouwkas ons eerste en tweede energiescherm aanschaffen met EIA" → Pas op onder code 220403! Voor enkel- of eerste scherm in een standaardkas geldt EIA niet; 220403 vereist een derde horizontaal scherm óf minimaal twee onder elkaar liggende schermen met luchtspouw die tegelijk dichtgetrokken kunnen zijn (diffuus licht >10%, maas <2 mm²)!',
                '"We bouwen een splinternieuwe LED-belichte kas en kopen voor het eerst 1.200 kW LED-armaturen" → Let op code 220503! Deze specifieke code geldt uitsluitend voor het VERVANGEN van een bestaand belichtingssysteem in dezelfde tuinbouwkas (of daglichtdichte ruimte)!',
                '"De LED-leverancier geeft 3,2 μmol/J aan in zijn eigen testopstelling" → Eis onder 220503 een officieel LM-79-19 testrapport door een geaccrediteerde instelling (specifiek geaccrediteerd voor elektrische én fotometrische metingen)!',
                '"We installeren een compleet ontvochtigingssysteem in de kas inclusief een nieuwe klimaatcomputer" → Check 220304 (ontvochtiging + geïntegreerde WTW/warmtepomp) én 220909 (klimaatregeling met pyrgeometer/gasanalyse): de klimaatcomputer zelf en netwerkdelen zijn uitgesloten!',
                '"We overwegen zonnepanelen boven onze kas met spiegels die groeilicht doorlaten" → Gloednieuw in 2026: code 251106 (zonnepanelen met actieve zonvolgende dichroïsche spiegel ≥ 5 kWp)!',
                '"We vervangen ventilatoren in onze sorteerhal / aardappelbewaarloods" → Let op 2026-aanscherping bij code 210306: geldt uitsluitend nog in bewaarloodsen voor seizoensopslag van agrarische producten (axiaal N ≥ 57 statisch of N ≥ 75 totaal; elektrische aansluiting uitgesloten)!'
            ],
            "practiceCases": [
                {
                    "label": "Casus A · Glastuinbouwrenovatie: 3e Energiescherm (220403) + LED-Vervanging (220503) + Ontvochtiging (220304e)",
                    "title": "6 hectare tomatenkas vervangt SON-T door 3,25 μmol/J LED, plaatst 3e scherm en LBK-ontvochtiging",
                    "sector": "Glastuinbouw (Maatschap / BV, 25,8% Vpb)",
                    "investment": "€480.000 vervangende dimbare LED-armaturen (LM-79-19 ≥ 3,00 μmol/J) + €210.000 3e energiescherm (maas < 2 mm², 90% dicht, >10% diffuus licht) + €310.000 ontvochtigings-LBK met geïntegreerde WTW (220304e)",
                    "calculation": "Alle 3 onderdelen passen 1-op-1 op de specifieke codes (LED = aantoonbare vervanging van bestaand SON-T-systeem in dezelfde kas!). Totaal €1.000.000 × 40% × 25,8% Vpb",
                    "outcome": "€103.200 netto Vpb-voordeel; vooraf checken dat maatschap-melding op één VOF/maatschap-KvK staat en samentelbepaling 2026 per maat is getoetst."
                },
                {
                    "label": "Casus B · Dichroïsche PV (251106) & Bewaarloods-ventilatoren (210306) vs. Nieuwbouw-LED afwijzing",
                    "title": "Akkerbouw-/tuinbouwbedrijf installeert 80 kWp dichroïsch PV-systeem en bewaarloods-axiaalventilatoren",
                    "sector": "Agrarisch & Akkerbouw (BV, 25,8% Vpb)",
                    "investment": "€195.000 zonnepanelen met actieve zonvolgende dichroïsche spiegels (80 kWp ≥ 5 kW, code 251106) + €42.000 direct aangedreven axiaalventilatoren (seizoensbewaarloods aardappelen, N=78, code 210306)",
                    "calculation": "251106 (€195k) + 210306 (€42k, excl. elektrische aansluiting) = €237.000 × 40% × 25,8% Vpb (plus controle dat er geen SCE op PV wordt aangevraagd!)",
                    "outcome": "€24.458 netto Vpb-voordeel (had men in 2026 onder 210306 een sorteerloods zonder seizoensopslag gemeld, dan was die post afgewezen)."
                }
            ],
            "pitfalls": [
                {
                    "rank": "#1 Fatale valkuil",
                    "title": "Nieuwe LED-groeibelichting (uitbreiding of eerste inrichting) melden onder code 220503",
                    "risk": "Code 220503 is uitdrukkelijk bestemd voor 'het vervangen van een bestaand belichtingssysteem' in dezelfde tuinbouwkas (of daglichtdichte ruimte). Nieuwbouw zonder bestaand belichtingssysteem of zuivere uitbreiding valt buiten 220503.",
                    "recovery": "Als het nieuw is of capaciteitsuitbreiding zonder vervanging: controleer voor bestelling of een specifieke energiebesparende maatwerkroute (420000 binnen 5–15 jr TVT t.o.v. branchegemiddelde) haalbaar is."
                },
                {
                    "rank": "#2 Veelgemaakte fout",
                    "title": "Klimaatcomputer (220909), 1e energiescherm (220403) of verkeerde bewaarloods (210306) melden",
                    "risk": "Onder 220909 zijn de klimaatcomputer en netwerkdelen zelf uitgesloten (wel pyrgeometer, gasanalyse & regelsoftware); onder 220403 komt het 1e losse scherm niet in aanmerking; en sinds 2026 mag 210306 alleen bij seizoensopslag van agrarische producten.",
                    "recovery": "Haal klimaatcomputer en bekabeling uit 220909-offertes, check bij 220403 op twee gelijktijdige diffuus-licht schermen of een 3e scherm, en toon bij 210306 de seizoensbewaarfunctie aan."
                },
                {
                    "rank": "#3 Dossier- en auditrisico",
                    "title": "Eigen fabriekstest bij LED (220503) in plaats van geaccrediteerd LM-79-19 rapport",
                    "risk": "RVO eist bij 220503 (≥ 3,00 μmol/J) dat de LM-79-19 fotometrische én elektrische metingen verricht zijn door een geaccrediteerde instelling met beide metingen expliciet in haar accreditatie-scope.",
                    "recovery": "Vraag het geaccrediteerde LM-79-19-testrapport op armatuurniveau vóór de bestelling op bij de LED-leverancier en sla het accreditatiebewijs op in het dossier."
                }
            ],
            "advisoryWorkflow": [
                {
                    "step": "1. Toets het glastuinbouw- of agrarisch bedrijfsmiddel op Cat. B-codes",
                    "detail": "Selecteer de juiste specifieke code: 220403 (schermen), 220304 (ontvochtiging), 220503 (vervanging LED), 220909 (klimaatregeling), 251106 (dichroïsche PV) of 210306 (bewaarloods)."
                },
                {
                    "step": "2. Vink alle 2026-beperkingen en uitsluitingen af op offertes",
                    "detail": "Check bij 220503 op 'vervanging' + geaccrediteerd LM-79-19; bij 220403 op 3e scherm / 2 schermen met luchtspouw; bij 210306 op seizoensopslag & geen elektra-aansluiting."
                },
                {
                    "step": "3. Controleer agrarische maatschap/VOF-structuur & samentelling 2026",
                    "detail": "In agro-projecten is de investeerder vaak een maatschap/VOF: dien één gezamenlijke melding in op KvK van de maatschap en toets de 2026-samentelbepaling."
                },
                {
                    "step": "4. Check samenloop met agrarische regelingen (EG / Kas als Energiebron / SCE)",
                    "detail": "Breng eventuele investeringssubsidies in mindering op de grondslag (§1.4) en voorkom bij dichroïsche PV (251106) dat zowel EIA als SCE wordt gevraagd."
                }
            ],
            "nlBestPractice": (
                "Stel voor elke tuinbouwklant een 'Kas-EIA Bewijspakket' samen vóór bestelling: (1) oude vs. nieuwe belichtingsfoto's + "
                "geaccrediteerd LM-79-19 rapport voor 220503, (2) schermdoek-specificatie (<2 mm² maas, >10% diffuus) + schermpositietekening "
                "voor 220403 en (3) maatschapsakte + KvK-tenaamstelling."
            ),
            "stackingLinks": [
                {"label": "Cat. B Afbakening: kassen & daglichtloze teeltruimten", "relation": "Combineren", "targetModuleId": 12},
                {"label": "Maatschap & VOF: één melding & 2026 samentelbepaling", "relation": "Combineren", "targetModuleId": 5},
                {"label": "Industriële warmtepomp (221103) incl. kas-afgiftenet", "relation": "Combineren", "targetModuleId": 14}
            ]
        },
        "scenes": [
            {
                "title": "1. Glastuinbouw & Agrarisch in Categorie B: Kernkansen 2026",
                "durationSec": 80,
                "citation": "Brochure EIA 2026, Codes 220403, 220304, 220503 & 251106",
                "spokenText": (
                    "In deze laatste module van deel één duiken we in een oer-Nederlandse sector waar duizenden euro's EIA worden "
                    "benut én gemist: glastuinbouw en agrarische opslag. Omdat kassen onder Categorie B Processen vallen, kent de "
                    "Energielijst zeer gerichte codes: horizontale energieschermen onder twee-twee-nul-vier-nul-drie, kasontvochtiging "
                    "onder twee-twee-nul-drie-nul-vier, vervangende LED-groeibelichting onder twee-twee-nul-vijf-nul-drie, "
                    "geavanceerde klimaatregeling, en nieuw in tweeduizend zesentwintig zonnepanelen met dichroïsche spiegels."
                ),
                "slide": {
                    "type": "kpi-grid",
                    "heading": "Belangrijkste Agrarische & Glastuinbouwcodes EIA 2026",
                    "subheading": "Specifieke Categorie B & D-codes met scherpe 2026-normen",
                    "items": [
                        {"label": "220403 · Energieschermen", "value": "3e scherm / 2 doeken", "note": "≥90% dicht, maas <2 mm², >10% diffuus licht + luchtspouw", "tone": "primary"},
                        {"label": "220503 · LED-Groeibelichting", "value": "≥ 3,00 μmol/J", "note": "Alleen VERVANGING bestaand systeem; geaccrediteerde LM-79-19 eis", "tone": "warning"},
                        {"label": "220304 · Kasontvochtiging", "value": "LBK/WTW/Hygro", "note": "Warmtehergebruik + naverwarming, evt. met 221103 WP of 251201 WKO", "tone": "success"},
                        {"label": "251106 · Dichroïsche PV (NIEUW)", "value": "≥ 5 kWp piek", "note": "Actief zonvolgend: stroom opwekken + groeilicht doorlaten naar gewas", "tone": "info"}
                    ],
                    "callout": "Let op 210306 (bewaarloodsen): in 2026 nog uitsluitend voor seizoensopslag van agrarische producten (axiaal N ≥57/75)!"
                }
            },
            {
                "title": "2. Energieschermen (220403) & Kasontvochtiging (220304 / 220909)",
                "durationSec": 85,
                "citation": "RVO.nl/milieu-en-energielijst-2026/220403, 220304 & 220909",
                "spokenText": (
                    "Kijk heel nauwkeurig naar de eisen voor energieschermen onder twee-twee-nul-vier-nul-drie. Een teler krijgt niet "
                    "zomaar EIA voor het allereerste scherm in een kas: de code geldt voor het derde horizontale scherm met luchtspouw, "
                    "of voor een pakket van minimaal twee onder elkaar liggende beweegbare schermdoeken met meer dan tien procent diffuse "
                    "lichtdoorlatendheid die tegelijk dicht kunnen. Bij ontvochtiging onder twee-twee-nul-drie-nul-vier en klimaatregeling "
                    "twee-twee-nul-negen-nul-negen mag de centrale klimaatcomputer zelf nooit mee worden gemeld."
                ),
                "slide": {
                    "type": "rules-list",
                    "heading": "Technische Drempels: Schermen, Ontvochtiging & Klimaatregeling",
                    "subheading": "Elke millimeter maasopening en procent lichtdoorlatendheid telt",
                    "items": [
                        {"label": "220403 · Schermdoek-eisen", "value": "Maas < 2 mm² · >10% licht", "note": "≥90% dichtheid + >10% diffuus licht; 3e scherm of 2 schermen tegelijk dicht", "tone": "primary"},
                        {"label": "220403 · Extra componenten", "value": "Kier & nokcompart.", "note": "(Evt.) kierafdichting, schermregeling, meetbox boven scherm, nokcompart.", "tone": "info"},
                        {"label": "220304 · Ontvochtiging kas", "value": "Hygro of LBK-WTW", "note": "Hygroscopisch (d) of LBK+WTW+naverwarming (e) incl. optie WP 221103", "tone": "success"},
                        {"label": "220909 · Klimaatregeling", "value": "Excl. klimaatcomputer!", "note": "Pyrgeometer & gasanalyse (etheen/NOx/COx) wel; computer & netwerk nooit", "tone": "error"}
                    ],
                    "callout": "Let bij 220304e op voetnoot: een gekoppeld afgiftenet telt alleen mee als het uitsluitend wordt verwarmd door teruggewonnen warmte!"
                }
            },
            {
                "title": "3. LED-Groeibelichting (220503): Vervanging & Geaccrediteerde LM-79-19",
                "durationSec": 85,
                "citation": "RVO.nl/milieu-en-energielijst-2026/220503",
                "spokenText": (
                    "Bij LED-groeibelichting onder code twee-twee-nul-vijf-nul-drie gaan de meeste adviezen mis op twee punten. Ten eerste "
                    "is deze code alléén bestemd voor het vervangen van een bestaand belichtingssysteem in dezelfde tuinbouwkas of "
                    "daglichtdichte teeltruimte, bijvoorbeeld van SON-T naar LED. Nieuwbouw valt daar dus buiten. Ten tweede eist RVO "
                    "een dimbaar armatuur met minimaal drie komma nul micromol per Joule, gemeten volgens LM-negenenzeventig-negentien "
                    "door een instelling die specifiek geaccrediteerd is voor zowel elektrische als fotometrische metingen."
                ),
                "slide": {
                    "type": "signals",
                    "heading": "4 Kritieke Signalen bij LED-Groeibelichting, PV & Bewaarloodsen",
                    "subheading": "Waarom vervangingsbewijs en accreditatie doorslaggevend zijn",
                    "items": [
                        {"label": "\"Nieuwe kas zonder oude lampen\"", "value": "Geen 220503!", "note": "220503 eist vervanging van een bestaand systeem in dezelfde kas", "tone": "error"},
                        {"label": "\"LM-79-19 uit fabriekslab\"", "value": "Ongeldig bewijs!", "note": "Meting moet door geaccrediteerde instelling (elektra + fotometrie-scope)", "tone": "warning"},
                        {"label": "\"PV-spiegels boven gewas\"", "value": "Code 251106 (NIEUW)", "note": "Dichroïsche zonvolgende spiegels ≥5 kW; géén SCE combineren!", "tone": "success"},
                        {"label": "\"Ventilator in bewaarloods\"", "value": "Alleen seizoensopslag", "note": "210306 (N≥57/75): sorteer- of verwerkingsloods is in 2026 uitgesloten", "tone": "info"}
                    ],
                    "callout": "Bewaar foto's en facturen/ontmantelingsbewijs van de oude SON-T of oude armaturen als sluitend bewijs voor 'vervanging'!"
                }
            },
            {
                "title": "4. Rekenvoorbeeld: €1 mln Kasverduurzaming & €237k Agrarische PV/Opslag",
                "durationSec": 85,
                "citation": "RVO Milieu- en Energielijst 2026, Codes 220403, 220503, 220304, 251106 & 210306",
                "spokenText": (
                    "Bekijk wat een integraal glastuinbouwproject oplevert. Een tomatenteler in een maatschap vervangt oude SON-T-lampen "
                    "voor vierhonderdtachtigduizend euro aan dimbare drie-komma-vijfentwintig micromol LED, plaatst een derde energiescherm "
                    "van tweehonderdtienduizend euro en koopt voor driehonderdtienduizend euro ontvochtigings-luchtbehandelingskasten. "
                    "Op één miljoen euro investering betekent dat honderddrieduizend tweehonderd euro netto belastingvoordeel. In casus B "
                    "pakt een akkerbouwer met dichroïsche zonnepanelen en bewaarloodsventilatoren ruim vierentwintigduizend euro netto."
                ),
                "slide": {
                    "type": "case-math",
                    "heading": "Casusberekening: Glastuinbouw (6 ha) & Agrarisch (PV + Bewaring)",
                    "subheading": "Combinatie van specifieke Cat. B & Cat. D-codes in 2026",
                    "items": [
                        {"label": "Casus A · LED (220503)", "value": "€480.000 (vervanging)", "note": "3,25 μmol/J (LM-79-19 geaccrediteerd) ter vervanging van SON-T", "tone": "primary"},
                        {"label": "Casus A · Scherm + Ontvochtiging", "value": "€210k + €310k = €520k", "note": "3e scherm (220403) + LBK-ontvochtiging/WTW (220304e) → €103.200 Vpb", "tone": "success"},
                        {"label": "Casus B · Dichroïsch PV (251106)", "value": "€195.000 (80 kWp)", "note": "Nieuw 2026: actieve zonvolgende spiegels (excl. SCE!)", "tone": "info"},
                        {"label": "Casus B · Ventilatoren (210306)", "value": "€42.000 (seizoensloods)", "note": "Axiaal N=78 (excl. elektra-aansluiting) → €24.458 Vpb totaal", "tone": "neutral"}
                    ],
                    "callout": "Let bij een maatschap (Casus A) op één gezamenlijke melding én de nieuwe 2026 samentelbepaling per vennoot/maat!"
                }
            },
            {
                "title": "5. Top-3 Valkuilen in de Glastuinbouw & Agrarische Sector",
                "durationSec": 85,
                "citation": "RVO Bezwaarpraktijk Codes 220403, 220503, 220909 & 210306",
                "spokenText": (
                    "Pas in agrarische en glastuinbouwdossiers op voor drie klassieke fouten. Op één: LED-groeibelichting bij nieuwbouw "
                    "of zuivere areaaluitbreiding onder twee-twee-nul-vijf-nul-drie indienen, terwijl die code strikt vervanging eist. "
                    "Op twee: de dure klimaatcomputer onder twee-twee-nul-negen-nul-negen meeclaimen of bij bewaarloodsventilatoren de "
                    "nieuwe tweeduizend zesentwintig-beperking tot seizoensopslag missen. En op drie: bij LED-armaturen genoegen "
                    "nemen met een folderclaim in plaats van een geaccrediteerd LM-negenenzeventig-negentien rapport."
                ),
                "slide": {
                    "type": "pitfalls",
                    "heading": "Top-3 Valkuilen bij Glastuinbouw & Agrarisch (2026)",
                    "subheading": "Waarom fotometrische testrapporten en vervangingsbewijs cruciaal zijn",
                    "items": [
                        {"label": "#1 Nieuwe LED onder 220503", "value": "Geen vervanging", "note": "220503 dekt alleen vervanging van bestaand belichtingssysteem in zelfde kas", "tone": "error"},
                        {"label": "#2 Klimaatcomputer / verkeerde loods", "value": "Uitgesloten posten", "note": "220909 sluit computer zelf uit; 210306 vereist agrarische seizoensopslag", "tone": "warning"},
                        {"label": "#3 Eigen lab-test i.p.v. geaccred.", "value": "LM-79-19 eis gemist", "note": "Instelling moet geaccrediteerd zijn voor elektra én fotometrie", "tone": "warning"}
                    ],
                    "callout": "Check bij de agrarische EG-investeringssubsidie (Kas als Energiebron / EHG) altijd of dat bedrag in mindering op de EIA moet (§1.4)!"
                }
            },
            {
                "title": "6. Agrarische Checklist & Afronding Pack 1",
                "durationSec": 80,
                "citation": "Subvention Agrarisch Adviesprotocol 2026",
                "spokenText": (
                    "Rond elk glastuinbouw- en agrarisch project af in vier overzichtelijke stappen. Koppel elke techniek aan de exacte "
                    "Categorie B-code, verzamel vóór bestelling alle geaccrediteerde testrapporten en schermdoek-specificaties, meld namens "
                    "de maatschap of VOF met één gezamenlijke inzending en let scherp op eventuele samenloop met agrarische "
                    "investeringssubsidies. Daarmee heb je alle vijftien modules van deel één onder de knie — ga door naar de laatste "
                    "zes casusvragen en daarna naar EIA Deel twee!"
                ),
                "slide": {
                    "type": "workflow-stack",
                    "heading": "4-Stappen Agrarisch & Glastuinbouwprotocol (Cat. B)",
                    "subheading": "Sluitende aanvraag vanaf technische offerte tot maatschapsmelding",
                    "items": [
                        {"label": "Stap 1 · Juiste agro-code", "value": "220403 / 220503 / 220304", "note": "Plus 251106 (dichroïsche PV) en 210306 (seizoensbewaarloods)", "tone": "primary"},
                        {"label": "Stap 2 · Geaccrediteerd bewijs", "value": "LM-79-19 + Vervanging", "note": "Check doek-specificaties, oude lampenfoto's en exclusie klimaatcomputer", "tone": "info"},
                        {"label": "Stap 3 · Maatschap & 2026-cap", "value": "1 KvK-melding VOF", "note": "Dien gezamenlijk in op KvK maatschap en toets samentelbepaling", "tone": "warning"},
                        {"label": "Stap 4 · Subsidie-aftrek & Deel 2", "value": "EG-aftrek + EIA Deel 2", "note": "Vervolg: Module 12 (Cat. B), Module 5 (VOF) & Module 16 (EIA Deel 2)", "tone": "success"}
                    ],
                    "callout": "Gefeliciteerd met het afronden van EIA Deel 1 (Modules 1–15) — klaar voor deel 2 over opslag, netcongestie en het portaal!"
                }
            }
        ],
        "quiz": [
            {
                "question": "Een teler bouwt in 2026 een volledig nieuwe, onbelichte tomatenkas en installeert voor het eerst 900 kW dimbare LED-armaturen (3,35 μmol/J volgens geaccrediteerd LM-79-19 rapport) voor €620.000. Komen deze armaturen in aanmerking onder specifieke code 220503?",
                "options": [
                    "Ja, omdat 3,35 μmol/J ruim boven de minimumnorm van 3,00 μmol/J ligt.",
                    "Nee, code 220503 is uitdrukkelijk bestemd voor het vervangen van een bestaand belichtingssysteem in dezelfde tuinbouwkas (of daglichtdichte ruimte) en geldt niet voor nieuwe belichting zonder voorafgaand systeem.",
                    "Ja, maar alleen voor 50% van de armatuurkosten.",
                    "Alleen als er ook een derde energiescherm wordt geplaatst."
                ],
                "correct": 1,
                "explanation": "De tekst van code 220503 luidt uitdrukkelijk: 'Bestemd voor: het vervangen van een bestaand belichtingssysteem voor het belichten van tuinbouwgewassen in tuinbouwkassen of in daglichtdichte ruimten... dat dient ter vervanging van een belichtingsarmatuur in dezelfde tuinbouwkas.'",
                "citation": "RVO Milieu- en Energielijst 2026, code 220503"
            },
            {
                "question": "Een LED-fabrikant levert een eigen intern testrapport waaruit 3,15 μmol/J blijkt volgens de LM-79-19 methode, maar het eigen fabriekslab heeft geen officiële accreditatie voor elektrische en fotometrische metingen. Wat is het risico bij code 220503?",
                "options": [
                    "Geen risico, elk LM-79-19 document van de fabrikant volstaat.",
                    "Afwijzingsrisico: code 220503 eist expliciet dat LM-79-19 metingen zijn verricht door geaccrediteerde instellingen waarbij elektrische en fotometrische metingen in de accreditatie-scope zijn opgenomen.",
                    "RVO verlaagt de EIA alleen naar 30%.",
                    "De teler mag de meting na 2 jaar zelf narekenen."
                ],
                "correct": 1,
                "explanation": "Code 220503 stelt als formele bewiseis dat LM-79-19 metingen (≥ 3,00 μmol/J) verricht worden door geaccrediteerde instellingen met zowel elektrische als fotometrische metingen in de accreditatie-scope.",
                "citation": "RVO Milieu- en Energielijst 2026, code 220503"
            },
            {
                "question": "Een glastuinbouwbedrijf investeert in een nieuwe kas in een enkel verduisteringsscherm én in een eerste energiebesparend schermdoek van €110.000 (maas < 2 mm², diffuus licht 15%, 92% dicht). De twee schermen kunnen echter niet onder elkaar dichtgetrokken worden voor energiebesparing (het ene is slechts een buitengevelscherm). Komt het energiebesparende scherm onder 220403 in aanmerking?",
                "options": [
                    "Ja, elk horizontaal energiescherm in een nieuwe kas krijgt automatisch 220403.",
                    "Nee, code 220403 geldt voor het derde horizontale energiescherm óf voor minimaal twee horizontale, onder elkaar gelegen energieschermen (>10% diffuus licht, <2 mm²) die door een luchtspouw gescheiden tegelijk dichtgetrokken kunnen zijn.",
                    "Ja, zolang het doek minimaal 80% dicht is.",
                    "Alleen als er een pyrgeometer op de nok zit."
                ],
                "correct": 1,
                "explanation": "Code 220403 ondersteunt het derde horizontale beweegbare energiescherm (met luchtspouw) of minimaal twee onder elkaar gelegen horizontale energieschermdoeken (>10% diffuus licht, maas <2 mm²) die tegelijk dichtgetrokken kunnen zijn.",
                "citation": "RVO Milieu- en Energielijst 2026, code 220403"
            },
            {
                "question": "Een bloemenkweker investeert onder code 220909 in een pyrgeometer (stralingssensor voor schermsturing, €9.000), etheen/NOx-gasanalyseapparatuur (€24.000), bijbehorende regelsoftware (€6.000) én een volledig nieuwe centrale klimaatcomputer met servernetwerk (€28.000). Welk bedrag komt onder 220909 in aanmerking?",
                "options": [
                    "De volledige €67.000.",
                    "€39.000 (pyrgeometer, gasanalyseapparaat en regelsoftware); een klimaatcomputer en netwerkonderdelen zijn onder code 220909 expliciet uitgesloten.",
                    "€28.000 (alleen de klimaatcomputer).",
                    "€0, want kassen komen niet in aanmerking voor klimaatregeling."
                ],
                "correct": 1,
                "explanation": "De toelichting bij code 220909 vermeldt expliciet: 'Een klimaatcomputer en eventuele netwerkonderdelen komen niet in aanmerking voor Energie-investeringsaftrek.'",
                "citation": "RVO Milieu- en Energielijst 2026, code 220909"
            },
            {
                "question": "Een akkerbouwer en een aardappelverwerker kopen beiden in 2026 energiezuinige direct aangedreven axiaalventilatoren (N=78). De akkerbouwer plaatst ze in zijn gekoelde bewaarloods voor seizoensopslag van pootaardappelen; de verwerker plaatst ze in de dagelijkse verwerkings- en frietbakkerijhal. Wie komt in 2026 wél in aanmerking onder code 210306?",
                "options": [
                    "Beide bedrijven komen in aanmerking onder code 210306.",
                    "Alleen de akkerbouwer met de seizoensopslag van agrarische producten; in 2026 is code 210306 aangescherpt tot ventilatoren gebruikt voor seizoensopslag van agrarische producten.",
                    "Alleen de verwerkingshal.",
                    "Geen van beiden, code 210306 is in 2026 geheel geschrapt."
                ],
                "correct": 1,
                "explanation": "Volgens RVO Wijzigingen Energielijst 2026 en de codeomschrijving van 210306 krijg je in 2026 alleen nog belastingvoordeel onder 210306 voor energiezuinige ventilatoren in bewaarloodsen voor seizoensopslag van agrarische producten.",
                "citation": "RVO Wijzigingen Energielijst 2026 & code 210306"
            },
            {
                "question": "Wat maakt de in 2026 nieuw toegevoegde code 251106 (zonnepanelen met actieve zonvolgende dichroïsche spiegels ≥ 5 kW) zo bijzonder voor de glastuinbouw?",
                "options": [
                    "De panelen worden onder het kasdek in het grondwater geplaatst.",
                    "De actieve dichroïsche spiegels benutten een deel van het zonlicht voor elektriciteitsopwekking en laten het voor gewasgroei benodigde licht door naar de onderliggende tuinbouwkas (let op: niet combineren met SCE!).",
                    "Ze mogen worden gecombineerd met 45% MIA én SCE.",
                    "Ze vallen onder Categorie A code 210000."
                ],
                "correct": 1,
                "explanation": "Nieuw in 2026 onder code 251106 zijn zonnepanelen met actieve zonvolgende dichroïsche spiegels (≥ 5 kWp), waarmee elektriciteit wordt opgewekt terwijl het overige licht wordt doorgelaten naar de onderliggende tuinbouwkas (zonder SCE-samenloop).",
                "citation": "RVO Wijzigingen Energielijst 2026 & code 251106"
            }
        ],
        "onePager": [
            {"title": "1. Alles in Categorie B", "body": "Glastuinbouwkassen, daglichtloze teeltruimten en agrarische productiefaciliteiten vallen onder Cat. B Processen."},
            {"title": "2. Energieschermen 220403", "body": "Geldt voor 3e horizontale scherm of min. 2 schermen met luchtspouw die tegelijk dicht kunnen (maas <2 mm², ≥90% dicht, >10% diffuus)."},
            {"title": "3. Kasontvochtiging 220304", "body": "Hygroscopisch (d) of LBK met geïntegreerde WTW/naverwarming (e); evt. gekoppeld aan WP (221103) of WKO (251201)."},
            {"title": "4. LED-Belichting 220503", "body": "Uitsluitend voor VERVANGING van een bestaand belichtingssysteem in dezelfde kas; ≥3,00 μmol/J via geaccrediteerd LM-79-19 rapport."},
            {"title": "5. Klimaatregeling 220909", "body": "Pyrgeometer & gasanalyse (etheen/NOx/COx) met regelsoftware wel; de centrale klimaatcomputer & netwerkdelen nooit!"},
            {"title": "6. Dichroïsche PV 251106", "body": "Nieuw 2026: actieve zonvolgende spiegels ≥5 kWp laten groeilicht door naar de kas en wekken stroom op (geen SCE samen!)."},
            {"title": "7. Bewaarloodsen 210306", "body": "Aangescherpt in 2026: axiaalventilatoren (N ≥57 statisch / N ≥75 totaal) alleen voor seizoensopslag van agrarische producten."},
            {"title": "8. Maatschap & Subsidie-aftrek", "body": "Dien 1 melding in op KvK van de maatschap/VOF, check samentelbepaling 2026 en trek eventuele EG-investeringssubsidie vooraf af."}
        ]
    }
])

"""General-information pages, part C: sv, no, uk, be, ru, ja, ko."""

T = {}

T["sv"] = dict(
    name="Svenska",
    foundation="Stiftelsen", people="Personer", contact="Kontakt",
    impressum="Rättslig information", privacy="Integritet", statutes="Stadgar",
    legal_form="Förening enligt schweizisk rätt · Zürich",
    from_="Från", to_world="till resten av världen",
    board="Styrelse", address="Dufourstrasse 56<br>8008 Zürich<br>Schweiz",
    role_pres="Ordförande i styrelsen", role_vp="Vice ordförande, styrelseledamot",
    binding="Juridiskt bindande versioner:", contact_form="kontaktformulär",
    intro="Gravit Open Network Foundation är en oberoende ideell förening med säte i Zürich. "
          "Den forskar i, utvecklar och främjar öppna vetenskapliga och tekniska grunder för verifierbar kommunikation, "
          "digitalt förtroende och pålitliga autonoma system.",
    p_title="Verifiering",
    p_lead="I mer än tvåhundra år har verifiering varit den avgörande faktorn för framsteg: "
           "inom vetenskap, juridik, finans och i dag inom artificiell intelligens.",
    p_body='I Gravit Open Network bär varje händelse en tidsstämpel. <a href="{HK}">History Keeper</a> bevarar varje händelse i en '
           'logg som bara kan utökas och som ingen kan skriva om. Händelser klassificeras efter sina parametrar '
           '(<a href="{GR}">Gower-likhet</a>), konsekventa hypoteser förstärks (efter förebild av <a href="{GR}">Grovers algoritm</a>), och '
           'genom att oberoende belägg sammanfaller fastställs som sanning det som håller vid verifiering. Som Gödel visade kan inget '
           'tillräckligt kraftfullt formellt system bevisa varje sanning det kan uttrycka; därför förklaras sanningen aldrig bara, utan '
           'upprätthålls fortlöpande genom verifiering.',
    p_truth="Alla har sin egen version av fakta. Sanningen är en.",
    p_quote="En symbol kan lätt poleras till glans. Historien kan inte raderas.",
    p_method="Vi arbetar så som vi förklarar. I vår egen forskning, i laboratoriemiljöer, i sökandet efter hållbara teorier och samstämmighet "
             "mellan olika faktorer, använder vi exakt de metoder vi föreslår och inga andra: varje resultat bär sin tidsstämpel och sin "
             "historia, och varje påstående måste kunna återskapas med kod. Så prövar vi på oss själva det vi erbjuder mänskligheten.",
    p_verify="Vem som helst ska när som helst kunna verifiera självständigt det vi har bevisat, motiverat och publicerat, utan att fråga oss "
             "och utan att behöva lita på oss.",
    p_amodei='Samma tanke, oberoende verifiering av en tredje part, framförs av Dario Amodei, vd för Anthropic, i '
             '<a href="{AM}"><em>We Must Pace the Frontier</em></a> (september 2026):',
    p_purpose="Vårt syfte är att tillsammans med våra medgrundare skapa bestående värden för kommande generationer. "
              "Eftersom vi förklarar det är vi skyldiga att infria det.",
    hk_text="En logg över påståenden som bara kan utökas. Varje kontroll, motsägelse och rättelse läggs till som en ny post; posterna är "
            "kedjade i ett Merkleträd (som i Certificate Transparency, RFC 9162), så varje senare ändring upptäcks. En tidpunkt räknas som "
            "fakta först när minst två oberoende tidsstämpeltjänster bekräftar den.",
    gr_text="En klassisk sökning efter den hypotes som bäst stämmer med oberoende belägg. Gower-likhet jämför hypoteser över parametrar av "
            "olika slag (tal, kategorier, ja/nej) på en skala från 0 till 1; hypoteser som stämmer med helheten förstärks omgång efter "
            "omgång, enligt idén i Grovers kvantsökning. Den körs på vanliga datorer och gör inga anspråk på kvantfördel.",
    doc_more="Kod och dokumentation på GitHub",
    net_title="Om nätverket",
    net_p1="Gravit Open Network är en distribuerad infrastruktur för epistemisk exekvering och verifierbar kunskap. Den inför Epistemic "
           "Execution Systems (EES) som en standard som bevarar ursprung, resonemang och villkor för varje AI-genererat resultat som en "
           "oföränderlig struktur, och som Gravit-triadens infrastruktur bygger på.",
    net_p2="Verifiering är en grundbyggsten i systemet, och sanning behandlas som ett tillstånd som fortlöpande upprätthålls snarare än ett "
           "förkunnat resultat. Oberoende validerare verkar som epistemiska agenter i ett verifieringssystem med flera agenter som "
           "omvandlar sannolikhetsbaserade resultat till stabila epistemiska tillstånd.",
    net_mainnet="Mainnet: 12 december 2026, se",
    about_title="Om stiftelsen",
    about_text="Gravit Open Network Foundation är en förening enligt artikel 60 och följande i den schweiziska civillagen. Den har uteslutande "
               "ideella, vetenskapliga, tekniska och utbildningsmässiga syften och är oberoende av politiska partier, myndigheter, "
               "religiösa organisationer och enskilda privata ekonomiska intressen.",
    f_form="Juridisk form", f_form_v="Förening enligt schweizisk rätt (Verein)",
    f_seat="Säte", f_seat_v="Zürich, Schweiz",
    f_founded="Grundad", f_founded_v="12 februari 2023",
    f_address="Adress",
    purpose_title="Syfte",
    purpose_text="Föreningen forskar i, utvecklar, dokumenterar och främjar öppna vetenskapliga och tekniska grunder för verifierbar "
                 "kommunikation, system för digitalt förtroende, distribuerade system, artificiell intelligens, autonoma system, säker "
                 "digital infrastruktur och oberoende verifiering. Särskilt stöder den oberoende och reproducerbar forskning, öppna "
                 "protokoll och standarder, fri programvara, vetenskaplig utbildning och internationellt samarbete.",
    principles_title="Principer",
    principles=[("Ideell", "inga kommersiella eller ömsesidiga vinstsyften; alla medel är oåterkalleligt avsatta för syftet."),
                ("Oberoende", "samarbete endast där det tjänar syftet och bevarar oberoendet."),
                ("Öppen", "forskningsresultat, specifikationer och programvara offentliggörs där det är möjligt."),
                ("Transparent", "spårbar dokumentation av verksamhet, styrning och beslut.")],
)

T["no"] = dict(
    name="Norsk",
    foundation="Stiftelsen", people="Personer", contact="Kontakt",
    impressum="Juridisk informasjon", privacy="Personvern", statutes="Vedtekter",
    legal_form="Forening etter sveitsisk rett · Zürich",
    from_="Fra", to_world="til resten av verden",
    board="Styre", address="Dufourstrasse 56<br>8008 Zürich<br>Sveits",
    role_pres="President og styreleder", role_vp="Visepresident, styremedlem",
    binding="Juridisk bindende versjoner:", contact_form="kontaktskjema",
    intro="Gravit Open Network Foundation er en uavhengig, allmennyttig forening med sete i Zürich. "
          "Den forsker på, utvikler og fremmer åpne vitenskapelige og tekniske grunnlag for etterprøvbar kommunikasjon, "
          "digital tillit og pålitelige autonome systemer.",
    p_title="Verifisering",
    p_lead="I mer enn to hundre år har verifisering vært den avgjørende faktoren for fremskritt: "
           "i vitenskap, jus, finans og i dag i kunstig intelligens.",
    p_body='I Gravit Open Network har hver hendelse et tidsstempel. <a href="{HK}">History Keeper</a> bevarer hver hendelse i en logg '
           'som bare kan utvides og som ingen kan skrive om. Hendelser klassifiseres etter parameterne sine '
           '(<a href="{GR}">Gower-likhet</a>), konsistente hypoteser forsterkes (etter modell av <a href="{GR}">Grovers algoritme</a>), og '
           'gjennom at uavhengige bevis samles, fastslås som sannhet det som tåler verifisering. Som Gödel viste, kan ikke noe tilstrekkelig '
           'kraftig formelt system bevise enhver sannhet det kan uttrykke; derfor blir sannheten aldri bare erklært, men opprettholdt '
           'fortløpende gjennom verifisering.',
    p_truth="Alle har sin egen versjon av fakta. Sannheten er én.",
    p_quote="Et symbol kan lett poleres til det skinner. Historien kan ikke slettes.",
    p_method="Vi arbeider slik vi erklærer. I vår egen forskning, i laboratoriemiljøer, i søket etter holdbare teorier og samsvar mellom "
             "ulike faktorer, bruker vi nøyaktig de metodene vi foreslår, og ingen andre: hvert resultat har sitt tidsstempel og sin "
             "historie, og hver påstand må kunne gjenskapes med kode. Slik prøver vi på oss selv det vi tilbyr menneskeheten.",
    p_verify="Hvem som helst skal når som helst kunne etterprøve selvstendig det vi har bevist, begrunnet og publisert, uten å spørre oss "
             "og uten å måtte stole på oss.",
    p_amodei='Den samme tanken, uavhengig verifisering ved en tredjepart, legges fram av Dario Amodei, administrerende direktør i Anthropic, i '
             '<a href="{AM}"><em>We Must Pace the Frontier</em></a> (september 2026):',
    p_purpose="Vårt formål er sammen med våre medgrunnleggere å skape varige verdier for kommende generasjoner. "
              "Fordi vi erklærer det, er vi forpliktet til å innfri det.",
    hk_text="En logg over påstander som bare kan utvides. Hver kontroll, motsigelse og rettelse legges til som en ny oppføring; oppføringene "
            "er lenket i et Merkle-tre (som i Certificate Transparency, RFC 9162), slik at enhver senere endring oppdages. Et tidspunkt "
            "regnes som fakta først når minst to uavhengige tidsstempeltjenester bekrefter det.",
    gr_text="Et klassisk søk etter hypotesen som passer best med uavhengige bevis. Gower-likhet sammenligner hypoteser på tvers av parametere "
            "av ulike slag (tall, kategorier, ja/nei) på én skala fra 0 til 1; hypoteser som stemmer med helheten forsterkes runde etter "
            "runde, etter ideen i Grovers kvantesøk. Det kjører på vanlige datamaskiner og hevder ingen kvantefordel.",
    doc_more="Kode og dokumentasjon på GitHub",
    net_title="Om nettverket",
    net_p1="Gravit Open Network er en distribuert infrastruktur for epistemisk utførelse og etterprøvbar kunnskap. Den innfører Epistemic "
           "Execution Systems (EES) som en standard som bevarer opphav, resonnement og betingelser for hvert KI-generert resultat som en "
           "uforanderlig struktur, og som Gravit-triadens infrastruktur bygger på.",
    net_p2="Verifisering er en grunnleggende byggestein i systemet, og sannhet behandles som en tilstand som opprettholdes fortløpende, ikke "
           "som et erklært resultat. Uavhengige validatorer opptrer som epistemiske agenter i et verifiseringssystem med flere agenter som "
           "omdanner sannsynlighetsbaserte resultater til stabile epistemiske tilstander.",
    net_mainnet="Mainnet: 12. desember 2026, se",
    about_title="Om stiftelsen",
    about_text="Gravit Open Network Foundation er en forening etter artikkel 60 flg. i den sveitsiske sivillovboken. Den har utelukkende "
               "allmennyttige, vitenskapelige, teknologiske og utdanningsmessige formål og er uavhengig av politiske partier, myndigheter, "
               "religiøse organisasjoner og enkeltstående private økonomiske interesser.",
    f_form="Juridisk form", f_form_v="Forening etter sveitsisk rett (Verein)",
    f_seat="Sete", f_seat_v="Zürich, Sveits",
    f_founded="Stiftet", f_founded_v="12. februar 2023",
    f_address="Adresse",
    purpose_title="Formål",
    purpose_text="Foreningen forsker på, utvikler, dokumenterer og fremmer åpne vitenskapelige og teknologiske grunnlag for etterprøvbar "
                 "kommunikasjon, systemer for digital tillit, distribuerte systemer, kunstig intelligens, autonome systemer, sikker digital "
                 "infrastruktur og uavhengig verifisering. Særlig støtter den uavhengig og reproduserbar forskning, åpne protokoller og "
                 "standarder, fri programvare, vitenskapelig utdanning og internasjonalt samarbeid.",
    principles_title="Prinsipper",
    principles=[("Allmennyttig", "ingen kommersielle formål eller gjensidig fordel; alle midler er ugjenkallelig viet formålet."),
                ("Uavhengig", "samarbeid bare der det tjener formålet og bevarer uavhengigheten."),
                ("Åpen", "forskningsresultater, spesifikasjoner og programvare offentliggjøres der det er mulig."),
                ("Transparent", "sporbar dokumentasjon av virksomhet, styring og beslutninger.")],
)

T["uk"] = dict(
    name="Українська",
    foundation="Фундація", people="Люди", contact="Контакти",
    impressum="Правова інформація", privacy="Конфіденційність", statutes="Статут",
    legal_form="Асоціація за швейцарським правом · Цюрих",
    from_="Зі", to_world="до решти світу",
    board="Правління", address="Dufourstrasse 56<br>8008 Цюрих<br>Швейцарія",
    role_pres="Президент і голова правління", role_vp="Віцепрезидент, член правління",
    binding="Юридично обов’язкові версії:", contact_form="форма зворотного зв’язку",
    intro="Gravit Open Network Foundation є незалежною неприбутковою асоціацією з осідком у Цюриху. "
          "Вона досліджує, розвиває та підтримує відкриті наукові й технічні основи для перевірюваної комунікації, "
          "цифрової довіри та надійних автономних систем.",
    p_title="Перевірка",
    p_lead="Уже понад двісті років перевірка є вирішальним чинником поступу: "
           "у науці, праві, фінансах, а сьогодні й у штучному інтелекті.",
    p_body='У Gravit Open Network кожна подія має позначку часу. <a href="{HK}">History Keeper</a> зберігає кожну подію в записі, який '
           'можна лише доповнювати і який ніхто не може переписати. Події класифікуються за своїми параметрами '
           '(<a href="{GR}">подібність Гауера</a>), узгоджені гіпотези посилюються (за зразком <a href="{GR}">алгоритму Гровера</a>), а через '
           'збіжність незалежних доказів істиною визнається те, що витримує перевірку. Як показав Гедель, жодна достатньо потужна формальна '
           'система не може довести кожну істину, яку здатна виразити; тому істину ніколи не просто проголошують, а постійно підтримують '
           'перевіркою.',
    p_truth="Кожен має свою версію фактів. Істина одна.",
    p_quote="Символ легко відполірувати до блиску. Історію не можна стерти.",
    p_method="Ми працюємо так, як заявляємо. У власних дослідженнях, у лабораторних середовищах, у пошуку обґрунтованих теорій і збіжності "
             "різних чинників ми застосовуємо саме ті методи, які пропонуємо, і жодних інших: кожен результат має свою позначку часу та "
             "свою історію, а кожне твердження має бути відтворюваним за допомогою коду. Так ми випробовуємо на собі те, що пропонуємо "
             "людству.",
    p_verify="Будь-хто, будь-коли має мати змогу незалежно перевірити те, що ми довели, обґрунтували й опублікували, не питаючи нас і "
             "не мусячи нам довіряти.",
    p_amodei='Ту саму думку, незалежну перевірку третьою стороною, викладає Даріо Амодеї, генеральний директор Anthropic, в есеї '
             '<a href="{AM}"><em>We Must Pace the Frontier</em></a> (вересень 2026):',
    p_purpose="Наша мета разом зі співзасновниками полягає в тому, щоб створювати тривалі цінності для майбутніх поколінь. "
              "Оскільки ми це заявляємо, ми зобов’язані це виконати.",
    hk_text="Журнал тверджень, який можна лише доповнювати. Кожна перевірка, суперечність і виправлення додаються як новий запис; записи "
            "зчеплені в дерево Меркла (як у Certificate Transparency, RFC 9162), тож будь-яка пізніша зміна виявляється. Час вважається "
            "фактом лише тоді, коли його підтверджують щонайменше два незалежні сервіси позначок часу.",
    gr_text="Класичний пошук гіпотези, яка найкраще узгоджується з незалежними доказами. Подібність Гауера порівнює гіпотези за параметрами "
            "різного типу (числа, категорії, так/ні) на одній шкалі від 0 до 1; гіпотези, узгоджені з цілісною картиною, посилюються "
            "раунд за раундом за ідеєю квантового пошуку Гровера. Він працює на звичайних комп’ютерах і не претендує на квантову перевагу.",
    doc_more="Код і документація на GitHub",
    net_title="Про мережу",
    net_p1="Gravit Open Network є розподіленою інфраструктурою для епістемічного виконання та перевірюваного знання. Вона запроваджує "
           "Epistemic Execution Systems (EES) як стандарт, що зберігає походження, міркування й умови кожного результату, створеного ШІ, "
           "як незмінну структуру, і на якому побудовано інфраструктуру тріади Gravit.",
    net_p2="Перевірка є базовим елементом системи, а істина розглядається як стан, що постійно підтримується, а не як проголошений "
           "результат. Незалежні валідатори діють як епістемічні агенти в багатоагентній системі перевірки, яка перетворює ймовірнісні "
           "результати на стабільні епістемічні стани.",
    net_mainnet="Mainnet: 12 грудня 2026 року, див.",
    about_title="Про Фундацію",
    about_text="Gravit Open Network Foundation є асоціацією відповідно до статей 60 і наступних Цивільного кодексу Швейцарії. Вона має "
               "виключно неприбуткові, наукові, технологічні й освітні цілі та незалежна від політичних партій, органів влади, релігійних "
               "організацій і окремих приватних економічних інтересів.",
    f_form="Правова форма", f_form_v="Асоціація за швейцарським правом (Verein)",
    f_seat="Осідок", f_seat_v="Цюрих, Швейцарія",
    f_founded="Заснована", f_founded_v="12 лютого 2023 року",
    f_address="Адреса",
    purpose_title="Мета",
    purpose_text="Асоціація досліджує, розвиває, документує й підтримує відкриті наукові та технологічні основи для перевірюваної "
                 "комунікації, систем цифрової довіри, розподілених систем, штучного інтелекту, автономних систем, безпечної цифрової "
                 "інфраструктури та незалежної перевірки. Зокрема, вона підтримує незалежні й відтворювані дослідження, відкриті "
                 "протоколи та стандарти, вільне програмне забезпечення, наукову освіту та міжнародну співпрацю.",
    principles_title="Принципи",
    principles=[("Неприбутковість", "жодних комерційних цілей чи взаємної вигоди; усі кошти безповоротно спрямовані на мету."),
                ("Незалежність", "співпраця лише там, де вона служить меті й зберігає незалежність."),
                ("Відкритість", "результати досліджень, специфікації та програмне забезпечення оприлюднюються скрізь, де це можливо."),
                ("Прозорість", "простежувана документація діяльності, управління та рішень.")],
)

T["be"] = dict(
    name="Беларуская",
    foundation="Фундацыя", people="Людзі", contact="Кантакты",
    impressum="Прававая інфармацыя", privacy="Прыватнасць", statutes="Статут",
    legal_form="Асацыяцыя паводле швейцарскага права · Цюрых",
    from_="Са", to_world="у астатні свет",
    board="Праўленне", address="Dufourstrasse 56<br>8008 Цюрых<br>Швейцарыя",
    role_pres="Прэзідэнт і старшыня праўлення", role_vp="Віцэ-прэзідэнт, сябра праўлення",
    binding="Юрыдычна абавязковыя версіі:", contact_form="форма сувязі",
    intro="Gravit Open Network Foundation з’яўляецца незалежнай некамерцыйнай асацыяцыяй з месцазнаходжаннем у Цюрыху. "
          "Яна даследуе, развівае і падтрымлівае адкрытыя навуковыя і тэхнічныя асновы для правяральнай камунікацыі, "
          "лічбавага даверу і надзейных аўтаномных сістэм.",
    p_title="Праверка",
    p_lead="Ужо больш за дзвесце гадоў праверка з’яўляецца вырашальным фактарам прагрэсу: "
           "у навуцы, праве, фінансах, а сёння і ў штучным інтэлекце.",
    p_body='У Gravit Open Network кожная падзея мае адзнаку часу. <a href="{HK}">History Keeper</a> захоўвае кожную падзею ў запісе, '
           'які можна толькі дапаўняць і які ніхто не можа перапісаць. Падзеі класіфікуюцца паводле іх параметраў '
           '(<a href="{GR}">падабенства Гаўэра</a>), узгодненыя гіпотэзы ўзмацняюцца (па ўзоры <a href="{GR}">алгарытму Гровера</a>), а праз '
           'збежнасць незалежных доказаў ісцінай прызнаецца тое, што вытрымлівае праверку. Як паказаў Гёдэль, ніводная дастаткова магутная '
           'фармальная сістэма не можа даказаць кожную ісціну, якую здольная выказаць; таму ісціну ніколі проста не абвяшчаюць, а пастаянна '
           'падтрымліваюць праверкай.',
    p_truth="Кожны мае сваю версію фактаў. Ісціна адна.",
    p_quote="Сімвал лёгка адпаліраваць да бляску. Гісторыю нельга сцерці.",
    p_method="Мы працуем так, як заяўляем. Ва ўласных даследаваннях, у лабараторных асяроддзях, у пошуку абгрунтаваных тэорый і збежнасці "
             "розных фактараў мы ўжываем менавіта тыя метады, якія прапануем, і ніякіх іншых: кожны вынік мае сваю адзнаку часу і сваю "
             "гісторыю, а кожнае сцверджанне павінна быць узнаўляльным з дапамогай кода. Так мы правяраем на сабе тое, што прапануем "
             "чалавецтву.",
    p_verify="Любы чалавек у любы момант павінен мець магчымасць незалежна праверыць тое, што мы даказалі, абгрунтавалі і апублікавалі, "
             "не пытаючыся ў нас і не давяраючы нам.",
    p_amodei='Тую ж думку, незалежную праверку трэцім бокам, выкладае Дарыа Амадэі, генеральны дырэктар Anthropic, у эсэ '
             '<a href="{AM}"><em>We Must Pace the Frontier</em></a> (верасень 2026):',
    p_purpose="Наша мэта разам з сузаснавальнікамі ў тым, каб ствараць трывалыя каштоўнасці для будучых пакаленняў. "
              "Паколькі мы гэта заяўляем, мы абавязаны гэта выканаць.",
    hk_text="Журнал сцверджанняў, які можна толькі дапаўняць. Кожная праверка, супярэчнасць і выпраўленне дадаюцца як новы запіс; запісы "
            "злучаны ў дрэва Меркла (як у Certificate Transparency, RFC 9162), таму любая пазнейшая змена выяўляецца. Час лічыцца фактам "
            "толькі тады, калі яго пацвярджаюць не менш за два незалежныя сэрвісы адзнак часу.",
    gr_text="Класічны пошук гіпотэзы, якая найлепш адпавядае незалежным доказам. Падабенства Гаўэра параўноўвае гіпотэзы па параметрах "
            "рознага тыпу (лікі, катэгорыі, так/не) на адной шкале ад 0 да 1; гіпотэзы, узгодненыя з цэласнай карцінай, узмацняюцца раунд "
            "за раундам па ідэі квантавага пошуку Гровера. Ён працуе на звычайных камп’ютарах і не прэтэндуе на квантавую перавагу.",
    doc_more="Код і дакументацыя на GitHub",
    net_title="Пра сетку",
    net_p1="Gravit Open Network з’яўляецца размеркаванай інфраструктурай для эпістэмічнага выканання і правяральных ведаў. Яна ўводзіць "
           "Epistemic Execution Systems (EES) як стандарт, які захоўвае паходжанне, разважанне і ўмовы кожнага выніку, створанага ШІ, як "
           "нязменную структуру, і на якім пабудавана інфраструктура трыяды Gravit.",
    net_p2="Праверка з’яўляецца базавым элементам сістэмы, а ісціна разглядаецца як стан, які пастаянна падтрымліваецца, а не як абвешчаны "
           "вынік. Незалежныя валідатары дзейнічаюць як эпістэмічныя агенты ў шматагентнай сістэме праверкі, якая ператварае "
           "імавернасныя вынікі ў стабільныя эпістэмічныя станы.",
    net_mainnet="Mainnet: 12 снежня 2026 года, гл.",
    about_title="Пра Фундацыю",
    about_text="Gravit Open Network Foundation з’яўляецца асацыяцыяй паводле артыкулаў 60 і наступных Грамадзянскага кодэкса Швейцарыі. Яна "
               "мае выключна некамерцыйныя, навуковыя, тэхналагічныя і адукацыйныя мэты і незалежная ад палітычных партый, органаў улады, "
               "рэлігійных арганізацый і асобных прыватных эканамічных інтарэсаў.",
    f_form="Прававая форма", f_form_v="Асацыяцыя паводле швейцарскага права (Verein)",
    f_seat="Месцазнаходжанне", f_seat_v="Цюрых, Швейцарыя",
    f_founded="Заснавана", f_founded_v="12 лютага 2023 года",
    f_address="Адрас",
    purpose_title="Мэта",
    purpose_text="Асацыяцыя даследуе, развівае, дакументуе і падтрымлівае адкрытыя навуковыя і тэхналагічныя асновы для правяральнай "
                 "камунікацыі, сістэм лічбавага даверу, размеркаваных сістэм, штучнага інтэлекту, аўтаномных сістэм, бяспечнай лічбавай "
                 "інфраструктуры і незалежнай праверкі. Асабліва яна падтрымлівае незалежныя і ўзнаўляльныя даследаванні, адкрытыя "
                 "пратаколы і стандарты, свабоднае праграмнае забеспячэнне, навуковую адукацыю і міжнароднае супрацоўніцтва.",
    principles_title="Прынцыпы",
    principles=[("Некамерцыйнасць", "ніякіх камерцыйных мэтаў ці ўзаемнай выгады; усе сродкі беспаваротна накіраваны на мэту."),
                ("Незалежнасць", "супрацоўніцтва толькі там, дзе яно служыць мэце і захоўвае незалежнасць."),
                ("Адкрытасць", "вынікі даследаванняў, спецыфікацыі і праграмнае забеспячэнне публікуюцца ўсюды, дзе гэта магчыма."),
                ("Празрыстасць", "прасочваемая дакументацыя дзейнасці, кіравання і рашэнняў.")],
)

T["ru"] = dict(
    name="Русский",
    foundation="Фонд", people="Люди", contact="Контакты",
    impressum="Правовая информация", privacy="Конфиденциальность", statutes="Устав",
    legal_form="Ассоциация по швейцарскому праву · Цюрих",
    from_="Из", to_world="в остальной мир",
    board="Правление", address="Dufourstrasse 56<br>8008 Цюрих<br>Швейцария",
    role_pres="Президент и председатель правления", role_vp="Вице-президент, член правления",
    binding="Юридически обязательные версии:", contact_form="форма обратной связи",
    intro="Gravit Open Network Foundation является независимой некоммерческой ассоциацией с местонахождением в Цюрихе. "
          "Она исследует, развивает и поддерживает открытые научные и технические основы для проверяемой коммуникации, "
          "цифрового доверия и надёжных автономных систем.",
    p_title="Проверка",
    p_lead="Уже более двухсот лет проверка является решающим фактором прогресса: "
           "в науке, праве, финансах, а сегодня и в искусственном интеллекте.",
    p_body='В Gravit Open Network каждое событие несёт метку времени. <a href="{HK}">History Keeper</a> хранит каждое событие в записи, '
           'которую можно только дополнять и которую никто не может переписать. События классифицируются по своим параметрам '
           '(<a href="{GR}">сходство Гауэра</a>), согласованные гипотезы усиливаются (по образцу <a href="{GR}">алгоритма Гровера</a>), а через '
           'сходимость независимых доказательств истиной признаётся то, что выдерживает проверку. Как показал Гёдель, ни одна достаточно '
           'мощная формальная система не может доказать каждую истину, которую способна выразить; поэтому истину никогда не просто '
           'провозглашают, а непрерывно поддерживают проверкой.',
    p_truth="У каждого своя версия фактов. Истина одна.",
    p_quote="Символ легко отполировать до блеска. Историю нельзя стереть.",
    p_method="Мы работаем так, как заявляем. В собственных исследованиях, в лабораторных средах, в поиске обоснованных теорий и согласия "
             "разных факторов мы применяем именно те методы, которые предлагаем, и никакие другие: каждый результат несёт свою метку "
             "времени и свою историю, а каждое утверждение должно воспроизводиться кодом. Так мы проверяем на себе то, что предлагаем "
             "человечеству.",
    p_verify="Любой человек в любой момент должен иметь возможность независимо проверить то, что мы доказали, обосновали и опубликовали, "
             "не спрашивая нас и не доверяя нам.",
    p_amodei='Ту же мысль, независимую проверку третьей стороной, излагает Дарио Амодеи, генеральный директор Anthropic, в эссе '
             '<a href="{AM}"><em>We Must Pace the Frontier</em></a> (сентябрь 2026):',
    p_purpose="Наша цель вместе с сооснователями состоит в том, чтобы создавать долговечные ценности для будущих поколений. "
              "Поскольку мы это заявляем, мы обязаны это выполнить.",
    hk_text="Журнал утверждений, который можно только дополнять. Каждая проверка, противоречие и исправление добавляются как новая запись; "
            "записи сцеплены в дерево Меркла (как в Certificate Transparency, RFC 9162), поэтому любое последующее изменение обнаруживается. "
            "Время считается фактом, только когда его подтверждают не менее двух независимых служб меток времени.",
    gr_text="Классический поиск гипотезы, которая лучше всего согласуется с независимыми доказательствами. Сходство Гауэра сравнивает "
            "гипотезы по параметрам разного рода (числа, категории, да/нет) на одной шкале от 0 до 1; гипотезы, согласованные с общей "
            "картиной, усиливаются раунд за раундом по идее квантового поиска Гровера. Он работает на обычных компьютерах и не претендует "
            "на квантовое ускорение.",
    doc_more="Код и документация на GitHub",
    net_title="О сети",
    net_p1="Gravit Open Network является распределённой инфраструктурой для эпистемического исполнения и проверяемого знания. Она вводит "
           "Epistemic Execution Systems (EES) как стандарт, который сохраняет происхождение, рассуждение и условия каждого результата, "
           "созданного ИИ, как неизменяемую структуру, и на котором построена инфраструктура триады Gravit.",
    net_p2="Проверка является базовым элементом системы, а истина рассматривается как непрерывно поддерживаемое состояние, а не как "
           "провозглашённый результат. Независимые валидаторы действуют как эпистемические агенты в многоагентной системе проверки, которая "
           "превращает вероятностные результаты в устойчивые эпистемические состояния.",
    net_mainnet="Mainnet: 12 декабря 2026 года, см.",
    about_title="О Фонде",
    about_text="Gravit Open Network Foundation является ассоциацией в смысле статей 60 и следующих Гражданского кодекса Швейцарии. Она "
               "преследует исключительно некоммерческие, научные, технологические и образовательные цели и независима от политических "
               "партий, органов власти, религиозных организаций и отдельных частных экономических интересов.",
    f_form="Правовая форма", f_form_v="Ассоциация по швейцарскому праву (Verein)",
    f_seat="Местонахождение", f_seat_v="Цюрих, Швейцария",
    f_founded="Основана", f_founded_v="12 февраля 2023 года",
    f_address="Адрес",
    purpose_title="Цель",
    purpose_text="Ассоциация исследует, развивает, документирует и поддерживает открытые научные и технологические основы для проверяемой "
                 "коммуникации, систем цифрового доверия, распределённых систем, искусственного интеллекта, автономных систем, безопасной "
                 "цифровой инфраструктуры и независимой проверки. В частности, она поддерживает независимые и воспроизводимые исследования, "
                 "открытые протоколы и стандарты, свободное программное обеспечение, научное образование и международное сотрудничество.",
    principles_title="Принципы",
    principles=[("Некоммерческий характер", "никаких коммерческих целей или взаимной выгоды; все средства безвозвратно направлены на цель."),
                ("Независимость", "сотрудничество только там, где оно служит цели и сохраняет независимость."),
                ("Открытость", "результаты исследований, спецификации и программное обеспечение публикуются везде, где это возможно."),
                ("Прозрачность", "прослеживаемая документация деятельности, управления и решений.")],
)

T["ja"] = dict(
    name="日本語",
    foundation="財団", people="人々", contact="お問い合わせ",
    impressum="法的情報", privacy="プライバシー", statutes="定款",
    legal_form="スイス法に基づく社団 · チューリッヒ",
    from_="スイスから", to_world="世界へ",
    board="理事会", address="Dufourstrasse 56<br>8008 Zürich<br>スイス",
    role_pres="会長、理事長", role_vp="副会長、理事",
    binding="法的拘束力のある版:", contact_form="お問い合わせフォーム",
    intro="Gravit Open Network Foundation は、チューリッヒに本拠を置く独立した非営利の社団です。"
          "検証可能なコミュニケーション、デジタルな信頼、そして信頼できる自律システムのための、"
          "開かれた科学的・技術的基盤を研究し、開発し、推進しています。",
    p_title="検証",
    p_lead="二百年以上にわたり、検証は進歩を決定づける要因でした。"
           "科学において、法において、金融において、そして今日では人工知能において。",
    p_body='Gravit Open Network では、すべての出来事がタイムスタンプを持ちます。<a href="{HK}">History Keeper</a> は、追記しかできず'
           '誰も書き換えられない記録の中に、すべての出来事を保存します。出来事はそのパラメータによって分類され'
           '（<a href="{GR}">ガワー類似度</a>）、整合的な仮説は増幅され（<a href="{GR}">グローバーのアルゴリズム</a>に倣って）、'
           '独立した証拠が収束することによって、検証に耐えたものが真実として確定されます。ゲーデルが示したように、十分に強力な'
           '形式体系は、それが表現できるすべての真理を証明することはできません。だからこそ、真実は決して単に宣言されるのではなく、'
           '検証によって絶えず保たれるのです。',
    p_truth="誰もが自分なりの事実を持っています。真実はひとつです。",
    p_quote="象徴は簡単に磨き上げて輝かせることができます。しかし歴史は消すことができません。",
    p_method="私たちは、宣言したとおりに働きます。自らの研究において、実験環境において、確かな理論と異なる要因の収束を探る中で、"
             "私たちは提案している方法そのものだけを用い、ほかの方法は用いません。すべての結果はタイムスタンプと履歴を持ち、"
             "すべての主張はコードによって再現可能でなければなりません。こうして私たちは、人類に提供するものをまず自分自身で試しています。",
    p_verify="誰もが、いつでも、私たちが証明し、根拠を示し、公表したことを、私たちに尋ねることなく、私たちを信頼する必要もなく、"
             "独立して検証できなければなりません。",
    p_amodei='同じ考え、すなわち第三者による独立した検証は、Anthropic の CEO であるダリオ・アモデイが '
             '<a href="{AM}"><em>We Must Pace the Frontier</em></a>（2026年9月）で述べています。',
    p_purpose="私たちの目的は、共同創設者とともに、未来の世代のために永続する価値を生み出すことです。"
              "それを宣言する以上、私たちには果たす責任があります。",
    hk_text="追記のみが可能な主張の記録簿です。すべての確認、矛盾、訂正は新しい項目として追加され、項目はマークル木で連結されます"
            "（Certificate Transparency、RFC 9162 と同様）。そのため、過去の項目への後からの変更はすべて検出されます。時刻は、"
            "少なくとも二つの独立したタイムスタンプ局が確認したときにはじめて事実とみなされます。",
    gr_text="独立した証拠に最もよく合う仮説を探す古典的な探索です。ガワー類似度は、種類の異なるパラメータ（数値、カテゴリ、はい/いいえ）"
            "にわたって仮説を 0 から 1 の一つの尺度で比較します。全体像と整合する仮説は、グローバーの量子探索の考え方に倣い、"
            "回を重ねるごとに増幅されます。通常のコンピュータで動作し、量子的な高速化は主張しません。",
    doc_more="GitHub のコードとドキュメント",
    net_title="ネットワークについて",
    net_p1="Gravit Open Network は、認識的実行と検証可能な知識のための分散型インフラです。AI が生成したあらゆる出力の起源、推論、"
           "条件を不変の構造として保存する標準として Epistemic Execution Systems（EES）を導入し、その上に Gravit トライアドの"
           "インフラが築かれています。",
    net_p2="検証はシステムの基本要素であり、真実は宣言された結果ではなく、絶えず保たれる状態として扱われます。独立したバリデーターは、"
           "確率的な出力を安定した認識状態へと変換するマルチエージェント検証システムの中で、認識エージェントとして働きます。",
    net_mainnet="メインネット: 2026年12月12日。詳しくは",
    about_title="財団について",
    about_text="Gravit Open Network Foundation は、スイス民法典第60条以下に基づく社団です。もっぱら非営利、科学、技術、教育の目的を"
               "追求し、政党、官庁、宗教団体、個別の私的経済利益から独立しています。",
    f_form="法的形態", f_form_v="スイス法に基づく社団（Verein）",
    f_seat="所在地", f_seat_v="スイス、チューリッヒ",
    f_founded="設立", f_founded_v="2023年2月12日",
    f_address="住所",
    purpose_title="目的",
    purpose_text="本社団は、検証可能なコミュニケーション、デジタル信頼システム、分散システム、人工知能、自律システム、安全なデジタル"
                 "インフラ、そして独立した検証のための、開かれた科学的・技術的基盤を研究し、開発し、記録し、推進します。とりわけ、"
                 "独立した再現可能な研究、オープンなプロトコルと標準、自由ソフトウェア、科学教育、国際協力を支援します。",
    principles_title="原則",
    principles=[("非営利", "商業的または相互利益の目的は持たず、すべての資金は撤回不能な形で目的に充てられます。"),
                ("独立", "目的に資し、独立性を保つ場合にのみ協力します。"),
                ("オープン", "研究成果、仕様、ソフトウェアは可能な限り公開します。"),
                ("透明", "活動、ガバナンス、意思決定を追跡可能な形で記録します。")],
)

T["ko"] = dict(
    name="한국어",
    foundation="재단", people="사람들", contact="연락처",
    impressum="법적 고지", privacy="개인정보 보호", statutes="정관",
    legal_form="스위스 법에 따른 협회 · 취리히",
    from_="스위스에서", to_world="세계로",
    board="이사회", address="Dufourstrasse 56<br>8008 Zürich<br>스위스",
    role_pres="회장 겸 이사회 의장", role_vp="부회장, 이사",
    binding="법적 구속력이 있는 버전:", contact_form="문의 양식",
    intro="Gravit Open Network Foundation은 취리히에 본부를 둔 독립 비영리 협회입니다. "
          "검증 가능한 커뮤니케이션, 디지털 신뢰, 신뢰할 수 있는 자율 시스템을 위한 "
          "개방형 과학·기술 기반을 연구하고, 개발하고, 장려합니다.",
    p_title="검증",
    p_lead="이백 년이 넘는 동안 검증은 진보의 결정적 요인이었습니다. "
           "과학에서, 법에서, 금융에서, 그리고 오늘날 인공지능에서.",
    p_body='Gravit Open Network에서는 모든 사건이 타임스탬프를 가집니다. <a href="{HK}">History Keeper</a>는 추가만 가능하고 아무도 '
           '다시 쓸 수 없는 기록에 모든 사건을 보존합니다. 사건은 매개변수에 따라 분류되고(<a href="{GR}">가워 유사도</a>), 일관된 가설은 '
           '증폭되며(<a href="{GR}">그로버 알고리즘</a>에서 착안), 독립적인 증거들이 수렴함으로써 검증을 견뎌 낸 것이 진실로 확립됩니다. '
           '괴델이 보였듯이, 충분히 강력한 형식 체계는 그것이 표현할 수 있는 모든 진리를 증명할 수 없습니다. 그래서 진실은 결코 단순히 '
           '선언되지 않고, 검증을 통해 끊임없이 유지됩니다.',
    p_truth="누구나 자신만의 사실을 가지고 있습니다. 진실은 하나입니다.",
    p_quote="상징은 쉽게 광이 나도록 닦을 수 있습니다. 역사는 지울 수 없습니다.",
    p_method="우리는 선언한 대로 일합니다. 우리 자신의 연구에서, 실험 환경에서, 견고한 이론과 서로 다른 요인들의 수렴을 찾는 과정에서, "
             "우리는 우리가 제안하는 방법만을 사용하며 다른 방법은 쓰지 않습니다. 모든 결과는 타임스탬프와 이력을 가지며, 모든 주장은 "
             "코드로 재현할 수 있어야 합니다. 이렇게 우리는 인류에게 제공하는 것을 먼저 우리 자신에게 시험합니다.",
    p_verify="누구든지 언제든지, 우리가 증명하고 근거를 제시하고 공개한 것을 우리에게 묻지 않고, 우리를 신뢰할 필요도 없이 독립적으로 "
             "검증할 수 있어야 합니다.",
    p_amodei='같은 생각, 즉 제3자에 의한 독립적인 검증은 Anthropic의 CEO 다리오 아모데이가 '
             '<a href="{AM}"><em>We Must Pace the Frontier</em></a>(2026년 9월)에서 밝히고 있습니다.',
    p_purpose="우리의 목적은 공동 창립자들과 함께 미래 세대를 위한 지속적인 가치를 만드는 것입니다. "
              "우리가 이를 선언하는 만큼, 우리는 이를 이행할 의무가 있습니다.",
    hk_text="추가만 가능한 주장들의 기록부입니다. 모든 확인, 모순, 정정은 새 항목으로 추가되며, 항목들은 머클 트리로 연결됩니다"
            "(Certificate Transparency, RFC 9162와 같이). 따라서 과거 항목에 대한 이후의 모든 변경이 드러납니다. 시각은 적어도 두 곳의 "
            "독립적인 타임스탬프 기관이 확인했을 때에만 사실로 인정됩니다.",
    gr_text="독립적인 증거에 가장 잘 맞는 가설을 찾는 고전적 탐색입니다. 가워 유사도는 서로 다른 종류의 매개변수(숫자, 범주, 예/아니요)에 "
            "걸쳐 가설들을 0에서 1까지의 하나의 척도로 비교합니다. 전체 그림과 일관된 가설은 그로버의 양자 탐색 아이디어에 따라 "
            "회차마다 증폭됩니다. 일반 컴퓨터에서 실행되며 양자적 속도 향상을 주장하지 않습니다.",
    doc_more="GitHub의 코드와 문서",
    net_title="네트워크 소개",
    net_p1="Gravit Open Network는 인식적 실행과 검증 가능한 지식을 위한 분산 인프라입니다. AI가 생성한 모든 결과의 출처, 추론, 조건을 "
           "변경할 수 없는 구조로 보존하는 표준인 Epistemic Execution Systems(EES)를 도입하며, 그 위에 Gravit 트라이어드 인프라가 "
           "구축됩니다.",
    net_p2="검증은 시스템의 기본 요소이며, 진실은 선언된 결과가 아니라 끊임없이 유지되는 상태로 다루어집니다. 독립적인 검증자들은 확률적 "
           "결과를 안정된 인식 상태로 바꾸는 다중 에이전트 검증 시스템 안에서 인식 에이전트로 활동합니다.",
    net_mainnet="메인넷: 2026년 12월 12일, 참조",
    about_title="재단 소개",
    about_text="Gravit Open Network Foundation은 스위스 민법 제60조 이하에 따른 협회입니다. 오로지 비영리, 과학, 기술, 교육 목적만을 "
               "추구하며, 정당, 관공서, 종교 단체 및 개별 민간 경제적 이해관계로부터 독립되어 있습니다.",
    f_form="법적 형태", f_form_v="스위스 법에 따른 협회(Verein)",
    f_seat="소재지", f_seat_v="스위스 취리히",
    f_founded="설립", f_founded_v="2023년 2월 12일",
    f_address="주소",
    purpose_title="목적",
    purpose_text="본 협회는 검증 가능한 커뮤니케이션, 디지털 신뢰 시스템, 분산 시스템, 인공지능, 자율 시스템, 안전한 디지털 인프라, "
                 "독립적 검증을 위한 개방형 과학·기술 기반을 연구하고, 개발하고, 문서화하고, 장려합니다. 특히 독립적이고 재현 가능한 "
                 "연구, 개방형 프로토콜과 표준, 자유 소프트웨어, 과학 교육, 국제 협력을 지원합니다.",
    principles_title="원칙",
    principles=[("비영리", "상업적 목적이나 상호 이익 목적이 없으며, 모든 자금은 취소할 수 없게 목적에 사용됩니다."),
                ("독립", "목적에 부합하고 독립성을 지키는 경우에만 협력합니다."),
                ("개방", "연구 결과, 명세, 소프트웨어는 가능한 한 공개합니다."),
                ("투명", "활동, 거버넌스, 의사결정을 추적 가능하게 문서화합니다.")],
)

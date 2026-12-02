"""General-information pages, part B: sl, sr, hu, lt, lv, et."""

T = {}

T["sl"] = dict(
    name="Slovenščina",
    foundation="Fundacija", people="Ljudje", contact="Kontakt",
    impressum="Pravno obvestilo", privacy="Zasebnost", statutes="Statut",
    legal_form="Društvo po švicarskem pravu · Zürich",
    from_="Iz", to_world="v preostali svet",
    board="Upravni odbor", address="Dufourstrasse 56<br>8008 Zürich<br>Švica",
    role_pres="Predsednik upravnega odbora", role_vp="Podpredsednik, član upravnega odbora",
    binding="Pravno zavezujoče različice:", contact_form="kontaktni obrazec",
    intro="Gravit Open Network Foundation je neodvisno neprofitno društvo s sedežem v Zürichu. "
          "Raziskuje, razvija in spodbuja odprte znanstvene in tehnične temelje za preverljivo komunikacijo, "
          "digitalno zaupanje in zaupanja vredne avtonomne sisteme.",
    p_title="Preverjanje",
    p_lead="Že več kot dvesto let je preverjanje odločilni dejavnik napredka: "
           "v znanosti, pravu, financah in danes v umetni inteligenci.",
    p_body='V Gravit Open Network ima vsak dogodek časovni žig. <a href="{HK}">History Keeper</a> hrani vsak dogodek v zapisu, '
           'ki ga je mogoče samo dopolnjevati in ga nihče ne more prepisati. Dogodki se razvrščajo po svojih parametrih '
           '(<a href="{GR}">Gowerjeva podobnost</a>), skladne hipoteze se krepijo (po zgledu <a href="{GR}">Groverjevega algoritma</a>), '
           's konvergenco neodvisnih dokazov pa se kot resnica ugotovi tisto, kar prestane preverjanje. Kot je pokazal Gödel, noben '
           'dovolj močan formalni sistem ne more dokazati vsake resnice, ki jo lahko izrazi; zato se resnica nikoli preprosto ne razglasi, '
           'temveč jo preverjanje nenehno vzdržuje.',
    p_truth="Vsak ima svojo različico dejstev. Resnica je ena.",
    p_quote="Simbol je mogoče zlahka spolirati do sijaja. Zgodovine ni mogoče izbrisati.",
    p_method="Delamo tako, kot izjavljamo. V lastnih raziskavah, v laboratorijskih okoljih, pri iskanju trdnih teorij in skladnosti med "
             "različnimi dejavniki uporabljamo natanko metode, ki jih predlagamo, in nobenih drugih: vsak rezultat ima svoj časovni žig "
             "in svojo zgodovino, vsaka trditev pa mora biti ponovljiva s kodo. Tako na sebi preizkušamo to, kar ponujamo človeštvu.",
    p_verify="Vsakdo mora kadar koli imeti možnost neodvisno preveriti, kar smo dokazali, utemeljili in objavili, ne da bi nas vprašal "
             "in ne da bi nam moral zaupati.",
    p_amodei='Isto misel, neodvisno preverjanje s strani tretje osebe, izraža Dario Amodei, izvršni direktor družbe Anthropic, v eseju '
             '<a href="{AM}"><em>We Must Pace the Frontier</em></a> (september 2026):',
    p_purpose="Naš namen je skupaj s soustanovitelji ustvarjati trajne vrednote za prihodnje generacije. "
              "Ker to izjavljamo, smo dolžni to uresničiti.",
    hk_text="Dnevnik trditev, ki ga je mogoče samo dopolnjevati. Vsako preverjanje, protislovje in popravek se doda kot nov vnos; vnosi so "
            "povezani v Merklovo drevo (kot pri Certificate Transparency, RFC 9162), zato se vsaka poznejša sprememba odkrije. Čas velja "
            "za dejstvo šele, ko ga potrdita vsaj dva neodvisna izdajatelja časovnih žigov.",
    gr_text="Klasično iskanje hipoteze, ki se najbolje ujema z neodvisnimi dokazi. Gowerjeva podobnost primerja hipoteze po parametrih "
            "različnih vrst (števila, kategorije, da/ne) na eni lestvici od 0 do 1; hipoteze, skladne s celotno sliko, se krog za krogom "
            "krepijo po zamisli Groverjevega kvantnega iskanja. Deluje na običajnih računalnikih in ne trdi, da ima kvantno prednost.",
    doc_more="Koda in dokumentacija na GitHubu",
    net_title="O omrežju",
    net_p1="Gravit Open Network je porazdeljena infrastruktura za epistemsko izvajanje in preverljivo znanje. Uvaja Epistemic Execution "
           "Systems (EES) kot standard, ki ohranja izvor, utemeljitev in pogoje vsakega rezultata, ki ga ustvari UI, kot nespremenljivo "
           "strukturo, in na katerem temelji infrastruktura triade Gravit.",
    net_p2="Preverjanje je osnovni gradnik sistema, resnica pa se obravnava kot nenehno vzdrževano stanje in ne kot razglašen rezultat. "
           "Neodvisni validatorji delujejo kot epistemski agenti v večagentnem sistemu preverjanja, ki verjetnostne rezultate pretvarja "
           "v stabilna epistemska stanja.",
    net_mainnet="Mainnet: 12. december 2026, glej",
    about_title="O fundaciji",
    about_text="Gravit Open Network Foundation je društvo po členih 60 in naslednjih švicarskega civilnega zakonika. Zasleduje izključno "
               "neprofitne, znanstvene, tehnološke in izobraževalne namene ter je neodvisna od političnih strank, oblasti, verskih "
               "organizacij in posameznih zasebnih gospodarskih interesov.",
    f_form="Pravna oblika", f_form_v="Društvo po švicarskem pravu (Verein)",
    f_seat="Sedež", f_seat_v="Zürich, Švica",
    f_founded="Ustanovljena", f_founded_v="12. februarja 2023",
    f_address="Naslov",
    purpose_title="Namen",
    purpose_text="Društvo raziskuje, razvija, dokumentira in spodbuja odprte znanstvene in tehnološke temelje za preverljivo komunikacijo, "
                 "sisteme digitalnega zaupanja, porazdeljene sisteme, umetno inteligenco, avtonomne sisteme, varno digitalno "
                 "infrastrukturo in neodvisno preverjanje. Posebej podpira neodvisne in ponovljive raziskave, odprte protokole in "
                 "standarde, prosto programje, znanstveno izobraževanje in mednarodno sodelovanje.",
    principles_title="Načela",
    principles=[("Neprofitnost", "brez komercialnih ali vzajemno koristnih namenov; vsa sredstva so nepreklicno namenjena namenu."),
                ("Neodvisnost", "sodelovanje le, kadar služi namenu in ohranja neodvisnost."),
                ("Odprtost", "rezultati raziskav, specifikacije in programje se objavljajo, kjer koli je mogoče."),
                ("Preglednost", "sledljiva dokumentacija dejavnosti, upravljanja in odločitev.")],
)

T["sr"] = dict(
    name="Српски",
    foundation="Фондација", people="Људи", contact="Контакт",
    impressum="Правно обавештење", privacy="Приватност", statutes="Статут",
    legal_form="Удружење по швајцарском праву · Цирих",
    from_="Из", to_world="у остатак света",
    board="Управни одбор", address="Dufourstrasse 56<br>8008 Цирих<br>Швајцарска",
    role_pres="Председник управног одбора", role_vp="Потпредседник, члан управног одбора",
    binding="Правно обавезујуће верзије:", contact_form="образац за контакт",
    intro="Gravit Open Network Foundation је независно непрофитно удружење са седиштем у Цириху. "
          "Истражује, развија и подстиче отворене научне и техничке основе за проверљиву комуникацију, "
          "дигитално поверење и поуздане аутономне системе.",
    p_title="Провера",
    p_lead="Већ више од двеста година провера је одлучујући чинилац напретка: "
           "у науци, праву, финансијама, а данас у вештачкој интелигенцији.",
    p_body='У Gravit Open Network сваки догађај носи временски жиг. <a href="{HK}">History Keeper</a> чува сваки догађај у запису '
           'који се може само допуњавати и који нико не може преписати. Догађаји се разврставају према својим параметрима '
           '(<a href="{GR}">Гауерова сличност</a>), доследне хипотезе се појачавају (по узору на <a href="{GR}">Гроверов алгоритам</a>), '
           'а кроз сусретање независних доказа као истина се утврђује оно што издржи проверу. Као што је Гедел показао, ниједан довољно '
           'моћан формални систем не може доказати сваку истину коју може да изрази; зато се истина никада не проглашава тек тако, већ се '
           'провером непрекидно одржава.',
    p_truth="Свако има своју верзију чињеница. Истина је једна.",
    p_quote="Симбол се лако може углачати до сјаја. Историја се не може избрисати.",
    p_method="Радимо онако како изјављујемо. У сопственом истраживању, у лабораторијским окружењима, у потрази за чврстим теоријама и "
             "сагласношћу различитих чинилаца примењујемо управо методе које предлажемо, и ниједне друге: сваки резултат носи свој "
             "временски жиг и своју историју, а свака тврдња мора бити поновљива кодом. Тако на себи испитујемо оно што нудимо човечанству.",
    p_verify="Свако, у било ком тренутку, мора моћи да независно провери оно што смо доказали, образложили и објавили, без питања нама "
             "и без потребе да нам верује.",
    p_amodei='Исту мисао, независну проверу од стране треће стране, износи Дарио Амодеи, извршни директор компаније Anthropic, у есеју '
             '<a href="{AM}"><em>We Must Pace the Frontier</em></a> (септембар 2026):',
    p_purpose="Наш циљ је да заједно са суоснивачима стварамо трајне вредности за будуће генерације. "
              "Пошто то изјављујемо, обавезни смо да то и испунимо.",
    hk_text="Дневник тврдњи који се може само допуњавати. Свака провера, противречност и исправка додаје се као нови унос; уноси су "
            "повезани у Меркелово стабло (као у Certificate Transparency, RFC 9162), па се свака каснија измена открива. Време важи као "
            "чињеница тек када га потврде најмање два независна издаваоца временских жигова.",
    gr_text="Класична претрага хипотезе која најбоље одговара независним доказима. Гауерова сличност пореди хипотезе по параметрима "
            "различите врсте (бројеви, категорије, да/не) на једној скали од 0 до 1; хипотезе доследне целокупној слици појачавају се из "
            "круга у круг, по идеји Гроверове квантне претраге. Ради на обичним рачунарима и не тврди да има квантну предност.",
    doc_more="Код и документација на GitHub-у",
    net_title="О мрежи",
    net_p1="Gravit Open Network је дистрибуирана инфраструктура за епистемичко извршавање и проверљиво знање. Уводи Epistemic Execution "
           "Systems (EES) као стандард који чува порекло, образложење и услове сваког резултата насталог помоћу ВИ као непроменљиву "
           "структуру, и на коме почива инфраструктура тријаде Gravit.",
    net_p2="Провера је основни градивни елемент система, а истина се посматра као стање које се непрекидно одржава, а не као проглашени "
           "резултат. Независни валидатори делују као епистемички агенти у вишеагентском систему провере који вероватносне резултате "
           "претвара у стабилна епистемичка стања.",
    net_mainnet="Mainnet: 12. децембар 2026, видети",
    about_title="О фондацији",
    about_text="Gravit Open Network Foundation је удружење у смислу члана 60 и даље швајцарског Грађанског законика. Има искључиво "
               "непрофитне, научне, технолошке и образовне циљеве и независна је од политичких странака, власти, верских организација "
               "и појединачних приватних економских интереса.",
    f_form="Правни облик", f_form_v="Удружење по швајцарском праву (Verein)",
    f_seat="Седиште", f_seat_v="Цирих, Швајцарска",
    f_founded="Основана", f_founded_v="12. фебруара 2023.",
    f_address="Адреса",
    purpose_title="Циљ",
    purpose_text="Удружење истражује, развија, документује и подстиче отворене научне и технолошке основе за проверљиву комуникацију, "
                 "системе дигиталног поверења, дистрибуиране системе, вештачку интелигенцију, аутономне системе, безбедну дигиталну "
                 "инфраструктуру и независну проверу. Посебно подржава независна и поновљива истраживања, отворене протоколе и "
                 "стандарде, слободни софтвер, научно образовање и међународну сарадњу.",
    principles_title="Начела",
    principles=[("Непрофитност", "без комерцијалних или узајамно корисних циљева; сва средства су неопозиво намењена циљу."),
                ("Независност", "сарадња само тамо где служи циљу и чува независност."),
                ("Отвореност", "резултати истраживања, спецификације и софтвер објављују се где год је то могуће."),
                ("Транспарентност", "следљива документација активности, управљања и одлука.")],
)

T["hu"] = dict(
    name="Magyar",
    foundation="Alapítvány", people="Személyek", contact="Kapcsolat",
    impressum="Jogi nyilatkozat", privacy="Adatvédelem", statutes="Alapszabály",
    legal_form="Svájci jog szerinti egyesület · Zürich",
    from_="Svájcból", to_world="a világ többi részébe",
    board="Elnökség", address="Dufourstrasse 56<br>8008 Zürich<br>Svájc",
    role_pres="Elnök, az elnökség elnöke", role_vp="Alelnök, az elnökség tagja",
    binding="Jogilag kötelező változatok:", contact_form="kapcsolatfelvételi űrlap",
    intro="A Gravit Open Network Foundation független, nonprofit egyesület, székhelye Zürich. "
          "Nyílt tudományos és műszaki alapokat kutat, fejleszt és támogat az ellenőrizhető kommunikáció, "
          "a digitális bizalom és a megbízható autonóm rendszerek számára.",
    p_title="Ellenőrzés",
    p_lead="Több mint kétszáz éve az ellenőrzés a haladás döntő tényezője: "
           "a tudományban, a jogban, a pénzügyekben, ma pedig a mesterséges intelligenciában.",
    p_body='A Gravit Open Networkben minden esemény időbélyeget kap. A <a href="{HK}">History Keeper</a> minden eseményt olyan '
           'nyilvántartásban őriz meg, amelyhez csak hozzáfűzni lehet, és amelyet senki sem írhat át. Az eseményeket paramétereik szerint '
           'osztályozzuk (<a href="{GR}">Gower-hasonlóság</a>), a következetes hipotéziseket megerősítjük (a <a href="{GR}">Grover-algoritmus</a> '
           'mintájára), és a független bizonyítékok összetartása révén az számít igazságnak, ami kiállja az ellenőrzést. Ahogy Gödel '
           'megmutatta, egyetlen kellően erős formális rendszer sem bizonyíthat be minden igazságot, amelyet ki tud fejezni; ezért az '
           'igazságot soha nem egyszerűen kinyilvánítjuk, hanem az ellenőrzés folyamatosan fenntartja.',
    p_truth="Mindenkinek megvan a maga változata a tényekről. Az igazság egy.",
    p_quote="Egy szimbólumot könnyű fényesre polírozni. A történelmet nem lehet kitörölni.",
    p_method="Úgy dolgozunk, ahogy kijelentjük. Saját kutatásunkban, laboratóriumi környezetben, megalapozott elméletek és a különböző "
             "tényezők összhangjának keresésében pontosan azokat a módszereket alkalmazzuk, amelyeket javaslunk, és semmi mást: minden "
             "eredmény hordozza időbélyegét és történetét, és minden állításnak kóddal reprodukálhatónak kell lennie. Így magunkon "
             "próbáljuk ki, amit az emberiségnek kínálunk.",
    p_verify="Bárkinek, bármikor, függetlenül ellenőriznie kell tudnia, amit bebizonyítottunk, megindokoltunk és közzétettünk, anélkül, "
             "hogy megkérdezne minket, és anélkül, hogy bíznia kellene bennünk.",
    p_amodei='Ugyanezt a gondolatot, a harmadik fél általi független ellenőrzést, Dario Amodei, az Anthropic vezérigazgatója fogalmazza '
             'meg a <a href="{AM}"><em>We Must Pace the Frontier</em></a> című írásában (2026. szeptember):',
    p_purpose="Célunk, alapítótársainkkal együtt, hogy tartós értéket teremtsünk a jövő nemzedékei számára. "
              "Mivel ezt kijelentjük, kötelességünk teljesíteni.",
    hk_text="Állítások naplója, amelyhez csak hozzáfűzni lehet. Minden ellenőrzés, ellentmondás és javítás új bejegyzésként kerül be; a "
            "bejegyzések Merkle-fába vannak láncolva (mint a Certificate Transparency esetében, RFC 9162), így minden utólagos módosítás "
            "kiderül. Egy időpont csak akkor számít ténynek, ha legalább két független időbélyeg-szolgáltató megerősíti.",
    gr_text="Klasszikus keresés arra a hipotézisre, amely a legjobban illeszkedik a független bizonyítékokhoz. A Gower-hasonlóság különböző "
            "fajtájú paraméterek (számok, kategóriák, igen/nem) alapján, egyetlen 0 és 1 közötti skálán hasonlítja össze a hipotéziseket; "
            "az egész képpel összhangban lévő hipotézisek körről körre erősödnek, a Grover-féle kvantumkeresés ötlete szerint. Közönséges "
            "számítógépeken fut, és nem állít kvantumelőnyt.",
    doc_more="Kód és dokumentáció a GitHubon",
    net_title="A hálózatról",
    net_p1="A Gravit Open Network elosztott infrastruktúra az episztemikus végrehajtáshoz és az ellenőrizhető tudáshoz. Bevezeti az "
           "Epistemic Execution Systems (EES) szabványt, amely minden MI által létrehozott eredmény eredetét, indoklását és feltételeit "
           "megváltoztathatatlan szerkezetként őrzi meg, és amelyre a Gravit-triád infrastruktúrája épül.",
    net_p2="Az ellenőrzés a rendszer alapeleme, az igazságot pedig folyamatosan fenntartott állapotnak tekintjük, nem kinyilvánított "
           "eredménynek. Független validátorok episztemikus ágensként működnek egy többágenses ellenőrző rendszerben, amely a "
           "valószínűségi eredményeket stabil episztemikus állapotokká alakítja.",
    net_mainnet="Mainnet: 2026. december 12., lásd",
    about_title="Az alapítványról",
    about_text="A Gravit Open Network Foundation a svájci Polgári Törvénykönyv 60. és következő cikkei szerinti egyesület. Kizárólag "
               "nonprofit, tudományos, technológiai és oktatási célokat követ, és független a politikai pártoktól, a hatóságoktól, a "
               "vallási szervezetektől és az egyéni magángazdasági érdekektől.",
    f_form="Jogi forma", f_form_v="Svájci jog szerinti egyesület (Verein)",
    f_seat="Székhely", f_seat_v="Zürich, Svájc",
    f_founded="Alapítva", f_founded_v="2023. február 12.",
    f_address="Cím",
    purpose_title="Cél",
    purpose_text="Az egyesület nyílt tudományos és technológiai alapokat kutat, fejleszt, dokumentál és támogat az ellenőrizhető "
                 "kommunikáció, a digitális bizalmi rendszerek, az elosztott rendszerek, a mesterséges intelligencia, az autonóm rendszerek, "
                 "a biztonságos digitális infrastruktúra és a független ellenőrzés számára. Különösen támogatja a független és "
                 "reprodukálható kutatást, a nyílt protokollokat és szabványokat, a szabad szoftvert, a tudományos oktatást és a "
                 "nemzetközi együttműködést.",
    principles_title="Alapelvek",
    principles=[("Nonprofit", "nincs üzleti vagy kölcsönös haszonszerzési cél; minden forrás visszavonhatatlanul a célt szolgálja."),
                ("Független", "együttműködés csak ott, ahol a célt szolgálja és megőrzi a függetlenséget."),
                ("Nyílt", "a kutatási eredményeket, specifikációkat és szoftvereket, ahol csak lehet, nyilvánossá tesszük."),
                ("Átlátható", "a tevékenységek, az irányítás és a döntések nyomon követhető dokumentálása.")],
)

T["lt"] = dict(
    name="Lietuvių",
    foundation="Fondas", people="Žmonės", contact="Kontaktai",
    impressum="Teisinė informacija", privacy="Privatumas", statutes="Įstatai",
    legal_form="Šveicarijos teisės asociacija · Ciurichas",
    from_="Iš", to_world="į likusį pasaulį",
    board="Valdyba", address="Dufourstrasse 56<br>8008 Ciurichas<br>Šveicarija",
    role_pres="Prezidentas ir valdybos pirmininkas", role_vp="Viceprezidentas, valdybos narys",
    binding="Teisiškai privalomos versijos:", contact_form="kontaktinė forma",
    intro="Gravit Open Network Foundation yra nepriklausoma pelno nesiekianti asociacija, kurios buveinė yra Ciuriche. "
          "Ji tiria, kuria ir skatina atvirus mokslinius ir techninius pagrindus patikrinamai komunikacijai, "
          "skaitmeniniam pasitikėjimui ir patikimoms autonominėms sistemoms.",
    p_title="Patikra",
    p_lead="Jau daugiau nei du šimtus metų patikra yra lemiamas pažangos veiksnys: "
           "moksle, teisėje, finansuose, o šiandien ir dirbtiniame intelekte.",
    p_body='Gravit Open Network kiekvienas įvykis turi laiko žymą. <a href="{HK}">History Keeper</a> saugo kiekvieną įvykį įraše, '
           'kurį galima tik papildyti ir kurio niekas negali perrašyti. Įvykiai klasifikuojami pagal jų parametrus '
           '(<a href="{GR}">Gowerio panašumas</a>), nuoseklios hipotezės sustiprinamos (pagal <a href="{GR}">Groverio algoritmo</a> pavyzdį), '
           'o per nepriklausomų įrodymų konvergenciją tiesa pripažįstama tai, kas atlaiko patikrą. Kaip parodė Gödelis, jokia pakankamai '
           'galinga formali sistema negali įrodyti kiekvienos tiesos, kurią gali išreikšti; todėl tiesa niekada nėra tiesiog paskelbiama, '
           'o nuolat palaikoma patikra.',
    p_truth="Kiekvienas turi savo faktų versiją. Tiesa yra viena.",
    p_quote="Simbolį lengva nupoliruoti iki blizgesio. Istorijos ištrinti neįmanoma.",
    p_method="Dirbame taip, kaip deklaruojame. Savo tyrimuose, laboratorinėse aplinkose, ieškodami tvirtų teorijų ir skirtingų veiksnių "
             "sutapimo, taikome lygiai tuos metodus, kuriuos siūlome, ir jokių kitų: kiekvienas rezultatas turi savo laiko žymą ir savo "
             "istoriją, o kiekvienas teiginys turi būti atkuriamas kodu. Taip patys išbandome tai, ką siūlome žmonijai.",
    p_verify="Bet kas, bet kuriuo metu, turi galėti nepriklausomai patikrinti, ką įrodėme, pagrindėme ir paskelbėme, mūsų neklausdamas "
             "ir neprivalėdamas mumis pasitikėti.",
    p_amodei='Tą pačią mintį, nepriklausomą trečiosios šalies patikrą, išdėsto Dario Amodei, Anthropic generalinis direktorius, esė '
             '<a href="{AM}"><em>We Must Pace the Frontier</em></a> (2026 m. rugsėjis):',
    p_purpose="Mūsų tikslas kartu su bendraįkūrėjais yra kurti ilgalaikę vertę ateities kartoms. "
              "Kadangi tai deklaruojame, privalome tai įgyvendinti.",
    hk_text="Teiginių žurnalas, kurį galima tik papildyti. Kiekviena patikra, prieštara ir pataisa pridedama kaip naujas įrašas; įrašai "
            "sujungti Merkle medyje (kaip Certificate Transparency, RFC 9162), todėl bet koks vėlesnis pakeitimas aptinkamas. Laikas "
            "laikomas faktu tik tada, kai jį patvirtina bent du nepriklausomi laiko žymų teikėjai.",
    gr_text="Klasikinė paieška hipotezės, kuri geriausiai atitinka nepriklausomus įrodymus. Gowerio panašumas lygina hipotezes pagal "
            "įvairaus pobūdžio parametrus (skaičius, kategorijas, taip/ne) vienoje skalėje nuo 0 iki 1; su visa visuma suderintos "
            "hipotezės stiprinamos ratas po rato, pagal Groverio kvantinės paieškos idėją. Ji veikia įprastais kompiuteriais ir "
            "nepretenduoja į kvantinį pranašumą.",
    doc_more="Kodas ir dokumentacija GitHub",
    net_title="Apie tinklą",
    net_p1="Gravit Open Network yra paskirstyta infrastruktūra episteminiam vykdymui ir patikrinamoms žinioms. Ji įveda Epistemic Execution "
           "Systems (EES) standartą, kuris kiekvieno DI sukurto rezultato kilmę, samprotavimą ir sąlygas išsaugo kaip nekintamą "
           "struktūrą ir ant kurio pastatyta Gravit triados infrastruktūra.",
    net_p2="Patikra yra pagrindinis sistemos elementas, o tiesa laikoma nuolat palaikoma būsena, o ne paskelbtu rezultatu. Nepriklausomi "
           "validatoriai veikia kaip epistemiai agentai daugiaagentėje patikros sistemoje, kuri tikimybinius rezultatus paverčia "
           "stabiliomis epistemėmis būsenomis.",
    net_mainnet="Mainnet: 2026 m. gruodžio 12 d., žr.",
    about_title="Apie fondą",
    about_text="Gravit Open Network Foundation yra asociacija pagal Šveicarijos civilinio kodekso 60 ir paskesnius straipsnius. Ji siekia "
               "išimtinai ne pelno, mokslinių, technologinių ir švietimo tikslų ir yra nepriklausoma nuo politinių partijų, valdžios "
               "institucijų, religinių organizacijų ir atskirų privačių ekonominių interesų.",
    f_form="Teisinė forma", f_form_v="Šveicarijos teisės asociacija (Verein)",
    f_seat="Buveinė", f_seat_v="Ciurichas, Šveicarija",
    f_founded="Įsteigta", f_founded_v="2023 m. vasario 12 d.",
    f_address="Adresas",
    purpose_title="Tikslas",
    purpose_text="Asociacija tiria, kuria, dokumentuoja ir skatina atvirus mokslinius ir technologinius pagrindus patikrinamai komunikacijai, "
                 "skaitmeninio pasitikėjimo sistemoms, paskirstytosioms sistemoms, dirbtiniam intelektui, autonominėms sistemoms, saugiai "
                 "skaitmeninei infrastruktūrai ir nepriklausomai patikrai. Ypač remia nepriklausomus ir atkuriamus tyrimus, atvirus "
                 "protokolus ir standartus, laisvąją programinę įrangą, mokslinį švietimą ir tarptautinį bendradarbiavimą.",
    principles_title="Principai",
    principles=[("Ne pelno", "jokių komercinių ar abipusės naudos tikslų; visos lėšos neatšaukiamai skirtos tikslui."),
                ("Nepriklausomumas", "bendradarbiavimas tik ten, kur jis tarnauja tikslui ir išsaugo nepriklausomumą."),
                ("Atvirumas", "tyrimų rezultatai, specifikacijos ir programinė įranga skelbiami viešai visur, kur įmanoma."),
                ("Skaidrumas", "atsekama veiklos, valdymo ir sprendimų dokumentacija.")],
)

T["lv"] = dict(
    name="Latviešu",
    foundation="Fonds", people="Cilvēki", contact="Kontakti",
    impressum="Juridiskā informācija", privacy="Privātums", statutes="Statūti",
    legal_form="Biedrība saskaņā ar Šveices tiesībām · Cīrihe",
    from_="No", to_world="uz pārējo pasauli",
    board="Valde", address="Dufourstrasse 56<br>8008 Cīrihe<br>Šveice",
    role_pres="Prezidents un valdes priekšsēdētājs", role_vp="Viceprezidents, valdes loceklis",
    binding="Juridiski saistošās versijas:", contact_form="saziņas veidlapa",
    intro="Gravit Open Network Foundation ir neatkarīga bezpeļņas biedrība ar juridisko adresi Cīrihē. "
          "Tā pēta, izstrādā un veicina atvērtus zinātniskus un tehniskus pamatus pārbaudāmai saziņai, "
          "digitālai uzticībai un uzticamām autonomām sistēmām.",
    p_title="Pārbaude",
    p_lead="Jau vairāk nekā divus simtus gadu pārbaude ir izšķirošais progresa faktors: "
           "zinātnē, tiesībās, finansēs un šodien mākslīgajā intelektā.",
    p_body='Gravit Open Network katram notikumam ir laika zīmogs. <a href="{HK}">History Keeper</a> glabā katru notikumu ierakstā, '
           'ko var tikai papildināt un ko neviens nevar pārrakstīt. Notikumi tiek klasificēti pēc to parametriem '
           '(<a href="{GR}">Gauera līdzība</a>), saskaņotas hipotēzes tiek pastiprinātas (pēc <a href="{GR}">Grovera algoritma</a> parauga), '
           'un, neatkarīgiem pierādījumiem konverģējot, par patiesību tiek atzīts tas, kas iztur pārbaudi. Kā parādīja Gēdels, neviena '
           'pietiekami spēcīga formāla sistēma nevar pierādīt katru patiesību, ko tā spēj izteikt; tāpēc patiesība nekad netiek vienkārši '
           'pasludināta, bet pārbaude to pastāvīgi uztur.',
    p_truth="Katram ir sava faktu versija. Patiesība ir viena.",
    p_quote="Simbolu ir viegli nopulēt līdz spīdumam. Vēsturi izdzēst nav iespējams.",
    p_method="Mēs strādājam tā, kā deklarējam. Savos pētījumos, laboratorijas vidēs, meklējot pamatotas teorijas un dažādu faktoru "
             "saskaņu, mēs izmantojam tieši tās metodes, kuras piedāvājam, un nekādas citas: katram rezultātam ir savs laika zīmogs un sava "
             "vēsture, un katram apgalvojumam jābūt atkārtojamam ar kodu. Tā mēs paši uz sevi pārbaudām to, ko piedāvājam cilvēcei.",
    p_verify="Ikvienam jebkurā laikā jāspēj neatkarīgi pārbaudīt, ko esam pierādījuši, pamatojuši un publicējuši, mums nejautājot un "
             "mums neuzticoties.",
    p_amodei='To pašu domu, neatkarīgu trešās puses pārbaudi, izklāsta Dario Amodei, Anthropic izpilddirektors, esejā '
             '<a href="{AM}"><em>We Must Pace the Frontier</em></a> (2026. gada septembris):',
    p_purpose="Mūsu mērķis kopā ar līdzdibinātājiem ir radīt paliekošu vērtību nākamajām paaudzēm. "
              "Tā kā mēs to deklarējam, mums tas ir jāizpilda.",
    hk_text="Apgalvojumu žurnāls, ko var tikai papildināt. Katra pārbaude, pretruna un labojums tiek pievienots kā jauns ieraksts; ieraksti "
            "ir saķēdēti Merkla kokā (kā Certificate Transparency, RFC 9162), tāpēc jebkura vēlāka izmaiņa tiek atklāta. Laiks skaitās "
            "fakts tikai tad, ja to apstiprina vismaz divi neatkarīgi laika zīmogu pakalpojumi.",
    gr_text="Klasiska meklēšana hipotēzei, kas vislabāk atbilst neatkarīgiem pierādījumiem. Gauera līdzība salīdzina hipotēzes pēc dažāda "
            "veida parametriem (skaitļi, kategorijas, jā/nē) vienā skalā no 0 līdz 1; ar kopainu saskaņotas hipotēzes tiek pastiprinātas "
            "kārtu pēc kārtas pēc Grovera kvantu meklēšanas idejas. Tā darbojas parastos datoros un nepretendē uz kvantu priekšrocību.",
    doc_more="Kods un dokumentācija GitHub",
    net_title="Par tīklu",
    net_p1="Gravit Open Network ir sadalīta infrastruktūra epistēmiskai izpildei un pārbaudāmām zināšanām. Tā ievieš Epistemic Execution "
           "Systems (EES) kā standartu, kas katra MI radīta rezultāta izcelsmi, pamatojumu un nosacījumus saglabā kā nemainīgu struktūru "
           "un uz kura balstās Gravit triādes infrastruktūra.",
    net_p2="Pārbaude ir sistēmas pamatelements, un patiesība tiek uzskatīta par pastāvīgi uzturētu stāvokli, nevis pasludinātu rezultātu. "
           "Neatkarīgi validētāji darbojas kā epistēmiski aģenti daudzaģentu pārbaudes sistēmā, kas varbūtiskus rezultātus pārvērš "
           "stabilos epistēmiskos stāvokļos.",
    net_mainnet="Mainnet: 2026. gada 12. decembris, sk.",
    about_title="Par fondu",
    about_text="Gravit Open Network Foundation ir biedrība saskaņā ar Šveices Civilkodeksa 60. un turpmākajiem pantiem. Tā īsteno tikai "
               "bezpeļņas, zinātniskus, tehnoloģiskus un izglītības mērķus un ir neatkarīga no politiskajām partijām, iestādēm, "
               "reliģiskām organizācijām un atsevišķām privātām ekonomiskām interesēm.",
    f_form="Juridiskā forma", f_form_v="Biedrība saskaņā ar Šveices tiesībām (Verein)",
    f_seat="Juridiskā adrese", f_seat_v="Cīrihe, Šveice",
    f_founded="Dibināta", f_founded_v="2023. gada 12. februārī",
    f_address="Adrese",
    purpose_title="Mērķis",
    purpose_text="Biedrība pēta, izstrādā, dokumentē un veicina atvērtus zinātniskus un tehnoloģiskus pamatus pārbaudāmai saziņai, "
                 "digitālās uzticības sistēmām, sadalītām sistēmām, mākslīgajam intelektam, autonomām sistēmām, drošai digitālai "
                 "infrastruktūrai un neatkarīgai pārbaudei. Īpaši tā atbalsta neatkarīgus un atkārtojamus pētījumus, atvērtus protokolus "
                 "un standartus, brīvo programmatūru, zinātnisko izglītību un starptautisko sadarbību.",
    principles_title="Principi",
    principles=[("Bezpeļņas", "nekādu komerciālu vai savstarpēja labuma mērķu; visi līdzekļi neatsaucami paredzēti mērķim."),
                ("Neatkarība", "sadarbība tikai tur, kur tā kalpo mērķim un saglabā neatkarību."),
                ("Atvērtība", "pētījumu rezultāti, specifikācijas un programmatūra tiek publiskoti visur, kur iespējams."),
                ("Pārredzamība", "izsekojama darbības, pārvaldības un lēmumu dokumentācija.")],
)

T["et"] = dict(
    name="Eesti",
    foundation="Sihtasutus", people="Inimesed", contact="Kontakt",
    impressum="Õiguslik teave", privacy="Privaatsus", statutes="Põhikiri",
    legal_form="Šveitsi õiguse alusel ühing · Zürich",
    from_="Šveitsist", to_world="ülejäänud maailma",
    board="Juhatus", address="Dufourstrasse 56<br>8008 Zürich<br>Šveits",
    role_pres="President ja juhatuse esimees", role_vp="Asepresident, juhatuse liige",
    binding="Õiguslikult siduvad versioonid:", contact_form="kontaktivorm",
    intro="Gravit Open Network Foundation on sõltumatu mittetulunduslik ühing, mille asukoht on Zürichis. "
          "See uurib, arendab ja edendab avatud teaduslikke ja tehnilisi aluseid kontrollitavale suhtlusele, "
          "digitaalsele usaldusele ja usaldusväärsetele autonoomsetele süsteemidele.",
    p_title="Kontrollimine",
    p_lead="Juba üle kahesaja aasta on kontrollimine olnud edu otsustav tegur: "
           "teaduses, õiguses, rahanduses ja nüüd tehisintellektis.",
    p_body='Gravit Open Networkis kannab iga sündmus ajatemplit. <a href="{HK}">History Keeper</a> säilitab iga sündmuse kirjes, mida saab '
           'ainult täiendada ja mida keegi ei saa ümber kirjutada. Sündmused liigitatakse nende parameetrite järgi '
           '(<a href="{GR}">Goweri sarnasus</a>), kooskõlalisi hüpoteese võimendatakse (<a href="{GR}">Groveri algoritmi</a> eeskujul) ning '
           'sõltumatute tõendite koondumise kaudu tunnistatakse tõeks see, mis peab kontrollile vastu. Nagu näitas Gödel, ei saa ükski '
           'piisavalt võimas formaalne süsteem tõestada iga tõde, mida ta suudab väljendada; seepärast ei kuulutata tõde kunagi lihtsalt '
           'välja, vaid kontrollimine hoiab seda pidevalt.',
    p_truth="Igaühel on oma versioon faktidest. Tõde on üks.",
    p_quote="Sümbolit on lihtne läikima poleerida. Ajalugu ei saa kustutada.",
    p_method="Me töötame nii, nagu deklareerime. Oma uurimistöös, laborikeskkondades, kindlate teooriate ja eri tegurite kooskõla otsimisel "
             "kasutame täpselt neid meetodeid, mida pakume, ja mitte ühtegi teist: igal tulemusel on oma ajatempel ja oma ajalugu ning iga "
             "väide peab olema koodiga korratav. Nii katsetame iseendal seda, mida pakume inimkonnale.",
    p_verify="Igaüks peab igal ajal saama sõltumatult kontrollida, mida oleme tõestanud, põhjendanud ja avaldanud, ilma meilt küsimata "
             "ja ilma et peaks meid usaldama.",
    p_amodei='Sama mõtte, sõltumatu kontrolli kolmanda osapoole poolt, esitab Anthropicu tegevjuht Dario Amodei essees '
             '<a href="{AM}"><em>We Must Pace the Frontier</em></a> (september 2026):',
    p_purpose="Meie eesmärk koos kaasasutajatega on luua püsivaid väärtusi tulevastele põlvedele. "
              "Kuna me seda deklareerime, oleme kohustatud selle ka täitma.",
    hk_text="Väidete logi, mida saab ainult täiendada. Iga kontroll, vastuolu ja parandus lisatakse uue kirjena; kirjed on aheldatud Merkle'i "
            "puusse (nagu Certificate Transparency puhul, RFC 9162), nii et iga hilisem muudatus avastatakse. Aeg loetakse faktiks alles "
            "siis, kui seda kinnitavad vähemalt kaks sõltumatut ajatemplite teenusepakkujat.",
    gr_text="Klassikaline otsing hüpoteesile, mis sobib kõige paremini sõltumatute tõenditega. Goweri sarnasus võrdleb hüpoteese eri liiki "
            "parameetrite (arvud, kategooriad, jah/ei) järgi ühel skaalal 0 kuni 1; kogupildiga kooskõlas hüpoteese võimendatakse ring "
            "ringi järel Groveri kvantotsingu idee järgi. See töötab tavalistel arvutitel ega väida kvanteelist.",
    doc_more="Kood ja dokumentatsioon GitHubis",
    net_title="Võrgust",
    net_p1="Gravit Open Network on hajus taristu episteemiliseks täitmiseks ja kontrollitavaks teadmiseks. See toob sisse Epistemic "
           "Execution Systems (EES) standardi, mis säilitab iga tehisintellekti loodud tulemuse päritolu, arutluse ja tingimused "
           "muutumatu struktuurina ning millele on rajatud Gravit triaadi taristu.",
    net_p2="Kontrollimine on süsteemi põhielement ning tõde käsitletakse pidevalt hoitava seisundina, mitte välja kuulutatud tulemusena. "
           "Sõltumatud valideerijad toimivad episteemiliste agentidena mitmeagendilises kontrollisüsteemis, mis muudab tõenäosuslikud "
           "tulemused stabiilseteks episteemilisteks seisunditeks.",
    net_mainnet="Mainnet: 12. detsember 2026, vt",
    about_title="Sihtasutusest",
    about_text="Gravit Open Network Foundation on ühing Šveitsi tsiviilseadustiku artiklite 60 jj tähenduses. See taotleb üksnes "
               "mittetulunduslikke, teaduslikke, tehnoloogilisi ja hariduslikke eesmärke ning on sõltumatu erakondadest, ametiasutustest, "
               "usuorganisatsioonidest ja üksikutest erahuvidest majanduses.",
    f_form="Õiguslik vorm", f_form_v="Šveitsi õiguse alusel ühing (Verein)",
    f_seat="Asukoht", f_seat_v="Zürich, Šveits",
    f_founded="Asutatud", f_founded_v="12. veebruar 2023",
    f_address="Aadress",
    purpose_title="Eesmärk",
    purpose_text="Ühing uurib, arendab, dokumenteerib ja edendab avatud teaduslikke ja tehnoloogilisi aluseid kontrollitavale suhtlusele, "
                 "digitaalse usalduse süsteemidele, hajussüsteemidele, tehisintellektile, autonoomsetele süsteemidele, turvalisele "
                 "digitaalsele taristule ja sõltumatule kontrollile. Eelkõige toetab see sõltumatut ja korratavat teadustööd, avatud "
                 "protokolle ja standardeid, vaba tarkvara, teadusharidust ja rahvusvahelist koostööd.",
    principles_title="Põhimõtted",
    principles=[("Mittetulunduslik", "ei mingeid ärilisi ega vastastikuse kasu eesmärke; kõik vahendid on pöördumatult pühendatud eesmärgile."),
                ("Sõltumatu", "koostöö ainult seal, kus see teenib eesmärki ja säilitab sõltumatuse."),
                ("Avatud", "uurimistulemused, spetsifikatsioonid ja tarkvara avalikustatakse kõikjal, kus võimalik."),
                ("Läbipaistev", "tegevuse, juhtimise ja otsuste jälgitav dokumenteerimine.")],
)

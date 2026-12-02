"""General-information pages in the non-legal languages (part A: en, es, pt, pl, cs, sk).

Placeholders: {HK} History Keeper repository, {GR} Gravit Grover repository, {AM} Amodei essay.
Quotations by third parties stay verbatim in English.
"""

T = {}

T["en"] = dict(
    name="English",
    foundation="Foundation", people="People", contact="Contact",
    impressum="Legal notice", privacy="Privacy", statutes="Statutes",
    legal_form="Association under Swiss law · Zürich",
    from_="From", to_world="to the rest of the world",
    board="Board", address="Dufourstrasse 56<br>8008 Zürich<br>Switzerland",
    role_pres="President and Chair of the Board", role_vp="Vice President, Board Member",
    binding="Legally binding versions:", contact_form="contact form",
    intro="The Gravit Open Network Foundation is an independent non-profit association based in Zürich. "
          "It researches, develops and promotes open scientific and technical foundations for verifiable "
          "communication, digital trust and trustworthy autonomous systems.",
    p_title="Verification",
    p_lead="For more than two hundred years, verification has been the decisive factor of progress, "
           "in science, law, finance and now in artificial intelligence.",
    p_body='In Gravit Open Network every event carries a timestamp. The <a href="{HK}">History Keeper</a> preserves every event '
           'in an append-only record that no one can rewrite. Events are classified by their parameters '
           '(<a href="{GR}">Gower similarity</a>), consistent hypotheses are amplified (inspired by <a href="{GR}">Grover\'s algorithm</a>), '
           'and through the convergence of independent evidence what withstands verification is established as truth. '
           'As Gödel showed, no sufficiently powerful formal system can prove every truth it can express, which is why truth '
           'is never simply declared, but continuously maintained by verification.',
    p_truth="Everyone has their own version of the facts. The truth is one.",
    p_quote="A symbol can easily be polished to a shine. History cannot be erased.",
    p_method="We work the way we declare. In our own research, in laboratory sandboxes, in the search for sound theories and for "
             "convergence between different factors, we use exactly the methods we propose, and no others: every result carries "
             "its timestamp and its history, and every claim must be reproducible by code. In this way we test on ourselves what "
             "we offer to humanity.",
    p_verify="Anyone, at any time, must be able to verify independently what we have proven, justified and published, "
             "without asking us and without having to trust us.",
    p_amodei='The same idea, independent verification by a third party, is set out by Dario Amodei, CEO of Anthropic, in '
             '<a href="{AM}"><em>We Must Pace the Frontier</em></a> (September 2026):',
    p_purpose="Our purpose, together with our fellow founders, is to create lasting value for future generations. "
              "Because we declare it, we are bound to deliver it.",
    hk_text="An append-only journal of claims. Every check, contradiction and correction is added as a new entry; the entries are "
            "chained in a Merkle tree (as in Certificate Transparency, RFC 9162), so any later change to a past entry is detected. "
            "A time counts as a fact only when at least two independent time-stamping authorities confirm it.",
    gr_text="A classical search for the hypothesis that best fits independent evidence. Gower similarity compares hypotheses across "
            "parameters of different kinds (numbers, categories, yes/no) on one scale from 0 to 1; hypotheses consistent with the "
            "whole picture are amplified round after round, following the idea of Grover's quantum search. It runs on ordinary "
            "computers and claims no quantum speed-up.",
    doc_more="Code and documentation on GitHub",
    net_title="About the network",
    net_p1="Gravit Open Network is a distributed infrastructure for epistemic execution and verifiable knowledge. It introduces "
           "Epistemic Execution Systems (EES) as a standard that preserves origin, reasoning, and conditions of every AI-generated "
           "output as an immutable structure, forming the Gravit Triad infrastructure built upon it.",
    net_p2="Verification is a system primitive, and truth is treated as a continuously maintained state rather than a declared "
           "outcome. Independent validators operate as epistemic agents within a multi-agent verification system that transforms "
           "probabilistic outputs into stable epistemic states.",
    net_mainnet="Mainnet: 12 December 2026, see",
    about_title="About the Foundation",
    about_text="The Gravit Open Network Foundation is an association under Articles 60 et seq. of the Swiss Civil Code. It pursues "
               "exclusively non-profit, scientific, technological and educational purposes and is independent of political parties, "
               "public authorities, religious organisations and individual private economic interests.",
    f_form="Legal form", f_form_v="Association under Swiss law (Verein)",
    f_seat="Seat", f_seat_v="Zürich, Switzerland",
    f_founded="Founded", f_founded_v="12 February 2023",
    f_address="Address",
    purpose_title="Purpose",
    purpose_text="The association researches, develops, documents and promotes open scientific and technological foundations for "
                 "verifiable communication, digital trust systems, distributed systems, artificial intelligence, autonomous systems, "
                 "secure digital infrastructure and independent verification. In particular it supports independent and reproducible "
                 "research, open protocols and standards, free software, scientific education and international cooperation.",
    principles_title="Principles",
    principles=[("Non-profit", "no commercial or mutual-benefit purposes; all funds are irrevocably dedicated to the purpose."),
                ("Independent", "cooperation only where it serves the purpose and preserves independence."),
                ("Open", "research results, specifications and software are made public wherever possible."),
                ("Transparent", "traceable documentation of activities, governance and decisions.")],
)

T["es"] = dict(
    name="Español",
    foundation="Fundación", people="Personas", contact="Contacto",
    impressum="Aviso legal", privacy="Privacidad", statutes="Estatutos",
    legal_form="Asociación de derecho suizo · Zúrich",
    from_="Desde", to_world="al resto del mundo",
    board="Junta directiva", address="Dufourstrasse 56<br>8008 Zúrich<br>Suiza",
    role_pres="Presidente de la junta directiva", role_vp="Vicepresidente, miembro de la junta directiva",
    binding="Versiones jurídicamente vinculantes:", contact_form="formulario de contacto",
    intro="La Gravit Open Network Foundation es una asociación independiente sin ánimo de lucro con sede en Zúrich. "
          "Investiga, desarrolla y promueve bases científicas y técnicas abiertas para la comunicación verificable, "
          "la confianza digital y los sistemas autónomos fiables.",
    p_title="Verificación",
    p_lead="Desde hace más de doscientos años, la verificación es el factor decisivo del progreso: "
           "en la ciencia, el derecho, las finanzas y hoy en la inteligencia artificial.",
    p_body='En Gravit Open Network cada acontecimiento lleva una marca de tiempo. El <a href="{HK}">History Keeper</a> conserva cada '
           'acontecimiento en un registro al que solo se puede añadir y que nadie puede reescribir. Los acontecimientos se clasifican '
           'según sus parámetros (<a href="{GR}">similitud de Gower</a>), las hipótesis coherentes se refuerzan (siguiendo el modelo del '
           '<a href="{GR}">algoritmo de Grover</a>) y, mediante la convergencia de pruebas independientes, se establece como verdad lo que '
           'resiste la verificación. Como demostró Gödel, ningún sistema formal suficientemente potente puede demostrar todas las verdades '
           'que puede formular; por eso la verdad nunca se declara sin más, sino que se mantiene de forma continua mediante la verificación.',
    p_truth="Cada uno tiene su propia versión de los hechos. La verdad es una.",
    p_quote="Un símbolo se puede pulir fácilmente hasta que brille. La historia no se puede borrar.",
    p_method="Trabajamos tal como lo declaramos. En nuestra propia investigación, en entornos de laboratorio, en la búsqueda de teorías "
             "sólidas y de convergencia entre factores distintos, aplicamos exactamente los métodos que proponemos, y ningún otro: cada "
             "resultado lleva su marca de tiempo y su historia, y cada afirmación debe poder reproducirse mediante código. Así probamos "
             "en nosotros mismos lo que ofrecemos a la humanidad.",
    p_verify="Cualquiera, en cualquier momento, debe poder verificar de forma independiente lo que hemos demostrado, fundamentado y "
             "publicado, sin preguntarnos y sin tener que confiar en nosotros.",
    p_amodei='La misma idea, la verificación independiente por un tercero, la expone Dario Amodei, CEO de Anthropic, en '
             '<a href="{AM}"><em>We Must Pace the Frontier</em></a> (septiembre de 2026):',
    p_purpose="Nuestro propósito, junto con nuestros cofundadores, es crear un valor duradero para las generaciones futuras. "
              "Porque lo declaramos, estamos obligados a cumplirlo.",
    hk_text="Un registro de afirmaciones al que solo se puede añadir. Cada comprobación, contradicción y corrección se incorpora como una "
            "nueva entrada; las entradas están encadenadas en un árbol de Merkle (como en Certificate Transparency, RFC 9162), de modo que "
            "cualquier cambio posterior se detecta. Una hora solo cuenta como hecho cuando la confirman al menos dos servicios de sellado "
            "de tiempo independientes.",
    gr_text="Una búsqueda clásica de la hipótesis que mejor se ajusta a pruebas independientes. La similitud de Gower compara hipótesis "
            "con parámetros de distinto tipo (números, categorías, sí/no) en una escala de 0 a 1; las hipótesis coherentes con el conjunto "
            "se refuerzan ronda tras ronda, según la idea de la búsqueda cuántica de Grover. Funciona en ordenadores corrientes y no "
            "reivindica ninguna ventaja cuántica.",
    doc_more="Código y documentación en GitHub",
    net_title="Sobre la red",
    net_p1="Gravit Open Network es una infraestructura distribuida para la ejecución epistémica y el conocimiento verificable. Introduce "
           "los Epistemic Execution Systems (EES), un estándar que conserva el origen, el razonamiento y las condiciones de cada resultado "
           "generado por IA como una estructura inmutable, y sobre el que se construye la infraestructura de la tríada Gravit.",
    net_p2="La verificación es un elemento básico del sistema, y la verdad se trata como un estado que se mantiene de forma continua y no "
           "como un resultado declarado. Validadores independientes actúan como agentes epistémicos en un sistema de verificación "
           "multiagente que transforma resultados probabilísticos en estados epistémicos estables.",
    net_mainnet="Mainnet: 12 de diciembre de 2026, véase",
    about_title="Sobre la Fundación",
    about_text="La Gravit Open Network Foundation es una asociación según los artículos 60 y siguientes del Código Civil suizo. Persigue "
               "fines exclusivamente no lucrativos, científicos, tecnológicos y educativos, y es independiente de partidos políticos, "
               "autoridades, organizaciones religiosas e intereses económicos privados particulares.",
    f_form="Forma jurídica", f_form_v="Asociación de derecho suizo (Verein)",
    f_seat="Sede", f_seat_v="Zúrich, Suiza",
    f_founded="Fundación", f_founded_v="12 de febrero de 2023",
    f_address="Dirección",
    purpose_title="Fin",
    purpose_text="La asociación investiga, desarrolla, documenta y promueve bases científicas y tecnológicas abiertas para la comunicación "
                 "verificable, los sistemas de confianza digital, los sistemas distribuidos, la inteligencia artificial, los sistemas "
                 "autónomos, la infraestructura digital segura y la verificación independiente. En particular apoya la investigación "
                 "independiente y reproducible, los protocolos y estándares abiertos, el software libre, la educación científica y la "
                 "cooperación internacional.",
    principles_title="Principios",
    principles=[("Sin ánimo de lucro", "sin fines comerciales ni de beneficio mutuo; todos los fondos se destinan de forma irrevocable al fin."),
                ("Independiente", "cooperación solo cuando sirve al fin y preserva la independencia."),
                ("Abierta", "los resultados de investigación, las especificaciones y el software se publican siempre que sea posible."),
                ("Transparente", "documentación trazable de las actividades, la gobernanza y las decisiones.")],
)

T["pt"] = dict(
    name="Português",
    foundation="Fundação", people="Pessoas", contact="Contacto",
    impressum="Aviso legal", privacy="Privacidade", statutes="Estatutos",
    legal_form="Associação de direito suíço · Zurique",
    from_="Da", to_world="para o resto do mundo",
    board="Direção", address="Dufourstrasse 56<br>8008 Zurique<br>Suíça",
    role_pres="Presidente da direção", role_vp="Vice-presidente, membro da direção",
    binding="Versões juridicamente vinculativas:", contact_form="formulário de contacto",
    intro="A Gravit Open Network Foundation é uma associação independente sem fins lucrativos com sede em Zurique. "
          "Investiga, desenvolve e promove bases científicas e técnicas abertas para a comunicação verificável, "
          "a confiança digital e sistemas autónomos fiáveis.",
    p_title="Verificação",
    p_lead="Há mais de duzentos anos que a verificação é o fator decisivo do progresso: "
           "na ciência, no direito, nas finanças e hoje na inteligência artificial.",
    p_body='Na Gravit Open Network cada acontecimento tem um carimbo temporal. O <a href="{HK}">History Keeper</a> guarda cada acontecimento '
           'num registo ao qual só se pode acrescentar e que ninguém pode reescrever. Os acontecimentos são classificados pelos seus '
           'parâmetros (<a href="{GR}">semelhança de Gower</a>), as hipóteses coerentes são reforçadas (segundo o modelo do '
           '<a href="{GR}">algoritmo de Grover</a>) e, pela convergência de provas independentes, estabelece-se como verdade aquilo que '
           'resiste à verificação. Como Gödel demonstrou, nenhum sistema formal suficientemente poderoso consegue provar todas as verdades '
           'que pode formular; por isso a verdade nunca é simplesmente declarada, mas mantida continuamente pela verificação.',
    p_truth="Cada um tem a sua versão dos factos. A verdade é uma só.",
    p_quote="Um símbolo pode facilmente ser polido até brilhar. A história não pode ser apagada.",
    p_method="Trabalhamos como declaramos. Na nossa própria investigação, em ambientes de laboratório, na procura de teorias sólidas e de "
             "convergência entre fatores diferentes, aplicamos exatamente os métodos que propomos, e nenhum outro: cada resultado tem o "
             "seu carimbo temporal e a sua história, e cada afirmação tem de ser reproduzível por código. Assim testamos em nós próprios "
             "aquilo que oferecemos à humanidade.",
    p_verify="Qualquer pessoa, a qualquer momento, tem de poder verificar de forma independente o que provámos, fundamentámos e publicámos, "
             "sem nos perguntar e sem ter de confiar em nós.",
    p_amodei='A mesma ideia, a verificação independente por um terceiro, é exposta por Dario Amodei, CEO da Anthropic, em '
             '<a href="{AM}"><em>We Must Pace the Frontier</em></a> (setembro de 2026):',
    p_purpose="O nosso propósito, juntamente com os nossos cofundadores, é criar valor duradouro para as gerações futuras. "
              "Porque o declaramos, somos obrigados a cumpri-lo.",
    hk_text="Um registo de afirmações ao qual só se pode acrescentar. Cada verificação, contradição e correção entra como um novo registo; "
            "os registos estão encadeados numa árvore de Merkle (como no Certificate Transparency, RFC 9162), pelo que qualquer alteração "
            "posterior é detetada. Uma hora só conta como facto quando pelo menos dois serviços independentes de carimbo temporal a confirmam.",
    gr_text="Uma pesquisa clássica da hipótese que melhor se ajusta a provas independentes. A semelhança de Gower compara hipóteses com "
            "parâmetros de natureza diferente (números, categorias, sim/não) numa escala de 0 a 1; as hipóteses coerentes com o conjunto "
            "são reforçadas ronda após ronda, segundo a ideia da pesquisa quântica de Grover. Funciona em computadores comuns e não "
            "reivindica qualquer vantagem quântica.",
    doc_more="Código e documentação no GitHub",
    net_title="Sobre a rede",
    net_p1="A Gravit Open Network é uma infraestrutura distribuída para a execução epistémica e o conhecimento verificável. Introduz os "
           "Epistemic Execution Systems (EES), uma norma que preserva a origem, o raciocínio e as condições de cada resultado gerado por IA "
           "como uma estrutura imutável, e sobre a qual assenta a infraestrutura da tríade Gravit.",
    net_p2="A verificação é um elemento básico do sistema, e a verdade é tratada como um estado mantido continuamente e não como um "
           "resultado declarado. Validadores independentes atuam como agentes epistémicos num sistema de verificação multiagente que "
           "transforma resultados probabilísticos em estados epistémicos estáveis.",
    net_mainnet="Mainnet: 12 de dezembro de 2026, ver",
    about_title="Sobre a Fundação",
    about_text="A Gravit Open Network Foundation é uma associação nos termos dos artigos 60.º e seguintes do Código Civil suíço. Prossegue "
               "fins exclusivamente não lucrativos, científicos, tecnológicos e educativos, e é independente de partidos políticos, "
               "autoridades, organizações religiosas e interesses económicos privados particulares.",
    f_form="Forma jurídica", f_form_v="Associação de direito suíço (Verein)",
    f_seat="Sede", f_seat_v="Zurique, Suíça",
    f_founded="Fundação", f_founded_v="12 de fevereiro de 2023",
    f_address="Morada",
    purpose_title="Fim",
    purpose_text="A associação investiga, desenvolve, documenta e promove bases científicas e tecnológicas abertas para a comunicação "
                 "verificável, sistemas de confiança digital, sistemas distribuídos, inteligência artificial, sistemas autónomos, "
                 "infraestrutura digital segura e verificação independente. Apoia em especial a investigação independente e reproduzível, "
                 "protocolos e normas abertos, software livre, educação científica e cooperação internacional.",
    principles_title="Princípios",
    principles=[("Sem fins lucrativos", "sem fins comerciais nem de benefício mútuo; todos os fundos ficam afetos de forma irrevogável ao fim."),
                ("Independente", "cooperação apenas quando serve o fim e preserva a independência."),
                ("Aberta", "resultados de investigação, especificações e software são tornados públicos sempre que possível."),
                ("Transparente", "documentação rastreável das atividades, da governação e das decisões.")],
)

T["pl"] = dict(
    name="Polski",
    foundation="Fundacja", people="Osoby", contact="Kontakt",
    impressum="Nota prawna", privacy="Prywatność", statutes="Statut",
    legal_form="Stowarzyszenie prawa szwajcarskiego · Zurych",
    from_="Ze", to_world="do reszty świata",
    board="Zarząd", address="Dufourstrasse 56<br>8008 Zurych<br>Szwajcaria",
    role_pres="Prezes i przewodniczący zarządu", role_vp="Wiceprezes, członek zarządu",
    binding="Wersje prawnie wiążące:", contact_form="formularz kontaktowy",
    intro="Gravit Open Network Foundation jest niezależnym stowarzyszeniem non-profit z siedzibą w Zurychu. "
          "Bada, rozwija i wspiera otwarte podstawy naukowe i techniczne dla weryfikowalnej komunikacji, "
          "cyfrowego zaufania i godnych zaufania systemów autonomicznych.",
    p_title="Weryfikacja",
    p_lead="Od ponad dwustu lat weryfikacja jest decydującym czynnikiem postępu: "
           "w nauce, prawie, finansach, a dziś w sztucznej inteligencji.",
    p_body='W Gravit Open Network każde zdarzenie ma znacznik czasu. <a href="{HK}">History Keeper</a> przechowuje każde zdarzenie '
           'w rejestrze, do którego można tylko dopisywać i którego nikt nie może przepisać. Zdarzenia są klasyfikowane według ich '
           'parametrów (<a href="{GR}">podobieństwo Gowera</a>), spójne hipotezy są wzmacniane (na wzór <a href="{GR}">algorytmu Grovera</a>), '
           'a dzięki zbieżności niezależnych dowodów za prawdę uznaje się to, co wytrzymuje weryfikację. Jak pokazał Gödel, żaden '
           'wystarczająco silny system formalny nie może udowodnić każdej prawdy, którą potrafi wyrazić; dlatego prawdy nigdy się po prostu '
           'nie ogłasza, lecz stale podtrzymuje ją weryfikacja.',
    p_truth="Każdy ma własną wersję faktów. Prawda jest jedna.",
    p_quote="Symbol łatwo wypolerować na wysoki połysk. Historii nie da się wymazać.",
    p_method="Pracujemy tak, jak deklarujemy. We własnych badaniach, w środowiskach laboratoryjnych, w poszukiwaniu solidnych teorii "
             "i zbieżności między różnymi czynnikami stosujemy dokładnie te metody, które proponujemy, i żadnych innych: każdy wynik ma "
             "swój znacznik czasu i swoją historię, a każde twierdzenie musi być odtwarzalne za pomocą kodu. W ten sposób sprawdzamy na "
             "sobie to, co oferujemy ludzkości.",
    p_verify="Każdy, w dowolnym momencie, musi móc niezależnie sprawdzić to, co udowodniliśmy, uzasadniliśmy i opublikowaliśmy, "
             "bez pytania nas i bez konieczności ufania nam.",
    p_amodei='Tę samą myśl, niezależną weryfikację przez stronę trzecią, przedstawia Dario Amodei, CEO Anthropic, w eseju '
             '<a href="{AM}"><em>We Must Pace the Frontier</em></a> (wrzesień 2026):',
    p_purpose="Naszym celem, wraz ze współzałożycielami, jest tworzenie trwałej wartości dla przyszłych pokoleń. "
              "Skoro to deklarujemy, jesteśmy zobowiązani to zrealizować.",
    hk_text="Rejestr twierdzeń, do którego można tylko dopisywać. Każde sprawdzenie, sprzeczność i korekta trafia jako nowy wpis; wpisy są "
            "połączone w drzewo Merkle'a (jak w Certificate Transparency, RFC 9162), więc każda późniejsza zmiana zostaje wykryta. Czas "
            "liczy się jako fakt dopiero wtedy, gdy potwierdzą go co najmniej dwa niezależne urzędy znakowania czasem.",
    gr_text="Klasyczne wyszukiwanie hipotezy najlepiej pasującej do niezależnych dowodów. Podobieństwo Gowera porównuje hipotezy według "
            "parametrów różnego rodzaju (liczby, kategorie, tak/nie) na jednej skali od 0 do 1; hipotezy zgodne z całym obrazem są "
            "wzmacniane runda po rundzie, zgodnie z ideą kwantowego wyszukiwania Grovera. Działa na zwykłych komputerach i nie rości sobie "
            "przewagi kwantowej.",
    doc_more="Kod i dokumentacja na GitHubie",
    net_title="O sieci",
    net_p1="Gravit Open Network to rozproszona infrastruktura do wykonywania epistemicznego i weryfikowalnej wiedzy. Wprowadza Epistemic "
           "Execution Systems (EES) jako standard, który zachowuje pochodzenie, rozumowanie i warunki każdego wyniku wygenerowanego przez "
           "AI jako niezmienną strukturę, i na którym opiera się infrastruktura triady Gravit.",
    net_p2="Weryfikacja jest podstawowym elementem systemu, a prawda jest traktowana jako stale utrzymywany stan, a nie ogłoszony wynik. "
           "Niezależni walidatorzy działają jako agenci epistemiczni w wieloagentowym systemie weryfikacji, który przekształca wyniki "
           "probabilistyczne w stabilne stany epistemiczne.",
    net_mainnet="Mainnet: 12 grudnia 2026, zob.",
    about_title="O Fundacji",
    about_text="Gravit Open Network Foundation jest stowarzyszeniem w rozumieniu art. 60 i nast. szwajcarskiego kodeksu cywilnego. Realizuje "
               "wyłącznie cele niezarobkowe, naukowe, technologiczne i edukacyjne oraz jest niezależna od partii politycznych, władz, "
               "organizacji religijnych i indywidualnych prywatnych interesów gospodarczych.",
    f_form="Forma prawna", f_form_v="Stowarzyszenie prawa szwajcarskiego (Verein)",
    f_seat="Siedziba", f_seat_v="Zurych, Szwajcaria",
    f_founded="Założona", f_founded_v="12 lutego 2023",
    f_address="Adres",
    purpose_title="Cel",
    purpose_text="Stowarzyszenie bada, rozwija, dokumentuje i wspiera otwarte podstawy naukowe i technologiczne dla weryfikowalnej "
                 "komunikacji, systemów cyfrowego zaufania, systemów rozproszonych, sztucznej inteligencji, systemów autonomicznych, "
                 "bezpiecznej infrastruktury cyfrowej i niezależnej weryfikacji. W szczególności wspiera niezależne i odtwarzalne badania, "
                 "otwarte protokoły i standardy, wolne oprogramowanie, edukację naukową i współpracę międzynarodową.",
    principles_title="Zasady",
    principles=[("Non-profit", "bez celów komercyjnych ani wzajemnych korzyści; wszystkie środki są nieodwołalnie przeznaczone na cel."),
                ("Niezależność", "współpraca tylko wtedy, gdy służy celowi i zachowuje niezależność."),
                ("Otwartość", "wyniki badań, specyfikacje i oprogramowanie są publikowane wszędzie, gdzie to możliwe."),
                ("Przejrzystość", "identyfikowalna dokumentacja działań, zarządzania i decyzji.")],
)

T["cs"] = dict(
    name="Čeština",
    foundation="Nadace", people="Lidé", contact="Kontakt",
    impressum="Právní informace", privacy="Ochrana údajů", statutes="Stanovy",
    legal_form="Spolek podle švýcarského práva · Curych",
    from_="Ze", to_world="do zbytku světa",
    board="Představenstvo", address="Dufourstrasse 56<br>8008 Curych<br>Švýcarsko",
    role_pres="Prezident a předseda představenstva", role_vp="Viceprezident, člen představenstva",
    binding="Právně závazné verze:", contact_form="kontaktní formulář",
    intro="Gravit Open Network Foundation je nezávislý neziskový spolek se sídlem v Curychu. "
          "Zkoumá, vyvíjí a podporuje otevřené vědecké a technické základy pro ověřitelnou komunikaci, "
          "digitální důvěru a důvěryhodné autonomní systémy.",
    p_title="Ověřování",
    p_lead="Již více než dvě stě let je ověřování rozhodujícím faktorem pokroku: "
           "ve vědě, právu, financích a dnes v umělé inteligenci.",
    p_body='V Gravit Open Network nese každá událost časové razítko. <a href="{HK}">History Keeper</a> uchovává každou událost '
           'v záznamu, do kterého lze pouze přidávat a který nikdo nemůže přepsat. Události se třídí podle svých parametrů '
           '(<a href="{GR}">Gowerova podobnost</a>), konzistentní hypotézy se posilují (podle vzoru <a href="{GR}">Groverova algoritmu</a>) '
           'a díky sbíhání nezávislých důkazů se za pravdu považuje to, co obstojí při ověřování. Jak ukázal Gödel, žádný dostatečně silný '
           'formální systém nemůže dokázat každou pravdu, kterou dokáže vyjádřit; proto se pravda nikdy prostě nevyhlašuje, ale ověřováním '
           'se průběžně udržuje.',
    p_truth="Každý má svou verzi faktů. Pravda je jedna.",
    p_quote="Symbol lze snadno vyleštit do lesku. Historii nelze vymazat.",
    p_method="Pracujeme tak, jak deklarujeme. Ve vlastním výzkumu, v laboratorních prostředích, při hledání pevných teorií a shody mezi "
             "různými faktory používáme přesně ty metody, které navrhujeme, a žádné jiné: každý výsledek nese své časové razítko a svou "
             "historii a každé tvrzení musí být reprodukovatelné kódem. Tak na sobě zkoušíme to, co nabízíme lidstvu.",
    p_verify="Kdokoli musí kdykoli moci nezávisle ověřit, co jsme dokázali, zdůvodnili a zveřejnili, aniž by se nás ptal a aniž by nám "
             "musel věřit.",
    p_amodei='Stejnou myšlenku, nezávislé ověření třetí stranou, formuluje Dario Amodei, CEO společnosti Anthropic, v eseji '
             '<a href="{AM}"><em>We Must Pace the Frontier</em></a> (září 2026):',
    p_purpose="Naším cílem je spolu s našimi spoluzakladateli vytvářet trvalé hodnoty pro budoucí generace. "
              "Protože to deklarujeme, jsme povinni to splnit.",
    hk_text="Deník tvrzení, do kterého lze pouze přidávat. Každá kontrola, rozpor a oprava se přidá jako nový záznam; záznamy jsou zřetězeny "
            "v Merkleově stromu (jako v Certificate Transparency, RFC 9162), takže každá pozdější změna se odhalí. Čas platí jako fakt, "
            "teprve když ho potvrdí nejméně dvě nezávislé autority časových razítek.",
    gr_text="Klasické hledání hypotézy, která nejlépe odpovídá nezávislým důkazům. Gowerova podobnost porovnává hypotézy podle parametrů "
            "různého druhu (čísla, kategorie, ano/ne) na jedné stupnici od 0 do 1; hypotézy, které odpovídají celkovému obrazu, se kolo "
            "po kole posilují podle myšlenky Groverova kvantového vyhledávání. Běží na běžných počítačích a nečiní si nárok na kvantové "
            "zrychlení.",
    doc_more="Kód a dokumentace na GitHubu",
    net_title="O síti",
    net_p1="Gravit Open Network je distribuovaná infrastruktura pro epistemické provádění a ověřitelné znalosti. Zavádí Epistemic Execution "
           "Systems (EES) jako standard, který uchovává původ, zdůvodnění a podmínky každého výsledku vytvořeného AI jako neměnnou "
           "strukturu a na kterém stojí infrastruktura triády Gravit.",
    net_p2="Ověřování je základním prvkem systému a pravda se chápe jako průběžně udržovaný stav, nikoli jako vyhlášený výsledek. "
           "Nezávislí validátoři působí jako epistemičtí agenti v multiagentním ověřovacím systému, který převádí pravděpodobnostní "
           "výsledky na stabilní epistemické stavy.",
    net_mainnet="Mainnet: 12. prosince 2026, viz",
    about_title="O nadaci",
    about_text="Gravit Open Network Foundation je spolek podle článků 60 a násl. švýcarského občanského zákoníku. Sleduje výhradně neziskové, "
               "vědecké, technologické a vzdělávací cíle a je nezávislá na politických stranách, úřadech, náboženských organizacích "
               "a jednotlivých soukromých hospodářských zájmech.",
    f_form="Právní forma", f_form_v="Spolek podle švýcarského práva (Verein)",
    f_seat="Sídlo", f_seat_v="Curych, Švýcarsko",
    f_founded="Založena", f_founded_v="12. února 2023",
    f_address="Adresa",
    purpose_title="Účel",
    purpose_text="Spolek zkoumá, vyvíjí, dokumentuje a podporuje otevřené vědecké a technologické základy pro ověřitelnou komunikaci, "
                 "systémy digitální důvěry, distribuované systémy, umělou inteligenci, autonomní systémy, bezpečnou digitální "
                 "infrastrukturu a nezávislé ověřování. Podporuje zejména nezávislý a reprodukovatelný výzkum, otevřené protokoly "
                 "a standardy, svobodný software, vědecké vzdělávání a mezinárodní spolupráci.",
    principles_title="Zásady",
    principles=[("Neziskovost", "žádné obchodní ani vzájemně prospěšné účely; všechny prostředky jsou neodvolatelně určeny k účelu."),
                ("Nezávislost", "spolupráce jen tam, kde slouží účelu a zachovává nezávislost."),
                ("Otevřenost", "výsledky výzkumu, specifikace a software se zveřejňují všude, kde je to možné."),
                ("Transparentnost", "dohledatelná dokumentace činností, řízení a rozhodnutí.")],
)

T["sk"] = dict(
    name="Slovenčina",
    foundation="Nadácia", people="Ľudia", contact="Kontakt",
    impressum="Právne informácie", privacy="Ochrana údajov", statutes="Stanovy",
    legal_form="Spolok podľa švajčiarskeho práva · Zürich",
    from_="Zo", to_world="do zvyšku sveta",
    board="Predstavenstvo", address="Dufourstrasse 56<br>8008 Zürich<br>Švajčiarsko",
    role_pres="Prezident a predseda predstavenstva", role_vp="Viceprezident, člen predstavenstva",
    binding="Právne záväzné verzie:", contact_form="kontaktný formulár",
    intro="Gravit Open Network Foundation je nezávislý neziskový spolok so sídlom v Zürichu. "
          "Skúma, vyvíja a podporuje otvorené vedecké a technické základy pre overiteľnú komunikáciu, "
          "digitálnu dôveru a dôveryhodné autonómne systémy.",
    p_title="Overovanie",
    p_lead="Už viac ako dvesto rokov je overovanie rozhodujúcim faktorom pokroku: "
           "vo vede, práve, financiách a dnes v umelej inteligencii.",
    p_body='V Gravit Open Network nesie každá udalosť časovú pečiatku. <a href="{HK}">History Keeper</a> uchováva každú udalosť '
           'v zázname, do ktorého sa dá iba pridávať a ktorý nikto nemôže prepísať. Udalosti sa triedia podľa svojich parametrov '
           '(<a href="{GR}">Gowerova podobnosť</a>), konzistentné hypotézy sa posilňujú (podľa vzoru <a href="{GR}">Groverovho algoritmu</a>) '
           'a vďaka zbiehaniu nezávislých dôkazov sa za pravdu považuje to, čo obstojí pri overovaní. Ako ukázal Gödel, žiadny dostatočne '
           'silný formálny systém nemôže dokázať každú pravdu, ktorú dokáže vyjadriť; preto sa pravda nikdy jednoducho nevyhlasuje, ale '
           'overovaním sa priebežne udržiava.',
    p_truth="Každý má svoju verziu faktov. Pravda je jedna.",
    p_quote="Symbol sa dá ľahko vyleštiť do lesku. Históriu nemožno vymazať.",
    p_method="Pracujeme tak, ako deklarujeme. Vo vlastnom výskume, v laboratórnych prostrediach, pri hľadaní pevných teórií a zhody medzi "
             "rôznymi faktormi používame presne tie metódy, ktoré navrhujeme, a žiadne iné: každý výsledok nesie svoju časovú pečiatku "
             "a svoju históriu a každé tvrdenie musí byť reprodukovateľné kódom. Tak na sebe skúšame to, čo ponúkame ľudstvu.",
    p_verify="Ktokoľvek musí kedykoľvek môcť nezávisle overiť, čo sme dokázali, zdôvodnili a zverejnili, bez toho, aby sa nás pýtal, "
             "a bez toho, aby nám musel dôverovať.",
    p_amodei='Rovnakú myšlienku, nezávislé overenie treťou stranou, formuluje Dario Amodei, CEO spoločnosti Anthropic, v eseji '
             '<a href="{AM}"><em>We Must Pace the Frontier</em></a> (september 2026):',
    p_purpose="Naším cieľom je spolu s našimi spoluzakladateľmi vytvárať trvalé hodnoty pre budúce generácie. "
              "Keďže to deklarujeme, sme povinní to splniť.",
    hk_text="Denník tvrdení, do ktorého sa dá iba pridávať. Každá kontrola, rozpor a oprava sa pridá ako nový záznam; záznamy sú zreťazené "
            "v Merkleovom strome (ako v Certificate Transparency, RFC 9162), takže každá neskoršia zmena sa odhalí. Čas platí ako fakt, "
            "až keď ho potvrdia aspoň dve nezávislé autority časových pečiatok.",
    gr_text="Klasické hľadanie hypotézy, ktorá najlepšie zodpovedá nezávislým dôkazom. Gowerova podobnosť porovnáva hypotézy podľa "
            "parametrov rôzneho druhu (čísla, kategórie, áno/nie) na jednej stupnici od 0 do 1; hypotézy, ktoré zodpovedajú celkovému "
            "obrazu, sa kolo po kole posilňujú podľa myšlienky Groverovho kvantového vyhľadávania. Beží na bežných počítačoch a nenárokuje "
            "si kvantové zrýchlenie.",
    doc_more="Kód a dokumentácia na GitHube",
    net_title="O sieti",
    net_p1="Gravit Open Network je distribuovaná infraštruktúra pre epistemické vykonávanie a overiteľné poznatky. Zavádza Epistemic "
           "Execution Systems (EES) ako štandard, ktorý uchováva pôvod, zdôvodnenie a podmienky každého výsledku vytvoreného AI ako "
           "nemennú štruktúru a na ktorom stojí infraštruktúra triády Gravit.",
    net_p2="Overovanie je základným prvkom systému a pravda sa chápe ako priebežne udržiavaný stav, nie ako vyhlásený výsledok. "
           "Nezávislí validátori pôsobia ako epistemickí agenti v multiagentovom overovacom systéme, ktorý premieňa pravdepodobnostné "
           "výsledky na stabilné epistemické stavy.",
    net_mainnet="Mainnet: 12. decembra 2026, pozri",
    about_title="O nadácii",
    about_text="Gravit Open Network Foundation je spolok podľa článkov 60 a nasl. švajčiarskeho občianskeho zákonníka. Sleduje výlučne "
               "neziskové, vedecké, technologické a vzdelávacie ciele a je nezávislá od politických strán, úradov, náboženských "
               "organizácií a jednotlivých súkromných hospodárskych záujmov.",
    f_form="Právna forma", f_form_v="Spolok podľa švajčiarskeho práva (Verein)",
    f_seat="Sídlo", f_seat_v="Zürich, Švajčiarsko",
    f_founded="Založená", f_founded_v="12. februára 2023",
    f_address="Adresa",
    purpose_title="Účel",
    purpose_text="Spolok skúma, vyvíja, dokumentuje a podporuje otvorené vedecké a technologické základy pre overiteľnú komunikáciu, "
                 "systémy digitálnej dôvery, distribuované systémy, umelú inteligenciu, autonómne systémy, bezpečnú digitálnu "
                 "infraštruktúru a nezávislé overovanie. Podporuje najmä nezávislý a reprodukovateľný výskum, otvorené protokoly "
                 "a štandardy, slobodný softvér, vedecké vzdelávanie a medzinárodnú spoluprácu.",
    principles_title="Zásady",
    principles=[("Neziskovosť", "žiadne obchodné ani vzájomne prospešné účely; všetky prostriedky sú neodvolateľne určené na účel."),
                ("Nezávislosť", "spolupráca len tam, kde slúži účelu a zachováva nezávislosť."),
                ("Otvorenosť", "výsledky výskumu, špecifikácie a softvér sa zverejňujú všade, kde je to možné."),
                ("Transparentnosť", "dohľadateľná dokumentácia činností, riadenia a rozhodnutí.")],
)

"""18 Dec 2026 (Alex): full-width tile under the six Foundation tiles. It leads to the
"Check us" page on gravitopennetwork.org (EN, DE, FR, IT; other languages open the English page)."""

PAGE_LANGS = {"en", "de", "fr", "it"}

T = {
 "en": ("Check us", "Three ways to verify our claims, and how the Foundation plans to recognise independent verification from 2027."),
 "de": ("Prüfen Sie uns", "Drei Wege, unsere Aussagen zu prüfen, und wie die Foundation ab 2027 unabhängige Verifikation anerkennen will."),
 "fr": ("Vérifiez-nous", "Trois façons de vérifier nos affirmations, et comment la Fondation prévoit de reconnaître la vérification indépendante à partir de 2027."),
 "it": ("Verificateci", "Tre modi per verificare le nostre affermazioni, e come la Fondazione prevede di riconoscere la verifica indipendente dal 2027."),
 "es": ("Verifíquenos", "Tres formas de verificar nuestras afirmaciones, y cómo la Fundación prevé reconocer la verificación independiente a partir de 2027."),
 "pt": ("Verifique-nos", "Três formas de verificar as nossas afirmações, e como a Fundação prevê reconhecer a verificação independente a partir de 2027."),
 "pl": ("Sprawdź nas", "Trzy sposoby sprawdzenia naszych twierdzeń oraz to, jak Fundacja planuje od 2027 roku doceniać niezależną weryfikację."),
 "cs": ("Ověřte si nás", "Tři způsoby, jak ověřit naše tvrzení, a jak chce nadace od roku 2027 oceňovat nezávislé ověřování."),
 "sk": ("Overte si nás", "Tri spôsoby, ako overiť naše tvrdenia, a ako chce nadácia od roku 2027 oceňovať nezávislé overovanie."),
 "sl": ("Preverite nas", "Trije načini za preverjanje naših trditev in kako namerava fundacija od leta 2027 priznavati neodvisno preverjanje."),
 "sr": ("Проверите нас", "Три начина да проверите наше тврдње и како фондација од 2027. планира да одаје признање независној верификацији."),
 "hu": ("Ellenőrizzen minket", "Három mód állításaink ellenőrzésére, és hogyan kívánja az alapítvány 2027-től elismerni a független ellenőrzést."),
 "lt": ("Patikrinkite mus", "Trys būdai patikrinti mūsų teiginius ir kaip fondas nuo 2027 m. planuoja įvertinti nepriklausomą patikrą."),
 "lv": ("Pārbaudiet mūs", "Trīs veidi, kā pārbaudīt mūsu apgalvojumus, un kā fonds no 2027. gada plāno atzīt neatkarīgu pārbaudi."),
 "et": ("Kontrollige meid", "Kolm viisi meie väidete kontrollimiseks ja kuidas sihtasutus kavatseb alates 2027. aastast tunnustada sõltumatut kontrolli."),
 "sv": ("Granska oss", "Tre sätt att kontrollera våra påståenden, och hur stiftelsen planerar att från 2027 erkänna oberoende verifiering."),
 "no": ("Etterprøv oss", "Tre måter å etterprøve påstandene våre på, og hvordan stiftelsen planlegger å anerkjenne uavhengig verifisering fra 2027."),
 "uk": ("Перевірте нас", "Три способи перевірити наші твердження і як фонд планує з 2027 року відзначати незалежну перевірку."),
 "be": ("Праверце нас", "Тры спосабы праверыць нашы сцверджанні і як фонд плануе з 2027 года адзначаць незалежную праверку."),
 "ru": ("Проверьте нас", "Три способа проверить наши утверждения и как фонд планирует с 2027 года отмечать независимую проверку."),
 "ja": ("私たちを検証してください", "私たちの主張を検証する三つの方法と、財団が2027年から独立した検証をどのように評価する予定か。"),
 "ko": ("우리를 검증하세요", "우리의 주장을 검증하는 세 가지 방법과, 재단이 2027년부터 독립적 검증을 어떻게 인정할 계획인지."),
}


def url(lang):
    l = lang if lang in PAGE_LANGS else "en"
    return "https://gravitopennetwork.org/check-us/" if l == "en" else f"https://gravitopennetwork.org/{l}/check-us/"

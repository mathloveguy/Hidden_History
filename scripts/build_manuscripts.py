#!/usr/bin/env python3
"""Build academic papers from Markdown or recompile existing TeX editions.

Generates clean, journal-style historical research papers with:
- Classic academic typography (no internal repository metadata tables or claim IDs)
- A concise, journal-style Declaration of Use of AI in the paper's language
- Hyperlinked inline citations [P01], [S01], [M01] resolving to a complete,
  self-contained scholarly References section generated from sources.yaml
- Full multilingual XeLaTeX support (Latin, Arabic RTL, Chinese, Telugu, Hindi)

Usage:
    python3 scripts/build_manuscripts.py projects/1880-treaty-of-nango
    python3 scripts/build_manuscripts.py projects/*/ --jobs 4
    python3 scripts/build_manuscripts.py projects/<slug> --source-md path/to/fr.md --source-lang fr
    python3 scripts/build_manuscripts.py projects/<slug> --from-tex --lang fr

With --from-tex, compile manuscripts/<slug>-<lang>.tex into matching PDFs
without reading Markdown or sources.yaml or modifying the TeX. Omit --lang
to compile all existing editions. Each requested language must exist in
each project. Use --jobs to build different projects in parallel.
For --source-md, any --lang filter must match the single source language.
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

if __package__:
    from .validate_project import revision_scope
else:
    from validate_project import revision_scope

# Maintainer exception for a verifier and minor editor from the same company.
MINOR_REVISION_NOTES: dict[str, str] = {
    "ko": "검토자가 요청한 경미한 수정은 검토자와 같은 회사의 모델이 반영했다. "
          "해당 검토자만 수정 내용을 다시 확인했으며 다른 회사의 추가 검토는 없었다.",
    "nl": "Een model van hetzelfde bedrijf als de beoordelaar heeft de gevraagde kleine correcties "
          "doorgevoerd. Alleen de beoordelaar heeft deze opnieuw gecontroleerd, zonder verdere toetsing "
          "door een ander bedrijf.",
    "mi": "Nā tētahi tauira AI nō te kamupene o te kaitātari ngā whakatikatika iti i tonoa e te kaitātari. "
          "Ko taua kaitātari anake i tirotiro i aua panonitanga. Kāore tētahi atu kamupene i arotake i aua mahi.",
    "zh": "审查中提出的小幅修改由与审查模型同属一家公司的模型完成，仅由原审查模型复核，未经其他公司的模型复核。",
    "hi": "समीक्षक के सुझाव पर उसी कंपनी के एक मॉडल ने छोटे सुधार किए। केवल मूल समीक्षक ने इन सुधारों की "
          "दोबारा जाँच की। किसी अन्य कंपनी के मॉडल ने इनकी जाँच नहीं की।",
    "bn": "পর্যালোচনার চাওয়া ছোট সংশোধনগুলো পর্যালোচকের নিজের কোম্পানির একটি মডেল প্রয়োগ করেছে; "
          "কেবল সেই পর্যালোচকই আবার যাচাই করেছে, অন্য কোম্পানির আর কোনো যাচাই হয়নি।",
    "it": "Un modello della stessa azienda del revisore ha apportato le piccole correzioni richieste. "
          "Solo il revisore le ha controllate, senza un ulteriore esame da parte di un’altra azienda.",
    "en": "Small corrections requested by that review were applied by a model from the reviewer's own company "
          "and re-checked by the reviewer only, without a further cross-company check.",
    "de": "Kleine, in diesem Prüfverfahren verlangte Korrekturen wurden von einem Modell desselben Unternehmens "
          "wie der Prüfer eingearbeitet und nur von diesem nachgeprüft, ohne erneute unternehmensübergreifende Prüfung.",
    "fr": "Les corrections mineures demandées lors de cet examen ont été apportées par un modèle de la même "
          "entreprise que l’examinateur, qui les a seul revérifiées, sans nouveau contrôle par une autre entreprise.",
    "es": "Las correcciones menores solicitadas en esa revisión fueron aplicadas por un modelo de la misma empresa "
          "que el revisor y comprobadas solo por este, sin una nueva revisión por otra empresa.",
    "ja": "この審査で求められた軽微な修正は、審査者と同じ企業のモデルが反映し、審査者のみが再確認した。"
          "別の企業による再審査は行っていない。",
    "my": "ထိုစိစစ်မှုက တောင်းဆိုသော အသေးစား ပြင်ဆင်ချက်များကို စိစစ်သူနှင့် ကုမ္ပဏီတူ မော်ဒယ်က ပြင်ဆင်ပြီး "
          "ထိုစိစစ်သူကသာ ပြန်လည်စစ်ဆေးခဲ့သည်။ အခြားကုမ္ပဏီ၏ ထပ်မံစစ်ဆေးမှု မရှိပါ။",
    "ar": "نفذ نموذج من نفس شركة المراجع التعديلات الطفيفة التي طلبتها هذه المراجعة، "
          "وأعاد المراجع وحده التحقق منها من دون مراجعة إضافية من شركة أخرى.",
    "ht": "Yon modèl ki soti nan menm konpayi ak revizè a te aplike ti koreksyon revizyon sa a te mande yo, "
          "epi se revizè a sèlman ki te re-verifye yo, san okenn lòt kontwòl yon lòt konpayi.",
    "sw": "Marekebisho madogo yaliyoombwa na ukaguzi huo yalitekelezwa na muundo wa kampuni ileile ya mkaguzi "
          "na yakakaguliwa tena na mkaguzi pekee, bila ukaguzi mwingine wa kampuni nyingine.",
    "te": "ఆ సమీక్ష కోరిన చిన్న సవరణలను సమీక్షకుడి సంస్థకే చెందిన ఒక నమూనా అమలు చేసింది; "
          "వేరొక సంస్థ ద్వారా తదుపరి తనిఖీ లేకుండా కేవలం ఆ సమీక్షకుడు మాత్రమే వాటిని మళ్లీ పరిశీలించాడు.",
    "tl": "Isinagawa ang maliliit na pagwawastong hiniling ng pagsusuring iyon ng isang modelo mula sa kompanya "
          "ring kinabibilangan ng tagasuri, at ang tagasuri lamang ang muling sumuri sa mga ito, nang walang "
          "karagdagang pagsusuri mula sa ibang kompanya.",
}

MIXED_REVISION_NOTES: dict[str, str] = {
    "en": "The minor editors and reviewers include models from the same company. "
          "Consult the change log for the review of individual corrections.",
    "ko": "경미한 수정 작성자와 검토자에는 같은 회사의 모델이 포함되어 있다. "
          "개별 수정 사항의 검토 여부는 변경 이력을 참고하라.",
    "nl": "De kleine correcties en de beoordeling omvatten modellen van hetzelfde bedrijf. "
          "Raadpleeg het wijzigingslogboek voor de beoordeling van afzonderlijke correcties.",
    "mi": "Kei roto i ngā kaiwhakatika iti me ngā kaitātari ētahi tauira AI nō taua kamupene kotahi. "
          "Tirohia te rārangi panonitanga mō te arotakenga o ia whakatikatika.",
    "zh": "参与小幅修改与审查的模型中包含同一公司的模型。有关各项修改的复核情况，请参阅变更日志。",
    "hi": "छोटे सुधार करने वाले और उनकी समीक्षा करने वाले मॉडलों में एक ही कंपनी के मॉडल शामिल हैं। "
          "प्रत्येक सुधार की समीक्षा के लिए परिवर्तन लॉग देखें।",
    "bn": "ছোট সংশোধনকারী ও পর্যালোচক মডেলগুলোর মধ্যে একই কোম্পানির মডেল রয়েছে। "
          "প্রতিটি সংশোধনের পর্যালোচনা জানতে পরিবর্তন লগ দেখুন।",
    "it": "Tra gli autori delle piccole correzioni e i revisori figurano modelli della stessa azienda. "
          "Consultare il registro delle modifiche per la verifica delle singole correzioni.",
    "fr": "Les auteurs des corrections mineures et les examinateurs comprennent des modèles de la même entreprise. "
          "Consultez le journal des modifications pour le détail de la vérification de chaque correction.",
    "es": "Quienes aplicaron las correcciones menores y quienes las revisaron incluyen modelos de la misma empresa. "
          "Consulte el registro de cambios para ver la revisión de cada corrección.",
    "de": "Die Bearbeitenden der kleineren Korrekturen und die Prüfenden umfassen Modelle desselben Unternehmens. "
          "Einzelheiten zur Prüfung der jeweiligen Korrekturen sind im Änderungsprotokoll verzeichnet.",
    "ja": "軽微な修正の担当モデルと審査モデルには同一企業のモデルが含まれている。"
          "個々の修正の審査状況については変更履歴を参照されたい。",
    "my": "အသေးစား ပြင်ဆင်သူများနှင့် စိစစ်သူများတွင် ကုမ္ပဏီတူ မော်ဒယ်များ ပါဝင်သည်။ "
          "ပြင်ဆင်ချက်တစ်ခုချင်းစီ၏ စိစစ်မှုအတွက် ပြောင်းလဲမှုမှတ်တမ်းကို ကြည့်ရှုပါ။",
    "ar": "يشمل القائمون على التعديلات الطفيفة والمراجعون نماذج من الشركة نفسها. "
          "راجع سجل التغييرات للاطلاع على مراجعة كل تصحيح.",
    "ht": "Modèl ki te fè ti koreksyon yo ak sa ki te revize yo gen ladan yo modèl ki soti nan menm konpayi an. "
          "Konsilte jounal modifikasyon an pou wè verifikasyon chak koreksyon.",
    "sw": "Wahariri wa marekebisho madogo na wakaguzi wanajumuisha miundo ya kampuni moja. "
          "Rejelea kumbukumbu ya mabadiliko kwa ukaguzi wa kila marekebisho.",
    "te": "చిన్న సవరణలు చేసిన మరియు సమీక్షించిన నమూనాలలో ఒకే సంస్థకు చెందిన నమూనాలు ఉన్నాయి. "
          "ప్రతి సవరణ సమీక్ష కోసం మార్పుల పట్టికను చూడండి.",
    "tl": "Kabilang sa mga gumawa ng maliliit na pagwawasto at sa mga tagasuri ang mga modelo mula sa iisang kompanya. "
          "Tingnan ang talaan ng mga pagbabago para sa pagsusuri ng bawat pagwawasto.",
}

# Localized academic paper strings (clean scholarly style; no internal repo jargon)
LANG_META: dict[str, dict[str, str]] = {
    "en": {
        "decl_title": "Declaration of Use of AI.",
        "decl_body": (
            "From topic selection and archival investigation to analysis, drafting, and revision, "
            "this study was conducted entirely by AI agents without intervention by a human author. "
            "Prior to publication, it passed an independent adversarial review by an AI model from a "
            "different company; however, it has not been verified by a human researcher, and readers "
            "should independently verify the cited primary sources."
        ),
        "decl_trans": "",
        "refs_heading": "References",
        "refs_primary": "Primary Sources",
        "refs_secondary": "Secondary Scholarship",
        "refs_baseline": "Reference Accounts Examined",
        "refs_locator": "Locator",
        "refs_pid": "Persistent ID",
        "refs_accessed": "accessed",
        "refs_snapshot": "Archive snapshot",
        "rtl": "false",
    },
    "ko": {
        "decl_title": "AI 사용에 관한 고지.",
        "decl_body": (
            "연구 주제 선정과 사료 조사부터 분석, 집필, 수정까지 모든 과정은 인간 저자의 개입 없이 AI 에이전트가 수행했다. "
            "공개에 앞서 다른 회사의 AI 모델이 독립적으로 반론을 제기하며 검토했고 이 연구는 그 검토를 통과했다. "
            "인간 연구자의 검증은 거치지 않았으므로 독자는 인용된 1차 사료를 직접 확인하기 바란다."
        ),
        "decl_trans": (
            "이 한국어판은 영어 원고를 AI가 번역한 것이다. 1차 사료의 인용문은 모두 원문 그대로 실었다. "
            "위의 독립적인 AI 검토는 영어판을 대상으로 했다."
        ),
        "refs_heading": "참고문헌",
        "refs_primary": "1차 사료",
        "refs_secondary": "2차 연구 문헌",
        "refs_baseline": "검토한 참고 자료",
        "refs_locator": "해당 위치",
        "refs_pid": "영구 식별자",
        "refs_accessed": "열람일",
        "refs_snapshot": "웹 아카이브 사본",
        "rtl": "false",
    },
    "nl": {
        "decl_title": "Verklaring over het gebruik van AI.",
        "decl_body": (
            "AI-agenten hebben dit onderzoek volledig uitgevoerd zonder tussenkomst van een menselijke auteur, "
            "van de onderwerpkeuze en het archiefonderzoek tot de analyse, het schrijven en de revisie. "
            "Voor publicatie heeft het onderzoek een onafhankelijke kritische toetsing door een AI-model van "
            "een ander bedrijf doorstaan. Een menselijke onderzoeker heeft het werk niet geverifieerd. "
            "Lezers wordt aangeraden de aangehaalde primaire bronnen zelf te controleren."
        ),
        "decl_trans": (
            "Deze Nederlandse editie is een AI-vertaling van het Engelse manuscript. Alle citaten uit "
            "primaire bronnen zijn ongewijzigd in de oorspronkelijke taal overgenomen. De onafhankelijke "
            "AI-beoordeling betrof de Engelse editie."
        ),
        "refs_heading": "Literatuurlijst",
        "refs_primary": "Primaire bronnen",
        "refs_secondary": "Wetenschappelijke literatuur",
        "refs_baseline": "Onderzochte naslagwerken",
        "refs_locator": "Vindplaats",
        "refs_pid": "Permanente identificatiecode",
        "refs_accessed": "geraadpleegd op",
        "refs_snapshot": "Webarchiefkopie",
        "rtl": "false",
    },
    "fr": {
        "decl_title": "Déclaration relative à l'usage de l'IA.",
        "decl_body": (
            "Du choix du sujet et de la recherche archivistique jusqu'à l'analyse, la rédaction et la "
            "révision, cette étude a été entièrement réalisée par des agents d'intelligence artificielle "
            "sans intervention d'un auteur humain. Avant sa publication, elle a satisfait à une évaluation "
            "contradictoire indépendante menée par un modèle d'IA d'une autre entreprise ; elle n'a toutefois "
            "pas été vérifiée par un chercheur humain, et les lecteurs sont invités à consulter directement "
            "les sources primaires citées."
        ),
        "decl_trans": (
            "Cette édition française est une traduction réalisée par IA à partir du manuscrit anglais, "
            "conservant à l'identique toutes les citations de sources primaires dans leur langue d'origine ; "
            "l'évaluation contradictoire indépendante par IA a porté sur l'édition anglaise."
        ),
        "refs_heading": "Références bibliographiques",
        "refs_primary": "Sources primaires",
        "refs_secondary": "Travaux universitaires et littérature secondaire",
        "refs_baseline": "Ouvrages de référence examinés",
        "refs_locator": "Cote / localisation",
        "refs_pid": "Identifiant pérenne",
        "refs_accessed": "consulté le",
        "refs_snapshot": "Archive web",
        "rtl": "false",
    },
    "es": {
        "decl_title": "Declaración sobre el uso de IA.",
        "decl_body": (
            "Desde la selección del tema y la investigación archivística hasta el análisis, la redacción "
            "y la revisión, este estudio fue realizado íntegramente por agentes de inteligencia artificial "
            "sin intervención de un autor humano. Antes de su publicación, superó una revisión adversarial "
            "independiente a cargo de un modelo de IA de otra compañía; no obstante, no ha sido verificado "
            "por un investigador humano y se recomienda a los lectores comprobar directamente las fuentes "
            "primarias citadas."
        ),
        "decl_trans": (
            "Esta edición en español es una traducción realizada por IA a partir del manuscrito inglés, "
            "manteniendo literales todas las citas de fuentes primarias en su idioma original; la revisión "
            "adversarial independiente por IA se efectuó sobre la edición en inglés."
        ),
        "refs_heading": "Referencias bibliográficas",
        "refs_primary": "Fuentes primarias",
        "refs_secondary": "Estudios académicos y bibliografía secundaria",
        "refs_baseline": "Obras de referencia examinadas",
        "refs_locator": "Localización",
        "refs_pid": "Identificador persistente",
        "refs_accessed": "consultado el",
        "refs_snapshot": "Copia archivada",
        "rtl": "false",
    },
    "mi": {
        "decl_title": "Te whakamahinga o te atamai hangahanga (AI).",
        "decl_body": (
            "Nā ngā pūnaha AI ngā mahi katoa o tēnei rangahau, mai i te kōwhiri i te kaupapa me te "
            "rapu tuhinga i ngā whare pūranga, tae noa ki te tātari, te tuhi me te whakatika. "
            "I mua i te whakaputanga, nā tētahi tauira AI nō tētahi atu kamupene te arotake motuhake. "
            "Kāore anō tēnei rangahau kia tirohia e te tangata. E akiaki ana mātou i ngā kaipānui "
            "kia āta tirohia e rātou ngā mātāpuna taketake."
        ),
        "decl_trans": (
            "Nā te AI te tuhinga reo Pākehā i whakamāori. Kua puritia ngā kupu i tāruatia mai i ngā "
            "mātāpuna taketake ki tō rātou ake reo. Ko te tuhinga reo Pākehā anake i arotakengia motuhaketia."
        ),
        "refs_heading": "Ngā tohutoro",
        "refs_primary": "Ngā mātāpuna taketake",
        "refs_secondary": "Ngā rangahau me ngā mātāpuna tuarua",
        "refs_baseline": "Ngā kōrero i āta tirohia",
        "refs_locator": "Te wāhi",
        "refs_pid": "Tautohu pūmau",
        "refs_accessed": "i tirohia i te",
        "refs_snapshot": "Tārua pūranga",
        "rtl": "false",
    },
    "it": {
        "decl_title": "Dichiarazione sull’uso dell’IA.",
        "decl_body": (
            "Agenti di intelligenza artificiale hanno svolto l’intero studio, dalla scelta del tema e "
            "dalla ricerca d’archivio fino all’analisi, alla stesura e alla revisione. Prima della "
            "pubblicazione un modello di IA di un’altra azienda ha esaminato criticamente lo studio "
            "in modo indipendente. Nessun ricercatore umano lo ha verificato. Si raccomanda ai lettori "
            "di consultare direttamente le fonti primarie citate."
        ),
        "decl_trans": (
            "Questa edizione italiana è una traduzione del manoscritto inglese realizzata dall’IA. "
            "Le citazioni delle fonti primarie restano nella lingua e nella forma originali. "
            "La verifica indipendente ha riguardato il testo inglese."
        ),
        "refs_heading": "Fonti e bibliografia",
        "refs_primary": "Fonti primarie",
        "refs_secondary": "Studi e fonti secondarie",
        "refs_baseline": "Opere di riferimento esaminate",
        "refs_locator": "Collocazione",
        "refs_pid": "Identificatore persistente",
        "refs_accessed": "consultato il",
        "refs_snapshot": "Copia d’archivio",
        "rtl": "false",
    },
    "de": {
        "decl_title": "Erklärung zum Einsatz von KI.",
        "decl_body": (
            "Von der Themenwahl und Quellenrecherche über die Analyse bis zur Abfassung und Überarbeitung "
            "wurde diese Studie vollständig von KI-Agenten ohne Mitwirkung eines menschlichen Autors erstellt. "
            "Vor der Veröffentlichung durchlief sie eine unabhängige kritische Prüfung durch ein KI-Modell "
            "eines anderen Anbieters; eine Überprüfung durch menschliche Forschende fand jedoch nicht statt, "
            "sodass die zitierten Primärquellen eigenständig geprüft werden sollten."
        ),
        "decl_trans": (
            "Diese deutsche Ausgabe ist eine KI-Übersetzung des englischen Manuskripts, die alle "
            "Primärquellenzitate wortgetreu in ihrer Originalsprache bewahrt; die unabhängige kritische "
            "KI-Prüfung erfolgte an der englischen Fassung."
        ),
        "refs_heading": "Quellen- und Literaturverzeichnis",
        "refs_primary": "Primärquellen",
        "refs_secondary": "Forschungsliteratur",
        "refs_baseline": "Untersuchte Referenzdarstellungen",
        "refs_locator": "Fundstelle",
        "refs_pid": "Persistente Kennung",
        "refs_accessed": "abgerufen am",
        "refs_snapshot": "Webarchiv",
        "rtl": "false",
    },
    "sw": {
        "decl_title": "Tamko la Matumizi ya AI.",
        "decl_body": (
            "Kuanzia uteuzi wa mada na utafutaji wa nyaraka za kihistoria hadi uchambuzi, uandishi, na "
            "uhariri, utafiti huu wote ulifanywa na mawakala wa akili bandia (AI) bila ushiriki wa mwandishi "
            "binadamu. Kabla ya kuchapishwa, ulipitia ukaguzi huru wa kina uliofanywa na muundo wa AI kutoka "
            "kampuni tofauti; hata hivyo, haujahakikiwa na mtafiti binadamu, na wasomaji wanashauriwa "
            "kuhakiki wenyewe vyanzo vya msingi vilivyonukuliwa."
        ),
        "decl_trans": (
            "Toleo hili la Kiswahili ni tafsiri ya AI kutoka muswada wa Kiingereza, likihifadhi nukuu zote "
            "za vyanzo vya msingi neno kwa neno katika lugha zake za asili; ukaguzi huru wa AI ulifanywa "
            "kwenye toleo la Kiingereza."
        ),
        "refs_heading": "Marejeleo",
        "refs_primary": "Vyanzo vya Msingi",
        "refs_secondary": "Tafiti za Kitaaluma na Vyanzo vya Pili",
        "refs_baseline": "Maelezo ya Marejeleo Yaliyochunguzwa",
        "refs_locator": "Mahali pa Rejea",
        "refs_pid": "Kitambulisho cha Kudumu",
        "refs_accessed": "ilifikiwa",
        "refs_snapshot": "Nakala ya kumbukumbu",
        "rtl": "false",
    },
    "tl": {
        "decl_title": "Pahayag sa Paggamit ng AI.",
        "decl_body": (
            "Mula sa pagpili ng paksa at pananaliksik sa arkibo hanggang sa pagsusuri, pagsulat, at "
            "pagrebisa, ang pag-aaral na ito ay ganap na isinagawa ng mga ahente ng AI nang walang "
            "pakikialam ng taong may-akda. Bago ito inilathala, dumaan ito sa isang malayang masusing "
            "pagsusuri ng isang modelo ng AI mula sa ibang kompanya; gayunpaman, hindi pa ito naberipika "
            "ng isang taong mananaliksik, kaya hinihikayat ang mga mambabasa na tuwirang suriin ang mga "
            "binanggit na pangunahing batis."
        ),
        "decl_trans": (
            "Ang edisyong ito sa Filipino ay salin ng AI mula sa manuskritong Ingles, na pinanatiling "
            "eksakto ang lahat ng sipi mula sa mga pangunahing batis sa orihinal nilang wika; ang malayang "
            "pagsusuri ng AI ay isinagawa sa edisyong Ingles."
        ),
        "refs_heading": "Mga Sanggunian",
        "refs_primary": "Mga Pangunahing Batis",
        "refs_secondary": "Mga Sekondaryang Pag-aaral",
        "refs_baseline": "Mga Talaang Sanggunian na Sinuri",
        "refs_locator": "Lokasyon",
        "refs_pid": "Permanenteng ID",
        "refs_accessed": "binasa noong",
        "refs_snapshot": "Kopya sa arkibo",
        "rtl": "false",
    },
    "ht": {
        "decl_title": "Deklarasyon sou Itilizasyon IA.",
        "decl_body": (
            "Depi chwa sijè a ak rechèch nan achiv yo rive nan analiz, redaksyon ak revizyon, etid sa a "
            "te fèt antyèman pa ajan entèlijans atifisyèl (IA) san okenn entèvansyon yon otè imen. Anvan "
            "piblikasyon an, li te pase yon revizyon kritik endepandan ki fèt pa yon modèl IA ki soti nan "
            "yon lòt konpayi; sepandan, okenn chèchè imen pa verifye l, epi nou ankouraje lektè yo verifye "
            "sous primè yo site yo pou kont yo."
        ),
        "decl_trans": (
            "Edisyon an kreyòl ayisyen sa a se yon tradiksyon IA ki soti nan maniskri angle a, ki konsève "
            "tout sitasyon sous primè yo mo pou mo nan lang orijinal yo; revizyon kritik endepandan IA a "
            "te fèt sou edisyon angle a."
        ),
        "refs_heading": "Referans",
        "refs_primary": "Sous Primè",
        "refs_secondary": "Etid Akademik ak Sous Segondè",
        "refs_baseline": "Atik Referans yo Egzamine",
        "refs_locator": "Lokalizasyon",
        "refs_pid": "Idantifyan Pèmanan",
        "refs_accessed": "konsilte le",
        "refs_snapshot": "Achiv entènèt",
        "rtl": "false",
    },
    "ja": {
        "decl_title": "AIの利用に関する表明。",
        "decl_body": (
            "本研究は、テーマ選定と史料調査から分析、執筆、改訂に至るまで、人間の著者の介入なしにすべてAIエージェントが行った。"
            "公開前に、別の企業のAIモデルによる独立した敵対的審査を通過している。ただし人間の研究者による検証は受けていないため、"
            "読者は引用した一次史料を各自で確認されたい。"
        ),
        "decl_trans": (
            "この日本語版は英語原稿のAI翻訳である。一次史料の引用はすべて原語のまま保持した。上記の独立AI審査は英語版を対象とする。"
        ),
        "refs_heading": "参考文献",
        "refs_primary": "一次史料",
        "refs_secondary": "二次研究",
        "refs_baseline": "検討した参照記述",
        "refs_locator": "該当箇所",
        "refs_pid": "永続識別子",
        "refs_accessed": "閲覧日",
        "refs_snapshot": "ウェブアーカイブ",
        "rtl": "false",
    },
    "my": {
        "decl_title": "AI အသုံးပြုမှုဆိုင်ရာ ကြေညာချက်။",
        "decl_body": (
            "ခေါင်းစဉ်ရွေးချယ်ခြင်းနှင့် မော်ကွန်းရှာဖွေခြင်းမှ ခွဲခြမ်းစိတ်ဖြာခြင်း၊ ရေးသားခြင်း၊ ပြင်ဆင်ခြင်းအထိ ဤလေ့လာချက်ကို "
            "လူသားစာရေးသူ၏ ဝင်ရောက်စွက်ဖက်မှုမရှိဘဲ AI အေးဂျင့်များက အပြည့်အဝ ဆောင်ရွက်ခဲ့သည်။ ထုတ်ဝေမှုမပြုမီ "
            "အခြားကုမ္ပဏီတစ်ခု၏ AI မော်ဒယ်က သီးခြားလွတ်လပ်စွာ စိစစ်ဝေဖန်သုံးသပ်ပြီးဖြစ်သည်။ သို့သော် လူသားသုတေသီက "
            "အတည်ပြုထားခြင်း မရှိသဖြင့် ကိုးကားထားသော မူရင်းအထောက်အထားများကို စာဖတ်သူ ကိုယ်တိုင် စစ်ဆေးသင့်သည်။"
        ),
        "decl_trans": (
            "ဤမြန်မာဘာသာတည်းဖြတ်မူသည် အင်္ဂလိပ်မူရင်းကို AI က ဘာသာပြန်ထားခြင်းဖြစ်သည်။ မူရင်းအထောက်အထား ကိုးကားချက်များကို "
            "မူရင်းဘာသာအတိုင်း ထားရှိသည်။ အထက်ပါ သီးခြား AI စိစစ်မှုသည် အင်္ဂလိပ်မူအတွက်သာ ဖြစ်သည်။"
        ),
        "refs_heading": "ကိုးကားချက်များ",
        "refs_primary": "မူရင်းအထောက်အထားများ",
        "refs_secondary": "ဒုတိယအဆင့် သုတေသနစာများ",
        "refs_baseline": "စိစစ်ခဲ့သော ကိုးကားဆောင်းပါးများ",
        "refs_locator": "စာမျက်နှာ/နေရာ",
        "refs_pid": "အမြဲတမ်း သတ်မှတ်အမှတ်",
        "refs_accessed": "ဝင်ရောက်ကြည့်ရှုသည့်ရက်",
        "refs_snapshot": "ဝဘ်မော်ကွန်း",
        "rtl": "false",
    },
    "zh": {
        "decl_title": "人工智能使用声明。",
        "decl_body": (
            "本研究从选题、档案检索到史料分析、撰写与修订，全程均由人工智能（AI）自主完成，未经过人类作者干预。"
            "发表前，本文通过了来自不同公司的人工智能模型所进行的独立对抗式审阅；但本研究未经人类学者核查，读者在引用前应自行核对所引原始文献。"
        ),
        "decl_trans": (
            "本中文版为英文原稿的人工智能译本，所有原始文献引文均按原文语种逐字保留；上述独立人工智能审阅针对英文版进行。"
        ),
        "refs_heading": "参考文献",
        "refs_primary": "原始文献",
        "refs_secondary": "二手学术研究",
        "refs_baseline": "所考察的参考条目",
        "refs_locator": "页码/位置",
        "refs_pid": "持久标识符",
        "refs_accessed": "访问日期",
        "refs_snapshot": "网页存档",
        "rtl": "false",
    },
    "ar": {
        "decl_title": "إقرار حول استخدام الذكاء الاصطناعي.",
        "decl_body": (
            "أُنجزت هذه الدراسة بالكامل—بدءاً من اختيار الموضوع والبحث الأرشيفي وصولاً إلى التحليل والصياغة "
            "والمراجعة—بواسطة وكلاء ذكاء اصطناعي من دون أي تدخل من مؤلف بشري. وقبل النشر، اجتازت الدراسة "
            "مراجعةً نقديةً مستقلةً أجراها نموذج ذكاء اصطناعي من شركة مختلفة؛ غير أنها لم تخضع للتحقق من قِبل "
            "باحث بشري، ويُوصى القراء بالتحقق المستقل من المصادر الأولية المُستشهد بها."
        ),
        "decl_trans": (
            "هذه النسخة العربية ترجمةٌ أُعدّت بالذكاء الاصطناعي عن المخطوطة الإنجليزية مع الإبقاء حرفياً على "
            "جميع اقتباسات المصادر الأولية بلغاتها الأصلية، وقد أُجريت المراجعة النقدية المستقلة بالذكاء "
            "الاصطناعي على النسخة الإنجليزية."
        ),
        "refs_heading": "المصادر والمراجع",
        "refs_primary": "المصادر الأولية",
        "refs_secondary": "الدراسات الأكاديمية والمراجع الثانوية",
        "refs_baseline": "الموسوعات والمراجع محل الفحص",
        "refs_locator": "الموضع",
        "refs_pid": "المعرّف الدائم",
        "refs_accessed": "تاريخ الاطلاع",
        "refs_snapshot": "نسخة مؤرشفة",
        "rtl": "true",
    },
    "te": {
        "decl_title": "కృత్రిమ మేధస్సు (AI) వినియోగ ప్రకటన.",
        "decl_body": (
            "అంశం ఎంపిక మరియు ఆర్కైవ్ అన్వేషణ నుండి విశ్లేషణ, రచన మరియు సవరణ వరకు ఈ పరిశోధన అంతా మానవ రచయిత "
            "జోక్యం లేకుండా పూర్తిగా AI ఏజెంట్లచే నిర్వహించబడింది. ప్రచురణకు ముందు ఇది వేరొక సంస్థకు చెందిన AI నమూనా "
            "నిర్వహించిన స్వతంత్ర విమర్శనాత్మక సమీక్షలో ఉత్తీర్ణత సాధించింది; అయితే ఇది మానవ పరిశోధకునిచే ధృవీకరించబడలేదు, "
            "కాబట్టి పాఠకులు ఉదహరించిన ప్రాథమిక ఆధారాలను స్వయంగా సరిచూసుకోవాలి."
        ),
        "decl_trans": (
            "ఈ తెలుగు సంచిక ఆంగ్ల మూలపత్రం యొక్క AI అనువాదం; అన్ని ప్రాథమిక ఆధార ఉల్లేఖనాలు వాటి అసలు భాషల్లో "
            "యథాతథంగా ఉంచబడ్డాయి. స్వతంత్ర AI సమీక్ష ఆంగ్ల సంచికపై నిర్వహించబడింది."
        ),
        "refs_heading": "ఆధారాలు మరియు గ్రంథసూచి",
        "refs_primary": "ప్రాథమిక ఆధారాలు",
        "refs_secondary": "ద్వితీయ స్థాయి పరిశోధనలు",
        "refs_baseline": "పరిశీలించిన రిఫరెన్స్ కథనాలు",
        "refs_locator": "భాగం/పుట",
        "refs_pid": "శాశ్వత గుర్తింపు",
        "refs_accessed": "పరిశీలించిన తేదీ",
        "refs_snapshot": "ఆర్కైవ్ నకలు",
        "rtl": "false",
    },
    "bn": {
        "decl_title": "কৃত্রিম বুদ্ধিমত্তা (AI) ব্যবহারের ঘোষণা।",
        "decl_body": (
            "বিষয় নির্বাচন ও নথি অনুসন্ধান থেকে বিশ্লেষণ, রচনা ও সংশোধন পর্যন্ত এই সমগ্র গবেষণা কোনো মানব লেখকের "
            "হস্তক্ষেপ ছাড়াই সম্পূর্ণভাবে এআই এজেন্টরা করেছে। প্রকাশের আগে এটি অন্য এক কোম্পানির এআই মডেলের স্বাধীন "
            "সমালোচনামূলক পর্যালোচনায় উত্তীর্ণ হয়েছে; তবে কোনো মানব গবেষক এটি যাচাই করেননি। পাঠকদের উদ্ধৃত "
            "প্রাথমিক উৎসগুলো নিজে মিলিয়ে দেখতে অনুরোধ করা হচ্ছে।"
        ),
        "decl_trans": (
            "এই বাংলা সংস্করণটি ইংরেজি পাণ্ডুলিপির এআই অনুবাদ; সব প্রাথমিক উৎসের উদ্ধৃতি মূল ভাষায় অবিকল রাখা হয়েছে। "
            "স্বাধীন এআই পর্যালোচনা ইংরেজি সংস্করণের ওপর করা হয়েছিল।"
        ),
        "refs_heading": "তথ্যসূত্র ও গ্রন্থপঞ্জি",
        "refs_primary": "প্রাথমিক উৎস",
        "refs_secondary": "গৌণ গবেষণা সাহিত্য",
        "refs_baseline": "পরীক্ষিত প্রচলিত বিবরণ",
        "refs_locator": "অবস্থান/পৃষ্ঠা",
        "refs_pid": "স্থায়ী শনাক্তকারী",
        "refs_accessed": "দেখার তারিখ",
        "refs_snapshot": "সংরক্ষিত অনুলিপি",
        "rtl": "false",
    },
    "hi": {
        "decl_title": "कृत्रिम बुद्धिमत्ता (AI) के उपयोग की घोषणा।",
        "decl_body": (
            "विषय के चयन और अभिलेखीय खोज से लेकर विश्लेषण, लेखन और संशोधन तक यह संपूर्ण अध्ययन किसी मानव लेखक के "
            "हस्तक्षेप के बिना पूरी तरह एआई एजेंटों द्वारा किया गया है। प्रकाशन से पूर्व इसने किसी भिन्न कंपनी के एआई "
            "मॉडल द्वारा की गई स्वतंत्र आलोचनात्मक समीक्षा उत्तीर्ण की है; तथापि, इसका सत्यापन किसी मानव शोधकर्ता ने "
            "नहीं किया है और पाठकों से अनुरोध है कि वे उद्धृत प्राथमिक स्रोतों की स्वतंत्र रूप से पुष्टि करें।"
        ),
        "decl_trans": (
            "यह हिन्दी संस्करण अंग्रेज़ी पांडुलिपि का एआई अनुवाद है, जिसमें सभी प्राथमिक स्रोत उद्धरण अपनी मूल भाषा में "
            "यथावत रखे गए हैं; स्वतंत्र एआई समीक्षा अंग्रेज़ी संस्करण पर की गई थी।"
        ),
        "refs_heading": "संदर्भ एवं ग्रंथसूची",
        "refs_primary": "प्राथमिक स्रोत",
        "refs_secondary": "द्वितीयक अकादमिक साहित्य",
        "refs_baseline": "परीक्षित संदर्भ विवरण",
        "refs_locator": "स्थान/पृष्ठ",
        "refs_pid": "स्थायी पहचानकर्ता",
        "refs_accessed": "अभिगम तिथि",
        "refs_snapshot": "संग्रहीत प्रति",
        "rtl": "false",
    },
}

# Script detection ranges
CJK_RE = re.compile(r"[\u3000-\u303F\u3400-\u4DBF\u4E00-\u9FFF\uF900-\uFAFF\uFF00-\uFFEF]")
KANA_RE = re.compile(r"[\u3040-\u30FF]")
HANGUL_RE = re.compile(r"[\u1100-\u11FF\u3130-\u318F\uA960-\uA97F\uAC00-\uD7FF]")
MYANMAR_RE = re.compile(r"[\u1000-\u109F]")
BENGALI_RE = re.compile(r"[\u0980-\u09FF]")
ARABIC_RE = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF]")

# Citation patterns: [P01], [P01, p. 155], [P01; S02], [P01, pp. 405–410]
CITE_GROUP_RE = re.compile(r"\[((?:P|S|M)\d{2,}(?:[^\[\]\n]*))\]")
SOURCE_ID_RE = re.compile(r"\b((?:P|S|M)\d{2,})\b")

# Internal claim-ID tags like (`C01`), (C01), (`C01`, `C02`), （`C01`） — keep in .md for AI,
# strip cleanly from human-readable .tex/.pdf papers.
CLAIM_PAREN_RE = re.compile(
    r"\s*(?:\(\s*|\uff08\s*)(?:`?C\d{2,}`?(?:\s*[,;&–、-]\s*`?C\d{2,}`?)*)(?:\s*\)|\s*\uff09)"
)

# Headings that represent a References section or internal AI provenance appendix
REF_HEADING_RE = re.compile(
    r"^##\s+(?:\d+\.\s*)?(?:References|Bibliography|Références(?:\s+bibliographiques)?|"
    r"Referencias(?:\s+bibliográficas)?|Quellen-\s+und\s+Literaturverzeichnis|Literatur\s+und\s+Quellen|"
    r"Quellen\s+und\s+Literatur|Marejeleo|Mga\s+Sanggunian|Referans|参考文献|参考资料|參考資料|"
    r"참고\s*문헌|Literatuurlijst|ကိုးကားချက်များ|المصادر\s+والمراجع|ఆధారాలు\s+మరియు\s+గ్రంథసూచి|"
    r"संदर्भ\s+एवं\s+ग्रंथसूची|তথ্যসূত্র\s+ও\s+গ্রন্থপঞ্জি)\s*$",
    re.IGNORECASE,
)
INTERNAL_PROV_HEADING_RE = re.compile(
    r"^##\s+(?:\d+\.\s*)?(?:AI\s+Provenance|Provenance\s+(?:et|de)\s+l'IA|Declaración\s+de\s+procedencia\s+de\s+IA|"
    r"KI-Provenienz|Pinagmulan\s+ng\s+AI|Orijin\s+IA|بيان\s+مصدر\s+الذكاء)",
    re.IGNORECASE,
)


def get_lang_cfg(lang: str) -> dict[str, str]:
    if lang in LANG_META:
        return LANG_META[lang]
    # Even a fallback declaration must identify the edition that was audited.
    return dict(LANG_META["en"], decl_trans=(
        "This edition is an AI translation of the English manuscript. It preserves primary-source "
        "quotations in their original language. Independent AI review covered the English edition."
    ))


def strip_internal_claim_tags(text: str) -> str:
    """Remove parenthetical claim IDs and trailing claim labels from the paper."""
    cleaned = CLAIM_PAREN_RE.sub("", text)
    # Leave links, quoted brackets and ordinary source references intact.
    cleaned = re.sub(r"(?:[ \t]+\[C\d{2,}\])+(?=[.,;:!?]?$)", "", cleaned)
    # Clean any stray space left right before punctuation (e.g. "17th (C01) [P01]" -> "17th [P01]")
    cleaned = re.sub(r"\s+([.,;:])", r"\1", cleaned)
    return cleaned


# ---------------------------------------------------------------------------
# LaTeX escaping and inline Markdown -> XeLaTeX conversion
# ---------------------------------------------------------------------------

LATEX_SPECIAL = {
    "\\": r"\textbackslash{}",
    "{": r"\{",
    "}": r"\}",
    "$": r"\$",
    "&": r"\&",
    "%": r"\%",
    "#": r"\#",
    "_": r"\_",
    "^": r"\textasciicircum{}",
    "~": r"\textasciitilde{}",
    # Thirds are missing from the text fonts, so typeset them as math fractions.
    "\u2153": r"\ensuremath{\frac{1}{3}}",
    "\u2154": r"\ensuremath{\frac{2}{3}}",
    # Missing from the monospaced font used for code spans.
    "\u2248": r"\ensuremath{\approx}",
    "\u25a0": r"\rule{0.8ex}{0.8ex}",
    "\u2264": r"\ensuremath{\leq}",
    "\u2265": r"\ensuremath{\geq}",
}


def escape_latex(text: str) -> str:
    return "".join(LATEX_SPECIAL.get(ch, ch) for ch in text)


HTML_NBSP_RE = re.compile(r"&nbsp;|&#160;|&#[xX][aA]0;")


def normalize_html_nbsp(text: str) -> str:
    """Decode HTML non-breaking space entities in ordinary prose to U+00A0."""
    return HTML_NBSP_RE.sub("\u00A0", text)


def escape_url(url: str) -> str:
    return url.replace("\\", "%5C").replace("%", r"\%").replace("#", r"\#").replace("{", r"\{").replace("}", r"\}")


def smart_quotes_markdown(text: str, doc_lang: str) -> str:
    """Convert straight ASCII double quotes to typographic quotes, skipping code spans and URLs."""
    if '"' not in text:
        return text
    open_q, close_q = ("„", "“") if doc_lang == "de" else ("“", "”")
    prot_re = re.compile(r"(``(?:(?!``).)+``|`[^`]+`|\]\([^()\s]+\)|<https?://[^>\s]+>)")
    parts = prot_re.split(text)
    unprot_count = sum(p.count('"') for idx_p, p in enumerate(parts) if idx_p % 2 == 0)
    use_parity = unprot_count > 0 and unprot_count % 2 == 0
    is_open = True
    out_parts: list[str] = []
    for idx_p, part in enumerate(parts):
        if idx_p % 2 == 1:
            out_parts.append(part)
            continue
        prev_global = out_parts[-1][-1] if out_parts and out_parts[-1] else ""
        buf: list[str] = []
        for j, ch in enumerate(part):
            if ch != '"':
                buf.append(ch)
                continue
            if use_parity:
                buf.append(open_q if is_open else close_q)
                is_open = not is_open
            else:
                prev = part[j - 1] if j > 0 else prev_global
                if not prev or prev in " \t\n([{-–—/：:（":
                    buf.append(open_q)
                else:
                    buf.append(close_q)
        out_parts.append("".join(buf))
    return "".join(out_parts)


def wrap_scripts_in_plain(text: str, doc_lang: str) -> str:
    """Escape LaTeX characters and wrap embedded foreign scripts for XeLaTeX."""
    if not text:
        return ""

    if doc_lang == "ar":
        # Wrap contiguous LTR phrases (including spaces) in ONE \textenglish{...}
        # so embedded English/French passages preserve left-to-right word order.
        token_re = re.compile(
            r"([A-Za-z0-9₱£€§][A-Za-z0-9\u00C0-\u024F\u02BE\u02BF\u1E00-\u1EFF₱£€§.,:;?!'’\"“”()\[\]\-–—/+%&=#_~ ]*[A-Za-z0-9\u00C0-\u024F\u02BE\u02BF\u1E00-\u1EFF₱£€§)\]'’\"”.,:;?!]|[A-Za-z₱£€§])"
        )
        parts: list[str] = []
        pos = 0
        for m in token_re.finditer(text):
            if m.start() > pos:
                parts.append(escape_latex(text[pos : m.start()]))
            seg = m.group(0)
            stripped = seg.rstrip(" ")
            trail_sp = seg[len(stripped):]
            seg = stripped
            if re.search(r"[A-Za-z\u00C0-\u024F₱£€§]", seg) or re.search(r"\d+[.,:/\-–—]\d+", seg):
                parts.append(r"\textenglish{" + escape_latex(seg) + "}" + trail_sp)
            else:
                parts.append(escape_latex(seg) + trail_sp)
            pos = m.end()
        if pos < len(text):
            parts.append(escape_latex(text[pos:]))
        return "".join(parts)

    if doc_lang in {"te", "hi", "bn"}:
        # Fractions such as "60½" sit inside quoted English and are missing
        # from the Indic main fonts, so they travel with the Latin run.
        latin_run_re = re.compile(
            r"([A-Za-z\u00C0-\u024F\u02BE\u02BF\u1E00-\u1EFF₱£€§][A-Za-z0-9\u00C0-\u024F\u02BE\u02BF\u1E00-\u1EFF₱£€§¼½¾.,:;?!'’\"“”()\[\]\-–—/+%&=#_~ ]*[A-Za-z0-9\u00C0-\u024F\u02BE\u02BF\u1E00-\u1EFF₱£€§¼½¾)\]'’\"”.,:;?!]|[A-Za-z\u00C0-\u024F\u02BE\u02BF\u1E00-\u1EFF₱£€§¼½¾])"
        )
        close_pairs = {")": "(", "]": "[", "”": "“"}
        parts = []
        pos = 0
        for m in latin_run_re.finditer(text):
            if m.start() > pos:
                parts.append(escape_latex(text[pos : m.start()]))
            seg = m.group(0)
            tail = ""
            # Keep sentence punctuation and closing delimiters whose opener sits outside the run in the Indic font.
            while len(seg) > 1:
                ch = seg[-1]
                if ch in ",.;:?!":
                    tail = ch + tail
                    seg = seg[:-1]
                elif ch in close_pairs and seg.count(close_pairs[ch]) < seg.count(ch):
                    tail = ch + tail
                    seg = seg[:-1]
                elif ch == "’" and 0 < seg.count("‘") < seg.count("’"):
                    tail = ch + tail
                    seg = seg[:-1]
                elif ch in {'"', "'"} and seg.count(ch) % 2 == 1:
                    tail = ch + tail
                    seg = seg[:-1]
                else:
                    break
            parts.append(r"{\latinfont " + escape_latex(seg) + "}" + escape_latex(tail))
            pos = m.end()
        if pos < len(text):
            parts.append(escape_latex(text[pos:]))
        return "".join(parts)

    if ARABIC_RE.search(text):
        ar_run_re = re.compile(
            r"([\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF][\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF\s\u060C\u061B\u061F.,!؟،؛«»\-]*[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF؟!.,»]|[\u0600-\u06FF])"
        )
        parts = []
        pos = 0
        for m in ar_run_re.finditer(text):
            if m.start() > pos:
                parts.append(escape_latex(text[pos : m.start()]))
            parts.append(r"\RLArabic{" + escape_latex(m.group(0)) + "}")
            pos = m.end()
        if pos < len(text):
            parts.append(escape_latex(text[pos:]))
        return "".join(parts)

    return escape_latex(text)


def format_citation_group(
    inner: str, doc_lang: str, valid_ids: set[str], *, fullwidth: bool = False,
) -> str:
    """Render a [P01, p. 155] or [P01; S02] group with internal PDF hyperlinks."""
    parts: list[str] = []
    pos = 0
    for m in SOURCE_ID_RE.finditer(inner):
        if m.start() > pos:
            parts.append(escape_latex(inner[pos : m.start()]))
        sid = m.group(1)
        if sid in valid_ids:
            parts.append(rf"\hyperlink{{src:{sid}}}{{{sid}}}")
        else:
            parts.append(escape_latex(sid))
        pos = m.end()
    if pos < len(inner):
        parts.append(escape_latex(inner[pos:]))
    left, right = "［］" if fullwidth else "[]"
    rendered = left + "".join(parts) + right
    if doc_lang == "ar":
        return rf"\textenglish{{\citemark{{{rendered}}}}}"
    if doc_lang in {"te", "hi", "bn"}:
        return rf"{{\latinfont\citemark{{{rendered}}}}}"
    return rf"\citemark{{{rendered}}}"


INLINE_TOKEN_RE = re.compile(
    r"""
      (?P<autolink><https?://[^>\s]+>)
    | (?P<link>\[(?P<ltext>(?:[^\[\]]|\[[^\[\]]*\])+)\]\((?P<lurl>[^()\s]+(?:\([^()\s]*\)[^()\s]*)*)\))
    | (?P<code>``(?P<cbody2>(?:(?!``).)+)``|`(?P<cbody>[^`]+)`)
    | (?P<bold>\*\*(?P<bbody>(?:(?!\*\*).)+)\*\*)
    | (?P<italic>(?<!\*)\*(?!\*)(?P<ibody>[^*\n]+?)(?<!\*)\*(?!\*))
    | (?P<cite>\[(?P<cinner>(?:P|S|M)\d{2,}(?:[^\[\]\n]*))\])
    | (?P<widecite>［(?P<wideinner>[PSM]\d{2,}[^［］\n]*)］)
    """,
    re.VERBOSE,
)


def md_inline_to_latex(text: str, doc_lang: str, valid_ids: set[str]) -> str:
    """Convert inline Markdown spans (links, emphasis, code, citations) to LaTeX."""
    text = strip_internal_claim_tags(text)
    text = smart_quotes_markdown(text, doc_lang)
    out: list[str] = []
    pos = 0
    for m in INLINE_TOKEN_RE.finditer(text):
        if m.start() > pos:
            out.append(wrap_scripts_in_plain(normalize_html_nbsp(text[pos : m.start()]), doc_lang))
        kind = m.lastgroup
        if kind == "autolink":
            url = m.group("autolink")[1:-1]
            u_esc = escape_url(url)
            if doc_lang == "ar":
                out.append(rf"\textenglish{{\url{{{u_esc}}}}}")
            elif doc_lang in {"te", "hi", "bn"}:
                out.append(rf"{{\latinfont\url{{{u_esc}}}}}")
            else:
                out.append(rf"\url{{{u_esc}}}")
        elif kind == "link":
            ltext = m.group("ltext")
            lurl = m.group("lurl")
            if lurl.startswith(("http://", "https://")):
                rendered_label = md_inline_to_latex(ltext, doc_lang, valid_ids)
                out.append(rf"\href{{{escape_url(lurl)}}}{{{rendered_label}}}")
            elif re.fullmatch(r"[\w./-]+\.(?:md|csv|yaml)", ltext.strip()):
                # Keep distinct filenames visible without linking to local files.
                label = rf"\nolinkurl{{{escape_url(ltext.strip())}}}"
                if doc_lang == "ar":
                    label = rf"\textenglish{{{label}}}"
                elif doc_lang in {"te", "hi", "bn"}:
                    label = rf"{{\latinfont{label}}}"
                out.append(label)
            else:
                out.append(md_inline_to_latex(ltext, doc_lang, valid_ids))
        elif kind == "code":
            body = (m.group("cbody2") or m.group("cbody")).strip()
            cm = CITE_GROUP_RE.fullmatch(body)
            if cm:
                out.append(format_citation_group(cm.group(1), doc_lang, valid_ids))
            else:
                esc = escape_latex(body)
                if doc_lang == "ar":
                    out.append(rf"\textenglish{{\codetag{{{esc}}}}}")
                elif doc_lang in {"te", "hi", "bn"}:
                    out.append(rf"{{\latinfont\codetag{{{esc}}}}}")
                else:
                    if ARABIC_RE.search(body):
                        # Text fonts have no Arabic; keep a wholly Arabic quotation as one
                        # right-to-left run so that figures do not break its reading order.
                        if re.search(r"[A-Za-z]", body):
                            esc = wrap_scripts_in_plain(body, doc_lang)
                        else:
                            rtl = re.sub(r"\d+", lambda d: rf"\beginL {d.group(0)}\endL{{}}", esc)
                            esc = rf"\RLArabic{{{rtl}}}"
                    out.append(rf"\codetag{{{esc}}}")
        elif kind == "bold":
            inner = md_inline_to_latex(m.group("bbody"), doc_lang, valid_ids)
            out.append(rf"\textbf{{{inner}}}")
        elif kind == "italic":
            inner = md_inline_to_latex(m.group("ibody"), doc_lang, valid_ids)
            out.append(rf"\emph{{{inner}}}")
        elif kind == "cite":
            out.append(format_citation_group(m.group("cinner"), doc_lang, valid_ids))
        elif kind == "widecite":
            out.append(format_citation_group(m.group("wideinner"), doc_lang, valid_ids, fullwidth=True))
        pos = m.end()

    if pos < len(text):
        out.append(wrap_scripts_in_plain(normalize_html_nbsp(text[pos:]), doc_lang))
    return "".join(out)


# ---------------------------------------------------------------------------
# Block-level Markdown parser
# ---------------------------------------------------------------------------


@dataclass
class ParsedManuscript:
    title: str
    body_blocks: list[tuple[str, Any]]
    uses_cjk: bool
    uses_arabic: bool
    uses_kana: bool = False
    uses_myanmar: bool = False


def parse_table_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def is_table_sep(line: str) -> bool:
    cells = parse_table_row(line)
    if not cells:
        return False
    return all(re.fullmatch(r":?-{2,}:?", c) for c in cells)


def parse_manuscript_md(md_text: str) -> ParsedManuscript:
    lines = md_text.splitlines()
    title = ""
    body_blocks: list[tuple[str, Any]] = []

    i = 0
    n = len(lines)

    # 1. Extract H1 title
    while i < n and not lines[i].strip():
        i += 1
    if i < n and lines[i].startswith("# "):
        title = lines[i][2:].strip()
        i += 1

    # 2. Skip repository-internal preamble metadata bullets, status strips, and draft notices
    # (replaced in the paper by a clean academic Declaration of Use of AI).
    in_preamble = True
    while i < n and in_preamble:
        line = lines[i]
        s = line.strip()
        if not s or s == "---":
            i += 1
            continue
        if s.startswith("## "):
            in_preamble = False
            break
        if re.match(r"^-\s+\*\*", s):
            i += 1
            continue
        if "·" in s and ("ai-independently-verified" in s or "author-claimed" in s):
            i += 1
            continue
        if s.startswith(">"):
            q_lines: list[str] = []
            while i < n and lines[i].strip().startswith(">"):
                q_lines.append(re.sub(r"^>\s?", "", lines[i].strip()))
                i += 1
            joined = " ".join(x for x in q_lines if x and not x.startswith("[!"))
            # Skip metadata, AI notice, and translation notice blockquotes in preamble
            if re.search(
                r"(?:Verification Status|Confidence Tier|Finding Type|Narrative Being Corrected|"
                r"AI-Based Research|AI-based research|AI\s+ఆధారిత|recherche par IA|investigación.*IA|"
                r"KI-gestützt|Utafiti wa AI|Pananaliksik.*AI|Rechèch IA|人工智能|الذكاء الاصطناعي|ఏఐ ఆధారిత|एआई-आधारित|"
                r"Translation Note|Edition & Translation|Note sur la traduction|Nota de traducción|"
                r"Übersetzungshinweis|Maelezo ya Tafsiri|Tala sa Pagsasalin|Nòt Tradiksyon|翻译说明|"
                r"ملاحظة الترجمة|అనువాద గమనిక|अनुवाद टिप्पणी|ai-independently-verified)",
                joined,
                re.IGNORECASE,
            ):
                continue
            body_blocks.append(("blockquote", [joined]))
            continue
        preamble_meta_re = re.compile(
            r"^\*\*(?:"
            r"Slug|Finding Type|Verification Status|Confidence Tier|Edition Language|"
            r"Verifikationsstatus|Konfidenzstufe|Befundtyp|"
            r"AI-Based Research(?: Notice)?|Translation Note|Edition & Translation|"
            r"AI 기반 연구 고지|AIによる研究である旨(?:の告知)?|人工智能研究声明|এআই-ভিত্তিক গবেষণার ঘোষণা"
            r")(?:[:：\s]|\*\*)|^AI-based research;",
            re.IGNORECASE,
        )
        preamble_next_block_re = re.compile(
            r"^(?:#|>|---|\||-\s+\*\*|\*\*[^*\n]+?(?:[:：]|\*\*\s*[—–`]))"
        )
        if preamble_meta_re.search(s):
            i += 1
            while (
                i < n
                and lines[i].strip()
                and not preamble_next_block_re.search(lines[i].strip())
                and not preamble_meta_re.search(lines[i].strip())
            ):
                i += 1
            continue
        # Preserve any genuine editorial/orthographic note before first H2
        para_lines = [s]
        i += 1
        while i < n and lines[i].strip() and not lines[i].strip().startswith(("#", ">", "---", "|")) and not preamble_meta_re.search(lines[i].strip()):
            para_lines.append(lines[i].strip())
            i += 1
        body_blocks.append(("paragraph", " ".join(para_lines)))

    # 3. Parse body blocks (skipping stub References and internal AI Provenance sections)
    skip_section = False
    while i < n:
        line = lines[i]
        s = line.strip()
        if not s or s == "---":
            i += 1
            continue

        if s.startswith("## "):
            if REF_HEADING_RE.match(s) or INTERNAL_PROV_HEADING_RE.match(s):
                skip_section = True
                i += 1
                continue
            skip_section = False
            body_blocks.append(("h2", s[3:].strip()))
            i += 1
            continue

        if skip_section:
            i += 1
            continue

        if s.startswith("### "):
            body_blocks.append(("h3", s[4:].strip()))
            i += 1
            continue

        if s.startswith("#### "):
            body_blocks.append(("h4", s[5:].strip()))
            i += 1
            continue

        if s.startswith(">"):
            paras: list[str] = []
            curr: list[str] = []
            while i < n and lines[i].strip().startswith(">"):
                qtext = re.sub(r"^>\s?", "", lines[i].strip())
                if not qtext:
                    if curr:
                        paras.append(" ".join(curr))
                        curr = []
                elif not qtext.startswith("[!"):
                    curr.append(qtext)
                i += 1
            if curr:
                paras.append(" ".join(curr))
            if paras:
                body_blocks.append(("blockquote", paras))
            continue

        if "|" in s and i + 1 < n and is_table_sep(lines[i + 1]):
            headers = parse_table_row(s)
            sep_cells = parse_table_row(lines[i + 1])
            aligns = []
            for c in sep_cells:
                if c.startswith(":") and c.endswith(":"):
                    aligns.append("c")
                elif c.endswith(":"):
                    aligns.append("r")
                else:
                    aligns.append("l")
            i += 2
            rows: list[list[str]] = []
            while i < n and "|" in lines[i].strip() and lines[i].strip():
                row = parse_table_row(lines[i])
                if len(row) < len(headers):
                    row.extend([""] * (len(headers) - len(row)))
                rows.append(row[: len(headers)])
                i += 1
            body_blocks.append(("table", (headers, aligns, rows)))
            continue

        if re.match(r"^-\s+", s):
            items: list[tuple[str, list[str]]] = []
            while i < n:
                raw_l = lines[i]
                st = raw_l.strip()
                if not st:
                    if i + 1 < n and re.match(r"^\s*-\s+", lines[i + 1]):
                        i += 1
                        continue
                    break
                if re.match(r"^-\s+", raw_l):
                    items.append((raw_l[2:].strip(), []))
                    i += 1
                elif re.match(r"^\s{2,}-\s+", raw_l) and items:
                    sub = re.sub(r"^\s+-\s+", "", raw_l).strip()
                    items[-1][1].append(sub)
                    i += 1
                elif raw_l.startswith("  ") and items:
                    if items[-1][1]:
                        items[-1][1][-1] += " " + st
                    else:
                        items[-1] = (items[-1][0] + " " + st, items[-1][1])
                    i += 1
                else:
                    break
            body_blocks.append(("itemize", items))
            continue

        if re.match(r"^\d+\.\s+", s):
            items_ol: list[tuple[str, list[str]]] = []
            while i < n:
                raw_l = lines[i]
                st = raw_l.strip()
                if not st:
                    if i + 1 < n and (
                        re.match(r"^\d+\.\s+", lines[i + 1].strip())
                        or re.match(r"^\s{2,}-\s+", lines[i + 1])
                    ):
                        i += 1
                        continue
                    break
                m_ol = re.match(r"^\d+\.\s+(.*)$", raw_l)
                if m_ol:
                    items_ol.append((m_ol.group(1).strip(), []))
                    i += 1
                elif re.match(r"^\s{2,}-\s+", raw_l) and items_ol:
                    sub = re.sub(r"^\s+-\s+", "", raw_l).strip()
                    items_ol[-1][1].append(sub)
                    i += 1
                elif raw_l.startswith("   ") and items_ol:
                    if items_ol[-1][1]:
                        items_ol[-1][1][-1] += " " + st
                    else:
                        items_ol[-1] = (items_ol[-1][0] + " " + st, items_ol[-1][1])
                    i += 1
                else:
                    break
            body_blocks.append(("enumerate", items_ol))
            continue

        p_lines = [s]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if (
                not nxt
                or nxt == "---"
                or nxt.startswith(("#", ">"))
                or re.match(r"^-\s+", lines[i])
                or re.match(r"^\d+\.\s+", lines[i])
                or ("|" in nxt and i + 1 < n and is_table_sep(lines[i + 1]))
            ):
                break
            p_lines.append(nxt)
            i += 1
        body_blocks.append(("paragraph", " ".join(p_lines)))

    return ParsedManuscript(
        title=title,
        body_blocks=body_blocks,
        uses_cjk=bool(CJK_RE.search(md_text)),
        uses_kana=bool(KANA_RE.search(md_text)),
        uses_myanmar=bool(MYANMAR_RE.search(md_text)),
        uses_arabic=bool(ARABIC_RE.search(md_text)),
    )


def render_table_latex(
    headers: list[str],
    aligns: list[str],
    rows: list[list[str]],
    doc_lang: str,
    valid_ids: set[str],
) -> str:
    """Render a classic three-line booktabs + longtable academic table."""
    ncols = len(headers)
    weights: list[float] = []
    for c in range(ncols):
        lengths = [len(headers[c])] + [len(r[c]) for r in rows]
        max_len = max(lengths) if lengths else 10
        avg_len = sum(lengths) / max(len(lengths), 1)
        weights.append(max(8.0, 0.55 * avg_len + 0.45 * min(max_len, 90)))

    total_w = sum(weights)
    # Wide tables need room for unbreakable headings and for the two half
    # gaps between adjacent columns. Scope the smaller gaps to this table.
    wide = ncols >= 5
    usable = 0.90 if wide else 0.94 - 0.015 * max(ncols - 2, 0)
    for c in range(ncols):
        weights[c] = max(0.11, min(0.68, usable * (weights[c] / total_w)))
    scale = usable / sum(weights)

    col_specs: list[str] = []
    col_chars: list[int] = []  # rough characters per line in each column
    for c in range(ncols):
        frac = weights[c] * scale
        if wide:
            # Blend content weights with equal widths. Long citations in one
            # column would otherwise squeeze short numeric columns too far.
            frac = (frac + usable / ncols) / 2
        col_chars.append(max(1, int(95 * frac)))
        al = aligns[c] if c < len(aligns) else "l"
        if al == "r":
            col_specs.append(rf">{{\raggedleft\arraybackslash}}p{{{frac:.3f}\textwidth}}")
        elif al == "c":
            col_specs.append(rf">{{\centering\arraybackslash}}p{{{frac:.3f}\textwidth}}")
        else:
            col_specs.append(rf">{{\raggedright\arraybackslash}}p{{{frac:.3f}\textwidth}}")

    spec = "@{}" + "".join(col_specs) + "@{}"
    hdr_row = " & ".join(rf"\textbf{{{md_inline_to_latex(h, doc_lang, valid_ids)}}}" for h in headers) + r" \\"

    # Keep a short table on one page: a break just after its head strands the head
    # and prints it again on the next page.
    reserve = 8
    if len(rows) <= 14:
        text_lines = sum(
            max(1, *(-(-len(cell) // col_chars[c]) for c, cell in enumerate(row[:ncols])))
            for row in rows
        )
        reserve = max(reserve, min(24, text_lines + len(rows) // 8 + 4))

    lines = [
        # Break before a table rather than inside it: a break pending when longtable
        # starts can print its head above the preceding section heading.
        rf"\needspace{{{reserve}\baselineskip}}",
        r"\begin{small}",
        *([rf"\setlength{{\tabcolsep}}{{{0.045 / (ncols - 1):.5f}\textwidth}}"] if wide else []),
        rf"\begin{{longtable}}{{{spec}}}",
        r"\toprule",
        hdr_row,
        r"\midrule",
        r"\endfirsthead",
        r"\toprule",
        hdr_row,
        r"\midrule",
        r"\endhead",
        r"\midrule",
        rf"\multicolumn{{{ncols}}}{{r}}{{\footnotesize\emph{{$\cdots$}}}} \\",
        r"\endfoot",
        r"\bottomrule",
        r"\endlastfoot",
    ]
    for r_idx, row in enumerate(rows):
        cells = [md_inline_to_latex(cell, doc_lang, valid_ids) for cell in row]
        lines.append(" & ".join(cells) + r" \\")
        if r_idx < len(rows) - 1:
            lines.append(r"\addlinespace[3pt]")
    lines.append(r"\end{longtable}")
    lines.append(r"\end{small}")
    return "\n".join(lines)


def render_bibliography_latex(sources: list[dict[str, Any]], doc_lang: str) -> str:
    """Render the complete hyperlinked scholarly bibliography from sources.yaml."""
    cfg = get_lang_cfg(doc_lang)

    def label(key: str) -> str:
        text = escape_latex(cfg[key])
        return rf"\textarabic{{{text}}}" if doc_lang == "ar" else text

    primary = [s for s in sources if str(s.get("id", "")).startswith("P")]
    secondary = [s for s in sources if str(s.get("id", "")).startswith("S")]
    baseline = [s for s in sources if str(s.get("id", "")).startswith("M")]

    def _entry(src: dict[str, Any]) -> str:
        sid = str(src["id"])
        author = str(src.get("author_or_issuer") or "").strip()
        date = str(src.get("date") or "").strip()
        title = str(src.get("title") or "").strip()
        repo = str(src.get("repository") or "").strip()
        locator = str(src.get("call_number_or_locator") or "").strip()
        url = str(src.get("canonical_url") or "").strip()
        pid = str(src.get("persistent_id") or "").strip()
        snap = str(src.get("snapshot_url") or "").strip()
        accessed = str(src.get("accessed_date") or "").strip()

        def _lat(s: str) -> str:
            if doc_lang in {"te", "hi", "bn"}:
                return rf"{{\latinfont {s}}}"
            return s

        chunks: list[str] = []
        if author:
            a_tex = wrap_scripts_in_plain(author, "en")
            d_tex = wrap_scripts_in_plain(date, "en")
            chunks.append(_lat(f"{a_tex} ({d_tex})." if date else f"{a_tex}."))
        elif date:
            chunks.append(_lat(f"({wrap_scripts_in_plain(date, 'en')})."))
        if title:
            chunks.append(_lat(rf"\emph{{{wrap_scripts_in_plain(title.rstrip('.'), 'en')}}}."))
        if repo:
            chunks.append(_lat(f"{wrap_scripts_in_plain(repo.rstrip('.'), 'en')}."))
        if locator:
            chunks.append(f"{label('refs_locator')}: {_lat(wrap_scripts_in_plain(locator.rstrip('.'), 'en'))}.")
        if pid:
            pid_esc = escape_url(pid)
            chunks.append(rf"{label('refs_pid')}: {_lat(rf'\nolinkurl{{{pid_esc}}}')}.")
        if url:
            u_esc = escape_url(url)
            acc = f" ({label('refs_accessed')} {_lat(escape_latex(accessed))})" if accessed else ""
            chunks.append(rf"{_lat(rf'\url{{{u_esc}}}')}{acc}.")
        if snap:
            chunks.append(rf"{label('refs_snapshot')}: {_lat(rf'\url{{{escape_url(snap)}}}')}.")

        body = " ".join(chunks)
        if doc_lang in {"te", "hi", "bn"}:
            return rf"\item[\hypertarget{{src:{sid}}}{{{{\latinfont\textbf{{[{sid}]}}}}}}] {body}"
        return rf"\item[\hypertarget{{src:{sid}}}{{\textbf{{[{sid}]}}}}] {body}"

    out: list[str] = [
        r"\clearpage" if len(sources) > 12 else r"\vspace{0.8em}",
        r"\needspace{6\baselineskip}",
        rf"\phantomsection\addcontentsline{{toc}}{{section}}{{{escape_latex(cfg['refs_heading'])}}}",
        rf"\section*{{{escape_latex(cfg['refs_heading'])}}}",
    ]

    for g_title, g_list in (
        (cfg["refs_primary"], primary),
        (cfg["refs_secondary"], secondary),
        (cfg["refs_baseline"], baseline),
    ):
        if not g_list:
            continue
        out.append(r"\needspace{4\baselineskip}")
        out.append(rf"\subsection*{{{escape_latex(g_title)}}}")
        # These records use the English registry. Give the entire paragraph
        # LTR direction so long URLs keep their reading order across lines.
        if doc_lang == "ar":
            out.append(r"\begin{english}")
        out.append(r"\begin{reflist}")
        for s in g_list:
            out.append(_entry(s))
        out.append(r"\end{reflist}")
        if doc_lang == "ar":
            out.append(r"\end{english}")

    return "\n".join(out)


def build_latex_document(
    md_text: str,
    meta: dict[str, Any],
    sources: list[dict[str, Any]],
    lang: str,
) -> str:
    cfg = get_lang_cfg(lang)
    parsed = parse_manuscript_md(md_text)
    valid_ids = {str(s["id"]) for s in sources}
    is_rtl = cfg["rtl"] == "true"

    src_blob = yaml.safe_dump(sources, allow_unicode=True)
    subtitle = str(meta.get("subtitle") or "") if lang == "en" else ""
    need_hangul = lang == "ko" or any(HANGUL_RE.search(s) for s in (md_text, src_blob, subtitle))
    need_cjk = need_hangul or lang in {"zh", "ja"} or parsed.uses_cjk or bool(CJK_RE.search(src_blob))
    need_arabic = lang == "ar" or parsed.uses_arabic or bool(ARABIC_RE.search(src_blob))

    slug = str(meta.get("slug") or "")
    status = str(meta.get("verification_status") or "unclassified")
    verified = status == "ai-independently-verified"
    pub_date = str(meta.get("published_date") or meta.get("last_verified") or "")

    plain_title = re.sub(r"[*_`]", "", parsed.title).strip()
    short_title = plain_title
    if len(short_title) > 70:
        short_title = short_title[:67].rsplit(" ", 1)[0] + "…"

    preamble: list[str] = [
        r"% Auto-generated by scripts/build_manuscripts.py",
        r"% Compile with: xelatex (2 passes)",
        r"\documentclass[10.5pt,a4paper]{article}",
        r"\usepackage[top=25mm,bottom=25mm,left=25mm,right=25mm,headheight=14pt]{geometry}",
        r"\usepackage{fontspec}",
        r"\usepackage{xcolor}",
        r"\usepackage{booktabs}",
        r"\usepackage{longtable}",
        r"\usepackage{array}",
        r"\usepackage{enumitem}",
        r"\usepackage{setspace}",
        r"\usepackage{parskip}",
        r"\usepackage{fancyhdr}",
        r"\usepackage{titlesec}",
        r"\usepackage{needspace}",
        r"\usepackage{tcolorbox}",
        r"\tcbuselibrary{breakable}",
        r"\usepackage{xurl}",
        r"\usepackage[hidelinks,unicode,breaklinks]{hyperref}",
    ]

    libertinus_spec = (
        "{LibertinusSerif}[\n"
        "  Extension = .otf,\n"
        "  UprightFont = *-Regular,\n"
        "  BoldFont = *-Bold,\n"
        "  ItalicFont = *-Italic,\n"
        "  BoldItalicFont = *-BoldItalic\n"
        "]"
    )
    amiri_spec = (
        "[Script=Arabic, Scale=1.12, Extension=.ttf,\n"
        "  UprightFont = *-Regular,\n"
        "  BoldFont = *-Bold,\n"
        "  ItalicFont = *-Italic,\n"
        "  BoldItalicFont = *-BoldItalic\n"
        "]{Amiri}"
    )

    if lang == "ar":
        preamble.append(r"\usepackage{polyglossia}")
        preamble.append(r"\setmainlanguage{arabic}")
        preamble.append(r"\setotherlanguage{english}")
        preamble.append(r"\newcommand{\RLArabic}[1]{\textarabic{#1}}")
        preamble.append(rf"\newfontfamily\arabicfont{amiri_spec}")
        preamble.append(rf"\newfontfamily\arabicfontsf{amiri_spec}")
        preamble.append(rf"\newfontfamily\arabicfonttt{amiri_spec}")
        preamble.append(rf"\newfontfamily\englishfont{libertinus_spec}")
        preamble.append(rf"\setmainfont{amiri_spec}")
        if need_cjk:
            preamble.append(r"\usepackage{xeCJK}")
            preamble.append(r"\setCJKmainfont{Songti SC}")
    elif lang == "ja":
        preamble.append(r"\usepackage{xeCJK}")
        preamble.append(rf"\setmainfont{libertinus_spec}")
        preamble.append(r"\setCJKmainfont[AutoFakeSlant=0.18,BoldFont={Hiragino Mincho ProN W6}]{Hiragino Mincho ProN W3}")
        preamble.append(r'\XeTeXlinebreaklocale "ja"')
        preamble.append(r"\XeTeXlinebreakskip = 0pt plus 1pt")
    elif lang == "my":
        preamble.append(rf"\setmainfont{libertinus_spec}")
    elif lang == "zh":
        preamble.append(r"\usepackage{xeCJK}")
        preamble.append(rf"\setmainfont{libertinus_spec}")
        preamble.append(r"\setCJKmainfont[AutoFakeBold=2.2,AutoFakeSlant=0.18]{Songti SC}")
        preamble.append(r'\XeTeXlinebreaklocale "zh"')
        preamble.append(r"\XeTeXlinebreakskip = 0pt plus 1pt")
        if need_arabic:
            preamble.append(rf"\newfontfamily\arabicfont{amiri_spec}")
            preamble.append(r"\TeXXeTstate=1")
            preamble.append(r"\newcommand{\RLArabic}[1]{{\arabicfont\beginR #1\endR}}")
    elif lang == "te":
        preamble.append(r"\setmainfont[Script=Telugu,Scale=1.02]{Kohinoor Telugu}")
        preamble.append(rf"\newfontfamily\latinfont{libertinus_spec}")
        if need_cjk:
            preamble.append(r"\usepackage{xeCJK}")
            preamble.append(r"\setCJKmainfont{Songti SC}")
        if need_arabic:
            preamble.append(rf"\newfontfamily\arabicfont{amiri_spec}")
            preamble.append(r"\TeXXeTstate=1")
            preamble.append(r"\newcommand{\RLArabic}[1]{{\arabicfont\beginR #1\endR}}")
    elif lang == "bn":
        preamble.append(r"\setmainfont[Script=Bengali,Scale=1.02]{Kohinoor Bangla}")
        preamble.append(rf"\newfontfamily\latinfont{libertinus_spec}")
    elif lang == "hi":
        preamble.append(r"\setmainfont[Script=Devanagari,Scale=1.02]{Kohinoor Devanagari}")
        preamble.append(rf"\newfontfamily\latinfont{libertinus_spec}")
        if need_cjk:
            preamble.append(r"\usepackage{xeCJK}")
            preamble.append(r"\setCJKmainfont{Songti SC}")
        if need_arabic:
            preamble.append(rf"\newfontfamily\arabicfont{amiri_spec}")
            preamble.append(r"\TeXXeTstate=1")
            preamble.append(r"\newcommand{\RLArabic}[1]{{\arabicfont\beginR #1\endR}}")
    else:
        preamble.append(rf"\setmainfont{libertinus_spec}")
        if need_cjk:
            preamble.append(r"\usepackage{xeCJK}")
            if parsed.uses_kana or KANA_RE.search(src_blob):
                # Songti SC lacks some kana punctuation (for example U+30FB).
                preamble.append(r"\setCJKmainfont[BoldFont={Hiragino Mincho ProN W6}]{Hiragino Mincho ProN W3}")
            else:
                preamble.append(r"\setCJKmainfont[AutoFakeBold=2.0]{Songti SC}")
            preamble.append(r'\xeCJKsetcharclass{"2013}{"2014}{0}')
            preamble.append(r'\xeCJKsetcharclass{"2018}{"201F}{0}')
        if need_arabic:
            preamble.append(rf"\newfontfamily\arabicfont{amiri_spec}")
            preamble.append(r"\TeXXeTstate=1")
            preamble.append(r"\newcommand{\RLArabic}[1]{{\arabicfont\beginR #1\endR}}")

    if need_cjk:
        # Rare Han characters in source quotations (e.g. U+6E30) can be missing
        # from the main CJK font; STSong is used only for those glyphs.
        preamble.extend([
            r"\xeCJKsetup{AutoFallBack=true}",
            r"\setCJKfallbackfamilyfont{\CJKrmdefault}{STSong}",
        ])

    if need_cjk and re.search(r"[\u2474-\u2487\u2500]", md_text + src_blob + subtitle):
        # Japanese series numbers and horizontal rules can be literal title text.
        preamble.append(r'\xeCJKDeclareCharClass{CJK}{"2474 -> "2487, "2500}')
    if need_hangul:
        # Keep Korean word spaces and reserve the existing CJK font for Han and kana.
        preamble.extend([
            r"\xeCJKsetup{CJKspace=true,CJKecglue={\hskip 0pt}}",
            r'\xeCJKDeclareSubCJKBlock{Hangul}{"1100 -> "11FF, "3130 -> "318F, "A960 -> "A97F, "AC00 -> "D7FF}',
            r"\setCJKmainfont[Hangul,AutoFakeBold=2.0,AutoFakeSlant=0.18]{AppleMyungjo}",
        ])

    if lang == "my" or parsed.uses_myanmar or MYANMAR_RE.search(src_blob):
        # Noto Serif Myanmar has no Latin digits or punctuation, and Libertinus
        # has no Myanmar glyphs, so switch fonts by character class.
        preamble.extend([
            r"\newfontfamily\myanmarfont[Script=Myanmar,Renderer=HarfBuzz]{Noto Serif Myanmar}",
            r'\XeTeXlinebreaklocale "my"',
            r"\XeTeXlinebreakskip = 0pt plus 1pt",
            r"\XeTeXinterchartokenstate=1",
            r"\newXeTeXintercharclass\myanmarclass",
            r"\newcount\myanmarchar",
            r'\myanmarchar="1000',
            r'\loop\XeTeXcharclass\myanmarchar=\myanmarclass \ifnum\myanmarchar<"109F \advance\myanmarchar by 1 \repeat',
            r"\XeTeXinterchartoks 0 \myanmarclass={\bgroup\myanmarfont}",
            r"\XeTeXinterchartoks 4095 \myanmarclass={\bgroup\myanmarfont}",
            r"\XeTeXinterchartoks \myanmarclass 0={\egroup}",
            r"\XeTeXinterchartoks \myanmarclass 4095={\egroup}",
        ])

    if BENGALI_RE.search(md_text + src_blob + subtitle):
        # Bengali passages can appear in any edition, including inside spans
        # set in the Latin font, so switch fonts by character class.
        preamble.extend([
            r"\newfontfamily\bengalifont[Script=Bengali,Scale=1.02]{Kohinoor Bangla}",
            r"\XeTeXinterchartokenstate=1",
            r"\newXeTeXintercharclass\bengaliclass",
            r"\newcount\bengalichar",
            r'\bengalichar="0980',
            r'\loop\XeTeXcharclass\bengalichar=\bengaliclass \ifnum\bengalichar<"09FF \advance\bengalichar by 1 \repeat',
            r'\XeTeXcharclass"0964=\bengaliclass \XeTeXcharclass"0965=\bengaliclass',
            r'\XeTeXcharclass"200C=\bengaliclass \XeTeXcharclass"200D=\bengaliclass',
            r"\XeTeXinterchartoks 0 \bengaliclass={\bgroup\bengalifont}",
            r"\XeTeXinterchartoks 4095 \bengaliclass={\bgroup\bengalifont}",
            r"\XeTeXinterchartoks \bengaliclass 0={\egroup}",
            r"\XeTeXinterchartoks \bengaliclass 4095={\egroup}",
        ])

    # Classic scholarly journal palette & spacing
    preamble.extend([
        r"\definecolor{ink}{HTML}{1A1F24}",
        r"\definecolor{accent}{HTML}{1B365D}",
        r"\definecolor{muted}{HTML}{55606E}",
        r"\definecolor{rulegray}{HTML}{D0D7DE}",
        r"\definecolor{quotebg}{HTML}{F7F8FA}",
        r"\definecolor{citecolor}{HTML}{1D4B7A}",
        r"\color{ink}",
        r"\setstretch{1.22}" if lang not in {"ar", "te", "hi", "bn", "zh", "ja", "my", "ko"} else r"\setstretch{1.32}",
        r"\setlength{\parskip}{0.48em}",
        r"\setlength{\parindent}{0pt}",
        r"\emergencystretch=3em",
        rf"\hypersetup{{colorlinks=true,linkcolor=citecolor,urlcolor=citecolor,citecolor=citecolor,pdftitle={{{escape_latex(plain_title)}}},pdfauthor={{Hidden History}}}}",
        r"\newcommand{\citemark}[1]{\textcolor{citecolor}{#1}}",
        r"\newcommand{\codetag}[1]{\texttt{\small #1}}",
        # Section typography
        r"\titleformat{\section}{\large\bfseries\color{accent}}{}{0pt}{}[\vspace{2pt}\textcolor{rulegray}{\titlerule}]",
        r"\titlespacing*{\section}{0pt}{1.35em}{0.55em}",
        r"\titleformat{\subsection}{\normalsize\bfseries\color{ink}}{}{0pt}{}",
        r"\titlespacing*{\subsection}{0pt}{1.0em}{0.35em}",
        r"\titleformat{\subsubsection}{\normalsize\itshape\bfseries\color{muted}}{}{0pt}{}",
        r"\titlespacing*{\subsubsection}{0pt}{0.7em}{0.25em}",
        # Indented scholarly block quotation
        r"\newtcolorbox{primaryquote}{"
        r"breakable,colback=quotebg,colframe=accent!45!white,"
        r"boxrule=0pt,leftrule=1.8pt,arc=0pt,outer arc=0pt,"
        r"left=10pt,right=8pt,top=6pt,bottom=6pt,before skip=6pt,after skip=6pt}"
        if not is_rtl else
        r"\newtcolorbox{primaryquote}{"
        r"breakable,colback=quotebg,colframe=accent!45!white,"
        r"boxrule=0pt,rightrule=1.8pt,arc=0pt,outer arc=0pt,"
        r"left=8pt,right=10pt,top=6pt,bottom=6pt,before skip=6pt,after skip=6pt}",
        # Bibliography hanging list
        r"\newlist{reflist}{description}{1}",
        r"\setlist[reflist]{font=\normalfont\small,leftmargin=3.1em,labelindent=0pt,labelwidth=2.7em,labelsep=0.4em,itemsep=4pt,parsep=1pt,topsep=4pt}",
        r"\setlist[itemize]{leftmargin=1.5em,itemsep=3pt,parsep=1pt,topsep=3pt}",
        r"\setlist[enumerate]{leftmargin=1.7em,itemsep=4pt,parsep=1pt,topsep=3pt}",
        # Clean journal running header & centered page number footer
        r"\pagestyle{fancy}",
        r"\fancyhf{}",
        r"\renewcommand{\headrulewidth}{0.4pt}",
        r"\renewcommand{\footrulewidth}{0pt}",
    ])

    hdr_title = wrap_scripts_in_plain(short_title, lang)
    page_number = r"\thepage"
    if lang == "ar":
        # Page breaks inside an English reference list inherit its font.
        hdr_title = rf"\textarabic{{{hdr_title}}}"
        page_number = r"\textarabic{\thepage}"
    series = "Hidden History" if verified else "Hidden History · " + escape_latex(status)
    series_hdr = rf"\textenglish{{{series}}}" if is_rtl else (rf"{{\latinfont {series}}}" if lang in {"te", "hi", "bn"} else series)

    preamble.extend([
        rf"\fancyhead[L]{{\footnotesize\itshape\color{{muted}}{hdr_title}}}",
        rf"\fancyhead[R]{{\footnotesize\color{{muted}}{series_hdr}}}",
        rf"\fancyfoot[C]{{\footnotesize\color{{muted}}{page_number}}}",
        r"\fancypagestyle{firstpage}{\fancyhf{}\renewcommand{\headrulewidth}{0pt}\fancyfoot[C]{\footnotesize\color{muted}\thepage}}",
        r"\begin{document}",
        r"\thispagestyle{firstpage}",
    ])

    # Pure academic title block (Title, optional Subtitle, Series & Date, dignified Declaration of Use of AI)
    title_tex = md_inline_to_latex(parsed.title, lang, valid_ids)
    date_tex = (
        rf"\textenglish{{{escape_latex(pub_date)}}}"
        if is_rtl
        else (rf"{{\latinfont {escape_latex(pub_date)}}}" if lang in {"te", "hi", "bn"} else escape_latex(pub_date))
    )

    doc: list[str] = [
        r"\begin{center}",
        rf"{{\LARGE\bfseries\color{{ink}} {title_tex}\par}}",
    ]
    if subtitle:
        doc.append(r"\vspace{0.35em}")
        doc.append(rf"{{\normalsize\itshape\color{{muted}} {wrap_scripts_in_plain(subtitle, lang)}\par}}")
    heading = series_hdr + (r"\enspace·\enspace " + date_tex if verified and pub_date else "")
    doc.extend([
        r"\vspace{0.65em}",
        rf"{{\small\color{{muted}} {heading}\par}}",
        r"\end{center}",
        r"\vspace{0.25em}",
    ])

    # Quiet, understated academic Declaration of Use of AI (between thin hairline rules)
    decl_title_tex = wrap_scripts_in_plain(cfg["decl_title"], lang)
    decl_body = cfg["decl_body"]
    translation = cfg["decl_trans"]
    provenance = meta.get("ai_provenance") if isinstance(meta.get("ai_provenance"), dict) else {}
    if not verified:
        # Proofs made before review must never inherit the release declaration.
        decl_body = (
            "AI agents researched and wrote this study. No human researcher has verified it. "
            "Do not rely on this copy as an independently verified edition."
        )
        translation = "This is an AI translation of the English manuscript." if lang != "en" else ""
    else:
        scope = revision_scope(provenance)
        if scope == "same":
            decl_body += " " + MINOR_REVISION_NOTES.get(lang, MINOR_REVISION_NOTES["en"])
        elif scope == "mixed":
            # Lists of models do not identify which company reviewed each edit.
            decl_body += " " + MIXED_REVISION_NOTES.get(lang, MIXED_REVISION_NOTES["en"])
    decl_body_tex = wrap_scripts_in_plain(decl_body, lang)
    decl_trans_tex = wrap_scripts_in_plain(translation, lang) if translation else ""

    doc.extend([
        r"\noindent\textcolor{rulegray}{\rule{\textwidth}{0.5pt}}\par",
        r"\vspace{0.2em}",
        r"\begingroup\footnotesize\color{muted}",
        rf"\noindent\textbf{{\color{{ink}}{decl_title_tex}}} {decl_body_tex}",
    ])
    if decl_trans_tex:
        doc.append(rf"\par\vspace{{0.25em}}\noindent\emph{{{decl_trans_tex}}}")
    doc.extend([
        r"\par\endgroup",
        r"\vspace{0.15em}",
        r"\noindent\textcolor{rulegray}{\rule{\textwidth}{0.5pt}}\par",
        r"\vspace{0.55em}",
    ])

    # Body blocks
    for btype, payload in parsed.body_blocks:
        if btype == "h2":
            h_clean = strip_internal_claim_tags(payload)
            h_tex = md_inline_to_latex(h_clean, lang, valid_ids)
            h_plain = escape_latex(re.sub(r"[*_`]", "", h_clean))
            doc.append(r"\needspace{8\baselineskip}")
            doc.append(rf"\phantomsection\addcontentsline{{toc}}{{section}}{{{h_plain}}}")
            doc.append(rf"\section*{{{h_tex}}}")
        elif btype == "h3":
            h_tex = md_inline_to_latex(payload, lang, valid_ids)
            doc.append(r"\needspace{4\baselineskip}")
            doc.append(rf"\subsection*{{{h_tex}}}")
        elif btype == "h4":
            h_tex = md_inline_to_latex(payload, lang, valid_ids)
            doc.append(r"\needspace{2.5\baselineskip}")
            doc.append(rf"\subsubsection*{{{h_tex}}}")
        elif btype == "paragraph":
            doc.append(md_inline_to_latex(payload, lang, valid_ids) + "\n")
        elif btype == "blockquote":
            doc.append(r"\begin{primaryquote}")
            doc.append(r"\small")
            for p_idx, ptext in enumerate(payload):
                if p_idx > 0:
                    doc.append(r"\par\vspace{4pt}")
                if is_rtl and not ARABIC_RE.search(ptext):
                    doc.append(r"\begin{english}")
                    doc.append(md_inline_to_latex(ptext, "en", valid_ids))
                    doc.append(r"\end{english}")
                else:
                    doc.append(md_inline_to_latex(ptext, lang, valid_ids))
            doc.append(r"\end{primaryquote}")
        elif btype == "table":
            headers, aligns, rows = payload
            doc.append(render_table_latex(headers, aligns, rows, lang, valid_ids))
        elif btype == "itemize":
            doc.append(r"\begin{itemize}")
            for text_item, subs in payload:
                doc.append(r"\item " + md_inline_to_latex(text_item, lang, valid_ids))
                if subs:
                    doc.append(r"\begin{itemize}")
                    for sub in subs:
                        doc.append(r"\item " + md_inline_to_latex(sub, lang, valid_ids))
                    doc.append(r"\end{itemize}")
            doc.append(r"\end{itemize}")
        elif btype == "enumerate":
            doc.append(r"\begin{enumerate}")
            for text_item, subs in payload:
                doc.append(r"\item " + md_inline_to_latex(text_item, lang, valid_ids))
                if subs:
                    doc.append(r"\begin{itemize}")
                    for sub in subs:
                        doc.append(r"\item " + md_inline_to_latex(sub, lang, valid_ids))
                    doc.append(r"\end{itemize}")
            doc.append(r"\end{enumerate}")

    # Complete scholarly References section directly inside the paper
    doc.append(render_bibliography_latex(sources, lang))
    doc.append(r"\end{document}")
    return "\n".join(preamble + doc) + "\n"


def compile_tex_to_pdf(
    tex_path: Path, pdf_path: Path, *, generated_tex: str | None = None,
) -> tuple[bool, list[str]]:
    """Compile twice in isolation. Only install a generated edition after both passes succeed."""
    warnings: list[str] = []
    with tempfile.TemporaryDirectory(prefix="hh_tex_") as tmpdir:
        tmp = Path(tmpdir)
        work_tex = tmp / tex_path.name
        if generated_tex is None:
            shutil.copy2(tex_path, work_tex)
        else:
            work_tex.write_text(generated_tex, encoding="utf-8")
        log_path = work_tex.with_suffix(".log")

        for pass_num in (1, 2):
            # A first-pass log cannot establish coverage for the final PDF.
            log_path.unlink(missing_ok=True)
            proc = subprocess.run(
                ["xelatex", "-no-shell-escape", "-interaction=nonstopmode", "-halt-on-error", f"./{work_tex.name}"],
                cwd=tmp,
                capture_output=True,
                text=True,
            )
            if proc.returncode != 0:
                log_tail = ""
                if log_path.exists():
                    lines = log_path.read_text(encoding="utf-8", errors="replace").splitlines()
                    err_lines = [l for l in lines if l.startswith("!") or "Error" in l or "Missing character" in l]
                    log_tail = "\n".join(err_lines[:20] or lines[-30:])
                else:
                    log_tail = proc.stdout[-1500:]
                return False, [f"xelatex pass {pass_num} failed for {tex_path}:\n{log_tail}"]

        try:
            log_text = log_path.read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            return False, [f"Cannot check glyphs for {tex_path}: final XeLaTeX log unavailable ({exc})"]

        missing_count = 0
        missing_chars = set()
        for line in log_text.splitlines():
            if line.lstrip().startswith("Missing character:"):
                missing_count += 1
                match = re.search(r"There is no (.)", line)
                if match:
                    missing_chars.add(match.group(1))
            elif "Overfull \\hbox" in line:
                m = re.search(r"\(([0-9.]+)pt too wide\)", line)
                if m and float(m.group(1)) > 15.0:
                    warnings.append(line)

        if missing_count:
            examples = [f"{ch!r} (U+{ord(ch):04X})" for ch in sorted(missing_chars)[:8]]
            if len(missing_chars) > 8:
                examples.append(f"{len(missing_chars) - 8} more")
            detail = f": {', '.join(examples)}" if examples else ""
            return False, [f"{tex_path}: {missing_count} missing glyph occurrence(s){detail}"]

        out_pdf = tmp / (tex_path.stem + ".pdf")
        if not out_pdf.exists():
            return False, [f"No PDF produced for {tex_path}"]
        if generated_tex is not None:
            shutil.copyfile(work_tex, tex_path)
        shutil.copy2(out_pdf, pdf_path)

    return True, warnings


def process_project(
    project_dir: Path,
    tex_only: bool = False,
    languages: set[str] | None = None,
    source_md: Path | None = None,
    source_lang: str | None = None,
    from_tex: bool = False,
) -> tuple[int, int]:
    """Process one project directory. Returns (built_count, error_count)."""
    meta_path = project_dir / "meta.yaml"
    sources_path = project_dir / "sources.yaml"
    ms_dir = project_dir / "manuscripts"
    if not meta_path.is_file() or not ms_dir.is_dir() or (not from_tex and not sources_path.is_file()):
        required = "meta.yaml and manuscripts/" if from_tex else "meta.yaml, sources.yaml and manuscripts/"
        print(f"ERROR: {project_dir} requires {required}", file=sys.stderr)
        return 0, 1
    if ms_dir.is_symlink() or meta_path.is_symlink():
        print(f"ERROR: {project_dir} has a linked manuscripts/ or meta.yaml", file=sys.stderr)
        return 0, 1

    try:
        meta = yaml.safe_load(meta_path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError, ValueError, OverflowError) as exc:
        print(f"ERROR: Cannot read {meta_path}: {exc}", file=sys.stderr)
        return 0, 1
    slug = meta.get("slug") if isinstance(meta, dict) else None
    if not from_tex and isinstance(meta, dict) and not slug:
        slug = project_dir.name
    if not isinstance(slug, str) or not re.fullmatch(r"-?[a-z0-9][a-z0-9-]*", slug):
        print(f"ERROR: {meta_path} has an invalid slug: {slug!r}", file=sys.stderr)
        return 0, 1

    targets: dict[str, Path] = {}
    if from_tex:
        prefix = f"{slug}-"
        for path in sorted(ms_dir.glob(f"{prefix}*.tex")):
            lang = path.stem.removeprefix(prefix)
            if not languages or lang in languages:
                targets[lang] = path
        if not targets and not languages:
            print(f"ERROR: No existing TeX editions matching {ms_dir / (prefix + '*.tex')}", file=sys.stderr)
            return 0, 1
    elif source_md is not None:
        lang = source_lang or source_md.stem
        if languages and languages != {lang}:
            print(f"ERROR: --lang must match the single --source-md language '{lang}'", file=sys.stderr)
            return 0, 1
        targets[lang] = source_md
    else:
        for md_path in sorted(ms_dir.glob("*.md")):
            lang = md_path.stem
            if languages and lang not in languages:
                continue
            targets[lang] = md_path

    # Validate the entire selection before writing any output.
    requested = languages or set(targets)
    for lang in sorted(requested):
        if not re.fullmatch(r"[a-z]{2,3}(?:-[A-Za-z0-9]+)?", lang):
            print(f"ERROR: Invalid language code: {lang!r}", file=sys.stderr)
            return 0, 1
        tex_path = ms_dir / f"{slug}-{lang}.tex"
        pdf_path = tex_path.with_suffix(".pdf")
        if lang not in targets or (from_tex and not tex_path.is_file()):
            missing = tex_path if from_tex else ms_dir / f"{lang}.md"
            print(f"ERROR: Missing requested edition: {missing}", file=sys.stderr)
            return 0, 1
        for output in (tex_path, pdf_path):
            if output.is_symlink() or (
                output.exists() and (not output.is_file() or output.stat().st_nlink > 1)
            ):
                print(f"ERROR: Unsafe manuscript path: {output}", file=sys.stderr)
                return 0, 1

    if not from_tex:
        try:
            registry = yaml.safe_load(sources_path.read_text(encoding="utf-8"))
        except (OSError, yaml.YAMLError, ValueError, OverflowError) as exc:
            print(f"ERROR: Cannot read {sources_path}: {exc}", file=sys.stderr)
            return 0, 1
        sources = registry.get("sources") if isinstance(registry, dict) else None
        if not isinstance(sources, list) or not all(isinstance(src, dict) for src in sources):
            print(f"ERROR: {sources_path} must contain a list of source records", file=sys.stderr)
            return 0, 1
    built = 0
    errors = 0
    for lang, path in targets.items():
        tex_path = ms_dir / f"{slug}-{lang}.tex"
        if not from_tex:
            try:
                tex_content = build_latex_document(path.read_text(encoding="utf-8"), meta, sources, lang)
            except ValueError as exc:
                print(f"ERROR: Cannot typeset {path}: {exc}", file=sys.stderr)
                return built, errors + 1
        if tex_only:
            tex_path.write_text(tex_content, encoding="utf-8")
            print(f"TEX: {tex_path}")
            built += 1
            continue

        pdf_path = tex_path.with_suffix(".pdf")
        try:
            if from_tex:
                ok, msgs = compile_tex_to_pdf(tex_path, pdf_path)
            else:
                ok, msgs = compile_tex_to_pdf(tex_path, pdf_path, generated_tex=tex_content)
        except OSError as exc:
            ok, msgs = False, [f"Cannot compile {tex_path}: {exc}"]
        if not ok:
            errors += 1
            for m in msgs:
                print(f"ERROR: {m}", file=sys.stderr)
        else:
            built += 1
            warn_note = f" ({len(msgs)} warning(s))" if msgs else ""
            outputs = str(pdf_path) if from_tex else f"{tex_path} & {pdf_path}"
            print(f"BUILT: {outputs}{warn_note}")
            for m in msgs[:8]:
                print(f"  WARN: {m}", file=sys.stderr)

    return built, errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build papers from Markdown or recompile existing TeX into PDFs.")
    parser.add_argument("project_dirs", type=Path, nargs="+", help="One or more project directories (e.g. projects/<slug>)")
    parser.add_argument("--tex-only", action="store_true", help="Generate .tex files without compiling PDFs")
    parser.add_argument(
        "--from-tex", action="store_true",
        help="Recompile existing <slug>-<lang>.tex editions to PDFs without changing TeX or reading Markdown. "
        "Incompatible with --source-md, --source-lang and --tex-only.",
    )
    parser.add_argument("--lang", action="append", default=None, help="Require these editions in each project (repeatable)")
    parser.add_argument("--source-md", type=Path, default=None, help="Compile external Markdown into manuscripts/<slug>-<lang>.{tex,pdf}")
    parser.add_argument("--source-lang", type=str, default=None, help="Language code for --source-md (defaults to filename stem)")
    parser.add_argument("--jobs", type=int, default=1, help="Parallel worker count for building multiple projects")
    args = parser.parse_args(argv)

    if args.from_tex and (args.source_md is not None or args.source_lang is not None or args.tex_only):
        parser.error("--from-tex cannot be combined with --source-md, --source-lang or --tex-only")
    if args.jobs < 1:
        parser.error("--jobs must be positive")

    # Keep the first spelling of each path and schedule each output only once.
    projects: dict[Path, Path] = {}
    for path in args.project_dirs:
        projects.setdefault(path.resolve(), path)

    if args.source_lang is not None and args.source_md is None:
        parser.error("--source-lang requires --source-md")
    if args.source_md is not None:
        if len(projects) != 1:
            parser.error("--source-md can only be used with a single project directory")
        if not args.source_md.is_file():
            parser.error(f"--source-md requires an existing file: {args.source_md}")
        if args.source_lang == "":
            parser.error("--source-lang requires a non-empty language code")

    lang_filter = set(args.lang) if args.lang else None
    total_built = 0
    total_errors = 0
    if args.jobs > 1 and len(projects) > 1:
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            futs = [
                pool.submit(
                    process_project,
                    pdir,
                    tex_only=args.tex_only,
                    languages=lang_filter,
                    from_tex=args.from_tex,
                )
                for pdir in projects.values()
            ]
            for fut in as_completed(futs):
                b, e = fut.result()
                total_built += b
                total_errors += e
    else:
        for pdir in projects.values():
            b, e = process_project(
                pdir,
                tex_only=args.tex_only,
                languages=lang_filter,
                source_md=args.source_md,
                source_lang=args.source_lang,
                from_tex=args.from_tex,
            )
            total_built += b
            total_errors += e

    print(f"Summary: {total_built} manuscript(s) built, {total_errors} error(s).")
    return 0 if total_errors == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())

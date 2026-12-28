"""What you get in each app: the lists behind the arrow on the cards and on the Stiege page.

STIEGE_GET: the lines of the app's screen "Abonnement" word for word (strings sub.free1-3, sub.f1, f3, f4, f5; 28.12.2026),
plus one line on the free AI evaluations. Change them together with the app. Left out until the app has it everywhere:
sub.f2 (explanation for every wrong answer). The Polish line on AI has no direct address, like the rest of this site.
"""
# heading, "with a subscription", note on the AI limit
GET = {
 "bg": ("Какво получавате", "С абонамент", "Месечните AI оценки са общо за писане и говорене."),
 "de": ("Das bekommen Sie", "Mit Abo", "Die monatlichen KI-Bewertungen gelten für Schreiben und Sprechen zusammen."),
 "en": ("What you get", "With a subscription", "The monthly AI evaluations are for writing and speaking together."),
 "es": ("Qué obtiene", "Con suscripción", "Las evaluaciones con IA de cada mes son en total, para la expresión escrita y la oral."),
 "fr": ("Ce que vous obtenez", "Avec l’abonnement", "Les évaluations par IA du mois valent pour l’écrit et l’oral ensemble."),
 "it": ("Che cosa ottiene", "Con l’abbonamento", "Le valutazioni con IA del mese valgono in totale per scrittura e parlato."),
 "pl": ("Co zawiera aplikacja", "Z subskrypcją", "Miesięczne oceny AI obejmują łącznie pisanie i mówienie."),
 "nl": ("Wat u krijgt", "Met een abonnement", "De maandelijkse AI-beoordelingen gelden voor schrijven en spreken samen."),
 "ro": ("Ce primiți", "Cu abonament", "Evaluările AI lunare sunt în total, pentru scriere și vorbire."),
 "el": ("Τι περιλαμβάνει", "Με συνδρομή", "Οι μηνιαίες αξιολογήσεις με ΤΝ είναι συνολικά για γραπτό και προφορικό λόγο."),
 "ru": ("Что Вы получаете", "С подпиской", "Ежемесячные оценки ИИ – общие для письма и устной речи."),
 "uk": ("Що Ви отримуєте", "З підпискою", "Щомісячні AI-оцінки спільні для письма й усного мовлення."),
 "tr": ("Neler sunuyor", "Abonelikle", "Aylık YZ değerlendirmeleri yazma ve konuşma için toplamdır."),
 "sr": ("Šta dobijate", "Uz pretplatu", "Mesečne AI ocene važe ukupno za pisanje i govor."),
}

# (heading of the free list, free lines, lines with a subscription)
STIEGE_GET = {
 "bg": ("Безплатна версия", [
    "Ниво A1: първият пробен изпит, първата задача от всяка част на четенето, слушането и писането и една задача по говорене",
    "По една примерна задача от всяка изпитна част на нива A2–C1",
    "Една AI оценка за писане и една за говорене",
    "Дневен план, напредък и всички настройки"], [
    "Всички задачи от A1 до C1, във всички изпитни части",
    "Структура и изрази за писане",
    "Пълни пробни изпити",
    "AI оценка на писането и говоренето (30 на месец), с бележки точно за Вашия текст и Вашия отговор"]),
 "de": ("Kostenlose Version", [
    "Niveau A1: die erste Probeprüfung, die erste Aufgabe aus jedem Lese-, Hör- und Schreibteil und eine Sprechaufgabe",
    "Eine Beispielaufgabe aus jedem Prüfungsteil der Niveaus A2–C1",
    "Eine KI-Bewertung für Schreiben und eine für Sprechen",
    "Lernplan, Fortschrittsanzeige und Einstellungen"], [
    "Vollen Zugang zu allen Niveaus A1–C1 und allen Prüfungsteilen",
    "Schreibhilfen und nützliche Redemittel",
    "Vollständige Modellprüfungen",
    "KI-Bewertung von Schreiben und Sprechen (30 pro Monat), mit Hinweisen genau zu Ihrem Text und Ihrer Antwort"]),
 "en": ("Free version", [
    "Level A1: the first mock exam, the first task of every reading, listening and writing part and one speaking task",
    "One sample task from each exam part at levels A2–C1",
    "One AI evaluation for writing and one for speaking",
    "Study plan, progress tracking and settings"], [
    "Full access to all levels A1–C1 and all exam parts",
    "Writing guidance and useful phrases",
    "Full mock exams",
    "AI evaluation of writing and speaking (30 a month), with notes on exactly your text and your answer"]),
 "es": ("Versión gratuita", [
    "Nivel A1: el primer examen de prueba, la primera tarea de cada parte de lectura, comprensión auditiva y escritura, y una tarea de expresión oral",
    "Una tarea de muestra de cada parte del examen en los niveles A2–C1",
    "Una evaluación con IA de la expresión escrita y una de la oral",
    "Plan diario, progreso y todos los ajustes"], [
    "Todas las tareas de A1 a C1, en todas las partes del examen",
    "Estructura y expresiones para escribir",
    "Exámenes de prueba completos",
    "Evaluación con IA de la escritura y la expresión oral (30 al mes), con comentarios sobre su propio texto y su propia respuesta"]),
 "fr": ("Version gratuite", [
    "Niveau A1 : le premier examen blanc, la première tâche de chaque partie de compréhension écrite, de compréhension orale et d’expression écrite, ainsi qu’une tâche d’expression orale",
    "Une tâche d’exemple de chaque partie de l’examen aux niveaux A2–C1",
    "Une évaluation par IA à l’écrit et une à l’oral",
    "Plan du jour, progrès et tous les réglages"], [
    "Toutes les tâches de A1 à C1, dans toutes les parties de l’examen",
    "Structure et expressions pour l’écrit",
    "Examens blancs complets",
    "Évaluation par IA de l’expression écrite et orale (30 par mois), avec des remarques précises sur votre texte ou votre réponse"]),
 "it": ("Versione gratuita", [
    "Livello A1: la prima Simulazione d’esame, il primo compito di ogni parte di lettura, ascolto e scrittura e un compito di produzione orale",
    "Un compito di esempio per ogni parte d’esame ai livelli A2–C1",
    "Una valutazione con IA per la scrittura e una per il parlato",
    "Piano giornaliero, progressi e tutte le impostazioni"], [
    "Tutti i compiti da A1 a C1, in tutte le parti dell’esame",
    "Struttura ed espressioni per scrivere",
    "Simulazioni d’esame complete",
    "Valutazione con IA di scrittura e produzione orale (30 al mese), con osservazioni specifiche sul Suo testo e sulla Sua risposta"]),
 "pl": ("Wersja bezpłatna", [
    "Poziom A1: pierwszy egzamin próbny, pierwsze zadanie z każdej części czytania, słuchania i pisania oraz jedno zadanie z mówienia",
    "Po jednym przykładowym zadaniu z każdej części egzaminu na poziomach A2–C1",
    "Jedna ocena AI pisania i jedna mówienia",
    "Plan dnia, postępy i wszystkie ustawienia"], [
    "Wszystkie zadania od A1 do C1 we wszystkich częściach egzaminu",
    "Struktura i zwroty do pisania",
    "Pełne egzaminy próbne",
    "Ocena AI pisania i mówienia (30 miesięcznie) z uwagami do konkretnego tekstu i wypowiedzi"]),
 "nl": ("Gratis versie", [
    "Niveau A1: het eerste proefexamen, de eerste opdracht van elk onderdeel van lezen, luisteren en schrijven, en één spreekopdracht",
    "Eén voorbeeldopdracht van elk examenonderdeel op de niveaus A2–C1",
    "Eén AI-beoordeling voor schrijven en één voor spreken",
    "Dagplan, voortgang en alle instellingen"], [
    "Alle opdrachten van A1 tot C1, in alle examenonderdelen",
    "Opbouw en uitdrukkingen voor het schrijven",
    "Volledige proefexamens",
    "AI-beoordeling van schrijven en spreken (30 per maand), met opmerkingen over uw eigen tekst en antwoord"]),
 "ro": ("Versiunea gratuită", [
    "Nivelul A1: primul examen de probă, prima sarcină din fiecare parte de citire, ascultare și scriere și o sarcină de vorbire",
    "Câte o sarcină-exemplu din fiecare parte a examenului la nivelurile A2–C1",
    "O evaluare AI pentru scriere și una pentru vorbire",
    "Plan zilnic, progres și toate setările"], [
    "Toate sarcinile de la A1 la C1, la toate părțile examenului",
    "Structură și expresii pentru scriere",
    "Examene de probă complete",
    "Evaluare AI pentru scriere și vorbire (30 pe lună), cu observații concrete despre textul sau răspunsul dumneavoastră"]),
 "el": ("Δωρεάν έκδοση", [
    "Επίπεδο A1: η πρώτη δοκιμαστική εξέταση, η πρώτη εργασία από κάθε μέρος του Lesen, του Hören και του Schreiben και μία εργασία του Sprechen",
    "Μία ενδεικτική εργασία από κάθε μέρος της εξέτασης στα επίπεδα A2–C1",
    "Μία αξιολόγηση με ΤΝ για τον γραπτό λόγο και μία για τον προφορικό",
    "Ημερήσιο πλάνο, πρόοδος και όλες οι ρυθμίσεις"], [
    "Όλες οι εργασίες από A1 έως C1, σε όλα τα μέρη της εξέτασης",
    "Δομή και εκφράσεις για τον γραπτό λόγο",
    "Πλήρεις δοκιμαστικές εξετάσεις",
    "Αξιολόγηση με ΤΝ για Schreiben και Sprechen (30 τον μήνα), με σχόλια ειδικά για το δικό σας κείμενο και τη δική σας απάντηση"]),
 "ru": ("Бесплатная версия", [
    "Уровень A1: первый пробный экзамен, первое задание из каждой части чтения, аудирования и письма и одно задание на устную речь",
    "По одному заданию из каждой части экзамена на уровнях A2–C1",
    "Одна оценка ИИ для письма и одна для устной речи",
    "План на день, прогресс и все настройки"], [
    "Все задания от A1 до C1, во всех частях экзамена",
    "Структура и выражения для письма",
    "Полные пробные экзамены",
    "Оценка письма и устной речи с помощью ИИ (30 в месяц) с замечаниями именно к Вашему тексту и Вашему ответу"]),
 "uk": ("Безкоштовна версія", [
    "Рівень A1: перший пробний іспит, перше завдання з кожної частини читання, аудіювання й письма та одне завдання з усного мовлення",
    "По одному завданню-зразку з кожної частини іспиту на рівнях A2–C1",
    "Одна AI-оцінка для письма та одна для усного мовлення",
    "План на день, прогрес і всі налаштування"], [
    "Усі завдання від A1 до C1, в усіх частинах іспиту",
    "Структура та вирази для письма",
    "Повні пробні іспити",
    "AI-оцінка письма й усного мовлення (30 на місяць) із зауваженнями саме до Вашого тексту й Вашої відповіді"]),
 "tr": ("Ücretsiz sürüm", [
    "A1 seviyesi: ilk deneme sınavı, okuma, dinleme ve yazma bölümlerinin her birinin ilk görevi ve bir konuşma görevi",
    "A2–C1 seviyelerinde her sınav bölümünden birer örnek görev",
    "Yazma için bir, konuşma için bir YZ değerlendirmesi",
    "Günlük plan, ilerleme ve tüm ayarlar"], [
    "A1’den C1’e kadar tüm görevler, tüm sınav bölümlerinde",
    "Yazma için metin yapısı ve işe yarar ifadeler",
    "Tam deneme sınavları",
    "Yazma ve konuşmanın YZ değerlendirmesi (ayda 30), tam olarak sizin metninize ve cevabınıza yönelik notlarla"]),
 "sr": ("Besplatna verzija", [
    "Nivo A1: prvi probni ispit, prvi zadatak iz svakog dela čitanja, slušanja i pisanja i jedan zadatak iz govora",
    "Po jedan primer zadatka iz svakog dela ispita na nivoima A2–C1",
    "Jedna AI ocena za pisanje i jedna za govor",
    "Dnevni plan, napredak i sva podešavanja"], [
    "Svi zadaci od A1 do C1, u svim delovima ispita",
    "Struktura i izrazi za pisanje",
    "Celi probni ispiti",
    "AI ocena pisanja i govora (30 mesečno), sa napomenama o Vašem tekstu i odgovoru"]),
}

# From the Macrolia project (28.12.2026, all 14 languages); only the capital polite forms (Вам, Vam) are ours. Macrolia has
# no free version, so its two groups have their own names.
MACROLIA_GET = {
 "bg": [
  ("Без абонамент", [
    "Разглеждате цялото приложение. В първите дни, докато минавате кратките уроци „Първи стъпки“, можете да въвеждате и запазвате данни."]),
  ("С абонамент · първите 7 дни безплатно за нови абонати", [
    "Дневен калкулатор: калории, протеин, въглехидрати, мазнини и сол за деня с един поглед.",
    "Стойностите от етикета на Вашия продукт: преписвате ги или снимате етикета и AI ги попълва (AI снимките са с месечен лимит).",
    "Ресторант и кафе: ястие от списъка, калории от менюто или снимка на чинията, по която AI преценява калориите приблизително (AI снимките са с месечен лимит).",
    "Готови рецепти с изчислени калории и макроси, и Ваша домашна готварска книга за собствените Ви рецепти.",
    "Порцията Ви от цялото сготвено ястие: по тегло (без съда), на равни парчета, в процент или цялото.",
    "План за утре: планирате менюто си предварително.",
    "Калориите от спорт и движение: автоматично от часовника или телефона през Health Connect или ръчно.",
    "Графика на теглото, снимки на напредъка и отчети в PDF и Excel.",
    "Желано тегло и безопасно темпо към него. Щом го стигнете, приложението минава автоматично на „Задържане“."]),
 ],
 "de": [
  ("Ohne Abo", [
    "Sie können die ganze App ansehen. In den ersten Tagen, während Sie die kurzen Lektionen „Erste Schritte“ durchgehen, können Sie Daten eingeben und speichern."]),
  ("Mit Abo · die ersten 7 Tage gratis für neue Abonnentinnen und Abonnenten", [
    "Tagesrechner: Kalorien, Eiweiß, Kohlenhydrate, Fett und Salz des Tages auf einen Blick.",
    "Die Werte vom Etikett Ihres Produkts: Sie tippen sie ab oder fotografieren das Etikett, und die KI trägt sie ein (KI-Fotos mit monatlichem Limit).",
    "Restaurant und Café: ein Gericht aus der Liste, die Kalorien von der Speisekarte oder ein Foto vom Teller, anhand dessen die KI die Kalorien ungefähr schätzt (KI-Fotos mit monatlichem Limit).",
    "Fertige Rezepte mit berechneten Kalorien und Makros und Ihr eigenes Kochbuch für Ihre eigenen Rezepte.",
    "Ihre Portion vom ganzen gekochten Gericht: nach Gewicht (ohne Topf), in gleichen Stücken, in Prozent oder das ganze Gericht.",
    "Plan für morgen: Sie planen Ihr Menü im Voraus.",
    "Kalorien aus Sport und Bewegung: automatisch von Uhr oder Handy über Health Connect oder von Hand.",
    "Gewichtsgrafik, Fortschrittsfotos und Berichte als PDF und Excel.",
    "Wunschgewicht und ein sicheres Tempo dorthin. Sobald Sie es erreichen, wechselt die App automatisch zu „Gewicht halten“."]),
 ],
 "en": [
  ("Without a subscription", [
    "You can explore the whole app. In the first days, while you go through the short “First steps” lessons, you can enter and save your data."]),
  ("With a subscription · first 7 days free for new subscribers", [
    "Daily calculator: the day's calories, protein, carbs, fat and salt at a glance.",
    "The values from your product's label: you type them in or take a photo of the label and AI fills them in (AI photos have a monthly limit).",
    "Restaurants and cafés: a dish from the list, calories from the menu, or a photo of your plate from which AI estimates the calories roughly (AI photos have a monthly limit).",
    "Ready-made recipes with calculated calories and macros, and your own cookbook for your own recipes.",
    "Your portion of the whole cooked dish: by weight (without the pot), in equal pieces, as a percentage or the whole dish.",
    "Plan for tomorrow: you plan your menu in advance.",
    "Calories from sport and activity: automatically from your watch or phone through Health Connect, or by hand.",
    "A weight chart, progress photos and reports as PDF and Excel.",
    "Your desired weight and a safe pace towards it. Once you reach it, the app switches to “Maintenance” automatically."]),
 ],
 "es": [
  ("Sin suscripción", [
    "Puede explorar toda la app. Los primeros días, mientras sigue las breves lecciones «Primeros pasos», puede introducir y guardar sus datos."]),
  ("Con suscripción · los primeros 7 días gratis para nuevos suscriptores", [
    "Calculadora diaria: las calorías, proteínas, hidratos, grasas y sal del día de un vistazo.",
    "Los valores de la etiqueta de su producto: los copia o hace una foto de la etiqueta y la IA los rellena (fotos con IA con límite mensual).",
    "Restaurantes y cafeterías: un plato de la lista, las calorías de la carta o una foto del plato con la que la IA estima las calorías de forma aproximada (fotos con IA con límite mensual).",
    "Recetas listas con calorías y macros calculados, y su propio recetario para sus recetas.",
    "Su ración del plato cocinado entero: por peso (sin la olla), en trozos iguales, en porcentaje o el plato entero.",
    "Plan para mañana: planifica su menú con antelación.",
    "Calorías del deporte y el movimiento: automáticamente desde el reloj o el móvil con Health Connect, o a mano.",
    "Gráfico del peso, fotos de progreso e informes en PDF y Excel.",
    "El peso que desea y un ritmo seguro para llegar a él. Cuando lo alcance, la app pasa automáticamente a «Mantenimiento»."]),
 ],
 "fr": [
  ("Sans abonnement", [
    "Vous pouvez découvrir toute l’appli. Les premiers jours, pendant que vous suivez les courtes leçons « Premiers pas », vous pouvez saisir et enregistrer vos données."]),
  ("Avec abonnement · 7 premiers jours gratuits pour les nouveaux abonnés", [
    "Calculateur du jour : calories, protéines, glucides, lipides et sel de la journée en un coup d’œil.",
    "Les valeurs de l’étiquette de votre produit : vous les recopiez ou photographiez l’étiquette, et l’IA les saisit pour vous (photos IA avec limite mensuelle).",
    "Restaurant et café : un plat de la liste, les calories de la carte ou une photo de l’assiette, à partir de laquelle l’IA estime approximativement les calories (photos IA avec limite mensuelle).",
    "Des recettes toutes prêtes avec calories et macros calculés, et votre propre carnet de recettes.",
    "Votre portion du plat cuisiné entier : au poids (sans la casserole), en parts égales, en pourcentage ou le plat entier.",
    "Plan pour demain : vous planifiez votre menu à l’avance.",
    "Calories du sport et de l’activité : automatiquement depuis la montre ou le téléphone via Health Connect, ou à la main.",
    "Courbe de poids, photos de progression et rapports en PDF et Excel.",
    "Le poids souhaité et un rythme sûr pour y arriver. Une fois ce poids atteint, l’appli passe automatiquement en mode « Maintien »."]),
 ],
 "it": [
  ("Senza abbonamento", [
    "Può esplorare tutta l’app. Nei primi giorni, mentre segue le brevi lezioni «Primi passi», può inserire e salvare i Suoi dati."]),
  ("Con abbonamento · primi 7 giorni gratis per i nuovi abbonati", [
    "Calcolatore giornaliero: calorie, proteine, carboidrati, grassi e sale della giornata a colpo d’occhio.",
    "I valori dell’etichetta del Suo prodotto: li trascrive o fotografa l’etichetta e l’IA li inserisce (foto IA con limite mensile).",
    "Ristorante e bar: un piatto dall’elenco, le calorie dal menù o una foto del piatto da cui l’IA stima le calorie in modo approssimativo (foto IA con limite mensile).",
    "Ricette pronte con calorie e macro calcolati, e il Suo ricettario personale per le Sue ricette.",
    "La Sua porzione dell’intero piatto cucinato: a peso (senza pentola), in pezzi uguali, in percentuale o tutto il piatto.",
    "Piano per domani: pianifica il Suo menù in anticipo.",
    "Calorie da sport e movimento: in automatico da orologio o telefono tramite Health Connect, oppure a mano.",
    "Grafico del peso, foto dei progressi e report in PDF ed Excel.",
    "Il peso desiderato e un ritmo sicuro per raggiungerlo. Una volta raggiunto, l’app passa automaticamente a «Mantenimento»."]),
 ],
 "pl": [
  ("Bez subskrypcji", [
    "Można obejrzeć całą aplikację. W pierwszych dniach, podczas krótkich lekcji „Pierwsze kroki”, można też wpisywać i zapisywać dane."]),
  ("Z subskrypcją · pierwsze 7 dni za darmo dla nowych subskrybentów", [
    "Dzienny kalkulator: kalorie, białko, węglowodany, tłuszcze i sól z całego dnia na pierwszy rzut oka.",
    "Wartości z etykiety produktu: wystarczy je przepisać albo zrobić zdjęcie etykiety, a AI je uzupełni (zdjęcia AI z miesięcznym limitem).",
    "Restauracja i kawiarnia: danie z listy, kalorie z menu albo zdjęcie talerza, na podstawie którego AI w przybliżeniu szacuje kalorie (zdjęcia AI z miesięcznym limitem).",
    "Gotowe przepisy z obliczonymi kaloriami i makroskładnikami oraz własna książka kucharska na własne przepisy.",
    "Porcja z całego ugotowanego dania: według wagi (bez garnka), w równych kawałkach, w procentach albo całe danie.",
    "Plan na jutro: menu planuje się z wyprzedzeniem.",
    "Kalorie ze sportu i ruchu: automatycznie z zegarka lub telefonu przez Health Connect albo ręcznie.",
    "Wykres wagi, zdjęcia postępów oraz raporty w PDF i Excelu.",
    "Docelowa waga i bezpieczne tempo dojścia do niej. Po jej osiągnięciu aplikacja automatycznie przechodzi na „Utrzymanie wagi”."]),
 ],
 "nl": [
  ("Zonder abonnement", [
    "U kunt de hele app bekijken. In de eerste dagen, terwijl u de korte lessen ‘Eerste stappen’ volgt, kunt u gegevens invoeren en opslaan."]),
  ("Met abonnement · eerste 7 dagen gratis voor nieuwe abonnees", [
    "Dagcalculator: de calorieën, eiwitten, koolhydraten, vetten en het zout van de dag in één oogopslag.",
    "De waarden van het etiket van uw product: u neemt ze over of maakt een foto van het etiket en AI vult ze in (AI-foto’s met een maandlimiet).",
    "Restaurant en café: een gerecht uit de lijst, de calorieën van de menukaart of een foto van uw bord waaruit AI de calorieën bij benadering schat (AI-foto’s met een maandlimiet).",
    "Kant-en-klare recepten met berekende calorieën en macro’s, en uw eigen kookboek voor uw eigen recepten.",
    "Uw portie van het hele gekookte gerecht: op gewicht (zonder pan), in gelijke stukken, in procenten of het hele gerecht.",
    "Plan voor morgen: u plant uw menu vooruit.",
    "Calorieën van sport en beweging: automatisch van uw horloge of telefoon via Health Connect, of met de hand.",
    "Een gewichtsgrafiek, voortgangsfoto’s en rapporten als pdf en Excel.",
    "Uw streefgewicht en een veilig tempo ernaartoe. Zodra u het bereikt, schakelt de app automatisch over naar ‘Gewicht behouden’."]),
 ],
 "ro": [
  ("Fără abonament", [
    "Puteți explora întreaga aplicație. În primele zile, cât parcurgeți scurtele lecții „Primii pași”, puteți introduce și salva date."]),
  ("Cu abonament · primele 7 zile gratuite pentru abonații noi", [
    "Calculator zilnic: caloriile, proteinele, carbohidrații, grăsimile și sarea zilei dintr-o privire.",
    "Valorile de pe eticheta produsului dumneavoastră: le copiați sau fotografiați eticheta, iar AI le completează (fotografii AI cu limită lunară).",
    "Restaurant și cafenea: un fel de mâncare din listă, caloriile din meniu sau o fotografie a farfuriei, pe baza căreia AI estimează aproximativ caloriile (fotografii AI cu limită lunară).",
    "Rețete gata făcute, cu calorii și macronutrienți calculați, și propria dumneavoastră carte de bucate pentru rețetele proprii.",
    "Porția dumneavoastră din toată mâncarea gătită: după greutate (fără vas), în bucăți egale, în procente sau toată mâncarea.",
    "Planul pentru mâine: vă planificați meniul din timp.",
    "Caloriile din sport și mișcare: automat de pe ceas sau telefon prin Health Connect, sau manual.",
    "Graficul greutății, fotografii ale progresului și rapoarte în PDF și Excel.",
    "Greutatea dorită și un ritm sigur până la ea. Când o atingeți, aplicația trece automat la „Menținere”."]),
 ],
 "el": [
  ("Χωρίς συνδρομή", [
    "Μπορείτε να εξερευνήσετε όλη την εφαρμογή. Τις πρώτες μέρες, όσο κάνετε τα σύντομα μαθήματα «Πρώτα βήματα», μπορείτε να καταχωρίζετε και να αποθηκεύετε δεδομένα."]),
  ("Με συνδρομή · οι πρώτες 7 ημέρες δωρεάν για νέους συνδρομητές", [
    "Ημερήσιος υπολογιστής: θερμίδες, πρωτεΐνες, υδατάνθρακες, λιπαρά και αλάτι της ημέρας με μια ματιά.",
    "Οι τιμές από την ετικέτα του προϊόντος σας: τις αντιγράφετε ή φωτογραφίζετε την ετικέτα και το AI τις συμπληρώνει (φωτογραφίες AI με μηνιαίο όριο).",
    "Εστιατόριο και καφέ: φαγητό από τη λίστα, θερμίδες από το μενού ή φωτογραφία του πιάτου, από την οποία το AI εκτιμά κατά προσέγγιση τις θερμίδες (φωτογραφίες AI με μηνιαίο όριο).",
    "Έτοιμες συνταγές με υπολογισμένες θερμίδες και μακροθρεπτικά, και το δικό σας βιβλίο μαγειρικής για τις δικές σας συνταγές.",
    "Η μερίδα σας από ολόκληρο το μαγειρεμένο φαγητό: κατά βάρος (χωρίς το σκεύος), σε ίσα κομμάτια, σε ποσοστό ή ολόκληρο.",
    "Πλάνο για αύριο: οργανώνετε το μενού σας από πριν.",
    "Θερμίδες από άθληση και κίνηση: αυτόματα από το ρολόι ή το κινητό μέσω Health Connect ή χειροκίνητα.",
    "Γράφημα βάρους, φωτογραφίες προόδου και αναφορές σε PDF και Excel.",
    "Το βάρος που θέλετε και ασφαλής ρυθμός προς αυτό. Μόλις το φτάσετε, η εφαρμογή περνά αυτόματα στη λειτουργία «Διατήρηση»."]),
 ],
 "ru": [
  ("Без подписки", [
    "Можно посмотреть всё приложение. В первые дни, пока Вы проходите короткие уроки «Первые шаги», можно вводить и сохранять данные."]),
  ("С подпиской · первые 7 дней бесплатно для новых подписчиков", [
    "Дневной калькулятор: калории, белки, углеводы, жиры и соль за день – наглядно, на одном экране.",
    "Значения с этикетки Вашего продукта: Вы переписываете их или фотографируете этикетку, и ИИ заполняет поля (ИИ-фото с месячным лимитом).",
    "Ресторан и кафе: блюдо из списка, калории из меню или фото тарелки, по которому ИИ приблизительно оценивает калории (ИИ-фото с месячным лимитом).",
    "Готовые рецепты с рассчитанными калориями и макросами и Ваша собственная кулинарная книга для своих рецептов.",
    "Ваша порция из всего приготовленного блюда: по весу (без посуды), равными кусками, в процентах или целиком.",
    "План на завтра: Вы планируете меню заранее.",
    "Калории от спорта и движения: автоматически с часов или телефона через Health Connect или вручную.",
    "График веса, фото прогресса и отчёты в PDF и Excel.",
    "Желаемый вес и безопасный темп его достижения. Когда Вы его достигнете, приложение автоматически перейдёт в режим «Поддержание»."]),
 ],
 "uk": [
  ("Без підписки", [
    "Можна переглянути весь застосунок. У перші дні, поки Ви проходите короткі уроки «Перші кроки», можна вводити й зберігати дані."]),
  ("З підпискою · перші 7 днів безкоштовно для нових підписників", [
    "Денний калькулятор: калорії, білки, вуглеводи, жири й сіль за день – наочно, на одному екрані.",
    "Значення з етикетки Вашого продукту: Ви переписуєте їх або фотографуєте етикетку, і ШІ заповнює поля (ШІ-фото з місячним лімітом).",
    "Ресторан і кафе: страва зі списку, калорії з меню або фото тарілки, за яким ШІ приблизно оцінює калорії (ШІ-фото з місячним лімітом).",
    "Готові рецепти з розрахованими калоріями й макросами та Ваша власна кулінарна книга для своїх рецептів.",
    "Ваша порція з усієї приготованої страви: за вагою (без посуду), рівними шматками, у відсотках або вся страва.",
    "План на завтра: Ви плануєте меню заздалегідь.",
    "Калорії від спорту й руху: автоматично з годинника чи телефону через Health Connect або вручну.",
    "Графік ваги, фото прогресу та звіти в PDF і Excel.",
    "Бажана вага й безпечний темп її досягнення. Коли Ви її досягнете, застосунок автоматично перейде в режим «Підтримка ваги»."]),
 ],
 "tr": [
  ("Abonelik olmadan", [
    "Uygulamanın tamamını inceleyebilirsiniz. İlk günlerde, kısa “İlk adımlar” derslerini takip ederken veri girip kaydedebilirsiniz."]),
  ("Abonelikle · yeni abonelere ilk 7 gün ücretsiz", [
    "Günlük hesaplayıcı: günün kalori, protein, karbonhidrat, yağ ve tuz değerleri bir bakışta.",
    "Ürününüzün etiketindeki değerler: bunları elle girersiniz ya da etiketin fotoğrafını çekersiniz, yapay zekâ alanları doldurur (aylık sınırlı yapay zekâ fotoğrafı).",
    "Restoran ve kafe: listeden bir yemek, menüdeki kalori ya da tabağın fotoğrafı; yapay zekâ kaloriyi yaklaşık olarak tahmin eder (aylık sınırlı yapay zekâ fotoğrafı).",
    "Kalorisi ve makroları hesaplanmış hazır tarifler ve kendi tarifleriniz için size ait bir yemek kitabı.",
    "Pişmiş yemeğin tamamından porsiyonunuz: ağırlığa göre (kap hariç), eşit parçalar hâlinde, yüzde olarak ya da yemeğin tamamı.",
    "Yarının planı: menünüzü önceden planlarsınız.",
    "Spor ve hareketten gelen kaloriler: Health Connect aracılığıyla saatten ya da telefondan otomatik olarak veya elle.",
    "Kilo grafiği, ilerleme fotoğrafları ve PDF ile Excel raporları.",
    "İstediğiniz kilo ve ona giden güvenli bir tempo. O kiloya ulaştığınızda uygulama otomatik olarak “Kilo koruma” moduna geçer."]),
 ],
 "sr": [
  ("Bez pretplate", [
    "Možete da pregledate celu aplikaciju. Prvih dana, dok prolazite kroz kratke lekcije „Prvi koraci“, možete da unosite i čuvate podatke."]),
  ("Uz pretplatu · prvih 7 dana besplatno za nove pretplatnike", [
    "Dnevni kalkulator: kalorije, proteini, ugljeni hidrati, masti i so za dan jednim pogledom.",
    "Vrednosti sa etikete Vašeg proizvoda: prepisujete ih ili fotografišete etiketu, a AI ih popunjava (AI fotografije sa mesečnim ograničenjem).",
    "Restoran i kafić: jelo sa liste, kalorije sa jelovnika ili fotografija tanjira na osnovu koje AI približno procenjuje kalorije (AI fotografije sa mesečnim ograničenjem).",
    "Gotovi recepti sa izračunatim kalorijama i makronutrijentima i Vaš kuvar za sopstvene recepte.",
    "Vaša porcija od celog skuvanog jela: po težini (bez posude), na jednake komade, u procentima ili celo jelo.",
    "Plan za sutra: jelovnik planirate unapred.",
    "Kalorije od sporta i kretanja: automatski sa sata ili telefona preko aplikacije Health Connect ili ručno.",
    "Grafikon težine, fotografije napretka i izveštaji u PDF-u i Excelu.",
    "Željena težina i bezbedan tempo do nje. Kada je dostignete, aplikacija automatski prelazi na „Održavanje“."]),
 ],
}

# A principle, not a paid function: stands above both groups.
MACROLIA_FIRST = {
 "bg": "Без забранени храни: ядете това, което обичате, в количество, което се вписва в деня Ви.",
 "de": "Keine verbotenen Lebensmittel: Essen Sie, was Ihnen schmeckt, in Mengen, die zu Ihrem Tag passen.",
 "en": "No forbidden foods: eat what you love, in amounts that fit your day.",
 "es": "Sin alimentos prohibidos: coma lo que le gusta, en la cantidad que encaje en su día.",
 "fr": "Aucun aliment interdit : mangez ce que vous aimez, en quantité adaptée à votre journée.",
 "it": "Nessun cibo vietato: mangi ciò che Le piace, nella quantità adatta alla Sua giornata.",
 "pl": "Bez zakazanych produktów: można jeść to, co się lubi, w ilości dopasowanej do danego dnia.",
 "nl": "Geen verboden voedsel: eet wat u lekker vindt, in een hoeveelheid die in uw dag past.",
 "ro": "Fără alimente interzise: mâncați ce vă place, în cantitatea potrivită pentru ziua dumneavoastră.",
 "el": "Χωρίς απαγορευμένες τροφές: τρώτε ό,τι σας αρέσει, σε ποσότητα που ταιριάζει στη μέρα σας.",
 "ru": "Без запретных продуктов: ешьте то, что любите, в количестве, которое вписывается в Ваш день.",
 "uk": "Без заборонених продуктів: їжте те, що любите, у кількості, яка підходить для Вашого дня.",
 "tr": "Yasak yiyecek yok: Sevdiğiniz yemekleri gününüze uygun miktarda yiyin.",
 "sr": "Bez zabranjene hrane: jedite ono što volite, u količini koja se uklapa u Vaš dan.",
}

# Enchanted Storybook: lines of its subscription screen (PayText.kt, "short"), the first one without the counts,
# the one on listening offline with "after the download" (true only then).
# No word on what is free and what is paid until that is decided.
STORYBOOK_GET = {
 "bg": [
    "Авторски, класически и народни приказки, басни и гатанки",
    "Два езика наведнъж: превключвате с едно докосване, а гласът продължава от същото място",
    "Топъл глас на всеки език",
    "Текстът свети дума по дума",
    "Превод на дума с докосване",
    "Картини, които се сменят с гласа",
    "Слушане и без интернет, след изтегляне",
    "Режим „Заспиване“ и таймер",
    "Поука от всяка приказка",
    "Без реклами, безопасно за деца",
 ],
 "de": [
    "Eigene Geschichten, klassische Märchen und Volksmärchen, Fabeln und Rätsel",
    "Zwei Sprachen zugleich: mit einem Tipp wechseln, die Stimme liest an derselben Stelle weiter",
    "Warme Stimme in jeder Sprache",
    "Der Text leuchtet Wort für Wort",
    "Ein Wort mit einem Tipp übersetzen",
    "Bilder, die mit der Stimme wechseln",
    "Hören auch ohne Internet, nach dem Herunterladen",
    "Einschlafmodus und Timer",
    "Die Lehre jeder Geschichte",
    "Keine Werbung, sicher für Kinder",
 ],
 "en": [
    "Original stories, classic fairy tales and folk tales, fables and riddles",
    "Two languages at once: switch with one tap, the voice goes on from the same place",
    "Warm voice in every language",
    "Text lights up word by word",
    "Translate a word with a tap",
    "Pictures that change with the voice",
    "Listen without internet, once downloaded",
    "Sleepy mode and timer",
    "The moral of every story",
    "No ads, safe for children",
 ],
 "es": [
    "Cuentos originales, clásicos y populares, fábulas y adivinanzas",
    "Dos idiomas a la vez: cambie con un toque, la voz sigue desde el mismo punto",
    "Voz cálida en cada idioma",
    "El texto se ilumina palabra por palabra",
    "Traducir una palabra con un toque",
    "Imágenes que cambian con la voz",
    "Escuchar también sin internet, una vez descargados",
    "Modo «A dormir» y temporizador",
    "La moraleja de cada cuento",
    "Sin anuncios, seguro para niños",
 ],
 "fr": [
    "Histoires originales, contes classiques et populaires, fables et devinettes",
    "Deux langues à la fois : changez d’un seul geste, la voix reprend au même endroit",
    "Une voix douce dans chaque langue",
    "Le texte s’éclaire mot à mot",
    "Traduire un mot d’un seul geste",
    "Des images qui changent avec la voix",
    "Écoute même sans internet, une fois les histoires téléchargées",
    "Mode « Dodo » et minuteur",
    "La morale de chaque histoire",
    "Sans publicité, sûr pour les enfants",
 ],
 "it": [
    "Fiabe originali, classiche e popolari, favole e indovinelli",
    "Due lingue insieme: cambi con un tocco, la voce riprende dallo stesso punto",
    "Voce calda in ogni lingua",
    "Il testo si illumina parola per parola",
    "Tradurre una parola con un tocco",
    "Immagini che cambiano con la voce",
    "Ascolto anche senza internet, dopo il download",
    "Modalità «Nanna» e timer",
    "La morale di ogni fiaba",
    "Senza pubblicità, sicuro per i bambini",
 ],
 "pl": [
    "Bajki autorskie, baśnie klasyczne i ludowe, bajki z morałem i zagadki",
    "Dwa języki naraz: przełączanie jednym dotknięciem, głos czyta dalej od tego samego miejsca",
    "Ciepły głos w każdym języku",
    "Tekst podświetla się słowo po słowie",
    "Tłumaczenie słowa jednym dotknięciem",
    "Obrazki, które zmieniają się z głosem",
    "Słuchanie także bez internetu, po pobraniu",
    "Tryb „Zasypianie” i minutnik",
    "Morał każdej bajki",
    "Bez reklam, bezpieczne dla dzieci",
 ],
 "nl": [
    "Eigen verhalen, klassieke sprookjes en volksverhalen, fabels en raadsels",
    "Twee talen tegelijk: wissel met één tik, de stem leest verder op dezelfde plek",
    "Warme stem in elke taal",
    "De tekst licht woord voor woord op",
    "Een woord vertalen met één tik",
    "Plaatjes die met de stem wisselen",
    "Luisteren ook zonder internet, na het downloaden",
    "Slaapmodus en timer",
    "De les van elk verhaal",
    "Geen reclame, veilig voor kinderen",
 ],
 "ro": [
    "Povești originale, basme clasice și populare, fabule și ghicitori",
    "Două limbi deodată: schimbați cu o atingere, vocea continuă din același loc",
    "Voce caldă în fiecare limbă",
    "Textul se luminează cuvânt cu cuvânt",
    "Traducerea unui cuvânt cu o atingere",
    "Imagini care se schimbă odată cu vocea",
    "Ascultare și fără internet, după descărcare",
    "Modul „Somn” și cronometru",
    "Morala fiecărei povești",
    "Fără reclame, sigur pentru copii",
 ],
 "el": [
    "Πρωτότυπα, κλασικά και λαϊκά παραμύθια, μύθοι και αινίγματα",
    "Δύο γλώσσες μαζί: αλλάζετε με ένα άγγιγμα, η φωνή συνεχίζει από το ίδιο σημείο",
    "Ζεστή φωνή σε κάθε γλώσσα",
    "Το κείμενο φωτίζεται λέξη προς λέξη",
    "Μετάφραση λέξης με ένα άγγιγμα",
    "Εικόνες που αλλάζουν με τη φωνή",
    "Ακρόαση και χωρίς internet, μετά τη λήψη",
    "Λειτουργία «Ύπνος» και χρονόμετρο",
    "Το δίδαγμα κάθε παραμυθιού",
    "Χωρίς διαφημίσεις, ασφαλές για παιδιά",
 ],
 "ru": [
    "Авторские, классические и народные сказки, басни и загадки",
    "Два языка сразу: переключение одним касанием, голос продолжает с того же места",
    "Тёплый голос на каждом языке",
    "Текст подсвечивается слово за словом",
    "Перевод слова одним касанием",
    "Картинки меняются вместе с голосом",
    "Слушать можно и без интернета, после загрузки",
    "Режим «Засыпание» и таймер",
    "Мораль каждой сказки",
    "Без рекламы, безопасно для детей",
 ],
 "uk": [
    "Авторські, класичні та народні казки, байки й загадки",
    "Дві мови одночасно: перемикання одним дотиком, голос продовжує з того самого місця",
    "Теплий голос кожною мовою",
    "Текст підсвічується слово за словом",
    "Переклад слова одним дотиком",
    "Малюнки змінюються разом із голосом",
    "Слухати можна й без інтернету, після завантаження",
    "Режим «Засинання» і таймер",
    "Мораль кожної казки",
    "Без реклами, безпечно для дітей",
 ],
 "tr": [
    "Özgün, klasik ve halk masalları, fabllar ve bilmeceler",
    "Aynı anda iki dil: tek dokunuşla geçin, ses aynı yerden devam eder",
    "Her dilde sıcak bir ses",
    "Metin kelime kelime parlar",
    "Tek dokunuşla kelime çevirisi",
    "Sesle birlikte değişen resimler",
    "İnternetsiz de dinleme, indirdikten sonra",
    "«Uyku» modu ve zamanlayıcı",
    "Her masalın dersi",
    "Reklamsız, çocuklar için güvenli",
 ],
 "sr": [
    "Autorske, klasične i narodne bajke, basne i zagonetke",
    "Dva jezika odjednom: menjate jednim dodirom, glas nastavlja sa istog mesta",
    "Topao glas na svakom jeziku",
    "Tekst svetli reč po reč",
    "Prevod reči jednim dodirom",
    "Slike koje se menjaju sa glasom",
    "Slušanje i bez interneta, posle preuzimanja",
    "Režim „Uspavljivanje“ i tajmer",
    "Pouka svake bajke",
    "Bez reklama, bezbedno za decu",
 ],
}

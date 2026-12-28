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

# From the Macrolia project, still to come: {"bg": [("С абонамент", ["…", "…"])], …}. Until then the arrow on its card shows
# the approved sentence (macrolia_txt) alone.
MACROLIA_GET = {}

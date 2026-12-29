"""Makes the Russian and German pages from the English ones. Run after any change: python3 languages.py
A text without a translation stops the run, so no page goes online half translated.
Each block below: English, Russian, German."""
import html, pathlib, re, sys

here = pathlib.Path(__file__).parent
PAGES = ("index.html", "kids.html", "families.html")
SITE = "https://narynkids.vercel.app/"
name = lambda page, lang: page if lang == "en" else (lang if page == "index.html" else f"{page[:-5]}-{lang}") + ".html"

TEXT = """
New Year for 25 kids and 17 families in Naryn
Новый год для 25 детей и 17 семей в Нарыне
Neujahr für 25 Kinder und 17 Familien in Naryn

130,444.28 KGS (1,492 USD) raised. 25 kids celebrated New Year and 17 families got food or medicine. See where every som went.
Собрано 130,444.28 сома (1,492 USD). 25 детей встретили Новый год, 17 семей получили продукты или лекарства. Здесь видно, куда ушёл каждый сом.
130,444.28 KGS (1,492 USD) gesammelt. 25 Kinder haben Neujahr gefeiert und 17 Familien haben Lebensmittel oder Medikamente bekommen. Hier steht, wohin jeder Som ging.

130,444.28 KGS (1,492 USD) raised. A celebration for the kids, food and medicine for the families. See where every som went.
Собрано 130,444.28 сома (1,492 USD). Праздник для детей, продукты и лекарства для семей. Здесь видно, куда ушёл каждый сом.
130,444.28 KGS (1,492 USD) gesammelt. Ein Fest für die Kinder, Lebensmittel und Medikamente für die Familien. Hier steht, wohin jeder Som ging.

Happy New Year postcard: a bear on ice skates carries a hare holding a fir branch
Новогодняя открытка: медведь на коньках несёт зайца с еловой веткой
Neujahrskarte: Ein Bär auf Schlittschuhen trägt einen Hasen mit einem Tannenzweig

Main numbers
Главные цифры
Die wichtigsten Zahlen

<strong>25 kids</strong> celebrated with us on December 25, 2026 at the University of Central Asia (UCA) campus: pizza, music, games, Ded Moroz and Snegurochka, and a gift bag for everyone.
<strong>25 детей</strong> отпраздновали с нами 25 декабря 2026 года в кампусе Университета Центральной Азии (УЦА): пицца, музыка, игры, Дед Мороз и Снегурочка и пакет с подарками каждому.
<strong>25 Kinder</strong> haben am 25. Dezember 2026 mit uns auf dem Campus der University of Central Asia (UCA) gefeiert: Pizza, Musik, Spiele, Väterchen Frost und Snegurotschka und eine Geschenktüte für jedes Kind.

<strong>17 families</strong> in need got help before the New Year: food for 16 of them and medicine for 1.
<strong>17 семей</strong>, которым сейчас трудно, получили помощь перед Новым годом: 16 семей продукты и 1 семья лекарства.
<strong>17 Familien</strong> in Not haben vor Neujahr Hilfe bekommen: 16 Familien Lebensmittel und 1 Familie Medikamente.

Thank You to everyone who made it happen, and a huge Thank You to the whole UCA staff!
Спасибо всем, благодаря кому это получилось, и огромное спасибо всем сотрудникам УЦА!
Danke an alle, die das möglich gemacht haben, und ein riesiges Dankeschön an alle Mitarbeitenden der UCA!

raised from donations
собрано пожертвований
an Spenden gesammelt

We hoped for 80,000 to 100,000 KGS
Мы надеялись собрать от 80,000 до 100,000 сомов
Wir hatten auf 80,000 bis 100,000 KGS gehofft

(915 to 1,144 USD)
(от 915 до 1,144 USD)
(915 bis 1,144 USD)

kids celebrated
детей на празднике
Kinder haben gefeiert

families got food or medicine
семей получили продукты или лекарства
Familien bekamen Lebensmittel oder Medikamente

KGS of donations left
сомов осталось
KGS an Spenden übrig

What we did
Что мы сделали
Was wir gemacht haben

The celebration for 25 kids
Праздник для 25 детей
Das Fest für 25 Kinder

The plan of the day, 13 games, what was in the gift bags, who did what and what it cost.
План дня, 13 игр, что было в подарках, кто что делал и сколько это стоило.
Der Tagesplan, 13 Spiele, was in den Geschenktüten war, wer was gemacht hat und was es gekostet hat.

Show more about the kids event
Подробнее о празднике
Mehr über das Kinderfest

Help for 17 families
Помощь 17 семьям
Hilfe für 17 Familien

What each family got, how much food we brought, how the days went and every payment.
Что получила каждая семья, сколько продуктов мы привезли, как всё проходило и каждый платёж.
Was jede Familie bekommen hat, wie viele Lebensmittel wir gebracht haben, wie die Tage liefen und jede Zahlung.

Show more about the families
Подробнее о семьях
Mehr über die Familien

Where the money went
Куда ушли деньги
Wohin das Geld ging

From donations
Из пожертвований
Aus Spenden

We spent
Мы потратили
Wir haben ausgegeben

+ small extras from our team outside the donations, we couldn't track them all lol
+ мелкие расходы нашей команды сверх пожертвований, всё записать не смогли, лол
+ kleine Extras von unserem Team außerhalb der Spenden, wir haben nicht alles notiert lol

Kids 70,856.14 KGS, 811 USD (54%)
Дети 70,856.14 сома, 811 USD (54%)
Kinder 70,856.14 KGS, 811 USD (54%)

Families 59,588.14 KGS, 682 USD (46%)
Семьи 59,588.14 сома, 682 USD (46%)
Familien 59,588.14 KGS, 682 USD (46%)

What
Что
Was

When
Когда
Wann

Envelopes for the kids' families
Конверты для семей детей
Umschläge für die Familien der Kinder

25 envelopes, 1,000 KGS (11 USD) in each
25 конвертов, по 1,000 сомов (11 USD) в каждом
25 Umschläge mit je 1,000 KGS (11 USD)

25 gift bags
25 пакетов с подарками
25 Geschenktüten

about 934 KGS (11 USD) for each kid, before sweets
около 934 сомов (11 USD) на каждого ребёнка, без сладостей
etwa 934 KGS (11 USD) pro Kind, ohne Süßigkeiten

Sweets and small things for the event
Сладости и мелочи для праздника
Süßigkeiten und Kleinigkeiten für das Fest

sweets, hair clips, beads, paper envelopes, the beard, things for the games
сладости, заколки, бусинки, конверты, борода, всё для игр
Süßigkeiten, Haarspangen, Perlen, Umschläge, der Bart, Sachen für die Spiele

Ded Moroz and Snegurochka costumes
Костюмы Деда Мороза и Снегурочки
Kostüme für Väterchen Frost und Snegurotschka

Food for 16 families
Продукты для 16 семей
Lebensmittel für 16 Familien

about 3,537 KGS (40 USD) for each family
около 3,537 сомов (40 USD) на каждую семью
etwa 3,537 KGS (40 USD) pro Familie

Dec&nbsp;19 and&nbsp;20
19 и&nbsp;20&nbsp;дек.
19. und&nbsp;20.&nbsp;Dez.

Medicine for 1 family
Лекарства для 1 семьи
Medikamente für 1 Familie

Small expenses that are hard to keep up with
Мелкие расходы, за которыми трудно уследить
Kleine Ausgaben, bei denen man kaum mitkommt

covered by our team, 0 taken from donations
оплатила наша команда, 0 взято из пожертвований
von unserem Team bezahlt, 0 aus Spenden

Total spent
Всего потрачено
Insgesamt ausgegeben

UCA covered the pizza and drinks, the buses, the hall and the sound, so they are not in these numbers.
Пиццу и напитки, автобусы, зал и звук оплатил УЦА, поэтому в этих цифрах их нет.
Pizza und Getränke, die Busse, den Saal und den Ton hat die UCA übernommen, deshalb fehlen sie in diesen Zahlen.

What every kid got
Что получил каждый ребёнок
Was jedes Kind bekommen hat

A book of fairy tales, a colouring book and an album
Книга сказок, раскраска и альбом
Ein Märchenbuch, ein Malbuch und ein Zeichenblock

Pencils and plasticine
Карандаши и пластилин
Buntstifte und Knete

A puzzle
Пазл
Ein Puzzle

2 pairs of socks
2 пары носков
2 Paar Socken

A toy for the New Year tree and a reindeer headband
Ёлочная игрушка и ободок с оленьими рогами
Ein Anhänger für den Neujahrsbaum und ein Haarreif mit Geweih

Sweets
Сладости
Süßigkeiten

1,000 KGS (11 USD) in an envelope, given to the parents
1,000 сомов (11 USD) в конверте, отдали родителям
1,000 KGS (11 USD) in einem Umschlag, an die Eltern übergeben

What the families got
Что получили семьи
Was die Familien bekommen haben

More than 74 people live in these 17 families. We took food to homes in Naryn, in Alysh and in a village 40 to 45 km away.
В этих 17 семьях больше 74 человек. Мы привезли продукты прямо к ним: в Нарыне, в Алыше и в селе в 40 или 45 км от города.
In diesen 17 Familien leben mehr als 74 Menschen. Wir haben die Lebensmittel direkt zu ihnen gebracht: in Naryn, in Alysch und in einem Dorf 40 bis 45 km entfernt.

flour
мука
Mehl

cooking oil
растительное масло
Speiseöl

sugar
сахар
Zucker

pasta
макароны
Nudeln

salt
соль
Salz

soap
мыло
Seife

32 bars
32 куска
32 Stück

54 litres
54 литра
54 Liter

11 bags also had buckwheat, semolina, cookies, sweets, peanuts and toilet paper. The other 5 had tea and washing powder.
В 11 пакетах были ещё гречка, манка, печенье, сладости, арахис и туалетная бумага. В остальных 5 были чай и стиральный порошок.
In 11 Tüten waren auch Buchweizen, Grieß, Kekse, Süßigkeiten, Erdnüsse und Toilettenpapier. In den anderen 5 waren Tee und Waschpulver.

How we raised it
Как мы собрали деньги
Wie wir das Geld gesammelt haben

We raised <strong>130,444.28 KGS (1,492 USD)</strong> from December 3 to 25.
Мы собрали <strong>130,444.28 сома (1,492 USD)</strong> с 3 по 25 декабря.
Wir haben vom 3. bis 25. Dezember <strong>130,444.28 KGS (1,492 USD)</strong> gesammelt.

Who gave
Кто помог
Wer gegeben hat

Students, our team and others
Студенты, наша команда и другие
Studierende, unser Team und andere

The Rector of UCA
Ректор УЦА
Der Rektor der UCA

Total raised
Всего собрано
Insgesamt gesammelt

See every transfer with its date
Посмотреть каждый перевод с датой
Jede Überweisung mit Datum ansehen

From
От кого
Von

Student
Студент
Student

A person who wanted to stay anonymous
Человек, который захотел остаться анонимным
Eine Person, die anonym bleiben wollte

Our team and students
Наша команда и студенты
Unser Team und Studierende

Students, added outside the collection card
Студенты, добавлено не через карту сбора
Studierende, nicht über die Sammelkarte

Petrol for the deliveries, donated by our own team
Бензин для доставки, пожертвование нашей команды
Benzin für die Fahrten, gespendet von unserem Team

4,074 KGS (47 USD) was paid from the same card, so we take it out of this total. Nobody else's donation was used for petrol
4,074 сома (47 USD) оплатили с той же карты, поэтому мы вычитаем их из суммы. Чужие пожертвования на бензин не тратили
4,074 KGS (47 USD) wurden von derselben Karte bezahlt, deshalb ziehen wir sie hier ab. Für Benzin wurde keine andere Spende benutzt

What we planned and what we did
Что планировали и что сделали
Was wir geplant und was wir gemacht haben

We planned
Планировали
Geplant

We did
Сделали
Gemacht

Raise 80,000 to 100,000 KGS (915 to 1,144 USD)
Собрать от 80,000 до 100,000 сомов (от 915 до 1,144 USD)
80,000 bis 100,000 KGS (915 bis 1,144 USD) sammeln

A 2 hour celebration on campus
Праздник на 2 часа в кампусе
Ein Fest von 2 Stunden auf dem Campus

December 25, 14:00 to 16:00 in the Dining Hall
25 декабря, с 14:00 до 16:00 в столовой
25. Dezember, 14:00 bis 16:00 Uhr in der Mensa

A gift of around 1,000 KGS (11 USD) for each of 25 kids
Подарок примерно на 1,000 сомов (11 USD) каждому из 25 детей
Ein Geschenk für etwa 1,000 KGS (11 USD) für jedes der 25 Kinder

Everything else to the kids and their families as money
Всё остальное детям и их семьям деньгами
Alles andere als Geld an die Kinder und ihre Familien

25 envelopes of 1,000 KGS (11 USD). We also helped 17 more families: food for 16 and medicine for 1
25 конвертов по 1,000 сомов (11 USD). Ещё мы помогли 17 семьям: 16 продуктами и 1 лекарствами
25 Umschläge mit je 1,000 KGS (11 USD). Außerdem haben wir 17 weiteren Familien geholfen: 16 mit Lebensmitteln und 1 mit Medikamenten

A full report within a week
Полный отчёт в течение недели
Ein voller Bericht innerhalb einer Woche

This page, plus a page for <a href="kids.html" target="_blank" rel="noopener">the kids</a> and one for <a href="families.html" target="_blank" rel="noopener">the families</a>
Эта страница, а ещё страница <a href="kids.html" target="_blank" rel="noopener">о детях</a> и страница <a href="families.html" target="_blank" rel="noopener">о семьях</a>
Diese Seite, dazu eine Seite über <a href="kids.html" target="_blank" rel="noopener">die Kinder</a> und eine über <a href="families.html" target="_blank" rel="noopener">die Familien</a>

Who made it happen
Кто это сделал
Wer das möglich gemacht hat

<strong>Aruzhan</strong> started this. The idea, most of the work and the heart of it all are hers. She was also our Snegurochka.
Всё начала <strong>Аружан</strong>. Идея, большая часть работы и душа этого дела её. Ещё она была нашей Снегурочкой.
<strong>Aruzhan</strong> hat damit angefangen. Die Idee, der größte Teil der Arbeit und das Herz von allem kommen von ihr. Sie war auch unsere Snegurotschka.

Our team: <strong>Arisbek</strong> (Ded Moroz), <strong>Aynazik</strong> (host), <strong>Daniel</strong>, <strong>Shokhrukh</strong>, <strong>Gamzat</strong>, <strong>Zhanbol</strong>, <strong>Arsen</strong>, <strong>Daniil</strong>, <strong>Aidai</strong>, <strong>Yosimin</strong>, <strong>Kaken eje</strong> and her team (their own gifts for everyone), <strong>Manu</strong> and more and more people that my Claude setup wasn't familiar with lol. Sorry for not adding You!
Наша команда: <strong>Арисбек</strong> (Дед Мороз), <strong>Айназик</strong> (ведущая), <strong>Даниэль</strong>, <strong>Шохрух</strong>, <strong>Гамзат</strong>, <strong>Жанбол</strong>, <strong>Арсен</strong>, <strong>Даниил</strong>, <strong>Айдай</strong>, <strong>Йосимин</strong>, <strong>Какен эже</strong> и её команда (их собственные подарки для всех), <strong>Ману</strong> и ещё много людей, которых мой Claude не знал, лол. Простите, если не добавили Вас!
Unser Team: <strong>Arisbek</strong> (Väterchen Frost), <strong>Aynazik</strong> (Moderation), <strong>Daniel</strong>, <strong>Shokhrukh</strong>, <strong>Gamzat</strong>, <strong>Zhanbol</strong>, <strong>Arsen</strong>, <strong>Daniil</strong>, <strong>Aidai</strong>, <strong>Yosimin</strong>, <strong>Kaken eje</strong> und ihr Team (eigene Geschenke für alle), <strong>Manu</strong> und noch viele mehr, die mein Claude nicht kannte lol. Entschuldigung, falls Du hier fehlst!

Donations and payments are counted from the bank statement of the collection card, December 3 to 25, 2026, plus 11,576.76 KGS (132 USD) that students added outside the card. We do not publish the names of private donors, kids or families. Questions:
Пожертвования и платежи посчитаны по банковской выписке карты сбора с 3 по 25 декабря 2026 года, плюс 11,576.76 сома (132 USD), которые студенты добавили не через карту. Мы не публикуем имена частных жертвователей, детей и семей. Вопросы:
Spenden und Zahlungen stammen aus dem Kontoauszug der Sammelkarte vom 3. bis 25. Dezember 2026, dazu 11,576.76 KGS (132 USD), die Studierende nicht über die Karte gegeben haben. Namen von privaten Spendern, Kindern und Familien veröffentlichen wir nicht. Fragen:

WhatsApp
WhatsApp
WhatsApp

Happy New Year to You and Your family!<br>Aaaarrruuuu team
С Новым годом Вас и Вашу семью!<br>Команда Аааарррууу
Ein frohes neues Jahr für Dich und Deine Familie!<br>Team Aaaarrruuuu

Back to the full report
Назад к полному отчёту
Zurück zum ganzen Bericht

The New Year celebration for 25 kids
Новогодний праздник для 25 детей
Das Neujahrsfest für 25 Kinder

December 25, 2026 at UCA in Naryn: the plan of the day, 13 games, the gifts, the costs and the photos.
25 декабря 2026 года в УЦА в Нарыне: план дня, 13 игр, подарки, расходы и фото.
25. Dezember 2026 an der UCA in Naryn: der Tagesplan, 13 Spiele, die Geschenke, die Kosten und die Fotos.

Friday, December 25, 2026, 14:00 to 16:00 in the Dining Hall of the University of Central Asia (UCA) in Naryn. All 25 kids came.
Пятница, 25 декабря 2026 года, с 14:00 до 16:00 в столовой Университета Центральной Азии (УЦА) в Нарыне. Пришли все 25 детей.
Freitag, 25. Dezember 2026, 14:00 bis 16:00 Uhr in der Mensa der University of Central Asia (UCA) in Naryn. Alle 25 Kinder waren da.

Photos of the day
Фото с праздника
Fotos vom Fest

The plan of the day
План дня
Der Tagesplan

This is the plan we made. Live, a few things moved: for example, the kids ate first and met Ded Moroz and Snegurochka after that.
Это наш план. На деле кое-что сдвинулось: например, дети сначала поели, а потом встретили Деда Мороза и Снегурочку.
So war es geplant. In echt hat sich einiges verschoben: Die Kinder haben zum Beispiel zuerst gegessen und danach Väterchen Frost und Snegurotschka getroffen.

Time
Время
Zeit

The bus leaves UCA to pick up the kids
Автобус выезжает из УЦА за детьми
Der Bus fährt von der UCA los und holt die Kinder ab

Pick up in the city and the way to UCA
Забираем детей в городе и едем в УЦА
Abholung in der Stadt und Fahrt zur UCA

Coats off, reindeer headbands on. 5 more kids meet us at the campus entrance
Снимаем куртки, надеваем ободки с рогами. Ещё 5 детей ждут нас у входа в кампус
Jacken aus, Haarreifen mit Geweih auf. 5 weitere Kinder treffen uns am Eingang zum Campus

A walk to the Dining Hall in one line, hands on the shoulders, music playing
Идём в столовую паровозиком, руки на плечах, играет музыка
In einer Reihe zur Mensa, Hände auf den Schultern, dazu Musik

The star walk: every kid is announced by name and meets Ded Moroz and Snegurochka
Звёздная дорожка: каждого ребёнка объявляют по имени, и он встречает Деда Мороза и Снегурочку
Der Star-Auftritt: Jedes Kind wird mit Namen angesagt und trifft Väterchen Frost und Snegurotschka

Hello from our host in Kyrgyz and from every student
Приветствие ведущей на кыргызском и каждого студента
Begrüßung auf Kirgisisch durch unsere Moderatorin und durch alle Studierenden

Clean hands, then pizza and juice for everyone
Моем руки, потом пицца и сок для всех
Hände waschen, dann Pizza und Saft für alle

The games
Игры
Die Spiele

Khorovod around the New Year tree and the snail hug
Хоровод вокруг ёлки и объятие улиткой
Reigen um den Neujahrsbaum und die Schneckenumarmung

A quiet minute with lights, then soap bubble snow
Тихая минута с огоньками, потом снег из мыльных пузырей
Eine stille Minute mit Lichtern, dann Schnee aus Seifenblasen

Ded Moroz calls each kid by name and gives the gift bag
Дед Мороз зовёт каждого по имени и дарит подарок
Väterchen Frost ruft jedes Kind mit Namen und gibt ihm die Geschenktüte

Group photo, countdown from 10 in Kyrgyz and paper snow
Общее фото, отсчёт от 10 на кыргызском и бумажный снег
Gruppenfoto, Countdown von 10 auf Kirgisisch und Papierschnee

The bus takes the kids back. Parents get the envelopes
Автобус везёт детей обратно. Родители получают конверты
Der Bus bringt die Kinder zurück. Die Eltern bekommen die Umschläge

13 games
13 игр
13 Spiele

Our one rule: nobody wins, nobody loses, nobody is out and nobody has to perform. These are the games we prepared.
Наше единственное правило: никто не выигрывает, никто не проигрывает, никто не выбывает и никто не обязан выступать. Вот игры, которые мы подготовили.
Unsere einzige Regel: Niemand gewinnt, niemand verliert, niemand scheidet aus und niemand muss etwas vorführen. Diese Spiele haben wir vorbereitet.

Game
Игра
Spiel

How to play
Как играть
So geht es

What we wanted a kid to feel
Что должен почувствовать ребёнок
Was ein Kind dabei fühlen soll

Star walk
Звёздная дорожка
Star-Auftritt

Students make a corridor, cheer and take photos while each kid walks in like a film star
Студенты встают коридором, хлопают и фотографируют, а каждый ребёнок входит как кинозвезда
Die Studierenden bilden ein Spalier, jubeln und fotografieren, während jedes Kind wie ein Filmstar hereinkommt

I am important
Я важен
Ich bin wichtig

Same as me!
Я тоже!
Genau wie ich!

Who loves snow? Who has a cat? Everyone with a yes runs to the middle for a high five
Кто любит снег? У кого есть кошка? Все, кто ответил «да», бегут в центр и дают пять
Wer liebt Schnee? Wer hat eine Katze? Alle mit Ja laufen in die Mitte und klatschen sich ab

We are alike
Мы похожи
Wir sind uns ähnlich

Wake up the New Year tree
Разбуди ёлку
Weckt den Neujahrsbaum

The tree is asleep. The kids clap louder and louder, shout together and the lights go on
Ёлка спит. Дети хлопают всё громче, кричат вместе, и огни загораются
Der Baum schläft. Die Kinder klatschen immer lauter, rufen zusammen und die Lichter gehen an

We made the magic
Это мы сделали волшебство
Wir haben gezaubert

Help Ded Moroz find the way
Помоги Деду Морозу найти дорогу
Helft Väterchen Frost, den Weg zu finden

He lost his glasses. The kids guide him by voice: left, right, stop, jump!
Он потерял очки. Дети ведут его голосом: налево, направо, стоп, прыгай!
Er hat seine Brille verloren. Die Kinder führen ihn mit der Stimme: links, rechts, stopp, spring!

He needs me
Я ему нужен
Er braucht mich

Little Ded Moroz
Маленький Дед Мороз
Kleines Väterchen Frost

A kid puts on his hat, shows any move and everybody has to repeat it
Ребёнок надевает его шапку, показывает любое движение, и все повторяют
Ein Kind setzt seine Mütze auf, zeigt eine Bewegung und alle machen sie nach

Everyone listens to me
Все меня слушают
Alle hören auf mich

Dance like a...
Танцуй как...
Tanz wie...

A bear, a robot, a penguin, Ded Moroz with a sore back. The kids call the next one
Медведь, робот, пингвин, Дед Мороз с больной спиной. Следующего придумывают дети
Ein Bär, ein Roboter, ein Pinguin, Väterchen Frost mit Rückenschmerzen. Die Kinder rufen, was als Nächstes kommt

Free and funny
Свободно и весело
Frei und lustig

Rock paper scissors train
Паровоз «камень, ножницы, бумага»
Schere-Stein-Papier-Zug

Play in pairs, then join the train behind the winner until there is one long train
Играют в парах, потом встают за победителем, пока не получится один длинный паровоз
Immer zwei spielen, dann hängt man sich hinten an, bis es ein langer Zug ist

We are one train
Мы один паровоз
Wir sind ein Zug

Snowman from a student
Снеговик из студента
Schneemann aus einem Studenten

Everyone wraps 2 students in toilet paper, a scarf and a hat
Все заматывают 2 студентов в туалетную бумагу, шарф и шапку
Alle wickeln 2 Studierende in Toilettenpapier, Schal und Mütze ein

I can be silly here
Здесь можно дурачиться
Hier darf ich albern sein

Balloons do not touch the floor
Шарики не касаются пола
Die Ballons berühren nie den Boden

25 balloons, one group and one song to keep all of them in the air
25 шариков, одна команда и одна песня, и все шарики держим в воздухе
25 Ballons, eine Gruppe und ein Lied lang alle in der Luft halten

We did it together
Мы сделали это вместе
Wir haben es zusammen geschafft

Snail hug
Объятие улиткой
Schneckenumarmung

One line holds hands and rolls up like a snail into a huge warm hug
Все держатся за руки и сворачиваются улиткой в одно большое тёплое объятие
Alle halten sich an den Händen und rollen sich wie eine Schnecke zu einer großen warmen Umarmung ein

I belong here
Я здесь свой
Ich gehöre dazu

Quiet minute with lights
Тихая минута с огоньками
Stille Minute mit Lichtern

Only the tree and phone lights are on. Think of one good thing from this year
Горят только ёлка и фонарики телефонов. Вспоминаем одно хорошее событие этого года
Nur der Baum und die Handylichter leuchten. Denk an eine gute Sache aus diesem Jahr

Warm and safe
Тепло и спокойно
Warm und geborgen

Soap bubble snow
Снег из мыльных пузырей
Schnee aus Seifenblasen

Soft music, and students blow bubbles from all sides
Тихая музыка, и студенты со всех сторон пускают пузыри
Leise Musik, und die Studierenden pusten von allen Seiten Seifenblasen

Magic
Волшебство
Magie

Snow at the last second
Снег в последнюю секунду
Schnee in der letzten Sekunde

Count from 10 to 1, throw paper snow and hug the people near You
Считаем от 10 до 1, бросаем бумажный снег и обнимаем тех, кто рядом
Von 10 bis 1 zählen, Papierschnee werfen und die Menschen neben sich umarmen

The moment I remember
Момент, который я запомню
Der Moment, an den ich mich erinnere

In every gift bag
В каждом пакете
In jeder Geschenktüte

1 book of fairy tales
1 книга сказок
1 Märchenbuch

1 colouring book and 1 album
1 раскраска и 1 альбом
1 Malbuch und 1 Zeichenblock

1 puzzle
1 пазл
1 Puzzle

1 toy for the New Year tree
1 ёлочная игрушка
1 Anhänger für den Neujahrsbaum

1 reindeer headband
1 ободок с оленьими рогами
1 Haarreif mit Geweih

<strong>And even more gifts:</strong> Kaken eje and her team also shared their own gifts with everyone. That was awesome too!
<strong>И ещё подарки:</strong> Какен эже и её команда тоже подарили всем свои подарки. Это было очень круто!
<strong>Und noch mehr Geschenke:</strong> Kaken eje und ihr Team haben allen auch eigene Geschenke gegeben. Das war auch großartig!

We also have dresses and shirts for Kaken eje, and we will bring them to her soon.
Ещё у нас есть платья и рубашки для Какен эже, скоро мы их ей привезём.
Wir haben auch noch Kleider und Hemden für Kaken eje und bringen sie ihr bald.

Who did what
Кто что делал
Wer was gemacht hat

<strong>Aruzhan</strong>: the lead and heart of the event, Snegurochka
<strong>Аружан</strong>: главная и душа праздника, Снегурочка
<strong>Aruzhan</strong>: Leitung und Herz des Festes, Snegurotschka

<strong>Arisbek</strong>: Ded Moroz
<strong>Арисбек</strong>: Дед Мороз
<strong>Arisbek</strong>: Väterchen Frost

<strong>Aynazik</strong>: our host in Kyrgyz
<strong>Айназик</strong>: наша ведущая на кыргызском
<strong>Aynazik</strong>: unsere Moderatorin auf Kirgisisch

<strong>Gamzat</strong>, <strong>Zhanbol</strong>, <strong>Arsen</strong>, <strong>Daniil</strong>, <strong>Aidai</strong>, <strong>Yosimin</strong> and more students: the bus, the music, the hall and the kids
<strong>Гамзат</strong>, <strong>Жанбол</strong>, <strong>Арсен</strong>, <strong>Даниил</strong>, <strong>Айдай</strong>, <strong>Йосимин</strong> и другие студенты: автобус, музыка, зал и дети
<strong>Gamzat</strong>, <strong>Zhanbol</strong>, <strong>Arsen</strong>, <strong>Daniil</strong>, <strong>Aidai</strong>, <strong>Yosimin</strong> und weitere Studierende: der Bus, die Musik, der Saal und die Kinder

<strong>Manu</strong>: the bus, pizza, gift bags and envelopes
<strong>Ману</strong>: автобус, пицца, подарки и конверты
<strong>Manu</strong>: der Bus, die Pizza, die Geschenktüten und die Umschläge

What it cost
Сколько это стоило
Was es gekostet hat

Envelopes for the parents
Конверты для родителей
Umschläge für die Eltern

25 x 1,000
25 x 1,000
25 x 1,000

Gift bags
Пакеты с подарками
Geschenktüten

8 payments: 11,625 + 5,000 + 2,750 + 1,500 + 1,450 + 652 + 300 + 70
8 платежей: 11,625 + 5,000 + 2,750 + 1,500 + 1,450 + 652 + 300 + 70
8 Zahlungen: 11,625 + 5,000 + 2,750 + 1,500 + 1,450 + 652 + 300 + 70

Sweets and small things
Сладости и мелочи
Süßigkeiten und Kleinigkeiten

4 payments: 7,964.14 + 4,155 + 540 + 350
4 платежа: 7,964.14 + 4,155 + 540 + 350
4 Zahlungen: 7,964.14 + 4,155 + 540 + 350

Total for the kids
Всего на детей
Insgesamt für die Kinder

UCA covered the pizza and drinks, the buses, the hall and the sound.
Пиццу и напитки, автобусы, зал и звук оплатил УЦА.
Pizza und Getränke, die Busse, den Saal und den Ton hat die UCA übernommen.

We do not publish the names of the kids, the families or private donors. Questions:
Мы не публикуем имена детей, семей и частных жертвователей. Вопросы:
Namen von Kindern, Familien und privaten Spendern veröffentlichen wir nicht. Fragen:

New Year help for 17 families
Новогодняя помощь 17 семьям
Neujahrshilfe für 17 Familien

Food for 16 families and medicine for 1, December 19 to 23, 2026: every bag, every payment and the photos.
Продукты для 16 семей и лекарства для 1, с 19 по 23 декабря 2026 года: каждый пакет, каждый платёж и фото.
Lebensmittel für 16 Familien und Medikamente für 1, vom 19. bis 23. Dezember 2026: jede Tüte, jede Zahlung und die Fotos.

From December 19 to 23, 2026 we brought food to 16 families in need and helped 1 more family with medicine. More than 74 people live in these families.
С 19 по 23 декабря 2026 года мы привезли продукты 16 семьям, которым сейчас трудно, и помогли ещё 1 семье с лекарствами. В этих семьях больше 74 человек.
Vom 19. bis 23. Dezember 2026 haben wir 16 Familien in Not Lebensmittel gebracht und 1 weiteren Familie mit Medikamenten geholfen. In diesen Familien leben mehr als 74 Menschen.

Some of the families and the packed car. We put stickers on the faces, because these are the private lives of real people.
Некоторые из этих семей и загруженная машина. Мы закрыли лица стикерами, потому что это личная жизнь реальных людей.
Einige der Familien und das volle Auto. Die Gesichter haben wir mit Stickern verdeckt, denn das ist das Privatleben echter Menschen.

How it went
Как это было
Wie es lief

<strong>December 19.</strong> We bought and packed the first 5 food bags at the Globus store in Naryn and took them to the families.
<strong>19 декабря.</strong> Мы купили и собрали первые 5 пакетов с продуктами в магазине «Глобус» в Нарыне и отвезли их семьям.
<strong>19. Dezember.</strong> Wir haben im Globus-Markt in Naryn die ersten 5 Lebensmitteltüten gekauft, gepackt und zu den Familien gebracht.

<strong>December 20.</strong> We bought food for 11 more bags and a lot of extra flour, and drove to homes in Naryn, in Alysh and in a village 40 to 45 km away.
<strong>20 декабря.</strong> Мы купили продукты ещё на 11 пакетов и много муки и поехали по домам в Нарыне, в Алыше и в селе в 40 или 45 км от города.
<strong>20. Dezember.</strong> Wir haben Lebensmittel für 11 weitere Tüten und viel zusätzliches Mehl gekauft und sind zu Familien in Naryn, in Alysch und in einem Dorf 40 bis 45 km entfernt gefahren.

<strong>December 21 to 23.</strong> We handed over the last food bags. On December 22 we sent 3,000 KGS (34 USD) to 1 family for medicine.
<strong>С 21 по 23 декабря.</strong> Мы передали последние пакеты. 22 декабря мы отправили 1 семье 3,000 сомов (34 USD) на лекарства.
<strong>21. bis 23. Dezember.</strong> Wir haben die letzten Tüten übergeben. Am 22. Dezember haben wir 1 Familie 3,000 KGS (34 USD) für Medikamente geschickt.

What each family got
Что получила каждая семья
Was jede Familie bekommen hat

No names here, only numbers. Bigger families mostly got bigger bags. The KGS for each family is our estimate from what was in the bag, the total is exact.
Здесь нет имён, только цифры. Большие семьи чаще получали большие пакеты. Сумма на каждую семью это наша оценка по содержимому пакета, а общая сумма точная.
Hier stehen keine Namen, nur Zahlen. Größere Familien haben meistens größere Tüten bekommen. Der Betrag pro Familie ist unsere Schätzung nach dem Inhalt der Tüte, die Gesamtsumme ist genau.

Family
Семья
Familie

People
Человек
Personen

Flour, kg
Мука, кг
Mehl, kg

Oil, litres
Масло, л
Öl, Liter

Sugar, kg
Сахар, кг
Zucker, kg

Pasta, kg
Макароны, кг
Nudeln, kg

Also in the bag
Ещё в пакете
Auch in der Tüte

KGS, about
Сомов, около
KGS, etwa

tea, washing powder, salt, soap
чай, стиральный порошок, соль, мыло
Tee, Waschpulver, Salz, Seife

buckwheat, semolina, cookies, sweets, peanuts, toilet paper, salt, soap
гречка, манка, печенье, сладости, арахис, туалетная бумага, соль, мыло
Buchweizen, Grieß, Kekse, Süßigkeiten, Erdnüsse, Toilettenpapier, Salz, Seife

unknown
неизвестно
unbekannt

money for medicine
деньги на лекарства
Geld für Medikamente

Total
Всего
Gesamt

Every payment
Каждый платёж
Jede Zahlung

Most of the food is from the Globus store in Naryn, and the rest is from different places. Aruzhan, Manu, Kairat and his friend bought it and took it to the families. Dates and amounts are from the bank statement.
Большая часть продуктов из магазина «Глобус» в Нарыне, остальное из разных мест. Аружан, Ману, Кайрат и его друг купили их и отвезли семьям. Даты и суммы взяты из банковской выписки.
Die meisten Lebensmittel sind aus dem Globus-Markt in Naryn, der Rest von verschiedenen Orten. Aruzhan, Manu, Kairat und sein Freund haben sie gekauft und zu den Familien gebracht. Daten und Beträge stammen aus dem Kontoauszug.

Food for the first 5 bags
Продукты на первые 5 пакетов
Lebensmittel für die ersten 5 Tüten

Food for 11 bags
Продукты на 11 пакетов
Lebensmittel für 11 Tüten

More flour
Ещё мука
Mehr Mehl

Total for the families
Всего на семьи
Insgesamt für die Familien

Petrol for the deliveries (4,074 KGS, 47 USD) was donated by our own team. Nobody else's donation was used for it.
Бензин для доставки (4,074 сома, 47 USD) оплатила наша команда как своё пожертвование. Чужие пожертвования на это не тратили.
Das Benzin für die Fahrten (4,074 KGS, 47 USD) hat unser eigenes Team gespendet. Dafür wurde keine andere Spende benutzt.

How we got ready
Как мы готовились
Wie wir uns vorbereitet haben

The shops, the presents, the costumes and a beard made by hand.
Магазины, подарки, костюмы и борода, сделанная вручную.
Die Läden, die Geschenke, die Kostüme und ein selbst gemachter Bart.

The presents from the market in Bishkek
Подарки с рынка в Бишкеке
Die Geschenke vom Markt in Bischkek

3D puzzles
3D пазлы
3D-Puzzles

Choosing the headbands
Выбираем ободки
Wir suchen die Haarreifen aus

The New Year shop
Новогодний магазин
Der Neujahrsladen

Inside the gift bags
Что внутри пакетов
In den Geschenktüten

The gift bags are ready
Пакеты с подарками готовы
Die Geschenktüten sind fertig

Ded Moroz with the gift bags
Дед Мороз с подарками
Väterchen Frost mit den Geschenktüten

A beard made by hand
Борода, сделанная вручную
Ein selbst gemachter Bart

Snegurochka and Ded Moroz in the lift
Снегурочка и Дед Мороз в лифте
Snegurotschka und Väterchen Frost im Aufzug

Bringing the food
Везём продукты
Wir bringen die Lebensmittel

The shopping
Покупки
Der Einkauf

Flour, oil, sugar, pasta and more for 16 families.
Мука, масло, сахар, макароны и другое для 16 семей.
Mehl, Öl, Zucker, Nudeln und mehr für 16 Familien.

Packing at the Globus store
Собираем пакеты в «Глобусе»
Wir packen im Globus-Markt

Flour, oil and full bags
Мука, масло и полные пакеты
Mehl, Öl und volle Tüten

Food for the bags
Продукты для пакетов
Lebensmittel für die Tüten

Three full carts
Три полные тележки
Drei volle Einkaufswagen

USD amounts are rounded. 1 USD = 87.41 KGS, the rate we got on December 17, 2026.
Суммы в USD округлены. 1 USD = 87.41 сома, по этому курсу мы получили деньги 17 декабря 2026 года.
Die Beträge in USD sind gerundet. 1 USD = 87.41 KGS, das war unser Kurs am 17. Dezember 2026.

about 1,492 USD
около 1,492 USD
etwa 1,492 USD

<strong>130,444.28 KGS (1,492 USD)</strong>
<strong>130,444.28 сома (1,492 USD)</strong>
<strong>130,444.28 KGS (1,492 USD)</strong>

Thank You, UCA!
Спасибо, УЦА!
Danke, UCA!

Without the whole UCA staff this day would not have been so amazing. Thank You to <strong>the kitchen</strong>, <strong>operations</strong> and administration, <strong>the registrar</strong>, Student Affairs, the School of Arts and Sciences, security, the drivers, IT and everyone else who helped us.
Без сотрудников УЦА этот день не был бы таким чудесным. Спасибо <strong>кухне</strong>, <strong>операционному отделу</strong> и администрации, <strong>офису регистратора</strong>, отделу по работе со студентами, Школе искусств и наук, охране, водителям, отделу IT и всем, кто нам помогал.
Ohne alle Mitarbeitenden der UCA wäre dieser Tag nicht so wunderbar geworden. Danke an <strong>die Küche</strong>, <strong>den Betrieb</strong> und die Verwaltung, <strong>das Registrar-Büro</strong>, Student Affairs, die School of Arts and Sciences, den Sicherheitsdienst, die Fahrer, die IT und alle anderen, die uns geholfen haben.

A special Thank You to the <strong>Advancement and Public Affairs (APA) Department</strong> and its Naryn campus representative. They connect UCA students with the local community and helped make this initiative possible.
Отдельное спасибо <strong>отделу развития и связей с общественностью (APA)</strong> и его представителю в кампусе в Нарыне. Отдел связывает студентов УЦА с местными жителями и помог этой инициативе состояться.
Ein besonderer Dank geht an die <strong>Abteilung für Förderung und Öffentlichkeitsarbeit (APA)</strong> und ihre Vertretung auf dem Campus in Naryn. Sie verbindet die Studierenden der UCA mit den Menschen vor Ort und hat diese Initiative mit möglich gemacht.

The pizza and drinks, the hall, the buses, the tables and plates, the sound: all of this was UCA.
Пицца и напитки, зал, автобусы, столы и посуда, звук: всё это УЦА.
Pizza und Getränke, der Saal, die Busse, Tische und Geschirr, der Ton: All das kam von der UCA.

<strong>UCA staff</strong>: the kitchen, operations, the registrar, Advancement and Public Affairs (APA), security, the drivers and IT. Thank You!
<strong>Сотрудники УЦА</strong>: кухня, операционный отдел, офис регистратора, отдел развития и связей с общественностью (APA), охрана, водители и IT. Спасибо!
<strong>Mitarbeitende der UCA</strong>: Küche, Betrieb, Registrar-Büro, Förderung und Öffentlichkeitsarbeit (APA), Sicherheitsdienst, Fahrer und IT. Danke!
"""
BLOCKS = [b.split("\n") for b in TEXT.strip().split("\n\n")]
for b in BLOCKS:
    assert len(b) == 3, f"needs English, Russian and German: {b}"
WORDS = {"ru": {b[0]: b[1] for b in BLOCKS}, "de": {b[0]: b[2] for b in BLOCKS}}
RULES = {  # short texts that differ only in their numbers
    "ru": [(r"([+−]?\s?[\d,.]+) KGS", r"\1 сома"), (r"about ([\d,.]+)", r"около \1"), (r"(\d+) kg", r"\1 кг"), (r"Dec&nbsp;(\d+)(, \d\d:\d\d|)", r"\1&nbsp;дек.\2"),
           (r"KGS", "сомов"), (r"(<strong>)([\d,.]+) KGS(</strong>)", r"\1\2 сома\3"),
           (r"The New Year celebration for the kids at UCA, photo (\d+)", r"Новогодний праздник для детей в УЦА, фото \1"), (r"New Year help for the families, photo (\d+)", r"Новогодняя помощь семьям, фото \1"),
           (r"Getting ready for the celebration, photo (\d+)", r"Готовимся к празднику, фото \1"), (r"Food shopping for the families, photo (\d+)", r"Покупаем продукты для семей, фото \1")],
    "de": [(r"([+−]?\s?[\d,.]+) KGS", r"\1 KGS"), (r"about ([\d,.]+)", r"etwa \1"), (r"(\d+) kg", r"\1 kg"), (r"Dec&nbsp;(\d+)(, \d\d:\d\d|)", r"\1.&nbsp;Dez.\2"),
           (r"KGS", "KGS"), (r"(<strong>)([\d,.]+) KGS(</strong>)", r"\1\2 KGS\3"),
           (r"The New Year celebration for the kids at UCA, photo (\d+)", r"Das Neujahrsfest für die Kinder an der UCA, Foto \1"), (r"New Year help for the families, photo (\d+)", r"Neujahrshilfe für die Familien, Foto \1"),
           (r"Getting ready for the celebration, photo (\d+)", r"Vorbereitung auf das Fest, Foto \1"), (r"Food shopping for the families, photo (\d+)", r"Einkauf für die Familien, Foto \1")]}
ANY = r'((?:<a [^>]*>)?AGENTS\.inc(?:</a>)?(?: \(\d+ USD\))?|\d+ USD \+ \d+ USD|−?[\d,]+ USD)'  # the same in every language
missing = set()

def number(m, lang):
    a, _, b = m[0].partition(".")
    return a.replace(",", {"ru": "\u00a0", "de": "."}[lang]) + ("," + b if b else "")

def say(text, lang):
    k = " ".join(text.split())
    if re.search("[A-Za-z]", re.sub(r"<[^>]*>|&nbsp;", "", k)) and not re.fullmatch(ANY, k):
        for a, b in RULES[lang]:
            if re.fullmatch(a, k):
                k = re.sub(a, b, k)
                break
        else:
            if k not in WORDS[lang]:
                missing.add(k)
            k = WORDS[lang].get(k, k)
    k = re.sub(r"\d{1,3}(?:,\d{3})+(?:\.\d\d)?(?!\d)|\d+\.\d\d(?!\d)", lambda m: number(m, lang), k)
    return re.match(r"\s*", text)[0] + k + re.search(r"\s*$", text)[0]

BLOCK = re.compile(r"(<style.*?</style>|<!--.*?-->|<(?!/?(?:strong|a|br)\b)[^>]*>)", re.S)
LINK = re.compile(r"(\s*<a [^>]*>)([^<]*)(</a>\s*)")

def switch(page, lang):
    names = {"en": "English", "ru": "Русский", "de": "Deutsch"}
    return '<nav class="langs">' + "".join(f'<b lang="{x}">{names[x]}</b>' if x == lang else f'<a href="{name(page, x)}" lang="{x}" hreflang="{x}">{names[x]}</a>' for x in names) + "</nav>"

def translate(page, source, lang):
    head, body = source.split("<body>")
    head = head.replace('lang="en"', f'lang="{lang}"')
    head = re.sub(r"(<title>)(.*?)(</title>)", lambda m: m[1] + say(m[2], lang) + m[3], head)
    head = re.sub(r'((?:name="description"|property="og:title"|property="og:description") content=")(.*?)(")', lambda m: m[1] + say(m[2], lang) + m[3], head)
    head = re.sub(r'(property="og:url" content=")[^"]*', lambda m: m[1] + SITE + name(page, lang), head)
    out = []
    for part in BLOCK.split(body):
        if BLOCK.fullmatch(part):
            part = re.sub(r'(\b(?:alt|aria-label)=")([^"]+)(")', lambda m: m[1] + say(m[2], lang) + m[3], part)
        elif part.strip():
            one = LINK.fullmatch(part)
            part = one[1] + say(one[2], lang) + one[3] if one else say(part, lang)
        out.append(part)
    body = "".join(out)
    body = body.replace('href="/"', f'href="{name("index.html", lang)}"')
    for p in PAGES[1:]:
        body = body.replace(f'href="{p}"', f'href="{name(p, lang)}"')
    return head + "<body>" + body

done = {}
for page in PAGES:
    text = (here / page).read_text()
    text = re.sub(r'\n<nav class="langs">.*?</nav>', "", text)
    text = re.sub(r'\n<link rel="alternate"[^>]*>', "", text)
    links = "".join(f'\n<link rel="alternate" hreflang="{x}" href="{SITE}{"" if (page, x) == ("index.html", "en") else name(page, x)}">' for x in ("en", "ru", "de"))
    text = text.replace('\n<link rel="stylesheet"', links + '\n<link rel="stylesheet"', 1)
    for lang in ("en", "ru", "de"):
        t = text if lang == "en" else translate(page, text, lang)
        done[name(page, lang)] = t.replace("<body>", "<body>\n" + switch(page, lang), 1)
if missing:
    sys.exit("No translation for:\n" + "\n".join(sorted(missing)))
for f, t in done.items():
    (here / f).write_text(t)
print("ok:", ", ".join(done))

# -*- coding: utf-8 -*-
# Redaktionelle Inhalte: Themenbeschreibungen und Ratgeber-Beiträge.
# Keine Gedankenstriche verwenden.

# id: (Überschriftsbegriff, was man dort erlebt, Tipp für den Einstieg, Frage, Antwort)
CATINFO = {
 'sport': ('Sport und Fitness',
  'Hier finden sich Laufgruppen, Freizeitteams und offene Trainingstreffs, bei denen es um gemeinsame Bewegung geht und nicht um Leistung. Viele Gruppen sind ausdrücklich für Anfänger gedacht und treffen sich zu festen Zeiten im Park oder an einem Treffpunkt.',
  'Schau dir zuerst Treffzeit und Treffpunkt an und komm einfach beim nächsten Termin vorbei. Meist reicht normale Sportkleidung, angemeldet wird oft erst später oder gar nicht.',
  'Muss ich fit sein, um mitzumachen?',
  'Nein. Die meisten offenen Gruppen sind auf unterschiedliche Level eingestellt, oft gibt es mehrere Tempogruppen. Frag im Zweifel kurz vorab, welches Tempo üblich ist.'),
 'outdoor': ('Outdoor und Natur',
  'Dazu zählen Wandergruppen, Klettertreffs, Kanu- und Radtouren, Wintersport und Naturgruppen. Die Touren sind meist gemeinschaftlich organisiert, und viele Gruppen bieten Einsteigerrunden an.',
  'Prüfe bei der Gruppe, ob eine Tour für Anfänger gekennzeichnet ist, und frag nach Ausrüstung. Bei Bergtouren und Klettern solltest du dich über Erfahrung und Sicherheit vorab informieren.',
  'Brauche ich eine eigene Ausrüstung?',
  'Für Wanderungen reichen feste Schuhe und Wetterkleidung. Bei Klettern, Kanu oder Wintersport kann Ausrüstung oft geliehen werden. Die Gruppe sagt dir in der Regel vorab, was du brauchst.'),
 'wellbeing': ('Wellbeing',
  'Hier geht es um Entspannung, Achtsamkeit, Yoga, Atemtreffs oder gemeinsames Eisbaden, also darum, sich in Gesellschaft Zeit für sich zu nehmen. Die Gruppen sind meist klein und wenig leistungsorientiert.',
  'Probiere zuerst ein offenes oder kostenloses Treffen aus, bevor du dich bindest. Ein Schnuppertermin zeigt schnell, ob die Stimmung zu dir passt.',
  'Sind solche Gruppen etwas für Anfänger?',
  'Ja, die meisten Treffen setzen keine Vorkenntnisse voraus. Sag vorab Bescheid, wenn du Einschränkungen hast, dann kann die Gruppe darauf eingehen.'),
 'tanz': ('Tanz',
  'Von Swing und Lindy Hop über Salsa bis zu Contact Improvisation: Tanzgruppen und Vereine laden oft zu offenen Abenden ein, bei denen man ohne feste Partnerin oder festen Partner mittanzen kann.',
  'Frag, ob es einen Einsteigerteil oder einen Workshop vor der Tanzfläche gibt. Viele Abende beginnen mit einer kurzen Einführung für Neue.',
  'Brauche ich einen Tanzpartner?',
  'Meistens nicht. Bei offenen Tanzabenden wird häufig gewechselt, und neue Gesichter sind ausdrücklich willkommen.'),
 'musik': ('Musik und Chor',
  'Offene Chöre, Bandbörsen, Orchester und Jam-Treffs: Hier machst du Musik gemeinsam, vom lockeren Mitsingen bis zum regelmäßigen Proben für Auftritte.',
  'Frag nach einer Schnupperprobe. Viele Chöre und Gruppen lassen dich zwei bis drei Termine unverbindlich mitmachen, bevor du dich entscheidest.',
  'Muss ich ein Instrument spielen oder Noten lesen können?',
  'Bei vielen Chören und Mitmachformaten nicht. Bei Orchestern und Bands hilft Spielerfahrung, aber auch dort gibt es Gruppen für Wiedereinsteiger.'),
 'kunst': ('Kunst und Handwerk',
  'Zeichentreffs, Malgruppen, Strick- und Handarbeitsrunden, Schreibwerkstätten und Maker-Gruppen. Hier entsteht etwas gemeinsam, und der Austausch über das Machen steht im Vordergrund.',
  'Bring zum ersten Mal einfach ein Skizzenbuch oder dein aktuelles Projekt mit. Material wird oft geteilt, und niemand erwartet Können.',
  'Muss ich schon gut zeichnen oder basteln können?',
  'Nein. Die meisten Gruppen sind für alle Level offen, und es geht um die Freude am Machen und den Austausch.'),
 'foto': ('Foto und Film',
  'Fotowalks, Fotoclubs, Filmstammtische und Kurzfilm-Treffen: Du lernst voneinander, bekommst Feedback und entdeckst neue Ecken der Stadt.',
  'Komm mit der Kamera, die du hast, auch das Smartphone ist bei vielen Walks willkommen. Frag nach, ob es ein Thema oder eine Route gibt.',
  'Brauche ich eine teure Kamera?',
  'Nein. Bei vielen Treffs geht es um den Blick und das Motiv, nicht um die Ausrüstung.'),
 'spiele': ('Brett- und Rollenspiele',
  'Spieleabende, Pen-and-Paper-Runden, Tabletop, Schach und Quizabende: Hier sitzt man zusammen am Tisch. Viele Treffen haben einen offenen Charakter, und Spiele werden gestellt oder erklärt.',
  'Sag beim Ankommen, dass du neu bist. Die meisten Gruppen erklären dir gern ein Spiel oder setzen dich an einen Einsteigertisch.',
  'Muss ich die Regeln schon kennen?',
  'Nein. Gerade offene Spieleabende leben davon, dass Neue mitspielen, und es gibt meistens jemanden, der erklärt.'),
 'gaming': ('Gaming und E-Sport',
  'Hier treffen sich Spielerinnen und Spieler für Videospiele, Turniere und E-Sport, ob im Verein, an der Hochschule oder in Gruppen, die sich vor Ort verabreden.',
  'Schau, welche Spiele und Level gespielt werden, und fang mit einem offenen Treffen oder Einsteigerturnier an.',
  'Gibt es auch Gruppen ohne Wettkampf?',
  'Ja. Neben Turnierteams gibt es lockere Spieltreffs, Retro-Abende und Entwickler-Meetups, bei denen der Spaß im Mittelpunkt steht.'),
 'lernen': ('Bücher und Lernen',
  'Buchclubs, Lesetreffs, Vortragsabende und Lerngruppen: Wer gern liest, diskutiert oder dazulernt, findet hier Gleichgesinnte, mit festen Terminen oder ganz locker.',
  'Viele Buchclubs legen das nächste Buch vorab fest. Schau, ob du ohne Vorbereitung reinschnuppern kannst, bei Silent Book Clubs liest jeder sein eigenes Buch.',
  'Muss ich das Buch vorher gelesen haben?',
  'Bei klassischen Buchclubs ist das üblich, bei Leserunden wie dem Silent Book Club nicht. Die Gruppenbeschreibung nennt meist das Format.'),
 'sprachen': ('Sprachen und Austausch',
  'Sprachcafés, Tandem-Treffs und Stammtische: Hier übst du eine Sprache im Gespräch und lernst Menschen aus aller Welt kennen. Viele Treffen finden in Cafés oder Bars statt.',
  'Wähle einen Abend mit deiner Zielsprache und komm ohne Druck. Es geht ums Sprechen und nicht um Perfektion.',
  'Welches Sprachniveau brauche ich?',
  'Die meisten Sprachtreffs sind für alle Niveaus offen. Einsteiger sind willkommen, oft gibt es Tische für verschiedene Stufen.'),
 'essen': ('Essen und Trinken',
  'Kochclubs, Slow-Food-Gruppen, Supper-Clubs und Genusstreffs: Gemeinsam kochen und essen verbindet, und viele Runden sind offen für Neue.',
  'Frag nach Kostenbeteiligung und Allergien und bring bei gemeinsamen Koch-Abenden Neugier mit. Oft reicht eine kurze Anmeldung.',
  'Was kostet die Teilnahme?',
  'Das ist unterschiedlich. Manche Treffen sind kostenlos, bei anderen teilt man die Zutaten. Die Gruppe nennt das vorab.'),
 'business': ('Business und Karriere',
  'Rhetorikclubs, Gründerstammtische, Service-Clubs und Netzwerke für den Berufsalltag. Hier geht es um Austausch, Feedback und neue Kontakte außerhalb der eigenen Firma.',
  'Besuche zuerst als Gast. Viele Clubs erlauben ein bis zwei Termine zum Kennenlernen, bevor eine Mitgliedschaft Thema wird.',
  'Ist eine Mitgliedschaft nötig?',
  'Gäste sind bei den meisten Treffen willkommen. Eine Mitgliedschaft ist dann eine spätere Entscheidung und oft mit einem Beitrag verbunden.'),
 'tech': ('Tech und Code',
  'Hackerspaces, Programmier-Stammtische, User Groups und Open-Source-Treffs: Hier tauschen sich Menschen über Technik aus, bauen gemeinsam Projekte und teilen Wissen.',
  'Die meisten Treffen haben offene Abende oder Vortragsformate. Komm mit deiner Frage oder deinem Projekt, Vorkenntnisse sind oft nicht nötig.',
  'Muss ich programmieren können?',
  'Nicht immer. Viele Treffs richten sich an Einsteiger, und in Hackerspaces gibt es auch Elektronik, Handwerk und Netzpolitik.'),
 'leute': ('Neue Leute',
  'Stammtische, Neu-in-der-Stadt-Treffs und offene Gruppen, bei denen das Kennenlernen im Mittelpunkt steht. Genau richtig, wenn du neu in der Stadt bist oder dein Umfeld erweitern möchtest.',
  'Such dir ein Format, das zu dir passt, etwa einen Spaziergang, einen Spieleabend oder einen Stammtisch, und geh mehrmals hin. Beim zweiten und dritten Mal wird es deutlich leichter.',
  'Wie lerne ich dort wirklich Leute kennen?',
  'Komm regelmäßig. Wer mehrfach auftaucht, kommt ins Gespräch, und aus Gesichtern werden Bekanntschaften.'),
 'queer': ('Queer',
  'Queere Stammtische, Sportgruppen, Chöre und Vereine: Räume, in denen du dich ohne Erklärungen zugehörig fühlen kannst. Viele Gruppen sind offen für alle, die respektvoll mitmachen.',
  'Lies die Beschreibung der Gruppe, oft steht dort, für wen sie gedacht ist. Bei Unsicherheit hilft eine kurze Nachricht vorab.',
  'Sind die Gruppen für alle offen?',
  'Das hängt von der Gruppe ab. Manche richten sich an bestimmte Gruppen, andere sind für alle offen. Die Beschreibung oder eine kurze Nachfrage klärt das.'),
 'frauen': ('Frauen',
  'Netzwerke, Stammtische und Gruppen, die Frauen in den Mittelpunkt stellen, ob beruflich, sportlich oder zum Austausch. Viele sind ein geschützter Rahmen für offene Gespräche.',
  'Schau nach, ob ein Treffen offen für Gäste ist. Viele Netzwerke laden zum Kennenlernen ein, bevor eine feste Teilnahme Thema wird.',
  'Für wen sind die Gruppen gedacht?',
  'Das steht in der jeweiligen Beschreibung. Manche Gruppen sind ausschließlich für Frauen, andere offen für alle Geschlechter.'),
 'familie': ('Eltern und Familie',
  'Eltern-Kind-Treffs, Familiennetzwerke und Nachbarschaftsgruppen: Hier findest du Austausch, Spielpartner für die Kinder und Menschen in einer ähnlichen Lebensphase.',
  'Viele Treffen haben feste Wochentage. Komm einfach vorbei oder schreib kurz vorab, besonders bei kleinen Gruppen.',
  'Ab welchem Alter der Kinder sind die Treffs geeignet?',
  'Das unterscheidet sich je nach Gruppe, von Krabbelgruppen bis zu Familientreffs mit größeren Kindern. Die Beschreibung nennt meist die Altersspanne.'),
 'tiere': ('Tiere',
  'Hundegruppen, Tierschutz-Ehrenamt, Vogelkunde und Aquaristik: Wer Tiere mag, findet hier Gleichgesinnte zum Austausch, Gassigehen oder Mitanpacken.',
  'Frag bei Ehrenamtsgruppen nach einem Schnuppertermin. Für gemeinsame Hundespaziergänge ist ein sozialverträglicher Hund hilfreich.',
  'Kann ich auch ohne eigenes Tier mitmachen?',
  'Bei Ehrenamtsgruppen und Naturgruppen ja. Bei Hundetreffs sind meist Halter gemeint, die Beschreibung klärt das.'),
 'mobil': ('Mobilität und Rad',
  'Critical Mass, Radgruppen, Initiativen für bessere Radwege und Oldtimer-Clubs: Hier geht es um Bewegung auf zwei und mehr Rädern, oft mit einem Engagement für die Stadt.',
  'Bei Radtouren und der Critical Mass reicht ein verkehrssicheres Rad. Schau nach Treffpunkt und Zeit, die Touren sind meist regelmäßig.',
  'Wie funktioniert die Critical Mass?',
  'Radfahrende treffen sich zu einer gemeinsamen Fahrt durch die Stadt, meist am letzten Freitag im Monat. Du brauchst keine Anmeldung, nur ein Rad und den Treffpunkt.'),
 'reisen': ('Reisen',
  'Reise-Stammtische, Backpacker-Treffs und Gruppen, die Touren und Ausflüge planen. Hier tauscht man Tipps aus und findet Mitreisende.',
  'Starte mit einem Stammtisch, bevor du gemeinsam verreist. So lernst du die Leute kennen und merkst, ob der Reisestil passt.',
  'Reise ich dann in der Gruppe?',
  'Nicht unbedingt. Viele Treffs sind reine Austauschabende, gemeinsame Reisen entstehen daraus auf freiwilliger Basis.'),
 'engagement': ('Umwelt und Engagement',
  'Fridays for Future, Parents for Future, Repair Cafés, Gemeinschaftsgärten und Nachbarschaftsinitiativen: Hier packt man gemeinsam an und verändert etwas in der Stadt.',
  'Die meisten Gruppen freuen sich über Neue und haben Einsteigertermine. Komm zu einem offenen Treffen und frag, wo gerade Hilfe gebraucht wird.',
  'Wie viel Zeit muss ich mitbringen?',
  'So viel, wie du möchtest. Viele Initiativen leben von Menschen, die mal eine Stunde, mal einen Nachmittag helfen.'),
 'studium': ('Studium',
  'Hochschulgruppen, studentische Initiativen und Netzwerke: Hier lernst du Mitstudierende über das Fach hinaus kennen und kannst eigene Projekte anstoßen.',
  'Informiere dich zu Semesterbeginn, dann stellen sich viele Gruppen vor. Frag bei den Treffen, ob du als Gast mitmachen kannst.',
  'Muss ich an der Hochschule eingeschrieben sein?',
  'Bei vielen Hochschulgruppen ja, bei anderen sind Gäste willkommen. Die Beschreibung oder eine kurze Nachfrage klärt das.'),
}


# Ratgeber-Beiträge. Markup: '## ' Zwischenüberschrift, Leerzeile trennt Absätze, [Text](/pfad/) Links.
ARTICLES = [
 dict(slug='einsamkeit-in-deutschland-zahlen-und-ursachen', date='2026-10-14',
  title='Einsamkeit in Deutschland: Zahlen, Ursachen und was die Forschung sagt',
  desc='Wie viele Menschen sind einsam, warum belastet Einsamkeit die Gesundheit und was unterscheidet Einsamkeit vom Alleinsein? Ein Überblick mit Studien.',
  lead='Einsamkeit ist kein Randthema. Sie betrifft Menschen jeden Alters, und die Forschung zeigt, dass sie nicht nur schmerzt, sondern auch die Gesundheit beeinflusst. Hier ein Überblick über die wichtigsten Zahlen und Erkenntnisse.',
  body='''## Einsamkeit ist nicht Alleinsein

Alleinsein beschreibt eine Situation: Du bist ohne andere Menschen. Einsamkeit beschreibt ein Gefühl: Du erlebst, dass deine Beziehungen weniger oder weniger tief sind, als du dir wünschst. Man kann allein sein und sich wohlfühlen, und man kann unter vielen Menschen einsam sein. Deshalb hilft es selten, einfach "mehr Leute zu treffen". Entscheidend ist, ob du dich verbunden fühlst.

## Wie viele Menschen sind betroffen?

Das Einsamkeitsbarometer des Bundesfamilienministeriums, das auf Daten des Sozio-oekonomischen Panels beruht, zeigt: 2017 lag der Anteil der Erwachsenen mit erhöhter Einsamkeitsbelastung bei 7,6 Prozent, im ersten Pandemiejahr 2020 bei 28,2 Prozent und 2021 bei 11,3 Prozent. Der Wert ging also nach dem Höhepunkt zurück, blieb aber über dem Niveau vor der Pandemie. 2020 waren junge Erwachsene zwischen 18 und 29 mit 31,8 Prozent stärker betroffen als Menschen über 75 mit 22,8 Prozent. Das [Einsamkeitsbarometer 2024](https://www.bmbfsfj.bund.de/resource/blob/240528/5a00706c4e1d60528b4fed062e9debcc/einsamkeitsbarometer-2024-data.pdf) macht auch klar: Einsamkeit ist nicht allein ein Thema des Alters.

Weltweit schätzt die Weltgesundheitsorganisation, dass etwa jeder sechste Mensch von Einsamkeit betroffen ist. Unter den 13 bis 29 Jährigen geben laut dem [WHO Bericht von 2025](https://www.who.int/news/item/30-06-2025-social-connection-linked-to-improved-heath-and-reduced-risk-of-early-death) 17 bis 21 Prozent an, sich einsam zu fühlen. Die WHO bringt Einsamkeit mit etwa 100 Todesfällen pro Stunde in Verbindung, das sind mehr als 871.000 pro Jahr. Solche Zahlen beschreiben Zusammenhänge und keine einfache Ursache, sie zeigen aber, wie ernst das Thema genommen wird.

## Was Einsamkeit mit der Gesundheit macht

Die Psychologin Julianne Holt-Lunstad und ihr Team werteten 2015 in einer [Meta-Analyse](https://scholarsarchive.byu.edu/facpub/7516) Studien zu Einsamkeit, sozialer Isolation und Sterblichkeit aus. Das Risiko früher zu sterben war bei Einsamkeit um etwa 26 Prozent erhöht, bei sozialer Isolation um etwa 29 Prozent und beim Alleinleben um etwa 32 Prozent. Die Ergebnisse waren über Geschlecht und Weltregion hinweg ähnlich.

Auch die [Harvard Study of Adult Development](https://hsph.harvard.edu/health-happiness/news/the-good-life-a-discussion-with-dr-robert-waldinger/) läuft seit 1938 und kommt zu einem ähnlichen Bild: Menschen mit engen, warmen Beziehungen bleiben im Schnitt gesünder und zufriedener. Auch im Einsamkeitsbarometer zeigt sich ein Zusammenhang mit der psychischen Gesundheit: 2021 hatten knapp 72 Prozent der einsamkeitsbelasteten Menschen eine unterdurchschnittliche psychische Gesundheit. Ob Einsamkeit die Ursache ist oder auch eine Folge, lässt sich daraus nicht sicher ablesen, vermutlich verstärken sich beide gegenseitig.

## Wer ist besonders betroffen?

Die Einsamkeitsforschung nennt unter anderem Menschen in Umbruchphasen (Umzug, Trennung, Jobverlust, Berufseinstieg), Menschen mit wenig Einkommen, Erwerbslose, pflegende Angehörige und Menschen, die einer Minderheit angehören. Die Fokusanalyse im [Einsamkeitsbarometer 2025](https://www.bmbfsfj.bund.de/resource/blob/266140/405c86f87b9ce075738f06b7f87fd12a/einsamkeitsbarometer-2025-data.pdf) fand zum Beispiel bei LSBTIQ* Personen mit 16,1 Prozent eine höhere Belastung als bei der Gesamtbevölkerung. Das ist eine Frage der Lebensumstände, nicht der Persönlichkeit.

## Was dagegen hilft

Einsamkeit lässt sich selten im Kopf lösen, sie braucht Begegnungen. Wiederkehrende Treffen mit denselben Menschen, ein gemeinsames Thema und niedrige Einstiegshürden sind erfahrungsgemäß der leichteste Weg. Genau dafür gibt es Gruppen: Du findest sie in unserer [Suche](/entdecken/) oder in den [Online-Communities](/online/). Wie die innere Spirale entsteht, die den ersten Schritt so schwer macht, liest du im Beitrag [Warum Einsamkeit sich selbst verstärkt](/ratgeber/einsamkeit-teufelskreis-durchbrechen/).

## Wenn es dich stark belastet

Wenn du dich über längere Zeit niedergeschlagen, hoffnungslos oder wie abgeschnitten fühlst, such dir bitte Unterstützung. Die Telefonseelsorge ist kostenlos und rund um die Uhr erreichbar unter 0800 111 0 111 und 0800 111 0 222, und deine Hausärztin oder dein Hausarzt kann dich weitervermitteln. Dieser Beitrag ersetzt keine Beratung oder Behandlung.'''),
 dict(slug='einsamkeit-teufelskreis-durchbrechen', date='2026-10-14',
  title='Warum Einsamkeit sich selbst verstärkt und wie du den Kreislauf durchbrichst',
  desc='Einsamkeit verändert, wie wir andere wahrnehmen. Was die Psychologie über den Teufelskreis weiß und welche kleinen Schritte helfen.',
  lead='Je länger man einsam ist, desto schwerer fällt oft der Kontakt. Das ist keine Schwäche, sondern ein bekanntes psychologisches Muster. Wer es kennt, kann es unterbrechen.',
  body='''## Einsamkeit als Warnsignal

Nach der evolutionären Theorie von John und Stephanie Cacioppo ist Einsamkeit ein Signal, ähnlich wie Hunger: Sie zeigt an, dass uns Verbindung fehlt, und drängt uns dazu, sie zu suchen. Das Problem beginnt, wenn das Signal lange anhält. Dann verändert sich, wie wir andere wahrnehmen.

## Was die Forschung zeigt

Ein Team um Kory Floyd untersuchte 2022 im Fachjournal OBM Neurobiology, wie Einsamkeit Wahrnehmung beeinflusst ([Studie](https://experts.arizona.edu/en/publications/examining-the-social-signaling-and-person-perception-functions-of/)). 480 Beobachtende sahen Videos von Menschen, die sich vorstellten und zuvor ihre Einsamkeit eingeschätzt hatten. Zwei Befunde fallen auf. Erstens erkannten die Beobachtenden einsame Personen häufiger richtig, als der Zufall erwarten lässt, es gibt also Signale im Auftreten, die andere wahrnehmen. Zweitens bewerteten Beobachtende, die selbst einsamer waren, die Sprechenden negativer. Einsamkeit färbt also den Blick auf andere.

## Der Kreislauf in vier Schritten

Wer sich einsam fühlt, rechnet eher mit Ablehnung und hält sich zurück. Zurückhaltung wirkt auf andere distanziert, und Kontakte bleiben aus. Das bestätigt das Gefühl, nicht dazuzugehören, und der Rückzug wird größer. Dieser Kreislauf ist kein Charakterfehler, sondern eine nachvollziehbare Reaktion. Gut ist, dass jeder Schritt eine Stelle bietet, an der man ihn unterbrechen kann.

## So unterbrichst du ihn

Nimm deine Annahmen nicht als Tatsachen. Der Gedanke "Die wollen mich nicht dabeihaben" ist eine Vermutung, die du bei einem Treffen prüfen kannst. Gehe in kleinen Schritten vor und setze dir Ziele wie "Ich bleibe eine Stunde" oder "Ich spreche mit zwei Personen". Such dir Formate mit Struktur, etwa eine Laufgruppe oder einen Spieleabend, dort gibt es Gesprächsstoff. Und plane Wiederholung ein: Das erste Treffen fühlt sich oft schwer an, das dritte deutlich leichter. Wie du den ersten Besuch vorbereitest, steht im Beitrag [Allein zum ersten Treffen](/ratgeber/allein-zum-ersten-treffen/).

## Sei freundlich zu dir

Viele erklären sich ihre Einsamkeit mit eigenen Mängeln. Die Forschung sieht eher Lebensumstände und Muster als Ursache. Sprich mit jemandem, wenn dich das Thema belastet, und hol dir bei anhaltender Niedergeschlagenheit professionelle Hilfe, zum Beispiel über die Hausarztpraxis oder die Telefonseelsorge unter 0800 111 0 111.'''),
 dict(slug='kleine-kontakte-grosse-wirkung', date='2026-10-14',
  title='Kleine Kontakte, große Wirkung: Warum Gespräche mit Fremden guttun',
  desc='Auch flüchtige Gespräche mit Bekannten und Fremden heben die Stimmung. Was die Forschung zu schwachen Bindungen sagt und wie du es ausprobierst.',
  lead='Nicht jeder Kontakt muss tief sein. Studien zeigen, dass auch kurze Begegnungen mit Bekannten und Fremden das Wohlbefinden steigern. Das nimmt den Druck, sofort Freundschaften zu schließen.',
  body='''## Was schwache Bindungen sind

Schwache Bindungen sind Menschen, die du kennst oder siehst, ohne eng befreundet zu sein: die Barista, die Nachbarin, der Mann aus dem Lauftreff. Die Psychologin Gillian Sandstrom von der University of Sussex untersucht, was solche Kontakte bewirken. In einer Studie aus dem Jahr 2014 zählten etwa 50 Teilnehmende sechs Tage lang ihre Gespräche. Wer mehr Gespräche mit schwachen Bindungen führte, war im Schnitt zufriedener, und an Tagen mit mehr solchen Kontakten ging es jedem Einzelnen besser. Diese Befunde schildert der Beitrag von [NPR](https://www.npr.org/sections/goatsandsoda/2023/08/23/1193148718/why-a-strangers-hello-can-do-more-than-just-brighten-your-day).

## Auch kleine Begegnungen zählen

In einer späteren Studie in einem Café in Vancouver waren Menschen, die kurz mit der Person am Tresen sprachen, besser gelaunt und fühlten sich stärker zugehörig. Hanne Collins von der Harvard Business School fand in Daten aus acht Ländern, dass Menschen zufriedener waren, wenn ihre täglichen Gespräche eine größere Vielfalt an Beziehungen umfassten. Der Psychiater Robert Waldinger, der die Harvard Study of Adult Development leitet, rät dazu, mit Smalltalk anzufangen, weil die meisten Menschen positiv darauf reagieren.

## Warum das für dich wichtig ist

Wenn dir enge Freundschaften fehlen, wirkt der Weg dorthin riesig. Schwache Bindungen sind ein Zwischenschritt: Sie geben das Gefühl, gesehen zu werden, und können sich mit der Zeit vertiefen. Wer einmal in der Woche dieselbe Gruppe sieht, wird vom Gesicht zur Bekanntschaft und manchmal zum Freund.

## Drei Dinge zum Ausprobieren

Sprich diese Woche an einem festen Ort mit jemandem, den du öfter siehst, zum Beispiel im Café oder im Hausflur. Geh zu einer Gruppe mit festem Termin, etwa einer [Laufgruppe](/ratgeber/run-club-finden-und-einsteigen/) oder einem Stammtisch, und zähle dein Ziel in Gesprächen, nicht in Freundschaften. Und stelle nach dem ersten Satz eine Frage, die zum Ort passt, etwa nach dem Weg, dem Spiel oder dem Projekt.

Eine Gruppe in deiner Stadt findest du über die [Suche](/entdecken/) oder die [Städteübersicht](/staedte/).'''),
 dict(slug='einsamkeit-podcasts-studien-quellen', date='2026-10-14',
  title='Einsamkeit verstehen: Podcasts, Studien und Anlaufstellen',
  desc='Hörenswerte Podcasts, wichtige Studien und hilfreiche Anlaufstellen rund um das Thema Einsamkeit, deutschsprachig und international.',
  lead='Wer sich mit Einsamkeit beschäftigen möchte, findet inzwischen gute Podcasts, Berichte und Studien. Hier eine Auswahl, die wir selbst gelesen und gehört haben.',
  body='''## Podcasts auf Deutsch

In der Folge [#168 des Podcasts Rebellisch gesund](https://www.podcast.de/episode/703843997/168-einsamkeit-warum-sie-uns-alle-betrifft-mit-einsamkeitsforscherin-prof-dr-maike-luhmann) spricht die Einsamkeitsforscherin Prof. Dr. Maike Luhmann darüber, wie Einsamkeit entsteht, warum sie in eine negative Spirale führen kann und was davor schützt. Die Folge dauert gut eine Stunde.

Die Bundeszentrale für politische Bildung beschäftigt sich im Landwärts-Podcast "Einsam, und jetzt?" mit gesellschaftlichen Folgen. In der ersten Folge, [Einsamkeit und Demokratie](https://www.bpb.de/mediathek/podcasts/571694/01-einsamkeit-und-demokratie/) (Oktober 2025), geht es unter anderem um Risikofaktoren und darum, wie Einsamkeit mit politischem Rückzug zusammenhängen kann.

Der Podcast Gesundheit zum Hören der Techniker Krankenkasse hat eine Folge zum Thema: [Einsamkeit und ihre gesundheitlichen Folgen](https://www.tk.de/techniker/gesundheit-foerdern/digitale-gesundheit/podcasts/einsamkeit-und-ihre-gesundheitlichen-folgen-2149090) mit der Psychologin Dr. Susanne Bücker, unter anderem dazu, wann Einsamkeit zum Gesundheitsrisiko wird.

## Zum Weiterhören auf Englisch

Robert Waldinger, der die Harvard Study of Adult Development leitet, spricht im TED Format über die Frage, was ein gutes Leben ausmacht: [How to lead a happier, more fulfilling life](https://www.ted.com/pages/how-to-lead-a-happier-more-fulfilling-life-with-dr.-robert-waldinger). Seine Kernaussage: Die Qualität unserer Beziehungen ist ein starker Hinweis darauf, wie gesund und zufrieden wir alt werden.

## Berichte und Studien

Das [Einsamkeitsbarometer des Bundesfamilienministeriums](https://www.bmbfsfj.bund.de/resource/blob/240528/5a00706c4e1d60528b4fed062e9debcc/einsamkeitsbarometer-2024-data.pdf) fasst die Entwicklung von Einsamkeit in Deutschland über Jahrzehnte zusammen. Spätere Ausgaben vertiefen einzelne Gruppen, die [Ausgabe 2025](https://www.bmbfsfj.bund.de/resource/blob/266140/405c86f87b9ce075738f06b7f87fd12a/einsamkeitsbarometer-2025-data.pdf) zum Beispiel LSBTIQ* Personen, die [Ausgabe 2026](https://www.bmbfsfj.bund.de/bmbfsfj/service/publikationen/einsamkeitsbarometer-2026-286390) Menschen mit Behinderungen.

Die Weltgesundheitsorganisation hat im Juni 2025 einen [Bericht zu sozialer Verbundenheit](https://www.who.int/news/item/30-06-2025-social-connection-linked-to-improved-heath-and-reduced-risk-of-early-death) veröffentlicht. Die bekannteste Meta-Analyse zu Einsamkeit und Sterblichkeit stammt von [Holt-Lunstad und Kollegen (2015)](https://scholarsarchive.byu.edu/facpub/7516). Über Gespräche mit Fremden berichtet [NPR](https://www.npr.org/sections/goatsandsoda/2023/08/23/1193148718/why-a-strangers-hello-can-do-more-than-just-brighten-your-day), über die Wahrnehmung anderer bei Einsamkeit eine [Studie von Floyd und Kollegen (2022)](https://experts.arizona.edu/en/publications/examining-the-social-signaling-and-person-perception-functions-of/).

## Anlaufstellen, wenn es dich belastet

Die Telefonseelsorge ist kostenlos und rund um die Uhr erreichbar, unter 0800 111 0 111 und 0800 111 0 222. Deine Hausarztpraxis kann dich bei anhaltender Niedergeschlagenheit weitervermitteln. Dieser Beitrag ersetzt keine Beratung oder Behandlung.

## Vom Wissen zum Handeln

Verstehen hilft, aber Verbindung entsteht durch Begegnung. Stöbere in unserem [Verzeichnis](/entdecken/), wähle eine Gruppe mit festem Termin und geh ein zweites Mal hin. Und wenn du eine Gruppe leitest und möchtest, dass andere dich finden, lies [Eigene Community starten](/ratgeber/eigene-community-starten/).'''),
 dict(slug='neu-in-der-stadt-leute-kennenlernen', date='2026-10-14',
  title='Neu in der Stadt: 9 Wege, Leute kennenzulernen',
  desc='Neu in der Stadt und niemand da? Neun erprobte Wege, wie du Anschluss findest: von Stammtischen über Sportgruppen bis zu Online-Communities.',
  lead='Der Umzug ist geschafft, die Kartons sind ausgepackt, aber niemand kennt dich. Das geht fast allen so. Mit etwas Planung findest du in wenigen Wochen Anschluss, ohne dich zu verstellen.',
  body='''## 1. Such dir ein festes Format statt Einzeltreffen

Menschen lernen sich am besten kennen, wenn sie sich wiedersehen. Ein wöchentlicher Lauftreff oder ein monatlicher Stammtisch schlägt deshalb jedes einmalige Event. Nach dem dritten Besuch kennst du Gesichter und wirst begrüßt.

## 2. Starte mit einem Hobby, das du sowieso machst

Wer ohnehin gern läuft, liest oder zeichnet, hat sofort ein Gesprächsthema. Das nimmt den Druck, etwas Kluges sagen zu müssen. In unserem Verzeichnis findest du Gruppen für fast jedes Interesse, zum Beispiel [Sport und Fitness](/entdecken/?kategorie=sport) oder [Kunst und Handwerk](/entdecken/?kategorie=kunst).

## 3. Nutze Neu-in-der-Stadt-Treffs

Viele Städte haben Stammtische, die sich ausdrücklich an Zugezogene richten. Dort sind alle in einer ähnlichen Lage, und das Ansprechen fällt leichter. Schau in die Kategorie [Neue Leute](/entdecken/?kategorie=leute).

## 4. Probier eine Sportgruppe oder einen Run Club

Bewegung verbindet, und beim Laufen oder Radfahren redet man nebenbei. Viele Gruppen sind für Anfänger gedacht und haben feste Treffpunkte. Gerade Run Clubs bieten oft mehrere Tempogruppen und einen Treffpunkt im Anschluss.

## 5. Engagiere dich ehrenamtlich

Ob Repair Café, Gemeinschaftsgarten oder Tierschutz: Beim gemeinsamen Anpacken kommen Gespräche von allein. Du bist gleichzeitig nützlich, und das macht den Einstieg angenehm.

## 6. Geh zu Sprach- und Spielabenden

Sprachcafés und offene Spieleabende haben eingebaute Gesprächsanlässe. Du musst kein Thema erfinden, die Sprache oder das Spiel liefert es.

## 7. Verabrede dich zuerst online

Wenn dir ein erster Schritt vor Ort schwerfällt, kann ein Chat helfen. Lokale Gruppen auf Discord, Telegram oder Reddit zeigen, wer in der Stadt aktiv ist und wo Treffen geplant werden. Mehr dazu in unserem Ratgeber [Online-Communities richtig nutzen](/ratgeber/online-communities-richtig-nutzen/).

## 8. Sag zu, auch wenn du zögerst

Wenn dich jemand zu einem Treffen einlädt, sag ja. Die zweite Einladung kommt meist nur, wenn du die erste angenommen hast. Du kannst jederzeit früher gehen.

## 9. Gib dir Zeit

Freundschaften brauchen Wochen bis Monate. Rechne nicht damit, nach dem ersten Abend neue beste Freunde zu haben. Wenn du dranbleibst, entstehen Bekanntschaften, aus denen oft mehr wird.

Alle Städte findest du in der [Städteübersicht](/staedte/), dort kannst du direkt in deiner Stadt nach Gruppen suchen.'''),
 dict(slug='run-club-finden-und-einsteigen', date='2026-10-14',
  title='Was ist ein Run Club? Einstieg, Kosten und Clubs in deiner Stadt',
  desc='Was ein Run Club ist, ob du schnell sein musst und was er kostet. Mit Links zu den Run Clubs in Düsseldorf, Dortmund, Frankfurt, Nürnberg und weiteren Städten.',
  lead='Run Clubs sind in vielen Städten ein beliebter Treffpunkt: gemeinsam laufen, danach Kaffee trinken. Die gute Nachricht: Du musst dafür nicht schnell sein.',
  body='''## Was ist ein Run Club?

Ein Run Club ist eine Laufgruppe, die sich regelmäßig zu festen Zeiten trifft. Anders als im klassischen Verein gibt es meist keine Mitgliedschaft, du kommst einfach vorbei. Viele Clubs verbinden den Lauf mit einem gemeinsamen Ausklang im Café.

## Muss ich schnell oder fit sein?

Nein. Viele Run Clubs laufen in mehreren Gruppen mit unterschiedlichem Tempo, und niemand wird zurückgelassen. Schreib vorab kurz, welches Tempo du läufst, dann weißt du, welche Gruppe passt.

## Was kostet ein Run Club?

Viele Clubs sind kostenlos, einige finanzieren sich über Sponsoren oder bitten um freiwillige Beiträge. Auch die parkrun-Läufe am Samstagmorgen sind kostenlos, du registrierst dich einmal vorab.

## Wie finde ich einen Club in meiner Stadt?

Am einfachsten über die Städteseiten: Wähle deine Stadt und schau dir die Kategorie [Sport und Fitness](/entdecken/?kategorie=sport) an. Viele Clubs veröffentlichen ihre Termine auf Instagram oder auf einer eigenen Seite. Dort steht meist auch der Treffpunkt.

## Was ziehe ich an und was nehme ich mit?

Bequeme Sportkleidung und eingelaufene Schuhe reichen. Je nach Jahreszeit brauchst du eine Jacke und im Dunkeln eine Lampe oder reflektierende Kleidung. Wasser nimmst du nur bei längeren Runden mit.

## Wie läuft der erste Besuch ab?

Komm ein paar Minuten früher, sag, dass du neu bist, und frag nach der Strecke. Meist wird dir jemand zugeteilt, der dich begleitet. Nach dem Lauf bleibt Zeit zum Austausch, und genau dort entstehen die Kontakte.

## Run Clubs in deiner Stadt

In diesen Städten haben wir besonders viele Laufgruppen gesammelt: [Berlin](/berlin/run-clubs/), [Hamburg](/hamburg/run-clubs/), [Köln](/koeln/run-clubs/), [Düsseldorf](/duesseldorf/run-clubs/), [Frankfurt am Main](/frankfurt-am-main/run-clubs/), [Nürnberg](/nuernberg/run-clubs/) und [Dortmund](/dortmund/run-clubs/). Weitere Städte findest du in der [Städteübersicht](/staedte/).

## Was, wenn es mir nicht gefällt?

Dann probierst du den nächsten Club. In größeren Städten gibt es mehrere Gruppen mit unterschiedlicher Stimmung, von sportlich bis gemütlich. Alle Gruppen findest du auf den Seiten der Städte, zum Beispiel in der [Städteübersicht](/staedte/).'''),
 dict(slug='hobby-gruppe-finden', date='2026-10-14',
  title='Die passende Hobby-Gruppe finden: So gehst du vor',
  desc='Wie du aus hunderten Angeboten die Gruppe findest, die zu dir passt, und woran du eine gute Community erkennst.',
  lead='Es gibt Gruppen für fast alles, und genau das macht die Auswahl schwer. Mit diesen Schritten findest du schneller eine Gruppe, in der du dich wohlfühlst.',
  body='''## Starte bei deinem Interesse, nicht beim Format

Überleg zuerst, was du gern tust oder lernen möchtest. Ob Tanzen, Schach oder Fotografieren: In unserer Übersicht findest du alle [Kategorien](/entdecken/) und kannst sie mit deiner Stadt kombinieren.

## Wähle ein Format, das zu deinem Alltag passt

Prüfe, wie oft und wann sich die Gruppe trifft. Eine wöchentliche Verpflichtung am Dienstagabend passt nicht zu jedem Kalender. Ein monatlicher Stammtisch ist leichter einzuplanen und ein guter Einstieg.

## Achte auf Offenheit für Neue

Eine gute Community sagt klar, dass Neue willkommen sind, und nennt Treffpunkt, Zeit und Ansprechperson. Wenn du nirgends einen Hinweis findest, wie du dazustoßen kannst, frag kurz nach.

## Probiere zwei oder drei Gruppen aus

Du erkennst oft schon nach einem Besuch, ob die Stimmung passt. Vergleiche mindestens zwei Gruppen, bevor du dich festlegst. Verein oder lockere Gruppe? Dazu mehr im Beitrag [Verein oder lockere Gruppe](/ratgeber/verein-oder-lockere-gruppe/).

## Prüfe, ob die Gruppe aktiv ist

Schau, ob es aktuelle Termine oder Beiträge gibt. Gruppen ohne Aktivität seit Monaten solltest du vorab anschreiben. Wir prüfen die Links im Verzeichnis alle zwei Wochen, ein Restrisiko bleibt aber.

## Sei geduldig mit dir

Nicht jede Gruppe passt beim ersten Mal. Wenn du dich unwohl fühlst, heißt das nicht, dass du das Problem bist. Probier die nächste, die Auswahl ist groß.'''),
 dict(slug='online-communities-richtig-nutzen', date='2026-10-14',
  title='Online-Communities richtig nutzen: Discord, Telegram und Reddit',
  desc='Wie funktionieren Discord-Server, Telegram-Gruppen und Subreddits, wie findest du sie und wie bleibst du dabei sicher?',
  lead='Nicht jede Community trifft sich im Park. Auf Discord, Telegram und Reddit finden sich Menschen mit gleichen Interessen, egal wo sie wohnen. Hier erfährst du, worin sich die Plattformen unterscheiden.',
  body='''## Discord: Server mit Themenkanälen

Ein Discord-Server ist wie ein Haus mit vielen Räumen: Du findest Textkanäle zu Unterthemen und Sprachkanäle zum Reden. Besonders verbreitet ist Discord bei Gaming, Lernen und Programmieren, es gibt aber auch Server für Kunst, Musik oder Sprachaustausch. Du brauchst einen Account und meist eine Einladung.

## Telegram: Gruppen und Kanäle

Telegram kennt Gruppen, in denen alle schreiben, und Kanäle, in denen nur Administratoren posten. Gruppen sind gut für lokale Absprachen und schnelle Treffen. Prüfe, ob du in der Gruppe sichtbar bist, und teile deine Nummer nur, wenn du das wirklich willst.

## Reddit: Subreddits zum Stöbern

Reddit ist ein Forum mit thematischen Bereichen, den Subreddits. Viele Städte haben ein eigenes, dort gibt es Tipps und Fragen aus dem Alltag. Du liest auch ohne Account mit und kannst später mitdiskutieren.

## So findest du die passende Community

In unserem [Online-Bereich](/online/) kannst du nach Plattform und Thema filtern. Starte mit einer Plattform, die du schon kennst, und tritt ein bis zwei Gruppen bei, statt dich überall anzumelden.

## Sicher bleiben

Gib persönliche Daten wie Adresse oder Telefonnummer nicht in offenen Gruppen preis. Sei vorsichtig bei Direktnachrichten von Unbekannten, besonders wenn es um Geld oder Links geht. Einladungslinks können ablaufen oder ersetzt werden, wir prüfen sie regelmäßig, trotzdem kann ein Link einmal nicht mehr funktionieren.

## Vom Chat zum echten Treffen

Viele lokale Gruppen verabreden Treffen im Chat. Wenn du dich online wohlfühlst, ist das ein sanfter Einstieg. Wie du dann den ersten Schritt vor Ort machst, liest du im Beitrag [Allein zum ersten Treffen](/ratgeber/allein-zum-ersten-treffen/).'''),
 dict(slug='allein-zum-ersten-treffen', date='2026-10-14',
  title='Allein zum ersten Treffen: Tipps gegen die Hemmschwelle',
  desc='Aufgeregt vor dem ersten Gruppentreffen? Mit diesen sechs Tipps wird der erste Besuch leichter.',
  lead='Allein in eine Gruppe zu gehen, kostet Überwindung. Das geht fast jedem so, und es gibt einfache Wege, den ersten Besuch zu erleichtern.',
  body='''## Wähle ein Format mit Struktur

Ein Lauftreff, Spieleabend oder Workshop gibt dir eine Aufgabe und ein Gesprächsthema. Das ist leichter als ein offener Stammtisch ohne Programm.

## Schreib vorab eine kurze Nachricht

Wenn es Kontaktdaten gibt, melde dich mit zwei Sätzen: dass du neu bist und kommen möchtest. Oft bekommst du eine freundliche Antwort, und beim Treffen wartet jemand auf dich.

## Komm etwas früher

Zu Beginn sind weniger Leute da, und du kannst dich langsam einfinden. Später in eine volle Runde zu kommen ist deutlich schwerer.

## Sag, dass du neu bist

Das ist der einfachste Satz überhaupt. Er nimmt Druck raus, und die meisten helfen dir gern.

## Setz dir ein kleines Ziel

Zum Beispiel: mit zwei Personen sprechen oder eine Stunde bleiben. Wenn du danach gehen möchtest, ist das in Ordnung. Du hast es geschafft hinzugehen.

## Geh ein zweites Mal hin

Das erste Treffen fühlt sich fast immer holprig an. Beim zweiten Mal kennst du Gesichter, und es wird merklich leichter. Gib einer Gruppe deshalb mindestens zwei Chancen.

Eine Gruppe in deiner Stadt findest du über die [Städteübersicht](/staedte/) oder die [Suche](/entdecken/).'''),
 dict(slug='verein-oder-lockere-gruppe', date='2026-10-14',
  title='Verein oder lockere Gruppe: Was passt zu dir?',
  desc='Wo liegen die Unterschiede zwischen Verein, Stammtisch und offener Community, und wie entscheidest du dich?',
  lead='Manche Gruppen sind eingetragene Vereine, andere treffen sich einfach so. Beides hat Vorteile. Hier die wichtigsten Unterschiede.',
  body='''## Der Verein

Ein Verein hat Mitglieder, eine Satzung und meist einen Beitrag. Dafür gibt es feste Strukturen, Räume, oft Trainer und Versicherungsschutz. Das passt, wenn du langfristig dabeibleiben und Teil von etwas Festem sein möchtest. Typische Beispiele sind Sportvereine, Chöre oder die Sektionen des Alpenvereins.

## Die lockere Gruppe

Offene Gruppen und Stammtische haben meist keine Mitgliedschaft und keine Beiträge. Du kommst, wenn du Zeit hast. Das passt, wenn du erst ausprobieren möchtest oder unregelmäßig Zeit hast. Der Nachteil: Gruppen können sich auflösen, wenn die Organisatoren aufhören.

## Die Online-Community

Sie ist ortsunabhängig und jederzeit erreichbar. Gut für Nischenthemen und für den Anfang. Mehr dazu im Ratgeber [Online-Communities richtig nutzen](/ratgeber/online-communities-richtig-nutzen/).

## So entscheidest du

Frag dich: Wie oft kann ich verlässlich kommen? Möchte ich mich verpflichten? Brauche ich Trainer oder Ausrüstung? Wenn du unsicher bist, starte locker und wechsle später in einen Verein, wenn dir die Gruppe gefällt. Viele Vereine erlauben ohnehin Probetermine.

Stöbere in unserem [Verzeichnis](/entdecken/), dort findest du beide Arten nebeneinander.'''),
 dict(slug='freunde-finden-als-erwachsener', date='2026-10-14',
  title='Freunde finden als Erwachsener: Warum es schwerer ist und was hilft',
  desc='Warum es im Erwachsenenalter schwerer wird, Freunde zu finden, und welche Gewohnheiten wirklich helfen.',
  lead='In Schule und Studium entstehen Freundschaften fast von allein. Später fehlt der Rahmen. Das ist normal, und du kannst etwas dagegen tun.',
  body='''## Warum es schwerer wird

Im Alltag begegnen wir immer denselben Menschen, Verpflichtungen füllen den Kalender, und der Zufall fällt weg. Freundschaften brauchen Zeit und regelmäßige Begegnungen. Wenn beides fehlt, passiert wenig.

## Schaffe Orte, an denen du Leute wiedersiehst

Der wichtigste Faktor sind regelmäßige Treffen. Eine feste Gruppe, die sich jede Woche oder jeden Monat sieht, ersetzt den Zufall. Wähle ein Thema, das dir Spaß macht, aus unserem [Verzeichnis](/entdecken/).

## Mach den ersten Schritt

Die meisten warten darauf, dass jemand anderes sich meldet. Schlag nach dem Treffen ein Kaffeetrinken oder einen gemeinsamen Spaziergang vor. Ein konkreter Vorschlag funktioniert besser als ein vages "Wir sollten mal was machen".

## Bleib dran, auch wenn es langsam geht

Wer Freundschaften aufbauen will, braucht Geduld. Es kann Monate dauern, bis aus Bekannten Freunde werden. Das ist kein Zeichen, dass etwas falsch läuft.

## Nutze Online und Offline zusammen

Ein Chat kann den Kontakt zwischen den Treffen halten. Gerade in lokalen Gruppen auf Discord oder Telegram entstehen Verabredungen. Mehr dazu in [Online-Communities richtig nutzen](/ratgeber/online-communities-richtig-nutzen/).

## Sei selbst jemand, der einlädt

Wer zu einem Spieleabend oder Spaziergang einlädt, wird oft zum Mittelpunkt der Gruppe. Du musst keine große Veranstaltung planen, ein kleiner Anlass reicht. Wenn du eine eigene Gruppe starten möchtest, lies unseren Beitrag [Eigene Community starten](/ratgeber/eigene-community-starten/).'''),
 dict(slug='eigene-community-starten', date='2026-10-14',
  title='Eigene Community starten: In 6 Schritten zur ersten Runde',
  desc='So startest du eine eigene Gruppe vor Ort: Thema, Format, Ort, Reichweite und wie du gefunden wirst.',
  lead='Du findest nichts Passendes? Dann gründe selbst etwas. Eine gute Gruppe braucht weniger, als du denkst: ein klares Thema, einen festen Termin und etwas Ausdauer.',
  body='''## 1. Wähle ein klares Thema

Je konkreter, desto besser: nicht "Leute treffen", sondern "Sonntagslauf im Park" oder "Brettspielabend für Einsteiger". Ein klares Thema zieht die richtigen Leute an.

## 2. Lege ein festes Format fest

Bestimme Wochentag, Uhrzeit und Ort und halte sie konstant. Regelmäßigkeit schafft Gewohnheit. Starte lieber mit einem monatlichen Termin, den du sicher einhältst, als mit einem wöchentlichen, der ausfällt.

## 3. Such dir einen einfachen Ort

Ein Park, ein Café oder ein Raum mit niedriger Hürde reicht. Kläre bei Cafés und Räumen kurz vorab, ob eine Gruppe willkommen ist.

## 4. Mach es leicht, mitzumachen

Schreib in die Ankündigung, dass Neue willkommen sind, nenne den Treffpunkt und einen Ansprechpartner. Je klarer, desto mehr Menschen trauen sich.

## 5. Sorge für Reichweite

Eine kleine Seite oder eine Instagram-Gruppe, ein Chat und Aushänge im Viertel reichen für den Start. Aufwendige Webseiten sind nicht nötig.

## 6. Lass dich finden

Trag deine Gruppe bei uns ein, damit Menschen, die danach suchen, sie finden. Wähle auf der [Anfrageseite](/kontakt/?thema=eintragen) das Thema "Meine Community eintragen" und beschreibe kurz Thema, Stadt und Link. Wir melden uns bei dir.

Bleib am Anfang geduldig: Viele Gruppen starten mit zwei, drei Personen und wachsen über Monate.'''),

 dict(slug='neue-kontakte-knuepfen', date='2026-10-14',
  title='Neue Kontakte knüpfen: Warum es schwerer geworden ist und wie es trotzdem klappt',
  desc='Neue Leute kennenlernen fühlt sich heute oft schwieriger an als früher. Warum das so ist und welche einfachen Schritte wirklich helfen.',
  lead='Wenn du dich fragst, warum es dir so schwerfällt, neue Menschen kennenzulernen, bist du damit nicht allein. Es liegt selten an dir, sondern an den Bedingungen, unter denen wir heute leben.',
  body='''## Warum es mit der Zeit schwerer wird

In Schule, Ausbildung oder Studium entstehen Freundschaften fast von selbst: Man sieht dieselben Menschen jeden Tag, ohne Plan, ohne Termin. Im Berufsleben fällt genau das weg. Wir ziehen um, wechseln den Job, haben weniger freie Zeit und mehr Verpflichtungen. Kontakte müssen plötzlich aktiv gesucht werden, und das fühlt sich ungewohnt und manchmal peinlich an.

Dazu kommt ein verbreiteter Denkfehler: Wir unterschätzen, wie sehr andere sich über Kontakt freuen. Die Forschung nennt das den Sympathie-Lücke-Effekt. In Studien von Erica Boothby und Kollegen unterschätzten Menschen nach Gesprächen mit Fremden systematisch, wie sehr ihr Gegenüber sie mochte ([Studie in Psychological Science](https://doi.org/10.1177/0956797617741719)). Die Unsicherheit ist also meist größer als der Grund dafür.

## Ansprechen lohnt sich mehr, als es sich anfühlt

Nicholas Epley und Juliana Schroeder ließen Pendler im Zug entweder still bleiben oder ein Gespräch mit Sitznachbarn beginnen. Das Ergebnis: Wer redete, erlebte die Fahrt als angenehmer. Die Teilnehmenden hatten vorher das Gegenteil erwartet ([Studie im Journal of Experimental Psychology](https://doi.org/10.1037/a0037323)). Das Gespräch war fast immer besser als die Vorhersage.

## Ein einfacher Plan für den Anfang

Setz dich nicht unter Druck, sofort Freunde zu finden. Ziel ist zuerst, regelmäßig dieselben Menschen zu sehen. Vertrautheit entsteht durch Wiederholung.

Wähle eine Aktivität, die du ohnehin magst, und gehe mehrmals hin. Ein Lauftreff, ein Spieleabend, ein Sprachkurs oder ein Verein eignen sich gut, weil man etwas gemeinsam tut und nicht ständig reden muss. Passende Gruppen in deiner Stadt findest du über den [Verzeichnis-Filter](/entdecken/), online über die [Online-Communities](/online/).

Gib einer Gruppe mindestens drei bis vier Besuche, bevor du entscheidest, ob sie zu dir passt. Beim ersten Mal kennt dich noch niemand, beim dritten Mal schon.

## Kleine Sätze, die Türen öffnen

Du brauchst keine geistreichen Einstiege. Funktionieren tun einfache Fragen: Wie lange bist du schon dabei? Wie bist du darauf gekommen? Kennst du noch andere Orte dafür? Danach folgt oft von selbst ein Gespräch. Und wenn es sich gut anfühlt, schlag am Ende vor: "Bist du nächste Woche auch dabei?"

## Aus einem Treffen wird eine Freundschaft

Der entscheidende Schritt kommt nach dem Treffen. Tausch Nummern aus und melde dich einmal selbst, zum Beispiel mit einem Foto oder einem Gruß vom Abend. Schlage dann etwas Konkretes vor, etwa einen Kaffee nach dem Training. Wer vage bleibt ("man müsste mal"), verabredet sich selten. Mehr dazu in [Freunde finden als Erwachsener](/ratgeber/freunde-finden-als-erwachsener/) und [Allein zum ersten Treffen](/ratgeber/allein-zum-ersten-treffen/).

## Wenn es trotzdem schwerfällt

Manchmal ist die Einsamkeit so groß, dass schon der erste Schritt zu viel ist. Das ist keine Schwäche. Mehr Hintergründe findest du in unserem Beitrag zum [Teufelskreis der Einsamkeit](/ratgeber/einsamkeit-teufelskreis-durchbrechen/). Wenn dich die Situation sehr belastet, kannst du jederzeit kostenlos und anonym die Telefonseelsorge unter 0800 111 0 111 anrufen.'''),
 dict(slug='social-media-echte-verbindung', date='2026-10-14',
  title='Social Media und echte Verbindung: Warum Kontakte online oft nicht tragen',
  desc='Tausende Kontakte, trotzdem einsam? Warum die vermeintliche Verbindung in sozialen Netzwerken echte Nähe nicht ersetzt und was stattdessen hilft.',
  lead='Nie war es leichter, mit anderen in Verbindung zu bleiben, und doch fühlen sich viele Menschen einsamer. Das ist kein Widerspruch, sondern hat mit der Art zu tun, wie Verbindung online entsteht.',
  body='''## Verbunden wirken ist nicht verbunden sein

Likes, Storys und Nachrichten geben uns kurze Signale von Zugehörigkeit. Sie fühlen sich nach Kontakt an, verlangen aber kaum etwas: keine Verabredung, keine Verletzlichkeit, kein Zuhören über eine Stunde. Echte Nähe entsteht dort, wo man Zeit teilt, sich zeigt und Verlässlichkeit erlebt. Das lässt sich über Bildschirme nur begrenzt herstellen.

## Was die Forschung dazu sagt

Melissa Hunt und ihr Team an der University of Pennsylvania ließen Studierende ihre Social-Media-Zeit auf etwa 30 Minuten pro Tag begrenzen. Nach drei Wochen berichteten sie von weniger Einsamkeit und weniger depressiven Symptomen als die Kontrollgruppe ([Studie im Journal of Social and Clinical Psychology](https://doi.org/10.1521/jscp.2018.37.10.751)).

Ethan Kross und Kollegen fanden bei jungen Erwachsenen, dass häufigere Facebook-Nutzung mit einem schlechteren Wohlbefinden in den folgenden Wochen zusammenhing ([Studie in PLoS One](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0069841)). Wichtig: Diese Studien zeigen Zusammenhänge in bestimmten Gruppen. Sie belegen nicht, dass soziale Netzwerke grundsätzlich schaden. Entscheidend scheint, wie wir sie nutzen: Wer vor allem scrollt und vergleicht, fühlt sich schlechter als jemand, der gezielt Menschen schreibt und Treffen verabredet.

## Der Vergleich macht es schwerer

Online sehen wir die Höhepunkte der anderen: Reisen, Feiern, große Freundesgruppen. Daneben wirkt das eigene Leben leer. Dabei verfügen die meisten dieser Menschen ebenfalls über wenige enge Beziehungen. Das Bild verzerrt, und es verstärkt den Gedanken, dass mit einem selbst etwas nicht stimmt.

## Einseitige Nähe

Folgen wir Creatorn und Podcasts, entsteht ein Gefühl von Vertrautheit, ohne dass die Person uns kennt. Die Medienforschung spricht von parasozialen Beziehungen. Der Begriff geht auf Horton und Wohl zurück, die ihn 1956 prägten. Solche Beziehungen sind nicht schlimm und können Trost spenden. Sie ersetzen aber keinen Menschen, der dich zurückruft.

## Was stattdessen hilft

Du musst das Smartphone nicht verteufeln. Nutze es als Werkzeug, um Menschen zu treffen, nicht um Treffen zu ersetzen.

Schreib einer konkreten Person und schlage ein Datum vor. Tritt einer Gruppe bei, die sich regelmäßig draußen trifft. Setz dir feste, kleine Zeitfenster für Social Media, etwa 30 Minuten am Tag. Und mach aus einer Online-Bekanntschaft schnell ein Treffen im echten Leben, am besten an einem öffentlichen Ort. Wie das gelingt, steht in [Online-Communities richtig nutzen](/ratgeber/online-communities-richtig-nutzen/).

## Ein Anfang, der klein bleiben darf

Fang mit einer Verabredung pro Woche an. Das ist wenig, und doch verändert es mit der Zeit, wen du regelmäßig siehst. Passende Gruppen findest du im [Verzeichnis](/entdecken/). Mehr zu Hintergründen und Studien: [Einsamkeit in Deutschland](/ratgeber/einsamkeit-in-deutschland-zahlen-und-ursachen/) und [Podcasts, Studien und Quellen](/ratgeber/einsamkeit-podcasts-studien-quellen/).

Wenn dich Einsamkeit stark belastet, hilft die Telefonseelsorge kostenlos und anonym unter 0800 111 0 111.'''),
 dict(slug='wandergruppen-finden', date='2026-11-02',
  title='Wandergruppen finden: So wanderst du gemeinsam statt allein',
  desc='Wie du eine Wandergruppe in deiner Nähe findest, worin sich Wandervereine und lockere Wandergruppen unterscheiden und worauf du beim ersten Mal achten solltest.',
  lead='Gemeinsam wandern ist ein leichter Einstieg ins Kennenlernen: Man läuft nebeneinander, hat Zeit zum Reden und ein gemeinsames Ziel. Hier erfährst du, wo du Gruppen findest und wie der erste Ausflug gelingt.',
  body='''## Wandergruppe, Wanderverein oder Wanderclub?

Wandervereine sind klassische Vereine, oft mit Mitgliedsbeitrag, festem Wanderprogramm und langer Tradition. Daneben gibt es lockere Wandergruppen und Wanderclubs, die sich über Instagram, Meetup oder Messenger-Gruppen verabreden und meist ohne Mitgliedschaft auskommen. Welche Form besser zu dir passt, erklärt der Beitrag [Verein oder lockere Gruppe](/ratgeber/verein-oder-lockere-gruppe/).

## Wo finde ich Wandergruppen in meiner Nähe?

Der einfachste Weg führt über die Städteseiten: Wähle deine Stadt und schau in die Kategorie Outdoor und Natur. Dort stehen Wandergruppen, Radtouren und Naturtreffs mit Treffzeit und Link. Gruppen, die bei Meetup oder in Social-Media-Kanälen aktiv sind, findest du außerdem über die [Suche](/entdecken/?kategorie=outdoor). Wenn in deiner Stadt noch keine Gruppe steht, lohnt der Blick in die [Online-Communities](/online/?kategorie=outdoor), dort verabreden sich oft Menschen aus der Region.

## Muss ich fit sein?

Nein. Viele Gruppen bieten kurze Touren für Einsteiger an und geben Strecke, Dauer und Höhenmeter vorab an. Frag im Zweifel nach der Länge und dem Tempo, dann weißt du, ob die Tour passt.

## Was brauche ich für den ersten Ausflug?

Feste Schuhe, Wetterkleidung und etwas zu trinken reichen für die meisten Touren. Je nach Jahreszeit kommen Mütze, Handschuhe oder Sonnenschutz dazu. Bei längeren Touren sind Proviant und ein geladenes Handy sinnvoll. Die Gruppe sagt dir in der Regel vorab, was du mitbringen sollst.

## Wie lerne ich beim Wandern Leute kennen?

Wechsle unterwegs ab und zu den Platz in der Gruppe, dann kommst du mit mehreren Menschen ins Gespräch. Bleib bei der Einkehr nach der Tour dabei, denn dort entstehen die meisten Kontakte. Mehr Ideen dazu findest du im Beitrag [Allein zum ersten Treffen](/ratgeber/allein-zum-ersten-treffen/).

## Sicherheit und Absprachen

Teile deine Route oder die Gruppenabsprache mit jemandem, informiere dich über Wetter und Wegverhältnisse und geh bei Unsicherheit lieber eine kürzere Runde. Bei Bergtouren solltest du Erfahrung und Ausrüstung vorab mit der Leitung klären.'''),
 dict(slug='freunde-finden-nach-dem-umzug', date='2026-12-06',
  title='Freunde finden nach dem Umzug: ein Plan für die ersten 90 Tage',
  desc='Neu in der Stadt und noch niemand da? Ein Plan für die ersten drei Monate: erste Kontakte, feste Termine und wie aus Bekannten Freunde werden.',
  lead='Nach einem Umzug fehlt nicht nur das gewohnte Umfeld, sondern auch die Routine, in der Freundschaften früher von selbst entstanden. Mit einem einfachen Plan holst du dir beides Schritt für Schritt zurück.',
  body='''## Warum es am Anfang so schwer ist

In der alten Stadt kanntest du Leute durch Schule, Studium, Job oder gemeinsame Freunde. Nach dem Umzug fällt das alles weg, und niemand erwartet dich irgendwo. Das ist normal und sagt nichts über dich. Es hilft, die ersten Monate wie ein Projekt zu behandeln: mit kleinen, machbaren Schritten statt mit dem Ziel, sofort neue beste Freunde zu finden.

## Woche 1 bis 2: Orientieren

Schau dir an, was es in deiner Stadt gibt, und suche dir zwei oder drei Gruppen aus, die zu dir passen. In der [Städteübersicht](/staedte/) findest du alle Communities nach Stadt und Thema. Wähle bewusst Treffen, die regelmäßig stattfinden, zum Beispiel ein wöchentlicher Lauftreff oder ein monatlicher Stammtisch. Einmalige Events sind schön, aber du siehst dort selten dieselben Leute wieder.

Trag dir die Termine direkt in den Kalender ein. Was dort steht, passiert eher, als was du dir nur vornimmst.

## Woche 3 bis 6: Feste Termine aufbauen

Geh mehrmals zur selben Gruppe. Menschen werden uns vertraut, wenn wir sie wiedersehen, und genau das macht den Unterschied zwischen einem netten Abend und einer Bekanntschaft. Nach dem dritten Besuch kennt man dein Gesicht, nach dem fünften wirst du vermisst.

Sag beim ersten Mal ruhig, dass du neu in der Stadt bist. Die meisten reagieren freundlich und stellen dich anderen vor. Gruppen speziell für Zugezogene findest du in der Kategorie [Neue Leute](/entdecken/?kategorie=leute).

## Woche 7 bis 12: Aus Bekannten Freunde machen

Jetzt geht es darum, den nächsten kleinen Schritt zu machen. Schlag nach dem Treffen einen Kaffee vor, frag jemanden, ob er oder sie nächste Woche mitkommt, oder lade zwei, drei Leute zu einem einfachen Abendessen ein. Nicht jede Einladung wird angenommen, das gehört dazu. Wichtig ist, dass du es regelmäßig versuchst.

Freundschaften entstehen, wenn Menschen wiederholt Zeit miteinander verbringen und dabei etwas Persönliches teilen. Einen guten Überblick dazu gibt der Beitrag [Kleine Kontakte, große Wirkung](/ratgeber/kleine-kontakte-grosse-wirkung/).

## Wenn es nicht gleich klickt

Nicht jede Gruppe passt. Wenn du nach drei Besuchen kein gutes Gefühl hast, probiere die nächste. Das ist kein Scheitern, sondern Auswahl. Halte lieber zwei Gruppen parallel am Laufen, als dich auf eine einzige zu verlassen.

Wenn dir der erste Schritt vor Ort schwerfällt, hilft ein Umweg über das Netz. Lokale Gruppen auf Discord, Telegram oder Reddit zeigen, wer in deiner Stadt aktiv ist. Wie das gut klappt, steht in [Online-Communities richtig nutzen](/ratgeber/online-communities-richtig-nutzen/).

## Typische Stolpersteine

Viele warten darauf, dass jemand sie anspricht. Besser ist es, selbst die erste Frage zu stellen, zum Beispiel wie lange jemand schon dabei ist. Andere sagen nach einem anstrengenden Tag ab und kommen dann nie in den Rhythmus. Setze dir deshalb eine kleine Regel: Du gehst hin und darfst nach einer Stunde wieder gehen. Meist bleibt man dann doch länger.

Mehr Mut für den ersten Besuch findest du in [Allein zum ersten Treffen](/ratgeber/allein-zum-ersten-treffen/).'''),
 dict(slug='stammtisch-finden-und-hingehen', date='2026-12-06',
  title='Allein zum Stammtisch: so klappt der erste Besuch',
  desc='Was ein Stammtisch ist, wie du einen in deiner Stadt findest und wie du beim ersten Mal ohne Bauchweh ins Gespräch kommst.',
  lead='Ein Stammtisch ist eine der einfachsten Arten, neue Leute kennenzulernen: Man trifft sich regelmäßig am selben Ort, und wer neu ist, setzt sich einfach dazu. Hier steht, wie du einen findest und wie der erste Abend gelingt.',
  body='''## Was ist ein Stammtisch?

Ein Stammtisch ist ein fester, wiederkehrender Treffpunkt, meist in einer Kneipe, einem Café oder Restaurant. Es gibt keine Mitgliedschaft und kein Programm. Man bestellt etwas, unterhält sich und geht, wann man möchte. Neben allgemeinen Stammtischen für Zugezogene gibt es viele zu bestimmten Themen, etwa für Sprachen, Technik, Fotografie, Gründerinnen und Gründer oder bestimmte Hobbys.

## So findest du einen Stammtisch in deiner Stadt

Am schnellsten geht es über ein Verzeichnis. Wähle in der [Städteübersicht](/staedte/) deine Stadt und schau in die Kategorie Neue Leute. Dort stehen Stammtische und offene Treffs mit Rhythmus und, wenn bekannt, Treffpunkt. Zusätzlich lohnt sich ein Blick in lokale Gruppen auf Meetup, Discord oder Telegram, weil dort oft kurzfristig Termine geteilt werden.

Prüfe vor dem Besuch kurz, ob das Treffen noch stattfindet. Termine verschieben sich, und manche Gruppen pausieren im Sommer oder rund um Feiertage.

## Vor dem ersten Besuch

Lies dir die Beschreibung durch und schau, ob es ein Thema gibt. Bei offenen Stammtischen brauchst du keine Vorbereitung. Überlege dir nur zwei, drei Sätze über dich, zum Beispiel was du beruflich machst, seit wann du in der Stadt bist und was du gern in deiner Freizeit tust. Dann hast du bei der Frage, was dich herführt, sofort eine Antwort.

Plane Zeit ein, um in Ruhe anzukommen. Wer pünktlich oder ein paar Minuten früher da ist, findet leichter einen Platz und ist nicht plötzlich der Letzte, der sich an einen vollen Tisch setzt.

## Am Abend selbst

Sag beim Ankommen, dass du zum ersten Mal da bist. Meist gibt es jemanden, der sich als Organisator zu erkennen gibt oder dich an den Tisch holt. Setz dich lieber zu einer kleinen Gruppe als in eine Ecke. Zuhören zählt genauso wie reden, und niemand erwartet, dass du die Unterhaltung führst.

Gute Gesprächseinstiege sind einfache Fragen:
- Wie lange seid ihr schon dabei?
- Was hat euch hierher gebracht?
- Gibt es in der Stadt einen Ort, den man unbedingt kennen sollte?

Du darfst auch nach einer Stunde wieder gehen. Das ist völlig in Ordnung und senkt den Druck deutlich.

## Danach: dranbleiben

Ein Stammtisch wirkt, weil man sich wiedersieht. Geh deshalb mindestens drei Mal hin, bevor du entscheidest, ob er zu dir passt. Beim zweiten Besuch kennst du schon ein paar Gesichter, beim dritten wirst du begrüßt. Tausche mit ein oder zwei Leuten Kontaktdaten aus und schlag vor, sich mal außerhalb des Stammtischs zu treffen.

Wenn kein passender Stammtisch existiert, kannst du selbst einen starten. Wie das geht, erklärt der Beitrag [Eigene Community starten](/ratgeber/eigene-community-starten/). Mehr Mut für den ersten Termin gibt dir [Allein zum ersten Treffen](/ratgeber/allein-zum-ersten-treffen/).'''),
 dict(slug='brettspielgruppe-finden-und-einsteigen', date='2026-12-06',
  title='Spieleabend und Brettspielgruppe finden: Einstieg ohne Vorkenntnisse',
  desc='So findest du Spieleabende, Brettspielcafés und Rollenspielrunden in deiner Stadt und kommst auch ohne Regelkenntnisse leicht dazu.',
  lead='Beim Spielen sitzt man zusammen am Tisch, hat ein gemeinsames Ziel und kommt ganz nebenbei ins Gespräch. Deshalb sind Spieleabende ein guter Weg, neue Leute kennenzulernen, auch wenn du nicht gern small talkst.',
  body='''## Welche Arten von Spielgruppen gibt es?

Offene Spieleabende sind der einfachste Einstieg. Man kommt vorbei, setzt sich an einen Tisch und spielt mit, was gerade gespielt wird. Häufig gibt es dort Spielesammlungen, und jemand erklärt dir ein Spiel. Dazu kommen Brettspielcafés, feste Runden für Strategie oder Kartenspiele, Schachtreffs, Quizabende sowie Pen-and-Paper- und Tabletop-Gruppen. Die letzten beiden treffen sich oft regelmäßig in derselben Besetzung, hier lohnt sich eine kurze Nachfrage, ob neue Leute willkommen sind.

## So findest du eine Gruppe

In unserem Verzeichnis findest du Spielgruppen in der Kategorie [Brett- und Rollenspiele](/entdecken/?kategorie=spiele). Wähle dort deine Stadt, dann siehst du Treffzeiten und Links. Ergänzend hilft ein Blick in lokale Spieleläden, Cafés und Discord-Server, denn dort hängen oft Termine für Runden aus. Manche Gruppen sind vor allem online aktiv, das ist ein guter Weg für den ersten Kontakt.

## Muss ich die Regeln schon kennen?

Nein. Gerade offene Spieleabende leben davon, dass auch Neue mitspielen. Sag beim Ankommen, dass du neu bist, dann setzt man dich an einen Einsteigertisch oder erklärt dir ein Spiel. Gute Einstiegsspiele sind meist kurz, haben wenige Regeln und lassen sich gut in der Gruppe spielen.

Wenn du Sorge hast, dass du den Ablauf aufhältst, sag es einfach offen. Die meisten Spielerinnen und Spieler erklären gern und freuen sich über frisches Blut.

## Was solltest du mitbringen?

Meist nichts. Spiele werden gestellt oder von anderen mitgebracht. Wenn du ein Lieblingsspiel hast, kannst du es mitnehmen und vorschlagen, das ist ein guter Gesprächsanlass. Informiere dich vorab, ob am Ort etwas bestellt werden muss, etwa in einem Café oder einer Bar.

## So kommst du leichter ins Gespräch

Das Spiel liefert die Themen. Du kannst nach Tipps zu Spielen fragen, was jemand zuletzt Gutes gespielt hat oder wie die Gruppe zusammengefunden hat. Wechsle zwischendurch den Tisch, dann lernst du mehr Menschen kennen. Und bleib ruhig noch eine Runde länger, denn am Ende des Abends wird meist am meisten geredet.

## Bei Rollenspielrunden

Pen-and-Paper-Runden brauchen etwas mehr Verbindlichkeit, weil die Geschichte über mehrere Abende läuft. Viele Gruppen bieten deshalb einzelne Probeabende oder Einsteigerrunden an. Frag vorab, ob ein Testabend möglich ist und ob du dafür etwas vorbereiten sollst.

Mehr Ideen für den Einstieg findest du in [Neu in der Stadt: 9 Wege, Leute kennenzulernen](/ratgeber/neu-in-der-stadt-leute-kennenlernen/).'''),
 dict(slug='sprachtandem-und-sprachcafe-finden', date='2026-12-06',
  title='Sprachtandem und Sprachcafé finden: Sprache üben und Leute kennenlernen',
  desc='Wie du ein Sprachtandem oder ein Sprachcafé in deiner Stadt findest, wie ein Treffen abläuft und worauf du beim ersten Mal achten solltest.',
  lead='Eine Sprache lernt man am besten im Gespräch, und nebenbei lernst du Menschen aus ganz verschiedenen Ländern kennen. Tandems und Sprachcafés sind dafür ein einfacher, lockerer Weg.',
  body='''## Tandem, Sprachcafé, Stammtisch: Was ist der Unterschied?

Beim **Tandem** treffen sich zwei Personen, die jeweils die Muttersprache der anderen lernen. Man spricht abwechselnd in beiden Sprachen und hilft sich gegenseitig. Ein **Sprachcafé** ist ein offenes Treffen mit mehreren Leuten, oft mit Tischen für verschiedene Sprachen. Ein **Sprachstammtisch** funktioniert ähnlich, ist aber meist an einem festen Ort und Termin, zum Beispiel einmal im Monat in einer Kneipe.

Für den Einstieg eignet sich ein Sprachcafé am besten, weil du dort mehrere Menschen triffst und kein Gespräch zu zweit führen musst.

## So findest du Treffen in deiner Stadt

In unserem Verzeichnis gibt es die Kategorie [Sprachen und Austausch](/entdecken/?kategorie=sprachen). Wähle dort deine Stadt, dann findest du Sprachcafés, Tandem-Treffs und Stammtische mit Terminen. Auch Volkshochschulen, Unis und internationale Zentren bieten oft offene Treffen an. Online gibt es Tandem-Plattformen und Gruppen auf Discord und Telegram, die ersten Kontakt herstellen.

## Welches Niveau brauchst du?

Die meisten Sprachtreffs sind für alle Niveaus offen. Einsteiger sind willkommen, und oft gibt es Tische für verschiedene Stufen. Wichtig ist nicht Perfektion, sondern dass du ins Sprechen kommst. Fehler gehören dazu, und die anderen Teilnehmenden kennen das aus eigener Erfahrung.

## So läuft ein gutes Tandem

Vereinbart von Anfang an, wie die Zeit aufgeteilt wird. Eine einfache Regel: die erste Hälfte in der einen Sprache, die zweite Hälfte in der anderen. Legt fest, ob ihr Fehler sofort korrigieren wollt oder lieber am Ende gesammelt. Bereite zwei, drei Themen vor, etwa Alltag, Reisen oder Essen, falls das Gespräch stockt.

Triff dich für das erste Mal an einem öffentlichen Ort, zum Beispiel in einem Café. Das ist angenehm für beide und gibt dem Treffen einen entspannten Rahmen.

## Tipps für den ersten Besuch

Komm ohne Erwartung, alles perfekt zu sprechen. Sag, in welcher Sprache du üben möchtest, und frag, wer dieselbe Sprache spricht. Stell offene Fragen, etwa wie jemand in die Stadt gekommen ist oder was ihm hier gefällt. Und bleib dran: Wer ein paar Mal wiederkommt, merkt schnell Fortschritte und hat bald bekannte Gesichter am Tisch.

## Warum das auch für neue Kontakte gut ist

Weil das Üben der Sprache der Anlass ist, entsteht kein Druck, interessant sein zu müssen. Die Sprache liefert Gesprächsstoff, und viele Teilnehmende sind selbst neu in der Stadt. Genau das macht Sprachtreffs zu einem guten Ort für erste Kontakte. Mehr Ideen findest du in [Neu in der Stadt: 9 Wege, Leute kennenzulernen](/ratgeber/neu-in-der-stadt-leute-kennenlernen/).'''),
 dict(slug='remote-arbeiten-anschluss-finden', date='2026-12-06',
  title='Remote arbeiten und Anschluss finden: Tipps gegen Einsamkeit im Homeoffice',
  desc='Wer von zu Hause oder unterwegs arbeitet, trifft schnell zu wenige Menschen. Ideen für Coworking, Gruppen am Feierabend und gemeinsames Wohnen auf Zeit.',
  lead='Remote zu arbeiten bringt Freiheit, aber auch weniger zufällige Begegnungen. Wer allein vor dem Laptop sitzt, braucht bewusst gewählte Kontakte. Diese Ideen helfen, Alltag und Anschluss zu verbinden.',
  body='''## Warum fehlt im Homeoffice oft der Anschluss?

Im Büro entstehen Gespräche nebenbei: an der Kaffeemaschine, in der Mittagspause, auf dem Flur. Im Homeoffice fällt das weg. Man arbeitet konzentriert, ist aber den ganzen Tag allein. Das fühlt sich anfangs ruhig an, kann aber mit der Zeit drücken. Besonders schwer ist es, wenn du zusätzlich neu in einer Stadt bist oder viel reist.

## Schaffe feste Orte und Zeiten

Menschen brauchen Rhythmus. Plane deshalb bewusst Termine mit anderen ein, zum Beispiel einen festen Coworking-Tag pro Woche, eine Mittagsrunde oder ein gemeinsames Frühstück. Viele Cafés und Coworking-Spaces haben offene Tage, an denen man ohne Mitgliedschaft vorbeischauen kann. Die gleichen Gesichter siehst du dort mit der Zeit immer wieder.

## Gruppen am Feierabend

Gleichzeitig hilft alles, was nach der Arbeit stattfindet: ein Lauftreff, ein Spieleabend, ein Stammtisch oder ein Kurs. Wähle etwas, das sich von deinem Arbeitsalltag unterscheidet und bei dem du nicht über Arbeit sprechen musst. In unserem Verzeichnis findest du Gruppen nach Stadt und Thema in der [Städteübersicht](/staedte/). Besonders gut passen feste, wöchentliche Treffen, weil sie deinen Tag strukturieren.

## Online und vor Ort verbinden

Remote-Communities auf Discord, Slack oder Telegram sind eine gute Ergänzung, ersetzen aber das persönliche Treffen nicht. Nutze sie, um Menschen in deiner Stadt zu finden und Treffen zu verabreden. Wie du Online-Gruppen sinnvoll nutzt, erklärt der Beitrag [Online-Communities richtig nutzen](/ratgeber/online-communities-richtig-nutzen/).

## Gemeinsam wohnen und arbeiten auf Zeit

Wer ortsunabhängig arbeitet, kann seinen Alltag auch mit anderen teilen: für ein paar Wochen, für einige Monate oder dauerhaft. In einem gemeinsamen Haus arbeitet man nebeneinander, kocht abends zusammen und unternimmt am Wochenende etwas. Das ist Urlaub, Workation oder Alltag in Gesellschaft, je nachdem, wie lange du bleibst. Genau dafür bauen wir [Community Houses](/community-houses/) auf: Wir bringen Menschen zusammen, die vom Alter, den Interessen und der Dauer her zueinander passen.

## Kleine Gewohnheiten, die helfen

- Nimm dir jeden Tag mindestens eine Begegnung mit einem Menschen vor, auch wenn es nur ein Gespräch beim Bäcker ist.
- Verabrede dich zu einem Video-Arbeitstermin mit jemandem, der ebenfalls remote arbeitet. Man arbeitet still nebeneinander und plaudert in den Pausen.
- Geh mittags raus, auch für zehn Minuten.
- Sag Einladungen zu, wenn du zögerst. Die zweite kommt oft nur nach der ersten Zusage.

Wenn du merkst, dass dich die Einsamkeit stark belastet, lies auch den Beitrag [Einsamkeit: den Teufelskreis durchbrechen](/ratgeber/einsamkeit-teufelskreis-durchbrechen/).'''),
 dict(slug='leute-kennenlernen-ohne-alkohol', date='2026-12-06',
  title='Leute kennenlernen ohne Alkohol: 8 Ideen für entspannte Treffen',
  desc='Du trinkst nicht oder nur selten und suchst trotzdem Anschluss? Acht Ideen für Treffen, bei denen Alkohol keine Rolle spielt, und wie du dich dort wohlfühlst.',
  lead='Viele Treffs drehen sich um Bars und Kneipen. Das schreckt manche ab, die keinen Alkohol trinken oder einfach lieber etwas anderes unternehmen. Dabei gibt es viele Formate, bei denen man gut ins Gespräch kommt.',
  body='''## 1. Sport und Bewegung

Lauftreffs, Radgruppen, Yoga oder Klettern verbinden, und man redet nebenbei. Viele Gruppen sind für Einsteiger gedacht. Schau in die Kategorie [Sport und Fitness](/entdecken/?kategorie=sport) und finde deinen Rhythmus.

## 2. Wandern und Spazierengehen

Draußen fällt das Gespräch leichter, weil man nebeneinander statt gegenübersitzt. Wandergruppen und Spaziertreffs gibt es für jedes Tempo. Tipps dazu stehen in [Wandergruppen finden](/ratgeber/wandergruppen-finden/).

## 3. Brett- und Kartenspiele

Spieleabende liefern Gesprächsstoff und ein gemeinsames Ziel. Getränke spielen dort eine Nebenrolle. Mehr dazu in [Spieleabend und Brettspielgruppe finden](/ratgeber/brettspielgruppe-finden-und-einsteigen/).

## 4. Kreative Treffs und Workshops

Zeichnen, Töpfern, Nähen, Fotografieren: Wer gemeinsam etwas macht, hat sofort ein Thema. Beliebt sind offene Zeichenrunden und Handwerkstreffs. Dein Einstieg ist die Kategorie [Kunst und Handwerk](/entdecken/?kategorie=kunst).

## 5. Sprachcafés

Beim Sprachcafé trinkt man Kaffee oder Tee und übt eine Sprache. Der Fokus liegt auf dem Gespräch. Lies dazu auch [Sprachtandem und Sprachcafé finden](/ratgeber/sprachtandem-und-sprachcafe-finden/).

## 6. Ehrenamt und Gemeinschaftsprojekte

Gemeinschaftsgarten, Repair Café oder Tierschutz: Beim gemeinsamen Anpacken entstehen Gespräche von allein, und du bist gleichzeitig nützlich.

## 7. Frühstücks- und Brunchtreffs

Treffen am Vormittag haben meist eine ruhigere Atmosphäre als abendliche Kneipenrunden. Manche Gruppen laden zum gemeinsamen Frühstück oder Kaffeetrinken ein, andere zu einem Spaziergang mit anschließendem Brunch.

## 8. Lesekreise und Buchclubs

Ein Buch gibt den Rahmen vor, und man lernt Menschen mit ähnlichen Interessen kennen. Die Treffen finden oft in Cafés oder Buchläden statt.

## Wie gehst du mit der Frage um, was du trinkst?

Bestelle einfach, was du möchtest, ohne dich zu erklären. Ein Wasser, eine Schorle oder ein alkoholfreies Bier fällt in den meisten Gruppen gar nicht auf. Wenn jemand nachfragt, reicht ein kurzes, freundliches Nein danke. Wenn du magst, kannst du ergänzen, dass du gerade gern klar bleibst. Die meisten Leute interessiert das deutlich weniger, als man vorher denkt.

Wenn du unsicher bist, ob ein Treffen alkoholfrei funktioniert, frag vorab bei den Organisatoren nach oder lies die Beschreibung. Viele Gruppen schreiben ausdrücklich dazu, dass jede und jeder willkommen ist.

Weitere Wege zum Anschluss findest du in [Neu in der Stadt: 9 Wege, Leute kennenzulernen](/ratgeber/neu-in-der-stadt-leute-kennenlernen/).'''),
]

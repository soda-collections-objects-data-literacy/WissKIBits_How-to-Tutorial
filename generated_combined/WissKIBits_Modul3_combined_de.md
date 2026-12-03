<!--

author: Canan Hastik (0000-0003-1729-4642)

author: Gudrun Schwenk (0009-0002-3156-8339)

email: info@igsd-ev.de

version: v1.0.0

language: de

icon: https://raw.githubusercontent.com/soda-collections-objects-data-literacy/WissKIBits_How-to-Tutorial/refs/heads/main/assets/SODa-Logo_Wort-Bild_RGB.png

link: https://raw.githubusercontent.com/soda-collections-objects-data-literacy/WissKIBits_How-to-Tutorial/refs/heads/main/soda.css

license: CC BY 4.0 <https://creativecommons.org/licenses/by/4.0/>

comment: Dieses Modul ist Teil des How-to-Tutorials „Ontologiegestützte Modellierung von Forschungsdaten“. Das Tutorial vermittelt am Beispiel einer Computerspielsammlung schrittweise die Entwicklung eines semantischen Datenmodells auf Grundlage des CIDOC CRM und dessen Umsetzung mit WissKI.



title: WissKI Bits: Ontologiebasierte Modellierung von Forschungsdaten

module: Vom Diagramm zu Pfaden – erläutern und anwenden

unit: Combined Module 3

description: Das SODa How-to-Tutorial vermittelt am Beispiel einer Computerspielsammlung Grundlagen und praktische Arbeitsschritte der ontologiegestützten Modellierung von Forschungsdaten. Die Lernenden entwickeln ein semantisches Datenmodell auf Grundlage des CIDOC CRM und setzen dieses schrittweise mit Protégé, Draw.io und WissKI um.



keywords: WissKI, CIDOC CRM, Ontologie, Domänenontologie, semantische Modellierung, Forschungsdaten, Forschungsdatenmanagement, OER

community: Wissenschaftliche Kommunikationsinfrastruktur (WissKI) und Sammlungen, Objekte, Datenkompetenzen (SODa)

PublicationDate: 2026-11-05

LearningResourceType: How-to-Tutorial

--->

# WissKI Bits: Ontologiebasierte Modellierung von Forschungsdaten

**DATENMODELL ENTWICKELN UND IMPLEMENTIEREN AM BEISPIEL** 

Modul 3 (M3): **Vom Diagramm zu Pfaden – erläutern und anwenden**

Einheit 0 (E0): **Willkommen, Zielsetzung und Ablauf**

**Dauer:** ~ 10 Min.

---

## Willkommen bei WissKI Bits: Ontologiebasierte Modellierung von Forschungsdaten

In Modul 1: Von der Sammlung über Modellierentscheidungen zum Diagramm – verstehen und erklären haben Sie eine konzeptuelle Modellskizze entwickelt und diese in Modul 2: Modellieren mit CIDOC CRM – verstehen und anwenden formal mit CIDOC CRM und in Protégé umgesetzt.

In diesem **Modul 3: Vom Diagramm zu Pfaden – erläutern und anwenden** bereiten Sie dieses Modell für die Nutzung in WissKI vor. Sie überführen die formale Ontologiestruktur schrittweise in eine **technisch nutzbare Struktur aus semantischen Pfaden und Pfadgruppen**. Am Beispiel der Computerspielsammlung vervollständigen Sie ein semantisches Diagramm in Draw.io, transformieren dieses in eine WissKI-Pathbuilder-XML-Datei und untersuchen die importierten Pfade und Pfadgruppen in WissKI.

Anhand des Sammlungsobjektes **Zelda** untersuchen Sie, wie Klassen, Eigenschaften und deren Beziehungen als vollständige semantische Pfade in einem Diagramm dargestellt werden können.

> Worum geht es in dem Modul?
>
> In diesem Modul überführen Sie eine formale Ontologiestruktur in eine technisch nutzbare Pfadstruktur in WissKI.
> 
> Ontologie → Draw.io-Diagramm → Pathbuilder-XML → Pfade und Pfadgruppen in WissKI
>
> Sie lernen, wie ein semantisches Diagramm für die Transformation vorbereitet, die benötigte XML-Datei erzeugt und die importierte Pfadstruktur anhand des Ausgangsmodells überprüft werden kann.

---

## Leitfrage

Die Leitfrage, die uns durch dieses Modul begleitet, lautet:

> **Wie kann ein semantisches Datenmodell in eine valide und in WissKI nutzbare Struktur aus Pfaden und Pfadgruppen überführt werden?**

---

## Zielsetzung des Moduls

In diesem Modul lernen Sie, wie ausgewählte Teile der in Modul 2 formal umgesetzten Domänenontologie für die Nutzung in WissKI aufbereitet werden können.

Am Ende des Moduls sind Sie in der Lage,

- einen ausgewählten Modellausschnitt mithilfe von Draw.io nach vorgegebenen Modellierungsregeln zu visualisieren,
- die für die Konvertierung benötigte Diagrammstruktur und die zugehörigen Attributwerte anzuwenden,
- eine Draw.io-XML-Datei bereitzustellen und mithilfe des Webdienstes „Draw.io diagrams to WissKI pathbuilders“ in eine WissKI-Pathbuilder-XML-Datei zu transformieren,
- die benötigten Ontologien und die erzeugte Pfadstruktur in WissKI einzubinden sowie
- die importierten Pfade und Pfadgruppen zu analysieren und mit dem Ausgangsmodell abzugleichen.
- die erzeugten Bundles und Fields zu prüfen und erste Daten zum Beispielobjekt zu erfassen,
- den Zusammenhang zwischen semantischem Pfad, Eingabefeld und konkretem Datenwert an einem Beispiel zu erläutern.
 
---

## Ablauf des Moduls

**Gesamtdauer Modul 3: ca. 90 Min.**

| Einheit | Inhalt | Dauer |
|---|---|---:|
| M3E0 | [Willkommen, Zielsetzung und Ablauf](#willkommen-zielsetzung-und-ablauf) | 10 Min. |
| M3EÜ1 | [Semantische Datenmodelle visualisieren](#semantische-datenmodelle-visualisieren) | 35 Min. |
| M3EÜ2 | [Transformation semantischer Modelle in WissKI-Pfade](#transformation-semantischer-modelle-in-wisski-pfade) | 45 Min. |
|  | **Gesamt** | **90 Min.** |

---

## Lernziele des Moduls

Nach Abschluss von Modul 3 können die Teilnehmenden…

### EÜ1. Semantische Datenmodelle visualisieren

- Software zur Visualisierung einer Domänenontologie benennen. (LZ-ID SODa\_03\_007\_0812)
- Software zur Visualisierung einer Domänenontologie erläutern. (LZ-ID SODa\_03\_007\_0813)
- Begriff Visualisierung erläutern. (LZ-ID SODa\_03\_007\_0851)
- Nutzen von Visualisierungen erläutern. (LZ-ID SODa\_03\_007\_0852)
- Nutzen einer Software zur Visualisierung einer Domänenontologie benennen. (LZ-ID SODa\_03\_007\_0814) 
- unter Anleitung Software zur Visualisierung einer Domänenontologie anwenden. (LZ-ID SODa\_03\_007\_0815)
- Kernentitäten (Objekt/Person/Ort/Zeit/Ereignis) einer Objektsammlung benennen. (LZ-ID SODa\_03\_007\_0806)
- Kernentitäten (Objekt/Person/Ort/Zeit/Ereignis) einer Objektsammlung anwenden. (LZ-ID SODa\_03\_007\_0811)
- Regeln zur Modellierung einer Domänenontologie mit einer Visualisierungssoftware benennen. (LZ-ID SODa\_03\_007\_0820)
- Regeln zur Modellierung einer Domänenontologie mit einer Visualisierungssoftware anwenden. (LZ-ID SODa\_03\_007\_0816)
- Attributwerte an vordefinierten Klassen der Domänenontologie in einer Visualisierungssoftware anwenden. (LZ-ID SODa\_03\_007\_0817)

### EÜ2. Transformation semantischer Modelle in WissKI-Pfade

- WissKI Pathbuilder als Werkzeug zur Defintion einer Ontologiestruktur erläutern. (LZ-ID SODa\_03\_007\_0804)
- unter Anleitung die Datenkonvertierung einer Visualisierungssoftware in ein nachnutzbares Dateiformat anwenden. (LZ-ID SODa\_02\_005\_0298a)
- unter Anleitung WissKI Pathbuilder als Werkzeug zum Import einer domänenspezifischen Ontologiestruktur (Pathbuilder-XML-Datei im WissKI-Pathbuilder) anwenden. (LZ-ID SODa\_03\_007\_0818)
- unter Anleitung die importierte domänenspezifische Ontologiestruktur im WissKI-Pathbuilder analysieren. (LZ-ID SODa\_03\_007\_0819)
- ein Werkzeug ("gnm-service: Draw.io diagrams to WissKI pathbuilders") zur Dateikonvertierung benennen. (LZ-ID SODa\_02\_005\_0317) 
- unter Anleitung ein Werkzeug ("gnm-service: Draw.io diagrams to WissKI pathbuilders") zur Dateikonvertierung anwenden. (LZ-ID SODa\_02\_005\_0318)

---

## Lernweg im Modul

Ausgehend von der formalen Ontologiestruktur aus Modul 2 durchlaufen die Teilnehmenden folgende Schritte:

**Semantisches Datenmodell visualisieren (M3EÜ1):** 
Ausgewählte Klassen und Eigenschaften der Domänenontologie in einem strukturierten Draw.io-Diagramm darstellen.
 
↓

**Diagramm überprüfen (M3EÜ1):** 
Verbindungen und Attributwerte überprüfen, die für die Transformation benötigt werden. 

↓
  
**Pathbuilder-XML erzeugen (M3EÜ2):**
 Die Draw.io-XML-Datei in eine WissKI-Pathbuilder-XML-Datei transformieren. 

↓
 
**Ontologie und Pfadstruktur in WissKI einbinden (M3EÜ2):** 
Die benötigten Ontologien einbinden und die erzeugte Datei in den WissKI Pathbuilder importieren.

↓
   
**Pfade und Pfadgruppen analysieren (M3EÜ2):** 
Die importierte Pfadstruktur untersuchen und mit dem Ausgangsdiagramm vergleichen.

↓

**Eingabestrukturen prüfen und erste Daten erfassen (M3EÜ2):**
Die erzeugten Bundles und Fields prüfen, einen ersten Datensatz zum Beispielobjekt speichern und den Titelwert mit dem zugehörigen semantischen Pfad vergleichen.

↓

**Ergebnis:**
Ein ausgewählter Teil des semantischen Domänenmodells liegt als nutzbare Pfadstruktur in WissKI vor.

---

## Arbeitsweise und Beispiel

Das Modul verbindet kurze fachliche und methodische Inputs mit Demonstrationen und angeleiteten praktischen Übungen. Entscheidend ist eine nachvollziehbare und wiederholbare Verarbeitungskette vom semantischen Datenmodell zur Pfadstruktur in WissKI.

- Unser gemeinsames Beispiel ist weiterhin das Sammlungsobjekt **The Legend of Zelda: A Link to the Past** und das in den Modulen 1 und 2 entwickelte semantische Domänenmodell.
- Sie arbeiten mit einem vorbereiteten Draw.io-Diagramm, ergänzen fehlende Klassen und Eigenschaften und überprüfen die für die Transformation benötigten Verbindungen und Attributwerte.
- Anschließend transformieren Sie das Diagramm mithilfe des GNM Webservice **Draw.io diagrams to WissKI pathbuilders** und importieren die erzeugte Datei in WissKI.
- Abschließend vergleichen Sie die importierten Pfade und Pfadgruppen mit dem Ausgangsdiagramm und den fachlichen Informations- und Abfrageanforderungen.

---

## Voraussetzungen

Vorausgesetzt werden die Inhalte und Arbeitsergebnisse aus Modul 1 und Modul 2 oder vergleichbare Grundkenntnisse der semantischen Modellierung.

Die Teilnehmenden sollten…

- Konzepte, Ereignisse und Beziehungen einer Domäne identifizieren können,
- das Grundprinzip der ereigniszentrierten Modellierung mit CIDOC CRM verstanden haben,
- mit Klassen, Eigenschaften und Scope Notes des CIDOC CRM vertraut sein,
- wissen, wie domänenspezifische Konzepte als Subklassen bestehender CIDOC-CRM-Klassen modelliert werden können,
- sowie Zugriff auf die in Modul 2 M2EÜ: Semantische Modellellierung mit CIDOC CRM entwickelte Ontologiestruktur oder die bereitgestellte Beispielontologie haben.

Vorkenntnisse im Umgang mit dem WissKI Pathbuilder sind nicht erforderlich. Seine grundlegenden Funktionen werden im Laufe des Moduls eingeführt.

> **Für die praktische Anwendung werden bereitgestellt:**
>
> - ein Computer mit Internetzugang,
> - Zugriff auf [diagrams.net (Draw.io)](https://app.diagrams.net/),
> - die vorbereitete [Draw.io-XML-Lücken-Diagramm](https://github.com/soda-collections-objects-data-literacy/WissKIBits_How-to-Tutorial/blob/main/WissKIBits_Modul3/assets/Gruppe_A.drawio.xml),
> - Zugriff auf den Konvertierungsdienst [Draw.io diagrams to WissKI pathbuilders](https://isl.ics.forth.gr/gnm_services),
> - Zugang zu einer WissKI-Instanz über den [SODa Semantic Co-Working Space (SCS)](https://manager.scs.sammlungen.io/de),
> - sowie die im Tutorial verwendete [Games Charcteristics Domänenontologie](https://games.m-e-g-a.org/ontology/game_characteristics/1.0/Game_characteristics_v1.0.3.rdf) und Referenzontologie [Erlangen CRM / OWL](https://erlangen-crm.org/ontology/ecrm/ecrm_240307.owl).

---

## Ergebnis des Moduls

Am Ende von Modul 3 haben Sie den Workflow vom semantischen Datenmodell zu einer nutzbaren Pfadstruktur in WissKI durchlaufen.

> **Was nehmen Sie aus dem Modul mit?**
> 
> - ein nach den vorgegebenen Regeln vervollständigtes semantisches [Draw.io-Diagramm](../WissKIBits_Modul3/assets/GamesDrawioDiagramm.png),
> - eine exportierte [Draw.io-XML-Datei](https://isl.ics.forth.gr/gnm_services/files/examples/diagrams_to_pathbuilders/WissKIBits.drawio.xml),
> - eine durch den Konvertierungsdienst "Draw.io diagrams to WissKI pathbuilders" erzeugte [WissKI-Pathbuilder-XML-Datei](https://isl.ics.forth.gr/gnm_services/files/examples/diagrams_to_pathbuilders/DrawioPathBuilderExampleOutput_WissKIBits.xml),
> - eine in WissKI importierte Struktur aus Pfaden und Pfadgruppen,
> - sowie eine dokumentierte Prüfung der importierten Struktur anhand des Ausgangsmodells und ausgewählter fachlicher Abfragefragen.
> - geprüfte Bundles und Fields für die Datenerfassung,
> - einen ersten gespeicherten Datensatz zum Beispielobjekt.

Die importierte Pfadstruktur bildet die Grundlage für die Generierung von sogenannten Drupal-Bundles, -Feldern und -Dateneingabeformularen sowie für die anschließende Erfassung und Abfrage semantisch strukturierter graphenbasierter Forschungsdaten in WissKI.

---

## Ausblick

Mit Modul 3 wird der Lernweg von der konzeptuellen Modellskizze über die formale Ontologiestruktur bis zur technischen Implementierung ausgewählter Teile des semantischen Datenmodells fortgeführt.

In weiterführenden Arbeitsschritten können aus den importierten Pfaden und Pfadgruppen Dateneingabestrukturen in WissKI generiert und Beispieldaten anhand der ursprünglichen Forschungs- und Abfragefragen untersucht werden.

In weiterführenden Arbeitsschritten können Sie zusätzliche Konzepte und Pfade ergänzen, Eingabestrukturen anpassen und weitere Forschungs- und Sammlungsdaten erfassen. Die systematische Abfrage der Daten kann anschließend vertieft werden.

> **Wie geht es weiter?**
>
> In der nächsten Einheit M3EÜ1: Semantische Datenmodelle visualisieren lernen Sie, wie ausgewählte Teile einer Domänenontologie mithilfe von Draw.io visualisiert und für die anschließende Transformation vorbereitet werden können.

---

## Redaktionelle Hinweise

* Die Zeitplanung ist auf insgesamt 90 Minuten abgestimmt. Da beide Facheinheiten praktische Aufgaben enthalten, sollte die Dauer nach einem Testlauf überprüft werden.




---

## Semantische Domänenontologie visualisieren

**DATENMODELL ENTWICKELN UND IMPLEMENTIEREN AM BEISPIEL** 

Modul 3 (M3): **Vom Diagramm zu Pfaden – Erläutern und anwenden**

Übungseinheit (EÜ1): **Semantische Domänenontologie visualisieren**  

**Dauer:** ~ 35 Min.

**Lernziele:**

Teilnehmende können...

- Software zur Visualisierung einer Domänenontologie benennen. (LZ-ID SODa\_03\_007\_0812)
- Software zur Visualisierung einer Domänenontologie erläutern. (LZ-ID SODa\_03\_007\_0813)
- Begriff Visualisierung erläutern. (LZ-ID SODa\_03\_007\_0851)
- Nutzen von Visualisierungen erläutern. (LZ-ID SODa\_03\_007\_0852)
- Nutzen einer Software zur Visualisierung einer Domänenontologie benennen. (LZ-ID SODa\_03\_007\_0814) 
- unter Anleitung Software zur Visualisierung einer Domänenontologie anwenden. (LZ-ID SODa\_03\_007\_0815)
- Kernentitäten (Objekt/Person/Ort/Zeit/Ereignis) einer Objektsammlung benennen. (LZ-ID SODa\_03\_007\_0806)
- Kernentitäten (Objekt/Person/Ort/Zeit/Ereignis) einer Objektsammlung anwenden. (LZ-ID SODa\_03\_007\_0811)
- Regeln zur Modellierung einer Domänenontologie mit einer Visualisierungssoftware benennen. (LZ-ID SODa\_03\_007\_0820)
- Regeln zur Modellierung einer Domänenontologie mit einer Visualisierungssoftware anwenden. (LZ-ID SODa\_03\_007\_0816)
- Attributwerte an vordefinierten Klassen der Domänenontologie in einer Visualisierungssoftware anwenden. (LZ-ID SODa\_03\_007\_0817)

---

### Visualisierung einer Domänenontologie als Diagramm mit Draw.io

In dieser Einheit wird das in Modul 1: Von der Sammlung über Modellierentscheidungen zum Diagramm – verstehen und erklären und Modul 2: Modellieren mit CIDOC CRM – verstehen und anwenden entwickelte Datenmodell als Diagramm in Draw.io (Draw.io LTD., 2026) visualisiert. 

Das entwickelte Draw.io-Diagramm bildet die **Voraussetzung für die (halb-)automatisierte Pipeline** zur Erstellung eines **WissKI Pathbuilders**.

Das Visualisieren in Draw.io ist somit nicht nur eine **Visualisierungsübung**, sondern gleichzeitig ein **expliziter Modellierungsschritt**, um **Modellierungsentscheidungen zu kommunizieren, auszuhandeln und ein gemeinsames Verständnis über semantische Strukturen zu ermöglichen und zu fördern.**

---

### Begriffsdefinition

**Visualisierung**

Visualisierungen sind bildliche Darstellungen von Sachverhalten, die deren Verständnis befördern sollen. 

"In den Geisteswissenschaften werden Visualisierungen als Illustrationen, als Gedächtnisstützen für bekannte Sachverhalte, bei der Organisation von Wissen, sowie als Erkenntnismittel in der Vermittlung und Erzeugung von (neuem) Wissen eingesetzt." (Freyberg, 2023) 

"Zum Lernen sind Visualisierungen insbesondere dann geeignet, wenn der zu vermittelnde Gegenstand verbal nur schwer vermittelbare Eigenschaften aufweist." (Scheiter, 2021)

Sie werden daher begleitend zum  Wissenserwerb eingesetzt, um Inhalte konkreter und besser verständlich zu machen und Strukturen zu verdeutlichen. (Levin et al., 1987)


---

### Nutzen von Draw.io

Draw.io wird eingesetzt um...

- **Klassen (Entities) und ihre Beziehungen (Properties)** klar zu definieren,
- eine **Domänenlogik mit ihren semantischen Zusammenhängen** sichtbar und diskutierbar zu machen,  
- Domänenmodelle **kollaborativ und transparent** zu entwickeln,  
- eine **Domänenontologie vor dem Import in WissKI** zu prüfen,  
- **semantische Modellierungsentscheidungen** zu reflektieren und abzusichern.

Besonders in kollaborativen Projekten erleichtert Draw.io die **Abstimmung zwischen Fachexpert\*innen, Datenmodellierenden und Entwickler\*innen**, da semantische Entscheidungen visuell nachvollziehbar und dokumentierbar sind und bleiben.

---

### Beispiel

Die bisherigen Fragen haben verdeutlicht, welche zentralen Konzepte der Beispieldomäne relevant sind und wie sie fachlich eingeordnet werden können.

Im nächsten Schritt geht es nicht mehr um das Erkennen oder Benennen dieser zentralen Konzepte, sondern darum, diese Auswahl in eine **formalisierte Pfadstruktur** zu überführen:

- Wie werden die zentralen Konzepte semantisch korrekt miteinander verknüpft?
- Wie entsteht daraus eine formalisierte Pfadstruktur, die in Form von **Pfaden und Pfadgruppen im WissKI Pathbuilder** nutzbar ist?

Dazu wird das konzeptionelle Domänenmodell nun **visuell und formal in Draw.io** umgesetzt.  


<table>
  <tr>
    <td><img src="../WissKIBits_Modul3/assets/MusterDrawio.png" width="100%"></td>
  </tr>
</table>


> **Abbildung:** Die Grafik zeigt, wie der Ausschnitt der Beispieldomäne in CIDOC CRM umgesetzt werden kann.

---

### Quiz

Welche zentralen Konzepte sind im Kontext von Spielemerkmalen und narrativen Elemeten für das Beispielobjekt relevant?

Die folgenden Fragen dienen dazu, die zentralen Konzepte der Domäne noch einmal zu aktivieren und helfen die anschließende Modellierungsaufgabe besser einzuordnen:

#### Welches Beispielobjekt wird im Modul verwendet? 

* [( )] Ein PC-Spiel: *Minecraft*
* [(x)] Ein SNES-Spiel: *The Legend of Zelda: A Link to the Past*
* [( )] Eine PlayStation-Konsole: *PS1*
* [( )] Ein Arcade-Automat: *Pac-Man*

#### Welche semantische Annahme wird im Beispiel explizit gemacht?

* [( )] Das Spiel ist „Open World“
* [(x)] Der Titel des Objekts wird als *The Legend of Zelda: A Link to the Past* festgelegt
* [( )] Das Spiel ist eine „Collector’s Edition“
* [( )] Die Plattform ist „PC“

#### Welche der folgenden Konzepte zählen zu den **Spielmerkmalen**?

* [[ ]] Perspektive
* [[X]] Genre
* [[X]] Edition
* [[X]] Plattform
* [[ ]] Hersteller

#### Welche der folgenden Konzepte zählen zu den **narrativen Elementen**?

* [[X]] Perspektive
* [[X]] Spielbeschreibung
* [[X]] Charaktere
* [[ ]] Plattform
* [[ ]] Genre

----

### Aufgabe 

**Arbeitsform:** Einzelarbeit   

**Material:** eigenes Laptop

**Zeit:** 20 Min.

**Aufgabe:** Vervollständigen Sie das Diagramm, indem Sie die fehlenden **Knoten und Kanten** mit geeigneten Klassen (Entities) und passenden Beziehungen (Properties) ergänzen.

---

#### Das vorbereitete Diagramm vervollständigen

> 1. Klicken Sie mit der rechten Maustaste auf den Link [**Draw.io-Lückendiagramm**](../WissKIBits_Modul3/assets/Gruppe_B.drawio.xml) und wählen Sie **„Ziel speichern unter …“**, um die vorbereitete Datei **Gruppe_B.drawio.xml** herunterzuladen.
> 2. Öffnen Sie die heruntergeladene XML-Datei in **[Draw.io](https://app.diagrams.net/)**.
> 3. Suchen Sie nach **vier** Platzhaltern `(???)`.
> 4. Ersetzen Sie diese Platzhalter `(???)` durch folgende Klassen und Beziehungen:
>    - `P102_has_title`,
>    - `P1 is identified by`,
>    - `P190 has symbolic content`,
>    - `mega:E41_Game_Character_Name`.
> 5. Prüfen Sie, ob die Klassen und Beziehungen **vollständige semantische Pfade** bilden, siehe hierfür **Modellierregeln in Draw.io**.
> 6. Untersuchen Sie die **Attribute** des zentralen Startknotens, der Gruppenknoten und Endknoten des Diagramm. Wählen Sie dazu jeweils einen Knoten aus und öffnen Sie mit **Strg + M** (Windows) den Attributdialog. Prüfen Sie die folgenden Attribute:
>    - `element_id`,
>    - `group_name` und
>    - `name`.
> 7. Setzen Sie die **Attributwerte**, z.B. die Attributwerte des **Gruppenknoten** mega:E89_Game_Characteristic wäre `Game_Characteristic`.
> 8. Exportieren Sie Ihr Diagramm als **Draw.io XML** und speichern Sie es lokal.

**Ergebnis:** Ein [Draw.io XML export](https://isl.ics.forth.gr/gnm_services/files/examples/diagrams_to_pathbuilders/WissKIBits.drawio.xml) basierend auf dem vervollständigten Draw.io-Diagramm:

![Musterlösung des Ontologie-Diagramms](../WissKIBits_Modul3/assets/WissKIBits.drawio.png)

---

#### Modellierregeln in Draw.io

Die Transformation setzt voraus, dass die Verbindungen, Beschriftungen und Attributwerte im Ausgangsdiagramm konsistent sind.

> - Die Knoten und Kanten müssen korrekt verbunden sein.
> 
> - Die Kantenbeschriftung muss mit der Kante verbunden sein.
> 
> - Die Benennungen können, müssen aber nicht Unterstriche beinhalten.
> 
> - Es werden keine individuellen Instanzen abgebildet.
> 
> - Es werden die domänenspezifischen Subklassen aus der bereits erstellten Domänenontologie verwendet.
> 
> - Die Beziehungen aus dem CIDOC CRM werden nachgenutzt.
> 
> - Es sind vollständige Pfade zu erstellen. (z.B. mega:E73\_Computer\_Game -> P102\_has\_title -> mega:E35\_Game\_Title -> P190 has symbolic content -> E62\_String)
> 
> - Die Transformation kann nur Strukturen verarbeiten, die im Ausgangsdiagramm eindeutig und konsistent dargestellt sind

---

#### Erforderliche Attributwerte prüfen

Die zentralen Startknoten, jeder Gruppenknoten und jeder Endknoten im Diagramm muss Attributwerte enthalten. Diese werden für die Konvertierung in eine WissKI-Pathbuilder-XML-Datei benötigt.

> Prüfen Sie für den zentralen Startknoten, jeden Gruppenknoten und jeden Endknoten die folgenden Attribute:
> 
> - **element_id**,
> - **group_name** und
> - **name**.
> 
> **Beispiel:**
> 
> - `element_id = Computer_Game`
> - `group_name = Computer_Game`
> - `name = Computer_Game`

---

#### Ressourcen und Ergebnis

> - Domänenontologie: [Game Characteristics Domain Ontology](https://games.m-e-g-a.org/ontology/game_characteristics/1.0/Game_characteristics_v1.0.3.rdf)
> 
> - Die offizielle CIDOC CRM Dokumentation (.pdf-Datei): [https://cidoc-crm.org/sites/default/files/cidoc_crm_version_7.1.3.pdf](https://cidoc-crm.org/sites/default/files/cidoc_crm_version_7.1.3.pdf)
>
> - Offizielle CIDOC-CRM-Dokumentation als HTML-Darstellung: [CIDOC CRM – Classes & Properties, Version 7.1.3](https://cidoc-crm.org/html/cidoc_crm_v7.1.3.html)
> 
> - Visueller und explorativer Zugang: [CIDOC CRM Periodic Table Version 7.1](https://remogrillo.github.io/cidoc-crm_periodic_table/?code=E1)

**Ergebnis:** Ein [Draw.io XML export](https://isl.ics.forth.gr/gnm_services/files/examples/diagrams_to_pathbuilders/WissKIBits.drawio.xml) basierend auf dem vervollständigten Draw.io-Diagramm:

![Musterlösung des Ontologie-Diagramms](../WissKIBits_Modul3/assets/WissKIBits.drawio.png) 

---

#### Workflow

| Schritt | Aktion |
|---:|---|
| 1 | Das vorbereitete XML-Lücken-Diagramm runterladen|
| 2 | Die heruntergeladene Datei in Draw.io importieren|
| 3 | Das Domänenontologie-Diagramm vervollständigen  |
| 4 | Attributwerte an Startknoten, jedem Gruppenknoten und Endknoten prüfen |
| 5 | Die Knoten-Kanten-Verbindungen prüfen  |

---

### Ausblick

> **Wie geht es weiter?**
>
> In der nächsten Einheit M3EÜ2: Transformation semantischer Modelle in WissKI-Pfade wird das erstellte Draw.io-Diagramm automatisch in einen WissKI Pathbuilder konvertiert und die erzeugte Pfadstruktur in WissKI importiert.

---

### Bibliographie

(Freyberg, 2023) Freyberg, Linda (2023) Visualisierung. In: AG Digital Humanities Theorie des Verbandes Digital Humanities im deutschsprachigen Raum e. V. (Hg.): Begriffe der Digital Humanities. Ein diskursives Glossar (= Zeitschrift für digitale Geisteswissenschaften / Working Papers, 2). DOI: 10.17175/wp_2023_014_v2

(Scheiter, 2021) )Scheiter, Katharina (2021). Visualisierung. Dorsch - Lexikon der Psychologie. https://dorsch.hogrefe.com/stichwort/visualisierung

(Levin, 1087) Levin, J.R. , Anglin, G.J., & Carney, R.N. (1987). On empirically validating fuctions of pictures in prose. In D.M. Willows & H.A. Houghton (Hrsg.), The psychology of illustration. Vol. I Basic Research (S. c) New York: Springer.

(Draw.io LTD., 2026) Draw.io LTD. (2026). draw.io. https://www.drawio.com/
























---

## Transformation semantischer Modelle in WissKI-Pfade

**DATENMODELL ENTWICKELN UND IMPLEMENTIEREN AM BEISPIEL** 

Modul 3 (M3): **Vom Diagramm zu Pfaden – Erläutern und anwenden**

Übungseinheit (EÜ2): **Transformation semantischer Modelle in WissKI-Pfade**  

**Dauer:** ~ 45 Min.

**Lernziele:**

Teilnehmende können...

- WissKI Pathbuilder als Werkzeug zur Defintion einer Ontologiestruktur erläutern. (LZ-ID SODa\_03\_007\_0804)
- unter Anleitung die Datenkonvertierung einer Visualisierungssoftware in ein nachnutzbares Dateiformat anwenden. (LZ-ID SODa\_02\_005\_0298a)
- unter Anleitung WissKI Pathbuilder als Werkzeug zum Import einer domänenspezifischen Ontologiestruktur (Pathbuilder-XML-Datei im WissKI-Pathbuilder) anwenden. (LZ-ID SODa\_03\_007\_0818)
- unter Anleitung die importierte domänenspezifische Ontologiestruktur im WissKI-Pathbuilder analysieren. (LZ-ID SODa\_03\_007\_0819)
- ein Werkzeug ("gnm-service: Draw.io diagrams to WissKI pathbuilders") zur Dateikonvertierung benennen. (LZ-ID SODa\_02\_005\_0317) 
- unter Anleitung ein Werkzeug ("gnm-service: Draw.io diagrams to WissKI pathbuilders") zur Dateikonvertierung anwenden. (LZ-ID SODa\_02\_005\_0318)

---

### Ziel und Szenario

Ausgangspunkt dieser Praxiseinheit ist das in **Einheit 1 vervollständigte Draw.io-Diagramm** der Domäne Computerspiele.

Nun wird das Diagramm technisch weiterverarbeitet: Mit dem **gnm-service** wird die Draw.io-XML-Datei in eine **WissKI Pathbuilder-XML-Datei** transformiert. Diese wird anschließend in WissKI importiert und im **Pathbuilder** untersucht.

> **Draw.io-Diagramm → gnm-service → Pathbuilder-XML → WissKI Pathbuilder**

---

### Ausgangspunkt: Vom semantischen Modell zum Pathbuilder

In der vorherigen Einheit wurde das mit CIDOC CRM formalisierte Domänenmodell als Draw.io-Diagramm visualisiert.

**Beispiel:**

> Eine Beziehung aus dem Modell kann folgendermaßen dargestellt sein:
>
> Computer Game → P102 has title → Game Title

Im WissKI Pathbuilder wird aus einer solchen Folge von Klassen (Entities) und Beziehungen (Properties) ein **semantischer Pfad**.

Dabei unterscheiden wir verschiedene Repräsentations- und Anwendungsebenen:

| Ebene | Repräsentation | Funktion |
|---|---|---|
| Semantische Grundlage | Domänenontologie | Formale Definition domänenspezifischer Klassen und ihrer Einordnung in CIDOC CRM |
| Visuelle Repräsentation | Draw.io-Diagramm | Darstellung ausgewählter Klassen, Properties und semantischer Pfade |
| Technisches Austauschformat | Pathbuilder-XML | Maschinenlesbare Konfiguration von Pfaden und Pfadgruppen |
| Konfiguration | WissKI Pathbuilder | Organisation semantischer Pfade und Pfadgruppen auf Grundlage der geladenen Ontologie |
| Anwendungsebene | Bundles und Fields | Strukturen für die Datenerfassung und -anzeige |
| Datenebene | Konkreter Datensatz | Erfassung von Daten zum Beispielobjekt |

Der Pathbuilder bildet damit die Verbindung zwischen der verwendeten Ontologie und den Strukturen, die WissKI für die Erfassung und Anzeige von Daten verwendet.

Die verschiedenen Repräsentationen erfüllen unterschiedliche Funktionen. Ein Draw.io-Diagramm ist beispielsweise keine formale OWL-Ontologie, und eine Pathbuilder-XML-Datei ersetzt nicht die zugrunde liegende Domänenontologie.

---

### Der WissKI Pathbuilder

Der Pathbuilder bildet die **Implementierungsschicht von WissKI**.

Der **WissKI Pathbuilder** verbindet die verwendete Ontologie mit der konkreten Datenstruktur in WissKI.

Semantische Beziehungsketten aus **Klassen (Entities) und Properties** werden dabei als **Pfade** abgebildet. Zusammengehörige Pfade können in **Gruppen** organisiert werden.

Ein Pathbuilder organisiert insbesondere

- **Pfade**, die Klassen und Properties als semantische Beziehungsketten abbilden,
- **Gruppen**, die zusammengehörige Pfade fachlich strukturieren,
- und die Zuordnung dieser Strukturen zu WissKI- beziehungsweise Drupal-Strukturen.

Auf dieser Grundlage können später **Bundles und Eingabefelder** für die Datenerfassung erzeugt werden.

> **Hinweis:** Der Pathbuilder definiert nicht die Ontologie selbst. Er verwendet Klassen und Properties der geladenen Ontologie, um die für WissKI benötigten Gruppen und semantischen Pfade festzulegen.

<table>
  <tr>
    <td><img src="../WissKIBits_Modul3/assets/pathbuilder.jpg" alt="WissKI Pathbuilder" width="75%"></td>
  </tr>
</table>


![Abbildung Pfadstruktur im Pathbuilder](../WissKIBits_Modul3/assets/pathbuilder_new.JPG)


> **Abbildung:**  Die Benutzeroberfläche des WissKI Pathbuilders zeigt die Organisation von Pfaden und Pfadgruppen - Die Ansicht kann je nach Version etwas abweichen.

---

#### Begriffsdefinitionen

**Pfad (Path)**

Ein Pfad beschreibt eine Folge von Ontologieklassen und Properties, über die Informationen zu einer Entität semantisch repräsentiert werden.

**Pfadgruppe (Path Group)**

Eine Pfadgruppe organisiert zusammengehörige semantische Pfade und bildet eine Grundlage für die Strukturierung von Entitäten und Eingabeformularen in WissKI.

**Bundle**

Ein Bundle dient der Konfiguration eines Entitätstyps innerhalb der Drupal-basierten WissKI-Umgebung. Es fasst zugehörige Felder und deren Konfiguration zusammen.

**Field**

Ein Field ist ein konfiguriertes Feld zur Erfassung oder Anzeige von Daten. In WissKI können Fields mit semantischen Pfaden verknüpft werden.

---

### Der GNM-Service als Transformationswerkzeug

Der Webservice **„Draw.io diagrams to WissKI pathbuilders“** unterstützt die Überführung eines semantischen Draw.io-Diagramms in eine **WissKI Pathbuilder-XML-Datei**.

Damit bildet der Dienst eine technische Schnittstelle zwischen der grafischen Modellierung und der Implementierung des Modells im WissKI Pathbuilder.

Der grundlegende Transformationsprozess lautet:

**Draw.io-Diagramm → Draw.io-XML → gnm-service → Pathbuilder-XML → WissKI Pathbuilder**

Die Transformation ermöglicht:

- die **Nachnutzung** des bereits entwickelten semantischen Modells,
- die **Reduktion manueller Übertragungsarbeit**,
- und eine nachvollziehbare Verbindung zwischen Diagramm und Pathbuilder.

**Hinweis:** 

> Eine technisch erfolgreiche Transformation garantiert nicht automatisch die semantische Korrektheit der erzeugten Pfade.
>
> Die importierten Gruppen und Pfade müssen deshalb fachlich überprüft und mit dem Ausgangsdiagramm verglichen werden.

---

### Quiz: Die Transformation verstehen

#### Frage 1: Was wird beim Import einer Pathbuilder-XML-Datei in WissKI importiert?

[( )] Eine neue Domänenontologie
[(X)] Eine Konfiguration semantischer Pfade und Pfadgruppen
[( )] Die konkreten Forschungsdaten zum Beispielobjekt

---

#### Frage 2: Welche Voraussetzungen sind für die Nutzung der importierten Pfadstruktur in WissKI relevant?

[[X]] Die benötigte Domänenontologie ist in WissKI verfügbar.
[[X]] Die verwendeten Klassen und Properties sind eindeutig referenziert.
[[X]] Die Pfade und Pfadgruppen sind konsistent konfiguriert.
[[ ]] Sämtliche Forschungsdaten müssen bereits vor dem Import erfasst sein.

---

#### Frage 3: Garantiert eine erfolgreiche technische Transformation die semantische Korrektheit der erzeugten Pfade?

[( )] Ja
[(X)] Nein

---

#### Frage 4: Welchen Zusammenhang gibt es zwischen dem Pathbuilder und der Dateneingabe?

[(X)] Auf Grundlage der konfigurierten Pfade und Pfadgruppen können Bundles und Fields erzeugt werden.
[( )] Der Pathbuilder enthält bereits sämtliche Forschungsdaten.
[( )] Der Pathbuilder ersetzt die zugrunde liegende Domänenontologie.

---

### Aufgabe

**Arbeitsform:** Einzelarbeit 

**Material:** Laptop, Draw.io-XML-Datei, Zugang zu einer WissKI-Instanz

**Zeit:** 20 Min.

**Aufgabe:**

Transformieren Sie das in Übungseinheit 1 vervollständigte semantische Draw.io-Diagramm in eine WissKI-Pathbuilder-XML-Datei.

Importieren Sie die erzeugte Konfiguration in WissKI, untersuchen und überprüfen Sie die Pfadstruktur und erfassen Sie erste Daten zum Beispielobjekt.

> **Hinweis: Zugang zu WissKI**
>
> Sofern im Tutorial keine WissKI-Instanz zur Verfügung gestellt wird, können Sie eine WissKI-Umgebung im [SODa Semantic Co-Working Space (SCS)](https://manager.scs.sammlungen.io/) nutzen.
>
> Eine eigene WissKI-Installation ist nicht erforderlich.

> **Hinweis zur Aktualität der Werkzeuge**
>
> Die Benutzeroberflächen von Draw.io, WissKI und Drupal können sich durch Softwareupdates verändern. Daher können einzelne Menübezeichnungen, Schaltflächen und Ansichten von den Abbildungen und Videodemonstrationen in diesem Tutorial abweichen.

---

### Workflow vom Domänenontologie-Diagramm zu WissKI-Pfaden

Die folgende Übersicht zeigt die einzelnen Schritte, mit denen aus dem Diagramm ein nutzbarer WissKI Pathbuilder entsteht.

| Schritt | Aktion                                |
| -------- | ------------------------------------ |
| 1 | Draw.io-XML in Pathbuilder-XML transformieren |
| 2 | WissKI-Testinstanz vorbereiten |
| 3 | Games-Domänenontologie laden und SALZ-Adapter aktualisieren |
| 4 | WissKI Pathbuilder erstellen und XML importieren |
| 5 | Importierte Pfade und Pfadgruppen untersuchen |
| 6 | Pfadstruktur mit dem Ausgangsdiagramm vergleichen und dokumentieren |
| 7 | Eingabestrukturen prüfen und erste Daten erfassen |

Dieser Prozess überbrückt die Lücke zwischen der Modellierung einer Domänenontologie und der Erstellung des Pathbuilders in WissKI, indem das semantische draw.io-Modell über eine Transformationspipeline automatisch in WissKI-Pfade umgewandelt wird.

---

### Schritt 1: Draw.io-XML in Pathbuilder-XML transformieren

**Ausgangspunkt**

Sie arbeiten mit dem GNM-Service, um den Draw.io-XML-Export aus Übungseinheit 1 in eine **WissKI-Pathbuilder-XML-Konfiguration** umzuwandeln.

Sofern Ihnen das vervollständigte Diagramm noch nicht als XML-Datei vorliegt, exportieren Sie es zunächst aus Draw.io im XML-Format.

![Benutzeroberfläche des GNM-Service](../WissKIBits_Modul3/assets/gnm_service.jpg)

> **Abbildung:** Benutzeroberfläche des GNM-Service zur Transformation eines Draw.io-XML-Exports in eine WissKI-Pathbuilder-XML-Datei.

#### Vorgehen

> 1. Öffnen Sie den [GNM-Service: Draw.io diagrams to WissKI pathbuilders](https://isl.ics.forth.gr/gnm_services/drawioXMLtoWisskiPathbuilder/) im Browser.
>
> 2. Laden Sie Ihren **Draw.io-XML-Export** oder die bereitgestellte Musterlösung [Exported to XML from diagrams.net](https://isl.ics.forth.gr/gnm_services/files/examples/diagrams_to_pathbuilders/WissKIBits.drawio.xml) über **Upload draw.io XML file for conversion to WissKI Pathbuilder XML** hoch.
>
> 3. Starten Sie die Transformation über **Transform to pathbuilder XML**.
>
> 4. Prüfen Sie den Status der Transformation.
>
> 5. Wenn die Transformation erfolgreich war, benötigen Sie für den späteren Import in WissKI:
>
>    - die kopierte URL Ihres **Pathbuilder XML Output: Download XML file** oder
>    - die kopierte URL der bereitgestellten Musterlösung [Example output Pathbuilder XML file](https://isl.ics.forth.gr/gnm_services/files/examples/diagrams_to_pathbuilders/DrawioPathBuilderExampleOutput_WissKIBits.xml).

**Hinweis:**

Um die bereitgestellten XML-Musterlösungen lokal zu speichern, klicken Sie mit der rechten Maustaste auf den jeweiligen Link und wählen Sie **„Link speichern unter …“**.

Speichern Sie nach Möglichkeit auch die selbst erzeugte Pathbuilder-XML-Datei lokal, damit Sie diese später erneut verwenden und dokumentieren können.

#### Ergebnis

Eine WissKI-Pathbuilder-XML-Datei steht für den Import in WissKI zur Verfügung.

**Impulsfrage:**

> Welche Informationen aus dem Draw.io-Diagramm müssen bei der Transformation erhalten bleiben, damit die erzeugte Pfadstruktur das semantische Modell angemessen repräsentiert?

---

### Schritt 2: WissKI-Testinstanz vorbereiten

**Ausgangspunkt**

Sie arbeiten nun in Ihrer **WissKI-Testinstanz im SODa Semantic Co-Working Space (SCS)** weiter.

Wenn Sie noch keine eigene WissKI-Testinstanz haben, können Sie diese hier beantragen:

[SODa Semantic Co-Working Space](https://manager.scs.sammlungen.io/)

Melden Sie sich in Ihrer WissKI-Testinstanz an und prüfen Sie, ob bereits eine für diese Übung geeignete Konfiguration vorhanden ist.

#### Optionale Rücksetzung der Testinstanz

> **Achtung:**
>
> Die folgenden Schritte sind ausschließlich für eine ausdrücklich dafür vorgesehene, entbehrliche Testinstanz bestimmt.
>
> Löschen Sie keine bestehenden Forschungsdaten oder Konfigurationen in produktiven oder gemeinsam genutzten WissKI-Instanzen.
>
> Ist Ihre WissKI-Testinstanz bereits für die Übung vorbereitet, überspringen Sie die Rücksetzung.

#### Vorgehen

> 1. Navigieren Sie zu **Administration → Configuration → WissKI → Pathbuilders**.
>
>    - Löschen Sie den nicht mehr benötigten Pathbuilder.
>    - Prüfen Sie unter **Path usage** die zugehörigen Pfade.
>    - Wählen Sie **Delete checked paths**, sofern diese Pfade nicht anderweitig benötigt werden.
>
> 2. Navigieren Sie zu **Administration → Configuration → WissKI → Ontology**.
>
>    - Löschen Sie gegebenenfalls die nicht mehr benötigte Default-Ontologie.
>
> 3. Navigieren Sie zu **Administration → Structure → WissKI Entities and Bundles**.
>
>    - Wählen Sie **Delete all Bundles**, sofern die vollständige Rücksetzung der Testinstanz erforderlich ist.
>
> 4. Navigieren Sie zu **Administration → Configuration → Development → Performance**.
>
>    - Wählen Sie **Clear all Caches**.

#### Videodemonstration

Das folgende Video zeigt die Rücksetzung einer WissKI-Testinstanz.

!?[Video: WissKI-Testinstanz zurücksetzen](../WissKIBits_Modul3/assets/Delete-all.mp4)

#### Ergebnis

Eine für die folgenden Arbeitsschritte geeignete WissKI-Testinstanz steht zur Verfügung.

---

### Schritt 3: Games-Domänenontologie in WissKI laden und SALZ-Adapter aktualisieren

**Ausgangspunkt**

Damit WissKI die importierten Pfade und Pfadgruppen auf Grundlage der verwendeten Ontologie konfigurieren kann, muss die benötigte Domänenontologie in der WissKI-Umgebung verfügbar sein.

Für diese Übung verwenden Sie die bereitgestellte **Games-Domänenontologie**.

#### Vorgehen

> 1. Melden Sie sich in Ihrer WissKI-Testinstanz an.
> 2. Navigieren Sie zu **Configuration → WissKI → WissKI Ontology**.
> 3. Prüfen Sie, ob die benötigte Domänenontologie bereits geladen ist.
> 4. Laden Sie gegebenenfalls die [Games-Domänenontologie](https://games.m-e-g-a.org/ontology/game_characteristics/1.0/Game_characteristics_v1.0.3.rdf) über ihre URL mit **Load Ontology**.
> 5. Aktualisieren Sie den **WissKI SALZ-Adapter**:
>
>    - Navigieren Sie zu **Configuration → WissKI → WissKI Salz Adapters**.
>    - Öffnen Sie den **Default Salz Adapter** über **Edit**.
>
> 6. Scrollen Sie zum Abschnitt **Compute Type and Property Hierarchy and Domains and Ranges**.
>
>    - Löschen Sie die bestehende Schlussfolgerungstabelle über **Delete reasoning tables**.
>    - Berechnen Sie die Schlussfolgerungstabelle über **Re-Compute results** und **Start Reasoning** neu.
>    - Aktualisieren Sie den Adapter über **Update adapter**.
>
> 7. Navigieren Sie zu **Tools → Flush all caches**.

**URL der Games-Domänenontologie:**

https://games.m-e-g-a.org/ontology/game_characteristics/1.0/Game_characteristics_v1.0.3.rdf

#### Videodemonstration

Das folgende Video zeigt das Laden der Ontologie, die Aktualisierung des Adapters sowie das Erstellen und Importieren des Pathbuilders im anschließenden Schritt.

!?[Video: Ontologie laden und Pathbuilder in WissKI importieren](../../WissKIBits_Modul3/assets/pathbuilder-in-WissKI.mp4)

#### Warum ist dieser Schritt erforderlich?

Die importierte Pathbuilder-Konfiguration referenziert Klassen und Properties der zugrunde liegenden Ontologie.

Durch die Aktualisierung des Adapters werden die für die Arbeit mit der Ontologie benötigten Informationen zu Klassen- und Property-Hierarchien sowie zu Domain und Range neu berechnet.

**Beachten Sie:**

> Das Laden der Domänenontologie und das Importieren einer Pathbuilder-XML-Datei sind zwei unterschiedliche Arbeitsschritte.
>
> Die Domänenontologie stellt die semantische Grundlage bereit. Die Pathbuilder-XML-Datei enthält die Konfiguration der darauf aufbauenden Pfadstruktur.

#### Ergebnis

Die benötigte Domänenontologie ist in WissKI verfügbar und der SALZ-Adapter wurde aktualisiert.

---

### Schritt 4: WissKI Pathbuilder erstellen und XML importieren

**Ausgangspunkt**

Die WissKI-Testinstanz ist vorbereitet, die benötigte Domänenontologie wurde geladen und der SALZ-Adapter aktualisiert.

Nun importieren Sie die in Schritt 1 erzeugte Pathbuilder-XML-Datei.

#### Vorgehen

> 1. Navigieren Sie zu **Configuration → WissKI → Pathbuilders**.
> 2. Wählen Sie **Add Pathbuilder**.
>
>    - Vergeben Sie einen eindeutigen Namen.
>    - Speichern Sie den neuen Pathbuilder zunächst **without form generation**.
>
> 3. Öffnen Sie den neu erstellten Pathbuilder und navigieren Sie zu **Import Templates**.
>
>    - Fügen Sie unter **Pathbuilder Definition Import** die in Schritt 1 kopierte URL Ihrer erzeugten Pathbuilder-XML-Datei ein.
>    - Alternativ können Sie die URL der bereitgestellten [Musterlösung: DrawioPathBuilderExampleOutput_WissKIBits.xml](https://isl.ics.forth.gr/gnm_services/files/examples/diagrams_to_pathbuilders/DrawioPathBuilderExampleOutput_WissKIBits.xml) verwenden.
>    - Wählen Sie den Importmodus **Create new fields and bundles**.
>    - Klicken Sie auf **Import**.
>
> 4. Bei erfolgreichem Import sehen Sie die oberste Pfadgruppe **Computer Game** Ihres Pathbuilders.
> 5. Um den vollständigen Pathbuilder anzuzeigen, klicken Sie auf das Aufklappdreieck neben **Computer Game**.
> 6. Prüfen Sie die importierte Struktur und klicken Sie anschließend auf **Save and generate bundles and fields**.

![Importierte Pfadstruktur im WissKI Pathbuilder](../WissKIBits_Modul3/assets/pathbuilder_new.JPG)

> **Abbildung:** Importierte Pfade und Pfadgruppen im WissKI Pathbuilder. Die vollständige Struktur kann über die Aufklappdreiecke der jeweiligen Gruppen angezeigt werden.

#### Ergebnis

Die Pathbuilder-Konfiguration wurde in WissKI importiert. Die zugehörigen Bundles und Fields wurden auf Grundlage der Konfiguration erzeugt.

---

### Schritt 5: Importierte Pfade und Pfadgruppen untersuchen

Untersuchen Sie den erzeugten **Pathbuilder** und vergleichen Sie ihn mit dem Ausgangsdiagramm.

Betrachten Sie dazu exemplarisch den folgenden Ausschnitt eines semantischen Pfades:

> `Computer_Game → P102 has title → Game_Title`

#### Frage 1: Zu welcher Gruppe gehört der Pfad?

[(X)] Computer Game
[( )] Game Title
[( )] Der Pfad gehört zu keiner Gruppe.

---

#### Frage 2: Welche Property verbindet Ausgangs- und Zielklasse?

[[P102 has title]]

---

#### Frage 3: Entspricht dieser Pfadausschnitt dem Ausgangsdiagramm?

[(X)] Ja
[( )] Nein

Vergleichen Sie Ihre importierte Pfadstruktur mit der Musterlösung. Überprüfen Sie insbesondere die Ausgangsklasse, die Property und die Zielklasse.

Falls Ihre eigene Pfadstruktur von der Musterlösung abweicht, untersuchen Sie die Ursache der Abweichung.

---

#### Frage 4: Ist mit dem dargestellten Pfadausschnitt bereits beschrieben, wie der konkrete Titelwert erfasst wird?

[( )] Ja
[(X)] Nein

Der dargestellte Pfadausschnitt verbindet das Computerspiel mit der Klasse für den Spieletitel. Für die Erfassung des konkreten Titelwertes ist zusätzlich die entsprechende Property zur Repräsentation des symbolischen Inhalts erforderlich.

---

### Schritt 6: Pfadstruktur mit dem Ausgangsdiagramm vergleichen und dokumentieren

Eine technisch erfolgreiche Transformation und ein erfolgreicher Import ersetzen nicht die fachliche Überprüfung der erzeugten Pfadstruktur.

Vergleichen Sie deshalb den importierten **WissKI Pathbuilder** mit dem **Draw.io-Diagramm**.

#### Prüfkriterien

> - Sind die erwarteten Pfadgruppen vorhanden?
> - Sind die relevanten domänenspezifischen Klassen enthalten?
> - Werden die vorgesehenen CIDOC-CRM-Properties verwendet?
> - Entspricht die Reihenfolge der Klassen und Properties dem Ausgangsdiagramm?
> - Sind die semantischen Pfade vollständig?
> - Fehlen Pfade oder wurden Pfade falsch gruppiert?
> - Gibt es unerwartete Pfade oder Abweichungen?

#### Dokumentation

Halten Sie Ihre Beobachtungen beispielsweise in der folgenden Tabelle fest:

| Prüfkriterium | Beobachtung / Abweichung |
|---|---|
| Erwartete Pfadgruppen | |
| Relevante Klassen | |
| Verwendete Properties | |
| Vollständigkeit der Pfade | |
| Fehlende oder unerwartete Pfade | |
| Erforderliche Korrekturen | |

Wenn Sie Abweichungen feststellen, prüfen Sie, ob diese bereits im Ausgangsdiagramm vorhanden sind, bei der Transformation entstanden sind oder mit der Konfiguration in WissKI zusammenhängen.

Archivieren Sie die relevanten Dateien:

- das vervollständigte Draw.io-Diagramm beziehungsweise dessen XML-Export,
- die erzeugte Pathbuilder-XML-Datei,
- Ihre Dokumentation der Überprüfung.

#### Ergebnis

Eine erzeugte, importierte und **fachlich überprüfte WissKI-Pathbuilder-Konfiguration** auf Grundlage des semantischen Domänenmodells.

Dabei handelt es sich um einen **Konfigurationsimport**, nicht um einen Ontologieimport.

---

### Schritt 7: Eingabestrukturen prüfen und erste Daten erfassen

**Ausgangspunkt**

Nach der Überprüfung des Pathbuilders können Sie die erzeugten Bundles und Fields für die Datenerfassung nutzen.

#### Bundles und Fields prüfen

> 1. Navigieren Sie zu **Structure → WissKI Entities and Bundles**.
> 2. Hier sollten die folgenden Bundles verfügbar sein:
>
>    - **Computer Game**
>    - **Game Characteristics**
>    - **Game Narrative**
>
> 3. Prüfen Sie die erzeugten Bundles und die zugehörigen Fields.
> 4. Wählen Sie **Recreate WissKI Menues and Views**.

#### Daten erfassen

> 1. Navigieren Sie zu **WissKI → Create → Computer Game**.
> 2. Öffnen Sie das Eingabeformular.
> 3. Füllen Sie die Formularfelder mit ausgewählten Daten zum Beispielobjekt **The Legend of Zelda: A Link to the Past** aus.
> 4. Speichern Sie den Datensatz und überprüfen Sie die erzeugte Ansicht.

#### Videodemonstration

Das folgende Video zeigt die erste Dateneingabe in WissKI.

!?[Video: Dateneingabe in WissKI](../WissKIBits_Modul3/assets/data-entry.mp4)

#### Ergebnis

Ein erster Datensatz zum Beispielobjekt wurde auf Grundlage der erzeugten semantischen Pfadstruktur in WissKI erfasst.

---

### Vertiefung: Vom semantischen Pfad zum Eingabefeld

In den bisherigen Arbeitsschritten haben Sie unterschiedliche Repräsentationen desselben semantischen Modells kennengelernt.

Untersuchen Sie nun exemplarisch, wie sich eine Modellierungsentscheidung aus dem Draw.io-Diagramm bis zum Eingabeformular in WissKI nachvollziehen lässt.

**Zeit:** ~ 5 Min.

#### Beispiel: Spieletitel

Betrachten Sie den bereits in Übungseinheit 1 verwendeten semantischen Pfad:

> `mega:E73_Computer_Game`
>
> → `P102_has_title`
>
> → `mega:E35_Game_Title`
>
> → `P190 has symbolic content`
>
> → `E62_String`

Dieser Pfad beschreibt im Ausgangsdiagramm die semantische Repräsentation des Spieletitels.

Der konkrete Titelwert des Beispielobjekts lautet:

**The Legend of Zelda: A Link to the Past**

#### Aufgabe

> 1. Identifizieren Sie den Pfad im Draw.io-Diagramm.
> 2. Lokalisieren Sie den entsprechenden Pfad im WissKI Pathbuilder.
> 3. Vergleichen Sie die verwendeten Klassen und Properties.
> 4. Identifizieren Sie das zugehörige Eingabefeld in WissKI.
> 5. Vergleichen Sie den zuvor eingegebenen Titelwert mit der semantischen Pfadstruktur.

**Hinweis:**

Die technische Darstellung des Endwertes im Pathbuilder kann von der grafischen Darstellung im Draw.io-Diagramm abweichen. Prüfen Sie insbesondere, wie die Property zur Erfassung des symbolischen Inhalts in der Pathbuilder-Konfiguration umgesetzt wurde.

#### Überprüfen Sie Ihr Verständnis

**Welcher Pfadgruppe ist der Spieletitel zugeordnet?**

[[Computer Game]]

**Welche Property verbindet das Computerspiel mit der Klasse für den Spieletitel?**

[[P102 has title]]

**Welche CIDOC-CRM-Klasse bildet die Grundlage für die domänenspezifische Klasse Game Title?**

[( )] E55 Type
[(X)] E35 Title
[( )] E21 Person

**Welche Property dient im Ausgangsdiagramm der Repräsentation des symbolischen Inhalts?**

[( )] P102 has title
[( )] P1 is identified by
[(X)] P190 has symbolic content

**Was wird im Eingabeformular als konkreter Titelwert erfasst?**

[( )] E35 Title
[( )] P102 has title
[(X)] The Legend of Zelda: A Link to the Past

---

#### Reflexion

Vergleichen Sie das Draw.io-Diagramm, den WissKI Pathbuilder und das Eingabeformular.

- Welche semantischen Informationen sind im Eingabeformular unmittelbar sichtbar?
- Welche Informationen werden erst bei der Betrachtung des Pathbuilders beziehungsweise der zugrunde liegenden Ontologie nachvollziehbar?
- An welcher Stelle müssten Sie eine Änderung vornehmen, wenn Sie eine fachliche Modellierungsentscheidung revidieren möchten?

> **Impulsfrage:**
>
> Welchen Vorteil bietet die automatische Transformation gegenüber dem manuellen Anlegen der Pfade, und warum bleibt die fachliche Überprüfung trotzdem erforderlich?

---

### Zusammenfassung

In dieser Praxiseinheit wurde das in Übungseinheit 1 vervollständigte **semantische Draw.io-Diagramm** mit dem GNM-Service in eine **Pathbuilder-XML-Datei** transformiert und anschließend in WissKI importiert.

Dabei kamen verschiedene Werkzeuge und Repräsentationen zum Einsatz:

| Werkzeug / Repräsentation | Funktion |
|---|---|
| Domänenontologie | Semantische Grundlage der Modellierung |
| Draw.io-Diagramm | Visualisierung ausgewählter Klassen, Properties und semantischer Pfade |
| GNM-Service | Transformation des Draw.io-XML-Exports |
| Pathbuilder-XML | Austauschformat für die Pathbuilder-Konfiguration |
| WissKI Pathbuilder | Konfiguration semantischer Pfade und Pfadgruppen |
| Bundles und Fields | Strukturen für die Datenerfassung und -anzeige |

Die erzeugten Pfade und Pfadgruppen wurden fachlich überprüft und mit dem Ausgangsdiagramm verglichen.

Anschließend wurden die erzeugten Eingabestrukturen für eine erste Dateneingabe genutzt.

Damit wurde der Übergang von der semantischen Modellierung zur technischen Implementierung und Datenerfassung in WissKI nachvollzogen:

> **Semantisches Modell → Draw.io-Diagramm → Pathbuilder-XML → WissKI Pathbuilder → Bundles und Fields → Datenerfassung**

Als Ergebnis liegt eine importierte und überprüfte WissKI-Pathbuilder-Konfiguration sowie ein erster Datensatz zum Beispielobjekt vor.

---

### Abschlussreflexion

Sie haben nun den gesamten Lernweg von der Untersuchung eines Sammlungsobjekts über die konzeptionelle und formale Modellierung bis zur technischen Implementierung und Datenerfassung in WissKI durchlaufen.

Reflektieren Sie abschließend:

- Wie hat sich die Repräsentation der Domäne von der ersten konzeptionellen Modellskizze bis zur Datenerfassung in WissKI verändert?
- Welche Modellierungsentscheidungen lassen sich über die unterschiedlichen Repräsentationsebenen hinweg nachvollziehen?
- Welche Arbeitsschritte können automatisiert werden und an welchen Stellen ist fachliche Expertise erforderlich?
- Welcher Arbeitsschritt war für Sie besonders herausfordernd und warum?
- Wie können Sie den erarbeiteten Workflow auf eigene Forschungs- oder Sammlungsdaten übertragen?

---

### Ausblick

Mit dieser Übungseinheit ist das WissKI Bits How-to-Tutorial zur ontologiebasierten Modellierung von Forschungsdaten abgeschlossen.

> **Wie geht es weiter?**
>
> Sie können nun auf Grundlage des erarbeiteten Workflows:
> 
> - weitere Konzepte Ihrer Domäne modellieren,
> - die Domänenontologie erweitern,
> - zusätzliche semantische Pfade und Pfadgruppen konfigurieren,
> - die erzeugten Bundles und Fields anpassen,
> - eigene Forschungs- und Sammlungsdaten in WissKI erfassen.

Der erarbeitete Workflow kann auch auf andere Sammlungsdomänen übertragen werden. Die dafür erforderlichen Modellierungsentscheidungen müssen jeweils auf Grundlage der fachlichen Fragestellungen und der Bedeutung der zu erfassenden Daten getroffen werden.

---

### Ressourcen

#### Werkzeuge und Arbeitsumgebung

- [Draw.io / diagrams.net](https://app.diagrams.net/)
- [GNM-Service: Draw.io diagrams to WissKI pathbuilders](https://isl.ics.forth.gr/gnm_services/drawioXMLtoWisskiPathbuilder/)
- [SODa Semantic Co-Working Space (SCS)](https://manager.scs.sammlungen.io/)

#### Ontologien und Dokumentationen

- [Erlangen CRM 240307 (OWL)](https://erlangen-crm.org/ontology/ecrm/ecrm_240307.owl)
- [CIDOC CRM – Classes & Properties, Version 7.1.3](https://cidoc-crm.org/html/cidoc_crm_v7.1.3.html)
- [Games-Domänenontologie: Game_characteristics_v1.0.3.rdf](https://games.m-e-g-a.org/ontology/game_characteristics/1.0/Game_characteristics_v1.0.3.rdf)

#### Musterlösungen

- [Draw.io-XML-Musterlösung: WissKIBits.drawio.xml](https://isl.ics.forth.gr/gnm_services/files/examples/diagrams_to_pathbuilders/WissKIBits.drawio.xml)
- [Pathbuilder-XML-Musterlösung: DrawioPathBuilderExampleOutput_WissKIBits.xml](https://isl.ics.forth.gr/gnm_services/files/examples/diagrams_to_pathbuilders/DrawioPathBuilderExampleOutput_WissKIBits.xml)

#### Weiterführende WissKI-Dokumentation

- [WissKI Pathbuilder](https://wiss-ki.eu/documentation/data-modeling/pathbuilder) (rnsk, 2021)
- [Import or export your ontology](https://www.wiss-ki.eu/documentation/data-modeling/ontology-engineering/import-export-ontology)
- [Refine with pathbuilder](https://www.wiss-ki.eu/documentation/data-modeling/ontology-engineering/refine-the-pathbuilder)
- [WissKI – Paths and groups](https://project.pages.drupalcode.org/wisski/modules/wisski_pathbuilder/paths/)

#### Beispielobjekt

- [The Legend of Zelda: A Link to the Past](https://de.wikipedia.org/w/index.php?title=The_Legend_of_Zelda:_A_Link_to_the_Past&oldid=268272133) (Wikipedia, 2026) 

---

### Bibliografie

(rnsk, 2021) rnsrk (2021). WissKI Documentation: Pathbuilder. Zuletzt abgerufen am 15. Oktober 2026 von https://wiss-ki.eu/documentation/data-modeling/pathbuilder

(Wikipedia, 2026) The Legend of Zelda: A Link to the Past. (2026). In Wikipedia. Zuletzt abgerufen am 15. Oktober 2026 von https://de.wikipedia.org/w/index.php?title=The_Legend_of_Zelda:_A_Link_to_the_Past&oldid=268272133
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

module: Von der Sammlung über Modellierentscheidungen zum Diagramm – verstehen und erklären

unit: Combined Module 1

description: Das SODa How-to-Tutorial vermittelt am Beispiel einer Computerspielsammlung Grundlagen und praktische Arbeitsschritte der ontologiegestützten Modellierung von Forschungsdaten. Die Lernenden entwickeln ein semantisches Datenmodell auf Grundlage des CIDOC CRM und setzen dieses schrittweise mit Protégé, Draw.io und WissKI um.



keywords: WissKI, CIDOC CRM, Ontologie, Domänenontologie, semantische Modellierung, Forschungsdaten, Forschungsdatenmanagement, OER

community: Wissenschaftliche Kommunikationsinfrastruktur (WissKI) und Sammlungen, Objekte, Datenkompetenzen (SODa)

PublicationDate: 2026-11-05

LearningResourceType: How-to-Tutorial

--->

# WissKI Bits: Ontologiebasierte Modellierung von Forschungsdaten

**DATENMODELL ENTWICKELN UND IMPLEMENTIEREN AM BEISPIEL** 

Modul 1 (M1): **Von der Sammlung über Modellierentscheidungen zum Diagramm – verstehen und erklären**

Einheit 0 (E00): **Willkommen, Zielsetzung und Ablauf**  

**Dauer:** ~ 5 Min.


---

## Willkommen bei WissKI Bits: Ontologiebasierte Modellierung von Forschungsdaten

In **Modul 1: Von der Sammlung über Modellierentscheidungen zum Diagramm – verstehen und erklären** erkunden Sie, wie Informationen über ein Sammlungsobjekt in ein **konzeptionelles Modell** überführt werden können.

Anhand eines Beispiels aus einer **Computerspielsammlung** wechseln Sie von der Sammlungsperspektive zur Modellierungsperspektive.

Anschließend setzen Sie ausgewählte Elemente Ihres konzeptionellen Modells mit **CIDOC CRM** in Beziehung.

Das entstehende konzeptionelle Modell bildet die Grundlage für die weitere **Formalisierung** in **Modul 2: Modellieren mit CIDOC CRM – verstehen und anwenden** und die spätere **technische Implementierung in WissKI** in **Modul 3: Vom Diagramm zu Pfaden – erläutern und anwenden**.

> **Worum geht es in diesem Modul?**
>
> Ausgehend von **Informationen über ein Sammlungsobjekt** identifizieren Sie relevante **Konzepte, Ereignisse und Beziehungen** und strukturieren diese in einer **konzeptionellen Modellskizze des Gegenstandsbereichs**.
>
> Anschließend untersuchen Sie, wie ausgewählte Elemente mithilfe von **CIDOC CRM** dargestellt werden können, und treffen erste Modellierungsentscheidungen.
>
> Die entstandene Modellskizze dient als Ausgangspunkt für die weitere Formalisierung in **Modul 2: Modellieren mit CIDOC CRM – verstehen und anwenden**.


---

## Warum semantisch modellieren?

- Forschungs- und Sammlungsdaten sind komplexe Objekt- und Kontextdaten. Sie beschreiben nicht nur Objekte und ihre Eigenschaften. Sie entstehen im Kontext fachwissenschaftlicher Forschung und sind mit historischen, kulturellen und sozialen Bedeutungen und Zusammenhängen verbunden.
- Während Tabellen einzelne Eigenschaften und Informationen abbilden, bleiben die Bedeutung und Zusammenhänge der Daten häufig **implizit**.
- Damit Daten langfristig inhaltlich interpretierbar und nachnutzbar bleiben, müssen ihre Bedeutungszusammenhänge **explizit** gemacht und formal beschrieben werden.

> Forschungs- und Sammlungsdaten bestehen aus mehr als einzelnen Fakten.
>
> Ihre Bedeutung und ihre Beziehungen sind ebenso wichtig.
>
> **Semantische Modellierung macht diese Zusammenhänge explizit, verständlich und nachnutzbar.**

---

## Leitfrage

Die Leitfrage, die uns durch dieses Modul begleitet, lautet:

> **Wie können Informationen über ein Objekt in ein interoperables Datenmodell überführt werden, das in WissKI implementiert werden kann?**

---

## Zielsetzung des Moduls

In diesem Modul lernen Sie, wie Sie auf Grundlage von Informationen zum Sammlungsobjekt „Zelda“ ein konzeptionelles Modell zur Beschreibung von Computerspielmerkmalen entwickeln.

Am Ende des Moduls sind Sie in der Lage,

- relevante **Konzepte, Ereignisse und Beziehungen** anhand eines Beispiels aus einer Computerspielsammlung zu identifizieren,
- zwischen fachspezifischen Begriffen und den Bedeutungen, die sie ausdrücken sollen, zu unterscheiden, um eine schlüssige Domänenlogik zu entwickeln und zu begründen,
- zu untersuchen, wie ausgewählte Konzepte mithilfe von **CIDOC-CRM-Klassen und -Eigenschaften** dargestellt werden können,
- erste Modellierungsentscheidungen zu erläutern und
- eine **konzeptionelle Modellskizze** zu entwickeln, die in **Modul 2: Modellieren mit CIDOC CRM – verstehen und anwenden** weiter ausgearbeitet und formalisiert werden kann.

---

## Ablauf des Moduls

**Gesamtdauer von Modul 1: ca. 90 Minuten**

| Einheit | Inhalt | Dauer |
|---|---|---:|
| M1E00 | [Willkommen, Lernziele und Ablauf](#willkommen-zielsetzung-und-ablauf) | 5 Min. |
| M1E0A | [Aktivierung: Sammlungsobjekt Zelda](#anwendungsbeispiel-sammlungsobjekt-zelda) | 15 Min. |
| M1E1 | [Grundbegriffe der konzeptuellen Wissensmodellierung](#grundbegriffe-konzeptueller-wissensmodellierung) | 10 Min. |
| M1E2 | [Grundlagen von Ontologien](#grundlagen-von-ontologien) | 10 Min. |
| M1E3 | [Einführung in CIDOC CRM](#einfuhrung-in-cidoc-crm) | 15 Min. |
| M1E4 | [FAIR-Konformität mit WissKI](#fair-konformitat-mit-wisski) | 15 Min. |
| M1EÜ | [Übung: CIDOC CRM Formalisierung](#ubung-cidoc-crm-formalisierung) | 20 Min. |
| | **Gesamt** | **90 Min.** |

---

## Lernziele des Moduls

Nach Abschluss von Modul 1 können die Teilnehmenden…

### E0A. Anwendungsbeispiel: Objektsammlung

- Kernentitäten (Objekt/Person/Ort/Zeit/Ereignis) einer Objektsammlung anwenden. (LZ-ID SODa\_03\_007\_0811)
- Methode der konzeptuellen Wissensmodellierung zur Beschreibung eines Forschungsobjektes anwenden. (LZ-ID SODa\_03\_007\_0856)
  
### E1. Grundbegriffe konzeptueller Wissensmodellierung
   
- Begriff konzeptuelle Wissensmodellierung benennen. (LZ-ID SODa\_03\_007\_0847)
- Begriff konzeptuelle Wissensmodellierung erläutern. (LZ-ID SODa\_03\_007\_0848)
- Begriff Domäne benennen. (LZ-ID SODa\_03\_007\_0824)
- Begriff Konzept benennen. (LZ-ID SODa\_03\_007\_0821)
- Begriff Ereignis benennen. (LZ-ID SODa\_03\_007\_0822)
- Begriff Beziehung benennen. (LZ-ID SODa\_03\_007\_0823)
- Begriff semantische Modellierung benennen. (LZ-ID SODa\_03\_007\_0825)
- Begriff semantische Modellierung erläutern. (LZ-ID SODa\_03\_007\_0844)
- Begriff semantisches Datenmodell benennen. (LZ-ID SODa\_03\_007\_0845)
- Begriff semantisches Datenmodell erläutern. (LZ-ID SODa\_03\_007\_0846)

### E2. Grundlagen von Ontologien
   
- Begriff Ontologie benennen. (LZ-ID SODa\_03\_007\_0826)
- Begriff Ontologie erläutern. (LZ-ID 03\_007\_0775)
- Aspekte von Ontologien benennen. (LZ-ID 03\_007\_0776)
- Begriff Klassen (Classes/Concepts) benennen. (LZ-ID SODa\_03\_007\_0829)
- Begriff Klassen (Classes/Concepts) erläutern. (LZ-ID SODa\_03\_007\_0830)
- Begriff Instanzen (Instances) benennen. (LZ-ID SODa\_03\_007\_0833)
- Begriff Instanzen (Instances) erläutern. (LZ-ID SODa\_03\_007\_0834)
- Begriff Eigenschaften (Properties) benennen. (LZ-ID SODa\_03\_007\_0831)
- Begriff Eigenschaften (Properties) erläutern. (LZ-ID SODa\_03\_007\_0832)
- Begriff Modellannahmen (Constraints) benennen. (LZ-ID SODa\_03\_007\_0835)
- Begriff Modellannahmen (Constraints) erläutern. (LZ-ID SODa\_03\_007\_0836)

### E3. Einführung in CIDOC CRM

- Ontologie zur Beschreibung von Ressourcen bennen. (LZ-ID 03\_007\_0778)
- Ontologie zur Beschreibung von Ressourcen erläutern. (LZ-ID 03\_007\_0779)
- Kernentitäten (Objekt/Person/Ort/Zeit/Ereignis) einer Objektsammlung benennen. (LZ-ID SODa\_03\_007\_0806)
- Kernentitäten (Objekt/Person/Ort/Zeit/Ereignis) einer Objektsammlung erläutern. (LZ-ID SODa\_03\_007\_0807)
- Begriff Scope Notes benennen. (LZ-ID SODa\_03\_007\_0837)
- Begriff Scope Notes erläutern. (LZ-ID SODa\_03\_007\_0838)
- Resource Description Framework (RDF) als Standard zur Beschreibung von Ressourcen benennen. (LZ-ID SODa\_03\_007\_0843)
- Begriff Domänenontologie benennen. (LZ-ID SODa\_03\_007\_0827)
- Begriff Domänenontologie erläutern. (LZ-ID SODa\_03\_007\_0828)
- Nutzen des Referenzmodells CIDOC CRM benennen. (LZ-ID SODa\_03\_007\_0805)
 
### E4. FAIR-Konformität mit WissKI

- für das sammlungsbezogene Forschungsdatenmanagement (FDM) relevante (inter-)nationale IT-Infrastrukturen erläutern. (LZ-ID SODa\_01\_010\_0203)
- geeignete Technologien zur Unterstützung der Anwendung der FAIR-Prinzipien benennen. (LZ-ID 01\_007\_0121)
- FAIR Prinzipien benennen. (LZ-ID 01\_007\_0117)
- das 5-Sterne-Modell für offene Daten benennen. (LZ-ID SODa\_01\_008\_0158a)
- formale Beschreibungssprache W3C Web Ontology Language (OWL) benennen. (LZ-ID SODa\_03\_007\_0842)
- Erlangen CRM / OWL als OWL-Implementierung des Referenzmodells CIDOC CRM benennen. (LZ-ID SODa\_03\_007\_0841)
- die spezifischen Funktionen und Anwendungsbereiche der Wissenschaftlichen Kommunikationsinfrastruktur WissKI benennen. (LZ-ID SODa\_01\_010\_0191a)
- die spezifischen Funktionen und Anwendungsbereiche der Wissenschaftlichen Kommunikationsinfrastruktur WissKI erläutern. (LZ-ID SODa\_01\_010\_0192a)
- Leistungsfähigkeit und Effizienz von IT-Infrastrukturen für das sammlungsbezogene Forschungsdatenmanagement (FDM) mit der Wissenschaftlichen Kommunikationsinfrastuktur WissKI benennen. (LZ-ID SODa\_01\_010\_0202)
- WissKI Pathbuilder als Werkzeug zur Definition einer Ontologiestruktur bennenen. (LZ-ID SODa\_03\_007\_0803)
- WissKI Pathbuilder als Werkzeug zur Definition einer Ontologiestruktur erläutern. (LZ-ID SODa\_03\_007\_0804)
- ereigniszentriertes Modellierungsprinzip mit CIDOC CRM am Beispiel erläutern. (LZ-ID SODa\_03\_007\_0850)
- Resource Description Framework (RDF) als Standard zur Beschreibung von Ressourcen benennen. (LZ-ID SODa\_03\_007\_0843)
- Nutzen der Wissenschaftlichen Kommunikationsinfrastruktur WissKI benennen (LZ-ID SODa\_01\_010\_0204)

### EÜ. CIDOC CRM Formalisierung

- Kernentitäten (Objekt/Person/Ort/Zeit/Ereignis) einer Objektsammlung anwenden. (LZ-ID SODa\_03\_007\_0811)
- Datentyp-Eigenschaften des Referenzmodells CIDOC CRM benennen. (LZ-ID SODa\_03\_007\_0808)
  
---

## Lernweg im Modul

Das Modul folgt einem schrittweisen Ansatz: Ausgehend von einem konkreten Sammlungsobjekt werden nach und nach grundlegende Konzepte der semantischen Modellierung eingeführt.

**Sammlungsobjekt erkunden (M1E0A und M1E1):**  
Relevante Informationen identifizieren und eine erste Modellskizze erstellen.

↓

**Ontologien kennenlernen (M1E2):**  
Sich mit den grundlegenden Bestandteilen von Ontologien und ihrer Rolle in der semantischen Modellierung vertraut machen.

↓

**CIDOC CRM kennenlernen (M1E3):**  
Verstehen, wie eine Referenzontologie die Beschreibung von Informationen zum kulturellen Erbe unterstützen kann.

↓

**FAIR-Konformität mit WissKI erkunden (M1E4):**  
Verstehen, wie semantische Modellierung und WissKI die FAIR-Prinzipien und die Nachnutzung von Forschungsdaten unterstützen können.

↓

**CIDOC CRM anwenden (M1EÜ):**  
Die eigene Modellskizze erneut betrachten, mögliche Zuordnungen zu CIDOC CRM untersuchen und ausgewählte Modellierungsentscheidungen begründen.

---

## Arbeitsweise und Beispiel

Das Modul verbindet kurze fachliche Inputs mit Analyse, Diskussion und Modellierungsaktivitäten:

- Begriffe werden anhand typischer Informationen aus Sammlungen eingeführt.
- Modellierungsentscheidungen werden diskutiert und begründet.
- Das Beispielobjekt **The Legend of Zelda: A Link to the Past** dient als roter Faden.
- In der Übung entwickeln die Teilnehmenden eine kleine Modellskizze und gleichen ausgewählte Konzepte mit CIDOC CRM ab.
- Die Ergebnisse werden gesichert und können auf die eigene Sammlungspraxis übertragen werden.

Das Ziel ist kein vollständiges Datenmodell. Entscheidend ist eine **kleiner, konsistenter und begründbarer Modellskizze**, der später erweitert und technisch umgesetzt werden kann.

> **So arbeiten Sie**
>
> Wir beginnen mit einer kurzen Aktivierungsübung anhand des konkreten Sammlungsobjekts.
>
> Nach den fachlichen Einführungseinheiten greifen Sie das Beispiel erneut auf und entwickeln eine kleine, konsistente und begründete Modellskizze.
>
> Unser gemeinsames Beispiel ist das Sammlungsobjekt **The Legend of Zelda: A Link to the Past**.

---

## Voraussetzungen

Es werden **keine Vorkenntnisse in Ontologien, RDF, OWL, CIDOC CRM oder WissKI** vorausgesetzt.

Erfahrungen im Umgang mit Sammlungs-, Objekt- oder Forschungsdaten sind hilfreich.

---

## Ergebnis des Moduls

Am Ende von Modul 1 liegt eine erste **CIDOC CRM Formalisierung** der konzeptuellen Modellskizze vor.

> **Was nehmen Sie aus dem Modul mit?**
>
> Am Ende des Moduls liegt eine erste CIDOC CRM-basierte Formalisierung der Domänenlogik (Computerspiele) vor. Sie zeigt:
>
> - die für das Beispiel relevanten Konzepte und Ereignisse,
> - ihre semantischen Beziehungen,
> - erste Zuordnungen zu Klassen (Entities) und Eigenschaften (Properties) des CIDOC CRM,
> - sowie begründete Modellierungsentscheidungen.
>
> Diese Skizze dient als Ausgangspunkt für die weitere Formalisierung mit OWL und Implementierung in WissKI.

---

## Ausblick

Modul 1 beginnt mit einer Aktivierungsübung und klärt in Einheit 1 die Grundbegriffe der konzeptuellen Wissensmodellierung als Grundlage der semantischen Datenmodellierung.

Die Einheiten 2-4 führen anschließend in die Grundlagen von Ontologien, CIDOC CRM und WissKI ein. 

In einer abschließenden Praxiseinheit wird das in der Aktivierungsübung erarbeitete konzeptuelle Modell einer Domäne auf Basis von CIDOC CRM in Teilen formalisiert.

Aufbauend darauf widmen sich Modul 2 und 3 der technischen Umsetzung des weiter ausgearbeiteten Domänenmodells mit Protégé und im WissKI Pathbuilder.

> **Wie geht es weiter?**
>
> In der nächsten Einheit M1EA0: Aktivierung: Sammlungsobjekt Zelda beginnen Sie mit dem konkreten Sammlungsobjekt „Zelda“ und erstellen eine erste **konzeptuelle Modellskizze**, indem Sie relevante Konzepte, Ereignisse und Beziehungen identifizieren.

---

## Redaktionelle Hinweise

- Die Zeitplanung ist auf insgesamt 90 Minuten angelegt und kann je nach Gruppengröße angepasst werden.



---

## Anwendungsbeispiel: Sammlungsobjekt „Zelda“

**DATENMODELL ENTWICKELN UND IMPLEMENTIEREN AM BEISPIEL** 

Modul 1 (M1): **Von der Sammlung über Modellierentscheidungen zum Diagramm – verstehen und erklären**

Einheit 0 (E0A): **Anwendungsbeispiel: Sammlungsobjekt „Zelda“**  

**Dauer:** ~ 15 Min.


**Lernziele:**

Die Teilnehmenden können...

- Kernentitäten (Objekt/Person/Ort/Zeit/Ereignis) einer Objektsammlung anwenden. (LZ-ID SODa\_03\_007\_0811)
- Methode der konzeptuellen Wissensmodellierung zur Beschreibung eines Forschungsobjektes anwenden. (LZ-ID SODa\_03\_007\_0856)

---

### Ziel und Szenario

In dieser Aktivierungsübung gehen Sie von einem **konkreten Sammlungsobjekt** aus, bevor Sie sich mit formalen Ontologien oder CIDOC CRM beschäftigen.

Ihre Aufgabe besteht darin, zu überlegen, welche Informationen für die Beschreibung des Objekts und seiner charakteristischen Merkmale relevant sind und wie diese Informationen miteinander in Beziehung stehen.

> **AKTIVIERUNG · Vom Objekt zum konzeptionellen Modell**
>
> **Leitfrage:**
>
> Was müssen Sie über dieses Objekt wissen – und wie hängen diese Informationen zusammen?
>
> Identifizieren Sie am Beispiel von **The Legend of Zelda: A Link to the Past** relevante **Konzepte, Ereignisse und Beziehungen**.
>
> Ziel ist es zunächst nicht, CIDOC CRM anzuwenden, sondern eine **erste Skizze eines konzeptionellen Modells für den Gegenstandsbereich** zu entwickeln.

---

### Ausgangspunkt: Beispielobjekt „Zelda“

Das Computerspiel [**The Legend of Zelda: A Link to the Past**](https://en.wikipedia.org/wiki/The_Legend_of_Zelda:_A_Link_to_the_Past) dient als Ausgangspunkt dieser Übung.

Anhand der verfügbaren Informationen über das Objekt und seinen Kontext untersuchen Sie, welche **Konzepte, Ereignisse und Beziehungen** für die Beschreibung eines Sammlungsobjekts relevant sind und in ein erstes konzeptionelles Modell aufgenommen werden sollten.

> **Vom Objekt ausgehend**
>
> Machen Sie sich zunächst mit dem Objekt und seinem fachlichen Kontext vertraut.
>
> Orientieren Sie sich an folgenden Fragen:
>
> - **Objekt:** Um was für ein Objekt handelt es sich?
> - **Merkmale und Eigenschaften:** Welche charakteristischen Merkmale und Eigenschaften weist das Objekt auf?
> - **Beziehungen:** Welche Personen, Organisationen oder anderen Objekte stehen mit ihm in Verbindung?
> - **Ereignisse:** Welche Ereignisse sind für das Objekt von Bedeutung?
> - **Ort und Zeit:** Welche Orte und Zeitangaben sind für die Beschreibung des Objekts relevant?
> - **Zusammenhänge:** In welchen Beziehungen stehen diese Elemente zueinander?

Ziel ist es, ein grundlegendes Verständnis des Objekts und seines fachlichen Kontexts zu entwickeln und darauf aufbauend eine **erste Skizze eines konzeptionellen Modells für den Bereich Computerspiele** zu erstellen.

Das Modell soll

- zentrale Konzepte und Ereignisse identifizieren und voneinander unterscheiden,
- die Beziehungen zwischen diesen Elementen sichtbar machen und
- als Grundlage für die anschließende Modellierung mit CIDOC CRM dienen.

---

### Warum Computerspiele?

Computerspiele eignen sich besonders gut als Beispiel für die konzeptuelle Wissensmodellierung, da sie aus unterschiedlichen Perspektiven beschrieben werden können.

Je nach **Forschungsfrage** oder Sammlungsinteresse können verschiedene Aspekte im Mittelpunkt stehen: ein **physisches Spielexemplar**, das Spiel als **digitaler Inhalt**, seine **Produktions- und Veröffentlichungsgeschichte** oder seine **narrativen und technischen Eigenschaften**.

Dabei können beispielsweise folgende Informationen relevant sein:

- **Objekte:** physische Datenträger, Verpackungen und digitale Spiele
- **Akteure:** Entwickler, Publisher und andere beteiligte Personen oder Organisationen
- **Ereignisse:** Entwicklung, Veröffentlichung, Portierung oder Neuauflage
- **Versionen und Editionen:** unterschiedliche Veröffentlichungen, Plattformen und Fassungen eines Spiels
- **Bezeichnungen und Identifikatoren:** Titelvarianten und Produktcodes
- **Orte und Zeiten:** Entwicklungsorte, Veröffentlichungsländer und Datierungen
- **Inhalte und Eigenschaften:** Genre, Handlung, Spielwelt und technische Merkmale

Welche dieser Aspekte in ein konzeptionelles Modell aufgenommen werden, hängt davon ab, **welche Fragen mit den Sammlungsdaten beantwortet werden sollen**.

Computerspiele bieten damit einen anschaulichen Ausgangspunkt, um unterschiedliche Perspektiven auf ein Sammlungsobjekt zu erkennen, relevante Informationen auszuwählen und daraus erste **Modellierungsentscheidungen** abzuleiten.

---

### Schwerpunkt dieser Aktivierungsübung

Für die erste konzeptionelle Modellskizze betrachten Sie ausgewählte Informationen zum Beispielobjekt **The Legend of Zelda: A Link to the Past**.

Im Mittelpunkt stehen zunächst drei Bereiche:

- **Spieletitel:** Bezeichnungen und mögliche Titelvarianten des Spiels
- **Spieleigenschaften:** z.B. Genre (Action-Adventure) und Plattform (Super Nintendo Entertainment System, SNES)
- **Narrative Elemente:** z.B. Handlung, Spielwelt, Erzählperspektive und Spielfiguren wie Zelda

Diese Bereiche bilden den Ausgangspunkt, um relevante **Konzepte, Ereignisse und Beziehungen** zu erkennen. Dabei können weitere Aspekte wichtig werden, etwa beteiligte Personen und Organisationen, Veröffentlichungen sowie zugehörige Orte und Zeiten.

> **Über das Objekt nachdenken**
>
> Ziel ist es, die Informationen zu strukturieren und ihre Beziehungen sichtbar zu machen.
>
> Orientieren Sie sich an folgenden Fragen:
>
> - Welchen **Titel** trägt das Spiel?
> - Welche **Eigenschaften** beschreiben das Spiel, beispielsweise Genre oder Plattform?
> - Welche **narrativen Elemente** sind für seine Beschreibung relevant?
> - Welche **Personen oder Organisationen** stehen mit dem Spiel in Verbindung?
> - Welche **Ereignisse** sind für das Spiel relevant?
> - Mit welchen **Orten und Zeiten** sind diese Ereignisse verbunden?
> - Wie hängen diese Informationen miteinander zusammen?

---

### Aktivierungsübung – Eine Modellskizze zu „Zelda“ erstellen

**Arbeitsformat:** Einzelarbeit oder Kleingruppen (2–5 Personen); in betreuten Online-Veranstaltungen können Breakout-Rooms genutzt werden

**Material:** Draw.io (diagrams.net) und bereitgestellte Puzzle-Vorlage

**Zeit:** 10 Minuten

> **Vorbereitung**
>
> 1. Öffnen Sie [Draw.io](https://app.diagrams.net/) in ihrem Browser.
> 2. Klicken Sie mit der rechten Maustaste auf den Link [**Puzzle-Vorlage**](../WissKIBits_Modul1/assets/puzzle.drawio_en.xml) und wählen Sie **„Ziel speichern unter …“** um die bereitgestellte Puzzle-Datei herunter zu laden. 
> 3. Öffnen Sie anschließend die heruntergeladene Puzzle-Datei in Draw.io.
> 4. Machen Sie sich mit den vorgegebenen Elementen (Konzepten, Ereignissen und Beziehungen) vertraut.
>
> **Aufgabe:** 
> 
> Erstellen Sie mithilfe der Puzzle-Datei eine erste konzeptionelle Modellskizze zum Beispielobjekt **The Legend of Zelda: A Link to the Past**.

---

#### Schritt 1 · Identifizieren

Betrachten Sie die vorgegebenen Elemente der Puzzle-Vorlage.

Wählen Sie relevante Konzepte und Ereignisse aus, die für die Beschreibung des Beispielobjekts wichtig sind.

Dies können beispielsweise ein Objekt, eine Person oder Organisation, ein Ort, eine Zeitangabe oder ein Ereignis sein.

---

#### Schritt 2 · Verbinden

Verbinden Sie die ausgewählten Elemente mithilfe aussagekräftiger Beziehungen.

Formulieren Sie die Verbindungen so, dass sie als verständliche Aussagen über das Beispielobjekt gelesen werden können.

**Beispiele:**

- Spiel → hat → Titel
- Nintendo → war beteiligt an → Entwicklung
- Entwicklung → brachte hervor → Spiel

---

#### Schritt 3 · Überprüfen

Lesen Sie Ihre Verbindungen als Aussagen und überlegen Sie:

- **Bedeutung:** Drückt jede Verbindung das aus, was Sie beschreiben möchten?
- **Verständlichkeit:** Ist die Beziehung eindeutig und nachvollziehbar?
- **Belege:** Welche Aussagen lassen sich anhand der verfügbaren Informationen über das Objekt belegen?
- **Unsicherheit:** Welche Verbindungen beruhen auf Annahmen oder möglichen Interpretationen?

Kennzeichnen Sie unsichere Verbindungen mit einem **Fragezeichen (?)**.

Sie müssen nicht alle Unsicherheiten auflösen. Diese Fragen werden später bei der semantischen Modellierung und der Arbeit mit **CIDOC CRM** wieder aufgegriffen.

**Tipp:** Weniger ist mehr. Konzentrieren Sie sich auf wenige Elemente und Beziehungen, die für das Verständnis des Objekts besonders relevant sind.

---

### Ergebnis

Sie haben nun eine erste **konzeptionelle Modellskizze** erstellt, die Folgendes enthält:

- relevante Konzepte,
- Ereignisse und
- aussagekräftige Beziehungen zwischen diesen Elementen.

![Musterlösung einer konzeptionellen Modellskizze](../WissKIBits_Modul1/assets/mindmap.png)

>**Abbildung:** Beispiel-Musterlösung einer konzeptionellen Modellskizze zum Computerspiel „The Legend of Zelda: A Link to the Past“. Die Darstellung veranschaulicht, wie relevante Konzepte, Ereignisse und Beziehungen eines Sammlungs- oder Forschungsobjekts miteinander verknüpft werden können. Illustration erstellt mit ChatGPT (OpenAI), 2026.

---

### Ausblick

> **Wie geht es weiter?**
>
> Speichern Sie Ihre Modellskizze. Sie findet in späteren Einheiten erneut Anwendung.
> 
> In der nächsten Einheit **M1E1: Grundbegriffe konzeptueller Wissensmodellierung** lernen Sie die grundlegende Begriffe kennen. Mithilfe dieser Begriffe reflektieren Sie Ihre Skizze mit Blick auf die **Konzepte, Ereignisse und Beziehungen**.


---

## Grundbegriffe konzeptueller Wissensmodellierung

**DATENMODELL ENTWICKELN UND IMPLEMENTIEREN AM BEISPIEL** 

Modul 1 (M1): **Von der Sammlung über Modellierentscheidungen zum Diagramm – verstehen und erklären**

Einheit (E1): **Grundbegriffe konzeptueller Wissensmodellierung**  

**Dauer:** ~ 10 Min.

**Lernziele:**

Teilnehmende können...

- Begriff konzeptuelle Wissensmodellierung benennen. (LZ-ID SODa\_03\_007\_0847)
- Begriff konzeptuelle Wissensmodellierung erläutern. (LZ-ID SODa\_03\_007\_0848)
- Begriff Domäne benennen. (LZ-ID SODa\_03\_007\_0824)
- Begriff Konzept benennen. (LZ-ID SODa\_03\_007\_0821)
- Begriff Ereignis benennen. (LZ-ID SODa\_03\_007\_0822)
- Begriff Beziehung benennen. (LZ-ID SODa\_03\_007\_0823)
- Begriff semantische Modellierung benennen. (LZ-ID SODa\_03\_007\_0825)
- Begriff semantische Modellierung erläutern. (LZ-ID SODa\_03\_007\_0844)
- Begriff semantisches Datenmodell benennen. (LZ-ID SODa\_03\_007\_0845)
- Begriff semantisches Datenmodell erläutern. (LZ-ID SODa\_03\_007\_0846)
  
---

### Begriffsdefinitionen der konzeptuellen Wissensmodellierung

Bei der **konzeptuellen Wissensmodellierung** wird herausgearbeitet, welches Wissen innerhalb einer Domäne relevant ist und wie dieses Wissen konzeptuell geordnet werden kann.

Eine **Domäne** ist der fachlich abgegrenzte Werte-, Wissens- und Anwendungsbereich (Fischer & Hofer, 2010, S. 257), für den Wissen beschrieben und modelliert wird. In der semantischen Modellierung umfasst eine Domäne im vorliegenden Kontext die fachlich relevanten Konzepte, Ereignisse und Beziehungen, beispielsweise den Bereich einer Forschungs- oder Objektsammlung.

> **Zentrale Begriffe**
>
> **Konzeptuelle Wissensmodellierung** identifiziert und ordnet das für eine bestimmte Domäne relevante Wissen.
>
> Eine **Domäne** ist ein abgegrenzter Wissens- oder Anwendungsbereich, beispielsweise eine Forschungs- oder Objektsammlung.
>
> **Ziel ist es, relevante Konzepte, Ereignisse und Beziehungen zu identifizieren** und **ihre fachspezifische Bedeutung zu klären**.

---

#### Bausteine der konzeptuellen Modellierung

Zentrale Elemente der konzeptuellen Wissensmodellierung sind **Konzepte, Ereignisse und Beziehungen**:

- **Konzepte** sind abstrakte Vorstellungen oder Begriffe, mit denen relevante Gegenstände und Sachverhalte einer Domäne bezeichnet werden. Beispiele sind Objekt, Person, Ort oder Institution.
- **Ereignisse** beschreiben zeitlich und räumlich einordbare Geschehnisse oder Prozesse, an denen Objekte, Personen oder andere Konzepte beteiligt sein können. Beispiele sind Herstellung, Erwerb, Fund, Restaurierung, Ausstellung oder Nutzung eines Objekts.
- **Beziehungen** beschreiben bedeutungstragende Verknüpfungen zwischen Konzepten oder zwischen Konzepten und Ereignissen. Beispiele sind „Person nahm an Herstellung teil“, „Herstellung fand an Ort statt“ oder „Objekt wurde durch Herstellung erzeugt“.

Die Identifikation und Strukturierung dieser Elemente bildet die Grundlage der **semantischen Modellierung**.

---

#### Vom konzeptuellen Wissen zum semantischen Datenmodell

**Konzeptuelle Wissensmodellierung** identifiziert und ordnet das für eine bestimmte Domäne relevante Wissen.

Der **semantischen Modellierung** geht die Konzeptualisierung eines Wissensbereichs voraus. In diesem Schritt werden relevante Begriffe, Konzepte und Beziehungen identifiziert, strukturiert und in ihrer fachlichen Bedeutung bestimmt. Die anschließende **semantische Modellierung** stellt diese konzeptuelle Wissensstruktur in einem formalisierten Modell dar (Rehbein, 2017, S. 164; Schwenk & Fischer, 2025, S. 23). Sie erfordert somit sowohl ein Verständnis des jeweiligen Fachgebiets als auch Kompetenzen in der formalen Modellierung (Fichtner, 2025, S. 86).

Das Ergebnis der konzeptuellen Wissensmodellierung ist dann ein **semantisches Datenmodell**. Es bildet nicht die einzelnen konkreten Forschungsdaten ab, sondern beschreibt als konzeptueller und formaler Rahmen, wie Daten einer Domäne verstanden, interpretiert und miteinander in Beziehung gesetzt werden (Spasojevic, 2025; Schwenk & Fischer, 2025, S. 21). Indem es die Bedeutung der Daten explizit macht und formal beschreibt, schafft es die Voraussetzung dafür, dass diese auch langfristig inhaltlich interpretierbar und nachnutzbar bleiben (Fichtner, 2025, S. 58).

> **Merksatz**
>
> Die **konzeptuelle Wissensmodellierung** klärt, welches Wissen relevant ist und wie es geordnet wird.
>
> Die **semantische Modellierung** formalisiert diese fachliche Ordnung.
>
> Das **semantische Datenmodell** ist das Ergebnis dieses Prozesses.

---

### Vom Domänenwissen zum semantischen Datenmodell

Ein Sammlungsobjekt kann durch viele einzelne Informationen beschrieben werden. Die **konzeptuelle Modellierung** hilft uns zu entscheiden, welche davon relevant sind und wie sie miteinander zusammenhängen.

Betrachten wir das Computerspiel **The Legend of Zelda: A Link to the Past**. Ein Sammlungsdatensatz kann beispielsweise den **Titel**, Angaben zum **Publisher**, ein **Veröffentlichungsdatum** und die **Plattform**, für die das Spiel veröffentlicht wurde, enthalten.

Um ein konzeptuelles Modell zu entwickeln, fragen wir, worauf sich diese Informationen beziehen. Beispielsweise:

- Ein Titel ist eine Bezeichnung.
- Ein Publisher ist eine Organisation.
- Eine Veröffentlichung kann als Ereignis betrachtet werden.

Anschließend untersuchen wir, wie die Merkmale des Spiels miteinander in Beziehung stehen.

Das entstehende Modell bildet den Sammlungsdatensatz nicht einfach ab. Es macht **ausgewählte Konzepte und Beziehungen explizit**, sodass ihre Bedeutung sichtbar wird, diskutiert und weiter präzisiert werden kann.

---

### Wissen einer Sammlung konzeptuell ordnen

**Arbeitsform:** Kurze Diskussion im Plenum oder individuelle Reflexion

**Zeit:** 5 Min.

**Reflektieren Sie Ihre Modellskizze**

Überprüfen Sie, wie Konzepte, Ereignisse und Beziehungen in Ihrer Modellskizze dargestellt werden und welche Bedeutung die Verknüpfungen haben.

> **Schritt 1: Modellskizze betrachten**
>
> Betrachten Sie die Ihre konzeptuelle Modellskizze oder die Musterlösung.
>
> **Schritt 2: Elemente einordnen**
>
> Identifizieren Sie Beispiele für **Konzepte, Ereignisse und Beziehungen**.
>
> **Schritt 3: Beziehungen reflektieren**
>
> Wählen Sie eine Beziehung aus und formulieren Sie diese als vollständige Aussage.
>
> - Könnten dieselben beiden Konzepte durch unterschiedliche Beziehungen miteinander verbunden werden, wenn eine andere Bedeutung ausgedrückt werden soll?
> 
> Überlegen Sie anschließend:
> 
> - Welche Bedeutung drückt die Beziehung aus?
> - Könnten dieselben Elemente auch durch eine andere Beziehung miteinander verknüpft werden und dadurch eine andere Aussage ergeben?

---

### Erwartetes Ergebnis

Sie haben in Ihrer Modellskizze **Konzepte, Ereignisse und Beziehungen** identifiziert und reflektiert, welche Bedeutung die Beziehungen für die konzeptionelle Ordnung des Wissens über Computerspiele haben.

Zur Orientierung:

- **Konzepte** bezeichnen beispielsweise Objekte, Personen, Organisationen, Orte oder andere zentrale Bausteine einer Domäne und repräsentieren relevante Elemente des Wissensbereichs. 
- **Ereignisse** bezeichnen Geschehnisse oder Prozesse, beispielsweise Entwicklung, Herstellung, Veröffentlichung oder Ausstellung.
- **Beziehungen** verbinden Konzepte miteinander oder Konzepte mit Ereignissen und drücken aus, wie diese Elemente inhaltlich zusammenhängen.

Vergleichen Sie Ihre Modellskizze mit der Musterlösung aus M1E0A. 

![Konzeptuelle Modellskizze aus Modul 1](../WissKIBits_Modul1/assets/mindmap.png)

Überprüfen Sie insbesondere, ob die Beziehungen die beabsichtigten Aussagen verständlich wiedergeben, und präzisieren Sie deren Bezeichnungen bei Bedarf.


---

### Ergebnis und Zusammenfassung

> **Was wurde gelernt?**
>
> Sie haben eine **erste konzeptuelle Modellskizze** erstellt, indem Sie relevante Informationen über ein Sammlungsobjekt identifiziert und miteinander verbunden haben.
>
> Sie können diesen Prozess nun als **konzeptuelle Wissensmodellierung** beschreiben: die Ordnung von Domänenwissen anhand von Konzepten, Ereignissen und Beziehungen.
>
> Diese konzeptuelle Struktur bildet die Grundlage für die Entwicklung eines semantischen Datenmodells.

In dieser Einheit haben Sie die Begriffe kennengelernt, mit denen sich dieser Prozess beschreiben lässt:

- **Konzepte** repräsentieren relevante Elemente einer Domäne.
- **Ereignisse** repräsentieren Geschehnisse und Prozesse.
- **Beziehungen** drücken bedeutungstragende Verknüpfungen zwischen diesen Elementen aus.

**Von der Modellskizze zu Forschungsfragen**

Welche Konzepte, Ereignisse und Beziehungen relevant sind, hängt davon ab, welche Fragen das Datenmodell unterstützen soll.

Forschungsfragen im Sammlungskontext können beispielsweise sein:

- **Herstellung & Entstehung:** In welchem konkreten Kontext und durch welche Prozesse entstand das Objekt?
- **Akteur:innen & Rollen:** Welche Personen waren beteiligt und welche spezifischen Rollen nehmen sie ein?
- **Provenienz:** Über welche Stationen und Ereignisse gelangte das Objekt in die Sammlung?
- **Ort & Zeit:** Wie verlässlich lassen sich die geografischen und zeitlichen Angaben der Objekthistorie belegen?
- **Unsicherheiten:** Wie lassen sich widersprüchliche Hypothesen oder vage Zuschreibungen im Datenmodell abbilden?
- **Identifikation:** Wie lässt sich das Objekt über eindeutige Merkmale wie Inventarnummern exakt identifizieren und referenzieren?

---

### Ausblick

Durch die konzeptuelle Wissensmodellierung haben Sie in einem ersten Schritt herausgearbeitet, welches Wissen innerhalb einer Domäne relevant ist und wie dieses strukturell geordnet werden kann. Um diese gedankliche oder konzeptuelle Ordnung nun in einem formalen, maschinenlesbaren System darzustellen, werden Ontologien herangezogen. 

> **Wie geht es weiter?**
>
> In der nächsten Einheit **M1E2: Grundlagen von Ontologien** untersuchen Sie, wie Ontologien formale Strukturen bereitstellen, um Wissen maschinenlesbar darzustellen.

---

### Bibliografie

(Fichtner, 2025) Fichtner, M. (2025). Grundlagen der Erzeugung und Verwaltung von Ontologiepfaden und ihre Anwendung (Doctoral thesis, Friedrich-Alexander-Universität Erlangen-Nürnberg, Technische Fakultät). https://doi.org/10.25593/open-fau-2143

(Fischer & Hofer, 2010) Fischer, P. & Hofer, P. (2010). Lexikon der Informatik. https://doi.org/10.1007/978-3-642-15126-2

(Rehbein, 2017) Rehbein, M. (2017). Ontologien. In: F. Jannidis, H. Kohle, & M. Rehbein (Hrsg.), Digital Humanities (S. 162-176). J.B. Metzler, Stuttgart. https://doi.org/10.1007/978-3-476-05446-3_11

(Schwenk & Fischer, 2025) Schwenk , G. A. & Fischer, K. (2025), SODa Forum: Konservierungs- und Restaurierungsdokumentation gemeinsam weiterdenken - Ontologieentwicklung im Dialog. https://doi.org/10.5281/zenodo.15481743

(Spasojevic, 2024) Spasojević, A. (2024). Was ist ein semantisches Datenmodell? phoenixNAP IT Glossary. https://phoenixnap.de/Glossar/Semantisches-Datenmodell





---

## Grundlagen von Ontologien

**DATENMODELL ENTWICKELN UND IMPLEMENTIEREN AM BEISPIEL** 

Modul 1 (M1): **Von der Sammlung über Modellierentscheidungen zum Diagramm – verstehen und erklären**

Einheit (E2): **Grundlagen von Ontologien**  

**Dauer:**  ~ 10 Min.

**Lernziele:**

Teilnehmende können...

- Begriff Ontologie benennen. (LZ-ID SODa\_03\_007\_0826)
- Begriff Ontologie erläutern. (LZ-ID 03\_007\_0775)
- Aspekte von Ontologien benennen. (LZ-ID 03\_007\_0776)
- Begriff Klassen (Classes/Concepts) benennen. (LZ-ID SODa\_03\_007\_0829)
- Begriff Klassen (Classes/Concepts) erläutern. (LZ-ID SODa\_03\_007\_0830)
- Begriff Instanzen (Instances) benennen. (LZ-ID SODa\_03\_007\_0833)
- Begriff Instanzen (Instances) erläutern. (LZ-ID SODa\_03\_007\_0834)
- Begriff Eigenschaften (Properties) benennen. (LZ-ID SODa\_03\_007\_0831)
- Begriff Eigenschaften (Properties) erläutern. (LZ-ID SODa\_03\_007\_0832)
- Begriff Modellannahmen (Constraints) benennen. (LZ-ID SODa\_03\_007\_0835)
- Begriff Modellannahmen (Constraints) erläutern. (LZ-ID SODa\_03\_007\_0836)

---

### Grundlagen von Ontologien

Die **Grundbegriffe der konzeptuellen Wissensmodellierung** bildet eine wichtige Grundlage für die strukturierte Beschreibung von Wissen innerhalb einer Domäne. Dabei werden in einem fachlichen Zusammenhang zentrale Konzepte und Begriffe, Eigenschaften und Beziehungen identifiziert.

**Ontologien** helfen dabei, diese konzeptuellen Strukturen formal auszudrücken (Rehbein, 2017, S. 164) und in einer maschinenlesbaren Form darzustellen.

In dieser Einheit wird erläutert, **warum Ontologien genutzt werden und welchen Nutzen sie für die Sammlungsdokumentation haben.** Dazu werden die wichtigsten **Begriffe** und **Bausteine von Ontologien** definiert und erläutert sowie ihre **Funktion** für die strukturierte und semantische Beschreibung von Sammlungsinformationen erklärt.

> **Vom konzeptuellen Wissen zur Ontologie**
>
> Die **konzeptuelle Wissensmodellierung** identifiziert und ordnet die relevanten Konzepte, Ereignisse und Beziehungen innerhalb einer Domäne.
>
> Eine **Ontologie** geht einen Schritt weiter: Sie stellt diese konzeptuelle Struktur formal und maschinenlesbar dar.

---

### Warum verwenden wir Ontologien?

Bei der Modellierung von Forschungsdaten aus den Geistes- und Kulturwissenschaften geht es darum, relevantes Wissen einer Domäne standardisiert zu beschreiben und zu dokumentieren, verfügbar zu machen und zu teilen sowie technisch und inhaltlich langfristig nutzbar zu halten.

> **Warum Ontologien?**
>
> Ontologien helfen dabei:
>
> - **die Bedeutung von Daten explizit zu machen und ihre Semantik formal zu erfassen,**
> - **semantische Beziehungen formal auszudrücken und zu beschreiben,**
> - **Wissen maschinenlesbar zu machen,**
> - **Interoperabilität und Nachnutzung zwischen Einrichtungen und Systemen zu unterstützen,**
> - **Daten mit dem Linked-Open-Data-Ökosystem (LOD) zu verbinden.**
>
> **Kurz gesagt:** Ontologien machen Domänenwissen explizit, strukturiert, teilbar und maschinell verarbeitbar.

---

### Begriffsdefinitionen und Grundbegriffe von Ontologien

> **Was ist eine Ontologie?**
>
> Eine **Ontologie** definiert formal Konzepte, Beziehungen und relevante Modellierungsbedingungen innerhalb einer Domäne.
>
> **Klassen (Classes)** beschreiben Arten von Dingen.
>
> **Eigenschaften (Properties)** beschreiben Beziehungen oder Merkmale.
>
> **Instanzen (Instances)** repräsentieren einzelne Dinge, die mithilfe der Ontologie beschrieben werden.
>
> **Bedingungen (Constraints)** legen zusätzliche Bedingungen für die Interpretation oder Verwendung des Modells fest.
>
> **Merksatz:** Ontologien stellen eine gemeinsame, formal definierte Struktur zur Repräsentation und Interpretation von Domänenwissen bereit.

---

Eine Ontologie ist eine **formale Beschreibung eines Ausschnitts der Welt** bzw. eine **„formale, schematische Abbildung eines Wissensbereichs, bestehend aus einem Vokabular und Regeln zu seiner Zusammensetzung.“** (Weller, 2013, S. 207)

Die bekannteste Definition beschreibt eine Ontologie als eine explizite, formale Spezifikation einer Konzeptualisierung, d.h. sie beschreibt strukturierend, welche Konzepte in einem bestimmten Fachgebiet oder Gegenstandsbereich relevant sind und welche Beziehungen zwischen ihnen bestehen (Gruber, 1993, S. 200).

**Eine Ontologie legt fest, ...**

- welche **Konzepte** und **Ereignisse** in einem Fach- oder Anwendungsbereich (Domäne) relevant sind,
- wie diese Konzepte miteinander **in Beziehung** stehen,
- und welche **Regeln** gelten, damit **Aussagen** über sie sinnvoll und widerspruchsfrei modelliert werden können.

---

#### Aspekte von Ontologien

> **Ontologien bestehen typischerweise aus folgenden Bausteinen:**
>
> **Klassen (Classes)** → Welche Arten von Dingen gibt es? 
> Beispiele: Spiel, Person, Organisation. Klassen repräsentieren allgemeine Konzepte innerhalb einer Domäne und sind typischerweise hierarchisch strukturiert (Weller, 2013, S. 208).
>
> **Instanzen (Instances)** → Von welchen konkreten Dingen sprechen wir? 
> Beispiel: **The Legend of Zelda: A Link to the Past**. Instanzen repräsentieren einzelne Vertreter von Klassen (Weller, 2013, S. 208).
>
> **Eigenschaften (Properties)** → Wie werden Dinge beschrieben oder miteinander in Beziehung gesetzt? 
> Beispiel: Ein Spiel hat einen Titel. Eigenschaften beschreiben Merkmale oder drücken semantische Beziehungen zwischen Elementen einer Domäne aus (Weller, 2013, S. 208).
>
> **Bedingungen (Constraints)** → Welche Regeln gelten für die Verwendung von Klassen und Eigenschaften? 
> Bedingungen helfen dabei, die logische Konsistenz der Ontologie sicherzustellen, beispielsweise indem festgelegt wird, welche Klassen durch eine bestimmte Eigenschaft miteinander verbunden werden dürfen (Rehbein, 2017, S. 164).

---

### Nutzen von Ontologien

> **Was ermöglichen Ontologien?**
>
> Ontologien bieten einen gemeinsamen Rahmen, um eine Domäne strukturiert und konsistent zu beschreiben.
>
> - heterogene Daten integrieren und miteinander in Beziehung setzen,
> - Wissen über Sammlungen, Projekte und Systeme hinweg austauschen und nachnutzen,
> - semantische Informationen maschinell verarbeiten und
> - logische Schlussfolgerungen auf Grundlage formal definierter Beziehungen unterstützen.
>
> Ontologien bilden damit eine Brücke zwischen Domänenwissen und maschinell verarbeitbaren Forschungsdaten.
>
> Diese Vorteile hängen davon ab, wie eine Ontologie entwickelt, dokumentiert und verwendet wird. Allein die Verwendung einer Ontologie macht Daten nicht automatisch konsistent oder interoperabel.

---

### Relevanz von Ontologien

Ontologien sind eine Form der Wissensrepräsentation mit einem hohen Abstraktionsniveau. Sie haben **„einen an mathematische Logik angelehnten (...) Formalisierungsgrad, durch den Informationen in ihrem Bedeutungskontext präzise erfasst und maschinell“** (Herv. d. A.) verarbeitet werden können. Damit sind Ontologien vor allem für die Integration heterogener Datenquellen, den Austausch und die Wiederverwendung von Wissenselementen sowie die Ermöglichung logischer Schlussfolgerungen relevant (Rehbein, 2017, S. 162).

Der besondere Nutzen von Ontologien liegt darin, dass sie Konzepte und Begriffe, Eigenschaften und Beziehungen und ihre Bedeutung aus einem Wissensbereich **formal und eindeutig beschreibbar machen**. Damit können Daten auch über einzelne Sammlungen, Projekte oder Systeme hinweg miteinander in Beziehung gesetzt und gemeinsam ausgewertet werden. Die formale Beschreibung ermöglicht zudem eine maschinelle Verarbeitung der Daten.

So schaffen Ontologien eine Grundlage dafür, komplexe Forschungs- und Sammlungsdaten nicht nur zu dokumentieren, sondern das darin enthaltene fachliche Wissen strukturiert abzubilden und für weitere Forschung nutzbar zu machen.

---

### Ausblick

Ontologien bieten die Grundlage, Wissen über Sammlungsobjekte strukturiert und semantisch zu modellieren. Doch wie lässt sich dies konkret auf Informationen zum kulturellen Erbe anwenden?

> **Wie geht es weiter?**
>
> In der nächsten Einheit **M1E3: Einführung in CIDOC CRM** lernen Sie das Referenzontologie für Kulturerbeinformationen kennen. Sie erfahren, wie dessen Klassen, Eigenschaften und Scope Notes dabei helfen können, die in Ihrer Modellskizze identifizierten Konzepte zu untersuchen und weiter zu präzisieren.

---

### Bibliografie

(Gruber, 1993) Gruber, T. R. (1993). A Translation Approach to Portable Ontology Specifications. Knowledge Acquisition, 5(2), 199–220.

(Rehbein, 2017) Rehbein, M. (2017). Ontologien. In: F. Jannidis, H. Kohle, & M. Rehbein (Hrsg.), *Digital Humanities* (S. 162-176). J.B. Metzler, Stuttgart. https://doi.org/10.1007/978-3-476-05446-3_11.

(Stuckenschmidt, 2011) im Text referenziert? Fehlt nun schon zum zweiten Mal in den Einheiten obwohl in Zotero

(Weller, 2013) Weller, K. (2013). B 6 Ontologien. In: R. Kuhlen, W. Semar, & D. Strauch (Hrsg.), *Grundlagen der praktischen Information und Dokumentationen* (S. 207-218). De Gruyter Saur.

---

























---

## Einführung in CIDOC CRM

**DATENMODELL ENTWICKELN UND IMPLEMENTIEREN AM BEISPIEL** 

Modul 1 (M1): **Von der Sammlung über Modellierentscheidungen zum Diagramm – verstehen und erklären**

Einheit (E3): **Einführung in CIDOC CRM**  

**Dauer:** ~ 15 Min.

**Lernziele:**

Teilnehmende können...

- Ontologie zur Beschreibung von Ressourcen bennen. (LZ-ID 03\_007\_0778)
- Ontologie zur Beschreibung von Ressourcen erläutern. (LZ-ID 03\_007\_0779)
- Kernentitäten (Objekt/Person/Ort/Zeit/Ereignis) einer Objektsammlung benenen. (LZ-ID SODa\_03\_007\_0806)
- Kernentitäten (Objekt/Person/Ort/Zeit/Ereignis) einer Objektsammlung erläutern. (LZ-ID SODa\_03\_007\_0807)
- Begriff Scope Notes benennen. (LZ-ID SODa\_03\_007\_0837)
- Begriff Scope Notes erläutern. (LZ-ID SODa\_03\_007\_0838)
- Resource Description Framework (RDF) als Standard zur Beschreibung von Ressourcen benennen. (LZ-ID SODa\_03\_007\_0843)
- Begriff Domänenontologie benennen. (LZ-ID SODa\_03\_007\_0827)
- Begriff Domänenontologie erläutern. (LZ-ID SODa\_03\_007\_0828)
- Nutzen des Referenzmodells CIDOC CRM benennen. (LZ-ID SODa\_03\_007\_0805)

---

### Was ist CIDOC CRM?

**Kurz gesagt:**

CIDOC CRM bietet einen **gemeinsamen konzeptuellen Rahmen**, um Informationen zum kulturellen Erbe verständlich, strukturiert, interoperabel und formalisiert zu beschreiben.

> **CIDOC CRM**
>
> … ist ein **konzeptuelles Referenzmodell und eine formale Ontologie**, die für die Dokumentation und Integration von Informationen zum kulturellen Erbe entwickelt wurde.
>
> Es beschreibt zentrale Elemente wie:
>
> **Objekte · Personen und Organisationen · Ereignisse · Orte · Zeiträume**
>
> Diese Elemente werden durch **semantisch definierte Beziehungen** miteinander verknüpft. So lässt sich nicht nur beschreiben, welche Informationen über ein Sammlungsobjekt vorliegen, sondern auch, wie diese inhaltlich zusammenhängen.

---

#### Fachlicher Hintergrund

[CIDOC CRM](https://cidoc-crm.org/) ist eine **ISO-zertifizierte Ontologie (ISO 21127)**, die vom **CIDOC-Komitee des ICOM (International Council of Museums)** entwickelt wurde.

Es handelt sich **nicht um einen technischen Implementierungsstandard**, sondern um ein **konzeptuelles Referenzmodell, das in einem Dokument spezifiziert ist** ([Release Version 7.1.3, Stand Februar 2024](https://cidoc-crm.org/get-last-official-release)). CIDOC CRM wurde speziell für die **Dokumentation des kulturellen Erbes** entwickelt.

Es ist eine **formale Repräsentation** grundlegender Konzepte, Begriffe und ihrer Beziehungen im Bereich des kulturellen Erbes.

Es dient als **theoretisches und praktisches Werkzeug**, um **evidenzbasierte Phänomene** im Bereich des kulturellen Erbes zu strukturieren, darzustellen und zu verstehen (CIDOC, 2024a, S. 9).

---

#### Von der Modellskizze zu CIDOC CRM

In Ihrer Modellskizze haben Sie bereits zentrale Elemente des Wissensbereichs Computerspiele und deren Beziehungen identifiziert.

**CIDOC CRM bietet nun ein formal definiertes Vokabular**, mit dem sich diese Elemente und Zusammenhänge einheitlich und präzise beschreiben lassen.

Damit bildet das Modell die Grundlage für den nächsten Schritt: die Übertragung Ihrer konzeptionellen Überlegungen in eine Modellierung mit CIDOC CRM.

---

### Inhalte und Prinzipien des CIDOC CRM

CIDOC CRM bietet einen **konzeptuellen Rahmen**, um Informationen zum kulturellen Erbe sowie die Beziehungen zwischen Personen, Objekten, Orten, Zeiten und Aktivitäten zu beschreiben.

Ein wesentliches Merkmal von CIDOC CRM ist sein **ereigniszentrierter Ansatz** (CIDOC, 2024a, S. 33). Statt ein Objekt ausschließlich anhand einer Liste von Eigenschaften zu beschreiben, ermöglicht das Modell, **Ereignisse und Aktivitäten im Zusammenhang mit dem Objekt** abzubilden, beispielsweise seine Herstellung, Veränderung oder die Übertragung des Gewahrsams.

So können Informationen über die Herstellung eines physischen Spieleexemplars beispielsweise ein Herstellungsereignis, beteiligte Akteur:innen und einen Zeitraum umfassen.

CIDOC CRM definiert **Klassen und Properties**, um solche Beziehungen auszudrücken. In einer maschinenlesbaren Implementierung können diese Beziehungen beispielsweise mithilfe von **Resource Description Framework (RDF)** als Aussagen dargestellt werden (Cyganiak et al., 2014).

> **Die Unterscheidung ist wichtig:**
>
> - Die ereigniszentrierte Modellierung beschreibt, wie Informationen konzeptuell organisiert werden.
> - RDF beschreibt eine Möglichkeit, diese Informationen technisch darzustellen.

---

### CIDOC CRM kennenlernen

Das CIDOC CRM beschreibt nicht nur Klassen und Properties, sondern erläutert auch **Aufbau, Modellierungsprinzipien und konzeptionelle Grundlagen** des Modells. Für die praktische Arbeit mit dem CIDOC CRM ist es daher hilfreich, sich zunächst mit seiner grundlegenden Struktur vertraut zu machen.

Die offizielle Dokumentation bietet dazu einen umfassenden Einstieg:

![CIDOC CRM Table of Contents](../WissKIBits_Modul1/assets/M1E3_CIDOC_TableofContents.png)

> **Abbildung:** Ausschnitt aus dem Inhaltsverzeichnis des CIDOC CRM, [Release Version 7.1.3, Stand Februar 2024](https://cidoc-crm.org/get-last-official-release) (CIDOC, 2024a, S. 3).

---

### Klassen und Properties erkunden

Für die praktische Modellierung ist es wichtig, die **Klassen und Properties des CIDOC CRM** kennenzulernen. Dafür können neben der offiziellen Dokumentation folgende webbasierte Ressourcen genutzt werden:

- **[CIDOC CRM – Classes & Properties](https://cidoc-crm.org/html/cidoc_crm_v7.1.3.html#E41)**  
  Die offizielle Darstellung der **Version 7.1.3** dient als Referenz zum gezielten Nachschlagen. Sie enthält Definitionen und Scope Notes sowie Informationen zu Klassenhierarchien und Properties.

- **[CIDOC CRM Periodic Table](https://remogrillo.github.io/cidoc-crm_periodic_table/?code=E1)**  
  Die interaktive Darstellung bietet einen **visuellen und explorativen Zugang** zu Klassen, Properties und ihren Zusammenhängen.

> **Hinweis:** Die CIDOC CRM Periodic Table basiert auf **CIDOC CRM 7.1** und entspricht damit nicht vollständig der hier verwendeten Version **7.1.3**.
>
> Nutzt sie daher zur Orientierung und zum Erkunden des Modells. Für die genaue Definition und Verwendung von Klassen und Properties ist die offizielle Dokumentation der Version 7.1.3 maßgeblich.

---

### Zentrale Konzepte in CIDOC CRM

| Konzept | Beispielklasse (Entity) | Bedeutung |
|---|---|---|
| Ding | **E70 Thing** | Physisches oder immaterielles Objekt |
| Physisches Objekt | **E22 Human-Made Object** | Artefakt, Exponat, Sammlungsobjekt |
| Akteur | **E21 Person**, **E74 Group** | Individuum oder Organisation |
| Ereignis | **E5 Event** | Eine Handlung oder Veränderung |
| Ort | **E53 Place** | Räumlicher Kontext |
| Zeit | **E52 Time-Span** | Zeitlicher Rahmen |

> **Quelle:** [Release Version 7.1.3, Stand Februar 2024](https://cidoc-crm.org/get-last-official-release)

> **Zentrale Klassen**
>
> CIDOC CRM stellt allgemeine Klassen bereit, um die zentralen Elemente von Kulturerbeinformationen zu beschreiben: **Dinge, Objekte, Akteur:innen, Ereignisse, Orte und Zeiträume**.

---

### Klassenhierarchie und Scope Notes

Die **Scope Note** einer CIDOC CRM-Klasse legt fest:

- **was sie ausdrückt**.
- **welche Bedeutung und Grenzen sie hat**.
- **wann sie verwendet werden sollte**.

**Achtung: Nicht entscheidend sind:**

- der Name der Klasse (Entity),
- ihre hierarchische Position,
- oder intuitive Assoziationen.

**Scope Notes sind maßgeblich für die korrekte Modellierung.**

> **Scope Notes unterstützen Modellierungsentscheidungen**
>
> Eine Scope Note erläutert die beabsichtigte Bedeutung und Verwendung einer CIDOC CRM-Klasse oder -Property.
>
> Sie hilft bei der Beantwortung folgender Fragen:
>
> - Was drückt dieses Element aus?
> - Wo liegen seine semantischen Grenzen?
> - Wann sollte es verwendet werden?
>
> **Grundprinzip:** Wählen Sie eine Klasse oder Property nicht allein aufgrund ihres Namens aus.
>
> Prüfen Sie stets die zugehörige **Scope Note**, um festzustellen, ob sie die beabsichtigte Bedeutung ausdrückt.

---

#### Beispiel E39 Actor

![Beispiel E39 Actor](../WissKIBits_Modul1/assets/E39Actor.jpg)

> **Abbildung:** Die Abbildung veranschaulicht den Aufbau einer Klassenbeschreibung anhand von „E39 Actor“ in CIDOC CRM (CIDOC, 2024a, S. 83).

---

### Eine CIDOC-CRM-Klasse auswählen

> Ein Begriff aus einer Domäne und eine CIDOC-CRM-Klasse können ähnliche Bezeichnungen haben, ohne dass sie dieselbe Art von Entität beschreiben.
>
> Bevor Sie eine CIDOC CRM Klasse auswählen, fragen Sie:
>
> - Worauf bezieht sich der Begriff in unserem Sammlungskontext?
> - Bezeichnet er ein Objekt, ein Informationsobjekt, eine:n Akteur:in, ein Ereignis, eine Bezeichnung oder einen Typ?
> - Entspricht die Scope Note der vorgeschlagenen CIDOC-CRM-Klasse dieser Bedeutung?
> - Welche Beziehungen müssten mithilfe dieser Klasse ausgedrückt werden?
>
> Ziel ist es nicht, eine Klasse mit einer passenden Bezeichnung zu finden, sondern eine Klasse auszuwählen, deren Definition die beabsichtigte Modellierungsaussage unterstützt.

---

### Bedeutung ausdrücken mit CIDOC CRM

CIDOC CRM ist **ereigniszentriert**, d.h., 

> **CIDOC CRM ist ereigniszentriert**
>
> CIDOC CRM beschreibt nicht nur, es beschreibt nicht nur, *was etwas ist*, sondern **was mit ihm passiert** (CIDOC, 2024a, S. 33), wer daran beteiligt war, wo und wann es stattgefunden hat.
>
> Ereignisse verbinden Objekte mit Akteur:innen, Orten und Zeiträumen.
>
> Beispiel: Objekt → Ereignis ← Akteur:in

Aussagen über Ressourcen können in Form von **Triples: Subjekt–Prädikat–Objekt** dargestellt werden. Triples bilden die **syntaktische Grundlage** für die formalisierte semantische Datenmodellierung und ermöglichen es, Ontologien wie CIDOC CRM in maschinenlesbarer Form zu repräsentieren.

Das **RDF (Resource Description Framework)** ist ein Standard zur formalen Beschreibung von maschinenlesbaren Aussagen über Ressourcen in Form von Triples, der auch in WissKI verwendet wird (W3C, 2014).

> **Bedeutung kann durch Triples ausgedrückt werden**
>
> Subjekt → Prädikat → Objekt
>
> Beispiel: Herstellung → durchgeführt von → Nintendo
>
> *Das Videospiel „The Legend of Zelda: A Link to the Past“ wurde 1991 von Nintendo in Kyoto, Japan entwickelt.* (Wikio.D.zelda)

**Unterscheidung zwischen Klassenzuordnung und Beziehungen**

> **Klassenzuordnung:** Beispielsweise „Das Spiel ist ein Objekt.“ → E22 Human-Made Object; Spiel → Instanz von → E22 Human-Made Object.
>
> **Beziehung:** Beispielsweise „Der Titel lautet …“ → E22 → hat Titel → E35 Title; Spiel → hat Titel → Titel.

**Beispiel: Zelda-Spiel (SNES)**

| Natürliche Aussage | CIDOC-CRM-Repräsentation |
|---|---|
| Das Spiel ist ein Objekt. | **E22 Human-Made Object** |
| Der Titel lautet: *The Legend of Zelda: A Link to the Past* | **E22** → *has title* → **E35 Title** |
| Das Spiel wurde produziert. | **E12 Production** |
| Entwickler und Verleger ist Nintendo. | **E12 Production** → *carried out by* → **E74 Group (Nintendo)** |
| Produktionsort ist Kyoto. | *took place at* → **E53 Place (Kyoto)** |
| Veröffentlichungsjahr ist: 1991 | *has time-span* → **E52 Time-Span (1991)** |

---

### Top-Level- vs. Domänenontologien

Eine **Top-Level-Ontologie** beschreibt allgemeine Begriffe wie Zeit, Raum oder Ereignisse unabhängig von einem spezifischen Fach- oder Anwendungsbereich oder einer bestimmten Problemstellung (Rehbein, 2017, S. 165).

Eine **Domänenontologie** spezifiziert grundlegende Begriffe einer Top-Level-Ontologie für einen bestimmten Fach- oder Anwendungsbereich (Domäne) (Rehbein, 2017, S. 166).

In einer projekt- oder anwendungsspezifischen Umsetzung werden die für die Domäne relevanten Konzepte, Ereignisse und Beziehungen beschrieben.

| Top-Level-Ontologie (Grundstruktur) | Domänenontologie (Fachspezifik) |
|---|---|
| z.B. **CIDOC CRM** | Erweiterungen, WissKI-Flavors etc. |
| definiert grundlegende Konzepte | beschreibt fachspezifische Konzepte |
| sorgt für Interoperabilität | erhöht die Präzision |
| ist langfristig stabil | ist an Forschungsbedarfe anpassbar |

> **Referenzmodell und domänenspezifisches Modell**
>
> Eine allgemeine **Referenzontologie** bietet einen gemeinsamen konzeptuellen Rahmen.
>
> Eine **Domänenontologie** passt diesen Rahmen an die Konzepte und Anforderungen eines bestimmten Forschungsbereichs an und spezialisiert ihn entsprechend.
>
> **Hinweis:** CIDOC CRM stellt allgemeine Konzepte bereit, die in unterschiedlichen Bereichen des kulturellen Erbes wiederverwendet werden können. Ein domänenspezifisches Modell baut auf diesem gemeinsamen Rahmen auf, um die für eine Sammlung oder einen Forschungskontext relevanten Informationen zu beschreiben.

---

### Relevanz und Nutzen von CIDOC CRM

WissKI nutzt CIDOC CRM, weil es …

- **eindeutige, maschinenlesbare Bedeutungen** schafft
- **Begriffsmehrdeutigkeit und Datenisolierung** vermeidet
- **institutionenübergreifende Interoperabilität** ermöglicht
- **Ereignisse, Prozesse und Provenienz** systematisch abbildet
- **FAIR & Linked Open Data** unterstützt
- ein **robustes Fundament** für Wissensgraphen bietet
- sich vollständig in **WissKI** integrieren lässt.

> **Warum CIDOC CRM verwenden?**
>
> CIDOC CRM bietet einen gemeinsamen semantischen Rahmen, der dabei hilft,
>
> - die Bedeutung von Daten und ihre Beziehungen explizit zu machen,
> - Ereignisse, Prozesse und Provenienz systematisch abzubilden,
> - Informationen über verschiedene Sammlungen und Systeme hinweg zu verknüpfen und zu vergleichen sowie
> - eine semantische Grundlage für maschinenlesbare und nachnutzbare Forschungsdaten zu schaffen.
>
> In diesem Tutorial bildet CIDOC CRM die semantische Grundlage für die spätere Umsetzung in WissKI.

---

### Ausblick

CIDOC CRM ist eine ISO-zertifizierte, international entwickelte und etablierte Top-Level-Ontologie für den Bereich des kulturellen Erbes. Als formale Repräsentation grundlegender Konzepte, Eigenschaften und ihrer Beziehungen bietet CIDOC CRM ein wertvolles theoretisches und praktisches Werkzeug, um evidenzbasierte Phänomene des kulturellen Erbes zu strukturieren, darzustellen und zu verstehen. 

Die Ontologie ist erweiterbar und semantisch ausdifferenzierbar und damit anschlussfähig an Domänenontologien, die aus anwendungs- und projektspezifischen Kontexten der Forschungs- und Sammlungsarbeit hervorgehen (CIDOC, 2024a; Schwenk & Fischer, 2025).

> **Wie geht es weiter?**
>
> Sie haben nun das CIDOC CRM Referenzmodell kennengelernt, mit dem sich Konzepte, Ereignisse und Beziehungen im Bereich des kulturellen Erbes formal beschreiben lassen.
>
> In der nächsten Einheit **M1E4: FAIR-Konformität mit WissKI** lernen Sie die Wissenschaftliche Kommunikationsinfrastruktur WissKI kennen und erfahren Sie, wie sich ontologiebasierte Strukturen mit WissKI praktisch umsetzen und für die Verwaltung und Nutzung von Forschungsdaten einsetzen lassen. 


---

### Bibliografie

(CIDOC, 2024a) CIDOC CRM Special Interest Group. (2024a). Definition of the CIDOC Conceptual Reference Model: Version 7.1.3. https://cidoc-crm.org/Version/version-7.1.3

(CIDOC, 2024b) CIDOC CRM Special Interest Group. (2024b). Classes & Properties Declarations of CIDOC-CRM version: 7.1.3. https://cidoc-crm.org/html/cidoc_crm_v7.1.3.html 

(Cyganiak et al., 2014) Cyganiak, R., Wood, D., & Lanthaler, M. (2014). RDF 1.1 Concepts and Abstract Syntax. W3C Recommendation, 25 February 2014. https://www.w3.org/TR/rdf11-concepts

(Rehbein, 2017) Rehbein, M. (2017). Ontologien. In: F. Jannidis, H. Kohle, & M. Rehbein (Hrsg.), Digital Humanities (S. 162-176). J.B. Metzler, Stuttgart. https://doi.org/10.1007/978-3-476-05446-3_11.

(RemoGrillo & claude, 2026). RemoGrillo & claude (2026). cidoc-crm_periodic_table. https://github.com/RemoGrillo/cidoc-crm_periodic_table

(Schwenk & Fischer, 2025) Schwenk, G. A. & Fischer, K. (2025). SODa Forum: Konservierungs- und Restaurierungsdokumentation gemeinsam weiterdenken - Ontologieentwicklung im Dialog. https://doi.org/10.5281/zenodo.15481743

(Wikipedia, 2026) Wikipedia (2026) The Legend of Zelda: A Link to the Past. https://de.wikipedia.org/wiki/The_Legend_of_Zelda:_A_Link_to_the_Past

(WissKI, n.d.-b) WissKI (n.d.-b). Features. https://wiss-ki.eu/features

(W3C, 2014) World Wide Web Consortium (W3C). (2014). RDF 1.1 concepts and abstract syntax. https://www.w3.org/TR/rdf11-concepts

























---

## FAIR-Konformität mit WissKI

**DATENMODELL ENTWICKELN UND IMPLEMENTIEREN AM BEISPIEL** 

Modul (M1): **Von der Sammlung über Modellierentscheidungen zum Diagramm – verstehen und erklären**

Einheit (E4): **FAIR-Konformität mit WissKI**  

**Dauer:** ~ 15 Min.

**Lernziele:**

Teilnehmende können...

- für das sammlungsbezogene Forschungsdatenmanagement (FDM) relevante (inter-)nationale IT-Infrastrukturen erläutern. (LZ-ID SODa\_01\_010\_0203)
- geeignete Technologien zur Unterstützung der Anwendung der FAIR-Prinzipien benennen. (LZ-ID 01\_007\_0121)
- FAIR Prinzipien benennen. (LZ-ID 01\_007\_0117)
- das 5-Sterne-Modell für offene Daten benennen. (LZ-ID SODa\_01\_008\_0158a)
- formale Beschreibungssprache W3C Web Ontology Language (OWL) benennen. (LZ-ID SODa\_03\_007\_0842)
- Erlangen CRM / OWL als OWL-Implementierung des Referenzmodells CIDOC CRM benennen. (LZ-ID SODa\_03\_007\_0841)
- die spezifischen Funktionen und Anwendungsbereiche der Wissenschaftlichen Kommunikationsinfrastruktur WissKI benennen. (LZ-ID SODa\_01\_010\_0191a)
- die spezifischen Funktionen und Anwendungsbereiche der Wissenschaftlichen Kommunikationsinfrastruktur WissKI erläutern. (LZ-ID SODa\_01\_010\_0192a)
- Leistungsfähigkeit und Effizienz von IT-Infrastrukturen für das sammlungsbezogene Forschungsdatenmanagement (FDM) mit der Wissenschaftlichen Kommunikationsinfrastuktur WissKI benennen. (LZ-ID SODa\_01\_010\_0202)
- WissKI Pathbuilder als Werkzeug zur Definition einer Ontologiestruktur bennenen. (LZ-ID SODa\_03\_007\_0803)
- WissKI Pathbuilder als Werkzeug zur Definition einer Ontologiestruktur erläutern. (LZ-ID SODa\_03\_007\_0804)
- ereigniszentriertes Modellierungsprinzip mit CIDOC CRM am Beispiel erläutern. (LZ-ID SODa\_03\_007\_0850)
- Resource Description Framework (RDF) als Standard zur Beschreibung von Ressourcen benennen. (LZ-ID SODa\_03\_007\_0843)
- Nutzen der Wissenschaftlichen Kommunikationsinfrastruktur WissKI benennen (LZ-ID SODa\_01\_010\_0204)

---

### WissKI in Kürze

**WissKI** (Wissenschaftliche Kommunikationsinfrastruktur) ist (WissKI, n.d.-a):

- eine freie, quelloffene virtuelle Forschungsumgebung
- entwickelt für Kulturerbe- und Forschungsdaten
- basierend auf Semantic-Web-Technologien
- modular aufgebaut und standardorientiert.

> **Was ist WissKI?**
>
> WissKI (Wissenschaftliche Kommunikationsinfrastruktur) ist eine freie, quelloffene virtuelle Forschungsumgebung für Kulturerbe- und Forschungsdaten.
>
> WissKI verbindet:
>
> - ontologiebasierte Modellierung
> - Semantic-Web-Technologien
> - Forschungsdatenmanagement.
>
> WissKI ermöglicht es, Forschungs- und Sammlungsdaten nach ihrer Bedeutung und ihren Beziehungen zu strukturieren, anstatt sie lediglich in vordefinierten Tabellen zu speichern.

---

### FAIR-Konformität von WissKI

> **Wie unterstützt WissKI FAIR-Daten?**
>
> Die FAIR-Prinzipien zielen darauf ab, Forschungsdaten **auffindbar (Findable) · zugänglich (Accessible) · interoperabel (Interoperable) · nachnutzbar (Reusable)** zu machen.
>
> WissKI kann diese Ziele unterstützen, indem es strukturiertes Datenmanagement mit ontologiebasierten semantischen Beschreibungen verbindet. Beispielsweise können explizit definierte Klassen und Properties dazu beitragen, die Bedeutung von Forschungsdaten transparenter zu machen und die Interoperabilität zwischen Datensätzen zu fördern.
>
> **Wichtig:** Die Nutzung von WissKI macht Forschungsdaten jedoch nicht automatisch FAIR. Die FAIR-Konformität hängt auch davon ab, wie Daten identifiziert, dokumentiert, zugänglich gemacht, lizenziert und langfristig gepflegt werden.
>
> In diesem Tutorial konzentrieren wir uns insbesondere auf den Beitrag der semantischen Modellierung zur **Interoperabilität** und **Nachnutzbarkeit**.

---

WissKI ist **nicht nur** eine Sammlungsdatenbank.

Als **semantisches Datenmanagementsystem** unterstützt es Linked Open Data (LOD) und damit die FAIR-Prinzipien: **Findable, Accessible, Interoperable und Reusable** (WissKI, n.d.-b).

Die Website [**How to FAIR**](https://howtofair.dk/what-is-fair/) (Harm et al., 2022) erläutert die **FAIR-Prinzipien** und zeigt konkrete Handlungsfelder für ihre Umsetzung in Forschungsprojekten auf (Reichert & Hastik, 2025).

Einen Einstieg in LOD bietet das [**5-Sterne-Modell** für offene Daten](https://5stardata.info/de/), das den Weg von digitalen Dokumenten zu vernetzten, maschinenlesbaren Daten beschreibt (Hausenblas, 2012).

Technologien wie das [Resource Description Framework (RDF)](https://www.w3.org/RDF/) (W3C, 2014) und die vom W3C standardisierte [**Web Ontology Language (OWL)**](https://www.w3.org/OWL/) (W3C, 2001) ermöglichen es, Wissen formal und maschinenlesbar darzustellen sowie Daten semantisch zu verknüpfen.

WissKI verwendet als Teil seiner technischen Grundlage die aktuelle Version des **[Erlangen CRM / OWL](https://erlangen-crm.org/current-version)** (Schiemann, 2024), eine OWL-Implementierung der aktuellen Version des CIDOC Conceptual Reference Model (CIDOC CRM) (CIDOC, 2024a).

WissKI kann aber auch andere Ontologien einbinden, sofern sie in einem maschinenlesbaren Format, z. B. RDF oder OWL, vorliegen.

So entstehen interoperable und nachnutzbare Wissensbestände. Ihre konkrete FAIR-Konformität hängt zusätzlich von der Modellierung, Lizenzierung und Bereitstellung ab.

---

### WissKI am GNM

WissKI wird u. a. am [**Germanischen Nationalmuseum (GNM)**](https://www.gnm.de/) in Nürnberg eingesetzt –

- dem größten kulturhistorischen Museum im deutschsprachigen Raum,
- das Maßstäbe für digitale Forschungsinfrastrukturen setzt.

WissKI wird am Germanischen Nationalmuseum (GNM) in Nürnberg als Teil seiner digitalen Forschungsinfrastruktur eingesetzt. Dies veranschaulicht, wie semantische Technologien das Management von Forschungs- und Sammlungsdaten in einem institutionellen Kontext unterstützen können.

![GNM](../WissKIBits_Modul1/assets/gnm.jpg)

> **Abbildung:** [Überblicksseite der Forschungsprojekte Archiv am GNM](https://www.gnm.de/forschung/forschungsprojekte-archiv) (GNM, n.d.-a)

![GNM innen](../WissKIBits_Modul1/assets/gnm_2.JPG)

> **Abbildung:** [Überblicksseite Sammlungen am GNM](https://www.gnm.de/sammlungen/ueberblick-sammlungen) (GNM, n.d.-b)

---

### WissKI und Drupal

WissKI ist **keine eigenständige Software**, sondern ein Set an Modulen (knurg, 2025), die das Content-Management-System [**Drupal**](https://new.drupal.org/) um Funktionen für das ontologiebasierte Forschungsdatenmanagement semantisch erweitern (Drupal, 2024).

![Drupal](../WissKIBits_Modul1/assets/drupal.JPG)

> **Abbildung:** WissKI-Integration in Drupal (Fichtner et al., 2023, S. 2)

Drupal stellt das zugrunde liegende Webanwendungs-Framework bereit, während WissKI die Verwendung semantischer Modelle zur Strukturierung und Verwaltung von Forschungsdaten unterstützt.

Entscheidend ist, dass WissKI ein semantisches Modell mit der Art und Weise verbindet, wie Forschungsinformationen im System organisiert und bearbeitet werden.

#### Zusammenspiel von Drupal und WissKI

Drupal stellt das Anwendungs-Framework bereit, WissKI ergänzt die semantische Datenebene.

**Drupal stellt bereit …**

- Benutzer-, Rollen- und Rechteverwaltung
- Zugriffskontrolle
- modulare Systemarchitektur (Framework)
- Benutzeroberfläche (GUI) und Schnittstellen für den Datenaustausch (REST/JSON)
- mehrsprachige Unterstützung

**WissKI ergänzt …**

- ontologiebasierte Modellierung und semantische Datenstrukturierung
- Pathbuilder, ein Werkzeug zur Definition semantischer Pfade
- RDF-Triple-Store zur Speicherung der semantischen Daten
- SPARQL-Endpunkt für Abfragen und Zugriff
- Publikation als Linked Open Data (LOD)

---

### Der WissKI Pathbuilder

Der **Pathbuilder** ist das **Herzstück von WissKI**.

![Pathbuilder](../WissKIBits_Modul1/assets/pathbuilder.jpg)

> **Abbildung:** Pathbuilder in WissKI mit Pfadgruppen, Pfaden und Feldeinstellungen zur semantischen Modellierung der Domäne Computerspiele bis WissKI (version 8.x-3.16) und Drupal (version 11.3.13).

![Pathbuilder](../WissKIBits_Modul1/assets/pathbuilder_new.JPG)

> **Abbildung:** Pathbuilder in WissKI mit Pfadgruppen, Pfaden und Feldeinstellungen zur semantischen Modellierung der Domäne Computerspiele ab WissKI (version 8.X-4.9) und ab Drupal (version 11.4.11). 

> **Was macht der Pathbuilder?**
>
> Die im Pathbuilder modellierten semantischen Strukturen werden in WissKI technisch als RDF-Wissensgraph gespeichert. Damit verbindet WissKI die nutzerfreundliche Modellierung mit den Standards des Semantic Web.
>
> Der Pathbuilder definiert **Gruppen** und **Pfade** innerhalb der Ontologie, und legt die für bestimmte Datenstrukturen relevanten Klassen und Properties fest. Dadurch ermöglicht er eine strukturierte Datenerfassung:
>
> - **Gruppen** organisieren semantische Entitäten, z.B. Objekte, Personen, Orte oder Ereignisse.
>
> - **Pfade** definieren semantische Beziehungen zwischen diesen Entitäten, z.B. Objekt → wurde geschaffen von → Person.
>
> - **Widgets/Felder** stellen nutzerfreundliche Oberflächen bereit, um Daten auf Grundlage dieser Strukturen einzugeben und zu verwalten.
>
> Für den Moment genügt es zu verstehen, dass der Pathbuilder auf einem bestehenden semantischen Modell aufbaut. Er ersetzt nicht den Prozess, dieses Modell zu entwickeln oder zu definieren.

So ist es möglich, in WissKI **nicht mit Tabellen**, sondern mit **ontologiebasierten Strukturen** zu arbeiten.

Gleichzeitig bleibt WissKI flexibel, ermöglicht semantische Konsistenz und unterstützt die Nutzenden bestmöglich bei der Datenpflege.

---

### Semantisches Modellieren auf *WissKI-Art*

In WissKI werden **nicht nur Daten** gespeichert und erfasst, sondern **Bedeutung** modelliert.

Das bedeutet, dass Forschungsdaten nicht einfach als isolierte Informationen erfasst werden. Ihre Bedeutung und ihre Beziehungen zueinander werden mithilfe eines semantischen Modells beschrieben.

Die Leitfragen lauten:

- **Wie hängen die Dinge, die wir beschreiben möchten, miteinander zusammen?**
- **Welche realen Beziehungen bestehen zwischen diesen Dingen?**

!?[Video](../WissKIBits_Modul1/assets/semanticModelling.mp4)

> **Video:** Wie Aussagen über Personen, Objekte, Orte und Ereignisse in WissKI ein Netzwerk miteinander verknüpfter Informationen bilden.

Betrachten wir das Beispiel der Person **Albrecht Dürer**. Informationen über ihn können unter anderem Folgendes umfassen:

- seine Geburt in → **Nürnberg** (Ort)
- sein Geburtsdatum → **ein bestimmter Zeitpunkt** (Datum)
- seine Beziehung zu seiner Mutter → **Barbara Dürer** (Person)
- die Schaffung eines → **Selbstbildnisses** (Objekt)
- den in einer historischen **Quelle** dokumentierten **Entstehungszeitpunkt** (Datum und Objekt)
- während → **seiner künstlerischen Schaffensperiode** (Zeitraum)
- und den Entstehungsort → **Nürnberg** (Ort)

Anstatt diese Angaben als voneinander unabhängige Fakten zu behandeln, macht die semantische Modellierung ihre Beziehungen explizit.

Grundlage dafür ist das **ereigniszentrierte Modellierungsprinzip des CIDOC CRM**.

Eine Aussage wie:

> „Das Selbstbildnis wurde von Albrecht Dürer geschaffen.“

wird so als einzelne, eindeutig referenzierbare Beziehung gespeichert. Viele solcher Aussagen verbinden sich zu einem gerichteten Graphen, der komplexe Zusammenhänge maschinenlesbar abbildet.

Gemeinsam bilden diese Tripel den Wissensgraphen, den WissKI verwaltet.

Der WissKI Pathbuilder überführt dabei auf CIDOC CRM basierende ontologische Modelle in entsprechende RDF-Strukturen.

Pfadgruppen entsprechen dabei Entitäten, Pfade definieren Beziehungen und die daraus generierten Formulare ermöglichen es, bei der Datenerfassung konsistente Aussagen im Wissensgraphen zu erzeugen.

---

### Ereigniszentrierte Modellierung mit CIDOC CRM

Ein zentrales Prinzip des CIDOC CRM ist die ereigniszentrierte Modellierung.

Objekte, Personen und Orte werden nicht nur anhand isolierter Eigenschaften beschrieben. Stattdessen bieten **Ereignisse und Aktivitäten** – z.B. Geburt, Herstellung, Nutzung oder Erwerb – einen Kontext, in dem Akteur:innen, Objekte, Orte und Zeiten miteinander in Beziehung gesetzt werden können.

So kann die Entstehung eines Selbstbildnisses von Albrecht Dürer als Herstellungsereignis modelliert werden, an dem der Künstler und das Kunstwerk beteiligt sind und dem ein Zeitraum zugeordnet ist.

Dieser Ansatz hilft uns, nicht nur zu beschreiben, **was** über ein Objekt bekannt ist, sondern auch, **wie** es mit anderen Entitäten zusammenhängt.

Technisch basiert dieser Wissensgraph auf dem Resource Description Framework (RDF) siehe M1E3: Einführung in CIDOC CRM. Informationen werden dabei als sogenannte Tripel gespeichert:

- **Subjekt** – die beschriebene Ressource
- **Prädikat** – ihre Eigenschaft oder Beziehung
- **Objekt** – ein Wert oder eine weitere Ressource

---

### Von semantischen Beziehungen zum Wissensgraphen

Die in einem semantischen Modell definierten Beziehungen können mithilfe des Resource Description Framework (RDF) in maschinenlesbarer Form dargestellt werden.

RDF beschreibt Informationen als Aussagen, die aus drei Bestandteilen bestehen und als Tripel bezeichnet werden:

- **Subjekt** – die beschriebene Ressource
- **Prädikat** – ihre Eigenschaft oder Beziehung
- **Objekt** – ein Wert oder eine weitere Ressource

Eine Aussage wie **„Albrecht Dürer schuf ein Selbstbildnis.“** kann beispielsweise als Beziehung zwischen dem Künstler und dem Kunstwerk ausgedrückt werden.

In einem ereigniszentrierten CIDOC-CRM-Modell lässt sich diese Beziehung präziser über ein **Herstellungsereignis** beschreiben, das den Künstler mit dem Kunstwerk verbindet.

Viele miteinander verknüpfte RDF-Aussagen bilden einen **Wissensgraphen**. Dieser macht Beziehungen zwischen Ressourcen explizit und ermöglicht es, Informationen miteinander zu verknüpfen und softwaregestützt zu verarbeiten.

---

#### Wie WissKI diese Beziehungen nutzt

WissKI verwendet ein ontologiebasiertes semantisches Modell, um die im System erfassten Informationen zu strukturieren.

Der **WissKI Pathbuilder** definiert Pfade durch die Ontologie, mit denen die Dateneingabe organisiert und Informationen miteinander verknüpft werden können.

Pfadgruppen organisieren zusammengehörige Pfade, während einzelne Pfade Abfolgen von Klassen und Properties festlegen. Auf Grundlage dieser Konfigurationen können in WissKI Strukturen für die Dateneingabe generiert werden.

Wenn Nutzende Informationen über diese Strukturen eingeben, kann WissKI die daraus entstehenden Aussagen entsprechend dem konfigurierten semantischen Modell als RDF-Daten speichern.

In **Modul 3 (M3): Vom Diagramm zu Pfaden – erläutern und anwenden** können Sie erkunden, wie sich ein Diagramm mit ausgewählten Ontologiepfaden in eine WissKI-Pathbuilder-Konfiguration überführen lässt.

---

### Relevanz von WissKI

> **Warum ist WissKI relevant?**
>
> WissKI verbindet **konzeptionelle Modellierung mit technischer Umsetzung** und unterstützt die strukturierte Erfassung, Verwaltung und Nachnutzung von Forschungsdaten im Kulturerbebereich.

WissKI …

- ermöglicht **ontologiebasierte Datenmodellierung** anstelle starrer Tabellenschemata,
- fördert **semantische Konsistenz und Interoperabilität** durch etablierte Ontologien wie **CIDOC CRM**,
- unterstützt die **FAIR-Prinzipien** zur Auffindbarkeit, Zugänglichkeit, Interoperabilität und Nachnutzbarkeit von Forschungsdaten,
- generiert **Eingabeformulare** auf Grundlage semantischer Pfade,
- ermöglicht die Veröffentlichung von Daten als **Linked Open Data** und
- unterstützt **semantische Abfragen mit SPARQL**.

---

### Die Semantik ist zentral für WissKI

Von der Semantik zu nutzbaren Forschungsdaten:

- **CIDOC CRM** definiert Klassen (Entities) und Eigenschaften (Properties)
- **Semantische Pfade** übersetzen das Modell in eine nutzbare Datenstruktur
- **Formulare** sichern konsistente Dateneingabe und reduzieren Interpretationsspielräume
- **RDF-Wissensgraph** ermöglicht Austausch, Nachnutzung und LOD-Publikation

Dadurch werden Sammlungsdaten nicht nur dokumentiert, sondern semantisch so strukturiert, dass sie langfristig verständlich, interoperabel und maschinenlesbar auswertbar sind.

---

### Informationen zu WissKI und WissKI Community (Stand: August 2026)

- **News, Informationen und WissKI-Dokumentation auf der WissKI-Homepage:** https://wiss-ki.eu/de

- **Einführungen in WissKI-Features:**
  - YouTube-Kanal WissKIProjekt: https://www.youtube.com/@wisskiproject
  - YouTube-Kanal WissKI: https://www.youtube.com/@wisski5763

- **WissKI-Dokumentation:**
  - WissKI-Dokumentation mit Tutorials, How-tos, Guides und einem Glossar: https://project.pages.drupalcode.org/wisski/
  - WissKI-Moduldokumentation: https://www.drupal.org/docs/extending-drupal/contributed-modules/contributed-module-documentation/wisski

- **News und Community:**
  - Mattermost: https://chat.wiss-ki.eu/wisski/channels/town-square
  - Mastodon: @wisski@fedihum.org
  - Facebook: https://www.facebook.com/wisskiproject/
  - Webseite WissKICommunity der Universitätsbibliothek Heidelberg: https://sempub.ub.uni-heidelberg.de/wisski_projekte/de

- **WissKI-Anwender*innentreffen:** https://wiss-ki.eu/taxonomy/term/63  
  **Jährliche Zusammenkunft der WissKI-Community** am Germanischen Nationalmuseum Nürnberg (GNM), um gemeinsam über Projekte und Themen zu diskutieren, sich über aktuelle Entwicklungen zu informieren und gemeinsam **Lösungen für Herausforderungen rund um die Weiterentwicklung und Nutzung von WissKI** zu finden (WissKI, n.d.-a; WissKI, 2026).

---

### Ausblick

**WissKI** bietet eine technische Umgebung, in der semantische Datenmodelle umgesetzt und für die Arbeit mit Sammlungs- und Forschungsdaten nutzbar gemacht werden können.

In der folgenden Einheit wird dieser **Modellierungsprozess anhand eines konkreten Beispiels praktisch nachvollzogen**. Ausgangspunkt ist ein **Beispielobjekt aus der Domäne Computerspiele**, das schrittweise semantisch modelliert wird. Dabei werden die bisher im Modul vorgestellten Schritte zusammengeführt: von der **konzeptuellen Modellskizze** über die **formalisierte Darstellung** der relevanten Konzepte, Eigenschaften und Beziehungen mit **CIDOC CRM** bis hin zum daraus resultierenden **Domänenmodell** auf Grundlage des CIDOC CRM.

Die Praxiseinheit zeigt damit, wie ausgehend von einem konkreten Sammlungsobjekt eine formale semantische Modellierung entwickelt und ein **CIDOC CRM-basiertes formalisiertes Modell** entsteht.

> **Wie geht es weiter?**
>
> Sie haben nun gesehen, wie WissKI die semantische Modellierung mit dem technischen Forschungsdatenmanagement verbindet.
>
> In der nächsten, das Modul 1 abschließenden Praxiseinheit **M1EÜ: CIDOC CRM Formalisierung** kehren Sie zu Ihrem Beispielobjekt und Ihrer Modellskizze zurück und entwickeln Schritt für Schritt dessen semantisches Domänenmodell.

---

### Bibliografie

(CIDOC, 2024a) CIDOC CRM Special Interest Group. (2024a). Definition of the CIDOC Conceptual Reference Model: Version 7.1.3. https://cidoc-crm.org/Version/version-7.1.3

(Drupal, 2024) Drupal Association (2024) Drupal 11.4.5 Drupal Core. https://www.drupal.org/project/drupal/releases/11.4.5

(Fichtner et al., 2023) Fichtner, M., Nasarek, R., & Wiesing, T. (2023). WissKI: A Virtual Research Environment Based on Drupal. *Proceedings of the Conference on Research Data Infrastructure*, 1. https://doi.org/10.52825/cordi.v1i.353

(GNM, n.d.-a) Germanisches Nationalmuseum (GNM) (n.d.-a). Forschungsprojekte-Archiv. https://www.gnm.de/forschung/forschungsprojekte-archiv

(GNM, n.d.-b) Germanisches Nationalmuseum (GNM) (n.d.-b). Sammlungen. Von der Archäologie bis ins 20. Jahrhundert. https://www.gnm.de/sammlungen/ueberblick-sammlungen

(Harm, et al., 2022) Harm Buss, M. C., Bayle Deutz, D., Flindt Holmstrand, K., Væring Larsen, A., & Vlachos E. (2022). How to FAIR. https://howtofair.dk/what-is-fair/

(Hausenblas, 2012) Hausenblas, M. (2012, Januar 22). *5-star open data* (M. Findeisen, Übers.). https://5stardata.info/de/

(knurg, 2025) knurg (2025). Drupal Modul WissKI. https://www.drupal.org/project/wisski

(W3C, 2001) OWL Working Group. (2012, Dezemberg 11). OWL - Web Ontology Language (OWL). World Wide Web Consortium. https://www.w3.org/OWL/

(W3C, 2014) RDF Working Group. (2014, Februar 25). RDF - Resource Description Framework (RDF). World Wide Web Consortium. https://www.w3.org/RDF/

(Reichert & Hastik, 2025) Reichert, R., & Hastik, C. (2025, August 7). *SODa Basiskurs zu Erschließung und Forschungsdatenmanagement in Universitätssammlungen. Modul 1*. Zenodo. https://doi.org/10.5281/zenodo.16761352

(WissKI, n.d.-a) WissKI. (n.d.-a). WissKI Events. https://wiss-ki.eu/events

(WissKI, n.d.-b) WissKI. (n.d.-b). WissKI Features. https://wiss-ki.eu/features

(WissKI, 2026) WissKI. (2026). WissKI Anwender*innentreffen (WAT). https://wiss-ki.eu/taxonomy/term/63






































---

## CIDOC CRM Formalisierung

**DATENMODELL ENTWICKELN UND IMPLEMENTIEREN AM BEISPIEL** 

Modul (M1): **Von der Sammlung über Modellierentscheidungen zum Diagramm – verstehen und erklären**

Übungseinheit (EÜ): **CIDOC CRM Formalisierung**  

**Dauer:** ~ 20 Min.

**Lernziele:**

Teilnehmende können...

- Kernentitäten (Objekt/Person/Ort/Zeit/Ereignis) einer Objektsammlung anwenden. (LZ-ID SODa\_03\_007\_0811)
- Datentyp-Eigenschaften des Referenzmodells CIDOC CRM benennen. (LZ-ID SODa\_03\_007\_0808) 

*Redaktioneller Hinweis: Die Zuordnung dieser kompetenzorientierten Lernziele zu den bestehenden SODa-Lernziel-IDs ist noch abzustimmen. Das ursprüngliche Lernziel zu Datentyp-Eigenschaften wird hier nicht geprüft und sollte einer späteren Einheit zugeordnet werden.*


---

### Ziel und Szenario

In dieser **abschließenden Praxisübung von Modul 1** greifen Sie Ihre konzeptuelle Modellskizze aus der Aktivierungsübung M1E0A wieder auf.

Sie untersuchen am Beispiel von **The Legend of Zelda: A Link to the Past**, wie ausgewählte Konzepte und Ereignisse mithilfe des **CIDOC CRM** beschrieben werden könnten. Dabei geht es noch nicht darum, eine vollständige Ontologie zu erstellen oder technische Pfade zu implementieren. Vielmehr soll sichtbar werden, dass die Überführung von Domänenwissen in ein Referenzmodell **Modellierungsentscheidungen** erfordert.


> **Transfer:** Von der konzeptuellen Modellskizze zum CIDOC CRM-basierten formalisierten Modell
>
> **Leitfrage:**
>
> Was meinen wir mit einem Begriff – und welche CIDOC-CRM-Klasse beschreibt diese Bedeutung möglichst passend?
>
> Wählen Sie **zwei Elemente** aus Ihrer Modellskizze aus, prüfen Sie mögliche Klassen anhand der **Scope Notes** und begründen Sie Ihre Entscheidungen.
>
> Ziel ist eine **erste, überprüfbare CIDOC-CRM-basierte Formalisierung** Ihrer Modellskizze.

---

### Ausgangspunkt: Modellskizze zu „Zelda“

Verwenden Sie Ihre eigene Modellskizze aus M1E0A oder die dort bereitgestellte Musterlösung.

![Konzeptuelle Modellskizze aus Modul 1](../WissKIBits_Modul1/assets/mindmap.png)

In der Aktivierungsübung haben Sie Konzepte, Ereignisse und Beziehungen zunächst in eigenen Worten festgehalten. 

---

#### Mapping auf CIDOC CRM

Nun betrachten Sie diese aus Sicht eines **Referenzmodells**, dem CIDOC CRM.

> **Von der eigenen Bezeichnung zur Bedeutung**
>
> Orientieren Sie sich an folgenden Fragen:
>
> - Bezeichnet „Spiel“ den **Informationsinhalt**, eine **bestimmte Fassung** oder ein **physisches Spieleexemplar**?
> - Handelt es sich bei „Titel“ um eine **Benennung** oder bei einer Inventarnummer um einen **Identifikator**?
> - Beschreibt „Genre“ eine **Klassifikation**?
> - Welche Zuordnungen lassen sich anhand einer **Scope Note** begründen?
> - Wo sind mehrere Modellierungen denkbar?

**Merke:** Eine ähnlich klingende Klassenbezeichnung ist noch kein Beleg dafür, dass die Klasse die gemeinte Bedeutung trifft.

---

### Warum CIDOC CRM?

Das **CIDOC Conceptual Reference Model (CIDOC CRM)** stellt Klassen und Eigenschaften für die semantische Beschreibung von Kulturerbeinformationen bereit. Es hilft, Begriffe aus unterschiedlichen Sammlungen und Forschungszusammenhängen auf nachvollziehbare Weise zu interpretieren.

Die Zuordnung folgt einem einfachen Denkweg:

**Domänenbegriff → gemeinte Bedeutung klären → CIDOC-CRM-Klasse nachschlagen → Scope Note prüfen → Entscheidung begründen**

Ein Beispiel zeigt, warum das wichtig ist:

| Gemeinte Bedeutung | Mögliche CIDOC-CRM-Klasse |
|---|---|
| Eine allgemeine Benennung | **E41 Appellation** |
| Der Titel eines Spiels | **E35 Title** |
| Eine Inventarnummer eines Sammlungsexemplars | **E42 Identifier** |

**E35 Title** und **E42 Identifier** sind speziellere Formen von **E41 Appellation**. Ein Titel ist jedoch nicht mit dem Spiel selbst gleichzusetzen. Welche Entität den Titel trägt und über welche Property sie damit verbunden ist, wird in den folgenden Modulen genauer modelliert.

---

### Schwerpunkt dieser Praxisübung

Arbeiten Sie mit den drei Bereichen weiter, die Sie aus der Aktivierungsübung kennen:

- **Spieletitel:** Benennungen und mögliche Titelvarianten;
- **Spieleigenschaften:** beispielsweise Genre (Action-Adventure) und Plattform (Super Nintendo Entertainment System, SNES);
- **Narrative Elemente:** beispielsweise Handlung, Spielwelt und Spielfiguren wie Zelda.

Sie können auch Personen, Organisationen, Ereignisse oder physische Sammlungsobjekte aus Ihrer Skizze auswählen. Entscheidend ist, dass Sie **zwei Elemente** hinsichtlich ihrer Bedeutung genau untersuchen und nicht möglichst viele Klassen sammeln.

> **Modellierungsentscheidung vorbereiten und Bedeutung festlegen**
>
> Prüfen Sie bei jedem Element:
>
> - Was genau bezeichnet der Begriff im Kontext der Sammlung?
> - Ist ein Objekt, Informationsinhalt, Akteur, Ereignis, eine Benennung oder ein Typ gemeint?
> - Welche Klasse kommt infrage?
> - Passt ihre Scope Note zu dieser Bedeutung?
> - Welche Frage bleibt offen?

---

### Praxisübung – Modellieren mit CIDOC CRM

**Arbeitsformat:** Einzelarbeit oder Kleingruppen (2–5 Personen); anschließend kurzer Vergleich oder Selbstreflexion

**Material:** Eigene Modellskizze aus M1E0A oder Musterlösung, Zugang zur CIDOC-CRM-Dokumentation, Papier/Stift oder digitales Whiteboard

**Zeit:**20 Minuten 

> **Vorbereitung**
>
> 1. Öffnen Sie Ihre konzeptuelle Modellskizze oder die Musterlösung aus M1E0A.
> 2. Öffnen Sie die [CIDOC-CRM-Dokumentation (Version 7.1.3)](https://cidoc-crm.org/html/cidoc_crm_v7.1.3.html). Optional können Sie die [CIDOC CRM Periodic Table](https://remogrillo.github.io/cidoc-crm_periodic_table) zur Orientierung nutzen.


**Aufgabe:**  Erste CIDOC-CRM-Zuordnungen untersuchen und begründen

Untersuchen Sie **zwei Konzepte oder Ereignisse** aus Ihrer Modellskizze. Ordnen Sie ihnen **vorläufig** geeignete CIDOC-CRM-Klassen zu und begründen Sie Ihre Wahl mithilfe der Scope Notes.

---

#### Schritt 1 · Auswählen und Bedeutung klären

Wählen Sie **zwei Elemente** aus Ihrer Modellskizze aus. Beschreiben Sie jeweils in einem Satz, **was genau gemeint ist**.

Beispiel: „Spieletitel“ bezeichnet die Benennung des Spiels, **nicht** das physische Spielemodul.

---

#### Schritt 2 · Zuordnen und überprüfen

Suchen Sie für jedes Element eine mögliche CIDOC-CRM-Klasse und lesen Sie ihre **Scope Note**.

Als erste Orientierung können folgende Klassen dienen:

| CIDOC-CRM-Klasse | Möglicher Anwendungsfall |
|---|---|
| **E73 Information Object** | Spiel als identifizierbarer Informationsinhalt |
| **E22 Human-Made Object** | Konkretes physisches Spieleexemplar |
| **E21 Person** | Beteiligte Einzelperson |
| **E74 Group** | Organisation oder Entwicklergruppe |
| **E12 Production** | Herstellung eines materiellen Exemplars |
| **E35 Title** | Spieletitel als Benennung |
| **E42 Identifier** | Inventarnummer oder anderer Identifikator |
| **E55 Type** | Genre als Klassifikation |

**Wichtig:** Diese Beispiele sind **Prüfkandidaten, keine Musterlösung**. 

Die Entwicklung eines digitalen Spiels ist nicht automatisch eine **E12 Production**. Auch eine „Plattform“ kann einen Typ, eine technische Umgebung oder ein konkretes Gerät meinen; **E55 Type** ist daher nicht immer passend.

Nutzen Sie dazu folgende Ressourcen:

- **Offizielle CIDOC-CRM-Dokumentation, Version 7.1.3:** Das Dokument enthält die maßgeblichen Definitionen, Scope Notes, Klassenhierarchien und Eigenschaften. [Link](https://cidoc-crm.org/sites/default/files/cidoc_crm_version_7.1.3.pdf) (CIDOC, 2024a)
- **Webbasierter HTML-Navigator für CIDOC CRM:** Die offizielle Darstellung der **Version 7.1.3** eignet sich zum gezielten Nachschlagen. [Link](https://cidoc-crm.org/html/cidoc_crm_v7.1.3.html) (CIDOC, 2024b)
- **CIDOC CRM Periodic Table:** Eine visuelle Orientierungshilfe, um Klassen, Eigenschaften und ihre Beziehungen zu erkunden. [Link](https://remogrillo.github.io/cidoc-crm_periodic_table) (RemoGrillo & claude, 2026)

---

#### Schritt 3 · Begründen und dokumentieren**

Dokumentieren Sie Ihre Modellierungsentscheidungen:

| Domänenkonzept | Gemeinte Bedeutung | Mögliche CIDOC-CRM-Klasse | Begründung anhand der Scope Note | Offene Frage |
|---|---|---|---|---|
| 1. … | … | E… | … | … |
| 2. … | … | E… | … | … |

Ergänzen Sie die Klassenkandidaten in Ihrer Modellskizze. Markieren Sie unsichere Zuordnungen mit einem **Fragezeichen (?)**.

---

#### Schritt 4 · Vergleichen und überarbeiten**

Vergleichen Sie Ihre Ergebnisse mit denen anderer Teilnehmender oder mit dem Musterbeispiel und überprüfen Sie sie nochmals anhand der Scope Notes.

![CIDOC CRM Musterbeispiel](../WissKIBits_Modul1/assets/Mindmap.png)

> **Abbildung:** Beispiel eines CIDOC CRM Mappings zum Computerspiel **„The Legend of Zelda: A Link to the Past“**. Die Darstellung dient als Ausgangspunkt für die Diskussion von Modellierungsentscheidungen und ist nicht als die einzig richtige Lösung zu verstehen.

Fragen Sie sich:

- Haben wir bei einem ähnlichen Begriff **dieselbe Bedeutung** vorausgesetzt?
- Welche Aussage der **Scope Note** stützt unsere Entscheidung?
- Wäre bei einer anderen Interpretation eine **andere Klasse** geeigneter?
- Welche Beziehungen unserer Modellskizze müssen später noch genauer geprüft werden?

Überarbeiten Sie bei Bedarf Ihre Begründungen. Es ist ausdrücklich erlaubt, eine Zuordnung als **vorläufig** zu kennzeichnen.

**Tipp:** Entscheidend ist nicht die Anzahl der zugeordneten Klassen, sondern die Nachvollziehbarkeit und Begründung Ihrer Modellierungsentscheidungen. Sie sollten Ihre Modellierung und die getroffenen Entscheidungen erklären und begründen können.

---

### Ergebnis

Sie haben Ihre konzeptuelle Modellskizze aus der Aktivierungsübung in ein mit CIDOC CRM **formalisiertes Modell** überführt.

Ihre Skizze und Ihre Dokumentation enthalten nun:

- **zwei ausgewählte Domänenkonzepte oder Ereignisse** mit geklärter Bedeutung,
- **zwei vorläufige CIDOC-CRM-Klassenzuordnungen**,
- **kurze Begründungen** anhand der jeweiligen Scope Notes und
- gegebenenfalls **offene Fragen oder alternative Zuordnungen**.

> **Selbstcheck · Bedeutung statt bloßer Bezeichnung**
>
> Können Sie für beide Elemente erklären, **was** Sie modellieren möchten, **warum** die ausgewählte Klasse passt und **welche Frage** noch offen ist?
>
> Die Skizze ist **noch keine vollständig formalisierte OWL-Ontologie**.

---

### Ausblick

> **Wie geht es weiter?**
>
> Speichern Sie Ihre überarbeitete Modellskizze und die dokumentierten Entscheidungen. Sie bilden den Ausgangspunkt für die weitere Modellierung.
>
> In **Modul 2: Modellieren mit CIDOC CRM – verstehen und anwenden** prüfen und präzisieren Sie Ihre Zuordnungen und formalisieren einen kleinen Ontologieausschnitt in Protégé.
>
> In **Modul 3: Vom Diagramm zu Pfaden – erläutern und anwenden** nutzen Sie die Klassen und Beziehungen zur Vorbereitung eines Diagramms und einer WissKI-Pathbuilder-Konfiguration.

---

### Bibliografie

(CIDOC, 2024a) CIDOC CRM Special Interest Group. (2024). *Definition of the CIDOC Conceptual Reference Model: Version 7.1.3.* https://cidoc-crm.org/Version/version-7.1.3

(CIDOC, 2024b) CIDOC CRM Special Interest Group. (2024). *Classes & Properties Declarations of CIDOC-CRM version: 7.1.3.* https://cidoc-crm.org/html/cidoc_crm_v7.1.3.html

(RemoGrillo & claude, 2026) RemoGrillo & claude. (2026). *cidoc-crm_periodic_table.* https://github.com/RemoGrillo/cidoc-crm_periodic_table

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

module: Modellieren mit CIDOC CRM – verstehen und anwenden

unit: Combined Module 2

description: Das SODa How-to-Tutorial vermittelt am Beispiel einer Computerspielsammlung Grundlagen und praktische Arbeitsschritte der ontologiegestützten Modellierung von Forschungsdaten. Die Lernenden entwickeln ein semantisches Datenmodell auf Grundlage des CIDOC CRM und setzen dieses schrittweise mit Protégé, Draw.io und WissKI um.



keywords: WissKI, CIDOC CRM, Ontologie, Domänenontologie, semantische Modellierung, Forschungsdaten, Forschungsdatenmanagement, OER

community: Wissenschaftliche Kommunikationsinfrastruktur (WissKI) und Sammlungen, Objekte, Datenkompetenzen (SODa)

PublicationDate: 2026-11-05

LearningResourceType: How-to-Tutorial

--->

# WissKI Bits: Ontologiebasierte Modellierung von Forschungsdaten

**DATENMODELL ENTWICKELN UND IMPLEMENTIEREN AM BEISPIEL** 

Modul 2 (M2): **Modellieren mit CIDOC CRM – verstehen und anwenden**

Einheit 00 (E00): **Willkommen, Zielsetzung und Ablauf**  

**Dauer:** ~ 10 Min.


---

## Willkommen bei WissKI Bits: Ontologiebasierte Modellierung von Forschungsdaten

In **Modul 2: Modellieren mit CIDOC CRM – verstehen und anwenden** lernen Sie, wie eine konzeptuelle Modellskizze schrittweise in eine **formale Ontologiestruktur** überführt werden kann.

Ausgehend von der in **Modul 1: Von der Sammlung über Modellierentscheidungen zum Diagramm – verstehen und erklären** entwickelten Modellskizze überprüfen, präzisieren und implementieren Sie Ihre bisherigen Modellierungsentscheidungen.

Anhand des Beispiels aus der **Computerspielsammlung** untersuchen Sie, welche Klassen und Eigenschaften des Referenzmodells **CIDOC CRM** für die Beschreibung der ausgewählten Konzepte, Ereignisse und Beziehungen geeignet sind.

Dabei lernen Sie, wie Sie bestehende Ontologieelemente wieder verwenden, bei Bedarf domänenspezifische Erweiterungen entwickeln und Ihre Modellierungsentscheidungen anhand der Scope Notes des CIDOC CRM fachlich begründen können.

Anschließend setzen Sie ausgewählte Teile Ihrer Modellskizze mithilfe des Ontologie-Editors **Protégé** und einer OWL-Implementierung des CIDOC CRM formal um.

Die entstehende maschinenlesbare Ontologiestruktur bildet die Grundlage für die weitere Visualisierung und technische Implementierung in **Modul 3: Vom Diagramm zu Pfaden – erläutern und anwenden**.

> **Worum geht es in diesem Modul?**
>
> Ausgehend von einer konzeptuellen Modellskizze untersuchen Sie, wie ausgewählte Konzepte, Ereignisse und Beziehungen mithilfe von CIDOC CRM formal beschrieben werden können.
>
> Sie überprüfen und begründen Ihre Modellierungsentscheidungen, verwenden bestehende Ontologieelemente wieder und ergänzen diese bei Bedarf um domänenspezifische Elemente.
>
> Mithilfe von **Protégé** überführen Sie ausgewählte Teile Ihrer Modellskizze in eine **maschinenlesbare formale Ontologiestruktur in OWL**.
>
> Die entstandene Ontologiestruktur dient als Ausgangspunkt für die Visualisierung und technische Implementierung in **Modul 3: Vom Diagramm zu Pfaden – erläutern und anwenden**.

---

## Warum Ontologien formal modellieren?

- Konzeptuelle Modellskizzen machen fachliche Konzepte, Ereignisse und Beziehungen sowie deren Bedeutungszusammenhänge sichtbar und verständlich.
- Damit diese Bedeutungszusammenhänge auch von Computersystemen verarbeitet und in unterschiedlichen Anwendungskontexten genutzt werden können, müssen sie formal und maschinenlesbar beschrieben werden.
- Die Wiederverwendung bestehender Ontologien wie CIDOC CRM unterstützt eine gemeinsame semantische Grundlage und damit die Interoperabilität von Forschungs- und Sammlungsdaten.
- Domänenspezifische Erweiterungen ermöglichen es, zusätzliche fachliche Anforderungen abzubilden, die durch das Referenzmodell allein nicht hinreichend beschrieben werden können.
- Die formale Beschreibung und Dokumentation von Modellierungsentscheidungen schafft eine Grundlage für die technische Implementierung und langfristige Nachnutzung eines Datenmodells.

> Eine konzeptuelle Modellskizze macht fachliche Bedeutungszusammenhänge verständlich.
>
> Eine formale Ontologie in OWL/RDF beschreibt diese Zusammenhänge in einer maschinenlesbaren Form.
>
> **Die formale Modellierung schafft eine Grundlage dafür, fachliches Wissen interoperabel zu repräsentieren und in technischen Systemen zu nutzen.**

---

## Leitfrage

Die Leitfrage, die uns durch dieses Modul begleitet, lautet:

> **Wie kann eine konzeptuelle Modellskizze in eine fachlich begründete und maschinenlesbare Ontologiestruktur auf Grundlage von CIDOC CRM überführt werden?**

---

## Zielsetzung des Moduls

In diesem Modul lernen Sie, wie Sie auf Grundlage der konzeptuellen Modellskizze zum Sammlungsobjekt „Zelda“ ausgewählte Teile eines semantischen Datenmodells mithilfe von CIDOC CRM und Protégé formal umsetzen.

Am Ende des Moduls sind Sie in der Lage,

- einen systematischen **Workflow für die semantische Modellierung** zu erläutern und unter Anleitung anzuwenden,
- ausgewählte **Klassen und Eigenschaften des CIDOC CRM** anhand ihrer Scope Notes zu untersuchen und für die Modellierung auszuwählen,
- zwischen der Wiederverwendung bestehender Ontologieelemente und der Einführung domänenspezifischer Erweiterungen zu unterscheiden,
- den Ontologie-Editor **Protégé** zur Erkundung und Bearbeitung einer OWL-Ontologie anzuwenden,
- ausgewählte **domänenspezifische Konzepte und Beziehungen** in eine bestehende Ontologiestruktur einzubinden,
- Modellierungsentscheidungen fachlich zu begründen, formal umzusetzen und zu dokumentieren,
- einen ausgewählten Modellausschnitt in einem maschinenlesbaren **OWL-Format** zu speichern und
- die entstandene Ontologiestruktur für die weitere Visualisierung und technische Implementierung in **Modul 3: Vom Diagramm zu Pfaden – erläutern und anwenden** vorzubereiten.

---

## Ablauf des Moduls

**Gesamtdauer Modul 2: ca. 90 Min.**

| Einheit | Inhalt | Dauer |
|---|---|---:|
| M2E00 | [Willkommen, Zielsetzung und Ablauf](#willkommen-zielsetzung-und-ablauf) | 10 Min. |
| M2E0A | [Aktivierung: Arbeitsumgebung mit Protégé vorbereiten](#arbeitsumgebung-mit-protege-vorbereiten) | 15 Min. |
| M2E1 | [Methoden und Workflows semantischer Modellierung](#methoden-und-workflows-semantischer-modellierung) | 5 Min. |
| M2E2 | [Einführung in Protégé](#einfuhrung-in-protege) | 10 Min. |
| M2EÜ | Übung: [Semantische Modellierung mit CIDOC CRM](#semantische-modellierung-mit-cidoc-crm) | 50 Min. |
| | **Gesamt** | **90 Min.** |
  
---

## Lernziele des Moduls

Nach Abschluss von Modul 2 können die Teilnehmenden…

### E0A. Arbeitsumgebung mit Protégé vorbereiten

- Software zur Erstellung von Ontologien benennen. (LZ-ID SODa\_03\_007\_0809)
- Software zur Erstellung von Ontologien anwenden. (LZ-ID SODa\_03\_007\_0840)
- die eigene Erfahrung mit Software zur Erstellung für Ontologien analysieren. (LZ-ID SODa\_03\_007\_0857)

### E1. Methoden und Workflows semantischer Modellierung

- Methoden zur Entwicklung von Ontologien benennen. (LZ-ID 03\_007\_0784)
- Methoden zur Entwicklung von Ontologien erläutern. (LZ-ID SODa\_03\_007\_0839)
- einen Workflow für die semantische Modellierung als Datendokumentation benennen. (LZ-ID SODa\_03\_001\_0626)
- einen Workflow für die semantische Modellierung als Datendokumentation erläutern. (LZ-ID SODa\_03\_001\_0853)
- Methoden zur Modellierung einer Domänenontologie mit dem Referenzmodell CIDOC CRM benennen. (LZ-ID SODa\_03\_007\_0784a)
- Methoden zur Modellierung einer Domänenontologie mit dem Referenzmodell CIDOC CRM erläutern. (LZ-ID SODa\_03\_007\_0785a)

### E2. Einführung in Protégé

- Software zur Erstellung von Ontologien benennen. (LZ-ID SODa\_03\_007\_0809)
- Software zur Erstellung von Ontologien erläutern. (LZ-ID SODa\_03\_007\_0810)
- Erlangen CRM / OWL als OWL-Implementierung des Referenzmodells CIDOC CRM benennen. (LZ-ID SODa\_03\_007\_0841)
- Software zur Erstellung von Ontologien anwenden. (LZ-ID SODa\_03\_007\_0840)
- Methoden zur Modellierung einer Domänenontologie mit dem Referenzmodell CIDOC CRM benennen. (LZ-ID SODa\_03\_007\_0784a)
- Methoden zur Modellierung einer Domänenontologie mit dem Referenzmodell CIDOC CRM erläutern. (LZ-ID SODa\_03\_007\_0785a)

### EÜ. Semantische Modellierung mit CIDOC CRM

- Ontologie zur Beschreibung von Ressourcen anwenden. (LZ-ID 03\_007\_0780)
- Methoden zur Entwicklung von Ontologien anwenden. (LZ-ID SODa\_03\_007\_0854)
- einen Workflow für die semantische Modellierung als Datendokumentation anwenden (LZ-ID SODa\_03\_001\_0627)
- unter Anleitung Methoden zur Modellierung einer Domänenontologie mit dem Referenzmodell CIDOC CRM anwenden. (LZ-ID SODa\_03\_007\_0786a) 
- Software zur Erstellung von Ontologien anwenden. (LZ-ID SODa_03_007_0840)
- Erlangen CRM / OWL als OWL-Implementierung des Referenzmodells CIDOC CRM anwenden. (LZ-ID SODa_03_007_0855)
- Scope Notes des Referenzmodells CIDOC CRM zur Beschreibung von Ressourcen anwenden. (LZ-ID SODa\_03\_007\_0780a)
  

---

## Lernweg im Modul

Ausgehend von der konzeptuellen Modellskizze aus Modul 1 durchlaufen die Teilnehmenden folgende Schritte:

**Arbeitsumgebung vorbereiten (M2E0A):** 
Protégé Desktop oder WebProtégé für die praktische Arbeit einrichten.

↓

**Modellierungsmethoden kennenlernen (M2E1):** 
Unterschiedliche Ansätze und einen iterativen Workflow zur Entwicklung von Ontologien kennenlernen.

↓

**Protégé erkunden (M2E2):** 
Eine OWL-Implementierung des CIDCOC CRM laden, ihre Struktur untersuchen und eine domänenspezifische Subklasse anlegen.

↓

**CIDOC CRM anwenden, formalisieren und Ontologie sichern (M2ÜE):** 
Ausgewählte Zuordnungen zu CIDOC CRM überprüfen, fachlich begründete Erweiterungen umsetzen und Modellierungsentscheidungen dokumentieren.

↓

**Ergebnis:** Ein ausgewählter Teil des Domänenmodells liegt als formale Ontologiestruktur in OWL vor. Die fachlichen Überlegungen und Modellierungsentscheidungen sind dokumentiert.

---

## Arbeitsweise und Beispiel

> **So arbeiten Sie**
>
> Wir beginnen mit der Vorbereitung der Arbeitsumgebung mit Protégé. Anschließend folgt eine kurze Einführung in Methoden und Workflows der Ontologieentwicklung.
>
> Nach der Einführung in Protégé greifen Sie die konzeptuelle Modellskizze aus Modul 1 **CIDOC CRM Formalisierung** erneut auf. Sie überprüfen ausgewählte Modellierungsentscheidungen anhand des CIDOC CRM und setzen diese formal um.
>
> Unser gemeinsames Beispiel ist weiterhin das Sammlungsobjekt **The Legend of Zelda: A Link to the Past**.
>
> Die Ergebnisse Ihrer Modellierungsarbeit dokumentieren und speichern Sie als Grundlage für die weitere Arbeit in Modul 3 **(M3): Vom Diagramm zu Pfaden – erläutern und anwenden**.

Das Modul verbindet kurze fachliche und methodische Inputs mit Demonstrationen, Analyse, Diskussion und praktischen Modellierungsaktivitäten:

- Methoden und Workflows der Ontologieentwicklung werden anhand typischer Modellierungsaufgaben eingeführt.
- Die Bedienoberfläche und die zentralen Bereiche von Protégé werden anhand einer Demonstration vorgestellt.
- - Die OWL-Implementierung **[Erlangen CRM](https://erlangen-crm.org/current-version)** (Schiemann, 2024) wird geladen und anhand ihrer Klassen, Objekteigenschaften und Datentyp-Eigenschaften erkundet.
- Das Beispielobjekt **The Legend of Zelda: A Link to the Past** und CIDOC CRM Formalisierung der konzeptuellen Modellskizze dient erneut als roter Faden.

In der Übung:

 überprüfen die Teilnehmenden ausgewählte Zuordnungen zu CIDOC CRM anhand der Scope Notes und begründen ihre Modellierungsentscheidungen.
- Domänenspezifische Konzepte wie Spielmerkmal, Plattformtyp, Genretyp oder Editionstyp werden hinsichtlich ihrer geeigneten ontologischen Repräsentation untersucht.
- Bestehende Klassen und Eigenschaften werden wiederverwendet und bei Bedarf durch geeignete domänenspezifische Subklassen in CIDOC CRM ergänzt.
- Die Ergebnisse werden dokumentiert, auf fachliche Schlüssigkeit und formale Konsistenz geprüft und in einem OWL-Format gespeichert.

Das Ziel ist keine vollständige Domänenontologie. Entscheidend ist ein **kleiner, konsistenter und begründbarer Modellausschnitt**, der formal beschrieben ist und später erweitert und technisch implementiert werden kann.

---

## Voraussetzungen

Vorausgesetzt werden die Inhalte aus **Modul 1: Von der Sammlung über Modellierentscheidungen zum Diagramm – verstehen und erklären** oder vergleichbare Grundkenntnisse der semantischen Modellierung.

Die Teilnehmenden sollten…

- die Begriffe Domäne, Konzept, Ereignis und Beziehung unterscheiden können,
- die Bausteine Klassen (Entities), Eigenschaften (Properties), Instanzen (Instances) und Modellannahmen (Assumptions) kennen,
- das Grundprinzip der ereigniszentrierten Modellierung mit CIDOC CRM verstanden haben,
- Scope Notes als Grundlage für Modellierungsentscheidungen kennen,
- sowie wenigstens eine erste konzeptuelle Modellskizze, idealerweise ein CIDOC-CRM-basiertes semantisches Domänenmodell, mitbringen.

Für die praktische Anwendung werden benötigt und im Laufe des Moduls bereitgestellt:

- Ihre **CIDOC CRM formalisierte konzeptuelle Modellskizze** aus Modul 1 oder aus einem eigenen Modellierungskontext,
- ein Computer mit installiertem **Protégé Desktop** oder Zugang zu **WebProtégé**,
- die im Tutorial verwendete **OWL-Implementierung des CIDOC CRM (Erlangen CRM)**, die lokal verfügbar oder über eine Webadresse erreichbar sein muss.

Informationen zu Protégé Desktop und WebProtégé finden sich auf der Webseite der [Stanford University](https://protege.stanford.edu/software) (Stanford, 2026a).

---
 
## Ergebnis des Moduls

Am Ende von Modul 2 liegt eine erste **formale Ontologiestruktur in OWL** ausgehend von der konzeptuellen Modellskizze aus Modul 1 vor.

> **Was nehmen Sie aus dem Modul mit?**
>
> Am Ende des Moduls liegt ein erster formal umgesetzter Ausschnitt des **semantischen Domänenmodells für Computerspiele** vor. Er umfasst:
>
> - ausgewählte Klassen und Eigenschaften des CIDOC CRM,
> - bei Bedarf ergänzte domänenspezifische Ontologieelemente,
> - die formal beschriebenen Beziehungen zwischen den ausgewählten Ontologieelementen,
> - fachlich begründete und dokumentierte Modellierungsentscheidungen,
> - sowie eine maschinenlesbare Repräsentation des Modellausschnitts in OWL.
>
> Diese Ontologiestruktur dient als Ausgangspunkt für die weitere Visualisierung und technische Implementierung in WissKI.

---

## Ausblick

Dieses Modul 2 führt von der Vorbereitung der Arbeitsumgebung über die Erkundung einer OWL-Implementierung des CIDOC CRM in Protégé bis zur formalen Umsetzung ausgewählter Teile des semantischen Domänenmodells.

Die Visualisierung der Ontologiestruktur, ihre Einbindung in WissKI und die Konfiguration semantischer Pfade im WissKI Pathbuilder werden in **Modul 3: Vom Diagramm zu Pfaden – erläutern und anwenden** behandelt.

> **Wie geht es weiter?**
>
> In der nächsten Einheit **M2E0A: Arbeitsumgebung mit Protégé vorbereiten** richten Sie Protégé Desktop oder WebProtégé für die praktischen Aufgaben ein.
>
> In der darauffolgenden Einheit **M2E1: Methoden und Workflows semantischer Modellierung** lernen Sie unterschiedliche Ansätze der Ontologieentwicklung kennen und erfahren, wie ein systematischer, iterativer Workflow die semantische Modellierung unterstützt.

---

## Bibliografie

(Schiemann, 2024) Schiemann, B., Oischinger, M., Görz, G., Hohmann, G., Merges, J., Fichtner, M., & Scholz, M. (n.d.). Erlangen CRM OWL. University of Erlangen-Nuremberg, Department of Computer Science, Chair of Artificial Intelligence. Retrieved 27 August 2026, from https://erlangen-crm.org/current-version

(Stanford, 2026a) Stanford Center for Biomedical Informatics Research. (2026a). Protégé. Retrieved 15 October 2026, from https://protege.stanford.edu/


## Redaktionelle Hinweise

- Die Zeitplanung ist auf insgesamt 90 Minuten abgestimmt und kann je nach Umfang der praktischen Übung angepasst werden.


  
  
 


---

## Arbeitsumgebung mit Protégé vorbereiten

**DATENMODELL ENTWICKELN UND IMPLEMENTIEREN AM BEISPIEL** 

Modul 2 (M2): **Modellieren mit CIDOC CRM – verstehen und anwenden**

Einheit E0A (E0A): **Arbeitsumgebung mit Protégé vorbereiten**

**Dauer:** ~  15 Min.

**Lernziele:**

Teilnehmende können...

- Software zur Erstellung von Ontologien benennen. (LZ-ID SODa\_03\_007\_0809)
- Software zur Erstellung von Ontologien anwenden. (LZ-ID SODa\_03\_007\_0840)
- die eigene Erfahrung mit Software zur Erstellung für Ontologien analysieren. (LZ-ID SODa\_03\_007\_0857)
  
---

### Zielsetzung

Bevor Sie mit Protégé arbeiten, betrachten wir zunächst Ihre Ausgangssituation.

Einige von Ihnen haben möglicherweise bereits Erfahrungen mit Ontologie-Editoren oder Protégé gesammelt, während andere diese Software zum ersten Mal verwenden.

Für die praktische Arbeit können Sie entweder **Protégé Desktop** oder **WebProtégé** nutzen.

> Diese kurze Aktivierung hilft Ihnen dabei,
>
> - Ihre bisherigen Erfahrungen mit Protégé zu reflektieren,
> - sich für **Protégé Desktop** oder **WebProtégé** zu entscheiden,
> - und **sicherzustellen, dass Ihre Arbeitsumgebung für die praktischen Aufgaben in diesem Modul vorbereitet ist**.

Vorkenntnisse im Umgang mit Protégé sind nicht erforderlich.

---

### Aktivierung – Protégé einrichten

**Format:** Individuelle Einrichtung

**Materialien:** Computer mit Internetzugang

**Zeit:** ca. 10 Min.

**Frage: Welche Aussage beschreibt Ihre bisherigen Erfahrungen mit Protégé oder anderen Ontologie-Editoren?**

- Sie haben Protégé bisher **noch nicht verwendet**.
- Sie haben Protégé bereits **erkundet**, aber noch keine Ontologie selbst erstellt oder bearbeitet.
- Sie haben Protégé bereits **aktiv genutzt**, um eine Ontologie zu erstellen oder zu bearbeiten.
- Sie verwenden Protégé oder einen anderen Ontologie-Editor **regelmäßig**.

**Reflexion**

- Wenn Ontologie-Editoren für Sie neu sind, überlegen Sie, bei welchen Aufgaben diese Sie unterstützen könnte.
- Wenn Sie bereits Erfahrungen gesammelt haben, überlegen Sie, welche Aufgaben Sie schon durchgeführt haben und welche Funktionen Sie noch näher kennenlernen möchten.

---

#### Schritt 1: Protégé-Arbeitsumgebung einrichten

> Für die praktischen Modellierungsaufgaben in diesem Modul benötigen Sie entweder:
>
> - [**Protégé Desktop**](https://protege.stanford.edu/software/#desktop-protege) oder
> - [**WebProtégé**](https://protege.stanford.edu/software/#web-protege).
>
> Beide Varianten sind über die [**offizielle Protégé-Webseite**](https://protege.stanford.edu/) zugänglich. (Stanford, 2026a)
>
> Wählen Sie die Arbeitsumgebung aus, mit der Sie arbeiten möchten und stellen Sie sicher, dass diese für die folgenden Aufgaben bereitsteht. 

Folgen Sie dazu den Installations- beziehungsweise Registrierungsanweisungen auf der [**offizielle Protégé-Webseite**](https://protege.stanford.edu/).

---

#### Schritt 2: Protégé-Arbeitsumgebung überprüfen

Stellen Sie sicher, dass der gewählte Ontologie-Editor einsatzbereit ist.

> Wenn Sie **Protégé Desktop** verwenden (Stanford, 2026b):
>
> - Überprüfen Sie, ob Sie Protégé Desktop heruntergeladen und installiert haben.
> - Starten Sie die Anwendung.
> - Prüfen Sie, ob Sie auf die Arbeitsoberfläche zur Bearbeitung von Ontologien zugreifen können.

> Wenn Sie **WebProtégé** verwenden (Stanford, 2026b):
>
> - Öffnen Sie WebProtégé in Ihrem Browser.
> - Überprüfen Sie, ob Sie ein Benutzerkonto besitzen und sich erfolgreich anmelden können.
> - Prüfen Sie, ob Sie auf die Arbeitsoberfläche zur Bearbeitung von Ontologien zugreifen können.


---

### Ergebnis

Am Ende dieser Einheit haben Sie die **Arbeitsumgebung für die praktische Modellierung mit Protégé** vorbereitet.

> **Was nehmen Sie aus der Einheit mit?**
>
> Sie haben:
>
> - **Protégé Desktop oder WebProtégé** als Arbeitsumgebung ausgewählt,
> - die erforderliche Anwendung installiert beziehungsweise ein Benutzerkonto eingerichtet,
> - sowie überprüft, ob Sie auf den Ontologie-Editor zugreifen können.
>
> Damit sind die technischen Voraussetzungen für die weitere praktische Arbeit mit Ontologien in Modul 2 geschaffen.

---

### Ausblick

Als nächstes lernen Sie die grundlegenden Funktionen des Ontologie-Editor Protégé kennen. Sie erkunden anhand einer OWL-Implementierung des CIDOC CRM die Struktur einer bestehenden Ontologie und lernen, wie ausgewählte Ontologieelemente ergänzt werden können.

Diese Kenntnisse bilden die Grundlage für die praktische Modellierungsübung im weiteren Verlauf von Modul 2 (**M2: Modellieren mit CIDOC CRM – verstehen und anwenden**).

> **Wie geht es weiter?**
>
> In der nächsten Einheit **M2E1: Methoden und Workflows semantischer Modellierung** lernen Sie unterschiedliche Ansätze der Ontologieentwicklung kennen und erfahren, wie ein systematischer, iterativer Workflow die semantische Modellierung unterstützt.
>
> In der darauffolgenden Einheit **M2E2: Einführung in Protégé** lernen Sie, eine bestehende OWL-Ontologie zu öffnen, ihre Klassen und Eigenschaften zu erkunden und eine domänenspezifische Subklasse anzulegen.

---

### Bibliografie

(Stanford, 2026a) Stanford Center for Biomedical Informatics Research. (2026a). Protégé. Abgerufen am 15. Oktober 2026 von https://protege.stanford.edu/

(Stanford, 2026b) Stanford Center for Biomedical Informatics Research. (2026b). Software Protégé. Abgerufen am 15. Oktober 2026 von https://protege.stanford.edu/software/


---

## Methoden und Workflows semantischer Modellierung

**DATENMODELL ENTWICKELN UND IMPLEMENTIEREN AM BEISPIEL** 

Modul 2 (M2): **Modellieren mit CIDOC CRM – verstehen und anwenden**

Einheit 1 (E1): **Methoden und Workflows semantischer Modellierung**  

**Dauer:** ~  5 Min.

**Lernziele:**

Teilnehmende können...

- Methoden zur Entwicklung von Ontologien benennen. (LZ-ID 03\_007\_0784)
- Methoden zur Entwicklung von Ontologien erläutern. (LZ-ID SODa\_03\_007\_0839)
- einen Workflow für die semantische Modellierung als Datendokumentation benennen. (LZ-ID SODa\_03\_001\_0626)
- einen Workflow für die semantische Modellierung als Datendokumentation erläutern. (LZ-ID SODa\_03\_001\_0853)
- Methoden zur Modellierung einer Domänenontologie mit dem Referenzmodell CIDOC CRM benennen. (LZ-ID SODa\_03\_007\_0784a)
- Methoden zur Modellierung einer Domänenontologie mit dem Referenzmodell CIDOC CRM erläutern. (LZ-ID SODa\_03\_007\_0785a)

---

### Methoden und Workflows semantischer Modellierung

Die Entwicklung einer Domänenontologie folgt typischerweise einem methodischen, mehrstufigen und iterativen Vorgehen. Sie umfasst mehr als die bloße Übertragung domänenspezifischer Begriffe in Ontologieklassen.

Dazu zählen unter anderem die **Erhebung zentraler Begriffe und Definitionen (sogenanntes „Ontology Capture“)** (Uschold & King, 1995, S. 3), die **Strukturierung von Konzepten in Klassen und Eigenschaften beziehungsweise Relationen** sowie die **kontinuierliche Prüfung und Überarbeitung des Domänenmodells im Hinblick auf Konsistenz und Nutzbarkeit** (Gruber, 1993).

In Modul 1 **(M1) Von der Sammlung über Modellierentscheidungen zum Diagramm – verstehen und erklären** haben Sie eine konzeptuelle Modellskizze entwickelt und mögliche Zuordnungen zu CIDOC CRM untersucht. Diese ersten Modellierungsentscheidungen werden nun überprüft, präzisiert und schrittweise formalisiert.

Die praktische Ontologieentwicklung integriert sowohl **Domänenwissen** als auch **Anwendungsanforderungen** und überführt diese schrittweise in eine formal nutzbare Wissensstruktur.

> **Semantische Modellierung ist ein iterativer Prozess**
>
> - Semantische Modellierung verbindet **Domänenwissen, Anwendungsanforderungen, Ontologiedefinitionen und explizite Modellierungsentscheidungen**.
> - Ein Modell entsteht nicht in einer streng linearen Abfolge, sondern wird durch wiederholte Schritte der Analyse, Umsetzung und Überprüfung entwickelt und verfeinert.
> - Ziel ist es nicht allein, Klassen und Eigenschaften anzulegen, sondern die beabsichtigte Bedeutung **konsistent und nachvollziehbar** abzubilden.

---

### Ansätze und Methoden der Ontologieentwicklung

Bei der Entwicklung von Ontologien werden häufig **verschiedene Modellierungsansätze miteinander kombiniert** (Noy & McGuinness, 2001, S. 4 ff.):

**Bottom-up-Modellierung:**

Ausgangspunkt sind vorhandene Daten, Beispiele und domänenspezifische Begriffe. Relevante Konzepte und Beziehungen werden identifiziert und schrittweise zu einem Modell strukturiert. Klassen (Entities) und Eigenschaften (Properties) werden dabei aus konkreten Daten oder Beispielobjekten abgeleitet.

**Top-down-Modellierung:**

Ausgangspunkt ist eine bestehende Ontologie oder ein konzeptuelles Referenzmodell. Es wird untersucht, wie dessen Klassen und Eigenschaften das gewünschte Domänenwissen abbilden können. Ein Referenzmodell wie **CIDOC CRM** bildet die Grundlage für domänenspezifische Spezialisierungen.

**Competency Questions:**

Typische Analyse- und Forschungsfragen verdeutlichen, welche Anforderungen die Ontologie erfüllen soll. Sie helfen, den Gegenstandsbereich und die beabsichtigte Nutzung einzugrenzen, beispielsweise: **„Welche Spiele weisen das Merkmal X auf?“**

**Iteratives Prototyping:**

Ein zunächst kleiner Teil des Modells wird entwickelt, überprüft und schrittweise im Hinblick auf Konsistenz, Erweiterbarkeit und Abfragbarkeit verfeinert.

Diese Ansätze verfolgen unterschiedliche Zwecke und schließen sich nicht gegenseitig aus.

**In diesem Tutorial kombinieren Sie die Bottom-up-Analyse des Computerspielbeispiels mit einer Top-down-Ausrichtung am CIDOC CRM. Ausgewählte Modellierungsentscheidungen werden bei der Umsetzung in Protégé iterativ überprüft und verfeinert.**

---

### Der praktische Modellierungsworkflow

Der folgende Workflow bildet die Grundlage für die praktische Übung (M2EÜ) in diesem Modul:

**1. Konzeptuelles Modell überprüfen:** Wählen Sie relevante Konzepte und Beziehungen aus Ihrer Modellskizze aus.

↓

**2. Bedeutung klären:** Definieren Sie, was die ausgewählten Elemente innerhalb der Domäne repräsentieren.

↓

**3. CIDOC CRM untersuchen:** Identifizieren Sie geeignete Klassen und Eigenschaften und lesen Sie die zugehörigen Scope Notes.

↓

**4. Modellierungsentscheidungen treffen:** Entscheiden Sie, welche bestehenden Ontologieelemente wiederverwendet werden können und ob domänenspezifische Erweiterungen erforderlich sind.

↓

**5. Modell implementieren:** Setzen Sie ausgewählte Modellierungsentscheidungen in Protégé um.

↓

**6. Überprüfen und dokumentieren:** Prüfen Sie die entstandene Struktur, dokumentieren Sie Ihre Entscheidungen und überarbeiten Sie das Modell bei Bedarf.

Der Workflow ist **iterativ**. Wenn eine ausgewählte Klasse oder Beziehung die beabsichtigte Bedeutung nicht angemessen wiedergibt, kehren Sie zu einem früheren Schritt zurück und überprüfen Ihre Modellierungsentscheidung.

---

### Modellierungsstrategie im Tutorial

Bei der Entwicklung einer Domänenontologie auf Grundlage einer bestehenden Referenzontologie muss entschieden werden, **welche Ontologieelemente wiederverwendet werden können und wo domänenspezifische Erweiterungen erforderlich sind**.

Mögliche Strategien sind:

- **Wiederverwendung** bestehender CIDOC-CRM-Klassen (Entities) und -Eigenschaften (Properties)
- Bildung domänenspezifischer **Unterklassen (Entities)**
- Definition neuer domänenspezifischer **Eigenschaften (Properties)**
- **Kombinationen** dieser Ansätze

> **Unsere Modellierungsstrategie im Tutorial**
>
> In diesem Tutorial verfolgen Sie eine **leichtgewichtige Erweiterungsstrategie** auf Grundlage des CIDOC CRM:
>
> - **Bestehende CIDOC-CRM-Klassen und -Eigenschaften wiederverwenden**, soweit sie die beabsichtigte Bedeutung angemessen abbilden.
> - **Domänenspezifische Unterklassen anlegen**, wenn Konzepte aus der Computerspieldomäne eine weitere Spezialisierung erfordern.
> - **Keine neuen Eigenschaften definieren.** Für die vorgesehenen Beziehungen werden bestehende CIDOC-CRM-Eigenschaften verwendet.
> - **Scope Notes prüfen**, um neue Unterklassen geeigneten CIDOC-CRM-Klassen zuzuordnen.
> - **Modellierungsentscheidungen dokumentieren**, damit die resultierende Ontologie verständlich und wiederverwendbar bleibt.

#### Beispiel: Leichtgewichtiges Modellieren

> - **Domänenkonzept:** *Spielgenre* → eine domänenspezifische Unterklasse einer geeigneten CIDOC-CRM-Klasse anlegen.
> - **Beziehung:** *hat Typ* → eine bestehende CIDOC-CRM-Eigenschaft wie **P2 has type** wiederverwenden, sofern sie die beabsichtigte Beziehung angemessen beschreibt, statt eine neue Eigenschaft einzuführen.

**Leitprinzip: CIDOC CRM durch domänenspezifische Unterklassen erweitern und die bestehende Eigenschaftsstruktur wiederverwenden.**

Dieser bewusst eingeschränkte Ansatz hält die praktische Übung (M2EÜ: Semantische Modellierung mit CIDOC CRM) überschaubar und ermöglicht es, sich auf Klassenhierarchien, semantische Bedeutungen und die Wiederverwendung einer etablierten Referenzontologie, z.B. CIDOC CRM zu konzentrieren.

Die Strategie **fördert Interoperabilität und Kompatibilität mit CIDOC CRM**, reduziert die Modellierungskomplexität und macht zugleich domänenspezifische Erweiterungen sichtbar.

**Hinweis zur Benennung domänenspezifischer Klassen:**

Bei der Erweiterung von CIDOC CRM ist es sinnvoll, die **CIDOC-CRM-Kennung im Namen einer domänenspezifischen Unterklasse beizubehalten**, beispielsweise `E73_Computer_Game` oder `E35_Game_Title`. Dadurch bleibt die Zuordnung zur jeweiligen CIDOC-CRM-Klasse erkennbar und die Modellierung nachvollziehbar.

Die Kennung im Klassennamen ersetzt jedoch nicht die **formale Unterklassenbeziehung** über `rdfs:subClassOf`.

Für die Veröffentlichung einer Domänenontologie werden die Klassen zudem über einen **eigenen Namespace** eindeutig identifiziert. 

Ein Beispiel hierfür bietet die [**MEGA Game Characteristics Domain Ontology**](https://games.m-e-g-a.org/ontology/game_characteristics/1.0/Game_characteristics_v1.0.3.rdf).

---

### Ausblick

Die hier vorgestellten **Methoden und Workflows der semantischen Modellierung** bilden zusammen mit der erläuterten **Modellierungsstrategie** die Grundlage für die praktische Umsetzung der bisher entwickelten Konzepte und Modelle.

Anhand des konkreten Beispiels "Zelda" entwickeln Sie auf Grundlage des **CIDOC CRM** eine **maschinenlesbare Domänenontologie**, beschreiben diese formal und bereiten sie für die maschinelle Verarbeitung vor.

> **Wie geht es weiter?**
>
> In der folgenden Einheit bekommen Sie eine **M2E2: Einführung in Protégé** und lernen **Protégé** als Editor zur Ontologiemodellierung kennen bevor Sie anschließend .

---

### Bibliografie

(Gruber, 1993) Gruber, T. R. (1993). A Translation Approach to Portable Ontology Specifications. Knowledge Acquisition, 5(2), 199–220.

(Noy & McGuinness, 2001) Noy, N. F., & McGuinness, D. L. (2001). Ontology Development 101: A Guide to Creating Your First Ontology. Stanford Knowledge Systems Laboratory.

(Uschold & King, 1995) Uschold, M., & King, M. (1995). Towards an Methodology for Building Ontologies. Presented at Workshop on Basic Ontological Issues in Knowledge Sharing held in conjunction with IJCAI. The University of Edinburgh.


---

## Einführung in Protégé

**DATENMODELL ENTWICKELN UND IMPLEMENTIEREN AM BEISPIEL** 

Modul 2 (M2): **Modllieren mit CIDOC CRM – verstehen und anwenden**

Einheit 2 (E2): **Einführung in Protégé**  

**Dauer:** ~ 10 Min.

**Lernziele:**

Teilnehmende können...

- Software zur Erstellung von Ontologien benennen. (LZ-ID SODa\_03\_007\_0809)
- Software zur Erstellung von Ontologien erläutern. (LZ-ID SODa\_03\_007\_0810)
- Erlangen CRM / OWL als OWL-Implementierung des Referenzmodells CIDOC CRM benennen. (LZ-ID SODa\_03\_007\_0841)
- Software zur Erstellung von Ontologien anwenden. (LZ-ID SODa\_03\_007\_0840)
- Methoden zur Modellierung einer Domänenontologie mit dem Referenzmodell CIDOC CRM benennen. (LZ-ID SODa\_03\_007\_0784a)
- Methoden zur Modellierung einer Domänenontologie mit dem Referenzmodell CIDOC CRM erläutern. (LZ-ID SODa\_03\_007\_0785a)

---

### Protégé – OWL-Ontologie-Editor

In Modul 1 haben Sie eine konzeptuelle Modellskizze entwickelt und mögliche Zuordnungen zu CIDOC CRM untersucht.

In Modul 2 überprüfen Sie diese Modellierungsentscheidungen und überführen ausgewählte Teile Ihres Modells in eine maschinenlesbare Form.

Dazu verwenden Sie **Protégé** (Stanford, 2026a), um eine bestehende OWL-Ontologie zu erkunden, ihre Klassen- und Eigenschaftenstruktur zu untersuchen und ausgewählte domänenspezifische Subklassen anzulegen.

Die praktische Demonstration erfolgt mit **Protégé Desktop**. Wenn Sie mit WebProtégé arbeiten, können einzelne Arbeitsschritte abweichen.

> **Was ist Protégé?**
>
> Protégé ist ein **kostenloser Open-Source-Ontologie-Editor** zur Erstellung, Bearbeitung und Verwaltung von Ontologien.
>
> Protégé unterstützt die **OWL 2 Web Ontology Language** (Sack, 2009) und bietet eine grafische Arbeitsumgebung zur Entwicklung formaler, maschinenlesbarer Ontologiestrukturen. (Stanford, 2026a)
>
> Protégé ist in zwei Varianten verfügbar: (Stanford, 2026c)
>
> - als Desktop-Anwendung ([**Protégé Desktop**](https://protege.stanford.edu/software/#desktop-protege))
> - als webbasierter Editor ([**WebProtégé**](https://protege.stanford.edu/software/#web-protege)).

---

### Protégé in diesem Tutorial

In diesem Tutorial dient **CIDOC CRM [Version 7.1.3, Februar 2024](https://cidoc-crm.org/get-last-official-release)** (CiDOC, 2024a) als **Referenzontologie** für die semantische Modellierung. Die Definitionen und Scope Notes helfen Ihnen dabei, die Bedeutung von Klassen und Eigenschaften zu untersuchen und Ihre Modellierungsentscheidungen fachlich zu begründen.

Für die praktische Arbeit in Protégé verwenden Sie **[Erlangen CRM / OWL](https://erlangen-crm.org/current-version)** (Schiemann, 2024), eine OWL-Implementierung von CIDOC CRM.

Entsprechend der in M2E1 vorgestellten Modellierungsstrategie werden Sie:

- **bestehende Klassen und Eigenschaften** in der Ontologie erkunden,
- **CIDOC-CRM-Eigenschaften wiederverwenden**, um Beziehungen abzubilden,
- **domänenspezifische Subklassen anlegen**, wenn eine weitere Spezialisierung erforderlich ist,
- und **die Modellierungsentscheidungen** hinter diesen Erweiterungen dokumentieren.

In diesem Tutorial werden keine neuen Eigenschaften eingeführt.

Das folgende Video zeigt die grundlegenden Arbeitsschritte, um eine bestehende Ontologie in Protégé zu erkunden und eine Subklasse anzulegen.

**Weiterführende Ressourcen**

Weitere Informationen und Anleitungen finden Sie auf der [**offiziellen Protégé-Webseite**](https://protege.stanford.edu/) (Stanford, 2026a):

- [**Protégé-Dokumentation**](https://protege.stanford.edu/support/#documentation) (Stanford, 2026c)
- [**Protégé-Wiki**](https://protegewiki.stanford.edu/wiki/Main_Page) (Stanford, 2022d)

---

## Videodemonstration

Das Video stellt drei grundlegende Arbeitsschritte in Protégé vor:

- **Starten:** Sie ihre Protégé Arbeitsumgebung.
- **Öffnen:** Sie eine bestehende OWL-Ontologie, z.B. Erlangen CRM 240920 basierend auf CIDOC-CRM 7.1.3 [https://erlangen-crm.org/current-version](https://erlangen-crm.org/current-version).
- **Erkunden:** Sie die Klassenhierarchie und Ontologieelemente.
- **Erweitern:** Sie die bestehende Ontologiestruktur durch domänenspezifische Sub-klassen.

Achten Sie beim Ansehen darauf, wie im Editor zwischen bestehenden Ontologieelementen und neu angelegten Klassen unterschieden wird.

**Sehen Sie sich den Arbeitsablauf an: Laden → Erkunden → Erweitern**

!?[Videodemonstration: Erste Schritte mit Protégé](../WissKIBits_Modul2/assets/Short_Protege_Intro.mp4)

---

### Ausblick

In dieser Einheit haben Sie den Ontologie-Editor Protégé kennengelernt und erfahren, wie Sie eine bestehende OWL-Ontologie öffnen, ihre Struktur erkunden und eine domänenspezifische Subklasse anlegen können.

Diese Kenntnisse wenden Sie nun auf die konzeptuelle Modellskizze aus Modul 1 an. Dabei überprüfen Sie ausgewählte Modellierungsentscheidungen anhand der Scope Notes des CIDOC CRM und setzen diese in Protégé formal um.

> **Wie geht es weiter?**
>
> In der nächsten Einheit **M2EÜ: Semantische Modellierung mit CIDOC CRM** arbeiten Sie mit Protégé und legen domänenspezifische Subklassen an.
>
> Sie wählen geeignete Klassen und Eigenschaften des CIDOC CRM aus, ergänzen bei Bedarf domänenspezifische Ontologieelemente und modellieren deren Beziehungen.
>
> Dabei begründen und dokumentieren Sie Ihre Modellierungsentscheidungen und überführen ausgewählte Teile Ihrer konzeptuellen Modellskizze in eine **maschinenlesbare Ontologiestruktur in OWL**.

---


### Bibliografie

(CIDOC, 2024a) CIDOC CRM Special Interest Group. (2024a). Definition of the CIDOC Conceptual Reference Model: Version 7.1.3. Retrieved 15 October 2026, from https://cidoc-crm.org/Version/version-7.1.3

(Sack, 2009) Sack, H. (2009). OWL 2 [Video recording]. Hasso Plattner Institut (HPI). Retrieved 15 October 2026, from  https://av.tib.eu/media/11276

(Schiemann, 2024) Schiemann, B., Oischinger, M., Götz, G., Merges, J., Fichtner, M., & Scholz, M. (o. D.). Erlangen CRM / OWL. Retrieved 15 October 2026, from https://erlangen-crm.org/

(Stanford, 2026a) Stanford Center for Biomedical Informatics Research. (2026a). Protégé. Retrieved 15 October 2026, from https://protege.stanford.edu/

(Stanford, 2026b) Stanford Center for Biomedical Informatics Research. (2026c). Software Protégé. Retrieved 15 October 2026, from https://protege.stanford.edu/software/

(Stanford, 2026c) Stanford Center for Biomedical Informatics Research. (2026b). Protégé Documentation. Retrieved 15 October 2026, from https://protege.stanford.edu/support/#documentation

(Stanford, 2022) Stanford Center for Biomedical Informatics Research. (2022). Protégé Wiki. Retrieved 15 October 2026, from https://protegewiki.stanford.edu/wiki/Main_Page

























---

## Semantische Modellierung mit CIDOC CRM

**DATENMODELL ENTWICKELN UND IMPLEMENTIEREN AM BEISPIEL** 

Modul 2: **Modellieren mit CIDCO CRM – verstehen und anwenden**

Übungseinheit (EÜ): **Semantische Modellierung mit CIDOC CRM**  

**Dauer:** ~ 50 Min.

**Lernziele:**

Teilnehmende können...

- Ontologie zur Beschreibung von Ressourcen anwenden. (LZ-ID 03\_007\_0780)
- Methoden zur Entwicklung von Ontologien anwenden. (LZ-ID SODa\_03\_007\_0854)
- einen Workflow für die semantische Modellierung als Datendokumentation anwenden (LZ-ID SODa\_03\_001\_0627)
- unter Anleitung Methoden zur Modellierung einer Domänenontologie mit dem Referenzmodell CIDOC CRM anwenden. (LZ-ID SODa\_03\_007\_0786a) 
- Software zur Erstellung von Ontologien anwenden. (LZ-ID SODa_03_007_0840)
- Erlangen CRM / OWL als OWL-Implementierung des Referenzmodells CIDOC CRM anwenden. (LZ-ID SODa_03_007_0855)
- Scope Notes des Referenzmodells CIDOC CRM zur Beschreibung von Ressourcen anwenden. (LZ-ID SODa\_03\_007\_0780a)
  
---


### Zielsetzung und Szenario

In dieser Übung arbeiten Sie mit der **konzeptuellen Modellskizze** weiter, die Sie in Modul 1 entwickelt haben. Sie gehen schrittweise von dieser Skizze aus und überführen ausgewählte Elemente in eine **formale Ontologiestruktur**.

Am Beispiel von **„The Legend of Zelda: A Link to the Past“** überprüfen Sie ausgewählte Zuordnungen zu CIDOC CRM und setzen einen kleinen Ausschnitt des Domänenmodells in Protégé um.

Dazu untersuchen Sie relevante Klassen und Eigenschaften, ziehen deren Scope Notes heran und entscheiden, ob die bestehenden Ontologieelemente ausreichen oder domänenspezifische Erweiterungen erforderlich sind.

Ihr Ziel ist es, einen **kleinen Modellausschnitt in OWL formal abzubilden** und zu dokumentieren – nicht, eine vollständige Ontologie für die Domäne der Computerspiele zu entwickeln.

---

### Ausgangspunkt

Greifen Sie auf die konzeptuelle Modellskizze und die ersten Zuordnungen zu CIDOC CRM zurück, die Sie in Modul 1 erarbeitet haben.

![Formalisierung in CIDOC CRM](../WissKIBits_Modul2/assets/Mindmap.png)

> **Abbildung:** Die Grafik zeigt die konzeptuelle Modellskizze eines Ausschnitts der Beispieldomäne.

In dieser Übung untersuchen Sie, wie sich ausgewählte Elemente der Skizze in einer OWL-Ontologie abbilden lassen.

Halten Sie Ihre bisherigen Modellierungsentscheidungen bereit, damit Sie diese mit der formalen Struktur vergleichen können, die Sie in Protégé entwickeln.

---

### Lösungsvorschlag

Das folgende Beispiel veranschaulicht **eine mögliche Zuordnung** ausgewählter Konzepte und Beziehungen aus der Domäne der Computerspiele zu CIDOC CRM.

Vergleichen Sie diesen Vorschlag mit Ihren eigenen Modellierungsentscheidungen. Achten Sie dabei insbesondere auf die ausgewählten Klassen, die Beziehungen zwischen ihnen und mögliche Unterschiede bei der Interpretation der Domänenkonzepte.

![Formalisierung in CIDOC CRM](../WissKIBits_Modul2/assets/Mindmap.png)

> **Abbildung:** Die Grafik zeigt die Zuordnung zu den übergeordneten Klassen von CIDOC CRM sowie die Aussagen zur Beschreibung der Domäne.

Das Beispiel dient als Grundlage für den Vergleich und die Diskussion und stellt nicht die einzig gültige Modellierungslösung dar.

---

### Vom konzeptuellen Modell zur formalen Ontologie

Betrachten Sie die folgenden Aussagen aus dem konzeptuellen Modell:

> Computerspiel → **hat Titel** → Spieletitel
>
> Computerspiel → **hat Typ** → Genre
>
> Computerspiel → **hat Typ** → Plattformtyp

Um diese Aussagen formal abzubilden, müssen Sie zwischen drei Ebenen unterscheiden:

| Ebene | Beispiel |
|---|---|
| Domänenaussage | Computerspiel hat Titel |
| CIDOC-CRM-Zuordnung / Semantisches Modell | E73 Information Object – P102 has title – E35 Title |
| Formale OWL-Ontologiestruktur | Domänenspezifische Erweiterungen, die in OWL abgebildet werden |

Entscheidend ist, dass diese Ebenen unterschiedliche Zwecke erfüllen.

Die **Domänenaussage** beschreibt, was Sie über den Forschungsgegenstand aussagen möchten.

Die **CIDOC-CRM-Zuordnung** identifiziert bestehende Ontologieelemente, mit denen sich die beabsichtigte Bedeutung möglicherweise abbilden lässt.

Die **formale OWL-Ontologiestruktur** stellt die ausgewählte Modellierungsentscheidung in maschinenlesbarer Form dar.

Diese Ebenen hängen zusammen, sind aber nicht miteinander gleichzusetzen.

---

### Übung – Das Modell in Protégé umsetzen

**Format:** Einzelarbeit

**Materialien:** Computer mit Protégé Desktop oder WebProtégé, bereitgestellte Erlangen-CRM-OWL-Datei, Modellskizze aus Modul 1

**Zeit:** ca. 45 Min.

**Aufgabe: Einen Ausschnitt des Domänenmodells in Protégé formalisieren**

**Voraussetzung:**

Für die Arbeit mit Protégé (Stanford, 2026b) muss entweder

- die Desktop-Anwendung ([**Protégé Desktop**](https://protege.stanford.edu/software/#desktop-protege)) installiert oder
- ein Benutzerkonto für den webbasierten Editor ([**WebProtégé**](https://protege.stanford.edu/software/#web-protege)) eingerichtet sein.

Beide Varianten sind über die [**offizielle Protégé-Webseite**](https://protege.stanford.edu/) zugänglich. (Stanford, 2026a)

---

**Schritt 1: Erlangen CRM laden**

Öffnen Sie Ihre Protégé-Arbeitsumgebung und laden Sie die bereitgestellte OWL-Implementierung von CIDOC CRM:

[**Erlangen CRM / OWL**](https://erlangen-crm.org/ontology/ecrm/ecrm_240307.owl): https://erlangen-crm.org/ontology/ecrm/ecrm_240307.owl (Schiemann, 2024)

> **Hinweis:** Orientieren Sie sich an den in M2E2 gezeigten Arbeitsschritten und dem zugehörigen Video:

!?[Videodemonstration: Erste Schritte mit Protégé](../WissKIBits_Modul2/assets/Short_Protege_Intro.mp4)

> **Video:** Das Video demonstriert die ersten Schritte in Protégé und zeigt, wie Erlangen CRM / OWL geladen wird.

---

**Schritt 2: Relevante CIDOC-CRM-Klassen erkunden**

Suchen Sie die folgenden Klassen in der Klassenhierarchie:

- **E41 Appellation**
- **E35 Title**
- **E55 Type**
- **E73 Information Object**

Untersuchen Sie für jede Klasse:

- ihre Position in der Klassenhierarchie,
- ihre Ober- und Unterklassen,
- ihre Beschreibung und Annotationen,
- sowie die Informationen in ihrer Scope Note.

> **Hinweis:**
>
> Achten Sie insbesondere auf **E41 Appellation** und **E35 Title**.
>
> **E35 Title** ist eine Unterklasse von **E41 Appellation**.
>
> Die Klassenhierarchie zeigt damit, wie ein spezifischeres Konzept innerhalb einer allgemeineren Begriffsstruktur eingeordnet werden kann.

---

**Schritt 3: Konzepte vergleichen und dokumentieren**

Kehren Sie nun zu Ihrem konzeptuellen Modell und den ersten semantischen Zuordnungen zurück.

Betrachten Sie die folgenden möglichen Zuordnungen:

| Domänenkonzept | Mögliche CIDOC-CRM-Klasse | Begründung anhand der Scope Note | Offene Frage |
|---|---|---|---|
| Spieletitel | E35 Title | Der Begriff bezeichnet einen Titel, der zur Identifizierung des Spiels verwendet wird. | Welcher Entität wird der Titel zugeordnet? |
| Ihr eigenes Konzept | Ihre vorgeschlagene Klasse | Ihre Begründung | Verbleibende Unsicherheiten |
| Plattformtyp des Spiels | E55 Type | Eine Klassifikation, die den Plattformtyp angibt. | Was genau wird klassifiziert? |
| Spielgenre | E55 Type | Eine Klassifikation des Spiels, beispielsweise als Action-Adventure. | Welche Entität wird klassifiziert? |

Überprüfen Sie Ihre vorgeschlagenen Zuordnungen anhand der relevanten CIDOC-CRM-Scope-Notes.

Fragen Sie sich:

- Stimmt die Klassendefinition mit der beabsichtigten Bedeutung Ihres Domänenkonzepts überein?
- Was spricht für Ihre Zuordnung, und sind alternative Zuordnungen möglich?

> **Merken Sie sich:** Ob eine Klasse geeignet ist, hängt von ihrer **Bedeutung innerhalb des Referenzmodells** ab und nicht allein von der Ähnlichkeit der Bezeichnungen.

---

**Schritt 4: Domänenspezifische Subklassen anlegen**

Entsprechend der in M2E1 vorgestellten Strategie zur schlanken Erweiterung legen Sie nun domänenspezifische Subklassen in Protégé an.

**Beispiel:** Domänenspezifische Subklassen

E73 Information Object

└── Computer_Game

E35 Title

└── Game_Title

E55 Type

├── Game_Genre_Type

└── Game_Platform_Type

**Beispiel:** CIDOC-CRM-Eigenschaften wiederverwenden

Um Beziehungen zwischen diesen Konzepten auszudrücken, verwenden Sie bestehende CIDOC-CRM-Eigenschaften:

- **P102 has title** – verbindet ein Computerspiel mit seinem Titel.
- **P2 has type** – verbindet ein Computerspiel mit einer Genre- oder Plattformklassifikation.

Dokumentieren Sie Ihre Begründung für die Zuordnungen kurz, wie in der folgenden Tabelle dargestellt.

| Ausgangsklasse | Eigenschaft | Zielklasse | Beabsichtigte Aussage |
|---|---|---|---|
| Computer_Game | P102 has title | Game_Title | Ein Computerspiel hat einen Titel. |
| Computer_Game | P2 has type | Game_Genre_Type | Ein Computerspiel wird einem Genretyp zugeordnet. |
| Computer_Game | P2 has type | Game_Platform_Type | Ein Computerspiel wird einem Plattformtyp zugeordnet. |

> **Merken Sie sich:** In diesem Tutorial **erweitern Sie CIDOC CRM ausschließlich durch das Anlegen von Subklassen**. Sie verwenden bestehende CIDOC-CRM-Eigenschaften wieder und führen keine neuen Eigenschaften ein.

---

**Schritt 5: Das Modell überprüfen**

Untersuchen Sie die Ontologiestruktur, die Sie in Protégé erstellt haben.

**Überprüfen Sie, ob**

- die ausgewählten Klassen die beabsichtigten Domänenkonzepte ausdrücken,
- die domänenspezifischen Subklassen geeigneten Oberklassen zugeordnet sind,
- die wiederverwendeten Eigenschaften den beabsichtigten Beziehungen entsprechen,
- unnötige Erweiterungen vermieden wurden,
- und offene Modellierungsfragen dokumentiert sind.

Vergleichen Sie den formalisierten Modellausschnitt mit Ihrer ursprünglichen konzeptuellen Modellskizze.

Überarbeiten Sie die Ontologie bei Bedarf.

---

**Schritt 6: Das Modell dokumentieren und speichern**

Dokumentieren Sie die Modellierungsentscheidungen, die Sie während der Übung getroffen haben.

| Frage | Antwort |
|---|---|
| Welchen Domänenbegriff modellieren Sie? | |
| Welche CIDOC-CRM-Klasse oder -Eigenschaft verwenden Sie? | |
| Welche Bedeutung möchten Sie ausdrücken? | |
| Was sagt die Scope Note darüber aus? | |
| Warum halten Sie die Zuordnung für geeignet? | |

Halten Sie für jede domänenspezifische Erweiterung ihre beabsichtigte Bedeutung, ihre Beziehung zu CIDOC CRM und den Grund für ihre Einführung fest.

> **Das Ziel besteht nicht darin, eine einzige „richtige“ Lösung zu finden.** Entscheidend ist, dass die Modellierungsentscheidung aus fachlicher Sicht nachvollziehbar und mit dem verwendeten Referenzmodell vereinbar ist.
>
> Speichern Sie Ihre Ontologie im OWL-Format und stellen Sie sicher, dass Sie die Datei erneut öffnen können.
>
> **Erwartetes Ergebnis:** Ein kleiner, dokumentierter OWL-Modellausschnitt auf Basis von CIDOC CRM, der für die weitere Verwendung in Modul 3 vorbereitet ist.

---

### Beispiellösung

Das folgende Beispiel veranschaulicht **eine mögliche Umsetzung** ausgewählter Konzepte und Beziehungen aus der **Domäne der Computerspiele auf Basis von CIDOC CRM**.

[**Game Characteristics Domain Ontology – RDF**](https://games.m-e-g-a.org/ontology/game_characteristics/1.0/Game_characteristics_v1.0.3.rdf)

Vergleichen Sie Ihr eigenes Modell **erst nach Abschluss der Aufgabe** mit der Beispiellösung.

Achten Sie dabei insbesondere auf:

- die Einordnung domänenspezifischer Klassen,
- die Wiederverwendung von CIDOC-CRM-Eigenschaften,
- mögliche Unterschiede zu Ihren eigenen Modellierungsentscheidungen.

Das Beispiel soll die Reflexion unterstützen. Es stellt nicht notwendigerweise die einzig gültige Modellierungslösung dar.

---

### Ergebnis

Am Ende dieser Übung haben Sie einen kleinen, formal umgesetzten Ausschnitt des **Domänenmodells für Computerspiele** erstellt.

Sie haben:

- **domänenspezifische Subklassen** von CIDOC CRM angelegt,
- **CIDOC-CRM-Eigenschaften** zur Beschreibung von Beziehungen wiederverwendet,
- Ihre Modellierungsentscheidungen anhand der **CIDOC-CRM-Scope-Notes** begründet,
- und Ihre erweiterte Ontologie als **OWL-Datei** gespeichert.

Das Ergebnis ist ein **partielles Modell** und keine vollständige Ontologie der Computerspieldomäne. Es zeigt, wie eine konzeptuelle Modellskizze zu einer maschinenlesbaren Ontologiestruktur weiterentwickelt werden kann.

---

### Ausblick

> **Wie geht es weiter?**
>
> In Modul 3 visualisieren Sie ausgewählte Teile Ihrer Ontologie, bereiten diese für die Transformation vor und verwenden die daraus entstehenden Strukturen, um **semantische Pfade und Pfadgruppen im WissKI Pathbuilder** zu konfigurieren.

---


### Bibliografie

(Schiemann, 2024) Schiemann, B., Oischinger, M., Götz, G., Merges, J., Fichtner, M., & Scholz, M. (o. D.). Erlangen CRM / OWL. Retrieved 15 October 2026, from https://erlangen-crm.org/

(Stanford, 2026a) Stanford Center for Biomedical Informatics Research. (2026a). Protégé. Retrieved 15 October 2026, from https://protege.stanford.edu/

(Stanford, 2026b) Stanford Center for Biomedical Informatics Research. (2026c). Software Protégé. Retrieved 15 October 2026, from https://protege.stanford.edu/software/

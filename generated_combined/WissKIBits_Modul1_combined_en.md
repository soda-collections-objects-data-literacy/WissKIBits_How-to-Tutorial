<!--

author: Canan Hastik (0000-0003-1729-4642)

author: Gudrun Schwenk (0009-0002-3156-8339)

email: info@igsd-ev.de

version: v1.0.0

language: en

icon: https://raw.githubusercontent.com/soda-collections-objects-data-literacy/WissKIBits_How-to-Tutorial/refs/heads/main/assets/SODa-Logo_Wort-Bild_RGB.png

link: https://raw.githubusercontent.com/soda-collections-objects-data-literacy/WissKIBits_How-to-Tutorial/refs/heads/main/soda.css

license: CC BY 4.0 <https://creativecommons.org/licenses/by/4.0/>

comment: This module is part of the how-to tutorial “Ontology-Based Modelling of Research Data”. Using a computer game collection as an example, the tutorial teaches the step-by-step development of a semantic data model based on CIDOC CRM and its implementation with WissKI.



title: WissKI Bits Ontology-Based Modelling of Research Data

module: From Collection to Modelling Decisions to Diagram – Understand and Explain

unit: Combined Module 1

description: The SODa how-to tutorial uses a computer game collection as an example to teach the fundamentals and practical steps of ontology-based modelling of research data. Learners develop a semantic data model based on CIDOC CRM and implement it step by step using Protégé, Draw.io, and WissKI.



keywords: WissKI, CIDOC CRM, ontology, domain ontology, semantic modelling, research data, research data management, OER

community: Scientific Communication Infrastructure (WissKI) and Collections, Objects, Data Literacy (SODa)

PublicationDate: 2026-11-05

LearningResourceType: How-to-Tutorial

--->

# WissKI Bits: Ontology-Based Modelling of Research Data

**DEVELOPING AND IMPLEMENTING A DATA MODEL USING AN EXAMPLE** 

Module 1 (M1): **From Collection to Modelling Decisions to Diagram – Understand and Explain**

Unit 0 (U00): **Welcome, Structure and Objectives**  

**Duration:** ~ 5 min.


---

## Welcome to WissKI Bits: Ontology-Based Modelling of Research Data

In **module 1: From Collection to Modelling Decisions to Diagram – Understand and Explain**, you explore how  information about a collection object can be tranformed into a **conceptual model**. 

Using an example from a **computer games collection**, you move from the collection perspective to the modelling perspective. 

You then relate selected elements of your conceptual model to **CIDOC CRM**.

The resulting conceptual model provides the basis for further **formalisation** in **module 2: Modelling with CIDOC CRM – Understand and Apply** and later **technical implementation in WissKI** in **module 3: From Diagram to Paths – Explain and Apply**.


> **What is the module about?**
>
> Starting from **information about a collection object**, you identify relevant **concepts, events, and relationships** and organise them into a **conceptual model sketch of the domain**.
>
> You then explore how selected elements can be represented using **CIDOC CRM** and make initial modelling decisions.
>
> The resulting model sketch serves as the starting point for further formalisation in **module 2: Modelling with CIDOC CRM – Understand and Apply**.

---

## Why Do We Model Semantically?

- Research and collection data are complex object and contextual data. They describe not only objects and their properties. They arise in the context of scholarly research and are connected with historical, cultural, and social meanings and relationships.
- Tables represent individual properties and pieces of information, while the meaning and relationships of the data often remain **implicit**.
- To ensure that data remain interpretable and reusable in the long term, their meaning must be made **explicit** and formally described.

> Collection and research data consist of more than individual facts.
>
> Their meaning and relationships are equally important.
>
> **Semantic modelling makes these connections explicit, understandable, and reusable.**

---

## Guiding Question

Our guiding question through this module is:

> **How can information about an object be transformed into a transparent, interoperable semantic data model that can be implemented in WissKI?**

---

## Module Objectives

In this module, you learn how to move from information about a collection object "Zelda" towards a conceptual model of its domain.

By the end of the module, you will be able to:

- identify relevant **concepts, events, and relationships** in an game collection example,
- distinguish between domain-specific terms and the meanings they are intended to express, to develop and justify a coherent domain logic,
- explore how selected concepts can be represented using **CIDOC CRM classes and properties**,
- explain initial modelling decisions, and
- develop a **conceptual model sketch** that can be refined and formalised in module 2 **(M2) Modelling with CIDOC CRM – Understand and Apply**.

---

## Module Structure

**Total duration of module 1: Approx. 90 min.**

| Unit | Content | Duration |
|---|---|---:|
| M1U00 | [Welcome, objectives and structure](#welcome-structure-and-objectives) | 5 min. |
| M1U0A | [Activation: Collection object "Zelda"](#collection-object-zelda) | 15 min. |
| M1U1 | [Basic concepts of conceptual knowledge modelling](#basic-concepts-of-conceptual-knowledge-modelling) | 10 min. |
| M1U2 | [Fundamentals of ontologies](#fundamentals-of-ontologies) | 10 min. |
| M1U3 | [Introduction to CIDOC CRM](#introduction-to-cidoc-crm) | 15 min. |
| M1U4 | [FAIR compliance with WissKI](#fair-compliance-with-wisski) | 15 min. |
| M1UE | [Exercise: CIDOC CRM Formalisation](#cidoc-crm-formalisation) | 20 min. |
|  | **Total** | **90 min.** |

---

## Learning Objectives of the Module

After completing module 1, participants will be able to...

### U0A. Application Example from Object Collections

- apply the core entities (object/person/place/time/event) of an object collection. (LO-ID SODa\_03\_007\_0811)
- apply the method of conceptual knowledge modelling to describe a research object. (LO-ID SODa\_03\_007\_0856)
  
### U1. Basic Concepts of Conceptual Knowledge Modelling
   
- name the term conceptual knowledge modelling. (LO-ID SODa\_03\_007\_0847)
- explain the term conceptual knowledge modelling. (LO-ID SODa\_03\_007\_0848)
- name the term domain. (LO-ID SODa\_03\_007\_0824)
- name the term concept. (LO-ID SODa\_03\_007\_0821)
- name the term event. (LO-ID SODa\_03\_007\_0822)
- name the term relationship. (LO-ID SODa\_03\_007\_0823)
- name the term semantic modelling. (LO-ID SODa\_03\_007\_0825)
- explain the term semantic modelling. (LO-ID SODa\_03\_007\_0844)
- name the term semantic data model. (LO-ID SODa\_03\_007\_0845)
- explain the term semantic data model. (LO-ID SODa\_03\_007\_0846)

### U2. Fundamentals of Ontologies
   
- name the term ontology. (LO-ID SODa\_03\_007\_0826)
- explain the term ontology. (LO-ID 03\_007\_0775)
- name aspects of ontology. (LO-ID 03\_007\_0776)
- name the term classes (classes/concepts). (LO-ID SODa\_03\_007\_0829)
- explain the term classes (classes/concepts). (LO-ID SODa\_03\_007\_0830)
- name the term instances (instances). (LO-ID SODa\_03\_007\_0833)
- explain the term instances (instances). (LO-ID SODa\_03\_007\_0834)
- name the term properties (properties). (LO-ID SODa\_03\_007\_0831)
- explain the term properties (properties). (LO-ID SODa\_03\_007\_0832)
- name the term modelling assumptions (constraints). (LO-ID SODa\_03\_007\_0835)
- explain the term modelling assumptions (constraints). (LO-ID SODa\_03\_007\_0836)

### U3. Introduction to CIDOC CRM

- name ontologies to describe resources. (LO-ID 03\_007\_0778)
- explain ontologies to describe resources. (LO-ID 03\_007\_0779)
- name the core entities (object/person/place/time/event) of an object collection. (LO-ID SODa\_03\_007\_0806)
- explain the core entities (object/person/place/time/event) of an object collection. (LO-ID SODa\_03\_007\_0807)
- name the term Scope Notes. (LO-ID SODa\_03\_007\_0837)
- explain the term Scope Notes. (LO-ID SODa\_03\_007\_0838)
- name the Resource Description Framework (RDF) as a standard for describing resources. (LO-ID SODa\_03\_007\_0843)
- name the term domain ontology. (LO-ID SODa\_03\_007\_0827)
- explain the term domain ontology. (LO-ID SODa\_03\_007\_0828)
- name the benefits of the CIDOC CRM reference model. (LO-ID SODa\_03\_007\_0805)
 
### U4. FAIR Compliance with WissKI

- explain (inter)national IT infrastructures relevant to collection-related research data management (RDM). (LO-ID SODa\_01\_010\_0203)
- name appropriate technologies to support the application of the FAIR principles. (LO-ID 01\_007\_0121)
- name the FAIR principles. (LO-ID 01\_007\_0117)
- name the 5-star model for open data. (LO-ID SODa\_01\_008\_0158a)
- name the W3C Web Ontology Language (OWL) as a formal description language. (LO-ID SODa\_03\_007\_0842)
- name Erlangen CRM / OWL as an OWL implementation of the CIDOC CRM reference model. (LO-ID SODa\_03\_007\_0841)
- name the specific functions and application areas of the Scientific Communication Infrastructure WissKI. (LO-ID SODa\_01\_010\_0191a)
- explain the specific functions and application areas of the Scientific Communication Infrastructure WissKI. (LO-ID SODa\_01\_010\_0192a)
- name the capabilities and efficiency of IT infrastructures for collection-related research data management (RDM) using the Scientific Communication Infrastructure WissKI. (LO-ID SODa\_01\_010\_0202)
- name the WissKI Pathbuilder as a tool for defining an ontology structure. (LO-ID SODa\_03\_007\_0803)
- explain the WissKI Pathbuilder as a tool for defining an ontology structure. (LO-ID SODa\_03\_007\_0804)
- explain the event-centred modelling principle using CIDOC CRM with an example. (LO-ID SODa\_03\_007\_0850)
- name the Resource Description Framework (RDF) as a standard for describing resources. (LO-ID SODa\_03\_007\_0843)
- name the benefits of the Scientific Communication Infrastructure WissKI. (LO-ID SODa\_01\_010\_0204)

### UE. CIDOC CRM Formalisation

- apply the core entities (object/person/place/time/event) of an object collection. (LO-ID SODa\_03\_007\_0811)
- name datatype properties of the CIDOC CRM reference model. (LO-ID SODa\_03\_007\_0808)
  
---

## Learning Path Through the Module

The module follows a step-by-step approach, starting with a concrete collection object and gradually introducing semantic modelling concepts.

**Explore the collection object (M1U0A and M1U1):** 
Identify relevant information and create an initial model sketch.

↓  

**Explore ontologies (M1U2):** 
Become familiar with the basic elements of ontologies and their role in semantic modelling.

↓  

**Discover CIDOC CRM (M1U3):** 
Learn how a reference ontology can support the description of cultural heritage information.

↓  

**Explore FAIR compliance with WissKI (M1U4):**
Understand how semantic modelling and WissKI can support the FAIR principles and the reuse of research data.

↓  

**Apply CIDOC CRM (M1UE):** 
Revisit your model sketch, examine possible CIDOC CRM mappings, and justify selected modelling decisions. 

---

## Working Method and Example

The module combines short inputs with analysis, discussion, and modelling activities:

- Terms are introduced using typical information from collections.
- Modelling decisions are discussed and justified collaboratively.
- The example object **The Legend of Zelda: A Link to the Past** serves as a common thread.
- In the exercise, participants develop a small model sketch and align selected concepts with CIDOC CRM.
- The results are consolidated through individual reflection or plenary discussion and can be transferred to participants’ own collection practices.

The goal is not a complete data model. What matters is a **small, consistent, and justifiable model draft** that can later be expanded and technically implemented.

> **How you work**
>
> We begin with a short activation exercise using a concrete collection object.
>
> After the conceptual inputs, you return to the same example and develop a small, consistent, and justified model sketch.
> 
> Our shared example is **The Legend of Zelda: A Link to the Past.**

---

## Prerequisites

**No prior knowledge of ontologies, RDF, OWL, CIDOC CRM, or WissKI** is required.

Experience with collection, object, or research data is helpful. 

---

## Result and Outcome of the Module

At the end of module 1, you will have developed a first **conceptual model sketch** showing relevant **concepts and events, their relationships**, and **initial mappings to CIDOC CRM**.

> **What will you take away**
>
> By the end of the module you will have an **initial CIDOC CRM formalised domain model** (Computer Games) that includes:
>
> - the concepts and events relevant to the example,
> - their semantic relationships,
> - mappings to classes (entities) and properties (properties) of CIDOC CRM,
> - as well as justified modelling decisions.
>
> This sketch serves as the starting point for further OWL-formalisation and implementation in WissKI.

---

## Outlook

Module 1 begins with an activation unit and, in unit 1, clarifies the basic concepts of conceptual knowledge modelling as a foundation for semantic modelling.

Units 2-4 then introduce the fundamentals of ontologies, CIDOC CRM and WissKI.

In a concluding practical session, the conceptual model of a domain developed during the activation unit is partially formalised on the basis of CIDOC CRM.

Building on this, modules 2 and 3 focus on the technical implementation of the further developed domain model in Protégé and the WissKI Pathbuilder.

> **Next:**
>
> In the next unit, M1U0A: Activation: Collection object "Zelda" , you will start with the specific collection object “Zelda” and create an initial **conceptual model sketch** by identifying relevant concepts, events, and relationships.

---

## Editorial Notes

- The schedule is designed for a total of 90 minutes and can be adjusted depending on group size.




---

## Collection Object "Zelda"

**DEVELOPING AND IMPLEMENTING A DATA MODEL USING AN EXAMPLE** 

Module 1 (M1): **From Collection to Modelling Decisions to Diagram – Understand and Explain**

Activation Unit (U0A): **Collection Object "Zelda"**  

**Duration:** ~ 15 min.

**Learning Objectives:**

Participants will be able to...

- apply the core entities (object/person/place/time/event) of an object collection. (LO-ID SODa\_03\_007\_0811)
- apply the method of conceptual knowledge modelling to describe a research object. (LO-ID SODa\_03\_007\_0856)

---

### Goal and Scenario

In this activation exercise, you begin with a **concrete collection object** before working with formal ontology concepts or CIDOC CRM.

Your task is to explore what knowledge is relevant for describing the object and how this knowledge is connected.

> **Activation: From object to conceptual model**
>
> **Your guiding question is:**
>
> What do you need to know about this object – and how is this knowledge connected?
>
> Using **The Legend of Zelda: A Link to the Past** as an example, you identify relevant **concepts, events, and relationships**.
>
> The goal is not yet to use CIDOC CRM, but to create a **first conceptual model sketch of the domain**.

--- 

### Starting Point: Example Object “Zelda”

Your starting point is the computer game [**The Legend of Zelda: A Link to the Past**](https://en.wikipedia.org/wiki/The_Legend_of_Zelda:_A_Link_to_the_Past).

Use the available information about the object and its context to decide **what should become part of your conceptual model**.

> **Starting from the object**
>
> First, familiarise yourself with the object and its domain-specific context.
>
> Please use the following question as a guide:
>
> - **Object:** What kind of object is it?
> - **Characteristics and Properties:** What distinctive characteristics and properties does the object have?
> - **Relationships:** Which people, organisations, or other objects are associated with it?
> - **Events:** Which events are significant for the object?
> - **Place and Time:** Which locations and dates are relevant to describing the object?
> - **Connections:** How are these elements related to one another?

The aim is to develop a basic understanding of the object and its domain-specific context and, on this basis, to create an **initial sketch of a conceptual model for the domain of computer games**.

The model should:

- identify and distinguish key concepts and events,
- visualise the relationships between these elements, and
- serve as a basis for subsequent modelling with CIDOC CRM.

---

### The Domain Computer Games

Computer games are a useful example for conceptual knowledge modelling because they can be described from several perspectives. 

Depending on the research question, a collection may focus on a **physical game copy**, the game as **digital content**, its **production** and **publication history**, or its **narrative** and technical **characteristics**.

The following information may be relevant, for example:

- **Objects:** physical storage media, packaging, and digital games
- **Actors:** developers, publishers, and other individuals or organisations involved
- **Events:** development, release, porting, or re-release
- **Versions and Editions:** different releases, platforms, and versions of a game
- **Names and Identifiers:** title variants and product codes
- **Places and Times:** development locations, countries of release, and dates
- **Content and Properties:** genre, storyline, game world, and technical characteristics

Which of these aspects are included in a conceptual model depends on **which questions the collection data are intended to answer**.

Computer games thus provide an illustrative starting point for recognising different perspectives on a collection object, selecting relevant information, and deriving initial **modelling decisions**.

---

### Focus of this Activation Exercise

For the conceptual model sketch, you consider selected information about the example object **The Legend of Zelda: A Link to the Past.** 

You focus on three areas:

- **Game title:** Names and possible title variants of the game
- **Game characteristics:** for example, genre (action-adventure) and platform (Super Nintendo Entertainment System, SNES)
- **Narrative elements:** e.g. description, perspective, such as first-person, third-person, and characters such as Zelda

These areas serve as the starting point for recognising different types of **concepts and events** and formulating their **relationships**. In this context, further aspects may become important, such as people and organisations involved, publications, and related places and times.

> **Think about the object**
>
> The aim is to structure the information and make the relationships between its elements visible.
>
> Use the following questions as a guide:
>
> - What **title** does the game have?
> - Which **properties** describe the game, for example its **genre** or **platform**?
> - Which **narrative elements** are relevant to its description?
> - Which **persons or organisations** were involved?
> - Which **events** are relevant to the game?
> - At which **places** and at what **times** did these events take place?
> - How are these pieces of information related to one another?
---

### Activation Exercise – Create a Sketch Model of "Zelda"

**Working format:** Individual work or small groups (2–5 people); breakout rooms may be used in facilitated online sessions

**Material:** Draw.io (diagrams.net) and puzzle template

**Time:** 10 min.

> **Preparation**
>
> 1. Open [Draw.io](https://app.diagrams.net/) in your browser.
> 2. Right-click the link to the [**Puzzle Template**](../WissKIBits_Modul1/assets/puzzle.drawio_en.xml) and select **"Save link as…"** to download the provided puzzle file.
> 3. Then open the downloaded puzzle file in Draw.io.
> 4. Familiarise yourself with the provided elements (concepts, events, and relationships).
>
> **Task:**
>
> Use the puzzle template to create an initial conceptual model sketch of the example object **The Legend of Zelda: A Link to the Past**.

---

#### Step 1 · Identify

Look at the elements provided in the puzzle template.

Identify relevant concepts and events related to the example object domain.

These may include person or organisation, place, time, or event and more. 

---

#### Step 2 · Connect

Connect the relevant elements using meaningful relationships.
 
Use each connection to formulate a meaningful statement about the example object, such as...

**Examples**
 
- Game → has → Title
- Nintendo → participated in → Development
- Development → created → Game

---

#### Step 3 · Check

Read connections as statements and ask: 

- **Does each connection express what you actually want to describe?**
- **Is the relationship clear and meaningful?**
- **Which statements are supported by the available information about the object?**
- **Which connections are assumptions or possible interpretations?**

Mark uncertain connections with a **question mark (?)**.

At this stage, you do not need to resolve every uncertainty. You will return to these questions when you explore semantic modelling and **CIDOC CRM**.

**Tip:** Less is more. Focus on a few elements and relationships that are particularly relevant to understanding the object.

---

### Result

You now have a first **conceptual model sketch** containing:

- relevant concepts,
- events, and
- meaningful relationships.

![Sample Solution: Conceptual Model Sketch](../WissKIBits_Modul1/assets/mindmap_en.png)

> **Figure:** The figure shows a sample example of the step-by-step conceptual analysis of a collection or research object using the game “The Legend of Zelda: A Link to the Past” as an example. Original illustration created with ChatGPT (OpenAI), 2026.

---

### Outlook

> **Next:**
>
> Keep your conceptual model sketch.
>
> In the next unit **M1U1: Basic concepts of conceptual knowledge modelling**, you will use the terminology of conceptual knowledge modelling to examine what you have just modelled: **concepts, events, and relationships**.
>
> You will return to this sketch later when you explore **CIDOC CRM**.




---

## Basic Concepts of Conceptual Knowledge Modelling

**DEVELOPING AND IMPLEMENTING A DATA MODEL USING AN EXAMPLE** 

Module 1 (M1): **From the Collection Through Modelling Decisions to the Diagram – Understand and Explain**

Unit 1 (U1): **Basic Concepts of Conceptual Knowledge Modelling**  

**Duration:** ~ 10 min.

**Learning Objectives:**

Participants will be able to...

- name the term conceptual knowledge modelling. (LO-ID SODa\_03\_007\_0847)
- explain the term conceptual knowledge modelling. (LO-ID SODa\_03\_007\_0848)
- name the term domain. (LO-ID SODa\_03\_007\_0824)
- name the term concept. (LO-ID SODa\_03\_007\_0821)
- name the term event. (LO-ID SODa\_03\_007\_0822)
- name the term relationship. (LO-ID SODa\_03\_007\_0823)
- name the term semantic modelling. (LO-ID SODa\_03\_007\_0825)
- explain the term semantic modelling. (LO-ID SODa\_03\_007\_0844)
- name the term semantic data model. (LO-ID SODa\_03\_007\_0845)
- explain the term semantic data model. (LO-ID SODa\_03\_007\_0846)
  
---

### Definitions of Terms in Conceptual Knowledge Modelling

In **conceptual knowledge modelling**, the aim is to determine which knowledge is relevant within a domain and how this knowledge can be organised conceptually.

A **domain** is a professionally delimited area of values, knowledge, and application (Fischer & Hofer, 2010) for which knowledge is described and modelled. In semantic modelling, a domain in the present context comprises the professionally relevant concepts, events, and relationships, for example the area of a research or object collection. 

> **Key concepts**
>
> **Conceptual knowledge modelling** identifies and organises the knowledge relevant to a particular domain.
>
> A **domain** is a defined field of knowledge or application, such as a research or object collection.
>
> The **aim is to identify relevant concepts, events, and relationships** and **clarify their domain-specific meaning**.

---

#### Building Blocks of Conceptual Modelling

Central elements of conceptual knowledge modelling are **concepts, events, and relationships**:

- **Concepts** are abstract ideas or terms used to designate relevant objects and circumstances within a domain.
  
Examples include object, person, place, or institution.


- **Events** describe occurrences or processes that can be situated in time and space and in which objects, persons, or other concepts may participate.

Examples include the production, acquisition, discovery, restoration, exhibition, or use of an object.


- **Relationships** describe meaningful connections between concepts or between concepts and events.

Examples include “person participated in production,” “production took place at a location,” or “object was created through production.”


**Identifying and structuring these elements forms the basis of semantic modelling**.

---

#### From Conceptual Knowledge to a Semantic Data Model

**Conceptual knowledge modelling** identifies and organises the knowledge relevant to a particular domain.

**Semantic modelling** is preceded by the conceptualisation of a domain of knowledge. In this step, relevant terms, concepts, and relationships are identified, structured, and defined in terms of their domain-specific meaning. The subsequent **semantic modelling** represents this conceptual knowledge structure in a formalised model (Rehbein, 2017, p. 164; Schwenk & Fischer, 2025, p. 23). It therefore requires both an understanding of the respective subject area and competencies in formal modelling (Fichtner, 2025, p. 86).

The result of this process is a **semantic data model**. It does not represent the individual concrete research data themselves, but instead describes, as a conceptual and formal framework, how data within a domain are understood, interpreted, and related to one another. (Spasojevic, 2025; Schwenk & Fischer, 2025, p. 21) By making the meaning of the data explicit and describing it formally, it creates the conditions for the data to remain interpretable and reusable in the long term. (Fichtner, 2025, p. 58)

> **Key takeaway is:**
>
> **Conceptual knowledge modelling** clarifies which knowledge is relevant and how it is organised.
>
> **Semantic modelling** formalises this domain-specific organisation.
>
> The **semantic data model** is the result of this process.

---

### From Domain Knowledge to a Semantic Data Model

A collection object can be described through many individual pieces of information. **Conceptual modelling** helps us decide which of these are relevant and how they are connected.

Consider the computer game **The Legend of Zelda: A Link to the Past**. A collection record may contain its **title**, information about the **publisher**, a **release date**, and the **platform** on which it was published.

To develop a conceptual model, you ask what these pieces of information refer to. For example, 

- a title is a designation, 
- a publisher is an organisation, and 
- a release can be considered in terms of an event. 

We then examine how these elements relate to the game and to one another.

The resulting model does not simply reproduce the collection record. It makes **selected concepts and relationships explicit** so that their meaning can be discussed and refined.


---

### Conceptually Organising Knowledge from a Collection

**Working format:** Brief plenary discussion or individual reflection

**Time:** 5 min.

**Reflect on your model sketch**

Review how concepts, events, and relationships are represented in your model sketch and what the connections between them mean.

---

> **Step 1: Revisit**
>
> You look at the model sketch you created.
>
> **Step 2 · Classify**
>
> You identify examples of **concepts, events, and relationships**.
>
> **Step 3: Reflect**
>
> Select a relationship and express it as a complete statement.
>
> - Could the same two concepts be connected by different relationships to express a different meaning?
>
> Then consider:
>
> - What meaning does the relationship convey?
> - Could the same elements also be linked by a different relationship, resulting in a different statement?

---

### Expected Result

You identified **concepts, events, and relationships** in your own model sketch and you have explained how they contribute to the conceptual organisation of domain knowledge.

**Concepts, events, relationships could be...:**

- **Concepts** refer, for example, to objects, persons, organisations, places, or other central building blocks of the domain and represent relevant elements of the domain.
 
- **Events** refer to occurrences or processes, for example development, production, publication, or exhibition and represent occurrences or processes.
  
- **Relationships** connect concepts with concepts or concepts with events to express how these elements are meaningfully connected.

Compare your model sketch with the sample solution from M1U0A.

![Conceptual model sketch](../WissKIBits_Modul1/assets/mindmap_en.png)

Check in particular whether the relationships clearly convey the intended meaning, and refine their labels if necessary.

---

### Result and Summary

> **What you have learned**
>
> You created a **first conceptual model sketch** by identifying and connecting relevant information about a collection object.
>
> You can now describe this process as **conceptual knowledge modelling**: organising domain knowledge through concepts, events, and relationships.
>
> This conceptual structure provides the foundation for developing a semantic data model.

In this unit, you have introduced the terminology needed to describe what happened during this process:

- **concepts** represent relevant elements of the domain.
- **events** represent occurrences and processes.
- **relationships** express meaningful connections between these elements.

**From model sketch to research questions**

Which concepts, events, and relationships are relevant depends on the questions you want your data model to support.

Collection-related research questions may concern, for example:

- **Production & creation:** In what specific context and through which processes was the object created?
- **Actors & roles:** Which persons were involved and what specific roles do they have?
- **Provenance:** Through which stages and events did the object enter the collection?
- **Place & time:** How reliably can the geographical and temporal information in the object’s history be substantiated?
- **Uncertainties:** How can contradictory hypotheses or vague attributions be represented in the data model?
- **Identification:** How can the object be precisely identified and referenced using unique characteristics such as inventory numbers?

---

### Outlook

Through conceptual knowledge modelling, you have taken a first step in determining which knowledge is relevant within a domain and how it can be structurally organised. To represent this conceptual organisation in a formal, machine-readable system, ontologies are used. Unit 2 introduces the general fundamentals of ontologies.

> **Next:**
>
> You have conceptually organised domain knowledge and can now describe this structure in terms of concepts, events, and relationships.
>
> In U2 Fundamentals of Ontologies, you explore how ontologies provide formal structures for representing this knowledge in a machine-readable way.

---

### Bibliography

(Fichtner, 2025) Fichtner, M. (2025). Grundlagen der Erzeugung und Verwaltung von Ontologiepfaden und ihre Anwendung (Doctoral thesis, Friedrich-Alexander-Universität Erlangen-Nürnberg, Technische Fakultät). https://doi.org/10.25593/open-fau-2143

(Fischer & Hofer, 2010) Fischer, P. & Hofer, P. (2010). Lexikon der Informatik. https://doi.org/10.1007/978-3-642-15126-2

(Rehbein, 2017) Rehbein, M. (2017). Ontologien. In: F. Jannidis, H. Kohle, & M. Rehbein (Hrsg.), Digital Humanities (S. 162-176). J.B. Metzler, Stuttgart. https://doi.org/10.1007/978-3-476-05446-3_11

(Schwenk & Fischer, 2025) Schwenk , G. A. & Fischer, K. (2025), SODa Forum: Konservierungs- und Restaurierungsdokumentation gemeinsam weiterdenken - Ontologieentwicklung im Dialog. https://doi.org/10.5281/zenodo.15481743

(Spasojevic, 2024) Spasojević, A. (2024). Was ist ein semantisches Datenmodell? phoenixNAP IT Glossary. https://phoenixnap.de/Glossar/Semantisches-Datenmodell


---

## Fundamentals of Ontologies

**DEVELOPING AND IMPLEMENTING A DATA MODEL USING AN EXAMPLE** 

Module 1 (M1): **From Collection to Modelling Decisions to Diagram – Understand and Explain**

Unit 2 (U2): **Fundamentals of Ontologies**  

**Duration:**  ~ 10 min.

**Learning Objectives:**

Participants will be able to...

- name the term ontology. (LO-ID SODa\_03\_007\_0826)
- explain the term ontology. (LO-ID 03\_007\_0775)
- name aspects of ontology. (LO-ID 03\_007\_0776)
- name the term classes (classes/concepts). (LO-ID SODa\_03\_007\_0829)
- explain the term classes (classes/concepts). (LO-ID SODa\_03\_007\_0830)
- name the term instances (instances). (LO-ID SODa\_03\_007\_0833)
- explain the term instances (instances). (LO-ID SODa\_03\_007\_0834)
- name the term properties (properties). (LO-ID SODa\_03\_007\_0831)
- explain the term properties (properties). (LO-ID SODa\_03\_007\_0832)
- name the term modelling assumptions (constraints). (LO-ID SODa\_03\_007\_0835)
- explain the term modelling assumptions (constraints). (LO-ID SODa\_03\_007\_0836)

---

### Fundamentals of Ontologies

**Conceptual knowledge modelling** provides an important foundation for the structured description of knowledge within a domain. In this process, central concepts and terms, properties, and relationships are identified within a subject-specific context. **Ontologies** help to express these conceptual structures formally (Rehbein, 2017, p. 164) and represent them in a machine-readable form.

This unit explains **why ontologies are used and what benefits they offer for collection documentation.** To this end, the most important **terms** and **building blocks of ontologies** are defined and explained, as is their **function** in the structured and semantic description of collection information.

> **From conceptual knowledge to an ontology**
>
> Conceptual knowledge modelling identifies and organises the relevant concepts, events, and relationships within a domain.
>
> An ontology takes the next step: it represents this conceptual structure formally and in a machine-readable way.

---

### Why Do We Use Ontologies?

When modelling research data from the humanities and cultural studies, the aim is to describe and document relevant knowledge within a domain in a standardised way, make it available and shareable, and ensure that it remains technically and semantically usable over the long term.

> **Why ontologies?**
>
> Ontologies help us to:
>
> - make the meaning of data explicit and formally capture the semantics of data,
> - formally express and describe semantic relationships,
> - make knowledge machine-readable,
> - support interoperability and reuse across systems and institutions, and
> - connect data within the Linked Open Data (LOD) ecosystem.
> 
> **In short**: Ontologies make domain knowledge explicit, structured, shareable, and machine-processable.

---

### Definitions and Basic Concepts of Ontologies

> **What is an ontology?**
> 
> An **ontology** formally defines concepts, relationships, and relevant modelling constraints within a domain.
>
> **Classes** describe kinds of things.
> **Properties** describe relationships or attributes.
> **Instances** represent individual things described using the ontology.
> **Constraints** specify additional conditions for interpreting or using the model.
>
> **Key takeaway:** Ontologies provide a shared, formally defined structure for representing and interpreting domain knowledge.

---

An ontology is a **formal description of a part of the world**, or a **“formal, schematic representation of a domain of knowledge, consisting of a vocabulary and rules for its composition.”** (Weller, 2013, p. 207)

The best-known definition describes an ontology as an explicit, formal specification of a conceptualisation; that is, it provides a structured description of which concepts are relevant in a particular subject area or domain and which relationships exist between them. (Gruber, 1993, p. 200)

**An ontology specifies...**

- which **concepts** and **events** are relevant in a subject or application area (domain),
- how these concepts are **related** to one another,
- and which **rules** apply so that **statements** about them can be modelled meaningfully and consistently.

---

#### Aspects of Ontologies

> **Ontologies typically consist of the following building blocks:**
>
> **Classes** → What kinds of things are there? Examples: Game, Person, Organisation. Classes represent general concepts within a domain and are typically organised hierarchically (Weller, 2013, p. 208).
>
> **Instances** → Which concrete things are you talking about? Example: **The Legend of Zelda: A Link to the Past**. Instances represent individual members of classes (Weller, 2013, p. 208).
>
> **Properties** → How are things described or related? Example: A game has a title. Properties describe characteristics or express semantic relationships between elements of a domain (Weller, 2013, p. 208).
>
> **Constraints** → What rules govern the use of classes and properties? Constraints help ensure the logical consistency of the ontology, for example by specifying which classes may be connected through a particular property (Rehbein, 2017, p. 164).

---

### Benefits of Ontologies

> **What do ontologies enable?**
>
> Ontologies provide a shared framework for describing a domain in a structured and consistent way.
>
> - integrate and relate heterogeneous data,
> - exchange and reuse knowledge across collections, projects, and systems,
> - process semantic information by machine, and
> - support logical inference based on formally defined relationships.
>
> Ontologies therefore provide a bridge between domain knowledge and machine-processable research data.
>
> These benefits depend on how an ontology is designed, documented, and used. Simply using an ontology does not automatically make data consistent or interoperable.

---

### Relevance of Ontologies

Ontologies are a form of knowledge representation with a high level of abstraction. They have **“a degree of formalisation based on mathematical logic (...) through which information can be captured precisely in its semantic context and processed by machines”** (emphasis by the author). Ontologies are therefore particularly relevant for integrating heterogeneous data sources, exchanging and reusing knowledge elements, and enabling logical inference. (Rehbein, 2017, p. 162)

The particular benefit of ontologies lies in their ability to describe concepts and terms, properties and relationships, and their meaning within a domain of knowledge **formally and unambiguously**. This makes it possible to relate and jointly analyse data across individual collections, projects, or systems. The formal description also enables machine processing of the data. 

Ontologies therefore provide a foundation for not only documenting complex research and collection data, but also for representing the domain knowledge contained within them in a structured way and making it usable for further research.

---

### Outlook

Ontologies provide the foundation for modelling knowledge about collection objects in a structured and semantic way. But how can this be applied in practice to cultural heritage information?

> **What's Next?**
>
> In the next unit, **M1U3: Introduction to CIDOC CRM**, you will be introduced to the reference ontology for cultural heritage information. You will learn how its classes, properties, and scope notes can help you examine and further refine the concepts identified in your model sketch.

---

### Bibliography

(Gruber, 1993) Gruber, T. R. (1993). A Translation Approach to Portable Ontology Specifications. Knowledge Acquisition, 5(2), 199–220.

(Rehbein, 2017) Rehbein, M. (2017). Ontologien. In: F. Jannidis, H. Kohle, & M. Rehbein (Hrsg.), *Digital Humanities* (S. 162-176). J.B. Metzler, Stuttgart. https://doi.org/10.1007/978-3-476-05446-3_11.

(Stuckenschmidt, 2011) im Text referenziert? Fehlt nun schon zum zweiten Mal in den Einheiten obwohl in Zotero

(Weller, 2013) Weller, K. (2013). B 6 Ontologien. In: R. Kuhlen, W. Semar, & D. Strauch (Hrsg.), *Grundlagen der praktischen Information und Dokumentationen* (S. 207-218). De Gruyter Saur.

---



---

## Introduction to CIDOC CRM

**DEVELOPING AND IMPLEMENTING A DATA MODEL USING AN EXAMPLE** 

Module 1 (M1): **From Collection to Modelling Decisions to Diagram – Understand and Explain**

Unit 3 (U3): **Introduction to CIDOC CRM**  

**Duration:** ~ 15 min.

**Learning Objectives:**

Participants will be able to...

- name ontologies to describe resources. (LO-ID 03\_007\_0778)
- explain ontologies to describe resources. (LO-ID 03\_007\_0779)
- name the core entities (object/person/place/time/event) of an object collection. (LO-ID SODa\_03\_007\_0806)
- explain the core entities (object/person/place/time/event) of an object collection. (LO-ID SODa\_03\_007\_0807)
- name the term Scope Notes. (LO-ID SODa\_03\_007\_0837)
- explain the term Scope Notes. (LO-ID SODa\_03\_007\_0838)
- name the Resource Description Framework (RDF) as a standard for describing resources. (LO-ID SODa\_03\_007\_0843)
- name the term domain ontology. (LO-ID SODa\_03\_007\_0827)
- explain the term domain ontology. (LO-ID SODa\_03\_007\_0828)
- name the benefits of the CIDOC CRM reference model. (LO-ID SODa\_03\_007\_0805)

---

### What is CIDOC CRM?

**In short:**  

> **CIDOC CRM**
>
> … is a **conceptual reference model and a formal ontology** developed for the documentation and integration of cultural heritage information.
>
> It describes key elements such as:
>
> **Objects · People and Organisations · Events · Places · Time Periods**
>
> These elements are connected through **semantically defined relationships**. This makes it possible to describe not only what information is available about a collection object, but also how that information is meaningfully related.

#### Domain-Specific Background

[CIDOC CRM](https://cidoc-crm.org/) is an **ISO-certified ontology (ISO 21127)** developed by the **CIDOC Committee of ICOM (International Council of Museums)**.

It is **not a technical implementation standard**, but rather a **conceptual reference model specified in a document** ([Release Version 7.1.3, as of February 2024](https://cidoc-crm.org/get-last-official-release)). CIDOC CRM was developed specifically for **cultural heritage documentation**.

It provides a **formal representation** of fundamental concepts, terms, and their relationships in the field of cultural heritage.

It serves as a **theoretical and practical tool** for structuring, representing, and understanding **evidence-based phenomena** in the field of cultural heritage (CIDOC, 2024a, p. 9).

---

#### From the Model Sketch to CIDOC CRM

In your model sketch, you have already identified key elements of the domain of computer games and their relationships.

**CIDOC CRM now provides a formally defined vocabulary** that allows these elements and relationships to be described consistently and precisely.

The model thus provides the foundation for the next step: translating your conceptual ideas into a model using CIDOC CRM.

---

### Content and Principles of CIDOC CRM

CIDOC CRM provides a **conceptual framework** for describing cultural heritage information and the relationships between people, objects, places, times, and activities.

An important characteristic of CIDOC CRM is its **event-centred** approach (CIDOC, 2024a, p. 33). Instead of describing an object only through a list of attributes, the model can **represent events and activities associated with the object**, such as its production, modification, or transfer of custody.

For example, information about the creation of a physical game copy may involve a production activity, participating actors, and a time-span.

CIDOC CRM defines **classes and properties** for expressing such relationships. In a machine-readable implementation, these relationships can be represented as statements, for example in RDF.

**The distinction is important:** 

- Event-centred modelling describes how information is conceptually organised. 
- RDF describes one way in which such information can be technically represented.

---

### Getting to Know CIDOC CRM

CIDOC CRM not only describes **classes and properties**, but also explains the **structure, meaning, modelling principles, and conceptual foundations** of the model. For practical work with CIDOC CRM, it is therefore helpful to first become familiar with its basic structure.

The official documentation provides a comprehensive introduction:

![CIDOC CRM Table of Contents](../WissKIBits_Modul1/assets/M1E3_CIDOC_TableofContents.png)

> **Figure:** Excerpt from the table of contents of CIDOC CRM, [Release Version 7.1.3, February 2024](https://cidoc-crm.org/get-last-official-release) (CIDOC, 2024a, p. 3).

---

### Exploring classes and properties

For practical modelling, it is important to become familiar with the **classes and properties of CIDOC CRM**. In addition to the official documentation, the following web-based resources can be used:

- **[CIDOC CRM – Classes & Properties](https://cidoc-crm.org/html/cidoc_crm_v7.1.3.html#E41)**  
  The official documentation of **Version 7.1.3** serves as a reference for looking up specific information. It contains definitions and scope notes, as well as information on class hierarchies and properties.

- **[CIDOC CRM Periodic Table](https://remogrillo.github.io/cidoc-crm_periodic_table/?code=E1)**  
  This interactive resource provides a **visual and exploratory approach** to understanding classes, properties, and their relationships.

> **Note:** The CIDOC CRM Periodic Table is based on **CIDOC CRM 7.1** and therefore does not fully correspond to **Version 7.1.3** used here.
>
> Use it as a guide to explore and navigate the model. For precise definitions and the correct use of classes and properties, the official documentation of Version 7.1.3 is authoritative.

---

### Central Concepts in CIDOC CRM

| Concept           | Example class (Entity)       | Meaning                                  |
|-------------------|------------------------------|------------------------------------------|
| Thing             | **E70 Thing**                | Physical or immaterial object            |
| Physical object   | **E22 Human-Made Object**    | Artifact, exhibit, collection object     |
| Actor             | **E21 Person**, **E74 Group** | Individual or organisation              |
| Event             | **E5 Event**                 | An action or change                      |
| Place             | **E53 Place**                | Spatial context                          |
| Time              | **E52 Time-Span**            | Temporal framework                       |

> **Source:** ([Release Version 7.1.3, February 2024](https://cidoc-crm.org/get-last-official-release))

> **Core entities**
>
> CIDOC CRM provides general classes for describing the central elements of cultural heritage information: **things, objects, actors, events, places, and time-spans**.

---

### Class Hierarchy and Scope Notes

The **scope note** of a CIDOC CRM class specifies:

- **What it expresses**
- **What its meaning and boundaries are**
- **When it should be used**

**Important: The following are not decisive:**

- the name of the class (entity),
- its hierarchical position,
- or intuitive associations.

**Scope notes are authoritative for correct modelling.**

> **Scope notes guide modelling decisions**
>
> A scope note explains the intended meaning and use of a CIDOC CRM class or property.
>
> It helps answer:
> 
> - What does this element express?
> - What are its semantic boundaries?
> - When should it be used?
>
> **Key principle**: Do not select a class or property based on its name alone.
>
> Check always its **scope note** to determine whether it expresses the intended meaning.

---

#### Example E39 Actor

![Example E39 Actor](../WissKIBits_Modul1/assets/E39Actor.jpg)

> **Figure:** The figure illustrates the structure of a class description using “E39 Actor” in CIDOC CRM as an example. (CIDOC, 2024a, p. 83)

---

### Choosing a CIDOC CRM Class

> A domain term and a CIDOC CRM class may have similar names without referring to the same kind of entity.
> 
> Before selecting a class, ask:
> 
> - What does the term refer to in our collection context?
> - Does it refer to an object, an information object, an actor, an event, a designation, or a type?
> - Does the scope note of the proposed CIDOC CRM class match this meaning?
> - Which relationships would you need to express using this class?
> 
> The aim is not to find a class with a matching label, but to select a class whose definition supports the intended modelling statement.

---

### Expressing Meaning with CIDOC CRM

CIDOC CRM is **event-centred**, meaning that:

> **CIDOC CRM is event-centred**
>
> CIDOC CRM describes not only *what something is*, but also **what happens to it** (CIDOC, 2024a, p. 33), who was involved, and where and when it took place.
>
> Events connect objects with actors, places, and time periods.
>
> Example: Object → Event ← Actor

Statements about resources can be represented in the form of **triples: Subject–Predicate–Object**. Triples provide the **syntactic foundation** for formalised semantic data modeling and make it possible to represent ontologies such as CIDOC CRM in machine-readable form.

**RDF (Resource Description Framework)** is a standard for formally describing machine-readable statements about resources in the form of triples. It is also used in WissKI (W3C, 2014).

> **Meaning can be expressed through triples**
>
> Subject → Predicate → Object
>
> Example: Production → carried out by → Nintendo
>
> *The video game "The Legend of Zelda: A Link to the Past" was developed by Nintendo in Kyoto, Japan, in 1991.* (Wikio.D.zelda)

**Distinguishing Between Class Assignment and Relationships**

> **Class Assignment:** For example, "The game is an object." → E22 Human-Made Object; Game → instance of → E22 Human-Made Object.
>
> **Relationship:** For example, "The title is …" → E22 → has title → E35 Title; Game → has title → Title.

**Example: Zelda Game (SNES)**

| Natural Language Statement | CIDOC CRM Representation |
|---|---|
| The game is an object. | **E22 Human-Made Object** |
| The title is: *The Legend of Zelda: A Link to the Past* | **E22** → *has title* → **E35 Title** |
| The game was produced. | **E12 Production** |
| The developer and publisher is Nintendo. | **E12 Production** → *carried out by* → **E74 Group (Nintendo)** |
| The place of production is Kyoto. | *took place at* → **E53 Place (Kyoto)** |
| The year of release is 1991. | *has time-span* → **E52 Time-Span (1991)** |

---

### Top-Level vs. Domain Ontologies

A **top-level ontology** describes general concepts such as time, space, or events independently of a specific subject or application area or a particular problem. (Rehbein, 2017, p. 165)

A **domain ontology** specifies fundamental concepts of a top-level ontology for a particular subject or application area (domain). (Rehbein, 2017, p. 166) 

In a project- or application-specific implementation, the concepts, events, and relationships relevant to the domain are described.

| Top-level ontology (basic structure) | Domain ontology (domain-specific) |
|--------------------------------------|-----------------------------------|
| e.g. **CIDOC CRM** | Extensions, WissKI flavors, etc. |
| defines fundamental concepts | describes domain-specific concepts |
| ensures interoperability | increases precision |
| is stable over the long term | can be adapted to research needs |

> **Reference model and domain-specific model**
>
> A general **reference ontology** provides a shared conceptual framework.
>
> A **domain ontology** adapts and specialises this framework for the concepts and requirements of a particular research domain.
>
> **Note**: CIDOC CRM provides general concepts that can be reused across different cultural heritage domains. A domain-specific model builds on this shared framework to describe the particular information relevant to a collection or research context.

---

### Relevance and Benefits of CIDOC CRM 

WissKI uses CIDOC CRM because it …

- creates **unambiguous, machine-readable meanings**
- avoids **ambiguity of terms and data silos**
- enables **cross-institutional interoperability**
- systematically represents **events, processes, and provenance**
- supports **FAIR & Linked Open Data**
- provides a **robust foundation** for knowledge graphs
- can be fully integrated into **WissKI**.

> **Why use CIDOC CRM?**
>
> CIDOC CRM provides a shared semantic framework that helps to:
> 
> - make the meaning and relationships of data explicit,
> - represent events, processes, and provenance systematically,
> - connect and compare information across collections and systems, and
> - provide a semantic foundation for machine-readable and reusable research data.
> 
> In this tutorial, CIDOC CRM provides the semantic foundation for the later implementation in WissKI.

---

### Outlook

CIDOC CRM is an ISO-certified, internationally developed and established top-level ontology for the field of cultural heritage. As a formal representation of fundamental concepts, properties, and their relationships, CIDOC CRM provides a valuable theoretical and practical tool for structuring, representing, and understanding evidence-based phenomena in the field of cultural heritage.

The ontology is extensible and allows for further semantic differentiation, making it compatible with domain ontologies that emerge from application- and project-specific contexts in research and collection management (CIDOC, 2024a; Schwenk & Fischer, 2025).

> **What's Next?**
>
> You have now been introduced to the CIDOC CRM reference model, which enables the formal description of concepts, events, and relationships in the field of cultural heritage.
>
> In the next unit, **M1U4: FAIR Compliance with WissKI**, you will be introduced to WissKI (Scientific Communication Infrastructure) and learn how ontology-based structures can be implemented in practice using WissKI to manage and utilise research data.

---

### Bibliography

(CIDOC, 2024a) CIDOC CRM Special Interest Group. (2024a). Definition of the CIDOC Conceptual Reference Model: Version 7.1.3. https://cidoc-crm.org/Version/version-7.1.3

(CIDOC, 2024b) CIDOC CRM Special Interest Group. (2024b). Classes & Properties Declarations of CIDOC-CRM version: 7.1.3. https://cidoc-crm.org/html/cidoc_crm_v7.1.3.html 

(Rehbein, 2017) Rehbein, M. (2017). Ontologien. In: F. Jannidis, H. Kohle, & M. Rehbein (Hrsg.), Digital Humanities (S. 162-176). J.B. Metzler, Stuttgart. https://doi.org/10.1007/978-3-476-05446-3_11.

(RemoGrillo & claude, 2026). RemoGrillo & claude (2026). cidoc-crm_periodic_table. https://github.com/RemoGrillo/cidoc-crm_periodic_table

(Schwenk & Fischer, 2025) Schwenk, G. A. & Fischer, K. (2025). SODa Forum: Konservierungs- und Restaurierungsdokumentation gemeinsam weiterdenken - Ontologieentwicklung im Dialog. https://doi.org/10.5281/zenodo.15481743

(Wikipedia, 2026) Wikipedia (2026) The Legend of Zelda: A Link to the Past. https://de.wikipedia.org/wiki/The_Legend_of_Zelda:_A_Link_to_the_Past

(WissKI, n.d.-b) WissKI (n.d.-b). Features. https://wiss-ki.eu/features

(W3C, 2014) World Wide Web Consortium (W3C). (2014). RDF 1.1 concepts and abstract syntax. https://www.w3.org/TR/rdf11-concepts



---

## FAIR Compliance with WissKI

**DEVELOPING AND IMPLEMENTING A DATA MODEL USING AN EXAMPLE** 

Module 1 (M1): **From Collection to Modelling Decisions to Diagram – Understand and Explain**

Unit 4 (U4): **FAIR Compliance with WissKI**  

**Duration:** ~ 15 min.

**Learning Objectives:**

Participants will be able to...

- explain (inter)national IT infrastructures relevant to collection-related research data management (RDM). (LO-ID SODa\_01\_010\_0203)
- name appropriate technologies to support the application of the FAIR principles. (LO-ID 01\_007\_0121)
- name the FAIR principles. (LO-ID 01\_007\_0117)
- name the 5-star model for open data. (LO-ID SODa\_01\_008\_0158a)
- name the W3C Web Ontology Language (OWL) as a formal description language. (LO-ID SODa\_03\_007\_0842)
- name Erlangen CRM / OWL as an OWL implementation of the CIDOC CRM reference model. (LO-ID SODa\_03\_007\_0841)
- name the specific functions and application areas of the Scientific Communication Infrastructure WissKI. (LO-ID SODa\_01\_010\_0191a)
- explain the specific functions and application areas of the Scientific Communication Infrastructure WissKI. (LO-ID SODa\_01\_010\_0192a)
- name the capabilities and efficiency of IT infrastructures for collection-related research data management (RDM) using the Scientific Communication Infrastructure WissKI. (LO-ID SODa\_01\_010\_0202)
- name the WissKI Pathbuilder as a tool for defining an ontology structure. (LO-ID SODa\_03\_007\_0803)
- explain the WissKI Pathbuilder as a tool for defining an ontology structure. (LO-ID SODa\_03\_007\_0804)
- explain the event-centred modelling principle using CIDOC CRM with an example. (LO-ID SODa\_03\_007\_0850)
- name the Resource Description Framework (RDF) as a standard for describing resources. (LO-ID SODa\_03\_007\_0843)
- name the benefits of the Scientific Communication Infrastructure WissKI. (LO-ID SODa\_01\_010\_0204)

---

### WissKI in Brief

**WissKI** (Scientific Communication Infrastructure) is (WissKI, n.d.-a):

- a free, open-source virtual research environment
- developed for cultural heritage and research data
- based on Semantic Web technologies
- modular in design and standards-oriented.

> **What is WissKI?**
> 
> WissKI (Scientific Communication Infrastructure) is a free, open-source virtual research environment for cultural heritage and research data.
>
> It combines:
> 
> - ontology-based modelling
> - Semantic Web technologies
> - research data management.
> 
> WissKI enables research and collection data to be structured according to their meaning and relationships, rather than only stored in predefined tables.

---

### FAIR Compliance with WissKI

> **How does WissKI support FAIR data?**
>
> The FAIR principles aim to make research data **Findable · Accessible · Interoperable · Reusable**
>
> WissKI can support these goals by combining structured data management with ontology-based semantic descriptions. For example, explicitly defined classes and properties can help make the meaning of research data more transparent and support interoperability between datasets.
>
> **Important:** However, using WissKI does not automatically make research data FAIR. FAIRness also depends on how data are identified, documented, made accessible, licensed, and maintained.
>
> In this tutorial, you focus particularly on the contribution of semantic modelling to **interoperability** and **reuse**.

---

WissKI is **not just** a collection database.

As a **semantic data management system**, it supports Linked Open Data (LOD) and therefore the FAIR principles: **Findable, Accessible, Interoperable, and Reusable** (WissKI, n.d.-b).

The [**How to FAIR**](https://howtofair.dk/what-is-fair/) website (Harm, et al., 2022) explains the **FAIR principles** and shows concrete areas of action for implementing them in research projects. (Reichert & Hastik, 2025) 

An introduction to LOD is provided by the [**5-star model** for open data](https://5stardata.info/en/), which describes the path from digital documents to linked, machine-readable data (Hausenblas, 2012).

Technologies such as the [Resource Description Framework (RDF)](https://www.w3.org/RDF/) (W3C, 2014) and the W3C-standardised [**Web Ontology Language (OWL)**](https://www.w3.org/OWL/) (W3C, 2001) make it possible to represent knowledge formally and in machine-readable form and to semantically link data.

As part of its technical foundation, WissKI uses the current version of **[Erlangen CRM / OWL](https://erlangen-crm.org/current-version)** (Schiemann, 2024), an OWL implementation of the current version of the CIDOC Conceptual Reference Model (CIDOC CRM). (CIDOC, 2024a)

However, WissKI can also integrate other ontologies, provided that they are available in a machine-readable format such as RDF or OWL.   

This creates interoperable and reusable knowledge resources. Their specific FAIR compliance additionally depends on modelling, licensing, and provision.

---

### WissKI at the GNM

WissKI is used, among other places, at the [**Germanisches Nationalmuseum (GNM)**](https://www.gnm.de/) in Nuremberg

- the largest museum of cultural history in the german-speaking world 
- which sets standards for digital research infrastructures.

WissKI is used at the Germanisches Nationalmuseum (GNM) in Nuremberg as part of its digital research infrastructure. This illustrates how semantic technologies can support research and collection data management in an institutional context.

![GNM](../WissKIBits_Modul1/assets/gnm.jpg)

> **Figure:** [Overview page of the research projects archive at the GNM](https://www.gnm.de/forschung/forschungsprojekte-archiv) (GNM, n.d.-a)

![GNM interior](../WissKIBits_Modul1/assets/gnm_2.JPG)

> **Figure:** [Overview page of the collections at the GNM](https://www.gnm.de/sammlungen/ueberblick-sammlungen) (GNM, n.d.-b)

---

### WissKI and Drupal 

WissKI is **not standalone software**, but a set of modules (knurg, 2025) that semantically extend the [**Drupal**](https://new.drupal.org/) content management system with functionality for ontology-based research data management. (Drupal, 2024)

![Drupal](../WissKIBits_Modul1/assets/drupal.JPG)

> **Figure:** WissKI integration in Drupal (Fichtner et al., 2023, p. 2)

Drupal provides the underlying web application framework, while WissKI supports the use of semantic models for structuring and managing research data.

The important point is that WissKI connects a semantic model with the way research information is organised and edited in the system.

#### How Drupal and WissKI Work Together

 **Drupal provides:**
 
- user, role, and rights management
- access control
- modular architecture
- interfaces for users (GUI) and data exchange (REST/JSON)  
- multilingual support

**WissKI adds:**

- ontology-based data structures
- semantic paths
- RDF triple store for storing semantic data  
- SPARQL endpoint for queries and access  
- Publication as Linked Open Data (LOD)  

---

### The WissKI Pathbuilder

The **Pathbuilder** is the **core component of WissKI**.

![Pathbuilder](../WissKIBits_Modul1/assets/pathbuilder.jpg)

> **Figure:** Pathbuilder in WissKI showing path groups, paths, and field settings for the semantic modelling of the computer games domain up to WissKI (version 8.x-3.16) and Drupal (version 11.3.13).

![Pathbuilder](../WissKIBits_Modul1/assets/pathbuilder_new.JPG)

> **Figure:** Pathbuilder in WissKI showing path groups, paths, and field settings for the semantic modelling of the computer games domain from WissKI (version 8.x-4.9) and Drupal (version 11.4.11) onward.

> **What Does the Pathbuilder Do?**
>
> The semantic structures modelled in the Pathbuilder are technically stored in WissKI as an RDF knowledge graph. In this way, WissKI combines user-friendly modelling with Semantic Web standards.
>
> The Pathbuilder defines **groups** and **paths** within the ontology and specifies the classes and properties relevant to particular data structures. This enables structured data entry:
>
> - **Groups** organise semantic entities, such as objects, people, places, or events.
>
> - **Paths** define semantic relationships between these entities, e.g., Object → was created by → Person.
>
> - **Widgets/Fields** provide user-friendly interfaces for entering and managing data based on these structures.
>
> For now, it is sufficient to understand that the Pathbuilder builds on an existing semantic model. It does not replace the process of developing or defining that model.

This makes it possible to work in WissKI **not with tables**, but with **ontology-based structures**.

At the same time, WissKI remains flexible, enables semantic consistency, and provides users with effective support for data management and maintenance.

---

### Semantic Modelling the *WissKI Way*

In WissKI, **not only data** is recorded and stored, but **meaning** is modelled.

This means that research data is not simply recorded as isolated pieces of information. Instead, their meaning and relationships to one another are described using a semantic model.

The guiding questions are:

- **How are the things we want to describe related to one another?**
- **What real-world relationships exist between these things?**

!?[Video](../WissKIBits_Modul1/assets/semanticModelling.mp4)

> **Video:** How statements about people, objects, places and events form a network of interconnected information in WissKI.

Consider the example of **Albrecht Dürer**. Information about him may include:

- his birth in → **Nuremberg** (Place)
- his date of birth → **a specific point in time** (Date)
- his relationship to his mother → **Barbara Dürer** (Person)
- the creation of a → **self-portrait** (Object)
- the **date of creation** documented in a historical **source** (Date and Object)
- during → **his period of artistic activity** (Time Period)
- and the place of creation → **Nuremberg** (Place)

Rather than treating these details as independent facts, semantic modelling makes their relationships explicit.

The foundation for this is the **event-centred modelling principle of CIDOC CRM**.

A statement such as:

> "The self-portrait was created by Albrecht Dürer."

is thus stored as an individual, unambiguously referenceable relationship. Many such statements are connected to form a directed graph that represents complex relationships in machine-readable form.

Together, these triples form the knowledge graph managed by WissKI.

The WissKI Pathbuilder translates ontological models based on CIDOC CRM into corresponding RDF structures.

Path groups represent entities, paths define relationships, and the forms generated from them enable users to create consistent statements in the knowledge graph during data entry.

---

### Event-centred Modelling with CIDOC CRM

A key principle of CIDOC CRM is event-centred modelling.

Objects, people and places are not described solely in terms of isolated properties. Instead, **events and activities** – such as birth, production, use or acquisition – provide a context in which actors, objects, places and time periods can be related to one another.

For example, the creation of a self-portrait by Albrecht Dürer can be modelled as a production event involving both the artist and the artwork, with an associated time-span.

This approach helps us describe not only **what** is known about an object, but also **how** it is related to other entities.

Technically, this knowledge graph is based on the Resource Description Framework (RDF) see M1U3: Introduction to CIDOC CRM. Information is stored in the form of so-called triples:

- **Subject** – the resource being described
- **Predicate** – its property or relationship
- **Object** – a value or another resource

---

### From Semantic Relationships to a Knowledge Graph

The relationships defined in a semantic model can be represented in a machine-readable form using the Resource Description Framework (RDF).

RDF expresses information as statements consisting of three parts, known as triples:

- Subject – the resource being described
- Predicate – its property or relationship
- Object – a value or another resource

For example, the statement such as: **“Albrecht Dürer created a self-portrait.”** can be expressed as a relationship between the artist and the artwork.

In an event-centred CIDOC CRM model, this relationship can be described more precisely through a **production event** connecting the artist with the artwork.

Many interconnected RDF statements form a **knowledge graph**. This graph makes relationships between resources explicit and allows information to be connected and processed by software.

---

#### How WissKI Uses These Relationships

WissKI uses an ontology-based semantic model to structure the information recorded in the system.

The **WissKI Pathbuilder** defines paths through the ontology that can be used to organise data entry and connect information.

Path groups organise related paths, while individual paths specify sequences of classes and properties. These configurations can be used to generate data-entry structures in WissKI.

When users enter information through these structures, WissKI can store the resulting statements as RDF data in accordance with the configured semantic model.

In module **M3 From Diagram to Paths – Explain and Apply**, you will explore how a diagram representing selected ontology paths can be transformed into a WissKI Pathbuilder configuration.

---

### Relevance of WissKI

> **Why Is WissKI Relevant?**
>
> WissKI combines **conceptual modelling with technical implementation** and supports the structured collection, management and reuse of research data in the cultural heritage sector.

WissKI …

- enables **ontology-based data modelling** instead of rigid table schemas,
- promotes **semantic consistency and interoperability** through established ontologies such as **CIDOC CRM**,
- supports the **FAIR principles** to make research data findable, accessible, interoperable and reusable,
- generates **data entry forms** based on semantic paths,
- enables the publication of data as **Linked Open Data**, and
- supports **semantic queries using SPARQL**.

---

### Semantics are Central to WissKI

From semantics to usable research data: 

- **CIDOC CRM** defines classes (entities) and properties (properties)
- **Semantic paths** translate the model into a usable data structure  
- **Forms** ensure consistent data entry and reduce room for interpretation  
- **RDF knowledge graph** enables exchange, reuse, and LOD publication  

As a result, collection data are not merely documented, but semantically structured so that they remain understandable, interoperable, and machine-readable for analysis over the long term.

---

### Information about WissKI and the WissKI Community (as of August 2026)

- **News, information, and WissKI documentation on the WissKI homepage:** https://wiss-ki.eu/de


- **Introductions to WissKI features:**
  - YouTube channel WissKIProjekt: https://www.youtube.com/@wisskiproject
  - YouTube channel WissKI: https://www.youtube.com/@wisski5763

 
- **WissKI documentation**
  - WissKI documentation with tutorial, how-tos, guides, and a glossary: https://project.pages.drupalcode.org/wisski/
  - WissKI module documentation: https://www.drupal.org/docs/extending-drupal/contributed-modules/contributed-module-documentation/wisski

    
- **News and community:**
  - Mattermost: https://chat.wiss-ki.eu/wisski/channels/town-square
  - Mastodon: \@wisski@fedihum.org
  - Facebook: https://www.facebook.com/wisskiproject/
  - WissKICommunity website of Heidelberg University Library: https://sempub.ub.uni-heidelberg.de/wisski_projekte/de


- **WissKI User Meeting:** https://wiss-ki.eu/taxonomy/term/63  
  **Annual gathering of the WissKI community** at the Germanisches Nationalmuseum Nürnberg (GNM) to discuss projects and topics together, learn about current developments, and jointly find **solutions to challenges relating to the further development and use of WissKI** (WissKI, n.d.-a; WissKI, 2026).


---

### Outlook

**WissKI** provides a technical environment in which semantic data models can be implemented and made usable for working with collection and research data. 

In the following unit, this **modelling process is explored in practice using a concrete example**. The starting point is an **example object from the computer games domain**, which is modelled semantically step by step. The unit brings together the steps introduced so far in the module: from **conceptual knowledge modelling** and the development of a **model sketch**, through the **formalised representation** of the relevant concepts, properties, and relationships using **CIDOC CRM**, to the resulting **domain model** based on CIDOC CRM.

The practical unit thus demonstrates how, starting from a concrete collection object, a formal semantic model can be developed and subsequently transferred into a structured modelling approach.

> **Next:**
>
> You have seen how WissKI connects semantic modelling with technical research data management.
>
> In the next practical unit, **M1UE: CIDOC CRM Formalisation**, which concludes Module 1, you will return to your example object and model sketch and develop its semantic domain model step by step.

---

### Bibliography

(CIDOC, 2024a) CIDOC CRM Special Interest Group. (2024a). Definition of the CIDOC Conceptual Reference Model: Version 7.1.3. https://cidoc-crm.org/Version/version-7.1.3

(Drupal, 2024) Drupal Association (2024) Drupal 11.4.5 Drupal Core. https://www.drupal.org/project/drupal/releases/11.4.5

(Fichtner et al., 2023) Fichtner, M., Nasarek, R., & Wiesing, T. (2023). WissKI: A Virtual Research Environment Based on Drupal. *Proceedings of the Conference on Research Data Infrastructure*, 1. https://doi.org/10.52825/cordi.v1i.353

(GNM, n.d.-a) Germanisches Nationalmuseum (GNM) (n.d.-a). Forschungsprojekte-Archiv. https://www.gnm.de/forschung/forschungsprojekte-archiv

(GNM, n.d.-b) Germanisches Nationalmuseum (GNM) (n.d.-b). Sammlungen. Von der Archäologie bis ins 20. Jahrhundert. https://www.gnm.de/sammlungen/ueberblick-sammlungen

(Harm, et al., 2022) Harm Buss, M. C., Bayle Deutz, D., Flindt Holmstrand, K., Væring Larsen, A., & Vlachos E. (2022). How to FAIR. https://howtofair.dk/what-is-fair/

(Hausenblas, 2012) Hausenblas, M. (2012, Januar 22). *5-star open data* (M. Findeisen, Übers.). https://5stardata.info/en

(knurg, 2025) knurg (2025). Drupal Modul WissKI. https://www.drupal.org/project/wisski

(W3C, 2001) OWL Working Group. (2012, Dezemberg 11). OWL - Web Ontology Language (OWL). World Wide Web Consortium. https://www.w3.org/OWL/

(W3C, 2014) RDF Working Group. (2014, Februar 25). RDF - Resource Description Framework (RDF). World Wide Web Consortium. https://www.w3.org/RDF/

(Reichert & Hastik, 2025) Reichert, R., & Hastik, C. (2025, August 7). *SODa Basiskurs zu Erschließung und Forschungsdatenmanagement in Universitätssammlungen. Modul 1*. Zenodo. https://doi.org/10.5281/zenodo.16761352

(WissKI, n.d.-a) WissKI. (n.d.-a). WissKI Events. https://wiss-ki.eu/events

(WissKI, n.d.-b) WissKI. (n.d.-b). WissKI Features. https://wiss-ki.eu/features

(WissKI, 2026) WissKI. (2026). WissKI Anwender*innentreffen (WAT). https://wiss-ki.eu/taxonomy/term/63



---

## CIDOC CRM Formalisation

**DEVELOPING AND IMPLEMENTING A DATA MODEL USING AN EXAMPLE** 

Module 1 (M1): **From Collection to Modelling Decisions to Diagram – Understand and Explain**

Unit Exercise (UE): **CIDOC CRM Formalisation**  

**Duration:** ~ 20 min.

**Learning Objectives:**

Participants will be able to...

- apply the core entities (object/person/place/time/event) of an object collection. (LO-ID SODa\_03\_007\_0811)
- name datatype properties of the CIDOC CRM reference model. (LO-ID SODa\_03\_007\_0808) 

---

### Aim and Scenario

In this **final practical exercise of Module 1**, you will revisit your conceptual model sketch from the Activation Unit M1U0A.

Using **The Legend of Zelda: A Link to the Past** as an example, you will explore how selected concepts and events can be described using **CIDOC CRM**. At this stage, the aim is not to create a complete ontology or implement technical paths. Instead, the exercise is intended to demonstrate that translating domain knowledge into a reference model requires **modelling decisions**.

> **Transfer:** From the conceptual model sketch to a formalised model based on CIDOC CRM
>
> **Guiding Question:**
>
> What do we mean by a particular term – and which CIDOC CRM class best represents that meaning?
>
> Select **two elements** from your model sketch, examine possible classes using their **scope notes**, and justify your decisions.
>
> The aim is to develop an **initial, verifiable formalisation based on CIDOC CRM** of your model sketch.

---

### Starting Point: Model Sketch of "Zelda"

Use your own model sketch from M1U0A or the sample solution provided there.

![Conceptual model sketch](../WissKIBits_Modul1/assets/mindmap_en.png)

In the introductory exercise, you initially identified concepts, events and relationships in your own words.
---

### CIDOC CRM as a Reference Model

CIDOC CRM provides general classes and properties for describing cultural heritage information as a guide.

For modelling, this means:

Domain concept → Clarify meaning → Check CIDOC CRM → Make modelling decision

The name of a class alone is not sufficient for selection. The decisive factor is whether its scope note aligns with the intended meaning of the domain concept.

---

#### Mapping to CIDOC CRM

Now examine these elements from the perspective of a **reference model**, CIDOC CRM.

> **From Your Own Terms to Their Meaning**
>
> Use the following questions as a guide:
>
> - Does "game" refer to the **information content**, a **specific version**, or a **physical copy of the game**?
> - Is "title" a **name**, while an inventory number is an **identifier**?
> - Does "genre" represent a **classification**?
> - Which class assignments can be justified based on a **scope note**?
> - Where are multiple modelling approaches possible?

**Remember:** A class name that sounds similar to your term does not necessarily mean that the class accurately represents the intended meaning.

---

### Why CIDOC CRM?

The **CIDOC Conceptual Reference Model (CIDOC CRM)** provides classes and properties for the semantic description of cultural heritage information. It helps to interpret terms from different collections and research contexts in a transparent and understandable way.

The mapping process follows a simple sequence of steps:

**Domain term → clarify the intended meaning → look up the CIDOC CRM class → examine the scope note → justify the decision**

The following example illustrates why this is important:

| Intended Meaning | Possible CIDOC CRM Class |
|---|---|
| A general designation | **E41 Appellation** |
| The title of a game | **E35 Title** |
| An inventory number of a collection item | **E42 Identifier** |

**E35 Title** and **E42 Identifier** are more specific forms of **E41 Appellation**. However, a title is not the same as the game itself. Which entity bears the title and which property connects them will be modelled in greater detail in the following modules.

---

### Focus of This Practical Exercise

Continue working with the three areas you are already familiar with from the introductory exercise:

- **Game Title:** names and possible title variants;
- **Game Properties:** for example, genre (action-adventure) and platform (Super Nintendo Entertainment System, SNES);
- **Narrative Elements:** for example, storyline, game world and characters such as Zelda.

You may also select people, organisations, events or physical collection objects from your sketch. The important thing is to examine the meaning of **two elements** in detail rather than trying to identify as many classes as possible.

> **Preparing a Modelling Decision and Defining the Intended Meaning**
>
> For each element, consider:
>
> - What exactly does the term refer to in the context of the collection?
> - Does it refer to an object, information content, an actor, an event, a name or a type?
> - Which class might be appropriate?
> - Does its scope note match the intended meaning?
> - What questions remain unanswered?

---

### Practical Exercise – Modelling with CIDOC CRM

**Working format:** Individual work or small groups (2–5 people), followed by a brief comparison or self-reflection

**Materials:** Your own model sketch from M1U0A or the model solution, access to the CIDOC CRM documentation, pen and paper or a digital whiteboard

**Time:** ~ 20 min.

> **Preparation**
>
> 1. Open your conceptual model sketch or the model solution from M1U0A
> 2. Open the [CIDOC CRM documentation (version 7.1.3)](https://cidoc-crm.org/html/cidoc_crm_v7.1.3.html). You may also use the [CIDOC CRM Periodic Table](https://remogrillo.github.io/cidoc-crm_periodic_table) for guidance.


**Task:**  Explore and justify initial CIDOC CRM mappings

Examine **two concepts or events** from your model sketch. Assign suitable CIDOC CRM classes to them **provisionally** and justify your choices using the Scope Notes.

---

#### Step 1 · Select and clarify the meaning

Select **two elements** from your model sketch. For each element, describe in one sentence **exactly what is meant**.

Example: "Game title" refers to the name of the game, **not** the physical game cartridge.

---

#### Step 2 · Map and verify

Find a possible CIDOC CRM class for each element and read its **Scope Note**.

The following classes may serve as an initial guide:

| CIDOC CRM class | Possible use case |
---|---|
| **E73 Information Object** | Game as identifiable information content |
| **E22 Human-Made Object** | A specific physical copy of a game |
| **E21 Person** | Individual person involved |
| **E74 Group** | Organisation or development team |
| **E12 Production** | Production of a physical copy |
| **E35 Title** | Game title as a name |
| **E42 Identifier** | Inventory number or other identifier |
| **E55 Type** | Genre as a classification |

**Important:** These examples are **candidates for consideration, not a model solution**.&#x20;

The development of a digital game is not automatically an instance of **E12 Production**. Similarly, a "platform" may refer to a type, a technical environment or a specific device; **E55 Type** is therefore not always appropriate.

Use the following resources:

- **Official CIDOC CRM documentation, version 7.1.3:** This document contains the authoritative definitions, Scope Notes, class hierarchies and properties. [**Link**](https://cidoc-crm.org/sites/default/files/cidoc_crm_version_7.1.3.pdf) (CIDOC, 2024a)
- **Web-based HTML navigator for CIDOC CRM:** The official presentation of **version 7.1.3** is suitable for looking up specific information. [**Link**](https://cidoc-crm.org/html/cidoc_crm_v7.1.3.html) (CIDOC, 2024b)
- **CIDOC CRM Periodic Table:** A visual reference tool for exploring classes, properties and their relationships. [**Link**](https://remogrillo.github.io/cidoc-crm_periodic_table) (RemoGrillo & claude, 2026)

---

#### Step 3 · Justify and document

Document your modelling decisions:

| Domain concept | Intended meaning | Possible CIDOC CRM class | Justification based on the Scope Note | Open question |
|---|---|---|---|---|
| 1. … | … | E… | … | … |
| 2. … | … | E… | … | … |

Add the candidate classes to your model sketch. Mark uncertain mappings with a **question mark (?)**.

---

#### Step 4 · Compare and revise

Compare your results with those of other participants or with the model example, and check them again against the Scope Notes.

![CIDOC CRM model example](../WissKIBits_Modul1/assets/Mindmap.png)

> **Figure:** Example of a CIDOC CRM mapping for the video game **"The Legend of Zelda: A Link to the Past"**. The diagram is intended as a starting point for discussing modelling decisions and should not be regarded as the only correct solution.

Ask yourselves:

- Have we assumed **the same meaning** for similar terms?
- Which statement in the **Scope Note** supports our decision?
- Would **a different class** be more appropriate if the element were interpreted differently?
- Which relationships in our model sketch will need to be examined more closely at a later stage?

Revise your justifications if necessary. You are explicitly encouraged to mark a mapping as **provisional** where appropriate.

**Tip:** What matters is not the number of classes assigned, but how clearly your modelling decisions can be understood and justified. You should be able to explain and justify your model and the decisions you have made.

---

### Result

You have translated your conceptual model sketch from the introductory exercise into a **model formalised using CIDOC CRM**.

Your sketch and documentation now include:

- **two selected domain concepts or events** with clearly defined meanings,
- **two provisional CIDOC CRM class assignments**,
- **brief justifications** based on the respective scope notes, and
- where applicable, **open questions or alternative class assignments**.

> **Self-Check · Meaning Rather Than Just Labels**
>
> Can you explain for both elements **what** you want to model, **why** the selected class is appropriate and **which question** remains unanswered?
>
> The sketch is **not yet a fully formalised OWL ontology**.

---

### Outlook

> **What's Next?**
>
> Save your revised model sketch and the documented decisions. They will serve as the starting point for further modelling.
>
> In **Module 2: Modelling with CIDOC CRM – Understanding and Applying**, you will review and refine your class assignments and formalise a small section of an ontology in Protégé.
>
> In **Module 3: From Diagrams to Paths – Explaining and Applying**, you will use the classes and relationships to prepare a diagram and a WissKI Pathbuilder configuration.

---

### Bibliography

(CIDOC, 2024a) CIDOC CRM Special Interest Group. (2024a). Definition of the CIDOC Conceptual Reference Model: Version 7.1.3. https://cidoc-crm.org/Version/version-7.1.3

(CIDOC, 2024b) CIDOC CRM Special Interest Group. (2024b). Classes & Properties Declarations of CIDOC-CRM version: 7.1.3. https://cidoc-crm.org/html/cidoc_crm_v7.1.3.html

(RemoGrillo & claude, 2026). RemoGrillo & claude (2026). cidoc-crm_periodic_table. https://github.com/RemoGrillo/cidoc-crm_periodic_table


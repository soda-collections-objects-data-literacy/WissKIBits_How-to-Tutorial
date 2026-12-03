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

module: Modelling with CIDOC CRM – Understand and Apply

unit: Combined Module 2

description: The SODa how-to tutorial uses a computer game collection as an example to teach the fundamentals and practical steps of ontology-based modelling of research data. Learners develop a semantic data model based on CIDOC CRM and implement it step by step using Protégé, Draw.io, and WissKI.



keywords: WissKI, CIDOC CRM, ontology, domain ontology, semantic modelling, research data, research data management, OER

community: Scientific Communication Infrastructure (WissKI) and Collections, Objects, Data Literacy (SODa)

PublicationDate: 2026-11-05

LearningResourceType: How-to-Tutorial

--->

# WissKI Bits: Ontology-Based Modelling of Research Data

**DEVELOPING AND IMPLEMENTING A DATA MODEL USING AN EXAMPLE** 

Module 2 (M2): **Modelling with CIDOC CRM – Understand and Apply**

Unit 00 (U00): **Welcome, Structure and Objectives**  

**Duration:** ~ 10 min.


---

## Welcome

In **Module 2: Modelling with CIDOC CRM – Understand and Apply**, you will learn how a conceptual model sketch can be transformed step by step into a **formal ontology structure**.

Building on the model sketch developed in **Module 1: From the Collection via Modelling Decisions to the Diagram – Understand and Explain**, you will review, refine, and implement your previous modelling decisions.

Using the example from the **computer game collection**, you will examine which classes and properties of the **CIDOC CRM** reference model are suitable for describing the selected concepts, events, and relationships.

You will learn how to reuse existing ontology elements, develop domain-specific extensions where needed, and justify your modelling decisions using the CIDOC CRM scope notes.

You will then formalise selected parts of your model sketch using the ontology editor **Protégé** and an OWL implementation of CIDOC CRM.

The resulting machine-readable ontology structure provides the basis for further visualisation and technical implementation in **Module 3: From the Diagram to Paths – Explain and Apply**.

> **What is this module about?**
>
> Starting from a conceptual model sketch, you will examine how selected concepts, events, and relationships can be formally described using CIDOC CRM.
>
> You will review and justify your modelling decisions, reuse existing ontology elements, and add domain-specific elements where needed.
>
> Using **Protégé**, you will transform selected parts of your model sketch into a **machine-readable formal ontology structure in OWL**.
>
> The resulting ontology structure is the starting point for visualisation and technical implementation in **Module 3: From the Diagram to Paths – Explain and Apply**.

---

## Why Model Ontologies Formally?

- Conceptual model sketches make domain concepts, events, and relationships and their semantic connections visible and understandable.
- For computer systems to process these semantic connections and use them in different application contexts, they need to be described formally and in a machine-readable form.
- Reusing existing ontologies such as CIDOC CRM supports a shared semantic foundation and thus the interoperability of research and collection data.
- Domain-specific extensions make it possible to represent additional domain requirements that cannot be adequately described by the reference model alone.
- Formally describing and documenting modelling decisions provides a basis for the technical implementation and long-term reuse of a data model.

> A conceptual model sketch makes semantic connections within a domain understandable.
>
> A formal ontology in OWL/RDF describes these connections in a machine-readable form.
>
> **Formal modelling provides a basis for representing domain knowledge interoperably and using it in technical systems.**

---

## Guiding Question

The guiding question throughout this module is:

> **How can a conceptual model sketch be transformed into an ontology structure based on CIDOC CRM that is justified in terms of the domain and machine-readable?**

---

## Objectives of this Module

In this module, you will learn how to formally implement selected parts of a semantic data model using CIDOC CRM and Protégé, building on the conceptual model sketch for the collection object “Zelda”.

By the end of the module, you will be able to:

- explain a systematic **workflow for semantic modelling** and apply it under guidance,
- examine selected **CIDOC CRM classes and properties** using their scope notes and select them for modelling,
- distinguish between reusing existing ontology elements and introducing domain-specific extensions,
- use the ontology editor **Protégé** to explore and edit an OWL ontology,
- integrate selected **domain-specific concepts and relationships** into an existing ontology structure,
- justify modelling decisions in terms of the domain, implement them formally, and document them,
- save a selected section of the model in a machine-readable **OWL format**, and
- prepare the resulting ontology structure for further visualisation and technical implementation in **Module 3: From the Diagram to Paths – Explain and Apply**.

---

## Structure of this Module

**Total duration of Module 2: approx. 90 min.**

| Unit | Content | Duration |
|---|---|---:|
| M2U00 | [Welcome, objectives and structure](#welcome-structure-and-objectives) | 10 min. |
| M2U0A | [Activation: Preparing your working environment with Protégé](#preparing-to-work-with-protege) | 15 min. |
| M2U1 | [Methods and workflows of semantic modelling](#methods-and-workflows-of-semantic-modelling) | 5 min. |
| M2U2 | [Introduction to Protégé](#introduction-to-protege) | 10 min. |
| M2UE | Exercise: [Semantic modelling with CIDOC CRM](#semantic-modelling-with-cidoc-crm) | 50 min. |
| | **Total** | **90 min.** |
  
---

## Learning Objectives of this Module

After completing module 2, participants will be able to…

### U0A. Preparing to work with Protégé

- name software used for creating ontologies. (LO-ID SODa\_03\_007\_0809)
- apply software used for creating ontologies. (LO-ID SODa\_03\_007\_0840)
- analyse their own experience with software used for creating ontologies. (LO-ID SODa\_03\_007\_0857)

### U1. Methods and Workflows of Semantic Modelling

- name methods to develope ontologies. (LO-ID 03\_007\_0784)
- explain methods for developing ontologies. (LO-ID SODa\_03\_007\_0839)
- name a workflow for semantic modelling as data documentation. (LO-ID SODa\_03\_001\_0626)
- explain a workflow for semantic modelling as data documentation. (LO-ID SODa\_03\_001\_0853)
- name methods for modelling a domain ontology using the CIDOC CRM reference model. (LO-ID SODa\_03\_007\_0784a)
- explain methods for modelling a domain ontology using the CIDOC CRM reference model. (LO-ID SODa\_03\_007\_0785a)

### U2. Introduction to Protégé

- name software used for creating ontologies. (LO-ID SODa\_03\_007\_0809)
- explain software used for creating ontologies. (LO-ID SODa\_03\_007\_0810)
- name Erlangen CRM / OWL as an OWL implementation of the CIDOC CRM reference model. (LO-ID SODa\_03\_007\_0841)
- apply software used for creating ontologies. (LO-ID SODa\_03\_007\_0840)
- name methods for modelling a domain ontology using the CIDOC CRM reference model. (LO-ID SODa\_03\_007\_0784a)
- explain methods for modelling a domain ontology using the CIDOC CRM reference model. (LO-ID SODa\_03\_007\_0785a)

### UE. Semantic Modelling with CIDOC CRM

- apply ontologies to describe resources. (LO-ID 03\_007\_0780)
- apply methods for developing ontologies. (LO-ID SODa\_03\_007\_0854)
- apply a workflow for semantic modelling as data documentation. (LO-ID SODa\_03\_001\_0627)
- apply methods for modelling a domain ontology using the CIDOC CRM reference model under guidance. (LO-ID SODa\_03\_007\_0786a) 
- apply software used for creating ontologies. (LO-ID SODa_03_007_0840)
- apply Erlangen CRM / OWL as an OWL implementation of the CIDOC CRM reference model. (LO-ID SODa_03_007_0855)
- apply Scope Notes of the CIDOC CRM reference model for describing resources. (LO-ID SODa\_03\_007\_0780a)

---

## Learning Path through this Module

Building on the conceptual model sketch from Module 1, participants work through the following stages:

**Prepare your working environment (M2U0A):**
Set up Protégé Desktop or WebProtégé for the practical activities.

↓

**Explore modelling methods (M2U1):**
Learn about different approaches and an iterative workflow for developing ontologies.

↓

**Explore Protégé (M2U2):**
Load an OWL implementation of CIDOC CRM, examine its structure, and create a domain-specific subclass.

↓

**Apply CIDOC CRM, formalise the model, and save the ontology (M2UE):**
Review selected mappings to CIDOC CRM, implement extensions justified in terms of the domain, and document modelling decisions.

↓

**Outcome:** A selected part of the domain model is available as a formal ontology structure in OWL. The domain reasoning and modelling decisions are documented.

---

## Working Method and Example

> **How you will work**
>
> We begin by preparing the working environment with Protégé, followed by a short introduction to methods and workflows for ontology development.
>
> After the introduction to Protégé, you will return to the conceptual model sketch from Module 1 and its **CIDOC CRM formalisation**. You will review selected modelling decisions using CIDOC CRM and implement them formally.
>
> Our shared example remains the collection object **The Legend of Zelda: A Link to the Past**.
>
> You will document and save the results of your modelling work as a basis for further work in **Module 3 (M3): From the Diagram to Paths – Explain and Apply**.

The module combines short domain-focused and methodological inputs with demonstrations, analysis, discussion, and practical modelling activities:

- Methods and workflows for ontology development are introduced using typical modelling tasks.
- The user interface and central areas of Protégé are presented through a demonstration.
- The OWL implementation **[Erlangen CRM](https://erlangen-crm.org/current-version)** (Schiemann, 2024) is loaded and explored through its classes, object properties, and datatype properties.
- The example object **The Legend of Zelda: A Link to the Past** and the CIDOC CRM formalisation of the conceptual model sketch once again provide a common thread.

In the exercise:

- Participants review selected mappings to CIDOC CRM using the scope notes and justify their modelling decisions.
- Domain-specific concepts such as game characteristic, platform type, genre type, or edition type are examined to determine their appropriate ontological representation.
- Existing classes and properties are reused and, where needed, supplemented with suitable domain-specific subclasses extending CIDOC CRM.
- The results are documented, checked for domain coherence and formal consistency, and saved in an OWL format.

The goal is not a complete domain ontology. What matters is a **small, consistent, and justifiable section of the model** that is formally described and can later be extended and technically implemented.

---

## Prerequisites

The content of **Module 1: From the Collection via Modelling Decisions to the Diagram – Understand and Explain** or equivalent basic knowledge of semantic modelling is assumed.

Participants should…

- be able to distinguish the terms domain, concept, event, and relationship,
- know the building blocks classes (entities), properties, instances, and modelling assumptions,
- understand the basic principle of event-centred modelling with CIDOC CRM,
- know scope notes as a basis for modelling decisions, and
- have at least an initial conceptual model sketch, ideally a CIDOC CRM-based semantic domain model.

For the practical activities, the following are required and will be made available during the module:

- your **conceptual model sketch formalised using CIDOC CRM** from Module 1 or your own modelling context,
- a computer with **Protégé Desktop** installed or access to **WebProtégé**,
- the **OWL implementation of CIDOC CRM (Erlangen CRM)** used in this tutorial, available locally or accessible via a web address.

Information about Protégé Desktop and WebProtégé is available on the [Stanford University website](https://protege.stanford.edu/software) (Stanford, 2026a).

---

## Outcome of this Module

At the end of Module 2, an initial **formal ontology structure in OWL** is available, based on the conceptual model sketch from Module 1.

> **What will you take away from this module?**
>
> By the end of the module, you will have an initial formally implemented section of the **semantic domain model for computer games**. It includes:
>
> - selected CIDOC CRM classes and properties,
> - domain-specific ontology elements added where needed,
> - formally described relationships between the selected ontology elements,
> - modelling decisions justified in terms of the domain and documented, and
> - a machine-readable representation of the selected model section in OWL.
>
> This ontology structure is the starting point for further visualisation and technical implementation in WissKI.

---

## Outlook

Module 2 takes you from preparing your working environment through exploring an OWL implementation of CIDOC CRM in Protégé to formally implementing selected parts of the semantic domain model.

Visualising the ontology structure, integrating it into WissKI, and configuring semantic paths in the WissKI Pathbuilder are covered in **Module 3: From the Diagram to Paths – Explain and Apply**.

> **What comes next?**
>
> In the next unit, **M2U0A: Activation: Preparing your working environment with Protégé**, you will prepare Protégé Desktop or WebProtégé for the practical activities.
>
> In the following unit, **M2U1: Methods and workflows of semantic modelling**, you will learn about different approaches to ontology development and how a systematic, iterative modelling workflow can support the development of a domain ontology based on CIDOC CRM.

---

## Bibliography

(Schiemann, 2024) Schiemann, B., Oischinger, M., Görz, G., Hohmann, G., Merges, J., Fichtner, M., & Scholz, M. (n.d.). Erlangen CRM OWL. University of Erlangen-Nuremberg, Department of Computer Science, Chair of Artificial Intelligence. Retrieved 27 August 2026, from https://erlangen-crm.org/current-version

(Stanford, 2026a) Stanford Center for Biomedical Informatics Research. (2026a). Protégé. Retrieved 15 October 2026, from https://protege.stanford.edu/

## Editorial Notes

- The schedule is designed for a total of 90 minutes and can be adjusted depending on the scope of the practical exercise.




---

## Preparing to work with Protégé

**DEVELOPING AND IMPLEMENTING A DATA MODEL USING AN EXAMPLE** 

Module 2 (M2): **Modelling with CIDOC CRM – Understand and Apply**

Activation Unit (U0A): **Preparing to work with Protégé**  

**Duration:** ~ 15 min.

**Learning Objectives:**

Participants will be able to...

- name software used for creating ontologies. (LO-ID SODa\_03\_007\_0809)
- apply software used for creating ontologies. (LO-ID SODa\_03\_007\_0840)
- analyse their own experience with software used for creating ontologies. (LO-ID SODa\_03\_007\_0857)

---

### Objective

Before you start working with Protégé, let us establish our starting point.

Some of you may already have experience with ontology editors or Protégé, while others may be using them for the first time. 

You may also be working with either **Protégé Desktop** or **WebProtégé**.

This short activation helps you to...

- reflect on any previous experience you may have with Protégé, 
- decide if you will use **Protégé Desktop** or **WebProtégé**,
- **make sure that your working environment is ready for the practical activities in this module**.

No previous experience with Protégé is required.

---

### Activation – Setting Up Protégé

**Format:**  Individual setup

**Materials:** Computer with internet access

**Time:** ~ 10 min.   

**Question: Which statement best describes your previous experience with Protégé or other ontology editors?**

- You have **not used** Protégé before.
- You have **explored** Protégé, but have not created or edited an ontology yourself.
- You have **actively used** Protégé to create or edit an ontology.
- You **regularly use** Protégé or another ontology editor.

**Reflection**

- If ontology editors are new to you, consider which tasks they could help you with.
- If you have previous experience, think about which tasks you have already performed and which functions you would like to explore further.

---

#### Step 1: Set Up Your Protégé Working Environment

> For the practical modelling activities in this module, you need either:
>
> - [**Protégé Desktop**](https://protege.stanford.edu/software/#desktop-protege), or
> - [**WebProtégé**](https://protege.stanford.edu/software/#web-protege).
>
> Both are available via the [**official Protégé website**](https://protege.stanford.edu/). (Stanford, 2026a)
>
> Choose the working environment you want to use and make sure it is ready for the following activities.

Follow the installation or registration instructions on the [**official Protégé website**](https://protege.stanford.edu/).

---

#### Step 2: Check Your Protégé Working Environment

Make sure that your chosen ontology editor is ready to use.

> If you are using **Protégé Desktop** (Stanford, 2026b):
>
> - Check that you have downloaded and installed Protégé Desktop.
> - Start the application.
> - Check that you can access the ontology editing environment.

> If you are using **WebProtégé** (Stanford, 2026b):
>
> - Open WebProtégé in your browser.
> - Check that you have a user account and can sign in successfully.
> - Check that you can access the ontology editing environment.

---

### Outcome

At the end of this unit, you have prepared your **working environment for practical modelling with Protégé**.

> **What will you take away from this unit?**
>
> You have:
>
> - selected **Protégé Desktop or WebProtégé** as your working environment,
> - installed the required application or set up a user account, and
> - checked that you can access the ontology editor.
>
> The technical prerequisites for further practical work with ontologies in Module 2 are now in place.

---

### Outlook

Next, you will learn about methods and workflows for ontology development. You will then become familiar with the basic functions of the ontology editor Protégé. Using an OWL implementation of CIDOC CRM, you will explore the structure of an existing ontology and learn how to add selected ontology elements.

This knowledge provides the basis for the practical modelling exercise later in Module 2 (**M2: Modelling with CIDOC CRM – Understand and Apply**).

> **What comes next?**
>
> In the next unit, **M2U1: Methods and Workflows of Semantic Modelling**, you will learn about different approaches to ontology development and how a systematic, iterative workflow can support semantic modelling.
>
> In the following unit, **M2U2: Introduction to Protégé**, you will learn how to open an existing OWL ontology, explore its classes and properties, and create a **domain-specific subclass**.

---

### Bibliography

(Stanford, 2026a) Stanford Center for Biomedical Informatics Research. (2026a). Protégé. Retrieved 15 October 2026, from https://protege.stanford.edu/

(Stanford, 2026b) Stanford Center for Biomedical Informatics Research. (2026b). Software Protégé. Retrieved 15 October 2026, from https://protege.stanford.edu/software/


---

## Methods and Workflows of Semantic Modelling

**DEVELOPING AND IMPLEMENTING A DATA MODEL USING AN EXAMPLE** 

Module 2 (M2): **Modelling with CIDOC CRM – Understand and Apply**

Unit 1 (U1): **Methods and Workflows of Semantic Modelling**  

**Duration:** ~ 5 min.

**Learning Objectives:**

Participants will be able to...

- name methods to develope ontologies. (LO-ID 03\_007\_0784)
- explain methods for developing ontologies. (LO-ID SODa\_03\_007\_0839)
- name a workflow for semantic modelling as data documentation. (LO-ID SODa\_03\_001\_0626)
- explain a workflow for semantic modelling as data documentation. (LO-ID SODa\_03\_001\_0853)
- name methods for modelling a domain ontology using the CIDOC CRM reference model. (LO-ID SODa\_03\_007\_0784a)
- explain methods for modelling a domain ontology using the CIDOC CRM reference model. (LO-ID SODa\_03\_007\_0785a)

---

### Methods and Workflows of Semantic Modelling

Developing a domain ontology typically follows a methodological, multi-stage, and iterative approach. It involves more than simply translating domain-specific terms into ontology classes.

This includes **identifying central terms and definitions (known as “ontology capture”)** (Uschold & King, 1995, p. 3), **structuring concepts into classes and properties or relations**, and **continuously reviewing and revising the domain model for consistency and usability** (Gruber, 1993).

In **Module 1 (M1): From the Collection via Modelling Decisions to the Diagram – Understand and Explain**, you developed a conceptual model sketch and explored possible mappings to CIDOC CRM. These initial modelling decisions will now be reviewed, refined, and gradually formalised.

Practical ontology development integrates both **domain knowledge** and **application requirements**, gradually transforming them into a formally usable knowledge structure.

> **Semantic modelling is an iterative process**
>
> - Semantic modelling combines **domain knowledge, application requirements, ontology definitions, and explicit modelling decisions**.
> - A model is developed and refined through repeated steps of analysis, implementation, and review rather than in a strictly linear sequence.
> - The aim is not simply to create classes and properties, but to represent the intended meaning **consistently and transparently**.

---

### Approaches and Methods for Ontology Development

Ontologies are often developed using a combination of different modelling approaches (Noy & McGuiness, 2001, p. 4 ff.):

**Bottom-up modelling:** 

Start with existing data, examples, and domain terminology. Identify relevant concepts and relationships and gradually organise them into a model. Classes (entities) and properties (properties) are gradually identified and derived from existing data or example objects. 

**Top-down modelling:** Start with an established ontology or conceptual framework. Examine how its classes and properties can represent the intended domain knowledge. A reference model, such as CIDOC CRM, provides the starting point for developing a domain-specific specialisation.

**Competency questions:** Formulate questions that the resulting model should help to answer. These questions clarify the intended scope and requirements of the ontology. Typical analytical and research questions are formulated to guide the modelling process, for example: *“Which games have characteristic X?”*

**Iterative prototyping:** A small part of the model is developed, reviewed, and progressively refined with regard to consistency, extensibility, and its ability to support relevant queries.

These approaches serve different purposes and are not mutually exclusive.

**In this tutorial, you combine a bottom-up analysis of the computer game example with a top-down alignment to CIDOC CRM. We refine selected modelling decisions iteratively while implementing them in Protégé.**

---

### The Practical Modelling Workflow

The following workflow guides the practical exercise in this module:

**Review the conceptual model:** Select relevant concepts and relationships from your model sketch. 

↓

**Clarify their meaning:** Define what each selected element represents in the domain.

↓

**Examine CIDOC CRM:** Identify suitable classes and properties and consult their scope notes.

↓

**Make modelling decisions:** Decide which existing ontology elements can be reused and whether extensions are necessary.

↓

**Implement the model:** Represent selected decisions in Protégé.

↓

**Review and document:** Check the resulting structure, record your reasoning, and revise the model where needed.

The workflow is iterative. If a proposed class or relationship does not adequately express the intended meaning, return to the relevant earlier step and reconsider your decision.

---

### Modelling Strategy

When developing a domain ontology based on an existing reference ontology, you need to decide **which existing ontology elements can be reused and where domain-specific extensions are needed**.

Possible strategies include:

- **reusing** existing CIDOC CRM classes (entities) and properties (properties),
- creating domain-specific **subclasses (entities)**,
- defining new domain-specific **properties (properties)**, or
- using a **combination** of these approaches.

> **Our strategy in this tutorial**
>
> In this tutorial, you follow a **lightweight extension strategy** based on CIDOC CRM.
>
> - **Reuse existing CIDOC CRM classes and properties** wherever possible.
> - **Create domain-specific subclasses** to represent concepts from the computer games domain that require further specialisation.
> - **Do not introduce new properties.** Relationships are modelled using existing CIDOC CRM properties.
> - **Check the scope notes** to ensure that new subclasses are placed under appropriate CIDOC CRM classes.
> - **Document modelling decisions** to make the resulting ontology understandable and reusable.

> **Example**
>
> - **Domain concept:** *Game Genre* → create a domain-specific subclass of an appropriate CIDOC CRM class.
> - **Relationship:** *has type* → reuse an appropriate CIDOC CRM property, such as **P2 has type**, rather than creating a more specific property such as *is designed according to*, provided that the meaning of P2 adequately represents the intended relationship.
>
> **The guiding principle: Extend CIDOC CRM through subclasses while preserving its existing property structure.**
> 
> This deliberately restricted approach keeps the practical exercise manageable and allows us to focus on class hierarchies, semantic meaning, and the reuse of an established reference ontology.

**Note on naming domain-specific classes:**

When extending CIDOC CRM, it is useful to **retain the CIDOC CRM class identifier in the name of a domain-specific subclass**, for example, `E73_Computer_Game` or `E35_Game_Title`. This makes the relationship to the corresponding CIDOC CRM class visible and helps make modelling decisions easier to trace.

However, including the CIDOC CRM identifier in the class name does not replace the **formal subclass relationship** expressed through `rdfs:subClassOf`.

When publishing a domain ontology, classes are also uniquely identified using a **dedicated namespace**. An example is provided by the [MEGA Game Characteristics Domain Ontology](https://games.m-e-g-a.org/ontology/game_characteristics/1.0/Game_characteristics_v1.0.3.rdf).

---

### Outlook

> **What's next?**
>
> In the following unit, **M2U2: Introduction to Protégé**, you will become familiar with Protégé as an ontology editor. You will then apply the methods introduced here in the practical modelling exercise.

---

### Bibliography

(Gruber, 1993) Gruber, T. R. (1993). A Translation Approach to Portable Ontology Specifications. Knowledge Acquisition, 5(2), 199–220.

(Noy & McGuiness, 2001) Noy, N. F., & McGuinness, D. L. (2001). Ontology Development 101: A Guide to Creating Your First Ontology. Stanford Knowledge Systems Laboratory.

(Uschold & King, 1995) Uschold, M., & King, M. (1995). Towards an Methodology for Building Ontologies. Presented at Workshop on Basic Ontological Issues in Knowledge Sharing held in conjunction with IJCAI. The University of Edinburgh.


---

## Introduction to Protégé

**DEVELOPING AND IMPLEMENTING A DATA MODEL USING AN EXAMPLE** 

Module 2 (M2): **Modelling with CIDOC CRM – Understand and Apply**

Unit 2 (U2): **Introduction to Protégé**  

**Duration:** ~ 10 min.

**Learning Objectives:**

Participants will be able to...

- name software used for creating ontologies. (LO-ID SODa\_03\_007\_0809)
- explain software used for creating ontologies. (LO-ID SODa\_03\_007\_0810)
- name Erlangen CRM / OWL as the OWL implementation of the CIDOC CRM reference model.(LO-ID SODa\_03\_007\_0841)
- apply software used for creating ontologies. (LO-ID SODa\_03\_007\_0840)
- name methods for modelling a domain ontology using the CIDOC CRM reference model. (LO-ID SODa\_03\_007\_0784a)
- explain methods for modelling a domain ontology using the CIDOC CRM reference model. (LO-ID SODa\_03\_007\_0785a)

---

### Protégé – OWL Ontology Editor

In Module 1, you developed a conceptual model sketch and explored possible mappings to CIDOC CRM.

In Module 2, you review these modelling decisions and transform selected parts of your model into a machine-readable form.

For this purpose, you use **Protégé** (Stanford, 2026a) to explore an existing OWL ontology, examine its class and property structure, and create selected domain-specific subclasses.

The practical demonstration uses **Protégé Desktop**. Some steps may differ if you work with WebProtégé.

> **What is Protégé?**
>
> Protégé is a **free, open-source ontology editor** for creating, editing, and managing ontologies.
>
> Protégé supports the **OWL 2 Web Ontology Language** (Sack, 2009) and provides a graphical environment for developing formal, machine-readable ontology structures (Stanford, 2026a).
>
> Protégé is available in two versions (Stanford, 2026b):
>
> - as a desktop application ([**Protégé Desktop**](https://protege.stanford.edu/software/#desktop-protege)), and
> - as a web-based editor ([**WebProtégé**](https://protege.stanford.edu/software/#web-protege)).

---

### Protégé in this Tutorial

In this tutorial, **CIDOC CRM [Version 7.1.3, February 2024](https://cidoc-crm.org/Version/version-7.1.3)** (CIDOC, 2024a) is the **reference ontology** for semantic modelling. Its definitions and scope notes help you examine the meaning of classes and properties and justify your modelling decisions in terms of the domain.

For the practical work in Protégé, you use **[Erlangen CRM / OWL](https://erlangen-crm.org/current-version)** (Schiemann, 2024), an OWL implementation of CIDOC CRM.

Following the modelling strategy introduced in M2U1, you will:

- **explore existing classes and properties** in the ontology,
- **reuse CIDOC CRM properties** to represent relationships,
- **create domain-specific subclasses** where further specialisation is required, and
- **document the modelling decisions** behind these extensions.

No new properties are introduced in this tutorial.

The following video demonstrates the basic steps for exploring an existing ontology and creating a subclass in Protégé.

**Further Resources**

Further information and guidance are available on the [**official Protégé website**](https://protege.stanford.edu/) (Stanford, 2026a):

- [**Protégé Documentation**](https://protege.stanford.edu/support/#documentation) (Stanford, 2026c)
- [**Protégé Wiki**](https://protegewiki.stanford.edu/wiki/Main_Page) (Stanford, 2022)

---

## Video Demonstration

The video introduces four basic steps in Protégé:

- **Start:** Launch your Protégé working environment.
- **Open:** Load an existing OWL ontology, for example, Erlangen CRM 240920 based on CIDOC CRM 7.1.3. Erlangen CRM / OWL is available at [https://erlangen-crm.org/current-version](https://erlangen-crm.org/current-version).
- **Explore:** Examine the class hierarchy and ontology elements.
- **Extend:** Add domain-specific subclasses to the existing ontology structure.

While watching, pay attention to how the editor distinguishes existing ontology elements from newly created classes.

**Watch the workflow: Load → Explore → Extend**

!?[Video Demonstration: Getting Started with Protégé](../WissKIBits_Modul2/assets/Short_Protege_Intro.mp4)

---

### Outlook

In this unit, you have become familiar with the ontology editor Protégé and learned how to open an existing OWL ontology, explore its structure, and create a domain-specific subclass.

You will now apply this knowledge to the conceptual model sketch from Module 1. You will review selected modelling decisions using the CIDOC CRM scope notes and implement them formally in Protégé.

> **What comes next?**
>
> In the next unit, **M2UE: Semantic modelling with CIDOC CRM**, you will work with Protégé and create subclasses.
>
> You will select suitable CIDOC CRM classes and properties, add domain-specific ontology elements where needed, and model their relationships.
>
> You will justify and document your modelling decisions and transform selected parts of your conceptual model sketch into a **machine-readable ontology structure in OWL**.

---

### Bibliography

(CIDOC, 2024a) CIDOC CRM Special Interest Group. (2024a). Definition of the CIDOC Conceptual Reference Model: Version 7.1.3. Retrieved 15 October 2026, from https://cidoc-crm.org/Version/version-7.1.3

(Sack, 2009) Sack, H. (2009). OWL 2 [Video recording]. Hasso Plattner Institut (HPI). Retrieved 15 October 2026, from https://av.tib.eu/media/11276

(Schiemann, 2024) Schiemann, B., Oischinger, M., Götz, G., Merges, J., Fichtner, M., & Scholz, M. (n.d.). Erlangen CRM / OWL. Retrieved 15 October 2026, from https://erlangen-crm.org/

(Stanford, 2026a) Stanford Center for Biomedical Informatics Research. (2026a). Protégé. Retrieved 15 October 2026, from https://protege.stanford.edu/

(Stanford, 2026b) Stanford Center for Biomedical Informatics Research. (2026b). Software Protégé. Retrieved 15 October 2026, from https://protege.stanford.edu/software/

(Stanford, 2026c) Stanford Center for Biomedical Informatics Research. (2026c). Protégé Documentation. Retrieved 15 October 2026, from https://protege.stanford.edu/support/#documentation

(Stanford, 2022) Stanford Center for Biomedical Informatics Research. (2022). Protégé Wiki. Retrieved 15 October 2026, from https://protegewiki.stanford.edu/wiki/Main_Page


---

## Semantic Modelling with CIDOC CRM

**DEVELOPING AND IMPLEMENTING A DATA MODEL USING AN EXAMPLE** 

Module 2 (M2): **Modelling with CIDOC CRM – Understand and Apply**

Unit Exercise (UE): **Semantic Modelling with CIDOC CRM**  

**Duration:** ~ 50 min.

**Learning Objectives:**

Participants will be able to...

- apply ontologies to describe resources. (LO-ID 03\_007\_0780)
- apply methods for developing ontologies. (LO-ID SODa\_03\_007\_0854)
- apply a workflow for semantic modelling as data documentation. (LO-ID SODa\_03\_001\_0627)
- apply methods for modelling a domain ontology using the CIDOC CRM reference model under guidance. (LO-ID SODa\_03\_007\_0786a)
- apply software used for creating ontologies. (LO-ID SODa_03_007_0840)
- apply Erlangen CRM / OWL as an OWL implementation of the CIDOC CRM reference model. (LO-ID SODa_03_007_0855)
- apply the Scope Notes of the CIDOC CRM reference model to describe resources. (LO-ID SODa\_03\_007\_0780a)

---

### Objective and Scenario

In this exercise, you will continue working with the **conceptual model sketch** developed in Module 1. Starting from this sketch, you will gradually transform selected elements into a **formal ontology structure**.

Using **“The Legend of Zelda: A Link to the Past”** as an example, you will review selected mappings to CIDOC CRM and implement a small section of the domain model in Protégé.

You will examine relevant classes and properties, consult their scope notes, and decide whether the existing ontology elements are sufficient or whether domain-specific extensions are required.

Your goal is to **formally represent and document a small section of the model in OWL**, not to develop a complete ontology for the computer games domain.

---

### Starting Point

Return to the conceptual model sketch and the initial mappings to CIDOC CRM that you developed in Module 1.

![Conceptual Mind Map](../WissKIBits_Modul2/assets/mindmap_en.png)

> **Figure:** The graphic shows the conceptual model sketch of a section of the example domain.

In this exercise, you will examine how selected elements from the sketch can be represented in an OWL ontology.

Keep your previous modelling decisions available so that you can compare them with the formal structure you develop in Protégé.

---

### Suggested Solution

The following example illustrates **one possible mapping** of selected concepts and relationships from the computer games domain to CIDOC CRM.

Compare this proposal with your own modelling decisions. Pay particular attention to the selected classes, the relationships between them, and possible differences in the interpretation of the domain concepts.

![Formalisation with CIDOC CRM](../WissKIBits_Modul2/assets/Mindmap.png)

> **Figure:** The graphic shows the mapping to higher-level CIDOC CRM classes and the statements describing the domain.

The example provides a basis for comparison and discussion. It is not the only valid modelling solution.

---

### From the Conceptual Model to a Formal Ontology

Consider the following statements from the conceptual model:

> Computer game → **has title** → Game title
>
> Computer game → **has type** → Genre
>
> Computer game → **has type** → Platform type

To represent these statements formally, you need to distinguish between three levels:

| Level | Example |
|---|---|
| Domain statement | Computer game has title |
| CIDOC CRM mapping / Semantic model | E73 Information Object – P102 has title – E35 Title |
| Formal OWL ontology structure | Domain-specific extensions represented in OWL |

The important point is that these levels serve different purposes.

The **domain statement** expresses what you want to say about the research object.

The **CIDOC CRM mapping** identifies existing ontology elements that may represent the intended meaning.

The **formal OWL ontology structure** provides a machine-readable representation of the selected modelling decision.

These levels are related, but they are not interchangeable.

---

### Exercise – Implementing the Model in Protégé

**Format:** Individual work

**Materials:** Computer with Protégé Desktop or WebProtégé, provided Erlangen CRM OWL file, model sketch from Module 1

**Time:** approx. 45 min.

**Task: Formalise a section of the domain model in Protégé**

**Prerequisite:**

To work with Protégé (Stanford, 2026b), you need either:

- the desktop application ([**Protégé Desktop**](https://protege.stanford.edu/software/#desktop-protege)) installed, or
- a user account for the web-based editor ([**WebProtégé**](https://protege.stanford.edu/software/#web-protege)).

Both are available via the [**official Protégé website**](https://protege.stanford.edu/) (Stanford, 2026a).

---

**Step 1: Load Erlangen CRM**

Open your Protégé working environment and load the provided OWL implementation of CIDOC CRM:

[**Erlangen CRM / OWL**](https://erlangen-crm.org/ontology/ecrm/ecrm_240307.owl): https://erlangen-crm.org/ontology/ecrm/ecrm_240307.owl (Schiemann, 2024)

> **Note:** Follow the steps shown in M2U2 and the corresponding video:

!?[Video Demonstration: Getting Started with Protégé](../WissKIBits_Modul2/assets/Short_Protege_Intro.mp4)

> **Video:** The video demonstrates the first steps in Protégé and shows how to load Erlangen CRM / OWL.

---

**Step 2: Explore Relevant CIDOC CRM Classes**

Locate the following classes in the class hierarchy:

- **E41 Appellation**
- **E35 Title**
- **E55 Type**
- **E73 Information Object**

For each class, examine:

- its position in the class hierarchy,
- its superclasses and subclasses,
- its description and annotations, and
- the information provided in its scope note.

> **Note:**
>
> Pay particular attention to **E41 Appellation** and **E35 Title**.
>
> **E35 Title** is a subclass of **E41 Appellation**.
>
> The class hierarchy therefore shows how a more specific concept can be placed within a more general conceptual structure.

---

**Step 3: Compare and Document Concepts**

Now return to your conceptual model and the initial semantic mappings.

Consider the following possible mappings:

| Domain concept | Possible CIDOC CRM class | Justification based on the scope note | Open question |
|---|---|---|---|
| Game title | E35 Title | The term refers to a title used to identify the game. | Which entity is the title assigned to? |
| Your own concept | Your proposed class | Your justification | Remaining uncertainties |
| Game platform type | E55 Type | A classification indicating the platform type. | What exactly is being classified? |
| Game genre | E55 Type | A classification of the game, for example, as action-adventure. | Which entity is being classified? |

Review your proposed mappings using the relevant CIDOC CRM scope notes.

Ask yourself:

- Does the class definition match the intended meaning of your domain concept?
- What supports your mapping, and are alternative mappings possible?

> **Remember:** Whether a class is suitable depends on its **meaning within the reference model**, not simply on similar names.

---

**Step 4: Create Domain-Specific Subclasses**

Following the lightweight extension strategy introduced in M2U1, you will now create domain-specific subclasses in Protégé.

**Example:** Domain-specific subclasses

```text
E73 Information Object
└── Computer_Game

E35 Title
└── Game_Title

E55 Type
├── Game_Genre_Type
└── Game_Platform_Type
```

**Example:** Reusing CIDOC CRM properties

To express relationships between these concepts, use existing CIDOC CRM properties:

- **P102 has title** – connects a computer game with its title.
- **P2 has type** – connects a computer game with a genre or platform classification.

Briefly document your reasoning for the mappings, as illustrated in the following table.

| Source class | Property | Target class | Intended statement |
|---|---|---|---|
| Computer_Game | P102 has title | Game_Title | A computer game has a title. |
| Computer_Game | P2 has type | Game_Genre_Type | A computer game is assigned to a genre type. |
| Computer_Game | P2 has type | Game_Platform_Type | A computer game is assigned to a platform type. |

> **Remember:** In this tutorial, you **extend CIDOC CRM by creating subclasses only**. You reuse existing CIDOC CRM properties and do not introduce new properties.

---

**Step 5: Review the Model**

Examine the ontology structure you have created in Protégé.

**Check whether**

- the selected classes express the intended domain concepts,
- the domain-specific subclasses are placed under appropriate superclasses,
- the reused properties correspond to the intended relationships,
- unnecessary extensions have been avoided, and
- unresolved modelling questions have been documented.

Compare the formalised model section with your original conceptual model sketch.

Revise the ontology where needed.

---

**Step 6: Document and Save the Model**

Document the modelling decisions you made during the exercise.

| Question | Answer |
|---|---|
| Which domain term are you modelling? | |
| Which CIDOC CRM class or property are you using? | |
| What meaning do you want to express? | |
| What does the scope note say about it? | |
| Why do you consider the mapping appropriate? | |

For each domain-specific extension, record its intended meaning, its relationship to CIDOC CRM, and the reason for introducing it.

> **The aim is not to find a single “correct” solution.** What matters is that the modelling decision is understandable from a domain perspective and compatible with the reference model being used.
>
> Save your ontology in OWL format and make sure that you can reopen the file.
>
> **Expected outcome:** A small, documented OWL model section based on CIDOC CRM, prepared for further use in Module 3.

---

### Sample Solution

The following example illustrates **one possible implementation** of selected concepts and relationships from the **computer games domain based on CIDOC CRM**.

[**Game Characteristics Domain Ontology – RDF**](https://games.m-e-g-a.org/ontology/game_characteristics/1.0/Game_characteristics_v1.0.3.rdf)

Compare your own model with the sample solution **only after completing the task**.

Pay particular attention to:

- the placement of domain-specific classes,
- the reuse of CIDOC CRM properties, and
- possible differences from your own modelling decisions.

The example is intended to support reflection. It is not necessarily the only valid modelling solution.

---

### Outcome

At the end of this exercise, you have created a small, formally implemented section of the **computer games domain model**.

You have:

- created **domain-specific subclasses** of CIDOC CRM,
- reused **CIDOC CRM properties** to describe relationships,
- justified your modelling decisions using **CIDOC CRM scope notes**, and
- saved your extended ontology as an **OWL file**.

The result is a **partial model**, not a complete ontology of the computer games domain. It shows how a conceptual model sketch can be developed into a machine-readable ontology structure.

---

### Outlook

> **What comes next?**
>
> In Module 3, you will visualise selected parts of your ontology, prepare them for transformation, and use the resulting structures to configure **semantic paths and path groups in the WissKI Pathbuilder**.

---

### Bibliography

(Schiemann, 2024) Schiemann, B., Oischinger, M., Götz, G., Merges, J., Fichtner, M., & Scholz, M. (n.d.). Erlangen CRM / OWL. Retrieved 15 October 2026, from https://erlangen-crm.org/

(Stanford, 2026a) Stanford Center for Biomedical Informatics Research. (2026a). Protégé. Retrieved 15 October 2026, from https://protege.stanford.edu/

(Stanford, 2026b) Stanford Center for Biomedical Informatics Research. (2026b). Software Protégé. Retrieved 15 October 2026, from https://protege.stanford.edu/software/

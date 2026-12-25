# Terminology

> Preferred terms, banned terms, and the glossary for everything written in the name of projectious.work.


This page decides which word to use. [Writing the brand](/docs/#writing-the-brand)
covers voice, case, punctuation, and numerals. The rules apply to product copy,
documentation, slides, email, and release notes, whether a person or an agent
writes them.

They do not apply to quotations, code, identifiers, URLs, and registered names.
There, keep the original spelling.

## Preferred terms

<!-- generated:preferred -->

| Write | Not | Reason |
| --- | --- | --- |
| **projectious.work** | *Projectious.work*, *PROJECTIOUS.WORK*, *Projectious*, *PROJECTIOUS* | The name is always lowercase, also at the start of a sentence, and the dot is part of it. |
| **aibox** | *AIBox*, *AiBox*, *Aibox*, *AIBOX*, *AI Box*, *AI box* | Product names keep the exact spelling of the project that owns them. |
| **processkit** | *ProcessKit*, *Processkit*, *Process Kit*, *process kit* | Product names keep the exact spelling of the project that owns them. |
| **KubeClaw** | *Kubeclaw*, *kubeClaw*, *KubeCLAW*, *Kube Claw* | Product names keep the exact spelling of the project that owns them. |
| **Cloud · Agile · Agentic AI** | *Cloud & Agile & Agentic AI*, *Cloud, Agile & Agentic AI*, *Cloud, Agile, and Agentic AI*, *Cloud, Agile and Agentic AI*, *Cloud \| Agile \| Agentic AI*, *Cloud / Agile / Agentic AI* | The three practices are proper nouns, in this order, joined with a middle dot and never an ampersand. |
| **agent-first** | *AI-powered*, *AI powered*, *AI-driven*, *AI driven*, *AI-enabled*, *AI-first* | It says how the work is organised. "AI-powered" and its variants only say that a model is somewhere inside. |
| **agent-first** | *Agent-First*, *Agent First* | Sentence case. It is a normal adjective, not a title or a product name. |
| **agent** | *AI assistant*, *virtual assistant*, *digital worker*, *digital employee*, *AI coworker* | One word for one concept. The alternatives describe a person or a chat window, not software that carries out a task. |
| **use** | *leverage*, *leverages*, *leveraging*, *utilize*, *utilizes*, *utilise*, *utilises* | Plain words first. |
| **provider-independent** | *vendor-agnostic*, *provider-agnostic*, *vendor agnostic*, *provider agnostic*, *vendor-neutral* | One term for this conviction, so readers recognise it wherever it appears. |

<!-- /generated:preferred -->

## Banned terms

These words fail for one of four reasons: they are hype, they claim something
inaccurate, they create a legal or trademark risk, or they miss the tone.

<!-- generated:banned -->

| Never write | Why | Instead |
| --- | --- | --- |
| *revolutionize*, *revolutionizes*, *revolutionizing*, *revolutionise*, *revolutionises*, *revolutionary* | Hype. It announces importance and shows none. | Say what changed for the reader, with the number if there is one. |
| *game-changer*, *game changer*, *game-changing*, *game changing* | Hype. It announces importance and shows none. | Name the change. |
| *unleash*, *unleashes*, *unleashing*, *supercharge*, *supercharges*, *supercharging* | Hype. It gushes about AI, which this brand treats as a normal part of good work. | Name what the reader can now do. |
| *cutting-edge*, *cutting edge*, *bleeding-edge*, *next-generation*, *next-gen*, *state-of-the-art*, *world-class*, *best-in-class* | Hype. It ranks the work without saying what it was compared with. | State the property that is new, or the measured comparison. |
| *seamless*, *seamlessly*, *effortless*, *effortlessly*, *frictionless* | Hype. Every integration has seams. Technical readers know it and stop trusting the text. | Say which step the reader no longer has to do. |
| *AI magic*, *magically*, *like magic* | Inaccuracy. It hides how the system works, and this brand explains how. | Describe the mechanism in one sentence. |
| *fully autonomous*, *fully automated by AI*, *human-free*, *no humans needed*, *replaces your team*, *replace your team* | Inaccuracy. People stay accountable for agents' work. The mission is to augment people, not to remove them. | Say what the agent does alone and what a person approves. |
| *production-ready*, *production ready*, *enterprise-grade*, *enterprise-ready*, *battle-tested* | Inaccuracy. It claims a maturity that the project's status has to prove. | Use the project's status label and name its limits. Exception: The project that owns the claim publishes the evidence for it. |
| *hallucination-free*, *never hallucinates*, *100% accurate*, *100% secure*, *error-free* | Legal risk. Nobody can guarantee it, and a guarantee in public copy can be held against the company. | State the measured result, how it was measured, and when. |
| *official partner*, *officially endorsed by*, *certified partner*, *in partnership with* | Legal risk. It claims a legal relationship. The trademark terms forbid the same claim about projectious.work. | Say what is true, for example "works with" and the product's name. Exception: A signed agreement exists and allows the wording. |
| *rockstar*, *ninja*, *10x engineer*, *10x developer* | Tone. It flatters a stereotype. The voice is humanistic and speaks to the reader's situation. | Name the role or the skill. |
| *human capital*, *human resources*, *headcount savings* | Tone. People are not resources. The point of better systems is better work for them. | Say people, or name the role. |

<!-- /generated:banned -->

## Glossary

Use each of these terms for this meaning only. A product specification may add
its own terms to its Ubiquitous Language, but it does not redefine these.

<!-- generated:glossary -->

| Term | Definition |
| --- | --- |
| **agent** | Software that uses a language model to plan and carry out a task with tools, within limits a person set. |
| **Agentic AI** | The practice of designing and running systems in which agents carry out work. One of the three practices. |
| **agent-first** | Work arranged so that agents take the first pass and people set the goals, the limits, and the approval. |
| **Agile** | The practice of delivering in short cycles and correcting course from evidence. One of the three practices. |
| **Cloud** | The practice of building and running infrastructure as versioned, repeatable code. One of the three practices. |
| **appearance** | One of the three measured colour contexts of the design system. They are light, navy, and deep. |
| **brand contract** | The versioned set of rules and values in this repository that every projectious.work surface follows. |
| **lockup** | A fixed arrangement of the brand mark and the wordmark. |
| **provider-independent** | Able to change the model, cloud, or tool vendor without redesigning the work around it. |
| **scale** | Twelve ordered steps of one colour, in which each step has a fixed role. |
| **status label** | The visible text that states a project's maturity, such as "Working prototype". |
| **token** | A named design value, such as a colour or a spacing step, that is exported for use in code. Not a language-model token. |

<!-- /generated:glossary -->

## Check a draft

The same data is in the `terminology` block of `src/data/brand.yaml` and in the
[brand manifest](/downloads/brand-manifest.json). The
[brand MCP server](/docs/ai/#brand-mcp-server) offers two tools for it:
`brand_lookup_term` explains one term, and `brand_check_text` returns every
replaced or banned term it finds in a draft, with the position, the reason, and
the replacement.

A finding is a prompt to look again, not a verdict. The check knows words, not
meaning, so a quotation or an exception from the table can stay.

## Propose a change

Open an issue in the
[brand repository](https://github.com/projectious-work/brand/issues) with the
term, the reason, and what to write instead. Change the `terminology` block,
run `uv run --script scripts/build_terminology.py`, and record the change in the
changelog. Adding or removing a term is a minor release.


---
Source: https://projectious-work.github.io/brand/v4.2.0/docs/terminology/index.md

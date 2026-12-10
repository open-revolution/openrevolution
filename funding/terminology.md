---
title: "Terminology: models, building blocks and the digital good ecosystem"
description: "The words we use when designing funding models for digital goods: business model, building block, constraint, type, feature and outcome, and the components of the ecosystem around a digital good."
authors: [rufus-pollock, theo-cox]
---

When discussing what we are doing, especially the design of "models", it helps to have a clear set of terminology so that we and others don't get confused (for example: what is a model?). This page is that set. It belongs to the handbook [How to fund your information good](/handbook).

This is a guide for **designers** of **business models** for **digital goods**. It shows how business models are composed of building **blocks** which can be assembled under **constraints** to make a limited number of business model **types**. Learning these types -- and the list of blocks and the rules for assembly -- allow you to rapidly design business models that are **successful** for your chosen **outcomes**.

## How the pieces fit together

<figure class="or-diagram" id="diagram-framework" style="margin: 1.5rem 0">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 596" width="100%" role="img" aria-label="How the pieces fit together" font-size="15" style="font-family: inherit; max-width: 480px; min-width: 0; height: auto">
<defs><marker id="arrow-framework" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M1,1 L9,5 L1,9" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>
<rect x="150" y="14" width="180" height="44" rx="3" fill="var(--or-diagram-fill, none)" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5"/>
<text x="240.0" y="41.0" fill="var(--or-ink, #1c1b19)" font-weight="700" text-anchor="middle">Business model</text>
<path d="M240,58 V100" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-framework)"/>
<text x="250" y="84" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">decompose into</text>
<rect x="150" y="102" width="180" height="44" rx="3" fill="var(--or-diagram-fill, none)" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5"/>
<text x="240.0" y="129.0" fill="var(--or-ink, #1c1b19)" font-weight="700" text-anchor="middle">Building blocks</text>
<rect x="8" y="156" width="152" height="34" rx="3" fill="var(--or-diagram-fill, none)" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5"/>
<text x="84.0" y="178.0" fill="var(--or-muted, #77736a)" font-size="14" text-anchor="middle">Revenue model</text>
<rect x="164" y="156" width="152" height="34" rx="3" fill="var(--or-diagram-fill, none)" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5"/>
<text x="240.0" y="178.0" fill="var(--or-muted, #77736a)" font-size="14" text-anchor="middle">Legal structure</text>
<rect x="320" y="156" width="152" height="34" rx="3" fill="var(--or-diagram-fill, none)" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5"/>
<text x="396.0" y="178.0" fill="var(--or-muted, #77736a)" font-size="14" text-anchor="middle">Supplier remuneration</text>
<path d="M240,190 V250" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-framework)"/>
<text x="250" y="216" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">assemble according to</text>
<text x="250" y="234" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">constraints</text>
<rect x="150" y="252" width="180" height="44" rx="3" fill="var(--or-diagram-fill, none)" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5"/>
<text x="240.0" y="279.0" fill="var(--or-ink, #1c1b19)" font-weight="700" text-anchor="middle">Types</text>
<path d="M240,296 V338" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-framework)"/>
<text x="250" y="322" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">fill in the details</text>
<rect x="150" y="340" width="180" height="44" rx="3" fill="var(--or-diagram-fill, none)" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-dasharray='4 4'/>
<text x="240.0" y="367.0" fill="var(--or-ink, #1c1b19)" font-weight="700" text-anchor="middle">Detailed model</text>
<path d="M330,274 H372 V426 H332" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-framework)"/>
<text x="382" y="352" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">evaluate</text>
<text x="382" y="370" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">against</text>
<rect x="150" y="404" width="180" height="44" rx="3" fill="var(--or-diagram-fill, none)" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5"/>
<text x="240.0" y="431.0" fill="var(--or-ink, #1c1b19)" font-weight="700" text-anchor="middle">Features</text>
<rect x="8" y="458" width="152" height="34" rx="3" fill="var(--or-diagram-fill, none)" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5"/>
<text x="84.0" y="480.0" fill="var(--or-muted, #77736a)" font-size="14" text-anchor="middle">Access</text>
<rect x="164" y="458" width="152" height="34" rx="3" fill="var(--or-diagram-fill, none)" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5"/>
<text x="240.0" y="480.0" fill="var(--or-muted, #77736a)" font-size="14" text-anchor="middle">Profitability</text>
<rect x="320" y="458" width="152" height="34" rx="3" fill="var(--or-diagram-fill, none)" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5"/>
<text x="396.0" y="480.0" fill="var(--or-muted, #77736a)" font-size="14" text-anchor="middle">Quality</text>
<path d="M240,492 V536" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-framework)"/>
<text x="250" y="520" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">sum up to</text>
<rect x="110" y="538" width="260" height="44" rx="3" fill="var(--or-diagram-fill, none)" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5"/>
<text x="240.0" y="565.0" fill="var(--or-ink, #1c1b19)" font-weight="700" text-anchor="middle">Outcomes: social welfare, profit</text>
</svg>
</figure>

## The terms

**Designers**: such as entrepreneurs, policy-makers, commons cultivators!

**Digital goods** are all those economic goods which are made up of data or information. These can range from software to datasets to music and even pieces of intellectual property such as pharmaceutical patents. These goods can also be known as information goods, information products and similar terms.

The **business model** is the part of the entity or project which incentivises the production and distribution of digital goods. When it functions properly it is economically sustainable, that is to say that these incentives (and this production/distribution) persist over time. *Ecosystem* would be a better term, since more than one organization is involved (see [below](#components-the-digital-good-ecosystem)); we use business model because it is the term people know. Also known as: economic model, value ecosystem.

**Building blocks** refer to the different components a business model needs to function. The core building blocks are as follows:

* **Revenue model**: how you earn revenue
* **Legal structure**: how the entity is organized and incorporated
* **Supplier remuneration mechanism**: how suppliers are incentivised to contribute

There are a number of different options for each building block; they are set out in [the handbook](/handbook/building-blocks#outlining-building-blocks). We prefer building blocks to "ingredients".

There are **constraints** on how different building block options can be combined. This limits the number of combinations which are possible, as choices around one building block can limit others. The two most obvious ones:

* You cannot have a paid supplier remuneration model without some form of revenue model. This model also needs to generate sufficient revenue to pay enough suppliers at the requisite level.
* You cannot have a fully Open access business model and have user fees of any kind.

The upshot of these constraints is that there are a limited number of **business model types** which can be created. Types are just generalized combinations of building blocks, and form the basis of any specific business model which is then created in reality. By analogy “seeded wholemeal” is a generalized type of bread, although each major supermarket may create their own real world instantiation of this type. When we say "model" on its own we mean a type. There are three levels:

* Level 1: the overall category, e.g. bread, market / business.
* Level 2: the *type* of business model, e.g. remuneration rights, or a type of bread.
* Level 3: all the details filled in. A *full* business model. A specific type of bread.

We don't need a separate word for the template or archetype. The types are on one diagram, the [tree of models](/funding/choosing).

Different model types will have different **features**. These are specific characteristics of how the business model functions. The major features we will consider are:

* **Level of access**: how widely accessible the business model makes data. Open, closed or semi-open.
* **Profitability**: the money the business model generates after costs
* **Quality**: the quality of the data produced under the business model

Business models will be designed to optimize for different **outcomes**. Broadly there are two types of outcome that a business model can target: **increasing social welfare** and **making money**. Features sum up to outcomes.

A **mental model** is something else again: how you’re thinking about the world; the features you attribute to objects in your mind. A mental worldview or framework. Digital is fundamentally different, so check your (old) mental models at the door: that is what [Diginomics 101](/diginomics) is for.

## Components: the digital good ecosystem

The production and supply of digital goods is a matter of more than just a single organization. It's better to think of digital goods _ecosystems_ when considering the flow of goods and of value. The diagram below gives a brief summary of how such an ecosystem might function, outlining the different ways suppliers can be compensated and how value flows. It is useful for naming the components.

<figure class="or-diagram" id="diagram-ecosystem" style="margin: 1.5rem 0">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 446" width="100%" role="img" aria-label="The digital good ecosystem" font-size="15" style="font-family: inherit; max-width: 480px; min-width: 0; height: auto">
<defs><marker id="arrow-ecosystem" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M1,1 L9,5 L1,9" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>
<circle cx="240" cy="215" r="62" fill="var(--or-diagram-fill, none)" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5"/>
<text x="240" y="220" fill="var(--or-ink, #1c1b19)" font-weight="700" text-anchor="middle">Digital good</text>
<text x="240" y="30" fill="var(--or-ink, #1c1b19)" font-weight="700" text-anchor="middle">Users</text>
<text x="240" y="49" fill="var(--or-muted, #77736a)" font-size="14" text-anchor="middle">free or charged</text>
<path d="M240,149 V62" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-ecosystem)"/>
<text x="250" y="112" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic" text-anchor="start">the good</text>
<text x="62" y="213" fill="var(--or-ink, #1c1b19)" font-weight="700" text-anchor="middle">Suppliers</text>
<text x="62" y="232" fill="var(--or-muted, #77736a)" font-size="14" text-anchor="middle">paid or not?</text>
<text x="62" y="249" fill="var(--or-muted, #77736a)" font-size="14" text-anchor="middle">how paid?</text>
<path d="M110,221 H173" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-ecosystem)"/>
<text x="143" y="240" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic" text-anchor="middle">work</text>
<text x="412" y="213" fill="var(--or-ink, #1c1b19)" font-weight="700" text-anchor="middle">Entrepreneur</text>
<text x="412" y="232" fill="var(--or-ink, #1c1b19)" font-weight="700" text-anchor="middle">/ owners</text>
<path d="M356,221 H307" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-ecosystem)"/>
<text x="240" y="392" fill="var(--or-ink, #1c1b19)" font-weight="700" text-anchor="middle">Funders</text>
<text x="240" y="411" fill="var(--or-muted, #77736a)" font-size="14" text-anchor="middle">government and philanthropists,</text>
<text x="240" y="428" fill="var(--or-muted, #77736a)" font-size="14" text-anchor="middle">users, clubs</text>
<path d="M240,374 V282" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-ecosystem)"/>
<text x="250" y="334" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic" text-anchor="start">money</text>
<path d="M218,64 C218,150 200,187 116,189" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-dasharray="4 4" marker-end="url(#arrow-ecosystem)"/>
<text x="150" y="150" fill="var(--or-ink, #1c1b19)" font-weight="700" text-anchor="middle">$$</text>
</svg>
</figure>

* **Digital good**: the thing at the centre, the first copy that has to be paid for.
* **Suppliers**: data providers and other actors who carry out activities necessary for the entity or project to function. Paid or not? How paid? Supplier value is of three kinds:
    * **Paid**
    * **Complementary**
    * **Fuzzies** (no direct or indirect monetary value)
* **Users**: free or charged.
* **Funders**: where the value comes from. Government and philanthropists, users, clubs.
* **Entrepreneur / owners**: whoever organizes the production and controls the result.
* **Allocation mechanism to suppliers**: who decides who gets how much, and how.
    * bureaucrats decide
    * x factor (I have x notional budget that I can vote to things)
    * value/demand based (automatic allocation based on demand or other value metric)
    * none

### Sources of value in different models

**Private pay for use**

* Users = funders
* Suppliers: paid

**Commons**

* Suppliers are not paid. They contribute for the "fuzzies" i.e. out of principle or enjoyment.

**Public funding**

* Suppliers paid by Gov/Philanthropists

**Advertising (you are the product)**: a complementary good

* Suppliers are not paid. User data generates value for suppliers.

**Complementary good (fries and ketchup)**

* Suppliers are not paid. Ability to sell something else which uses/relies on the digital good generates value for suppliers e.g. consulting services or software building on the free data.

## One model, many names

We have approached the problem of mechanism design in a number of contexts now, and the same models turn up under different names. This table maps the generic names we use in the [tree of models](/funding/choosing) against the names in our earlier work.

| Generic name | iMed (medicines) | Environmental data report | Workshop slides | Baking bread | Elsewhere |
|---|---|---|---|---|---|
| Grants (public funding and philanthropy) | Grants | Public grants and subsidies | Grants / subsidies | Grants | Upfront public funded; public funding |
| Prizes | Prizes | Prizes | | Prizes | Conditional payment |
| Monopoly rights | Monopoly rights | Pre-emptive licensing (standard subscriptions); user-specific licensing (1-1 contracting) | Subscriptions (monopoly rights / contract) | Monopoly rights | Private monopoly; private pay per use |
| Remuneration rights | Remuneration rights | Remuneration rights | Remuneration rights | Remuneration rights | Conditional revenue sharing |
| Complementary goods and services | | Complementary goods/services | Complementary goods and services | Complementary goods | Fries and ketchup; advertising |
| Mandating and regulation | | Mandating/regulation | | | Compulsory |
| Commons-based peer production | | Data commons models | Non-financial value exchange | | Commons |

The earlier work is collected in [all our previous analyses of model types](/notes/summary-past-work), and "baking bread" is [Mechanism design and baking bread](/notes/mechanisms-bread).

We don't use commons terminology that much because it can confuse several things, e.g. publicly funded commons, commons-based peer production and so on. See also [why the commons analogy should be used sparingly](/notes/why-the-commons-analogy-should-be-used-sparingly).

## Where this comes from

The terms were settled by Rufus Pollock and Theo Cox in March 2023, and first published as the notes [Building Business Models: A Framework](/notes/framework) and [Digital goods ecosystems](/notes/digital-ecosystem). The diagrams here are redrawn from the sketches of that time.

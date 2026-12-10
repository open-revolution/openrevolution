---
title: "How to choose a funding model"
description: "Every funding model for digital goods on one diagram, and three decision trees that take you from your situation (how much access matters, who can pay, what kind of good) to one or two candidate models."
authors: [rufus-pollock, theo-cox]
---

When it comes to mechanism design, particularly in the context of data, it can be easy to overcomplicate things. This is complex, technical stuff and the solutions should be too, right? Well, not really. As much as shiny new and “innovative” models are alluring, there really aren’t any magic bullets when it comes to incentives. We hope this page can show that there are only so many ways to tackle this problem, and that while they can all be tweaked and varied depending on context any claims to be able to bypass or innovate past these fundamental principles are likely just noise.

This page shows all of those ways on one diagram, and then helps you choose between them. It is part of the guide [How to fund open](/funding); the words used here are defined in the [terminology](/funding/terminology).

## All the models on one diagram

Another way of thinking about this is via decisions. Deciding on what you do or don’t want with respect to a certain feature will inevitably lead you towards certain models over others. To illustrate, here’s the decision tree we put together in 2023 around financing and payment.

<figure class="or-diagram" id="diagram-tree-of-models" style="margin: 1.5rem 0">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 673" width="100%" role="img" aria-label="The tree of funding models" font-size="15" style="font-family: inherit; max-width: 480px; min-width: 0; height: auto">
<defs><marker id="arrow-tree-of-models" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M1,1 L9,5 L1,9" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>
<text x="14" y="35" fill="var(--or-ink, #1c1b19)" font-weight="700">Paid or free provision: are suppliers paid money?</text>
<text x="38" y="62" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">Paid</text>
<text x="38" y="81" fill="var(--or-ink, #1c1b19)" font-weight="700">Who decides who gets how much?</text>
<text x="62" y="108" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">Market allocation: use decides</text>
<a href="/funding/models/monopoly-rights" target="_top"><rect x="86" y="123" width="157" height="32" rx="3" fill="var(--or-diagram-fill, none)" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5"/><text x="97" y="144" fill="var(--or-ink, #1c1b19)" font-weight="700" text-decoration="underline">Monopoly rights</text></a>
<text x="86" y="173" fill="var(--or-muted, #77736a)" font-size="14">Users pay. Access is closed.</text>
<path d="M68,130 H81" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<a href="/funding/models/remuneration-rights" target="_top"><rect x="86" y="188" width="193" height="32" rx="3" fill="var(--or-diagram-fill, none)" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5"/><text x="97" y="209" fill="var(--or-ink, #1c1b19)" font-weight="700" text-decoration="underline">Remuneration rights</text></a>
<text x="86" y="238" fill="var(--or-muted, #77736a)" font-size="14">A fund pays in proportion to use or impact.</text>
<text x="86" y="256" fill="var(--or-muted, #77736a)" font-size="14">Access is open.</text>
<path d="M68,195 H81" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M68,116 V195" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M44,104 H57" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<text x="62" y="282" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">Non-market: a funder decides</text>
<a href="/funding/models/grants" target="_top"><rect x="86" y="297" width="76" height="32" rx="3" fill="var(--or-diagram-fill, none)" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5"/><text x="97" y="318" fill="var(--or-ink, #1c1b19)" font-weight="700" text-decoration="underline">Grants</text></a>
<text x="86" y="347" fill="var(--or-muted, #77736a)" font-size="14">Unconditional, upfront: pays for output.</text>
<path d="M68,304 H81" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<a href="/funding/models/prizes" target="_top"><rect x="86" y="362" width="76" height="32" rx="3" fill="var(--or-diagram-fill, none)" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5"/><text x="97" y="383" fill="var(--or-ink, #1c1b19)" font-weight="700" text-decoration="underline">Prizes</text></a>
<text x="86" y="412" fill="var(--or-muted, #77736a)" font-size="14">Conditional, afterwards: pays for outcome.</text>
<path d="M68,369 H81" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M68,290 V369" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M44,278 H57" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M44,90 V278" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M20,58 H33" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<text x="38" y="438" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">Free</text>
<text x="38" y="457" fill="var(--or-ink, #1c1b19)" font-weight="700">Why do suppliers supply?</text>
<a href="/funding/models/complementary-goods" target="_top"><rect x="62" y="473" width="310" height="32" rx="3" fill="var(--or-diagram-fill, none)" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5"/><text x="73" y="494" fill="var(--or-ink, #1c1b19)" font-weight="700" text-decoration="underline">Complementary goods and services</text></a>
<text x="62" y="523" fill="var(--or-muted, #77736a)" font-size="14">To sell something else alongside.</text>
<path d="M44,480 H57" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<a href="/funding/models/mandating" target="_top"><rect x="62" y="538" width="238" height="32" rx="3" fill="none" stroke="var(--or-muted, #77736a)" stroke-width="1.5" stroke-dasharray="4 4"/><text x="73" y="559" fill="var(--or-muted, #77736a)" font-weight="700" text-decoration="underline">Mandating and regulation</text></a>
<text x="62" y="588" fill="var(--or-muted, #77736a)" font-size="14">Because they have to.</text>
<path d="M44,545 H57" fill="none" stroke="var(--or-muted, #77736a)" stroke-width="1.5" stroke-linecap="round" stroke-dasharray="4 4"/>
<a href="/funding/models/commons-based-peer-production" target="_top"><rect x="62" y="603" width="283" height="32" rx="3" fill="none" stroke="var(--or-muted, #77736a)" stroke-width="1.5" stroke-dasharray="4 4"/><text x="73" y="624" fill="var(--or-muted, #77736a)" font-weight="700" text-decoration="underline">Commons-based peer production</text></a>
<text x="62" y="653" fill="var(--or-muted, #77736a)" font-size="14">Ethics, reputation, the “warm fuzzies”.</text>
<path d="M44,610 H57" fill="none" stroke="var(--or-muted, #77736a)" stroke-width="1.5" stroke-linecap="round" stroke-dasharray="4 4"/>
<path d="M44,466 V610" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M20,434 H33" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M20,44 V434" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
</figure>

It has seven leaves, and each is a model:

* **[Monopoly rights](/funding/models/monopoly-rights)** (private pay per use). Private firms charge fees to access digital goods in order to make a profit. This model type is what dominates most private sector production of digital goods.
* **[Remuneration rights](/funding/models/remuneration-rights)** entitle contributors to a proportional share of some central funding pool based on some value metric. This can be anything from relative demand for each individual contribution to an expert assessment of relative importance. Open access is a condition of payment allocation.
* **[Grants](/funding/models/grants)**: unconditional, upfront funding. This is the “traditional” solution to private sector underprovision or lack of access. Public bodies such as governments and IGOs commission the production of digital goods through grants or subsidies, or produce them in-house.
* **[Prizes](/funding/models/prizes)** function by offering a set payment for anyone who meets a certain condition. They’re often used in medical innovation as a way to incentivise the development of new drugs.
* **[Complementary goods and services](/funding/models/complementary-goods)**. Companies may offer access to a digital good for free if they believe this will increase sales of another product or service. Complementary goods and services are those which are consumed together. Think tea and milk or fries and tomato sauce.
* **[Mandating and regulation](/funding/models/mandating)**: incentivizing sharing by making withholding costly, either through regulation or making data sharing a condition of trade.
* **[Commons-based peer production](/funding/models/commons-based-peer-production)**. Most commonly associated with the open source movement and entities such as Wikipedia, this model sees individuals contribute for no personal gain to a shared, productive enterprise.

The first split is whether suppliers are paid money. If they are, the next is who decides who gets how much: the market, by use, or a funder. The last two leaves are drawn dashed: lack of feasibility is why we greyed out the mandating and commons-based peer production models in 2023.

These seven are types. A real business model takes one, or mixes several, and then fills in the details: think of it like a car, where you choose the make and model and the broad features and then at the end you choose details like the specific color or trim or whether it has a sunroof or not.

## How to choose

We tried listing the models by their features, as a taxonomy, and decided that it isn't helpful: it tells you what each model is, not which one to pick. Decision trees are the best way to guide a choice. There are three here. Start with the first; it sends you on to one of the other two. Three things about your situation do most of the work: how much access matters, who can pay, and what kind of good it is, one defined result or a continuing stream of works.

### Tree 1: start here

<figure class="or-diagram" id="diagram-choose-start" style="margin: 1.5rem 0">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 542" width="100%" role="img" aria-label="Decision tree 1: start here" font-size="15" style="font-family: inherit; max-width: 480px; min-width: 0; height: auto">
<defs><marker id="arrow-choose-start" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M1,1 L9,5 L1,9" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>
<text x="14" y="35" fill="var(--or-ink, #1c1b19)" font-weight="700">Is it acceptable to charge users for access,</text>
<text x="14" y="55" fill="var(--or-ink, #1c1b19)" font-weight="700">knowing some will go without?</text>
<text x="38" y="82" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">Yes, and you can keep non-payers out</text>
<a href="/funding/models/monopoly-rights" target="_top"><rect x="38" y="89" width="157" height="32" rx="3" fill="var(--or-diagram-fill, none)" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5"/><text x="49" y="110" fill="var(--or-ink, #1c1b19)" font-weight="700" text-decoration="underline">Monopoly rights</text></a>
<text x="38" y="139" fill="var(--or-muted, #77736a)" font-size="14">Fees pay for the first copy. Access is closed.</text>
<path d="M20,78 H33" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<text x="38" y="165" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">For some users or uses, not others</text>
<text x="38" y="184" fill="var(--or-ink, #1c1b19)">A mix: monopoly rights for those who pay, plus one</text>
<text x="38" y="204" fill="var(--or-ink, #1c1b19)">of the open models below.</text>
<path d="M20,161 H33" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<text x="38" y="231" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">No: the good must be open</text>
<text x="38" y="250" fill="var(--or-ink, #1c1b19)" font-weight="700">Where can the money for the first copy come</text>
<text x="38" y="270" fill="var(--or-ink, #1c1b19)" font-weight="700">from?</text>
<text x="62" y="297" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">None is needed: the good already exists in others’</text>
<text x="62" y="315" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">hands and an authority can require that it is</text>
<text x="62" y="333" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">shared</text>
<a href="/funding/models/mandating" target="_top"><rect x="62" y="340" width="238" height="32" rx="3" fill="none" stroke="var(--or-muted, #77736a)" stroke-width="1.5" stroke-dasharray="4 4"/><text x="73" y="361" fill="var(--or-muted, #77736a)" font-weight="700" text-decoration="underline">Mandating and regulation</text></a>
<path d="M44,293 H57" fill="none" stroke="var(--or-muted, #77736a)" stroke-width="1.5" stroke-linecap="round" stroke-dasharray="4 4"/>
<text x="62" y="398" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">A funder: government, philanthropy or a club of</text>
<text x="62" y="416" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">users</text>
<text x="62" y="435" fill="var(--or-ink, #1c1b19)">Grants, prizes or remuneration rights. Go to</text>
<text x="62" y="455" fill="var(--or-ink, #1c1b19)">tree 2.</text>
<path d="M44,394 H57" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<text x="62" y="482" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">No funder</text>
<text x="62" y="501" fill="var(--or-ink, #1c1b19)">Complementary goods and services, or</text>
<text x="62" y="521" fill="var(--or-ink, #1c1b19)">commons-based peer production. Go to tree 3.</text>
<path d="M44,478 H57" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M44,279 V478" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M20,227 H33" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M20,64 V227" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
</figure>

**How much does access matter?** Business models will be designed to optimize for different outcomes. Broadly there are two: increasing social welfare and making money. Optimizing for social welfare will mean selecting a business model which prioritizes high levels of access. Optimizing for money making via profit may mean the use of fees and other mechanisms which reduce access and thus social welfare. This question comes first because of a constraint: you cannot have a fully Open access business model and have user fees of any kind. Once you say the good must be open, user fees are gone and the money has to come from somewhere else. And charging only works if you can keep non-payers out: if you cannot, treat the good as open whatever you would prefer.

**Where can the money for the first copy come from?** Sometimes none is needed, because the first copy already exists: firms hold the data and suppliers have to contribute due to regulation or other mandates. This works where the data exists or arises from what firms already do; it does little to bring forth costly new work. Otherwise, if not the users directly, look for a funder: usually public bodies or philanthropists, but also possibly other sources such as sector associations, which is to say a club of users paying together. With a funder, go to tree 2. Without one, go to tree 3. Here the second constraint bites: you cannot have a paid supplier remuneration model without some form of revenue model, and that model also needs to generate sufficient revenue to pay enough suppliers at the requisite level.

**In between.** Sometimes free access is granted in exceptional cases, e.g. to nonprofits, or a good is free for non-commercial use and charged for commercial use. That is a mix, covered [below](#mixing-models).

### Tree 2: a funder pays. Grants, prizes or remuneration rights?

<figure class="or-diagram" id="diagram-choose-funder" style="margin: 1.5rem 0">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 592" width="100%" role="img" aria-label="Decision tree 2: a funder pays. Grants, prizes or remuneration rights?" font-size="15" style="font-family: inherit; max-width: 480px; min-width: 0; height: auto">
<defs><marker id="arrow-choose-funder" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M1,1 L9,5 L1,9" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>
<text x="14" y="35" fill="var(--or-ink, #1c1b19)" font-weight="700">Are you funding one defined result, or a</text>
<text x="14" y="55" fill="var(--or-ink, #1c1b19)" font-weight="700">continuing stream of many works by many makers?</text>
<text x="38" y="82" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">One defined result</text>
<text x="38" y="101" fill="var(--or-ink, #1c1b19)" font-weight="700">Do you know who is best placed to deliver it?</text>
<text x="62" y="128" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">Yes</text>
<a href="/funding/models/grants" target="_top"><rect x="62" y="135" width="76" height="32" rx="3" fill="var(--or-diagram-fill, none)" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5"/><text x="73" y="156" fill="var(--or-ink, #1c1b19)" font-weight="700" text-decoration="underline">Grants</text></a>
<text x="62" y="185" fill="var(--or-muted, #77736a)" font-size="14">Commission it: a fixed fee for the output.</text>
<path d="M44,124 H57" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<text x="62" y="211" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">No</text>
<a href="/funding/models/prizes" target="_top"><rect x="62" y="218" width="76" height="32" rx="3" fill="var(--or-diagram-fill, none)" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5"/><text x="73" y="239" fill="var(--or-ink, #1c1b19)" font-weight="700" text-decoration="underline">Prizes</text></a>
<text x="62" y="268" fill="var(--or-muted, #77736a)" font-size="14">An end prize if makers can fund the work</text>
<text x="62" y="286" fill="var(--or-muted, #77736a)" font-size="14">themselves; milestone prizes, or grants to several</text>
<text x="62" y="304" fill="var(--or-muted, #77736a)" font-size="14">teams, if not.</text>
<path d="M44,207 H57" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M44,110 V207" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M20,78 H33" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<text x="38" y="330" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">A stream of works</text>
<text x="38" y="349" fill="var(--or-ink, #1c1b19)" font-weight="700">Is there a measure of use or impact that</text>
<text x="38" y="369" fill="var(--or-ink, #1c1b19)" font-weight="700">people accept as fair?</text>
<text x="62" y="396" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">Yes</text>
<a href="/funding/models/remuneration-rights" target="_top"><rect x="62" y="403" width="193" height="32" rx="3" fill="var(--or-diagram-fill, none)" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5"/><text x="73" y="424" fill="var(--or-ink, #1c1b19)" font-weight="700" text-decoration="underline">Remuneration rights</text></a>
<text x="62" y="453" fill="var(--or-muted, #77736a)" font-size="14">Fix the fund and let use or impact divide it.</text>
<text x="62" y="471" fill="var(--or-muted, #77736a)" font-size="14">Needs a funder committed to a standing fund: rare</text>
<text x="62" y="489" fill="var(--or-muted, #77736a)" font-size="14">today.</text>
<path d="M44,392 H57" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<text x="62" y="515" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">No</text>
<a href="/funding/models/grants" target="_top"><rect x="62" y="522" width="76" height="32" rx="3" fill="var(--or-diagram-fill, none)" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5"/><text x="73" y="543" fill="var(--or-ink, #1c1b19)" font-weight="700" text-decoration="underline">Grants</text></a>
<text x="62" y="572" fill="var(--or-muted, #77736a)" font-size="14">Unconditional funding, as for basic research.</text>
<path d="M44,511 H57" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M44,378 V511" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M20,326 H33" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M20,64 V326" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
</figure>

This tree is written for the funder. If you are the maker, not the funder, read it as: which kind of funder to look for.

A funder's money can be **conditional or unconditional**.

* **Unconditional**: simply given upfront with no strings attached (beyond perhaps delivering some output). Grants are unconditional in that there is no direct conditioning of payment on outputs or outcomes, i.e. the researcher is paid irrespective of what their research produces. They are upfront in that the researcher is paid or promised payment prior to the work being done. Almost all university research is grant-based, and grants account for the majority of funding for basic research. Grants here include commissioning: a fixed fee for a named piece of work. Either way the funder has to pick who gets the money: bureaucrats decide.
* **Conditional**: prizes and other mechanisms, which pay on the basis of a certain result being achieved e.g. a new vaccine of a certain type. A prize needs a result you can write down in advance, and makers who can afford to work before they are paid. Milestone prizes pay for interim achievements along the way. Often, prizes require the winner to make their discovery public and open.
* **Remuneration rights** are conditional too, but on value after the fact, not on a target set before. Rather than offering fixed financial payments to suppliers, they allocate them a right to a _variable_ share of the pool. The share is conditional on some metric of the value they have contributed. This might be the demand for their contribution relative to others (e.g. downloads of their dataset in the database / total downloads of all datasets) or another form of value proxy. The funder fixes the size of the fund and does not have to pick winners. This is market allocation without closing access. It needs many contributions, a measure of use or impact that people accept as fair, and a funder committed to a standing fund, which is rare today. See [Remuneration Rights](/remuneration-rights).

### Tree 3: no funder. Can the good be supplied free?

<figure class="or-diagram" id="diagram-choose-free" style="margin: 1.5rem 0">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 392" width="100%" role="img" aria-label="Decision tree 3: no funder. Can the good be supplied free?" font-size="15" style="font-family: inherit; max-width: 480px; min-width: 0; height: auto">
<defs><marker id="arrow-choose-free" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M1,1 L9,5 L1,9" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>
<text x="14" y="35" fill="var(--or-ink, #1c1b19)" font-weight="700">Do suppliers have something to sell that sells</text>
<text x="14" y="55" fill="var(--or-ink, #1c1b19)" font-weight="700">better when the good is free?</text>
<text x="38" y="82" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">Yes</text>
<a href="/funding/models/complementary-goods" target="_top"><rect x="38" y="89" width="310" height="32" rx="3" fill="var(--or-diagram-fill, none)" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5"/><text x="49" y="110" fill="var(--or-ink, #1c1b19)" font-weight="700" text-decoration="underline">Complementary goods and services</text></a>
<text x="38" y="139" fill="var(--or-muted, #77736a)" font-size="14">Direct: services, hosting. Indirect: advertising.</text>
<text x="38" y="157" fill="var(--or-muted, #77736a)" font-size="14">Check it earns enough to pay for the good itself.</text>
<path d="M20,78 H33" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<text x="38" y="183" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">No</text>
<text x="38" y="202" fill="var(--or-ink, #1c1b19)" font-weight="700">Will enough people do the work unpaid, and</text>
<text x="38" y="222" fill="var(--or-ink, #1c1b19)" font-weight="700">keep doing it?</text>
<text x="62" y="249" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">Yes</text>
<a href="/funding/models/commons-based-peer-production" target="_top"><rect x="62" y="256" width="283" height="32" rx="3" fill="none" stroke="var(--or-muted, #77736a)" stroke-width="1.5" stroke-dasharray="4 4"/><text x="73" y="277" fill="var(--or-muted, #77736a)" font-weight="700" text-decoration="underline">Commons-based peer production</text></a>
<text x="62" y="306" fill="var(--or-muted, #77736a)" font-size="14">Works for small goods; hard to keep up at quality.</text>
<path d="M44,245 H57" fill="none" stroke="var(--or-muted, #77736a)" stroke-width="1.5" stroke-linecap="round" stroke-dasharray="4 4"/>
<text x="62" y="332" fill="var(--or-muted, #77736a)" font-size="14" font-style="italic">No</text>
<text x="62" y="351" fill="var(--or-ink, #1c1b19)">Free provision will not work. Go back to tree 1</text>
<text x="62" y="371" fill="var(--or-ink, #1c1b19)">and find a funder, or charge.</text>
<path d="M44,328 H57" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M44,231 V328" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M20,179 H33" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M20,64 V179" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
</figure>

If suppliers are not paid any money and nothing compels them, there are two reasons they might still supply:

* **Complementary goods/services**: suppliers contribute for free in order to then sell other goods/services which are complementary to the one they contribute to. *Direct*: firms sell goods/services directly to the users of their free product, e.g. an open source database with a paid SaaS/API offering. *Indirect*: firms sell things like advertising opportunities on their free product, which become more desirable to buy the more free users there are. Google and Facebook are obvious examples.
* **Ethics/reputation**: suppliers contribute due to their value commitments, or because they obtain reputational benefits from doing so freely. The "fuzzies".

Most business models that generate little revenue will obviously struggle to maintain quality. By and large quality costs money, usually in the form of paying professional suppliers and staff. The complementary goods often don't generate enough money for the investment needed in the core product: see [Open source does not work (mostly)](/notes/open-source-does-not-work) and [Could we fund information goods via open business models? Probably not](/notes/could-we-fund-information-goods-via-open-business-models-probably-not). If the answer at the bottom of the tree is no, go back to tree 1 and find a funder, or charge.

### Mixing models

The options can be mixed together, and most real models are mixes. The trees give you the main model; these are the usual additions:

* **Open, with several streams of money.** Grants pay for the core, and complementary services (hosting, support, consulting) add to them.
* **Semi-open.** Free for some users or uses and charged for others, such as a licence that is free for non-commercial use with a fee for commercial use. This is monopoly rights for the paying users with an open model for the rest. It gives up full openness.
* **Commons production with donations.** There is no revenue model per se, although many such projects accept donations to further their work, and the donations pay for the running costs.
* **A change over time.** Start with grants and fixed fees while there are few suppliers and little use to measure. Move to remuneration rights once there are many contributions and the use of each can be counted.

### Two walks through the trees

**Medicines.** Access matters: charging the profit maximizing price means people go without. So the good, the knowledge of how to make the drug, must be open. Who can pay? Governments already do, through what they spend on drugs. Tree 2: for one defined result, for example a new vaccine for HIV or a new drug for Hepatitis C, a prize. For the continuing stream of new medicines, where health impact can be measured, remuneration rights: innovators are paid from a dedicated fund, for example in proportion to the number of lives saved by their innovation relative to all other innovations covered by the fund. Basic research stays with grants. More in [Openness: The Best Medicine](/book/the-best-medicine).

**A database of emissions data**, the worked example of [the guide](/funding). Access matters, because the point is that everyone uses the same figures: open. Some of the data already sits with firms, and a regulator can require it: mandating. For the rest, who can pay? Public bodies, and the sector that needs the data. Tree 2: at the start it is one defined result, a first set of datasets from suppliers the funder knows, so grants and fixed fees. Later it is a stream, with many datasets from many suppliers and downloads to count: remuneration rights. Services built around the data can add a complementary stream.

## What else to weigh

Now of course, payment isn't the only thing we care about. There are other important considerations such as:

* Feasibility
* The amount of money to creators and thus the amount created
* Access to the results
* Ease of coordinating contributions

Specific contexts will likely also carry their own important factors beyond these. Model selection is about weighing these against one another, and making a decision based on prioritisation.

## The table behind the trees

This is the comparison we undertook during an internal brainstorming session in 2023, showing how the models stack up against one another. "Importance" and "% of funding today" are our rough guesses from that session, not measurements. A question mark means we were not sure. Complementary goods and services is "Y/N" for supplier paid because the suppliers are paid, but by the sale of something else and not for the good itself; that is why it sits under free provision in the tree.

| Model | Importance | % of funding today | Supplier paid | Paid directly | Paid indirectly | Good free/open to use | Funded by indirect users (e.g. via gov) | Funded by direct users | Market based | Allocation upfront (committee) | Allocation by goal |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Grants (public funding and philanthropy) | 4 | 40% | Y | Y | N | Y? | Y | N | N | Y | N |
| Prizes | 1 | 2% | Y | Y | N | Y? | Y | N | N | N | Y |
| Monopoly rights (private pay per use) | 5 | 40% | Y | Y | N | N | N | Y | Y | N | N |
| Remuneration rights | 4 | 0% | Y | Y | N | Y | Y | N | Y | Y? | N |
| Complementary goods and services | 2 | 15% | Y/N | N | Y | Y? | ? | ? | N? | N | N |
| Mandating and regulation | 1 | 1% | N | N | N | Y? | Y | N | N | N | N |
| Commons-based peer production | 0.5 | 0.5% | N | N | N? | Y | N | N | N | N | N |

## Where this comes from

The list of models, the tree of models and the table are the work of Rufus Pollock and Theo Cox in 2023: see [all our previous analyses of model types](/notes/summary-past-work) and [a starting point for comparing incentive models](/notes/comparing-models). They decided then that decision trees were the way to guide a choice, and did not get to draw them. The three choosing trees on this page were assembled in December 2026 from their building blocks, constraints and table, and the wording is theirs wherever it existed.

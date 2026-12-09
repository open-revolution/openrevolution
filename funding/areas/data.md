---
title: "Funding data"
description: "How databases are paid for today, from maps and company registers to the human genome and environmental data, what goes wrong, and how open data can be funded."
authors: [rufus-pollock, theo-cox]
---

<p class="book-nav"><a href="/funding">How to fund open</a> · <a href="/funding/areas">By area</a></p>

**Data is a platform not a commodity: you build on it rather than sell it. And that's why it should be open. The question is who then pays to collect and maintain it.**

## How data is funded today

Data shares the features of all digital goods, and adds some of its own:

* **Costless copying**: marginal cost is not a good guide to pricing. Open access is possible, as shown by many open source software projects.
* **Hyper complex value chains.** Aggregation is often central: data is usually valuable aggregated and there can be thousands or even millions of "suppliers" (think of OpenStreetMap or carbon emissions in consumer goods).
* **Potentially significant fixed costs of production**: even if creation of an individual item can be close to zero, e.g. a data stream from a single IoT device or data produced as a side product of existing activity, "quality production" is expensive (aggregated, consolidated, unified data).
* **A gap between private and social cost-benefit equations around data production and sharing**: incentives aren't "baked in" like they are for saleable physical goods. All this results in a disinclination to invest.

Any information holder can be seen as having two sides to their operation: the input (write/update) and the output (read/use) side. For example, a registrar of companies must collect the data for its register (input/write) and then may supply this information to third parties (output/read). So a policy-maker seeking to fund the production and maintenance of a dataset has three possible options (not mutually exclusive):

1. Government funding: fund from general government revenues
2. Updater funding: charge those who make changes to the dataset(s)
3. User funding: charge those who use the dataset(s)

Charging users comes in two strengths: profit-maximizing prices, or average-cost prices ("cost recovery"). Both are associated with the holder retaining strong control over reuse and redistribution: this is the [monopoly rights](/funding/models/monopoly-rights) model, and it is how public bodies such as Ordnance Survey, the Met Office, the Land Registry and Companies House sold their data in the UK when they were run as trading funds. In the private sector it is licensing and subscriptions.

Open data is paid for today in three main ways: by public and charitable [grants](/funding/models/grants), as with the human genome, where several hundred million dollars of public and charitable funding were needed to make it happen; by volunteers ([commons-based peer production](/funding/models/commons-based-peer-production)), as with OpenStreetMap; and by the fees of those who update a register.

## What goes wrong

**Closed data becomes a monopoly.** Producers of digital goods can face many struggles. For example, databases that struggle to earn enough revenue and so disappear, or have repeated sustainability crises, or key data sources that become monopolized and thus very expensive. This limits the potentially vast social benefits from wider access.

**Charging users costs more than it raises.** The distortionary costs of average rather than marginal cost pricing are likely to be high because: a) the mark-up to cover fixed costs is high, as marginal costs are such a low fraction of average costs; b) the demand for digital data as with other information services is likely to be high and growing; c) there are likely to be large beneficial spill-overs in inducing users to create new products and services based on the information.

**We came close to a closed genome.** The first complete draft of the human genome was released in 2000 "open", publicly and freely available for anyone to look at and use. The coverage did not make clear how close a call it had been, how very near we had come to having a "closed" genome, controlled and owned by a single private company who would have limited access to those who paid -- and would agree to keep the information closed so as to preserve the monopoly. In 2013, economists estimated that opening this information to all has resulted in a 20-30% increase in subsequent research and product development.

**Where many parties must share, nobody pays.** People who are funding or building data systems often create things that aren't sustainable. This is particularly true in multi-stakeholder environments (e.g. firms sharing data across a supply chain, public environmental databases etc) as coordination in general, and particularly coordinated funding, is especially hard here due to collective action problems. People often spend more time designing the structure of their data than they do thinking about the funding of their data (and its distribution).

## The open alternative and how it would be paid for

### Public data: government and updaters pay, users do not

![Public sector information: the government, from general revenues, and updaters, through fees for filing changes, pay the data holder, who collects and maintains the dataset; the dataset is open and free to all users and reusers.](/assets/funding/models/data-public-sector.svg)

When it comes to charging "users" of public sector information the case for pricing at marginal cost or below is very strong (note that, for most digital data, marginal cost will be approximately zero). By contrast, it may well be good policy to charge "updaters" of public sector information prices above marginal costs, using the funds thereby obtained to cover (some portion) of the fixed costs of maintenance and collection.

To conclude: most upstream, digital public sector information is best funded out of a combination of "updater" fees and direct government contributions with users permitted free and open access. Appropriately managed and regulated this model offers major societal benefits from increased provision and access to information-based services while imposing a very limited funding burden upon government.

Updater funding is not always possible because there are no "updaters" to charge -- as with meteorological data for example. And whatever the funding, regulation should be transparent, independent and empowered: for every public sector information holder there should be a single, clear source of regulatory authority and responsibility.

### Scientific data: public funding, with openness required

The human genome is one of the greatest open information projects yet seen. It shows that making information open is both possible and desirable. Public, open information has proved better: it has fewer costs, produces faster results, and has delivered greater value to society. The public team produced a far higher quality sequence -- indeed really the only sequence -- at approximately the same cost as the private project.

For research data more generally, the recommendation is to pay for the infrastructure and require the deposit: all government supported repositories are open; all researchers deposit their material in such repositories; and funders focus on developing low level tools (repository software), providing funding for basic infrastructure (bandwidth, servers etc), and developing simple interoperability standards for exchanging metadata.

### Data shared between many parties: design the incentives

Where the data sits with thousands of firms along a supply chain, as with environmental data, there is no single holder to fund. Generating and sharing data, and especially high-quality data, has costs. As does the curation, verification, quality control, and updating of data sets for user access. And many stakeholders have disincentives to give access to data: fears of harming their competitive position, or breaching legal compliance of data rules. Success therefore depends on providing adequate positive incentives for generation and access to data, and removing, or compensating for, disincentives.

The work on environmental data set out the candidate models (the list below) and three things any design must deal with:

* **Differing roles.** At the most basic level actors can be divided into data generators, data curators and data users. Each of these roles will have differing incentives around data sharing.
* **Reuse and the flow of value.** Options include injunctive relief (data cannot be reused without consent, and custom agreements govern reuse), a fixed share of revenue from data reuse for data generators, or a value based revenue share.
* **Value measurement and data quality.** Options for value measurement include expert judgement, revealed preferences (value and quality are assumed to be tracked by demand), multivariate value functions and custom value proxies.

How revenue will be raised should be considered at the outset of the design process. At the most general level revenue can be raised from public bodies, data users or private philanthropic contributions. It is likely that an effective model will draw on a combination.

## Which models apply

The environmental data report listed eight models. Its first two are both forms of monopoly rights.

| Model | Its place in data |
|---|---|
| [Monopoly rights](/funding/models/monopoly-rights) | **User-specific licensing**: custom access licences negotiated on a case by case basis, creating incentives through fees. **Subscription based preemptive licensing**: paid subscriptions which carry predetermined access and use conditions. |
| [Mandating](/funding/models/mandating) | Incentivising data sharing by making withholding costly, either through regulation or making data sharing a condition of trade. Also: requiring researchers to deposit. |
| [Grants](/funding/models/grants) | Public grants and subsidies: upfront unconditional payments which incentivise data sharing by "covering" the associated costs. The human genome; government contributions to public data holders. |
| [Prizes](/funding/models/prizes) | Data sharers are incentivised by financial remuneration for achieving some specific outcome, such as devising improved estimates of the environmental state of a given area. |
| [Remuneration rights](/funding/models/remuneration-rights) | Data sharers are incentivised by gaining entitlement to a share of a central funding pool, which is allocated based on a set of outcome criteria. |
| [Commons-based peer production](/funding/models/commons-based-peer-production) | Data commons models: data sharers contribute to a central pool of data which functions as a public good, without receiving "hard" value in return. OpenStreetMap. |
| [Complementary goods](/funding/models/complementary-goods) | Data sharers are incentivised to voluntarily share data as this enables them to sell goods or services which are complementary to the data. Updater fees for a register work in a similar way: the fee is for the registration, and the data is free. |

## Read more

* [The Secret of Life](/book/the-secret-of-life): the story of the open human genome, from the book.
* [Why diginomics](/notes/why-diginomics), on why data and other digital goods are hard to fund.
* Rufus Pollock, [The Economics of Public Sector Information](https://rufuspollock.com/papers/economics_of_psi.pdf) (2008), and Newbery, Bently and Pollock, *Models of Public Sector Information Provision via Trading Funds* (2008).
* Theo Cox and Rufus Pollock, [Incentive mechanisms for environmental data sharing](https://labs.lifeitself.org/writing/incentives) (Life Itself Labs, 2022).

---

*This page is stitched from the 2008 paper on public sector information, The Secret of Life, Why diginomics, a 2007 response to an EU consultation on e-science, and the 2022 summary report on environmental data. The headings, the table layout and the linking sentences are new.*

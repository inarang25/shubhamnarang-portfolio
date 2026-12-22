# ProcessPro case study

> ProcessPro is a process-mining tool for procurement: it rebuilds every purchase order from the ERP, checks it against the ideal process, and shows where buying breaks the rules and what it costs.

Source: https://www.shubhamnarang.in/work/processpro · Markdown copy for AI assistants · Updated 2026-12-22

[← All work](https://www.shubhamnarang.in/#work)

Case study · Product · Purchase-to-pay, pharma manufacturing

## ProcessPro

ProcessPro connects to an ERP, rebuilds every purchase order step by step, checks it against the ideal process, and shows where buying breaks the rules and what it costs.

[Open the live app ↗](https://processpro.shubhamnarang.in/) [Jump to the findings](#findings)

Aravelle Formulations is a fictional company. All data is synthetic, generated for this project.

[![ProcessPro process map: 1,208 cases, 122 variants, 77-day median cycle time](https://www.shubhamnarang.in/images/processpro/process_explorer.webp)](https://www.shubhamnarang.in/images/processpro/process_explorer.png)

**Process Explorer.** The real process, mined from the event log. Dashed red lines are paths the ideal process does not allow.

**₹102.2 Cr** spend analysed · 1,208 purchase orders, FY 2025–26

**7,899** events rebuilt from 23 ERP tables

**42%** of orders broke no business rule

**₹3.6 Cr** lost: paid twice, overcharged, overbilled

The problem

### Every company knows how its buying should work. Very few can see how it actually works.

A purchase order, a goods receipt, an invoice and a payment each look correct on their own. The problems hide in the order they happened in, in who did them, and in how far apart they were. That evidence is spread across thousands of ERP records that no one reads end to end.

An invoice dated before the order existed. A batch released from quarantine by the storekeeper instead of Quality. A ₹15 lakh need split into two orders that each stay under the approval limit. None of these show up in a single document.

Every document looked fine on its own. The problems only appear when you line them up in time.

The company

### Aravelle Formulations, a fictional generic-medicines maker near Ahmedabad.

One GMP plant, 40 suppliers, 120 materials and 12 people across purchasing, stores, Quality and accounts. I configured the ERP like an implementation: approval at ₹10 lakh, goods into quarantine, Quality release before payment. Its ideal process has six steps.

1.  **Request** A department records the need and owns the budget.
2.  **Order** A buyer orders from an approved supplier at an agreed price.
3.  **Approval** Orders of ₹10 lakh or more need the Purchase Head.
4.  **Into quarantine** Goods arrive into a locked area. Nobody may use them yet.
5.  **Quality release + invoice** The lab releases the batch. The invoice arrives in parallel.
6.  **Payment** Only when the batch is released and the invoice is in.

**What makes pharma different: Quality co-owns purchasing.** Under Good Manufacturing Practice, only the Quality unit decides which supplier may supply which material, and when a batch may be used. Buying from an unapproved supplier or paying before release is a regulatory finding first and a cost problem second.

The approach

### From raw ERP tables to a process, in five stages.

I built every layer myself, the way an implementation team and a process-mining team would split the work.

1.  **Build the ERP** Approvals, receipt into quarantine, batches with expiry, payment terms and 12 role-based users.Odoo 17 · PostgreSQL · Docker
2.  **Run a year of buying** A planned year with 14 kinds of mistake planted at known rates, each written to an answer key.Python
3.  **Extract** SQL over 23 tables turns documents into an event log: case, step, time, person.SQL · CSV · XES
4.  **Check** An editable process model checks the order of steps. Fourteen business rules check amounts, roles, dates and quality data. Each finding is valued in rupees.PM4Py · pandas
5.  **Show** A six-page tool: overview, process explorer, conformance, issues, single order and the data behind every number.Streamlit · Graphviz

The product

### What ProcessPro looks like.

[![Purchase-to-pay overview with KPIs and main paths](https://www.shubhamnarang.in/images/processpro/overview.webp)](https://www.shubhamnarang.in/images/processpro/overview.png)

**Overview.** Headline KPIs and the main paths.

[![Editable ideal process model](https://www.shubhamnarang.in/images/processpro/conformance_model.webp)](https://www.shubhamnarang.in/images/processpro/conformance_model.png)

**Conformance.** Define the ideal process as a table; every order is replayed against it at once.

[![Issue page: same invoice paid twice, 29 orders, ₹83.4 lakh](https://www.shubhamnarang.in/images/processpro/issues.webp)](https://www.shubhamnarang.in/images/processpro/issues.png)

**Issues.** Each problem in three sentences, the SAP setting that fixes it, and the orders behind it.

[![One purchase order timeline by role](https://www.shubhamnarang.in/images/processpro/case.webp)](https://www.shubhamnarang.in/images/processpro/case.png)

**Case.** One order's timeline: who did what, and when.

[![Source tables and reconciliation](https://www.shubhamnarang.in/images/processpro/data_reconciliation.webp)](https://www.shubhamnarang.in/images/processpro/data_reconciliation.png)

**Data.** 23 source tables with their SAP equivalents, and an eight-point reconciliation against the ERP.

The findings

### What a year of buying revealed.

76.5% of orders follow the ideal order of steps, across 122 distinct paths with a 77-day median cycle time. All amounts are before GST. The planted mistake rates are deliberately higher than a real company's, so every pattern appears within one year; the shape of the findings is what matters.

**₹3.6 Cr** Money lost

Billed for more than delivered  
₹1.05 Cr

Unrequested buying (estimated)  
₹86 L

Same invoice paid twice  
₹83 L

Charged above the agreed price  
₹63 L

**₹27.1 Cr** Spend that skipped a check

Large orders never approved  
₹11.3 Cr

Invoice booked before the goods  
₹8.3 Cr

Split, late-raised or changed orders  
the rest

**195** Quality breaches on 176 orders

Delivered close to expiry  
68 orders

Supplier Quality hadn't approved  
45 orders

Released by the store, not Quality  
41 orders

What I learned

### What the build taught me.

**A process map can't see money** A ₹69 lakh order with no approval follows a perfectly normal path. That is why ProcessPro pairs the process model with business rules that check amounts, roles and dates.

**Exact-match controls fail on human typing** The ERP blocked 12 duplicate invoices and missed 17 that were retyped, `INV/25-26/0652` against `INV-25-26-0652`.

**Mistakes cascade** An invoice dated before its order starts the due-date clock early, so payment ends up late, with nobody planting it.

**Three fixes close most of it** Match the order and delivery before posting an invoice; hold payment on price or quantity differences; let Quality block unapproved suppliers and unreleased batches.

How I know it's right

### In a real company, accuracy means reconciliation.

Because the data is planted, I could grade every rule against the answer key, and check the tool's counts against the ERP itself.

**13 / 14** kinds of planted mistake found perfectly. Split orders, the one judgement call: 94%.

**8 / 8** counts reconcile with the ERP: orders, requests, approvals, receipts, releases, returns, invoices and payments.

For SAP readers

### Every object, mapped to SAP.

| Step            | In Odoo                                     | In SAP            |
|-----------------|---------------------------------------------|-------------------|
| Request         | Purchase requisition (custom module)        | EBAN              |
| Order           | purchase_order / purchase_order_line        | EKKO / EKPO       |
| Approval        | Two-step approval, read from change history | Release strategy  |
| Quality release | Quarantine → Stock transfer                 | QM usage decision |
| Invoice         | Vendor bill                                 | MIRO · RBKP       |
| Change history  | mail_message / mail_tracking_value          | CDHDR / CDPOS     |

What it shows

### What this project demonstrates.

**ERP implementation** Configured approvals, quarantine, batches and roles, and mapped every object to SAP.

**Pharma purchasing** Quality co-owns the process: approved suppliers per material, release before use, GMP.

**Process mining** Event-log design, discovery, conformance and reconciliation.

**Product** An interactive tool in a clean corporate style, built for walkthroughs.

**End-to-end ownership** From raw database tables to a live product.

[Open the live app ↗](https://processpro.shubhamnarang.in/) [← All work](https://www.shubhamnarang.in/#work)

## Contact

- Email: i.shubham25@gmail.com
- LinkedIn: https://www.linkedin.com/in/shubhamnarang25
- GitHub: https://github.com/inarang25
- CV: https://www.shubhamnarang.in/cv/Shubham_Narang_CV.pdf (PDF), https://www.shubhamnarang.in/cv.json (JSON Resume)

# PlanPro case study

> PlanPro works out what a pharma plant must make and buy, how much and when, nets against stock it may actually use, and sends the shortages into buying.

Source: https://www.shubhamnarang.in/work/planpro · Markdown copy for AI assistants · Updated 2026-12-22

[← All work](https://www.shubhamnarang.in/#work)

Case study · Product · Material planning, pharma manufacturing

## PlanPro

PlanPro works out what a pharma plant must make and buy, how much and when. It explodes every pack into batches and kilograms, counts only the stock the plant may actually use, and sends this week's shortages into buying as purchase orders.

[Open the live app ↗](https://mrp.shubhamnarang.in/) [Jump to the findings](#findings)

Aravelle Formulations is a fictional company. All data is synthetic, generated for this project.

[![PlanPro overview: ₹26.05 crore still to buy, 630 production orders, 92 actions, ₹2.02 crore sent to buying](https://www.shubhamnarang.in/images/mrp/overview.webp)](https://www.shubhamnarang.in/images/mrp/overview.png)

**Overview.** One plan run: what is still to buy, what to make, the actions for Monday and what went to buying this week.

**₹28.1 Cr** of buying planned · 515 purchase proposals over 52 weeks

**630** production orders for packing and bulk

**₹19.1 L** of stock on the shelf the plan refused to count

**₹2.02 Cr** sent to buying this week as 18 purchase orders

The problem

### ProcessPro showed how a company buys. Planning answers the question that comes first: what to buy.

A plant forecasts how many packs the market will take. Everything inside the pack, from the tablets to the API, cartons and foil, has to be calculated from that number, week by week, against stock and orders already placed. That calculation is material requirements planning (MRP).

The arithmetic is simple. Pharma is what breaks it: stock that is on the shelf but not yet released by Quality, materials that expire, batch sizes fixed when the process was validated, penicillin that may not share a room with anything else, government tenders that may or may not come, and new artwork that makes old cartons scrap.

The maths is the easy part. The hard part is knowing which stock is real.

The company

### The same fictional plant as ProcessPro, now planned a year ahead.

Aravelle Formulations makes tablets and capsules near Ahmedabad: 9 finished packs (one only for government tenders), 6 bulk products and 52 purchased materials, on 11 work centres, four of them a separate penicillin block. It runs on the same Odoo ERP whose buying ProcessPro mines.

1.  **Demand** A 52-week forecast by therapy, consumed by distributor orders; export contracts; tenders only when won.
2.  **Stock that counts** Released stock now, quarantine from its release date, never stock on hold, rejected or past its shelf life.
3.  **Bill of materials** Pack into bulk, bulk into API and excipients, with batch yield, losses and API potency.
4.  **Lot size and timing** Whole validated batches; vendor minimums capped by shelf life; lead time = vendor + import + QC release.
5.  **Can the plant do it** Hours per work centre and week, changeovers, a separate penicillin block.
6.  **Monday morning** Every exception becomes an action with an owner: expedite, postpone, cancel, approve, retest.
7.  **Into buying** Requisitions by the planner, purchase orders by the buyer, approval at ₹10 lakh: the process ProcessPro mines.

The approach

### Plan first, then execute in the ERP, then check against the plan.

Odoo Community has no MRP run, so I wrote the planning engine myself and kept the ERP as the system of record: it reads Odoo, and writes back only through the same business actions a person would use.

1.  **Set up the plant** Products, two-level bills of materials, operations and work centres, a go-live stock take, and a week in the warehouse: receipts into quarantine, a rejected batch, holds and retest dates.Odoo 17 · PostgreSQL · Docker
2.  **Plan the demand** Seasonal forecasts by therapy, distributor orders, export contracts and a tender register, all from seeded settings.Python
3.  **Run MRP** Netting batch by batch, lot sizing, backward scheduling, exception messages, rough-cut capacity and a tender what-if.Python · pandas · SQL
4.  **Release** This week's proposals become requisitions raised by the planner and purchase orders created by the buyers, marked with the run.Odoo XML-RPC
5.  **Show** A seven-page app: overview, Monday list, demand, one material day by day, capacity, into buying, decisions.Streamlit · Altair

The product

### What the planner looks like.

[![Monday-morning list: 92 actions this week, by owner](https://www.shubhamnarang.in/images/mrp/monday.webp)](https://www.shubhamnarang.in/images/mrp/monday.png)

**Monday list.** Every exception as an action with an owner, urgent first.

[![Amoxicillin API: 1,775 kg released, 575 kg not counted, shortage until new stock arrives](https://www.shubhamnarang.in/images/mrp/material.webp)](https://www.shubhamnarang.in/images/mrp/material.png)

**One material.** Stock, needs and orders day by day; stock on hold is shown but never counted.

[![Capacity heatmap of eleven work centres over 52 weeks](https://www.shubhamnarang.in/images/mrp/capacity.webp)](https://www.shubhamnarang.in/images/mrp/capacity.png)

**Capacity.** Load per work centre and week. The blister lines overflow in the monsoon; the penicillin block sits mostly idle.

[![Weekly forecast of three products over 52 weeks](https://www.shubhamnarang.in/images/mrp/demand.webp)](https://www.shubhamnarang.in/images/mrp/demand.png)

**Demand.** Fever and infection medicines follow the monsoon; chronic medicines stay flat. Orders consume the forecast.

[![Purchase orders created from this week's MRP proposals](https://www.shubhamnarang.in/images/mrp/buying.webp)](https://www.shubhamnarang.in/images/mrp/buying.png)

**Into buying.** This week: 36 requisitions became 18 purchase orders; orders of ₹10 lakh or more wait for the Purchase Head.

The findings

### What a year's plan showed.

Run of 29 November 2026. All amounts are before GST. Planning settings such as yields, QC days and shift patterns are realistic estimates, stated openly in the project.

**₹19.1 L** Stock not counted

Batches on hold or rejected  
3

Amoxicillin API on hold  
575 kg

Shortage it created  
from 30 Nov

**92** Actions for Monday

For buyers  
74

Buyer and planner together  
13

Approvals for the Purchase Head  
5

**₹65.8 L** Open tender, if won

Packs over three deliveries  
2 lakh

To order before the result  
₹14.1 L

Of which tender-only  
₹3.9 L

What I learned

### What the build taught me.

**Usable, not on hand** Quarantine is supply with a date, not stock. QC cannot be rushed, only prioritised, so MRP has to plan around it.

**Batch sizes must match** One Amoxicillin bulk batch gives 492,500 good capsules; a 5,000-pack packing batch needs 502,500. Packing 4,900 packs lets one bulk batch fill one packing batch.

**Expiry is decided at ordering time** When a vendor's minimum is more than the plant can use before expiry, the tool orders it and shows the scrap, so the planner decides on the numbers.

**Segregation has a price** The penicillin block runs at 10–20% of its hours. That idle capacity is the real cost of GMP segregation, and why companies run campaigns or outsource.

How I know it's right

### Tests that are themselves tested.

The engine is checked against hand-worked examples, Odoo is checked against the plan, and a rerun on the same day must propose nothing twice. Then I broke each planning rule in the code on purpose to prove a test catches it.

**17 / 17** planning rules, broken one at a time on purpose, caught by a failing test.

**6 / 6** end-to-end checks: the plan regenerates identically, loading is idempotent, a new run equals the last, all 49 tests pass.

For SAP readers

### Every object, mapped to SAP.

| Step                    | Here                                     | In SAP                                      |
|-------------------------|------------------------------------------|---------------------------------------------|
| Forecast                | Weekly forecast by product               | Planned independent requirements · MD61     |
| Orders consume forecast | Plan the larger of forecast and orders   | Planning strategy 40                        |
| Recipe                  | Bill of materials and operations in Odoo | BOM CS01 · master recipe C201               |
| MRP run                 | Planning engine reading Odoo             | MD01 · stock/requirements list MD04         |
| Stock status            | Quarantine / Stock / On hold / Rejected  | Quality inspection / unrestricted / blocked |
| Exceptions              | Monday list                              | Exception messages · MD06                   |
| Capacity                | Load per work centre and week            | CM01 · CM25                                 |
| Into buying             | Requisition → purchase order             | EBAN · ME59N · EKKO / EKPO                  |

What it shows

### What this project demonstrates.

**Supply-chain planning** Demand, bills of materials, netting, lot sizing, lead times, exceptions and capacity.

**Pharma operations** Quality status, shelf life, validated batches, penicillin segregation, tenders and artwork changes.

**ERP implementation** Manufacturing set up in Odoo, every write through business actions as the real user, mapped to SAP.

**Engineering discipline** Tests against hand-worked examples, and mutation checks that prove the tests work.

**End-to-end ownership** From planning rules to purchase orders in the ERP and a live app.

[Open the live app ↗](https://mrp.shubhamnarang.in/) [ProcessPro, the buying side →](https://www.shubhamnarang.in/work/processpro) [← All work](https://www.shubhamnarang.in/#work)

## Contact

- Email: i.shubham25@gmail.com
- LinkedIn: https://www.linkedin.com/in/shubhamnarang25
- GitHub: https://github.com/inarang25
- CV: https://www.shubhamnarang.in/cv/Shubham_Narang_CV.pdf (PDF), https://www.shubhamnarang.in/cv.json (JSON Resume)

# Fin Genie case study

> Fin Genie is a phone app for shared household spending: it reads bank SMS alerts through an iPhone Shortcut, files each payment, says what to act on this month, and keeps a Rule 1 watchlist of Indian stocks.

Source: https://www.shubhamnarang.in/work/fingenie · Markdown copy for AI assistants · Updated 2026-12-26

[← All work](https://www.shubhamnarang.in/#work)

Case study · Product · Personal finance, India

## Fin Genie

Fin Genie is a phone app for a household's shared spending. It reads bank SMS alerts on its own, files each payment under a category, and tells two partners what to act on this month. Its Invest tab runs a Rule 1 watchlist of Indian stocks.

[Open the live app ↗](https://fingenie.shubhamnarang.in) [How SMS capture works](#capture) [How the investing works](#invest)

Screens show demo mode: a sample household with generated data, stored only in the browser.

[![Fin Genie home screens: spending summary, insights to act on, and spending charts](https://www.shubhamnarang.in/images/fingenie/overview.webp)](https://www.shubhamnarang.in/images/fingenie/overview.png)

**Home.** The month so far, what to act on, and where the money went.

**4** ways in: bank SMS, a pasted SMS, by hand, or a statement CSV

**8** kinds of insight, from budget pace to recurring charges

**5** banks' SMS formats tested: HDFC, ICICI, SBI, Axis, Kotak

**₹0** to run: free tiers of Supabase and Vercel

The problem

### Two people, two phones, several bank accounts, one household budget.

Most couples can say what they earn. Far fewer can say where last month's money went, because spending is split across two people, a few accounts and a couple of cards, and nobody sees the whole picture until the statement arrives.

Expense apps ask you to type every payment in. That works for a week. After that the data has gaps, and an app with gaps can't tell you anything you'd act on.

The bank already writes down every payment. It sends it to your phone as an SMS.

How capture works

### From a bank SMS to a filed transaction, with nobody typing.

An iPhone can't hand SMS to a web app directly, but the Shortcuts app can run an automation when a message arrives. Fin Genie uses that as its way in.

1.  **Bank SMS** The bank sends an alert for a debit, a card spend or a credit.
2.  **iPhone Shortcut** An automation fires on messages that say debited, spent, sent or credited.iOS Shortcuts
3.  **Ingest** It posts the text with that person's own key, which they can rotate in Settings.Supabase Edge Function
4.  **Parse** Amount, merchant, account and date are read from the message.TypeScript · unit tested
5.  **Categorise** Learned merchant rules first, then a keyword guess, otherwise it waits under Needs category.
6.  **Save and sync** The same alert posted twice is stored once. Both phones update live.Postgres · Realtime

**Knowing what to skip matters as much as reading.** OTPs, reminders such as "will be debited", collect requests and failed transactions are ignored. So are credit-card bill payments, because the card spends were already counted when they happened.

[![A bank SMS pasted into Fin Genie and turned into a ₹250 Food & Dining payment to Swiggy](https://www.shubhamnarang.in/images/fingenie/capture.webp)](https://www.shubhamnarang.in/images/fingenie/capture.png)

**Paste an SMS.** Without the Shortcut, the same parser reads a pasted message and fills in amount, merchant and category.

The insights

### A dashboard that says what to do, not only what happened.

The home screen leads with a short list of things to act on. Each one comes from a plain rule over your own history.

**On pace to overshoot** A category's spend so far, plus what you usually spend in the rest of the month, against its budget. Based on the last three months, so rent on the 5th doesn't look like a crisis.

**Category up** A category well above its usual level at the same point in the month.

**Habits** The same merchant six or more times this month, with what skipping a quarter of those would save.

**Large one-offs** A spend several times the category's typical amount that isn't a regular monthly payment.

**Recurring charges** Same merchant, similar amount, about the same day, two months running. Shown as a yearly cost, with new ones flagged.

**Savings rate** Income minus projected spend, over income. SIPs, FDs and other savings don't count as spending.

**Safe to spend per day** Budget left divided by days left.

**Needs a category** Unknown merchants from SMS or imports. Tag one once and every future payment to it is filed automatically.

[![Fin Genie activity list and budget screen](https://www.shubhamnarang.in/images/fingenie/tracking.webp)](https://www.shubhamnarang.in/images/fingenie/tracking.png)

**Activity and budgets.** Every transaction with who paid, and each budget with a marker for where an even pace would be today.

The stack

### A phone app without an app store.

Fin Genie is a web app you add to the home screen from Safari. It installs like an app, runs full screen, and updates on every deploy.

| Layer             | Choice                                                 | Why                                                                                                     |
|-------------------|--------------------------------------------------------|---------------------------------------------------------------------------------------------------------|
| App               | React, TypeScript, Tailwind, Recharts; installable PWA | One codebase for both iPhones, no review queue                                                          |
| Data and logins   | Supabase Postgres, Mumbai region                       | Row-level security keeps each household's data to its own members                                       |
| Live sync         | Supabase Realtime                                      | A payment one partner makes shows on the other's phone                                                  |
| SMS ingest        | Supabase Edge Function                                 | The Shortcut authenticates with a personal key only its owner can read                                  |
| Daily stock check | pg_cron, Edge Functions, pg_net                        | Works in batches of 50 stocks so each call stays inside the function's CPU limit, then sends one digest |
| Alerts            | Telegram bot                                           | Each person links their own bot; its token stays on the server                                          |
| Hosting           | Vercel, at fingenie.shubhamnarang.in                   | Every push to main deploys                                                                              |
| Tests             | Vitest                                                 | SMS parser, insight rules, statement import and the Rule 1 maths are tested as pure functions           |

What I learned

### What the build taught me.

**The best input is no input** Reading data that already exists beats asking busy people to type it in, however good the form is.

**Monthly averages mislead** Spending is lumpy. Comparing against your own pattern at the same day of the month gives warnings you can trust.

**Not every alert is spending** A card bill payment looks like a big debit, but counting it would count the same spends twice.

**Office networks block more than you think** Where `*.supabase.co` is blocked, the app switches itself to a route through its own domain and checks for new entries every 30 seconds instead.

Investing

### Rule 1 investing for Indian stocks, built in.

The Invest tab applies Phil Town's Rule 1 method to NSE and BSE stocks. Company figures come from a Screener.in Excel export that the app reads in the browser; prices update every trading day. The numbers cover the Moat and the price; Meaning and Management stay judgment calls, with prompts in each stock's notes. The statuses are a checklist, not investment advice.

[![Fin Genie Invest tab: a sample stock in the buy zone, and sample holdings with returns against the Nifty 50](https://www.shubhamnarang.in/images/fingenie/invest.webp)](https://www.shubhamnarang.in/images/fingenie/invest.png)

**Buy and Mine.** The Buy tab with the three conditions Rule 1 waits for, and the Mine tab with what the household holds.

**The Big Five** Return on capital, equity, earnings, sales and cash, each growing 10% a year or more over 10, 5, 3 and 1 years. Banks, lenders and insurers are judged on return on equity instead.

**Sticker and safety price** A fair value from growth and a future PE at a 15% yearly return, a buy price at half of it, and Payback Time at today's price.

**The three tools** A 10-day moving average, MACD and Stochastic on daily prices, to time the entry once the price is right.

**One status per stock** Buy, Buy zone, Hold, Sell, Not Rule 1 or No data, worked out by the same rules in the app and on the server.

**A wider hunting ground** The Nifty 50 in one tap. For the Next 50 and Midcap 150, a Screener screen runs first and only the companies that pass get uploaded.

**A check after market close** Every weekday a scheduled job rechecks the whole list and sends the status changes to Telegram.

**Real buys and sells** Record real buys and sells; returns (XIRR after a year) against the same money in the Nifty 50. Statuses ignore what you hold.

**Stale files flagged** Rule 1 uses yearly figures, so a company's file is flagged once its next annual results are due.

[Open the live app ↗](https://fingenie.shubhamnarang.in) [← All work](https://www.shubhamnarang.in/#work)

## Contact

- Email: i.shubham25@gmail.com
- LinkedIn: https://www.linkedin.com/in/shubhamnarang25
- GitHub: https://github.com/inarang25
- CV: https://www.shubhamnarang.in/cv/Shubham_Narang_CV.pdf (PDF), https://www.shubhamnarang.in/cv.json (JSON Resume)

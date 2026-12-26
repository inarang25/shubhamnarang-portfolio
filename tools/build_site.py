"""Builds index.html, writing.html, about.html, work/processpro.html, work/planpro.html, work/fingenie.html and 404.html from shared header/footer parts."""
import sys, html, os
ROOT=sys.argv[1]
SITE='https://www.shubhamnarang.in'
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Geist+Mono:wght@400;500&display=swap" rel="stylesheet">'

def head(title, desc, path, noindex=False):
    robots='<meta name="robots" content="noindex">\n' if noindex else ''
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="google-site-verification" content="PfkUwhh9W-6Mpg7SkP4wobpCoLTlkiYmoSPwKFxaOgo">
{robots}<meta name="theme-color" content="#FFFFFF" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0E0F12" media="(prefers-color-scheme: dark)">
<link rel="canonical" href="{SITE}{path}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/images/portrait.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Shubham Narang">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}/images/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}/images/og-image.jpg">
{FONTS}
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
'''

def header(cur):
    def a(href,label,key): return f'<a href="{href}"' + (' aria-current="page"' if cur==key else '') + f'>{label}</a>'
    return f'''<header class="site-head" id="head">
  <div class="wrap">
    <a class="name" href="/">Shubham Narang</a>
    <nav aria-label="Main">
      {a('/#work','Work','work')}
      {a('/writing','Writing','writing')}
      {a('/about','About','about')}
    </nav>
  </div>
</header>
'''

FOOT='''<footer class="site-foot" id="contact">
  <div class="wrap">
    <div class="mono">Contact</div>
    <h2>Got a problem worth seeing clearly?</h2>
    <div class="row">
      <button class="btn" type="button" id="copy" data-email="i.shubham25@gmail.com">i.shubham25@gmail.com</button>
      <a class="lnk" href="https://www.linkedin.com/in/shubhamnarang25" target="_blank" rel="noopener">LinkedIn ↗</a>
      <a class="lnk" href="https://github.com/inarang25" target="_blank" rel="noopener">GitHub ↗</a>
    </div>
    <div class="base"><span>© 2026 Shubham Narang · <span id="clock">Chandigarh</span></span><span><a href="/">Work</a> · <a href="/writing">Writing</a> · <a href="/about">About</a> · <a href="/llms.txt" title="A plain-text guide to this site for AI assistants">llms.txt</a></span></div>
  </div>
</footer>
<script>
(function(){
  var h=document.getElementById('head');
  function s(){ h.classList.toggle('scrolled', window.scrollY>8); } s(); window.addEventListener('scroll', s, {passive:true});
  /* local time in Chandigarh */
  var k=document.getElementById('clock');
  function tick(){ try{ k.textContent='Chandigarh, '+new Intl.DateTimeFormat('en-IN',{hour:'numeric',minute:'2-digit',hour12:true,timeZone:'Asia/Kolkata'}).format(new Date()).toLowerCase(); }catch(e){} }
  tick(); setInterval(tick, 30000);
  var calm=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  /* sections fade up as they enter */
  var rv=document.querySelectorAll('.sec, .part, .feature, .site-foot');
  if('IntersectionObserver' in window && !calm){
    rv.forEach(function(el){ el.classList.add('reveal'); });
    var io=new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } }); },{rootMargin:'0px 0px -8% 0px'});
    rv.forEach(function(el){ io.observe(el); });
    setTimeout(function(){ rv.forEach(function(el){ el.classList.add('in'); }); }, 3000);
  }
  /* a larger preview follows the cursor over rows that have one */
  var rows=document.querySelectorAll('a.item.has-th');
  if(rows.length && window.matchMedia('(hover: hover) and (pointer: fine)').matches && !calm){
    var pv=document.createElement('div'); pv.className='peek'; pv.setAttribute('aria-hidden','true'); pv.innerHTML='<img alt="">'; document.body.appendChild(pv);
    var pi=pv.firstChild, x=0, y=0, tx=0, ty=0, on=false, raf=0;
    function loop(){ x+=(tx-x)*.18; y+=(ty-y)*.18; pv.style.transform='translate('+x+'px,'+y+'px)'; raf=on||Math.abs(tx-x)>.5?requestAnimationFrame(loop):0; }
    rows.forEach(function(r){
      r.addEventListener('mouseenter', function(e){ pi.src=r.querySelector('.th').src; tx=x=e.clientX+24; ty=y=e.clientY-90; on=true; pv.classList.add('on'); if(!raf) raf=requestAnimationFrame(loop); });
      r.addEventListener('mousemove', function(e){ tx=e.clientX+24; ty=e.clientY-90; });
      r.addEventListener('mouseleave', function(){ on=false; pv.classList.remove('on'); });
    });
  }
  var c=document.getElementById('copy'); if(!c) return;
  c.addEventListener('click', function(){
    var e=c.getAttribute('data-email');
    function done(){ c.textContent='Copied. Talk soon.'; setTimeout(function(){ c.textContent=e; }, 2200); }
    if(navigator.clipboard){ navigator.clipboard.writeText(e).then(done, function(){ location.href='mailto:'+e; }); } else { location.href='mailto:'+e; }
  });
})();
</script>
</body>
</html>
'''

def item(t, sub, d, m, msub='', href=None, thumb=None):
    th=f'<img class="th" src="/images/thumbs/{thumb}.webp" width="352" height="220" alt="" loading="lazy">' if thumb else ''
    inner=th+f'<span class="t">{t}'+(f'<small>{sub}</small>' if sub else '')+f'</span><span class="d">{d}</span><span class="m">{m}'+(f'<small>{msub}</small>' if msub else '')+'</span>'
    cls='item has-th' if thumb else 'item'
    if href: return f'      <li><a class="{cls}" href="{html.escape(href)}" target="_blank" rel="noopener">{inner}</a></li>'
    return f'      <li><div class="item">{inner}</div></li>'

PBI='https://app.powerbi.com/view?r='
enterprise=[
 ('Project Vihan','Mahindra Group · 2026 to now','Bringing ten business functions onto one data platform, with the C-suite dashboards read by the CEO every month and the CIO every week.','250+','KPIs being unified'),
 ('In-house BI platform','Mahindra Group','Enhancing the group\u2019s own visualisation app, which replaces a licensed BI tool for about 500 potential users.','₹20 L','yearly licences saved'),
 ('Conversational analytics','Mahindra Group','Describing every BigQuery table and writing the prompts so business users can ask the data platform questions in plain language.','In build','on BigQuery'),
 ('demand.ai','Mahindra Group','An ML engine that forecasts demand from market data, sentiment, rainfall and reservoir levels.','Pilot','in progress'),
 ('Process &amp; analytics transformation','IBM · 2022 to 2026','Celonis process mining and Power BI for Fortune 500 clients in manufacturing, retail fuel and aerospace.','15%','efficiency gains'),
 ('Defence programme delivery','Larsen &amp; Toubro · 2017 to 2019','Delivery of a defence programme with DRDO, and digitised procurement and supplier evaluation that cut operating cost by 10%.','₹50 Cr','programme · 10% cost cut'),
]
studies=[
 ('Electronics demand forecast','Power BI','Finance, sales and supply-chain data in one model; a 26.8% forecast deviation surfaced.','Open ↗',PBI+'eyJrIjoiZjM3NjVlYjAtMjFkMi00MGFjLWExYjQtOTdkODg2MzY5OTEzIiwidCI6IjJlODViZWY5LWQ0OTktNGY1YS1hN2MxLWZkMGY0ZWNmYWVhNyJ9'),
 ('Hospitality revenue &amp; occupancy','Power BI','Revenue, occupancy and realisation by platform, category and season.','Open ↗',PBI+'eyJrIjoiYzY0NmY0Y2ItMTlhYS00NjhlLTg0MzgtMTNkNmVhNGU5OTczIiwidCI6IjJlODViZWY5LWQ0OTktNGY1YS1hN2MxLWZkMGY0ZWNmYWVhNyJ9'),
 ('SaaS subscription lifecycle','Power BI','892 users: active rate and resubscription, to inform retention.','Open ↗',PBI+'eyJrIjoiM2IxNjNkOTUtNTAyYS00Yjg0LTg1Y2UtNTVhM2Y3NWUxNGE3IiwidCI6IjJlODViZWY5LWQ0OTktNGY1YS1hN2MxLWZkMGY0ZWNmYWVhNyJ9'),
 ('British Airways reviews','Tableau','20,000+ customer reviews by aircraft type and geography.','Open ↗','https://public.tableau.com/views/BritishAirwaysReviewAnalysis_17263136404000/BritishAirwaysReview'),
]
science=[
 ('Health insurance premium predictor','Python · Streamlit','A supervised model with a small app in front of it.','Try it ↗','https://inarang25-ml-project-premium-prediction.streamlit.app/'),
 ('Credit card target market','Python · pandas','Customer, credit and transaction analysis that found an untapped 18–25 segment.','Notebook ↗','https://github.com/inarang25/my-collab-notebooks/blob/main/EDA_%26_Target_Market_Identification.ipynb'),
 ('Credit card A/B test','Python · statistics','A test at 0.05 significance to validate the launch decision.','Notebook ↗','https://github.com/inarang25/my-collab-notebooks/blob/main/AB_Testing.ipynb'),
 ('eCommerce process mining','Celonis','Process mining on an eCommerce dataset to find operational bottlenecks.','Post ↗','https://www.linkedin.com/posts/shubhamnarang25_bigquery-sql-celonis-activity-7245681577702146048-G3sR'),
]

def ent_rows(): return '\n'.join(item(t,s,d,m,ms) for t,s,d,m,ms in enterprise)
THUMBS={'Electronics demand forecast':'electronics','Hospitality revenue &amp; occupancy':'hospitality','SaaS subscription lifecycle':'software-sales','British Airways reviews':'british-airways'}
def link_rows(L): return '\n'.join(item(t,s,d,m,'',href,THUMBS.get(t)) if href else item(t,s,d,'',m) for t,s,d,m,href in L)

INDEX = head('Shubham Narang | Data, AI and products','Shubham Narang, Digital Transformation Manager. Enterprise data and AI strategy, process mining, and products built end to end.','/') + header('work') + f'''
<main>

<section class="intro">
  <div class="wrap">
    <div class="who rise">
      <span class="av"><img src="/images/portrait-exec.webp" width="800" height="800" alt="Portrait of Shubham Narang"></span>
      <div><b>Digital Transformation Manager</b><span>Chandigarh, India</span></div>
    </div>
    <h1 class="rise d1">I help large organisations see themselves clearly through data, <em>and I build products of my own.</em></h1>
    <p class="rise d2">I lead enterprise data and AI work at Mahindra Group. Earlier at IBM and Larsen &amp; Toubro.</p>
    <div class="row rise d3">
      <a class="btn" href="#work">See the work</a>
      <a class="lnk" href="/cv/Shubham_Narang_CV.pdf" target="_blank" rel="noopener">Download CV ↓</a>
      <a class="lnk plain" href="/about">About me →</a>
    </div>
    <div class="logos rise d3" aria-label="Experience and education">
      <span class="mono">Experience &amp; education</span>
      <ul>
        <li><span class="logo" style="--w:6.8;-webkit-mask-image:url(/images/logos/mahindra.png);mask-image:url(/images/logos/mahindra.png)" role="img" aria-label="Mahindra Group"></span></li>
        <li><span class="logo" style="--w:2.56;-webkit-mask-image:url(/images/logos/ibm.png);mask-image:url(/images/logos/ibm.png)" role="img" aria-label="IBM"></span></li>
        <li><span class="logo" style="--w:2.6;-webkit-mask-image:url(/images/logos/lt.png);mask-image:url(/images/logos/lt.png)" role="img" aria-label="Larsen &amp; Toubro"></span></li>
        <li><span class="logo" style="--w:2.75;-webkit-mask-image:url(/images/logos/nmims.png);mask-image:url(/images/logos/nmims.png)" role="img" aria-label="NMIMS"></span></li>
        <li><span class="logo" style="--w:3.16;-webkit-mask-image:url(/images/logos/upes.png);mask-image:url(/images/logos/upes.png)" role="img" aria-label="UPES"></span></li>
      </ul>
    </div>
  </div>
</section>

<div id="work">

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><h2><span class="mono">01</span>Products</h2><p>Built, shipped and run on my own time.</p></div>

    <article class="feature">
      <div class="txt">
        <div class="mono">Process mining · Procurement</div>
        <h3>ProcessPro</h3>
        <p>Connects to an ERP, rebuilds every purchase order step by step, checks it against the ideal process, and shows where buying breaks the rules and what it costs.</p>
        <div class="kpis">
          <div><b>₹102.2 Cr</b><span>spend analysed</span></div>
          <div><b>₹3.6 Cr</b><span>losses found</span></div>
          <div><b>13 / 14</b><span>planted mistakes caught</span></div>
        </div>
        <div class="row">
          <a class="btn" href="/work/processpro">Read the case study →</a>
          <a class="lnk" href="https://processpro.shubhamnarang.in/" target="_blank" rel="noopener">Live app ↗</a>
        </div>
        <div class="note">Sample run on a fictional company. All data is synthetic.</div>
      </div>
      <a class="media cover" href="/work/processpro" aria-label="ProcessPro case study"><img src="/images/covers/processpro.webp" width="1600" height="1000" alt="ProcessPro process map of 1,208 purchase orders, shown on a laptop"></a>
    </article>

    <article class="feature">
      <div class="txt">
        <div class="mono">Material planning (MRP) · Pharma manufacturing</div>
        <h3>PlanPro</h3>
        <p>Works out what a pharma plant must make and buy, how much and when: every pack exploded into batches and kilograms, netted against stock it may actually use, and this week's shortages sent into buying as purchase orders.</p>
        <div class="kpis">
          <div><b>₹28.1 Cr</b><span>buying planned</span></div>
          <div><b>₹19.1 L</b><span>stock not counted</span></div>
          <div><b>17 / 17</b><span>broken rules caught</span></div>
        </div>
        <div class="row">
          <a class="btn" href="/work/planpro">Read the case study →</a>
          <a class="lnk" href="https://mrp.shubhamnarang.in/" target="_blank" rel="noopener">Live app ↗</a>
        </div>
        <div class="note">Sample run on a fictional company. All data is synthetic.</div>
      </div>
      <a class="media cover" href="/work/planpro" aria-label="PlanPro case study"><img src="/images/covers/mrp.webp" width="1600" height="1000" alt="PlanPro capacity heatmap of eleven work centres over 52 weeks, shown on a laptop" loading="lazy"></a>
    </article>

    <article class="feature">
      <div class="txt">
        <div class="mono">Consumer app · Parenting &amp; fitness</div>
        <h3>nurchur.in</h3>
        <p>An app for new parents. Baby logs for feeding, growth, medicine and diapers, plus guided fitness for the parent: short daily workouts, breathing exercises and week-by-week plans such as Strong Back, for back pain from lifting and feeding.</p>
        <p>Prototyped on Lovable to move fast, then moved to a stack I own and run myself.</p>
        <div class="tags">React · Supabase · Vercel · Razorpay</div>
        <div class="row"><a class="btn ghost" href="https://nurchur.in" target="_blank" rel="noopener">Visit nurchur.in ↗</a></div>
      </div>
      <a class="media cover" href="https://nurchur.in" target="_blank" rel="noopener" aria-label="Visit nurchur.in"><img src="/images/covers/nurchur.webp" width="1600" height="1000" alt="Three nurchur.in screens: baby log home, fitness home with today's workout, and a guided workout timer" loading="lazy"></a>
    </article>

    <article class="feature">
      <div class="txt">
        <div class="mono">Personal finance · Phone app</div>
        <h3>Fin Genie</h3>
        <p>Shared household spending for two people on two phones. Bank SMS alerts are captured automatically through an iPhone Shortcut, so nobody types expenses in, and the home screen says what to act on: a budget about to overshoot, a new subscription, a habit worth cutting.</p>
        <p>An Invest tab applies Phil Town's Rule 1 method to Indian stocks: it checks a watchlist every weekday after market close and sends what changed to Telegram.</p>
        <div class="tags">React · TypeScript · Supabase · Vercel · iOS Shortcuts</div>
        <div class="row">
          <a class="btn" href="/work/fingenie">Read the case study →</a>
          <a class="lnk" href="https://fingenie.shubhamnarang.in" target="_blank" rel="noopener">Live app ↗</a>
        </div>
        <div class="note">Screens show the app's demo mode with sample data.</div>
      </div>
      <a class="media cover" href="/work/fingenie" aria-label="Fin Genie case study"><img src="/images/covers/fingenie.webp" width="1600" height="1000" alt="Three Fin Genie screens: monthly summary, a bank SMS turned into a transaction, and stock holdings against the Nifty 50" loading="lazy"></a>
    </article>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><h2><span class="mono">02</span>Enterprise transformation</h2><p>Inside large organisations.</p></div>
    <ul class="list">
{ent_rows()}
    </ul>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><h2><span class="mono">03</span>Analytics studies</h2><p>Smaller dashboard studies, shared as I grow them.</p></div>
    <ul class="list compact">
{link_rows(studies)}
    </ul>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><h2><span class="mono">04</span>Data science &amp; experiments</h2><p>Models, tests and process mining.</p></div>
    <ul class="list compact">
{link_rows(science)}
    </ul>
  </div>
</section>

</div>

<section class="sec" id="writing">
  <div class="wrap">
    <div class="sec-head"><h2>Writing</h2><p>Notes on data, AI and building.</p></div>
    <div class="callout">
      <div><h3>The first essays are in preparation.</h3><p>On making data useful at the top of an organisation, and on building products alone.</p></div>
      <a class="btn ghost" href="/writing">Go to Writing →</a>
    </div>
  </div>
</section>

</main>
''' + FOOT

WRITING = head('Writing | Shubham Narang','Notes and essays by Shubham Narang on data, AI, process and building products.','/writing') + header('writing') + '''
<main>
<section class="page-head">
  <div class="wrap">
    <div class="mono rise">Writing</div>
    <h1 class="rise d1">Notes &amp; essays</h1>
    <p class="rise d2">On making data useful at the top of an organisation, on process, and on building products alone.</p>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="callout">
      <div><h3>Nothing published yet.</h3><p>The first essays are being written. Email me and I'll send a note when they're up.</p></div>
      <a class="btn" href="mailto:i.shubham25@gmail.com?subject=Notify%20me%20when%20you%20publish">Notify me</a>
    </div>
    <ul class="list" style="margin-top:40px" aria-label="Planned topics">
      <li><div class="item"><span class="t">Why a process map can't see money</span><span class="d">What ProcessPro taught me about pairing process models with business rules.</span><span class="m"><small>Planned</small></span></div></li>
      <li><div class="item"><span class="t">One version of the truth</span><span class="d">What it takes to get ten functions to agree on a KPI.</span><span class="m"><small>Planned</small></span></div></li>
      <li><div class="item"><span class="t">Leaving the no-code tool</span><span class="d">Moving a live product onto a stack you own.</span><span class="m"><small>Planned</small></span></div></li>
    </ul>
  </div>
</section>
</main>
''' + FOOT

def shot(name, title, cap, alt, folder='processpro'):
    return f'<figure class="shot"><a href="/images/{folder}/{name}.png" target="_blank" rel="noopener"><img src="/images/{folder}/{name}.webp" width="1440" height="900" alt="{alt}" loading="lazy"></a><figcaption><b>{title}.</b> {cap}</figcaption></figure>'

def mshot(name, title, cap, alt): return shot(name, title, cap, alt, 'mrp')

PP = head('ProcessPro case study | Shubham Narang','ProcessPro is a process-mining tool for procurement: it rebuilds every purchase order from the ERP, checks it against the ideal process, and shows where buying breaks the rules and what it costs.','/work/processpro') + header('work') + f'''
<main>

<section class="case-head">
  <div class="wrap">
    <a class="back" href="/#work">← All work</a>
    <div class="mono rise" style="margin-top:20px">Case study · Product · Purchase-to-pay, pharma manufacturing</div>
    <h1 class="rise d1">ProcessPro</h1>
    <p class="lede rise d2">ProcessPro connects to an ERP, rebuilds every purchase order step by step, checks it against the ideal process, and shows where buying breaks the rules and what it costs.</p>
    <div class="row rise d3">
      <a class="btn" href="https://processpro.shubhamnarang.in/" target="_blank" rel="noopener">Open the live app ↗</a>
      <a class="lnk" href="#findings">Jump to the findings</a>
    </div>
    <div class="banner"><i></i>Aravelle Formulations is a fictional company. All data is synthetic, generated for this project.</div>
  </div>
</section>

<div class="wrap">
  {shot('process_explorer','Process Explorer','The real process, mined from the event log. Dashed red lines are paths the ideal process does not allow.','ProcessPro process map: 1,208 cases, 122 variants, 77-day median cycle time')}
  <div class="figs" style="margin-top:40px" aria-label="Headline numbers">
    <div><b>₹102.2 Cr</b><span>spend analysed · 1,208 purchase orders, FY 2025–26</span></div>
    <div><b>7,899</b><span>events rebuilt from 23 ERP tables</span></div>
    <div><b>42%</b><span>of orders broke no business rule</span></div>
    <div><b>₹3.6 Cr</b><span>lost: paid twice, overcharged, overbilled</span></div>
  </div>
</div>

<div class="wrap">

<section class="part">
  <div class="mono">The problem</div>
  <div>
    <h2>Every company knows how its buying should work. Very few can see how it actually works.</h2>
    <p>A purchase order, a goods receipt, an invoice and a payment each look correct on their own. The problems hide in the order they happened in, in who did them, and in how far apart they were. That evidence is spread across thousands of ERP records that no one reads end to end.</p>
    <p>An invoice dated before the order existed. A batch released from quarantine by the storekeeper instead of Quality. A ₹15 lakh need split into two orders that each stay under the approval limit. None of these show up in a single document.</p>
    <p class="quote">Every document looked fine on its own. The problems only appear when you line them up in time.</p>
  </div>
</section>

<section class="part">
  <div class="mono">The company</div>
  <div>
    <h2>Aravelle Formulations, a fictional generic-medicines maker near Ahmedabad.</h2>
    <p>One GMP plant, 40 suppliers, 120 materials and 12 people across purchasing, stores, Quality and accounts. I configured the ERP like an implementation: approval at ₹10 lakh, goods into quarantine, Quality release before payment. Its ideal process has six steps.</p>
    <ol class="steps">
      <li><b>Request</b>A department records the need and owns the budget.</li>
      <li><b>Order</b>A buyer orders from an approved supplier at an agreed price.</li>
      <li><b>Approval</b>Orders of ₹10 lakh or more need the Purchase Head.</li>
      <li><b>Into quarantine</b>Goods arrive into a locked area. Nobody may use them yet.</li>
      <li><b>Quality release + invoice</b>The lab releases the batch. The invoice arrives in parallel.</li>
      <li><b>Payment</b>Only when the batch is released and the invoice is in.</li>
    </ol>
    <p style="margin-top:24px"><strong>What makes pharma different: Quality co-owns purchasing.</strong> Under Good Manufacturing Practice, only the Quality unit decides which supplier may supply which material, and when a batch may be used. Buying from an unapproved supplier or paying before release is a regulatory finding first and a cost problem second.</p>
  </div>
</section>

<section class="part">
  <div class="mono">The approach</div>
  <div>
    <h2>From raw ERP tables to a process, in five stages.</h2>
    <p>I built every layer myself, the way an implementation team and a process-mining team would split the work.</p>
    <ol class="steps">
      <li><b>Build the ERP</b>Approvals, receipt into quarantine, batches with expiry, payment terms and 12 role-based users.<small>Odoo 17 · PostgreSQL · Docker</small></li>
      <li><b>Run a year of buying</b>A planned year with 14 kinds of mistake planted at known rates, each written to an answer key.<small>Python</small></li>
      <li><b>Extract</b>SQL over 23 tables turns documents into an event log: case, step, time, person.<small>SQL · CSV · XES</small></li>
      <li><b>Check</b>An editable process model checks the order of steps. Fourteen business rules check amounts, roles, dates and quality data. Each finding is valued in rupees.<small>PM4Py · pandas</small></li>
      <li><b>Show</b>A six-page tool: overview, process explorer, conformance, issues, single order and the data behind every number.<small>Streamlit · Graphviz</small></li>
    </ol>
  </div>
</section>

<section class="part">
  <div class="mono">The product</div>
  <div>
    <h2>What ProcessPro looks like.</h2>
    <div class="grid2">
      {shot('overview','Overview','Headline KPIs and the main paths.','Purchase-to-pay overview with KPIs and main paths')}
      {shot('conformance_model','Conformance','Define the ideal process as a table; every order is replayed against it at once.','Editable ideal process model')}
      {shot('issues','Issues','Each problem in three sentences, the SAP setting that fixes it, and the orders behind it.','Issue page: same invoice paid twice, 29 orders, ₹83.4 lakh')}
      {shot('case','Case',"One order's timeline: who did what, and when.",'One purchase order timeline by role')}
    </div>
    <div style="margin-top:20px">{shot('data_reconciliation','Data','23 source tables with their SAP equivalents, and an eight-point reconciliation against the ERP.','Source tables and reconciliation')}</div>
  </div>
</section>

<section class="part" id="findings">
  <div class="mono">The findings</div>
  <div>
    <h2>What a year of buying revealed.</h2>
    <p>76.5% of orders follow the ideal order of steps, across 122 distinct paths with a 77-day median cycle time. All amounts are before GST. The planted mistake rates are deliberately higher than a real company's, so every pattern appears within one year; the shape of the findings is what matters.</p>
    <div class="loss">
      <div><b class="big">₹3.6 Cr</b><span class="h">Money lost</span><dl>
        <div><dt>Billed for more than delivered</dt><dd>₹1.05 Cr</dd></div>
        <div><dt>Unrequested buying (estimated)</dt><dd>₹86 L</dd></div>
        <div><dt>Same invoice paid twice</dt><dd>₹83 L</dd></div>
        <div><dt>Charged above the agreed price</dt><dd>₹63 L</dd></div></dl></div>
      <div><b class="big">₹27.1 Cr</b><span class="h">Spend that skipped a check</span><dl>
        <div><dt>Large orders never approved</dt><dd>₹11.3 Cr</dd></div>
        <div><dt>Invoice booked before the goods</dt><dd>₹8.3 Cr</dd></div>
        <div><dt>Split, late-raised or changed orders</dt><dd>the rest</dd></div></dl></div>
      <div><b class="big">195</b><span class="h">Quality breaches on 176 orders</span><dl>
        <div><dt>Delivered close to expiry</dt><dd>68 orders</dd></div>
        <div><dt>Supplier Quality hadn't approved</dt><dd>45 orders</dd></div>
        <div><dt>Released by the store, not Quality</dt><dd>41 orders</dd></div></dl></div>
    </div>
  </div>
</section>

<section class="part">
  <div class="mono">What I learned</div>
  <div>
    <h2>What the build taught me.</h2>
    <div class="cards">
      <div><b>A process map can't see money</b>A ₹69 lakh order with no approval follows a perfectly normal path. That is why ProcessPro pairs the process model with business rules that check amounts, roles and dates.</div>
      <div><b>Exact-match controls fail on human typing</b>The ERP blocked 12 duplicate invoices and missed 17 that were retyped, <code>INV/25-26/0652</code> against <code>INV-25-26-0652</code>.</div>
      <div><b>Mistakes cascade</b>An invoice dated before its order starts the due-date clock early, so payment ends up late, with nobody planting it.</div>
      <div><b>Three fixes close most of it</b>Match the order and delivery before posting an invoice; hold payment on price or quantity differences; let Quality block unapproved suppliers and unreleased batches.</div>
    </div>
  </div>
</section>

<section class="part">
  <div class="mono">How I know it's right</div>
  <div>
    <h2>In a real company, accuracy means reconciliation.</h2>
    <p>Because the data is planted, I could grade every rule against the answer key, and check the tool's counts against the ERP itself.</p>
    <div class="figs" style="grid-template-columns:repeat(2,1fr)">
      <div><b>13 / 14</b><span>kinds of planted mistake found perfectly. Split orders, the one judgement call: 94%.</span></div>
      <div><b>8 / 8</b><span>counts reconcile with the ERP: orders, requests, approvals, receipts, releases, returns, invoices and payments.</span></div>
    </div>
  </div>
</section>

<section class="part">
  <div class="mono">For SAP readers</div>
  <div>
    <h2>Every object, mapped to SAP.</h2>
    <div class="scroll"><table class="map">
      <thead><tr><th>Step</th><th>In Odoo</th><th>In SAP</th></tr></thead>
      <tbody>
        <tr><td>Request</td><td>Purchase requisition (custom module)</td><td>EBAN</td></tr>
        <tr><td>Order</td><td>purchase_order / purchase_order_line</td><td>EKKO / EKPO</td></tr>
        <tr><td>Approval</td><td>Two-step approval, read from change history</td><td>Release strategy</td></tr>
        <tr><td>Quality release</td><td>Quarantine → Stock transfer</td><td>QM usage decision</td></tr>
        <tr><td>Invoice</td><td>Vendor bill</td><td>MIRO · RBKP</td></tr>
        <tr><td>Change history</td><td>mail_message / mail_tracking_value</td><td>CDHDR / CDPOS</td></tr>
      </tbody>
    </table></div>
  </div>
</section>

<section class="part">
  <div class="mono">What it shows</div>
  <div>
    <h2>What this project demonstrates.</h2>
    <div class="cards">
      <div><b>ERP implementation</b>Configured approvals, quarantine, batches and roles, and mapped every object to SAP.</div>
      <div><b>Pharma purchasing</b>Quality co-owns the process: approved suppliers per material, release before use, GMP.</div>
      <div><b>Process mining</b>Event-log design, discovery, conformance and reconciliation.</div>
      <div><b>Product</b>An interactive tool in a clean corporate style, built for walkthroughs.</div>
      <div><b>End-to-end ownership</b>From raw database tables to a live product.</div>
    </div>
    <div class="row" style="margin-top:28px">
      <a class="btn" href="https://processpro.shubhamnarang.in/" target="_blank" rel="noopener">Open the live app ↗</a>
      <a class="lnk" href="/#work">← All work</a>
    </div>
  </div>
</section>

</div>
</main>
''' + FOOT

MRP_APP = 'https://mrp.shubhamnarang.in/'
MRP = head('PlanPro case study | Shubham Narang','PlanPro works out what a pharma plant must make and buy, how much and when, nets against stock it may actually use, and sends the shortages into buying.','/work/planpro') + header('work') + f'''
<main>

<section class="case-head">
  <div class="wrap">
    <a class="back" href="/#work">← All work</a>
    <div class="mono rise" style="margin-top:20px">Case study · Product · Material planning, pharma manufacturing</div>
    <h1 class="rise d1">PlanPro</h1>
    <p class="lede rise d2">PlanPro works out what a pharma plant must make and buy, how much and when. It explodes every pack into batches and kilograms, counts only the stock the plant may actually use, and sends this week's shortages into buying as purchase orders.</p>
    <div class="row rise d3">
      <a class="btn" href="{MRP_APP}" target="_blank" rel="noopener">Open the live app ↗</a>
      <a class="lnk" href="#findings">Jump to the findings</a>
    </div>
    <div class="banner"><i></i>Aravelle Formulations is a fictional company. All data is synthetic, generated for this project.</div>
  </div>
</section>

<div class="wrap">
  {mshot('overview','Overview','One plan run: what is still to buy, what to make, the actions for Monday and what went to buying this week.','PlanPro overview: ₹26.05 crore still to buy, 630 production orders, 92 actions, ₹2.02 crore sent to buying')}
  <div class="figs" style="margin-top:40px" aria-label="Headline numbers">
    <div><b>₹28.1 Cr</b><span>of buying planned · 515 purchase proposals over 52 weeks</span></div>
    <div><b>630</b><span>production orders for packing and bulk</span></div>
    <div><b>₹19.1 L</b><span>of stock on the shelf the plan refused to count</span></div>
    <div><b>₹2.02 Cr</b><span>sent to buying this week as 18 purchase orders</span></div>
  </div>
</div>

<div class="wrap">

<section class="part">
  <div class="mono">The problem</div>
  <div>
    <h2>ProcessPro showed how a company buys. Planning answers the question that comes first: what to buy.</h2>
    <p>A plant forecasts how many packs the market will take. Everything inside the pack, from the tablets to the API, cartons and foil, has to be calculated from that number, week by week, against stock and orders already placed. That calculation is material requirements planning (MRP).</p>
    <p>The arithmetic is simple. Pharma is what breaks it: stock that is on the shelf but not yet released by Quality, materials that expire, batch sizes fixed when the process was validated, penicillin that may not share a room with anything else, government tenders that may or may not come, and new artwork that makes old cartons scrap.</p>
    <p class="quote">The maths is the easy part. The hard part is knowing which stock is real.</p>
  </div>
</section>

<section class="part">
  <div class="mono">The company</div>
  <div>
    <h2>The same fictional plant as ProcessPro, now planned a year ahead.</h2>
    <p>Aravelle Formulations makes tablets and capsules near Ahmedabad: 9 finished packs (one only for government tenders), 6 bulk products and 52 purchased materials, on 11 work centres, four of them a separate penicillin block. It runs on the same Odoo ERP whose buying ProcessPro mines.</p>
    <ol class="steps">
      <li><b>Demand</b>A 52-week forecast by therapy, consumed by distributor orders; export contracts; tenders only when won.</li>
      <li><b>Stock that counts</b>Released stock now, quarantine from its release date, never stock on hold, rejected or past its shelf life.</li>
      <li><b>Bill of materials</b>Pack into bulk, bulk into API and excipients, with batch yield, losses and API potency.</li>
      <li><b>Lot size and timing</b>Whole validated batches; vendor minimums capped by shelf life; lead time = vendor + import + QC release.</li>
      <li><b>Can the plant do it</b>Hours per work centre and week, changeovers, a separate penicillin block.</li>
      <li><b>Monday morning</b>Every exception becomes an action with an owner: expedite, postpone, cancel, approve, retest.</li>
      <li><b>Into buying</b>Requisitions by the planner, purchase orders by the buyer, approval at ₹10 lakh: the process ProcessPro mines.</li>
    </ol>
  </div>
</section>

<section class="part">
  <div class="mono">The approach</div>
  <div>
    <h2>Plan first, then execute in the ERP, then check against the plan.</h2>
    <p>Odoo Community has no MRP run, so I wrote the planning engine myself and kept the ERP as the system of record: it reads Odoo, and writes back only through the same business actions a person would use.</p>
    <ol class="steps">
      <li><b>Set up the plant</b>Products, two-level bills of materials, operations and work centres, a go-live stock take, and a week in the warehouse: receipts into quarantine, a rejected batch, holds and retest dates.<small>Odoo 17 · PostgreSQL · Docker</small></li>
      <li><b>Plan the demand</b>Seasonal forecasts by therapy, distributor orders, export contracts and a tender register, all from seeded settings.<small>Python</small></li>
      <li><b>Run MRP</b>Netting batch by batch, lot sizing, backward scheduling, exception messages, rough-cut capacity and a tender what-if.<small>Python · pandas · SQL</small></li>
      <li><b>Release</b>This week's proposals become requisitions raised by the planner and purchase orders created by the buyers, marked with the run.<small>Odoo XML-RPC</small></li>
      <li><b>Show</b>A seven-page app: overview, Monday list, demand, one material day by day, capacity, into buying, decisions.<small>Streamlit · Altair</small></li>
    </ol>
  </div>
</section>

<section class="part">
  <div class="mono">The product</div>
  <div>
    <h2>What the planner looks like.</h2>
    <div class="grid2">
      {mshot('monday','Monday list','Every exception as an action with an owner, urgent first.','Monday-morning list: 92 actions this week, by owner')}
      {mshot('material','One material','Stock, needs and orders day by day; stock on hold is shown but never counted.','Amoxicillin API: 1,775 kg released, 575 kg not counted, shortage until new stock arrives')}
      {mshot('capacity','Capacity','Load per work centre and week. The blister lines overflow in the monsoon; the penicillin block sits mostly idle.','Capacity heatmap of eleven work centres over 52 weeks')}
      {mshot('demand','Demand','Fever and infection medicines follow the monsoon; chronic medicines stay flat. Orders consume the forecast.','Weekly forecast of three products over 52 weeks')}
    </div>
    <div style="margin-top:20px">{mshot('buying','Into buying','This week: 36 requisitions became 18 purchase orders; orders of ₹10 lakh or more wait for the Purchase Head.',"Purchase orders created from this week's MRP proposals")}</div>
  </div>
</section>

<section class="part" id="findings">
  <div class="mono">The findings</div>
  <div>
    <h2>What a year's plan showed.</h2>
    <p>Run of 29 November 2026. All amounts are before GST. Planning settings such as yields, QC days and shift patterns are realistic estimates, stated openly in the project.</p>
    <div class="loss">
      <div><b class="big">₹19.1 L</b><span class="h">Stock not counted</span><dl>
        <div><dt>Batches on hold or rejected</dt><dd>3</dd></div>
        <div><dt>Amoxicillin API on hold</dt><dd>575 kg</dd></div>
        <div><dt>Shortage it created</dt><dd>from 30 Nov</dd></div></dl></div>
      <div><b class="big">92</b><span class="h">Actions for Monday</span><dl>
        <div><dt>For buyers</dt><dd>74</dd></div>
        <div><dt>Buyer and planner together</dt><dd>13</dd></div>
        <div><dt>Approvals for the Purchase Head</dt><dd>5</dd></div></dl></div>
      <div><b class="big">₹65.8 L</b><span class="h">Open tender, if won</span><dl>
        <div><dt>Packs over three deliveries</dt><dd>2 lakh</dd></div>
        <div><dt>To order before the result</dt><dd>₹14.1 L</dd></div>
        <div><dt>Of which tender-only</dt><dd>₹3.9 L</dd></div></dl></div>
    </div>
  </div>
</section>

<section class="part">
  <div class="mono">What I learned</div>
  <div>
    <h2>What the build taught me.</h2>
    <div class="cards">
      <div><b>Usable, not on hand</b>Quarantine is supply with a date, not stock. QC cannot be rushed, only prioritised, so MRP has to plan around it.</div>
      <div><b>Batch sizes must match</b>One Amoxicillin bulk batch gives 492,500 good capsules; a 5,000-pack packing batch needs 502,500. Packing 4,900 packs lets one bulk batch fill one packing batch.</div>
      <div><b>Expiry is decided at ordering time</b>When a vendor's minimum is more than the plant can use before expiry, the tool orders it and shows the scrap, so the planner decides on the numbers.</div>
      <div><b>Segregation has a price</b>The penicillin block runs at 10–20% of its hours. That idle capacity is the real cost of GMP segregation, and why companies run campaigns or outsource.</div>
    </div>
  </div>
</section>

<section class="part">
  <div class="mono">How I know it's right</div>
  <div>
    <h2>Tests that are themselves tested.</h2>
    <p>The engine is checked against hand-worked examples, Odoo is checked against the plan, and a rerun on the same day must propose nothing twice. Then I broke each planning rule in the code on purpose to prove a test catches it.</p>
    <div class="figs" style="grid-template-columns:repeat(2,1fr)">
      <div><b>17 / 17</b><span>planning rules, broken one at a time on purpose, caught by a failing test.</span></div>
      <div><b>6 / 6</b><span>end-to-end checks: the plan regenerates identically, loading is idempotent, a new run equals the last, all 49 tests pass.</span></div>
    </div>
  </div>
</section>

<section class="part">
  <div class="mono">For SAP readers</div>
  <div>
    <h2>Every object, mapped to SAP.</h2>
    <div class="scroll"><table class="map">
      <thead><tr><th>Step</th><th>Here</th><th>In SAP</th></tr></thead>
      <tbody>
        <tr><td>Forecast</td><td>Weekly forecast by product</td><td>Planned independent requirements · MD61</td></tr>
        <tr><td>Orders consume forecast</td><td>Plan the larger of forecast and orders</td><td>Planning strategy 40</td></tr>
        <tr><td>Recipe</td><td>Bill of materials and operations in Odoo</td><td>BOM CS01 · master recipe C201</td></tr>
        <tr><td>MRP run</td><td>Planning engine reading Odoo</td><td>MD01 · stock/requirements list MD04</td></tr>
        <tr><td>Stock status</td><td>Quarantine / Stock / On hold / Rejected</td><td>Quality inspection / unrestricted / blocked</td></tr>
        <tr><td>Exceptions</td><td>Monday list</td><td>Exception messages · MD06</td></tr>
        <tr><td>Capacity</td><td>Load per work centre and week</td><td>CM01 · CM25</td></tr>
        <tr><td>Into buying</td><td>Requisition → purchase order</td><td>EBAN · ME59N · EKKO / EKPO</td></tr>
      </tbody>
    </table></div>
  </div>
</section>

<section class="part">
  <div class="mono">What it shows</div>
  <div>
    <h2>What this project demonstrates.</h2>
    <div class="cards">
      <div><b>Supply-chain planning</b>Demand, bills of materials, netting, lot sizing, lead times, exceptions and capacity.</div>
      <div><b>Pharma operations</b>Quality status, shelf life, validated batches, penicillin segregation, tenders and artwork changes.</div>
      <div><b>ERP implementation</b>Manufacturing set up in Odoo, every write through business actions as the real user, mapped to SAP.</div>
      <div><b>Engineering discipline</b>Tests against hand-worked examples, and mutation checks that prove the tests work.</div>
      <div><b>End-to-end ownership</b>From planning rules to purchase orders in the ERP and a live app.</div>
    </div>
    <div class="row" style="margin-top:28px">
      <a class="btn" href="{MRP_APP}" target="_blank" rel="noopener">Open the live app ↗</a>
      <a class="lnk" href="/work/processpro">ProcessPro, the buying side →</a>
      <a class="lnk" href="/#work">← All work</a>
    </div>
  </div>
</section>

</div>
</main>
''' + FOOT

FG_APP='https://fingenie.shubhamnarang.in'
FG = head('Fin Genie case study | Shubham Narang','Fin Genie is a phone app for shared household spending: it reads bank SMS alerts through an iPhone Shortcut, files each payment, says what to act on this month, and keeps a Rule 1 watchlist of Indian stocks.','/work/fingenie') + header('work') + f'''
<main>

<section class="case-head">
  <div class="wrap">
    <a class="back" href="/#work">← All work</a>
    <div class="mono rise" style="margin-top:20px">Case study · Product · Personal finance, India</div>
    <h1 class="rise d1">Fin Genie</h1>
    <p class="lede rise d2">Fin Genie is a phone app for a household's shared spending. It reads bank SMS alerts on its own, files each payment under a category, and tells two partners what to act on this month. Its Invest tab runs a Rule 1 watchlist of Indian stocks.</p>
    <div class="row rise d3">
      <a class="btn" href="{FG_APP}" target="_blank" rel="noopener">Open the live app ↗</a>
      <a class="lnk" href="#capture">How SMS capture works</a>
      <a class="lnk" href="#invest">How the investing works</a>
    </div>
    <div class="banner"><i></i>Screens show demo mode: a sample household with generated data, stored only in the browser.</div>
  </div>
</section>

<div class="wrap">
  {shot('overview','Home','The month so far, what to act on, and where the money went.','Fin Genie home screens: spending summary, insights to act on, and spending charts','fingenie')}
  <div class="figs" style="margin-top:40px" aria-label="At a glance">
    <div><b>4</b><span>ways in: bank SMS, a pasted SMS, by hand, or a statement CSV</span></div>
    <div><b>8</b><span>kinds of insight, from budget pace to recurring charges</span></div>
    <div><b>5</b><span>banks' SMS formats tested: HDFC, ICICI, SBI, Axis, Kotak</span></div>
    <div><b>₹0</b><span>to run: free tiers of Supabase and Vercel</span></div>
  </div>
</div>

<div class="wrap">

<section class="part">
  <div class="mono">The problem</div>
  <div>
    <h2>Two people, two phones, several bank accounts, one household budget.</h2>
    <p>Most couples can say what they earn. Far fewer can say where last month's money went, because spending is split across two people, a few accounts and a couple of cards, and nobody sees the whole picture until the statement arrives.</p>
    <p>Expense apps ask you to type every payment in. That works for a week. After that the data has gaps, and an app with gaps can't tell you anything you'd act on.</p>
    <p class="quote">The bank already writes down every payment. It sends it to your phone as an SMS.</p>
  </div>
</section>

<section class="part" id="capture">
  <div class="mono">How capture works</div>
  <div>
    <h2>From a bank SMS to a filed transaction, with nobody typing.</h2>
    <p>An iPhone can't hand SMS to a web app directly, but the Shortcuts app can run an automation when a message arrives. Fin Genie uses that as its way in.</p>
    <ol class="steps">
      <li><b>Bank SMS</b>The bank sends an alert for a debit, a card spend or a credit.</li>
      <li><b>iPhone Shortcut</b>An automation fires on messages that say debited, spent, sent or credited.<small>iOS Shortcuts</small></li>
      <li><b>Ingest</b>It posts the text with that person's own key, which they can rotate in Settings.<small>Supabase Edge Function</small></li>
      <li><b>Parse</b>Amount, merchant, account and date are read from the message.<small>TypeScript · unit tested</small></li>
      <li><b>Categorise</b>Learned merchant rules first, then a keyword guess, otherwise it waits under Needs category.</li>
      <li><b>Save and sync</b>The same alert posted twice is stored once. Both phones update live.<small>Postgres · Realtime</small></li>
    </ol>
    <p style="margin-top:24px"><strong>Knowing what to skip matters as much as reading.</strong> OTPs, reminders such as "will be debited", collect requests and failed transactions are ignored. So are credit-card bill payments, because the card spends were already counted when they happened.</p>
    <div style="margin-top:20px">{shot('capture','Paste an SMS','Without the Shortcut, the same parser reads a pasted message and fills in amount, merchant and category.','A bank SMS pasted into Fin Genie and turned into a ₹250 Food &amp; Dining payment to Swiggy','fingenie')}</div>
  </div>
</section>

<section class="part">
  <div class="mono">The insights</div>
  <div>
    <h2>A dashboard that says what to do, not only what happened.</h2>
    <p>The home screen leads with a short list of things to act on. Each one comes from a plain rule over your own history.</p>
    <div class="cards">
      <div><b>On pace to overshoot</b>A category's spend so far, plus what you usually spend in the rest of the month, against its budget. Based on the last three months, so rent on the 5th doesn't look like a crisis.</div>
      <div><b>Category up</b>A category well above its usual level at the same point in the month.</div>
      <div><b>Habits</b>The same merchant six or more times this month, with what skipping a quarter of those would save.</div>
      <div><b>Large one-offs</b>A spend several times the category's typical amount that isn't a regular monthly payment.</div>
      <div><b>Recurring charges</b>Same merchant, similar amount, about the same day, two months running. Shown as a yearly cost, with new ones flagged.</div>
      <div><b>Savings rate</b>Income minus projected spend, over income. SIPs, FDs and other savings don't count as spending.</div>
      <div><b>Safe to spend per day</b>Budget left divided by days left.</div>
      <div><b>Needs a category</b>Unknown merchants from SMS or imports. Tag one once and every future payment to it is filed automatically.</div>
    </div>
    <div style="margin-top:28px">{shot('tracking','Activity and budgets','Every transaction with who paid, and each budget with a marker for where an even pace would be today.','Fin Genie activity list and budget screen','fingenie')}</div>
  </div>
</section>

<section class="part">
  <div class="mono">The stack</div>
  <div>
    <h2>A phone app without an app store.</h2>
    <p>Fin Genie is a web app you add to the home screen from Safari. It installs like an app, runs full screen, and updates on every deploy.</p>
    <div class="scroll"><table class="map">
      <thead><tr><th>Layer</th><th>Choice</th><th>Why</th></tr></thead>
      <tbody>
        <tr><td>App</td><td>React, TypeScript, Tailwind, Recharts; installable PWA</td><td>One codebase for both iPhones, no review queue</td></tr>
        <tr><td>Data and logins</td><td>Supabase Postgres, Mumbai region</td><td>Row-level security keeps each household's data to its own members</td></tr>
        <tr><td>Live sync</td><td>Supabase Realtime</td><td>A payment one partner makes shows on the other's phone</td></tr>
        <tr><td>SMS ingest</td><td>Supabase Edge Function</td><td>The Shortcut authenticates with a personal key only its owner can read</td></tr>
        <tr><td>Daily stock check</td><td>pg_cron, Edge Functions, pg_net</td><td>Works in batches of 50 stocks so each call stays inside the function's CPU limit, then sends one digest</td></tr>
        <tr><td>Alerts</td><td>Telegram bot</td><td>Each person links their own bot; its token stays on the server</td></tr>
        <tr><td>Hosting</td><td>Vercel, at fingenie.shubhamnarang.in</td><td>Every push to main deploys</td></tr>
        <tr><td>Tests</td><td>Vitest</td><td>SMS parser, insight rules, statement import and the Rule 1 maths are tested as pure functions</td></tr>
      </tbody>
    </table></div>
  </div>
</section>

<section class="part">
  <div class="mono">What I learned</div>
  <div>
    <h2>What the build taught me.</h2>
    <div class="cards">
      <div><b>The best input is no input</b>Reading data that already exists beats asking busy people to type it in, however good the form is.</div>
      <div><b>Monthly averages mislead</b>Spending is lumpy. Comparing against your own pattern at the same day of the month gives warnings you can trust.</div>
      <div><b>Not every alert is spending</b>A card bill payment looks like a big debit, but counting it would count the same spends twice.</div>
      <div><b>Office networks block more than you think</b>Where <code>*.supabase.co</code> is blocked, the app switches itself to a route through its own domain and checks for new entries every 30 seconds instead.</div>
    </div>
  </div>
</section>

<section class="part" id="invest">
  <div class="mono">Investing</div>
  <div>
    <h2>Rule 1 investing for Indian stocks, built in.</h2>
    <p>The Invest tab applies Phil Town's Rule 1 method to NSE and BSE stocks. Company figures come from a Screener.in Excel export that the app reads in the browser; prices update every trading day. The numbers cover the Moat and the price; Meaning and Management stay judgment calls, with prompts in each stock's notes. The statuses are a checklist, not investment advice.</p>
    <div style="margin-top:28px">{shot('invest','Buy and Mine','The Buy tab with the three conditions Rule 1 waits for, and the Mine tab with what the household holds.','Fin Genie Invest tab: a sample stock in the buy zone, and sample holdings with returns against the Nifty 50','fingenie')}</div>
    <div class="cards">
      <div><b>The Big Five</b>Return on capital, equity, earnings, sales and cash, each growing 10% a year or more over 10, 5, 3 and 1 years. Banks, lenders and insurers are judged on return on equity instead.</div>
      <div><b>Sticker and safety price</b>A fair value from growth and a future PE at a 15% yearly return, a buy price at half of it, and Payback Time at today's price.</div>
      <div><b>The three tools</b>A 10-day moving average, MACD and Stochastic on daily prices, to time the entry once the price is right.</div>
      <div><b>One status per stock</b>Buy, Buy zone, Hold, Sell, Not Rule 1 or No data, worked out by the same rules in the app and on the server.</div>
      <div><b>A wider hunting ground</b>The Nifty 50 in one tap. For the Next 50 and Midcap 150, a Screener screen runs first and only the companies that pass get uploaded.</div>
      <div><b>A check after market close</b>Every weekday a scheduled job rechecks the whole list and sends the status changes to Telegram.</div>
      <div><b>Real buys and sells</b>Record real buys and sells; returns (XIRR after a year) against the same money in the Nifty 50. Statuses ignore what you hold.</div>
      <div><b>Stale files flagged</b>Rule 1 uses yearly figures, so a company's file is flagged once its next annual results are due.</div>
    </div>
    <div class="row" style="margin-top:28px">
      <a class="btn" href="{FG_APP}" target="_blank" rel="noopener">Open the live app ↗</a>
      <a class="lnk" href="/#work">← All work</a>
    </div>
  </div>
</section>

</div>
</main>
''' + FOOT

NF = head('Page not found | Shubham Narang','This page does not exist.','/404',noindex=True) + header('') + '''
<main>
<section class="page-head" style="padding-bottom:0">
  <div class="wrap">
    <div class="mono">404</div>
    <h1>This page doesn't exist yet.</h1>
    <div class="row" style="margin-top:28px"><a class="btn" href="/">Go to Work</a><a class="lnk" href="/writing">Writing</a><a class="lnk" href="/about">About</a></div>
  </div>
</section>
</main>
''' + FOOT

def tl(when, what, where, detail=''):
    return f'<li><span class="when">{when}</span><span class="what"><b>{what}</b><span class="org">{where}</span>' + (f'<span class="det">{detail}</span>' if detail else '') + '</span></li>'

ABOUT = head('About | Shubham Narang','About Shubham Narang: background, career, education, skills and certifications.','/about').replace('<link rel="stylesheet" href="/assets/site.css">','<link href="https://fonts.googleapis.com/css2?family=Bangers&display=swap" rel="stylesheet">\n<link rel="stylesheet" href="/assets/site.css">') + header('about') + f"""
<main>

<section class="about-head">
  <div class="wrap">
    <div>
      <div class="mono rise">About</div>
      <h1 class="rise d1">Engineer by training, operations by study, <mark>data by choice.</mark></h1>
      <p class="rise d2">I'm Shubham. I work on enterprise data and AI: getting a large business to agree on its numbers and putting them in front of the people who decide. Outside work I build products of my own, end to end.</p>
      <div class="row rise d3">
        <a class="btn" href="/#work">See the work</a>
        <a class="lnk" href="/cv/Shubham_Narang_CV.pdf" target="_blank" rel="noopener">Download CV ↓</a>
      </div>
    </div>
    <figure class="pop rise d1">
      <span class="bubble" aria-hidden="true">Hi, I'm Shubham!</span>
      <div class="panel"><img src="/images/portrait.webp" width="800" height="800" alt="Pop-art portrait of Shubham Narang"></div>
    </figure>
  </div>
</section>

<div class="wrap">

<section class="part">
  <div class="mono">Career</div>
  <div>
    <ol class="tl">
      {tl('2026 to now','Digital Transformation Manager','Mahindra Group · Chandigarh','Enterprise data platform, C-suite dashboards, in-house BI, conversational AI and ML forecasting.')}
      {tl('2022 to 2026','Business Analytics Analyst','IBM · Noida','Process mining and analytics for Fortune 500 clients.')}
      {tl('2017 to 2019','Sr. Engineer, Data &amp; Delivery','Larsen &amp; Toubro, Defence','Defence programme delivery and procurement digitisation.')}
    </ol>
  </div>
</section>

<section class="part">
  <div class="mono">Education</div>
  <div>
    <ol class="tl">
      {tl('2020 to 2022','MBA, Operations &amp; Data Sciences','NMIMS, Mumbai')}
      {tl('2013 to 2017','B.Tech, Mechatronics, Robotics &amp; Automation','UPES, Dehradun')}
    </ol>
  </div>
</section>

<section class="part">
  <div class="mono">Skills</div>
  <div>
    <div class="chips">
      <span class="hot">AI strategy</span><span class="hot">Business transformation</span><span class="hot">Process mining</span>
      <span class="hot">Power BI</span><span>Celonis</span><span>Tableau</span><span>Python · pandas</span><span>SQL</span><span>Streamlit</span>
    </div>
  </div>
</section>

<section class="part">
  <div class="mono">Certifications</div>
  <div>
    <ul class="list compact" style="border-top:1px solid var(--rule)">
      <li><div class="item"><span class="t">Google Cloud Digital Leader</span><span class="d">Google Cloud</span><span class="m"></span></div></li>
      <li><div class="item"><span class="t">AWS Certified Cloud Practitioner</span><span class="d">Amazon Web Services</span><span class="m"></span></div></li>
      <li><div class="item"><span class="t">Power BI Data Analyst</span><span class="d">Microsoft</span><span class="m"></span></div></li>
      <li><div class="item"><span class="t">Lean Six Sigma Green Belt</span><span class="d"></span><span class="m"></span></div></li>
    </ul>
  </div>
</section>

</div>
</main>
""" + FOOT

for path,content in [('about.html',ABOUT),('index.html',INDEX),('writing.html',WRITING),('work/processpro.html',PP),('work/planpro.html',MRP),('work/fingenie.html',FG),('404.html',NF)]:
    open(f'{ROOT}/{path}','w',encoding='utf-8').write(content)
    print(path,len(content))

# agent-readable layer: Markdown copies, llms.txt, JSON-LD, robots.txt, sitemap.xml, cv.json
import runpy
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),'build_agent.py'), run_name='__main__')

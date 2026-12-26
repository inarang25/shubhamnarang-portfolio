"""Agent-readable layer for shubhamnarang.in, run after build_site.py (which calls it).

Writes, from the generated HTML pages:
  - a Markdown copy of each page (index.md, about.md, writing.md, work/*.md)
  - llms.txt (curated index for AI assistants) and llms-full.txt (every page's Markdown)
  - JSON-LD structured data and a Markdown alternate link in each page's <head>
  - robots.txt and sitemap.xml
  - cv.json (JSON Resume; same facts as the master CV, without the phone number)

The contact address is read from the built home page (the footer's copy button), so it lives in one place.
"""
import json, os, re, subprocess, sys, html, datetime

ROOT = sys.argv[1]
SITE = 'https://www.shubhamnarang.in'
TODAY = datetime.date.today().isoformat()
PERSON_ID = SITE + '/#person'
LINKEDIN = 'https://www.linkedin.com/in/shubhamnarang25'
GITHUB = 'https://github.com/inarang25'
CV_PDF = SITE + '/cv/Shubham_Narang_CV.pdf'

# (url path, html file, markdown file, schema type of the page)
PAGES = [
    ('/', 'index.html', 'index.md', 'ProfilePage'),
    ('/about', 'about.html', 'about.md', 'AboutPage'),
    ('/writing', 'writing.html', 'writing.md', 'CollectionPage'),
]
for f in sorted(os.listdir(os.path.join(ROOT, 'work'))):
    if f.endswith('.html'):
        slug = f[:-5]
        PAGES.append((f'/work/{slug}', f'work/{f}', f'work/{slug}.md', 'Article'))


def read(rel):
    return open(os.path.join(ROOT, rel), encoding='utf-8').read()


def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(text)


def meta(page, name):
    m = re.search(r'<meta name="%s" content="([^"]*)"' % name, page)
    return html.unescape(m.group(1)) if m else ''


def title_of(page):
    return html.unescape(re.search(r'<title>([^<]*)</title>', page).group(1))


def lastmod(rel):
    try:
        out = subprocess.run(['git', '-C', ROOT, 'log', '-1', '--format=%cs', '--', rel],
                             capture_output=True, text=True).stdout.strip()
        return out or TODAY
    except OSError:
        return TODAY


INDEX_HTML = read('index.html')
CONTACT = re.search(r'data-email="([^"]+)"', INDEX_HTML).group(1)


# ---------- products, read from the home page so this never drifts from it ----------
def products(index_html):
    out = []
    for art in re.findall(r'<article class="feature">(.*?)</article>', index_html, flags=re.S):
        name = html.unescape(re.search(r'<h3>(.*?)</h3>', art).group(1))
        label = html.unescape(re.sub(r'<[^>]+>', '', re.search(r'<div class="mono">(.*?)</div>', art).group(1)))
        paras = [html.unescape(re.sub(r'<[^>]+>', '', p)).strip() for p in re.findall(r'<p>(.*?)</p>', art, flags=re.S)]
        case = re.search(r'href="(/work/[a-z0-9-]+)"', art)
        live = re.findall(r'href="(https?://[^"]+)"', art)
        out.append({
            'name': name, 'label': label, 'summary': paras[0] if paras else '',
            'case': SITE + case.group(1) if case else None,
            'case_md': SITE + case.group(1) + '.md' if case else None,
            'live': live[0] if live else None,
        })
    return out


CATEGORY = {'ProcessPro': 'BusinessApplication', 'PlanPro': 'BusinessApplication',
            'nurchur.in': 'HealthApplication', 'Fin Genie': 'FinanceApplication'}


# ---------- JSON-LD ----------
def person():
    return {
        '@type': 'Person', '@id': PERSON_ID, 'name': 'Shubham Narang', 'url': SITE + '/',
        'image': SITE + '/images/portrait.png', 'jobTitle': 'Digital Transformation Manager',
        'worksFor': {'@type': 'Organization', 'name': 'Mahindra Group'},
        'alumniOf': [{'@type': 'CollegeOrUniversity', 'name': 'NMIMS, Mumbai'},
                     {'@type': 'CollegeOrUniversity', 'name': 'UPES, Dehradun'}],
        'address': {'@type': 'PostalAddress', 'addressLocality': 'Chandigarh', 'addressCountry': 'IN'},
        'email': 'mailto:' + CONTACT, 'sameAs': [LINKEDIN, GITHUB],
        'knowsAbout': ['Digital transformation', 'AI strategy', 'Process mining', 'Celonis', 'Power BI',
                       'Material requirements planning', 'Procure-to-pay', 'ERP', 'SAP', 'Odoo',
                       'Python', 'SQL', 'Product management'],
        'hasCredential': [{'@type': 'EducationalOccupationalCredential', 'name': n} for n in [
            'Google Cloud Digital Leader', 'AWS Certified Cloud Practitioner',
            'Microsoft Certified: Power BI Data Analyst', 'Google Data Analytics Professional Certificate',
            'Lean Six Sigma Green Belt']],
    }


def app(p):
    a = {'@type': 'SoftwareApplication', 'name': p['name'], 'description': p['summary'],
         'applicationCategory': CATEGORY.get(p['name'], 'BusinessApplication'), 'operatingSystem': 'Web',
         'author': {'@id': PERSON_ID}, 'creator': {'@id': PERSON_ID}}
    if p['live']:
        a['url'] = p['live']
    if p['case']:
        a['subjectOf'] = {'@type': 'Article', 'url': p['case']}
    return a


def jsonld(path, kind, page, prods):
    url = SITE + path
    graph = [person(), {'@type': 'WebSite', '@id': SITE + '/#website', 'url': SITE + '/',
                        'name': 'Shubham Narang', 'author': {'@id': PERSON_ID}, 'inLanguage': 'en'}]
    node = {'@type': kind, 'url': url, 'name': title_of(page), 'description': meta(page, 'description'),
            'isPartOf': {'@id': SITE + '/#website'}, 'dateModified': TODAY}
    if kind in ('ProfilePage', 'AboutPage'):
        node['mainEntity'] = {'@id': PERSON_ID}
    if kind == 'ProfilePage':
        node['hasPart'] = {'@type': 'ItemList', 'name': 'Products',
                           'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'item': app(p)}
                                               for i, p in enumerate(prods)]}
    if kind == 'Article':
        node['@type'] = 'TechArticle'
        node['headline'] = title_of(page).split(' | ')[0]
        node['author'] = {'@id': PERSON_ID}
        match = [p for p in prods if p['case'] == url]
        if match:
            node['about'] = app(match[0])
    graph.append(node)
    return {'@context': 'https://schema.org', '@graph': graph}


def inject_head(page, block):
    page = re.sub(r'\n<link rel="alternate" type="text/markdown"[^>]*>', '', page)
    page = re.sub(r'\n<script type="application/ld\+json">.*?</script>', '', page, flags=re.S)
    return page.replace('\n</head>', ('\n' + block if block else '') + '\n</head>', 1)


# ---------- Markdown copies ----------
def to_markdown(path, page):
    main = re.search(r'<main>(.*?)</main>', page, flags=re.S).group(1)
    main = re.sub(r'<svg.*?</svg>', '', main, flags=re.S)
    main = re.sub(r'<div class="logos[^"]*".*?</ul>\s*</div>', '', main, flags=re.S)
    main = main.replace('href="/', f'href="{SITE}/').replace('src="/', f'src="{SITE}/')
    main = re.sub(r'<span class="mono">\d+</span>', '', main)            # section numbers ("01") read as noise
    main = re.sub(r'</b>\s*<(span|small)', r'</b> <\1', main)             # "₹3.6 Cr" + label: keep a space
    main = re.sub(r'(</b>)(\s*)([A-Za-z])', r'\1 \3', main)
    for n in (5, 4, 3, 2, 1):                                                # one H1 per copy: shift the page's headings down
        main = re.sub(r'<(/?)h%d([ >])' % n, r'<\1h%d\2' % (n + 1), main)
    md = subprocess.run(['pandoc', '-f', 'html', '-t', 'gfm-raw_html', '--wrap=none'],
                        input=main, capture_output=True, text=True, check=True).stdout
    md = re.sub(r'\n{3,}', '\n\n', md).strip()
    head = (f"# {title_of(page).split(' | ')[0]}\n\n> {meta(page, 'description')}\n\n"
            f"Source: {SITE}{path} · Markdown copy for AI assistants · Updated {TODAY}\n\n")
    tail = (f"\n\n## Contact\n\n- Email: {CONTACT}\n- LinkedIn: {LINKEDIN}\n- GitHub: {GITHUB}\n"
            f"- CV: {CV_PDF} (PDF), {SITE}/cv.json (JSON Resume)\n")
    return head + md + tail


# ---------- llms.txt ----------
def list_rows(index_html, heading):
    sec = re.search(r'<h2><span class="mono">\d+</span>%s</h2>.*?<ul class="list[^"]*">(.*?)</ul>' % re.escape(heading),
                    index_html, flags=re.S)
    out = []
    for li in re.findall(r'<li>(.*?)</li>', sec.group(1), flags=re.S) if sec else []:
        t = re.search(r'<span class="t">(.*?)</span>', li, flags=re.S).group(1)
        t = html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'<small>.*?</small>', '', t))).strip()
        d = html.unescape(re.sub(r'<[^>]+>', '', re.search(r'<span class="d">(.*?)</span>', li, flags=re.S).group(1))).strip()
        href = re.search(r'href="(https?://[^"]+)"', li)
        out.append(f"- [{t}]({href.group(1)}): {d}" if href else f"- {t}: {d}")
    return out


def llms(prods, index_html):
    lines = [
        '# Shubham Narang', '',
        '> Digital Transformation Manager at Mahindra Group, based in Chandigarh, India. Leads enterprise data and AI work, '
        'and builds products end to end: process mining, material planning, consumer and finance apps.', '',
        'Background: mechatronics engineer (UPES), defence programme delivery at Larsen & Toubro, MBA in Operations and Data '
        'Science (NMIMS), four years of process mining and analytics at IBM for Fortune 500 clients, now enterprise data and '
        'AI at Mahindra Group. Every page below has a Markdown copy. The sample company in ProcessPro and PlanPro (Aravelle '
        'Formulations) is fictional and its data synthetic.', '',
        '## Products', '']
    for p in prods:
        line = f"- [{p['name']}]({p['case_md'] or p['live']}): {p['summary']}"
        if p['live']:
            line += f" Live app: {p['live']}"
        lines.append(line)
    lines += ['', '## Enterprise transformation', ''] + list_rows(index_html, 'Enterprise transformation')
    lines += ['', '## Analytics studies', ''] + list_rows(index_html, 'Analytics studies')
    lines += ['', '## Data science and experiments', ''] + list_rows(index_html, 'Data science &amp; experiments')
    lines += ['', '## Pages', '',
              f'- [Home]({SITE}/index.md): intro and all work by category',
              f'- [About]({SITE}/about.md): career, education, skills and certifications',
              f'- [Writing]({SITE}/writing.md): notes and essays (first ones in preparation)']
    lines += [f"- [{p['name']} case study]({p['case_md']})" for p in prods if p['case_md']]
    lines += ['', '## Machine-readable', '',
              f'- [CV as JSON Resume]({SITE}/cv.json)', f'- [CV as PDF]({CV_PDF})',
              f'- [Sitemap]({SITE}/sitemap.xml)', '',
              '## Contact', '', f'- Email: {CONTACT}', f'- LinkedIn: {LINKEDIN}', f'- GitHub: {GITHUB}', '',
              '## Optional', '', f'- [Full text of every page]({SITE}/llms-full.txt)', '']
    return '\n'.join(lines)


# ---------- cv.json (JSON Resume) ----------
def cv(prods):
    proj = []
    for p in prods:
        e = {'name': p['name'], 'description': p['summary']}
        if p['live']:
            e['url'] = p['live']
        if p['case']:
            e['caseStudy'] = p['case']
        proj.append(e)
    return {
        '$schema': 'https://raw.githubusercontent.com/jsonresume/resume-schema/v1.0.0/schema.json',
        'basics': {
            'name': 'Shubham Narang', 'label': 'Digital & AI Transformation Manager', 'email': CONTACT,
            'url': SITE + '/', 'image': SITE + '/images/portrait.png',
            'summary': 'Six years of experience driving digital and AI transformation across consulting and corporate '
                       'environments. Currently leading a 250+ KPI intelligence suite at Mahindra Group, working directly '
                       'with the CEO and CIO, alongside conversational AI on the group\u2019s data platform and an ML demand '
                       'forecasting pilot. Previously delivered '
                       'measurable transformation outcomes for Global Fortune 500 clients at IBM across manufacturing, '
                       'retail fuel and aerospace. Builds and ships products independently.',
            'location': {'city': 'Chandigarh', 'countryCode': 'IN'},
            'profiles': [{'network': 'LinkedIn', 'username': 'shubhamnarang25', 'url': LINKEDIN},
                         {'network': 'GitHub', 'username': 'inarang25', 'url': GITHUB}],
        },
        'work': [
            {'name': 'Mahindra Group', 'position': 'Manager, Digital & AI Transformation', 'location': 'Chandigarh',
             'startDate': '2026-02',
             'highlights': [
                 'Lead Project Vihan, the group\u2019s single source of truth for executive decisions: unifying data from 10 '
                 'business functions on BigQuery and governing 250+ KPIs behind C-suite dashboards reviewed monthly by the CEO '
                 'and weekly by the CIO',
                 'Drive the shift from a licensed BI tool to Mahindra\u2019s in-house visualisation platform for about 500 users, '
                 'eliminating up to Rs 20 lakh in annual licence spend and bringing analytics capability in-house',
                 'Pioneer conversational AI on the enterprise data platform: engineer the semantic layer (table and column '
                 'definitions across BigQuery) and the prompts that let business leaders query enterprise data in plain English',
                 'Spearhead demand.ai, an ML demand forecasting engine fusing market data, sentiment and climate signals such as '
                 'rainfall and reservoir levels']},
            {'name': 'IBM', 'position': 'Business Analytics Analyst', 'location': 'Noida',
             'startDate': '2022-06', 'endDate': '2026-01',
             'highlights': [
                 'Led digital transformation engagements for Global Fortune 500 clients in manufacturing, retail fuel and '
                 'aerospace procurement, using Celonis process mining and Power BI',
                 'Delivered 15% efficiency gains, 10-15% faster operational cycle times and 8% cost savings across client programmes',
                 'Translated C-suite priorities into data products that shaped business-unit decisions']},
            {'name': 'Larsen & Toubro (Defence)', 'position': 'Sr. Engineer, Data & Delivery', 'location': 'Coimbatore',
             'startDate': '2017-08', 'endDate': '2019-08',
             'highlights': [
                 'Orchestrated delivery of a Rs 50 crore defence programme, synchronising milestones between manufacturing units and DRDO',
                 'Digitised procurement and supplier evaluation, reducing operational costs by 10%']},
        ],
        'education': [
            {'institution': 'NMIMS, Mumbai', 'studyType': 'MBA', 'area': 'Operations & Data Science',
             'startDate': '2020', 'endDate': '2022'},
            {'institution': 'UPES, Dehradun', 'studyType': 'B.Tech.', 'area': 'Mechatronics',
             'startDate': '2013', 'endDate': '2017'},
        ],
        'certificates': [
            {'name': 'Google Cloud Digital Leader', 'issuer': 'Google Cloud'},
            {'name': 'AWS Certified Cloud Practitioner', 'issuer': 'Amazon Web Services'},
            {'name': 'Microsoft Certified: Power BI Data Analyst', 'issuer': 'Microsoft'},
            {'name': 'Google Data Analytics Professional Certificate', 'issuer': 'Google'},
            {'name': 'Lean Six Sigma Green Belt', 'issuer': 'KPMG'},
        ],
        'skills': [
            {'name': 'Transformation & Strategy', 'keywords': ['Digital transformation', 'AI strategy', 'Business process redesign',
                                                               'KPI governance', 'Executive dashboard design', 'Change management',
                                                               'Conversational AI and prompt engineering']},
            {'name': 'Analytics & Delivery', 'keywords': ['Process mining (Celonis, PM4Py)', 'Power BI', 'Power Query', 'SQL', 'BigQuery',
                                                          'Python (pandas)', 'Streamlit', 'Agile/Scrum', 'Lean Six Sigma']},
            {'name': 'Platforms & Cloud', 'keywords': ['AWS', 'Google Cloud', 'Microsoft Power Platform', 'Odoo ERP',
                                                       'PostgreSQL', 'Docker']},
        ],
        'projects': proj,
        'meta': {'canonical': SITE + '/cv.json', 'lastModified': TODAY,
                 'note': 'Public copy of the CV. Phone number withheld; contact by email or LinkedIn.'},
    }


# ---------- run ----------
prods = products(INDEX_HTML)
full = []
for path, rel, md_rel, kind in PAGES:
    page = read(rel)
    md = to_markdown(path, page)
    write(md_rel, md)
    full.append(md)
    block = (f'<link rel="alternate" type="text/markdown" href="/{md_rel}" title="Markdown copy">\n'
             f'<script type="application/ld+json">{json.dumps(jsonld(path, kind, page, prods), ensure_ascii=False)}</script>')
    write(rel, inject_head(page, block))

write('llms.txt', llms(prods, INDEX_HTML))
write('llms-full.txt', '\n\n---\n\n'.join(full) + '\n')
write('cv.json', json.dumps(cv(prods), ensure_ascii=False, indent=2) + '\n')

write('robots.txt', f'''# Humans and AI agents are welcome here.
# A plain-language guide for AI assistants: {SITE}/llms.txt

User-agent: *
Allow: /
Disallow: /404

# AI crawlers and assistants, named so the welcome is explicit
User-agent: GPTBot
User-agent: OAI-SearchBot
User-agent: ChatGPT-User
User-agent: ClaudeBot
User-agent: Claude-SearchBot
User-agent: Claude-User
User-agent: PerplexityBot
User-agent: Perplexity-User
User-agent: Google-Extended
User-agent: Applebot-Extended
User-agent: CCBot
Allow: /
Disallow: /404

Sitemap: {SITE}/sitemap.xml
''')

urls = []
for path, rel, md_rel, kind in PAGES:
    pr = '1.0' if path == '/' else ('0.8' if path.startswith('/work/') else '0.6')
    urls.append(f'  <url><loc>{SITE}{path}</loc><lastmod>{lastmod(rel)}</lastmod><priority>{pr}</priority></url>')
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + '\n'.join(urls) + '\n</urlset>\n')
print('agent layer:', len(PAGES), 'pages,', len(prods), 'products')

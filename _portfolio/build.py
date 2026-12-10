"""Render the portfolio as ordinary HTML files for GitHub Pages."""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "portfolio"
WORKS = json.loads((Path(__file__).with_name("works.json")).read_text())
HOME = (ROOT / "index.html").read_text()
HEADER = HOME[HOME.index("<header"):HOME.index("</header>") + len("</header>")]
FOOTER = HOME[HOME.index("<footer>"):HOME.index("</footer>") + len("</footer>")]
LOGO = "riverbot-icon.png"


def page(title, description, body, prefix, script):
    header = HEADER.replace('href="#', f'href="{prefix}index.html#').replace(
        'href="portfolio/"', f'href="{prefix}portfolio/" aria-current="page"'
    ).replace(f'src="{LOGO}"', f'src="{prefix}{LOGO}"')
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} | Riverbōt Agentics</title>
<meta name="description" content="{escape(description)}">
<link rel="icon" type="image/png" href="{prefix}{LOGO}">
<link rel="stylesheet" href="{prefix}styles.css">
<link rel="stylesheet" href="{prefix}brand.css">
<link rel="stylesheet" href="{prefix}portfolio/portfolio.css">
<script defer src="{prefix}portfolio/{script}"></script>
</head><body>
{header}
{body}
{FOOTER}
</body></html>
'''


def link(label, url):
    return f'<a href="{escape(url)}">{escape(label)}</a>'


def tile(work):
    title = escape(work["title"])
    if cover := work.get("cover"):
        art_class = "tile-art full" if work.get("coverFill") else "tile-art"
        art = f'<span class="{art_class}"><img src="images/{escape(cover)}" alt="" loading="lazy"></span>'
    else:
        art = f'<span class="tile-art tile-type">{escape(work["method"])}</span>'
    citations = work.get("citations", "")
    cite_text = f'<span class="tile-citations"> · {citations} citations</span>' if citations != "" else ""
    return f'''<li id="{work['id']}" data-date="{work['date']}" data-citations="{citations}">
<a class="work-tile" href="{work['id']}/">
{art}<span class="tile-copy"><span class="tile-meta">{escape(work['meta'])}{cite_text}</span><span class="tile-title">{title}</span></span>
</a></li>'''


def record(work):
    links = ''.join('<li>' + link(*item) + '</li>' for item in work.get('links', []))
    links = f'<ul class="work-links">{links}</ul>' if links else ''
    paragraphs = ''.join(f'<p>{escape(p)}</p>' for p in work['summary'])
    bib = ''
    if paper := work.get('paper'):
        bib = f'''<div class="bib"><p><cite>{link(paper['title'], paper['url'])}</cite><br>{escape(paper['authors'])}. {escape(paper['journal'])}.</p>
<p>{link(str(work['citations']) + ' citations on OpenAlex', paper['citationUrl'])} · December 10, 2026.</p></div>'''
    figures = []
    for fig in work.get('figures', []):
        filename, caption = fig[:2]
        source = ' ' + link('Figure source', fig[2]) + '.' if len(fig) > 2 and fig[2] else ''
        if len(fig) > 3:
            source += ' ' + link(fig[3][0], fig[3][1]) + '.'
        figures.append(f'''<figure><a class="plate" href="../images/{escape(filename)}" aria-label="Enlarge figure. {escape(caption)}">
<img src="../images/{escape(filename)}" alt="{escape(caption)}"></a>
<figcaption>{escape(caption)}{source}</figcaption></figure>''')
    gallery = '<div class="gallery">' + ''.join(figures) + '</div>' if figures else ''
    body = f'''<main class="wrap record">
<a class="crumb" data-return href="../#{work['id']}">All projects</a>
<div class="work-layout{'' if figures else ' text-only'}"><div class="work-intro">
<p class="eyebrow">{escape(work['category'])}</p><h1>{escape(work['title'])}</h1>
<p class="work-context">{escape(work['context'])}</p>
<div class="work-summary">{paragraphs}</div>{links}{bib}</div>
{gallery}</div></main>'''
    return page(work['title'], work['summary'][0], body, '../../', 'return.js')


intro = ("My first research question was why different force fields give the same molecule different shapes. "
         "Today I study how AI agents use evidence, make decisions, and remember.")
tiles = '\n'.join(tile(work) for work in WORKS)
body = f'''<main class="wrap portfolio-wrap">
<div class="catalog-head"><div><p class="eyebrow">Jordan Ehrman</p><h1>Research portfolio</h1></div>
<p class="intro">{escape(intro)}</p></div>
<div class="catalog-tools"><p class="catalog-size">{len(WORKS)} projects</p>
<label class="sort" hidden>Sort by <span class="select-wrap"><select id="sort">
<option value="featured">Curated order</option><option value="oldest">Earliest first</option><option value="recent">Newest first</option><option value="cited">Most cited</option>
</select></span></label></div>
<p class="sr-only" aria-live="polite" id="sort-status"></p>
<ul class="catalog-grid" aria-label="Research projects">{tiles}</ul>
</main>'''
(OUT / "index.html").write_text(page("Jordan Ehrman’s research portfolio", intro, body, '../', 'portfolio.js'))
for work in WORKS:
    directory = OUT / work['id']
    directory.mkdir(exist_ok=True)
    (directory / 'index.html').write_text(record(work))

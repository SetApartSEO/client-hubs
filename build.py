#!/usr/bin/env python3
"""Build index.html, sitemap.xml and robots.txt from locations.json.
To add a location: add an entry to locations.json, run `python3 build.py`, commit and push."""
import json, html, datetime, os
BASE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://setapartseo.github.io/client-hubs/"
d = json.load(open(os.path.join(BASE, "locations.json")))
e = html.escape
ag = d["agency"]

sections, nav = [], []
for i, loc in enumerate(d["locations"], 1):
    sid = e(loc["id"])
    nav.append(f'<li><a href="#{sid}">{e(loc["business"])} &ndash; {e(loc["city"])}</a></li>')
    links = "\n".join(f'    <li><a href="{e(l["url"])}">{e(l["label"])}</a></li>' for l in loc["links"])
    tel = "+1" + "".join(ch for ch in loc["phone"] if ch.isdigit())
    sections.append(f'''<section id="{sid}" class="loc">
  <h2>{e(loc["heading"])}</h2>
  <p class="nap"><strong>{e(loc["business"])}</strong><br>
  {e(loc["city"])}<br>
  Phone: <a href="tel:{tel}">{e(loc["phone"])}</a><br>
  Website: <a href="{e(loc["website"])}">{e(loc["website"])}</a></p>
  <h3>Hubs and related pages</h3>
  <ul>
{links}
  </ul>
</section>''')

agency_links = "\n".join(f'    <li><a href="{e(l["url"])}">{e(l["label"])}</a></li>' for l in ag.get("links", []))

page = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Set-Apart Marketing &ndash; Client Location Hubs</title>
<meta name="description" content="Set-Apart Marketing client location hubs: a directory of the link hubs and indexing pages built for each client location, including mobile mechanic businesses in Athens, GA, Charlotte, NC and Mobile, AL.">
<link rel="canonical" href="{SITE}">
<style>
body{{font:1.05rem/1.7 system-ui,sans-serif;max-width:46rem;margin:2rem auto;padding:0 1rem;color:#142b3d}}
a{{color:#165d86}}li{{margin:.4rem 0}}
.loc{{border-top:1px solid #ccd;margin-top:2rem;padding-top:1rem}}
.loc h2{{margin-bottom:.3rem}}.loc h3{{font-size:1.05rem;margin:.9rem 0 .2rem}}
.nap{{margin:.2rem 0}}
footer{{margin-top:2.5rem;font-size:.95rem;border-top:1px solid #ccd;padding-top:1rem}}
</style>
</head><body>
<h1>Set-Apart Marketing &ndash; Client Location Hubs</h1>
<p><a href="{e(ag["website"])}">Set-Apart Marketing</a> is a marketing agency that helps mobile mechanics get more customer calls. We handle the marketing, the website and the phone system, so mechanics can spend more time on the work and less time chasing leads.</p>
<p>This page is the agency directory of the link hubs built for our client locations. Each section lists one location with its business name, city, phone and website, followed by links to that location&rsquo;s hub pages and related posts.</p>
<section id="agency-hubs" class="loc">
  <h2>Set-Apart Marketing agency hub pages</h2>
  <p>These agency-level pages list the link hubs for all of our client locations.</p>
  <ul>
{agency_links}
  </ul>
</section>
<nav aria-label="Locations"><h2>Locations</h2>
<ul>
{chr(10).join(nav)}
</ul></nav>
{chr(10).join(sections)}
<footer><p><strong>{e(ag["name"])}</strong> &middot; <a href="{e(ag["website"])}">{e(ag["website"])}</a></p></footer>
</body></html>
'''
open(os.path.join(BASE, "index.html"), "w").write(page)
today = datetime.date.today().isoformat()
open(os.path.join(BASE, "sitemap.xml"), "w").write(
    f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>{SITE}</loc><lastmod>{today}</lastmod></url>\n</urlset>\n')
open(os.path.join(BASE, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")
print("built", len(d["locations"]), "locations")

#!/usr/bin/env python3
"""Terbitkan draf artikel PBG Center Bogor menjadi halaman statis.

Pemakaian:  python3 tools/publish.py content/drafts/<slug>.json [lainnya.json ...]
Setiap draf JSON berisi:
  slug, title (judul H1/headline), seo_title (<=48 karakter, tanpa sufiks),
  description (120-158 karakter), lead, tag, cluster, date (YYYY-MM-DD),
  body_html (bagian <h2>.. tanpa CTA dan rujukan),
  cta: {heading, text, wa_text, service_link, service_label},
  sources: [{label, url}]
Skrip ini: menulis artikel/<slug>.html dari templat, menambah kartu di
artikel/index.html, menambah URL di sitemap.xml, mencatat di
content/articles.json, dan menandai judul di plan/titles/*.json sebagai terbit.
Validasi ketat: gagal bila ada angka harga jasa (Rp ...), klaim terlarang,
judul/slug ganda, atau field kosong.
"""
import html, json, re, sys, urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://www.pbgcenterbogor.com"
TEMPLATE = ROOT / "artikel" / "syarat-slf-ruko-kota-bogor.html"
REG = ROOT / "content" / "articles.json"
PLAN_DIR = ROOT / "plan" / "titles"  # daftar judul dipecah per 50 judul: plan/titles/01.json, 02.json, ...
WA = "https://wa.me/6285956584400?text="

BANNED = [
    (r"(survei|survey|pengukuran|kunjungan)[^.<]{0,40}(gratis|tanpa biaya)|(konsultasi dan|gratis) (survei|survey)", "yang gratis hanya konsultasi"),
    (r"\bRp\.?\s?\d", "angka rupiah (dilarang menampilkan harga)"),
    (r"\d+\s?(juta|jt|ribu|rb)\b", "nominal harga"),
    (r"\bresmi\s+(pemkot|pemerintah)", "klaim resmi pemerintah"),
    (r"\bdijamin\b|\bgaransi\s+terbit|\bpasti\s+terbit|\b100\s?%", "janji hasil pasti"),
    (r"0813[-\s]?8502", "nomor telepon terlarang"),
    (r"instagram|\bPT\.?\s", "Instagram/nama PT"),
    (r"testimoni|ulasan klien|kata klien", "testimoni"),
    (r"<script|<iframe|onerror=|onclick=", "skrip/iframe dalam isi"),
]


def esc(s):
    return html.escape(s, quote=True)


def check(d):
    req = ["slug", "title", "seo_title", "description", "lead", "tag", "cluster", "date", "body_html", "cta", "sources"]
    for k in req:
        if not d.get(k):
            sys.exit(f"[{d.get('slug')}] field kosong: {k}")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", d["slug"]) or len(d["slug"]) > 70:
        sys.exit(f"slug tidak valid: {d['slug']}")
    if len(d["seo_title"]) > 48:
        sys.exit(f"[{d['slug']}] seo_title {len(d['seo_title'])} karakter (maks 48)")
    if not 110 <= len(d["description"]) <= 160:
        sys.exit(f"[{d['slug']}] description {len(d['description'])} karakter (110-160)")
    if len(d["sources"]) < 2:
        sys.exit(f"[{d['slug']}] rujukan minimal 2")
    for s in d["sources"]:
        if not s["url"].startswith("https://"):
            sys.exit(f"[{d['slug']}] rujukan harus https: {s['url']}")
    text = " ".join([d["title"], d["seo_title"], d["description"], d["lead"], d["body_html"],
                     d["cta"]["heading"], d["cta"]["text"], d["cta"]["wa_text"]])
    for pat, why in BANNED:
        m = re.search(pat, text, re.I)
        if m:
            sys.exit(f"[{d['slug']}] DITOLAK – {why}: '{m.group(0)}'")
    words = len(re.sub(r"<[^>]+>", " ", d["body_html"]).split())
    if words < 600:
        sys.exit(f"[{d['slug']}] isi terlalu tipis: {words} kata (min 600)")
    if d["body_html"].count("<h2") < 3:
        sys.exit(f"[{d['slug']}] minimal 3 subjudul <h2>")
    if not re.search(r'href=["\']/(layanan/|pbg-kota-bogor|pbg-slf-kabupaten-bogor)', d["body_html"] + d["cta"]["service_link"]):
        sys.exit(f"[{d['slug']}] wajib ada tautan ke halaman layanan")
    return words


def build(d, reg):
    t = TEMPLATE.read_text(encoding="utf-8")
    url = f"{SITE}/artikel/{d['slug']}"
    full_title = f"{d['seo_title']} | PBG Center Bogor"
    head_end = t.index("<script type=\"application/ld+json\">")
    head = t[:head_end]
    head = re.sub(r"<title>.*?</title>", f"<title>{esc(full_title)}</title>", head)
    head = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + esc(d["description"]), head)
    head = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + esc(d["description"]), head)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + esc(full_title), head)
    head = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + url, head)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, head)
    art = {"@context": "https://schema.org", "@type": "Article", "headline": d["title"], "description": d["description"],
           "datePublished": d["date"], "dateModified": d["date"], "inLanguage": "id-ID", "mainEntityOfPage": url,
           "image": f"{SITE}/assets/og-image.jpg",
           "author": {"@type": "Organization", "name": "PBG Center Bogor", "url": f"{SITE}/"},
           "publisher": {"@type": "Organization", "name": "PBG Center Bogor", "logo": {"@type": "ImageObject", "url": f"{SITE}/assets/icon-192.png"}}}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Beranda", "item": f"{SITE}/"},
        {"@type": "ListItem", "position": 2, "name": "Artikel", "item": f"{SITE}/artikel/"},
        {"@type": "ListItem", "position": 3, "name": d["title"], "item": url}]}
    ld = ('<script type="application/ld+json">' + json.dumps(art, ensure_ascii=False) + '</script>'
          '<script type="application/ld+json">' + json.dumps(bc, ensure_ascii=False) + '</script>')
    rest = t[t.index("</script>", t.rindex('BreadcrumbList')) + len("</script>"):]
    main_start = rest.index("<main>")
    main_end = rest.index("</main>")
    c = d["cta"]
    wa = WA + urllib.parse.quote(c["wa_text"], safe="/")
    sources = "\n".join(f' <li><a href="{esc(s["url"])}" rel="noopener">{esc(s["label"])}</a></li>' for s in d["sources"])
    others = [a for a in reg if a["slug"] != d["slug"]]
    others.sort(key=lambda a: (a.get("cluster") != d["cluster"], a["date"]), reverse=False)
    same = [a for a in others if a.get("cluster") == d["cluster"]][-4:]
    rest_o = [a for a in sorted(others, key=lambda a: a["date"], reverse=True) if a not in same]
    picks = (list(reversed(same)) + rest_o)[:6]
    other_li = "".join(f"<li><a href='/artikel/{a['slug']}'>{esc(a['title'])}</a></li>" for a in picks)
    alt = rest[rest.index('<section class="sec alt">'):main_end]
    alt = re.sub(r'(<h2>Artikel Lainnya</h2><ul class="others">).*?(</ul>)', lambda m: m.group(1) + other_li + m.group(2), alt, flags=re.S)
    main = f"""<main>
<section class="hero small"><div class="wrap">
 <p class="crumb"><a href="/">Beranda</a> › <a href="/artikel/">Artikel</a> › {esc(d['title'])}</p>
 <h1>{esc(d['title'])}</h1><p class="lead">{esc(d['lead'])}</p>
 <p class="arttag">{esc(d['tag'])}</p>
</div></section>
<section class="sec"><div class="wrap narrow prose article">
{d['body_html'].strip()}

 <div class="card ctabox">
 <h3>{esc(c['heading'])}</h3>
 <p>{esc(c['text'])}</p>
 <div class="cta"><a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener">Konsultasi lewat WhatsApp</a><a class='btn btn-ghost' href='{esc(c['service_link'])}'>{esc(c['service_label'])}</a></div>
 </div>

 <h2>Rujukan resmi</h2>
 <ul class="sources">
{sources}
 </ul>
 <p class="note"><small>Artikel ini bersifat informasi umum dan dapat berubah mengikuti peraturan terbaru. PBG Center Bogor adalah konsultan swasta, bukan instansi pemerintah.</small></p>
</div></section>
{alt}"""
    return head + ld + "\n" + rest[:main_start] + main + rest[main_end:]


def add_index(d):
    p = ROOT / "artikel" / "index.html"
    t = p.read_text(encoding="utf-8")
    if f"href='/artikel/{d['slug']}'" in t:
        return
    card = f"<a class='card guide' href='/artikel/{d['slug']}'><h3>{esc(d['title'])}</h3><p>{esc(d['description'])}</p><span class='more'>Baca selengkapnya →</span></a>"
    t = t.replace('<div class="grid3">', '<div class="grid3">' + card, 1)
    p.write_text(t, encoding="utf-8")


def add_sitemap(d):
    p = ROOT / "sitemap.xml"
    t = p.read_text(encoding="utf-8")
    loc = f"{SITE}/artikel/{d['slug']}"
    if f"<loc>{loc}</loc>" not in t:
        t = t.replace("</urlset>", f"<url><loc>{loc}</loc><lastmod>{d['date']}</lastmod></url>\n</urlset>")
    t = re.sub(rf"(<loc>{re.escape(SITE)}/artikel/</loc><lastmod>)[^<]*", lambda m: m.group(1) + d["date"], t)
    p.write_text(t, encoding="utf-8")


def main():
    reg = json.loads(REG.read_text(encoding="utf-8"))
    plan_files = sorted(PLAN_DIR.glob("*.json")) if PLAN_DIR.exists() else []
    plans = {pf: json.loads(pf.read_text(encoding="utf-8")) for pf in plan_files}
    changed = set()
    for f in sys.argv[1:]:
        d = json.loads(Path(f).read_text(encoding="utf-8"))
        words = check(d)
        if any(a["slug"] == d["slug"] for a in reg):
            sys.exit(f"slug sudah ada: {d['slug']}")
        if any(a["title"].strip().lower() == d["title"].strip().lower() for a in reg):
            sys.exit(f"judul sudah ada: {d['title']}")
        reg.append({"slug": d["slug"], "title": d["title"], "cluster": d["cluster"], "date": d["date"]})
        out = ROOT / "artikel" / f"{d['slug']}.html"
        out.write_text(build(d, reg), encoding="utf-8")
        add_index(d)
        add_sitemap(d)
        for pf, plan in plans.items():
            for p in plan:
                if p["slug"] == d["slug"] or p["title"].lower() == d["title"].lower():
                    p["status"] = "published"
                    p["published"] = d["date"]
                    changed.add(pf)
        print(f"OK {d['slug']} ({words} kata)")
    REG.write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
    for pf in sorted(changed):
        pf.write_text(json.dumps(plans[pf], ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"plan diperbarui: {pf.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

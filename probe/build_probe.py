#!/usr/bin/env python3
"""Build or check the probe set: 60 fixed public pages, 10 in each of 6 categories (HANDOVER section 12).

    python probe/build_probe.py check              # files, sizes, checksums, licences against manifest.csv (Pillow only)
    python probe/build_probe.py build --cache DIR  # download the sources and write pages/, pdf/ and manifest.csv

The committed files are the probe set. `build` documents where they came from; some sources (tax forms, the EIA
outlook) are replaced by their publisher every year or month, so a later build can give different pages.
build needs: pymupdf pillow requests. Licences are read from the source's own record (arXiv OAI, Wikimedia
Commons) and anything outside OPEN stops the build.
"""
import argparse
import csv
import datetime
import hashlib
import html
import io
import os
import re
import sys
import time
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
FIELDS = ["file", "category", "source_url", "licence", "licence_url", "title", "attribution", "date", "language", "features",
          "source_page", "download_url", "source_sha256", "retrieved", "pdf", "width", "height", "sha256"]
CATS = ["paper", "report", "form", "print", "handwriting", "drawing"]
OPEN = re.compile(r"^(Public domain.*|CC0.*|CC BY [\d.]+( \w\w)?|CC BY-SA [\d.]+( \w\w)?|No known copyright restrictions)$")
MAX_SIDE, DPI, UA = 3000, 200, {"User-Agent": "research-page-fetcher/1.0"}
USGOV = ("Public domain (US Government work)", "https://www.usa.gov/government-copyright")

# name, arXiv id, page, features
PAPERS = [
    ("hep-table", "2303.15061", 14, "1 column; table; heading; footnote"),
    ("astro-figure-table", "2401.16038", 5, "2 columns; chart; table"),
    ("ml-title", "2402.10991", 1, "title page; abstract across 2 columns"),
    ("nlp-charts", "2403.01921", 13, "2 columns; bar charts; footnote"),
    ("math-diagram", "2403.02923", 4, "1 column; diagram; formulas"),
    ("condmat-text", "2403.04581", 9, "1 column; wide line spacing; heading"),
    ("stats-formulas", "2403.05336", 33, "1 column; many formulas"),
    ("engineering-photos", "2403.05685", 4, "2 columns; photos; table"),
    ("speech-title", "2403.06404", 1, "title page; 2 columns; drop cap; stamp in margin"),
    ("economics-table", "2403.09470", 11, "1 column; table; footnote"),
]
# name, url, page, title, agency, date, features
REPORTS = [
    ("gao-ratings", "https://www.gao.gov/assets/gao-23-106203.pdf", 21, "High-Risk Series, GAO-23-106203", "US Government Accountability Office", "2023", "full-page table of symbols"),
    ("nist-table-text", "https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf", 29, "Artificial Intelligence Risk Management Framework, NIST AI 100-1", "National Institute of Standards and Technology", "2023", "table; heading; text"),
    ("usgs-factsheet", "https://pubs.usgs.gov/fs/2020/3024/fs20203024.pdf", 3, "Land Change Monitoring, Assessment, and Projection, Fact Sheet 2020-3024", "US Geological Survey", "2020", "2 columns; satellite images; legends"),
    ("usgs-commodity", "https://pubs.usgs.gov/periodicals/mcs2023/mcs2023.pdf", 60, "Mineral Commodity Summaries 2023", "US Geological Survey", "2023", "dense text; tables without rules"),
    ("eia-charts", "https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf", 24, "Short-Term Energy Outlook", "US Energy Information Administration", "2026", "grid of charts"),
    ("eia-landscape-table", "https://www.eia.gov/outlooks/aeo/pdf/AEO2023_Narrative.pdf", 41, "Annual Energy Outlook 2023, Narrative", "US Energy Information Administration", "2023", "landscape page; table"),
    ("fed-tables", "https://www.federalreserve.gov/publications/files/2022-report-economic-well-being-us-households-202305.pdf", 45, "Economic Well-Being of U.S. Households in 2022", "Board of Governors of the Federal Reserve System", "2023", "2 columns; tables; footnotes"),
    ("cdc-brief", "https://www.cdc.gov/nchs/data/databriefs/db492.pdf", 1, "Mortality in the United States, 2022, NCHS Data Brief 492", "National Center for Health Statistics", "2024", "title; sidebar; chart; logos"),
    ("epa-uncertainty", "https://www.epa.gov/system/files/documents/2023-04/US-GHG-Inventory-2023-Main-Text.pdf", 92, "Inventory of U.S. Greenhouse Gas Emissions and Sinks 1990-2021", "US Environmental Protection Agency", "2023", "tables; long footnotes"),
    ("fs-barcharts", "https://www.fs.usda.gov/rm/pubs_series/rmrs/gtr/rmrs_gtr413.pdf", 18, "Future Scenarios, RMRS-GTR-413", "US Forest Service", "2020", "4 charts; caption; text"),
]
FORMS = [
    ("irs-1040", "https://www.irs.gov/pub/irs-pdf/f1040.pdf", 1, "Form 1040, U.S. Individual Income Tax Return", "Internal Revenue Service", "2026", "blank form; coloured fields"),
    ("irs-1065-balance", "https://www.irs.gov/pub/irs-pdf/f1065.pdf", 6, "Form 1065, U.S. Return of Partnership Income", "Internal Revenue Service", "2026", "blank form; ruled number columns"),
    ("irs-1099misc", "https://www.irs.gov/pub/irs-pdf/f1099msc.pdf", 2, "Form 1099-MISC, Copy A", "Internal Revenue Service", "2026", "blank form; red ink"),
    ("irs-941", "https://www.irs.gov/pub/irs-pdf/f941.pdf", 1, "Form 941, Employer's Quarterly Federal Tax Return", "Internal Revenue Service", "2026", "blank form; character boxes"),
    ("gsa-sf1449", "https://www.gsa.gov/system/files/SF1449-21.pdf", 1, "Standard Form 1449, Solicitation/Contract/Order for Commercial Products", "US General Services Administration", "2021", "blank form; dense cells"),
    ("gsa-sf95", "https://www.gsa.gov/system/files/SF95-07a.pdf", 1, "Standard Form 95, Claim for Damage, Injury, or Death", "US General Services Administration", "2007", "blank form; large empty cells"),
]
# name, category, Commons file title, page (PDF only), language, date, features, attribution override
COMMONS = [
    ("invoice-zuber", "form", "Rechnung J. Zuber & Cie. Rixheim Haute-Alsace 1878.jpg", 0, "fr", "1878", "invoice; letterhead; handwritten entries", ""),
    ("invoice-salonica", "form", "Ахмед Джевдет и Нафиз фактура.jpg", 0, "ota fr el lad bg", "before 1912", "invoice head; several scripts; stamp", ""),
    ("invoice-kingston", "form", "Kingston Bottling Works Invoice- Joseph Yanch 1906 (16285906860).jpg", 0, "en", "1906", "invoice; coloured paper; handwritten entries", ""),
    ("invoice-typed", "form", "Factuur van Le Lion D'Or AAIGEM-074.jpg", 0, "fr", "1968", "invoice; typewritten", ""),
    ("gutenberg-genesis", "print", "Gutenberg Bible B42 Genesis.JPG", 0, "la", "about 1455", "2 columns; illuminated border", ""),
    ("first-folio", "print", "Shakespeare first folio 1623 (October 2020 Christies auction).jpg", 0, "en", "1623", "title page; engraved portrait", "Isaac Jaggard and Ed. Blount (printers)"),
    ("gazette-cologne", "print", "Gazette de Cologne - 1778.jpg", 0, "fr", "1778", "newspaper; 2 columns; woodcut initial", ""),
    ("quebec-almanac", "print", "The Quebec almanac for the year 1801 (microform) (IA cihm 29219).pdf", 18, "fr", "1801", "calendar table; microfilm; black borders", "Internet Archive / Canadiana (CIHM 29219)"),
    ("illustrirte-zeitung", "print", "Illustrirte Zeitung 1843-09-16.jpg", 0, "de", "1843", "front page; engraving; Fraktur", ""),
    ("gartenlaube", "print", "Die Gartenlaube (1885) 019.jpg", 0, "de", "1885", "2 columns; Fraktur; engraving with text around it", "Die Gartenlaube, various authors"),
    ("al-ahram", "print", "Al-Ahram,1,Aug,05,1876.pdf", 1, "ar", "1876", "front page; 3 columns; right to left", ""),
    ("arabic-dictionary", "print", "Wortabet's Arabic-english Dictionary (1888).pdf", 300, "ar en", "1888", "2 columns; two scripts on one line", ""),
    ("cherokee-scout", "print", "Cherokee Scout Front Page October 21 1890.jpg", 0, "en", "1890", "newspaper; tears and stains", ""),
    ("santa-fe-new-mexican", "print", "Santa Fe New Mexican 1890-11-01.jpg", 0, "en", "1890", "newspaper; advertisements", ""),
    ("arabic-medical-table", "handwriting", "Arabic Manuscript; WMS Arabic 419 Wellcome L0049690.jpg", 0, "ar", "undated", "ruled table; red and black ink; rotated text", "Wellcome Collection"),
    ("arabic-alchemy", "handwriting", "Page 3 of Arabic manuscript on Alchemy by Razes Wellcome M0016424.jpg", 0, "ar", "undated", "two facing pages", "Wellcome Collection"),
    ("quran-folio", "handwriting", "Folio from a Qur'an Manuscript MET DP295566.jpg", 0, "ar", "14th century", "large script; notes between lines", "The Metropolitan Museum of Art"),
    ("lincoln-letter", "handwriting", "Abraham Lincoln Letter to Mr. Brayman September 23, 1854 - NARA - 192847.jpg", 0, "en", "1854", "letter; date line; signature", "Abraham Lincoln; US National Archives"),
    ("newton-notes", "handwriting", "The National Library of Israel - Notes on the Jewish Temple - 389778 dir 7384 28e 001v.tif", 0, "la", "17th-18th century", "dense notes; deletions; damaged edge", "Isaac Newton; National Library of Israel"),
    ("church-register", "handwriting", "The Crazy Monday - church register from Os parish.jpg", 0, "da", "1822", "printed table filled in by hand", ""),
    ("food-notebook", "handwriting", "Food Adulteration Notebook, Purchases at Schuyler, Nebraska - NARA - 5822069 (page 8).jpg", 0, "en", "1890-1905", "notebook; margin notes; two inks", "US National Archives"),
    ("recipe-book", "handwriting", "Page from Lady Ann Fanshawe's recipe book Wellcome L0067912.jpg", 0, "en", "17th century", "drawing; margin notes; crossed-out block", "Wellcome Collection"),
    ("technical-notebook", "handwriting", "Technical Notebook - NARA - 5757387.jpg", 0, "en", "1943-1977", "column of numbers; faint ink", "US National Archives"),
    ("lab-notebook", "handwriting", "Laboratory notebook of experiments by Sir Victor Horsely. Wellcome M0016267.jpg", 0, "en", "undated", "pasted photo; two facing pages", "Wellcome Collection"),
    ("vessel-54", "drawing", "Shooters Island, Ships Graveyard, Vessel No. 54, Newark Bay, Staten Island (subdivision), Richmond County, NY HAER NY,43-SHOOTI,4- (sheet 1 of 1).tif", 0, "en", "undated", "plan; details; text block; title", "HAER"),
    ("morison-bridges", "drawing", "Nebraska City Bridge, Spanning Missouri River near Highway 2 between Nebraska and Iowa, Nebraska City, Otoe County, NE HAER NEB,66-NEBCI,5- (sheet 1 of 3).tif", 0, "en", "1986", "elevations; large title; text columns", "HAER"),
    ("kennecott-title", "drawing", "Kennecott Copper Corporation, Title Sheet - Kennecott Copper Corporation, On Copper River and Northwestern Railroad, Kennicott, Valdez-Cordova Census Area, AK HAER AK,20-MCAR,1- (sheet 1 of 15).tif", 0, "en", "1986", "axonometric view; 2 text columns", "HAER"),
    ("kennecott-site", "drawing", "Site Plan (1907) - Kennecott Copper Corporation, On Copper River and Northwestern Railroad, Kennicott, Valdez-Cordova Census Area, AK HAER AK,20-MCAR,1- (sheet 1 of 4).png", 0, "en", "undated", "site plan; sparse labels", "HAER"),
    ("hayden-bridge", "drawing", "Hayden Bridge, Spanning McKenzie River at Southern Pacific Railroad (moved from Springfield, Lake County, OR), Springfield, Lane County, OR HAER ORE,20-SPRIF,2- (sheet 1 of 4).png", 0, "en", "undated", "maps; text columns; title", "HAER"),
    ("dam-6-piling", "drawing", "DAM - STEEL SHEET PILING LAYOUT (ML-6-40-4-FS), July 1934 - Upper Mississippi River 9-Foot Channel, Lock and Dam No. 6, Trempealeau, Trempealeau County, WI HAER WIS,61-TREM.V,1-77.tif", 0, "en", "1934", "sections; title block", "HAER"),
    ("lock-gates", "drawing", "Lock No. 1- St. Lucie Canal. Sector gates erection sheet A - St. Lucie Canal, St. Lucie Lock No. 1, St. Lucie, Cross State Canal, Okeechobee Intracoastal Waterway, Stuart, Martin HAER FL-20-A-43.tif", 0, "en", "undated", "many small views; tables; black border", "HAER"),
    ("steam-engine", "drawing", "Photocopy of engineering drawing F-790 in files of Utilities Engineering files in Cleveland of the Allis-Chambers steam engine. This side elevation of the engine in the HAER OHIO,18-CLEV,18-15.tif", 0, "en", "undated", "side elevation; low contrast", "HAER"),
    ("otis-elevator", "drawing", "Patent Drawing for N. P. Otis and R. C. Schmidt's Elevator - NARA - 6277651.jpg", 0, "en", "1881", "patent drawing; signatures; stamps", "US National Archives"),
    ("mud-machine", "drawing", "Elisha H. Holms' Patent Drawing for a Mud-Machine - DPLA - 28c2d403a854d623d286f937a1752c25.jpg", 0, "en", "1830", "hand-drawn patent drawing", "US National Archives"),
]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def get(url, params=None):
    import requests
    for _ in range(6):
        r = requests.get(url, params=params, headers=UA, timeout=300)
        if r.status_code != 429:
            r.raise_for_status()
            return r
        time.sleep(max(60, int(r.headers.get("Retry-After", 0) or 0)))
    raise SystemExit(f"still rate-limited: {url}")


def fetch(url, cache):
    p = os.path.join(cache, sha(url.encode())[:24])
    if not os.path.exists(p):
        b = get(url).content
        with open(p + ".tmp", "wb") as f:
            f.write(b)
        os.replace(p + ".tmp", p)
        time.sleep(10 if "wikimedia" in url else 3)
    return open(p, "rb").read()


def arxiv(i):
    ns = "{http://arxiv.org/OAI/arXiv/}"
    x = ET.fromstring(get("https://export.arxiv.org/oai2", dict(verb="GetRecord", identifier=f"oai:arXiv.org:{i}", metadataPrefix="arXiv")).content)
    t = lambda k: " ".join((next(x.iter(ns + k)).text or "").split())
    url = t("license")
    m = re.search(r"creativecommons.org/licenses/(by|by-sa)/([\d.]+)", url)
    lic = f"CC {m[1].upper()} {m[2]}" if m else "CC0 1.0" if "publicdomain/zero" in url else url
    a = [" ".join(filter(None, (n.findtext(ns + "forenames"), n.findtext(ns + "keyname")))) for n in x.iter(ns + "author")]
    time.sleep(3)
    return lic, url, t("title"), "; ".join(a) if len(a) < 4 else f"{a[0]} et al."


def commons(title):
    """Licence, licence URL, page URL, download URL, artist. Images come as the largest standard preview
    (3840, 1920, 1280 or 960 px wide) below the original's width, the size Wikimedia serves to scripts."""
    def info(width):
        r = get("https://commons.wikimedia.org/w/api.php", dict(action="query", titles="File:" + title, prop="imageinfo", format="json",
                                                             iiprop="url|size|mime|extmetadata", iiurlwidth=width)).json()
        time.sleep(3)
        return next(iter(r["query"]["pages"].values()))["imageinfo"][0]
    i = info(3840)
    if i["mime"] == "application/pdf":
        url = i["url"]
    else:
        width = next(w for w in (3840, 1920, 1280, 960) if w < i["width"])
        url = (i if width == 3840 else info(width))["thumburl"]
    m = {k: " ".join(html.unescape(re.sub("<[^>]+>", " ", str(v["value"]))).split()) for k, v in i["extmetadata"].items()}
    lic, lurl = m.get("LicenseShortName", "?"), m.get("LicenseUrl", "")
    if lic == "No restrictions":
        lic, lurl = "No known copyright restrictions", lurl or "https://www.flickr.com/commons/usage/"
    if lic == "Public domain":
        lurl = lurl or i["descriptionurl"] + "#Licensing"
    return lic, lurl, i["descriptionurl"], url.split("?")[0], re.sub(r"^(Unknown author) .*", r"\1", m.get("Artist", ""))[:120]


def save(im, path):
    from PIL import Image, ImageCms
    icc = im.info.get("icc_profile")
    if icc and im.mode == "RGB":  # some scans are Adobe RGB: convert, because the saved file carries no profile
        im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), ImageCms.createProfile("sRGB"))
    im = im.convert("RGB")
    if max(im.size) > MAX_SIDE:
        im.thumbnail((MAX_SIDE, MAX_SIDE), Image.LANCZOS)
    im.save(path, "JPEG", quality=85, optimize=True)
    return im.size


def build(cache):
    import pymupdf
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    os.makedirs(cache, exist_ok=True)
    for d in ("pages", "pdf"):
        os.makedirs(f"{HERE}/{d}", exist_ok=True)
    rows, count, today = [], dict.fromkeys(CATS, 0), datetime.date.today().isoformat()

    def add(name, cat, data, page, born_digital, **info):
        if not OPEN.match(info["licence"]):
            raise SystemExit(f"{name}: licence not open: {info['licence']}")
        count[cat] += 1
        stem = f"{cat}-{count[cat]:02d}-{name}"
        r = dict.fromkeys(FIELDS, "") | info | dict(file=f"pages/{stem}.jpg", category=cat, source_page=page or "", source_sha256=sha(data), retrieved=today)
        if page:
            d = pymupdf.open(stream=data, filetype="pdf")
            if born_digital:
                # annots=False leaves out form-field highlights and buttons
                x = d[page - 1].get_pixmap(dpi=DPI, alpha=False, colorspace=pymupdf.csRGB, annots=False)
                one = pymupdf.open()
                one.insert_pdf(d, from_page=page - 1, to_page=page - 1, links=False, annots=False, widgets=False)
                one.set_metadata({})
                r["pdf"] = f"pdf/{stem}.pdf"
                one.save(f"{HERE}/{r['pdf']}", garbage=4, deflate=True, no_new_id=True)
            else:  # a scan in a PDF: take the page at the longest side we keep
                k = d[page - 1].rect
                z = MAX_SIDE / max(k.width, k.height)
                n = max((i[2] for i in d[page - 1].get_images()), default=0)
                z = min(z, max(1.0, n / k.width)) if n else z
                x = d[page - 1].get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=False, colorspace=pymupdf.csRGB)
            im = Image.frombytes("RGB", (x.width, x.height), x.samples)
        else:
            im = Image.open(io.BytesIO(data))
        r["width"], r["height"] = save(im, f"{HERE}/{r['file']}")
        r["sha256"] = sha(open(f"{HERE}/{r['file']}", "rb").read())
        rows.append(r)
        print(r["file"], r["width"], r["height"], r["licence"], flush=True)

    for name, i, page, feat in PAPERS:
        lic, lurl, title, who = arxiv(i)
        url = f"https://export.arxiv.org/pdf/{i}"
        add(name, "paper", fetch(url, cache), page, True, source_url=f"https://arxiv.org/abs/{i}", licence=lic, licence_url=lurl, title=title,
            attribution=who, date="20" + i[:2], language="en", features=feat, download_url=url)
    for cat, items in (("report", REPORTS), ("form", FORMS)):
        for name, url, page, title, who, date, feat in items:
            add(name, cat, fetch(url, cache), page, True, source_url=url, licence=USGOV[0], licence_url=USGOV[1], title=title, attribution=who,
                date=date, language="en", features=feat, download_url=url)
    for name, cat, title, page, lang, date, feat, who in COMMONS:
        lic, lurl, src, url, artist = commons(title)
        who = "Historic American Engineering Record, Library of Congress" if who == "HAER" else who or artist
        add(name, cat, fetch(url, cache), page, False, source_url=src, licence=lic, licence_url=lurl, title=title.rsplit(".", 1)[0], attribution=who,
            date=date, language=lang, features=feat, download_url=url)
    rows.sort(key=lambda r: (CATS.index(r["category"]), r["file"]))
    with open(f"{HERE}/manifest.csv", "w", newline="") as f:
        w = csv.DictWriter(f, FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def check():
    from PIL import Image
    rows, bad = list(csv.DictReader(open(f"{HERE}/manifest.csv", newline=""))), []
    for r in rows:
        p = f"{HERE}/{r['file']}"
        if not os.path.exists(p):
            bad.append(f"missing {r['file']}")
            continue
        if sha(open(p, "rb").read()) != r["sha256"]:
            bad.append(f"checksum {r['file']}")
        with Image.open(p) as im:
            im.load()
            if im.size != (int(r["width"]), int(r["height"])):
                bad.append(f"size {r['file']}")
        if not OPEN.match(r["licence"]):
            bad.append(f"licence {r['file']}: {r['licence']}")
        bad += [f"no {k}: {r['file']}" for k in ("source_url", "licence_url", "title", "attribution") if not r[k]]
        if r["pdf"] and not os.path.exists(f"{HERE}/{r['pdf']}"):
            bad.append(f"missing {r['pdf']}")
    for c in CATS:
        n = sum(r["category"] == c for r in rows)
        if n != 10:
            bad.append(f"{c}: {n} pages, not 10")
    if len({r["sha256"] for r in rows}) != len(rows):
        bad.append("duplicate pages")
    extra = set(os.listdir(f"{HERE}/pages")) - {os.path.basename(r["file"]) for r in rows} - {".gitkeep"}
    extra |= set(os.listdir(f"{HERE}/pdf")) - {os.path.basename(r["pdf"]) for r in rows}
    bad += [f"not in manifest: {e}" for e in sorted(extra)]
    print("\n".join(bad) or f"ok: {len(rows)} pages, {sum(bool(r['pdf']) for r in rows)} with a PDF")
    return bool(bad)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("command", choices=["build", "check"])
    ap.add_argument("--cache", default="")
    a = ap.parse_args()
    if a.command == "build":
        if not a.cache:
            sys.exit("build needs --cache DIR")
        build(a.cache)
    sys.exit(check())

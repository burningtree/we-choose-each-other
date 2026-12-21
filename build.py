from pathlib import Path
from shutil import copytree
from html import escape

root = Path(__file__).resolve().parent
site = root / "dist"
copytree(root / "static", site, dirs_exist_ok=True)
site_url = "https://we-choose-each-other.tree.fail/"
locales = {
    "en": "en_GB",
    "cs": "cs_CZ",
    "de": "de_DE",
    "es": "es_ES",
    "fr": "fr_FR",
    "uk": "uk_UA",
    "zh": "zh_CN",
    "ko": "ko_KR",
    "ja": "ja_JP",
    "pt": "pt_BR",
    "hi": "hi_IN",
    "ar": "ar_SA",
    "bn": "bn_BD",
    "id": "id_ID",
    "ur": "ur_PK",
}
language_tags = {"zh": "zh-Hans", "pt": "pt-BR"}
deeds = {"zh": "zh-hans", "pt": "pt-br", "ur": None}
short_names = {"pt": "Português", "id": "Indonesia"}
cover_fonts = {
    "uk": "lora-cyrillic-wght-normal",
    "zh": "NotoSerifSC",
    "ja": "NotoSerifJP",
    "ko": "NotoSerifKR",
    "hi": "NotoSerifDevanagari",
    "ar": "NotoNaskhArabic",
    "bn": "NotoSerifBengali",
    "ur": "NotoNastaliqUrdu",
}
image_alts = {
    "hi": "एक नीला और एक लाल हाथ एक चिंगारी की ओर बढ़ रहे हैं।",
    "ar": "يد زرقاء وأخرى حمراء تمتدان نحو شرارة.",
    "bn": "একটি নীল আর একটি লাল হাত একটি স্ফুলিঙ্গের দিকে এগিয়ে যাচ্ছে।",
    "id": "Satu tangan biru dan satu tangan merah terulur ke arah percikan cahaya.",
    "ur": "ایک نیلا اور ایک سرخ ہاتھ ایک چنگاری کی طرف بڑھ رہے ہیں۔",
    "uk": "Синя й червона руки тягнуться до іскри.",
    "zh": "一只蓝色的手和一只红色的手伸向一颗火花。",
    "ko": "파란 손과 빨간 손이 작은 불꽃을 향해 뻗어 있습니다.",
    "ja": "青い手と赤い手が、小さな光に向かって伸びている。",
    "pt": "Uma mão azul e outra vermelha se estendem em direção a uma faísca.",
    "en": "A blue hand and a red hand reach towards a spark.",
    "cs": "Modrá a červená ruka se natahují k jiskře.",
    "de": "Eine blaue und eine rote Hand strecken sich einem Funken entgegen.",
    "es": "Una mano azul y otra roja se acercan a una chispa.",
    "fr": "Une main bleue et une main rouge se tendent vers une étincelle.",
}
codes = list(locales)
files = {c: "index.html" if c == "en" else c + ".html" for c in codes}
texts = {}
for code in codes:
    path = root / "content" / f"{code}.txt"
    lines = path.read_text(encoding="utf-8").strip().splitlines()
    if len(lines) != 24 or not all(lines):
        raise ValueError(f"{path} must contain 24 nonempty lines")
    for i, count in [(0, 2), (1, 2), (2, 15), (23, 2)]:
        if len(lines[i].split("|")) != count:
            raise ValueError(f"{path} line {i + 1} requires {count} fields")
    texts[code] = [
        escape(line, quote=False).replace(chr(34), "&quot;") for line in lines
    ]


icons = {
    "code": '<path d="m7 7-5 5 5 5m10-10 5 5-5 5M14 4l-4 16"/>',
    "world": '<circle cx="12" cy="12" r="9.5"/><ellipse cx="12" cy="12" rx="4" ry="9.5"/><path d="M2.5 12h19"/>',
    "down": '<path d="m6 9 6 6 6-6"/>',
    "share": '<path d="M12 15V2m-5 5 5-5 5 5M6.5 10H5a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7a2 2 0 0 0-2-2h-1.5"/>',
    "copy": '<rect x="8" y="8" width="13" height="13" rx="2"/><path d="M15 5V4a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h1"/>',
    "link": '<path d="m10 13 4-4m-1 7-3.2 3.2a5 5 0 1 1-7-7L6 9m5-1 3.2-3.2a5 5 0 0 1 7 7L18 15"/>',
    "mail": '<rect x="2" y="4.5" width="20" height="15" rx="2"/><path d="m3 6 9 7 9-7"/>',
    "print": '<path d="M6 8V3h12v5m-12 9H2V8h20v9h-4m-12-3h12v7H6zM17 11h1"/>',
    "close": '<path d="m6 6 12 12M6 18 18 6"/>',
    "check": '<path d="m4 13 5 5L21 6"/>',
}


def icon(name):
    return f'<svg aria-hidden="true" class="icon-{name}" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round">{icons[name]}</svg>'


mark = '<span class="mark" aria-hidden="true"></span>'
for code, t in texts.items():
    tag = language_tags.get(code, code)
    direction = "rtl" if code in ("ar", "ur") else "ltr"
    deed = deeds.get(code, code)
    license_url = "https://creativecommons.org/publicdomain/zero/1.0/"
    if deed:
        license_url += f"deed.{deed}"
    joiner = "" if code in ("zh", "ja") else " "
    title = t[0].replace("|", joiner)
    sub = t[1].replace("|", joiner)
    cover_font = cover_fonts.get(code, "newsreader-latin-standard-normal")
    (
        lang,
        language,
        share,
        read,
        send,
        copy,
        copied,
        mail,
        pr,
        close,
        top,
        copyT,
        copiedT,
        manual,
        source,
    ) = t[2].split("|")
    canonical = site_url + ("" if code == "en" else files[code])
    image = f"{site_url}og-{code}.jpg"
    stop = {"hi": "। ", "bn": "। ", "ur": "۔ "}.get(code, ". " if joiner else "。")
    image_alt = title + stop + image_alts[code]
    if not (site / f"og-{code}.jpg").is_file():
        raise FileNotFoundError(f"Missing cover image for {code}")
    links = "\n".join(
        f'<link rel="alternate" hreflang="{language_tags.get(c, c)}" href="{site_url}{"" if c == "en" else files[c]}">'
        for c in codes
    )
    alternate_locales = "\n".join(
        f'<meta property="og:locale:alternate" content="{locale}">'
        for c, locale in locales.items()
        if c != code
    )
    menu = "".join(
        f'<a href="{files[c]}" hreflang="{language_tags.get(c, c)}" lang="{language_tags.get(c, c)}"'
        + (' aria-current="page"' if c == code else "")
        + "><bdi>"
        + texts[c][2].split("|")[0]
        + "</bdi>"
        + (icon("check") if c == code else "")
        + "</a>"
        for c in codes
    )
    sharebtn = f'<button class="shareBtn" aria-haspopup="dialog">{icon("share")}{share}</button>'
    intro = "".join(f'<p id="intro{i}">{x}</p>' for i, x in enumerate(t[3:9]))
    chapters = "".join(
        f'<section id="p{i + 1}"><div class="picture" aria-hidden="true"></div><div><h2><span dir="ltr">{n}.</span> {t[9 + 2 * i]}</h2><p>{t[10 + 2 * i]}</p></div></section>'
        for i, n in enumerate(["I", "II", "III", "IV", "V"])
    )
    closing = "".join(f'<p id="closing{i}">{x}</p>' for i, x in enumerate(t[19:23]))
    html = f'''<!DOCTYPE html>
<html lang="{tag}" dir="{direction}"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{sub}">
<meta name="theme-color" content="#fff9ed">
<link rel="canonical" href="{canonical}">
<link rel="license" href="https://creativecommons.org/publicdomain/zero/1.0/">
<link rel="alternate" hreflang="x-default" href="{site_url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="We Choose Each Other">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{sub}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="{locales[code]}">
{alternate_locales}
<meta property="og:image" content="{image}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{image_alt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{sub}">
<meta name="twitter:image" content="{image}">
<meta name="twitter:image:alt" content="{image_alt}">
<link rel="icon" href="symbol.svg">{links}
<link rel="preload" as="image" href="reach.webp">
<link rel="preload" as="font" type="font/woff2" href="fonts/{cover_font}.woff2" crossorigin>
<link rel="stylesheet" href="fonts.css"><link rel="stylesheet" href="style.css"><script src="read.js" defer></script>
</head><body>
<header><a class="home" aria-label="{top}" href="#cover">{mark}</a>
<div class="controls"><details><summary aria-label="{language} · {lang}">{icon("world")}<span>{short_names.get(code, lang)}</span>{icon("down")}</summary><nav aria-label="{language}">{menu}</nav></details>{sharebtn}</div>
<div class="progress"></div></header>
<main>
<div id="cover">
<div class="print"><img src="reach.webp" alt="" fetchpriority="high"></div>
<div class="coverText">
<h1>{t[0].split("|")[0]}{joiner}<em>{t[0].split("|")[1]}</em></h1>
<p>{t[1].replace("|", "<br>")}</p></div>
<a class="read" href="#manifesto">{read}{icon("down")}</a>
</div>
<article id="manifesto">
<div class="prose">{intro}</div>
<div class="chapters">{chapters}</div>
<div class="prose closing">{closing}</div>
<blockquote id="quote">{t[-1].split("|")[0]}{joiner}<em>{t[-1].split("|")[1]}</em></blockquote>
</article></main>
<footer>
<div class="footerLinks">
<a href="#cover">{top}</a>
<a href="https://github.com/burningtree/we-choose-each-other">{icon("code")}{source}</a>
<a href="{license_url}" dir="ltr" rel="license">CC0 1.0</a>
</div>
{mark}<button class="shareBtn">{icon("share")}{send}</button></footer>
<dialog aria-labelledby="shareTitle">
<button class="close" aria-label="{close}">{icon("close")}</button>{mark}<h2 id="shareTitle">{send}</h2>
<div class="actions">
<button id="link" data-done="{copied}">{icon("link")}<span>{copy}</span></button>
<button id="text" data-done="{copiedT}">{icon("copy")}<span>{copyT}</span></button>
<a id="email" href="mailto:">{icon("mail")}{mail}</a>
<button id="paper">{icon("print")}{pr}</button>
</div>
<label hidden>{manual}<textarea dir="auto" readonly></textarea></label><span role="status"></span></dialog>
</body></html>'''
    (site / files[code]).write_text(html, encoding="utf-8")

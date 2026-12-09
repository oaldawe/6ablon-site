"""Writes index.html (Arabic) and en/index.html (English) from one template.

Run from the repository's root: python3 build.py
"""
import html
import json
import math
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "https://6ablon.app"
APP_STORE = "https://apps.apple.com/app/id6835786984"
GOOGLE_PLAY = "https://play.google.com/store/apps/details?id=com.osamaaldhawi.tablon"
PAGES = "https://oaldawe.github.io/tablon-site"
SUPPORT = "support@6ablon.app"

# Whether the app is public in each store. While it is not, the badge is shown without a
# link and a line under the buttons says that the app is coming soon there.
LIVE = {"app_store": False, "google_play": False}

TEXT = {
    "ar": {
        "dir": "rtl", "path": "", "assets": "assets", "other_href": "en/", "other_name": "English", "other_lang": "en",
        "title": "طبلون: سجل الوقود والصيانة والوثائق",
        "description": "طبلون سجلٌّ كامل لسيارتك: سجّل الوقود والصيانة والمصاريف، واعرف استهلاكها الحقيقي، وتلقَّ تنبيهًا قبل موعد الزيت والتأمين. للآيفون والأندرويد.",
        "name": "طبلون",
        "h1": "سيارتك <em>بالأرقام.</em>",
        "lead": "طبلون سجلٌّ كامل لسيارتك في جيبك: كم صرفت، كم تستهلك، ومتى موعد الصيانة القادمة.",
        "apple_alt": "تنزيل من App Store", "google_alt": "احصل عليه من Google Play",
        "soon_small": "قريبًا على", "soon_label": "متجر هواوي AppGallery، قريبًا",
        "apple_name": "App Store", "google_name": "Google Play", "and": " و ",
        "soon_note": "قريبًا على {stores}.",
        "stage_alt": ["الرئيسية في طبلون: سيارتك والخدمة القادمة وموقع ركنتها", "بوصلة «أين ركنت؟» التي تدلك على سيارتك"],
        "features": [
            {
                "h2": "التعبئة في ثوانٍ",
                "p": "اكتب خانتين من المبلغ والكمية وسعر اللتر، والثالثة تُحسب لك. والعداد يُقرأ بالكاميرا بدل كتابته.",
                "points": ["استهلاك حقيقي محسوب بين التعبئات الكاملة", "لتر لكل 100 كم، كم لكل لتر، أو ميل لكل جالون",
                           "الوقود والصيانة والمصاريف في سجل واحد"],
                "shots": [("fuel-dark", "إكمال تعبئة وقود: المبلغ واللترات وقراءة العداد"), ("log-light", "الصيانة: سجل الخدمات وتكلفة كل منها")],
            },
            {
                "h2": "اعرف أين يذهب المصروف",
                "p": "تقرير لكل شهر ولستة أشهر: الوقود، الصيانة والمصاريف الأخرى، مع متوسط الاستهلاك وتكلفة الكيلومتر.",
                "points": ["إجمالي المصروف ونصيب كل بند منه", "المسافة المقطوعة في كل فترة",
                           "تصدير سجل السيارة ملف PDF، مع بريميوم"],
                "shots": [("stats-dark", "الإحصائيات: إجمالي الإنفاق والوقود والمسافة والاستهلاك"), ("month-light", "تقرير المصاريف الشهري مقارنة بالشهر الماضي")],
            },
            {
                "h2": "لا يفوتك موعد",
                "p": "تنبيه قبل موعد الزيت والفلاتر بالمسافة أو بالتاريخ، أيهما أقرب، وقبل انتهاء التأمين ودفتر السيارة ورخصة القيادة.",
                "points": ["38 نوع صيانة تختار منها ما تم", "صور وثائقك معك في أي وقت",
                           "الوثائق وصورها لا تُرفع إلى خوادمنا"],
                "shots": [("schedules-dark", "مواعيد الصيانة المقترحة من سجلك"), ("documents-light", "الوثائق وتواريخ انتهائها")],
            },
        ],
        "more_h2": "والتفاصيل التي تهمّك",
        "legend": [
            ("آيفون وأندرويد معًا", "سجلك في حسابك، ويتزامن بين هاتفيك."),
            ("يعمل بلا إنترنت", "سجّل في أي مكان، والمزامنة حين يعود الاتصال."),
            ("وحداتك وعملتك", "كيلومتر أو ميل، لتر أو جالون، وبعملة بلدك."),
            ("مظهر فاتح وداكن", "يتبع جهازك، أو تختاره أنت."),
            ("بلا إعلانات", "لا إعلانات في التطبيق، لا اليوم ولا مع الاشتراك."),
            ("مجاني، وبريميوم اختياري", "سيارات بلا حد، تقارير السنة وكل المدة، ووثائق بلا حد."),
        ],
        "close_h2": "ابدأ من أول تعبئة",
        "close_p": "حمّل طبلون، أضف سيارتك، وسجّل تعبئتك القادمة. الباقي يحسبه التطبيق.",
        "foot": [("الدعم", f"{PAGES}/"), ("شروط الاستخدام", f"{PAGES}/terms.html"),
                 ("سياسة الخصوصية", f"{PAGES}/privacy.html"), ("حذف الحساب", f"{PAGES}/delete-account.html")],
        "fine": "© 2026 Osama Aldhawi. Apple, the Apple logo and App Store are trademarks of Apple Inc. Google Play and the Google Play logo are trademarks of Google LLC. HUAWEI AppGallery is a trademark of Huawei Technologies Co., Ltd.",
    },
    "en": {
        "dir": "ltr", "path": "en/", "assets": "../assets", "other_href": "../", "other_name": "العربية", "other_lang": "ar",
        "title": "Tablon: Fuel, service & car documents",
        "description": "Tablon is a full record of your car: log fuel, maintenance and running costs, see your real consumption, and get a reminder before the oil change or insurance is due. For iPhone and Android.",
        "name": "Tablon",
        "h1": "Your car, <em>in numbers.</em>",
        "lead": "Tablon is a full record of your car in your pocket: what you spent, what it burns, and when the next service is due.",
        "apple_alt": "Download on the App Store", "google_alt": "Get it on Google Play",
        "soon_small": "Coming soon to", "soon_label": "HUAWEI AppGallery, coming soon",
        "apple_name": "the App Store", "google_name": "Google Play", "and": " and ",
        "soon_note": "Coming soon to {stores}.",
        "stage_alt": ["Tablon's Home: your car, the next service and where you parked", "The \"Where did I park?\" compass that points you to your car"],
        "features": [
            {
                "h2": "A fill-up in seconds",
                "p": "Type two of amount, quantity and price per liter, and the third is worked out for you. The odometer is read with the camera instead of typed.",
                "points": ["Real consumption, measured between full tanks", "L/100 km, km/L or miles per gallon",
                           "Fuel, maintenance and expenses in one log"],
                "shots": [("fuel-dark", "Finishing a fill-up: cost, liters and odometer"), ("log-light", "Service: the log of services and what each cost")],
            },
            {
                "h2": "See where the money goes",
                "p": "A report for each month and for six months: fuel, maintenance and other expenses, with average consumption and cost per kilometer.",
                "points": ["Total spend and each category's share", "Distance driven in each period",
                           "Export the car's record as a PDF, with Premium"],
                "shots": [("stats-dark", "Stats: total spend, fuel, distance and consumption"), ("month-light", "The monthly expense report against last month")],
            },
            {
                "h2": "Never miss a date",
                "p": "A reminder before the oil and filters are due, by distance or by date, whichever comes first, and before the insurance, registration or driving license expires.",
                "points": ["38 kinds of maintenance to pick from", "Photos of your documents, always with you",
                           "Documents and their photos never reach our servers"],
                "shots": [("schedules-dark", "Service schedules suggested from your history"), ("documents-light", "Documents and their expiry dates")],
            },
        ],
        "more_h2": "And the details that matter",
        "legend": [
            ("iPhone and Android together", "Your record lives in your account and syncs between your phones."),
            ("Works offline", "Log anywhere; it syncs when the connection is back."),
            ("Your units, your currency", "Kilometers or miles, liters or gallons, in your own currency."),
            ("Light and dark", "Follows your phone, or pick one yourself."),
            ("No ads", "No ads in the app, with or without a subscription."),
            ("Free, with optional Premium", "Unlimited vehicles, year and all-time reports, unlimited documents."),
        ],
        "close_h2": "Start with your next fill-up",
        "close_p": "Get Tablon, add your car, and log your next fill-up. The app works out the rest.",
        "foot": [("Support", f"{PAGES}/"), ("Terms of Use", f"{PAGES}/terms.html#english"),
                 ("Privacy Policy", f"{PAGES}/privacy.html#english"), ("Delete account", f"{PAGES}/delete-account.html#english")],
        "fine": "© 2026 Osama Aldhawi. Apple, the Apple logo and App Store are trademarks of Apple Inc. Google Play and the Google Play logo are trademarks of Google LLC. HUAWEI AppGallery is a trademark of Huawei Technologies Co., Ltd.",
    },
}


def dial():
    """The instrument cluster behind the phones: ticks from 0 to 240 and a needle that climbs once."""
    center, start, span, top = 320, 135, 270, 240
    parts = []
    for value in range(0, top + 1, 4):
        angle = math.radians(start + span * value / top)
        major = value % 20 == 0
        inner, outer = (282 if major else 290), 304
        x1, y1 = center + inner * math.cos(angle), center + inner * math.sin(angle)
        x2, y2 = center + outer * math.cos(angle), center + outer * math.sin(angle)
        parts.append(f'<line class="tick{" tick--major" if major else ""}" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')
        if major:
            tx, ty = center + 262 * math.cos(angle), center + 262 * math.sin(angle)
            parts.append(f'<text x="{tx:.1f}" y="{ty:.1f}">{value}</text>')
    reading = 132
    swept = span * reading / top
    radius = 312
    length = 2 * math.pi * radius * swept / 360
    around = 2 * math.pi * radius
    parts.append(f'<circle class="sweep" cx="{center}" cy="{center}" r="{radius}" transform="rotate({start} {center} {center})" '
                 f'stroke-dasharray="{length:.1f} {around:.1f}" style="--full: {length:.1f}"/>')
    parts.append(f'<line class="needle" x1="{center + 150}" y1="{center}" x2="{center + 300}" y2="{center}" style="--needle: {start + swept:.1f}deg"/>')
    return f'<svg class="dial" viewBox="0 0 640 640" aria-hidden="true" focusable="false">{"".join(parts)}</svg>'


def phone(t, lang, name, alt, cls="", eager=False):
    loading = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<figure class="phone{cls}"><img src="{t["assets"]}/img/{lang}-{name}.webp" width="780" height="1613" '
            f'alt="{alt}" {loading}></figure>')


def badge(href, live, image, width, height, alt):
    """A store's own badge: a link once the app is public there, and only a picture before."""
    picture = f'<img src="{image}" width="{width}" height="{height}" alt="{alt}">'
    if live:
        return f'<a class="store" href="{href}">{picture}</a>'
    return f'<span class="store store--waiting">{picture}</span>'


def stores(t, lang):
    apple = badge(APP_STORE, LIVE["app_store"], f'{t["assets"]}/img/app-store-{lang}.svg', 120, 40, t["apple_alt"])
    google = badge(GOOGLE_PLAY, LIVE["google_play"], f'{t["assets"]}/img/google-play-{lang}.png', 564, 168, t["google_alt"])
    huawei = (f'<span class="store store--soon" role="img" aria-label="{t["soon_label"]}">'
              f'<small>{t["soon_small"]}</small><b dir="ltr">HUAWEI AppGallery</b></span>')
    waiting = [name for name, key in ((t["apple_name"], "app_store"), (t["google_name"], "google_play")) if not LIVE[key]]
    note = f'<p class="soon">{t["soon_note"].format(stores=t["and"].join(waiting))}</p>' if waiting else ""
    return f'<div class="stores">{apple}{google}{huawei}</div>{note}'


def feature(t, lang, item, flip):
    points = "".join(f"<li>{point}</li>" for point in item["points"])
    shots = "".join(phone(t, lang, name, alt) for name, alt in item["shots"])
    one = " shots--one" if len(item["shots"]) == 1 else ""
    return (f'<section class="feature{" feature--flip" if flip else ""} wrap">'
            f'<div><h2>{item["h2"]}</h2><p>{item["p"]}</p><ul class="points">{points}</ul></div>'
            f'<div class="shots{one}">{shots}</div></section>')


# The page is served through Cloudflare, which would rewrite an email address in it and add a
# script of its own to put it back. The email_off comments around the address tell it not to.
def page(lang):
    t = dict(TEXT[lang])
    t["title"], t["description"] = html.escape(t["title"]), html.escape(t["description"])
    a = t["assets"]
    url = f'{SITE}/{t["path"]}'
    features = "\n".join(feature(t, lang, item, index % 2 == 1) for index, item in enumerate(t["features"]))
    legend = "".join(f"<div><dt>{term}</dt><dd>{detail}</dd></div>" for term, detail in t["legend"])
    foot = "".join(f'<a href="{href}">{name}</a>' for name, href in t["foot"])
    return f"""<!doctype html>
<html lang="{lang}" dir="{t["dir"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["description"]}">
<meta name="theme-color" content="#0b0f18">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="ar" href="{SITE}/">
<link rel="alternate" hreflang="en" href="{SITE}/en/">
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{t["title"]}">
<meta property="og:description" content="{t["description"]}">
<meta property="og:image" content="{SITE}/assets/img/share-v2-{lang}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}/assets/img/share-v2-{lang}.jpg">
<link rel="icon" href="{a}/img/icon.svg" type="image/svg+xml">
<link rel="icon" href="{a}/img/icon-64.png" type="image/png" sizes="64x64">
<link rel="apple-touch-icon" href="{a}/img/icon-180.png">
<link rel="preload" href="{a}/fonts/readex-bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{a}/fonts/readex-regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{a}/site.css">
</head>
<body>
<header class="top wrap">
<a class="brand" href="{url}"><img src="{a}/img/icon-180.png" width="40" height="40" alt="">{t["name"]}</a>
<a class="lang" href="{t["other_href"]}" lang="{t["other_lang"]}" hreflang="{t["other_lang"]}">{t["other_name"]}</a>
</header>
<main>
<section class="hero wrap">
<div>
<h1>{t["h1"]}</h1>
<p class="lead">{t["lead"]}</p>
{stores(t, lang)}
</div>
<div class="stage"><div class="stage__in">
{dial()}
{phone(t, lang, "home-dark", t["stage_alt"][0], " phone--front", eager=True)}
{phone(t, lang, "parking-light", t["stage_alt"][1], " phone--back", eager=True)}
</div></div>
</section>
{features}
<section class="more wrap">
<h2>{t["more_h2"]}</h2>
<dl class="legend">{legend}</dl>
</section>
<section class="close wrap">
<img class="mark" src="{a}/img/icon-180.png" width="80" height="80" alt="" loading="lazy">
<h2>{t["close_h2"]}</h2>
<p>{t["close_p"]}</p>
{stores(t, lang)}
</section>
</main>
<footer class="foot">
<div class="wrap">
<nav>{foot}<!--email_off--><a href="mailto:{SUPPORT}" dir="ltr">{SUPPORT}</a><!--/email_off--></nav>
<p class="fine" lang="en" dir="ltr">{t["fine"]}</p>
</div>
</footer>
</body>
</html>
"""


def not_found():
    """The page GitHub Pages serves for an address that does not exist. It can be asked for at
    any depth, so its files are named from the site's root."""
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>الصفحة غير موجودة · طبلون</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="#0b0f18">
<link rel="icon" href="/assets/img/icon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/img/icon-64.png" type="image/png" sizes="64x64">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
<header class="top wrap">
<a class="brand" href="/"><img src="/assets/img/icon-180.png" width="40" height="40" alt="">طبلون</a>
<a class="lang" href="/en/" lang="en" hreflang="en">English</a>
</header>
<main>
<section class="close wrap">
<h2>هذه الصفحة غير موجودة</h2>
<p>ربما تغيّر العنوان أو كُتب بخطأ. <a href="/">عُد إلى الصفحة الرئيسية</a>.</p>
<p lang="en" dir="ltr">This page does not exist. <a href="/en/">Go to the home page</a>.</p>
</section>
</main>
</body>
</html>
"""


(ROOT / "404.html").write_text(not_found(), encoding="utf-8")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{SITE}/{TEXT[lang]['path']}</loc></url>\n" for lang in TEXT)
    + "</urlset>\n",
    encoding="utf-8",
)

# What ties the domain to the two apps, so that a passkey made for 6ablon.app can be used by
# them: Apple reads the first file, Android the second. Every value is public: the Apple team
# and bundle identifiers, and the fingerprints of the certificates the Android app is signed
# with (Google Play's two app signing keys, the upload key, and the test builds' key).
ANDROID_RELATIONS = ["delegate_permission/common.handle_all_urls", "delegate_permission/common.get_login_creds"]
ANDROID_APPS = {
    "com.osamaaldhawi.tablon": [
        "A8:7C:4A:27:42:B0:30:E9:FC:2F:D8:7C:B5:67:B7:CE:C0:95:06:54:86:C9:B3:FA:3C:4B:FC:D0:EC:7D:81:E3",
        "25:4B:CF:04:35:00:46:40:CA:AB:BD:CA:DF:1D:68:47:A9:5F:B2:2F:50:98:14:6A:F6:57:AF:B0:14:54:59:61",
        "41:52:C9:CD:CF:CE:4B:53:91:F0:81:2A:4A:67:BE:F7:98:23:09:43:2A:6A:51:4A:1D:0D:C8:DD:39:FA:03:4C",
    ],
    "com.osamaaldhawi.tablon.debug": [
        "02:69:C4:4B:E7:81:1B:09:6F:67:07:B2:B9:14:46:4B:00:E6:56:B4:46:79:B9:61:22:7E:22:9F:9E:F8:A4:28",
    ],
}
WELL_KNOWN = ROOT / ".well-known"
WELL_KNOWN.mkdir(exist_ok=True)
(WELL_KNOWN / "apple-app-site-association").write_text(
    json.dumps({"webcredentials": {"apps": ["8V25E4ENDG.com.osamaaldhawi.tablon"]}}, indent=2) + "\n",
    encoding="utf-8",
)
(WELL_KNOWN / "assetlinks.json").write_text(
    json.dumps(
        [
            {
                "relation": ANDROID_RELATIONS,
                "target": {"namespace": "android_app", "package_name": package, "sha256_cert_fingerprints": fingerprints},
            }
            for package, fingerprints in ANDROID_APPS.items()
        ],
        indent=2,
    )
    + "\n",
    encoding="utf-8",
)

for lang in TEXT:
    target = ROOT / TEXT[lang]["path"] / "index.html"
    target.parent.mkdir(exist_ok=True)
    target.write_text(page(lang), encoding="utf-8")
    print(target.relative_to(ROOT), len(page(lang)))

"""Render both landing pages and discovery files. Legal pages are standalone sources."""

from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent
(ROOT / "en").mkdir(exist_ok=True)
domain = "https://6ablon.app/"


def protect(t):
    # Prevent Cloudflare from injecting email-decoding JavaScript into a script-free site.
    return re.sub(
        r'<a [^>]*href="mailto:[^"]+"[^>]*>.*?</a>',
        r"<!--email_off-->\g<0><!--/email_off-->",
        t,
    )


def icon(key):
    paths = {
        "lang": "M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0M2 12h20M12 2C6 8 6 16 12 22C18 16 18 8 12 2",
        "down": "M12 3v17m-7-7 7 7 7-7",
        "open": "M4 10V4h6M14 4h6v6M4 14v6h6m4 0h6v-6",
        "phone": "M8 2h8q3 0 3 3v14q0 3-3 3H8q-3 0-3-3V5q0-3 3-3M10 19h4",
        "mail": "M4 4h16q2 0 2 2v12q0 2-2 2H4q-2 0-2-2V6q0-2 2-2M2 6l10 8L22 6",
    }
    return f'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{paths[key]}"/></svg>'


def head(title, desc, url):
    return f"""<!doctype html>
<html lang="{lang}" dir="{direction}">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; base-uri 'none'; object-src 'none'; form-action 'none'; script-src 'none'; img-src 'self'; font-src 'self'; style-src 'self'; connect-src 'none'">
<meta name="referrer" content="no-referrer">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#051930">
<link rel="canonical" href="{domain}{url}">
<link rel="alternate" hreflang="ar" href="{domain}">
<link rel="alternate" hreflang="en" href="{domain}en/">
<link rel="alternate" hreflang="x-default" href="{domain}">
<meta property="og:type" content="website">
<meta property="og:url" content="{domain}{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:locale" content="{lang}_KW">
<meta property="og:image" content="{domain}assets/share-{lang}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{brand} · {t("الواجهة الرئيسية", "Dashboard")}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{p}assets/icon.png">
<link rel="apple-touch-icon" href="{p}assets/icon.png">
<link rel="stylesheet" href="{p}assets/web.css">
</head>
<body>
<a class="skip" href="#main">{t("انتقل للمحتوى", "Skip to content")}</a>"""


def logo():
    return f'<a class="logo" href="index.html"><img src="{p}assets/icon.png" width="48" height="48" alt="">{brand}</a>'


def header():
    target = "en/index.html" if ar else "../index.html"
    return f"""<header><div class="wrap bar">
{logo()}
<nav aria-label="{t("التنقل الرئيسي", "Main navigation")}">
<a href="#tour">{t("جولة في التطبيق", "App tour")}</a>
<a href="#questions">{t("الأسئلة الشائعة", "FAQ")}</a>
<a href="{p}privacy.html{hash_en}">{t("الخصوصية", "Privacy")}</a>
</nav>
<a class="language" href="{target}" lang="{other}" dir="{t("ltr", "rtl")}">{icon("lang")}{t("English", "العربية")}</a>
</div></header>"""


def footer():
    return f"""<footer><div class="wrap bar">
{logo()}
<nav aria-label="{t("روابط مفيدة", "Useful links")}">
<a href="{p}privacy.html{hash_en}">{t("سياسة الخصوصية", "Privacy policy")}</a>
<a href="{p}terms.html{hash_en}">{t("شروط الاستخدام", "Terms of use")}</a>
<a href="{p}delete-account.html{hash_en}">{t("حذف الحساب", "Delete account")}</a>
</nav>
<a class="contact" dir="ltr" href="mailto:support@6ablon.app">{icon("mail")}support@6ablon.app</a>
</div><p class="wrap copyright" dir="ltr" lang="en">© 2026 Osama Aldhawi</p></footer>
</body>
</html>"""


features = [
    (
        "نظرة على سيارتك",
        "Your dashboard",
        "تابع العدّاد وموعد الصيانة الجاية من أول شاشة.",
        "See your mileage and next service at a glance.",
    ),
    (
        "تعبئة الوقود",
        "Fuel stops",
        "سجّل المبلغ واللترات وقت التعبئة وراجع أرقامك قبل الحفظ.",
        "Enter the amount and litres at the pump and check the numbers before saving.",
    ),
    (
        "مواعيد الصيانة",
        "Service schedule",
        "تابع موعد تغيير الزيت والإطارات حسب الوقت والمسافة.",
        "Check when oil changes and tyre replacements are due by date or mileage.",
    ),
    (
        "وين ركنت؟",
        "Where did I park?",
        "احفظ مكان سيارتك وارجع لها باتباع الاتجاه والمسافة.",
        "Save your parking spot and follow the directions back to your car.",
    ),
    (
        "مواعيد التجديد",
        "Renewals",
        "سجّل تواريخ انتهاء الوثائق عشان تتذكر تجديدها.",
        "Keep track of expiry dates so you know when to renew.",
    ),
    (
        "مصاريف السيارة",
        "Running costs",
        "شوف شكثر صرفت على الوقود والصيانة وقارن بين الفترات.",
        "Compare fuel and service expenses over time.",
    ),
]
questions = [
    (
        "شلون أنزّل طبلون؟",
        "How can I get Tablon?",
        "طبلون حاليًا في اختبار مغلق على الآيفون وأندرويد. إذا وصلتك دعوة، افتح رابطها من تلفونك واتبع الخطوات.",
        "Tablon is in closed testing on iPhone and Android. If you have an invitation, open its link on your phone and follow the steps.",
    ),
    (
        "أقدر أضيف أكثر من سيارة؟",
        "Can I add more than one car?",
        "إي، لكل سيارة سجلها الخاص. من الرئيسية، استخدم الأسهم على صورة السيارة للتنقّل بين سياراتك.",
        "Yes. Each car has its own records. Use the arrows on the dashboard photo to switch cars.",
    ),
    (
        "أحتاج الكاميرا عشان أسجّل تعبئة؟",
        "Do I need the camera to log fuel?",
        "تقدر تدخل الأرقام يدويًا. إذا مسحت شاشة المضخة بالكاميرا، طابق المبلغ واللترات مع الشاشة قبل ما تحفظ.",
        "You can enter the numbers by hand. If you scan the pump, check the amount and litres against the display before saving.",
    ),
    ("وين ألقى مساعدة؟", "How can I get help?", "راسلنا على", "Email us at"),
]
for lang in ["en", "ar"]:
    ar = lang == "ar"

    def t(a, b):
        return a if ar else b

    direction = t("rtl", "ltr")
    other = t("en", "ar")
    p = t("", "../")
    hash_en = t("", "#english")
    brand = t("طبلون", "Tablon")
    title = t(
        "طبلون | الوقود والصيانة ومصاريف السيارة",
        "Tablon | Fuel, maintenance and car expenses",
    )
    desc = t(
        "تابع صيانة سيارتك وتعبئات الوقود وتكاليفها، واحفظ مكان الركنة مع طبلون للآيفون وأندرويد.",
        "Track fuel, service and expenses and find your parked car with Tablon for iPhone and Android.",
    )

    def phone(device, n, hero=False):
        src = f"{p}assets/{device}-{lang}-{n}.webp"
        data = (ROOT / "assets" / src.split("/")[-1]).read_bytes()
        if data[12:16] != b"VP8 " or data[23:26] != b"\x9d\x01\x2a":
            raise ValueError("Expected a lossy VP8 WebP screenshot: " + src)
        w, h = (int.from_bytes(data[x : x + 2], "little") & 0x3FFF for x in (26, 28))
        alt = t(*features[n][:2]) + " · " + ("iPhone" if device == "ios" else "Android")
        if hero:
            return f'<div class="device"><img fetchpriority="high" src="{src}" width="{w}" height="{h}" alt="{alt}"></div>'
        return f'<a class="device" href="{src}" aria-label="{t("تكبير", "Enlarge")} {alt}"><img loading="lazy" src="{src}" width="{w}" height="{h}" alt="{alt}"><span>{icon("open")}</span></a>'

    content = f"""{head(title, desc, t("", "en/"))}
{header()}
<main id="main">
<section class="hero">
<div class="landscape"></div>
<div class="wrap lead">
<div class="copy">
<p class="eyebrow">{t("طبلون للآيفون وأندرويد", "Tablon for iPhone and Android")}</p>
<h1>{t("سيارتك،", "Your car,")} <span>{t("بنظرة واحدة", "at a glance")}</span></h1>
<p class="intro">{t("اعرف متى تصين سيارتك، وكم صرفت عليها، ووين ركنتها.", "Know when service is due, what you’ve spent and where you parked.")}</p>
<a class="cta" href="#tour">{t("استكشف التطبيق", "Explore the app")}{icon("down")}</a>
<p class="beta">{t("النسخة التجريبية متاحة بدعوة فقط", "Closed beta · By invitation only")}</p>
</div>
{phone("ios", 0, True)}
</div>
</section>
<section class="wrap tour" id="tour">
<h2>{t("جولة في طبلون", "Explore Tablon")}</h2>
<p>{t("اختَر جهازك واضغط على أي شاشة لتكبيرها.", "Choose a device and select any screen to enlarge it.")}</p>
<fieldset>
<legend class="visually-hidden">{t("اختر نوع الجهاز", "Choose a device")}</legend>
<input class="visually-hidden" type="radio" name="device" id="ios" checked><label for="ios">{icon("phone")}{t("آيفون", "iPhone")}</label>
<input class="visually-hidden" type="radio" name="device" id="android"><label for="android">{icon("phone")}{t("أندرويد", "Android")}</label>"""
    for device in ["ios", "android"]:
        content += f'\n<div class="gallery {device}" lang="{lang}">\n'
        for i, (a, b, c, d) in enumerate(features):
            content += f"<article><h3>{t(a, b)}</h3><p>{t(c, d)}</p>{phone(device, i)}</article>\n"
        content += "</div>"
    content += f"""\n</fieldset>
</section>
<section id="questions"><div class="wrap faq">
<h2>{t("الأسئلة الشائعة", "Questions & answers").replace("&", "&amp;")}</h2>
<div>"""
    for n, (a, b, c, d) in enumerate(questions):
        answer = t(c, d)
        if n == 3:
            answer += (
                ' <a href="mailto:support@6ablon.app" dir="ltr">support@6ablon.app</a>'
            )
        content += f"\n<details><summary>{t(a, b)}</summary><p>{answer}</p></details>"
    content += "\n</div></div></section>\n</main>\n" + footer()
    (ROOT / t("index.html", "en/index.html")).write_text(protect(content) + "\n")

(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(
        f"  <url><loc>{domain}{x}</loc></url>\n"
        for x in ["", "en/", "privacy.html", "terms.html", "delete-account.html"]
    )
    + "</urlset>\n"
)
(ROOT / "robots.txt").write_text(
    "User-agent: *\nAllow: /\n\nSitemap: https://6ablon.app/sitemap.xml\n"
)
(ROOT / "404.html").write_text(
    """<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; base-uri 'none'; object-src 'none'; form-action 'none'; script-src 'none'; img-src 'self'; font-src 'self'; style-src 'self'; connect-src 'none'">
<meta name="referrer" content="no-referrer">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>الصفحة غير موجودة · طبلون</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="#051930">
<link rel="icon" href="/assets/img/icon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/img/icon-64.png" type="image/png" sizes="64x64">
<link rel="stylesheet" href="/assets/web.css">
</head>
<body>
<header><div class="wrap bar">
<a class="logo" href="/"><img src="/assets/img/icon-180.png" width="40" height="40" alt="">طبلون</a>
<a class="language" href="/en/" lang="en" hreflang="en">English</a>
</div></header>
<main class="legal wrap">
<section>
<h1>هذه الصفحة غير موجودة</h1>
<p>ربما تغيّر العنوان أو كُتب بخطأ. <a href="/">عُد إلى الصفحة الرئيسية</a>.</p>
<p lang="en" dir="ltr">This page does not exist. <a href="/en/">Go to the home page</a>.</p>
</section>
</main>
</body>
</html>
""",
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

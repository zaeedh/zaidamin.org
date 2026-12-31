"""

Academic Golden Ratio Static Site Generator - zaidamin.org

Epigraph (Qur'an 31:27) • Option 1 Storm Banner Across All Pages • Wardiere Showcase Layout

Author: Antigravity AI & Dr. Zaid Amin

"""



import json

import os

import re

import shutil

import html

import html as _html_mod

import math

import urllib.parse



def escape_html(val):

    return _html_mod.escape(str(val or ''), quote=True)

from pathlib import Path



BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"

DIST_DIR = BASE_DIR / "dist"

ASSETS_DIR = BASE_DIR / "assets"



def load_json(filename):

    with open(DATA_DIR / filename, "r", encoding="utf-8") as f:

        return json.load(f)


def load_visible_articles():
    """Load only articles enabled for public display (visible != False and not hidden)."""
    if not (DATA_DIR / "articles.json").exists():
        return []
    articles = load_json("articles.json")
    return [a for a in articles if a.get("visible", True) is not False and not a.get("hidden", False)]



def minify_css(css: str) -> str:
    """Enterprise-grade CSS minifier preserving calc, media queries, and animations."""
    # Strip multiline comments
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.DOTALL)
    # Collapse multiple whitespaces
    css = re.sub(r'\s+', ' ', css)
    # Remove space around delimiters safely
    css = re.sub(r'\s*([\{\}:;,>+~])\s*', r'\1', css)
    # Remove empty rules iteratively
    prev_len = len(css) + 1
    while len(css) < prev_len:
        prev_len = len(css)
        css = re.sub(r'[^{};]+{}', '', css)
    # Collapse multiple semicolons
    css = re.sub(r';;+', ';', css)
    # Restore necessary space in media queries around 'and'
    css = re.sub(r'\band\(', 'and (', css)
    css = re.sub(r'\)\band', ') and', css)
    # Restore strictly required spaces around + and - inside calc() per CSS specification
    def restore_calc_spaces(match):
        expr = match.group(0)
        expr = re.sub(r'(?<=[0-9%a-zA-Z\)])\+(?=[0-9])', ' + ', expr)
        expr = re.sub(r'(?<=[0-9%a-zA-Z\)])-(?=[0-9])', ' - ', expr)
        return expr
    css = re.sub(r'calc\([^)]+\)', restore_calc_spaces, css)
    # Remove trailing semicolons before closing brace
    css = re.sub(r';\}', '}', css)
    return css.strip()


def minify_js(code: str) -> str:
    """Enterprise-grade JS minifier stripping comments and redundant whitespace."""
    code = re.sub(r'/\*[\s\S]*?\*/', '', code)
    lines = []
    for line in code.splitlines():
        trimmed = line.strip()
        if trimmed.startswith('//'):
            continue
        lines.append(line.rstrip())
    return '\n'.join([l for l in lines if l.strip()])


def resolve_optimal_image(img_path: str) -> str:
    """Returns .webp version if available on disk for massive bandwidth savings."""
    if not img_path:
        return "assets/images/thumb-research.jpg"
    clean_p = img_path.lstrip("/").replace("\\", "/")
    if "." in clean_p:
        webp_candidate = clean_p.rsplit(".", 1)[0] + ".webp"
        if os.path.exists(webp_candidate):
            return "/" + webp_candidate if img_path.startswith("/") else webp_candidate
    return img_path


def normalize_asset_paths(html: str) -> str:
    """Ensure all local asset and image paths start with a leading slash and optimal .webp formats."""
    # 1. Any HTML attribute, JSON key, JS string, or CSS url referencing assets/(images|css|js|docs|icons|fonts|media)/
    html = re.sub(r'(?<=["\'\(])assets/(?=(?:images|css|js|docs|icons|fonts|media)/)', r'/assets/', html)
    # 2. Also cover any remaining standard attributes just in case
    html = re.sub(r'(\b(?:src|srcset|href|poster|data-[a-zA-Z0-9_-]+)=["\'])assets/', r'\1/assets/', html)
    # 3. JS / DOM forms: this.src='assets/...', .src = 'assets/...'
    html = re.sub(r'(\b(?:this\.)?src\s*=\s*["\'])assets/', r'\1/assets/', html)

    # 4. Automatically upgrade .jpg/.jpeg/.png references to modern .webp if equivalent exists on disk
    def _webp_sub(match):
        prefix = match.group(1)
        path = match.group(2)
        suffix = match.group(3)
        clean = path.lstrip("/").replace("\\", "/")
        if "." in clean:
            base, ext = clean.rsplit(".", 1)
            webp_file = base + ".webp"
            if (BASE_DIR / webp_file).exists() or os.path.exists(webp_file):
                new_path = ("/" if path.startswith("/") else "") + webp_file
                return f"{prefix}{new_path}{suffix}"
        return match.group(0)

    # Match attributes: src, srcset, poster, data-*, or JSON "image": "..."
    html = re.sub(r'(\b(?:src|srcset|poster|data-[a-zA-Z0-9_-]+|image)=[\'"])([^\'"]+\.(?:jpg|jpeg|png))([\'"])', _webp_sub, html, flags=re.IGNORECASE)
    # Match JS inline fallback assignments
    html = re.sub(r'(\b(?:this\.)?src\s*=\s*[\'"])([^\'"]+\.(?:jpg|jpeg|png))([\'"])', _webp_sub, html, flags=re.IGNORECASE)
    # Match CSS url(...)
    html = re.sub(r'(url\([\'"]?)(/assets/[^\'")\s]+\.(?:jpg|jpeg|png))([\'"]?\))', _webp_sub, html, flags=re.IGNORECASE)
    return html



# ==============================================================================
# SACRED LOTUS SYMBOL SVG (PRISTINE GOLDEN LOTUS EMBLEM)
# ==============================================================================
def render_lotus_symbol_svg():

    return '''<svg class="lotus-svg lotus-hybrid-svg" width="40.34" height="34.58" viewBox="0 0 100 86" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">

  <defs>

    <!-- Premium Multi-Tiered Golden Lotus Gradient matching user reference -->

    <linearGradient id="lotusGoldLuxeGrad" x1="0%" y1="0%" x2="0%" y2="100%">

      <stop offset="0%" stop-color="#fffceb" stop-opacity="0.95" />

      <stop offset="25%" stop-color="#fae6a0" stop-opacity="0.88" />

      <stop offset="65%" stop-color="#d4af37" stop-opacity="0.78" />

      <stop offset="100%" stop-color="#854d0e" stop-opacity="0.92" />

    </linearGradient>



    <!-- Warm Volumetric Stamen Halo Gradient -->

    <radialGradient id="lotusStamenRadial" cx="50%" cy="50%" r="50%">

      <stop offset="0%" stop-color="#fef08a" stop-opacity="0.95" />

      <stop offset="45%" stop-color="#fb923c" stop-opacity="0.50" />

      <stop offset="100%" stop-color="#a855f7" stop-opacity="0" />

    </radialGradient>



    <filter id="lotusGlowFilter" x="-40%" y="-40%" width="180%" height="180%">

      <feGaussianBlur stdDeviation="3.2" result="blur" />

      <feComposite in="SourceGraphic" in2="blur" operator="over" />

    </filter>

      <!-- Ethereal Soft Translucent Flash Light Radial Gradient -->
    <radialGradient id="lotusFlashSoftRadial" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.85" />
      <stop offset="25%" stop-color="#fae6a0" stop-opacity="0.55" />
      <stop offset="60%" stop-color="#38bdf8" stop-opacity="0.22" />
      <stop offset="100%" stop-color="#a855f7" stop-opacity="0" />
    </radialGradient>
  </defs>



    <!-- Ambient Living Core Halo -->
  <circle cx="50" cy="70" r="14" fill="url(#lotusStamenRadial)" class="lotus-halo" filter="url(#lotusGlowFilter)" />

  <!-- Soft Smooth Transparent Flash Light Flare for Landing Bloom -->
  <circle cx="50" cy="56" r="28" fill="url(#lotusFlashSoftRadial)" class="lotus-flash-light" filter="url(#lotusGlowFilter)" />



  <g transform="translate(50, 70)">

    <!-- LAYER 1: Default 9-Petal Multi-Tiered Translucent Golden Lotus (Resting State with Breathing Shimmer) -->

    <g class="lotus-gold-layer">

      <!-- Far Outer Horizontal Bottom Wings (Cradle) -->

      <path class="gold-petal gp-wing-left"  d="M 0 0 C -9 -14, -13 -32, 0 -48 C 13 -32, 9 -14, 0 0 Z" />

      <path class="gold-petal gp-wing-right" d="M 0 0 C -9 -14, -13 -32, 0 -48 C 13 -32, 9 -14, 0 0 Z" />

      <!-- Outer Mid Tier -->

      <path class="gold-petal gp-out-left"   d="M 0 0 C -10 -15, -14 -35, 0 -51 C 14 -35, 10 -15, 0 0 Z" />

      <path class="gold-petal gp-out-right"  d="M 0 0 C -10 -15, -14 -35, 0 -51 C 14 -35, 10 -15, 0 0 Z" />

      <!-- Mid Tier -->

      <path class="gold-petal gp-mid-left"   d="M 0 0 C -11 -16, -14.5 -38, 0 -54 C 14.5 -38, 11 -16, 0 0 Z" />

      <path class="gold-petal gp-mid-right"  d="M 0 0 C -11 -16, -14.5 -38, 0 -54 C 14.5 -38, 11 -16, 0 0 Z" />

      <!-- Inner Pair -->

      <path class="gold-petal gp-in-left"    d="M 0 0 C -10.5 -16, -13.5 -38, 0 -53 C 13.5 -38, 10.5 -16, 0 0 Z" />

      <path class="gold-petal gp-in-right"   d="M 0 0 C -10.5 -16, -13.5 -38, 0 -53 C 13.5 -38, 10.5 -16, 0 0 Z" />

      <!-- Center Apex Petal (Tallest) -->

      <path class="gold-petal gp-center"     d="M 0 0 C -10.5 -17, -13.5 -40, 0 -56 C 13.5 -40, 10.5 -17, 0 0 Z" />

    </g>



    <!-- LAYER 2: Sacred 7-Petal Rainbow Chakra Blossom (Awakens upon Hover/Click from Bud to Full Bloom) -->

    <g class="lotus-rainbow-layer">

      <!-- Outer Left: Sunbeam Golden Yellow -->

      <path class="rainbow-petal p-yellow" fill="#FACC15" d="M 0 0 C -12.5 -13, -13.5 -35, 0 -48 C 13.5 -35, 12.5 -13, 0 0 Z" />

      <!-- Outer Right: Fresh Spring Green -->

      <path class="rainbow-petal p-green"  fill="#4ADE80" d="M 0 0 C -12.5 -13, -13.5 -35, 0 -48 C 13.5 -35, 12.5 -13, 0 0 Z" />

      <!-- Mid Left: Warm Sunset Orange -->

      <path class="rainbow-petal p-orange" fill="#FB923C" d="M 0 0 C -14 -14, -14.5 -38, 0 -52 C 14.5 -38, 14 -14, 0 0 Z" />

      <!-- Mid Right: Turquoise Aqua Cyan -->

      <path class="rainbow-petal p-cyan"   fill="#38BDF8" d="M 0 0 C -14 -14, -14.5 -38, 0 -52 C 14.5 -38, 14 -14, 0 0 Z" />

      <!-- Inner Left: Radiant Rose Pink -->

      <path class="rainbow-petal p-pink"   fill="#F472B6" d="M 0 0 C -14.5 -15, -15 -41, 0 -56 C 15 -41, 14.5 -15, 0 0 Z" />

      <!-- Inner Right: Sky Cerulean Blue -->

      <path class="rainbow-petal p-blue"   fill="#60A5FA" d="M 0 0 C -14.5 -15, -15 -41, 0 -56 C 15 -41, 14.5 -15, 0 0 Z" />

      <!-- Center Crown: Sacred Royal Violet -->

      <path class="rainbow-petal p-violet" fill="#A855F7" d="M 0 0 C -15 -16, -15.5 -44, 0 -60 C 15.5 -44, 15 -16, 0 0 Z" />

    </g>

  </g>

</svg>'''



def render_svg_icon(name):

    icons = {

        "scholar": '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M12 24a7 7 0 1 1 0-14 7 7 0 0 1 0 14zm0-24L0 9.5l4.8 3.8v6.7L12 24l7.2-4v-6.7l4.8-3.8L12 0zm0 3.7l7.1 5.8-7.1 5.8-7.1-5.8 7.1-5.8z"/></svg>',

        "orcid": '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M12 0C5.372 0 0 5.372 0 12s5.372 12 12 12 12-5.372 12-12S18.628 0 12 0zM7.369 4.378c.525 0 .947.431.947.947s-.422.947-.947.947a.95.95 0 0 1-.947-.947c0-.525.422-.947.947-.947zm-.722 3.038h1.444v10.041H6.647V7.416zm3.562 0h3.9c3.712 0 5.344 2.653 5.344 5.025 0 2.578-2.016 5.025-5.325 5.025h-3.919V7.416zm1.444 1.306v7.444h2.297c2.359 0 3.8-1.381 3.8-3.722 0-2.203-1.406-3.722-3.8-3.722h-2.297z"/></svg>',

        "github": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0 0-.94-2.61c3.14-.35 6.44-1.54 6.44-7A5.44 5.44 0 0 0 20 4.77 5.07 5.07 0 0 0 19.91 1S18.73.65 16 2.48a13.38 13.38 0 0 0-7 0C6.27.65 5.09 1 5.09 1A5.07 5.07 0 0 0 5 4.77a5.44 5.44 0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7A3.37 3.37 0 0 0 9 18.13V22"></path></svg>',

        "linkedin": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"></path><rect x="2" y="9" width="4" height="12"></rect><circle cx="4" cy="4" r="2"></circle></svg>',

        "email": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"></path><polyline points="22,6 12,13 2,6"></polyline></svg>',

        "sciprofiles": '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 3c1.66 0 3 1.34 3 3s-1.34 3-3 3-3-1.34-3-3 1.34-3 3-3zm0 14.2c-2.5 0-4.71-1.28-6-3.22.03-1.99 4-3.08 6-3.08 1.99 0 5.97 1.09 6 3.08-1.29 1.94-3.5 3.22-6 3.22z"/></svg>',

        "researchgate": '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M19.586 0c-.818 0-1.508.19-2.073.565-.563.377-.97.936-1.213 1.68a3.193 3.193 0 0 0-.112.437 8.365 8.365 0 0 0-.078.53 9 9 0 0 0-.05.727c-.01.282-.013.621-.013 1.016a31.121 31.123 0 0 0 .014 1.017 9 9 0 0 0 .05.727 7.946 7.946 0 0 0 .077.53h-.005a3.334 3.334 0 0 0 .113.438c.245.743.65 1.303 1.214 1.68.565.376 1.256.564 2.075.564.8 0 1.536-.213 2.105-.603.57-.39.94-.916 1.175-1.65.076-.235.135-.558.177-.93a10.9 10.9 0 0 0 .043-1.207v-.82c0-.095-.047-.142-.14-.142h-3.064c-.094 0-.14.047-.14.141v.956c0 .094.046.14.14.14h1.666c.056 0 .084.03.084.086 0 .36 0 .62-.036.865-.038.244-.1.447-.147.606-.108.385-.348.664-.638.876-.29.212-.738.35-1.227.35-.545 0-.901-.15-1.21-.353-.306-.203-.517-.454-.67-.915a3.136 3.136 0 0 1-.147-.762 17.366 17.367 0 0 1-.034-.656c-.01-.26-.014-.572-.014-.939a26.401 26.403 0 0 1 .014-.938 15.821 15.822 0 0 1 .035-.656 3.19 3.19 0 0 1 .148-.76 1.89 1.89 0 0 1 .742-1.01c.344-.244.593-.352 1.137-.352.508 0 .815.096 1.144.303.33.207.528.492.764.925.047.094.111.118.198.07l1.044-.43c.075-.048.09-.115.042-.199a3.549 3.549 0 0 0-.466-.742 3 3 0 0 0-.679-.607 3.313 3.313 0 0 0-.903-.41A4.068 4.068 0 0 0 19.586 0zM8.217 5.836c-1.69 0-3.036.086-4.297.086-1.146 0-2.291 0-3.007-.029v.831l1.088.2c.744.144 1.174.488 1.174 2.264v11.288c0 1.777-.43 2.12-1.174 2.263l-1.088.2v.832c.773-.029 2.12-.086 3.465-.086 1.29 0 2.951.057 3.667.086v-.831l-1.49-.2c-.773-.115-1.174-.487-1.174-2.264v-4.784c.688.057 1.29.057 2.206.057 1.748 3.123 3.41 5.472 4.355 6.56.86 1.032 2.177 1.691 3.839 1.691.487 0 1.003-.086 1.318-.23v-.744c-1.031 0-2.063-.716-2.808-1.518-1.26-1.376-2.95-3.582-4.355-6.074 2.32-.545 4.04-2.722 4.04-4.9 0-3.208-2.492-4.698-5.758-4.698zm-.515 1.29c2.406 0 3.839 1.26 3.839 3.552 0 2.263-1.547 3.782-4.097 3.782-.974 0-1.404-.03-2.063-.086v-7.19c.66-.059 1.547-.059 2.32-.059z"/></svg>',

        "arrow-right": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="12" x2="19" y2="12"></line><polyline points="12 5 19 12 12 19"></polyline></svg>',

        "arrow-left": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="19" y1="12" x2="5" y2="12"></line><polyline points="12 19 5 12 12 5"></polyline></svg>',

        "external": '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path><polyline points="15 3 21 3 21 9"></polyline><line x1="10" y1="14" x2="21" y2="3"></line></svg>',

        "download": '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path><polyline points="7 10 12 15 17 10"></polyline><line x1="12" y1="15" x2="12" y2="3"></line></svg>',

        "search": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>'

    }

    return icons.get(name, "")



def get_page_browser_title(page_key, default_title=""):

    try:

        profile = load_json("profile.json")

        pt = profile.get("page_titles", {})

        if page_key in pt and str(pt[page_key]).strip():

            return str(pt[page_key]).strip()

        if page_key == "home" and profile.get("site_title", "").strip():

            return str(profile.get("site_title")).strip()

    except Exception:

        pass

    return default_title



def resolve_absolute_og_url(img_path: str) -> str:
    """Resolve any image path to an absolute https://zaidamin.org non-WebP URL when possible."""
    default_abs = "https://zaidamin.org/assets/images/og/default-og.jpg"
    raw = (img_path or "").strip()
    if not raw:
        return default_abs
    if raw.startswith("http://") or raw.startswith("https://"):
        return default_abs
    rel = raw.lstrip("/")
    if rel.lower().endswith(".webp"):
        stem = rel[:-5]
        for ext in (".png", ".jpg", ".jpeg"):
            if (BASE_DIR / (stem + ext)).exists():
                rel = stem + ext
                break
    return f"https://zaidamin.org/{rel}"


def get_html_head(
    title="Dr. Zaid Amin | Academic & Computational Researcher | zaidamin.org",
    description="",
    canonical_url="https://zaidamin.org/",
    og_type="website",
    og_image="/assets/images/og/default-og.jpg",
    og_image_width=1200,
    og_image_height=630,
    published_time="",
):

    profile = load_json("profile.json")

    ga_snippet = ""

    analytics_file = DATA_DIR / "analytics.json"

    if analytics_file.exists():

        try:

            analytics_cfg = load_json("analytics.json")

            ga_id = analytics_cfg.get("ga_measurement_id", "").strip()

            if analytics_cfg.get("ga_enabled") and ga_id and ga_id != "G-ZAIDAMIN01":

                ga_snippet = f'''

  <!-- Google tag (gtag.js) GA4 Real-Time Analytics (Option 2) -->

  <script async src="https://www.googletagmanager.com/gtag/js?id={ga_id}"></script>

  <script>

    window.dataLayer = window.dataLayer || [];

    function gtag(){{dataLayer.push(arguments);}}

    gtag('js', new Date());

    gtag('config', '{ga_id}', {{ 'anonymize_ip': true }});

  </script>'''

        except Exception:

            ga_snippet = ""



    if not description:

        description = profile["short_bio"]

    esc_title = escape_html(title)
    esc_desc = escape_html(description)
    esc_canonical = escape_html(canonical_url or "https://zaidamin.org/")
    abs_og_img = og_image if str(og_image).startswith("http") else resolve_absolute_og_url(og_image)
    esc_og_img = escape_html(abs_og_img)
    article_meta_tags = ""
    if og_type == "article":
        if published_time:
            article_meta_tags += f'\n  <meta property="article:published_time" content="{escape_html(published_time)}">'
        article_meta_tags += f'\n  <meta property="article:author" content="{escape_html(profile["social_links"]["linkedin"])}">'



    schema_json = {

        "@context": "https://schema.org",

        "@type": "Person",

        "name": profile["name"],

        "url": "https://zaidamin.org",

        "jobTitle": profile["title"],

        "worksFor": {

            "@type": "CollegeOrUniversity",

            "name": profile["affiliation"]["institution"],

            "url": profile["affiliation"]["website"]

        },

        "alumniOf": [

            {"@type": "CollegeOrUniversity", "name": "Universiti Kebangsaan Malaysia (UKM)"},

            {"@type": "CollegeOrUniversity", "name": "Universitas Bina Darma"}

        ],

        "knowsAbout": profile["research_keywords"],

        "sameAs": [

            profile["social_links"]["orcid"],

            profile["social_links"]["scholar"],

            profile["social_links"]["github"],

            profile["social_links"]["linkedin"],

            profile["social_links"]["sciprofiles"]

        ]

    }



    return f"""<!DOCTYPE html>

<html lang="en" data-theme="dark">

<head>

  <meta charset="UTF-8">

  <meta name="viewport" content="width=device-width, initial-scale=1.0">

  <!-- Force HTTPS Protocol & Auto-Upgrade Insecure Resources -->

  <meta http-equiv="Content-Security-Policy" content="upgrade-insecure-requests">

  <script>

    if (location.protocol === 'http:' && location.hostname !== 'localhost' && location.hostname !== '127.0.0.1') {{

      location.replace('https://' + location.hostname + location.pathname + location.search + location.hash);

    }}

  </script>

  <title>{esc_title}</title>

  <meta name="description" content="{esc_desc}">

  <meta name="author" content="Dr. Zaid Amin">

  <link rel="canonical" href="{esc_canonical}">



  <!-- Open Graph & LinkedIn / Twitter Social Card -->

  <meta property="og:site_name" content="Dr. Zaid Amin | zaidamin.org">

  <meta property="og:type" content="{escape_html(og_type)}">

  <meta property="og:url" content="{esc_canonical}">

  <meta property="og:title" content="{esc_title}">

  <meta property="og:description" content="{esc_desc}">

  <meta property="og:image" content="{esc_og_img}">

  <meta property="og:image:secure_url" content="{esc_og_img}">

  <meta property="og:image:width" content="{int(og_image_width)}">

  <meta property="og:image:height" content="{int(og_image_height)}">{article_meta_tags}

  <meta name="twitter:card" content="summary_large_image">

  <meta name="twitter:title" content="{esc_title}">

  <meta name="twitter:description" content="{esc_desc}">

  <meta name="twitter:image" content="{esc_og_img}">



  <!-- Google Scholar Indexing -->

  <meta name="citation_author" content="Amin, Zaid">

  <meta name="citation_author_institution" content="INTI International University">



  <!-- JSON-LD -->

  <script type="application/ld+json">

  {json.dumps(schema_json, indent=2)}

  </script>



  <!-- High-Speed Resource Preconnection & DNS Prefetching -->

  <link rel="dns-prefetch" href="//fonts.googleapis.com">
  <link rel="dns-prefetch" href="//fonts.gstatic.com">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Cormorant+Garamond:ital,wght@0,400;0,600;0,700;1,400;1,600&family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,400&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap">
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Cormorant+Garamond:ital,wght@0,400;0,600;0,700;1,400;1,600&family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,400&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" media="print" onload="this.media='all'">
  <noscript>
    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Cormorant+Garamond:ital,wght@0,400;0,600;0,700;1,400;1,600&family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,400&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap">
  </noscript>

  <link rel="preload" href="/assets/fonts/Lucida-Bright-Italic.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/SF-Pro-Text-Medium.woff2" as="font" type="font/woff2" crossorigin>

  <link rel="preload" as="style" href="/assets/css/style.min.css?v=8.2">
  <link rel="stylesheet" href="/assets/css/style.min.css?v=8.2">

  <!-- High-Definition Monogram Favicon Suite (Dr. Zaid Amin) -->

  <link rel="icon" type="image/x-icon" href="/favicon.ico">

  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">

  <link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">

  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">



  <!-- Enterprise Cyber Threat Defense & Zero-Vulnerability Architecture -->

  <meta http-equiv="X-Content-Type-Options" content="nosniff">

  <meta name="referrer" content="strict-origin-when-cross-origin">

  <meta http-equiv="Permissions-Policy" content="camera=(), microphone=(), geolocation=()">



  <!-- Seamless Address Bar Immersion & Native PWA App Manifest -->

  <meta name="theme-color" content="#020b14">

  <meta name="apple-mobile-web-app-capable" content="yes">

  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">

  <link rel="manifest" href="/site.webmanifest">

  {ga_snippet}

</head>

<body>

"""



def get_navigation_data():

    try:

        data = load_json("navigation.json")

        if data and isinstance(data, dict) and "main_menu" in data:

            if "footer_links" not in data:

                data["footer_links"] = [

                    {"id": "team", "label": "Research Team", "url": "research-team.html", "target": "_self", "icon": "👥", "enabled": True},

                    {"id": "supervision", "label": "Supervision Lab", "url": "prospective-students.html", "target": "_self", "icon": "🎓", "enabled": True},

                    {"id": "activity", "label": "Activity & Essays", "url": "research.html#articles", "target": "_self", "icon": "📑", "enabled": True},

                    {"id": "publications", "label": "Publications", "url": "publications.html", "target": "_self", "icon": "📚", "enabled": True},

                    {"id": "contact", "label": "Contact Inquiry", "url": "mailto:zaid.amin@newinti.edu.my", "target": "_self", "icon": "✉️", "enabled": True}

                ]

            if "page_shortcuts" not in data:

                data["page_shortcuts"] = [

                    {

                        "id": "pub_team_pill",

                        "page": "publications.html",

                        "page_label": "Research & Publications (publications.html)",

                        "label": "Research Team Shortcut Pill",

                        "display_text": "👥 Research Team ↗",

                        "title": "View Research Team & Supervision Roster",

                        "url": "research-team.html",

                        "target": "_self",

                        "icon": "👥",

                        "enabled": True,

                        "description": "Category navigation shortcut pill in the Publications page header"

                    }

                ]

            return data

    except Exception:

        pass

    return {

        "main_menu": [

            {"id": "home", "label": "Home", "short_label": "Home", "url": "index.html", "target": "_self", "icon": "home", "enabled": True, "active_pages": ["home"], "has_dropdown": False, "dropdown_items": []},

            {"id": "publications", "label": "Research & Publications", "short_label": "Research", "url": "publications.html", "target": "_self", "icon": "none", "enabled": True, "active_pages": ["publications", "team"], "has_dropdown": True, "dropdown_items": [

                {"id": "team", "label": "Research Team", "url": "research-team.html", "target": "_self", "icon": "none", "enabled": True, "active_pages": ["team"]}

            ]},

            {"id": "research", "label": "Activity & Project", "short_label": "Activity", "url": "research.html", "target": "_self", "icon": "none", "enabled": True, "active_pages": ["research", "articles"], "has_dropdown": False, "dropdown_items": []},

            {"id": "talks", "label": "Media & Talks", "short_label": "Media", "url": "talks.html", "target": "_self", "icon": "none", "enabled": True, "active_pages": ["talks"], "has_dropdown": False, "dropdown_items": []},

            {"id": "cv", "label": "Achievement & CV", "short_label": "CV", "url": "cv.html", "target": "_self", "icon": "none", "enabled": True, "active_pages": ["cv", "achievements"], "has_dropdown": False, "dropdown_items": []}

        ]

    }



def render_subpage_nav(active_page="home"):

    nav_data = get_navigation_data()

    items = nav_data.get("main_menu", [])

    html_items = []

    for item in items:

        if not item.get("enabled", True):

            continue

        item_id = item.get("id", "")

        url = item.get("url", "#")

        label = item.get("label", "")

        target = item.get("target", "_self")

        target_attr = f' target="{target}"' if target and target != "_self" else ""

        icon = item.get("icon", "none")

        active_pages = item.get("active_pages", [item_id])

        

        is_active = (active_page in active_pages) or (active_page == item_id)

        

        short_label = item.get("short_label") or label

        if icon == "home" or item_id == "home":

            active_class = "active" if is_active else ""

            html_items.append(f'''<a href="{url}" class="main-menu-link tab-link-home {active_class}" title="{label}" aria-label="{label}"{target_attr}>

              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" style="vertical-align: -2px;" aria-hidden="true">

                <path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>

                <polyline points="9 22 9 12 15 12 15 22"/>

              </svg>

            </a>''')

            continue

            

        dropdown_items = [d for d in item.get("dropdown_items", []) if d.get("enabled", True)]

        if item.get("has_dropdown", False) and dropdown_items:

            for d in dropdown_items:

                if active_page in d.get("active_pages", [d.get("id")]):

                    is_active = True

                    break

            active_class = "active" if is_active else ""

            sub_links = []

            for d in dropdown_items:

                d_url = d.get("url", "#")

                d_label = d.get("label", "")

                d_target = d.get("target", "_self")

                d_target_attr = f' target="{d_target}"' if d_target and d_target != "_self" else ""

                d_active = "active" if active_page in d.get("active_pages", [d.get("id")]) else ""

                sub_icon = str(d.get("icon") or "").strip()
                sparkle = f'<span class="nav-team-sparkle">{sub_icon}</span>' if sub_icon and sub_icon.lower() not in ["none", "null", "false", "off"] else ''

                sub_links.append(f'''<a href="{d_url}" class="nav-dropdown-team-link {d_active}" role="menuitem"{d_target_attr}>

                  <div class="nav-team-label-wrap">

                    {sparkle}

                    <span class="nav-team-label">{d_label}</span>

                  </div>

                  <span class="nav-team-arrow"><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="7" y1="17" x2="17" y2="7"></line><polyline points="7 7 17 7 17 17"></polyline></svg></span>

                </a>''')

            rendered_sub = "\n                ".join(sub_links)

            html_items.append(f'''<div class="nav-dropdown-item">

              <a href="{url}" class="main-menu-link {active_class}" aria-haspopup="true" aria-expanded="false"{target_attr}>

                <span class="tab-txt-full">{label} <span class="nav-chevron">▾</span></span>

                <span class="tab-txt-compact">{short_label} <span class="nav-chevron">▾</span></span>

              </a>

              <div class="nav-dropdown-menu" role="menu">

                {rendered_sub}

              </div>

            </div>''')

        else:

            active_class = "active" if is_active else ""

            html_items.append(f'''<a href="{url}" class="main-menu-link {active_class}"{target_attr}>

              <span class="tab-txt-full">{label}</span>

              <span class="tab-txt-compact">{short_label}</span>

            </a>''')

            

    rendered_menu = "\n            ".join(html_items)

    return f'''<nav class="top-epigraph-menu" id="top-main-nav" aria-label="Main Navigation">

            {rendered_menu}

          </nav>'''



def render_homepage_nav():

    nav_data = get_navigation_data()

    items = nav_data.get("main_menu", [])

    html_items = []

    for item in items:

        if not item.get("enabled", True):

            continue

        item_id = item.get("id", "")

        url = item.get("url", "#")

        label = item.get("label", "")

        short_label = item.get("short_label") or label

        target = item.get("target", "_self")

        target_attr = f' target="{target}"' if target and target != "_self" else ""

        icon = item.get("icon", "none")

        

        if icon == "home" or item_id == "home":

            html_items.append(f'''<a href="{url}" class="ref-menu-tab tab-home active" title="{label}" aria-label="{label}"{target_attr}>

            <svg class="tab-icon-home" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">

              <path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>

              <polyline points="9 22 9 12 15 12 15 22"/>

            </svg>

          </a>''')

            continue

            

        dropdown_items = [d for d in item.get("dropdown_items", []) if d.get("enabled", True)]

        if item.get("has_dropdown", False) and dropdown_items:

            sub_links = []

            for d in dropdown_items:

                d_url = d.get("url", "#")

                d_label = d.get("label", "")

                d_target = d.get("target", "_self")

                d_target_attr = f' target="{d_target}"' if d_target and d_target != "_self" else ""

                sub_icon = str(d.get("icon") or "").strip()
                sparkle = f'<span class="ref-team-sparkle">{sub_icon}</span>' if sub_icon and sub_icon.lower() not in ["none", "null", "false", "off"] else ''

                sub_links.append(f'''<a href="{d_url}" class="ref-dropdown-team-link" role="menuitem"{d_target_attr}>

                <div class="ref-team-label-wrap">

                  {sparkle}

                  <span class="ref-team-label">{d_label}</span>

                </div>

                <span class="ref-team-arrow"><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="7" y1="17" x2="17" y2="7"></line><polyline points="7 7 17 7 17 17"></polyline></svg></span>

              </a>''')

            rendered_sub = "\n              ".join(sub_links)

            html_items.append(f'''<div class="ref-menu-dropdown-wrapper">

            <a href="{url}" class="ref-menu-tab" aria-haspopup="true" aria-expanded="false"{target_attr}>

              <span class="tab-txt-full">{label} <span class="ref-chevron">▾</span></span>

              <span class="tab-txt-compact">{short_label} <span class="ref-chevron">▾</span></span>

            </a>

            <div class="ref-menu-dropdown-menu" role="menu">

              {rendered_sub}

            </div>

          </div>''')

        else:

            html_items.append(f'''<a href="{url}" class="ref-menu-tab"{target_attr}>

            <span class="tab-txt-full">{label}</span>

            <span class="tab-txt-compact">{short_label}</span>

          </a>''')

            

    rendered_menu = "\n          ".join(html_items)

    return f'''<nav class="ref-top-menu-bar" aria-label="Main Navigation">

          {rendered_menu}

        </nav>'''



def get_page_header(active_page="home"):

    profile = load_json("profile.json")

    social = profile.get("social_links", {})

    cluster_cfg = profile.get("top_cluster", {})



    items_def = [

        ("scholar", "Google Scholar", social.get("scholar", ""), "scholar"),

        ("orcid", "ORCID", social.get("orcid", ""), "orcid"),

        ("github", "GitHub", social.get("github", ""), "github"),

        ("linkedin", "LinkedIn", social.get("linkedin", ""), "linkedin"),

        ("email", "Institutional Email", social.get("email", ""), "email"),

        ("sciprofiles", "SciProfiles", social.get("sciprofiles", ""), "sciprofiles"),

        ("researchgate", "ResearchGate", social.get("researchgate", ""), "researchgate"),

    ]



    pills_html = []

    for key, def_label, val, icon in items_def:

        cfg = cluster_cfg.get(key, {})

        is_enabled = cfg.get("enabled", True if key in ["scholar", "orcid", "github", "linkedin", "email"] else False)

        if not is_enabled or not val:

            continue

        label = cfg.get("label", def_label)

        if key in ["email", "personal_email"]:

            href = val if val.startswith("mailto:") else f"mailto:{val}"

            target_str = ""

        else:

            href = val

            if not href.startswith("http://") and not href.startswith("https://") and not href.startswith("//"):

                href = f"https://{href}"

            target_str = ' target="_blank" rel="noopener"'

        pills_html.append(f'<a href="{href}"{target_str} class="top-link-pill" title="{label}">{render_svg_icon(icon)} <span>{label}</span></a>')



    scholarly_links_rendered = "\n              ".join(pills_html)

    epigraph_title = profile.get("epigraph", "Das Sein, Das Sollen").rstrip(".")

    star_svg = '''<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" class="david-star-svg">

      <polygon points="12,2 20.66,17 3.34,17" />

      <polygon points="12,22 3.34,7 20.66,7" />

    </svg>'''



    # Option 1 Hero Banners Configuration (CMS Managed & Device Responsive)

    storm_cfg = profile.get("storm_banner", {})

    storm_enabled = storm_cfg.get("enabled", True)

    slides_cfg = storm_cfg.get("banner_slides") if isinstance(storm_cfg.get("banner_slides"), dict) else {}

    show_conductor = slides_cfg.get("conductor", True)

    show_storm = slides_cfg.get("storm", True)

    show_putrajaya = slides_cfg.get("putrajaya", False)  # Disabled by default; toggle in CMS

    enabled_slides = []

    if show_conductor:

        enabled_slides.append(1)

    if show_storm:

        enabled_slides.append(0)

    if show_putrajaya:

        enabled_slides.append(2)

    initial_slide = enabled_slides[0] if enabled_slides else 1

    vis_mode = storm_cfg.get("visibility_mode", "desktop_only")

    hide_mobile = storm_cfg.get("hide_on_mobile", True)

    hide_tablet = storm_cfg.get("hide_on_tablet", True)

    hide_desktop = storm_cfg.get("hide_on_desktop", False)



    vis_classes = []

    if not storm_enabled or vis_mode == "hidden" or not enabled_slides:

        vis_classes.append("storm-banner-disabled")

    elif vis_mode == "desktop_only" or (hide_mobile and hide_tablet and not hide_desktop):

        vis_classes.append("storm-banner-hide-mobile-tablet")

    elif hide_mobile and not hide_tablet and not hide_desktop:

        vis_classes.append("storm-banner-hide-mobile")

    elif hide_desktop and not hide_mobile and not hide_tablet:

        vis_classes.append("storm-banner-hide-desktop")



    media_type = storm_cfg.get("media_type", "image")

    img_url = storm_cfg.get("image_url", "assets/images/lighthouse-banner.webp")

    img_fallback = storm_cfg.get("image_fallback", "assets/images/lighthouse-banner.jpg")

    img_alt = storm_cfg.get("image_alt", "Lighthouse Storm over Ocean")

    vid_url = storm_cfg.get("video_url", "")

    vid_poster = storm_cfg.get("video_fallback_poster") or img_url

    vid_auto = "autoplay" if storm_cfg.get("video_autoplay", True) else ""

    vid_loop = "loop" if storm_cfg.get("video_loop", True) else ""

    vid_muted = "muted" if storm_cfg.get("video_muted", True) else ""



    if media_type == "video" and vid_url:

        media_html = f'''<video class="lighthouse-bg-video" {vid_auto} {vid_loop} {vid_muted} playsinline poster="{vid_poster}">

        <source src="{vid_url}" type="video/mp4">

        <picture>

          <source srcset="{img_url}" type="image/webp">

          <img src="{img_fallback}" class="lighthouse-bg-img" alt="{img_alt}" width="2048" height="790" fetchpriority="high" decoding="async">

        </picture>

      </video>'''

    else:

        media_html = f'''<picture>

        <source srcset="{img_url}" type="image/webp">

        <img src="{img_fallback}" class="lighthouse-bg-img" alt="{img_alt}" width="2048" height="790" fetchpriority="high" decoding="async">

      </picture>'''



    rain_canvas_html = '<canvas id="rain-canvas"></canvas>' if storm_cfg.get("enable_rain_effect", True) else ''



    quote_html = ''

    if storm_cfg.get("show_quote", True):

        q_text = storm_cfg.get("quote_text", "If all the trees on earth were pens and the ocean were ink, refilled by seven other oceans, the Words of Allah would not be exhausted. Surely Allah is Almighty, All-Wise.")

        q_cite = storm_cfg.get("quote_cite", "Qur’an 31:27")

        quote_html = f'''<div class="storm-quote-overlay">

        <p class="storm-quote-text font-serif">

          &ldquo;{q_text}&rdquo;

        </p>

        <cite class="storm-quote-cite font-cinzel">

          <span class="storm-cite-line"></span>

          <span class="storm-cite-label">{q_cite}</span>

        </cite>

      </div>'''



    slide_storm_html = f'''      <!-- Slide 0: Lighthouse Storm & Qur'an 31:27 -->
      <div class="banner-slide banner-slide-storm{' is-active' if initial_slide == 0 else ''}" data-slide="0" aria-hidden="{'false' if initial_slide == 0 else 'true'}">
        {media_html}
        {rain_canvas_html}
        {quote_html}
      </div>''' if show_storm else ''

    slide_conductor_html = f'''      <!-- Slide 1: Conductor & AI Orchestration Neural Constellation -->
      <div class="banner-slide banner-slide-conductor{' is-active' if initial_slide == 1 else ''}" data-slide="1" aria-hidden="{'false' if initial_slide == 1 else 'true'}">
        <picture class="conductor-picture">
          <source srcset="/assets/images/banner-conductor.webp?v=6" type="image/webp">
          <img src="/assets/images/banner-conductor.jpg?v=6" class="conductor-bg-img" alt="AI Orchestration Conductor Guiding Scholarly Neural Network" width="2048" height="790" fetchpriority="high" decoding="async">
        </picture>
        <div class="conductor-ambient-veil" aria-hidden="true"></div>
        <canvas id="conductor-neural-canvas" aria-hidden="true"></canvas>
        <div class="conductor-signature-mark">
          <p class="conductor-quote-text">&ldquo;Humans remain the conductor guiding AI, not the other way around.&rdquo;</p>
          <div class="conductor-sig-cite">
            <span class="conductor-sig-line"></span>
            <span class="conductor-sig-text">AI ORCHESTRATION &bull; HUMAN AGENCY</span>
          </div>
        </div>
      </div>''' if show_conductor else ''

    slide_rogue_html = f'''      <!-- Slide 2: Putrajaya Chronicle (6mm Cine-Film • Fast Cut-to-Cut • Kinetic Masked Sweeps • Burning Fuse) -->
      <div class="banner-slide banner-slide-rogue{' is-active' if initial_slide == 2 else ''}" data-slide="2" aria-hidden="{'false' if initial_slide == 2 else 'true'}">
        <div class="rogue-montage-stage" id="rogue-montage-stage">
          <div class="rogue-camera-rig" id="rogue-camera-rig">
          <!-- Act 1: Departure (Golden Ratio 38.2% | 61.8% Split) -->
          <div class="rogue-act rogue-act-1" data-act="1">
            <div class="rogue-panel rogue-p-left">
              <img class="rogue-media rogue-img-a" data-src="/assets/images/uploads/putrajaya_masjid_besi_01.webp" alt="INTI International University Putra Nilai bus stop" decoding="async">
            </div>
            <div class="rogue-panel rogue-p-right">
              <img class="rogue-media rogue-img-a" data-src="/assets/images/uploads/putrajaya_masjid_besi_03.webp" alt="KLIA Terminal 1 transit concourse" decoding="async">
              <img class="rogue-media rogue-img-b" data-src="/assets/images/uploads/putrajaya_masjid_besi_08.webp" alt="KLIA Transit QR ticket to Putrajaya" decoding="async">
            </div>
          </div>

          <!-- Act 2: In Transit (Rogue Nation 3-Slice Vertical Triptych + Live Train Video) -->
          <div class="rogue-act rogue-act-2" data-act="2">
            <div class="rogue-panel rogue-p-t1">
              <img class="rogue-media rogue-img-a" data-src="/assets/images/uploads/putrajaya_masjid_besi_09.webp" alt="KLIA Transit Platform B" decoding="async">
            </div>
            <div class="rogue-panel rogue-p-t2">
              <img class="rogue-media rogue-img-a rogue-is-motion" data-src="/assets/images/banner-rogue/clip_transit.webp" alt="Live view gliding past Malaysian greenery on KLIA Transit" decoding="async">
            </div>
            <div class="rogue-panel rogue-p-t3">
              <img class="rogue-media rogue-img-a" data-src="/assets/images/uploads/putrajaya_masjid_besi_12.webp" alt="Passing Salak Tinggi station" decoding="async">
              <img class="rogue-media rogue-img-b" data-src="/assets/images/uploads/putrajaya_masjid_besi_15.webp" alt="Arriving at Putrajaya Sentral" decoding="async">
            </div>
          </div>

          <!-- Act 3: Crossing & Arrival (Asymmetric 3-Box Espionage Grid + Live Sanctuary Video) -->
          <div class="rogue-act rogue-act-3" data-act="3">
            <div class="rogue-stack-left">
              <div class="rogue-panel rogue-p-top">
                <img class="rogue-media rogue-img-a" data-src="/assets/images/uploads/putrajaya_masjid_besi_16.webp" alt="Bus T509 crossing Seri Wawasan Bridge" decoding="async">
              </div>
              <div class="rogue-panel rogue-p-bot">
                <img class="rogue-media rogue-img-a" data-src="/assets/images/uploads/putrajaya_masjid_besi_19.webp" alt="Presint 2 boulevard approach to Masjid Besi" decoding="async">
                <img class="rogue-media rogue-img-b" data-src="/assets/images/uploads/putrajaya_masjid_besi_25.webp" alt="Friday prayer inside Masjid Besi" decoding="async">
              </div>
            </div>
            <div class="rogue-panel rogue-p-tall">
              <img class="rogue-media rogue-img-a rogue-is-motion" data-src="/assets/images/banner-rogue/clip_sanctuary.webp" alt="Walking across marble halls inside Masjid Besi" decoding="async">
            </div>
          </div>

          <!-- Act 4: Sanctuary & Horizon (Golden Ratio 61.8% Live Video Hero | 38.2% Dual Stack) -->
          <div class="rogue-act rogue-act-4" data-act="4">
            <div class="rogue-panel rogue-p-hero">
              <img class="rogue-media rogue-img-a rogue-is-motion" data-src="/assets/images/banner-rogue/clip_arches.webp" alt="Sweeping pan across Masjid Besi stainless steel arches" decoding="async">
              <img class="rogue-media rogue-img-b rogue-is-motion" data-src="/assets/images/banner-rogue/clip_boat.webp" alt="Traditional wooden cruise boat gliding across Putrajaya Lake" decoding="async">
            </div>
            <div class="rogue-stack-right">
              <div class="rogue-panel rogue-p-rtop">
                <img class="rogue-media rogue-img-a" data-src="/assets/images/uploads/putrajaya_masjid_besi_32.webp" alt="Panoramic view of Putrajaya Lake and Millennium Monument" decoding="async">
              </div>
              <div class="rogue-panel rogue-p-rbot">
                <img class="rogue-media rogue-img-a" data-src="/assets/images/uploads/putrajaya_masjid_besi_29.webp" alt="Symmetrical stone portal of Masjid Besi" decoding="async">
                <img class="rogue-media rogue-img-b" data-src="/assets/images/uploads/putrajaya_masjid_besi_38.webp" alt="Waterside view of Masjid Besi along Putrajaya Lake" decoding="async">
              </div>
            </div>
          </div>

          <!-- Act 5: Anamorphic Dusk Finale -->
          <div class="rogue-act rogue-act-5" data-act="5">
            <div class="rogue-panel rogue-p-cinema">
              <img class="rogue-media rogue-img-a" data-src="/assets/images/uploads/putrajaya_masjid_besi_40.webp" alt="Fairy-lit evening food trucks by Masjid Besi" decoding="async">
              <img class="rogue-media rogue-img-b" data-src="/assets/images/uploads/putrajaya_masjid_besi_32.webp" alt="Putrajaya Lake horizon at dusk" decoding="async">
            </div>
          </div>
          </div>
        </div>

        <div class="rogue-cinema-grade" aria-hidden="true"></div>
        <div class="rogue-film-grain" aria-hidden="true"></div>

        <!-- Monumental Left-to-Right Blended & Full-Banner Masked Kinetic Display Sweeps -->
        <div class="rogue-kinetic-layer rogue-kinetic-layer-blend" aria-hidden="true">
          <div class="rogue-kinetic-sweep rogue-sweep-1" data-kinetic-sweep="0">PUTRAJAYA</div>
          <div class="rogue-kinetic-sweep rogue-sweep-2" data-kinetic-sweep="1">MASJID BESI</div>
        </div>
        <div class="rogue-kinetic-layer rogue-kinetic-layer-edge" aria-hidden="true">
          <div class="rogue-kinetic-sweep rogue-sweep-1" data-kinetic-sweep="0">PUTRAJAYA</div>
          <div class="rogue-kinetic-sweep rogue-sweep-2" data-kinetic-sweep="1">MASJID BESI</div>
        </div>

        <div class="rogue-cut-flash" id="rogue-cut-flash" aria-hidden="true"></div>
        <canvas id="rogue-fuse-canvas" aria-hidden="true"></canvas>

        <div class="rogue-title-lockup">
          <div class="rogue-title-main">PUTRAJAYA CHRONICLE</div>
          <p class="rogue-title-sub">From INTI Hostel to Masjid Besi, a public-transit holiday odyssey.</p>
          <div class="rogue-title-meta">
            <span class="rogue-meta-line"></span>
            <a href="/article/holiday-journey-inti-hostel-to-masjid-besi-putrajaya-december-2026/" class="rogue-story-link">Read Photo Essay &nearr;</a>
          </div>
        </div>
      </div>''' if show_putrajaya else ''

    dot_meta = {
        1: ("AI Orchestration Conductor Banner", "AI Orchestration"),
        0: ("Lighthouse Storm Banner", "Lighthouse Storm"),
        2: ("Putrajaya Chronicle Burning-Fuse Banner", "Putrajaya Chronicle"),
    }
    stage_dots_html = ''
    if len(enabled_slides) > 1:
        dot_buttons = []
        for s_idx in enabled_slides:
            d_label, d_title = dot_meta[s_idx]
            is_init = (s_idx == initial_slide)
            dot_buttons.append(
                f'        <button type="button" class="banner-stage-dot{" is-active" if is_init else ""}" '
                f'data-target-slide="{s_idx}" role="tab" aria-selected="{"true" if is_init else "false"}" '
                f'aria-label="{d_label}" title="{d_title}"></button>'
            )
        stage_dots_html = (
            '      <!-- Minimal Hairline Scene Switcher (CMS Controlled) -->\n'
            '      <div class="banner-stage-dots" role="tablist" aria-label="Banner scenes">\n'
            + '\n'.join(dot_buttons)
            + '\n      </div>'
        )

    storm_banner_rendered = f'''<!-- 2. Multi-Stage Hero Banner (CMS Managed Slide Visibility) -->

    <section class="lighthouse-banner-frame banner-dual-stage {' '.join(vis_classes)}" id="hero-banner-stage" data-visibility="{vis_mode}" data-active-slide="{initial_slide}">

{slide_storm_html}

{slide_conductor_html}

{slide_rogue_html}

      <!-- Velvet Dip-to-Black Transition Curtain -->
      <div class="banner-blackout-curtain" id="banner-blackout-curtain" aria-hidden="true"></div>

{stage_dots_html}

    </section>'''



    # Featured Content Player Audio (Atmospheric Soundtrack - CMS Managed Responsive)

    audio_cfg = profile.get("audio_player", {})

    audio_enabled = audio_cfg.get("enabled", True)

    audio_vis_mode = audio_cfg.get("visibility_mode", "desktop_only")

    audio_hide_mobile = audio_cfg.get("hide_on_mobile", True)

    audio_hide_tablet = audio_cfg.get("hide_on_tablet", True)

    audio_hide_desktop = audio_cfg.get("hide_on_desktop", False)



    track_title = _html_mod.escape(audio_cfg.get("track_title", "Test Driving Toothless"))

    track_artist = _html_mod.escape(audio_cfg.get("track_artist", "John Powell"))

    audio_url = audio_cfg.get("audio_url", "https://zaeedh.github.io/blog-zaidamin/Test%20Driving%20Toothless%20(from%20How%20to%20Train%20Your%20Dragon).mp3")

    preload_mode = audio_cfg.get("preload", "none")



    audio_vis_classes = []

    if not audio_enabled or audio_vis_mode == "hidden":

        audio_vis_classes.append("royal-audio-disabled")

    elif audio_vis_mode == "desktop_only" or (audio_hide_mobile and audio_hide_tablet and not audio_hide_desktop):

        audio_vis_classes.append("royal-audio-hide-mobile-tablet")

    elif audio_hide_mobile and not audio_hide_tablet and not audio_hide_desktop:

        audio_vis_classes.append("royal-audio-hide-mobile")

    elif audio_hide_desktop and not audio_hide_mobile and not audio_hide_tablet:

        audio_vis_classes.append("royal-audio-hide-desktop")



    audio_player_rendered = f'''<!-- Featured Content Player Audio (Atmospheric Soundtrack - CMS Managed Responsive) -->

    <div class="royal-vanish-container {' '.join(audio_vis_classes)}" id="royal-audio-container" data-visibility="{audio_vis_mode}">

      <div class="royal-aura-popup">

        <div class="royal-title">{track_title}</div>

        <div class="royal-subtitle">{track_artist}</div>

        <div class="royal-crown-tip"></div>

      </div>



      <div class="royal-custom-player">

        <button class="royal-play-btn" id="royal-play-btn" aria-label="Play/Pause soundtrack" type="button">

          <svg class="play-icon" width="13" height="13" viewBox="0 0 24 24" fill="currentColor"><polygon points="5 3 19 12 5 21 5 3"></polygon></svg>

          <svg class="pause-icon" width="13" height="13" viewBox="0 0 24 24" fill="currentColor" style="display:none;"><rect x="6" y="4" width="4" height="16"></rect><rect x="14" y="4" width="4" height="16"></rect></svg>

        </button>



        <span class="royal-time-display" id="royal-time-display">0:00 / 3:03</span>



        <div class="royal-progress-wrap" id="royal-progress-wrap" role="slider" aria-label="Seek time" tabindex="0">

          <div class="royal-progress-bar" id="royal-progress-bar">

            <div class="royal-progress-fill" id="royal-progress-fill"></div>

            <div class="royal-progress-thumb" id="royal-progress-thumb"></div>

          </div>

        </div>



        <button class="royal-mute-btn" id="royal-mute-btn" aria-label="Mute/Unmute" type="button">

          <svg class="volume-high" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"></polygon><path d="M19.07 4.93a10 10 0 0 1 0 14.14M15.54 8.46a5 5 0 0 1 0 7.07"></path></svg>

          <svg class="volume-muted" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="display:none;"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"></polygon><line x1="23" y1="9" x2="17" y2="15"></line><line x1="17" y1="9" x2="23" y2="15"></line></svg>

        </button>

      </div>



      <audio id="soundtrack-audio" preload="{preload_mode}">

        <source src="{audio_url}" type="audio/mpeg"/>

        Your browser does not support the audio element.

      </audio>

    </div>'''



    return f"""

  <div class="site-wrapper">

    

    <!-- 1. Top Epigraph: Das Sein, Das Sollen & Top-Right Star of David with Side Links -->

    <header class="epigraph-header">

      <div class="epigraph-top-flex">

        <div class="epigraph-title-group">

          <h1 class="epigraph-title">
            <a href="/" class="epigraph-scramble-link" id="epigraph-scramble-text" aria-label="Das Sein, Das Sollen, Path of Nobility" data-phrase-primary="{epigraph_title}" data-phrase-secondary="Path of Nobility">
              <span class="epigraph-scramble-inner">{epigraph_title}</span>
            </a>
          </h1>

          <div class="epigraph-golden-line" aria-hidden="true"></div>

        </div>

        

        <div class="epigraph-right-cluster">

          {render_subpage_nav(active_page) if active_page != 'home' else ''}



          <!-- Top-Right Sacred Blooming Lotus Aerial Palace Button & Side-Expanding Scholarly Profiles -->

          <div class="top-scholarly-cluster" id="top-scholarly-cluster">

            <div class="top-scholarly-links" id="top-scholarly-links" aria-hidden="true">

              {scholarly_links_rendered}

            </div>



            <!-- Sacred Multi-Tiered Glowing Lotus Aerial Palace Button -->

            <button class="lotus-palace-btn david-star-pure-btn" id="lotus-toggle-btn" aria-label="Toggle Scholarly Profiles & Direct Identifiers" title="Scholarly Profiles & Direct Identifiers" aria-expanded="false">

              {render_lotus_symbol_svg()}

            </button>

          </div>

        </div>



      </div>

    </header>



    {storm_banner_rendered}



    {audio_player_rendered}



"""





# ==============================================================================

# VISITOR STATISTICS & GLOBAL READERSHIP TELEMETRY (GOLDEN RATIO)

# ==============================================================================

def get_flag_svg(country_code):

    if country_code == 'MY':

        return """<svg class="stats-flag-icon" width="18" height="12" viewBox="0 0 18 12" fill="none" xmlns="http://www.w3.org/2000/svg">

          <clipPath id="my-clip"><rect width="18" height="12" rx="2"/></clipPath>

          <g clip-path="url(#my-clip)">

            <rect width="18" height="12" fill="#CC0000"/>

            <rect y="1.71" width="18" height="0.86" fill="#FFFFFF"/>

            <rect y="3.43" width="18" height="0.86" fill="#FFFFFF"/>

            <rect y="5.14" width="18" height="0.86" fill="#FFFFFF"/>

            <rect y="6.86" width="18" height="0.86" fill="#FFFFFF"/>

            <rect y="8.57" width="18" height="0.86" fill="#FFFFFF"/>

            <rect y="10.29" width="18" height="0.86" fill="#FFFFFF"/>

            <rect width="9" height="6.86" fill="#000066"/>

            <circle cx="4.2" cy="3.43" r="2.2" fill="#FFCC00"/>

            <circle cx="4.8" cy="3.43" r="1.8" fill="#000066"/>

            <polygon points="6.2,3.43 5.5,3.8 5.8,3.1 5.2,3.0 5.7,2.6 5.3,2.0 5.9,2.3 6.1,1.6 6.4,2.3 7.0,2.0 6.6,2.6 7.1,3.0 6.5,3.1 6.8,3.8" fill="#FFCC00"/>

          </g>

        </svg>"""

    elif country_code == 'US':

        return """<svg class="stats-flag-icon" width="18" height="12" viewBox="0 0 18 12" fill="none" xmlns="http://www.w3.org/2000/svg">

          <clipPath id="us-clip"><rect width="18" height="12" rx="2"/></clipPath>

          <g clip-path="url(#us-clip)">

            <rect width="18" height="12" fill="#B22234"/>

            <rect y="1.85" width="18" height="0.92" fill="#FFFFFF"/>

            <rect y="3.69" width="18" height="0.92" fill="#FFFFFF"/>

            <rect y="5.54" width="18" height="0.92" fill="#FFFFFF"/>

            <rect y="7.38" width="18" height="0.92" fill="#FFFFFF"/>

            <rect y="9.23" width="18" height="0.92" fill="#FFFFFF"/>

            <rect y="11.08" width="18" height="0.92" fill="#FFFFFF"/>

            <rect width="7.5" height="6.46" fill="#3C3B6E"/>

            <circle cx="2" cy="1.6" r="0.5" fill="#FFFFFF"/>

            <circle cx="3.8" cy="1.6" r="0.5" fill="#FFFFFF"/>

            <circle cx="5.6" cy="1.6" r="0.5" fill="#FFFFFF"/>

            <circle cx="2.9" cy="3.2" r="0.5" fill="#FFFFFF"/>

            <circle cx="4.7" cy="3.2" r="0.5" fill="#FFFFFF"/>

            <circle cx="2" cy="4.8" r="0.5" fill="#FFFFFF"/>

            <circle cx="3.8" cy="4.8" r="0.5" fill="#FFFFFF"/>

            <circle cx="5.6" cy="4.8" r="0.5" fill="#FFFFFF"/>

          </g>

        </svg>"""

    elif country_code == 'GB':

        return """<svg class="stats-flag-icon" width="18" height="12" viewBox="0 0 18 12" fill="none" xmlns="http://www.w3.org/2000/svg">

          <clipPath id="gb-clip"><rect width="18" height="12" rx="2"/></clipPath>

          <g clip-path="url(#gb-clip)">

            <rect width="18" height="12" fill="#012169"/>

            <path d="M0,0 L18,12 M18,0 L0,12" stroke="#FFFFFF" stroke-width="2.4"/>

            <path d="M0,0 L18,12 M18,0 L0,12" stroke="#C8102E" stroke-width="1.2"/>

            <path d="M9,0 V12 M0,6 H18" stroke="#FFFFFF" stroke-width="3.6"/>

            <path d="M9,0 V12 M0,6 H18" stroke="#C8102E" stroke-width="2"/>

          </g>

        </svg>"""

    elif country_code == 'SG':

        return """<svg class="stats-flag-icon" width="18" height="12" viewBox="0 0 18 12" fill="none" xmlns="http://www.w3.org/2000/svg">

          <clipPath id="sg-clip"><rect width="18" height="12" rx="2"/></clipPath>

          <g clip-path="url(#sg-clip)">

            <rect width="18" height="6" fill="#ED2939"/>

            <rect y="6" width="18" height="6" fill="#FFFFFF"/>

            <circle cx="3.8" cy="3" r="1.8" fill="#FFFFFF"/>

            <circle cx="4.4" cy="3" r="1.5" fill="#ED2939"/>

            <circle cx="5.8" cy="2.2" r="0.3" fill="#FFFFFF"/>

            <circle cx="6.4" cy="2.7" r="0.3" fill="#FFFFFF"/>

            <circle cx="6.4" cy="3.5" r="0.3" fill="#FFFFFF"/>

            <circle cx="5.8" cy="4" r="0.3" fill="#FFFFFF"/>

            <circle cx="5.3" cy="3.1" r="0.3" fill="#FFFFFF"/>

          </g>

        </svg>"""

    elif country_code == 'AU':

        return """<svg class="stats-flag-icon" width="18" height="12" viewBox="0 0 18 12" fill="none" xmlns="http://www.w3.org/2000/svg">

          <clipPath id="au-clip"><rect width="18" height="12" rx="2"/></clipPath>

          <g clip-path="url(#au-clip)">

            <rect width="18" height="12" fill="#00008B"/>

            <rect width="9" height="6" fill="#012169"/>

            <path d="M0,0 L9,6 M9,0 L0,6" stroke="#FFFFFF" stroke-width="1.2"/>

            <path d="M4.5,0 V6 M0,3 H9" stroke="#FFFFFF" stroke-width="1.8"/>

            <path d="M4.5,0 V6 M0,3 H9" stroke="#C8102E" stroke-width="1.0"/>

            <circle cx="4.5" cy="9" r="1.1" fill="#FFFFFF"/>

            <circle cx="13.5" cy="2.5" r="0.6" fill="#FFFFFF"/>

            <circle cx="15.2" cy="4.5" r="0.6" fill="#FFFFFF"/>

            <circle cx="13.5" cy="8.5" r="0.6" fill="#FFFFFF"/>

            <circle cx="11.8" cy="5.5" r="0.6" fill="#FFFFFF"/>

          </g>

        </svg>"""

    elif country_code == 'DE':

        return """<svg class="stats-flag-icon" width="18" height="12" viewBox="0 0 18 12" fill="none" xmlns="http://www.w3.org/2000/svg">

          <clipPath id="de-clip"><rect width="18" height="12" rx="2"/></clipPath>

          <g clip-path="url(#de-clip)">

            <rect width="18" height="4" fill="#000000"/>

            <rect y="4" width="18" height="4" fill="#DD0000"/>

            <rect y="8" width="18" height="4" fill="#FFCC00"/>

          </g>

        </svg>"""

    else:

        return """<svg class="stats-flag-icon" width="18" height="12" viewBox="0 0 18 12" fill="none" xmlns="http://www.w3.org/2000/svg">

          <clipPath id="globe-clip"><rect width="18" height="12" rx="2"/></clipPath>

          <g clip-path="url(#globe-clip)">

            <rect width="18" height="12" fill="#0f2744"/>

            <circle cx="9" cy="6" r="4.5" stroke="#38bdf8" stroke-width="0.8" fill="none"/>

            <ellipse cx="9" cy="6" rx="2.2" ry="4.5" stroke="#38bdf8" stroke-width="0.7" fill="none"/>

            <line x1="4.5" y1="6" x2="13.5" y2="6" stroke="#38bdf8" stroke-width="0.7"/>

          </g>

        </svg>"""



def get_visitor_stats_html():

    analytics_cfg = {}

    analytics_file = DATA_DIR / "analytics.json"

    if analytics_file.exists():

        try:

            analytics_cfg = load_json("analytics.json")

        except Exception:

            analytics_cfg = {}



    base_counts = analytics_cfg.get("base_counts", {

        "MY": 16824,

        "US": 10340,

        "GB": 6112,

        "SG": 4628,

        "AU": 3514,

        "DE": 2496,

        "OTHER": 4560

    })

    ga_id = analytics_cfg.get("ga_measurement_id", "G-ZAIDAMIN01")



    total_visits = sum(base_counts.values())

    total_str = f"{(total_visits / 1000):.1f}K"



    countries = [

        {"code": "MY", "name": "Malaysia", "count": base_counts.get("MY", 16824), "color": "#38bdf8"},

        {"code": "US", "name": "United States", "count": base_counts.get("US", 10340), "color": "#fbbf24"},

        {"code": "GB", "name": "United Kingdom", "count": base_counts.get("GB", 6112), "color": "#818cf8"},

        {"code": "SG", "name": "Singapore", "count": base_counts.get("SG", 4628), "color": "#34d399"},

        {"code": "AU", "name": "Australia", "count": base_counts.get("AU", 3514), "color": "#f472b6"},

        {"code": "DE", "name": "Germany", "count": base_counts.get("DE", 2496), "color": "#a78bfa"},

        {"code": "OTHER", "name": "78+ Nations", "full_name": "78+ Other Nations", "count": base_counts.get("OTHER", 4560), "color": "#94a3b8"}

    ]



    country_capsules_html = ""

    for c in countries:

        pct = round((c["count"] / total_visits) * 100, 1)

        count_k = f"{(c['count'] / 1000):.1f}K"

        flag = get_flag_svg(c["code"])

        display_name = c["name"]

        full_name = c.get("full_name", display_name)

        country_capsules_html += f'''

          <div class="stats-country-item" data-country-code="{c['code']}" title="{full_name}: {pct}% of total academic traffic ({count_k} visits)">

            <span class="stats-origin-badge font-cinzel" data-live-badge="{c['code']}" style="display: none;">YOU</span>

            <div class="stats-country-top">

              <span class="stats-dot" style="background: {c['color']}; box-shadow: 0 0 6px {c['color']}88;"></span>

              {flag}

              <span class="stats-country-name">{display_name}</span>

            </div>

            <div class="stats-country-bottom">

              <span class="stats-country-pct font-mono" data-stat-pct="{c['code']}">{pct}%</span>

              <span class="stats-country-count font-mono" data-stat-count="{c['code']}" data-raw-count="{c['count']}">{count_k}</span>

            </div>

          </div>'''



    return f'''

    <!-- Visitor Statistics & Global Academic Readership (Option 1 & 2 Golden Ratio Telemetry) -->

    <section class="golden-visitor-stats" aria-label="Global Visitor Statistics &amp; Academic Readership">

      <div class="stats-header-row">

        <div class="stats-live-badge" id="stats-live-badge-telemetry">

          <span class="stats-pulse-ring"></span>

          <span class="stats-pulse-dot"></span>

          <span class="stats-live-label">Live Readership Telemetry &bull; <strong id="telemetry-live-readout" class="font-cinzel">{total_str} Visits</strong></span>

        </div>



        <div class="stats-meta-cluster font-cinzel">

          <span class="stats-pill"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg> 2008 &ndash; 2026 Archive</span>

        </div>

      </div>



      <!-- Horizontal Grid of Origin Countries -->

      <div class="stats-countries-horizontal-list">

        {country_capsules_html}

      </div>



    </section>

'''



def get_telemetry_audit_modal_html(ga_id="G-ZAIDAMIN01"):

    return f"""      <!-- Real-Time Telemetry & GA4 Audit Modal (Option 1 & Option 2 Inspection) -->

      <div class="telemetry-audit-modal" id="telemetry-audit-modal" style="display: none;" role="dialog" aria-modal="true" aria-labelledby="audit-modal-title">

        <div class="audit-modal-backdrop"></div>

        <div class="audit-modal-content">

          <div class="audit-modal-header">

            <div class="audit-modal-title-group">

              <span class="audit-gem font-cinzel">&#10022;</span>

              <h3 id="audit-modal-title" class="font-cinzel">Academic Readership Telemetry &amp; Analytics Audit</h3>

            </div>

            <button type="button" class="audit-modal-close" aria-label="Close Audit Modal">&times;</button>

          </div>



          <div class="audit-modal-body">

            <!-- Active Session Telemetry Card -->

            <div class="audit-section-box">

              <div class="audit-section-head font-cinzel">

                <span class="audit-pulse-dot"></span>

                <span>Real-Time Visitor Detection (Option 1)</span>

              </div>

              <div class="audit-grid-row">

                <div class="audit-data-cell">

                  <span class="audit-label">Detected Visitor Origin:</span>

                  <strong class="audit-val" id="audit-detected-country">Detecting via Cloudflare Edge CDN...</strong>

                </div>

                <div class="audit-data-cell">

                  <span class="audit-label">Detection Method:</span>

                  <span class="audit-val">Cloudflare CDN Edge Trace (<code class="audit-code">/cdn-cgi/trace</code>) + GeoIP</span>

                </div>

                <div class="audit-data-cell">

                  <span class="audit-label">Session State:</span>

                  <span class="audit-val" id="audit-session-status">Active Session Verified</span>

                </div>

                <div class="audit-data-cell">

                  <span class="audit-label">Local Hits Logged:</span>

                  <span class="audit-val" id="audit-local-hits">Syncing...</span>

                </div>

              </div>

            </div>



            <!-- Google Analytics 4 Card -->

            <div class="audit-section-box">

              <div class="audit-section-head font-cinzel">

                <span class="audit-google-icon">

                  <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 14H9v-2h2v2zm0-4H9V7h2v5zm4 4h-2v-2h2v2zm0-4h-2V7h2v5z"/></svg>

                </span>

                <span>Google Analytics 4 Status (Option 2)</span>

              </div>

              <div class="audit-grid-row">

                <div class="audit-data-cell">

                  <span class="audit-label">Measurement ID:</span>

                  <strong class="audit-val audit-gold font-cinzel">{ga_id}</strong>

                </div>

                <div class="audit-data-cell">

                  <span class="audit-label">Tracking Engine:</span>

                  <span class="audit-val">Official Google Tag Manager (<code class="audit-code">gtag.js</code>)</span>

                </div>

                <div class="audit-data-cell">

                  <span class="audit-label">Realtime Dispatch:</span>

                  <span class="audit-val audit-green">&#10003; Active &bull; IP Anonymized</span>

                </div>

                <div class="audit-data-cell">

                  <span class="audit-label">Audit &amp; Reporting:</span>

                  <span class="audit-val">Google Analytics Web &amp; Mobile Dashboard</span>

                </div>

              </div>

            </div>



            <!-- Readership Country Breakdown Table -->

            <div class="audit-table-wrap">

              <div class="audit-section-head font-cinzel">

                <span>Aggregated Academic Readership Baseline (2008 &ndash; 2026 Archive)</span>

              </div>

              <table class="audit-table font-cinzel">

                <thead>

                  <tr>

                    <th>Nation</th>

                    <th>Archive Base</th>

                    <th>Live Hit</th>

                    <th>Total</th>

                    <th>Share</th>

                  </tr>

                </thead>

                <tbody id="audit-table-body">

                  <!-- Dynamically populated by main.js -->

                </tbody>

              </table>

            </div>

          </div>



          <div class="audit-modal-footer">

            <span class="audit-footer-note">All telemetry is privacy-preserving with zero cross-site trackers or cookies.</span>

            <button type="button" class="spotlight-btn btn-gold font-cinzel audit-modal-close">Close Audit Panel</button>

          </div>

        </div>

      </div>

"""







def render_cookie_consent_banner():
    try:
        cfg = load_json("cookie_settings.json")
    except Exception:
        cfg = None
    if not cfg:
        cfg = {
            "enabled": True,
            "banner_style": "ice_card",
            "message": "This site uses cookies to deliver optimal performance and analyze academic research traffic.",
            "learn_more_text": "Learn More",
            "learn_more_url": "/research#privacy",
            "accept_text": "Ok, Got It",
            "reject_text": "Reject Non-Essential",
            "show_reject_button": True
        }

    if not cfg.get("enabled", True):
        return ""

    msg = cfg.get("message", "This site uses cookies to deliver optimal performance and analyze academic research traffic.")
    learn_text = cfg.get("learn_more_text", "Learn More")
    learn_url = cfg.get("learn_more_url", "/research#privacy")
    accept_text = cfg.get("accept_text", "Ok, Got It")
    reject_text = cfg.get("reject_text", "Reject Non-Essential")
    show_reject = cfg.get("show_reject_button", True)

    reject_btn_html = f'<button id="cookie-reject-btn" class="cookie-btn cookie-btn-secondary" type="button">{reject_text}</button>' if show_reject else ''

    return f'''
    <!-- Academic Cookie & Privacy Consent - Center Frosted Ice Card (Managed via CMS Studio) -->
    <div id="cookie-consent-backdrop" class="cookie-ice-backdrop" aria-hidden="true"></div>
    <div id="cookie-consent-banner" class="cookie-consent-bar cookie-ice-card cookie-ice-centered" role="dialog" aria-modal="true" aria-label="Privacy & Cookie Preferences">
      <!-- Top-Right Ambient Close Button -->
      <button id="cookie-close-btn" class="cookie-ice-close-btn" type="button" aria-label="Close Notice">&times;</button>

      <div class="cookie-ice-content">
        <!-- 12-Lobed Scalloped Verified Rosette Badge -->
        <div class="cookie-ice-badge-wrap" aria-hidden="true">
          <svg class="cookie-ice-badge-svg" width="60" height="60" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <defs>
              <linearGradient id="iceBadgeGrad" x1="2" y1="2" x2="22" y2="22" gradientUnits="userSpaceOnUse">
                <stop offset="0%" stop-color="#38bdf8"/>
                <stop offset="100%" stop-color="#2563eb"/>
              </linearGradient>
            </defs>
            <path fill-rule="evenodd" clip-rule="evenodd" d="M22.25 12c0-1.43-.88-2.67-2.19-3.34.46-1.39.2-2.9-.81-3.91s-2.52-1.27-3.91-.81c-.67-1.31-1.91-2.19-3.34-2.19s-2.67.88-3.33 2.19c-1.4-.46-2.91-.2-3.92.81s-1.26 2.52-.8 3.91c-1.31.67-2.2 1.91-2.2 3.34s.89 2.67 2.2 3.34c-.46 1.39-.21 2.9.8 3.91s2.52 1.26 3.91.81c.67 1.31 1.91 2.19 3.34 2.19s2.67-.88 3.34-2.19c1.39.45 2.9.2 3.91-.81s1.27-2.52.81-3.91c1.31-.67 2.19-1.91 2.19-3.34z" fill="url(#iceBadgeGrad)"/>
            <path d="M10.2 15.6L6.8 12.2l1.4-1.4 2 2 5.6-5.6 1.4 1.4-7 7z" fill="#ffffff"/>
          </svg>
        </div>

        <h3 class="cookie-ice-title">Privacy &amp; Cookie Preferences</h3>

        <p class="cookie-ice-desc">
          {msg}
          <a href="{learn_url}" class="cookie-policy-link">{learn_text} &rsaquo;</a>
        </p>

        <div class="cookie-consent-actions cookie-ice-actions">
          <button id="cookie-accept-btn" class="cookie-btn cookie-btn-primary cookie-ice-btn" type="button">
            <span>{accept_text}</span>
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="9 18 15 12 9 6"></polyline></svg>
          </button>
          {reject_btn_html}
        </div>
      </div>
    </div>
    '''


def _render_menu_icon_html(icon_val):
    if not icon_val or icon_val == "none":
        return ""
    if icon_val == "book":
        return '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="vertical-align: -1px;"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"></path><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"></path></svg>'
    if icon_val == "layers":
        return '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="vertical-align: -1px;"><polygon points="12 2 2 7 12 12 22 7 12 2"></polygon><polyline points="2 17 12 22 22 17"></polyline><polyline points="2 12 12 17 22 12"></polyline></svg>'
    return f'<span class="menu-item-icon-txt">{escape_html(icon_val)}</span> '


def render_page_dropdown_menu(item, upwards=False):
    sub_items = [d for d in (item.get("dropdown_items") or []) if d.get("enabled", True)]
    if not sub_items:
        return ""
    links_html = []
    for sub in sub_items:
        s_url = escape_html(sub.get("url") or "#")
        s_target = sub.get("target") or "_self"
        s_rel = ' rel="noopener noreferrer"' if s_target == "_blank" else ""
        s_icon = sub.get("icon") or ""
        s_icon_html = (
            f'<span class="site-pill-dropdown-icon">{escape_html(s_icon)}</span>'
            if s_icon and s_icon != "none"
            else '<span class="site-pill-dropdown-icon">&#8627;</span>'
        )
        s_label = escape_html(sub.get("label") or "Sub-Link")
        links_html.append(
            f'<a href="{s_url}" target="{escape_html(s_target)}"{s_rel} class="site-pill-dropdown-link" role="menuitem">{s_icon_html}<span>{s_label}</span></a>'
        )
    up_cls = " upwards" if upwards else ""
    return f'<div class="site-pill-dropdown-menu{up_cls}" role="menu">{"".join(links_html)}</div>'


def render_page_menu_bar(page_key, counts=None):
    nav_data = get_navigation_data()
    page_menus = nav_data.get("page_menus") or {}
    items = [it for it in (page_menus.get(page_key) or []) if it.get("enabled", True)]
    if page_key == "publications":
        sc_map = {sc.get("id"): sc for sc in (nav_data.get("page_shortcuts") or []) if sc.get("id")}
        items = [
            it for it in items
            if not (it.get("id") in sc_map and not sc_map[it.get("id")].get("enabled", True))
        ]
    if not items:
        return ""

    counts = counts or {}

    def _suffix(it):
        ck = it.get("count_key") or ""
        if it.get("show_count") and ck in counts:
            return f" ({counts[ck]})"
        return ""

    if page_key == "publications":
        parts = []
        for it in items:
            act = it.get("action_type") or "filter"
            sfx = _suffix(it)
            icon_val = it.get("icon") or ""
            raw_lbl = str(it.get("label", ""))
            icon_pref = f"{escape_html(icon_val)} " if (icon_val and icon_val != "none" and not raw_lbl.startswith(str(icon_val))) else ""
            full_txt = f"{icon_pref}{escape_html(raw_lbl)}{sfx}"
            comp_raw = str(it.get("short_label") or raw_lbl)
            comp_pref = f"{escape_html(icon_val)} " if (icon_val and icon_val != "none" and not comp_raw.startswith(str(icon_val))) else ""
            comp_txt = f"{comp_pref}{escape_html(comp_raw)}{sfx}"
            extra = f" {escape_html(it.get('extra_class', ''))}".rstrip() if it.get("extra_class") else ""
            sub_html = render_page_dropdown_menu(it, upwards=False)
            caret = '<span class="site-pill-caret" aria-hidden="true">&#9662;</span>' if sub_html else ""
            if act == "link":
                href = escape_html(it.get("url") or "#")
                tgt = it.get("target") or "_self"
                rel = ' rel="noopener noreferrer"' if tgt == "_blank" else ""
                el = (
                    f'<a href="{href}" target="{escape_html(tgt)}"{rel} class="pub-nav-pill{extra}" title="{escape_html(raw_lbl)}">'
                    f'<span class="pub-pill-txt-full">{full_txt}</span>'
                    f'<span class="pub-pill-txt-compact">{comp_txt}</span>{caret}</a>'
                )
            else:
                fkey = escape_html(it.get("filter_key") or "all")
                is_active = " active" if fkey == "all" else ""
                tsec = it.get("target_section") or ""
                sec_attr = f' data-target-section="{escape_html(tsec)}"' if tsec else ""
                if fkey == "all" and comp_txt == full_txt:
                    inner = f"{full_txt}{caret}"
                else:
                    inner = (
                        f'<span class="pub-pill-txt-full">{full_txt}</span>'
                        f'<span class="pub-pill-txt-compact">{comp_txt}</span>{caret}'
                    )
                el = f'<button class="pub-nav-pill filter-btn{is_active}{extra}" data-filter="{fkey}"{sec_attr}>{inner}</button>'
            parts.append(f'<div class="site-pill-dropdown-wrap">{el}{sub_html}</div>' if sub_html else el)
        return '<nav class="pub-nav-pills" aria-label="Publication Categories">\n          ' + "\n          ".join(parts) + "\n        </nav>"

    if page_key == "activity":
        parts = []
        has_articles = any(x.get("tab_key") == "articles" for x in items)
        for idx, it in enumerate(items):
            act = it.get("action_type") or "tab"
            sfx = _suffix(it)
            lbl = f"{escape_html(it.get('label', ''))}{sfx}"
            ico = _render_menu_icon_html(it.get("icon"))
            sub_html = render_page_dropdown_menu(it, upwards=False)
            caret = '<span class="site-pill-caret" aria-hidden="true">&#9662;</span>' if sub_html else ""
            if act == "link":
                href = escape_html(it.get("url") or "#")
                tgt = it.get("target") or "_self"
                rel = ' rel="noopener noreferrer"' if tgt == "_blank" else ""
                el = f'<a href="{href}" target="{escape_html(tgt)}"{rel} class="activity-tab-btn">{ico}<span>{lbl}</span>{caret}</a>'
            else:
                tkey = escape_html(it.get("tab_key") or "articles")
                active_cls = " active" if (tkey == "articles" or (idx == 0 and not has_articles)) else ""
                el = (
                    f'<button class="activity-tab-btn{active_cls}" id="tab-btn-{tkey}" onclick="switchActivityTab(' + f"'{tkey}'" + ')">'
                    f'{ico} <span>{lbl}</span>{caret}</button>'
                )
            parts.append(f'<div class="site-pill-dropdown-wrap">{el}{sub_html}</div>' if sub_html else el)
        return '<div class="activity-tabs-bar">\n          ' + "\n          ".join(parts) + "\n        </div>"

    if page_key == "talks":
        parts = []
        for idx, it in enumerate(items):
            href = escape_html(it.get("url") or "#")
            tgt = it.get("target") or "_self"
            rel = ' rel="noopener noreferrer"' if tgt == "_blank" else ""
            ico = _render_menu_icon_html(it.get("icon"))
            lbl = escape_html(it.get("label") or "")
            sub_html = render_page_dropdown_menu(it, upwards=False)
            caret = '<span class="site-pill-caret" aria-hidden="true">&#9662;</span>' if sub_html else ""
            active_cls = " active" if idx == 0 else ""
            el = f'<a href="{href}" target="{escape_html(tgt)}"{rel} class="talks-nav-pill{active_cls}">{ico}{lbl}{caret}</a>'
            parts.append(f'<div class="site-pill-dropdown-wrap">{el}{sub_html}</div>' if sub_html else el)
        return '<div class="talks-nav-bar" aria-label="Media &amp; Talks Navigation">\n          ' + "\n          ".join(parts) + "\n        </div>"

    if page_key == "cv":
        parts = []
        for it in items:
            href = escape_html(it.get("url") or "#")
            tgt = it.get("target") or "_self"
            rel = ' rel="noopener noreferrer"' if tgt == "_blank" else ""
            ico = _render_menu_icon_html(it.get("icon"))
            lbl = escape_html(it.get("label") or "")
            sub_html = render_page_dropdown_menu(it, upwards=False)
            caret = '<span class="site-pill-caret" aria-hidden="true">&#9662;</span>' if sub_html else ""
            el = f'<a href="{href}" target="{escape_html(tgt)}"{rel} class="cv-jump-link">{ico}{lbl}{caret}</a>'
            parts.append(f'<div class="site-pill-dropdown-wrap">{el}{sub_html}</div>' if sub_html else el)
        return '<nav class="cv-jump-bar" aria-label="CV Sections Navigation">\n        ' + "\n        ".join(parts) + "\n      </nav>"

    if page_key == "team":
        parts = []
        has_all = any(x.get("filter_key") == "all" for x in items)
        for idx, it in enumerate(items):
            act = it.get("action_type") or "filter"
            sfx = _suffix(it)
            ico = _render_menu_icon_html(it.get("icon"))
            lbl = f"{escape_html(it.get('label', ''))}{sfx}"
            sub_html = render_page_dropdown_menu(it, upwards=False)
            caret = '<span class="site-pill-caret" aria-hidden="true">&#9662;</span>' if sub_html else ""
            if act == "link":
                href = escape_html(it.get("url") or "#")
                tgt = it.get("target") or "_self"
                rel = ' rel="noopener noreferrer"' if tgt == "_blank" else ""
                el = f'<a href="{href}" target="{escape_html(tgt)}"{rel} class="team-filter-pill">{ico}{lbl}{caret}</a>'
            else:
                fkey = escape_html(it.get("filter_key") or "all")
                is_first = (fkey == "all") or (idx == 0 and not has_all)
                active_cls = " active" if is_first else ""
                sel_attr = "true" if is_first else "false"
                el = f'<button class="team-filter-pill{active_cls}" onclick="filterTeam(' + f"'{fkey}'" + f', this)" role="tab" aria-selected="{sel_attr}">{ico}{lbl}{caret}</button>'
            parts.append(f'<div class="site-pill-dropdown-wrap">{el}{sub_html}</div>' if sub_html else el)
        return '<div class="team-nav-pills" role="tablist" aria-label="Team Categories">\n        ' + "\n        ".join(parts) + "\n      </div>"

    if page_key == "supervision":
        parts = []
        for idx, it in enumerate(items):
            href = escape_html(it.get("url") or "#")
            tgt = it.get("target") or "_self"
            rel = ' rel="noopener noreferrer"' if tgt == "_blank" else ""
            ico = _render_menu_icon_html(it.get("icon"))
            lbl = escape_html(it.get("label") or "")
            sub_html = render_page_dropdown_menu(it, upwards=False)
            caret = '<span class="site-pill-caret" aria-hidden="true">&#9662;</span>' if sub_html else ""
            active_cls = " active" if idx == 0 else ""
            el = f'<a href="{href}" target="{escape_html(tgt)}"{rel} class="sup-nav-pill{active_cls}">{ico}{lbl}{caret}</a>'
            parts.append(f'<div class="site-pill-dropdown-wrap">{el}{sub_html}</div>' if sub_html else el)
        return '<nav class="sup-nav-pills" aria-label="Supervision Sections">\n        ' + "\n        ".join(parts) + "\n      </nav>"

    return ""


def get_footer_links_html():
    nav_data = get_navigation_data()
    links = [f for f in (nav_data.get("footer_links") or []) if f.get("enabled", True)]
    if not links:
        return ""
    parts = []
    for fitem in links:
        href = escape_html(fitem.get("url") or "#")
        tgt = fitem.get("target") or "_self"
        rel = ' rel="noopener noreferrer"' if tgt == "_blank" else ""
        ico = _render_menu_icon_html(fitem.get("icon"))
        lbl = escape_html(fitem.get("label") or "Link")
        sub_html = render_page_dropdown_menu(fitem, upwards=True)
        caret = '<span class="site-pill-caret" aria-hidden="true">&#9652;</span>' if sub_html else ""
        el = f'<a href="{href}" target="{escape_html(tgt)}"{rel} class="golden-footer-link">{ico}{lbl}{caret}</a>'
        parts.append(f'<div class="site-pill-dropdown-wrap">{el}{sub_html}</div>' if sub_html else el)
    return '\n      <nav class="golden-footer-links" aria-label="Footer Navigation">' + "".join(parts) + "</nav>"


def get_page_footer(show_visitor_stats=False):

    stats_html = get_visitor_stats_html() if show_visitor_stats else ""
    cookie_banner_html = render_cookie_consent_banner()
    footer_links_html = get_footer_links_html()

    return f"""

    <!-- Visitor Statistics Section (Exclusive to Homepage) -->

    {stats_html}



    <!-- Footer Divider Line (Above Footer Section) -->

    <hr class="golden-footer-divider">



    <!-- Site Footer (Restored Clean Center Alignment) -->

    <footer class="golden-footer">{footer_links_html}
      <div>Copyright &copy; 2008 - 2026 Zaid Amin. All Rights Reserved. &bull; <a href="javascript:void(0)" onclick="window.reopenCookieConsent &amp;&amp; window.reopenCookieConsent()" class="footer-cookie-pref-link" title="Manage Cookie Preferences">Cookie Preferences</a></div>
    </footer>



    <!-- Floating Scroll to Top Direct Button -->

    <button class="scroll-to-top-btn" id="scroll-to-top" aria-label="Scroll directly to top" title="Scroll to Top" type="button">

      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">

        <polyline points="18 15 12 9 6 15"></polyline>

      </svg>

    </button>



    {cookie_banner_html}



  </div>





  <script defer src="/assets/js/instant-nav.min.js?v=1.0"></script>
  <script defer src="/assets/js/rain-lighting.js?v=2.0"></script>
  <script defer src="/assets/js/conductor-neural.js?v=6.5"></script>
  <script defer src="/assets/js/main.min.js?v=7.7"></script>

</body>

</html>

"""



# ==============================================================================

# 1. GOLDEN RATIO STANDARD COMPOSITION HOMEPAGE (index.html)

# ==============================================================================

def get_spotlight_card_html():

    spotlight_file = DATA_DIR / "spotlight.json"

    spotlight_cfg = {}

    if spotlight_file.exists():

        try:

            spotlight_cfg = load_json("spotlight.json")

        except Exception:

            spotlight_cfg = {}



    source = spotlight_cfg.get("source", "")

    item = None



    articles = load_visible_articles()

    pubs = load_json("publications.json") if (DATA_DIR / "publications.json").exists() else []

    talks_d = load_json("talks.json") if (DATA_DIR / "talks.json").exists() else {}

    talks = talks_d.get("talks", []) if isinstance(talks_d, dict) else talks_d

    cv = load_json("cv_data.json") if (DATA_DIR / "cv_data.json").exists() else {}

    achievements = cv.get("achievements_and_grants", [])



    # 1. Resolve explicitly configured item from spotlight.json

    if source == "article":

        item = next((a for a in articles if a.get("id") == spotlight_cfg.get("id") or a.get("title") == spotlight_cfg.get("title")), None)

    elif source == "talk":

        item = next((t for t in talks if t.get("title") == spotlight_cfg.get("id") or t.get("title") == spotlight_cfg.get("title")), None)

    elif source == "cv":

        item = next((a for a in achievements if a.get("title") == spotlight_cfg.get("id") or a.get("title") == spotlight_cfg.get("title")), None)

    elif source == "publication":

        item = next((p for p in pubs if p.get("id") == spotlight_cfg.get("id") or p.get("title") == spotlight_cfg.get("title")), None)



    # 2. Dynamic Fallback: Check if any item holds the active 'featured' flag

    if not item:

        featured_art = next((a for a in articles if a.get("featured")), None)

        featured_pub = next((p for p in pubs if p.get("featured")), None)

        featured_talk = next((t for t in talks if t.get("featured")), None)

        featured_cv = next((a for a in achievements if a.get("featured")), None)



        if source == "article" and featured_art:

            item = featured_art

        elif source == "talk" and featured_talk:

            item = featured_talk

        elif source == "cv" and featured_cv:

            item = featured_cv

        elif source == "publication" and featured_pub:

            item = featured_pub

        elif featured_art:

            item = featured_art

            source = "article"

        elif featured_talk:

            item = featured_talk

            source = "talk"

        elif featured_cv:

            item = featured_cv

            source = "cv"

        elif featured_pub:

            item = featured_pub

            source = "publication"

        else:

            item = pubs[0] if pubs else {}

            source = "publication"



    # 3. Format Card metadata according to category

    if source == "article":

        title = item.get("title", "HARMONY: Human-Trusted AI Framework")

        cat_name = item.get("category", "AI & Cybernetics")

        venue = cat_name

        read_time = item.get("reading_time", "5 min read")

        date_str = item.get("date", "2026")

        year_val = str(item.get("year", date_str[:4] if date_str else "2026"))

        year_str = f"{date_str} &bull; {read_time}"

        url = f"/article/{item.get('id', '')}"

        raw_desc = item.get("excerpt", item.get("content", ""))

        img_src = item.get("image", "assets/images/spotlight-smart-cities.jpg")

        kicker_badge = "SPOTLIGHT ARTICLE"

        clean_cat = re.sub(r'^[✦✧★\s\u2726]+', '', str(cat_name)).strip()

        if clean_cat.upper() in ["ESSAYS & PERSPECTIVES", "ESSAYS &AMP; PERSPECTIVES"]:

            top_kicker = "ESSAYS &amp; PERSPECTIVES &bull; SCHOLARLY WRITINGS"

        else:

            top_kicker = f"{clean_cat.upper()} &bull; ESSAYS & PERSPECTIVES"

        btn_text = "Read Full Essay &rarr;"

        target_blank = ""

        author_pre = "Author"

        author_name = "Dr. Zaid Amin"

        oa_badge_text = "Open Access Essay"

        meta_characteristic = 'ESSAYS &amp; PERSPECTIVES'

        meta_detail = "80+ Scholarly Articles Archive &nearr;"

        meta_tooltip = "Explore All Activity &amp; Articles Archive"

        secondary_btn = f'''<a href="/research#articles" class="spotlight-btn-secondary spotlight-btn-meta" title="{meta_tooltip}">

            <div class="spotlight-meta-block">

                <span class="spotlight-meta-kicker font-cinzel">{meta_characteristic}</span>

                <span class="spotlight-meta-val">{meta_detail}</span>

            </div>

        </a>'''

        cap1_icon, cap1_title, cap1_sub = "💡", "THEORETICAL FRAMEWORK", "Cybernetics & AI Ethics"

        cap2_icon, cap2_title, cap2_sub = "📚", "PUBLIC SCHOLARSHIP", "Peer-Reviewed Perspective"



    elif source == "talk":

        title = item.get("title", item.get("event", "Keynote Address"))

        venue = item.get("event", "International Symposium")

        year_val = item.get("year", "2026")

        location = item.get("location", "Kuala Lumpur, Malaysia")

        year_str = f"{year_val} &bull; {location}"

        url = item.get("url") or "talks.html"

        raw_desc = item.get("description", item.get("details", ""))

        img_src = item.get("image", "assets/images/spotlight-smart-cities.jpg")

        role_str = item.get("role", "Keynote Speaker")

        type_str = item.get("type", "Keynote")

        kicker_badge = "SPOTLIGHT KEYNOTE"

        clean_type = re.sub(r'^[✦✧★\s\u2726]+', '', str(type_str)).strip()

        top_kicker = f"{clean_type.upper()} &bull; PUBLIC ENGAGEMENT"

        btn_text = "Watch Keynote / Recording &rarr;" if item.get("url") else "View Keynote &rarr;"

        target_blank = 'target="_blank" rel="noopener"' if item.get("url") else ''

        author_pre = "Speaker"

        author_name = "Dr. Zaid Amin"

        oa_badge_text = role_str

        meta_characteristic = 'BROADCAST &bull; KEYNOTE'

        meta_detail = "TVRI &amp; Media Archive &nearr;"

        meta_tooltip = "Media &amp; Talks Archive"

        secondary_btn = f'''<a href="/talks" class="spotlight-btn-secondary spotlight-btn-meta" title="{meta_tooltip}">

            <div class="spotlight-meta-block">

                <span class="spotlight-meta-kicker font-cinzel">{meta_characteristic}</span>

                <span class="spotlight-meta-val">{meta_detail}</span>

            </div>

        </a>'''

        cap1_icon, cap1_title, cap1_sub = "🎙️", "KEYNOTE SPEAKER", "International Broadcast"

        cap2_icon, cap2_title, cap2_sub = "📺", "ARCHIVE RECORDING", "Full Talk & Materials"



    elif source == "cv":

        title = item.get("title", "Provincial Honor & Innovator Award")

        venue = item.get("organization", "Provincial Government")

        year_val = item.get("year", "2025")

        category_val = item.get("category", "Government Award")

        year_str = f"{year_val} &bull; {category_val}"

        url = item.get("url") or "/cv#honors"

        raw_desc = item.get("details", "")

        img_src = item.get("image", "assets/images/thumb-projects.jpg")

        badge_val = item.get("badge", "Provincial Honor")

        kicker_badge = "SPOTLIGHT DISTINCTION"

        clean_cat_val = re.sub(r'^[✦✧★\s\u2726]+', '', str(category_val)).strip()

        top_kicker = f"{clean_cat_val.upper()} &bull; RESEARCH EXCELLENCE"

        btn_text = "Inspect Distinction &rarr;"

        target_blank = 'target="_blank" rel="noopener"' if item.get("url") else ''

        author_pre = "Lead PI"

        author_name = "Dr. Zaid Amin"

        oa_badge_text = badge_val

        meta_characteristic = 'RESEARCH EXCELLENCE'

        meta_detail = "Official Curriculum Vitae &nearr;"

        meta_tooltip = "Honors &amp; Distinctions"

        secondary_btn = f'''<a href="/cv#honors" class="spotlight-btn-secondary spotlight-btn-meta" title="{meta_tooltip}">

            <div class="spotlight-meta-block">

                <span class="spotlight-meta-kicker font-cinzel">{meta_characteristic}</span>

                <span class="spotlight-meta-val">{meta_detail}</span>

            </div>

        </a>'''

        cap1_icon, cap1_title, cap1_sub = "🏆", "DISTINCTION HONOR", "Research Excellence Award"

        cap2_icon, cap2_title, cap2_sub = "🌐", "CIVIC IMPACT", "Government Recognized PI"



    else: # default: publication

        title = item.get("title", "Trustworthy AI for Sustainable Cities: A Multimodal Orchestration Agent-Based Framework for Civic Compliance")

        venue = item.get("venue", "Smart Cities (MDPI)")

        year_val = item.get("year", 2026)

        year_str = f"Vol. 9 ({year_val})"

        doi = item.get("doi", "10.3390/smartcities9100174")

        url = item.get("url", f"https://doi.org/{doi}" if doi else "#")

        raw_desc = item.get("abstract", "")

        img_src = item.get("image", "assets/images/uploads/spotlight_mdpi.png")

        kicker_badge = "SPOTLIGHT ARTICLE"

        top_kicker = "Q1 SCOPUS INDEXED &bull; PEER-REVIEWED"

        btn_text = "Read Full Article &rarr;"

        target_blank = 'target="_blank" rel="noopener"'

        author_pre = "Lead"

        author_name = "Dr. Zaid Amin"

        oa_badge_text = "Open Access"

        meta_characteristic = 'SCOPUS Q1 &bull; OPEN ACCESS'

        meta_detail = f"doi: {doi} &nearr;" if doi else "Direct DOI &nearr;"

        meta_tooltip = f"Direct Digital Object Identifier (DOI): {doi}" if doi else "Publication Document"

        secondary_btn = f'''<a href="{url}" target="_blank" rel="noopener" class="spotlight-btn-secondary spotlight-btn-meta" title="{meta_tooltip}">

            <div class="spotlight-meta-block">

                <span class="spotlight-meta-kicker font-cinzel">{meta_characteristic}</span>

                <span class="spotlight-meta-val">{meta_detail}</span>

            </div>

        </a>''' if doi else ''



    # Clean, dignified scholarly narrative (Gestalt unified flow without box clutter)

    finding_match = re.search(r'Key Finding:?\s*</strong>\s*(.*?)(?:</div>|$)', str(raw_desc), re.I)

    key_finding = finding_match.group(1).strip() if finding_match else ''

    lead_match = re.search(r'<p[^>]*class=["\']lead-para["\'][^>]*>(.*?)</p>', str(raw_desc), re.I)

    lead_text = lead_match.group(1).strip() if lead_match else ''



    if lead_text and key_finding:

        kf_clean = key_finding.rstrip('.')

        if kf_clean and kf_clean[0].isupper():

            kf_clean = kf_clean[0].lower() + kf_clean[1:]

        clean_desc = f"{lead_text} Empirical findings demonstrate that {kf_clean}, establishing verifiable auditability for municipal AI deployments."

    else:

        clean = re.sub(r'<[^>]+>', ' ', str(raw_desc or '')).strip()

        clean_desc = ' '.join(clean.split())



    if len(clean_desc) > 340:

        clean_desc = clean_desc[:337].rstrip() + '...'



    webp_cand = img_src.rsplit('.', 1)[0] + '.webp'

    has_webp = (BASE_DIR / webp_cand).exists() and webp_cand != img_src

    source_webp_tag = f'<source srcset="{webp_cand}" type="image/webp">\n            ' if has_webp else ''



    clean_top_kicker = re.sub(r'^[✦✧★\s\u2726]+', '', str(top_kicker)).strip()

    clean_top_kicker = re.sub(r'\bQI\b', 'Q1', clean_top_kicker)



    return f"""

      <!-- LEFT CARD: Clean Golden Ratio Academic Showcase (No Extra Boxes) -->

      <article class="ref-spotlight-card" aria-label="Featured Spotlight {kicker_badge}">

        <div class="ref-spotlight-visual-wrap">

          <picture>

            {source_webp_tag}<img src="{img_src}" alt="{title}" class="ref-spotlight-visual-img" loading="lazy" onerror="this.onerror=null;this.src='assets/images/spotlight-smart-cities.jpg'">

          </picture>

          <div class="ref-visual-overlay"></div>

          

          <div class="ref-spotlight-top-bar">

            <span class="ref-kicker-pill font-cinzel">{kicker_badge}</span>

            <div class="ref-top-right-group">

              <span class="ref-bookmark-icon" title="Featured Spotlight {kicker_badge}" aria-label="Featured Spotlight Bookmark">

                <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">

                  <path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/>

                </svg>

              </span>

            </div>

          </div>

        </div>



        <div class="ref-spotlight-body">

          <h2 class="ref-spotlight-title">{title}</h2>



          <div class="ref-spotlight-meta-cluster">
            <span class="spotlight-chip chip-venue font-cinzel">{venue} &bull; {year_val}</span>
            <span class="meta-sep">&bull;</span>
            <span class="spotlight-chip chip-author">{author_name} ({author_pre})</span>
          </div>



          <p class="ref-spotlight-desc">{clean_desc}</p>



          <div class="ref-spotlight-actions">

            <a href="{url}" {target_blank} class="spotlight-btn-gold font-cinzel">

              <span>{btn_text}</span>

            </a>

            {secondary_btn}

          </div>

        </div>

      </article>"""



def get_activity_search_bar_html():

    return '''

        <!-- Advanced Activity & Topic Search Bar (Golden Ratio Proportions) -->

        <div class="ref-search-bar-wrap" id="activity-search-wrap">

          <div class="ref-search-input-box">

            <span class="ref-search-icon" aria-hidden="true">

              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">

                <circle cx="11" cy="11" r="8"></circle>

                <line x1="21" y1="21" x2="16.65" y2="16.65"></line>

              </svg>

            </span>

            <input type="text" id="activity-search-input" class="ref-search-input font-cinzel" placeholder="Search activities, articles &amp; topics..." autocomplete="off" spellcheck="false" aria-label="Search activities, articles, grants and topics" data-placeholder-desktop="Search activities, articles, grants &amp; topics..." data-placeholder-mobile="Search activities, articles &amp; topics...">

            <button type="button" id="activity-search-clear" class="ref-search-clear" title="Clear search" aria-label="Clear search" style="display: none;">

              &times;

            </button>

            <span class="ref-search-shortcut" title="Press / or Ctrl+K to search">

              <kbd>/</kbd>

            </span>

          </div>



          <!-- Live Advanced Search Dropdown Results Panel -->

          <div class="ref-search-results-panel" id="activity-search-results" style="display: none;">

            <div class="search-results-header font-cinzel">

              <span id="search-results-count">0 ACTIVITIES FOUND</span>

              <span class="search-results-esc">ESC TO CLOSE</span>

            </div>

            <div class="search-results-list" id="search-results-list">

              <!-- Dynamically populated by main.js -->

            </div>

          </div>

        </div>'''



def clean_tray_snippet(text, max_len=75):

    t = re.sub(r'<[^>]+>', ' ', str(text or ''))

    t = ' '.join(t.split())

    if len(t) > max_len:

        return t[:max_len].rstrip() + '&hellip;'

    return t or 'Scholarly perspective and insights.'



def get_portals_tray_carousel_html():

    articles = load_visible_articles()

    pubs = load_json("publications.json") if (DATA_DIR / "publications.json").exists() else []

    media_talks = load_json("media_talks.json") if (DATA_DIR / "media_talks.json").exists() else {}

    fallback_talks_d = load_json("talks.json") if (DATA_DIR / "talks.json").exists() else {}

    fallback_talks = fallback_talks_d.get("talks", []) if isinstance(fallback_talks_d, dict) else fallback_talks_d

    cv_data = load_json("cv_data.json") if (DATA_DIR / "cv_data.json").exists() else {}

    supervision_data = load_json("supervision.json") if (DATA_DIR / "supervision.json").exists() else {}



    # 1. STREAM: Activity & Project (80 Scholarly Articles, Essays, and Frameworks)

    pool_articles = []

    for a in articles:

        thumb = a.get('image') or 'assets/images/spotlight-smart-cities.jpg'

        cat = a.get('category', 'Essays & Perspectives')

        read_time = a.get('reading_time', '3 min read')

        date_str = a.get('date', '2026')

        bullets = [

            f"{clean_tray_snippet(cat, 32)} &bull; {read_time}",

            f"Published: {date_str}"

        ]

        pool_articles.append({

            'type': 'article',

            'menu': 'Activity & Project',

            'tag': cat[:22],

            'title': a.get('title', 'Article'),

            'thumb_jpg': thumb,

            'bullets': bullets,

            'btn_text': 'Read',

            'btn_url': f"/article/{a.get('id', '')}",

            'is_external': False

        })



    # 2. STREAM: Research & Publications (24 Peer-Reviewed Works)

    pool_pubs = []

    for p in pubs:

        thumb = p.get('image') or 'assets/images/thumb-research.jpg'

        venue = p.get('venue', 'Journal')

        year = p.get('year', 2026)

        cat = p.get('category') or 'Scopus Q1'

        tag = cat

        if 'journal' in cat.lower() or 'scopus' in str(venue).lower():

            tag = 'Scopus Q1 Journal' if 'q1' in str(p.get('indexing', '')).lower() or 'mdpi' in str(venue).lower() or 'ieee' in str(venue).lower() else 'Journal'

        elif 'conference' in cat.lower():

            tag = 'Conference'

        elif 'chapter' in cat.lower() or 'book' in cat.lower():

            tag = 'Book Chapter'

        elif 'preprint' in cat.lower():

            tag = 'Preprint'



        bullets = [

            f"{clean_tray_snippet(venue, 34)} ({year})",

            f"Authors: {clean_tray_snippet(p.get('authors', 'Dr. Zaid Amin et al.'), 42)}"

        ]

        url = p.get('url') or (f"https://doi.org/{p['doi']}" if p.get('doi') else f"publications.html#{p.get('id', '')}")

        pool_pubs.append({

            'type': 'publication',

            'menu': 'Research & Publication',

            'tag': tag[:22],

            'title': p.get('title', 'Publication'),

            'thumb_jpg': thumb,

            'bullets': bullets,

            'btn_text': 'Explore',

            'btn_url': url,

            'is_external': url.startswith('http')

        })



    # 3. STREAM: Media & Talks (19 Televised Talkshows, Keynotes, Tech Opinions)

    pool_media = []

    # 7 Talkshows

    for ts in media_talks.get('talkshows', []):

        thumb = ts.get('poster') or 'assets/images/thumb-projects.jpg'

        channel = ts.get('channel', 'TV Broadcast')

        duration = ts.get('duration', '30 min')

        bullets = [

            f"{clean_tray_snippet(channel, 30)} &bull; {duration}",

            f"Broadcast: {ts.get('date', 'Archive')}"

        ]

        url = f"talks.html#{ts.get('id', '')}"

        pool_media.append({

            'type': 'talkshow',

            'menu': 'Media & Talks',

            'tag': 'TV Talkshow',

            'title': ts.get('title', 'Broadcast Talkshow'),

            'thumb_jpg': thumb,

            'bullets': bullets,

            'btn_text': 'Watch',

            'btn_url': url,

            'is_external': False

        })

    # 6 Keynotes

    for kn in media_talks.get('keynotes', []):

        thumb = kn.get('image') or 'assets/images/spotlight-smart-cities.jpg'

        event = kn.get('event', 'Keynote Address')

        year = kn.get('year', 2026)

        venue = kn.get('venue', 'International Symposium')

        bullets = [

            f"{clean_tray_snippet(event, 34)} ({year})",

            f"Venue: {clean_tray_snippet(venue, 38)}"

        ]

        url = f"talks.html#{kn.get('id', '')}"

        pool_media.append({

            'type': 'keynote',

            'menu': 'Media & Talks',

            'tag': 'Keynote Speaker',

            'title': kn.get('title', 'Keynote Talk'),

            'thumb_jpg': thumb,

            'bullets': bullets,

            'btn_text': 'View',

            'btn_url': url,

            'is_external': False

        })

    # 6 Tech Opinions

    for op in media_talks.get('opinions', []):

        thumb = op.get('image') or 'assets/images/thumb-attention.jpg'

        pub = op.get('publication', 'Tech Column')

        year = op.get('year', 2025)

        abstract = op.get('abstract', 'Critical discourse on computational systems and ethics.')

        bullets = [

            f"{clean_tray_snippet(pub, 32)} ({year})",

            f"Focus: {clean_tray_snippet(abstract, 38)}"

        ]

        url = f"talks.html#{op.get('id', '')}"

        pool_media.append({

            'type': 'opinion',

            'menu': 'Media & Talks',

            'tag': 'Tech Opinion',

            'title': op.get('title', 'Perspective & Column'),

            'thumb_jpg': thumb,

            'bullets': bullets,

            'btn_text': 'Read',

            'btn_url': url,

            'is_external': False

        })

    # If media_talks empty, use fallback_talks

    if not pool_media and fallback_talks:

        for t in fallback_talks:

            thumb = t.get('image') or 'assets/images/thumb-projects.jpg'

            event = t.get('event', 'Keynote Address')

            year = t.get('year', 2026)

            pool_media.append({

                'type': 'talk',

                'menu': 'Media & Talks',

                'tag': (t.get('role') or 'Keynote Speaker')[:22],

                'title': t.get('title', 'Talk'),

                'thumb_jpg': thumb,

                'bullets': [f"{clean_tray_snippet(event, 34)} ({year})", f"Location: {clean_tray_snippet(t.get('location', 'Malaysia'), 42)}"],

                'btn_text': 'View',

                'btn_url': t.get('url') or 'talks.html',

                'is_external': False

            })



    # 4. STREAM: Achievement & CV (Honors, Awards, Leadership, Book, Editorial, Certifications)

    pool_cv = []

    for a in cv_data.get('achievements_and_grants', []):

        thumb = a.get('image') or 'assets/images/thumb-projects.jpg'

        org = a.get('organization', 'Academic Honor')

        year = a.get('year', 2024)

        cat = a.get('category', 'Award & Grant')

        badge = a.get('badge') or cat

        bullets = [

            f"{clean_tray_snippet(org, 34)} ({year})",

            f"Distinction: {clean_tray_snippet(badge, 38)}"

        ]

        url = a.get('url') or '/cv#honors'

        tag = 'Honor & Award'

        if 'grant' in cat.lower():

            tag = 'Research Grant'

        elif 'global' in badge.lower() or 'cisco' in badge.lower():

            tag = 'Global Award'

        elif 'thesis' in str(a.get('title', '')).lower() or 'ph.d.' in str(a.get('title', '')).lower():

            tag = 'Ph.D. Distinction'



        pool_cv.append({

            'type': 'cv_award',

            'menu': 'Achievement & CV',

            'tag': tag[:22],

            'title': a.get('title', 'Achievement'),

            'thumb_jpg': thumb,

            'bullets': bullets,

            'btn_text': 'Inspect',

            'btn_url': url,

            'is_external': url.startswith('http')

        })



    for l in cv_data.get('academic_leadership', []):

        thumb = 'assets/images/dr-zaid.png'

        inst = l.get('institution', 'INTI International University')

        period = l.get('period', 'Academic Leadership')

        pool_cv.append({

            'type': 'cv_leadership',

            'menu': 'Achievement & CV',

            'tag': 'Academic Leadership',

            'title': l.get('role', 'Leadership Role'),

            'thumb_jpg': thumb,

            'bullets': [f"{clean_tray_snippet(inst, 36)}", f"Tenure: {period}"],

            'btn_text': 'Inspect',

            'btn_url': 'cv.html#leadership',

            'is_external': False

        })



    book = cv_data.get('core_research_and_books', {}).get('book')

    if book:

        pool_cv.append({

            'type': 'cv_book',

            'menu': 'Achievement & CV',

            'tag': 'Authored Book',

            'title': book.get('title', 'Information Sharing Behaviour on Social Media'),

            'thumb_jpg': 'assets/images/thumb-research.jpg',

            'bullets': ['Academic Monograph & Book', 'ISBN / Scholarly Reference Volume'],

            'btn_text': 'Explore',

            'btn_url': 'cv.html#books',

            'is_external': False

        })



    pool_cv.append({

        'type': 'cv_reviewer',

        'menu': 'Achievement & CV',

        'tag': 'Q1 Peer Reviewer',

        'title': 'Active Q1 Peer Reviewer: IEEE Access, PLOS ONE, Elsevier CHB',

        'thumb_jpg': 'assets/images/thumb-attention.jpg',

        'bullets': ['IEEE Access &bull; PLOS ONE &bull; Elsevier CHB', 'Top-Tier Computational & Social Informatics'],

        'btn_text': 'Inspect',

        'btn_url': 'cv.html#peer-review',

        'is_external': False

    })



    for cert in cv_data.get('professional_certifications', []):

        issuer = cert.get('issuer', 'Professional Body')

        period = cert.get('period', 'Certified')

        pool_cv.append({

            'type': 'cv_cert',

            'menu': 'Achievement & CV',

            'tag': 'Certification',

            'title': cert.get('name', 'Professional Certification'),

            'thumb_jpg': 'assets/images/thumb-projects.jpg',

            'bullets': [f"Issuer: {clean_tray_snippet(issuer, 32)}", f"Credential Period: {period}"],

            'btn_text': 'Inspect',

            'btn_url': 'cv.html#certifications',

            'is_external': False

        })



    # 5. STREAM: Supervision (Open Funded Ph.D. & Master's Topics)

    pool_supervision = []

    for top in supervision_data.get('open_topics', []):

        thumb = 'assets/images/thumb-projects.jpg'

        levels = ', '.join(top.get('degree_levels', ['Ph.D.', "Master's"]))

        req = top.get('skills_required', 'Computational Research')

        pool_supervision.append({

            'type': 'supervision',

            'menu': 'Supervision',

            'tag': 'Ph.D. Supervision',

            'title': top.get('title', 'Funded Research Topic'),

            'thumb_jpg': thumb,

            'bullets': [f"Degree Level: {levels} Track", f"Prerequisites: {clean_tray_snippet(req, 36)}"],

            'btn_text': 'Apply',

            'btn_url': f"supervision.html#{top.get('id', '')}",

            'is_external': False

        })



    # Combine CV and Supervision into one balanced Stream of 32 items

    stream_cv_sup = []

    sup_idx = 0

    for i, cv_item in enumerate(pool_cv):

        stream_cv_sup.append(cv_item)

        if (i % 6 == 2 or i % 6 == 5) and sup_idx < len(pool_supervision):

            stream_cv_sup.append(pool_supervision[sup_idx])

            sup_idx += 1

    while sup_idx < len(pool_supervision):

        stream_cv_sup.append(pool_supervision[sup_idx])

        sup_idx += 1



    stream_pubs = pool_pubs

    stream_media = pool_media

    stream_articles = pool_articles



    # Slide 0: Executive Anchor / Showcase Slide across Core Academic Portals

    slide_0 = [

        {

            "thumb_webp": "assets/images/dr-zaid.webp",

            "thumb_jpg": "assets/images/dr-zaid.png",

            "title": "About, Talks &amp; Academic CV",

            "bullets": [

                "Ph.D. in Computer Science (UKM) &bull; Senior Lecturer",

                "Keynote Speaker &bull; Academic Leadership Track"

            ],

            "tag": "UKM Ph.D.",

            "btn_text": "View",

            "btn_url": "/cv",

            "is_external": False

        },

        {

            "thumb_webp": "assets/images/thumb-projects.webp",

            "thumb_jpg": "assets/images/thumb-projects.jpg",

            "title": "Projects &amp; Innovations",

            "bullets": [

                "FRGS Grant: Civic Compliance Framework",

                "Multimodal Orchestration Agent Architecture"

            ],

            "tag": "FRGS / AI",

            "btn_text": "Inspect",

            "btn_url": "/research",

            "is_external": False

        },

        {

            "thumb_webp": "assets/images/thumb-research.webp",

            "thumb_jpg": "assets/images/thumb-research.jpg",

            "title": "Research &amp; Publications",

            "bullets": [

                "24 Peer-Reviewed Articles (MDPI, IEEE, Scopus Q1)",

                "Trustworthy AI &bull; Full Open-Access &amp; BibTeX"

            ],

            "tag": "24 Works",

            "btn_text": "Explore",

            "btn_url": "/publications",

            "is_external": False

        },

        {

            "thumb_webp": "assets/images/thumb-attention.webp",

            "thumb_jpg": "assets/images/thumb-attention.jpg",

            "title": "Attention-Based Decision Systems",

            "bullets": [

                "IEEE Access (2021) &bull; Q1 Scopus Indexed",

                "Visual Attention System for Digital Environments"

            ],

            "tag": "IEEE Access",

            "btn_text": "Read",

            "btn_url": "https://doi.org/10.1109/ACCESS.2021.3087740",

            "is_external": True

        }

    ]



    # Permutation rotation matrix so each slide has a unique layout cadence

    perms = [

        [0, 1, 2, 3],  # Pub, Media, CV/Sup, Article

        [3, 2, 1, 0],  # Article, CV/Sup, Media, Pub

        [1, 0, 3, 2],  # Media, Pub, Article, CV/Sup

        [2, 3, 0, 1],  # CV/Sup, Article, Pub, Media

        [1, 2, 0, 3],  # Media, CV/Sup, Pub, Article

        [3, 0, 2, 1],  # Article, Pub, CV/Sup, Media

        [0, 2, 1, 3],  # Pub, CV/Sup, Media, Article

        [2, 1, 3, 0]   # CV/Sup, Media, Article, Pub

    ]



    num_shuffled_slides = 36

    shuffled_slides = []



    for s in range(num_shuffled_slides):

        c_pub = stream_pubs[s % len(stream_pubs)]

        c_med = stream_media[s % len(stream_media)]

        c_cv = stream_cv_sup[s % len(stream_cv_sup)]

        c_art = stream_articles[s % len(stream_articles)]



        raw_quartet = [c_pub, c_med, c_cv, c_art]

        perm = perms[s % len(perms)]

        shuffled_slides.append([raw_quartet[p] for p in perm])



    slides_data = [slide_0] + shuffled_slides



    slides_html = ""

    total_slides = len(slides_data)

    for s_idx, cards in enumerate(slides_data):

        active_cls = " active" if s_idx == 0 else ""

        cards_html = ""

        for card in cards:

            thumb_jpg = card.get("thumb_jpg") or "assets/images/thumb-research.jpg"

            thumb_webp = card.get("thumb_webp") or ""

            has_webp = thumb_webp and (not thumb_jpg.startswith("http")) and (BASE_DIR / thumb_webp).exists()

            safe_title = html.escape(str(card["title"]), quote=True)



            if has_webp:

                img_html = f'''<picture>

                  <source srcset="{thumb_webp}" type="image/webp">

                  <img src="{thumb_jpg}" alt="{safe_title}" class="ref-item-thumb" width="78" height="56" loading="lazy" onerror="this.onerror=null;this.src='assets/images/thumb-research.jpg';">

                </picture>'''

            else:

                img_html = f'''<img src="{thumb_jpg}" alt="{safe_title}" class="ref-item-thumb" width="78" height="56" loading="lazy" onerror="this.onerror=null;this.src='assets/images/thumb-research.jpg';">'''



            bullets_html = "".join([f"<li>{b}</li>" for b in card["bullets"]])

            ext_attr = ' target="_blank" rel="noopener"' if card.get("is_external") else ""

            clean_tag = re.sub(r'^[✦✧★\s\u2726]+', '', str(card.get("tag", ""))).strip()



            cards_html += f'''

            <div class="ref-item-card">

              <div class="ref-item-thumb-box">

                {img_html}

              </div>

              <div class="ref-item-info">

                <div class="ref-card-kicker-row">

                  <span class="ref-kicker-tag font-cinzel">{clean_tag}</span>

                </div>

                <h4 class="ref-item-title font-cinzel" title="{safe_title}">{card['title']}</h4>

                <ul class="ref-item-bullets">

                  {bullets_html}

                </ul>

              </div>

              <div class="ref-item-meta-action">

                <a href="{card['btn_url']}"{ext_attr} class="ref-item-btn font-cinzel">{card['btn_text']}</a>

              </div>

            </div>'''



        slides_html += f'''

        <div class="tray-slide{active_cls}" data-slide-index="{s_idx}">

          {cards_html}

        </div>'''



    total_slides_str = f"{total_slides:02d}"



    return f'''

        <!-- Inset Tray containing Stacked Horizontal Cards with Dynamic Looping Carousel -->

        <div class="ref-inset-tray" id="portals-carousel" aria-roledescription="marquee" aria-label="Academic Portals and Articles">

          <!-- Tray Carousel Vertical Slides Container with Physical Translation Track -->

          <div class="tray-slides-wrap">

            <div class="tray-slides-track">

              {slides_html}

            </div>

          </div>



          <!-- Tray Dynamic Looping & Shuffle Navigation Controls Bar -->

          <div class="tray-controls-bar" role="navigation" aria-label="Portals Carousel Pagination">

            <button type="button" class="tray-shuffle-btn" id="tray-shuffle-toggle" title="Toggle Random Shuffle Mode" aria-label="Toggle Random Shuffle Mode">

              <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">

                <polyline points="16 3 21 3 21 8"></polyline>

                <line x1="4" y1="20" x2="21" y2="3"></line>

                <polyline points="21 16 21 21 16 21"></polyline>

                <line x1="15" y1="15" x2="21" y2="21"></line>

                <line x1="4" y1="4" x2="9" y2="9"></line>

              </svg>

              <span class="tray-shuffle-label">Shuffle</span>

            </button>



            <div class="tray-nav-arrows">

              <button type="button" class="tray-nav-btn tray-arrow-prev" title="Previous Slide (Up)" aria-label="Previous Slide">

                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">

                  <polyline points="18 15 12 9 6 15"></polyline>

                </svg>

              </button>

              <button type="button" class="tray-nav-btn tray-arrow-next" title="Next Slide (Down)" aria-label="Next Slide">

                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">

                  <polyline points="6 9 12 15 18 9"></polyline>

                </svg>

              </button>

            </div>

          </div>

        </div>'''





def get_journal_ticker_html():

    ticker_file = DATA_DIR / "journal_ticker.json"

    ticker_data = {}

    if ticker_file.exists():

        try:

            ticker_data = load_json("journal_ticker.json")

        except Exception:

            ticker_data = {}

    

    if not isinstance(ticker_data, dict):

        ticker_data = {}

        

    section_label = ticker_data.get("section_label", "INDEXED JOURNALS")

    star_glyph = ticker_data.get("star_glyph", "·")

    ticker_enabled = ticker_data.get("enabled", True)

    vis_mode = ticker_data.get("visibility_mode", "desktop_only")

    hide_mobile = ticker_data.get("hide_on_mobile", True)

    hide_tablet = ticker_data.get("hide_on_tablet", True)

    hide_desktop = ticker_data.get("hide_on_desktop", False)



    ticker_vis_classes = []

    if not ticker_enabled or vis_mode == "hidden":

        ticker_vis_classes.append("ticker-disabled")

    elif vis_mode == "desktop_only" or (hide_mobile and hide_tablet and not hide_desktop):

        ticker_vis_classes.append("ticker-hide-mobile-tablet")

    elif hide_mobile and not hide_tablet and not hide_desktop:

        ticker_vis_classes.append("ticker-hide-mobile")

    elif hide_desktop and not hide_mobile and not hide_tablet:

        ticker_vis_classes.append("ticker-hide-desktop")

    items = ticker_data.get("items", [])

    if not isinstance(items, list) or len(items) == 0:

        items = [

            {

                "tag": "Q1 SCOPUS",

                "tag_class": "tag-q1",

                "venue": "Smart Cities (MDPI) • 2026",

                "title": "Trustworthy AI for Sustainable Cities: A Multimodal Orchestration Agent-Based Framework for Civic Compliance",

                "link": "https://doi.org/10.3390/smartcities9100174",

                "enabled": True

            },

            {

                "tag": "Q1 SCOPUS",

                "tag_class": "tag-q1",

                "venue": "IEEE Access • 2021",

                "title": "Attention-Based Design and User Decisions on Information Sharing: Cybernetics Intervention",

                "link": "https://doi.org/10.1109/ACCESS.2021.3087740",

                "enabled": True

            },

            {

                "tag": "SCOPUS INDEXED",

                "tag_class": "tag-scopus",

                "venue": "IJACSA • 2021",

                "title": "Visual Selective Attention System to Intervene User Attention in Digital Environments",

                "link": "https://doi.org/10.14569/IJACSA.2021.0121092",

                "enabled": True

            },

            {

                "tag": "PEER-REVIEWED",

                "tag_class": "tag-peer",

                "venue": "JISTM • 2026",

                "title": "Srivijayapedia: A Digital Platform for Cultural Heritage Preservation of the Srivijaya Civilization",

                "link": "https://doi.org/10.35631/JISTM.1141001",

                "enabled": True

            },

            {

                "tag": "SPRINGER",

                "tag_class": "tag-scopus",

                "venue": "Contributions to Management Science • 2024",

                "title": "Digital Loneliness in Social Media: The Epoch of our Connected and Distraction World",

                "link": "https://doi.org/10.1007/978-3-031-52280-2_14",

                "enabled": True

            },

            {

                "tag": "GOVERNANCE PREPRINT",

                "tag_class": "tag-preprint",

                "venue": "SSRN Series • 2026",

                "title": "The Proxy Trap in Agentic AI: When Metrics Replace Judgment in Autonomous Systems",

                "link": "https://doi.org/10.2139/ssrn.7670124",

                "enabled": True

            }

        ]



    active_items = [it for it in items if it.get("enabled", True)]

    if not active_items:

        active_items = items



    slides_html = ""

    for idx, it in enumerate(active_items):

        active_cls = " active" if idx == 0 else ""

        tag_text = it.get("tag", "JOURNAL")

        tag_cls = it.get("tag_class", "tag-q1")

        venue_text = it.get("venue", "").replace("•", "&bull;")

        title_text = it.get("title", "")

        link_url = it.get("link", "#")

        slides_html += f"""

          <!-- Slide {idx}: {venue_text} -->

          <div class="ticker-slide-item{active_cls}" data-slide="{idx}">

            <span class="ticker-tag {tag_cls} font-cinzel">{tag_text}</span>

            <span class="ticker-venue-name font-cinzel">{venue_text}</span>

            <a href="{link_url}" target="_blank" rel="noopener" class="ticker-title-link">

              {title_text} <span class="ticker-title-arrow">&nearr;</span>

            </a>

          </div>"""



    return f"""

    <!-- 6. LIST OF JOURNAL: ANIMATE FADE IN FADE OUT MOVE FROM TOP TO DOWN (CMS Responsive) -->

    <section class="journal-ticker-section {' '.join(ticker_vis_classes)}" data-visibility="{vis_mode}">

      <div class="journal-ticker-container">

        

        <div class="ticker-label-col font-cinzel">

          <span class="ticker-star-glyph">{star_glyph}</span>

          <span class="ticker-label-text">{section_label}</span>

        </div>



        <div class="ticker-viewport-col" id="journal-ticker-viewport" onmouseenter="pauseJournalTicker()" onmouseleave="resumeJournalTicker()">

          {slides_html}

        </div>



      </div>

    </section>

"""





def generate_golden_ratio_home():

    profile = load_json("profile.json")

    publications = load_json("publications.json")



    site_browser_title = get_page_browser_title("home", f"Dr. Zaid Amin | {profile.get('epigraph', 'Das Sein, Das Sollen')} | zaidamin.org")

    html = get_html_head(site_browser_title)

    html += get_page_header("home")



    # Dynamic Portals Header (Configurable via CMS)

    portals_hdr = profile.get("portals_header", {})

    ph_show_photo = portals_hdr.get("show_photo", True)

    ph_name = portals_hdr.get("name", "Dr. Zaid Amin")

    ph_role_raw = portals_hdr.get("role_line", "Senior Lecturer & Researcher • Faculty of Data Science & IT (FDSIT)")
    ph_inst = portals_hdr.get("institution", "INTI International University, Malaysia")
    ph_fields_raw = portals_hdr.get("research_fields", "Digital Ethics • Behavior & Social Computing • HCI")

    import re as _re_bld
    _flist = [f.strip() for f in _re_bld.split(r'•|&bull;|,', ph_fields_raw) if f.strip()]
    ph_fields_html = ' <span class="ref-gold-dot">&bull;</span> '.join(_flist) if _flist else ph_fields_raw

    _role_parts = [p.strip() for p in _re_bld.split(r'•|&bull;', ph_role_raw) if p.strip()]
    if len(_role_parts) >= 2:
        ph_role_markup = f"""<span class="ref-profile-title">{_role_parts[0]}</span>
              <span class="ref-profile-dept">{_role_parts[1]}</span>
              <span class="ref-profile-inst">{ph_inst}</span>"""
    else:
        ph_role_markup = f"""<span class="ref-profile-title">{ph_role_raw}</span>
              <span class="ref-profile-inst">{ph_inst}</span>"""

    ph_front_webp = portals_hdr.get("photo_front", "/assets/images/portraits/portrait-1.webp")
    if ph_front_webp.startswith("assets/"): ph_front_webp = "/" + ph_front_webp
    ph_front_png = portals_hdr.get("photo_front_fallback", ph_front_webp.replace(".webp", ".png") if ph_front_webp.endswith(".webp") else ph_front_webp)
    if ph_front_png.startswith("assets/"): ph_front_png = "/" + ph_front_png
    ph_front_alt = portals_hdr.get("photo_front_alt", f"{ph_name} - Academic Portrait")

    ph_back_webp = portals_hdr.get("photo_back", "/assets/images/portraits/portrait-2.webp")
    if ph_back_webp.startswith("assets/"): ph_back_webp = "/" + ph_back_webp
    ph_back_png = portals_hdr.get("photo_back_fallback", ph_back_webp.replace(".webp", ".png") if ph_back_webp.endswith(".webp") else ph_back_webp)
    if ph_back_png.startswith("assets/"): ph_back_png = "/" + ph_back_png
    ph_back_alt = portals_hdr.get("photo_back_alt", f"{ph_name} - Secondary Portrait")

    ph_status_enabled = portals_hdr.get("status_dot_enabled", False)
    ph_status_text = portals_hdr.get("status_text", "Active Senior Lecturer & Researcher")
    ph_status_html = f'<span class="ref-live-status" title="{ph_status_text}"></span>' if ph_status_enabled else ''



    coin_portrait_html = ""

    if ph_show_photo and (ph_front_webp or ph_front_png):

        if ph_front_webp.endswith(".webp"):

            front_media_html = f"""<picture>

                  <source srcset="{ph_front_webp}" type="image/webp">

                  <img src="{ph_front_png}" alt="{ph_front_alt}" class="ref-photo-img" width="114" height="114" fetchpriority="high" decoding="async">

                </picture>"""

        else:

            front_media_html = f"""<img src="{ph_front_webp}" alt="{ph_front_alt}" class="ref-photo-img" width="114" height="114" fetchpriority="high" decoding="async">"""



        if ph_back_webp.endswith(".webp"):

            back_media_html = f"""<picture>

                  <source srcset="{ph_back_webp}" type="image/webp">

                  <img src="{ph_back_png}" alt="{ph_back_alt}" class="ref-photo-img" width="114" height="114" fetchpriority="high" decoding="async">

                </picture>"""

        else:

            back_media_html = f"""<img src="{ph_back_webp}" alt="{ph_back_alt}" class="ref-photo-img" width="114" height="114" fetchpriority="high" decoding="async">"""



        coin_portrait_html = f"""<div class="ref-photo-ring coin-flip-stage" id="dr-zaid-coin" role="button" tabindex="0" title="{ph_name} • Click to rotate portrait coin">

            <div class="coin-disc" id="coin-disc" aria-label="Interactive Portrait Coin">

              <div class="coin-face coin-face-front" id="coin-face-front">

                {front_media_html}

                <div class="coin-specular-gleam"></div>

              </div>

              <div class="coin-face coin-face-back" id="coin-face-back">

                {back_media_html}

                <div class="coin-specular-gleam"></div>

              </div>

              <div class="coin-rim-highlight"></div>

            </div>

            {ph_status_html}

          </div>"""



    ph_portraits_list = portals_hdr.get("portraits_list", [])

    import json as _json_bld

    coin_portraits_script = f"<script>window.PORTALS_COIN_PORTRAITS = {_json_bld.dumps(ph_portraits_list)};</script>" if ph_portraits_list else ""



    html += get_journal_ticker_html()

    html += f"""

    <!-- 5. FEATURED SPOTLIGHT & ACADEMIC PORTALS (REFERENCE SPLIT CARD LAYOUT) -->

    <section class="golden-split-section ref-split-layout">

      

{get_spotlight_card_html()}



      <!-- RIGHT CARD: Academic Portals & Highlights (Matching Reference Inset Tray + Stacked Cards) -->

      <aside class="ref-portals-card">

        <!-- 1. Top Main Menu Navigation Grid (Placed Above Dr. Zaid Profile, 3x2 Golden Ratio Layout) -->

        {render_homepage_nav()}



        <div class="ref-menu-divider"></div>



        

        <!-- Header with Dr. Zaid Amin Profile Summary & Title (Dynamic from profile.json) -->

        <div class="ref-portals-header">

          <div class="ref-profile-info-col">

            <h3 class="ref-profile-name font-cinzel">{ph_name}</h3>

            <div class="ref-profile-role">
              {ph_role_markup}
            </div>

            <div class="ref-profile-fields">

              {ph_fields_html}

            </div>

          </div>

          {coin_portrait_html}

          {coin_portraits_script}

        </div>



        {get_activity_search_bar_html()}

        {get_portals_tray_carousel_html()}</aside>



    </section>



    """

    html += get_page_footer(show_visitor_stats=True)

    return html





import re as _re_mod

import html as _html_mod



import re as _re_mod

import html as _html_mod



import re as _re_mod

import html as _html_mod



import re as _re_mod

import html as _html_mod




def clean_academic_title(title_str):
    """Convert shouting uppercase titles into standard scholarly Title Case, preserving acronyms"""
    if not title_str:
        return ""
    if title_str.isupper() or (len(title_str) > 20 and sum(1 for c in title_str if c.isupper()) / len(title_str) > 0.5):
        acronyms = {'AI', 'HCI', 'IEEE', 'MDPI', 'JISTM', 'LNCS', 'SSRN', 'COVID-19', 'DOI', 'ISBN', 'UI', 'ML', 'API', 'IT', 'PI', 'Q1', 'BAN-PT', 'BAN', 'PT', 'LACP', 'CISCO', 'VR', 'AR'}
        lowercase_words = {'a', 'an', 'the', 'and', 'but', 'or', 'for', 'nor', 'on', 'at', 'to', 'from', 'by', 'of', 'in', 'et', 'al', 'dan', 'di', 'ke', 'dari', 'yang', 'untuk', 'pada', 'berbasis'}
        words = title_str.split()
        capitalized = []
        for i, orig_w in enumerate(words):
            prefix = ""
            suffix = ""
            w = orig_w
            m_pre = re.match(r'^([^a-zA-Z0-9]+)', w)
            if m_pre:
                prefix = m_pre.group(1)
                w = w[len(prefix):]
            m_suf = re.search(r'([^a-zA-Z0-9]+)$', w)
            if m_suf:
                suffix = m_suf.group(1)
                w = w[:-len(suffix)]
            w_upper = w.upper()
            w_lower = w.lower()
            if w_upper in acronyms:
                cw = w_upper
            elif i > 0 and w_lower in lowercase_words and not (capitalized and capitalized[-1].endswith(':')):
                cw = w_lower
            else:
                cw = w.capitalize()
            capitalized.append(f"{prefix}{cw}{suffix}")
        return ' '.join(capitalized)
    return title_str

def render_book_showcase_section(publications, cat, render_svg_icon_fn, render_download_pill_fn, clean_excerpt_fn, html_mod):

    """

    Bokify-Style Premium Book Showcase for Book & Chapters section.

    1. Bokify Hero Stage: Asymmetric Golden Ratio (61.8% text/actions | 38.2% 3D standing books).

    2. Curated Volumes Shelf: 3-column Golden Ratio grid with 3D standing book cards.

    """

    cat_items = [p for p in publications if p.get("category") == cat["category_key"]]

    if not cat_items:

        return ""



    chips_html = "".join([f'<span class="pub-stat-chip">{c}</span>' for c in cat["chips"]])



    def get_publisher(venue, doi, explicit_pub=None):

        if explicit_pub and str(explicit_pub).strip():

            return str(explicit_pub).strip()

        v = venue or ""

        d = doi or ""

        if "Springer" in v or "LNCS" in v or "Computer Science" in v or "Contributions" in v:

            return "Springer Nature"

        if "Atlantis" in v:

            return "Atlantis Press"

        if v and any(kw in v for kw in ("Press", "Publisher", "Publishing")):

            return v

        if "2991" in d:

            return "Atlantis Press"

        if v and len(v) <= 30 and v.lower() not in ("on process", "in preparation", "#"):

            return v

        return "Academic Press"



    def get_series(venue, explicit_series=None):

        if explicit_series and str(explicit_series).strip():

            return str(explicit_series).strip()

        v = venue or ""

        if "Contributions to Management" in v:

            return "Contributions to Management Science"

        if "Lecture Notes in Computer Science" in v or "LNCS" in v:

            return "Lecture Notes in Computer Science (LNCS)"

        if "Atlantis" in v or "Academic" in v:

            return "Atlantis Press Monograph Series"

        return v



    # 1. Front Primary Monograph (Featured Book)

    featured_book = next((b for b in cat_items if b.get("featured")), None)

    if not featured_book:

        for b in cat_items:

            if "digital" in b.get("id", "") or b.get("year") == 2024:

                featured_book = b

                break

    if not featured_book:

        featured_book = cat_items[0]



    featured_img = featured_book.get("image") or "assets/images/books/book_digital_loneliness.webp"

    featured_title = _html_mod.escape(featured_book.get("title", "Primary Monograph"))

    featured_year = featured_book.get("year", 2024)

    featured_venue = featured_book.get("venue", "Academic Publication")

    featured_pub = get_publisher(featured_venue, featured_book.get("doi"), featured_book.get("publisher"))

    primary_url = featured_book.get("url", "").strip() or (f"https://doi.org/{featured_book.get('doi', '').strip()}" if featured_book.get("doi") else "#bokify-volumes-shelf")

    primary_pub_short = featured_pub.split()[0] if featured_pub else "Volume"



    # 2. Rear Companion Book

    rear_book = next((b for b in cat_items if b.get("id") != featured_book.get("id")), None)

    if not rear_book and len(cat_items) > 1:

        rear_book = cat_items[1]



    rear_img = (rear_book.get("image") or "assets/images/books/book_attention_covid.webp") if rear_book else ""

    rear_title = _html_mod.escape(rear_book.get("title", "Scholarly Volume")) if rear_book else ""

    rear_year = rear_book.get("year", 2021) if rear_book else ""

    rear_venue = rear_book.get("venue", "Academic Publication") if rear_book else ""

    rear_pub = get_publisher(rear_venue, rear_book.get("doi"), rear_book.get("publisher")) if rear_book else ""



    # Render each book card in the Curated Shelf

    shelf_cards_html = ""

    for idx, pub in enumerate(cat_items, 1):

        url = pub.get("url", "").strip() if pub.get("url") else ""

        doi = pub.get("doi", "").strip() if pub.get("doi") else ""

        isbn = pub.get("isbn", "").strip() if pub.get("isbn") else ""

        link_enabled = pub.get("link_enabled", True)



        # Check if direct link is active and valid (not disabled, not placeholder '#', not 'on process')

        is_link_active = bool(

            link_enabled is not False

            and url != "#"

            and doi != "#"

            and "on process" not in doi.lower()

            and "on process" not in url.lower()

            and (url or doi)

        )

        if not url and doi and is_link_active:

            if doi.startswith("http://") or doi.startswith("https://"):
                url = doi
            else:
                url = f"https://doi.org/{doi}"



        venue = pub.get("venue", "Academic Publication")

        series_text = get_series(venue, pub.get("series"))

        publisher = get_publisher(venue, doi, pub.get("publisher"))

        clean_series_label = ""
        if series_text:
            st_clean = str(series_text).strip()
            st_lower = st_clean.lower()
            if st_lower in ("on process", "in preparation"):
                clean_series_label = '<div class="bokify-card-series" style="color: var(--brand-gold); font-size: 0.82rem; font-style: italic; margin-bottom: 8px;">Monograph in Preparation</div>'
            elif st_lower != str(publisher).strip().lower() and st_lower not in ("#", "none", "academic publication", ""):
                clean_series_label = f'<div class="bokify-card-series" style="font-size: 0.82rem; color: #94a3b8; font-style: italic; margin-bottom: 8px;">{st_clean}</div>'

        excerpt = clean_excerpt_fn(pub.get("abstract", "") or pub.get("excerpt", ""), max_len=150)

        escaped_title = _html_mod.escape(pub["title"])

        escaped_title_lower = _html_mod.escape(pub["title"].lower())

        escaped_venue = _html_mod.escape(venue)

        escaped_venue_lower = _html_mod.escape(venue.lower())

        year = pub.get("year", "")

        img = pub.get("image", "assets/images/thumb-research.jpg")

        bibtex_id = pub.get("id", f"book{idx}")

        bibtex_raw = pub.get("bibtex", "")

        is_featured = (pub.get("id") == featured_book.get("id"))

        primary_tag = ""  # Removed per user design request



        title_enc = _html_mod.escape(pub.get("title", ""))

        mailto = f"mailto:zaid.amin@newinti.edu.my?subject=Requesting%20Full-Text:%20{title_enc}"



        # Action Button: Download/DOI when link is active, otherwise Available on Request (Lock icon capsule)

        if is_link_active and url:

            label = "Download / DOI"

            if "arxiv.org" in url:

                label = "Download (arXiv)"

            elif "ssrn" in url:

                label = "Download (SSRN)"

            dl_btn = f'<a href="{url}" target="_blank" rel="noopener" class="pub-pill-btn pub-pill-primary"><span class="pub-btn-icon-box">{render_svg_icon_fn("download")}</span> <span>{label}</span> <span class="pub-btn-arrow">&nearr;</span></a>'

        else:

            lock_svg = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect><path d="M7 11V7a5 5 0 0 1 10 0v4"></path></svg>'

            dl_btn = f'''<a href="{mailto}" class="pub-pill-btn pub-pill-primary pub-pill-request" title="Direct download unavailable. Available on request via institutional inquiry.">

              <span class="pub-btn-icon-box">{lock_svg}</span>

              <span>Available on Request</span>

            </a>'''



        # DOI / ISBN / External Link row

        doi_val = doi if doi else ("#" if not is_link_active else "")

        if not doi_val and url:

            doi_val = url



        display_doi = doi_val

        if display_doi.startswith("http://") or display_doi.startswith("https://"):

            display_doi = display_doi.replace("https://", "").replace("http://", "").replace("www.", "")

            if len(display_doi) > 28:

                display_doi = display_doi[:26] + "..."



        if is_link_active and doi_val and doi_val != "#":

            if doi_val.startswith("http://") or doi_val.startswith("https://"):

                doi_content = f'<a href="{doi_val}" target="_blank" rel="noopener" class="bokify-doi-link" title="{doi_val}">{display_doi}</a>'

            elif "/" in doi_val:

                doi_content = f'<a href="https://doi.org/{doi_val}" target="_blank" rel="noopener" class="bokify-doi-link" title="DOI: {doi_val}">{doi_val}</a>'

            else:

                doi_content = f'<span class="bokify-doi-val">{doi_val}</span>'

        else:

            doi_content = f'<span class="bokify-doi-val" title="{doi_val}">{display_doi or "#"}</span>'



        if doi_val and "on process" not in doi_val.lower() and doi_val != "#":
            if doi_val.startswith("http"):
                clean_d = doi_val.replace("https://doi.org/", "").replace("http://doi.org/", "")
                doi_html = f'<div class="bokify-card-doi"><a href="{doi_val}" target="_blank" rel="noopener" class="bokify-doi-link">doi:{clean_d} &nearr;</a></div>'
            elif "/" in doi_val:
                doi_html = f'<div class="bokify-card-doi"><a href="https://doi.org/{doi_val}" target="_blank" rel="noopener" class="bokify-doi-link">doi:{doi_val} &nearr;</a></div>'
            else:
                doi_html = f'<div class="bokify-card-doi"><span class="bokify-doi-val">doi:{doi_val}</span></div>'
        else:
            doi_html = ""

        isbn_html = f'<div class="bokify-card-doi bokify-card-isbn"><span class="bokify-doi-val">ISBN: {isbn}</span></div>' if (isbn and "on process" not in str(isbn).lower() and str(isbn).strip() != "#") else ""

        meta_items = []
        if doi_html:
            meta_items.append(doi_html)
        if isbn_html:
            meta_items.append(isbn_html)

        if not meta_items:
            v_lower = str(pub.get("venue", "")).lower()
            d_lower = str(pub.get("doi", "")).lower()
            is_upcoming = ("on process" in v_lower or "in preparation" in v_lower or "on process" in d_lower or pub.get("year", 0) > 2026)
            if is_upcoming:
                target_yr = pub.get("year", "Forthcoming")
                meta_items.append('<div class="bokify-card-doi"><span class="bokify-doi-lbl">STATUS:</span> <span class="bokify-doi-val" style="color: #fef08a; font-weight: 600;">In Editorial Preparation</span></div>')
                meta_items.append(f'<div class="bokify-card-doi bokify-card-isbn"><span class="bokify-doi-val" style="color: #94a3b8;">Target Release: {target_yr}</span></div>')

        if meta_items:
            meta_block_html = f'''
            <div class="bokify-card-meta-block">
              {"".join(meta_items)}
            </div>'''
        else:
            meta_block_html = ""

        shelf_cards_html += f"""

        <article class="bokify-shelf-card pub-item" data-category="{cat["category_key"].lower()}" data-title="{escaped_title_lower}" data-venue="{escaped_venue_lower}" data-year="{year}">

          <!-- Top 3D Book Showcase on Card -->

          <div class="bokify-card-stage">

            <div class="bokify-card-3d-scene">

              <div class="bokify-card-book-3d">

                <div class="bokify-card-cover">

                  <img src="{img}" alt="{escaped_title}" class="bokify-card-cover-img" loading="lazy" onerror="this.onerror=null;this.src='assets/images/books/book_digital_loneliness.png'" />

                  <div class="bokify-cover-shine"></div>

                </div>

                <div class="bokify-card-spine">

                  <span class="bokify-spine-micro">{publisher.upper()}</span>

                </div>

                <div class="bokify-card-pages"></div>

                <div class="bokify-card-shadow"></div>

              </div>

            </div>

            <div class="bokify-card-tags">

              <span class="bokify-publisher-chip">{publisher}</span>

              <span class="bokify-year-chip">{year}</span>

            </div>

          </div>



          <!-- Card Content -->

          <div class="bokify-card-body">

            <div class="bokify-card-meta-line">

              <span class="bokify-card-idx">#{idx:02d}</span>

              <span class="bokify-card-dot">•</span>

              <span class="bokify-card-authors">Dr. Zaid Amin et al.</span>

            </div>



            <h4 class="bokify-card-title font-cinzel">{clean_academic_title(pub["title"])}</h4>
            {clean_series_label}

            {f'<p class="bokify-card-excerpt">{excerpt}</p>' if excerpt else ''}
            {meta_block_html}

          </div>



          <!-- Card Actions (Gestalt Proximity) -->

          <div class="bokify-card-actions">

            {dl_btn}

            <button class="pub-pill-btn pub-pill-secondary btn-bibtex-toggle" data-target="bib-{bibtex_id}">

              <span class="pub-btn-icon-box"><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21c3 0 7-1 7-8V5c0-1.25-.75-2-2-2H4c-1.25 0-2 .75-2 2v6c0 7 4 8 7 8Z"></path><path d="M15 21c3 0 7-1 7-8V5c0-1.25-.75-2-2-2h-4c-1.25 0-2 .75-2 2v6c0 7 4 8 7 8Z"></path></svg></span>

              <span>Cite / BibTeX</span>

            </button>

          </div>



          <!-- BibTeX Drawer -->

          <div class="bibtex-box" id="bib-{bibtex_id}">

            <button class="bibtex-copy-btn" data-target="code-{bibtex_id}">Copy BibTeX</button>

            <code id="code-{bibtex_id}">{bibtex_raw}</code>

          </div>

        </article>

        """



    # Dynamic Wireframe / Forthcoming Slots to complete the Golden Ratio 3-column grid

    pipeline_file = BASE_DIR / "data" / "books_pipeline.json"

    pipeline_items = []

    if pipeline_file.exists():

        try:

            with open(pipeline_file, "r", encoding="utf-8") as pf:

                loaded_pipe = json.load(pf)

                if isinstance(loaded_pipe, list):

                    pipeline_items = loaded_pipe

        except Exception:

            pass



    remainder = len(cat_items) % 3

    needed_slots = (3 - remainder) % 3 if remainder != 0 else 0

    display_slots_count = max(needed_slots, len(pipeline_items))

    if display_slots_count > 0:

        # Round up to multiple of 3 if needed so the grid is always complete

        total_items = len(cat_items) + display_slots_count

        if total_items % 3 != 0:

            display_slots_count += (3 - (total_items % 3))



        for p_idx in range(display_slots_count):

            total_card_idx = len(cat_items) + p_idx + 1

            p_data = pipeline_items[p_idx] if p_idx < len(pipeline_items) else {

                "title": f"Forthcoming Monograph Vol. {total_card_idx:02d}",

                "series": "Monograph in Preparation • Target: Springer Nature",

                "publisher": "Academic Press Pipeline",

                "year": "2026/2027",

                "status": "Manuscript in Editorial Preparation",

                "badge": "Future Slot",

                "image": "",

                "abstract": "Upcoming peer-reviewed scholarly monograph currently in editorial pipeline and peer evaluation.",

                "authors": "Dr. Zaid Amin et al."

            }

            p_title = _html_mod.escape(p_data.get("title", f"Forthcoming Monograph #{total_card_idx:02d}"))

            p_series = _html_mod.escape(p_data.get("series", "Academic Press Pipeline"))

            p_publisher = _html_mod.escape(p_data.get("publisher", "Academic Press Pipeline"))

            p_year = _html_mod.escape(str(p_data.get("year", "2026/2027")))

            p_status = _html_mod.escape(p_data.get("status", "Manuscript in Editorial Preparation"))

            p_badge = _html_mod.escape(p_data.get("badge", "Future Slot"))

            p_abstract = clean_excerpt_fn(p_data.get("abstract", ""), max_len=150)

            p_authors = _html_mod.escape(p_data.get("authors", "Dr. Zaid Amin et al."))

            p_img = p_data.get("image", "").strip() if p_data.get("image") else ""

            p_title_lower = p_title.lower()



            # Short micro status for SVG blueprint (max 22 chars)

            p_micro_status = p_status.upper()

            if len(p_micro_status) > 20:

                if "PREPARATION" in p_micro_status:

                    p_micro_status = "IN PREPARATION"

                elif "PIPELINE" in p_micro_status:

                    p_micro_status = "IN PIPELINE"

                elif "REVIEW" in p_micro_status:

                    p_micro_status = "UNDER REVIEW"

                elif "PRESS" in p_micro_status:

                    p_micro_status = "IN PRESS"

                else:

                    p_micro_status = p_micro_status[:18] + "..."



            # Cover HTML: 3D Image if image provided, else glowing wireframe blueprint SVG

            if p_img:

                cover_html = f"""<div class="bokify-card-cover">

                  <img src="{p_img}" alt="{p_title}" class="bokify-card-cover-img" loading="lazy" onerror="this.onerror=null;this.src='assets/images/books/book_digital_loneliness.png'" />

                  <div class="bokify-cover-shine"></div>

                </div>

                <div class="bokify-card-spine">

                  <span class="bokify-spine-micro">{p_publisher.upper()[:14] if p_publisher else 'PIPELINE'}</span>

                </div>

                <div class="bokify-card-pages"></div>

                <div class="bokify-card-shadow"></div>"""

            else:

                cover_html = f"""<div class="bokify-card-cover bokify-card-wireframe-cover">

                  <svg class="bokify-wireframe-blueprint-svg" viewBox="0 0 124 180" width="100%" height="100%" preserveAspectRatio="none">

                    <defs>

                      <pattern id="wf-grid-{total_card_idx}" width="12" height="12" patternUnits="userSpaceOnUse">

                        <path d="M 12 0 L 0 0 0 12" fill="none" stroke="rgba(56, 189, 248, 0.12)" stroke-width="0.8" />

                      </pattern>

                      <radialGradient id="wf-glow-{total_card_idx}" cx="50%" cy="45%" r="60%">

                        <stop offset="0%" stop-color="rgba(212, 175, 55, 0.18)" />

                        <stop offset="50%" stop-color="rgba(56, 189, 248, 0.08)" />

                        <stop offset="100%" stop-color="rgba(2, 8, 16, 0.95)" />

                      </radialGradient>

                    </defs>

                    <rect width="124" height="180" fill="url(#wf-glow-{total_card_idx})" rx="3" />

                    <rect width="124" height="180" fill="url(#wf-grid-{total_card_idx})" rx="3" />

                    <rect x="5" y="5" width="114" height="170" fill="none" stroke="rgba(212, 175, 55, 0.45)" stroke-width="1.2" stroke-dasharray="4 3" rx="2" />

                    <circle cx="62" cy="74" r="30" fill="none" stroke="rgba(56, 189, 248, 0.28)" stroke-width="0.8" stroke-dasharray="2 2" />

                    <circle cx="62" cy="74" r="20" fill="none" stroke="rgba(212, 175, 55, 0.35)" stroke-width="1" />

                    <path d="M62 62 L65 71 L74 74 L65 77 L62 86 L59 77 L50 74 L59 71 Z" fill="rgba(252, 224, 155, 0.85)" />

                    <path d="M 9 9 L 17 9 M 9 9 L 9 17" fill="none" stroke="rgba(56, 189, 248, 0.6)" stroke-width="1.2" />

                    <path d="M 115 9 L 107 9 M 115 9 L 115 17" fill="none" stroke="rgba(56, 189, 248, 0.6)" stroke-width="1.2" />

                    <path d="M 9 171 L 17 171 M 9 171 L 9 163" fill="none" stroke="rgba(56, 189, 248, 0.6)" stroke-width="1.2" />

                    <path d="M 115 171 L 107 171 M 115 171 L 115 163" fill="none" stroke="rgba(56, 189, 248, 0.6)" stroke-width="1.2" />

                    <text x="62" y="24" text-anchor="middle" font-family="'Cinzel', serif" font-size="6.5" font-weight="700" fill="#94a3b8" letter-spacing="1.5">DR. ZAID AMIN</text>

                    <text x="62" y="32" text-anchor="middle" font-family="'Inter', sans-serif" font-size="5" font-weight="600" fill="rgba(56, 189, 248, 0.75)" letter-spacing="1">MONOGRAPH PIPELINE</text>

                    <text x="62" y="130" text-anchor="middle" font-family="'Cinzel', serif" font-size="7.5" font-weight="700" fill="#fef08a" letter-spacing="1">FORTHCOMING</text>

                    <text x="62" y="140" text-anchor="middle" font-family="'Cinzel', serif" font-size="6.5" font-weight="600" fill="#cbd5e1" letter-spacing="0.8">SCHOLARLY WORK</text>

                    <rect x="16" y="150" width="92" height="15" rx="7.5" fill="rgba(8, 28, 50, 0.85)" stroke="rgba(212, 175, 55, 0.5)" stroke-width="0.8" />

                    <text x="62" y="160.5" text-anchor="middle" font-family="'JetBrains Mono', monospace" font-size="5.0" font-weight="700" fill="#fce09b" letter-spacing="0.8">{p_micro_status}</text>

                  </svg>

                  <div class="bokify-cover-shine"></div>

                </div>

                <div class="bokify-card-spine">

                  <span class="bokify-spine-micro">PIPELINE</span>

                </div>

                <div class="bokify-card-pages"></div>

                <div class="bokify-card-shadow"></div>"""



            shelf_cards_html += f"""

        <article class="bokify-shelf-card bokify-card-wireframe pub-item" data-category="{cat['category_key'].lower()}" data-title="{p_title_lower}" data-venue="pipeline" data-year="{p_year}">

          <!-- Top 3D Book Wireframe / Cover Stage -->

          <div class="bokify-card-stage">

            <div class="bokify-card-3d-scene">

              <div class="bokify-card-book-3d">

                {cover_html}

              </div>

            </div>

            <div class="bokify-card-tags">

              <span class="bokify-publisher-chip" style="border-style: dashed; border-color: rgba(56, 189, 248, 0.4); color: #7dd3fc;">EDITORIAL PIPELINE</span>

              <span class="bokify-year-chip" style="border-style: dashed; color: #fef08a;">{p_year}</span>

              <span class="bokify-primary-chip" style="background: rgba(212, 175, 55, 0.12); border: 1px dashed rgba(212, 175, 55, 0.45); color: #fef08a;">{p_badge}</span>

            </div>

          </div>



          <!-- Card Content -->

          <div class="bokify-card-body">

            <div class="bokify-card-meta-line">

              <span class="bokify-card-idx">#{total_card_idx:02d}</span>

              <span class="bokify-card-dot">•</span>

              <span class="bokify-card-authors">{p_authors}</span>

            </div>



            <h4 class="bokify-card-title bokify-wireframe-title">{p_title}</h4>

            <div class="bokify-card-series" style="color: #7dd3fc; font-style: italic;">{p_series}</div>

            <div class="bokify-card-divider" style="border-bottom: 1px dashed rgba(212, 175, 55, 0.25);"></div>

            <p class="bokify-card-excerpt">{p_abstract}</p>

            <div class="bokify-card-meta-block">

              <div class="bokify-card-doi"><span class="bokify-doi-lbl">STATUS:</span> <span class="bokify-doi-val" style="color: #fef08a; font-weight: 600;">{p_status}</span></div>

            </div>

          </div>



          <!-- Card Actions (Gestalt Proximity) -->

          <div class="bokify-card-actions">

            <a href="mailto:zaid.amin@newinti.edu.my?subject=Advance%20Inquiry:%20{p_title}" class="pub-pill-btn pub-pill-primary bokify-btn-wireframe" title="Inquire about upcoming publication / manuscript advance">

              <span class="pub-btn-icon-box">{render_svg_icon_fn("email")}</span>

              <span>Advance Inquiry / Notice</span>

              <span class="pub-btn-arrow">&nearr;</span>

            </a>

            <span class="pub-pill-btn pub-pill-secondary bokify-pill-wireframe-slot" title="Reserved slot for forthcoming publication"><span class="pub-btn-icon-box"><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg></span> <span>Pipeline Slot</span></span>

          </div>

        </article>

        """



    hero_cfg = {

        "kicker": "01 / 04 • MONOGRAPHS & CHAPTERS",

        "headline_prefix": "Explore Research",

        "headline_highlight": "Monographs & Chapters",

        "description": "Comprehensive academic monographs, peer-reviewed book chapters, and curated editorial volumes exploring sociotechnical systems, digital loneliness, and behavioral interventions in information diffusion. Published with leading international academic presses including Springer Nature (Contributions to Management Science, Lecture Notes in Computer Science) and Atlantis Press.",

        "publisher_badges": ["Springer Nature", "LNCS Series", "Atlantis Press", "Scopus Indexed", "Gold Open Access"]

    }

    hero_json_file = BASE_DIR / "data" / "books_hero.json"

    if hero_json_file.exists():

        try:

            with open(hero_json_file, "r", encoding="utf-8") as f:

                loaded_h = json.load(f)

                if isinstance(loaded_h, dict):

                    hero_cfg.update(loaded_h)

        except Exception:

            pass



    prof_file = BASE_DIR / "data" / "profile.json"

    author_name = "Dr. Zaid Amin"

    author_role = "Senior Lecturer • FDSIT, INTI International University"

    if prof_file.exists():

        try:

            with open(prof_file, "r", encoding="utf-8") as f:

                prof_data = json.load(f)

                name = prof_data.get("name", "Dr. Zaid Amin")

                author_name = name.replace(", Ph.D.", "").replace(", Ph.D", "").replace(", PhD", "").strip()

                title = prof_data.get("title", "Senior Lecturer")

                if "Senior Lecturer" in title:

                    title = "Senior Lecturer"

                aff = prof_data.get("affiliation")

                inst = "FDSIT, INTI International University"

                if isinstance(aff, dict):

                    inst = f"FDSIT, {aff.get('institution', 'INTI International University')}"

                elif isinstance(aff, str):

                    inst = aff

                author_role = f"{title} • {inst}"

        except Exception:

            pass



    badges_html = "".join([

        f'<span class="bokify-pub-pill"><span class="bokify-pub-bullet">&bull;</span> {_html_mod.escape(b)}</span>'

        for b in hero_cfg.get("publisher_badges", [])

    ])



    # Primary featured download URL

    primary_url = featured_book.get("url", "") or f"https://doi.org/{featured_book.get('doi', '')}"



    return f"""

    <section class="pub-gallery-section bokify-showcase-section" id="{cat['id']}" data-category-section="{cat['category_key'].lower()}">



      <!-- ========================================================

           BOKIFY HERO BANNER (Golden Ratio 61.8% : 38.2%)

           ======================================================== -->

      <div class="bokify-hero-wrapper">

        <div class="bokify-hero-halo"></div>



        <div class="bokify-hero-grid">

          <!-- LEFT COLUMN: Typography & Actions (61.8%) -->

          <div class="bokify-hero-info">

            <!-- Author Pill & Category Badge -->

            <div class="bokify-author-bar">

              <div class="bokify-author-pill">

                <picture>

                  <source srcset="/assets/images/portraits/portrait-1.webp?v=5.1" type="image/webp">

                  <img src="/assets/images/portraits/portrait-1.png?v=5.1" alt="Dr. Zaid Amin" class="bokify-author-avatar" loading="lazy" onerror="this.onerror=null; this.src='/assets/images/portraits/portrait-1.png?v=5.1';">

                </picture>

                <div class="bokify-author-text">

                  <span class="bokify-author-name">{author_name}</span>

                  <span class="bokify-author-role">{author_role}</span>

                </div>

              </div>

              <span class="bokify-category-tag">{hero_cfg.get("kicker", "01 / 04 • MONOGRAPHS & CHAPTERS")}</span>

            </div>



            <!-- Big Bokify Headline -->

            <h2 class="bokify-hero-title font-cinzel">

              {_html_mod.escape(hero_cfg.get("headline_prefix", "Meet Your Next"))} <span class="bokify-gold-gradient">{_html_mod.escape(hero_cfg.get("headline_highlight", "Scholarly Treatise"))}</span>

            </h2>



            <!-- Description -->

            <p class="bokify-hero-desc">

              {_html_mod.escape(hero_cfg.get("description", ""))}

            </p>



            <!-- Call to Actions (Harmonized with CV Available on Request Settings) -->

            <div class="bokify-hero-ctas">

              <a href="mailto:zaid.amin@newinti.edu.my?subject=Primary%20Volume%20Request%20-%20Dr.%20Zaid%20Amin" class="cv-round-btn-download cv-btn-disabled" title="Direct volume download is currently disabled. Click to request academic volume via email.">

                <span class="cv-round-icon-wrap">

                  <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">

                    <rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect>

                    <path d="M7 11V7a5 5 0 0 1 10 0v4"></path>

                  </svg>

                </span>

                <span class="cv-round-labels">

                  <span class="cv-round-kicker">PRIMARY VOLUME (ACADEMIC)</span>

                  <span class="cv-round-title">Available on Request</span>

                </span>

              </a>

              <a href="#bokify-volumes-shelf" class="bokify-btn-hero-secondary" style="height: 52px; box-sizing: border-box;">

                <span>Browse All {len(cat_items)} Volumes</span>

                <span class="bokify-arrow-down">&darr;</span>

              </a>

            </div>

          </div>



          <!-- RIGHT COLUMN: Dual 3D Standing Book Showcase (38.2%) -->

          <div class="bokify-hero-stage">

            <div class="bokify-stage-container">

              <!-- Radial Stage Spotlight -->

              <div class="bokify-stage-glow"></div>



              <!-- 3D Book Stage Scene -->

              <div class="bokify-stage-scene">

                <!-- Front Standing Book (Primary Monograph) -->

                <div class="bokify-standing-book bokify-standing-front">

                  <div class="bokify-book-3d">

                    <div class="bokify-book-cover">

                      <img src="{featured_img}" alt="{featured_title}" class="bokify-cover-img" loading="lazy" onerror="this.onerror=null;this.src='assets/images/books/book_digital_loneliness.png'">

                      <div class="bokify-cover-glare"></div>

                    </div>

                    <div class="bokify-book-spine">

                      <span class="bokify-spine-text">{featured_pub.upper()} &bull; {featured_year}</span>

                    </div>

                    <div class="bokify-book-pages"></div>

                    <div class="bokify-book-shadow"></div>

                  </div>

                  <div class="bokify-stage-badge">★ PRIMARY MONOGRAPH ({featured_year})</div>

                </div>



                <!-- Rear Standing Book (Companion Volume) -->

                {f'''<div class="bokify-standing-book bokify-standing-rear">

                  <div class="bokify-book-3d">

                    <div class="bokify-book-cover">

                      <img src="{rear_img}" alt="{rear_title}" class="bokify-cover-img" loading="lazy" onerror="this.onerror=null;this.src='assets/images/books/book_attention_covid.png'">

                      <div class="bokify-cover-glare"></div>

                    </div>

                    <div class="bokify-book-spine">

                      <span class="bokify-spine-text">{rear_pub.upper()} &bull; {rear_year}</span>

                    </div>

                    <div class="bokify-book-pages"></div>

                    <div class="bokify-book-shadow"></div>

                  </div>

                </div>''' if rear_book else ''}

              </div>



              <!-- Floor Grounding Ambient Line -->

              <div class="bokify-stage-pedestal-line"></div>

            </div>

          </div>



          <!-- Trust / Publisher Strip (Full-Width Harmonic Row 2) -->

          <div class="bokify-publisher-strip">

            <span class="bokify-publisher-strip-label">PUBLISHED &amp; INDEXED WITH</span>

            <div class="bokify-publisher-badges">

              {badges_html}

            </div>

          </div>

        </div>

      </div>



      <!-- ========================================================

           CURATED VOLUMES SHELF (Bokify "Top Sales / Featured")

           ======================================================== -->

      <div class="bokify-shelf-section" id="bokify-volumes-shelf">

        <div class="bokify-shelf-header">

          <div class="bokify-shelf-title-wrap">

            <h3 class="bokify-shelf-heading font-cinzel">All Published Volumes &amp; Chapters</h3>

          </div>

          <div class="bokify-shelf-chips">

            {chips_html}

          </div>

        </div>



        <!-- 3-Column Golden Ratio Cards Grid -->

        <div class="bokify-cards-grid">

          {shelf_cards_html}

        </div>

      </div>



    </section>

    """





def generate_publications_page():

    publications = load_json("publications.json")



    page_head = get_html_head(

        get_page_browser_title("publications", "Research & Publication Gallery | Dr. Zaid Amin | zaidamin.org"),

        "A premium scholarly gallery of 24+ peer-reviewed works, books, journal articles, conference proceedings, and preprints across Human-Computer Interaction, AI Governance, and Behavioral Computing by Dr. Zaid Amin."

    )

    page_header = get_page_header("publications")



    categories_config = [

        {

            "id": "section-books",

            "category_key": "Book Chapter",

            "title": "Books & Book Chapters",

            "badge": "Monographs & Chapters",

            "photo_webp": "/assets/images/portraits/portrait-1.webp?v=5.1",

            "photo_png": "/assets/images/portraits/portrait-1.png?v=5.1",

            "photo_alt": "Dr. Zaid Amin - Books & Chapters",

            "description": "Comprehensive academic monographs, peer-reviewed book chapters, and curated editorial volumes exploring sociotechnical systems, digital loneliness, and behavioral interventions in information diffusion. Published with leading international academic presses including Springer Nature (Contributions to Management Science, Lecture Notes in Computer Science) and Atlantis Press.",

            "chips": ["3 Published Volumes", "Springer Nature & Atlantis", "Scopus & LNCS Indexed"]

        },

        {

            "id": "section-journals",

            "category_key": "Journal",

            "title": "Refereed Journal Articles",

            "badge": "Refereed Journals",

            "photo_webp": "assets/images/portraits/portrait-2.webp",

            "photo_png": "assets/images/portraits/portrait-2.png",

            "photo_alt": "Dr. Zaid Amin - Journal Papers",

            "description": "High-impact, international peer-reviewed journal articles focusing on trustworthy AI for sustainable cities, multimodal agentic frameworks, visual selective attention modeling, and cultural heritage informatics. Featured across premier international venues including MDPI Smart Cities, IEEE Access, and JISTM.",

            "chips": ["10 Refereed Journal Articles", "Scopus Q1 & IEEE Access", "Gold Open Access"]

        },

        {

            "id": "section-conferences",

            "category_key": "Conference",

            "title": "Conference Proceedings",

            "badge": "Proceedings & Symposia",

            "photo_webp": "assets/images/portraits/portrait-4.webp",

            "photo_png": "assets/images/portraits/portrait-4.png",

            "photo_alt": "Dr. Zaid Amin - Conference Papers",

            "description": "Peer-reviewed conference proceedings and international symposium presentations advancing cybernetic models of information sharing, enterprise document architecture, and server clustering for big data. Presented across premier IEEE and national engineering conferences.",

            "chips": ["6 Conference Papers", "IEEE ICE3IS & SEMNASTEK", "International Proceedings"]

        },

        {

            "id": "section-preprints",

            "category_key": "Preprint",

            "title": "Open Science Preprints",

            "badge": "Open Science & Preprints",

            "photo_webp": "assets/images/portraits/portrait-3.webp",

            "photo_png": "assets/images/portraits/portrait-3.png",

            "photo_alt": "Dr. Zaid Amin - Preprint Papers",

            "description": "Early-access preprints and working manuscripts deposited on open-science repositories (SSRN, arXiv) to accelerate scientific discourse prior to formal peer review. Covers cutting-edge frontiers in agentic AI alignment, the proxy trap in autonomous systems, and digital attention intervention architectures.",

            "chips": ["5 Working Preprints", "SSRN & arXiv Repositories", "Open Science Early Access"]

        }

    ]



    def clean_excerpt(raw_text, max_len=130):

        if not raw_text:

            return ""

        clean = re.sub(r'<[^>]+>', ' ', raw_text)

        clean = ' '.join(clean.split())

        if len(clean) > max_len:

            truncated = clean[:max_len]

            if ' ' in truncated:

                truncated = truncated.rsplit(' ', 1)[0]

            clean = truncated.rstrip(' ,;:.') + "..."

        return clean



    def render_download_pill(pub):
        url = pub.get("url", "").strip() if pub.get("url") else ""
        doi = pub.get("doi", "").strip() if pub.get("doi") else ""
        link_enabled = pub.get("link_enabled", True)

        is_link_active = bool(
            link_enabled is not False
            and url != "#"
            and doi != "#"
            and "on process" not in doi.lower()
            and "on process" not in url.lower()
            and (url or doi)
        )
        if not url and doi and is_link_active:
            if doi.startswith("http://") or doi.startswith("https://"):
                url = doi
            else:
                url = f"https://doi.org/{doi}"

        if is_link_active and url:
            label = "Access Article"
            if "arxiv.org" in url:
                label = "Access (arXiv)"
            elif "ssrn" in url or "2139/ssrn" in url:
                label = "Access (SSRN)"
            elif "doi.org" in url:
                label = "Publisher DOI"
            elif "scopus.com" in url:
                label = "Scopus Record"
            elif "eprints" in url:
                label = "ePrints Record"
            else:
                label = "Access Publication"
            return f'<a href="{url}" target="_blank" rel="noopener" class="pub-academic-btn pub-btn-access"><span class="pub-btn-icon-box"><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path><polyline points="15 3 21 3 21 9"></polyline><line x1="10" y1="14" x2="21" y2="3"></line></svg></span> <span>{label}</span> <span class="pub-btn-arrow">&nearr;</span></a>'
        else:
            title_enc = html.escape(pub.get("title", ""))
            mailto = f"mailto:zaid.amin@newinti.edu.my?subject=Requesting%20Full-Text:%20{title_enc}"
            return f'<a href="{mailto}" class="pub-academic-btn pub-btn-access pub-btn-request" title="Direct download unavailable. Available on request via email."><span class="pub-btn-icon-box"><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="18" height="11" x="3" y="11" rx="2" ry="2"></rect><path d="M7 11V7a5 5 0 0 1 10 0v4"></path></svg></span> <span>Request Full-Text</span></a>' 



    # Build category sections

    sections_html = ""

    for cat_idx, cat in enumerate(categories_config, 1):

        # Premium Book Showcase layout for Book & Chapters

        if cat["category_key"] == "Book Chapter":

            sections_html += render_book_showcase_section(

                publications, cat, render_svg_icon, render_download_pill, clean_excerpt, html

            )

            continue



        cat_items = [p for p in publications if p.get("category") == cat["category_key"]]

        

        cards_html = ""
        for item_idx, pub in enumerate(cat_items, 1):
            download_btn = render_download_pill(pub)
            featured_pill = '<span class="pub-kicker-sep">&bull;</span> <span class="pub-kicker-featured">★ Featured Work</span>' if pub.get("featured") else ""
            cleaned_title = clean_academic_title(pub.get("title", ""))
            escaped_title = html.escape(cleaned_title)
            escaped_title_lower = html.escape(cleaned_title.lower())
            escaped_venue = html.escape(pub.get("venue", ""))
            escaped_venue_lower = html.escape(pub.get("venue", "").lower())
            excerpt = clean_excerpt(pub.get("abstract", ""), max_len=180)
            doi = pub.get("doi", "").strip() if pub.get("doi") else ""
            url = pub.get("url", "").strip() if pub.get("url") else ""
            isbn = pub.get("isbn", "").strip() if pub.get("isbn") else ""
            year = pub.get("year", "")
            bibtex_id = pub.get("id", f"pub_{cat_idx}_{item_idx}")

            # Clean scholarly citation line
            doi_link_html = ""
            if doi and "on process" not in doi.lower() and doi != "#":
                clean_doi = doi.replace("https://doi.org/", "").replace("http://doi.org/", "").strip()
                doi_url = url if (url and url != "#" and "on process" not in url.lower()) else f"https://doi.org/{clean_doi}"
                doi_link_html = f'<span class="pub-citation-sep">&bull;</span> <a href="{doi_url}" target="_blank" rel="noopener" class="pub-citation-doi" title="Digital Object Identifier">doi:{clean_doi} <span class="pub-external-arr">&nearr;</span></a>'

            isbn_tag_html = ""
            if isbn and "on process" not in isbn.lower() and isbn != "#":
                clean_isbn = isbn.strip()
                isbn_tag_html = f'<span class="pub-citation-sep">&bull;</span> <span class="pub-citation-isbn">ISBN: {clean_isbn}</span>'

            cards_html += f"""
            <article class="pub-strip-card pub-item" data-category="{cat['category_key'].lower()}" data-title="{escaped_title_lower}" data-venue="{escaped_venue_lower}" data-year="{year}">
              <div class="pub-strip-main">
                <!-- Scholarly Citation & Narrative Content -->
                <div class="pub-strip-content">
                  <!-- Row 1: Quiet Academic Meta Kicker -->
                  <div class="pub-card-meta-kicker">
                    <span class="pub-kicker-year">{year}</span>
                    <span class="pub-kicker-sep">&bull;</span>
                    <span class="pub-kicker-venue">{escaped_venue}</span>
                    {featured_pill}
                  </div>

                  <!-- Row 2: Publication Title in Consistent Cinzel Roman Serif -->
                  <h3 class="pub-strip-title font-cinzel">{escaped_title}</h3>
                  
                  <!-- Row 3: Citation Authors & DOI -->
                  <div class="pub-strip-citation-line">
                    <span class="pub-citation-authors"><strong>Dr. Zaid Amin</strong> et al.</span>
                    {doi_link_html}
                    {isbn_tag_html}
                  </div>

                  <!-- Row 4: Abstract Excerpt -->
                  {f'<p class="pub-strip-excerpt">{excerpt}</p>' if excerpt else ''}
                </div>

                <!-- Right Refined Academic Actions -->
                <div class="pub-strip-actions">
                  {download_btn}
                  <button type="button" class="pub-academic-btn pub-btn-cite btn-bibtex-toggle" data-target="bib-{bibtex_id}">
                    <span class="pub-btn-icon-box"><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21c3 0 7-1 7-8V5c0-1.25-.75-2-2-2H4c-1.25 0-2 .75-2 2v6c0 7 4 8 7 8Z"></path><path d="M15 21c3 0 7-1 7-8V5c0-1.25-.75-2-2-2h-4c-1.25 0-2 .75-2 2v6c0 7 4 8 7 8Z"></path></svg></span>
                    <span>Cite / BibTeX</span>
                  </button>
                </div>
              </div>

              <!-- Collapsible BibTeX Drawer -->
              <div class="bibtex-box" id="bib-{bibtex_id}">
                <div class="bibtex-box-header">
                  <span class="bibtex-box-label">BibTeX Citation Entry</span>
                  <button type="button" class="bibtex-copy-btn" data-target="code-{bibtex_id}">Copy BibTeX</button>
                </div>
                <code id="code-{bibtex_id}">{pub['bibtex']}</code>
              </div>
            </article>
            """



        metrics_str = " &bull; ".join(cat["chips"])

        sections_html += f"""
        <section class="pub-gallery-section pub-pure-strip-section" id="{cat['id']}" data-category-section="{cat['category_key'].lower()}">
          <!-- Full-Width Pure Strip Header (Clean Institutional Academic Standard) -->
          <header class="pub-pure-section-header">
            <div class="pub-pure-header-info">
              <div class="pub-section-kicker-row">
                <span class="pub-section-kicker">{cat['badge']}</span>
                <span class="pub-section-kicker-dot">&bull;</span>
                <span class="pub-section-kicker-meta">{metrics_str}</span>
              </div>
              <h2 class="pub-pure-title font-cinzel">{cat['title']}</h2>
              <p class="pub-pure-desc">{cat['description']}</p>
            </div>
          </header>



          <!-- Pure Full-Width Horizontal Strip Cards Stack -->

          <div class="pub-pure-strip-list">

            {cards_html}

          </div>

        </section>

        """



    pub_counts = {
        "all": len(publications),
        "book chapter": sum(1 for p in publications if "book" in str(p.get("category", "")).lower()),
        "journal": sum(1 for p in publications if "journal" in str(p.get("category", "")).lower()),
        "conference": sum(1 for p in publications if "conference" in str(p.get("category", "")).lower()),
        "preprint": sum(1 for p in publications if "preprint" in str(p.get("category", "")).lower()),
    }
    pub_nav_bar_html = render_page_menu_bar("publications", counts=pub_counts)

    # Assemble complete page

    html_content = page_head + page_header + f"""

    <!-- Subpage Content: Research & Publication Gallery Engine -->

    <div class="subpage-container pub-gallery-container">

      <div class="pub-gallery-hero">

        <h1 class="pub-gallery-title">Research &amp; Publications</h1>

        <p class="pub-gallery-subtitle">

          {len(publications)} indexed works across Human-Computer Interaction, AI Governance, and Behavioral Computing.

        </p>

      </div>



      <!-- Sticky Controls & Category Nav Bar -->

      <div class="pub-controls-bar">

        <div class="pub-search-wrapper">

          <span class="pub-search-icon">{render_svg_icon("search")}</span>

          <input type="text" id="pub-search" class="pub-search-input" placeholder="Search by title, venue, year..." aria-label="Search all {len(publications)} publications by title, venue, year, or keyword">

        </div>



        {pub_nav_bar_html}

      </div>



      <div id="pub-count-indicator" style="display: none; margin: -10px 0 16px 4px; font-size: 0.80rem; color: var(--text-muted); font-weight: 600;">

        Showing all {len(publications)} publications across 4 dedicated galleries

      </div>



      <!-- 4 Gallery Sections -->

      <div class="pub-sections-wrapper">

        {sections_html}

      </div>

    </div>

    """ + get_page_footer()



    return html_content

# ==============================================================================

# 3. RESEARCH PILLARS (research.html)

# ==============================================================================

def generate_research_page():

    research = load_json("research.json")

    articles = load_visible_articles()



    html = get_html_head(get_page_browser_title("research", "Activity & Project | Dr. Zaid Amin | zaidamin.org"), "Scholarly activity, 80+ peer essays, research pillars, and funded grants authored and led by Dr. Zaid Amin.")

    html += get_page_header("research")



    # Categories for articles

    categories = {}

    for a in articles:

        cat = a.get("category", "Essays & Perspectives")

        categories[cat] = categories.get(cat, 0) + 1



    cat_pills_html = f'<button class="article-cat-btn active" data-category="all">All ({len(articles)})</button>'

    for cat, count in sorted(categories.items(), key=lambda x: x[1], reverse=True):

        cat_pills_html += f'<button class="article-cat-btn" data-category="{cat}">{cat} ({count})</button>'



    def clean_article_excerpt(raw_text, max_len=135):

        if not raw_text:

            return ""

        clean = re.sub(r'<[^>]+>', ' ', raw_text)

        clean = ' '.join(clean.split())

        if len(clean) > max_len:

            truncated = clean[:max_len]

            if ' ' in truncated:

                truncated = truncated.rsplit(' ', 1)[0]

            clean = truncated.rstrip(' ,;:.') + "..."

        return clean



    cards_html = ""

    import html as _html_mod

    for a in articles:

        cat = a.get("category", "Essays & Perspectives")

        read_time = a.get("reading_time", "3 min read")

        excerpt = clean_article_excerpt(a.get("excerpt", ""), max_len=135)

        slug = a.get("id", "")

        title = a.get("title", "")

        date = a.get("date", "")

        tags_str = ",".join(a.get("tags", [])).lower()

        img_url = resolve_optimal_image(a.get("image", "").strip() or "assets/images/thumb-research.jpg")

        is_spotlight = a.get("featured")

        spotlight_badge = '<span class="article-card-spotlight-pill">★ SPOTLIGHT</span>' if is_spotlight else ''

        card_spotlight_class = " article-card-spotlight" if is_spotlight else ""
        escaped_title = _html_mod.escape(title)

        # Primary tag selection for pill chip
        tags_list = a.get("tags", [])
        primary_tag = ""
        for t in tags_list:
            t_clean = t.strip()
            if 3 <= len(t_clean) <= 18 and not t_clean.lower().startswith("20"):
                primary_tag = t_clean
                break
        if not primary_tag and tags_list:
            first_t = tags_list[0].strip()
            if len(first_t) > 18:
                truncated = first_t[:17].rsplit(" ", 1)[0]
                primary_tag = truncated if truncated else first_t[:15]
            else:
                primary_tag = first_t
        if not primary_tag:
            primary_tag = "Scholarship"
        escaped_tag = _html_mod.escape(primary_tag)

        # Clean read time for pill chip
        clean_read_time = read_time.replace("min read", "Min Read").replace("min", "Min Read").strip()
        if not clean_read_time.endswith("Read"):
            clean_read_time += " Read"
        escaped_read_time = _html_mod.escape(clean_read_time)

        escaped_title_attr = _html_mod.escape(title, quote=True)
        escaped_title_data = _html_mod.escape(title.lower(), quote=True)
        escaped_tags_data = _html_mod.escape(tags_str, quote=True)

        cards_html += f'''
        <article class="article-card{card_spotlight_class}" data-category="{cat}" data-title="{escaped_title_data}" data-tags="{escaped_tags_data}">
          <!-- Small Thumbnail Frame (Golden Ratio Harmonic Proportion) -->
          <div class="article-card-thumb-wrap">
            <a href="/article/{slug}" class="article-card-thumb-link" aria-label="{escaped_title}">
              <img src="{img_url}" alt="{escaped_title}" class="article-card-thumb" loading="lazy" decoding="async" onerror="this.onerror=null; this.src=\'assets/images/thumb-research.jpg\';">
              <div class="article-card-thumb-overlay"></div>
            </a>
            {spotlight_badge}
          </div>

          <!-- Content Body (Gestalt Proximity) -->
          <div class="article-card-body">
            <div class="article-card-meta">
              <span class="article-card-date">{date}</span>
            </div>
            <h3 class="article-card-title font-cinzel">
              <a href="/article/{slug}">{title}</a>
            </h3>
            <p class="article-card-excerpt">{excerpt}</p>

            <!-- Capsule Chips & Actions Row (Gestalt Proximity & Golden Ratio Flow) -->
            <div class="article-chips-row">
              <span class="article-chip article-chip-tag" title="{escaped_tag}">{escaped_tag}</span>
              <span class="article-chip article-chip-time" title="{escaped_read_time}">{escaped_read_time}</span>
              <div class="article-card-actions-dock">
                <button type="button" class="article-card-action-btn article-card-bookmark-btn" data-slug="{slug}" onclick="toggleArticleBookmark(event, this)" aria-label="Bookmark article" title="Bookmark article" aria-pressed="false">
                  <svg class="card-action-svg card-bookmark-svg" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"></path></svg>
                </button>
                <button type="button" class="article-card-action-btn article-card-share-btn" data-slug="{slug}" data-title="{escaped_title_attr}" onclick="shareArticleLink(event, this)" aria-label="Share article" title="Share article">
                  <svg class="card-action-svg card-share-svg" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 9V5l11 7-11 7v-4.1c-5 0-8.5 1.6-11 5.1 1-5 4-10 11-11z"></path></svg>
                </button>
              </div>
            </div>
          </div>

          <!-- Elegant Read Essay Button (Golden Ratio Capsule Pill) -->
          <div class="article-card-action">
            <a href="/article/{slug}" class="article-card-btn font-cinzel">
              <span class="pub-btn-icon-box">
                <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"></path><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"></path></svg>
              </span>
              <span>Read Essay</span>
              <span class="pub-btn-arrow">&rarr;</span>
            </a>
          </div>
        </article>
        '''


    # Research Pillars HTML

    pillars_html = ""

    for pillar in research["pillars"]:

        topics = " ".join([f'<span class="pillar-topic-chip">{t}</span>' for t in pillar["key_topics"]])

        pillars_html += f"""

        <div class="pillar-card">

          <div class="pillar-eyebrow">RESEARCH DOMAIN</div>

          <h2 class="pillar-title">{pillar['title']}</h2>

          <p class="pillar-desc">

            {pillar['full_desc']}

          </p>



          <div class="pillar-topics-section">

            <div class="pillar-topics-heading">Key Technical Frontiers:</div>

            <div class="pillar-topics-wrap">

              {topics}

            </div>

          </div>



          <div class="pillar-grant-box">

            Grant Alignment: {pillar['grant_alignment']}

          </div>

        </div>

        """



    # Active Grant Themes

    grants_html = ""

    for grant in research.get("active_grant_themes", []):

        grants_html += f"""

        <div class="grant-theme-card">

          <div class="grant-card-header">

            <h3 class="grant-card-title">{grant['title']}</h3>

            <span class="grant-card-period">{grant['period']}</span>

          </div>

          <div class="grant-card-meta">{grant['role']} &bull; {grant['agency']}</div>

          <p class="grant-card-objective">{grant['objective']}</p>

        </div>

        """



    script_code = """

    <script>

    function switchActivityTab(tab) {
      var isArticles = tab === 'articles';
      var paneArt = document.getElementById('activity-pane-articles');
      var panePil = document.getElementById('activity-pane-pillars');
      if (paneArt) paneArt.style.display = isArticles ? 'block' : 'none';
      if (panePil) panePil.style.display = isArticles ? 'none' : 'block';
      var btnArt = document.getElementById('tab-btn-articles');
      var btnPil = document.getElementById('tab-btn-pillars');
      if (btnArt) btnArt.classList.toggle('active', isArticles);
      if (btnPil) btnPil.classList.toggle('active', !isArticles);
      if (history.replaceState) {
        history.replaceState(null, null, isArticles ? '#articles' : '#pillars');
      }
    }


    (function() {

      // Handle initial hash

      var hash = window.location.hash;

      if (hash === '#pillars' || hash === '#projects' || hash === '#grants') {

        switchActivityTab('pillars');

      } else {

        switchActivityTab('articles');

      }



      // Articles filter & search

      var searchInput = document.getElementById('article-search');

      var catButtons = document.querySelectorAll('.article-cat-btn');

      var cards = document.querySelectorAll('.article-card');

      var countDisplay = document.getElementById('article-count-display');

      var currentCategory = 'all';

      var currentSearch = '';



      function filterArticles() {

        var visibleCount = 0;

        cards.forEach(function(card) {

          var cardCat = card.getAttribute('data-category') || '';

          var cardTitle = card.getAttribute('data-title') || '';

          var cardTags = card.getAttribute('data-tags') || '';

          var catMatch = (currentCategory === 'all' || cardCat === currentCategory);

          var searchMatch = !currentSearch || cardTitle.includes(currentSearch) || cardTags.includes(currentSearch);

          if (catMatch && searchMatch) {

            card.classList.remove('is-hidden');

            card.style.removeProperty('display');

            visibleCount++;

          } else {

            card.classList.add('is-hidden');

            card.style.setProperty('display', 'none', 'important');

          }

        });

        if (countDisplay) {

          if (currentSearch || currentCategory !== 'all') {

            countDisplay.textContent = 'Showing ' + visibleCount + ' of ' + cards.length + ' essays';

          } else {

            countDisplay.textContent = 'Showing all ' + cards.length + ' essays';

          }

        }

        var emptyState = document.getElementById('articles-empty-state');

        if (emptyState) {

          if (visibleCount === 0) {

            emptyState.style.setProperty('display', 'block', 'important');

          } else {

            emptyState.style.setProperty('display', 'none', 'important');

          }

        }

      }



      if (searchInput) {

        searchInput.addEventListener('input', function(e) {

          currentSearch = e.target.value.toLowerCase().trim();

          filterArticles();

        });

      }


      catButtons.forEach(function(btn) {
        btn.addEventListener('click', function() {
          catButtons.forEach(function(b) { b.classList.remove('active'); });
          btn.classList.add('active');
          currentCategory = btn.getAttribute('data-category');
          filterArticles();
        });
      });
    })();

    // Micro-Toast Notification Utility
    function showShareToast(message) {
      var toast = document.getElementById('article-share-toast');
      if (!toast) {
        toast = document.createElement('div');
        toast.id = 'article-share-toast';
        toast.className = 'share-micro-toast';
        document.body.appendChild(toast);
      }
      toast.textContent = message || 'Link copied to clipboard!';
      toast.classList.add('show');
      clearTimeout(window.__shareToastTimer);
      window.__shareToastTimer = setTimeout(function() {
        toast.classList.remove('show');
      }, 2200);
    }

    // Interactive Article Share
    window.shareArticleLink = function(e, btn, optSlug, optTitle) {
      if (e) {
        e.preventDefault();
        e.stopPropagation();
      }
      var button = btn;
      if (!button && e && e.currentTarget) {
        button = e.currentTarget;
      }
      if (!button && e && e.target && e.target.closest) {
        button = e.target.closest('.article-card-share-btn');
      }
      var slug = optSlug || (button ? button.getAttribute('data-slug') : '') || '';
      var title = optTitle || (button ? button.getAttribute('data-title') : '') || 'Dr. Zaid Amin - Article';
      var url = window.location.origin + '/article/' + slug;

      if (navigator.share) {
        navigator.share({
          title: title,
          url: url
        }).catch(function(err) {
          // If aborted by user (cancelled share dialog), don't show fallback
          if (err && (err.name === 'AbortError' || err.code === 20)) {
            return;
          }
          // If native share failed for any other reason, fallback to clipboard
          copyToClipboardFallback(url, button);
        });
        return;
      }

      copyToClipboardFallback(url, button);
    };

    function copyToClipboardFallback(url, btn) {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(url).then(function() {
          if (btn) btn.classList.add('copied');
          showShareToast('Article link copied to clipboard!');
          if (btn) setTimeout(function() { btn.classList.remove('copied'); }, 1800);
        }).catch(function() {
          fallbackCopy(url, btn);
        });
      } else {
        fallbackCopy(url, btn);
      }
    }

    function fallbackCopy(text, btn) {
      var ta = document.createElement('textarea');
      ta.value = text;
      ta.style.position = 'fixed';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      try {
        document.execCommand('copy');
        if (btn) btn.classList.add('copied');
        showShareToast('Article link copied to clipboard!');
        if (btn) setTimeout(function() { btn.classList.remove('copied'); }, 1800);
      } catch(err) {
        showShareToast('URL: ' + text);
      }
      document.body.removeChild(ta);
    }

    // Interactive Article Bookmark Storage
    window.toggleArticleBookmark = function(e, btn, optSlug) {
      if (e) {
        e.preventDefault();
        e.stopPropagation();
      }
      var button = btn;
      if (!button && e && e.currentTarget) button = e.currentTarget;
      if (!button && e && e.target && e.target.closest) button = e.target.closest('.article-card-bookmark-btn');
      var slug = optSlug || (button ? button.getAttribute('data-slug') : '') || '';
      if (!slug) return;
      var isBookmarked = button ? button.classList.toggle('bookmarked') : false;
      var bookmarks = [];
      try {
        bookmarks = JSON.parse(localStorage.getItem('zaid_article_bookmarks') || '[]');
      } catch(err) { bookmarks = []; }

      if (isBookmarked) {
        if (bookmarks.indexOf(slug) === -1) bookmarks.push(slug);
        if (button) {
          button.setAttribute('aria-pressed', 'true');
          button.setAttribute('title', 'Remove bookmark');
        }
      } else {
        bookmarks = bookmarks.filter(function(s) { return s !== slug; });
        if (button) {
          button.setAttribute('aria-pressed', 'false');
          button.setAttribute('title', 'Bookmark article');
        }
      }
      try {
        localStorage.setItem('zaid_article_bookmarks', JSON.stringify(bookmarks));
      } catch(err) {}
    };

    // Restore saved bookmarks on page load
    (function() {
      try {
        var savedBookmarks = JSON.parse(localStorage.getItem('zaid_article_bookmarks') || '[]');
        if (Array.isArray(savedBookmarks)) {
          savedBookmarks.forEach(function(slug) {
            var btn = document.querySelector('.article-card-bookmark-btn[data-slug="' + slug + '"]');
            if (btn) {
              btn.classList.add('bookmarked');
              btn.setAttribute('aria-pressed', 'true');
              btn.setAttribute('title', 'Remove bookmark');
            }
          });
        }
      } catch(err) {}
    })();
    </script>
    """



    act_nav_bar_html = render_page_menu_bar("activity", counts={"articles": len(articles)})
    html += f"""

    <!-- Subpage Content: Activity & Project -->

    <div class="subpage-container activity-page-container">

      <!-- Subpage Content: Activity & Project (Golden Ratio Split Composition) -->

      <section class="activity-hero-section">

        <div class="activity-hero-content">

          <h1 class="activity-hero-title">Activity &amp; Project</h1>

          <p class="activity-hero-subtitle">

            80 scholarly essays, peer commentaries, core research pillars, and active funded grant themes.

          </p>

        </div>

        {act_nav_bar_html}

        <div class="activity-hero-search-dock">

          <div class="articles-search-wrap">

            <span class="articles-search-icon">

              <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>

            </span>

            <input type="text" id="article-search" class="article-search-input" placeholder="Search essays by keyword, topic, or title..." aria-label="Search across {len(articles)} scholarly essays by keyword, topic, or title" autocomplete="off">

          </div>

          <div id="article-count-display" class="article-count-indicator">

            Showing all {len(articles)} essays

          </div>

        </div>

      </section>



      <!-- PANE 1: Scholarly Articles & Essays -->

      <div id="activity-pane-articles">

        <div class="articles-controls">

          <nav class="articles-category-pills" aria-label="Article Categories">

            {cat_pills_html}

          </nav>

        </div>



        <div class="articles-grid" id="articles-grid">

          {cards_html}

          <div id="articles-empty-state" class="articles-empty-state" style="display: none; grid-column: 1 / -1; text-align: center; padding: 56px 20px; background: rgba(17, 23, 38, 0.4); border: 1px dashed rgba(148, 163, 184, 0.15); border-radius: 12px; margin-top: 12px;">

            <p style="font-family: var(--font-cinzel, 'Cinzel', serif); font-size: 1.05rem; color: #bae6fd; margin-bottom: 6px; letter-spacing: 0.04em;">No essays found</p>

            <p style="font-size: 0.85rem; color: #94a3b8; margin: 0;">Try adjusting your keyword or selecting another category filter.</p>

          </div>

        </div>

      </div>



      <!-- PANE 2: Research Pillars & Grants -->

      <div id="activity-pane-pillars" style="display: none;">

        <div style="display: flex; flex-direction: column; gap: 32px; margin-bottom: 40px;">

          {pillars_html}

        </div>



        <div style="margin-top: 48px; margin-bottom: 24px;">

          <h2 class="activity-section-title" style="margin-bottom: 16px;">Active &amp; Targeted Grant Themes</h2>

          <div style="display: flex; flex-direction: column; gap: 16px;">

            {grants_html}

          </div>

        </div>

      </div>



    </div>

    {script_code}

    """

    

    html += """

    <script>

      function filterDistinctions(btn, cat) {

        const dock = btn.parentElement;

        if (dock) {

          dock.querySelectorAll('.cv-distinction-filter-btn').forEach(b => b.classList.remove('active'));

          btn.classList.add('active');

        }

        const cards = document.querySelectorAll('.cv-distinction-card');

        cards.forEach(card => {

          const match = (cat === 'all' || card.getAttribute('data-category') === cat);

          if (match) {

            card.classList.remove('is-hidden');

            card.style.removeProperty('display');

          } else {

            card.classList.add('is-hidden');

            card.style.setProperty('display', 'none', 'important');

          }

        });

      }

    </script>

    """



    html += get_page_footer()

    return html





# ==============================================================================

# 4. POSTGRADUATE LAB & SUPERVISION (prospective-students.html)

# ==============================================================================



# ==============================================================================

# 5. MEDIA & TALKS (talks.html)

# ==============================================================================

def resolve_talkshow_video_urls(v):

    raw_url = (v.get("youtube_url") or v.get("youtube_id") or v.get("video_url") or v.get("url") or "").strip()

    yt_id = None

    if raw_url:

        import re

        if len(raw_url) == 11 and re.match(r'^[a-zA-Z0-9_-]{11}$', raw_url) and "drive" not in raw_url.lower():

            yt_id = raw_url

        else:

            m = re.search(r'(?:youtube\.com/(?:watch\?v=|embed/|v/)|youtu\.be/)([a-zA-Z0-9_-]{11})', raw_url)

            if m:

                yt_id = m.group(1)

                

    if yt_id:

        watch_url = f"https://www.youtube.com/watch?v={yt_id}"

        embed_url = f"https://www.youtube-nocookie.com/embed/{yt_id}?autoplay=1&rel=0&modestbranding=1&enablejsapi=1"

        return watch_url, embed_url, "youtube"

        

    import re

    drive_m = re.search(r'drive\.google\.com\/file\/d\/([a-zA-Z0-9_-]+)', raw_url)

    if drive_m:

        drive_id = drive_m.group(1)

        watch_url = f"https://drive.google.com/file/d/{drive_id}/view?usp=sharing"

        embed_url = f"https://drive.google.com/file/d/{drive_id}/preview"

        return watch_url, embed_url, "drive"

        

    return raw_url, v.get("embed_url", raw_url), "other"



def generate_talks_page():

    media_data = load_json("media_talks.json") if (DATA_DIR / "media_talks.json").exists() else {}

    talkshows = media_data.get("talkshows", [])

    keynotes = media_data.get("keynotes", [])

    opinions = media_data.get("opinions", [])



    page_head = get_html_head(

        get_page_browser_title("talks", "Media & Talks | Dr. Zaid Amin | zaidamin.org"),

        "Televised talkshows, international keynotes, visiting speaker discourses, and critical philosophical opinions by Dr. Zaid Amin."

    )

    page_header = get_page_header("talks")



    featured = talkshows[0] if talkshows else {

        "title": "LIVE Talk Show: E-Commerce Architecture & Digital Startup Ecosystems",

        "channel": "TVRI Network Broadcast",

        "category_tag": "Televised Talkshow",

        "date": "May 8, 2015",

        "duration": "28:40",

        "description": "Televised live expert discourse on modern e-commerce platform infrastructure, digital transformation for regional business ecosystems, and low-barrier digital architecture deployment.",

        "poster": "https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhW5JewkiMm4SgKuFID1hWK_h8DxdvBqabnZ-FUAzDd_1ekWJng90GKMs17scwnf1KDBCSP5HiJzzovOKkK15ruNYlO1EEWSZPRwKoKm_-SFKJZDinsmR9Dd2SWTPYFTnmliNw1GCSxNHs/s1600/IMG_20150508_152040.jpg",

        "video_url": "http://bit.ly/4n6pIBK"

    }



    # Render Category 1: Playlist items

    playlist_items_html = []

    for idx, v in enumerate(talkshows):

        is_active = "active" if idx == 0 else ""

        v_title = _html_mod.escape(v.get("title", ""))

        v_desc = _html_mod.escape(v.get("description", ""))

        v_channel = _html_mod.escape(v.get("channel", ""))

        v_tag = _html_mod.escape(v.get("category_tag", "Talkshow"))

        v_date = _html_mod.escape(v.get("date", ""))

        v_poster = _html_mod.escape(v.get("poster", ""))

        v_watch, v_embed_raw, v_type = resolve_talkshow_video_urls(v)

        v_url = _html_mod.escape(v_watch)

        v_embed = _html_mod.escape(v_embed_raw)

        v_duration = _html_mod.escape(v.get("duration", "20:00"))



        item_html = f"""

        <button class="video-playlist-item {is_active}" 

                data-index="{idx}"

                data-title="{v_title}"

                data-description="{v_desc}"

                data-channel="{v_channel}"

                data-category="{v_tag}"

                data-date="{v_date}"

                data-poster="{v_poster}"

                data-url="{v_url}"

                data-embed="{v_embed}"

                data-duration="{v_duration}"

                type="button"

                aria-label="Select {v_title}">

          <div class="video-item-thumb-box">

            <img src="{v_poster}" alt="{v_title}" class="video-item-thumb-img" loading="lazy" decoding="async" onerror="this.src='assets/images/spotlight-smart-cities.jpg'">

            <div class="video-item-thumb-yt-badge">

              <svg width="14" height="10" viewBox="0 0 68 48">

                <path d="M66.52,7.74c-0.78-2.93-2.49-5.41-5.42-6.19C55.79,.13,34,0,34,0S12.21,.13,6.9,1.55 C3.97,2.33,2.27,4.81,1.48,7.74C0.06,13.05,0,24,0,24s0.06,10.95,1.48,16.26c0.78,2.93,2.49,5.41,5.42,6.19 C12.21,47.87,34,48,34,48s21.79-0.13,27.1-1.55c2.93-0.78,4.64-3.26,5.42-6.19C67.94,34.95,68,24,68,24S67.94,13.05,66.52,7.74z" fill="#ff0000"/>

                <path d="M 45,24 27,14 27,34" fill="#ffffff"/>

              </svg>

            </div>

          </div>

          <div class="video-item-meta">

            <div class="video-item-channel">{v_channel}</div>

            <div class="video-item-desc">{v_title}</div>

          </div>

        </button>"""

        playlist_items_html.append(item_html)



    playlist_joined = "\n".join(playlist_items_html)
    total_episodes_count = f"{len(talkshows):02d}"

    # Reusable Icon library for top-right circular badge

    icon_map = {

        "podium": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" y1="19" x2="12" y2="22"/></svg>',

        "brain": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M12 2a9 9 0 0 1 9 9c0 3.6-2.1 6.7-5.2 8.1"/><path d="M12 22a9 9 0 0 1-9-9c0-3.6 2.1-6.7 5.2-8.1"/></svg>',

        "governance": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m16 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="m2 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="M7 21h10"/><path d="M12 3v18"/><path d="M3 7h2c2 0 5-1 7-2 2 1 5 2 7 2h2"/></svg>',

        "heritage": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21h18"/><path d="M5 21V7l7-4 7 4v14"/><path d="M9 10a3 3 0 0 1 6 0v11H9V10z"/></svg>',

        "creativity": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v4"/><path d="M12 18v4"/><path d="m4.93 4.93 2.83 2.83"/><path d="m16.24 16.24 2.83 2.83"/><path d="M2 12h4"/><path d="M18 12h4"/><path d="m4.93 19.07 2.83-2.83"/><path d="m16.24 7.76 2.83-2.83"/></svg>',

        "attention": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="4"/><line x1="21.17" y1="8" x2="12" y2="8"/><line x1="3.95" y1="6.06" x2="8.54" y2="14"/></svg>',

        "philosophy": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1-2.5-2.5Z"/><path d="M6 6h10"/><path d="M6 10h10"/></svg>',

        "trap": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="22" y1="12" x2="18" y2="12"/><line x1="6" y1="12" x2="2" y2="12"/><line x1="12" y1="6" x2="12" y2="2"/><line x1="12" y1="22" x2="12" y2="18"/></svg>',

        "quill": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m12 19 7-7 3 3-7 7-3-3z"/><path d="m18 13-1.5-7.5L2 2l3.5 14.5L13 18l5-5z"/><path d="m2 2 7.586 7.586"/><circle cx="11" cy="11" r="2"/></svg>'

    }



    # Render Category 2: Keynote Carousel Cards (Figure Reference)

    def check_is_poster_img(img_path):

        if not img_path:

            return False

        low = img_path.lower()

        if any(kw in low for kw in ["flyer", "poster", "whatsapp", "lecture", "seminar"]):

            return True

        try:

            import os

            from PIL import Image

            clean_path = img_path.split("?")[0].replace("/", os.sep)

            if os.path.exists(clean_path):

                with Image.open(clean_path) as im:

                    w, h = im.size

                    return h >= w * 0.9

        except Exception:

            pass

        return False



    keynotes_cards_html = []

    keynote_icons = ["podium", "brain", "governance", "heritage", "creativity", "attention"]

    for idx, k in enumerate(keynotes):

        k_title = _html_mod.escape(k.get("title", ""))

        k_venue = _html_mod.escape(k.get("venue", ""))

        k_abstract = _html_mod.escape(k.get("abstract", ""))

        k_url = _html_mod.escape(k.get("url", "#"))

        k_badge = _html_mod.escape(k.get("badge", f"0{idx+1} • Keynote"))
        k_year = _html_mod.escape(str(k.get("year", "")))
        k_year_chip = f'<span class="service-card-chip service-card-chip-year" title="{k_year}">{k_year}</span>' if k_year else ''
        k_img = k.get("image", "assets/images/spotlight-smart-cities.jpg")
        icon_svg = icon_map.get(keynote_icons[idx % len(keynote_icons)], icon_map["podium"])

        media_stage_html = f'''<div class="service-card-media-stage">
            <img src="{k_img}" alt="" class="service-card-bg-glow" aria-hidden="true" loading="lazy" decoding="async">
            <img src="{k_img}" alt="{k_title}" class="service-card-fg-poster" loading="lazy" decoding="async" onerror="this.src=\'assets/images/spotlight-smart-cities.jpg\'">
          </div>'''

        card_html = f"""
        <div class="service-portrait-card">
          {media_stage_html}

          <!-- Bottom Content: Venue, Title, Synopsis, Capsule Chips, Action Button -->
          <div class="service-card-bottom">
            <div class="service-card-venue">{k_venue}</div>
            <h3 class="service-card-title">{k_title}</h3>
            <p class="service-card-desc">{k_abstract}</p>

            <div class="service-card-chips-row">
              <span class="service-card-chip service-card-chip-tag" title="{k_badge}">{k_badge}</span>
              {k_year_chip}
            </div>

            <div class="service-card-action">
              <a href="{k_url}" {"target='_blank' rel='noopener'" if k_url.startswith("http") else ""} class="service-card-btn font-cinzel" title="Read Details: {k_title}">
                <span class="pub-btn-icon-box">
                  <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>
                </span>
                <span class="service-card-btn-label">READ MORE</span>
                <span class="pub-btn-arrow">&rarr;</span>
              </a>
            </div>
          </div>
        </div>"""

        keynotes_cards_html.append(card_html)



    keynotes_carousel_joined = "\n".join(keynotes_cards_html)



    # Render Category 3: Opinion Carousel Cards (Figure Reference)

    opinions_cards_html = []

    opinion_icons = ["philosophy", "trap", "attention", "heritage", "governance", "quill"]

    for idx, o in enumerate(opinions):

        o_title = _html_mod.escape(o.get("title", ""))

        o_pub = _html_mod.escape(o.get("publication", "Treatise Archive"))

        o_abstract = _html_mod.escape(o.get("abstract", ""))

        o_url = _html_mod.escape(o.get("url", "#"))

        o_badge = _html_mod.escape(o.get("badge", f"Essay 0{idx+1}"))
        o_year = _html_mod.escape(str(o.get("year", "")))
        o_year_chip = f'<span class="service-card-chip service-card-chip-year" title="{o_year}">{o_year}</span>' if o_year else ''
        o_img = o.get("image", "assets/images/spotlight-smart-cities.jpg")
        icon_svg = icon_map.get(opinion_icons[idx % len(opinion_icons)], icon_map["philosophy"])

        media_stage_html = f'''<div class="service-card-media-stage">
            <img src="{o_img}" alt="" class="service-card-bg-glow" aria-hidden="true" loading="lazy" decoding="async">
            <img src="{o_img}" alt="{o_title}" class="service-card-fg-poster" loading="lazy" decoding="async" onerror="this.src=\'assets/images/spotlight-smart-cities.jpg\'">
          </div>'''

        card_html = f"""
        <div class="service-portrait-card">
          {media_stage_html}

          <!-- Bottom Content: Title, Synopsis, Capsule Chips, Action Button -->
          <div class="service-card-bottom">
            <h3 class="service-card-title">{o_title}</h3>
            <p class="service-card-desc">{o_abstract}</p>

            <div class="service-card-chips-row">
              <span class="service-card-chip service-card-chip-tag" title="{o_badge}">{o_badge}</span>
              {o_year_chip}
            </div>

            <div class="service-card-action">
              <a href="{o_url}" {"target='_blank' rel='noopener'" if o_url.startswith("http") else ""} class="service-card-btn font-cinzel" title="Read Essay: {o_title}">
                <span class="pub-btn-icon-box">
                  <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19l7-7 3 3-7 7-3-3z"/><path d="M18 13l-1.5-7.5L2 2l3.5 14.5L13 18l5-5z"/><path d="M2 2l7.586 7.586"/><circle cx="11" cy="11" r="2"/></svg>
                </span>
                <span class="service-card-btn-label">READ ESSAY</span>
                <span class="pub-btn-arrow">&rarr;</span>
              </a>
            </div>
          </div>
        </div>"""

        opinions_cards_html.append(card_html)



    opinions_carousel_joined = "\n".join(opinions_cards_html)



    feat_watch, feat_embed, feat_type = resolve_talkshow_video_urls(featured)

    feat_title = _html_mod.escape(featured.get("title", ""))

    feat_desc = _html_mod.escape(featured.get("description", ""))

    feat_channel = _html_mod.escape(featured.get("channel", "Broadcast Archive"))

    feat_tag = _html_mod.escape(featured.get("category_tag", "Talkshow"))

    feat_date = _html_mod.escape(featured.get("date", "2015"))

    feat_poster = _html_mod.escape(featured.get("poster", ""))

    feat_url = _html_mod.escape(feat_watch)

    feat_duration = _html_mod.escape(featured.get("duration", "28:40"))



    js_controller = """



    <!-- Client-side Interactive Controller for Video Stage & Carousels -->



    <script>



      document.addEventListener("DOMContentLoaded", function () {



        // 1. Video Gallery Stage Interaction



        const stagePoster = document.getElementById("stage-poster-img");



        const stageTitle = document.getElementById("stage-title");



        const stageDesc = document.getElementById("stage-description");



        const stageNetworkTitle = document.getElementById("stage-network-title");



        const stageNetworkSub = document.getElementById("stage-network-sub");



        const stageDate = document.getElementById("stage-date");



        const stageBadge = document.getElementById("stage-badge");



        const stageWatchLink = document.getElementById("stage-watch-link");



        const stageDuration = document.getElementById("stage-duration");



        const stagePlayBtn = document.getElementById("stage-play-center");



        const playlistItems = document.querySelectorAll(".video-playlist-item");







        let activeIndex = 0;







        let isPlayerActive = false;



        const stageIframe = document.getElementById("stage-video-iframe");



        const stageCloseBtn = document.getElementById("stage-close-player");







        function startVideoPlayer(embedUrl) {



          if (!stageIframe || !embedUrl) return;



          let finalEmbed = embedUrl;



          const ytMatch = embedUrl.match(/(?:youtube[.]com\\/(?:watch[?]v=|embed\\/|v\\/)|youtu[.]be\\/)([a-zA-Z0-9_-]{11})/);



          if (ytMatch) {



            finalEmbed = `https://www.youtube-nocookie.com/embed/${ytMatch[1]}?autoplay=1&rel=0&modestbranding=1&enablejsapi=1`;



          }



          stageIframe.src = finalEmbed;



          stageIframe.classList.add("active");



          if (stageCloseBtn) stageCloseBtn.classList.add("active");



          isPlayerActive = true;



        }







        function closeVideoPlayer() {



          if (!stageIframe) return;



          stageIframe.src = "";



          stageIframe.classList.remove("active");



          if (stageCloseBtn) stageCloseBtn.classList.remove("active");



          isPlayerActive = false;



        }







        // Category 1: Talk Show Vertical Carousel Slider (Top-to-Down Auto-Advance)



        let playlistTimer = null;



        let isPlaylistHovered = false;



        const PLAYLIST_INTERVAL = 4800; // Calibrated 4.8s golden interval







        function updatePlaylistCounter(idx) {



          const counter = document.getElementById("video-playlist-counter");



          if (!counter) return;



          const currSpan = counter.querySelector(".counter-curr");



          if (currSpan) {



            currSpan.textContent = String(idx + 1).padStart(2, "0");



          }



        }







        function scrollPlaylistItemIntoView(item) {



          const stack = document.getElementById("video-playlist-stack");



          if (!stack || !item) return;



          const itemTop = item.offsetTop - stack.offsetTop;



          const targetScroll = Math.max(0, Math.min(



            stack.scrollHeight - stack.clientHeight,



            itemTop - (stack.clientHeight - item.offsetHeight) / 2



          ));



          stack.scrollTo({ top: targetScroll, behavior: "smooth" });



        }







        function activateVideo(index, playNow) {



          if (index < 0 || index >= playlistItems.length) return;



          activeIndex = index;







          // Soft luxury crossfade effect on stage



          const stageContent = document.querySelector(".video-stage-content");



          if (stageContent && stagePoster) {



            stageContent.classList.add("stage-fading");



            stagePoster.classList.add("stage-fading");



            setTimeout(function () {



              stageContent.classList.remove("stage-fading");



              stagePoster.classList.remove("stage-fading");



            }, 220);



          }







          playlistItems.forEach(function (item, i) {



            if (i === index) {



              item.classList.add("active");



              scrollPlaylistItemIntoView(item);



              updatePlaylistCounter(index);







              const d = item.dataset;



              if (stagePoster) stagePoster.src = d.poster;



              if (stageTitle) stageTitle.textContent = d.title;



              if (stageDesc) stageDesc.textContent = d.description;



              if (stageNetworkTitle) stageNetworkTitle.textContent = d.channel;



              if (stageNetworkSub) stageNetworkSub.textContent = d.category;



              if (stageDate) stageDate.textContent = d.date;



              if (stageBadge) stageBadge.textContent = d.category;



              if (stageWatchLink) stageWatchLink.href = d.url;



              if (stageDuration) {



                stageDuration.innerHTML = '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="vertical-align:-1px;"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg> ' + d.duration;



              }



              if (playNow || isPlayerActive) {



                startVideoPlayer(d.embed || d.url);



              }



            } else {



              item.classList.remove("active");



            }



          });



        }







        function slidePlaylistNext() {



          const nextIdx = (activeIndex + 1) % playlistItems.length;



          activateVideo(nextIdx);



        }







        function slidePlaylistPrev() {



          const prevIdx = (activeIndex - 1 + playlistItems.length) % playlistItems.length;



          activateVideo(prevIdx);



        }







        function startPlaylistTimer() {



          stopPlaylistTimer();



          playlistTimer = setInterval(function () {



            // Only auto-advance if not hovered, document visible, and NOT actively playing video



            if (!isPlaylistHovered && !document.hidden && !isPlayerActive) {



              slidePlaylistNext();



            }



          }, PLAYLIST_INTERVAL);



        }







        function stopPlaylistTimer() {



          if (playlistTimer) {



            clearInterval(playlistTimer);



            playlistTimer = null;



          }



        }







        function resetPlaylistTimer() {



          stopPlaylistTimer();



          startPlaylistTimer();



        }







        playlistItems.forEach(function (item, idx) {



          item.addEventListener("click", function (e) {



            e.preventDefault();



            activateVideo(idx);



            resetPlaylistTimer();



          });



        });







        const prevBtn = document.getElementById("video-prev-btn");



        const nextBtn = document.getElementById("video-next-btn");







        if (prevBtn) {



          prevBtn.addEventListener("click", function () {



            slidePlaylistPrev();



            resetPlaylistTimer();



          });



        }



        if (nextBtn) {



          nextBtn.addEventListener("click", function () {



            slidePlaylistNext();



            resetPlaylistTimer();



          });



        }







        // Pause on mouse hover (Figure-Ground Law: Focus on card interaction)



        const playlistElements = [



          document.getElementById("video-playlist-stack"),



          document.querySelector(".video-playlist-container"),



          document.getElementById("video-stage-frame")



        ].filter(Boolean);







        playlistElements.forEach(function (el) {



          el.addEventListener("mouseenter", function () {



            isPlaylistHovered = true;



            stopPlaylistTimer();



          });



          el.addEventListener("mouseleave", function () {



            isPlaylistHovered = false;



            startPlaylistTimer();



          });



        });







        // Touch gestures on mobile



        const playlistStack = document.getElementById("video-playlist-stack");



        if (playlistStack) {



          playlistStack.addEventListener("touchstart", function () {



            isPlaylistHovered = true;



            stopPlaylistTimer();



          }, { passive: true });



          playlistStack.addEventListener("touchend", function () {



            isPlaylistHovered = false;



            resetPlaylistTimer();



          }, { passive: true });



        }







        // Page visibility



        document.addEventListener("visibilitychange", function () {



          if (document.hidden) {



            stopPlaylistTimer();



          } else if (!isPlaylistHovered && !isPlayerActive) {



            startPlaylistTimer();



          }



        });







        // Initialize playlist counter and autoplay



        updatePlaylistCounter(0);



        startPlaylistTimer();







        if (stagePlayBtn) {



          stagePlayBtn.addEventListener("click", function () {



            const activeItem = playlistItems[activeIndex];



            if (activeItem) {



              const embed = activeItem.dataset.embed || activeItem.dataset.url;



              startVideoPlayer(embed);



            }



          });



        }







        if (stageCloseBtn) {



          stageCloseBtn.addEventListener("click", function (e) {



            e.stopPropagation();



            closeVideoPlayer();



          });



        }







        const shareBtn = document.getElementById("stage-share-btn");



        if (shareBtn) {



          shareBtn.addEventListener("click", function () {



            const activeItem = playlistItems[activeIndex];



            const url = activeItem && activeItem.dataset.url ? activeItem.dataset.url : window.location.href;



            if (navigator.clipboard) {



              navigator.clipboard.writeText(url).then(() => {



                const origTitle = shareBtn.getAttribute("title") || "Share Broadcast Link";



                shareBtn.setAttribute("title", "Link Copied!");



                shareBtn.classList.add("copied");



                setTimeout(() => {



                  shareBtn.setAttribute("title", origTitle);



                  shareBtn.classList.remove("copied");



                }, 2000);



              }).catch(() => {



                prompt("Copy video link:", url);



              });



            } else {



              prompt("Copy video link:", url);



            }



          });



        }







        // 2. Category 2 & 3 Smooth Auto-Advancing Carousel Controllers (Golden Ratio & Gestalt Harmonic Alignment)



        function setupCarousel(prevId, nextId, trackId, paginationId, intervalMs) {



          const pBtn = document.getElementById(prevId);



          const nBtn = document.getElementById(nextId);



          const track = document.getElementById(trackId);



          const pag = paginationId ? document.getElementById(paginationId) : null;



          if (!track) return;







          const cards = Array.from(track.querySelectorAll(".service-portrait-card"));



          if (cards.length === 0) return;







          const delay = intervalMs || 3800;



          let timer = null;



          let isHovered = false;



          let activeIndex = 0;







          // Render Gestalt Pagination Indicator Dots



          if (pag) {



            pag.innerHTML = "";



            cards.forEach(function (card, idx) {



              const dot = document.createElement("button");



              dot.className = "service-carousel-dot" + (idx === 0 ? " active" : "");



              dot.type = "button";



              dot.setAttribute("aria-label", "Go to slide " + (idx + 1));



              dot.addEventListener("click", function () {



                scrollToIndex(idx);



                resetTimer();



              });



              pag.appendChild(dot);



            });



          }







          function getShift() {



            const card = cards[0];



            return card ? card.offsetWidth + 20 : 375;



          }







          function updateActiveDot(idx) {



            if (!pag) return;



            const dots = pag.querySelectorAll(".service-carousel-dot");



            dots.forEach(function (d, i) {



              d.classList.toggle("active", i === idx);



            });



          }







          function scrollToIndex(idx) {



            if (idx < 0) idx = 0;



            if (idx >= cards.length) idx = cards.length - 1;



            const targetCard = cards[idx];



            if (targetCard) {



              const left = targetCard.offsetLeft - track.offsetLeft;



              track.scrollTo({ left: left, behavior: "smooth" });



              activeIndex = idx;



              updateActiveDot(activeIndex);



            }



          }







          function slideNext() {



            const shift = getShift();



            const maxScroll = track.scrollWidth - track.clientWidth;



            // When reaching or near the end, loop smoothly and elegantly back to the beginning



            if (track.scrollLeft >= maxScroll - 20) {



              track.scrollTo({ left: 0, behavior: "smooth" });



              activeIndex = 0;



              updateActiveDot(0);



            } else {



              track.scrollBy({ left: shift, behavior: "smooth" });



              activeIndex = Math.min(cards.length - 1, activeIndex + 1);



              updateActiveDot(activeIndex);



            }



          }







          function slidePrev() {



            const shift = getShift();



            // When at or near the start, loop smoothly to the end



            if (track.scrollLeft <= 20) {



              const maxScroll = track.scrollWidth - track.clientWidth;



              track.scrollTo({ left: maxScroll, behavior: "smooth" });



              activeIndex = cards.length - 1;



              updateActiveDot(activeIndex);



            } else {



              track.scrollBy({ left: -shift, behavior: "smooth" });



              activeIndex = Math.max(0, activeIndex - 1);



              updateActiveDot(activeIndex);



            }



          }







          if (nBtn) {



            nBtn.addEventListener("click", function () {



              slideNext();



              resetTimer();



            });



          }







          if (pBtn) {



            pBtn.addEventListener("click", function () {



              slidePrev();



              resetTimer();



            });



          }







          // Active indicator sync on scroll



          let scrollDebounce = null;



          track.addEventListener("scroll", function () {



            clearTimeout(scrollDebounce);



            scrollDebounce = setTimeout(function () {



              const trackLeft = track.scrollLeft;



              const shift = getShift();



              const currentIdx = Math.round(trackLeft / shift);



              const clamped = Math.max(0, Math.min(cards.length - 1, currentIdx));



              if (clamped !== activeIndex) {



                activeIndex = clamped;



                updateActiveDot(activeIndex);



              }



            }, 60);



          }, { passive: true });







          // Smooth Automatic Sliding Cycle (Cadence)



          function startTimer() {



            stopTimer();



            timer = setInterval(function () {



              if (!isHovered && !document.hidden) {



                slideNext();



              }



            }, delay);



          }







          function stopTimer() {



            if (timer) {



              clearInterval(timer);



              timer = null;



            }



          }







          function resetTimer() {



            stopTimer();



            startTimer();



          }







          // Pause on mouse hover (Figure-Ground Law: Focus on card interaction)



          const hoverElements = [track, pBtn, nBtn, pag].filter(Boolean);



          hoverElements.forEach(function (el) {



            el.addEventListener("mouseenter", function () {



              isHovered = true;



              stopTimer();



            });



            el.addEventListener("mouseleave", function () {



              isHovered = false;



              startTimer();



            });



          });







          // Pause on mobile touch interactions



          track.addEventListener("touchstart", function () {



            isHovered = true;



            stopTimer();



          }, { passive: true });



          track.addEventListener("touchend", function () {



            isHovered = false;



            resetTimer();



          }, { passive: true });







          // Visibility State Handler



          document.addEventListener("visibilitychange", function () {



            if (document.hidden) {



              stopTimer();



            } else if (!isHovered) {



              startTimer();



            }



          });







          startTimer();



        }







        setupCarousel("keynote-prev-btn", "keynote-next-btn", "keynote-track", "keynote-pagination", 3800);



        setupCarousel("opinion-prev-btn", "opinion-next-btn", "opinion-track", "opinion-pagination", 4200);







        // Automatically ensure any portrait/flyer image fits responsively with ambient glow



        document.querySelectorAll(".service-card-media-stage").forEach(function(stage) {



          const fg = stage.querySelector(".service-card-fg-poster, .service-card-bg-img");



          if (!fg) return;



          function autoFit() {



            if (fg.naturalHeight >= fg.naturalWidth * 0.9) {



              stage.classList.add("service-card-poster-mode");



              if (!stage.querySelector(".service-card-bg-glow")) {



                const glow = document.createElement("img");



                glow.src = fg.src;



                glow.className = "service-card-bg-glow";



                glow.setAttribute("aria-hidden", "true");



                stage.prepend(glow);



              }



              fg.className = "service-card-fg-poster";



            }



          }



          if (fg.complete && fg.naturalWidth > 0) autoFit();



          else fg.addEventListener("load", autoFit);



        });



      });



    </script>



    """



    talks_nav_bar_html = render_page_menu_bar("talks")
    body_html = f"""

    <main class="talks-page-container" id="main-content">



      <!-- Hero Header (Golden Ratio Split Composition) -->

      <section class="talks-hero-section">

        <div class="talks-hero-content">

          <h1 class="talks-hero-title">Media &amp; Talks</h1>

          <p class="talks-hero-subtitle">

            Televised broadcasts, keynote addresses, and critical philosophical treatises.

          </p>

        </div>

        {talks_nav_bar_html}

      </section>



      <!-- ====================================================================

           CATEGORY 1: TALKSHOW (VIDEO GALLERY)

           ==================================================================== -->

      <section class="talks-category-section" id="category-talkshow">

        <div class="talks-category-header">

          <div class="talks-category-title-group">

            <h2>Talk Show</h2>

          </div>



          <!-- Header Actions: Watch Broadcast & Share (Golden Ratio Composition Alignment) -->

          <div class="talks-header-actions">

            <a id="stage-watch-link" href="{feat_url}" target="_blank" rel="noopener" class="talks-watch-header-btn" title="Watch Broadcast on YouTube">

              <span class="talks-watch-icon-box">

                <svg width="11" height="11" viewBox="0 0 24 24" fill="currentColor"><polygon points="5 3 19 12 5 21 5 3"/></svg>

              </span>

              <span class="talks-watch-btn-text">Watch Broadcast</span>

              <span class="talks-watch-arrow">&nearr;</span>

            </a>

            <button class="talks-share-header-btn" id="stage-share-btn" title="Share Broadcast Link" type="button" aria-label="Share Broadcast Link">

              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><line x1="8.59" y1="13.51" x2="15.42" y2="17.49"/><line x1="15.41" y1="6.51" x2="8.59" y2="10.49"/></svg>

            </button>

          </div>

        </div>



        <div class="video-gallery-grid">

          

          <!-- Left: Active Cinema Stage (61.8% Golden Ratio) -->

          <div class="video-stage-frame" id="video-stage-frame">

            <div class="video-stage-poster-layer">

              <img id="stage-poster-img" src="{feat_poster}" alt="{feat_title}" class="video-stage-poster-img" loading="lazy" decoding="async" onerror="this.src='assets/images/spotlight-smart-cities.jpg'">

            </div>

            <div class="video-stage-gradient-top"></div>

            <div class="video-stage-gradient-bottom"></div>



            <!-- Embedded Video Iframe for Instant In-Page Playback -->

            <iframe id="stage-video-iframe" src="" title="{feat_title}" class="video-stage-iframe" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share; fullscreen" allowfullscreen></iframe>

            <button class="video-stage-close-player" id="stage-close-player" title="Close Video Player" type="button" aria-label="Close Video Player">

              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>

              <span>Close Player</span>

            </button>



            <!-- Top bar -->

            <div class="video-stage-top-meta">

              <img src="/assets/images/portraits/portrait-1.webp?v=5.1" alt="Dr. Zaid Amin" class="video-stage-avatar" loading="lazy" decoding="async" onerror="this.onerror=null; this.src='/assets/images/portraits/portrait-1.png?v=5.1';">

              <div>

                <div class="video-stage-network-title" id="stage-network-title">{feat_channel}</div>

                <div class="video-stage-network-sub" id="stage-network-sub">{feat_tag}</div>

              </div>

            </div>



            <!-- Center YouTube Big Play Button -->

            <button class="video-stage-play-center" id="stage-play-center" aria-label="Play Active Video" type="button">

              <svg viewBox="0 0 68 48" width="68" height="48">

                <path d="M66.52,7.74c-0.78-2.93-2.49-5.41-5.42-6.19C55.79,.13,34,0,34,0S12.21,.13,6.9,1.55 C3.97,2.33,2.27,4.81,1.48,7.74C0.06,13.05,0,24,0,24s0.06,10.95,1.48,16.26c0.78,2.93,2.49,5.41,5.42,6.19 C12.21,47.87,34,48,34,48s21.79-0.13,27.1-1.55c2.93-0.78,4.64-3.26,5.42-6.19C67.94,34.95,68,24,68,24S67.94,13.05,66.52,7.74z" fill="#ff0000"/>

                <path d="M 45,24 27,14 27,34" fill="#ffffff"/>

              </svg>

            </button>



            <!-- Bottom content on stage (Clean breathing room without overlay buttons) -->

            <div class="video-stage-content">

              <div class="video-stage-badge-row">
                <span class="video-stage-date" id="stage-date">{feat_date}</span>
                <span class="video-stage-duration-tag" id="stage-duration">
                  <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="vertical-align:-1px;"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>
                  <span>{feat_duration}</span>
                </span>
              </div>

              <h3 class="video-stage-title" id="stage-title">{feat_title}</h3>

              <p class="video-stage-description" id="stage-description">{feat_desc}</p>

            </div>

          </div>



          <!-- Right: Playlist Stack (38.2% Golden Ratio) -->
          <div class="video-playlist-container">
            <div class="video-playlist-stack" id="video-playlist-stack">
              {playlist_joined}
            </div>

            <!-- Bottom Navigation Arrows (Golden Ratio Harmonic Proportions - Vertical Playlist Navigation) -->
            <div class="video-playlist-footer">
              <div class="video-nav-arrows-group">
                <button class="video-nav-arrow-btn" id="video-prev-btn" title="Previous Video (Up)" type="button" aria-label="Previous Video (Up)">
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><polyline points="18 15 12 9 6 15"/></svg>
                </button>
                <button class="video-nav-arrow-btn" id="video-next-btn" title="Next Video (Down)" type="button" aria-label="Next Video (Down)">
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"/></svg>
                </button>
              </div>
            </div>
          </div>

        </div>

      </section>



      <!-- ====================================================================

           SPEAKING INVITATION BANNER (Top Block of User Reference Image)

           ==================================================================== -->

      <section class="talks-invite-banner" aria-label="Keynote Speaking Invitation">

        <div class="talks-invite-img-col">

          <div class="talks-invite-img-frame">

            <img src="/assets/images/portraits/portrait-1.webp?v=5.1" alt="Dr. Zaid Amin" loading="lazy" decoding="async" onerror="this.onerror=null; this.src='/assets/images/portraits/portrait-1.png?v=5.1';">

          </div>



        </div>



        <div class="talks-invite-content">

          <p class="talks-invite-p">

            Dr. Zaid Amin is available for international academic keynotes, conference plenary talks, institutional research workshops, and expert panel discussions on Human-Computer Interaction, AI Governance, Cognitive Attention Systems, and Digital Ethics.

          </p>

          <div class="talks-invite-actions">

            <a href="mailto:zaid.amin@newinti.edu.my" class="talks-invite-btn-primary" title="Inquire for Keynote Speaking">

              <span class="talks-invite-icon-box talks-icon-gold">

                <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" y1="19" x2="12" y2="22"/></svg>

              </span>

              <span class="talks-invite-btn-text">INVITE FOR KEYNOTE</span>

              <span class="talks-invite-arrow">&nearr;</span>

            </a>

            <a href="/cv" class="talks-invite-link-sec" title="View Academic Curriculum Vitae">

              <span class="talks-invite-icon-box talks-icon-outline">

                <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/></svg>

              </span>

              <span class="talks-invite-btn-text">VIEW ACADEMIC CV</span>

              <span class="talks-invite-arrow">&nearr;</span>

            </a>

          </div>

        </div>

      </section>



      <!-- ====================================================================

           CATEGORY 2: KEYNOTE, GUEST AND VISITING SPEAKER (Figure Reference)

           ==================================================================== -->

      <section class="talks-category-section" id="category-keynotes">

        <div class="service-carousel-header">

          <div class="service-header-left">

            <h2 class="service-heading">Global <em>Keynotes</em> &amp; Visiting Orations</h2>

          </div>

          

          <div class="service-header-right">

            <p class="service-subtext">Delivering international plenary keynotes, visiting research lectures, and academic symposia across institutions.</p>

            <div class="service-arrow-nav">

              <button class="service-arrow-btn" id="keynote-prev-btn" title="Previous Keynote" type="button" aria-label="Previous Keynotes">

                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><polyline points="15 18 9 12 15 6"/></svg>

              </button>

              <button class="service-arrow-btn" id="keynote-next-btn" title="Next Keynote" type="button" aria-label="Next Keynotes">

                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><polyline points="9 18 15 12 9 6"/></svg>

              </button>

            </div>

          </div>

        </div>



        <div class="service-carousel-track" id="keynote-track">

          {keynotes_carousel_joined}

        </div>

        <div class="service-carousel-pagination" id="keynote-pagination" aria-label="Keynote slide indicators"></div>

      </section>



      <!-- ====================================================================

           CATEGORY 3: OPINION (Figure Reference)

           ==================================================================== -->

      <section class="talks-category-section" id="category-opinion" style="margin-bottom: 0; padding-bottom: 0;">

        <div class="service-carousel-header">

          <div class="service-header-left">

            <h2 class="service-heading">Philosophical <em>Treatises</em> &amp; Critical Inquiries</h2>

          </div>

          

          <div class="service-header-right">

            <p class="service-subtext">Critical public commentaries, epistemic investigations, and philosophical critiques on AI ethics and cognitive sovereignty.</p>

            <div class="service-arrow-nav">

              <button class="service-arrow-btn" id="opinion-prev-btn" title="Previous Opinion" type="button" aria-label="Previous Opinions">

                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><polyline points="15 18 9 12 15 6"/></svg>

              </button>

              <button class="service-arrow-btn" id="opinion-next-btn" title="Next Opinion" type="button" aria-label="Next Opinions">

                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><polyline points="9 18 15 12 9 6"/></svg>

              </button>

            </div>

          </div>

        </div>



        <div class="service-carousel-track" id="opinion-track">

          {opinions_carousel_joined}

        </div>

        <div class="service-carousel-pagination" id="opinion-pagination" aria-label="Opinion slide indicators"></div>

      </section>



    </main>

    """



    return page_head + page_header + body_html + js_controller + get_page_footer()





def generate_supervision_page():

    supervision = load_json("supervision.json")



    html = get_html_head("Postgraduate Lab & Supervision | Dr. Zaid Amin | zaidamin.org", supervision["statement"])

    html += get_page_header("supervision")



    sup_nav_bar_html = render_page_menu_bar("supervision")
    html += f"""

    <!-- Subpage Content: Mentorship & Supervision -->

    <div class="subpage-container">

      <div style="margin-bottom: 32px;">

        <h1 class="subpage-hero-title font-cinzel">{supervision['heading']}</h1>

        <p class="subpage-hero-subtitle">

          {supervision['statement']}

        </p>

      </div>



      {sup_nav_bar_html}
      <div id="open-directions" style="margin-bottom: 40px;">

        <h2 class="font-cinzel" style="font-size: 1.52rem; font-weight: 700; letter-spacing: 0.025em; margin-bottom: 20px; color: #ffffff;">Open Supervised Research Directions</h2>

        <div style="display: flex; flex-direction: column; gap: 20px;">

    """

    for t in supervision["open_topics"]:

        pills = " ".join([f'<span class="supervision-pill">{d}</span>' for d in t["degree_levels"]])

        html += f"""

          <div class="supervision-direction-card">

            <div>{pills}</div>

            <h3 class="supervision-direction-title">{t['title']}</h3>

            <p class="supervision-direction-desc">{t['description']}</p>

            <div class="supervision-prereq"><strong>Prerequisites:</strong> {t['skills_required']}</div>

          </div>

        """

    html += f"""

        </div>

      </div>



      <div id="inquiry-form" class="supervision-inquiry-panel">

        <h2 class="supervision-inquiry-title font-cinzel">How to Submit an Inquiry for Supervision</h2>

        <ol class="supervision-inquiry-list">

          <li>Review my recent publications on Attention-Based Design (IEEE Access) or Agentic AI Governance (Smart Cities 2026).</li>

          <li>Prepare your Academic CV, transcripts, and a 1-page Research Proposal outlining your core problem.</li>

          <li>Email your materials to <a href="mailto:zaid.amin@newinti.edu.my" class="supervision-inquiry-link">zaid.amin@newinti.edu.my</a> with the subject: <code>[Prospective Postgraduate] - [Your Name] - [Ph.D./Master]</code>.</li>

        </ol>

      </div>

    </div>

    """

    

    html += """

    <script>

      function filterDistinctions(btn, cat) {

        const dock = btn.parentElement;

        if (dock) {

          dock.querySelectorAll('.cv-distinction-filter-btn').forEach(b => b.classList.remove('active'));

          btn.classList.add('active');

        }

        const cards = document.querySelectorAll('.cv-distinction-card');

        cards.forEach(card => {

          const match = (cat === 'all' || card.getAttribute('data-category') === cat);

          if (match) {

            card.classList.remove('is-hidden');

            card.style.removeProperty('display');

          } else {

            card.classList.add('is-hidden');

            card.style.setProperty('display', 'none', 'important');

          }

        });

      }

    </script>

    """



    html += get_page_footer()

    return html



# ==============================================================================

# 5. CURRICULUM VITAE (cv.html)

# ==============================================================================



def get_distinction_meta(item):

    badge = (item.get('badge') or '').lower()

    cat = (item.get('category') or '').lower()

    title = (item.get('title') or '').lower()



    if any(k in badge or k in cat or k in title for k in ['grant', 'bima', 'gpk', 'kemenristekdikti']):

        return "cyan", "grants", "Competitive Research Grant"

    elif any(k in badge or k in cat or k in title for k in ['chairman', 'examiner', 'fellow', 'scholarship', 'apac', 'leadership', 'governance']):

        return "indigo", "governance", "Governance & Fellowship"

    else:

        return "gold", "awards", "Honors & Prestigious Award"



def get_distinction_emblem(theme):

    if theme == "gold":

        return '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"></path><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"></path><path d="M4 22h16"></path><path d="M10 14.66V17c0 .55-.45 1-1 1H7v4h10v-4h-2c-.55 0-1-.45-1-1v-2.34"></path><path d="M6 4h12v7a6 6 0 0 1-12 0V4z"></path></svg>'

    elif theme == "cyan":

        return '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="3" y1="21" x2="21" y2="21"></line><line x1="9" y1="8" x2="15" y2="8"></line><line x1="12" y1="3" x2="12" y2="8"></line><path d="M4 21V10a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v11"></path><path d="M9 21v-4a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v4"></path></svg>'

    else:

        return '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><path d="m4.93 4.93 4.24 4.24"></path><path d="m14.83 9.17 4.24-4.24"></path><path d="m14.83 14.83 4.24 4.24"></path><path d="m9.17 14.83-4.24 4.24"></path><circle cx="12" cy="12" r="4"></circle></svg>'



def render_cv_strip_card(
    idx,
    cat_pill,
    year_pill,
    venue_chip,
    title,
    venue_name,
    sub_extra="",
    excerpt="",
    verification_url="",
    secondary_btn_label="",
    secondary_btn_url="",
    featured_pill="",
    media_html="",
    extra_classes="",
    data_attrs="",
    cat_theme="cyan",
    show_verification_btn=False
):
    # Secondary Action Pill
    if secondary_btn_label and secondary_btn_url:
        is_mailto = secondary_btn_url.startswith("mailto:")
        is_ext = secondary_btn_url.startswith("http")
        sec_target = ' target="_blank" rel="noopener"' if is_ext else ''

        secondary_btn = f'''<a href="{secondary_btn_url}"{sec_target} class="cv-entry-action-btn" title="{secondary_btn_label}">
          <span>{secondary_btn_label}</span>
          <span class="cv-action-arrow">&nearr;</span>
        </a>'''
    else:
        secondary_btn = ""

    clean_t = clean_academic_title(title) if title else ""
    card_cls = f"cv-entry-item cv-distinction-card {extra_classes}".strip()
    data_attr_str = f" {data_attrs}" if data_attrs else ""

    # Clean sub_extra if redundant with cat_pill
    clean_sub = sub_extra.strip() if sub_extra else ""
    if clean_sub.upper() == str(cat_pill).upper():
        clean_sub = ""

    spotlight_tag = f'<span class="cv-spotlight-pip">★ Spotlight</span>' if featured_pill else ''

    # Row 1: Kicker / Meta Ribbon: Year • Badge • Venue Chip
    kicker_parts = []
    if year_pill:
        kicker_parts.append(f'<span class="cv-card-year">{year_pill}</span>')
    if cat_pill:
        kicker_parts.append(f'<span class="cv-card-badge cat-{cat_theme}">{cat_pill}</span>')
    if venue_chip:
        kicker_parts.append(f'<span class="cv-card-chip">{venue_chip}</span>')

    kicker_dots = ' <span class="cv-card-dot">&bull;</span> '.join(kicker_parts)
    kicker_html = f"""<div class="cv-card-kicker">
      <div class="cv-card-kicker-left">{kicker_dots}</div>
      {spotlight_tag}
    </div>""" if kicker_parts else ""

    # Row 3: Organization & Scope Subline: Venue Name • Category / Sub-extra
    sub_parts = []
    org_text = venue_name if venue_name else venue_chip
    if org_text:
        sub_parts.append(f'<span class="cv-card-org">{org_text}</span>')
    if clean_sub:
        sub_parts.append(f'<span class="cv-card-scope">{clean_sub}</span>')

    sub_line_inner = ' <span class="cv-card-dot">&bull;</span> '.join(sub_parts)
    sub_line_html = f"""<div class="cv-card-subline">
      <div class="cv-card-subline-left">{sub_line_inner}</div>
      {f'<div class="cv-card-subline-right">{secondary_btn}</div>' if secondary_btn else ''}
    </div>""" if sub_parts else ""

    return f"""
        <article class="{card_cls}"{data_attr_str}>
          <!-- Row 1: Kicker Ribbon (Year • Badge • Chip) -->
          {kicker_html}

          <!-- Row 2: Title in Cinzel Roman Serif (Gold on Hover) -->
          <h3 class="cv-entry-title font-cinzel">{clean_t}</h3>

          <!-- Row 3: Organization & Category Subline in Cormorant Italic -->
          {sub_line_html}

          <!-- Optional Media -->
          {media_html}

          <!-- Row 4: Narrative / Excerpt Details (Golden Ratio Leading) -->
          {f'<p class="cv-entry-details">{excerpt}</p>' if excerpt else ''}
        </article>
    """



def generate_cv_page():

    cv = load_json("cv_data.json")

    exec_prof = cv["executive_profile"]

    publications = load_json("publications.json")



    photo_src = exec_prof.get("photo") or "/assets/images/portraits/portrait-1.webp"
    if photo_src.startswith("assets/"):
        photo_src = "/" + photo_src

    photo_kicker = exec_prof.get("kicker") or "Ph.D. • UKM 2024"

    raw_cv_url = exec_prof.get("cv_pdf_url", "")

    if raw_cv_url is None:

        raw_cv_url = ""

    raw_cv_url_str = str(raw_cv_url).strip()



    # Detect if download is explicitly disabled

    is_cv_download_disabled = raw_cv_url_str in ["#", "", "disabled", "none", "javascript:void(0)"]

    cv_pdf_url = raw_cv_url_str if not is_cv_download_disabled else "#"

    edition_label = exec_prof.get("edition_label") or "July 2026 Academic Edition • 1.1 MB"



    orcid_data = exec_prof.get('researcher_ids', {}).get('orcid', {})

    orcid_id = orcid_data.get('id', '0000-0001-5223-3058') if isinstance(orcid_data, dict) else str(orcid_data)

    orcid_url = orcid_data.get('url', f'https://orcid.org/{orcid_id}') if isinstance(orcid_data, dict) else f'https://orcid.org/{orcid_id}'



    scopus_data = exec_prof.get('researcher_ids', {}).get('scopus', {})

    scopus_id = scopus_data.get('id', '57221839785') if isinstance(scopus_data, dict) else str(scopus_data)

    scopus_url = scopus_data.get('url', f'https://www.scopus.com/authid/detail.uri?authorId={scopus_id}') if isinstance(scopus_data, dict) else f'https://www.scopus.com/authid/detail.uri?authorId={scopus_id}'



    wos_data = exec_prof.get('researcher_ids', {}).get('wos', {})

    wos_id = wos_data.get('id', '2411586') if isinstance(wos_data, dict) else str(wos_data)

    wos_url = wos_data.get('url', f'https://www.webofscience.com/wos/author/record/{wos_id}') if isinstance(wos_data, dict) else f'https://www.webofscience.com/wos/author/record/{wos_id}'



    scholar_data = exec_prof.get('researcher_ids', {}).get('scholar', {})

    scholar_url = scholar_data.get('url', 'https://scholar.google.com/citations?user=aWTSEXwAAAAJ&hl=id') if isinstance(scholar_data, dict) else str(scholar_data)



    permit_data = exec_prof.get('official_docs', {}).get('teaching_permit', {})

    permit_url = permit_data.get('url', 'https://tinyurl.com/5n7yjtht') if isinstance(permit_data, dict) else str(permit_data)



    mqa_data = exec_prof.get('official_docs', {}).get('mqa_cv', {})

    mqa_url = mqa_data.get('url', 'https://tinyurl.com/4ehzmxyn') if isinstance(mqa_data, dict) else str(mqa_data)



    portfolio_data = exec_prof.get('official_docs', {}).get('teaching_portfolio', {})

    portfolio_url = portfolio_data.get('url', 'https://tinyurl.com/yjd89mcj') if isinstance(portfolio_data, dict) else str(portfolio_data)



    html = get_html_head(

        get_page_browser_title("cv", "Achievement & Curriculum Vitae | Dr. Zaid Amin | zaidamin.org"),

        "Official Curriculum Vitae and Achievements of Dr. Zaid Amin, Senior Lecturer & QS Deputy Director at INTI International University, Ph.D. from UKM (Tesis Cemerlang & GOT)."

    )

    html += get_page_header("cv")



    if is_cv_download_disabled:

        contact_email = exec_prof.get("contact", {}).get("email", "zaid.amin@newinti.edu.my")

        cv_download_btn_html = f'''<a href="mailto:{contact_email}?subject=Official%20CV%20Request%20-%20Dr.%20Zaid%20Amin" class="cv-round-btn-download cv-btn-disabled" title="Direct PDF download is currently disabled. Click to request verified CV via email.">

                  <span class="cv-round-icon-wrap">

                    <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">

                      <rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect>

                      <path d="M7 11V7a5 5 0 0 1 10 0v4"></path>

                    </svg>

                  </span>

                  <span class="cv-round-labels">

                    <span class="cv-round-kicker">OFFICIAL VERIFIED CV</span>

                    <span class="cv-round-title">Available on Request</span>

                  </span>

                </a>'''

    else:

        cv_download_btn_html = f'''<a href="{cv_pdf_url}" download="Dr_Zaid_Amin_Curriculum_Vitae_July_2026.pdf" target="_blank" rel="noopener" class="cv-round-btn-download" title="Download Verified Academic CV">

                  <span class="cv-round-icon-wrap">

                    <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">

                      <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path>

                      <polyline points="7 10 12 15 17 10"></polyline>

                      <line x1="12" y1="15" x2="12" y2="3"></line>

                    </svg>

                  </span>

                  <span class="cv-round-labels">

                    <span class="cv-round-kicker">OFFICIAL VERIFIED CV</span>

                    <span class="cv-round-title">Download CV (PDF)</span>

                  </span>

                </a>'''



    html += f"""

    <!-- Subpage Content: Achievement & Curriculum Vitae (July 2026 Official Resume) -->

    <div class="cv-page-container">

      

      <!-- Executive Hero Profile Card (Golden Ratio Composition with Left Portrait & Right Download Cluster) -->

      <section class="cv-hero-card">

        <div class="cv-hero-top">

          <!-- LEFT: Official Academic Portrait Frame -->

          <div class="cv-portrait-col">

            <div class="cv-portrait-frame">

              <picture>

                <source srcset="{photo_src}?v=5.1" type="image/webp">

                <img src="{photo_src.replace('.webp', '.png')}?v=5.1" alt="{exec_prof['name']}" class="cv-portrait-img" width="144" height="174" loading="eager" fetchpriority="high" decoding="sync" onerror="this.onerror=null; this.src='/assets/images/portraits/portrait-1.png?v=5.1';">

              </picture>

              
            </div>

          </div>



          <!-- CENTER / MAIN: Academic Credentials & Details -->

          <div class="cv-hero-main-block">

            <div class="cv-hero-header-row">

              <div class="cv-hero-headings">

                <h1 class="cv-hero-name font-cinzel">{exec_prof['name']}</h1>

                <div class="cv-hero-role font-cinzel">

                  {exec_prof['role_title']}

                </div>

                <div class="cv-hero-affiliation">

                  {exec_prof['institution']}

                </div>

              </div>



              <!-- RIGHT: Rounded Rectangle ("round tangle") Download & Print Cluster -->

              <div class="cv-hero-cta-cluster">

                <!-- Primary Download Button (Rounded Rectangle / Capsule) -->

                {cv_download_btn_html}



                <!-- Secondary Action: Download ATS Word (.docx) Document -->

                <a href="/assets/docs/dr-zaid-amin-cv-ats.docx" download="Dr_Zaid_Amin_CV_ATS.docx" class="cv-round-btn-secondary cv-round-btn-word" title="Download clean ATS-friendly Microsoft Word (.docx) document">

                  <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">

                    <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>

                    <polyline points="14 2 14 8 20 8"></polyline>

                    <line x1="16" y1="13" x2="8" y2="13"></line>

                    <line x1="16" y1="17" x2="8" y2="17"></line>

                    <polyline points="10 9 9 9 8 9"></polyline>

                  </svg>

                  <span>DOWNLOAD ATS WORD (.DOCX)</span>

                </a>



                <!-- Status Verification Label (Centered on Vertical Axis) -->

                <div class="cv-edition-tag">

                  <span>{edition_label}</span>

                </div>

              </div>

            </div>



            <div class="cv-hero-distinctions">
              <span class="cv-distinction-badge" title="Doctoral Distinction (Universiti Kebangsaan Malaysia)">
                <span class="cv-distinction-pip cv-pip-gold"></span>
                <span>Ph.D. in Computer Science (UKM) &bull; Tesis Cemerlang &amp; GOT</span>
              </span>
              <span class="cv-distinction-badge" title="Global Panduit-Cisco Scholar">
                <span class="cv-distinction-pip cv-pip-gold"></span>
                <span>Global Cisco Scholar (Top 40 Worldwide)</span>
              </span>
              <span class="cv-distinction-badge" title="Peer Reviewer for Top-Tier Scopus/WoS Q1 Venues">
                <span class="cv-distinction-pip cv-pip-gold"></span>
                <span>Active Q1 Journal Reviewer</span>
              </span>
            </div>

          </div>

        </div>



        <div class="cv-hero-summary">

          {exec_prof['summary']}

        </div>



        <!-- Two-Tier Harmonious Sub-Layer Dock (Gestalt Common Region & Reduced Visual Noise) -->

        <div class="cv-hero-sublayer">

          <!-- Tier 1: Scholarly & Citation Identifiers -->

          <div class="cv-sublayer-row">

            <div class="cv-sublayer-kicker">

              <span>RESEARCH INDICES</span>

            </div>

            <div class="cv-sublayer-pills">

              <a href="{orcid_url}" target="_blank" rel="noopener" class="cv-sublayer-pill" title="ORCID Verified Record: {orcid_id}">

                {render_svg_icon('orcid')} <span><span class="cv-sublayer-dim">ORCID:</span> <strong class="cv-sublayer-val">{orcid_id}</strong></span>

              </a>

              <a href="{scopus_url}" target="_blank" rel="noopener" class="cv-sublayer-pill" title="Scopus Author Profile: {scopus_id}">

                {render_svg_icon('external')} <span><span class="cv-sublayer-dim">Scopus:</span> <strong class="cv-sublayer-val">{scopus_id}</strong></span>

              </a>

              <a href="{wos_url}" target="_blank" rel="noopener" class="cv-sublayer-pill" title="Web of Science Profile: {wos_id}">

                {render_svg_icon('external')} <span><span class="cv-sublayer-dim">WoS:</span> <strong class="cv-sublayer-val">{wos_id}</strong></span>

              </a>

              <a href="{scholar_url}" target="_blank" rel="noopener" class="cv-sublayer-pill" title="Google Scholar Verified Citation Profile">

                {render_svg_icon('scholar')} <span>Google Scholar</span>

              </a>

            </div>

          </div>



          <div class="cv-sublayer-separator"></div>



          <!-- Tier 2: Institutional & Official Accreditation -->

          <div class="cv-sublayer-row">

            <div class="cv-sublayer-kicker">

              <span>ACCREDITATION</span>

            </div>

            <div class="cv-sublayer-pills">

              <a href="mailto:{exec_prof['contact']['email']}" class="cv-sublayer-pill" title="Official Institutional Academic Email">

                {render_svg_icon('email')} <span>{exec_prof['contact']['email']}</span>

              </a>

              <a href="{permit_url}" target="_blank" rel="noopener" class="cv-sublayer-pill" title="Higher Education Teaching Permit (Ministry of Higher Education)">

                {render_svg_icon('external')} <span>Teaching Permit</span>

              </a>

              <a href="{mqa_url}" target="_blank" rel="noopener" class="cv-sublayer-pill" title="MQA CV for Higher Education Accreditation">

                {render_svg_icon('external')} <span>MQA Official CV</span>

              </a>

              <a href="{portfolio_url}" target="_blank" rel="noopener" class="cv-sublayer-pill" title="Teaching, Supervision & Examination Portfolio">

                {render_svg_icon('external')} <span>Teaching Portfolio</span>

              </a>

            </div>

          </div>

        </div>

      </section>



      <!-- Golden Ratio Quick-Jump Navigation Bar (TOC) -->

      {render_page_menu_bar("cv")}



      <!-- SECTION 1: PRESTIGIOUS HONORS, AWARDS & RESEARCH GRANTS (ATS-FRIENDLY LINEAR ARCHITECTURE) -->

      <section id="honors" class="cv-section cv-honors-section">

        <div id="achievements"></div>

        <div class="cv-section-title-wrap">

          <h2 class="cv-section-title">Prestigious Honors, Awards &amp; Research Grants</h2>

          <span class="cv-section-count">{len(cv['achievements_and_grants'])} Distinctions</span>

        </div>

        <div class="cv-timeline-sheet">
    """



    for idx, item in enumerate(cv['achievements_and_grants'], 1):

        theme, cat_group, cat_label = get_distinction_meta(item)

        is_spotlight = item.get('featured')

        highlight_cls = "is-highlight is-spotlight" if is_spotlight else ("is-highlight" if item.get('highlight') else "")

        spotlight_badge = '<span class="pub-strip-featured-pill">★ SPOTLIGHT</span>' if is_spotlight else ""

        

        org_name = item['organization']

        venue_short = org_name.split(',')[0].strip()

        if 'kemendikbudristek' in org_name.lower():

            venue_short = 'Kemendikbudristek'

        elif 'kemristekdikti' in org_name.lower():

            venue_short = 'Kemenristekdikti'

        elif 'visual informatics' in org_name.lower():

            venue_short = 'Institute of Visual Informatics (IVI)'

        elif 'palcomtech' in org_name.lower():

            venue_short = 'PalComTech Institute'

        elif 'cisco learning' in org_name.lower():

            venue_short = 'Cisco Learning Institute'



        img_src = item.get('image')

        img_title = item.get('title')

        img_tag = f'<div class="cv-distinction-media" style="margin:10px 0; border-radius:10px; overflow:hidden; max-height:160px; border:1px solid rgba(212,175,55,0.3);"><img src="{img_src}" alt="{img_title}" loading="lazy" style="width:100%; height:100%; object-fit:cover;"></div>' if (is_spotlight and img_src) else ""



        html += render_cv_strip_card(

            idx=idx,

            cat_pill=item['badge'].upper(),

            year_pill=item['year'],

            venue_chip=venue_short,

            title=item['title'],

            venue_name=item['organization'],
            sub_extra=cat_label,
            excerpt=item['details'],

            verification_url="",

            secondary_btn_label="",

            secondary_btn_url="",

            featured_pill=spotlight_badge,

            media_html=img_tag,

            extra_classes=f"cv-distinction-card {highlight_cls}",

            data_attrs=f'data-category="{cat_group}"',

            cat_theme=theme

        )



    html += f"""

        </div>
      </section>



      <!-- SECTION 2: ACADEMIC LEADERSHIP & GOVERNANCE -->

      <section id="leadership" class="cv-section">

        <div class="cv-section-title-wrap">

          <h2 class="cv-section-title">Academic Leadership &amp; University Administration</h2>

          <span class="cv-section-count">{len(cv['academic_leadership'])} Positions</span>

        </div>

        <div class="cv-timeline-sheet">
    """



    for idx, item in enumerate(cv['academic_leadership'], 1):

        inst = item['institution']

        spotlight_badge = '<span class="pub-strip-featured-pill">★ QS DIRECTOR</span>' if idx == 1 else ""



        html += render_cv_strip_card(
            idx=idx,
            cat_pill="",
            year_pill=item['period'],
            venue_chip=inst.split(',')[0],
            title=item['role'],
            venue_name=inst,
            sub_extra="",
            excerpt=item['responsibilities'],

            verification_url="",

            secondary_btn_label="",

            secondary_btn_url="",

            featured_pill=spotlight_badge,

            extra_classes="is-highlight" if idx == 1 else "",

            cat_theme="indigo"

        )



    html += f"""

        </div>
      </section>



      <!-- SECTION 3: WORK EXPERIENCE & ACADEMIC APPOINTMENTS -->

      <section id="experience" class="cv-section">

        <div class="cv-section-title-wrap">

          <h2 class="cv-section-title">Professional Work Experience &amp; Academic Appointments</h2>

          <span class="cv-section-count">{len(cv['work_experience'])} Appointments</span>

        </div>

        <div class="cv-timeline-sheet">
    """



    for idx, item in enumerate(cv['work_experience'], 1):

        inst = item['institution']

        spotlight_badge = '<span class="pub-strip-featured-pill">★ SENIOR FACULTY</span>' if idx == 1 else ""



        html += render_cv_strip_card(

            idx=idx,
            cat_pill="",
            year_pill=item['period'],
            venue_chip=inst.split(',')[0],
            title=item['role'],
            venue_name=inst,
            sub_extra="",
            excerpt=item['description'],

            verification_url="",

            secondary_btn_label="",

            secondary_btn_url="",

            featured_pill=spotlight_badge,

            extra_classes="is-highlight" if idx == 1 else "",

            cat_theme="cyan"

        )



    html += f"""

        </div>
      </section>



      <!-- SECTION 4: EDUCATION & FORMAL QUALIFICATIONS -->

      <section id="education" class="cv-section">

        <div class="cv-section-title-wrap">

          <h2 class="cv-section-title">Education &amp; Formal Qualifications</h2>

          <span class="cv-section-count">{len(cv['education'])} Degrees</span>

        </div>

        <div class="cv-timeline-sheet">
    """



    for idx, item in enumerate(cv['education'], 1):

        deg = item['degree']

        inst = item['institution']

        is_phd = 'ph.d' in deg.lower() or 'doctor' in deg.lower()

        spotlight_badge = '<span class="pub-strip-featured-pill">★ TESIS CEMERLANG &amp; GOT</span>' if is_phd else ""



        html += render_cv_strip_card(
            idx=idx,
            cat_pill="",
            year_pill=item['period'],
            venue_chip=inst.split(',')[0],
            title=deg,
            venue_name=f"{inst} &bull; {item['country']}",
            sub_extra=item.get('distinction', ''),
            excerpt=f"<strong>Core Focus:</strong> {item['focus']}",

            verification_url="",

            secondary_btn_label="",

            secondary_btn_url="",

            featured_pill=spotlight_badge,

            extra_classes="is-highlight is-spotlight" if is_phd else "",

            cat_theme="gold" if is_phd else "cyan"

        )



    html += f"""

        </div>
      </section>


      
      <!-- SECTION: CORE COMPETENCIES, METHODOLOGIES & RESEARCH DOMAINS (ATS KEYWORDS) -->
      <section id="skills" class="cv-section">
        <div class="cv-section-title-wrap">
          <h2 class="cv-section-title">Core Competencies, Methodologies &amp; Research Domains</h2>
          <span class="cv-section-count">Verified Expertise</span>
        </div>
        <div class="cv-timeline-sheet cv-ats-skills-sheet">
          <div class="cv-ats-skill-group">
            <h3 class="cv-ats-group-title">AI, Sociotechnical Computing &amp; HCI</h3>
            <div class="cv-ats-tags-cloud">
              <span class="cv-ats-tag">Behavior &amp; Social Computing</span>
              <span class="cv-ats-tag">Human-Computer Interaction (HCI)</span>
              <span class="cv-ats-tag">Digital Ethics &amp; AI Governance</span>
              <span class="cv-ats-tag">Trustworthy AI &amp; Epistemology</span>
              <span class="cv-ats-tag">Persuasive Technology</span>
              <span class="cv-ats-tag">Interaction Design &amp; UX Rigor</span>
              <span class="cv-ats-tag">Immersive Technology &amp; VR</span>
            </div>
          </div>
          <div class="cv-ats-skill-group">
            <h3 class="cv-ats-group-title">Higher Education Leadership &amp; Accreditation</h3>
            <div class="cv-ats-tags-cloud">
              <span class="cv-ats-tag">Curriculum Architecture &amp; Instructional Design</span>
              <span class="cv-ats-tag">Malaysian Qualifications Agency (MQA) Accreditation</span>
              <span class="cv-ats-tag">QS World University Rankings Strategic Portfolio</span>
              <span class="cv-ats-tag">Postgraduate Ph.D. &amp; Master Dissertation Supervision</span>
              <span class="cv-ats-tag">Institutional Quality Assurance</span>
            </div>
          </div>
          <div class="cv-ats-skill-group">
            <h3 class="cv-ats-group-title">Scholarly Rigor &amp; Editorial Leadership</h3>
            <div class="cv-ats-tags-cloud">
              <span class="cv-ats-tag">Scopus &amp; Web of Science (WoS) Q1 Peer Review</span>
              <span class="cv-ats-tag">National Competitive Research Grant Leadership (PI)</span>
              <span class="cv-ats-tag">International Conference General Chairmanship</span>
              <span class="cv-ats-tag">Empirical &amp; Experimental Research Methodologies</span>
              <span class="cv-ats-tag">Community Technology Transfer</span>
            </div>
          </div>
        </div>
      </section>


      <!-- SECTION 5: KEYNOTES, INVITED TALKS & MEDIA -->

      <section id="talks" class="cv-section">

        <div class="cv-section-title-wrap">

          <h2 class="cv-section-title">Keynotes, Media &amp; Invited Talks</h2>

          <div style="display:inline-flex; align-items:center; gap:10px;">

            <span class="cv-section-count">{len(cv['invited_talks_and_media'])} Keynotes &amp; Invited Talks</span>

          </div>

        </div>

        <div class="cv-timeline-sheet">
    """



    talks_data_file = DATA_DIR / "talks.json"

    talks_items = cv.get('invited_talks_and_media', [])

    if talks_data_file.exists():

        loaded_talks = load_json("talks.json")

        if isinstance(loaded_talks, dict) and "talks" in loaded_talks:

            talks_items = loaded_talks["talks"]

        elif isinstance(loaded_talks, list):

            talks_items = loaded_talks



    for idx, item in enumerate(talks_items, 1):

        is_spotlight = item.get('featured')

        spotlight_badge = '<span class="pub-strip-featured-pill">★ SPOTLIGHT TALK</span>' if is_spotlight else ""

        img_src = item.get('image')

        title_str = item.get('title') or item.get('event')

        sub_str = item.get('event') if item.get('title') else item.get('venue', '')

        role_str = item.get('role', 'Keynote Speaker')

        year_str = item.get('year', '2026')

        desc_str = item.get('description') or item.get('details', '')

        

        img_tag = f'<div style="margin:10px 0; border-radius:10px; overflow:hidden; max-height:160px; border:1px solid rgba(212,175,55,0.3);"><img src="{img_src}" alt="{title_str}" style="width:100%; height:100%; object-fit:cover;" loading="lazy"></div>' if (is_spotlight and img_src) else ""



        event_raw = sub_str or 'Keynote Event'

        if 'matcom' in event_raw.lower():

            chip_label = 'MatCom-2026 Conference'

        elif 'ice3is' in event_raw.lower():

            chip_label = 'ICE3IS Conference'

        elif ':' in event_raw:

            chip_label = event_raw.split(':')[0].strip()

        else:

            chip_label = event_raw



        html += render_cv_strip_card(

            idx=idx,

            cat_pill=role_str.upper(),

            year_pill=year_str,

            venue_chip=chip_label,

            title=title_str,
            venue_name=sub_str,
            sub_extra="",
            excerpt=desc_str,

            verification_url="",

            secondary_btn_label="",

            secondary_btn_url="",

            featured_pill=spotlight_badge,

            media_html=img_tag,

            extra_classes="is-highlight is-spotlight" if is_spotlight else "is-highlight",

            cat_theme="gold" if is_spotlight else "cyan"

        )



    html += f"""

        </div>
      </section>



      <!-- SECTION 6: PEER REVIEW & EDITORIAL CONTRIBUTIONS -->

      <section id="peer-review" class="cv-section">

        <div class="cv-section-title-wrap">

          <h2 class="cv-section-title">Peer Review &amp; Editorial Board Contributions</h2>

          <span class="cv-section-count">Verified Reviewer &amp; Editorial Board</span>

        </div>

        <p style="font-size: 0.92rem; color: var(--text-body); margin-bottom: 18px; line-height: 1.6;">

          {cv['peer_review_and_editorial']['summary']}

        </p>



        <h3 class="cv-subsection-title font-cinzel">High-Impact Q1 Journals</h3>
        <div class="cv-journals-grid">
    """

    for jnl in cv['peer_review_and_editorial']['verified_journals']:
        raw_issn = jnl.get('issn', '')
        issn_display = f"ISSN: {raw_issn}" if any(c.isdigit() for c in raw_issn) else raw_issn
        html += f"""
          <article class="cv-journal-card">
            <div class="cv-journal-kicker-row">
              <span class="cv-journal-tier">{jnl['tier']}</span>
              <span class="cv-journal-issn">{issn_display}</span>
            </div>
            <div class="cv-journal-body">
              <h4 class="cv-journal-title font-cinzel">{jnl['name']}</h4>
              <div class="cv-journal-publisher">{jnl['publisher']}</div>
            </div>
            <div class="cv-journal-footer">
              <a href="{jnl['url']}" target="_blank" rel="noopener" class="cv-journal-link">
                <span>Journal Profile</span>
                <span class="link-arrow">&nearr;</span>
              </a>
            </div>
          </article>
        """

    html += f"""
        </div>

        <h3 class="cv-subsection-title font-cinzel">International Conference Technical Committees</h3>
        <div class="cv-grid-2col">
    """

    for conf in cv['peer_review_and_editorial']['conference_committees']:
        html += f"""
          <div class="cv-mini-card">
            <div class="cv-conf-title">{conf['name']}</div>
            <div class="cv-conf-role"><span class="cv-role-badge">{conf['role']}</span></div>
          </div>
        """

    html += f"""
        </div>
      </section>



      <!-- SECTION 7: PROFESSIONAL CERTIFICATIONS & SPECIALIZED TRAINING -->

      <section id="certifications" class="cv-section">

        <div class="cv-section-title-wrap">

          <h2 class="cv-section-title">Professional Certifications &amp; Specialized Training</h2>

          <span class="cv-section-count">{len(cv['professional_certifications'])} Credentials</span>

        </div>

        <div class="cv-timeline-sheet cv-strip-list">

    """



    for idx, cert in enumerate(cv['professional_certifications'], 1):

        issuer = cert['issuer']

        spotlight_badge = '<span class="pub-strip-featured-pill">★ GRADE A FORENSIC</span>' if idx == 1 else ""



        html += render_cv_strip_card(
            idx=idx,
            cat_pill="",
            year_pill=cert['period'],
            venue_chip=issuer.split('/')[0].strip(),
            title=cert['name'],
            venue_name=issuer,
            sub_extra="",
            excerpt=cert['details'],

            verification_url="",

            secondary_btn_label="",

            secondary_btn_url="",

            featured_pill=spotlight_badge,

            extra_classes="is-highlight" if idx == 1 else "",

            cat_theme="cyan"

        )



    html += f"""

        </div>

      </section>



      <!-- SECTION 8: CORE RESEARCH, BOOKS & SCHOLARLY MONOGRAPHS -->

      <section id="research-monograph" class="cv-section">

        <div class="cv-section-title-wrap">

          <h2 class="cv-section-title">Core Research Domains, Book &amp; Scholarly Output</h2>

          <span class="cv-section-count">{len(publications)} Scholarly Works</span>

        </div>
    """

    book_info = cv.get('core_research_and_books', {}).get('book', {})
    book_title = book_info.get('title', 'Information Sharing Behaviour on Social Media')
    book_pub = book_info.get('publisher', 'Universiti Kebangsaan Malaysia (UKM) Press')
    book_year = book_info.get('year', '2023')
    book_author = book_info.get('author', 'Dr. Zaid Amin, Ph.D.')
    book_desc = book_info.get('description', '')
    book_cover = "/assets/images/uploads/Information_Sharing_Behaviour_on_Social_Media_-_Zaid_Amin_et_al_removed-1.png"
    book_isbn = "978-967-412"
    book_url = "https://www.e-sentral.com/book/info/382134"

    html += f"""
        <!-- Book Card: Elite Scholarly Monograph Showcase (Harmonized Golden Ratio & Obsidian Glass) -->
        <article class="cv-monograph-card is-highlight" id="monograph-spotlight">
          <div class="cv-monograph-cover-dock">
            <a href="{book_url}" target="_blank" rel="noopener" class="cv-monograph-cover-link" title="Explore Monograph on e-Sentral / UKM Press (Publisher Portal)">
              <img src="{book_cover}" alt="{book_title} - Official Book Cover" class="cv-monograph-cover-img" loading="lazy">
              <div class="cv-monograph-cover-glare"></div>
            </a>
          </div>

          <div class="cv-monograph-content">
            <!-- Row 1: Academic Meta Kicker -->
            <div class="cv-monograph-kicker">
              <span class="cv-kicker-year">{book_year}</span>
              <span class="cv-kicker-sep">&bull;</span>
              <span class="cv-kicker-badge cat-gold">SCHOLARLY MONOGRAPH (BOOK)</span>
              <span class="cv-kicker-sep">&bull;</span>
              <span class="cv-kicker-venue">UKM Press Author</span>
              <span class="cv-kicker-sep">&bull;</span>
              <span class="cv-kicker-venue cv-monograph-isbn" title="International Standard Book Number">ISBN: {book_isbn}</span>
            </div>

            <!-- Row 2: Monograph Title in Cinzel Roman Serif -->
            <h3 class="cv-monograph-title font-cinzel">{book_title}</h3>

            <!-- Row 3: Authorship & Publisher Line -->
            <div class="cv-monograph-meta">
              <span class="cv-strip-venue-name">{book_pub}</span>
              <span class="cv-kicker-sep">&bull;</span>
              <span class="cv-strip-subextra">{book_author}</span>
              <span class="cv-kicker-sep">&bull;</span>
              <span class="cv-strip-subextra">First Edition</span>
            </div>

            <!-- Row 4: Scholarly Abstract / Synopsis -->
            <p class="cv-monograph-desc">
              {book_desc}
            </p>

            <!-- Row 5: Refined Academic Actions Dock -->
            <div class="cv-monograph-actions">
              <a href="{book_url}" target="_blank" rel="noopener" class="pub-academic-btn pub-btn-access" title="Publisher Access / e-Sentral Official Portal">
                <span class="pub-btn-icon-box"><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path><polyline points="15 3 21 3 21 9"></polyline><line x1="10" y1="14" x2="21" y2="3"></line></svg></span>
                <span>Publisher Access / Purchase Portal</span> <span class="pub-btn-arrow">&nearr;</span>
              </a>
              <a href="/publications#section-books" class="pub-academic-btn pub-btn-cite" title="View Full Monograph Catalog Record in Publication Gallery">
                <span class="pub-btn-icon-box"><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1-2.5-2.5Z"></path><path d="M6 6h10"></path><path d="M6 10h10"></path></svg></span>
                <span>Monograph Gallery Details</span>
              </a>
            </div>
          </div>
        </article>

        <h3 class="cv-subsection-title font-cinzel">Specialized Research Domains</h3>

        <div class="cv-grid-2col" style="margin-bottom: 24px;">
    """

    for dom in cv['core_research_and_books']['key_domains']:
        html += f"""
          <div class="cv-mini-card">
            <strong class="cv-domain-title font-cinzel">{dom['domain']}</strong>
            <div class="cv-domain-desc">{dom['desc']}</div>
          </div>
        """

    html += f"""
        </div>

        <div class="cv-repo-banner">
          <div>
            <div class="cv-repo-title font-cinzel">Complete {len(publications)}-Work Peer-Reviewed Repository</div>
            <div class="cv-repo-desc">Comprehensive catalog of Q1 IEEE Access, Springer LNCS, Scopus-indexed conference papers, and preprints.</div>
          </div>
          <a href="/publications" class="pub-academic-btn pub-btn-access">
            <span class="pub-btn-icon-box"><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polygon points="5 3 19 12 5 21 5 3"/></svg></span>
            <span>Explore All {len(publications)} Works</span> <span class="pub-btn-arrow">&nearr;</span>
          </a>
        </div>
      </section>

      <!-- SECTION 9: TEACHING, SUPERVISION & HIGHER EDUCATION PERMITS -->

      <section id="teaching" class="cv-section">

        <div class="cv-section-title-wrap">

          <h2 class="cv-section-title">Teaching, Supervision &amp; Accreditation Credentials</h2>

          <a href="{exec_prof['official_docs']['teaching_portfolio']['url']}" target="_blank" rel="noopener" class="cv-section-count" style="text-decoration:none; display:inline-flex; align-items:center; gap:4px;">

            {render_svg_icon('external')} Full Portfolio Record

          </a>

        </div>

        <div class="cv-grid-3col">
          <div class="cv-mini-card">
            <div class="cv-kicker-badge" style="width: fit-content; margin-bottom: 8px;">Official Government Permit</div>
            <h4 class="cv-mini-title font-cinzel">Higher Education Teaching Permit</h4>
            <div class="cv-mini-desc">Authorized for Doctoral, Master, and Bachelor Degree Programs.</div>
            <div class="cv-mini-action">
              <a href="{exec_prof['official_docs']['teaching_permit']['url']}" target="_blank" rel="noopener" class="cv-doc-link">
                <span>Official Document</span> <span class="pub-btn-arrow">&nearr;</span>
              </a>
            </div>
          </div>
          <div class="cv-mini-card">
            <div class="cv-kicker-badge" style="width: fit-content; margin-bottom: 8px;">Institutional Accreditation</div>
            <h4 class="cv-mini-title font-cinzel">MQA Official Higher Education CV</h4>
            <div class="cv-mini-desc">Malaysian Qualifications Agency standard format for higher education accreditation.</div>
            <div class="cv-mini-action">
              <a href="{exec_prof['official_docs']['mqa_cv']['url']}" target="_blank" rel="noopener" class="cv-doc-link">
                <span>Official Document</span> <span class="pub-btn-arrow">&nearr;</span>
              </a>
            </div>
          </div>
          <div class="cv-mini-card">
            <div class="cv-kicker-badge" style="width: fit-content; margin-bottom: 8px;">Supervisory Roles</div>
            <h4 class="cv-mini-title font-cinzel">Postgraduate Dissertation Supervision</h4>
            <div class="cv-mini-desc">Appointed Master and Ph.D. dissertation supervisor at INTI International University and UKM.</div>
            <div class="cv-mini-action">
              <a href="/research-team" class="cv-doc-link">
                <span>Supervision Lab</span> <span class="pub-btn-arrow">&nearr;</span>
              </a>
            </div>
          </div>
        </div>
      </section>


      
      <!-- SECTION: LANGUAGES & CORE EXECUTIVE ATTRIBUTES -->
      <section id="languages" class="cv-section">
        <div class="cv-section-title-wrap">
          <h2 class="cv-section-title">Languages &amp; Core Executive Attributes</h2>
          <span class="cv-section-count">3 Linguistic Proficiencies</span>
        </div>
        <div class="cv-timeline-sheet cv-ats-lang-sheet">
          <div class="cv-ats-lang-grid">
            <div class="cv-ats-lang-card">
              <div class="cv-ats-lang-header">
                <span class="cv-ats-lang-name">English</span>
                <span class="cv-ats-lang-badge">Academic &amp; Professional Fluent</span>
              </div>
              <p class="cv-ats-lang-desc">Primary working language for doctoral dissertation, international Q1 scholarly publications, global conference chairmanships, and university curriculum delivery.</p>
            </div>
            <div class="cv-ats-lang-card">
              <div class="cv-ats-lang-header">
                <span class="cv-ats-lang-name">Bahasa Indonesia</span>
                <span class="cv-ats-lang-badge">Native / Bilingual Proficiency</span>
              </div>
              <p class="cv-ats-lang-desc">Native language; academic instruction, national competitive research grant leadership (Kemendikbudristek BIMA), and community technology transfer initiatives.</p>
            </div>
            <div class="cv-ats-lang-card">
              <div class="cv-ats-lang-header">
                <span class="cv-ats-lang-name">Malay</span>
                <span class="cv-ats-lang-badge">Professional Working Proficiency</span>
              </div>
              <p class="cv-ats-lang-desc">Professional research collaboration and academic governance fluency across Malaysian higher education institutions (UKM, INTI International University).</p>
            </div>
          </div>

          <div class="cv-ats-strengths-row">
            <div class="cv-ats-strength-pill">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
              <span>Scientific Rigor</span>
            </div>
            <div class="cv-ats-strength-pill">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><polygon points="16.24 7.76 14.12 14.12 7.76 16.24 9.88 9.88 16.24 7.76"/></svg>
              <span>Ethical Governance</span>
            </div>
            <div class="cv-ats-strength-pill">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg>
              <span>Epistemic Innovation</span>
            </div>
            <div class="cv-ats-strength-pill">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/></svg>
              <span>Academic Mentorship</span>
            </div>
          </div>
        </div>
      </section>


      <!-- SECTION 10: ACADEMIC REFERENCES & PERSONAL INTERESTS -->

      <section id="references" class="cv-section">

        <div class="cv-section-title-wrap">

          <h2 class="cv-section-title">Academic References &amp; Personal Interests</h2>

          <span class="cv-section-count">4 Referees</span>

        </div>



        <div class="cv-timeline-sheet cv-strip-list" style="margin-bottom: 28px;">

    """



    for idx, ref in enumerate(cv['academic_references'], 1):

        inst = ref['institution']

        ref_email = ref.get('email', 'zaid.amin@newinti.edu.my')

        ref_phone = ref.get('phone', '')

        contact_str = f"Email: <strong>{ref_email}</strong>" + (f" &bull; Tel: {ref_phone}" if ref_phone else "")

        ref_excerpt = f"Senior Academic Referee & Research Collaborator. Institutional verification point for postgraduate dissertation supervision, research grants, and international appointments. Direct inquiry: {contact_str}"



        html += render_cv_strip_card(

            idx=idx,
            cat_pill="",
            year_pill="",
            venue_chip=inst.split(',')[0],
            title=ref['name'],
            venue_name=inst,
            sub_extra=ref['role'],

            excerpt=ref_excerpt,

            verification_url="",

            secondary_btn_label="CONTACT REFEREE",

            secondary_btn_url=f"mailto:{ref_email}?subject=Academic%20Inquiry%20regarding%20Dr.%20Zaid%20Amin",

            featured_pill="",

            extra_classes="",

            cat_theme="indigo",

            show_verification_btn=False

        )



    html += f"""

        </div>

      </section>

        <!-- Personal Interests & Cultural Exploration (ATS Plaintext Tags) -->
        <div class="cv-interests-clean-card">
          <div class="cv-interests-header-clean">
            <span class="cv-interests-title-clean">Personal Interests &amp; Cultural Exploration</span>
          </div>
          <div class="cv-interests-tags-clean">
            {"".join(f'<span class="cv-interest-pill-clean">&bull; {it}</span>' for it in cv.get('personal_interests', []))}
          </div>
        </div>

    </div>
    """

    html += """
    <script>

      function filterDistinctions(btn, cat) {

        const dock = btn.parentElement;

        if (dock) {

          dock.querySelectorAll('.cv-distinction-filter-btn').forEach(b => b.classList.remove('active'));

          btn.classList.add('active');

        }

        const cards = document.querySelectorAll('.cv-distinction-card');

        cards.forEach(card => {

          const match = (cat === 'all' || card.getAttribute('data-category') === cat);

          if (match) {

            card.classList.remove('is-hidden');

            card.style.removeProperty('display');

          } else {

            card.classList.add('is-hidden');

            card.style.setProperty('display', 'none', 'important');

          }

        });

      }

    </script>

    """



    html += get_page_footer()

    return html





def generate_articles_hub_page():

    return """<!DOCTYPE html>

<html lang="en">

<head>

  <meta charset="UTF-8">

  <meta http-equiv="refresh" content="0; url=research.html#articles">

  <title>Redirecting to Activity & Project | Dr. Zaid Amin</title>

  <link rel="canonical" href="https://zaidamin.org/research.html#articles">

  <script>window.location.replace("research.html#articles");</script>

</head>

<body style="background:#030a14;color:#bae6fd;font-family:sans-serif;padding:60px 20px;text-align:center;">

  <p>Redirecting to <a href="/research#articles" style="color:#d4af37;font-weight:bold;">Activity &amp; Project &rarr; Articles &amp; Essays</a>...</p>

</body>

</html>

"""

def _find_local_article_source_image(img_path: str):
    """Locate a crisp local non-WebP raster image path on disk for an article."""
    raw = (img_path or "").strip()
    if not raw or raw.startswith("http://") or raw.startswith("https://"):
        return None
    rel = raw.lstrip("/")
    p = BASE_DIR / rel
    if p.suffix.lower() == ".webp":
        stem = p.with_suffix("")
        for ext in (".png", ".jpg", ".jpeg"):
            cand = Path(str(stem) + ext)
            if cand.exists():
                return cand
    if p.exists() and p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"):
        return p
    return None


def _compose_og_jpeg(src_path: Path, out_path: Path):
    """Render a 1200x630 Open Graph JPEG card (dark obsidian matte for light diagrams, full-bleed for photos)."""
    try:
        from PIL import Image, ImageDraw, ImageOps
    except ImportError:
        return False

    out_path.parent.mkdir(parents=True, exist_ok=True)
    if out_path.exists() and out_path.stat().st_mtime >= src_path.stat().st_mtime:
        return True

    with Image.open(src_path) as im:
        rgb = im.convert("RGB")
        w, h = rgb.size
        corners = [
            rgb.getpixel((2, 2)),
            rgb.getpixel((max(0, w - 3), 2)),
            rgb.getpixel((2, max(0, h - 3))),
            rgb.getpixel((max(0, w - 3), max(0, h - 3))),
        ]
        avg_brightness = sum(sum(c) / 3.0 for c in corners) / len(corners)
        ratio = w / max(1, h)
        is_diagram_or_tall = avg_brightness >= 205 or ratio < 1.35 or ratio > 2.4

        if is_diagram_or_tall:
            canvas = Image.new("RGB", (1200, 630), (4, 13, 26))
            fitted = ImageOps.contain(rgb, (1120, 566), method=Image.Resampling.LANCZOS)
            fx, fy = fitted.size
            ox = (1200 - fx) // 2
            oy = (630 - fy) // 2
            canvas.paste(fitted, (ox, oy))
            draw = ImageDraw.Draw(canvas)
            draw.rectangle([18, 18, 1181, 611], outline=(212, 175, 55), width=2)
            draw.rectangle([ox - 1, oy - 1, ox + fx, oy + fy], outline=(56, 189, 248), width=1)
        else:
            canvas = ImageOps.fit(rgb, (1200, 630), method=Image.Resampling.LANCZOS)

        canvas.save(out_path, format="JPEG", quality=90, optimize=True)
    return True


def ensure_og_social_cards(articles_list):
    """Build cached 1200x630 Open Graph cards in assets/images/og/ when Pillow is available locally."""
    og_dir = ASSETS_DIR / "images" / "og"
    default_src = BASE_DIR / "assets" / "images" / "spotlight-smart-cities.jpg"
    if default_src.exists():
        _compose_og_jpeg(default_src, og_dir / "default-og.jpg")

    for art in (articles_list or []):
        slug = (art.get("id") or "").strip()
        if not slug:
            continue
        src = _find_local_article_source_image(art.get("image", ""))
        if src is not None:
            _compose_og_jpeg(src, og_dir / f"{slug}.jpg")


def resolve_article_og_image(article) -> str:
    """Pick the best absolute HTTPS 1200x630 Open Graph image URL for a given article."""
    slug = (article.get("id") or "").strip() if isinstance(article, dict) else ""
    if slug and (ASSETS_DIR / "images" / "og" / f"{slug}.jpg").exists():
        return f"https://zaidamin.org/assets/images/og/{slug}.jpg"
    if isinstance(article, dict):
        src = _find_local_article_source_image(article.get("image", ""))
        if src is not None and src.suffix.lower() in (".png", ".jpg", ".jpeg"):
            rel = src.relative_to(BASE_DIR).as_posix()
            return f"https://zaidamin.org/{rel}"
    if (ASSETS_DIR / "images" / "og" / "default-og.jpg").exists():
        return "https://zaidamin.org/assets/images/og/default-og.jpg"
    return "https://zaidamin.org/assets/images/spotlight-smart-cities.jpg"


def generate_article_reader_page(preloaded_article=None):

    if isinstance(preloaded_article, dict) and preloaded_article.get("id"):
        slug = str(preloaded_article["id"]).strip()
        raw_title = str(preloaded_article.get("title") or "Scholarly Article").strip()
        raw_desc = str(preloaded_article.get("excerpt") or "Read scholarly essays, research commentaries, and educational discourse by Dr. Zaid Amin.").strip()
        raw_desc = re.sub(r"\s+", " ", raw_desc)[:260]
        raw_cat = str(preloaded_article.get("category") or "Article").strip()
        raw_time = str(preloaded_article.get("reading_time") or "5 min read").strip()
        raw_date = str(preloaded_article.get("date") or "2026").strip()
        page_title = f"{raw_title} | Dr. Zaid Amin"
        canonical_url = f"https://zaidamin.org/article/{slug}"
        og_img = resolve_article_og_image(preloaded_article)
        html = get_html_head(
            title=page_title,
            description=raw_desc,
            canonical_url=canonical_url,
            og_type="article",
            og_image=og_img,
            og_image_width=1200,
            og_image_height=630,
            published_time=raw_date,
        )
        ssr_title = escape_html(raw_title)
        ssr_cat = "&#10022; " + escape_html(raw_cat)
        ssr_time = escape_html(raw_time)
        ssr_date = "Published &bull; " + escape_html(raw_date)
        preloaded_id_json = json.dumps(slug)
        ssr_li_href = f"https://www.linkedin.com/sharing/share-offsite/?url={urllib.parse.quote(canonical_url, safe='')}"
        ssr_x_href = f"https://twitter.com/intent/tweet?text={urllib.parse.quote(raw_title, safe='')}&url={urllib.parse.quote(canonical_url, safe='')}"
    else:
        html = get_html_head(
            "Article Reader | Dr. Zaid Amin | zaidamin.org",
            "Read scholarly essays, research commentaries, and educational discourse by Dr. Zaid Amin.",
            canonical_url="https://zaidamin.org/article",
            og_type="article",
            og_image="https://zaidamin.org/assets/images/og/default-og.jpg",
            og_image_width=1200,
            og_image_height=630,
        )
        ssr_title = "Loading Article..."
        ssr_cat = "&#10022; Article"
        ssr_time = "5 min read"
        ssr_date = "Published &bull; 2026"
        preloaded_id_json = "null"
        ssr_li_href = "#"
        ssr_x_href = "#"

    html += get_page_header("articles")



    reader_script = """

    <script>

      (async function() {

        const PRELOADED_ARTICLE_ID = __PRELOADED_ARTICLE_ID__;

        const params = new URLSearchParams(window.location.search);

        const cleanPath = window.location.pathname.replace(/\\/+$/, '');

        const pathSlug = cleanPath.startsWith('/article/') ? decodeURIComponent(cleanPath.slice('/article/'.length).split('/')[0]) : '';

        const articleId = params.get('id') || pathSlug || PRELOADED_ARTICLE_ID;



        window.addEventListener('scroll', () => {

          const winScroll = document.documentElement.scrollTop || document.body.scrollTop;

          const height = document.documentElement.scrollHeight - document.documentElement.clientHeight;

          const scrolled = height > 0 ? (winScroll / height) * 100 : 0;

          const bar = document.getElementById('reading-progress');

          if (bar) bar.style.width = scrolled + '%';

        });



        try {

          let res;
          const cacheBuster = '?v=' + Date.now();

          try {

            res = await fetch('/data/articles.json' + cacheBuster);

            if (!res.ok) throw new Error('Not found at root');

          } catch (e) {

            res = await fetch('data/articles.json' + cacheBuster);

          }

          const allArticles = await res.json();
          const isPreview = params.get('preview') === '1';
          const articles = isPreview ? allArticles : allArticles.filter(a => a.visible !== false && !a.hidden);



          let article = null;

          if (articleId) {

            article = articles.find(a => a.id === articleId);

          }

          if (!article && articles.length > 0) {

            article = articles[0];

          }



          if (article) {

            document.title = article.title + ' | Dr. Zaid Amin';

            document.getElementById('reader-title').textContent = article.title;

            var catEl = document.getElementById('reader-cat');
            if (catEl) catEl.textContent = (article.category || 'Article');

            var timeEl = document.getElementById('reader-time');
            if (timeEl) timeEl.textContent = article.reading_time || '3 min read';

            document.getElementById('reader-date').textContent = 'Published • ' + article.date;

            const bodyElem = document.getElementById('reader-body');

            var rawHtml = article.content_html || ('<p>' + article.excerpt + '</p>');

            rawHtml = rawHtml.replace(/src=["']assets\\//g, 'src="/assets/');

            bodyElem.innerHTML = rawHtml;

            // 0-Pre. Normalize legacy trailing <br> in list items and empty spacer <p><br></p>
            (function normalizeReaderSpacing(root) {
              if (!root) return;
              root.querySelectorAll('span > p').forEach(function(innerP) {
                var span = innerP.parentElement;
                if (span && span.tagName === 'SPAN' && span.parentNode) {
                  span.parentNode.insertBefore(innerP, span);
                  if (!span.innerHTML.trim()) span.remove();
                }
              });
              root.querySelectorAll('li, h1, h2, h3, h4, blockquote, p').forEach(function(el) {
                while (el.lastChild && (
                  (el.lastChild.nodeType === 3 && !el.lastChild.nodeValue.split(String.fromCharCode(160)).join('').trim()) ||
                  (el.lastChild.nodeType === 1 && el.lastChild.tagName === 'BR')
                )) {
                  el.lastChild.remove();
                }
              });
              var blockTags = { UL:1, OL:1, H1:1, H2:1, H3:1, H4:1, H5:1, H6:1, FIGURE:1, BLOCKQUOTE:1, HR:1, TABLE:1, P:1 };
              root.querySelectorAll('p').forEach(function(p) {
                if (p.querySelector('img, figure, iframe, svg, video, canvas, table, hr')) return;
                var txt = (p.textContent || '').split(String.fromCharCode(160)).join('').trim();
                if (txt.length > 0) return;
                var prev = p.previousElementSibling;
                var next = p.nextElementSibling;
                var nearBlock = (prev && (blockTags[prev.tagName] || prev.classList.contains('tr-caption-container') || prev.classList.contains('callout-box'))) ||
                                (next && (blockTags[next.tagName] || next.classList.contains('tr-caption-container') || next.classList.contains('callout-box')));
                if (nearBlock || !prev || !next) {
                  p.remove();
                }
              });
            })(bodyElem);

            // 0A. Harmonize all scholarly captions to Inter typography standard
            bodyElem.querySelectorAll('.figure-caption, .tr-caption, .table-caption, figcaption').forEach(function(cap) {
              cap.style.setProperty('font-family', "'Inter', system-ui, -apple-system, BlinkMacSystemFont, sans-serif", 'important');
              cap.style.setProperty('font-size', '0.88rem', 'important');
              cap.style.setProperty('font-style', 'normal', 'important');
              cap.style.setProperty('text-align', 'left', 'important');
              cap.style.setProperty('font-variant-numeric', 'lining-nums proportional-nums', 'important');
              cap.style.setProperty('color', '#94a3b8', 'important');
              cap.style.setProperty('line-height', '1.58', 'important');
              cap.style.setProperty('letter-spacing', '0.01em', 'important');
              cap.style.setProperty('border-top', 'none', 'important');
              cap.querySelectorAll('strong').forEach(function(st) {
                st.style.setProperty('font-family', "'Inter', system-ui, -apple-system, BlinkMacSystemFont, sans-serif", 'important');
                st.style.setProperty('color', '#7dd3fc', 'important');
                st.style.setProperty('font-weight', '700', 'important');
                st.style.setProperty('font-style', 'normal', 'important');
                st.style.setProperty('font-variant-numeric', 'lining-nums proportional-nums', 'important');
              });
              cap.querySelectorAll('em').forEach(function(em) {
                em.style.setProperty('font-family', "'Inter', system-ui, -apple-system, BlinkMacSystemFont, sans-serif", 'important');
                em.style.setProperty('color', '#f1f5f9', 'important');
                em.style.setProperty('font-style', 'italic', 'important');
              });
            });

            // 0. Ensure image paths resolve correctly regardless of directory level

            bodyElem.querySelectorAll('img').forEach(function(img) {

              var s = img.getAttribute('src');

              if (s && s.startsWith('assets/')) {

                img.setAttribute('src', '/' + s);

              }

            });

            // 0B. Modern Performance & Asynchronous Lazy-Loading for Article Figures
            bodyElem.querySelectorAll('img').forEach(function(img) {
              if (!img.hasAttribute('loading')) img.setAttribute('loading', 'lazy');
              if (!img.hasAttribute('decoding')) img.setAttribute('decoding', 'async');
            });

            // 0C. Wrap standalone images in Golden Ratio Scholarly Figure plaques
            bodyElem.querySelectorAll('img').forEach(function(img) {
              if (img.closest('figure') || img.closest('.article-hero-banner') || img.classList.contains('article-bio-avatar')) return;
              var parentA = img.closest('a');
              var targetNode = parentA || img;
              var fig = document.createElement('figure');
              fig.className = 'fig-standard';
              var alt = img.getAttribute('alt') || '';
              if (targetNode.parentNode) {
                targetNode.parentNode.insertBefore(fig, targetNode);
                fig.appendChild(targetNode);
                if (alt && alt.trim() && !alt.startsWith('http')) {
                  var cap = document.createElement('figcaption');
                  cap.className = 'figure-caption tr-caption';
                  cap.textContent = alt.trim();
                  fig.appendChild(cap);
                }
              }
            });



            // 1. Clean up any missing, corrupt, or 404 images dynamically

            bodyElem.querySelectorAll('img').forEach(function(img) {

              img.addEventListener('error', function() {

                var parentA = this.closest('a');

                var parentBox = this.closest('.separator') || this.closest('.tr-caption-container') || this.parentElement;

                if (parentA) parentA.remove();

                else this.remove();

                if (parentBox && !parentBox.textContent.trim() && parentBox.querySelectorAll('img').length === 0) {

                  parentBox.remove();

                }

              });

            });



            // 2. Client-side deduplication against Hero image
            var hasHeroInBody = false;
            if (article.image) {
              var heroClean = article.image.split('?')[0].split('#')[0];
              var heroFileName = heroClean.split('/').pop();
              var heroBase = heroFileName.replace(/\\.[a-zA-Z0-9]+$/, '').toLowerCase();
              var heroStem = heroBase.replace(/[-_](animated|static|banner|hero|cover|thumb)$/gi, '');

              bodyElem.querySelectorAll('img').forEach(function(img, idx) {
                var src = img.getAttribute('src') || '';
                var srcClean = src.split('?')[0].split('#')[0];
                var srcFileName = srcClean.split('/').pop();
                var srcBase = srcFileName.replace(/\\.[a-zA-Z0-9]+$/, '').toLowerCase();
                var srcStem = srcBase.replace(/[-_](animated|static|banner|hero|cover|thumb)$/gi, '');

                var isExactMatch = (srcClean === heroClean) || (srcFileName && srcFileName === heroFileName);
                var isStemMatch = (heroStem.length >= 5 && srcStem.length >= 5 && (srcBase.includes(heroStem) || heroBase.includes(srcStem)));

                // If it's an opening figure at the very top of the article body
                var isOpeningFigure = false;
                if (idx === 0) {
                  var firstBlock = bodyElem.firstElementChild;
                  var secondBlock = firstBlock ? firstBlock.nextElementSibling : null;
                  if (firstBlock && firstBlock.contains(img)) isOpeningFigure = true;
                  else if (secondBlock && secondBlock.contains(img)) isOpeningFigure = true;
                }

                if (isExactMatch || isStemMatch || (isOpeningFigure && (srcBase.includes('abstract') || srcBase.includes('banner') || srcBase.includes('hero')))) {
                  var captionContainer = img.closest('.tr-caption-container') || img.closest('figure');
                  if (captionContainer || isOpeningFigure) {
                    // Content figure or animated banner in body: KEEP in body and suppress duplicate top hero banner!
                    hasHeroInBody = true;
                    return;
                  }
                  var parentA = img.closest('a');
                  var parentBox = img.closest('.separator') || img.parentElement;
                  if (parentA) parentA.remove();
                  else img.remove();
                  if (parentBox && !parentBox.textContent.trim() && parentBox.querySelectorAll('img').length === 0) {
                    parentBox.remove();
                  }
                }
              });
            }



            // 3. Dynamic guarantee against inline white highlights or backgrounds from pasted documents
            bodyElem.querySelectorAll('*').forEach(function(el) {
              // Preserve intentional highlights, marks, and callout containers!
              if (el.tagName === 'MARK' || el.classList.contains('callout-box') || el.classList.contains('art-highlight')) {
                return;
              }
              var bg = (el.style.backgroundColor || '').toLowerCase().replace(/\\s+/g, '');
              if (bg === '#fff' || bg === '#ffffff' || bg === 'white' || bg === 'rgb(255,255,255)' || bg === 'rgba(255,255,255,1)') {
                el.style.backgroundColor = 'transparent';
              }
              var bgGen = (el.style.background || '').toLowerCase().replace(/\\s+/g, '');
              if (bgGen === '#fff' || bgGen === '#ffffff' || bgGen === 'white' || bgGen === 'rgb(255,255,255)' || bgGen === 'rgba(255,255,255,1)') {
                el.style.background = 'transparent';
              }
            });



            // 4. Hero Banner Display
            var isThumbOnly = !!(article.thumbnail_only || article.hide_hero_banner);
            const imgWrap = document.getElementById('reader-hero-img-wrap');
            if (article.image && !hasHeroInBody && !isThumbOnly) {
              const img = document.getElementById('reader-hero-img');
              var heroSrc = article.image;
              if (heroSrc.startsWith('assets/')) {
                heroSrc = '/' + heroSrc;
              }
              img.src = heroSrc;
              img.alt = article.title;
              img.onerror = function() {
                if (imgWrap) imgWrap.style.display = 'none';
              };
              if (imgWrap) imgWrap.style.display = 'block';
            } else {
              if (imgWrap) imgWrap.style.display = 'none';
            }

            // 5. Interactive Fullscreen Lightbox & Image Expansion
            bodyElem.querySelectorAll('img').forEach(function(img) {
              if (img.classList.contains('article-bio-avatar')) return;
              img.style.cursor = 'zoom-in';
              img.title = 'Click to expand Full Screen';
              img.addEventListener('click', function(e) {
                e.preventDefault();
                openArticleLightbox(this.src, this.alt || this.getAttribute('alt') || '');
              });
            });

            var heroImgEl = document.getElementById('reader-hero-img');
            if (heroImgEl) {
              heroImgEl.style.cursor = 'zoom-in';
              heroImgEl.title = 'Click to expand Full Screen';
              heroImgEl.addEventListener('click', function(e) {
                e.preventDefault();
                openArticleLightbox(this.src, this.alt || this.getAttribute('alt') || '');
              });
            }



            const shareOrigin = (window.location.hostname === 'zaidamin.org') ? window.location.origin : 'https://zaidamin.org';
            const canonicalUrl = shareOrigin + '/article/' + encodeURIComponent(article.id);
            window.__canonicalArticleUrl = canonicalUrl;
            window.__currentArticleObj = article;

            const pageUrl = encodeURIComponent(canonicalUrl);

            const titleEnc = encodeURIComponent(article.title);

            const shareLi = document.getElementById('share-linkedin');

            const shareX = document.getElementById('share-x');

            if (shareLi) shareLi.href = 'https://www.linkedin.com/sharing/share-offsite/?url=' + pageUrl;

            if (shareX) shareX.href = 'https://twitter.com/intent/tweet?text=' + titleEnc + '&url=' + pageUrl;

          } else {

            document.getElementById('reader-title').textContent = 'Article Not Found';

            document.getElementById('reader-body').innerHTML = '<p>The requested article could not be located. <a href="/research#articles">Browse all articles &rarr;</a></p>';

          }

        } catch (err) {

          console.error(err);

          document.getElementById('reader-body').innerHTML = '<p>Error loading article. <a href="/research#articles">Back to Activity &amp; Project &rarr;</a></p>';

        }

      })();



      function copyArticleLink() {
        const targetUrl = window.__canonicalArticleUrl || window.location.href;
        navigator.clipboard.writeText(targetUrl).then(() => {
          const btn = document.getElementById('copy-btn-text');
          if (btn) {
            btn.textContent = 'Copied!';
            setTimeout(() => { btn.textContent = 'Copy Link'; }, 2500);
          }
        }).catch(() => {
          prompt('Copy article link:', targetUrl);
        });
      }

      function copyLinkedInPost() {
        const art = window.__currentArticleObj || {};
        const url = window.__canonicalArticleUrl || window.location.href;
        const title = art.title || (document.getElementById('reader-title') ? document.getElementById('reader-title').textContent : 'New Research Essay');
        const excerpt = (art.excerpt || '').trim();
        const readTime = art.reading_time || '5 min read';
        const rawTags = Array.isArray(art.tags) ? art.tags : [];
        const hashtags = rawTags
          .map(t => '#' + String(t).replace(/[^a-zA-Z0-9]+/g, ''))
          .filter(t => t.length > 2)
          .slice(0, 5);
        if (!hashtags.includes('#AcademicResearch')) hashtags.push('#AcademicResearch');
        const postLines = [
          title,
          '',
          excerpt ? excerpt : 'Reflections and empirical findings from our latest research.',
          '',
          'Read the full essay (' + readTime + '):',
          url,
          '',
          hashtags.join(' ')
        ];
        const postText = postLines.join('\\n');
        navigator.clipboard.writeText(postText).then(() => {
          const btn = document.getElementById('copy-li-post-text');
          if (btn) {
            btn.textContent = 'Post Copied!';
            setTimeout(() => { btn.textContent = 'Copy LinkedIn Post'; }, 2600);
          }
        }).catch(() => {
          prompt('Copy ready-to-post LinkedIn text:', postText);
        });
      }

      function openArticleLightbox(src, alt) {
        const lb = document.getElementById('article-image-lightbox');
        const img = document.getElementById('article-lightbox-img');
        const cap = document.getElementById('article-lightbox-caption');
        const dl = document.getElementById('article-lightbox-download');
        if (!lb || !img) return;

        img.src = src;
        img.alt = alt || 'Fullscreen Image View';
        if (cap) cap.textContent = (alt && !alt.startsWith('http') && !alt.startsWith('Figure: undefined')) ? alt : '';
        if (dl) dl.href = src;

        lb.classList.add('active');
        document.body.style.overflow = 'hidden';
      }

      function closeArticleLightbox() {
        const lb = document.getElementById('article-image-lightbox');
        if (!lb) return;
        lb.classList.remove('active');
        document.body.style.overflow = '';
        if (document.fullscreenElement) {
          document.exitFullscreen().catch(() => {});
        }
      }

      function toggleNativeFullscreen() {
        const lb = document.getElementById('article-image-lightbox');
        if (!document.fullscreenElement) {
          if (lb.requestFullscreen) lb.requestFullscreen();
          else if (lb.webkitRequestFullscreen) lb.webkitRequestFullscreen();
        } else {
          if (document.exitFullscreen) document.exitFullscreen();
        }
      }

      document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape') closeArticleLightbox();
      });
    </script>

""".replace("__PRELOADED_ARTICLE_ID__", preloaded_id_json)



    html += f"""

    <!-- Reading Progress Bar -->

    <div class="article-reading-progress-bar" id="reading-progress"></div>



    <main class="article-reader-container" id="article-reader-root">

      <!-- Article Header -->
      <header class="article-reader-hero">
        <h1 class="article-reader-title" id="reader-title">{ssr_title}</h1>



        <div class="article-reader-meta-row">

          <div class="article-author-cluster">

            <picture>

              <source srcset="/assets/images/dr-zaid.webp" type="image/webp">

              <img src="/assets/images/dr-zaid.png" alt="Dr. Zaid Amin" class="article-author-avatar" loading="lazy" decoding="async">

            </picture>

            <div>

              <div class="article-author-name">Dr. Zaid Amin</div>

              <div class="article-pub-date" id="reader-date">{ssr_date}</div>

            </div>

          </div>



          <div class="article-share-group">

            <a href="{ssr_li_href}" id="share-linkedin" target="_blank" rel="noopener" class="article-share-btn" title="Share on LinkedIn">

              <span>LinkedIn &nearr;</span>

            </a>

            <a href="{ssr_x_href}" id="share-x" target="_blank" rel="noopener" class="article-share-btn" title="Share on X (Twitter)">

              <span>X &nearr;</span>

            </a>

          </div>

        </div>



        <div id="reader-hero-img-wrap" style="display: none;">

          <img src="" alt="Hero Image" id="reader-hero-img" class="article-hero-banner" fetchpriority="high" decoding="async">

        </div>

      </header>



      <!-- Article Body Content -->

      <article class="article-reader-body" id="reader-body">

        <p style="text-align: center; color: #94a3b8; padding: 40px;">Loading article content...</p>

      </article>



      <!-- Author Bio Box -->

      <div class="article-author-bio-card">

        <picture>

          <source srcset="assets/images/dr-zaid.webp" type="image/webp">

          <img src="assets/images/dr-zaid.png" alt="Dr. Zaid Amin" class="article-bio-avatar" loading="lazy" decoding="async">

        </picture>

        <div>

          <h3 class="article-bio-name font-cinzel">Dr. Zaid Amin</h3>

          <div class="article-bio-role">Senior Lecturer &bull; INTI International University, Malaysia</div>

          <p class="article-bio-text">

            Computational researcher in Human-Computer Interaction (HCI), Behavior &amp; Social Computing, Digital Ethics, and AI Governance. Ph.D. in Computer Science from Universiti Kebangsaan Malaysia (UKM).

          </p>

        </div>

      </div>



      <!-- Navigation back to hub -->
      <div style="margin-top: 40px; text-align: center;">
        <a href="/research#articles" class="spotlight-btn btn-gold font-cinzel" style="text-decoration: none; display: inline-block;">
          &larr; Explore All Activity &amp; Articles
        </a>
      </div>
    </main>

    <!-- High-Definition Fullscreen Image Lightbox Modal -->
    <div id="article-image-lightbox" class="article-lightbox" role="dialog" aria-modal="true" aria-label="Fullscreen Image Viewer">
      <div class="article-lightbox-backdrop" onclick="closeArticleLightbox()"></div>
      <div class="article-lightbox-content">
        <button type="button" class="article-lightbox-close" onclick="closeArticleLightbox()" title="Close (Esc)">✕</button>
        <div class="article-lightbox-img-wrap">
          <img id="article-lightbox-img" src="" alt="Fullscreen Image View">
        </div>
        <div id="article-lightbox-caption" class="article-lightbox-caption"></div>
        <div class="article-lightbox-actions">
          <button type="button" class="article-lightbox-btn" onclick="toggleNativeFullscreen()" title="Toggle Browser Fullscreen">⛶ Full Screen Mode</button>
          <a id="article-lightbox-download" href="" target="_blank" rel="noopener noreferrer" class="article-lightbox-btn" download title="Open Original High-Res">↗ Open Original</a>
        </div>
      </div>
    </div>

    {reader_script}

"""

    html += get_page_footer(show_visitor_stats=False)

    return html





# ==============================================================================

# RESEARCH TEAM & SUPERVISION ROSTER (research-team.html)

# ==============================================================================

def generate_team_page():
    team_data = load_json("team.json")
    page_head = get_html_head(
        get_page_browser_title("team", "Research Team & Academic Supervision | Dr. Zaid Amin"),
        "Doctoral candidates, Master's by Research scholars, and international research collaborators under the academic supervision and mentorship of Dr. Zaid Amin at INTI International University."
    )
    page_header = get_page_header("team")

    def render_student_card(s, category):
        is_phd = category == "phd"
        photo_num = int(s.get("photo_num", s.get("no", 1)))
        
        # Supervisory Role
        role_str = s.get("role", "Main Supervisor")
        is_main = "Main" in role_str
        pip_class = "team-pip-gold" if is_main else "team-pip-cyan"
        role_badge_class = "team-role-main" if is_main else "team-role-co"
        
        # Degree / Program
        program_name = s.get("program") or s.get("degree") or ("Doctoral Research (Ph.D.)" if is_phd else "Master in Data Science")
        degree_badge = "Doctoral Research" if is_phd else program_name
        
        # Matriculation ID
        student_id = s.get("student_id", "")
        id_html = f'<span class="team-id-badge font-mono">ID: {escape_html(student_id)}</span>' if student_id else ""
        
        # Session Period
        period = s.get("period", "")
        
        # Thesis Title
        thesis = s.get("thesis_title", "").strip()
        inquiry_label = "DISSERTATION INQUIRY" if is_phd else "THESIS RESEARCH"
        
        # Status
        status = s.get("status", "Prepare for Proposal Defense")
        
        # Photo path
        photo = s.get("photo", f"/assets/images/team/student_{photo_num:02d}.svg")
        frame_class = "frame-phd" if is_phd else "frame-master"
        
        return f"""
          <article class="team-card team-card-{category}" data-category="{category}">
            <div class="team-card-top">
              <div class="team-avatar-frame {frame_class}">
                <img src="{photo}" alt="{escape_html(s['name'])}" class="team-avatar-img" width="76" height="76" loading="lazy" onerror="this.onerror=null; this.src='/assets/images/team/student_{photo_num:02d}.svg';">
              </div>
              <div class="team-identity-block">
                <div class="team-name-row">
                  <h3 class="team-person-name font-cinzel">{escape_html(s['name'])}</h3>
                  {id_html}
                </div>
                <div class="team-meta-ribbon">
                  <span class="team-role-badge {role_badge_class}">
                    <span class="team-role-pip {pip_class}"></span>
                    <span>{escape_html(role_str)}</span>
                  </span>
                  <span class="team-degree-tag">{escape_html(degree_badge)}</span>
                  <span class="team-session-tag font-mono">&bull; {escape_html(period)}</span>
                </div>
              </div>
            </div>

            <div class="team-inquiry-box">
              <div class="team-inquiry-kicker font-cinzel">{inquiry_label}</div>
              <p class="team-thesis-text">&ldquo;{escape_html(thesis)}&rdquo;</p>
            </div>

            <div class="team-card-footer">
              <div class="team-status-chip">
                <span class="team-status-dot"></span>
                <span>{escape_html(status)}</span>
              </div>
            </div>
          </article>
        """

    def render_collab_card(c):
        role = c.get('role', '').strip()
        period = c.get('period', '').strip()
        role_html = f'<span class="team-role-collab">{escape_html(role)}</span>' if role else ""
        period_bullet = "&bull; " if role else ""
        period_html = f'<span class="team-session-tag font-mono">{period_bullet}{escape_html(period)}</span>' if period else ""
        return f"""
          <article class="team-card team-card-collab" data-category="collaborator">
            <div class="team-card-top">
              <div class="team-avatar-frame frame-collab">
                <img src="{c['photo']}" alt="{escape_html(c['name'])}" class="team-avatar-img" width="76" height="76" loading="lazy" onerror="this.onerror=null; this.src='/assets/images/team/akbilek_seitmukhanbet.jpg';">
              </div>
              <div class="team-identity-block">
                <div class="team-name-row">
                  <h3 class="team-person-name font-cinzel">{escape_html(c['name'])}</h3>
                  <span class="team-badge font-cinzel">{escape_html(c.get('badge', 'Academic Collaborator'))}</span>
                </div>
                <div class="team-meta-ribbon">
                  {role_html}
                  {period_html}
                </div>
                <div class="team-inst-text">{escape_html(c.get('institution', ''))}</div>
              </div>
            </div>

            <div class="team-inquiry-box">
              <div class="team-inquiry-kicker font-cinzel">COLLABORATION FOCUS</div>
              <p class="team-thesis-text">&ldquo;{escape_html(c['focus'])}&rdquo;</p>
            </div>

            <div class="team-card-footer">
              <div class="team-status-chip">
                <span class="team-status-dot team-status-dot-gold"></span>
                <span>Active International Scholarly Partnership</span>
              </div>
            </div>
          </article>
        """

    # Render PhD cards
    phd_cards = "".join([render_student_card(s, "phd") for s in team_data.get("phd_students", [])])

    # Render Master cards
    master_cards = "".join([render_student_card(s, "master") for s in team_data.get("master_students", [])])

    # Render Collaborator cards
    collab_cards = "".join([render_collab_card(c) for c in team_data.get("collaborators", [])])

    team_script = """
    <script>
      function filterTeam(cat, btn) {
        document.querySelectorAll('.team-filter-pill, .subpage-menu-pill').forEach(function(b) {
          b.classList.remove('active');
          b.setAttribute('aria-selected', 'false');
        });
        if (btn) {
          btn.classList.add('active');
          btn.setAttribute('aria-selected', 'true');
        }
        var sections = document.querySelectorAll('.team-category-section');
        sections.forEach(function(sec) {
          if (cat === 'all' || sec.getAttribute('data-category') === cat) {
            sec.style.display = 'block';
          } else {
            sec.style.display = 'none';
          }
        });
      }

      window.addEventListener('DOMContentLoaded', function() {
        var hash = window.location.hash;
        if (hash === '#cat-phd') {
          var btn = document.querySelector('.team-filter-pill[onclick*="phd"]');
          if (btn) filterTeam('phd', btn);
        } else if (hash === '#cat-master') {
          var btn = document.querySelector('.team-filter-pill[onclick*="master"]');
          if (btn) filterTeam('master', btn);
        } else if (hash === '#cat-collaborator') {
          var btn = document.querySelector('.team-filter-pill[onclick*="collaborator"]');
          if (btn) filterTeam('collaborator', btn);
        }
      });
    </script>
    """

    meta = team_data.get("page_meta", {})
    eyebrow_text = meta.get("eyebrow", "").replace('✦', '').strip()
    eyebrow_html = f'<div class="subpage-eyebrow"><span class="eyebrow-dot">&bull;</span> {eyebrow_text}</div>' if eyebrow_text else ''
    title_text = meta.get("title", "Research Team & Supervision")
    subtitle_text = meta.get("subtitle", "Doctoral candidates, Master's by Research scholars, and international research collaborators under the academic supervision and mentorship of Dr. Zaid Amin at INTI International University.")

    statement_text = team_data.get("statement", "").strip()
    statement_html = ""
    if statement_text:
        statement_html = f"""
      <div class="team-statement-box">
        <div class="team-statement-eyebrow font-cinzel">LABORATORY RESEARCH STATEMENT</div>
        <p class="team-statement-text">
          &ldquo;{statement_text}&rdquo;
        </p>
      </div>
        """

    phd_count = len(team_data.get("phd_students", []))
    master_count = len(team_data.get("master_students", []))
    collab_count = len(team_data.get("collaborators", []))
    total_count = phd_count + master_count + collab_count

    cta = team_data.get("cta_banner", {})
    cta_eyebrow = cta.get("eyebrow", "Postgraduate Admissions & Supervision").replace('✦', '').replace('✧', '').strip()
    cta_title = cta.get("title", "Interested in Joining Our Research Lab?")
    cta_desc = cta.get("description", "Dr. Zaid Amin is actively seeking self-driven Ph.D. and Master's candidates interested in Human-Computer Interaction, AI Governance, Multimodal Foundation Models, and Cognitive Attention Systems.")
    cta_p_raw = cta.get("primary_btn_text", "View Open Topics & How to Apply")
    cta_p_url = cta.get("primary_btn_url", "prospective-students.html")
    cta_s_raw = cta.get("secondary_btn_text", "Submit Research Inquiry")
    cta_s_url = cta.get("secondary_btn_url", "mailto:zaid.amin@newinti.edu.my")
    clean_p_text = re.sub(r'\s*(?:→|->|â†’|&rarr;|\s)+$', '', cta_p_raw).strip() or "View Open Topics & How to Apply"
    clean_s_text = re.sub(r'\s*(?:↗|â†—|&nearr;|\s)+$', '', cta_s_raw).strip() or "Submit Research Inquiry"

    team_nav_bar_html = render_page_menu_bar("team", counts={"all": total_count, "phd": phd_count, "master": master_count, "collaborator": collab_count})
    body_html = f"""
    <!-- Subpage Content: Research Team & Supervision Roster -->
    <div class="subpage-container team-page-container">
      <div class="pub-gallery-hero team-hero-header">
        {eyebrow_html}
        <h1 class="pub-gallery-title font-cinzel">{title_text}</h1>
        <p class="pub-gallery-subtitle">
          {subtitle_text}
        </p>
      </div>

      <!-- Category Filter Controls -->
      {team_nav_bar_html}

      <!-- SECTION 1: PhD Students -->
      <section class="team-category-section" id="cat-phd" data-category="phd">
        <div class="team-category-header">
          <div class="team-category-title-wrap">
            <h2 class="team-category-title font-cinzel">Doctoral Research Candidates (Ph.D.)</h2>
          </div>
          <span class="team-category-count font-cinzel">{phd_count} Active Candidates</span>
        </div>
        <div class="team-grid-2col">
          {phd_cards}
        </div>
      </section>

      <!-- SECTION 2: Master Students -->
      <section class="team-category-section" id="cat-master" data-category="master">
        <div class="team-category-header">
          <div class="team-category-title-wrap">
            <h2 class="team-category-title font-cinzel">Postgraduate Research Scholars (Master's)</h2>
          </div>
          <span class="team-category-count font-cinzel">{master_count} Active Scholars</span>
        </div>
        <div class="team-grid-2col">
          {master_cards}
        </div>
      </section>

      <!-- SECTION 3: Collaborators -->
      <section class="team-category-section" id="cat-collaborator" data-category="collaborator">
        <div class="team-category-header">
          <div class="team-category-title-wrap">
            <h2 class="team-category-title font-cinzel">International Academic Collaborators</h2>
          </div>
          <span class="team-category-count font-cinzel">{collab_count} Senior Research Partners</span>
        </div>
        <div class="team-grid-2col">
          {collab_cards}
        </div>
      </section>

      <!-- Supervision & Laboratory Inquiries CTA -->
      <div class="team-cta-banner">
        <div class="team-cta-content">
          <span class="team-cta-eyebrow font-cinzel">{cta_eyebrow}</span>
          <h3 class="team-cta-title font-cinzel">{cta_title}</h3>
          <p class="team-cta-desc">{cta_desc}</p>
          <div class="team-cta-btns">
            <a href="{cta_p_url}" class="team-cta-btn-primary font-cinzel">
              <span class="pub-btn-icon-box"><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="16" y1="13" x2="8" y2="13"></line><line x1="16" y1="17" x2="8" y2="17"></line></svg></span>
              <span>{clean_p_text}</span>
              <span class="pub-btn-arrow">&nearr;</span>
            </a>
            <a href="{cta_s_url}" class="team-cta-btn-secondary font-cinzel">
              <span class="pub-btn-icon-box"><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect width="20" height="16" x="2" y="4" rx="2"></rect><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"></path></svg></span>
              <span>{clean_s_text}</span>
              <span class="pub-btn-arrow">&nearr;</span>
            </a>
          </div>
        </div>
      </div>
    </div>
    """

    return page_head + page_header + body_html + team_script + get_page_footer()

def generate_cms_portal_page():

    return """<!DOCTYPE html>

<html lang="en">

<head>

  <meta charset="UTF-8">

  <meta name="viewport" content="width=device-width, initial-scale=1.0">

  <!-- Force HTTPS Protocol & Auto-Upgrade Insecure Resources -->

  <meta http-equiv="Content-Security-Policy" content="upgrade-insecure-requests">

  <script>

    if (location.protocol === 'http:' && location.hostname !== 'localhost' && location.hostname !== '127.0.0.1') {{

      location.replace('https://' + location.hostname + location.pathname + location.search + location.hash);

    }}

  </script>

  <title>CMS Studio Portal • Dr. Zaid Amin</title>

  <link rel="icon" type="image/png" href="../favicon-32x32.png">

  <link rel="preconnect" href="https://fonts.googleapis.com">

  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>

  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">

  <style>

    * { box-sizing: border-box; }

    body {

      background: radial-gradient(circle at 50% 20%, #06182c 0%, #020b14 70%);

      color: #e2e8f0;

      min-height: 100vh;

      display: flex;

      flex-direction: column;

      justify-content: center;

      align-items: center;

      font-family: 'Inter', -apple-system, sans-serif;

      margin: 0;

      padding: 24px;

    }

    .cms-bridge-card {

      max-width: 640px;

      width: 100%;

      background: rgba(8, 23, 38, 0.9);

      border: 1px solid rgba(212, 175, 55, 0.35);

      border-radius: 16px;

      padding: 44px 40px;

      box-shadow: 0 24px 64px rgba(0, 0, 0, 0.7), 0 0 32px rgba(56, 189, 248, 0.1);

      backdrop-filter: blur(12px);

      text-align: center;

      position: relative;

    }

    .cms-bridge-emblem {

      width: 64px;

      height: 64px;

      margin: 0 auto 20px;

      border-radius: 50%;

      background: linear-gradient(135deg, rgba(212, 175, 55, 0.2), rgba(56, 189, 248, 0.2));

      border: 1px solid rgba(212, 175, 55, 0.5);

      display: flex;

      align-items: center;

      justify-content: center;

      color: #fce09b;

      box-shadow: 0 0 24px rgba(212, 175, 55, 0.3);

    }

    .cms-bridge-title {

      font-family: 'Cinzel', serif;

      font-size: 1.85rem;

      color: #fce09b;

      margin: 0 0 8px;

      letter-spacing: 0.05em;

    }

    .cms-bridge-subtitle {

      color: #94a3b8;

      font-size: 0.85rem;

      margin: 0 0 28px;

      text-transform: uppercase;

      letter-spacing: 0.12em;

    }

    .cms-status-box {

      background: rgba(2, 11, 20, 0.85);

      border: 1px solid rgba(255, 255, 255, 0.08);

      border-radius: 12px;

      padding: 20px;

      margin-bottom: 28px;

      text-align: left;

    }

    .cms-status-header {

      display: flex;

      align-items: center;

      justify-content: space-between;

      margin-bottom: 12px;

    }

    .status-badge {

      display: inline-flex;

      align-items: center;

      gap: 8px;

      font-size: 0.82rem;

      padding: 5px 12px;

      border-radius: 20px;

      background: rgba(34, 197, 94, 0.15);

      border: 1px solid rgba(34, 197, 94, 0.4);

      color: #4ade80;

    }

    .status-badge.offline {

      background: rgba(239, 68, 68, 0.15);

      border-color: rgba(239, 68, 68, 0.4);

      color: #f87171;

    }

    .pulse-dot {

      width: 8px;

      height: 8px;

      border-radius: 50%;

      background: #4ade80;

      box-shadow: 0 0 8px #4ade80;

      animation: pulse 2s infinite;

    }

    .pulse-dot.red {

      background: #f87171;

      box-shadow: 0 0 8px #f87171;

      animation: none;

    }

    @keyframes pulse {

      0% { opacity: 1; transform: scale(1); }

      50% { opacity: 0.4; transform: scale(1.2); }

      100% { opacity: 1; transform: scale(1); }

    }

    .cms-note {

      font-size: 0.9rem;

      color: #cbd5e1;

      line-height: 1.6;

      margin: 0;

    }

    .cms-btn-primary {

      display: block;

      width: 100%;

      padding: 15px 24px;

      background: linear-gradient(135deg, #d4af37 0%, #b89628 100%);

      color: #020b14;

      font-family: 'Cinzel', serif;

      font-weight: 700;

      font-size: 1.05rem;

      letter-spacing: 0.05em;

      border-radius: 8px;

      text-decoration: none;

      box-shadow: 0 8px 24px rgba(212, 175, 55, 0.35);

      transition: all 0.25s ease;

      margin-bottom: 14px;

    }

    .cms-btn-primary:hover {

      background: linear-gradient(135deg, #fce09b 0%, #d4af37 100%);

      transform: translateY(-2px);

      box-shadow: 0 12px 28px rgba(212, 175, 55, 0.5);

    }

    .cms-btn-secondary {

      display: inline-block;

      color: #94a3b8;

      font-size: 0.88rem;

      text-decoration: none;

      padding: 8px 16px;

      transition: color 0.2s ease;

    }

    .cms-btn-secondary:hover {

      color: #fce09b;

    }

    .quick-start-code {

      background: rgba(0, 0, 0, 0.5);

      border: 1px dashed rgba(212, 175, 55, 0.3);

      padding: 12px 16px;

      border-radius: 8px;

      font-family: monospace;

      font-size: 0.85rem;

      color: #38bdf8;

      margin: 14px 0 0;

    }

  </style>

</head>

<body>

  <div class="cms-bridge-card">

    <div class="cms-bridge-emblem">

      <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">

        <path d="M12 20h9"/>

        <path d="M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z"/>

      </svg>

    </div>

    

    <h1 class="cms-bridge-title">Academic CMS Studio</h1>

    <p class="cms-bridge-subtitle">Secure Local Editorial &amp; Authoring Environment</p>

    

    <div class="cms-status-box">

      <div class="cms-status-header">

        <span style="font-size:0.85rem; color:#94a3b8; font-weight:600;">STUDIO ENVIRONMENT</span>

        <span id="status-pill" class="status-badge">

          <span class="pulse-dot"></span> Checking Local Server...

        </span>

      </div>

      <p class="cms-note">

        Dr. Zaid Amin's Editorial CMS runs inside your local workspace at <strong style="color:#fce09b;">http://localhost:8000/cms.html</strong> to protect your website datasets and ensure private, authenticated authoring before publishing live.

      </p>

      <div class="quick-start-code" id="start-hint">

        Click below to launch your editor, or run <strong>open_cms.bat</strong> on your computer.

      </div>

    </div>

    

    <a id="cms-launch-btn" href="http://localhost:8000/cms.html" class="cms-btn-primary">

      Open Local CMS Editor &rarr;

    </a>

    

    <a href="../index.html" class="cms-btn-secondary">

      &larr; Return to Public Website (zaidamin.org)

    </a>

  </div>



  <script>

    // Live probe to verify if localhost:8000 preview server is active

    fetch('http://localhost:8000/api/auth', { method: 'GET', mode: 'no-cors' })

      .then(() => {

        const pill = document.getElementById('status-pill');

        if (pill) {

          pill.className = 'status-badge';

          pill.innerHTML = '<span class="pulse-dot"></span> Active on Port 8000';

        }

        const hint = document.getElementById('start-hint');

        if (hint) {

          hint.innerHTML = '✓ Local server is active. Click the button above to enter CMS Studio.';

          hint.style.borderColor = 'rgba(34, 197, 94, 0.4)';

          hint.style.color = '#86efac';

        }

      })

      .catch(() => {

        const pill = document.getElementById('status-pill');

        if (pill) {

          pill.className = 'status-badge offline';

          pill.innerHTML = '<span class="pulse-dot red"></span> Local Server Inactive';

        }

        const hint = document.getElementById('start-hint');

        if (hint) {

          hint.innerHTML = 'To start: double-click <strong>open_cms.bat</strong> in your project folder.';

        }

      });

  </script>

</body>

</html>

"""



def build_all():

    print("Compiling Golden Ratio Standard Academic Site for zaidamin.org...")

    DIST_DIR.mkdir(parents=True, exist_ok=True)

    articles_data = load_visible_articles()
    ensure_og_social_cards(articles_data)



    pages = {

        "index.html": generate_golden_ratio_home(),

        "publications.html": generate_publications_page(),

        "articles.html": generate_articles_hub_page(),

        "article.html": generate_article_reader_page(),

        "research.html": generate_research_page(),

        "prospective-students.html": generate_supervision_page(),

        "research-team.html": generate_team_page(),

        "team.html": generate_team_page(),

        "talks.html": generate_talks_page(),

        "cv.html": generate_cv_page()

    }



    for filename, content in pages.items():
        content = normalize_asset_paths(content)
        pages[filename] = content

        with open(DIST_DIR / filename, "w", encoding="utf-8") as f:

            f.write(content)

        # Keep at workspace root for immediate preview

        with open(BASE_DIR / filename, "w", encoding="utf-8") as f:

            f.write(content)

        print(f"  Compiled: {filename} ({len(content)} chars)")



    # Minify CSS for ultra-fast global delivery
    css_src = ASSETS_DIR / "css" / "style.css"
    if css_src.exists():
        with open(css_src, "r", encoding="utf-8") as f:
            raw_css = f.read()
        min_css = minify_css(raw_css)
        with open(ASSETS_DIR / "css" / "style.min.css", "w", encoding="utf-8") as f:
            f.write(min_css)
        print(f"  Minified CSS: {len(raw_css)/1024:.1f} KB -> {len(min_css)/1024:.1f} KB ({((len(raw_css)-len(min_css))/len(raw_css))*100:.1f}% reduction)")

        # Minify JavaScript production bundles
        for js_file in ["main.js", "instant-nav.js"]:
            js_src_file = ASSETS_DIR / "js" / js_file
            if js_src_file.exists():
                with open(js_src_file, "r", encoding="utf-8") as f:
                    raw_js = f.read()
                min_js = minify_js(raw_js)
                min_js_name = js_file.replace(".js", ".min.js")
                with open(ASSETS_DIR / "js" / min_js_name, "w", encoding="utf-8") as f:
                    f.write(min_js)
                pct_saved = ((len(raw_js) - len(min_js)) / len(raw_js)) * 100 if raw_js else 0
                print(f"  Minified JS ({min_js_name}): {len(raw_js)/1024:.1f} KB -> {len(min_js)/1024:.1f} KB ({pct_saved:.1f}% reduction)")

    # Copy assets safely (dirs_exist_ok=True prevents WinError 32 file lock on Windows)
    dist_assets = DIST_DIR / "assets"
    dist_assets.mkdir(parents=True, exist_ok=True)
    shutil.copytree(ASSETS_DIR, dist_assets, dirs_exist_ok=True)

    # Copy data directory safely (dirs_exist_ok=True prevents WinError 32 file lock on Windows)
    dist_data = DIST_DIR / "data"
    dist_data.mkdir(parents=True, exist_ok=True)
    shutil.copytree(DATA_DIR, dist_data, dirs_exist_ok=True)



    # Note: root cms.html is strictly offline/local only for security.

    # We generate a secure CMS Portal bridge for /cms and dist/cms.html

    cms_portal_html = normalize_asset_paths(generate_cms_portal_page())

    with open(DIST_DIR / "cms.html", "w", encoding="utf-8") as f:

        f.write(cms_portal_html)



    # Generate Clean URL Folders (e.g. /publications/index.html so .html is stripped from address bar)

    clean_routes = {

        "publications": pages["publications.html"],

        "articles": pages["articles.html"],

        "article": pages["article.html"],

        "research": pages["research.html"],

        "prospective-students": pages["prospective-students.html"],

        "research-team": pages["research-team.html"],

        "team": pages["research-team.html"],

        "talks": pages["talks.html"],

        "cv": pages["cv.html"],

        "cms": cms_portal_html

    }

    for route_name, page_content in clean_routes.items():
        page_content = normalize_asset_paths(page_content)

        route_dist = DIST_DIR / route_name

        route_dist.mkdir(parents=True, exist_ok=True)

        with open(route_dist / "index.html", "w", encoding="utf-8") as f:

            f.write(page_content)

        route_base = BASE_DIR / route_name

        route_base.mkdir(parents=True, exist_ok=True)

        with open(route_base / "index.html", "w", encoding="utf-8") as f:

            f.write(page_content)



    # Generate Static Per-Article Clean Routes with Dedicated Open Graph Tags (/article/<slug>/)
    active_slugs = {str(a.get("id") or "").strip() for a in articles_data if a.get("id")}
    art_root_dir = DIST_DIR / "article"
    if art_root_dir.exists():
        for existing_dir in art_root_dir.iterdir():
            if existing_dir.is_dir() and existing_dir.name not in active_slugs:
                shutil.rmtree(existing_dir, ignore_errors=True)

    article_routes_count = 0
    for art in articles_data:
        slug = str(art.get("id") or "").strip()
        if not slug or "/" in slug or "\\" in slug:
            continue
        art_html = normalize_asset_paths(generate_article_reader_page(preloaded_article=art))
        art_route_dir = DIST_DIR / "article" / slug
        art_route_dir.mkdir(parents=True, exist_ok=True)
        with open(art_route_dir / "index.html", "w", encoding="utf-8") as f:
            f.write(art_html)
        article_routes_count += 1
    print(f"  Compiled: {article_routes_count} per-article OpenGraph routes (/article/<slug>/)")

    # Copy CNAME, favicon, BibTeX, site.webmanifest

    for extra in [".nojekyll", "CNAME", "favicon.ico", "favicon-16x16.png", "favicon-32x32.png", "apple-touch-icon.png", "android-chrome-192x192.png", "android-chrome-512x512.png", "favicon.png", "faviconzaid.png", "site.webmanifest", "data/publications.bib"]:

        src = BASE_DIR / extra

        if src.exists():

            shutil.copy(src, DIST_DIR / Path(extra).name)



    print("Golden Ratio build complete!")



if __name__ == "__main__":

    build_all()


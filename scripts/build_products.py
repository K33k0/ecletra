"""Generate product pages (dist/<slug>/index.html) from the PRODUCTS data below.

Add a new app by adding an entry to PRODUCTS and running:
    python scripts/build_products.py && python scripts/sync_releases.py
The release script then fills in the live version, download link and changelog.
"""
from __future__ import annotations

import html
from pathlib import Path

DIST = Path(__file__).resolve().parent.parent / "dist"
MAIL = "hello@forthewynne.uk"
LI = "https://www.linkedin.com/in/forthewynne/"
GH = "https://github.com/K33k0"
BEACON = "<script defer src=\"https://static.cloudflareinsights.com/beacon.min.js\" data-cf-beacon='{\"token\": \"ce44a38f8f744c658f5ac2a74278baee\"}'></script>"

ANDROID_INSTALL = [
    ("Download the APK", "Tap <strong>Download for Android</strong> on this page. Your browser may warn that this type of file can harm your device. That's a standard Android message for any app that doesn't come from Google Play. Choose <strong>Download anyway</strong>."),
    ("Allow your browser to install apps", "Open the downloaded file. The first time, Android asks you to allow installs from your browser or file manager. Tap <strong>Settings</strong>, switch on <strong>Allow from this source</strong>, then go back."),
    ("Install", "Tap <strong>Install</strong>. Google Play Protect may offer to scan the app; let it, then tap <strong>Install</strong> again if asked."),
    ("Open and allow permissions", "Open the app. It explains each permission when it asks for it (see below)."),
]

PRODUCTS = [
    {
        "slug": "runzone",
        "name": "RunZone",
        "repo": "K33k0/Run-tracker",
        "status": "Android · Early release",
        "tagline": "Run at the right effort.",
        "lead": "RunZone is a running app for Android that keeps you in your heart-rate zone. Pair a Bluetooth chest strap, pick a target zone, and it tells you with a beep or a buzz the moment you drift too hard or too easy.",
        "use_case": "Training for a 10K and always going out too fast? Set Zone 2 and RunZone nudges you to ease off before you burn out, without you having to stare at your watch.",
        "desc": "A running app for Android that keeps you in your heart-rate zone, then explains each run in plain English.",
        "features": [
            ("Alerts you can feel", "A sound and a vibration when you leave your target zone, repeating until you're back in range. Optional beeps can follow the rhythm of your heart rate."),
            ("Understand every run", "“How it went” sums up your pacing, hills, time in zone and heart-rate drift in plain English, so the graphs make sense."),
            ("Know when to push", "Every run with heart rate gets a load score. A daily verdict (Fresh, Balanced, Building, Take it easy or Overreaching) tells you how hard to go today."),
            ("Zones that fit you", "RunZone finds your maximum heart rate from your runs and suggests zone boundaries you can apply in one tap."),
            ("Share or export", "Turn a run into a clean image for social posts, or export FIT files for Strava, Smashrun and Runalyze."),
            ("Your runs stay on your phone", "No account needed. Back up everything to one file and restore it on a new phone."),
        ],
        "requirements": [
            "Android 8.0 or newer",
            "GPS on your phone",
            "Optional: a Bluetooth heart-rate monitor that uses the standard Bluetooth heart-rate service (most chest straps do; some watches can broadcast in this mode)",
        ],
        "permissions": [
            ("Location", "Records your route, distance and pace, including with the screen off."),
            ("Nearby devices (Bluetooth)", "Connects to your heart-rate monitor."),
            ("Physical activity", "Helps auto-pause and step cadence."),
            ("Notifications", "Run controls on your lock screen, and new-version alerts."),
        ],
        "updates": "RunZone checks for new versions itself. When one is ready you'll get a notification, or go to <strong>Settings → App updates → Check for updates</strong>. Installing an update keeps your runs.",
        "screens": [
            ("/assets/screens/runzone-run-details", "Run details: 6.51 km in 35 minutes, with a plain-English summary of how the run went"),
            ("/assets/screens/runzone-analytics", "Analytics: fitness, fatigue and form over 12 weeks, with today's training verdict"),
            ("/assets/screens/runzone-heart-rate", "Heart rate: your route map and effort beat by beat, with what it means"),
            ("/assets/screens/runzone-run", "Run: live heart rate, target zone and GPS before you start"),
            ("/assets/screens/runzone-share", "Share your run: an image card in post, story or square shapes"),
            ("/assets/screens/runzone-settings", "Settings: heart-rate zones, morning HRV check and zone beeps"),
        ],
        "screens_note": "Real screens from RunZone with example runs.",
        "shot_h": 867,
        "illustration": None,
        "faqs": [
            ("Do I need a heart-rate monitor?", "No. GPS tracking, pace and distance work on their own. You need a Bluetooth heart-rate monitor for zone alerts and the heart-rate analysis."),
            ("Will it work with my watch?", "Only if your watch can broadcast heart rate as a standard Bluetooth sensor. Many Garmin, Polar and Coros watches have a “broadcast heart rate” mode. A chest strap is the most reliable option."),
            ("Does it work without signal?", "Yes. GPS recording works offline. Only uncached map tiles and update checks need the internet."),
            ("Why isn't it on Google Play?", "Not yet. For now it's distributed directly, which is why Android asks you to allow the install."),
            ("Will I lose my runs if I uninstall?", "Yes. Uninstalling deletes everything stored on the phone. Use <strong>Settings → Your data → Back up</strong> first, or simply install updates over the top."),
        ],
    },
    {
        "slug": "zelo",
        "name": "Zelo",
        "repo": "K33k0/zelo",
        "status": "Android · Beta",
        "tagline": "Turn effort into progress.",
        "lead": "Zelo is a challenge planner for Android built around one question: what do I need to do today to finish on time? Set a goal and a deadline, log what you do, and Zelo keeps today's target honest.",
        "use_case": "Signed up to walk 100 km for charity this month? Tell Zelo the goal and the date. Miss a couple of days and it spreads what's left across the days you have, so you always know today's number.",
        "desc": "A challenge planner for Android that tells you what to do today to finish on time, and adjusts when life gets in the way.",
        "features": [
            ("Today's number", "Each challenge shows exactly how much is left for today, based on what you've done and the days remaining."),
            ("Catch-up planner", "Behind? Keep the deadline and spread the remaining effort, or let Zelo suggest a realistic new finish date. You preview it before anything changes."),
            ("Flexible schedules", "Choose training days and rest days, or aim for a number of sessions a week, such as three gym visits."),
            ("Reminders only when needed", "A nudge at the time you choose, but only if there's still work to do. Rest days and finished goals stay quiet."),
            ("One-tap logging", "A home-screen widget shows what's left and logs progress without opening the app."),
            ("See where you're heading", "Charts compare your actual effort with the plan and estimate your finish date, with streaks and a consistency calendar."),
            ("Share your progress", "Turn a challenge into a story-sized image for Instagram, Snapchat or a group chat. It shows your progress, never your notes."),
            ("Updates itself", "Zelo checks for new versions and installs them when you say so, after verifying each download."),
        ],
        "requirements": ["Android 8.0 or newer", "No account needed", "Internet only for optional update checks"],
        "permissions": [
            ("Notifications (optional)", "Only asked for when you switch on reminders."),
            ("Internet", "Used only to check for and download Zelo updates. Your challenges never leave your phone."),
            ("Install updates", "Lets Android offer to install an update you chose."),
        ],
        "updates": "From version 2.5.0, Zelo updates itself. It checks for new versions up to twice a day, or go to <strong>Settings → Check for updates</strong>. Each download is verified before Android asks you to confirm, and your progress is kept. On an older version? Install the latest from this page over the top. Don't uninstall first.",
        "screens": [
            ("/assets/screens/zelo-today", "Today: 100 reps left on a November pushups challenge, and 3 km on a daily walking goal"),
            ("/assets/screens/zelo-challenge-detail", "Challenge detail: 2,800 of 3,000 reps, with actual against planned effort and an estimated finish date"),
            ("/assets/screens/zelo-insights", "Insights: a weekly review of each challenge and effort by time of day"),
            ("/assets/screens/zelo-share-card", "Share your progress: a story-sized card showing 93% complete, a 6-day streak and 2 days left"),
            ("/assets/screens/zelo-settings-updates", "Settings: automatic backup, in-app update checks and the home-screen widget"),
        ],
        "screens_note": "Real screens from Zelo 2.5.0.",
        "illustration": None,
        "faqs": [
            ("Can I share my progress?", "Yes. Open a challenge and tap <strong>Share progress</strong> (or <strong>Share your win</strong> when it's done) to make an image for any app on your phone. Notes are never included."),
            ("Do I need an account or internet?", "No account, ever. Zelo works fully offline; it only goes online to check for updates, which you can turn off in Settings."),
            ("What kinds of challenges work?", "Anything you can count: pages read, kilometres walked, press-ups, hours practised, savings. Link a charity or event page if your challenge has one."),
            ("What if I change phones?", "Use <strong>Settings → Export</strong>, or turn on automatic backups to a folder such as Google Drive, then restore on the new phone."),
            ("Why isn't it on Google Play?", "Not yet. Zelo is in beta and distributed directly, which is why Android asks you to allow the install."),
        ],
    },
]


def head(title, desc, path):
    return (
        '<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<meta name="theme-color" content="#fafaff" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#0f1123" media="(prefers-color-scheme: dark)">'
        f'<meta name="color-scheme" content="light dark"><title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">'
        f'<link rel="canonical" href="https://forthewynne.uk{path}">'
        '<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg"><link rel="manifest" href="/manifest.webmanifest"><link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">'
        '<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png"><link rel="preload" href="/assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/style.css">'
        f'<meta property="og:type" content="website"><meta property="og:url" content="https://forthewynne.uk{path}"><meta property="og:title" content="{html.escape(title)}">'
        f'<meta property="og:description" content="{html.escape(desc)}"><meta property="og:image" content="https://forthewynne.uk/assets/social-card.png"><meta name="twitter:card" content="summary_large_image">'
        '</head>\n'
    )


LOGO = ('<a class="wordmark" href="/" aria-label="For The Wynne home"><picture><source srcset="/assets/ftw-tight-dark.svg" media="(prefers-color-scheme: dark)">'
        '<img src="/assets/ftw-tight.svg" alt="FTW" width="113" height="40"></picture></a>')
HEADER = (f'<body><a class="skip-link" href="#main">Skip to content</a><header>{LOGO}<nav aria-label="Main navigation">'
          '<a href="/#work">Software</a><a href="/#about">About</a>'
          f'<a class="nav-link" href="{GH}" target="_blank" rel="noopener noreferrer">GitHub <span aria-hidden="true">↗</span></a></nav></header>\n')
FOOTER = (f'<footer>{LOGO}<span class="footer-links"><a href="mailto:{MAIL}">{MAIL}</a>'
          f'<a href="{LI}" target="_blank" rel="noopener noreferrer">LinkedIn</a><a href="{GH}" target="_blank" rel="noopener noreferrer">GitHub</a>'
          '<a href="https://ko-fi.com/ftwynne" target="_blank" rel="noopener noreferrer">Ko-fi</a><a href="/privacy/">Privacy</a></span><small>© 2026 Kieran Wynne · For The Wynne</small></footer>' + BEACON + '</body></html>\n')


def download_block(p):
    s = p["slug"]
    return (f'<div class="download"><a class="button" data-release="{s}:apk" href="https://github.com/{p["repo"]}/releases/latest">Download for Android <span>↓</span></a>'
            f'<p class="download-meta">Version <span data-release="{s}:version">latest</span> · released <span data-release="{s}:date">recently</span> · Android 8.0+ · free</p>'
            f'<p class="download-alt"><a href="#install">How to install</a> · <a href="https://github.com/{p["repo"]}" target="_blank" rel="noopener noreferrer">Source on GitHub ↗</a></p><p class="download-alt">Enjoying {p["name"]}? <a href="https://ko-fi.com/ftwynne" target="_blank" rel="noopener noreferrer">Buy me a coffee ↗</a></p></div>')


def page(p):
    s, n = p["slug"], p["name"]
    out = [head(f"{n} — {p['tagline']} | For The Wynne", p["desc"], f"/{s}/"), HEADER, '<main id="main" class="product">']
    # Hero
    out.append(f'<section class="product-hero"><div><p class="eyebrow"><a href="/#work">SOFTWARE</a> / {n.upper()}</p>'
               f'<h1>{n}<span class="pink">.</span></h1><p class="product-tagline">{html.escape(p["tagline"])}</p>'
               f'<p class="product-lead">{html.escape(p["lead"])}</p><span class="pill">{html.escape(p["status"])}</span>{download_block(p)}</div>')
    if p["screens"]:
        imgs = "".join(f'<img src="{src}-sm.webp" srcset="{src}-sm.webp 390w, {src}.webp 780w" sizes="(max-width:600px) 42vw, 240px" alt="{html.escape(alt)}" width="390" height="{p.get('shot_h', 737)}" loading="{"eager" if i == 0 else "lazy"}">'
                       for i, (src, alt) in enumerate(p["screens"][:2]))
        out.append(f'<div class="shots">{imgs}<p class="shots-note">{html.escape(p.get("screens_note", "Real screens."))}</p></div></section>')
    else:
        src, alt, w, h = p["illustration"]
        out.append(f'<div class="shots shots-illustration"><img src="{src}" alt="{html.escape(alt)}" width="{w}" height="{h}"><p class="shots-note">Illustration. Screenshots coming soon.</p></div></section>')
    # Use case
    out.append(f'<section class="use-case"><p class="eyebrow">FOR EXAMPLE</p><p>{html.escape(p["use_case"])}</p></section>')
    # Gallery of every screen when there are more than the hero shows
    gallery = ""
    if len(p["screens"]) > 2:
        figs = "".join(f'<figure><img src="{src}-sm.webp" srcset="{src}-sm.webp 390w, {src}.webp 780w" sizes="220px" alt="{html.escape(alt)}" width="390" height="{p.get('shot_h', 737)}" loading="lazy"><figcaption>{html.escape(alt.split(":")[0])}</figcaption></figure>'
                       for src, alt in p["screens"])
        gallery = f'<section class="gallery" aria-labelledby="gallery-title"><p class="eyebrow">TAKE A LOOK</p><h2 id="gallery-title">Screens</h2><div class="gallery-strip" tabindex="0" aria-label="Screenshots, scroll sideways">{figs}</div></section>'
    # Features
    feats = "".join(f'<article><h3>{html.escape(t)}</h3><p>{html.escape(d)}</p></article>' for t, d in p["features"])
    out.append(f'<section class="features"><p class="eyebrow">WHAT IT DOES</p><h2>What you get</h2><div class="feature-grid">{feats}</div></section>')
    out.append(gallery)
    # Install
    steps = "".join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t, d in ANDROID_INSTALL)
    reqs = "".join(f"<li>{html.escape(r)}</li>" for r in p["requirements"])
    perms = "".join(f'<li><strong>{html.escape(t)}:</strong> {html.escape(d)}</li>' for t, d in p["permissions"])
    out.append(f'<section class="install" id="install"><p class="eyebrow">GET STARTED</p><h2>Install {n}</h2>'
               f'<div class="install-grid"><div><ol class="steps">{steps}</ol>'
               f'<h3>Updating</h3><p>{p["updates"]}</p></div>'
               f'<aside><h3>You&rsquo;ll need</h3><ul>{reqs}</ul><h3>Permissions</h3><ul>{perms}</ul>'
               f'<h3>Something not working?</h3><ul><li><strong>“App not installed”:</strong> you may have an older test build signed differently. Back up your data, uninstall it, then install again.</li>'
               f'<li><strong>Can&rsquo;t find the file:</strong> open your browser&rsquo;s Downloads, or the Files app → Downloads.</li>'
               f'<li><strong>Still stuck:</strong> email <a href="mailto:{MAIL}">{MAIL}</a>.</li></ul></aside></div></section>')
    # FAQ
    faqs = "".join(f'<details><summary>{html.escape(q)}</summary><p>{a}</p></details>' for q, a in p["faqs"])
    out.append(f'<section class="faq"><p class="eyebrow">QUESTIONS</p><h2>FAQs</h2>{faqs}</section>')
    # Privacy
    out.append(f'<section class="product-privacy"><p class="eyebrow">PRIVACY</p><h2>Your data</h2>'
               f'<p>{n} has no account, advertising or analytics, and your data stays on your phone unless you choose to export or share it.</p>'
               f'<a class="text-link" href="/privacy/{s}/">Read the {n} privacy policy <span>→</span></a></section>')
    # Changelog
    out.append(f'<section class="changelog" id="changelog"><p class="eyebrow">WHAT&rsquo;S NEW</p><h2>Changelog</h2><!--changelog:{s}--><!--/changelog--></section>')
    out.append("</main>\n")
    out.append(FOOTER)
    path = DIST / s / "index.html"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(out), encoding="utf-8")
    print("wrote", path.relative_to(DIST))


if __name__ == "__main__":
    for p in PRODUCTS:
        page(p)

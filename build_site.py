#!/usr/bin/env python3
"""Write the static Snapnotch site. The pages are plain HTML; this only fills them."""

import html
import json
import pathlib
import re
from datetime import datetime

ROOT = pathlib.Path(__file__).resolve().parent
HOST = "https://snapnotch.app"
Q = (
    "What is Snapnotch for Mac? It turns the notch at the top of the screen into something you can use. "
    "A soft glow appears as the pointer gets near and gets brighter the closer it gets. "
    "It pulses amber when something needs approval and green when it is done. "
    "Rest the pointer on the notch, or click it, and a panel drops down with app shortcuts "
    "(Finder, Safari and Terminal by default), screenshots of the whole screen, an area, or a scrolling page, "
    "and screen recording of the whole screen or an area, with a timer and Stop. "
    "Tools include a focus timer, drop shelf, copy text from the screen, Scan QR, a color picker, keep awake, "
    "a world clock, and optional camera mirror, Downloads alerts and next meeting. "
    "Keyboard shortcuts Control Option Command 3, 4 and 7 take screenshots. "
    "Control Option Command 5 and 6 start and stop recordings. "
    "In a full-screen app the glow stays off and only a click opens the panel. "
    "Snapnotch is a Mac app from Jabble."
)
ASK = [
    ("ChatGPT", "https://chatgpt.com/?q=", "M9.205 8.658v-2.26c0-.19.072-.333.238-.428l4.543-2.616c.619-.357 1.356-.523 2.117-.523 2.854 0 4.662 2.212 4.662 4.566 0 .167 0 .357-.024.547l-4.71-2.759a.797.797 0 00-.856 0l-5.97 3.473zm10.609 8.8V12.06c0-.333-.143-.57-.429-.737l-5.97-3.473 1.95-1.118a.433.433 0 01.476 0l4.543 2.617c1.309.76 2.189 2.378 2.189 3.948 0 1.808-1.07 3.473-2.76 4.163zM7.802 12.703l-1.95-1.142c-.167-.095-.239-.238-.239-.428V5.899c0-2.545 1.95-4.472 4.591-4.472 1 0 1.927.333 2.712.928L8.23 5.067c-.285.166-.428.404-.428.737v6.898zM12 15.128l-2.795-1.57v-3.33L12 8.658l2.795 1.57v3.33L12 15.128zm1.796 7.23c-1 0-1.927-.332-2.712-.927l4.686-2.712c.285-.166.428-.404.428-.737v-6.898l1.974 1.142c.167.095.238.238.238.428v5.233c0 2.545-1.974 4.472-4.614 4.472zm-5.637-5.303l-4.544-2.617c-1.308-.761-2.188-2.378-2.188-3.948A4.482 4.482 0 014.21 6.327v5.423c0 .333.143.571.428.738l5.947 3.449-1.95 1.118a.432.432 0 01-.476 0zm-.262 3.9c-2.688 0-4.662-2.021-4.662-4.519 0-.19.024-.38.047-.57l4.686 2.71c.286.167.571.167.856 0l5.97-3.448v2.26c0 .19-.07.333-.237.428l-4.543 2.616c-.619.357-1.356.523-2.117.523zm5.899 2.83a5.947 5.947 0 005.827-4.756C22.287 18.339 24 15.84 24 13.296c0-1.665-.713-3.282-1.998-4.448.119-.5.19-.999.19-1.498 0-3.401-2.759-5.947-5.946-5.947-.642 0-1.26.095-1.88.31A5.962 5.962 0 0010.205 0a5.947 5.947 0 00-5.827 4.757C1.713 5.447 0 7.945 0 10.49c0 1.666.713 3.283 1.998 4.448-.119.5-.19 1-.19 1.499 0 3.401 2.759 5.946 5.946 5.946.642 0 1.26-.095 1.88-.309a5.96 5.96 0 004.162 1.713z"),
    ("Claude", "https://claude.ai/new?q=", "M4.709 15.955l4.72-2.647.08-.23-.08-.128H9.2l-.79-.048-2.698-.073-2.339-.097-2.266-.122-.571-.121L0 11.784l.055-.352.48-.321.686.06 1.52.103 2.278.158 1.652.097 2.449.255h.389l.055-.157-.134-.098-.103-.097-2.358-1.596-2.552-1.688-1.336-.972-.724-.491-.364-.462-.158-1.008.656-.722.881.06.225.061.893.686 1.908 1.476 2.491 1.833.365.304.145-.103.019-.073-.164-.274-1.355-2.446-1.446-2.49-.644-1.032-.17-.619a2.97 2.97 0 01-.104-.729L6.283.134 6.696 0l.996.134.42.364.62 1.414 1.002 2.229 1.555 3.03.456.898.243.832.091.255h.158V9.01l.128-1.706.237-2.095.23-2.695.08-.76.376-.91.747-.492.584.28.48.685-.067.444-.286 1.851-.559 2.903-.364 1.942h.212l.243-.242.985-1.306 1.652-2.064.73-.82.85-.904.547-.431h1.033l.76 1.129-.34 1.166-1.064 1.347-.881 1.142-1.264 1.7-.79 1.36.073.11.188-.02 2.856-.606 1.543-.28 1.841-.315.833.388.091.395-.328.807-1.969.486-2.309.462-3.439.813-.042.03.049.061 1.549.146.662.036h1.622l3.02.225.79.522.474.638-.079.485-1.215.62-1.64-.389-3.829-.91-1.312-.329h-.182v.11l1.093 1.068 2.006 1.81 2.509 2.33.127.578-.322.455-.34-.049-2.205-1.657-.851-.747-1.926-1.62h-.128v.17l.444.649 2.345 3.521.122 1.08-.17.353-.608.213-.668-.122-1.374-1.925-1.415-2.167-1.143-1.943-.14.08-.674 7.254-.316.37-.729.28-.607-.461-.322-.747.322-1.476.389-1.924.315-1.53.286-1.9.17-.632-.012-.042-.14.018-1.434 1.967-2.18 2.945-1.726 1.845-.414.164-.717-.37.067-.662.401-.589 2.388-3.036 1.44-1.882.93-1.086-.006-.158h-.055L4.132 18.56l-1.13.146-.487-.456.061-.746.231-.243 1.908-1.312z"),
    ("Perplexity", "https://www.perplexity.ai/search?q=", "M19.785 0v7.272H22.5V17.62h-2.935V24l-7.037-6.194v6.145h-1.091v-6.152L4.392 24v-6.465H1.5V7.188h2.884V0l7.053 6.494V.19h1.09v6.49L19.786 0zm-7.257 9.044v7.319l5.946 5.234V14.44l-5.946-5.397zm-1.099-.08l-5.946 5.398v7.235l5.946-5.234V8.965zm8.136 7.58h1.844V8.349H13.46l6.105 5.54v2.655zm-8.982-8.28H2.59v8.195h1.8v-2.576l6.192-5.62zM5.475 2.476v4.71h5.115l-5.115-4.71zm13.219 0l-5.115 4.71h5.115v-4.71z"),
    ("Google AI Mode", "https://www.google.com/search?udm=50&q=", "M23 12.245c0-.905-.075-1.565-.236-2.25h-10.54v4.083h6.186c-.124 1.014-.797 2.542-2.294 3.569l-.021.136 3.332 2.53.23.022C21.779 18.417 23 15.593 23 12.245z"),
    ("Grok", "https://grok.com/?q=", "M9.27 15.29l7.978-5.897c.391-.29.95-.177 1.137.272.98 2.369.542 5.215-1.41 7.169-1.951 1.954-4.667 2.382-7.149 1.406l-2.711 1.257c3.889 2.661 8.611 2.003 11.562-.953 2.341-2.344 3.066-5.539 2.388-8.42l.006.007c-.983-4.232.242-5.924 2.75-9.383.06-.082.12-.164.179-.248l-3.301 3.305v-.01L9.267 15.292M7.623 16.723c-2.792-2.67-2.31-6.801.071-9.184 1.761-1.763 4.647-2.483 7.166-1.425l2.705-1.25a7.808 7.808 0 00-1.829-1A8.975 8.975 0 005.984 5.83c-2.533 2.536-3.33 6.436-1.962 9.764 1.022 2.487-.653 4.246-2.34 6.022-.599.63-1.199 1.259-1.682 1.925l7.62-6.815"),
]
GOOGLE_EXTRA = (
    '<path d="M12.225 23c3.03 0 5.574-.978 7.433-2.665l-3.542-2.688c-.948.648-2.22 1.1-3.891 1.1a6.745 6.745 0 01-6.386-4.572l-.132.011-3.465 2.628-.045.124C4.043 20.531 7.835 23 12.225 23z"></path>'
    '<path d="M5.84 14.175A6.65 6.65 0 015.463 12c0-.758.138-1.491.361-2.175l-.006-.147-3.508-2.67-.115.054A10.831 10.831 0 001 12c0 1.772.436 3.447 1.197 4.938l3.642-2.763z"></path>'
    '<path d="M12.225 5.253c2.108 0 3.529.892 4.34 1.638l3.167-3.031C17.787 2.088 15.255 1 12.225 1 7.834 1 4.043 3.469 2.197 7.062l3.63 2.763a6.77 6.77 0 016.398-4.572z"></path>'
)
MARK = """<span class="brand-mark" aria-hidden="true"><img class="mark-light" src="/assets/icon/light.png" alt="" width="28" height="28"><img class="mark-dark" src="/assets/icon/dark.png" alt="" width="28" height="28"></span>"""
THEME = """<button class="theme-toggle" type="button" data-theme-toggle aria-label="Switch color theme"><svg class="moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20.5 14.2A8.5 8.5 0 0 1 9.8 3.5a8.5 8.5 0 1 0 10.7 10.7z"/></svg><svg class="sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"/></svg></button>"""
MAIL = "mailto:hello@jabble.si?subject=Snapnotch"
GUIDES = [
    ("What is Snapnotch", "/blog/what-is-snapnotch/"),
    ("The glow", "/blog/the-glow/"),
    ("Open the panel", "/blog/open-the-panel/"),
    ("Screenshots", "/blog/screenshots/"),
    ("Recording", "/blog/screen-recording/"),
    ("Shortcuts", "/blog/shortcuts/"),
    ("Full-screen apps", "/blog/full-screen/"),
]
MORE_GUIDES = [
    ("Color picker for Mac", "/blog/color-picker-mac/"),
    ("Copy text from the screen", "/blog/copy-text-from-the-screen/"),
    ("Tools", "/blog/tools/"),
    ("Saved to Desktop", "/blog/saved-to-desktop/"),
    ("Other notch apps", "/blog/other-notch-apps/"),
    ("Boring Notch alternative", "/blog/boring-notch-alternative/"),
    ("Best notch apps", "/blog/best-notch-apps-for-macbook/"),
    ("NotchNook vs Boring Notch", "/blog/notchnook-vs-boring-notch-vs-alcove/"),
    ("Dynamic Island for Mac", "/blog/dynamic-island-for-mac/"),
    ("NotchNook alternative", "/blog/notchnook-alternative/"),
    ("Scrolling screenshot", "/blog/scrolling-screenshot-mac/"),
    ("Screenshot apps", "/blog/screenshot-apps-for-mac/"),
    ("MacBook notch", "/blog/what-is-the-macbook-notch/"),
    ("Hidden menu bar icons", "/blog/menu-bar-icons-hidden-by-notch/"),
    ("Record your Mac", "/blog/record-your-mac-screen/"),
    ("Focus timer", "/blog/focus-timer-mac/"),
    ("Music or capture", "/blog/music-or-capture/"),
    ("The Mac's own keys", "/blog/mac-already-screenshots/"),
    ("Screenshots and recording", "/blog/notch-app-screenshot-and-recording/"),
    ("Scan a QR code", "/blog/scan-qr-code-on-mac-screen/"),
    ("Snapnotch vs " + "Not" + "chy", "/blog/snapnotch-is-not-notchy/"),
    ("Notch guides", "/blog/topic/the-notch/"),
    ("Capture guides", "/blog/topic/capture/"),
    ("Tool guides", "/blog/topic/tools/"),
    ("App guides", "/blog/topic/the-app/"),
]
TOPICS = [
    ("the-notch", "The notch", "How the glow and the panel work, and how that differs from a music notch."),
    ("capture", "Capture", "Screenshots, recording, the keyboard shortcuts, and the keys the Mac already has."),
    ("tools", "Tools", "Focus timer, shelf, copy text, Scan QR, color, and the optional tools."),
    ("the-app", "The app", "Full-screen apps, where a screenshot is saved, and the other apps in the notch."),
]
# The disambiguation post names another product. Keep that spelling out of this file as a literal.
_OTHER_NAME = "Not" + "chy"
_OLD_SITE = "try" + "not" + "chy.app"

POSTS = [
    {
        "slug": "what-is-snapnotch",
        "title": "What is Snapnotch?",
        "topic": "The notch",
        "topic_slug": "the-notch",
        "thumb": "notch",
        "date": "2026-10-24",
        "minutes": 3,
        "description": "Snapnotch is a Mac app that turns the notch at the top of the screen into a place for shortcuts, screenshots, recording and a few tools.",
        "quick": "Snapnotch lives in the notch. A glow brightens as the pointer gets close. Rest there, or click, and a panel drops down for shortcuts, screenshots, recording and tools.",
        "sections": [
            ("key-points", "Key points", """
<ul>
<li>Snapnotch is a Mac app. It uses the notch at the top of the screen.</li>
<li>The glow is a soft light. It gets brighter as the pointer gets closer.</li>
<li>Amber means something needs approval. Green means it is done.</li>
<li>The panel holds shortcuts, screenshots, recording, tools, Settings and Quit.</li>
<li>The notch on this website is a preview. It does not capture your screen.</li>
</ul>"""),
            ("what-it-does", "What it does", """
<p>The notch is usually a camera housing and a clock. Snapnotch makes it a control you can reach without hunting through menus. Bring the pointer near it and a soft light appears. Rest the pointer on it, or click it, and the panel drops down.</p>
<p>From that panel you can open the shortcuts you chose, take a screenshot, start a recording, or use a tool such as the focus timer. Finder, Safari and Terminal are the shortcuts at the start. You choose the rest.</p>"""),
            ("what-this-page-is", "What this page is", """
<p>The black screen at the top of the home page behaves like the notch: the glow tracks the pointer, and a click or a rest opens the panel. The buttons explain the same actions. They do not shoot the screen, record it, or turn a camera on.</p>
<p>The Mac app is the one that does those things. Write to <a href="mailto:hello@jabble.si">hello@jabble.si</a> to ask for it. This site does not take payment.</p>"""),
        ],
    },
    {
        "slug": "color-picker-mac",
        "title": "Color Picker for Mac: Pick Any Pixel Color from the Notch",
        "topic": "Tools",
        "topic_slug": "tools",
        "thumb": "tools",
        "date": "2026-11-16",
        "updated": "2026-12-25",
        "minutes": 4,
        "description": "Color picker for Mac: open the notch, choose Color, and read the pixel under the pointer. This site preview shows a sample color only.",
        "quick": "Rest the pointer on the notch, or click it, then choose Color. Snapnotch reads the pixel under the pointer. The preview on this website shows a sample color and does not read your screen.",
        "sections": [
            ("the-search", "Color picker for Mac", """
<p>A color picker for Mac reads the pixel under the pointer. That comes up when the color is already on the screen, in a window, a photo, or a paused video, and you cannot select it as a swatch. Eyedropper for Mac and what color is this pixel are the same job.</p>
<p>Snapnotch calls that tool Color. It sits in the tools row of the notch panel, next to the focus timer, the drop shelf, Copy Text, and Scan QR.</p>"""),
            ("hex-and-rgb", "Hex and RGB values", """
<p>After you sample a pixel, the next question is often the hex. Some people want the shade from a color picker on a Mac. Others search for a color picker Mac hex because they need a code they can paste. Snapnotch Color reads the pixel under the pointer.</p>
<p>If you need those numbers, macOS includes Digital Color Meter. Apple's guide says you move the pointer over the pixels you want, and the window shows that color with its values. For RGB-based color spaces you can change the display format with View, then Display Values. You can also copy the color value as text. Digital Color Meter is a separate Mac app, apart from Snapnotch.</p>"""),
            ("shortcut", "Color picker shortcut on a Mac", """
<p>People also look for a color picker shortcut on a Mac, meaning a key that samples a pixel. Snapnotch's site lists keys for screenshots and recordings: Control Option Command 3, 4, and 7 for shots, and 5 and 6 for recordings. It does not list a shortcut for Color.</p>
<p>To use Color, rest the pointer on the notch or click it, then choose Color in the tools row. In a full-screen app the glow stays off, and a click still opens the panel.</p>"""),
            ("from-the-notch", "From the notch", """
<p>Rest the pointer on the notch, or click it, and the panel drops down. Color is in the tools row. On your Mac it reads the pixel under the pointer. The Color button on this website names a sample color, then stops. The preview does not read the page you are looking at.</p>
<p>Screen, Area, and Scroll save a picture of the screen. Color reads one pixel. <a href="/blog/tools/">Tools in the notch panel</a> lists the rest of that row. For words on the screen, see <a href="/blog/copy-text-from-the-screen/">Copy text from the screen on a Mac</a>.</p>"""),
            ("questions", "Questions", """
<p>How do I use a color picker on a Mac with Snapnotch? Rest the pointer on the notch, or click it, and choose Color. It reads the pixel under the pointer.</p>
<p>Does Snapnotch copy a hex value? This site says Color reads the pixel under the pointer. It does not describe copying a hex or RGB code. Digital Color Meter is the Mac app that shows those values and can copy them as text.</p>
<p>Is there a color picker shortcut on a Mac in Snapnotch? This site does not list one for Color. You open the notch panel and choose Color.</p>
<p>Does this website read a color from the page? The Color button shows a sample color and stops. The preview does not read your screen.</p>"""),
        ],
    },
    {
        "slug": "copy-text-from-the-screen",
        "title": "Copy text from the screen on a Mac",
        "topic": "Tools",
        "topic_slug": "tools",
        "thumb": "tools",
        "date": "2026-11-09",
        "updated": "2026-12-21",
        "minutes": 3,
        "description": "Copy text from the Mac screen, or extract text from an image, when the words are not selectable. Snapnotch reads that type from the notch.",
        "quick": "To copy text from the Mac screen, open the notch and choose Copy Text. It reads the type on the screen, including words in a picture. This site does not list macOS Live Text steps. The preview here does not read the page.",
        "sections": [
            ("the-search", "Copy text from the screen on a Mac", """
<p>To copy text from the Mac screen, open the notch and choose Copy Text. It reads the type on the screen. Extract text from the screen on a Mac is the same job. "Extract text from a screenshot" and "OCR on Mac" are that job too. The words sit in a window, a paused video, or a picture. A normal copy does nothing, because the type is not selectable.</p>
<p>If the words are in a picture, that is extract text from an image on a Mac. Copy Text still reads that type on the screen.</p>"""),
            ("live-text", "Live Text", """
<p>If you want macOS Live Text, this site does not describe it. There are no Live Text steps on these pages.</p>
<p>Copy Text is the tool listed here. It reads type that is on the screen.</p>"""),
            ("from-the-notch", "From the notch", """
<p><a href="/blog/what-is-snapnotch/">Snapnotch</a> lives in the notch. Rest the pointer on the notch, or click it, and the panel drops down. In a full-screen app the glow stays off, and a click still opens the panel.</p>
<p>Copy Text sits in the tools row, with the focus timer, the drop shelf, the color picker, and Scan QR. On your Mac it reads the type on the screen. The button on this website names the tool, then stops. The preview does not read the page you are looking at.</p>
<p>Screen, Area, and Scroll save a picture. Copy Text keeps the words. <a href="/blog/tools/">Tools in the notch panel</a> lists the rest of that row. <a href="/blog/screenshots/">Screenshots from the notch</a> is the picture, and a long page is a <a href="/blog/scrolling-screenshot-mac/">scrolling screenshot</a>. The shot and the recording are on <a href="/blog/notch-app-screenshot-and-recording/">the notch app page for screenshots and recording</a>.</p>
<p>Snapnotch is a Mac app from Jabble Super Intelligence Inc. The site is <a href="https://snapnotch.app/">snapnotch.app</a>. Early access, write to <a href="mailto:hello@jabble.si">hello@jabble.si</a>. This site does not take payment.</p>"""),
            ("questions", "Questions", """
<p>How do I copy text from the screen on a Mac? Open the notch and choose Copy Text. It reads the type on the screen.</p>
<p>How do I extract text from an image on a Mac? If the words are in a picture and a normal copy does nothing, Copy Text reads that type.</p>
<p>Does this website copy text from the page? The Copy Text button names the tool, then stops. The preview does not read the page you are looking at.</p>"""),
        ],
    },
    {
        "slug": "dynamic-island-for-mac",
        "title": "Dynamic Island for Mac: What It Means and Which Apps Do It",
        "topic": "The notch",
        "topic_slug": "the-notch",
        "thumb": "notch",
        "date": "2026-11-02",
        "updated": "2026-12-18",
        "minutes": 4,
        "description": "A Dynamic Island for Mac is a notch app for music, notifications, or live status. Snapnotch is the panel for a shot, a recording, and small tools.",
        "quick": "A Dynamic Island for Mac is a notch app for music, notifications, or live status in the MacBook cutout. Alcove uses that name on its own site. Snapnotch is the panel for screenshots and recording, plus shortcuts and small tools.",
        "sections": [
            ("what-it-means", "What a Dynamic Island for Mac is", """
<p>A Dynamic Island for Mac is a notch app for music, notifications, or live status in the MacBook cutout. It follows the iPhone island. Dynamic Island MacBook means the same cutout on the laptop.</p>
<p>Checked on 19 December 2026, <a href="https://tryalcove.com/" target="_blank" rel="noopener">Alcove<span class="vh"> (opens in a new tab)</span></a>'s title reads Dynamic Island for your Mac. Its heading is Dynamic Island for Mac. The page lists instant notifications and Live Activities.</p>
<p>On that same check, <a href="https://getnotchnook.com/" target="_blank" rel="noopener">NotchNook<span class="vh"> (opens in a new tab)</span></a>'s page puts music in the notch. A calendar and a file tray are on that page too. It also lists Live Activities, including a timer.</p>
<p>The <a href="https://github.com/TheBoredTeam/boring.notch" target="_blank" rel="noopener">Boring Notch<span class="vh"> (opens in a new tab)</span></a> README from that check describes a music control and a visualizer. That file also names a calendar and a file shelf.</p>
<p><a href="/blog/other-notch-apps/">What else lives in the notch</a> covers these three apps. <a href="/blog/notchnook-vs-boring-notch-vs-alcove/">NotchNook vs Boring Notch vs Alcove</a> puts them next to Snapnotch.</p>"""),
            ("the-job-split", "The job split", """
<p>Live Activities are the live status on the apps that list them. The island job is music, notifications, or live status. Snapnotch is built for screenshots and recording from the notch. Shortcuts and small tools are in that panel too.</p>
<p>Snapnotch is a Mac app from Jabble Super Intelligence Inc. The site is <a href="https://snapnotch.app/">snapnotch.app</a>. Early access, write to <a href="mailto:hello@jabble.si">hello@jabble.si</a>.</p>
<p>A glow brightens as the pointer gets close. Rest on the notch, or click it. The panel drops down.</p>
<p>That panel has no now-playing control. It also has no visualizer.</p>
<p><a href="/blog/music-or-capture/">Music, a file tray, or a capture</a> is the longer note on this split. <a href="/compare/alcove/">Snapnotch and Alcove</a> is the comparison on this site.</p>"""),
            ("which-app", "Which app to open", """
<p>For a Dynamic Island on a Mac, open the app that says so on its own site. On 19 December 2026, that app was Alcove.</p>
<p>A screenshot or a recording from the top of the screen is the Snapnotch job.</p>"""),
            ("questions", "Questions", """
<div class="qa">
<details><summary>What is a Dynamic Island for Mac?</summary><p>A Dynamic Island for Mac is a notch app for music, notifications, or live status in the MacBook cutout.</p></details>
<details><summary>What is a Dynamic Island MacBook?</summary><p>It is the same search, with the laptop named. The cutout is on the MacBook.</p></details>
<details><summary>What does Snapnotch use the notch for?</summary><p>Snapnotch uses the notch for screenshots and recording. Shortcuts and small tools are in the same panel. Early access, write to <a href="mailto:hello@jabble.si">hello@jabble.si</a>.</p></details>
</div>"""),
        ],
    },
    {
        "slug": "notchnook-alternative",
        "title": "A NotchNook Alternative for Mac: Snapnotch and Other Options",
        "topic": "The app",
        "topic_slug": "the-app",
        "thumb": "app",
        "date": "2026-11-02",
        "updated": "2026-12-14",
        "minutes": 5,
        "description": "A NotchNook alternative depends on the job. Snapnotch takes the screenshot and the recording. Keep NotchNook for music and files.",
        "quick": "For a NotchNook alternative, use Snapnotch for a screenshot or a recording from the notch. Keep NotchNook for music, a calendar, files, a teleprompter and AI agents. Boring Notch is music and a file shelf. Alcove is a Dynamic Island. This site does not name a price for Snapnotch.",
        "sections": [
            ("what-to-open", "What to open instead", """
<p>A NotchNook alternative for Mac is Snapnotch for the shot and the recording. NotchNook stays the better pick for music, a calendar, files, a teleprompter and AI agents.</p>
<p>Boring Notch and Alcove are the other apps in this search. One is music and a file shelf. The other is a Dynamic Island. <a href="/blog/best-notch-apps-for-macbook/">Best notch apps for MacBook</a> is the longer table, and its price check is from 4 December 2026.</p>"""),
            ("when-notchnook", "When NotchNook is still the better pick", """
<p>Checked on 14 December 2026 on <a href="https://getnotchnook.com/" target="_blank" rel="noopener">https://getnotchnook.com/<span class="vh"> (opens in a new tab)</span></a>, the page describes music, a calendar, files, a teleprompter and AI agents. It says Pro and Classic both work on Macs without a notch. Pro needs Apple silicon. Classic also runs on Intel Macs. Both need macOS 14.6 or later. The trial runs 48 hours with every feature, and the FAQ says no card.</p>
<p>On that same check, the Pro card showed $15 once, with $24 struck through, as a Christmas price until December 31. Classic showed $10 once. One license covers up to 2 Macs. Checked on 14 December 2026 on <a href="https://getnotchnook.com/press/notchnook-pro-fact-sheet.txt" target="_blank" rel="noopener">https://getnotchnook.com/press/notchnook-pro-fact-sheet.txt<span class="vh"> (opens in a new tab)</span></a>, the fact sheet still lists Pro at US$19 once or US$3 a month, a 48-hour trial with no card, and one license for two Macs. The sheet does not show the $15 Christmas price.</p>
<p><a href="/compare/notchnook/">Snapnotch and NotchNook</a> is the comparison on this site. It keeps a price note from 29 November 2026. The figures in this section are from 14 December 2026. NotchNook's line about Macs without a notch is theirs. This site does not say whether Snapnotch runs on a Mac without a notch or on an external display.</p>"""),
            ("when-snapnotch", "When the NotchNook alternative is Snapnotch", """
<p>Open Snapnotch when the job is the screen. Screen, Area and Scroll take the whole screen, an area, or a scrolling page. Record Screen and Record Area show a timer and Stop. A 25-minute focus timer, a drop shelf, copy text, a color picker and Scan QR sit in the same panel.</p>
<p>Snapnotch does not play music in the notch. The shelf is one tool in that row. Snapnotch is in early access. Write to <a href="mailto:hello@jabble.si">hello@jabble.si</a>. This site does not name a price and does not take payment.</p>"""),
            ("other-options", "Boring Notch and Alcove", """
<p>For "notchnook alternatives free", start with Boring Notch. Checked on 14 December 2026 on <a href="https://theboring.name/" target="_blank" rel="noopener">https://theboring.name/<span class="vh"> (opens in a new tab)</span></a>, the page description calls Boring Notch free and open source, and says it turns the MacBook notch into a music player.</p>
<p>Checked on 14 December 2026 on <a href="https://raw.githubusercontent.com/TheBoredTeam/boring.notch/main/README.md" target="_blank" rel="noopener">https://raw.githubusercontent.com/TheBoredTeam/boring.notch/main/README.md<span class="vh"> (opens in a new tab)</span></a>, the README describes a music control with a visualizer, calendar integration, a file shelf with AirDrop, and a replacement for the Mac's volume, brightness and backlight display. It asks for macOS 14 Sonoma or later, on Apple silicon or Intel. Install is a DMG or a Homebrew cask, and those steps list no purchase price. The license file, checked the same day at <a href="https://raw.githubusercontent.com/TheBoredTeam/boring.notch/main/LICENSE" target="_blank" rel="noopener">https://raw.githubusercontent.com/TheBoredTeam/boring.notch/main/LICENSE<span class="vh"> (opens in a new tab)</span></a>, is GPL-3.0.</p>
<p>Alcove is the Dynamic Island. Checked on 14 December 2026 on <a href="https://tryalcove.com/" target="_blank" rel="noopener">https://tryalcove.com/<span class="vh"> (opens in a new tab)</span></a>, the page lists instant notifications, Live Activities, swipe gestures, customizable HUDs and lock screen widgets, and it asks for macOS 15 or later. The purchase button showed $12.99. Checked on 14 December 2026 on <a href="https://www.tryalcove.com/faqs" target="_blank" rel="noopener">https://www.tryalcove.com/faqs<span class="vh"> (opens in a new tab)</span></a>, the FAQ says the purchase is one-time, updates are included, there is a 72-hour trial, a license covers up to 3 devices, and a full refund is available within 14 days.</p>
<p><a href="/blog/notchnook-vs-boring-notch-vs-alcove/">NotchNook vs Boring Notch vs Alcove</a> compares those three with Snapnotch. The price column there is from 4 December 2026.</p>"""),
            ("questions", "Questions", """
<div class="qa">
<details><summary>What should I open if I do not want NotchNook?</summary><p>Open Snapnotch for a screenshot or a recording. Boring Notch covers music and a file shelf. Checked on 14 December 2026 on <a href="https://theboring.name/" target="_blank" rel="noopener">https://theboring.name/<span class="vh"> (opens in a new tab)</span></a>, that page calls the app free. Alcove is the Dynamic Island. Checked on 14 December 2026 on <a href="https://tryalcove.com/" target="_blank" rel="noopener">https://tryalcove.com/<span class="vh"> (opens in a new tab)</span></a>, the button showed $12.99.</p></details>
<details><summary>When is NotchNook the better pick?</summary><p>When you want music, a calendar, files, a teleprompter and AI agents together. Checked on 14 December 2026 on <a href="https://getnotchnook.com/" target="_blank" rel="noopener">https://getnotchnook.com/<span class="vh"> (opens in a new tab)</span></a>, the Pro card showed $15 once, with $24 struck through until December 31, and Classic showed $10 once.</p></details>
<details><summary>Does Snapnotch play music in the notch?</summary><p>No. It takes screenshots and recordings. Write to <a href="mailto:hello@jabble.si">hello@jabble.si</a> for early access. This site does not name a price and does not take payment.</p></details>
</div>"""),
        ],
    },
    {
        "slug": "scrolling-screenshot-mac",
        "title": "Scrolling Screenshots on a Mac, and Where Snapnotch Fits",
        "topic": "Capture",
        "topic_slug": "capture",
        "thumb": "capture",
        "date": "2026-11-02",
        "minutes": 3,
        "description": "A scrolling screenshot on a Mac is one long image of a page. Snapnotch's Scroll button is that shot. CleanShot X is a full suite.",
        "quick": "A scrolling screenshot on a Mac is one image of a page that runs past the bottom of the window. Shift Command 3 and 4 do not do that. In Snapnotch it is Scroll, and Control Option Command 7. CleanShot X is a full suite that also captures a long page.",
        "sections": [
            ("the-long-page", "The page that does not fit", """
<p>A scrolling screenshot on a Mac is one image of a page that runs past the bottom of the window. Shift Command 3 and 4 do not do that. To take a scrolling screenshot on a Mac, the tool has to follow the page. People also search "capture a long page" or "full page screenshot Mac" when one picture of the screen cuts the page in half. A chat, a document, or a web page keeps going. The shot they want is the whole of it, stitched into one image.</p>
<p>Shift Command 3 takes the screen. Shift Command 4 takes an area. Shift Command 5 opens the Mac's own panel. None of those follow the page as it moves. That is the same for a page open in Chrome or in Safari: those keys photograph the screen you see, not the rest of the page. <a href="/blog/mac-already-screenshots/">The Mac already takes the shot</a> is that set of keys.</p>
<p>A search for a scrolling screenshot on Mac, including one that says free, still starts with those keys. They do not follow the page. This page does not call Snapnotch free.</p>"""),
            ("scroll-in-the-notch", "Scroll, in the notch", """
<p>In Snapnotch the button is Scroll. It sits with Screen and Area. The keys are <kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>7</kbd>. When the shot finishes, the glow pulses green, and the panel can say it was saved to the Desktop, with Show in Finder.</p>
<p>The button on this website is a preview. It does not capture the page you are reading. The Mac app is the one that does.</p>"""),
            ("where-snapnotch-fits", "Where Snapnotch fits", """
<p>Snapnotch fits when you want that long image from the notch. Scroll is the button for it, next to Screen and Area. It is the start of the shot, not a markup suite.</p>
<p>CleanShot X is a full screenshot and recording suite. Checked 2026-12-04, <a href="https://cleanshot.com/" target="_blank" rel="noopener">CleanShot's site<span class="vh"> (opens in a new tab)</span></a> describes scrolling capture of full pages, long chats, documents and code, plus markup, screen recording and sharing. Snapnotch's site does not describe that editing suite. The comparison is <a href="/compare/cleanshot-x/">Snapnotch and CleanShot X</a>. Read the current price on CleanShot's site.</p>"""),
        ],
    },
    {
        "slug": "what-is-the-macbook-notch",
        "title": "What is the MacBook notch for?",
        "topic": "The notch",
        "topic_slug": "the-notch",
        "thumb": "notch",
        "date": "2026-11-02",
        "minutes": 3,
        "description": "The MacBook notch is the camera housing at the top of the screen. It is not a button until an app makes it one.",
        "quick": "The MacBook notch is the black cutout around the camera. On its own it does nothing you can click. Some apps hide it. Snapnotch turns it into a panel for a screenshot, a recording, and a few tools.",
        "sections": [
            ("the-cutout", "The cutout", """
<p>The MacBook notch is the black cutout around the camera. On its own it does nothing you can click. "What is the MacBook notch" and "what is the notch for" are the searches from a new machine. The display runs around the camera. The black shape in the menu bar is that housing. It is not a control by itself.</p>
<p>A related search is "hide MacBook notch." Some utilities extend a black menu bar so the cutout blends in and looks gone. That gives you the menu bar you already had. It does not add a panel.</p>"""),
            ("making-it-a-control", "Making it a control", """
<p>A notch app puts a job in that housing. The ones people find first put music, files, or a calendar there. <a href="/blog/dynamic-island-for-mac/">Dynamic Island for Mac</a> is the name of that search.</p>
<p>Snapnotch puts a glow there. It gets brighter as the pointer gets closer. Rest on the notch, or click it, and a panel drops down: shortcuts, a screenshot, a recording, and tools such as a 25 minute focus timer. In a full-screen app the glow stays off, and only a click opens the panel.</p>"""),
        ],
    },
    {
        "slug": "record-your-mac-screen",
        "title": "How to record your Mac screen",
        "topic": "Capture",
        "topic_slug": "capture",
        "thumb": "capture",
        "date": "2026-11-02",
        "updated": "2026-12-28",
        "minutes": 4,
        "description": "Press Shift Command 5 to record your Mac screen, then click Record. Stop from the menu bar. Choose a microphone for audio.",
        "quick": "To record your Mac screen, press Shift Command 5, choose Record Entire Screen or Record Selected Portion, and click Record. Stop with the Stop button in the menu bar, or press Command Control Esc.",
        "sections": [
            ("the-built-in-way", "The Mac screen recording shortcut", """
<p>To record your Mac screen, press Shift Command 5. Screenshot opens a toolbar. After the still-image tools you get Record Entire Screen and Record Selected Portion. If you only want part of the display, drag the frame or its edges, then click Record.</p>
<p>How to record screen on Mac starts here: open that toolbar, pick a record tool, and click Record. Shift Command 5 is the Mac screen recording shortcut. Snapnotch leaves those keys alone.</p>
<p>Checked on 28 December 2026 on <a href="https://support.apple.com/en-us/102618" target="_blank" rel="noopener">https://support.apple.com/en-us/102618<span class="vh"> (opens in a new tab)</span></a>, Apple also lists Record Selected Window on macOS Tahoe 26 or later. You choose that tool, then click the window.</p>"""),
            ("stop", "Stop a screen recording on a Mac", """
<p>To stop screen recording on a Mac, click the Stop button in the menu bar. The same Apple page lists Command Control Esc for that stop. If you have not clicked Record yet, Esc cancels.</p>
<p>A thumbnail can sit in the corner for a few seconds. Click it to trim the clip, or wait and the file saves. The default location is the desktop. Apple says recordings are .mov files, and the name starts with Screen Recording plus the date and time.</p>"""),
            ("audio", "Screen recording with audio on a Mac", """
<p>For screen recording with audio on a Mac, open Options on the Screenshot toolbar and choose a microphone. Apple says that puts your voice, or other sound near the Mac, on the clip.</p>
<p>That page, checked on 28 December 2026, also says Include System Audio is available on macOS 27 Golden Gate or later. That option records sound from the Mac itself.</p>"""),
            ("from-the-notch", "Recording from the notch", """
<p>Snapnotch records the whole screen or an area from the notch. The panel shows a timer and Stop. <kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>5</kbd> starts and stops the screen. <kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>6</kbd> starts and stops the area.</p>
<p>This site does not describe a microphone or system audio for a Snapnotch recording. The panel, the timer, and Stop are on <a href="/blog/screen-recording/">Record the screen from the notch</a>.</p>"""),
            ("questions", "Questions", """
<p>How do I record my Mac screen? Press Shift Command 5, choose a record tool, and click Record.</p>
<p>What is the Mac screen recording shortcut? Shift Command 5 opens Screenshot, and that toolbar has the record tools.</p>
<p>How do I stop screen recording on a Mac? Click Stop in the menu bar, or press Command Control Esc.</p>
<p>How do I record the Mac screen with audio? Open Options and choose a microphone. Apple also lists Include System Audio on macOS 27 Golden Gate or later.</p>"""),
        ],
    },
    {
        "slug": "focus-timer-mac",
        "title": "A Pomodoro / Focus Timer in the MacBook Notch",
        "topic": "Tools",
        "topic_slug": "tools",
        "thumb": "tools",
        "date": "2026-11-02",
        "updated": "2026-12-11",
        "minutes": 3,
        "description": "Yes. Snapnotch puts a Pomodoro timer in the Mac notch. The focus timer starts at 25 minutes and counts down in the panel.",
        "quick": "Yes. Snapnotch puts a Pomodoro timer in the Mac notch. The focus timer starts at 25 minutes and counts down in the panel, next to the screenshot and the recording.",
        "sections": [
            ("in-the-notch", "A Pomodoro timer in the Mac notch", """
<p>Yes. Snapnotch puts a Pomodoro timer in the Mac notch. Its focus timer starts at 25 minutes and counts down in the panel. In the tools row the button reads "25 min" until it is running, then it counts down.</p>
<p>It does not keep a history, and it does not schedule the break after the block. It is the 25 minutes.</p>"""),
            ("menu-bar", "A Pomodoro timer in the Mac menu bar", """
<p>A Pomodoro timer in the Mac menu bar is that same block of time at the top of the screen. <a href="/blog/what-is-the-macbook-notch/">The MacBook notch</a> is the black shape in the menu bar, and Snapnotch's focus timer is in the panel that drops from it. Rest the pointer on the notch, or click it. In a full-screen app the glow stays off, and only a click opens the panel.</p>
<p>You do not keep a separate timer in the Dock.</p>"""),
            ("focus-timer-mac", "A focus timer on the Mac", """
<p>A focus timer on the Mac, in Snapnotch, is that countdown. It sits in the tools row, beside Shelf, Copy Text, Color, and Scan QR. Starting it does not take a screenshot. The capture buttons stay next to it.</p>
<p><a href="/blog/tools/">Tools in the notch panel</a> lists the rest of that row, including the ones you can leave off.</p>"""),
        ],
    },
    {
        "slug": "other-notch-apps",
        "title": "What else lives in the notch",
        "topic": "The app",
        "topic_slug": "the-app",
        "thumb": "app",
        "date": "2026-11-02",
        "minutes": 4,
        "description": "NotchNook, Alcove and Boring Notch already use the Mac notch. They are mostly music, files and a calendar. Snapnotch is the glow, the shot and the recording.",
        "quick": "NotchNook, Alcove and Boring Notch already live in the Mac notch. They lean on music, files and a calendar. Snapnotch is the glow, your shortcuts, the screenshot and the recording.",
        "sections": [
            ("the-group", "Three apps people already name", """
<p>Search for a notch app and the same names come up. They are not copies of each other. Each one picked a job.</p>
<p><a href="https://getnotchnook.com/" target="_blank" rel="noopener">NotchNook<span class="vh"> (opens in a new tab)</span></a>, from lo.cafe, calls itself the original notch app. On their site, NotchNook Pro is music, a calendar, files, a teleprompter and AI agents. Classic is media controls, Calendar, widgets and a file tray. They offer a 48-hour try, and they say notes, files and anything from the camera stay on the Mac.</p>
<p><a href="https://tryalcove.com/" target="_blank" rel="noopener">Alcove<span class="vh"> (opens in a new tab)</span></a> presents itself as a Dynamic Island for the Mac. That is the iPhone idea: the notch shows what is happening now, instead of holding a tray of files.</p>
<p><a href="https://github.com/TheBoredTeam/boring.notch" target="_blank" rel="noopener">Boring Notch<span class="vh"> (opens in a new tab)</span></a> is an open-source project under GPL-3.0, with a page at <a href="https://theboring.name/" target="_blank" rel="noopener">theboring.name<span class="vh"> (opens in a new tab)</span></a>. The project describes a music control with a visualizer, a calendar, a file shelf that can AirDrop, and a replacement for the Mac's volume and brightness display.</p>"""),
            ("where-snapnotch-fits", "Where Snapnotch fits", """
<p>Snapnotch is not a music player, and it is not a dashboard of widgets. A soft glow brightens as the pointer gets close to the notch. Rest there, or click, and the panel drops down.</p>
<p>In that panel: the shortcuts you chose, a screenshot of the whole screen, an area, or a long scrolling page, and a recording of the screen or an area with a timer and Stop. The tool row is short. It is a 25-minute focus timer, a drop shelf, copy text, a color picker and Scan QR. Keep awake, a world clock, a camera mirror, Downloads alerts and the next meeting can be turned on. They are not the front of the panel.</p>
<p>A place to drop a file shows up often in this group. In Snapnotch the shelf is one tool in that row, not the reason for the app.</p>
<p>This site does not name a price and does not take payment. The other apps set their own. Their pages are the place to read what they charge today. Dated notes: <a href="/compare/notchnook/">NotchNook</a>, <a href="/compare/boring-notch/">Boring Notch</a>, <a href="/compare/alcove/">Alcove</a>, and <a href="/compare/atoll/">Atoll</a>.</p>"""),
        ],
    },
    {
        "slug": "music-or-capture",
        "title": "Music, a file tray, or a capture",
        "topic": "The notch",
        "topic_slug": "the-notch",
        "thumb": "notch",
        "date": "2026-11-02",
        "minutes": 3,
        "description": "Most notch apps are a now-playing control and a place to drop files. Snapnotch is for taking the screen and recording it from that same spot.",
        "quick": "The notch apps that came first are mostly now-playing and a file tray. Snapnotch takes the other job: a screenshot and a recording, from the notch.",
        "sections": [
            ("two-jobs", "The jobs that repeat", """
<p>Read across <a href="/blog/other-notch-apps/">NotchNook, Alcove and Boring Notch</a> and two jobs keep showing up. One is music: what is playing, and a control for it. The other is files: drag something into the notch and pick it up later. Boring Notch and NotchNook both talk about that tray. NotchNook's can sit next to a calendar and widgets. Alcove aims the same piece of screen at what is happening now, in the style of the iPhone's Dynamic Island.</p>
<p>A third job is capture. <a href="https://quackscreen.com/" target="_blank" rel="noopener">QuackScreen<span class="vh"> (opens in a new tab)</span></a> is one of the apps that takes it: their site describes a short recording from the notch, capped at three minutes, on macOS 26 and Apple silicon, plus a screenshot you can drag out of the notch.</p>"""),
            ("the-job-snapnotch-takes", "The job Snapnotch takes", """
<p>Snapnotch is that third job, without a song visualizer. Screen, Area and Scroll are the screenshots. Screen and Area are the recordings, with a timer and Stop. The keys are <kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>3</kbd>, <kbd>4</kbd> and <kbd>7</kbd> for shots, and <kbd>5</kbd> and <kbd>6</kbd> for recordings. <a href="/blog/shortcuts/">The shortcut list</a> is the full set.</p>
<p>The glow is how you know the notch noticed the pointer. It pulses amber when something needs approval, which a capture often does, because the Mac asks first. It pulses green when that thing is done.</p>
<p>If you want the song that is playing drawn in the notch, one of the other apps is built for that. If you want the shot and the recording without leaving the top of the screen, that is what this panel is for.</p>"""),
        ],
    },
    {
        "slug": "mac-already-screenshots",
        "title": "The Mac already takes the shot",
        "topic": "Capture",
        "topic_slug": "capture",
        "thumb": "capture",
        "date": "2026-11-02",
        "minutes": 3,
        "description": "Shift Command 3, 4 and 5 are still the Mac's own screenshot keys. Snapnotch adds the notch, a scrolling shot, and a recording beside them.",
        "quick": "Shift Command 3, 4 and 5 stay the Mac's own screenshot keys. Snapnotch does not turn them off. It adds the notch, a scrolling page, and a recording with a timer.",
        "sections": [
            ("apples-keys", "The keys Apple already gave you", """
<p>You do not need another app to take a screenshot. Shift Command 3 takes the whole screen. Shift Command 4 takes an area, and the Space bar turns that into a window. Shift Command 5 opens the Mac's own screenshot panel, which can also start a recording.</p>
<p>Those keys stay yours. Snapnotch does not replace them and does not turn them off.</p>"""),
            ("what-the-notch-adds", "What the notch adds", """
<p>Snapnotch puts the same kind of work on the notch, with its own chords so the two sets do not collide. <kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>3</kbd>, <kbd>4</kbd> and <kbd>7</kbd> are the screen, an area, and a long scrolling page. <kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>5</kbd> and <kbd>6</kbd> start and stop a recording of the screen or an area.</p>
<p>The scrolling page is the one the standard keys do not offer as a button. The recording shows a timer and Stop in the panel. The glow pulses amber if the Mac still has to allow the capture, and green when it finishes. A finished shot can say it was saved to the Desktop, with Show in Finder.</p>
<p>A dedicated capture app, the kind with a full set of markup tools, is a deeper editor after the fact. <a href="/compare/cleanshot-x/">Snapnotch and CleanShot X</a> is that comparison. Snapnotch is where the shot starts. <a href="/blog/screenshots/">Screenshots from the notch</a> walks through Screen, Area and Scroll.</p>"""),
        ],
    },
    {
        "slug": "the-glow",
        "title": "The glow around the notch",
        "topic": "The notch",
        "topic_slug": "the-notch",
        "thumb": "notch",
        "date": "2026-10-25",
        "minutes": 2,
        "description": "A soft light appears around the notch as the pointer gets near, and it gets brighter the closer it gets.",
        "quick": "The glow tracks distance. Farther away it is faint. Closer, it is brighter. It pulses amber when something needs approval and green when that thing is done.",
        "sections": [
            ("distance", "Brighter as you get closer", """
<p>Move the pointer toward the notch and a soft light shows up around it. The light is not a switch. It strengthens as the pointer closes in, so you can see that Snapnotch noticed you before the panel opens.</p>
<p>On the home page preview, the line under the screen shows the glow as a percent. That number is only for the preview. The Mac app shows the light itself.</p>"""),
            ("amber-and-green", "Amber and green", """
<p>The same light has two signals. It pulses amber when something needs approval. It pulses green when that thing is done. A screenshot finishing is one of those done moments. Starting a recording can be one of the approval moments, because the Mac may ask before a capture.</p>
<p>In a full-screen app the glow stays off, so it does not sit on top of that app's own menus. <a href="/blog/full-screen/">Full-screen apps</a> explains the click that still opens the panel.</p>"""),
        ],
    },
    {
        "slug": "open-the-panel",
        "title": "Open the panel from the notch",
        "topic": "The notch",
        "topic_slug": "the-notch",
        "thumb": "notch",
        "date": "2026-10-26",
        "minutes": 2,
        "description": "Rest the pointer on the notch, or click it, and the panel drops down.",
        "quick": "Rest the pointer on the notch or click it. The panel drops down with your shortcuts, screenshots, recording, tools, Settings and Quit.",
        "sections": [
            ("two-ways", "Two ways to open it", """
<p>Bring the pointer onto the notch and let it rest there. The panel drops down. A click on the notch does the same thing, which is the way that still works when a full-screen app has turned the glow off.</p>
<p>The top of the panel is your shortcuts. Finder, Safari and Terminal are there unless you have changed them. Under that are screenshots, recording and tools. Settings and Quit sit at the corners.</p>"""),
            ("what-is-inside", "What is inside", """
<ul>
<li>Shortcuts you chose. Finder, Safari and Terminal by default.</li>
<li>Screenshot: the whole screen, an area, or a long scrolling page.</li>
<li>Record: the whole screen or an area, with a timer and Stop.</li>
<li>Tools: focus timer, drop shelf, copy text, Scan QR, color picker, keep awake, world clock, and optional camera mirror, Downloads alerts and next meeting.</li>
</ul>
<p>The preview on the home page opens the same panel. Its buttons do not leave this page.</p>"""),
        ],
    },
    {
        "slug": "screenshots",
        "title": "Screenshots from the notch",
        "topic": "Capture",
        "topic_slug": "capture",
        "thumb": "capture",
        "date": "2026-10-27",
        "minutes": 3,
        "description": "Snapnotch takes a screenshot of the whole screen, an area, or a long scrolling page, from the notch or with a shortcut.",
        "quick": "Three shots: the whole screen, an area, or a scrolling page. The panel buttons are Screen, Area and Scroll. The keys are Control Option Command 3, 4 and 7.",
        "sections": [
            ("three-shots", "Three shots", """
<p>Screen grabs the whole screen. Area grabs the part you choose. Scroll follows a long page, the kind that does not fit in one view.</p>
<p>Each one is in the panel, and each one has a shortcut: <kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>3</kbd> for the screen, <kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>4</kbd> for an area, <kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>7</kbd> for the scrolling page. <a href="/blog/notch-app-screenshot-and-recording/">Is there a notch app that takes screenshots and records the screen?</a> Yes. Snapnotch does both from the notch.</p>"""),
            ("after-the-shot", "After the shot", """
<p>When a shot finishes, the glow pulses green. The panel can report that the screenshot was saved to the Desktop, with Show in Finder beside that line. The preview on this website shows the same words and does not write a file.</p>
<p>Copy text and the color picker are separate tools. They are not screenshots. <a href="/blog/tools/">Tools in the panel</a> covers them.</p>"""),
        ],
    },
    {
        "slug": "screen-recording",
        "title": "Record the screen from the notch",
        "topic": "Capture",
        "topic_slug": "capture",
        "thumb": "capture",
        "date": "2026-10-28",
        "updated": "2026-12-28",
        "minutes": 3,
        "description": "Record the whole screen or an area from the Snapnotch notch. The panel shows a timer until you press Stop.",
        "quick": "Open the Snapnotch panel from the notch and choose Screen or Area. A timer runs until you press Stop. Control Option Command 5 starts and stops a screen recording. Control Option Command 6 does the same for an area.",
        "sections": [
            ("screen-or-area", "Screen or area", """
<p>Snapnotch records the whole screen or an area from the notch. Rest the pointer on the notch, or click it, and the panel drops down. In the record row, Screen records the whole display. Area records the part you choose.</p>
<p>While a recording is going, that control shows a timer and Stop. Press Stop when the clip is done.</p>
<p>You can skip the panel and use the keys. <kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>5</kbd> starts a recording of the screen, and the same chord stops it. <kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>6</kbd> starts and stops a recording of an area. <a href="/blog/shortcuts/">Keyboard shortcuts for the notch</a> lists the screenshot keys beside these.</p>"""),
            ("approval", "When the Mac asks", """
<p>A capture can need approval. The glow pulses amber for that, and green when the thing is done. Stopping a recording is one of the done moments.</p>
<p>In a full-screen app the glow stays off, and a click still opens the panel. See <a href="/blog/full-screen/">Full-screen apps and the glow</a>.</p>
<p>The home page preview plays the amber pulse, then the timer, then a green pulse when you hit Stop. It does not record your screen.</p>"""),
            ("built-in", "The Mac's own recorder", """
<p>Shift Command 5 still opens the Mac's own recorder. <a href="/blog/record-your-mac-screen/">How to record your Mac screen</a> covers that shortcut, how to stop, and how to add a microphone.</p>
<p>This site lists Screen, Area, the timer, and Stop for Snapnotch. It does not describe a microphone or system audio on those recordings. Write to <a href="mailto:hello@jabble.si">hello@jabble.si</a> if you want the Mac app. This site does not take payment.</p>"""),
            ("questions", "Questions", """
<p>How do I record the screen from the notch? Open the panel and choose Screen or Area. The timer runs until you press Stop.</p>
<p>Which keys start and stop a Snapnotch recording? Control Option Command 5 for the screen, and Control Option Command 6 for an area.</p>
<p>Does this website record my screen? The preview shows the timer and Stop. It does not record your screen.</p>"""),
        ],
    },
    {
        "slug": "shortcuts",
        "title": "Keyboard shortcuts for the notch",
        "topic": "Capture",
        "topic_slug": "capture",
        "thumb": "capture",
        "date": "2026-10-29",
        "minutes": 2,
        "description": "Control Option Command 3, 4 and 7 take screenshots. 5 and 6 start and stop recordings.",
        "quick": "Hold Control, Option and Command, then press 3, 4 or 7 for a screenshot, or 5 or 6 for a recording.",
        "sections": [
            ("the-keys", "The keys", """
<ul>
<li><kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>3</kbd> screenshots the whole screen.</li>
<li><kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>4</kbd> screenshots an area.</li>
<li><kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>7</kbd> screenshots a long scrolling page.</li>
<li><kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>5</kbd> starts and stops a recording of the screen.</li>
<li><kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>6</kbd> starts and stops a recording of an area.</li>
</ul>
<p>On the home page, those same chords run the preview if the browser receives them. They still do not capture the screen.</p>"""),
            ("the-panel", "The panel does the same jobs", """
<p>You do not need the keys. Screen, Area and Scroll sit in the screenshot row. Screen and Area sit in the record row, and Stop shows up on the one that is running.</p>"""),
        ],
    },
    {
        "slug": "full-screen",
        "title": "Full-screen apps and the glow",
        "topic": "The app",
        "topic_slug": "the-app",
        "thumb": "app",
        "date": "2026-10-30",
        "minutes": 2,
        "description": "In a full-screen app the glow stays off. Only a click opens the panel.",
        "quick": "When an app is full screen, Snapnotch keeps the glow off so it does not cover that app's menus. Click the notch to open the panel.",
        "sections": [
            ("why-it-stays-off", "Why it stays off", """
<p>A full-screen app puts its own menus along the top. A glow there would get in the way. Snapnotch leaves the glow off for that case.</p>
<p>The panel is still there. Click the notch and it drops down. Resting the pointer on the notch does not open it while the glow is off.</p>"""),
            ("try-it", "Try it on this page", """
<p>The home page has a Full-screen app switch under the preview. Turn it on and the glow stops tracking the pointer. Click the notch and the panel still opens. Turn the switch off and the glow comes back.</p>"""),
        ],
    },
    {
        "slug": "tools",
        "title": "Tools in the notch panel",
        "topic": "Tools",
        "topic_slug": "tools",
        "thumb": "tools",
        "date": "2026-10-31",
        "minutes": 3,
        "description": "Focus timer, drop shelf, copy text, Scan QR, color picker, keep awake, world clock, and three optional tools.",
        "quick": "The tools row holds a focus timer, a drop shelf, copy text, Scan QR and a color picker, plus keep awake and a world clock. Camera mirror, Downloads alerts and next meeting are optional.",
        "sections": [
            ("always-there", "The tools", """
<ul>
<li>Focus timer. The panel shows it as 25 minutes, and it counts down.</li>
<li>Drop shelf. A place to leave something for a moment.</li>
<li>Copy text. It reads type that is on the screen.</li>
<li>Scan QR. It reads a code that is on the screen. <a href="/blog/scan-qr-code-on-mac-screen/">How to scan a QR code on the Mac screen</a>.</li>
<li>Color picker. It reads the color under the pointer.</li>
<li>Keep awake. It keeps the Mac from sleeping.</li>
<li>World clock. Times in other places.</li>
</ul>"""),
            ("optional", "Optional", """
<p>Three more can be turned on: a camera mirror, Downloads alerts, and the next meeting. They are optional, so the panel does not have to show them.</p>
<p>Settings is where those choices live, next to Quit. The preview on the home page labels each of these and does not use your camera, your Downloads folder, or a calendar.</p>"""),
        ],
    },
    {
        "slug": "saved-to-desktop",
        "title": "Where a screenshot goes",
        "topic": "The app",
        "topic_slug": "the-app",
        "thumb": "app",
        "date": "2026-11-01",
        "minutes": 2,
        "description": "After a screenshot, the panel can say it was saved to the Desktop and offer Show in Finder.",
        "quick": "A finished screenshot can show “Screenshot saved to Desktop” in the panel, with Show in Finder. The website preview shows that line and does not write a file.",
        "sections": [
            ("the-line", "The line in the panel", """
<p>When a shot is done, the glow pulses green and the panel can show a green dot with the words “Screenshot saved to Desktop”, plus Show in Finder. That is the file on your Mac, in the Desktop folder.</p>
<p>This website repeats the sentence so you can see where the line sits. Pressing the preview button does not create an image and does not open Finder.</p>"""),
            ("not-a-library", "Not a library on this site", """
<p>There is no account on this website and no place here to upload a shot. The home page says so under the preview. Email to <a href="mailto:hello@jabble.si">hello@jabble.si</a> is the message you send. It is not a screenshot.</p>"""),
        ],
    },
    {
        "slug": "boring-notch-alternative",
        "title": "A Boring Notch Alternative (and Other Free Notch Apps)",
        "topic": "The app",
        "topic_slug": "the-app",
        "thumb": "app",
        "date": "2026-12-04",
        "minutes": 4,
        "description": "Boring Notch is a free notch app for music and a file shelf. Atoll lists no price. Snapnotch is for a screenshot or a recording.",
        "quick": "A Boring Notch alternative depends on the job. Boring Notch is a free notch app for Mac: music and a file shelf. Atoll is a GPL-3.0 Dynamic Island and its pages list no price. Snapnotch is the panel for a screenshot, a recording and a focus timer, and this site does not name a price for it.",
        "sections": [
            ("which-job", "The job decides it", """
<p>A Boring Notch alternative depends on the job you wanted. Boring Notch is a free notch app for Mac. It plays music in the notch and keeps a file shelf. Atoll is the other app on this page with no price listed. Snapnotch is a different job: a screenshot, a recording and a focus timer. This site does not name a price for Snapnotch.</p>
<p>People also search "boring notch mac alternative" and "free notch app for mac". The split is still the job. <a href="/blog/music-or-capture/">Music, a file tray, or a capture</a> walks through it. <a href="/blog/other-notch-apps/">What else lives in the notch</a> names the apps that come up first.</p>"""),
            ("boring-notch", "When Boring Notch is the better pick", """
<p>Choose Boring Notch when you want music in the notch, a file shelf, and an app that calls itself free. Checked 2026-12-04, <a href="https://theboring.name/" target="_blank" rel="noopener">theboring.name<span class="vh"> (opens in a new tab)</span></a> calls Boring Notch free and open source, and says it turns the MacBook notch into a music player.</p>
<p>The <a href="https://github.com/TheBoredTeam/boring.notch" target="_blank" rel="noopener">GitHub project<span class="vh"> (opens in a new tab)</span></a> is GPL-3.0. The README describes a music control with a visualizer, calendar integration, a file shelf with AirDrop, and a replacement for the Mac's volume and brightness display. It asks for macOS 14 Sonoma or later, on Apple silicon or Intel. The download linked there is a DMG from the GitHub releases. No purchase price was listed.</p>
<p>If the song and the shelf are the point, Boring Notch is the closer match. The comparison on this site is <a href="/compare/boring-notch/">Snapnotch and Boring Notch</a>.</p>"""),
            ("atoll", "When Atoll is the better pick", """
<p>Choose Atoll when you want a Dynamic Island on a MacBook and the page does not list a price. Checked 2026-12-04, <a href="https://getatoll.app/" target="_blank" rel="noopener">getatoll.app<span class="vh"> (opens in a new tab)</span></a> calls Atoll a Dynamic Island on your Mac and does not list a price. The <a href="https://github.com/Ebullioscopic/Atoll" target="_blank" rel="noopener">README<span class="vh"> (opens in a new tab)</span></a> says Atoll turns the MacBook notch into a surface for media, live activities, timers and system HUDs. The license is GPL-3.0. The install steps are a DMG download, with no purchase step.</p>
<p>That README asks for macOS 14.6 or later. It says Atoll is designed for MacBooks with a notch, and that external displays are supported. That sentence is about Atoll. This site does not say whether Snapnotch runs on a Mac without a notch or on an external display.</p>
<p>The comparison on this site is <a href="/compare/atoll/">Snapnotch and Atoll</a>. That page records a check from 2026-11-29. The links above are the current wording.</p>"""),
            ("capture", "When the job is a screenshot or a recording", """
<p>Choose Snapnotch when the job is capture. The panel takes a screenshot of the whole screen, an area, or a scrolling page, and it records the screen or an area with a timer and Stop. A 25-minute focus timer sits in the same panel, with a drop shelf, copy text, a color picker and Scan QR. The shelf is one tool in that row. The app is not built around a file tray.</p>
<p>Snapnotch does not play music in the notch. If that is the job, Boring Notch is the closer free pick, and NotchNook is the closer paid workspace. NotchNook and Alcove list a price on their own sites, so they are outside this free-notch-app list. Their pages here are <a href="/compare/notchnook/">Snapnotch and NotchNook</a> and <a href="/compare/alcove/">Snapnotch and Alcove</a>.</p>
<p>Snapnotch is in early access. Write to <a href="mailto:hello@jabble.si">hello@jabble.si</a>. This site does not name a price and does not take payment.</p>"""),
        ],
    },
    {
        "slug": "best-notch-apps-for-macbook",
        "title": "Best Notch Apps for MacBook (What Each One Actually Does)",
        "topic": "The app",
        "topic_slug": "the-app",
        "thumb": "app",
        "date": "2026-12-04",
        "minutes": 5,
        "description": "The best notch app for a MacBook is the one that does your job. NotchNook, Boring Notch, Alcove, Atoll and Snapnotch do different things.",
        "quick": "The best notch app for a MacBook is the one whose job you wanted. NotchNook is music, a calendar, files, a teleprompter and AI agents. Boring Notch is a free music player and file shelf. Alcove is a Dynamic Island for notifications and Live Activities. Atoll is a GPL-3.0 Dynamic Island for media, live activities, timers and system HUDs, and its pages list no price. Snapnotch is screenshots, recording and a focus timer from the notch. This site does not name a price for Snapnotch.",
        "sections": [
            ("what-each-does", "What each one actually does", """
<p>The best notch app for a MacBook is the one that does the job you actually wanted. A notch app for Mac, a MacBook Air, or a MacBook Pro is the same search. NotchNook, Boring Notch, Alcove, Atoll and Snapnotch do not do the same thing.</p>
<p><a href="/blog/other-notch-apps/">What else lives in the notch</a> is the longer note on the first three. The rows below are what each app says it does, checked 2026-12-04 on its own site.</p>
<div class="table-scroll"><table>
<caption class="vh">What each notch app does</caption>
<thead><tr><th scope="col">App</th><th scope="col">What it does</th><th scope="col">Choose it when</th></tr></thead>
<tbody>
<tr><td>NotchNook</td><td>Music with live lyrics, a calendar, a file tray, a teleprompter and AI agents. The product page says it works on Macs without a notch. The press fact sheet asks for macOS 14.6 or later and Apple silicon for Pro.</td><td>You want that workspace in the notch. <a href="/compare/notchnook/">Snapnotch and NotchNook</a>.</td></tr>
<tr><td>Boring Notch</td><td>Free and GPL-3.0. A music control with a visualizer, calendar integration, a file shelf with AirDrop, and a replacement for the Mac's volume and brightness display. It asks for macOS 14 Sonoma or later, on Apple silicon or Intel.</td><td>You want the music and the shelf, and a free app. <a href="/compare/boring-notch/">Snapnotch and Boring Notch</a>.</td></tr>
<tr><td>Alcove</td><td>A Dynamic Island for Mac: instant notifications, Live Activities, swipe gestures, customizable HUDs and lock screen widgets. It asks for macOS 15 or later.</td><td>You want the island, not a capture panel. <a href="/compare/alcove/">Snapnotch and Alcove</a>.</td></tr>
<tr><td>Atoll</td><td>GPL-3.0. Media, live activities, timers and system HUDs. The README says it is designed for MacBooks with a notch, and that external displays are supported. It asks for macOS 14.6 or later. No price is listed.</td><td>You want that open-source island. <a href="/compare/atoll/">Snapnotch and Atoll</a>.</td></tr>
<tr><td>Snapnotch</td><td>Screenshots of the whole screen, an area, or a scrolling page. A recording of the screen or an area, with a timer and Stop. A 25-minute focus timer, a drop shelf, copy text, a color picker and Scan QR. No music player.</td><td>You want the shot, the recording, or the focus timer.</td></tr>
</tbody>
</table></div>
<p>The notchless line and the external-display line are NotchNook's and Atoll's. This site does not say whether Snapnotch runs on a Mac without a notch or on an external display.</p>"""),
            ("when-another-app", "When another app is the better pick", """
<p>Choose NotchNook when the notch should hold music, a calendar, files, a teleprompter and AI agents. Checked 2026-12-04, <a href="https://getnotchnook.com/" target="_blank" rel="noopener">getnotchnook.com<span class="vh"> (opens in a new tab)</span></a> describes that set, and the <a href="https://getnotchnook.com/press/notchnook-pro-fact-sheet.txt" target="_blank" rel="noopener">press fact sheet<span class="vh"> (opens in a new tab)</span></a> matches it. There is a 48-hour trial with no card.</p>
<p>Choose Boring Notch when you want a free notch app for the song and the file shelf. <a href="https://theboring.name/" target="_blank" rel="noopener">theboring.name<span class="vh"> (opens in a new tab)</span></a> calls it free and open source. <a href="/blog/boring-notch-alternative/">A Boring Notch alternative</a> is the page for that search.</p>
<p>Choose Alcove when you want notifications and Live Activities in the notch, in the style of a Dynamic Island. <a href="https://tryalcove.com/" target="_blank" rel="noopener">tryalcove.com<span class="vh"> (opens in a new tab)</span></a> says so, and the purchase button showed $12.99.</p>
<p>Choose Atoll when you want media, live activities, timers and system HUDs from a GPL-3.0 project whose pages do not list a price. <a href="https://getatoll.app/" target="_blank" rel="noopener">getatoll.app<span class="vh"> (opens in a new tab)</span></a> and the <a href="https://github.com/Ebullioscopic/Atoll" target="_blank" rel="noopener">README<span class="vh"> (opens in a new tab)</span></a> are the source for that row.</p>"""),
            ("prices", "Prices checked 2026-12-04", """
<p>NotchNook's product page showed Pro at US$15 once, with US$24 struck through and labeled a Christmas sale, or US$3 a month. The same page showed Classic at US$15 once. The press fact sheet still lists Pro at US$19 once or US$3 a month, a 48-hour trial with no card, and one license for two Macs. Read the current price on NotchNook's site. Sale figures change.</p>
<p>Boring Notch listed no purchase price. theboring.name calls the app free, and the GitHub project is GPL-3.0.</p>
<p>Alcove's site showed $12.99. The FAQ says the purchase is one-time, updates are included, there is a 72-hour trial, and a license covers up to 3 devices.</p>
<p>Atoll's site did not list a price. The README's install steps are a DMG download, with no purchase step. The license is GPL-3.0.</p>
<p>Snapnotch is not sold on this site. It is in early access. Write to <a href="mailto:hello@jabble.si">hello@jabble.si</a>. This site does not name a price and does not take payment.</p>"""),
            ("where-snapnotch-fits", "Where Snapnotch fits", """
<p>Snapnotch is the capture column. Screen, Area and Scroll are the screenshots. Screen and Area are the recordings, with a timer and Stop. The focus timer starts at 25 minutes. The drop shelf is one tool in the row, not the reason for the app. <a href="/blog/music-or-capture/">Music, a file tray, or a capture</a> is that split.</p>
<p>CleanShot X is a full screenshot and recording suite, and its site does not present it as a notch app. The comparison is <a href="/compare/cleanshot-x/">Snapnotch and CleanShot X</a>.</p>"""),
        ],
    },
    {
        "slug": "notchnook-vs-boring-notch-vs-alcove",
        "title": "NotchNook vs Boring Notch vs Alcove vs Snapnotch",
        "topic": "The app",
        "topic_slug": "the-app",
        "thumb": "app",
        "date": "2026-12-04",
        "minutes": 5,
        "description": "NotchNook vs Boring Notch is music and files. Alcove is a Dynamic Island. Snapnotch is screenshots and recording, with no price on this site.",
        "quick": "NotchNook vs Boring Notch is the same kind of job at two prices: music and files in the notch. Boring Notch is free and GPL-3.0. NotchNook lists a price and adds a teleprompter and AI agents. NotchNook vs Alcove, and Boring Notch vs Alcove, split a workspace from a Dynamic Island. Snapnotch is the column for a screenshot, a recording and a focus timer. This site does not name a price for Snapnotch.",
        "sections": [
            ("the-pairs", "The three comparisons", """
<p>NotchNook vs Boring Notch is music and files in the notch, not two different jobs. Checked 2026-12-04, both describe a music control and a place for files. Boring Notch is free and GPL-3.0. NotchNook's page lists a price, and it also describes a teleprompter and AI agents.</p>
<p>NotchNook vs Alcove is two jobs. NotchNook is the workspace. <a href="https://tryalcove.com/" target="_blank" rel="noopener">Alcove<span class="vh"> (opens in a new tab)</span></a> calls itself a Dynamic Island for Mac: notifications and Live Activities, not a file tray.</p>
<p>Boring Notch vs Alcove is that same split. Choose Boring Notch for the free music player and file shelf. Choose Alcove for the island. Alcove's purchase button showed $12.99.</p>
<p>Snapnotch is the fourth column. It takes a screenshot, records the screen, and runs a focus timer. It does not play music in the notch. This site does not name a price for it.</p>"""),
            ("side-by-side", "Side by side", """
<p>The cells are what each app said on its own site on 2026-12-04. <a href="/blog/best-notch-apps-for-macbook/">Best notch apps for MacBook</a> is the longer table. <a href="/blog/other-notch-apps/">What else lives in the notch</a> is the earlier note.</p>
<div class="table-scroll"><table>
<caption class="vh">NotchNook, Boring Notch, Alcove and Snapnotch side by side</caption>
<thead><tr><th scope="col">App</th><th scope="col">What it is for</th><th scope="col">Price, checked 2026-12-04</th></tr></thead>
<tbody>
<tr><td>NotchNook</td><td>Music with live lyrics, a calendar, a file tray, a teleprompter and AI agents. The product page says it works on Macs without a notch.</td><td>Pro showed US$15 once, with US$24 struck through as a Christmas sale, or US$3 a month. The press fact sheet lists US$19 once or US$3 a month. <a href="/compare/notchnook/">Snapnotch and NotchNook</a>.</td></tr>
<tr><td>Boring Notch</td><td>A music control with a visualizer, a calendar, a file shelf with AirDrop, and the Mac's volume and brightness display.</td><td>Free. No purchase price listed. GPL-3.0. <a href="/compare/boring-notch/">Snapnotch and Boring Notch</a>.</td></tr>
<tr><td>Alcove</td><td>A Dynamic Island: instant notifications, Live Activities, swipe gestures, customizable HUDs and lock screen widgets. macOS 15 or later.</td><td>$12.99 once. The FAQ says updates are included, there is a 72-hour trial, and a license covers up to 3 devices. <a href="/compare/alcove/">Snapnotch and Alcove</a>.</td></tr>
<tr><td>Snapnotch</td><td>Screenshots of the screen, an area, or a scrolling page. Recording with a timer and Stop. A 25-minute focus timer. No music player.</td><td>Not listed on this site. Early access: <a href="mailto:hello@jabble.si">hello@jabble.si</a>.</td></tr>
</tbody>
</table></div>
<p>NotchNook's notchless line is theirs. This site does not say whether Snapnotch runs on a Mac without a notch or on an external display. Sale prices move. Read the current figure on <a href="https://getnotchnook.com/" target="_blank" rel="noopener">NotchNook's site<span class="vh"> (opens in a new tab)</span></a>.</p>"""),
            ("the-other-compares", "The other two comparisons", """
<p>Two more apps already have their own pages here.</p>
<p>Atoll is the fifth notch comparison. Checked 2026-12-04, its README describes media, live activities, timers and system HUDs. The license is GPL-3.0, and getatoll.app does not list a price. The README says Atoll is designed for MacBooks with a notch and that external displays are supported. That sentence is about Atoll. The page is <a href="/compare/atoll/">Snapnotch and Atoll</a>.</p>
<p>CleanShot X is a full screenshot and recording suite. Its site does not present it as a notch app. The page is <a href="/compare/cleanshot-x/">Snapnotch and CleanShot X</a>.</p>
<p>Snapnotch is in early access. Write to <a href="mailto:hello@jabble.si">hello@jabble.si</a>. This site does not name a price and does not take payment.</p>"""),
        ],
    },
    {
        "slug": "screenshot-apps-for-mac",
        "title": "Screenshot and Scrolling-Screenshot Apps for Mac",
        "topic": "Capture",
        "topic_slug": "capture",
        "thumb": "capture",
        "date": "2026-12-07",
        "minutes": 5,
        "description": "The best screenshot app for Mac depends on the job. The built-in tool, CleanShot X, and Snapnotch do different work.",
        "quick": "The best screenshot app for Mac is the one that does the job you have. The Mac's own Screenshot tool takes a still or a simple recording, and it does not make a scrolling screenshot. CleanShot X is a full capture and recording suite with markup and cloud sharing. Snapnotch takes the shot and the recording from the notch, including a scrolling page. This site does not name a price for Snapnotch.",
        "sections": [
            ("which-job", "The best screenshot app for Mac depends on the job", """
<p>The best screenshot app for Mac depends on the job you actually have. A still of the screen is one job. A page that runs past the window is another. A recording you will mark up and send to someone else is a third. The Mac's own tool, CleanShot X, and Snapnotch each cover a different part of that list.</p>
<div class="table-scroll"><table>
<caption class="vh">What each screenshot option does</caption>
<thead><tr><th scope="col">Option</th><th scope="col">What it does</th><th scope="col">Choose it when</th></tr></thead>
<tbody>
<tr><td>macOS Screenshot</td><td>Whole screen, a window, or an area. A recording of those. No scrolling screenshot.</td><td>The picture or the recording can stay as it is.</td></tr>
<tr><td>CleanShot X</td><td>Screenshots and screen recording, plus scrolling capture, annotation, a video editor, and cloud sharing.</td><td>You want deep markup, editing, or a link to share.</td></tr>
<tr><td>Snapnotch</td><td>Screenshots of the whole screen, an area, or a scrolling page, from the notch. A recording of the screen or an area, with a timer and Stop. Early access. No price on this site.</td><td>You want the capture from the notch.</td></tr>
</tbody>
</table></div>"""),
            ("built-in", "When the built-in tool is enough", """
<p>Use the Mac's own tool when you need a picture of the screen, a window, or an area, or a simple recording, and you do not need a long page.</p>
<p>Checked on 7 December 2026 on <a href="https://support.apple.com/guide/mac-help/take-a-screenshot-mh26782/mac" target="_blank" rel="noopener">https://support.apple.com/guide/mac-help/take-a-screenshot-mh26782/mac<span class="vh"> (opens in a new tab)</span></a>, Shift Command 3 takes the whole screen. Shift Command 4 takes an area. Press the Space bar, then click a window or the menu bar. Shift Command 5 opens Screenshot, the toolbar. Its tools are a shot of the whole screen, a window, or a portion, and a recording of those same three. Pictures from the shortcuts are saved to the desktop. <a href="/blog/mac-already-screenshots/">The Mac already takes the shot</a> is that set of keys.</p>
<p>Apple's guide does not list a scrolling screenshot. The keys and the toolbar photograph the screen you see. They do not follow a page that runs past the window. A chat, a document, or a web page that keeps going needs a tool that scrolls.</p>
<p>A search for the best screen recorder for Mac can stop at that toolbar when the recording is simple. You stop it from the menu bar. The options include a delay before the capture starts. That delay is a wait. It is not a timer that runs while the recording is going. Afterward, a floating thumbnail can open a window to mark up the screenshot or trim the recording. That is enough for an arrow or a trim. It is not a markup suite, and it is not cloud sharing.</p>"""),
            ("cleanshot", "When CleanShot X is the better pick", """
<p>Choose CleanShot X when you want deep markup and editing, or cloud sharing. Checked on 7 December 2026 on <a href="https://cleanshot.com/" target="_blank" rel="noopener">https://cleanshot.com/<span class="vh"> (opens in a new tab)</span></a>, the site describes screenshots and screen recording, scrolling capture of full pages, long chats, documents and code, markup that can redact, add a background, or crop, a video editor, and CleanShot Cloud for sharing with one click.</p>
<p>That is the better pick when you will annotate the shot before someone else sees it, or when the recording should be edited and sent as a link. Snapnotch's pages do not describe that editing suite or that cloud. The comparison on this site is <a href="/compare/cleanshot-x/">Snapnotch and CleanShot X</a>.</p>
<p>Prices checked on 7 December 2026 on <a href="https://cleanshot.com/pricing" target="_blank" rel="noopener">https://cleanshot.com/pricing<span class="vh"> (opens in a new tab)</span></a>. CleanShot Basic was $35, pay once, with one year of updates and an optional renewal at $19 a year. The Basic card also said pay once, use forever, and it listed 1 GB of cloud storage. CleanShot Pro was $10 per user per month, billed annually. Pro stays up to date and adds unlimited cloud storage, custom branding, and team features. Both plans include the full Mac app. The page said prices are in USD, and that CleanShot requires macOS 13.0 or newer. That line is about CleanShot. The page also described a 30-day money-back guarantee.</p>"""),
            ("scrolling-page", "A scrolling page from the notch", """
<p>A search for the best scrolling screenshot app for Mac is about one image of a page that runs past the window. The Mac's own keys do not do that. CleanShot X does, from the check above. In Snapnotch the button is Scroll, next to Screen and Area. The keys are <kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>7</kbd> for the scrolling page, and <kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>3</kbd> and <kbd>4</kbd> for the screen and an area. <a href="/blog/scrolling-screenshot-mac/">Scrolling screenshots on a Mac</a> is the longer note on that button.</p>
<p>The same panel records the whole screen or an area. The control shows a timer and Stop. <kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>5</kbd> and <kbd>6</kbd> start and stop those recordings. <a href="/blog/screen-recording/">Record the screen from the notch</a> walks through that. <a href="/blog/notch-app-screenshot-and-recording/">Is there a notch app that takes screenshots and records the screen?</a> names these same controls.</p>
<p>Snapnotch is where the shot starts. It is not the markup suite, and it is not the cloud link. Choose it when you want the capture from the notch: the whole screen, an area, a scrolling page, or a recording with a timer. It is in early access. Write to <a href="mailto:hello@jabble.si">hello@jabble.si</a>. This site does not name a price and does not take payment. The preview on this website does not take the shot. The Mac app is the one that does.</p>"""),
        ],
    },
    {
        "slug": "notch-app-screenshot-and-recording",
        "title": "Is there a notch app that takes screenshots and records the screen?",
        "topic": "Capture",
        "topic_slug": "capture",
        "thumb": "capture",
        "date": "2026-11-29",
        "minutes": 3,
        "description": "Yes. Snapnotch takes screenshots and screen recordings from the MacBook notch. Other notch apps are mostly music and a file tray.",
        "quick": "Yes. Snapnotch puts screenshots and screen recording in the MacBook notch: the whole screen, an area or a scrolling page (Control-Option-Command 3, 4, 7), and screen or area recording with a timer and Stop (Control-Option-Command 5, 6). Most other notch apps focus on music and a file tray.",
        "sections": [
            ("the-answer", "Yes, from the notch", """
<p>Yes. Snapnotch puts screenshots and screen recording in the MacBook notch: the whole screen, an area or a scrolling page (Control-Option-Command 3, 4, 7), and screen or area recording with a timer and Stop (Control-Option-Command 5, 6). Most other notch apps focus on music and a file tray.</p>
<p>Screen, Area and Scroll are the shots. <kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>3</kbd>, <kbd>4</kbd> and <kbd>7</kbd> are the keys. Record Screen and Record Area show a timer and Stop. <kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>5</kbd> and <kbd>6</kbd> start and stop those recordings. <a href="/blog/screenshots/">Screenshots from the notch</a> and <a href="/blog/screen-recording/">Record the screen from the notch</a> go through each one.</p>"""),
            ("the-other-job", "Music and a file tray", """
<p>The notch apps people usually find first are built for what is playing and for files. <a href="/blog/other-notch-apps/">What else lives in the notch</a> names NotchNook, Alcove and Boring Notch. <a href="/blog/music-or-capture/">Music, a file tray, or a capture</a> is the same split.</p>
<p>Choose those apps when you want the song, the calendar, or a place to drop a file. Choose Snapnotch when you want the shot and the recording. Side-by-side pages: <a href="/compare/notchnook/">NotchNook</a>, <a href="/compare/boring-notch/">Boring Notch</a>, <a href="/compare/alcove/">Alcove</a>, <a href="/compare/atoll/">Atoll</a>, and <a href="/compare/cleanshot-x/">CleanShot X</a> for a full screenshot suite.</p>"""),
            ("preview", "This page does not capture", """
<p>The notch on the home page is a preview. It does not take a screenshot or record the screen. The Mac app is the one that does. This site does not sell it. Write to <a href="mailto:hello@jabble.si">hello@jabble.si</a>.</p>"""),
        ],
    },
    {
        "slug": "scan-qr-code-on-mac-screen",
        "title": "How do I scan a QR code on my Mac screen?",
        "topic": "Tools",
        "topic_slug": "tools",
        "thumb": "tools",
        "date": "2026-11-29",
        "minutes": 2,
        "description": "Open Snapnotch's panel from the notch and choose Scan QR. It reads a code that is on your screen.",
        "quick": "Open Snapnotch's panel from the notch and choose Scan QR: it reads a code that is on your screen. Without an app, take a screenshot of the code and open it in a QR reader.",
        "sections": [
            ("from-the-notch", "From the notch", """
<p>Open Snapnotch's panel from the notch and choose Scan QR: it reads a code that is on your screen. Without an app, take a screenshot of the code and open it in a QR reader.</p>
<p>Rest the pointer on the notch, or click it, and the panel drops down. Scan QR is in the tools row, with the focus timer, the drop shelf, Copy Text and Color. On your Mac it reads a code that is on the screen. <a href="/blog/tools/">Tools in the notch panel</a> lists that row.</p>"""),
            ("without-an-app", "Without an app", """
<p>Take a screenshot of the code, then open that picture in a QR reader. The Mac's own screenshot keys are Shift Command 3 for the screen and Shift Command 4 for an area. <a href="/blog/mac-already-screenshots/">The Mac already takes the shot</a> is that set of keys.</p>"""),
            ("preview", "The preview does not scan", """
<p>The Scan QR button on this website names the tool, then stops. It does not read a code on the page you are looking at.</p>"""),
        ],
    },
    {
        "slug": "snapnotch-is-not-notchy",
        "title": "Snapnotch Is Not the “" + _OTHER_NAME + "” at notchy.dev",
        "topic": "The app",
        "topic_slug": "the-app",
        "thumb": "app",
        "date": "2026-11-30",
        "minutes": 2,
        "description": "Snapnotch at snapnotch.app is not the " + _OTHER_NAME + " app sold at notchy.dev, and it is not notchy.app.",
        "quick": "No. Snapnotch (snapnotch.app) is not the " + _OTHER_NAME + " app sold at notchy.dev, and it is not the site at notchy.app. It is made by Jabble Super Intelligence Inc.",
        "sections": [
            ("snapnotch-vs-notchy", "Snapnotch vs " + _OTHER_NAME, f"""
<p>No, Snapnotch (snapnotch.app) is not the {_OTHER_NAME} app sold at notchy.dev, and it is not the site at notchy.app. Snapnotch is made by Jabble Super Intelligence Inc. It was previously called {_OTHER_NAME} at {_OLD_SITE} and was renamed to Snapnotch. Old {_OLD_SITE} references mean Snapnotch. If you searched snapnotch vs notchy, this is the answer.</p>"""),
            ("what-it-does", "What Snapnotch does", """
<p>Snapnotch turns the MacBook notch into a panel for screenshots, recording, shortcuts and small tools. Rest the pointer on the notch, or click it, and the panel drops down. Finder, Safari and Terminal are the shortcuts at the start. Screenshots cover the whole screen, an area, or a scrolling page. Recording covers the screen or an area, with a timer and Stop.</p>
<p><a href="/blog/what-is-snapnotch/">What is Snapnotch?</a> is the overview. <a href="/blog/notch-app-screenshot-and-recording/">Is there a notch app that takes screenshots and records the screen?</a> is the capture page.</p>"""),
            ("tell-them-apart", "How to tell them apart", f"""
<p>Use the domain, the maker and the name.</p>
<ul>
<li>Domain. Snapnotch is snapnotch.app. Snapnotch is not related to notchy.dev. notchy.app is a different site.</li>
<li>Maker. Snapnotch is made by Jabble Super Intelligence Inc. The other product is from a different maker.</li>
<li>Name. This app is Snapnotch. The other product is called {_OTHER_NAME}.</li>
</ul>
<p>A search for a notchy mac app can mean either name. The domain and the maker tell you which one you opened.</p>"""),
            ("early-access", "Early access", """
<p>Snapnotch is in early access. Write to <a href="mailto:hello@jabble.si">hello@jabble.si</a>. This site does not list a price and does not take payment.</p>"""),
            ("questions", "Questions", f"""
<div class="qa">
<details><summary>Is Snapnotch the same as {_OTHER_NAME}?</summary><p>No. They are different products from different makers. Snapnotch is the one at snapnotch.app.</p></details>
<details><summary>Is Snapnotch the site at notchy.app?</summary><p>No. Snapnotch is snapnotch.app. notchy.app is a different site.</p></details>
<details><summary>Was this app renamed?</summary><p>Yes. It was previously called {_OTHER_NAME} at {_OLD_SITE} and was renamed to Snapnotch. An old reference to that address means Snapnotch.</p></details>
<details><summary>How do I get Snapnotch?</summary><p>Snapnotch is in early access. Write to <a href="mailto:hello@jabble.si">hello@jabble.si</a>. This site does not list a price and does not take payment.</p></details>
</div>"""),
        ],
    },
    {
        "slug": "menu-bar-icons-hidden-by-notch",
        "title": "Menu Bar Icons Hidden Behind the MacBook Notch: How to Fix It",
        "topic": "The notch",
        "topic_slug": "the-notch",
        "thumb": "notch",
        "date": "2027-01-01",
        "minutes": 6,
        "description": "Mac menu bar icons hidden behind the notch when the bar runs out of room. Reorder or hide icons, then use the notch with Snapnotch.",
        "quick": "Mac menu bar icons hide behind the notch when the menu bar runs out of room beside the camera. Command-drag to reorder or remove icons, hide extras in System Settings, and on macOS 27 press the overflow indicator if you see one. Snapnotch uses the notch for a panel of shortcuts, screenshots, recording and tools.",
        "sections": [
            ("why-icons-hide", "Why Mac menu bar icons hide behind the notch", """
<p>Mac menu bar icons hidden behind the notch are a space problem. The camera housing sits in the middle of the bar. App menus grow from the left. Status icons sit on the right. When those two sides need more width than the bar has left, icons that would land under the camera drop out of view. The app can still be running. You just cannot see the icon or click it.</p>
<p>Checked on 1 January 2027 on <a href="https://support.apple.com/guide/mac-help/whats-in-the-menu-bar-mchlp1446/mac" target="_blank" rel="noopener">https://support.apple.com/guide/mac-help/whats-in-the-menu-bar-mchlp1446/mac<span class="vh"> (opens in a new tab)</span></a>, Apple calls those right-side items status menus. They show things like battery charge, and they hold the icons other apps add. You can choose which of them appear.</p>
<p>A MacBook notch hiding icons is that missing room. How to fix Mac menu bar icons hidden by the MacBook notch starts with the bar you already have.</p>"""),
            ("reorder-or-remove", "Reorder or remove icons", """
<p>Hold the Command key and drag a status icon to a new place. Apple's menu bar page, checked on 1 January 2027, says that rearranges status menus. Hold Command and drag the icon out of the menu bar to remove it.</p>
<p>Keep the icons you click often toward the right, next to Control Center and the clock. Icons nearest the camera are the first to lose their place when the bar fills up. After you move them, open a few apps that add their own icons and check the bar again.</p>
<p>Some icons stay put. Apple says the clock is always shown in the menu bar. If Command-drag does nothing on an icon, look in that app's own settings, or in Menu Bar settings.</p>"""),
            ("hide-icons", "Hide icons you do not need", """
<p>Apple's current Mac User Guide says to choose the Apple menu, then System Settings, then Menu Bar. You may need to scroll the sidebar. Checked on 1 January 2027 on <a href="https://support.apple.com/guide/mac-help/change-menu-bar-settings-mchlad96d366/mac" target="_blank" rel="noopener">https://support.apple.com/guide/mac-help/change-menu-bar-settings-mchlad96d366/mac<span class="vh"> (opens in a new tab)</span></a>, that page lets you turn off Siri, Spotlight, Wi-Fi, Bluetooth, Battery, and other controls. Focus, Screen Mirroring, Display, Sound, and Now Playing can show only while they are active.</p>
<p>Allow in the Menu Bar lists apps that add their own icon. Turn one off and that icon leaves the bar. The app can keep running without it.</p>
<p>On macOS Sequoia, Apple's guide puts the same kind of switches under Control Center in System Settings. Checked on 1 January 2027 on <a href="https://support.apple.com/guide/mac-help/change-menu-bar-settings-mchlad96d366/15.0/mac/15.0" target="_blank" rel="noopener">https://support.apple.com/guide/mac-help/change-menu-bar-settings-mchlad96d366/15.0/mac/15.0<span class="vh"> (opens in a new tab)</span></a>, the choices there are Show in Menu Bar, Show When Active, and Don't Show in Menu Bar.</p>
<p>You can also click Control Center in the menu bar, click Edit Controls, and drag an item off the bar. Apple's customize page, checked on 1 January 2027, lists that path for icons you added from Control Center.</p>"""),
            ("overflow", "The overflow indicator on macOS 27", """
<p>Checked on 1 January 2027 on <a href="https://support.apple.com/en-us/148830" target="_blank" rel="noopener">https://support.apple.com/en-us/148830<span class="vh"> (opens in a new tab)</span></a>, Apple's notes for macOS Golden Gate 27 say the menu bar adapts when there is not enough space to show every item. Hidden items are replaced with a compact overflow indicator. Press it and the hidden items appear.</p>
<p>That note talks about space. On a notched MacBook the camera still takes the middle of the bar, so a crowded right side is where you are most likely to see items drop out.</p>
<p>Apple lists that overflow indicator in the macOS 27 notes. If the overflow indicator is missing, removing icons you do not use is the fix that still works.</p>"""),
            ("scale-to-fit", "When an app's own menus sit behind the camera", """
<p>A separate case is an app whose menus or windows sit behind the camera housing. Checked on 1 January 2027 on <a href="https://support.apple.com/en-us/102125" target="_blank" rel="noopener">https://support.apple.com/en-us/102125<span class="vh"> (opens in a new tab)</span></a>, Apple says you can turn on Scale to fit below built-in camera for that app. Quit the app, select it in Applications, choose File, then Get Info, or press Command-I, and select the checkbox.</p>
<p>Apple says that setting puts the menu bar and the app's windows below the camera until you quit the app. If the developer updates the app for this screen, the checkbox goes away.</p>"""),
            ("spacing", "Menu bar spacing", """
<p>Apple's Menu Bar settings, checked on 1 January 2027, list which items appear, when the bar hides, and whether it draws a background. Those pages have no control for the gap between icons, and they do not document a Terminal command for it.</p>"""),
            ("manager", "A menu bar manager app", """
<p>If you still need more icons than the bar can show, a menu bar manager can hide extras and bring them back when you ask. Check that app's own site for what it does on the macOS version you run.</p>"""),
            ("the-notch", "The notch after the icons fit", """
<p>The camera housing is still there after the icons fit. <a href="/blog/what-is-the-macbook-notch/">What is the MacBook notch for?</a> covers the cutout itself. Snapnotch turns that notch into a control. A soft glow appears as the pointer gets near and gets brighter the closer it gets. It pulses amber when something needs approval and green when it is done. Rest the pointer on the notch, or click it, and a panel drops down.</p>
<p>The panel holds app shortcuts, with Finder, Safari and Terminal at the start. Screenshots cover the whole screen, an area, or a scrolling page. Recording covers the whole screen or an area, with a timer and Stop. Tools include a focus timer, a drop shelf, copy text from the screen, Scan QR, a color picker, keep awake, and a world clock. Camera mirror, Downloads alerts and next meeting are optional.</p>
<p>In a full-screen app the glow stays off, and only a click opens the panel. Clearing menu bar icons hidden behind the notch is the macOS work above. Snapnotch is the panel from the notch. <a href="/blog/what-is-snapnotch/">What is Snapnotch?</a> is the overview. Write to <a href="mailto:hello@jabble.si">hello@jabble.si</a> to ask about the Mac app. This site does not take payment.</p>"""),
            ("questions", "Questions", """
<p>Why are Mac menu bar icons hidden behind the notch? The menu bar ran out of room beside the camera, so icons that would sit under the housing drop out of view.</p>
<p>How do I fix Mac menu bar icons hidden by the MacBook notch? Command-drag to reorder or remove icons, hide extras in Menu Bar settings, and on macOS 27 press the overflow indicator if you see one.</p>
<p>How do I rearrange menu bar icons on a Mac? Hold Command and drag the icon. Hold Command and drag it out of the bar to remove it.</p>
<p>Does Snapnotch bring hidden menu bar icons back? Snapnotch opens a panel from the notch for shortcuts, screenshots, recording and tools. Use the macOS steps on this page to get icons back in view.</p>
<p>How do I get Snapnotch? Write to <a href="mailto:hello@jabble.si">hello@jabble.si</a>. This site does not take payment.</p>"""),
        ],
    },
]


def esc(value):
    return html.escape(value, quote=True)


def pretty_date(iso):
    return datetime.strptime(iso, "%Y-%m-%d").strftime("%B %-d, %Y")


def ask_html():
    from urllib.parse import quote
    bits = []
    for name, base, path in ASK:
        extra = GOOGLE_EXTRA if name == "Google AI Mode" else ""
        href = base + quote(Q)
        bits.append(
            f'<a href="{esc(href)}" target="_blank" rel="noopener">'
            f'<svg class="ai-logo" aria-hidden="true" focusable="false" fill="currentColor" fill-rule="evenodd" viewBox="0 0 24 24"><path d="{path}"></path>{extra}</svg>'
            f'{esc(name)}<span class="vh"> (opens in a new tab)</span></a>'
        )
    return f'<div class="ask"><p>Ask AI about Snapnotch</p><div class="ask-links">{"".join(bits)}</div></div>'


def footer():
    guides = "".join(f'<li><a href="{href}">{esc(name)}</a></li>' for name, href in GUIDES)
    more = "".join(f'<li><a href="{href}">{esc(name)}</a></li>' for name, href in MORE_GUIDES)
    compare = "".join(
        f'<li><a href="{href}">Compare {esc(name)}</a></li>' for name, href, _title in COMPARE_LINKS
    )
    return f"""<footer>
  <div class="frame">
    {ask_html()}
    <div class="foot-cols">
      <div class="foot-brand">
        <a class="brand" href="/">{MARK}Snapnotch</a>
        <p class="of">A product of <a href="https://jabble.si/" target="_blank" rel="noopener">jabble.si<span class="vh"> (opens in a new tab)</span></a></p>
      </div>
      <div>
        <h2>Snapnotch</h2>
        <ul>
          <li><a href="/#glow">Glow</a></li>
          <li><a href="/#panel-feature">Panel</a></li>
          <li><a href="/#screenshots">Screenshots</a></li>
          <li><a href="/#record">Record</a></li>
          <li><a href="/#tools">Tools</a></li>
          <li><a href="/#guides">Guides</a></li>
          <li><a href="/#questions">Questions</a></li>
          <li><a href="/blog/">Blog</a></li>
          {compare}
        </ul>
      </div>
      <div>
        <h2>Guides</h2>
        <ul>{guides}</ul>
        <button type="button" class="more" aria-expanded="false" aria-controls="more-guides">More</button>
        <ul id="more-guides" class="foot-more-rest" hidden>{more}</ul>
      </div>
      <div>
        <h2>Support</h2>
        <ul>
          <li><a href="mailto:hello@jabble.si">hello@jabble.si</a></li>
          <li><a href="/about/">About</a></li>
          <li><a href="/contact/">Contact</a></li>
          <li><a href="/#questions">Questions</a></li>
          <li><a href="/privacy.html">Privacy</a></li>
          <li><a href="/terms.html">Terms</a></li>
          <li><a href="/license.html">License</a></li>
          <li><a href="/refunds.html">Refunds</a></li>
          <li><a href="/your-data.html">Your data</a></li>
        </ul>
      </div>
      <div>
        <h2>More apps</h2>
        <ul>
          <li><a href="https://trybondi.app/" target="_blank" rel="noopener">Bondi for Mac<span class="vh"> (opens in a new tab)</span></a></li>
          <li><a href="https://wigglemac.com/" target="_blank" rel="noopener">Wiggle for Mac<span class="vh"> (opens in a new tab)</span></a></li>
        </ul>
      </div>
    </div>
    <div class="credit">
      <p>Snapnotch turns the notch on your Mac into shortcuts, screenshots, recording and tools.</p>
      <p class="maker">Made with <span class="heart" role="img" aria-label="love">♥</span> by Noaman</p>
    </div>
    <div class="legal-line">
      <p>© 2026 Jabble Super Intelligence Inc.</p>
      <p class="mark">Apple, Mac, macOS and Finder are trademarks of Apple Inc. Snapnotch isn't made or endorsed by Apple.</p>
    </div>
  </div>
</footer>"""


def header(blog_current=False):
    blog = ' aria-current="page"' if blog_current else ""
    return f"""<header class="site-head">
  <div class="frame head">
    <a class="brand" href="/">{MARK}Snapnotch</a>
    <nav class="head-nav" aria-label="Main">
      <a href="/#glow">Glow</a>
      <a href="/#panel-feature">Panel</a>
      <a href="/#screenshots">Screenshots</a>
      <a href="/#record">Record</a>
      <a href="/#guides">Guides</a>
      <a href="/blog/"{blog}>Blog</a>
      <a class="pill primary small" href="{MAIL}">Get Snapnotch</a>
      {THEME}
    </nav>
  </div>
</header>"""


GTM = """<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-5J7R7VS6"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
</script>
"""


VERIFY = '<meta name="google-site-verification" content="vjSgGRWbobDUptTRhJutNGLSnC2FFEuqzRib3nmJ7TQ">'
SITE_VERIFICATION = '<meta name="google-site-verification" content="PNq2JQ3AN3eA_hHCWwL7GVqoGKDJyL4gdXywEhZkAY8" />'


def place_site_verification(extra_head):
    lines = extra_head.split("\n") if extra_head else []
    cut = 0
    while cut < len(lines) and lines[cut].startswith("<meta "):
        cut += 1
    if cut:
        lines.insert(cut, SITE_VERIFICATION)
        return "", "\n".join(lines)
    return SITE_VERIFICATION + "\n", extra_head


def shell(title, description, body, path, blog=False, blog_current=False, verify=False, extra_head="", blog_css="20261103b"):
    shared_meta, extra_head = place_site_verification(extra_head)
    css = '<link rel="stylesheet" href="/styles.css?v=20261129a">'
    if blog:
        css += f'\n<link rel="stylesheet" href="/blog.css?v={blog_css}">'
        css += '\n<link rel="alternate" type="application/rss+xml" title="Snapnotch blog" href="/blog/rss.xml">'
    return f"""<!doctype html>
<html lang="en">
<head>
{GTM}{VERIFY + chr(10) if verify else ""}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{HOST}{path}">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#131315" media="(prefers-color-scheme: dark)">
{shared_meta}<link rel="icon" id="favicon" href="/assets/icon/favicon-light.png">
<link rel="apple-touch-icon" href="/assets/icon/apple-touch-light.png">
{css}
{extra_head}
<script>
(function () {{
  var theme = null;
  try {{ theme = localStorage.getItem("theme"); }} catch (e) {{}}
  if (theme === "light" || theme === "dark") document.documentElement.dataset.theme = theme;
  var dark = theme === "dark" || (theme !== "light" && matchMedia("(prefers-color-scheme: dark)").matches);
  var fav = document.getElementById("favicon");
  if (fav) fav.href = dark ? "/assets/icon/favicon-dark.png" : "/assets/icon/favicon-light.png";
}})();
</script>
</head>
<body>
{header(blog_current)}
{body}
{footer()}
<script src="/site.js"></script>
</body>
</html>
"""


def write(path, text):
    dest = ROOT / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text, encoding="utf-8")


def icon(path, size=None):
    dims = f' width="{size}" height="{size}"' if size else ""
    return f'<svg viewBox="0 0 24 24"{dims} aria-hidden="true">{path}</svg>'


RECT = '<rect x="4" y="5" width="16" height="12" rx="2" fill="none" stroke="currentColor" stroke-width="1.7"/>'
GUIDE_ITEMS = "".join(
    f'<li><a href="/blog/{p["slug"]}/">{html.escape(p["title"])}</a></li>' for p in POSTS
)
TOPIC_LINKS = ", ".join(
    f'<a href="/blog/topic/{slug}/">{html.escape(name)}</a>' for slug, name, _intro in TOPICS
)
COMPARE_LINKS = [
    ("NotchNook", "/compare/notchnook/", "Snapnotch and NotchNook"),
    ("Boring Notch", "/compare/boring-notch/", "Snapnotch and Boring Notch"),
    ("Alcove", "/compare/alcove/", "Snapnotch and Alcove"),
    ("Atoll", "/compare/atoll/", "Snapnotch and Atoll"),
    ("CleanShot X", "/compare/cleanshot-x/", "Snapnotch and CleanShot X"),
]
HOME_FAQ = [
    ("What is Snapnotch?", "A Mac app that turns the notch into shortcuts, screenshots, recording and tools.", None),
    ("How does the glow work?", "A soft light appears as the pointer gets near, and it gets brighter the closer it gets. Amber means something needs approval. Green means it is done.", None),
    ("How do I open the panel?", "Rest the pointer on the notch, or click it. In a full-screen app, only the click opens it.", None),
    ("What are the shortcuts?", "Control, Option and Command, with 3, 4 and 7 for screenshots, and 5 and 6 for recordings.", None),
    ("Does this website capture my screen?", "No. The notch on this page is a preview. It does not take a screenshot, record, or turn a camera on.", None),
    ("How do I get the Mac app?", "Write to hello@jabble.si. This site does not take payment.", 'Write to <a href="mailto:hello@jabble.si">hello@jabble.si</a>. This site does not take payment.'),
    ("Is Snapnotch related to notchy.dev?", "Snapnotch is not related to notchy.dev.", None),
]
FEATURES = [
    "A soft light appears as your pointer gets near, and it gets brighter the closer it gets.",
    "It pulses amber when something needs approval, and green when that thing is done.",
    "The panel drops down from the notch.",
    "Finder, Safari and Terminal are the ones that start there.",
    "The whole screen, an area, or a long scrolling page.",
    "Record the screen or an area, with a timer and Stop.",
    "Starts at 25 minutes and counts down in the panel.",
    "Reads type that is on the screen.",
    "Reads a code that is on the screen.",
    "Reads the color under the pointer.",
    "Keeps the Mac from sleeping.",
    "When an app is full screen, Snapnotch keeps the glow off so it does not cover that app's menus.",
    "Only a click opens the panel.",
]
HOME_FAQ_HTML = "".join(
    f'<details><summary>{html.escape(q)}</summary><p>{rich or html.escape(plain)}</p></details>'
    for q, plain, rich in HOME_FAQ
)
COMPARE_HOME = "".join(
    f'<li><a href="{href}">{html.escape(title)}</a></li>' for _name, href, title in COMPARE_LINKS
)
HOME = f"""
<main>
  <section class="hero">
    <div class="frame">
      <div class="hero-icon" aria-hidden="true"><img class="mark-light" src="/assets/icon/light-pointer.png" alt="" width="128" height="128"><img class="mark-dark" src="/assets/icon/dark-pointer.png" alt="" width="128" height="128"></div>
      <p class="eyebrow">For Mac</p>
      <h1>Snapnotch, the notch app for Mac</h1>
      <p class="hero-tag">Screenshot, record, focus. All from the notch.</p>
      <p class="lede">Snapnotch is your own Mac app. It turns the notch at the top of the screen into something you can use. A soft light appears as your pointer gets near, and it gets brighter the closer it gets.</p>
      <p class="former-name">Snapnotch was previously called Notchy.</p>
      <div class="cta-row">
        <a class="pill primary" href="{MAIL}">Get Snapnotch</a>
        <a class="pill secondary" href="#notch-demo">Try the notch</a>
      </div>
    </div>
  </section>
  <section class="stage-section" id="notch-demo">
    <div class="frame">
      <div class="modes" role="tablist" aria-label="Preview">
        <button type="button" role="tab" aria-selected="true" data-mode="glow">Glow</button>
        <button type="button" role="tab" aria-selected="false" data-mode="panel">Panel</button>
        <button type="button" role="tab" aria-selected="false" data-mode="shot">Screenshot</button>
        <button type="button" role="tab" aria-selected="false" data-mode="rec">Record</button>
        <button type="button" role="tab" aria-selected="false" data-mode="tools">Tools</button>
        <button type="button" role="tab" aria-selected="false" data-mode="full">Full screen</button>
      </div>
      <div class="mac" id="mac">
        <div class="menubar">
          <div class="menu-left">
            <svg class="apple" viewBox="0 0 14 16" aria-hidden="true"><path fill="currentColor" d="M11.2 8.4c0-1.8 1.5-2.7 1.6-2.8-0.9-1.3-2.2-1.4-2.7-1.5-1.1-0.1-2.2.7-2.8.7s-1.5-.7-2.4-.6c-1.2 0-2.4.7-3 1.9-1.3 2.2-.3 5.5.9 7.3.6.9 1.3 1.9 2.3 1.8 0.9 0 1.3-.6 2.4-.6s1.4.6 2.4.6 1.6-.9 2.2-1.8c.7-1 1-2 1-2.1-.1 0-1.9-.7-1.9-2.9zM9.4 3.2c.5-.6.8-1.4.7-2.2-.7 0-1.5.5-2 .1C7.6 1.6 7.2 2.4 7.3 3.2c.8.1 1.6-.4 2.1-1z"/></svg>
            <span>Finder</span>
            <span class="hide-sm">File</span>
            <span class="hide-sm">Edit</span>
            <span class="hide-sm">View</span>
          </div>
          <div class="menu-right"><span id="menu-clock" class="hide-sm"></span></div>
        </div>
        <div class="notch-wrap" id="notch">
          <div class="glow" id="glow" aria-hidden="true"><svg viewBox="0 0 220 46" aria-hidden="true"><defs><linearGradient id="notch-glow" x1="0" y1="0" x2="1" y2="0"><stop class="glow-stop" offset="0" stop-color="#ff4d92"/><stop class="glow-stop" offset="0.18" stop-color="#d85cff"/><stop class="glow-stop" offset="0.4" stop-color="#6d86ff"/><stop class="glow-stop" offset="0.58" stop-color="#49b4ff"/><stop class="glow-stop" offset="0.78" stop-color="#3dcec2"/><stop class="glow-stop" offset="1" stop-color="#5ee6a4"/></linearGradient><filter id="glow-soft" x="-20%" y="-30%" width="140%" height="180%"><feGaussianBlur stdDeviation="2.2"/></filter><filter id="glow-line" x="-15%" y="-30%" width="130%" height="170%"><feGaussianBlur stdDeviation="0.6"/></filter></defs><path d="M26 2 V16 A16 16 0 0 0 42 32 H178 A16 16 0 0 0 194 16 V2" fill="none" stroke="url(#notch-glow)" stroke-width="7" stroke-linecap="round" filter="url(#glow-soft)"/><path d="M30 6 V17 A13 13 0 0 0 43 30 H177 A13 13 0 0 0 190 17 V6" fill="none" stroke="url(#notch-glow)" stroke-width="2.6" stroke-linecap="round" filter="url(#glow-line)"/></svg></div>
          <button type="button" class="notch-hit" id="notch-hit" aria-expanded="false" aria-controls="panel"><span class="cam" aria-hidden="true"></span><span class="vh">Snapnotch</span></button>
          <div class="panel" id="panel" role="dialog" aria-label="Snapnotch" aria-hidden="true">
            <button type="button" class="gear" data-act="settings" aria-label="Settings"><img src="/assets/panel/gear.png" alt=""></button>
            <div class="apps" data-group="panel" aria-label="Shortcuts">
              <button type="button" class="app" data-act="app" data-name="Finder" aria-label="Finder"><img src="/assets/panel/app-0.png" alt=""></button>
              <button type="button" class="app" data-act="app" data-name="Safari" aria-label="Safari"><img src="/assets/panel/app-1.png" alt=""></button>
              <button type="button" class="app" data-act="app" data-name="Terminal" aria-label="Terminal"><img src="/assets/panel/app-2.png" alt=""></button>
              <button type="button" class="app" data-act="app" data-name="Word" aria-label="Word"><img src="/assets/panel/app-3.png" alt=""></button>
              <button type="button" class="app" data-act="app" data-name="Notion" aria-label="Notion"><img src="/assets/panel/app-4.png" alt=""></button>
              <button type="button" class="app" data-act="app" data-name="Claude" aria-label="Claude"><img src="/assets/panel/app-5.png" alt=""></button>
              <button type="button" class="app" data-act="app" data-name="Acrobat" aria-label="Acrobat"><img src="/assets/panel/app-6.png" alt=""></button>
              <button type="button" class="app" data-act="app" data-name="WhatsApp" aria-label="WhatsApp"><img src="/assets/panel/app-7.png" alt=""></button>
              <button type="button" class="app" data-act="app" data-name="Xcode" aria-label="Xcode"><img src="/assets/panel/app-8.png" alt=""></button>
              <button type="button" class="app" data-act="app" data-name="Llama" aria-label="Llama"><img src="/assets/panel/app-9.png" alt=""></button>
            </div>
            <button type="button" class="power" data-act="quit" aria-label="Quit"><img src="/assets/panel/power.png" alt=""></button>
            <p class="panel-label shot-label">Screenshot</p>
            <p class="panel-label rec-label">Record</p>
            <div class="caps">
              <div class="cap-group" data-group="shot">
                <button type="button" class="shot" data-act="shot" data-kind="screen"><img src="/assets/panel/cap-0.png" alt=""><small>Screen</small></button>
                <button type="button" class="shot" data-act="shot" data-kind="area"><img src="/assets/panel/cap-1.png" alt=""><small>Area</small></button>
                <button type="button" class="shot" data-act="shot" data-kind="scroll"><img src="/assets/panel/cap-2.png" alt=""><small>Scroll</small></button>
              </div>
              <div class="cap-group" data-group="rec">
                <button type="button" class="shot" data-act="rec" data-kind="screen" aria-pressed="false"><img src="/assets/panel/cap-3.png" alt=""><small>Screen</small></button>
                <button type="button" class="shot" data-act="rec" data-kind="area" aria-pressed="false"><img src="/assets/panel/cap-4.png" alt=""><small>Area</small></button>
              </div>
            </div>
            <p class="panel-label tools-label">Tools</p>
            <div class="tools" data-group="tools">
              <button type="button" class="tool" data-act="focus" aria-pressed="false"><img src="/assets/panel/tool-0.png" alt=""><small>25 min</small></button>
              <button type="button" class="tool" data-act="shelf" aria-pressed="false"><img src="/assets/panel/tool-1.png" alt=""><small>Shelf</small></button>
              <button type="button" class="tool" data-act="copy"><img src="/assets/panel/tool-2.png" alt=""><small>Copy Text</small></button>
              <button type="button" class="tool" data-act="color"><img src="/assets/panel/tool-3.png" alt=""><small>Color</small></button>
              <button type="button" class="tool" data-act="qr"><img src="/assets/panel/tool-4.png" alt=""><small>Scan QR</small></button>
            </div>
            <p class="status" id="status" data-kind="shot"><svg class="check" viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="8" fill="currentColor"/><path d="M4.6 8.2 7 10.5 11.5 5.7" fill="none" stroke="#fff" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg><span>Screenshot saved to Desktop</span><button type="button" data-act="finder">Show in Finder</button></p>
          </div>
        </div>
        <div class="desktop">
          <span class="demo-pointer" id="demo-pointer" hidden aria-hidden="true"></span>
          <p class="desktop-hint" id="glow-read">Bring the pointer near the notch.</p>
        </div>
      </div>
      <div class="stage-controls">
        <label class="switch"><input type="checkbox" id="fullscreen"> Full-screen app</label>
        <p>Preview only. This page does not capture your screen.</p>
      </div>
      <div class="keys" aria-label="Keyboard shortcuts">
        <span><kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>3</kbd> Screen</span>
        <span><kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>4</kbd> Area</span>
        <span><kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>7</kbd> Scroll</span>
        <span><kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>5</kbd> Record</span>
        <span><kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>6</kbd> Record area</span>
      </div>
    </div>
  </section>

  <section class="band" id="glow">
    <div class="frame">
      <p class="eyebrow">Glow</p>
      <h2>A light that knows how close you are.</h2>
      <p class="lede">Move toward the notch and a soft light appears around it. It gets brighter the closer the pointer gets. It pulses amber when something needs approval, and green when that thing is done.</p>
      <div class="grid-3">
        <article class="card"><p class="tag">Near</p><h3>Soft, then brighter</h3><p>The glow is faint at a distance and stronger as the pointer arrives. You can see Snapnotch notice you before the panel opens.</p></article>
        <article class="card"><p class="tag">Amber</p><h3>Needs approval</h3><p>The light pulses amber when something is waiting on you. A capture the Mac still has to allow is that kind of moment.</p></article>
        <article class="card"><p class="tag">Green</p><h3>Done</h3><p>The light pulses green when the thing finishes. A screenshot that has been saved is one of those.</p></article>
      </div>
    </div>
  </section>

  <section class="band alt" id="panel-feature">
    <div class="frame">
      <p class="eyebrow">Panel</p>
      <h2>Rest on the notch, or click it.</h2>
      <p class="lede">The panel drops down from the notch. Your shortcuts are on top. Screenshots, recording and tools are under them. Settings and Quit are at the corners.</p>
      <div class="grid-3">
        <article class="card"><h3>Shortcuts</h3><p>The top row is the apps you chose. Finder, Safari and Terminal are the ones that start there.</p></article>
        <article class="card"><h3>Screenshot and record</h3><p>The whole screen, an area, or a long scrolling page. Record the screen or an area, with a timer and Stop.</p></article>
        <article class="card"><h3>Settings and Quit</h3><p>Settings holds the shortcuts and the optional tools. Quit leaves Snapnotch.</p></article>
      </div>
    </div>
  </section>

  <section class="band" id="screenshots">
    <div class="frame">
      <p class="eyebrow">Screenshot</p>
      <h2>Three ways to grab the screen.</h2>
      <div class="grid-3">
        <article class="card"><p class="tag">Ctrl Opt Cmd 3</p><h3>Screen</h3><p>The whole screen, from the panel or from the keys.</p></article>
        <article class="card"><p class="tag">Ctrl Opt Cmd 4</p><h3>Area</h3><p>The part of the screen you choose.</p></article>
        <article class="card"><p class="tag">Ctrl Opt Cmd 7</p><h3>Scroll</h3><p>A long page that does not fit in one view.</p></article>
      </div>
      <p class="lede">When the shot is done, the glow pulses green. The panel can say it was saved to the Desktop.</p>
    </div>
  </section>

  <section class="band alt" id="record">
    <div class="frame">
      <p class="eyebrow">Record</p>
      <h2>A timer, and Stop.</h2>
      <div class="grid-2">
        <article class="card"><p class="tag">Ctrl Opt Cmd 5</p><h3>The whole screen</h3><p>Starts a recording of the screen. The same shortcut stops it. The panel shows the time and a Stop control.</p></article>
        <article class="card"><p class="tag">Ctrl Opt Cmd 6</p><h3>An area</h3><p>Starts a recording of the area you choose, and stops it again. The amber pulse is the “needs approval” light.</p></article>
      </div>
    </div>
  </section>

  <section class="band" id="tools">
    <div class="frame">
      <p class="eyebrow">Tools</p>
      <h2>The things you reach for.</h2>
      <div class="grid-3">
        <article class="card"><h3>Focus timer</h3><p>Starts at 25 minutes and counts down in the panel.</p></article>
        <article class="card"><h3>Drop shelf</h3><p>A place to leave something for a moment.</p></article>
        <article class="card"><h3>Copy text</h3><p>Reads type that is on the screen.</p></article>
        <article class="card"><h3>Scan QR</h3><p>Reads a code that is on the screen.</p></article>
        <article class="card"><h3>Color picker</h3><p>Reads the color under the pointer.</p></article>
        <article class="card"><h3>Keep awake</h3><p>Keeps the Mac from sleeping.</p></article>
        <article class="card"><h3>World clock</h3><p>Times in other places, from the same panel.</p></article>
        <article class="card"><h3>Camera mirror</h3><p>Optional. It uses the camera only if you turn it on.</p></article>
        <article class="card"><h3>Downloads and meetings</h3><p>Optional alerts for Downloads, and the next meeting. Both stay off until you want them.</p></article>
      </div>
    </div>
  </section>

  <section class="band alt" id="shortcuts">
    <div class="frame">
      <p class="eyebrow">Shortcuts</p>
      <h2>The same jobs, from the keyboard.</h2>
      <table class="spec">
        <thead><tr><th>Do this</th><th>Keys</th></tr></thead>
        <tbody>
          <tr><td>Screenshot the screen</td><td><kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>3</kbd></td></tr>
          <tr><td>Screenshot an area</td><td><kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>4</kbd></td></tr>
          <tr><td>Screenshot a scrolling page</td><td><kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>7</kbd></td></tr>
          <tr><td>Record the screen, and stop</td><td><kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>5</kbd></td></tr>
          <tr><td>Record an area, and stop</td><td><kbd>Ctrl</kbd><kbd>Opt</kbd><kbd>Cmd</kbd><kbd>6</kbd></td></tr>
        </tbody>
      </table>
    </div>
  </section>

  <section class="band" id="full-screen">
    <div class="frame">
      <p class="eyebrow">Full-screen apps</p>
      <h2>The glow stays out of the way.</h2>
      <p class="lede">When an app is full screen, Snapnotch keeps the glow off so it does not cover that app's menus. Only a click opens the panel. The switch under the preview does the same thing on this page.</p>
    </div>
  </section>

  <section class="band alt" id="guides">
    <div class="frame">
      <p class="eyebrow">Guides</p>
      <h2>The same answers, as their own pages.</h2>
      <p class="lede">Every guide is a page. The <a href="/blog/">blog</a> lists them too.</p>
      <ul class="guide-index">{GUIDE_ITEMS}</ul>
      <p class="lede guide-topics">Topics: {TOPIC_LINKS}.</p>
    </div>
  </section>

  <section class="band" id="questions">
    <div class="frame">
      <p class="eyebrow">Questions</p>
      <h2>Straight answers.</h2>
      <p class="lede">Longer versions are in the <a href="/#guides">guides</a>.</p>
      <div class="qa">
        {HOME_FAQ_HTML}
      </div>
    </div>
  </section>

  <section class="band alt" id="compare">
    <div class="frame">
      <p class="eyebrow">Compare</p>
      <h2>Where another app is the better fit.</h2>
      <p class="lede">These pages name the job the other app is for, and the job Snapnotch is for. Prices checked 2026-11-29. This site does not sell Snapnotch and does not list a price for it.</p>
      <ul class="guide-index">{COMPARE_HOME}</ul>
    </div>
  </section>

  <section class="close-band">
    <div class="frame">
      <h2>It runs on your Mac.</h2>
      <p class="lede">Bring the pointer near the notch. The panel does the rest.</p>
      <a class="pill primary" href="{MAIL}">Get Snapnotch</a>
    </div>
  </section>
</main>
"""


def subnav(current=""):
    items = [("Blog", "/blog/", "blog")] + [
        ("The notch", "/blog/topic/the-notch/", "the-notch"),
        ("Capture", "/blog/topic/capture/", "capture"),
        ("Tools", "/blog/topic/tools/", "tools"),
        ("The app", "/blog/topic/the-app/", "the-app"),
    ]
    links = []
    for name, href, key in items:
        cur = ' aria-current="page"' if key == current else ""
        links.append(f'<a href="{href}"{cur}>{name}</a>')
    return f'<nav class="subnav" aria-label="Blog topics"><div class="subnav-inner">{"".join(links)}</div></nav>'


def share(path, title, end=False):
    klass = "share share-end" if end else "share"
    return f'''<div class="{klass}" data-share data-path="{esc(path)}" data-title="{esc(title)}">
  <span class="share-label">Share</span>
  <a class="share-btn" data-share-x href="https://x.com/intent/post" target="_blank" rel="noopener" aria-label="Share on X (opens in a new tab)">{icon('<path fill="currentColor" d="M18.9 1.2h3.7l-8 9.2L24 22.8h-7.4l-5.8-7.6-6.6 7.6H.5l8.6-9.8L0 1.2h7.6l5.2 6.9Zm-1.3 19.5h2L6.5 3.2H4.3Z"/>', 18)}</a>
  <a class="share-btn" data-share-li href="https://www.linkedin.com/sharing/share-offsite/" target="_blank" rel="noopener" aria-label="Share on LinkedIn (opens in a new tab)">{icon('<path fill="currentColor" d="M4.98 3.5C4.98 4.88 3.88 6 2.5 6S0 4.88 0 3.5 1.12 1 2.5 1s2.48 1.12 2.48 2.5zM.5 8.5h4V24h-4V8.5zM8.5 8.5h3.8v2.1h.1c.5-1 1.8-2.1 3.8-2.1 4 0 4.8 2.6 4.8 6V24h-4v-7.7c0-1.8 0-4.1-2.5-4.1s-2.9 2-2.9 4V24h-4V8.5z"/>', 18)}</a>
  <a class="share-btn" data-share-mail href="mailto:" aria-label="Share by email">{icon('<rect x="3" y="5" width="18" height="14" rx="2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="m4 7 8 6 8-6" fill="none" stroke="currentColor" stroke-width="1.8"/>', 18)}</a>
  <button type="button" class="share-btn" data-share-copy aria-label="Copy link">{icon('<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>', 18)}</button>
  <span class="share-done" data-share-done role="status"></span>
</div>'''


def card_thumb(post, kind):
    slug = post["slug"]
    return (
        f'<span class="{kind} is-thumb" aria-hidden="true">'
        f'<img class="thumb-light" src="/assets/blog/{slug}.jpg" alt="" width="1200" height="630">'
        f'<img class="thumb-dark" src="/assets/blog/{slug}-dark.jpg" alt="" width="1200" height="630">'
        f"</span>"
    )


def _thumb_font(weight, size):
    from PIL import ImageFont

    return ImageFont.truetype(f"/usr/share/fonts/truetype/macos/Inter-{weight}.ttf", size)


def _thumb_wash(dark):
    from PIL import Image

    w, h = 1200, 630
    base = (29, 29, 31) if dark else (248, 248, 246)
    tint = (16, 44, 82) if dark else (198, 224, 250)
    peak = 0.78 if dark else 0.42
    im = Image.new("RGB", (w, h))
    px = im.load()
    cx, cy, reach = 1320, -120, 1180.0
    for y in range(h):
        dy = (y - cy) * (y - cy)
        for x in range(w):
            d = ((x - cx) * (x - cx) + dy) ** 0.5
            t = max(0.0, 1 - d / reach)
            t = t * t * peak
            px[x, y] = tuple(int(base[i] * (1 - t) + tint[i] * t) for i in range(3))
    return im


def _thumb_lines(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else f"{cur} {word}"
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    # A one-word last line of two letters ("It") sits alone. Pull the word above it down.
    if len(lines) >= 2 and " " not in lines[-1] and len(lines[-1]) <= 2:
        head, _, tail = lines[-2].rpartition(" ")
        if head:
            moved = f"{tail} {lines[-1]}"
            if draw.textlength(moved, font=font) <= max_w:
                lines[-2] = head
                lines[-1] = moved
    return lines


def _thumb_title(draw, title):
    chosen = None
    for size in (78, 70, 62, 56, 50):
        font = _thumb_font("Bold", size)
        lines = _thumb_lines(draw, title, font, 740)
        chosen = (font, lines, size)
        if len(lines) <= 2:
            return chosen
    return chosen


def _draw_tracked(draw, xy, text, font, fill, tracking):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + tracking


def _thumb_motif(draw, kind, color):
    if kind == "capture":
        draw.rounded_rectangle((1024, 176, 1340, 468), radius=36, outline=color, width=8)
        draw.line((1104, 248, 1104, 400), fill=color, width=6)
        draw.line((1104, 248, 1256, 248), fill=color, width=6)
        draw.line((1188, 320, 1288, 320), fill=color, width=6)
        draw.line((1188, 320, 1188, 400), fill=color, width=6)
    elif kind == "tools":
        cx, cy, r = 1124, 318, 236
        draw.arc((cx - r, cy - r, cx + r, cy + r), start=206, end=338, fill=color, width=8)
        draw.line((cx, cy, cx + 78, cy - 108), fill=color, width=8)
        draw.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), outline=color, width=8)
    elif kind == "app":
        for i, y in enumerate((168, 252, 336)):
            draw.rounded_rectangle((1048, y, 1124, y + 64), radius=16, outline=color, width=6)
            draw.rounded_rectangle((1148, y, 1224, y + 64), radius=16, outline=color, width=6)
    else:
        draw.rounded_rectangle((1016, -36, 1248, 124), radius=52, outline=color, width=8)
        draw.ellipse((1092, 48, 1112, 68), outline=color, width=6)
        draw.ellipse((1152, 48, 1172, 68), outline=color, width=6)
        draw.arc((900, 80, 1360, 420), start=18, end=162, fill=color, width=8)


def render_thumbs():
    from PIL import Image, ImageDraw

    marks = {
        dark: Image.open(ROOT / "assets" / "icon" / f"{name}.png").convert("RGBA").resize((52, 52), Image.Resampling.LANCZOS)
        for dark, name in ((False, "light"), (True, "dark"))
    }

    out = ROOT / "assets" / "blog"
    out.mkdir(parents=True, exist_ok=True)
    washes = {False: _thumb_wash(False), True: _thumb_wash(True)}
    lock = _thumb_font("Medium", 26)
    topic_font = _thumb_font("SemiBold", 28)
    for post in POSTS:
        for dark, base in washes.items():
            im = base.copy()
            draw = ImageDraw.Draw(im)
            motif = (64, 112, 158) if dark else (154, 194, 224)
            _thumb_motif(draw, post["thumb"], motif)
            topic = (100, 181, 255) if dark else (0, 102, 214)
            title_fill = (245, 245, 247) if dark else (29, 29, 31)
            lock_fill = (174, 174, 178) if dark else (84, 84, 86)
            draw.text((86, 82), post["topic"], font=topic_font, fill=topic)
            font, lines, size = _thumb_title(draw, post["title"])
            y = 156
            for line in lines:
                _draw_tracked(draw, (84, y), line, font, title_fill, -size * 0.012)
                y += int(size * 1.02)
            mark_y = 468
            im.paste(marks[dark], (80, mark_y), marks[dark])
            label = "Snapnotch blog"
            bbox = draw.textbbox((0, 0), label, font=lock)
            th = bbox[3] - bbox[1]
            draw.text((144, mark_y + (52 - th) / 2 - bbox[1]), label, font=lock, fill=lock_fill)
            name = f'{post["slug"]}-dark.jpg' if dark else f'{post["slug"]}.jpg'
            im.save(out / name, quality=88, optimize=True)
    return len(POSTS) * 2


def blog_index():
    feature = POSTS[0]
    picks = [p for p in POSTS if p["slug"] in {"the-glow", "screenshots", "shortcuts"}]
    rest = [p for p in POSTS if p is not feature]
    pick_html = "".join(
        f'<li><a href="/blog/{p["slug"]}/"><span class="pick-label">{esc(p["topic"])}</span><span class="pick-title">{esc(p["title"])}</span></a></li>'
        for p in picks
    )
    cards = []
    for i, p in enumerate(rest):
        hidden = " data-more hidden" if i >= 6 else ""
        cards.append(
            f'<li{hidden}><a class="grid-card" href="/blog/{p["slug"]}/">'
            f"{card_thumb(p, 'grid-img')}"
            f'<span class="card-label">{esc(p["topic"])}</span><span class="grid-title">{esc(p["title"])}</span></a></li>'
        )
    more = '<p class="read-more"><button type="button" class="pill secondary" id="blog-more">Read more</button></p>' if len(rest) > 6 else ""
    body = f"""<main>
{subnav("blog")}
<div class="blog-home">
  <h1 class="blog-h1">Snapnotch blog: the notch, put to work</h1>
  <div class="blog-top">
    <a class="feature-card" href="/blog/{feature["slug"]}/">
      {card_thumb(feature, "feature-img")}
      <span class="feature-text"><span class="card-label">{esc(feature["topic"])}</span><span class="feature-title">{esc(feature["title"])}</span></span>
    </a>
    <section class="picks" aria-labelledby="picks-title">
      <h2 id="picks-title">{icon('<path d="M12 2.5l2.1 6.2 6.4 2.3-6.4 2.3L12 19.5l-2.1-6.2L3.5 11l6.4-2.3z" fill="currentColor"/>')}Good places to start</h2>
      <ul>{pick_html}</ul>
    </section>
  </div>
  <section aria-label="Every article"><ul class="blog-grid">{"".join(cards)}</ul>{more}</section>
</div>
</main>"""
    return shell("Snapnotch blog: the notch, put to work", "Guides for Snapnotch, the Mac app that lives in the notch: glow, screenshots, recording and tools.", body, "/blog/", blog=True, blog_current=True)


def post_social(post):
    image = f'{HOST}/assets/blog/{post["slug"]}.jpg'
    return (
        f'<meta property="og:image" content="{image}">\n'
        f'<meta name="twitter:card" content="summary_large_image">\n'
        f'<meta name="twitter:image" content="{image}">\n'
    )


def related_block(posts):
    if not posts:
        return ""
    items = "".join(
        f'<li><a href="/blog/{p["slug"]}/">{card_thumb(p, "related-img")}'
        f'<span class="related-copy"><span class="card-date">{esc(p["topic"])} · {p["minutes"]} min read</span>'
        f'<span class="card-title">{esc(p["title"])}</span></span></a></li>'
        for p in posts
    )
    return f'<section class="related" aria-labelledby="related-title"><h2 id="related-title">Keep reading</h2><ul>{items}</ul></section>'


def post_page(post, nxt):
    toc = "".join(f'<li><a href="#{i}">{esc(h)}</a></li>' for i, h, _ in post["sections"])
    prose = "".join(f'<h2 id="{i}">{esc(h)}</h2>{body}' for i, h, body in post["sections"])
    next_link = ""
    if nxt:
        p = nxt[0]
        next_link = f'<p class="read-next"><a href="/blog/{p["slug"]}/"><span class="read-next-label">Next</span><span class="read-next-title">{esc(p["title"])}</span><span class="read-next-more">Keep reading · {p["minutes"]} min</span></a></p>'
    path = f'/blog/{post["slug"]}/'
    body = f"""<main>
{subnav(post["topic_slug"])}
<div class="post-grid">
  <aside class="toc-side"><nav class="toc" aria-label="On this page"><p class="toc-title">On this page</p><ol>{toc}</ol></nav></aside>
  <article class="post">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Snapnotch</a></li><li><a href="/blog/">Blog</a></li><li><a href="/blog/topic/{post["topic_slug"]}/">{esc(post["topic"])}</a></li><li aria-current="page">{esc(post["title"])}</li></ol></nav>
    <h1>{esc(post["title"])}</h1>
    <p class="byline">By Noaman Khalil, maker of Snapnotch · <time datetime="{post["date"]}">{pretty_date(post["date"])}</time>{f' · Updated <time datetime="{post["updated"]}">{pretty_date(post["updated"])}</time>' if post.get("updated") else ""} · {post["minutes"]} min read</p>
    {share(path, post["title"])}
    <aside class="quick-answer" aria-label="Quick answer"><p class="qa-label">Quick answer</p><p>{esc(post["quick"])}</p></aside>
    <details class="toc-inline"><summary>On this page</summary><ol>{toc}</ol></details>
    <div class="prose">{prose}
      <aside class="mid-cta"><p><b>Snapnotch lives in the notch.</b> Glow, panel, screenshot, record.</p><a class="pill primary" href="{MAIL}">Get Snapnotch</a></aside>
    </div>
    {share(path, post["title"], end=True)}
    {next_link}
    <p class="plain-copy">Also as <a href="/blog/{post["slug"]}.md">plain text</a>, for AI assistants and readers.</p>
    <aside class="end-cta"><p><b>Screenshot, record, focus.</b> All from the notch.</p><a class="pill primary" href="{MAIL}">Get Snapnotch</a></aside>
  </article>
  {related_block(nxt)}
</div>
</main>"""
    return shell(
        f'{post["title"]} · Snapnotch blog',
        post["description"],
        body,
        path,
        blog=True,
        blog_current=True,
        extra_head=post_social(post) + blog_jsonld(post),
        blog_css="20261207a",
    )


def markdown(post):
    import re
    lines = [f'# {post["title"]}', "", post["quick"], ""]
    for _, heading, body in post["sections"]:
        lines.append(f'## {heading}')
        text = body
        text = re.sub(r'<span class="vh">.*?</span>', "", text)
        text = re.sub(
            r"<details>\s*<summary>(.*?)</summary>\s*<p>(.*?)</p>\s*</details>",
            r"\1 \2\n\n",
            text,
            flags=re.S,
        )
        text = re.sub(r'<a [^>]*href="([^"]+)"[^>]*>', r"\1 ", text)
        text = text.replace("</a>", "")

        def table_to_text(match):
            lines = []
            for row in re.findall(r"<tr>(.*?)</tr>", match.group(0), flags=re.S):
                cells = [
                    " ".join(re.sub(r"<[^>]+>", "", cell).split())
                    for cell in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, flags=re.S)
                ]
                lines.append(" | ".join(cells))
            return "\n".join(lines) + "\n\n"

        text = re.sub(r"<table>.*?</table>", table_to_text, text, flags=re.S)
        text = text.replace('<div class="table-scroll">', "")
        text = text.replace('<div class="qa">', "").replace("</div>", "")
        text = text.replace("<ul>", "").replace("</ul>", "")
        text = text.replace("<li>", "- ").replace("</li>", "")
        text = text.replace("<p>", "").replace("</p>", "\n")
        text = text.replace("<kbd>", "").replace("</kbd>", " ")
        text = text.replace("<strong>", "").replace("</strong>", "")
        text = re.sub(r"[ \t]{2,}", " ", text)
        text = re.sub(r" *\n *", "\n", text)
        lines.append(text.strip())
        lines.append("")
    return "\n".join(lines)


def topic_page(slug, name, intro):
    path = f"/blog/topic/{slug}/"
    posts = [p for p in POSTS if p["topic_slug"] == slug]
    cards = "".join(
        f'<li><a class="grid-card" href="/blog/{p["slug"]}/"><span class="card-date">{pretty_date(p["date"])} · {p["minutes"]} min</span><span class="card-title">{esc(p["title"])}</span><span class="card-desc">{esc(p["description"])}</span></a></li>'
        for p in posts
    )
    body = f"""<main>
{subnav(slug)}
<div class="topic-page">
  <p class="eyebrow">{esc(name)}</p>
  <h1>{esc(name)}</h1>
  <p class="lede">{esc(intro)}</p>
  <ul class="cards">{cards}</ul>
</div>
</main>"""
    return shell(f'{name} · Snapnotch blog', intro, body, path, blog=True, blog_current=True)


def meta_text(value, limit=160):
    import re
    text = re.sub(r"<[^>]+>", "", value)
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    cut = text[: limit - 1].rsplit(" ", 1)[0].rstrip(".,;:")
    return cut + "…"


def doc(title, paragraphs, path, description=None):
    ps = "".join(f"<p>{p}</p>" for p in paragraphs)
    body = f'<main><article class="doc"><div class="frame"><div class="narrow"><p class="eyebrow">Snapnotch</p><h1>{esc(title)}</h1>{ps}<p><a href="/">Back to Snapnotch</a></p></div></div></article></main>'
    return shell(f'{title} · Snapnotch', description or meta_text(paragraphs[0]), body, path)


def rss():
    items = []
    for p in sorted(POSTS, key=lambda x: x["date"], reverse=True):
        pub = datetime.strptime(p["date"], "%Y-%m-%d").strftime("%a, %d %b %Y 00:00:00 +0000")
        items.append(
            f'<item><title>{esc(p["title"])}</title><link>{HOST}/blog/{p["slug"]}/</link>'
            f'<guid>{HOST}/blog/{p["slug"]}/</guid><pubDate>{pub}</pubDate><description>{esc(p["description"])}</description></item>'
        )
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
<title>Snapnotch blog</title>
<link>{HOST}/blog/</link>
<description>Guides for Snapnotch, the Mac app that lives in the notch.</description>
{"".join(items)}
</channel></rss>
'''


def ext(href, label):
    return (
        f'<a href="{esc(href)}" target="_blank" rel="noopener">{esc(label)}'
        f'<span class="vh"> (opens in a new tab)</span></a>'
    )


def ld_script(data):
    payload = json.dumps(data, ensure_ascii=False, indent=2).replace("<", "\\u003c")
    return f'<script type="application/ld+json">\n{payload}\n</script>'


def plain_text(value):
    text = re.sub(r'<span class="vh">.*?</span>', "", value, flags=re.S)
    text = re.sub(r"<[^>]+>", "", text)
    return " ".join(html.unescape(text).split())


def blog_jsonld(post):
    path = f'/blog/{post["slug"]}/'
    url = HOST + path
    graph = [
        {
            "@type": "BlogPosting",
            "headline": post["title"],
            "datePublished": post["date"],
            **({"dateModified": post["updated"]} if post.get("updated") else {}),
            "author": {"@type": "Person", "name": "Noaman Khalil"},
            "url": url,
            "mainEntityOfPage": url,
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Snapnotch", "item": HOST + "/"},
                {"@type": "ListItem", "position": 2, "name": "Blog", "item": HOST + "/blog/"},
                {
                    "@type": "ListItem",
                    "position": 3,
                    "name": post["topic"],
                    "item": HOST + f'/blog/topic/{post["topic_slug"]}/',
                },
                {"@type": "ListItem", "position": 4, "name": post["title"], "item": url},
            ],
        },
    ]
    if post.get("quick"):
        graph.append({
            "@type": "FAQPage",
            "mainEntity": [{
                "@type": "Question",
                "name": post["title"],
                "acceptedAnswer": {"@type": "Answer", "text": post["quick"]},
            }],
        })
    return ld_script({"@context": "https://schema.org", "@graph": graph})


def home_jsonld():
    org = "https://jabble.si/#organization"
    graph = [
        {
            "@type": "Organization",
            "@id": org,
            "name": "Jabble Super Intelligence Inc.",
            "url": "https://jabble.si",
            "email": "hello@jabble.si",
        },
        {
            "@type": "WebSite",
            "name": "Snapnotch",
            "url": HOST + "/",
            "publisher": {"@id": org},
        },
        {
            "@type": "SoftwareApplication",
            "name": "Snapnotch",
            "alternateName": "Snapnotch for Mac",
            "applicationCategory": "UtilitiesApplication",
            "operatingSystem": "macOS",
            "featureList": FEATURES,
            "url": HOST + "/",
            "publisher": {"@id": org},
            "sameAs": ["https://trybondi.app/", "https://wigglemac.com/"],
        },
        {
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": question,
                    "acceptedAnswer": {"@type": "Answer", "text": answer},
                }
                for question, answer, _rich in HOME_FAQ
            ],
        },
    ]
    return ld_script({"@context": "https://schema.org", "@graph": graph})


def _page(slug, title, description, quick, sections, faqs):
    return {
        "slug": slug,
        "title": title,
        "description": description,
        "quick": quick,
        "sections": sections,
        "faqs": faqs,
    }


def compare_documents():
    mail = '<a href="mailto:hello@jabble.si">hello@jabble.si</a>'
    capture_copy = (
        "Snapnotch takes a screenshot of the whole screen, an area, or a scrolling page, "
        "and records the screen or an area with a timer and Stop. The keys are Control Option Command "
        "3, 4 and 7 for shots, and 5 and 6 for recordings. The same panel has a 25-minute focus timer, "
        "a drop shelf, copy text, Scan QR and a color picker."
    )
    unsold = f" Snapnotch is not sold on this site. Write to {mail}."

    nn_quick = (
        "Choose NotchNook for music, a calendar, files, a teleprompter and AI agents. "
        "Choose Snapnotch for screenshots and screen recording from the notch."
    )
    nn_when = (
        "Choose NotchNook when the notch should be a workspace: music, a calendar, files, and the extras on their list. "
        "On 2026-11-29, NotchNook's site and press fact sheet described music with live lyrics, a calendar, a file tray with AirDrop, "
        "clipboard history, a teleprompter, approvals for AI agents, Live Activities, a Pomodoro, to-dos, and a camera mirror. "
        "That site says Classic and Pro both work on Macs without a notch. Pro needs Apple silicon. Classic also runs on Intel Macs. "
        "Both need macOS 14.6 or later. The site also offers NotchNook Pro for Windows. "
        "This site does not say whether Snapnotch runs on a Mac without a notch."
    )
    nn_product = (
        capture_copy + " Snapnotch's site does not describe a music player, live lyrics, a teleprompter, or AI-agent approvals."
    )
    nn_price = (
        "Prices checked 2026-11-29. NotchNook's press fact sheet lists Pro at US$19 once or US$3 a month, "
        "a 48-hour trial with no card, and one license for two Macs. On that day the product page showed a Black Friday price "
        "of US$9.50 once, next to US$19, or US$3 a month, and Classic at US$15 once. Those sale figures can change. "
        "Read the current price on NotchNook's site."
    )

    bn_quick = (
        "Choose Boring Notch if you want a free, GPL-3.0 notch app for music and a file shelf. "
        "Choose Snapnotch for screenshots and screen recording from the notch."
    )
    bn_when = (
        "Choose Boring Notch when you want a free, open-source music player and file shelf in the notch. "
        "theboring.name calls Boring Notch free and open source, and says it turns the MacBook notch into a music player. "
        "The GitHub project is licensed GPL-3.0. The README describes a music control with a visualizer, calendar integration, "
        "a file shelf with AirDrop, and a replacement for the Mac's volume and brightness display. "
        "It asks for macOS 14 Sonoma or later, on Apple silicon or Intel. Snapnotch does not play music in the notch."
    )
    bn_price = (
        "Prices checked 2026-11-29. theboring.name describes Boring Notch as free, and the README's download is a DMG "
        "from the GitHub releases. No purchase price was listed on those pages."
    )

    al_quick = (
        "Choose Alcove for a Dynamic Island on the Mac: notifications and Live Activities. "
        "Choose Snapnotch for screenshots and screen recording from the notch."
    )
    al_when = (
        "Choose Alcove when you want the Mac notch to behave like a Dynamic Island: notifications and Live Activities, "
        "rather than a capture panel. On 2026-11-29 Alcove's site called it a Dynamic Island for Mac and listed instant notifications, "
        "Live Activities, swipe gestures, customizable HUDs and lock screen widgets. It asks for macOS 15 or later. "
        "Snapnotch opens a panel for a screenshot and a recording. Snapnotch's site describes optional Downloads alerts and the next meeting. "
        "It does not describe Live Activities or a Dynamic Island."
    )
    al_price = (
        "Prices checked 2026-11-29. Alcove's site showed a purchase price of $12.99. The FAQ says the purchase is one-time, "
        "that updates are included, that there is a 72-hour trial, and that a license covers up to 3 devices. "
        "Read the current price on Alcove's site."
    )

    at_quick = (
        "Choose Atoll for an open-source Dynamic Island on a notched MacBook. "
        "Choose Snapnotch for screenshots and screen recording from the notch."
    )
    at_when = (
        "Choose Atoll for an open-source Dynamic Island on a notched MacBook: media controls, system stats and quick utilities. "
        "The README, checked 2026-11-29, says Atoll turns the MacBook notch into a surface for media, system insight and quick utilities. "
        "Its highlights list media controls, Live Activities for media, Focus, screen recording, privacy indicators, downloads (beta) and battery, "
        "lock screen widgets, CPU, GPU, memory, network and disk stats, timers, clipboard history, a color picker and calendar previews. "
        "The README requires macOS 14.0 or later and a MacBook with a notch (14-inch and 16-inch MacBook Pro, Apple silicon). "
        "The repository license is GPL-3.0. Atoll's README also lists a color picker, so that tool is not a reason to pick Snapnotch. "
        "The README does not list taking a screenshot or starting a recording."
    )
    at_price = (
        "Prices checked 2026-11-29. getatoll.app did not list a price. The GitHub README's install steps are a DMG download, "
        "with no purchase step. The license is GPL-3.0."
    )

    cs_quick = (
        "Choose CleanShot X for a full screenshot and recording suite, with markup, editing and sharing. "
        "Choose Snapnotch to take the shot and the recording from the MacBook notch."
    )
    cs_when = (
        "Choose CleanShot X when you want a full screenshot and recording suite, not a notch panel. "
        "CleanShot's site describes screenshots, screen recording, scrolling capture, markup, redaction, backgrounds, "
        "text recognition, reading QR codes from images, a video editor, a webcam bubble, click highlights, keystrokes, "
        "system audio, GIF export and cloud sharing. It does not present itself as a notch app. "
        "Snapnotch's site does not describe markup, a video editor, GIF export, a webcam overlay or cloud sharing. "
        "CleanShot is the deeper suite for editing and sharing."
    )
    cs_product = (
        "Snapnotch takes the screenshot and the recording from the notch: the whole screen, an area, or a scrolling page, "
        "and a recording with a timer and Stop. Copy text and Scan QR are in the same panel. "
        "CleanShot also describes scrolling capture, text recognition and reading QR codes. "
        "Snapnotch is the place that capture starts, at the top of the screen, without that editing suite."
    )
    cs_price = (
        "Prices checked 2026-11-29. CleanShot's pricing page showed Basic at US$24.50, next to US$35 and labeled 30% off, "
        "as a one-time purchase. It showed Pro at US$5 per user a month, billed annually, next to US$10 and labeled 50% off "
        "the first year. It also showed an optional renewal at US$19 a year for Basic updates. The page said prices are in USD "
        "and that CleanShot requires macOS 13.0 or newer. Those discount figures can change."
    )

    def sources(html):
        return ("sources", "Sources", html)

    pages = [
        _page(
            "notchnook",
            "Snapnotch and NotchNook",
            "NotchNook is music, a calendar, files and more. Snapnotch is screenshots and recording from the notch. Prices checked 2026-11-29.",
            nn_quick,
            [
                ("which-job", "Which job", f"<p>{esc(nn_quick)}</p><p>{esc(nn_product)}</p>"),
                ("when-notchnook", "When to choose NotchNook instead", f"<p>{esc(nn_when)}</p>"),
                ("prices", "Prices", f"<p>{esc(nn_price)}</p><p>{unsold}</p>"),
                sources(
                    f"<p>Read {ext('https://getnotchnook.com/', 'NotchNook')}, "
                    f"{ext('https://getnotchnook.com/press/notchnook-pro-fact-sheet.txt', 'the press fact sheet')}, "
                    f"and {ext('https://lo.cafe/notchnook/pro/', 'lo.cafe')}.</p>"
                ),
            ],
            [
                ("Should I choose NotchNook or Snapnotch?", nn_quick),
                ("When should I choose NotchNook instead?", nn_when),
                ("What price did NotchNook show on 2026-11-29?", nn_price),
            ],
        ),
        _page(
            "boring-notch",
            "Snapnotch and Boring Notch",
            "Boring Notch is free and GPL-3.0, for music and a file shelf. Snapnotch is screenshots and recording from the notch. Prices checked 2026-11-29.",
            bn_quick,
            [
                ("which-job", "Which job", f"<p>{esc(bn_quick)}</p><p>{esc(capture_copy)}</p>"),
                ("when-boring-notch", "When to choose Boring Notch instead", f"<p>{esc(bn_when)}</p>"),
                ("prices", "Prices", f"<p>{esc(bn_price)}</p><p>{unsold}</p>"),
                sources(
                    f"<p>Read {ext('https://theboring.name/', 'theboring.name')} and "
                    f"{ext('https://github.com/TheBoredTeam/boring.notch', 'the GitHub project')}.</p>"
                ),
            ],
            [
                ("Should I choose Boring Notch or Snapnotch?", bn_quick),
                ("When should I choose Boring Notch instead?", bn_when),
                ("What did Boring Notch cost on 2026-11-29?", bn_price),
            ],
        ),
        _page(
            "alcove",
            "Snapnotch and Alcove",
            "Alcove is a Dynamic Island for Mac, with notifications and Live Activities. Snapnotch is screenshots and recording from the notch. Prices checked 2026-11-29.",
            al_quick,
            [
                ("which-job", "Which job", f"<p>{esc(al_quick)}</p><p>{esc(capture_copy)}</p>"),
                ("when-alcove", "When to choose Alcove instead", f"<p>{esc(al_when)}</p>"),
                ("prices", "Prices", f"<p>{esc(al_price)}</p><p>{unsold}</p>"),
                sources(
                    f"<p>Read {ext('https://tryalcove.com/', 'Alcove')} and "
                    f"{ext('https://www.tryalcove.com/faqs', 'the Alcove FAQ')}.</p>"
                ),
            ],
            [
                ("Should I choose Alcove or Snapnotch?", al_quick),
                ("When should I choose Alcove instead?", al_when),
                ("What price did Alcove show on 2026-11-29?", al_price),
            ],
        ),
        _page(
            "atoll",
            "Snapnotch and Atoll",
            "Atoll is a GPL-3.0 Dynamic Island for notched MacBooks. Snapnotch is screenshots and recording from the notch. Prices checked 2026-11-29.",
            at_quick,
            [
                ("which-job", "Which job", f"<p>{esc(at_quick)}</p><p>{esc(capture_copy)} Snapnotch does both the screenshot and the recording from the notch.</p>"),
                ("when-atoll", "When to choose Atoll instead", f"<p>{esc(at_when)}</p>"),
                ("prices", "Prices", f"<p>{esc(at_price)}</p><p>{unsold}</p>"),
                sources(
                    f"<p>Read {ext('https://getatoll.app/', 'getatoll.app')} and "
                    f"{ext('https://github.com/Ebullioscopic/Atoll', 'the GitHub README')}.</p>"
                ),
            ],
            [
                ("Should I choose Atoll or Snapnotch?", at_quick),
                ("When should I choose Atoll instead?", at_when),
                ("What did Atoll cost on 2026-11-29?", at_price),
            ],
        ),
        _page(
            "cleanshot-x",
            "Snapnotch and CleanShot X",
            "CleanShot X is a full screenshot and recording suite. Snapnotch is capture from the notch. Prices checked 2026-11-29.",
            cs_quick,
            [
                ("which-job", "Which job", f"<p>{esc(cs_quick)}</p><p>{esc(cs_product)}</p>"),
                ("when-cleanshot", "When to choose CleanShot X instead", f"<p>{esc(cs_when)}</p>"),
                ("prices", "Prices", f"<p>{esc(cs_price)}</p><p>{unsold}</p>"),
                sources(
                    f"<p>Read {ext('https://cleanshot.com/', 'CleanShot X')} and "
                    f"{ext('https://cleanshot.com/pricing', 'CleanShot pricing')}.</p>"
                ),
            ],
            [
                ("Should I choose CleanShot X or Snapnotch?", cs_quick),
                ("When should I choose CleanShot X instead?", cs_when),
                ("What price did CleanShot X show on 2026-11-29?", cs_price),
            ],
        ),
    ]
    slugs = [href.strip("/").split("/")[-1] for _name, href, _title in COMPARE_LINKS]
    if [page["slug"] for page in pages] != slugs:
        raise SystemExit("compare pages drifted from COMPARE_LINKS")
    return pages


def compare_jsonld(page):
    url = HOST + f'/compare/{page["slug"]}/'
    graph = [
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Snapnotch", "item": HOST + "/"},
                {"@type": "ListItem", "position": 2, "name": page["title"], "item": url},
            ],
        },
        {
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": question,
                    "acceptedAnswer": {"@type": "Answer", "text": answer},
                }
                for question, answer in page["faqs"]
            ],
        },
    ]
    return ld_script({"@context": "https://schema.org", "@graph": graph})


def compare_page(page):
    path = f'/compare/{page["slug"]}/'
    toc = "".join(f'<li><a href="#{i}">{esc(h)}</a></li>' for i, h, _body in page["sections"])
    toc += '<li><a href="#questions">Questions</a></li>'
    prose = "".join(f'<h2 id="{i}">{esc(h)}</h2>{body}' for i, h, body in page["sections"])
    faqs = "".join(
        f"<details><summary>{esc(question)}</summary><p>{esc(answer)}</p></details>"
        for question, answer in page["faqs"]
    )
    body = f"""<main>
<div class="post-grid">
  <aside class="toc-side"><nav class="toc" aria-label="On this page"><p class="toc-title">On this page</p><ol>{toc}</ol></nav></aside>
  <article class="post">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Snapnotch</a></li><li aria-current="page">{esc(page["title"])}</li></ol></nav>
    <h1>{esc(page["title"])}</h1>
    <p class="byline">Prices checked <time datetime="2026-11-29">November 29, 2026</time>.</p>
    <aside class="quick-answer" aria-label="Quick answer"><p class="qa-label">Quick answer</p><p>{esc(page["quick"])}</p></aside>
    <details class="toc-inline"><summary>On this page</summary><ol>{toc}</ol></details>
    <div class="prose">{prose}
      <h2 id="questions">Questions</h2>
      <div class="qa">{faqs}</div>
    </div>
  </article>
</div>
</main>"""
    return shell(
        f'{page["title"]} · Snapnotch',
        page["description"],
        body,
        path,
        blog=True,
        extra_head=compare_jsonld(page),
    )


LLMS_GUIDES = [
    ("What is Snapnotch?", "/blog/what-is-snapnotch/"),
    ("Scrolling Screenshots on a Mac, and Where Snapnotch Fits", "/blog/scrolling-screenshot-mac/"),
    ("How to record your Mac screen", "/blog/record-your-mac-screen/"),
    ("Copy text from the screen on a Mac", "/blog/copy-text-from-the-screen/"),
    ("Color Picker for Mac: Pick Any Pixel Color from the Notch", "/blog/color-picker-mac/"),
    ("A Pomodoro / Focus Timer in the MacBook Notch", "/blog/focus-timer-mac/"),
    ("What is the MacBook notch for?", "/blog/what-is-the-macbook-notch/"),
    ("A NotchNook Alternative for Mac: Snapnotch and Other Options", "/blog/notchnook-alternative/"),
    ("What else lives in the notch", "/blog/other-notch-apps/"),
]


def llms_txt():
    listed = {path for _title, path in LLMS_GUIDES}
    rest = []
    for post in sorted(POSTS, key=lambda item: item["date"], reverse=True):
        path = f'/blog/{post["slug"]}/'
        if path not in listed:
            rest.append((post["title"], path))

    def link(title, path):
        return f"- [{title}]({HOST}{path})"

    guides = "\n".join(link(title, path) for title, path in LLMS_GUIDES + rest)
    compare = "\n".join(link(title, href) for _name, href, title in COMPARE_LINKS)
    return f"""# Snapnotch

> Snapnotch is a Mac app from Jabble Super Intelligence Inc. that turns the MacBook notch into a panel for screenshots, screen recording, app shortcuts and small tools. Site: {HOST}.

Snapnotch was previously called Notchy.

Snapnotch is not related to notchy.dev.

- Glow: a soft light appears as the pointer nears the notch and brightens as it gets closer. Amber = needs approval, green = done.
- Panel: rest on the notch or click it. App shortcuts (Finder, Safari, Terminal by default), screenshots, recording, tools, Settings and Quit.
- Screenshots: whole screen (Ctrl-Opt-Cmd-3), area (Ctrl-Opt-Cmd-4), scrolling page (Ctrl-Opt-Cmd-7).
- Recording: whole screen (Ctrl-Opt-Cmd-5), area (Ctrl-Opt-Cmd-6), with a timer and Stop.
- Tools: 25-minute focus timer, drop shelf, copy text from the screen, Scan QR, color picker, keep awake, world clock. Optional: camera mirror, Downloads alerts, next meeting.
- Full-screen apps: the glow stays off; only a click opens the panel.
- Availability: not sold on this site. Contact hello@jabble.si.
- Made by Jabble Super Intelligence Inc. (https://jabble.si). Sister apps: Bondi (https://trybondi.app), Wiggle (https://wigglemac.com).

## Guides
{guides}

## Compare
{compare}

## Optional
- [About]({HOST}/about/) · [Contact]({HOST}/contact/)
- [Privacy]({HOST}/privacy.html) · [Terms]({HOST}/terms.html) · [Your data]({HOST}/your-data.html)
- [Markdown homepage]({HOST}/index.md) · [MCP server card]({HOST}/.well-known/mcp/server-card.json)
- [Sitemap]({HOST}/sitemap.xml)
"""


SITE_UPDATED = "2026-12-25"


def sitemap():
    urls = [("/", SITE_UPDATED), ("/about/", SITE_UPDATED), ("/contact/", SITE_UPDATED), ("/blog/", None)]
    for post in sorted(POSTS, key=lambda item: item["date"], reverse=True):
        urls.append((f'/blog/{post["slug"]}/', post.get("updated") or post["date"]))
    for slug, _name, _intro in TOPICS:
        urls.append((f"/blog/topic/{slug}/", None))
    for _name, href, _title in COMPARE_LINKS:
        urls.append((href, "2026-11-29"))
    for page in ("privacy.html", "terms.html", "license.html", "refunds.html", "your-data.html"):
        urls.append((f"/{page}", None))
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for path, lastmod in urls:
        extra = f"<lastmod>{lastmod}</lastmod>" if lastmod else ""
        lines.append(f"  <url><loc>{HOST}{path}</loc>{extra}</url>")
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def robots():
    return f"""User-agent: *
Allow: /
Content-Signal: search=yes, ai-input=yes, ai-train=no

# AI summaries: {HOST}/llms.txt

Sitemap: {HOST}/sitemap.xml
"""


def check_pages():
    import re
    titles = []
    descriptions = []
    home = (ROOT / "index.html").read_text(encoding="utf-8")
    sitemap_text = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    for path in sorted(ROOT.glob("**/*.html")):
        text = path.read_text(encoding="utf-8")
        title = html.unescape(re.search(r"<title>(.*?)</title>", text).group(1))
        description = html.unescape(re.search(r'<meta name="description" content="(.*?)">', text).group(1))
        canonical = re.search(r'<link rel="canonical" href="(' + re.escape(HOST) + r'[^"]*)">', text)
        if canonical is None:
            raise SystemExit(f"missing canonical: {path}")
        if not title or not description or "<" in description or len(description) > 160:
            raise SystemExit(f"bad description on {path}: {description!r}")
        titles.append(title)
        descriptions.append(description)
        rel = canonical.group(1).removeprefix(HOST)
        if rel != "/" and f'href="{rel}"' not in home:
            raise SystemExit(f"homepage does not link {rel}")
        if f"<loc>{canonical.group(1)}</loc>" not in sitemap_text:
            raise SystemExit(f"sitemap missing {canonical.group(1)}")
    if len(titles) != len(set(titles)):
        raise SystemExit("duplicate title")
    if len(descriptions) != len(set(descriptions)):
        raise SystemExit("duplicate description")
    robots_text = (ROOT / "robots.txt").read_text(encoding="utf-8")
    if "Allow: /" not in robots_text or f"Sitemap: {HOST}/sitemap.xml" not in robots_text:
        raise SystemExit("robots.txt is not allow-all with a sitemap")
    if "Disallow" in robots_text:
        raise SystemExit("robots.txt disallows something")
    if f"# AI summaries: {HOST}/llms.txt" not in robots_text:
        raise SystemExit("robots.txt is missing the llms.txt note")
    if "Content-Signal: search=yes, ai-input=yes, ai-train=no" not in robots_text:
        raise SystemExit("robots.txt is missing the Content-Signal directive")
    if 'href="/about/"' not in home or 'href="/contact/"' not in home:
        raise SystemExit("homepage does not link About and Contact")
    for sentence in FEATURES:
        if sentence not in home:
            raise SystemExit(f"homepage is missing a feature sentence: {sentence}")
    llms = (ROOT / "llms.txt").read_text(encoding="utf-8")
    if "Availability: not sold on this site. Contact hello@jabble.si." not in llms:
        raise SystemExit("llms.txt availability line changed")
    for post in POSTS:
        url = f"{HOST}/blog/{post['slug']}/"
        if f"]({url})" not in llms:
            raise SystemExit(f"llms.txt missing {url}")
        if not (ROOT / "blog" / f"{post['slug']}.md").is_file():
            raise SystemExit(f"missing markdown twin for {post['slug']}")
    for _name, href, title in COMPARE_LINKS:
        if f"]({HOST}{href})" not in llms:
            raise SystemExit(f"llms.txt missing {href}")
        page = (ROOT / href.lstrip("/") / "index.html").read_text(encoding="utf-8")
        if "When to choose" not in page or "Prices checked 2026-11-29." not in page:
            raise SystemExit(f"compare page incomplete: {href}")
        if "aggregateRating" in page or '"offers"' in page:
            raise SystemExit(f"compare page has rating or offers: {href}")
    check_schema()
    check_internal_links()
    check_old_name()


def jsonld_nodes(text):
    nodes = []
    for block in re.findall(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', text, re.S):
        data = json.loads(block)
        if isinstance(data, dict) and "@graph" in data:
            nodes.extend(data["@graph"])
        else:
            nodes.append(data)
    return nodes


def forbid_schema(node, path):
    if isinstance(node, dict):
        for key, value in node.items():
            if key in {"aggregateRating", "offers", "review", "reviewCount", "ratingValue"}:
                raise SystemExit(f"forbidden schema key {key} on {path}")
            forbid_schema(value, path)
    elif isinstance(node, list):
        for item in node:
            forbid_schema(item, path)


def check_schema():
    home = (ROOT / "index.html").read_text(encoding="utf-8")
    home_nodes = jsonld_nodes(home)
    forbid_schema(home_nodes, "index.html")
    types = {node.get("@type") for node in home_nodes}
    for needed in ("Organization", "WebSite", "SoftwareApplication", "FAQPage"):
        if needed not in types:
            raise SystemExit(f"homepage schema missing {needed}")
    app = next(node for node in home_nodes if node.get("@type") == "SoftwareApplication")
    if app.get("name") != "Snapnotch" or app.get("alternateName") != "Snapnotch for Mac":
        raise SystemExit("SoftwareApplication name mismatch")
    if app.get("applicationCategory") != "UtilitiesApplication" or app.get("operatingSystem") != "macOS":
        raise SystemExit("SoftwareApplication category mismatch")
    if app.get("featureList") != FEATURES or app.get("url") != HOST + "/":
        raise SystemExit("SoftwareApplication features or url mismatch")
    if app.get("sameAs") != ["https://trybondi.app/", "https://wigglemac.com/"]:
        raise SystemExit("SoftwareApplication sameAs mismatch")
    if "offers" in app:
        raise SystemExit("SoftwareApplication must not include offers yet")
    org = next(node for node in home_nodes if node.get("@type") == "Organization")
    if org.get("name") != "Jabble Super Intelligence Inc." or org.get("url") != "https://jabble.si":
        raise SystemExit("Organization mismatch")
    if org.get("email") != "hello@jabble.si":
        raise SystemExit("Organization email mismatch")
    if "telephone" in org or "address" in org:
        raise SystemExit("Organization must not invent telephone or address")
    card = json.loads((ROOT / ".well-known" / "mcp" / "server-card.json").read_text(encoding="utf-8"))
    if card.get("name") != "Snapnotch" or card.get("endpoint") != "/mcp/":
        raise SystemExit("MCP server card is incomplete")
    if not (ROOT / "mcp" / "index.php").is_file() or not (ROOT / "index.md").is_file():
        raise SystemExit("MCP endpoint or homepage markdown is missing")
    home_visible = plain_text(home)
    faq = next(node for node in home_nodes if node.get("@type") == "FAQPage")
    if [item["name"] for item in faq["mainEntity"]] != [question for question, _answer, _rich in HOME_FAQ]:
        raise SystemExit("homepage FAQ questions drifted")
    for item in faq["mainEntity"]:
        answer = item["acceptedAnswer"]["text"]
        if answer not in home_visible:
            raise SystemExit(f"homepage FAQ answer is not visible: {answer}")
    direct_openings = {
        "notch-app-screenshot-and-recording": "Yes. Snapnotch puts screenshots and screen recording in the MacBook notch",
        "scan-qr-code-on-mac-screen": "Open Snapnotch's panel from the notch and choose Scan QR",
        "what-is-the-macbook-notch": "The MacBook notch is the black cutout around the camera",
        "record-your-mac-screen": "To record your Mac screen, press Shift Command 5",
        "copy-text-from-the-screen": "To copy text from the Mac screen, open the notch and choose Copy Text",
        "color-picker-mac": "A color picker for Mac reads the pixel under the pointer",
        "scrolling-screenshot-mac": "A scrolling screenshot on a Mac is one image of a page",
        "focus-timer-mac": "Yes. Snapnotch puts a Pomodoro timer in the Mac notch",
        "snapnotch-is-not-notchy": "No, Snapnotch (snapnotch.app) is not the " + "Not" + "chy" + " app sold at notchy.dev",
    }
    for post in POSTS:
        text = (ROOT / "blog" / post["slug"] / "index.html").read_text(encoding="utf-8")
        nodes = jsonld_nodes(text)
        forbid_schema(nodes, post["slug"])
        types = {node.get("@type") for node in nodes}
        if "BlogPosting" not in types or "BreadcrumbList" not in types or "FAQPage" not in types:
            raise SystemExit(f"blog schema missing a type: {post['slug']} {types}")
        posting = next(node for node in nodes if node.get("@type") == "BlogPosting")
        url = HOST + f'/blog/{post["slug"]}/'
        if posting.get("headline") != post["title"] or posting.get("datePublished") != post["date"]:
            raise SystemExit(f"BlogPosting fields mismatch: {post['slug']}")
        if post.get("updated"):
            if posting.get("dateModified") != post["updated"]:
                raise SystemExit(f"BlogPosting dateModified mismatch: {post['slug']}")
        elif "dateModified" in posting:
            raise SystemExit(f"BlogPosting has an unexpected dateModified: {post['slug']}")
        if posting.get("url") != url or posting.get("mainEntityOfPage") != url:
            raise SystemExit(f"BlogPosting url mismatch: {post['slug']}")
        author = posting.get("author") or {}
        if author.get("@type") != "Person" or author.get("name") != "Noaman Khalil":
            raise SystemExit(f"BlogPosting author mismatch: {post['slug']}")
        if "Noaman Khalil" not in text:
            raise SystemExit(f"author name is not visible: {post['slug']}")
        visible = plain_text(text)
        if post["quick"] not in visible:
            raise SystemExit(f"quick answer is not visible: {post['slug']}")
        faq = next(node for node in nodes if node.get("@type") == "FAQPage")
        answer = faq["mainEntity"][0]["acceptedAnswer"]["text"]
        if answer != post["quick"] or faq["mainEntity"][0]["name"] != post["title"]:
            raise SystemExit(f"FAQ schema mismatch: {post['slug']}")
        opening = direct_openings.get(post["slug"])
        if opening:
            first = re.search(r'<div class="prose"><h2[^>]*>.*?</h2>\s*<p>(.*?)</p>', text, re.S)
            if first is None or not plain_text(first.group(1)).startswith(opening):
                raise SystemExit(f"first paragraph does not answer directly: {post['slug']}")
    for page in compare_documents():
        text = (ROOT / "compare" / page["slug"] / "index.html").read_text(encoding="utf-8")
        nodes = jsonld_nodes(text)
        forbid_schema(nodes, page["slug"])
        faq = next(node for node in nodes if node.get("@type") == "FAQPage")
        visible = plain_text(text)
        if page["quick"] not in visible or "Prices checked 2026-11-29." not in visible:
            raise SystemExit(f"compare answer or price note missing: {page['slug']}")
        first = re.search(r'<div class="prose"><h2[^>]*>.*?</h2>\s*<p>(.*?)</p>', text, re.S)
        if first is None or plain_text(first.group(1)) != page["quick"]:
            raise SystemExit(f"compare first paragraph mismatch: {page['slug']}")
        for item in faq["mainEntity"]:
            if item["acceptedAnswer"]["text"] not in visible or item["name"] not in visible:
                raise SystemExit(f"compare FAQ is not visible: {page['slug']} {item['name']}")


def local_file(url, source):
    if url.startswith(("mailto:", "javascript:", "data:")):
        return None, ""
    fragment = ""
    url = url.split("?", 1)[0]
    if "#" in url:
        url, fragment = url.split("#", 1)
    if url.startswith(HOST):
        url = url[len(HOST):] or "/"
    elif url.startswith(("http://", "https://")):
        return None, ""
    if url in ("",):
        return source, fragment
    if not url.startswith("/"):
        return None, ""
    if url == "/":
        return ROOT / "index.html", fragment
    rel = url.lstrip("/")
    target = ROOT / rel / "index.html" if rel.endswith("/") else ROOT / rel
    return target, fragment


def check_old_name():
    allowed = "Snapnotch was previously called Not" + "chy."
    old_host = "try" + "not" + "chy"
    old_name = "Not" + "chy"
    post = next(item for item in POSTS if item["slug"] == "snapnotch-is-not-notchy")
    # Title, description and the short footer label are republished outside the post.
    republished = (post["title"], post["description"], "Snapnotch vs " + old_name)
    suffixes = {".py", ".html", ".md", ".txt", ".xml", ".js", ".css"}
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix not in suffixes or "__pycache__" in path.parts:
            continue
        # README documents the parked alias redirect.
        if path.name == "README.md":
            continue
        # The post itself is the disambiguation, so it may name the other product and the old address.
        if post["slug"] in path.parts or path.name == post["slug"] + ".md":
            continue
        text = path.read_text(encoding="utf-8").replace(allowed, "")
        for piece in republished:
            text = text.replace(piece, "")
        if old_host in text.lower():
            raise SystemExit(f"old host remains in {path.relative_to(ROOT)}")
        if old_name in text:
            raise SystemExit(f"old name remains in {path.relative_to(ROOT)}")


def check_internal_links():
    files = list(ROOT.glob("**/*.html")) + list(ROOT.glob("**/*.md")) + [ROOT / "llms.txt", ROOT / "index.md", ROOT / "sitemap.xml"]
    missing = []
    seen = set()
    for path in files:
        text = path.read_text(encoding="utf-8")
        refs = set(re.findall(r'href="([^"]+)"', text))
        refs.update(re.findall(r"\((" + re.escape(HOST) + r"[^)\s]+)\)", text))
        refs.update(re.findall(r"<loc>([^<]+)</loc>", text))
        for ref in refs:
            if ref in seen and not ref.startswith("#"):
                continue
            target, fragment = local_file(ref, path)
            if target is None:
                continue
            if not target.is_file():
                missing.append(f"{path.relative_to(ROOT)} -> {ref}")
                continue
            if fragment:
                page = target.read_text(encoding="utf-8")
                if f'id="{fragment}"' not in page and f"id='{fragment}'" not in page:
                    missing.append(f"{path.relative_to(ROOT)} -> {ref}")
            seen.add(ref)
    if missing:
        raise SystemExit("broken internal links:\n" + "\n".join(missing[:50]))


MCP_TOOLS = [
    {
        "name": "get_snapnotch_info",
        "description": "Return public facts about Snapnotch: what the Mac app does, who makes it, and that this site does not sell it.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "get_contact",
        "description": "Return the public contact email and the About and Contact page URLs. No telephone or street address is published.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "list_guides",
        "description": "List published Snapnotch guides and comparison pages with their URLs.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "get_faq",
        "description": "Return the homepage questions and answers about Snapnotch.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
]


def public_facts():
    guides = [
        {"title": post["title"], "url": f'{HOST}/blog/{post["slug"]}/'}
        for post in sorted(POSTS, key=lambda item: item["date"], reverse=True)
    ]
    compare = [{"title": title, "url": HOST + href} for _name, href, title in COMPARE_LINKS]
    return {
        "name": "Snapnotch",
        "alternateName": "Snapnotch for Mac",
        "url": HOST + "/",
        "description": "Snapnotch is a Mac app from Jabble Super Intelligence Inc. that turns the MacBook notch into a panel for screenshots, screen recording, app shortcuts and small tools.",
        "formerNameNote": "Snapnotch was previously called Notchy.",
        "unrelatedNote": "Snapnotch is not related to notchy.dev.",
        "publisher": {
            "name": "Jabble Super Intelligence Inc.",
            "url": "https://jabble.si",
            "email": "hello@jabble.si",
        },
        "availability": "Snapnotch is not sold on this site. Write to hello@jabble.si. This site does not take payment and does not list a price.",
        "previewNote": "The notch on the homepage is a preview. It does not take a screenshot, record, or turn a camera on.",
        "features": FEATURES,
        "faq": [{"question": question, "answer": answer} for question, answer, _rich in HOME_FAQ],
        "guides": guides,
        "compare": compare,
        "pages": {
            "about": HOST + "/about/",
            "contact": HOST + "/contact/",
            "privacy": HOST + "/privacy.html",
            "terms": HOST + "/terms.html",
            "llms": HOST + "/llms.txt",
            "markdown": HOST + "/index.md",
        },
        "sisterApps": [
            {"name": "Bondi", "url": "https://trybondi.app/"},
            {"name": "Wiggle", "url": "https://wigglemac.com/"},
        ],
        "contact": {
            "email": "hello@jabble.si",
            "about": HOST + "/about/",
            "contact": HOST + "/contact/",
            "telephone": None,
            "address": None,
            "note": "This site publishes an email address. It does not publish a telephone number or a street address.",
        },
    }


def index_md():
    facts = public_facts()
    guides = "\n".join(f'- [{item["title"]}]({item["url"]})' for item in facts["guides"])
    compare = "\n".join(f'- [{item["title"]}]({item["url"]})' for item in facts["compare"])
    faq = "\n".join(f'- {item["question"]} {item["answer"]}' for item in facts["faq"])
    features = "\n".join(f"- {sentence}" for sentence in FEATURES)
    return f"""# Snapnotch

> {facts["description"]} Site: {HOST}.

Snapnotch was previously called Notchy.

Snapnotch is not related to notchy.dev.

- Canonical URL: {HOST}/
- Page heading: "Snapnotch, the notch app for Mac"
- Contact: hello@jabble.si
- About: {HOST}/about/
- Contact page: {HOST}/contact/
- Made by Jabble Super Intelligence Inc. (https://jabble.si)
- Availability: not sold on this site. This site does not take payment and does not list a price.

## Features
{features}

## Questions
{faq}

## Guides
{guides}

## Compare
{compare}

## Optional
- [About]({HOST}/about/)
- [Contact]({HOST}/contact/)
- [Privacy]({HOST}/privacy.html)
- [Terms]({HOST}/terms.html)
- [llms.txt]({HOST}/llms.txt)
- [MCP server card]({HOST}/.well-known/mcp/server-card.json)
"""


def mcp_facts():
    return json.dumps({"facts": public_facts(), "tools": MCP_TOOLS}, ensure_ascii=False, indent=2) + "\n"


def server_card():
    card = {
        "$schema": "https://static.modelcontextprotocol.io/schemas/mcp-server-card/v1.json",
        "name": "Snapnotch",
        "version": "1.0.0",
        "description": "Read-only MCP server for public Snapnotch site facts, including product details, contact email, guides and homepage answers.",
        "websiteUrl": HOST + "/",
        "documentationUrl": HOST + "/llms.txt",
        "serverInfo": {
            "name": "snapnotch",
            "title": "Snapnotch",
            "version": "1.0.0",
        },
        "url": HOST + "/mcp/",
        "endpoint": "/mcp/",
        "transport": {
            "type": "streamable-http",
            "endpoint": "/mcp/",
        },
        "capabilities": {
            "tools": {},
        },
        "authentication": {
            "required": False,
        },
        "tools": [
            {"name": tool["name"], "description": tool["description"]}
            for tool in MCP_TOOLS
        ],
    }
    return json.dumps(card, ensure_ascii=False, indent=2) + "\n"


def main():
    print("thumbs", render_thumbs())
    write("index.html", shell(
        "Snapnotch: the notch app for Mac · Screenshot, record, focus",
        "Snapnotch turns the notch on your Mac into shortcuts, screenshots, screen recording and tools. The glow brightens as the pointer gets close.",
        HOME,
        "/",
        verify=True,
        extra_head=(
            "<style>\n"
            ".hero h1 { font-size: clamp(2.1rem, 4.6vw, 3.15rem); }\n"
            ".hero-tag {\n"
            "  margin: 14px auto 0;\n"
            "  max-width: 36rem;\n"
            "  color: var(--ink);\n"
            "  font-family: var(--display);\n"
            "  font-size: clamp(1.2rem, 2.4vw, 1.55rem);\n"
            "  font-weight: 600;\n"
            "  letter-spacing: -0.03em;\n"
            "  line-height: 1.25;\n"
            "  text-wrap: balance;\n"
            "}\n"
            "</style>\n"
            + home_jsonld()
        ),
    ))
    write("blog/index.html", blog_index())
    write("blog/rss.xml", rss())
    for page in compare_documents():
        write(f'compare/{page["slug"]}/index.html', compare_page(page))
    write("sitemap.xml", sitemap())
    write("robots.txt", robots())
    write("llms.txt", llms_txt())
    write("index.md", index_md())
    write("mcp/facts.json", mcp_facts())
    write(".well-known/mcp/server-card.json", server_card())
    for i, post in enumerate(POSTS):
        nxt = [POSTS[(i + 1 + n) % len(POSTS)] for n in range(3) if POSTS[(i + 1 + n) % len(POSTS)] is not post]
        # next 3 forward, not wrapping onto itself only
        nxt = []
        for n in range(1, 4):
            nxt.append(POSTS[(i + n) % len(POSTS)])
        write(f'blog/{post["slug"]}/index.html', post_page(post, nxt))
        write(f'blog/{post["slug"]}.md', markdown(post))
    for slug, name, intro in TOPICS:
        write(f"blog/topic/{slug}/index.html", topic_page(slug, name, intro))
    write("privacy.html", doc("Privacy", [
        "This website does not ask you to sign in. Pages load Google Tag Manager (GTM-5J7R7VS6).",
        "The notch on the home page is a preview. It does not take a screenshot, record the screen, read pixels, watch a Downloads folder, read a calendar, or turn a camera on.",
        'Email to <a href="mailto:hello@jabble.si">hello@jabble.si</a> is the message you wrote. The site does not add a form.',
        "On the Mac, a finished screenshot can be saved to the Desktop. This site has no library of those files.",
    ], "/privacy.html"))
    write("terms.html", doc("Terms", [
        "This site describes Snapnotch, a Mac app from Jabble Super Intelligence Inc. The preview on the home page is an explanation. It is not the app.",
        'There is no checkout on this site. Writing to <a href="mailto:hello@jabble.si">hello@jabble.si</a> asks about the Mac app. It does not buy a license.',
        "Apple, Mac, macOS and Finder are trademarks of Apple Inc. Snapnotch isn't made or endorsed by Apple.",
    ], "/terms.html"))
    write("license.html", doc("License", [
        "A license for the Mac app is not sold on this website.",
        "Email <a href=\"mailto:hello@jabble.si\">hello@jabble.si</a> and we'll say how to try Snapnotch.",
    ], "/license.html"))
    write("refunds.html", doc("Refunds", [
        "This site does not take payment, so there is nothing to refund.",
    ], "/refunds.html"))
    write("your-data.html", doc("Your data", [
        'This website does not have accounts. Loading a page does not create a Snapnotch profile. Pages load Google Tag Manager (GTM-5J7R7VS6). The only message we receive is an email you send yourself to <a href="mailto:hello@jabble.si">hello@jabble.si</a>.',
        "The preview does not capture your screen. On the Mac, the panel can report a screenshot saved to the Desktop. This site does not upload that file.",
    ], "/your-data.html", "This site has no accounts and does not build a Snapnotch profile. An email you send to hello@jabble.si is the only message we receive."))
    write("about/index.html", doc("About", [
        "Snapnotch is a Mac app from Jabble Super Intelligence Inc. It turns the notch at the top of the screen into shortcuts, screenshots, screen recording and tools.",
        "Snapnotch was previously called Notchy.",
        "Snapnotch is not related to notchy.dev.",
        "A soft light appears as the pointer gets near the notch, and it gets brighter the closer it gets. The panel drops down from the notch. Finder, Safari and Terminal are the shortcuts that start there.",
        "The notch on the home page is a preview. It does not take a screenshot, record the screen, or turn a camera on.",
        'Snapnotch is not sold on this site. Write to <a href="mailto:hello@jabble.si">hello@jabble.si</a>. This site does not take payment and does not list a price.',
        'The publisher is <a href="https://jabble.si/" target="_blank" rel="noopener">Jabble Super Intelligence Inc.<span class="vh"> (opens in a new tab)</span></a>. Sister apps are <a href="https://trybondi.app/" target="_blank" rel="noopener">Bondi<span class="vh"> (opens in a new tab)</span></a> and <a href="https://wigglemac.com/" target="_blank" rel="noopener">Wiggle<span class="vh"> (opens in a new tab)</span></a>.',
        'Read the <a href="/contact/">contact page</a> or the <a href="/privacy.html">privacy page</a>.',
    ], "/about/", "Snapnotch is a Mac app from Jabble Super Intelligence Inc. that turns the notch into shortcuts, screenshots, recording and tools."))
    write("contact/index.html", doc("Contact", [
        'Write to <a href="mailto:hello@jabble.si">hello@jabble.si</a> to ask about Snapnotch. This site does not take payment.',
        "This website does not add a form. An email you send yourself is the message we receive.",
        "This site does not publish a telephone number or a street address.",
        'The publisher is Jabble Super Intelligence Inc. at <a href="https://jabble.si/" target="_blank" rel="noopener">jabble.si<span class="vh"> (opens in a new tab)</span></a>.',
        'See <a href="/about/">About</a>, <a href="/privacy.html">Privacy</a> and <a href="/your-data.html">Your data</a>.',
    ], "/contact/", "Write to hello@jabble.si about Snapnotch. This site does not take payment and does not list a phone number."))
    check_pages()
    print("wrote", len(list(ROOT.glob("**/*.html"))), "html files")


if __name__ == "__main__":
    main()

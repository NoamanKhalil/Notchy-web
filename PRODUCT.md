# Snapnotch

Snapnotch is a Mac app from Jabble Super Intelligence Inc. that turns the MacBook notch into a panel for screenshots, screen recording, app shortcuts and small tools. Snapnotch was previously called Notchy. Snapnotch is not related to notchy.dev.

This repository is the static site for that app. The live site is [https://snapnotch.app](https://snapnotch.app).

- **Platform:** macOS app
- **Status:** Not sold on this site. No price is listed. Early access. To get the Mac app, write to [hello@jabble.si](mailto:hello@jabble.si)
- **Live URL:** https://snapnotch.app
- **Publisher:** [Jabble Super Intelligence Inc.](https://jabble.si)
- **Sister apps:** [Bondi](https://trybondi.app/), [Wiggle](https://wigglemac.com/)
- **Contact:** [About](https://snapnotch.app/about/) and [Contact](https://snapnotch.app/contact/). This site publishes an email address. It does not publish a telephone number or a street address.

The notch on the home page is a preview. It does not take a screenshot, record, or turn a camera on.

## Core

- Glow: a soft light appears as the pointer nears the notch and brightens as it gets closer. It pulses amber when something needs approval and green when it is done.
- Panel: rest on the notch or click it to drop down app shortcuts (Finder, Safari and Terminal by default), screenshots, recording, tools, Settings and Quit.
- Screenshots: whole screen (Ctrl-Opt-Cmd-3), area (Ctrl-Opt-Cmd-4) and scrolling page (Ctrl-Opt-Cmd-7).
- Recording: whole screen (Ctrl-Opt-Cmd-5) or area (Ctrl-Opt-Cmd-6), with a timer and Stop.
- Tools: 25-minute focus timer, drop shelf, copy text from the screen, Scan QR, color picker, keep awake and world clock. Optional: camera mirror, Downloads alerts and next meeting.
- Full-screen apps: the glow stays off, and only a click opens the panel.
- When a screenshot finishes, the glow pulses green. The panel can say it was saved to the Desktop.

This site does not describe a music player, live lyrics, a teleprompter, or AI-agent approvals. Snapnotch does not play music in the notch. This site does not say whether Snapnotch runs on a Mac without a notch or on an external display.

## Plans and pricing

- Availability: not sold on this site. The site does not take payment and does not list a price. A license for the Mac app is not sold on this website. Write to [hello@jabble.si](mailto:hello@jabble.si).
- There is no checkout on this site. Writing to that address asks about the Mac app. It does not buy a license.
- This site does not take payment, so there is nothing to refund.

## Site and content

- Guides cover the glow, the panel, screenshots, recording, shortcuts, tools, full-screen apps, and comparisons with other Mac apps.
- Comparison pages: [NotchNook](https://snapnotch.app/compare/notchnook/), [Boring Notch](https://snapnotch.app/compare/boring-notch/), [Alcove](https://snapnotch.app/compare/alcove/), [Atoll](https://snapnotch.app/compare/atoll/) and [CleanShot X](https://snapnotch.app/compare/cleanshot-x/).
- `www.snapnotch.app` redirects to `https://snapnotch.app`. Canonicals use `https://snapnotch.app` with no www.
- Legal and support pages: [Privacy](https://snapnotch.app/privacy.html), [Terms](https://snapnotch.app/terms.html), [License](https://snapnotch.app/license.html), [Refunds](https://snapnotch.app/refunds.html) and [Your data](https://snapnotch.app/your-data.html).

## Agent readiness

- [llms.txt](https://snapnotch.app/llms.txt) is a fact sheet for answer engines.
- [Markdown homepage](https://snapnotch.app/index.md) is served when a client asks for Markdown.
- [robots.txt](https://snapnotch.app/robots.txt) allows every path and states `Content-Signal: search=yes, ai-input=yes, ai-train=no`.
- Read-only MCP server card at [/.well-known/mcp/server-card.json](https://snapnotch.app/.well-known/mcp/server-card.json), with tools `get_snapnotch_info`, `get_contact`, `list_guides` and `get_faq`. The JSON-RPC endpoint is `/mcp/`.

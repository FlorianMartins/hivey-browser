# User guide

## Install

- **Windows x64**: run [hivey-browser-windows-x64-installer.exe](https://github.com/FlorianMartins/hivey-browser/releases/latest/download/hivey-browser-windows-x64-installer.exe)
  (always the latest version).
  It installs for your user only (no administrator rights) and keeps its data
  in `%LOCALAPPDATA%\Hivey\Browser\User Data`, separate from Chrome or
  Chromium.
  The installer is not yet signed with a publisher certificate, so Windows
  shows « Windows protected your PC » (unknown publisher): *More info*, then
  *Run anyway*. The file's SHA-256 is in `SHA256SUMS` on the release page, to
  check what you downloaded. With Smart App Control on, Windows 11 blocks any
  unsigned program and offers no such button; the signed installer is the
  answer to that and is being prepared.
- **Linux x64**: extract [hivey-browser-linux-x64.tar.xz](https://github.com/FlorianMartins/hivey-browser/releases/latest/download/hivey-browser-linux-x64.tar.xz) anywhere
  and run `hivey-browser`. `hivey-browser.desktop` and `hivey-browser.png`
  are there for your menu.

The first window opens the **new tab page**. **Hivey Settings**, where
everything below can be changed, is in the menu (⋮ > *Hivey Settings*), at the
bottom of the tab column (the gear), or at `chrome://hivey`. A right click on
the buttons at the bottom of the tab column (Bookmarks, History, Performance,
Settings) chooses the style of their icons — classic in the theme's color,
modern in the theme's color, or modern with a color each — and also opens
Chromium's own settings.

On the very first start the browser downloads, in the background, the local AI
model that suits your PC (2.7 to 16.8 GB, once). You can browse meanwhile.

## Updates

Hivey Browser keeps itself up to date. It checks for a new version 10
minutes after it starts and then twice a day; on Windows it installs it in
the background and the menu shows *Relaunch to update*. On Linux, Hivey
Settings > About shows the new version with a download link. Updates are
signed: the browser refuses anything else. *Hivey Settings > About* shows the
status, checks on demand, and turns automatic updates off.

## Privacy, out of the box

- **Hivey Shield** (uBlock Origin Lite, the shield icon in the toolbar)
  blocks ads, trackers, cookie banners, tracking parameters in links and
  malware sites, and hides the empty boxes ads leave. The number on the icon
  counts what it blocked on the page. Click it to relax or tighten filtering
  for a site.
- **Third-party cookies blocked**, **secure connections only** (a warning
  before any plain-HTTP page), **encrypted DNS** through Quad9 (and three other resolvers when it cannot be reached), **Global
  Privacy Control**, and **Google** for searches (Hivey Settings > Layout
  changes it: DuckDuckGo, Brave, Startpage...).
- **Fingerprinting protection.** Sites cannot recognize your computer from
  how it draws, measures text, plays audio, which fonts it has or which GPU it
  uses. If a site that draws or processes sound misbehaves, turn
  *Anti-fingerprinting* off in Hivey Settings > Privacy and restart.
- **Referrers** sent to other sites only say which site you came from, never
  the page.
- **No Google services, no telemetry, no crash reports**, and no request at
  startup.
- **Devices** (USB, serial, HID, Bluetooth) are off limits to sites. If you
  use a site that programs a board or talks to a security key over HID,
  allow it from the address bar or turn the protection off in Hivey Settings >
  Privacy. *Hardened mode* (same place) turns the JavaScript optimizer off
  everywhere: slower pages, much less to attack.

## The assistant

**One field.** On the new tab page, type an address to open a site; type
anything else and it goes to the assistant, which chooses by itself between
answering, searching the web and acting. The assistant's icon at the right of
the toolbar opens the same panel beside any page.

**Conversations.** Each request typed on the new tab page is a conversation
of its own; follow-up questions are typed in the panel. The panel's header has
« New conversation » (+) and the history (the clock): every conversation with
its full title, to open, rename, pin, export, add as context to another, or
delete, one by one or several at once. They stay on this computer.

**When the search engine refuses.** The assistant searches with DuckDuckGo,
which sometimes refuses to answer a PC that has just asked several questions.
The assistant then asks Wikipedia's own search, says so in its steps, and
cites the articles it read.

| You type | What happens |
| --- | --- |
| a question (« what is the latest version of Python? ») | the browser searches the web without your cookies, reads the pages, and the model answers with numbered, clickable sources, shown before the answer |
| about the open page (« this page », « this product », « here », « my tabs ») | it reads your tab and answers from it: prices, lists, tables, the next page |
| an order (« open the first book », « log in with… », « fill… », « tick… », « go to page 2 ») | the agent does it in your tab; each step is written in the panel |
| « launch the music… », « play a video of… » | it starts, with sound |

**It runs on your PC.** No key and no account. *Hivey Settings > Local AI*
shows the model in use: **Auto** picks by your memory (Hivey agent 4B from
6 GB, Qwen3.6 35B-A3B from 16 GB, a finer version from 32 GB); you can
install, use or delete any other. No graphics card is needed; on Windows a
card with 4 GB or more is used. The model leaves memory 15 seconds after an
answer and during a game. The larger models are an option, not a need: on our
real-site questions the 4B answers as well as the larger one
([LOCAL_AI.md](LOCAL_AI.md)).

**You see what it does.** « The AI is reading this page » or « the agent
controls this page » is drawn by the browser itself, where a page cannot
imitate it, and the agent's cursor moves on what it clicks or fills.
**Stop** (red) ends a turn at once.

**What it will not do.** Pay or type a card number; act in a signed-in AI
chat site; keep access to sites once its turn is over. A small model can be
wrong: check the sources.

**Other providers.** You can still add your own key (Anthropic, OpenAI,
OpenRouter, Mistral…) in the assistant's menu, and its tools (translate,
improve, image, PDF, security, Wisebase) are in that menu. The web chats of
AI providers have their own toolbar button.

## Private windows and Tor

The private-browsing button in the toolbar offers a **private window** or a
**window with Tor**: that window's traffic goes through the Tor network, and
it opens on a Hivey page that says so.

## Server info

The chip at the right end of the address bar shows the country of the site's
server (flag and code; the code only on Windows). Click it for the IP address,
the country and the connection, WHOIS or IP details links, **Analyze with
Hivey Cyber** (its security tools for the site) and **Translate this page**
(the assistant's translation). The lookup uses a database
shipped with the browser: nothing is sent anywhere.

## Security tools

The **Hivey Cyber** icon (shield and magnifier) checks the current site:
WHOIS, IP geolocation, DNS, certificates, VirusTotal, urlscan.io, Shodan, SSL
Labs, security headers, Observatory and the Wayback Machine. Right-click a
link or a selection for the same tools, or to look selected text up in
VirusTotal or Have I Been Pwned.

## Hivey Settings

| Section | What you can do |
| --- | --- |
| Colors | A **theme** (Aura, Midnight, Ocean, Forest, Rose, Amber night, Daylight, or Material, whose card opens a color picker for its seed color), then **a color for every part of the browser**: window frame, toolbar, tabs, address bar, icons, accent, menus, panels, pages. The **eyedropper** picks a color anywhere on the screen, also outside the browser. The window icon and the taskbar or dock icon take the accent color. Choosing a theme replaces your own colors. Also: palette style, light/dark/system mode, grayscale, Incognito windows. |
| Layout | **Vertical tabs** on the left or right (they can expand on hover, off by default), **compact mode** (a lower toolbar and tab strip), side panel left or right, Home and Forward buttons, bookmarks bar, tab search button, profile button, extensions menu, toolbar buttons, a **custom new tab page**, fonts and default zoom. |
| Tabs & behaviour | Ctrl+Tab in recently-used order, the mouse wheel over the tab strip, keep the window open when closing its last tab, hide tab close buttons, pop-ups as tabs, tab previews, ask before closing. |
| Resources | Live CPU, memory and network gauges; the **hot tabs** (show or close them); the **RAM limiter** (background tabs go to sleep above the limit), the **CPU limiter** (Windows: a hard cap per tab) and the **network limiter** (bandwidth for the whole browser, downloads included). |
| Privacy & security | Hivey Shield and Hivey AI status, anti-fingerprinting, secure connections, clear data on exit, device blocking, hardened mode, secure DNS and cookie settings. |
| Local AI | **Auto** or a model of your choice: install, use, delete. |
| About | Version and automatic updates. |

Options marked ↻ apply after a restart; Hivey Settings offers a *Restart*
button when one is pending. Hivey Settings follows changes made elsewhere (a
right-click on the tab strip, Settings) as they happen.

The **Resources** button (gauge icon) in the toolbar opens the live gauges,
the hot tabs and the limiters in a dropdown, like an extension's popup.

![First start: Hivey Settings in the Aura theme; in the toolbar, Hivey Cyber, Hivey AI, Hivey Shield and the Resources button](images/hivey-studio-first-run.png)

![Compact mode: a lower tab strip and toolbar](images/compact-mode.png)

![Right-click menus take the theme, with the Hivey AI and Hivey Cyber entries](images/context-menu.png)

![The Resources button: live gauges, limiters and hot tabs in a dropdown](images/hivey-studio-resources.png)

## Memory and performance

- **Memory Saver** is on: tabs you have not used for a while are put to
  sleep and reload when you come back. *Settings > Performance* sets how
  aggressive it is and which sites always stay awake.
- The **RAM limiter** is a soft limit: it checks every 30 seconds and puts
  the least recently used background tabs to sleep until the browser is back
  under the limit. Tabs playing audio or with a form being filled are kept.
  Measured on Windows with a 1 GB limit and 12 news sites open: 1.23 GB, then
  1.01 GB.

## Advanced switches

`chrome://flags` lists every Hivey Browser and ungoogled-chromium option
(search for "Hivey" or "ungoogled"); Hivey Settings shows the useful ones.

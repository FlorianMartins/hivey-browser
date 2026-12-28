# Privacy

## Principles

1. **Nothing leaves the machine unless the user asked for it.** No
   telemetry, no usage statistics, no crash reports, no field trials, no
   "phone home" at startup. The one download you did not ask for by a click is
   the local AI model, on the very first start: the assistant cannot work
   without it. It sends nothing about you.
2. **No accounts required.** No Google sign-in or sync.
3. **Features that talk to a server say so** and can be turned off (the
   update check, the assistant's web search).
4. **Claims are checked, not assumed.** `tests/startup_requests.py` starts a
   fresh profile with a NetLog capture, then starts it again, and fails on any
   request but the model's on the first start;
   `tests/cdp_checks.py` measures each protection on a running browser. Both
   run on Windows and Linux before every release.

## What the base already removes

Inherited from ungoogled-chromium:

- Google API keys and services, Safe Browsing, field trials;
- hard-coded Google domains replaced with non-resolving ones (domain
  substitution), so a forgotten request fails instead of leaking;
- prebuilt binaries pruned from the source tree;
- hardened defaults: third-party cookies blocked, no hyperlink auditing
  (`<a ping>`), no network prediction (prefetch/preconnect), WebRTC without
  non-proxied UDP (no local IP leak), no background mode, translation,
  autofill and payment prompts off.

Inherited from ungoogled-chromium-windows: no RLZ, no machine ID, no
Windows event log, no private state tokens.

Hivey Browser build flags additionally keep crash/usage reporting
(`enable_reporting=false`) and field-trial configs off.

## What Hivey Browser adds

| Protection | Default | How to change it | Patch |
| --- | --- | --- | --- |
| Content blocker: uBlock Origin Lite with uBlock filters, EasyList, EasyPrivacy, Peter Lowe's list, malware lists (uBlock badware, URLhaus), tracking parameters (AdGuard URL tracking) and cookie banners; cosmetic filtering and scriptlets; rules ship with the browser, nothing is downloaded at runtime | **On** | Its toolbar icon (per site), or `chrome://extensions` | `privacy/bundled-content-blocker` |
| uBlock Origin (full, for YouTube and Twitch ads): its filter lists ship with the browser and work at once; it updates them from its own servers (uBlock's CDNs, EasyList, publicsuffix.org…), never at startup: first 5 minutes after launch, then on its own schedule | **On** | `chrome://extensions` (or left out in the Windows setup wizard) | `extensions/bundled.json` (`hb.py` delays the first update) |
| Private windows with Tor: only when you open one, the bundled `tor` connects to the Tor network; that window's traffic and DNS go through it (SOCKS5), WebRTC is limited to the proxy, nothing is kept when it closes; `tor` stops with the last Tor window | **On demand** | Hivey bar, Hivey Settings > Privacy, link context menu | `customization/hivey-bar-v11` |
| Google Translate: only when you click Translate (address bar or context menu) is Google's translation script loaded and the page's text sent to Google; pages are never offered a translation by themselves | **On demand** | Don't click Translate | `customization/hivey-bar-v9` |
| Cross-origin referrers cut to the origin, whatever the page's referrer policy (`Referer` header and `document.referrer`) | **On** | — | `privacy/referrer-cap-no-ad-apis` |
| No Topics API, Attribution Reporting or fenced frames (interest-based ads and their measurement) | **Off** | — | `privacy/referrer-cap-no-ad-apis` |
| Fingerprinting deception: tiny noise in Canvas image data, `measureText()`, `get*ClientRects()` and Web Audio data (`AudioBuffer`, `AnalyserNode`), recomputed per session | **On** | Hivey Settings > Privacy, or `chrome://flags/#disable-fingerprinting-noise` | `privacy/fingerprinting-*` |
| `navigator.hardwareConcurrency` reports at most 8 | **On** | same switch | `privacy/fingerprinting-audio-cpu` |
| Font fingerprinting protection: web pages only see the fonts that ship with Windows and common Linux desktops | **On** | same switch | `privacy/font-fingerprinting` |
| GPU vendor and model hidden from WebGL | **On** | `chrome://flags/#spoof-webgl-info` | `privacy/webgl-gpu-info-hidden` |
| Global Privacy Control (`Sec-GPC: 1`, `navigator.globalPrivacyControl`) | **On** | `chrome://flags/#enable-global-privacy-control` | `privacy/hardened-defaults` |
| Always use secure connections (strict HTTPS-only) | **On** | Hivey Settings > Privacy, or Settings > Security | `privacy/hardened-defaults` |
| Encrypted DNS (DNS-over-HTTPS, secure mode) through Quad9, which also refuses known malicious domains, with three fallbacks | **On** | Settings > Privacy and security > Security | `privacy/secure-dns-fallbacks`, `privacy/secure-dns-quad9` |
| Default search engine: Google (user's choice, 2026-10); its remote new tab page is removed, but a new tab opens the engine's home page (a page of your own, or chrome://new-tab-page, in Hivey Settings > Layout keeps it local). DuckDuckGo, Brave, Startpage, Qwant... one click away | **On** | Hivey Settings > Layout, Settings > Search engine | `customization/google-default-search` |
| Web pages see the upstream Chromium version, not Hivey's | **On** | — | `build/hivey-updater` |
| USB, serial, HID and Bluetooth devices: sites cannot even ask for them (a common way to fingerprint and to attack hardware) | **Blocked** | Hivey Settings > Privacy, or per site in the address bar | `privacy/block-device-apis` |
| Hardened mode: no JavaScript optimizer (JIT) on any site, which removes the code most browser exploits target, at some speed cost | Off | Hivey Settings > Privacy | `customization/hivey-studio-themes` |

## The assistant

**The model runs on your machine.** Your questions, the pages it reads and
its answers are not sent to an AI provider: the engine is a local process
that listens on `127.0.0.1` only. What does leave the machine:

| When | What | To whom |
| --- | --- | --- |
| First start, once | the download of the model (nothing about you) | Hugging Face, or this project's GitHub releases for the Hivey agent 4B |
| A question that needs the web | the search words | DuckDuckGo |
| The same | requests for the pages read, **without your cookies or session** | those sites |
| The agent acts in your tab | what any visit sends | the site you are on, as you |
| Only if you add a provider's key | the conversation | that provider, directly, no Hivey server in between |

AI browsers that read every page by themselves can be steered by a page:
text tells the assistant to open another site, fill a form or send your data
somewhere (prompt injection). No wording of a prompt prevents that, so the
protections are code ([LOCAL_AI.md](LOCAL_AI.md#security-of-the-agent)):

- **No site access at rest.** The assistant's extension reaches a site only
  while the agent works on your request; the access is taken back when the
  turn ends. Only the addresses of the AI providers it names and of the web
  chats it shows stay allowed.
- **What a page says is fenced** from what you asked, with a delimiter the
  page cannot guess; text addressed to AI assistants is removed before the
  model sees it.
- **Rights held in code.** After reading a page, the agent leaves its site
  only for an address you gave, one a search returned or, when you ordered an
  action, a real link of the page. It types no e-mail, number or address you
  did not write, and deletes, pays, sends or unsubscribes only if you asked.
- **Hidden text is not read**, and an address printed in a page is not
  repeated in the answer.
- **Payments are refused in the page itself**, and signed-in AI chat sites
  are off limits to the agent.
- **You see it**: the browser draws « the AI is reading this page » and « the
  agent controls this page » where a page cannot imitate it.
- **Open source** (MIT, [HiveyAI-Sidebar](https://github.com/FlorianMartins/HiveyAI-Sidebar)),
  built from a pinned commit and signed into the browser like Hivey Shield.

## Server country in the location bar

The chip next to the address shows the country of the server the page came
from, its IP address and the connection. The country comes from an
IP-to-country database shipped with the browser
([IP to Country Lite by DB-IP](https://db-ip.com), CC BY 4.0, refreshed with
each build): **the lookup never leaves the machine**, unlike add-ons that ask
an online service for every page. Behind a proxy or a VPN, the chip says
"via proxy" once the page has loaded (until then it may show the proxy's
country). The WHOIS and IP details links only open when you click them.

## Hivey Cyber: security tools

The shield-and-magnifier icon in the toolbar, and the right-click menu on a
page, a link or selected text, check a site in public security services:
WHOIS, IP geolocation, DNS records, certificates (crt.sh), VirusTotal,
urlscan.io, Shodan, SSL Labs, security headers, Mozilla Observatory and the
Wayback Machine, or search selected text in VirusTotal and Have I Been Pwned.
Each tool opens the service in a new tab, only when you click it: the
extension sends nothing by itself. Showing the site's IP address in the popup
asks Quad9's encrypted DNS, the resolver the browser already uses.

The noise is far too small to see or hear (audio: under 1e-6 of each sample,
about -120 dB) but changes the fingerprint a tracker computes. If a site that
draws in a canvas or processes audio misbehaves, turn the protection off in
Hivey Settings and restart.

Why Quad9: a Swiss non-profit, no IP address logging, and it refuses to
resolve known malicious domains. Secure mode never falls back to the
system's resolver, so one provider alone is one point of failure: a network
that stops reaching it loses every site. Three more stand behind Quad9, used
only when the one before fails: DNS4EU (the European Union's public resolver,
which refuses malicious domains too), DNS4all (a Dutch non-profit) and
Cloudflare. If none can be reached, Settings > Privacy and security > Security
> « Use secure DNS » offers another provider or the system's resolver. Captive portals (hotel or airport Wi-Fi)
still work: Chromium opens their login page without secure DNS.

## Requests the browser makes on its own

| Request | When | What it sends | Turn it off |
| --- | --- | --- | --- |
| Encrypted DNS probe to `dns.quad9.net` and its three fallbacks (`protective.joindns4.eu`, `doh.dns4all.eu`, `cloudflare-dns.com`) | at startup in secure DNS mode | a DNS query for a probe name, no browsing data | Settings > Security > secure DNS |
| Proxy auto-discovery (`wpad`, Windows) | at startup, when Windows' *Automatically detect settings* is on | a DNS lookup on the local network only | Windows Settings > Network > Proxy |
| Local AI model from Hugging Face (`huggingface.co`, redirects to its `hf.co` storage), or the Hivey agent model from this project's GitHub releases (`github.com`, redirects to `githubusercontent.com`) | once, on the very first start, then only when you ask for another model in Hivey Settings > Local AI | a plain GET for the model file, no browsing data | close the browser while it downloads: it does not start again by itself |
| Update check: `hivey-update.json` (+ signature) from GitHub releases | 10 minutes after start, then every 12 hours | a plain GET without cookies | Hivey Settings > About > Automatic updates |
| Update download (installer) | only when a newer, correctly signed release exists | a plain GET without cookies | same |

Nothing else: no extension, component or field-trial update service is
contacted (the bundled extensions update with the browser). The assistant
runs its model locally; what it sends, and when, is listed under
[The assistant](#the-assistant).

## Build-time downloads are not runtime requests

Building fetches compilers, Microsoft SDK files and uBlock Origin Lite (see
[BUILDING.md](BUILDING.md)). These are build-only; none of them is contacted
by the browser at runtime.

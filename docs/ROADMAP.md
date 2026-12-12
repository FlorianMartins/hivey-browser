# Roadmap

Windows x64 and Linux x64. Each item is checked on a real build before it is
ticked: Linux on the build host, Windows on a GitHub Actions runner.

## Phase 0: Foundations

- [x] Reproducible cross-build from Linux (no Windows machine needed)
- [x] ungoogled-chromium base, pinned and verified
- [x] Branding: name, install/user-data paths, ProgIDs, translated strings
- [x] Build that cannot starve a shared host (priority, memory cap, LTO threads)
- [x] Windows installer, tested on Windows 11 (154, 2026-10-06)
- [x] Logo and icons, own COM CLSIDs
- [x] Chromium 156 (patch stack checked without a build: `scripts/patchcheck.py`, CI on every change)
- [x] Linux build (same tree, portable `.tar.xz`)

## Phase 1: Privacy and security

- [x] Built-in content blocker: uBlock Origin Lite (ads, trackers, malware, cosmetic filtering, scriptlets)
- [x] Cookie banners and tracking parameters removed (uBOL rulesets on by default)
- [x] Blocked-requests counter in the toolbar
- [x] Fingerprinting deception: canvas, measureText, ClientRects, audio
- [x] GPU vendor/model hidden from WebGL; processor count capped at 8
- [x] Font fingerprinting protection (standard fonts only)
- [x] Cross-origin referrers cut to the origin
- [x] No Topics, Attribution Reporting, fenced frames
- [x] Global Privacy Control, HTTPS-only (strict), encrypted DNS (Quad9)
- [x] Hardened defaults from ungoogled-chromium: third-party cookies blocked, no hyperlink auditing, no prefetch, WebRTC without non-proxied UDP
- [x] Google as default search engine, chosen in Hivey Settings (local new tab page)
- [x] Zero requests at startup, checked on a fresh profile (`tests/startup_requests.py`)
- [ ] Per-site "forget when closed"

## Phase 2: Resource control (GX-style)

- [x] Memory Saver on by default
- [x] RAM limiter
- [x] CPU limiter (Windows)
- [x] Network limiter
- [x] Live usage gauges and hot tabs (Hivey Settings > Resources)
- [ ] CPU limiter on Linux (cgroups)

## Phase 3: Look and feel

- [x] Hivey Settings (`chrome://hivey`): colors, layout, tabs, resources, privacy, updates
- [x] Any color for the whole browser, palette styles, light/dark, grayscale
- [x] Vertical tabs, side panel position, toolbar buttons, compact mode
- [x] Custom new tab page
- [x] Themes and a color for every part of the browser, with a screen-wide eyedropper
- [x] Window icon in the accent color; Settings and menus follow the theme
- [x] Resources button with a dropdown in the toolbar
- [ ] Built-in animations, with a reduced-motion mode
- [ ] Theme import/export

## Phase 4: Local AI and the agent

- [x] Assistant built in (HiveyAI-Sidebar, signed into the browser), in a panel beside the page
- [x] Local engine (llama.cpp), started on demand, unloaded after the answer, paused during a game
- [x] Model picked by the machine's memory and downloaded on the first start; several models to choose from
- [x] Hivey agent 4B: a 4B model fine-tuned for the browser's agent
- [x] One field on the new tab page; automatic choice between answering, searching and acting
- [x] Web answers with dated, cited sources read without the user's cookies
- [x] Agent: reads, clicks, fills forms, navigates, tabs, media
- [x] The browser counts, sorts and reads for the model (lists, tables, repeated blocks, next page, site messages)
- [x] End-of-turn checks in code; loop and repeat guards
- [x] Site access only while the agent works; untrusted content fenced; text addressed to AI removed; payments refused
- [x] Measured on real sites with both models on each build (`tests/real_sites.py`)
- [x] Security tools (Hivey Cyber): WHOIS, geolocation, DNS, certificates, VirusTotal, urlscan…
- [ ] Rights held in code against prompt injection (where the agent may go, what it may type and press), with a test of trapped pages
- [ ] A large test over every use: comparisons and bookings, media by country, deep research into a local knowledge base
- [ ] Media availability checked on the platform from the user's own region
- [ ] Graphics-card engine on Linux

## Phase 5: Distribution

- [x] Automatic updates from signed releases (Windows install, Linux notice)
- [x] Automatic Chromium updates: build, test, release (`scripts/autoupdate.py`)
- [ ] Code-signed Windows installer (needs a certificate)
- [ ] Download page
- [ ] Linux packages (AppImage, .deb)

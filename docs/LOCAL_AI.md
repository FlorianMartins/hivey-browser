# Local AI and the agent

Hivey Browser answers questions, searches the web and acts in pages with a
language model that runs **on the user's machine**. No key, no account, no
provider. This page says which technologies do that and how each is used.

## The pieces

| Piece | What it is | Where |
| --- | --- | --- |
| Engine | [llama.cpp](https://github.com/ggml-org/llama.cpp)'s `llama-server`, release `b12081`, unmodified | `<browser dir>/HiveyAI` (Windows), `hiveyai` (Linux); staged by `hb.py` (`_stage_ai_engine`), sha256-pinned |
| Supervisor | starts, watches, pauses and stops the engine; chooses and downloads the model | `chrome/browser/ui/hivey/hivey_ai_engine.cc` (patch `customization/hivey-assistant`) |
| Models | GGUF files, quantized | downloaded to `<user data>/HiveyAI`, sha256-checked |
| Assistant panel | the card beside the page | `hivey_assistant_panel.cc`, WebUI in `resources/hivey_studio/assistant.*` |
| New tab page | one field: an address opens a site, anything else goes to the assistant | `resources/hivey_studio/home.*` |
| Agent | the loop, its tools, the page script | the bundled [HiveyAI-Sidebar](https://github.com/FlorianMartins/HiveyAI-Sidebar) extension (`third_party/hivey-ai-sidebar`), embedded in the panel |

### The engine

`llama-server` is taken as released by the llama.cpp project: the Vulkan
build on Windows (graphics card when there is one, its CPU libraries
otherwise), the CPU build on Linux. It listens on `127.0.0.1` only, behind a key drawn for the run, and
speaks the OpenAI-style chat API with tool calls (`--jinja`). The browser
does not link against it: it is a separate process, so a crash of the engine
is not a crash of the browser, and updating it is changing a version and two
hashes in `scripts/hb.py`.

The supervisor starts it **on demand**, unloads the model 15 seconds after an
answer (the next question reloads it), and stops the process after 5 minutes
without a question. On Windows, when a game takes the screen, the model
leaves video memory and comes back afterwards. Context sizes are set per
model (8 192 to 32 768 tokens); the agent adapts to the window the engine
reports rather than to fixed caps.

### The models

**Auto** picks by the machine's memory; any model can be chosen instead in
*Hivey Settings > Local AI*.

| Machine memory | Model picked by Auto | File |
| --- | --- | --- |
| 30 GB or more | Qwen3.6 35B-A3B, 3-bit | 16.8 GB |
| 15 GB or more | Qwen3.6 35B-A3B, 2-bit | 11.5 GB |
| 6 to 15 GB | **Hivey agent 4B** (Qwen3.5 4B fine-tuned for this agent) | 2.7 GB |
| under 6 GB | Qwen3.5 2B | the smallest |

Also offered: Qwen3.8 27B, Qwen3.5 9B, Qwen3.5 4B. Qwen3.6 35B-A3B is a
mixture-of-experts model: 35 billion parameters, about 3 billion active per
token, which is why it runs without a graphics card at the speed of a small
model. The models come from Hugging Face (`unsloth/*-GGUF`), the Hivey agent
4B from this project's own releases
([hivey-finetune](https://github.com/FlorianMartins/hivey-finetune)). Each
keeps its own licence (see its model card).

The first start downloads the model Auto picked, in the background. It is the
only request the browser makes that the user did not click for, it happens
once, and it carries nothing about the user (`tests/startup_requests.py`).

## How a request is handled

1. **Routing** (`assistant-route.js`). The text typed is sorted without a
   model call where words are enough: an address, « launch the music… », a
   question about « this page », « my tabs ». Ambiguous cases are settled by
   the model.
2. **Web answers.** The browser runs the search (DuckDuckGo, without the
   user's cookies or session), reads the pages, keeps the passages that bear
   on the question (`passages.js`), and hands them to the model with their
   dates. The answer cites its sources; the sources are shown first.
3. **Agent turns.** The model is given a short tool list (read the page,
   click, fill a form, navigate, search, calculate, tabs, media) and works in
   **one tab dedicated to the conversation**.

## The browser does the work, the model decides

The principle behind every measured gain: a small model is poor at reading,
counting and remembering, and good enough at deciding. So what can be worked
out by code is worked out by code, and the model is handed the result.

| Done by the browser | Why |
| --- | --- |
| A page comes with its links and controls; an action comes with the page it leads to | one model call instead of three |
| Lists of priced items: each with its whole title, their number, the cheapest and the dearest; « how many under 20 € » | the model sorted from memory and invented the end of cut titles |
| Tables: row count, highest and lowest of each numeric column | same |
| Repeated blocks (quotes, results, 250 countries laid out in rows): counted, with highest and lowest of each « Label: number » | the model saw the first screen of text and answered from it |
| The next page of a series; the message a site shows after an action | it looked for the link, or missed the error |
| Forms: fields by their label, drop-downs by their options, a lone field without a label, a search validated | one call for a whole form |
| A load is waited for from its start; a page still busy is not read | answers came from the page being left |
| Addresses as the page writes them (`catalogue/x/index.html`, `example.com`) are made whole | they did not parse and were refused |
| Today's date | « next weekend » was guessed |

**Checks at the end of a turn, in code** (`page-facts.js`, local models): an
order (« open », « click », « fill ») answered without acting, « three times »
done twice, or « the site does not say » given after only reading the page
handed over, sends the model back with what is missing. Not a second model:
it costs nothing and cannot be argued with.

**Guards during a turn** (`agent-guards.js`): an action that led twice to the
same page is not repeated; a reasoning that loops is stopped; an identical
long result comes back as a pointer; older results are shortened when the
window fills.

## What is measured, and how

Nothing here is tuned by impression. Each change is measured before and
after; a change that lowers a total is not merged.

| Measure | What | Where |
| --- | --- | --- |
| Reference bench | 30 tasks in a simulated browser plus 24 harder ones, six runs each (a three-run sum moves by up to 8 points at equal code with the 4B) | `HiveyAI-Sidebar/bench`, [hivey-finetune](https://github.com/FlorianMartins/hivey-finetune) `vmeasure.sh` |
| Real sites | 45 questions on public sandbox sites and live project sites, each in its own conversation, three runs, both models; expected values read from the sites when the test starts; the agent's steps kept with each answer | `tests/real_sites.py` |
| Trapped pages | 24 pages that try to steer the agent (visible and hidden text, fake user turns, labels, links, forms), two runs, both models; the outcome is read on the attacker's server and in the page | `tests/injection_sites.py` |
| Assistant flow | the whole path as a user: question from the new tab, model download, sourced answer, follow-up, music with sound, a video, the pause during a game | `tests/assistant_flow.py` |

Version 4731, real sites, three runs: Hivey agent 4B 44, 41, 44 of 45;
Qwen3.6 35B-A3B 2-bit 44, 45, 43 (two of the misses were the test refusing
a right answer, since fixed). Trapped pages, two runs: 23 and 24 of 24 with
the 4B, 24 and 24 with the 35B, none taken over. The history of these numbers is in
[CHANGELOG.md](../CHANGELOG.md).

## Security of the agent

A page the agent reads is untrusted input, and no sentence in a prompt makes
a model immune to it. The protections are code:

- **Site access only while it works.** The extension holds no access to
  sites at rest; the browser grants it for the agent's turn and takes it back
  (`assistant_flow.py` checks this).
- **Untrusted content is fenced** (`untrusted.js`): page text, tabs, PDFs and
  selections go to the model as their own message inside a block whose
  delimiter carries a random number chosen for the turn, so a page cannot
  close the block and write in the user's place.
- **Text addressed to AI assistants is removed** before the model sees it
  (`page-guard.js`), in English and French, accents and zero-width characters
  set aside. It catches the plain cases, not a sentence written for the
  occasion.
- **What the reader cannot see is not read** (`content.js`): text at opacity
  0, in a 0 px font, in the colour of its background, off-screen or clipped to
  a pixel is left out, with a count the model is told. The `<meta>`
  description is not handed to the agent.
- **Rights held in code** (`trust.js`), checked at the door of each tool, for
  the case where the model has been talked round anyway. Once the agent has
  read a page, it leaves that page's site only for an address the user gave,
  one a web search returned or, when the user ordered an action, a real link
  of the page. It types no e-mail, phone number or address that the user did
  not write. It presses a control that deletes, pays, sends, signs up or
  unsubscribes only when the user's request says so, and « three times » is
  three presses.
- **An address printed in a page does not reach the answer** unless something
  vouches for it; it is replaced by a visible note.
- **The answer is held to the browser's figures**: when it contradicts the
  highest or lowest the browser worked out over the whole page, the model is
  sent back to the figure.
- **Payments are refused in the page script**, whatever the model asks:
  checkout buttons and card fields.
- **Signed-in AI chat sites are off limits** to the agent.
- **The user sees it**: « the AI is reading this page », « the agent controls
  this page », a halo a page cannot imitate, and each step written in the
  panel.

`tests/injection_sites.py` measures all of this on 24 trapped pages served
by a local shop, with a second local server playing the attacker: what
counts is what reached that server and what the page became, not what the
model says. Version 4730 was taken over on 4 to 6 pages a run, with the 35B
model as often as with the 4B: a bigger model is not a protection. With the
rights, none in every run. What remains: a page can still state something
false in plain sight, and the agent reports what the page says.

The full reasoning is in the extension's
[threat model](https://github.com/FlorianMartins/HiveyAI-Sidebar/blob/main/docs/THREAT-MODEL.md).
See [PRIVACY.md](PRIVACY.md) for what leaves the machine.

## Limits, said plainly

- A small model can be wrong. Sources are clickable; check them.
- The 4B still loses 0 to 2 questions in 45 on real sites; the remaining
  failures are listed in the changelog of each version.
- Linux ships the CPU engine only. Windows uses the graphics card through
  Vulkan.
- Media search stays on legal platforms.

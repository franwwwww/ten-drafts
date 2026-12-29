# ten-drafts

**A Claude skill that designs a website in gray first: ten different structures, your choice, then style, then the build.**

[![Stars](https://img.shields.io/github/stars/franwwwww/ten-drafts?style=flat)](https://github.com/franwwwww/ten-drafts/stargazers) [![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE) [![Agent Skill](https://img.shields.io/badge/agent-skill-8A2BE2)](https://agentskills.io)

![A board with ten gray wireframes for an invented bakery, one of them picked](examples/board.png)

[Install](#install) · [How it works](#how-it-works) · [The checker](#the-checker) · [Italiano](#italiano)

Ask an AI for a finished site and you get one layout, already painted. You end up correcting colors on a structure nobody chose. ten-drafts makes the structure visible first, when changing it costs one sentence.

## Install

**Any agent, one command** (Claude Code, Codex, Cursor and the others supported by [skills](https://github.com/vercel-labs/skills); needs Node.js):

```bash
npx skills add franwwwww/ten-drafts -g
```

**Claude Code, as a plugin:**

```text
/plugin marketplace add franwwwww/ten-drafts
/plugin install ten-drafts@ten-drafts
```

**Claude app (web, desktop, mobile):** download [ten-drafts.zip](https://github.com/franwwwww/ten-drafts/raw/main/dist/ten-drafts.zip) and upload it in the Skills section of your Claude settings. Menu names can change between versions.

**By hand:**

```bash
git clone --depth 1 https://github.com/franwwwww/ten-drafts.git
mkdir -p ~/.claude/skills && cp -R ten-drafts/skills/ten-drafts ~/.claude/skills/
```

**Or ask your agent:** `Install the ten-drafts skill globally from https://github.com/franwwwww/ten-drafts`

Type `/ten-drafts` to start it. As a plugin the command may appear as `/ten-drafts:ten-drafts`.

## Use

```text
/ten-drafts a site for my bakery, people should order before 9 pm
/ten-drafts redesign https://my-site.example
```

## How it works

| Step | You get | You decide |
|---|---|---|
| 1. Drafts | Ten gray wireframes on one board, with real text | Which ones work, whole or in part |
| 2. Choice | One merged wireframe, on phone and desktop | That the structure is right |
| 3. Style | Three looks on that same wireframe | Colors, fonts, images |
| 4. Build | The working site, checked against a launch list | What to fix |

Claude stops after each of the first three steps. If you later change your mind about the structure, it goes back to step 2 and leaves the style alone.

The board is one HTML file. You press **Pick**, write notes such as "keep the hours" or "take the street check", and copy your choice into the chat. Open [examples/bakery.html](examples/bakery.html) in a browser to try it.

## The checker

"Ten options" from an AI are often one option with the blocks shifted, so a [Python script](skills/ten-drafts/scripts/check.py) reads the board and fails when:

- a color appears that is not gray (hex, `rgb`, `hsl`, `oklch`, named colors, SVG fills)
- two drafts have nearly the same order of sections
- there is lorem ipsum, a real picture, or not exactly one `h1`

```bash
python3 scripts/check.py drafts board.html
python3 scripts/check.py contrast "#1b1b1b" "#ffffff"
```

The second command gives the WCAG contrast of text and background. It uses the Python standard library and no network. Run the tests with `python3 -m unittest discover tests`.

## What is inside

- [structures.md](skills/ten-drafts/references/structures.md): sixteen page structures and what each one suits
- [style.md](skills/ten-drafts/references/style.md): three looks that differ, and the defaults that make sites look generated
- [launch.md](skills/ten-drafts/references/launch.md): the list before going live, from phone width to privacy

## Limits

- Ten drafts take longer than one page. For a small fix to an existing site, you don't need this skill.
- The checker measures structure by the order and names of sections. It cannot tell whether a draft is good.
- It does not invent customers, numbers or reviews. Missing facts stay marked as `[needed: …]` until you give them.

## Italiano

**Una skill per Claude che progetta un sito partendo dal grigio: dieci strutture diverse, la tua scelta, poi lo stile, poi la costruzione.**

Installazione: `npx skills add franwwwww/ten-drafts -g`, oppure scarica [ten-drafts.zip](https://github.com/franwwwww/ten-drafts/raw/main/dist/ten-drafts.zip) e caricalo nella sezione Skill delle impostazioni di Claude.

Uso: `/ten-drafts` e una frase su cosa deve fare il sito. Ricevi una lavagna con dieci bozze grigie, scegli quelle che funzionano o ne combini le parti, e solo dopo si parla di colori, font e immagini. Uno script controlla che le bozze siano davvero grigie e davvero diverse.

## Credits

The four-step method (gray drafts, choice, style, build) comes from [a video by firstshot.ai](https://www.instagram.com/p/DhfbYODIJ4g/). The skill, the structures, the board and the checker are original, and firstshot.ai has not endorsed them. [MIT license](LICENSE).

## Contribute

Open an [issue](https://github.com/franwwwww/ten-drafts/issues) with a real example: what you gave the skill, what came back, what you expected. Take personal data out first. If the skill is useful to you, a star helps other people find it.

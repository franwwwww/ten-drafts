---
name: ten-drafts
description: "Designs a website in four steps instead of one shot: ten gray wireframes with different structures, a choice you can mix, then colors, fonts and images, then the build. Use when the user wants a website, landing page, portfolio or redesign, asks for layout options, or says AI sites look generic. Italiano: sito web, bozze. Español: página web, bocetos."
license: MIT
---

# Ten drafts

A finished page on the first try hides its structure under colors and pictures, so people end up fixing details of a layout they never chose. Settle the structure in gray first.

Four steps, with a stop after each of the first three. Reply in the user's language.

| Step | You make | The user decides |
|---|---|---|
| 1. Drafts | Ten gray wireframes on one board | Which structures work |
| 2. Choice | One merged and corrected wireframe | That the structure is right |
| 3. Style | Three looks on that same wireframe | Colors, fonts, images |
| 4. Build | The working site | What to fix before launch |

Do not skip ahead. If the user asks for the finished site at once, say in one line that you start from the drafts, and start. If they insist, make three drafts, recommend one, and go on. If nobody is there to choose, pick for them, write why, and keep the other drafts.

## Before step 1

Read what exists first: the current site, the text, the brand files, the project's stack. Then settle these five points. Ask only for what you cannot find, in one message, and propose a default for each:

1. What is it, in one sentence a stranger would understand?
2. Who lands on the page, and from where?
3. What is the one action they should take?
4. Which facts, proof and pictures are real and available?
5. What must stay (name, logo, text, technology)?

Write the page's real text before drawing. Never invent customers, reviews, numbers or awards. Where a fact is missing, write `[needed: number of customers]` in the draft and list it in your reply.

## Step 1: ten drafts

Read `references/structures.md`, pick ten different structures that suit the content, and put them on one board made from `assets/board.html`.

- **Gray only.** Black, white and grays, one system font. Gray boxes for images, labelled with what goes there.
- **Different skeletons.** Two drafts that differ only in alignment or box size count as one. Change what comes first, how the visitor moves and how much is on the page.
- **One idea each.** Give every draft a two-word name and one line saying who it suits.
- **Real text.** No lorem ipsum.
- **At least two that surprise,** and at least two that are safe.

Mark each draft up as the template shows (`data-draft`, `data-name`, `data-block`), then run:

```bash
python3 scripts/check.py drafts board.html
```

It fails on color, lorem ipsum, missing headings and drafts whose block order is nearly the same. Fix and run again. Without a shell, go through the same list by eye and say you did.

Show the board and recommend one, with a reason tied to the visitor and the action. Then stop and wait for the choice. The board has a button that copies the user's picks and notes.

## Step 2: the choice

People rarely want one draft whole. Expect "the top of 3, the prices of 7, less text".

1. Build one new wireframe from the pieces, still gray.
2. Repair the seams: repeated messages, two competing buttons, sections in the wrong order.
3. Fix what the user pointed at, and say what you left out and why.
4. Show it at phone width (375 px) and desktop width (1280 px).

Ask one question: is the structure right? Later changes to structure come back to this step.

## Step 3: style

Only now read the brand. If there is one, follow it. If there is none, read `references/style.md` and show three looks **on the same approved wireframe**, so that only the style changes.

Each look has:

- colors as named values: background, surface, text, muted text, accent, text on accent
- one or two typefaces, with sizes, and their license
- an image direction: what is in the picture, light, crop
- corner, border and spacing rules

Check the text colors before showing them:

```bash
python3 scripts/check.py contrast "#1b1b1b" "#ffffff" "#5b5b5b" "#ffffff"
```

Use pictures the user owns or has a license for. If a picture is generated, say so. Never copy the look of a named competitor's site.

Write the chosen look in `style.md` or in the project's tokens. Those are the only colors, sizes and fonts the build may use.

## Step 4: build

1. Use the project's stack. For a new, simple page use plain HTML and CSS. Add a framework when the site needs one, and say why.
2. Build section by section in the order of the wireframe. If you want to change the structure, ask.
3. Open the result and look at it at 375, 768 and 1280 px. A screenshot beats reading the code.
4. Go through `references/launch.md`.
5. Report what works, what you did not test, and every `[needed: …]` still open.

If you have no browser, say that you did not see the page rendered.

## Changes later

| The user says | Go back to |
|---|---|
| "Move, add or remove a section" | Step 2 |
| "Different feel, colors, pictures" | Step 3 |
| "This button is broken" | Step 4 |
| "None of these" | Step 1, with three new drafts built on what they disliked |

Keep the board. It is quicker to go back to draft 6 than to start again.

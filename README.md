# Repeat Room Pattern Studio
An original fictional surface-pattern studio with three independently drawn asymmetric motifs, three composed pattern plates, cover and favicon. The actual 4×4 local composition bench rotates individual tiles, synchronizes equivalent 2×2 positions, mirrors the whole board by reversing columns/inverting rotation/reflection, offers undo and reset, and supports native button keyboard activation and arrow focus movement. No painting, encoding, manufacturing instructions, physical product, commercial sample, storage, uploads/downloads or external data.

The public [Trifold marketplace listing](https://www.framer.com/marketplace/templates/trifold/) informed only broad large typography and strict graphic grid conventions. No template source, assets, copy or implementation was acquired or reused. This original static HTML/CSS/JS draft is not a native Framer project. Run `python3 tools/build.py`, `python3 tools/verify.py`, `node tools/model-check.mjs`. No reuse licence or package publication.

## Motif index

| Motif | Original graphic | Visual study |
|---|---|---|
| Arc Field | Asymmetric quarter-circle field and dot | Curved neighboring edges |
| Step Field | Alternating rectangular steps and small mark | Angular alignment and interruption |
| Seed Field | Two unequal diagonally oriented ellipses and dot | Directional spacing and density |

Three asymmetric square motifs are independently drawn. Three larger study plates assemble their own quarter-turn arrangements. The cover combines the three concepts; the favicon uses a small original mark. These eight SVG assets are not commercial textile designs, photography, real product samples or physical manufacturing specifications.

The studio uses saturated blue, apricot, cream and graphite in a split oversized masthead, ruled motif index, original repeat plates and a broad high-contrast 4×4 board. Each individual study page contains its own original interpretation and bench deep link. The visual interaction changes actual tile transforms and positions, not an unrelated decorative animation.

## Repeat bench

Sixteen positions contain the selected original asymmetric motif. Click a tile or activate its native button with Space/Enter to rotate it clockwise by 90 degrees. Arrow keys move focus across the board with wrapping; a roving tabindex preserves one tab stop for the tile group. The user can choose any of the three motifs without painting or editing individual pixels. A textual orientation label provides row/column, current degrees and reflected state.

The synchronized 2×2 option copies the upper-left four positions throughout the board. Subsequent rotation of any equivalent position rotates all four equivalent modulo-two positions. Turning repeat off keeps the resulting arrangement and resumes independent editing. The horizontal Mirror operation reverses columns, negates the quarter-turn angle and reflects the motif itself. This is a real compositional reflection, not just a recolour or label. Mirror twice restores the original normalized state. Undo restores up to 40 previous changed states, including motif change, repeat mode, reflection, rotation and reset. Reset restores Arc, all zero orientations, unmirrored tiles and independent mode. The board reports rotated count, distinct angles and reflected count.

```mermaid
flowchart LR
    A[Native tile / motif / repeat controls] --> B[Normalize 16 transforms]
    B --> C[Quarter-turn or modulo-two update]
    B --> D[Reverse columns + invert angle + reflect]
    C --> E[Actual transformed SVG tile board]
    D --> E
    B --> F[Bounded undo history]
    F --> E
```

State is only in the current tab. An existing valid motif query can initialize the board; nothing is written to URL, storage or network. No palette painting, pixel encoding, manufacturing, print export, upload, download, account or commercial action exists.

## Editing and verification

The source JSON defines three stable motif IDs and original descriptive text. The builder emits square 400-unit tiles and larger 1200×900 pattern plates made from independent quarter-turn compositions. Update the allowlist/model and asset mapping when adding a new motif. The board size and equivalence classes are deliberately fixed at 4×4/2×2; revisions require changing model and keyboard tests together. The canonical project base URL controls internal paths, titles, sitemap and robots.

```sh
python3 tools/build.py
python3 tools/verify.py
node tools/model-check.mjs
node tools/interaction-check.mjs
python3 tools/preview-check.py
BROWSER=google-chrome node tools/browser-check.mjs site
```

The static validator tests routes, labels, local references, CSP, original SVGs, sixteen native tile buttons and deterministic generation. The model check verifies independent rotations, modulo-two equivalence, genuine reflection and its involution, bounded invalid inputs and wrapped navigation. Actual application synthetic DOM tests exercise rendered state and undo. HTTP verifies every generated file's exact bytes. The genuine Chrome fixture checks 54 route×width×motion cases, actual transforms, trusted arrow/Space, pointer/touch, repetition, reflection, undo, motif identity and no storage/external requests/downloads/errors. Existing Chrome required; actual hosted execution passed on 2026-12-28.

Pinned Pages separately deploys only after all verification, and CodeQL scans JavaScript/Python/Actions. See [design](docs/DESIGN.md), [editor](docs/EDITOR.md), [interaction](docs/INTERACTION.md), [accessibility](docs/ACCESSIBILITY.md), [testing](docs/TESTING.md), [SEO](docs/SEO.md) and [deployment](docs/DEPLOYMENT.md). No licence grant, public release, actual production or registry.

## Verified live repeat bench

[Open Repeat Room](https://brajesh31-dev.github.io/repeat-room-pattern-studio/). On 2026-12-28, source commit `b932d8b0547e524becefd3f712bf37494e08d80e` passed [Pages](https://github.com/brajesh31-dev/repeat-room-pattern-studio/actions/runs/52290753532), [Verify](https://github.com/brajesh31-dev/repeat-room-pattern-studio/actions/runs/52290753535), and [CodeQL](https://github.com/brajesh31-dev/repeat-room-pattern-studio/actions/runs/52290753478). All 22 checked live resources matched generated bytes; an unknown path returned the exact custom HTTP 404. In the actual Arc Field bench, enabling synchronized 2×2 and pressing Space at tile 1,1 rotated exactly the four equivalent positions (1,1; 1,3; 3,1; 3,3) to 90 degrees. Mirroring reversed the positions to columns 2 and 4, changed their rotations to 270 degrees, and reflected all 16 motifs visibly; Undo restored the original four 90-degree non-mirrored tiles. All four GitHub alert lists showed zero open findings, one main branch and no open PRs/issues. These point-in-time observations verify the fictional local preview, not manufacturing specifications or reuse rights.

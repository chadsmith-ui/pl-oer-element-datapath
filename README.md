# PrairieLearn OER Element: Datapath (`pl-datapath`)

`pl-datapath` draws a digital-logic datapath diagram and lets students click its wires ON or OFF, with optional value boxes (for example, "what is the value of `WBSel`?"). The wires and boxes are graded automatically. The element is generic: a *diagram pack* (an SVG plus an optional `pack.json`) describes any datapath, and the CS 61C single-cycle RISC-V datapath is built in as `riscv-single-cycle`.

Developed at **UC Berkeley** (Go Bears!) by Chad Smith and Sreekar Nagulapalli for the STAR Course / CS 194 course project, with the Berkeley ACE Lab.

- **STAR Course Project Slide Deck:** https://docs.google.com/presentation/d/1OPxCVhK6iBxYgcF-16FC3eKMRmmMWUIgSIGzoWSHTaI/edit?usp=sharing
- No separate Docker image or external grader is needed. Everything runs inside PrairieLearn.

![A solved example question](screenshots/solved_example.png)

## What students do

- **Thick wires** can be clicked. A wire starts grey (not set), then toggles between red (carries data, ON) and black (does not, OFF).
- **Thin wires** are given as context and cannot be changed (or can be greyed out with `dim-fixed="true"`).
- **Value boxes** are ordinary PrairieLearn `pl-integer-input` / `pl-string-input` elements placed on the diagram with `pl-location`, so students type a value (for example, a control signal in hex).

Wires that always match (for example, one signal that fans out to several places) form a *group*: clicking any segment sets the whole group.

## Use it in your course

1. Copy `elements/pl-datapath/` into your course's `elements/` folder.
2. Copy the example question(s) you want from `questions/` into your course's `questions/` folder.
3. Edit the instruction and the wires to ask your own question.

To try everything first, run this repository as a course (it is a complete tiny PrairieLearn course):

```
docker run -it --rm -p 3000:3000 -v "/path/to/pl-oer-element-datapath":/course prairielearn/prairielearn
```

Open http://localhost:3000, go to the course instance **Datapath element demo**, and open the assessment **All pl-datapath example questions**.

## Example questions

Each folder in `questions/` has a `screenshot0.png` preview.

| Question | What it shows |
|---|---|
| `riscv_toggle_wires_with_value_boxes` | The basic question: set every thick wire for one RISC-V instruction, and enter control-signal values in hex boxes. |
| `riscv_focus_on_writeback_mux` | Only a few wires are thick (the write-back mux inputs); the rest are thin context. Shows `initial-state` values, including deliberately wrong starting states. |
| `riscv_random_instruction` | A `server.py` picks a random instruction and which boxes to show, and computes the correct box values. Use it as the template for randomized questions. |
| `riscv_control_signal_values_on_greyed_diagram` | Display-only diagram (`weight="0"`, `dim-fixed="true"`): everything is grey except value boxes on the control lines being asked. Boxes accept `0`, `1` or `X` (Don't Care). |
| `toy_adder_custom_diagram_pack` | A made-up (non-RISC-V) datapath whose diagram pack sits in the question's own folder (`toy-adder/`). Shows the generic side of the element. |
| `datapath_question_builder` | Instructor tool: pick a diagram, click wires, and it prints the `<pl-datapath>` block (including `pl-location` pixel positions) to paste into a question. Not graded. |

## Writing a question

The quickest way is the question builder (`datapath_question_builder`). By hand:

```html
<pl-overlay width="1000" height="556">
  <pl-background>
    <pl-datapath answers-name="dp" diagram="riscv-single-cycle" instruction="lw x5, 0(x6)" width="1000" weight="2">
      <pl-wire name="wbsel__wbmux_sel"    mutable="true" initial-state="off"   weight="1"></pl-wire>
      <pl-wire name="dmem_rdata__wbmux_0" mutable="true" initial-state="unset" weight="1"></pl-wire>
    </pl-datapath>
  </pl-background>
  <pl-location left="948" top="372">
    <div class="dp-box" style="--dp-n:1"><pl-integer-input answers-name="v_wbsel" base="16" correct-answer="0" label="0x" size="1" show-help-text="false" weight="1"></pl-integer-input></div>
  </pl-location>
</pl-overlay>
```

Set `weight` on `<pl-datapath>` to the total of its wire points so wires and boxes count in proportion. To create a *new* question from an example, change: the `instruction` (or the wire `solution-state` values), the list of `<pl-wire>` tags, the `correct-answer` of each box, and the question text. For random questions, edit `generate()` in `server.py`.

All attributes, the wire-name list for the RISC-V diagram, how to draw your own diagram pack, and troubleshooting are in [`elements/pl-datapath/README.md`](elements/pl-datapath/README.md).

## Your own diagram

`tools/check_pack.py` checks a diagram pack folder before you use it. `examples/toy-adder/` is a small pack and `examples/riscv-single-cycle/` is the built-in RISC-V pack as readable files (a model for your own). See "Add your own diagram" in the element README.

## Repository layout

```
elements/pl-datapath/       the element (info.json, pl-datapath.py, README.md)
questions/                  example questions, each with screenshot0.png
courseInstances/Demo/       course instance with one assessment containing every example question
screenshots/                images used in this README
tools/check_pack.py         diagram-pack validator
examples/                   example diagram packs
```

# pl-datapath

An interactive datapath diagram for PrairieLearn. **You bring the diagram; the element makes it a question.**
Students click wires on and off; value boxes are standard PrairieLearn `pl-integer-input` elements placed over the diagram with `pl-overlay`.

The element knows nothing about any particular processor. A diagram is a **diagram pack**: a folder with an annotated SVG (`diagram.svg`) and an
optional small JSON file (`pack.json`). There is no installer or menu for packs; you make a folder and refer to it by name.

- **Built in:** `riscv-single-cycle` (the CS 61C reference-card datapath). It is stored inside `pl-datapath.py`, so there is nothing to install.
  A readable copy is in the package at `examples/riscv-single-cycle/`.
- **Example only (not built in):** `examples/toy-adder/`, a tiny made-up datapath that shows how a pack looks. To use it, copy it into your course (see below).
- **Your own:** follow "Add your own diagram" right below.

## Add your own diagram (quick start)

1. In your course repo, create a folder `clientFilesCourse/datapaths/my-datapath/` (pick any name using letters, digits, `-` or `_`).
2. Put your drawing in it as `diagram.svg`. Easiest: copy `examples/toy-adder/diagram.svg` and edit it, or draw your own in Inkscape or draw.io.
   Every wire must be a path (or polyline or line) whose **id** is `origin__destination`, e.g. `rega__add_a`. The rules are in "Drawing a diagram" below.
3. Optional: add `pack.json` next to it (wire labels, wire groups, instruction presets). See "pack.json" below. Skip it at first.
4. Check it: `python3 tools/check_pack.py clientFilesCourse/datapaths/my-datapath` (the script is in the package's `tools/` folder; it needs Python with `lxml`).
   It lists the wires it found, or tells you what is wrong.
5. Use it in a question: `<pl-datapath answers-name="dp" diagram="my-datapath"> ... </pl-datapath>`. To build the question's tag with the wizard, use
   `<pl-datapath mode="builder" answers-name="b" diagram="my-datapath">` (the `datapath-builder` example question does this).
6. Sync the course in PrairieLearn if it does not pick up the new files.

A pack can also live next to one question (a `my-datapath/` folder inside the question's own folder, as in the `datapath-toy-demo` example question).


## Install

Copy the folder `pl-datapath` into your course's `elements/` folder (next to your other elements). It contains exactly three files:
`info.json`, `pl-datapath.py`, `README.md`. Nothing else is needed.

## A question

```html
<pl-question-panel>
  <p>Consider <code>lw x5, 0(x6)</code>. Click each thick wire to set it, and fill in the WBSel value.</p>
</pl-question-panel>

<pl-overlay width="1000" height="556">
  <pl-background>
    <pl-datapath answers-name="dp" diagram="riscv-single-cycle" instruction="lw x5, 0(x6)" width="1000" weight="2">
      <pl-wire name="wbsel__wbmux_sel"    mutable="true" initial-state="off"   weight="1"></pl-wire>
      <pl-wire name="dmem_rdata__wbmux_0" mutable="true" initial-state="unset" weight="1"></pl-wire>
      <pl-wire name="alu__j_alu1"         mutable="false" initial-state="on"></pl-wire>
    </pl-datapath>
  </pl-background>
  <pl-location left="948" top="372">
    <div class="dp-box" style="--dp-n:1"><pl-integer-input answers-name="v_wbsel" base="16" correct-answer="0" label="0x" size="1" show-help-text="false" weight="1"></pl-integer-input></div>
  </pl-location>
</pl-overlay>
```
You do not write the `left`/`top` numbers by hand: the question builder prints this whole block for you.

### `<pl-datapath>` attributes

| Attribute | Meaning |
|---|---|
| `answers-name` | Required. The answer's name. |
| `diagram` | Which pack to draw. A built-in name, or a folder name (see "Where packs live"). Required. |
| `instruction`, `branch-taken` | Optional. If the pack has presets, fills every wire's `solution-state` from the instruction. Branches need `branch-taken="true"` or `"false"`. |
| `dim-fixed` | `true` draws every wire that is not set by students (not `mutable`) in light grey, so only the wires you ask about stand out. Default false. |
| `weight="0"` | Makes the diagram display-only: no wire is graded and students cannot click it. Use it when the question is asked entirely with value boxes (see `riscv_control_signal_values_on_greyed_diagram`). |
| `require-boxes` | Optional, default `true`. Set on `<pl-datapath>` itself (not on `<pl-wire>` or the boxes). If `true`, a submission with any blank value box is rejected as invalid ("Some value boxes were not given a value") instead of being graded. Only boxes whose `answers-name` starts with `v_` are checked (the builder names them that way). `false` lets blank boxes through. Ignored when `weight="0"`. |
| `legend`, `tooltips` | `legend` (default true) shows the key under the diagram. `tooltips="true"` shows each wire's label on hover. |
| `mode="builder"` | Shows the question builder instead (see below). `diagram` is optional in this mode: without it the builder asks which diagram to use. |
| `width` | Diagram width in pixels (300 to 4000, default 1000). Must equal the `width` of the surrounding `pl-overlay`, because value-box positions are pixels measured on it. |
| `weight` | The element's weight in the question. Set it to the total of the wire points, so wires and boxes (which are graded by their own elements) count in proportion. |

### `<pl-wire>`

One per wire (or per group, see below) that you want to configure. Wires you leave out are fixed black (or follow the instruction, if any).

| Attribute | Meaning |
|---|---|
| `name` | The wire's name from the diagram. |
| `mutable` | `true` = students can set it (drawn **thick**). `false` (default) = fixed context (drawn **thin**). |
| `initial-state` | `unset` (grey, dotted; only for mutable wires), `on` (red) or `off` (black). |
| `solution-state` | `on` or `off`. Defaults from the instruction preset, else `off`. |
| `weight` | Points for getting it right (default 0). Only mutable wires can have weight. |

A mutable wire never goes back to "not set" once clicked. A wire the student never touches counts as its initial state, so "not set" is wrong. If a graded wire (mutable, `initial-state="unset"`, weight above 0) is still not set when the student submits, the submission is rejected as invalid ("Some wires were not given a value") and is not graded.

### Value boxes: `pl-overlay` + `pl-integer-input`

There is no box tag of our own any more. A value box is a PrairieLearn `pl-integer-input` placed with `pl-location`:

- Put `<pl-datapath>` inside `<pl-overlay width="W" height="H"><pl-background>...</pl-background>`. `W` is the diagram width; `H` is the diagram height
  (`W * viewBoxHeight / viewBoxWidth`) plus about 96 pixels of room for the legend and the "Pause motion" button (use `legend="false"` and no extra room if you hide the legend).
- Add one `<pl-location left="X" top="Y">` per box. `X` and `Y` are pixels from the overlay's top-left: `(boxCentreX - viewBoxX) * W / viewBoxWidth`, and the same for Y,
  where the box centre is the wire's `.box` anchor (or the auto-placed spot). The builder computes these.
- Inside it, `<div class="dp-box" style="--dp-n:N">` (N = number of characters) wraps the `<pl-integer-input>`. The `dp-box` class is what makes PrairieLearn's large input small enough to sit on a wire.
- `pl-integer-input`: `answers-name` must be unique in the question; `base="16"` with `label="0x"` (or `base="2"` with `label="0b"`, or `base="10"` with no label); students type bare digits.
  `correct-answer` is written in that base, without a prefix. You always write it yourself: the instruction preset is not consulted. For randomized questions, compute it in `server.py` (see `datapath-riscv-random`).
- Each input is graded by PrairieLearn on its own (its own `weight`, which must be a whole number). Wires are graded by `pl-datapath`. PrairieLearn combines them as a weighted average.
- Blank boxes: `<pl-datapath>` rejects the whole submission as invalid ("Some value boxes were not given a value") if any box named `v_<wire>` is blank (see `require-boxes` above). Name your boxes `v_<wire>` so they are found, and do not set `allow-blank="true"` on them, or PrairieLearn will accept the blank and grade it wrong.
- An invalid submission (an unset wire or a blank box) is not scored, so it is not marked wrong on an exam and does not use up an attempt on a homework.
- Not supported: leader lines from a box to its wire (the box simply sits at the anchor), and boxes that move when the window is resized (the diagram is a fixed size; on narrow screens it scrolls).

## What students see

| Look | Meaning |
|---|---|
| Thick grey **dotted** | A wire students must set; not set yet. |
| Thick red **double line**, pulsing | ON: a dark-red outer line with a lighter inner line, with bright cells flowing along it. |
| Thick black, solid | OFF. |
| Thin red (double line) / thin black | Fixed; cannot be changed. |
| Dashed with an x | Incorrect, in a graded submission. |
| Small gray box with `0x` | A value box: type the value. |

Colour and shape are always shown together, so no setting is needed for colourblind students. Motion pauses when the diagram is off-screen,
is disabled for visitors who ask their system for reduced motion, and every diagram has a "Pause motion" button.

### Lettered wire tags

To refer to a wire in the question text ("wire B"), put a tag next to it inside the `pl-overlay`, using the pixel position
of the wire (`(x - viewBoxX) * W / viewBoxWidth`, same for y):

```html
<pl-location left="300" top="120"><span class="dp-tag">A</span></pl-location>
```

`dp-tag` is a small circled letter that does not block clicks on the wire.

## Wire groups

Segments of one electrical wire that always carry the same state (e.g. the PC output, the branch down to instruction memory, and the branch up to
the +4 adder) can be declared a **group** in the pack. A click toggles the whole group; it is one graded item with one weight. In a question you
can name any member. If you list several members they must agree on `mutable`, `initial-state` and `solution-state`. The pack loader checks that
a group is on or off together in every preset, so a wrong group is reported when the pack loads.

## Drawing a diagram (a diagram pack)

A pack is a folder:

```
my-datapath/
  diagram.svg     required
  pack.json       optional
```

### diagram.svg

Draw the datapath in any SVG editor (Inkscape, draw.io, Illustrator, or write it by hand). Give the **wires** ids; everything else is just
static artwork (boxes, labels, outlines). The conventions:

| Element | How to mark it |
|---|---|
| A wire | A `<path>`, `<polyline>` or `<line>` with `id="origin__destination"`: two names joined by a **double underscore** (`rega__add_a`). Use letters, digits, `-`, `_`. Draw one element per segment. |
| Arrowhead | A `<polygon>` (or `<path>`) with id `<wire>.head`, e.g. `rega__add_a.head`. |
| Chevrons (the `<` marks on some buses) | `<polyline>` ids `<wire>.chev1`, `<wire>.chev2`, ... |
| A value box place | A `<rect>` with id `<wire>.box` (its centre and width are used; add `data-digits="8"` for how many characters fit). Optional `<line id="<wire>.lead">` whose end (x2, y2) touches the wire draws a thin leader line. If you draw no `.box`, the engine places one beside the wire automatically. |
| A junction dot | A `<circle>` whose id is a name used as a wire end (e.g. `j_b`). It lights up when a connected wire is ON. |

The engine redraws wires in its own style (thick or thin, grey, black or red); the colours in your file are ignored. Rules:

- Wires, arrowheads, box places and junctions must be in the diagram's own coordinates: not inside a group with a `transform` (the checker tells you).
- The `<svg>` needs a `viewBox`. The line widths are designed for a diagram about 600 units wide and scale with the viewBox.
- Two wires that meet at a junction are separate segments whose ids end/start at the same name (`regb__j_b`, `j_b__add_b`).

Safety: the SVG is rebuilt from a whitelist when it is loaded. Scripts, `<style>` blocks, `<image>`, `<foreignObject>`, event attributes
(`onclick=...`), `class` attributes and external links are removed. Inline `style=` attributes and local `#id` references are kept.

### pack.json (all keys optional)

```json
{
  "name": "My datapath",
  "labels":  {"rega__add_a": "Register A to adder input A"},
  "groups":  [["mux__j_o", "j_o__out"]],
  "regions": [["Inputs", ["rega__add_a", "regb__j_b"]], ["Outputs", ["mux__j_o", "j_o__out"]]],
  "controls": {"sel": "sel__mux_sel"},
  "control_wires": ["sel__mux_sel"],
  "presets": {"add": {"on": ["rega__add_a"], "ctl": {"sel": 0}}},
  "aliases": {"plus": "add"}
}
```

| Key | Purpose |
|---|---|
| `labels` | Plain-English wire names for tooltips and the builder. Default: the wire id, prettified. |
| `groups` | Lists of wires that always match (see above). |
| `regions` | How the builder groups the wire list. |
| `controls`, `control_wires` | Short names for control signals (used by `solution="auto"` and the builder's "Select control signals"). |
| `presets` | Instructions: the wires that are ON, and the control values. A branch preset is `{"branch": true, "taken": {...}, "not_taken": {...}}`. |
| `aliases` | Alternative instruction names. |

Typos in key names, and wire names that are not in the SVG, are reported when the pack loads. Check a pack with the helper script:
`python3 tools/check_pack.py path/to/my-datapath`. A working example is in `examples/toy-adder/`.

### Where packs live

`diagram="my-datapath"` is looked for, in order, in the question's folder (`my-datapath/` or `clientFilesQuestion/my-datapath/`), then
`clientFilesCourse/datapaths/my-datapath/`, then `serverFilesCourse/datapaths/my-datapath/`, then the built-in packs. `diagram` can also name an `.svg`
file directly (the JSON is `pack.json` next to it, or the same name ending in `.json`). Put shared packs in `clientFilesCourse/datapaths/`.

## The question builder

You do not need a builder question per diagram. The builder is a mode of the element: make **one** question containing only
`<pl-datapath mode="builder" answers-name="b"></pl-datapath>` (the `datapath-builder` example question) and use it for every diagram.

Its first screen asks **which diagram you want to use**. It lists the built-in diagram plus every pack folder it can find for that question
(the question's own folder, `clientFilesCourse/datapaths/`, `serverFilesCourse/datapaths/`), with the number of wires, groups and whether it has instruction
presets. A pack that fails to load is listed greyed out with the reason. Then a 6-step wizard: choose an instruction (if the pack has presets), pick the thick
wires, set the initial state, set the solution, add boxes, set points. It outputs the whole `pl-overlay` block, including `diagram="..."` and the box positions, to paste into your question.
"Change diagram" on step 1 returns to the list, and pasting an existing tag for another diagram switches to that diagram. The builder saves nothing itself.
Add `diagram="name"` to the builder tag only if you want to skip the first screen.

## Scoring

`pl-datapath` scores its wires: points earned over total wire points (each group counts once). Wrong wires turn dashed with an x in the graded view. Boxes are
scored by their `pl-integer-input`s. Submissions with an unset graded wire or a blank value box are rejected as invalid before scoring. Question score = weighted average, so set `pl-datapath weight` to the total wire points and each box `weight` to its points.

## Older tags

The compact tags from the first version (`answer-wires`, `bold-wires`, `initial-wires`, `<pl-wire state=...>`) still work, with a pack that has
presets. `value-boxes`, `<pl-wire value=...>` and `<pl-box>` were removed and give an error that points here; paste such a tag into the builder ("Edit an existing problem") to convert it. They are converted to the same model and graded by the same grader. Setting individual segments of a group now sets the whole group.

## Troubleshooting

| Symptom | Fix |
|---|---|
| "no diagram pack named ..." | Check the folder name and location; the message lists where it looked. |
| "no wires found" | Wires need ids like `a__b` (double underscore) on a path, polyline or line. |
| "sits inside an element with a transform" | Ungroup it in your editor or apply the transform. |
| "group ... is not equivalent in preset ..." | The wires of a group are not all ON or all OFF in that preset; fix the group or the preset. |
| Diagram says "Loading..." | JavaScript did not run: open the browser console (F12). |

## Built-in pack: `riscv-single-cycle`

The single-cycle datapath from the CS 61C reference card.

Wire groups (segments that always match):

- `pc__j_pc1`, `j_pc1__imem_addr`, `j_pc1__j_pc2`, `j_pc2__plus4`
- `alu__j_alu1`, `j_alu1__dmem_addr`
- `imem_inst__j_i1`, `j_i1__j_i2`, `j_i2__j_i3`, `j_i3__j_i4`, `j_i4__ctrl_inst`

Wire names and what they are:

**PC and instruction fetch**

| Wire name | What it is |
|---|---|
| `pcmux_out__pc` | PC mux output to the PC register |
| `pc__j_pc1` | PC register output (start of the PC bus) |
| `j_pc1__imem_addr` | PC to instruction memory address |
| `j_pc1__j_pc2` | PC bus, continuing toward +4 and the A mux |
| `j_pc2__plus4` | PC to the +4 adder |
| `j_pc2__amux_1` | PC to A mux, input 1 |
| `plus4__j_pc4` | +4 adder output (PC+4) |
| `j_pc4__pcmux_0` | PC+4 to PC mux, input 0 |
| `j_pc4__wbmux_2` | PC+4 to write-back mux, input 2 |

**Instruction bus**

| Wire name | What it is |
|---|---|
| `imem_inst__j_i1` | Instruction memory output (inst[31:0]) |
| `j_i1__reg_rd` | inst[11:7] to register file rd |
| `j_i1__j_i2` | Instruction bus, continuing down (after rd) |
| `j_i2__reg_rs1` | inst[19:15] to register file rs1 |
| `j_i2__j_i3` | Instruction bus, continuing down (after rs1) |
| `j_i3__reg_rs2` | inst[24:20] to register file rs2 |
| `j_i3__j_i4` | Instruction bus, continuing down (after rs2) |
| `j_i4__immgen_inst` | inst[31:7] to Imm Gen |
| `j_i4__ctrl_inst` | inst[31:0] to the control logic |

**Register file reads**

| Wire name | What it is |
|---|---|
| `reg_rdata1__j_r1` | Register file output rdata1 |
| `j_r1__amux_0` | rdata1 to A mux, input 0 |
| `j_r1__brcomp_a` | rdata1 to Branch Comp, input A |
| `reg_rdata2__j_r2` | Register file output rdata2 |
| `j_r2__brcomp_b` | rdata2 to Branch Comp, input B |
| `j_r2__j_r3` | rdata2 bus, continuing toward the B mux and DMEM |
| `j_r3__bmux_0` | rdata2 to B mux, input 0 |
| `j_r3__dmem_wdata` | rdata2 to DMEM write data |

**Imm Gen, muxes and ALU**

| Wire name | What it is |
|---|---|
| `immgen__bmux_1` | Imm Gen output to B mux, input 1 |
| `amux__alu_a` | A mux output to ALU input A |
| `bmux__alu_b` | B mux output to ALU input B |
| `alu__j_alu1` | ALU output |
| `j_alu1__dmem_addr` | ALU output to DMEM address |
| `j_alu1__j_alu2` | ALU output bus, continuing up toward the PC mux and write-back mux |
| `j_alu2__pcmux_1` | ALU output to PC mux, input 1 |
| `j_alu2__wbmux_1` | ALU output to write-back mux, input 1 |

**Memory and write-back**

| Wire name | What it is |
|---|---|
| `dmem_rdata__wbmux_0` | DMEM read data to write-back mux, input 0 |
| `wbmux_out__reg_wdata` | Write-back mux output to register file write data |

**Control signals**

| Wire name | What it is |
|---|---|
| `pcsel__pcmux_sel` | PCSel control to PC mux select |
| `regwen__reg_wen` | RegWEn control to register file write enable |
| `immsel__immgen` | ImmSel control to Imm Gen |
| `brun__brcomp` | BrUn control to Branch Comp |
| `brcomp_breq__ctrl` | Branch Comp BrEq output to control |
| `brcomp_brlt__ctrl` | Branch Comp BrLT output to control |
| `bsel__bmux_sel` | BSel control to B mux select |
| `asel__amux_sel` | ASel control to A mux select |
| `alusel__alu` | ALUSel control to ALU |
| `memrw__dmem` | MemRW control to DMEM |
| `wbsel__wbmux_sel` | WBSel control to write-back mux select |


## About

UC Berkeley, EECS. Built for CS 61C-style datapath questions and tested in a small paper-versus-PrairieLearn study.

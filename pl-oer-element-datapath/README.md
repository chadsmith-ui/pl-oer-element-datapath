# PrairieLearn OER Element: Datapath (`pl-datapath`)

`pl-datapath` draws a digital-logic datapath diagram and lets students click its wires ON or OFF, with optional value boxes (for example, "what is the value of `WBSel`?"). The wires and boxes are graded automatically. The element is generic: a *diagram pack* (an SVG plus an optional `pack.json`) describes any datapath, and the CS 61C single-cycle RISC-V datapath is built in as `riscv-single-cycle`.

Developed at **UC Berkeley** (Go Bears!) by Chad Smith and Sreekar Nagulapalli for the STAR Lab / CS 194-244 course project, with the Berkeley ACE Lab.

- Project slide deck: **TODO: add the public link to the team's STAR slide deck before submitting**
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

## About

UC Berkeley, EECS. Built for CS 61C-style datapath questions and tested in a small paper-versus-PrairieLearn study. License: **TODO: add the license the team agrees on**.

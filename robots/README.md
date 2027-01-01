# Robot catalogue

[Humanoid Robotics with asRoBallet](../SYLLABUS.md) · [Choose a notebook](../notebooks/README.md) · [Model sources](../SOURCES.md) · [Course gallery](https://courses.asimplemagic.com/asRoBallet/#doc-models)

Start with a task, then choose a body. A configuration ID names the simulated assembly used in a lesson. Some combine components from several platforms.

Select the model name for its gallery card and a lab number for the lesson’s experiment. To run a notebook independently, find the same number in the [notebook index](../notebooks/README.md).

The input count is the number of control channels in the reference model. Several joints can share a single control input. Individual labs can also use reduced models or prescribe part of the motion.

## What does the rolling base change?

Begin with R00 and vary the initial lean. In R01, compare how the same pulse moves the head and the base of the spine. In R02, check how far the ball travels as the torso turns.

| Model | Configuration | Inputs | First experiment | Labs |
|---|---|---|---|---|
| [R00](https://courses.asimplemagic.com/asRoBallet/#doc-robot-r00) | Ideal rolling balance model | 1 | [02 · i](https://courses.asimplemagic.com/asRoBallet/#doc-lab-02-i) · Catch a lean | 1 |
| [R01](https://courses.asimplemagic.com/asRoBallet/#doc-robot-r01) | Three-roller ball drive without arms | 3 | [02 · ii](https://courses.asimplemagic.com/asRoBallet/#doc-lab-02-ii) · Track the two phones | 1 |
| [R02](https://courses.asimplemagic.com/asRoBallet/#doc-robot-r02) | Ball drive · four-axis arms · ProSoRo | 13 | [02B](https://courses.asimplemagic.com/asRoBallet/#doc-lab-02b) · Balance, travel and turn | 7 |
| [R04](https://courses.asimplemagic.com/asRoBallet/#doc-robot-r04) | ProSoRo arms with wrist force and torque sensors | 13 | [07A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-07a) · When does the wrist pad twist? | 13 |
| [R08](https://courses.asimplemagic.com/asRoBallet/#doc-robot-r08) | Ball drive · seven-axis arms · G1Z grippers | 21 | [10A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-10a) · Does a softer grip survive the return? | 37 |
| [R11](https://courses.asimplemagic.com/asRoBallet/#doc-robot-r11) | Ball drive · Dex3-1 hands | 33 | [10A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-10a) · Does a softer grip survive the return? | 8 |
| [R12](https://courses.asimplemagic.com/asRoBallet/#doc-robot-r12) | Ball drive · Sharpa Wave hands | 63 | [10A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-10a) · Does a softer grip survive the return? | 8 |

## What changes when the base is fixed?

Use Lab 05A to compare R03 and R07, then hold the arm and gripper design fixed and compare R07 with the rolling R08.

| Model | Configuration | Inputs | First experiment | Labs |
|---|---|---|---|---|
| [R03](https://courses.asimplemagic.com/asRoBallet/#doc-robot-r03) | Fixed stand · four-axis arms · ProSoRo | 10 | [05A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-05a) · Which part of the reach should match? | 1 |
| [R07](https://courses.asimplemagic.com/asRoBallet/#doc-robot-r07) | Fixed stand · seven-axis arms · G1Z grippers | 18 | [05A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-05a) · Which part of the reach should match? | 15 |

## Can the shoulder move straight up?

Trace the path of the shoulder on the articulated and telescopic lifts. Compare how much horizontal motion the wrist must cancel.

| Model | Configuration | Inputs | First experiment | Labs |
|---|---|---|---|---|
| [R13-G1Z](https://courses.asimplemagic.com/asRoBallet/#doc-robot-r13-g1z) | Galaxea R1 articulated lift · G1Z grippers | 28 | [11B](https://courses.asimplemagic.com/asRoBallet/#doc-lab-11b) · How far should a loaded robot take to stop? | 1 |
| [R18-G1Z](https://courses.asimplemagic.com/asRoBallet/#doc-robot-r18-g1z) | G1-D telescopic lift · G1Z grippers | 24 | [11B](https://courses.asimplemagic.com/asRoBallet/#doc-lab-11b) · How far should a loaded robot take to stop? | 5 |

## Which part of the body can help the arms?

In Lab 15A, compare rolling and planted support. Then compare the G1 leg assemblies with a rigid waist, yaw alone or three waist axes.

| Model | Configuration | Inputs | First experiment | Labs |
|---|---|---|---|---|
| [R14-G1Z](https://courses.asimplemagic.com/asRoBallet/#doc-robot-r14-g1z) | TRON 2A sole legs · G1Z grippers | 28 | [15A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-15a) · Can a reachable target still require a step? | 2 |
| [R17-G1Z](https://courses.asimplemagic.com/asRoBallet/#doc-robot-r17-g1z) | TRON 2A wheel legs · G1Z grippers | 28 | [15A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-15a) · Can a reachable target still require a step? | 1 |
| [R15-G1Z](https://courses.asimplemagic.com/asRoBallet/#doc-robot-r15-g1z) | G1 legs · rigid waist · G1Z grippers | 30 | [15A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-15a) · Can a reachable target still require a step? | 1 |
| [R19-G1Z](https://courses.asimplemagic.com/asRoBallet/#doc-robot-r19-g1z) | G1 legs · yaw waist · G1Z grippers | 31 | [15A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-15a) · Can a reachable target still require a step? | 1 |
| [R16-G1Z](https://courses.asimplemagic.com/asRoBallet/#doc-robot-r16-g1z) | G1 legs · three-axis waist · G1Z grippers | 33 | [15A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-15a) · Can a reachable target still require a step? | 10 |

## Can two humanoids follow the same carton path?

Compare the available wrist heights in Lab 12A with the path used in Lab 12C. The complete G1 lab model has hands. Its separate motion tracker uses a 29-DOF body.

| Model | Configuration | Inputs | First experiment | Labs |
|---|---|---|---|---|
| [Unitree G1](https://courses.asimplemagic.com/asRoBallet/#doc-robot-g1) | 29-DOF tracker · 43-input lab model with hands | 43 | [12C](https://courses.asimplemagic.com/asRoBallet/#doc-lab-12c) · Can the same carton path fit eight different robots? | 21 |
| [Oli EDU](https://courses.asimplemagic.com/asRoBallet/#doc-robot-oli) | LimX · full-body reach and transport | 31 | [12C](https://courses.asimplemagic.com/asRoBallet/#doc-lab-12c) · Can the same carton path fit eight different robots? | 3 |

## How do wheels change the turn?

These two browser demonstrations use simplified TRON 2 bodies. Set the same turn command and compare the measured yaw rate with slip. The separate R14-G1Z and R17-G1Z assemblies appear in Lab 15A.

| Model | Configuration | Inputs | First experiment | Labs |
|---|---|---|---|---|
| [TRON 2 · Soles](https://courses.asimplemagic.com/asRoBallet/#doc-robot-sole) | SF · sole feet · simplified body geometry | — | [Run in browser](https://courses.asimplemagic.com/asRoBallet/#doc-sole-live) | — |
| [TRON 2 · Wheels](https://courses.asimplemagic.com/asRoBallet/#doc-robot-wheel) | WF · wheels · simplified body geometry | — | [Run in browser](https://courses.asimplemagic.com/asRoBallet/#doc-wheel-live) | — |

## Beyond the catalogue

In [Class 01](https://courses.asimplemagic.com/asRoBallet/#doc-class-01), compare the parallel, skew and intersecting axes of the three [asOverDog linkages](https://courses.asimplemagic.com/asRoBallet/#doc-atlas-limbs). Lab [02A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-02a) studies a contact patch analytically. These examples sit outside the 20 configurations above.

For original models, data sources and modification notes, see the [source map](../SOURCES.md) and [credits for each lab](../credits/).

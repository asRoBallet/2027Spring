# Humanoid Robotics with asRoBallet

**Spring 2027** · [Interactive textbook](https://courses.asimplemagic.com/asRoBallet/) · [83 notebooks](notebooks/README.md) · [Robot catalogue](robots/README.md) · [Reading list](references/README.md)

How does a robot’s body shape what it can do? Begin with a rolling sphere, follow the changing forces in a grasp, then ask whether a learned controller can handle a change of support.

## How to study a class

1. Sketch the robot and mark the contact points. Predict the direction of motion or force before running the example.
2. Open the lesson or choose a lab from the [notebook index](notebooks/README.md). For a simulation, keep the reset fixed and change one input.
3. Compare the measurements with your prediction. State which signals the controller used and what you would still need to measure on hardware.

The 28 principal studies connect research papers to experiments. Another 55 notebooks explore related examples. You can run the notebooks independently on a standard Google Colab CPU with MuJoCo 4.2.0. Running them is optional.

**Written assessments.** The midterm covers Classes 02–11. The final covers Classes 02–11 and 15–18. Classes 12 and 13 help you apply those ideas to new examples.

## Week 1 · Balance and contact

What keeps a robot upright when it pushes against the world?

| Class | Lesson | What you should be able to do | Labs |
|---|---|---|---|
| 01 | [From mechanisms to humanoids](https://courses.asimplemagic.com/asRoBallet/#doc-class-01) | Sketch the three linkage types and predict how a rolling support must move to catch a lean. | — |
| 02 | [Balancing on a rolling sphere](https://courses.asimplemagic.com/asRoBallet/#doc-chapter) | Read a ball trajectory to separate a balance correction from drift during a turn. | 4 |
| 03 | [Contact-implicit planning and interactive navigation](https://courses.asimplemagic.com/asRoBallet/#doc-contact-navigation) | Use a push to predict whether the robot will change direction or the obstacle will move. | 2 |

## Week 2 · From motion to momentum

How does a wrist seen by two cameras become a target that a robot can follow?

| Class | Lesson | What you should be able to do | Labs |
|---|---|---|---|
| 04 | [Measuring motion with two cameras](https://courses.asimplemagic.com/asRoBallet/#doc-class-04) | Explain how a wrist position can match two images yet have a large depth error. | 5 |
| 05 | [Retargeting a reach without losing contact](https://courses.asimplemagic.com/asRoBallet/#doc-class-05) | Check a wrist target in both room and board coordinates before judging a grasp. | 4 |
| 06 | [Momentum and support reactions](https://courses.asimplemagic.com/asRoBallet/#doc-class-06) | Draw the system boundary and predict the support reaction when two arms swing. | 4 |

## Week 3 · Contact, control and sensing

Which forces are feasible, which does the controller choose and which can it sense?

| Class | Lesson | What you should be able to do | Labs |
|---|---|---|---|
| 07 | [Will the patch hold?](https://courses.asimplemagic.com/asRoBallet/#doc-class-07) | Test whether a contact patch can resist a twist even when the sideways load is small. | 5 |
| 08 | [Which task gives way?](https://courses.asimplemagic.com/asRoBallet/#doc-class-08) | Predict which wrist will miss its target when two tasks compete for one actuator. | 5 |
| 09 | [Is it still there?](https://courses.asimplemagic.com/asRoBallet/#doc-class-09) | Compare an object’s release time with the timestamp of the last reliable force reading. | 9 |

## Week 4 · Grasping and transport

Can a robot pick up a carton, carry it and stop without losing the grasp?

| Class | Lesson | What you should be able to do | Labs |
|---|---|---|---|
| 10 | [Who carries the weight?](https://courses.asimplemagic.com/asRoBallet/#doc-class-10) | Use the bench reaction to tell when the hand takes the weight of a block. | 10 |
| 11 | [How soon must the grip change?](https://courses.asimplemagic.com/asRoBallet/#doc-class-11) | Estimate how long the controller has to adapt its grip after a load shifts. | 7 |
| 12 | [Which body fits the job?](https://courses.asimplemagic.com/asRoBallet/#doc-class-12) | Use the wrist height limits to rule out a robot for a transfer between two benches. | 3 |

## Week 5 · Evaluating a policy and choosing a step

Which measurements justify a decision to lift, wait or take a step?

| Class | Lesson | What you should be able to do | Labs |
|---|---|---|---|
| 13 | [What can a policy learn from a trace?](https://courses.asimplemagic.com/asRoBallet/#doc-class-13) | Check which measurements in a grasp trace are timely enough for a policy to use. | 2 |
| 14 | [Written midterm](https://courses.asimplemagic.com/asRoBallet/#doc-class-14) | Support a mechanics or manipulation argument with a labelled sketch and a calculation. | — |
| 15 | [When must the robot step?](https://courses.asimplemagic.com/asRoBallet/#doc-class-15) | After a push, determine whether the robot can stop over the same support or needs a step. | 4 |

## Week 6 · Interaction and learning

What does a controller need to learn when the object pushes back?

| Class | Lesson | What you should be able to do | Labs |
|---|---|---|---|
| 16 | [When the object pushes back](https://courses.asimplemagic.com/asRoBallet/#doc-class-16) | Choose when to release a moving cart so it coasts to the target. | 5 |
| 17 | [Learning to follow a human movement](https://courses.asimplemagic.com/asRoBallet/#doc-class-17) | Explain why accurate action predictions on a recording can still lead to a fall. | 7 |
| 18 | [Policy improvement across bodies](https://courses.asimplemagic.com/asRoBallet/#doc-class-18) | Test a learned correction against the same force and motion limits on two bodies. | 7 |

## Week 7 · Transfer and synthesis

Which parts of a successful motion survive a change of body?

| Class | Lesson | What you should be able to do | Labs |
|---|---|---|---|
| 19 | [What changes when the body changes?](https://courses.asimplemagic.com/asRoBallet/#doc-class-19) | Compare a wall push with a cart push and identify the measurements each one needs. | — |
| 20 | [When the trace looks wrong](https://courses.asimplemagic.com/asRoBallet/#doc-class-20) | Check the coordinate frame, sign convention and clock alignment of a suspect trace. | — |
| 21 | [Written final examination](https://courses.asimplemagic.com/asRoBallet/#doc-class-21) | Defend a conclusion about a robot using the supplied figures and measurements. | — |

[Start with Class 01](https://courses.asimplemagic.com/asRoBallet/#doc-class-01) · [Choose a notebook](notebooks/README.md)

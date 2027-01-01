# Humanoid Robotics with asRoBallet · Experiments

Each title opens a separate Colab notebook. Select a standard CPU runtime and choose **Runtime → Run all**. Every experiment prepares its own inputs. The **File** link shows the notebook source. **Credits** identifies the authors, model sources and terms for that lab.

[Start here](../README.md) · [Robot sources](../SOURCES.md) · [Index as CSV](lab-index.csv) · [Checksums](../experiments.json)

## Week 1 · Class 02 · Balancing on a rolling sphere

Lab | Experiment in Colab | Model | Notebook and credits | Principal reading
---|---|---|---|---
02 · i | [Catch a lean](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week01/02-lean.ipynb) | R00 | [File](Week01/02-lean.ipynb) · [Credits](../credits/02-i.txt) | —
02 · ii | [Track the two phones](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week01/02-rollers.ipynb) | R01 | [File](Week01/02-rollers.ipynb) · [Credits](../credits/02-ii.txt) | —
02A | [Measure a friction wrench](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week01/02a-limit-surface.ipynb) | Contact patch | [File](Week01/02a-limit-surface.ipynb) · [Credits](../credits/02a.txt) | [Planar sliding with dry friction Part 1. Limit surface and moment function](https://doi.org/10.1016/0043-1648%2891%2990104-3)
02B | [Balance, travel and turn](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week01/02b-asroballet.ipynb) | R02 | [File](Week01/02b-asroballet.ipynb) · [Credits](../credits/02b.txt) | [asRoBallet: Closing the Sim2Real Gap via Friction-Aware Reinforcement Learning for Underactuated Spherical Dynamics](https://www.roboticsproceedings.org/rss22/p105.html)

## Week 1 · Class 03 · Contact-implicit planning and interactive navigation

Lab | Experiment in Colab | Model | Notebook and credits | Principal reading
---|---|---|---|---
03A | [Where did the clearance come from?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week01/03a-wall-contact.ipynb) | R02 | [File](Week01/03a-wall-contact.ipynb) · [Credits](../credits/03a.txt) | [Wallbounce: Push Wall to Navigate with Contact-Implicit MPC](https://doi.org/10.1109/ICRA55743.2025.11127229)
03B | [When should the robot go around?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week01/03b-probe-and-route.ipynb) | R02 | [File](Week01/03b-probe-and-route.ipynb) · [Credits](../credits/03b.txt) | [Interactive Navigation With Adaptive Non-Prehensile Mobile Manipulation](https://doi.org/10.1109/LRA.2025.3636004)

## Week 2 · Class 04 · Measuring motion with two cameras

Lab | Experiment in Colab | Model | Notebook and credits | Principal reading
---|---|---|---|---
04A | [How far apart should the cameras be?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week02/04a-two-camera.ipynb) | R02 | [File](Week02/04a-two-camera.ipynb) · [Credits](../credits/04a.txt) | [OpenCap: Human movement dynamics from smartphone videos](https://doi.org/10.1371/journal.pcbi.1011462)
04B | [Can a confident wrist estimate be wrong?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week02/04b-pose-visibility.ipynb) | R02, R08 | [File](Week02/04b-pose-visibility.ipynb) · [Credits](../credits/04b.txt) | [BlazePose: On-device Real-time Body Pose tracking](https://arxiv.org/abs/2006.10204)
04C | [What can a phone tell us about a moving camera?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week02/04c-phone-measurements.ipynb) | R02 | [File](Week02/04c-phone-measurements.ipynb) · [Credits](../credits/04c.txt) | —
04D | [Can an old phone reading steer a new reach?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week02/04d-delayed-phone.ipynb) | R08 | [File](Week02/04d-delayed-phone.ipynb) · [Credits](../credits/04d.txt) | —
04E | [Can camera geometry recover a missing timestamp?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week02/04e-match-the-clocks.ipynb) | R08 | [File](Week02/04e-match-the-clocks.ipynb) · [Credits](../credits/04e.txt) | —

## Week 2 · Class 05 · Retargeting a reach without losing contact

Lab | Experiment in Colab | Model | Notebook and credits | Principal reading
---|---|---|---|---
05A | [Which part of the reach should match?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week02/05a-motion-map.ipynb) | R03, R07, R08 | [File](Week02/05a-motion-map.ipynb) · [Credits](../credits/05a.txt) | [Retargeting Matters: General Motion Retargeting for Humanoid Motion Tracking](https://doi.org/10.1109/ICRA57385.2026.11697263)
05B | [Does the gripper follow the board?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week02/05b-contact-map.ipynb) | R07, R08 | [File](Week02/05b-contact-map.ipynb) · [Credits](../credits/05b.txt) | [OmniRetarget: Interaction-Preserving Data Generation for Humanoid Whole-Body Loco-Manipulation and Scene Interaction](https://doi.org/10.1109/ICRA57385.2026.11696487)
05C | [Can a clear path carry a real load?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week02/05c-clearance-and-lift.ipynb) | R07, R08 | [File](Week02/05c-clearance-and-lift.ipynb) · [Credits](../credits/05c.txt) | —
05D | [Can the hand turn a carton and leave it standing?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week02/05d-carton-transfer.ipynb) | R07 | [File](Week02/05d-carton-transfer.ipynb) · [Credits](../credits/05d.txt) | —

## Week 2 · Class 06 · Momentum and support reactions

Lab | Experiment in Colab | Model | Notebook and credits | Principal reading
---|---|---|---|---
06A | [Do the two arms cancel?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week02/06a-centroidal.ipynb) | R07, R08 | [File](Week02/06a-centroidal.ipynb) · [Credits](../credits/06a.txt) | [Centroidal dynamics of a humanoid robot](https://doi.org/10.1007/s10514-013-9341-4)
06B | [What changes when the clamp can turn?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week02/06b-constrained-aba.ipynb) | R07, R08 | [File](Week02/06b-constrained-aba.ipynb) · [Credits](../credits/06b.txt) | [Constrained Articulated Body Dynamics Algorithms](https://doi.org/10.1109/TRO.2024.3502515)
06C | [Can a second arm cancel the first?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week02/06c-arm-cancellation.ipynb) | R07, R08 | [File](Week02/06c-arm-cancellation.ipynb) · [Credits](../credits/06c.txt) | —
06D | [Whose momentum does the carton change?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week02/06d-loaded-momentum.ipynb) | R08 | [File](Week02/06d-loaded-momentum.ipynb) · [Credits](../credits/06d.txt) | —

## Week 3 · Class 07 · Contact mechanics and wrench feasibility

Lab | Experiment in Colab | Model | Notebook and credits | Principal reading
---|---|---|---|---
07A | [When does the wrist pad twist?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week03/07a-wrench-cone.ipynb) | R04 | [File](Week03/07a-wrench-cone.ipynb) · [Credits](../credits/07a.txt) | [Stability of surface contacts for humanoid robots: Closed-form formulae of the Contact Wrench Cone for rectangular support areas](https://doi.org/10.1109/ICRA.2015.7139910)
07B | [Which supports can take the load?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week03/07b-tactile-redistribution.ipynb) | R04, R12 | [File](Week03/07b-tactile-redistribution.ipynb) · [Credits](../credits/07b.txt) | [Whole-Body Multi-Contact Motion Control for Humanoid Robots Based on Distributed Tactile Sensors](https://doi.org/10.1109/LRA.2024.3475052)
07C | [How much twist can the fingers resist?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week03/07c-wrench-limits.ipynb) | R08, R11, R12 | [File](Week03/07c-wrench-limits.ipynb) · [Credits](../credits/07c.txt) | —
07D | [Which soft structure gives way first?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week03/07d-soft-structures.ipynb) | R04 | [File](Week03/07d-soft-structures.ipynb) · [Credits](../credits/07d.txt) | —
07E | [How certain is the location of a touch?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week03/07e-move-the-wrench-origin.ipynb) | R04 | [File](Week03/07e-move-the-wrench-origin.ipynb) · [Credits](../credits/07e.txt) | —

## Week 3 · Class 08 · Whole-body control with competing tasks

Lab | Experiment in Colab | Model | Notebook and credits | Principal reading
---|---|---|---|---
08A | [How heavy does the wrist feel?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week03/08a-wrist-inertia.ipynb) | R07 | [File](Week03/08a-wrist-inertia.ipynb) · [Credits](../credits/08a.txt) | [A unified approach for motion and force control of robot manipulators: The operational space formulation](https://doi.org/10.1109/JRA.1987.1087068)
08B | [Which task gives way?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week03/08b-task-hierarchy.ipynb) | R07, R08 | [File](Week03/08b-task-hierarchy.ipynb) · [Credits](../credits/08b.txt) | [The Open Stack of Tasks Library: OpenSoT: A Software Dedicated to Hierarchical Whole-Body Control of Robots Subject to Constraints](https://doi.org/10.1109/MRA.2024.3487395)
08C | [Can the hands and camera follow room targets?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week03/08c-room-reach.ipynb) | R08 | [File](Week03/08c-room-reach.ipynb) · [Credits](../credits/08c.txt) | —
08D | [Can gaze and reach share a moving base?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week03/08d-priority-feedback.ipynb) | R08 | [File](Week03/08d-priority-feedback.ipynb) · [Credits](../credits/08d.txt) | —
08E | [Can one arm carry while the other swings?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week03/08e-carry-during-a-swing.ipynb) | R08 | [File](Week03/08e-carry-during-a-swing.ipynb) · [Credits](../credits/08e.txt) | —

## Week 3 · Class 09 · Deformable perception and contact state estimation

Lab | Experiment in Colab | Model | Notebook and credits | Principal reading
---|---|---|---|---
09A | [Has the load left the hand?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week03/09a-deformation-wrench.ipynb) | R02, R04 | [File](Week03/09a-deformation-wrench.ipynb) · [Credits](../credits/09a.txt) | [Anchoring Morphological Representations Unlocks Latent Proprioception in Soft Robots](https://doi.org/10.1002/aisy.202500444)
09B | [Is the hand still in contact?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week03/09b-contact-belief.ipynb) | R04, R08 | [File](Week03/09b-contact-belief.ipynb) · [Credits](../credits/09b.txt) | [Probabilistic Contact State Estimation for Legged Robots using Inertial Information](https://doi.org/10.1109/ICRA48891.2023.10161485)
09C | [Can a soft tool estimate its load?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week03/09c-physical-calibration.ipynb) | R04 | [File](Week03/09c-physical-calibration.ipynb) · [Credits](../credits/09c.txt) | —
09D | [Does an optical calibration travel to a new object?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week03/09d-optical-finger.ipynb) | R04 | [File](Week03/09d-optical-finger.ipynb) · [Credits](../credits/09d.txt) | —
09E | [How much can one anchor tell us?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week03/09e-prosoro-cylinder.ipynb) | R04 | [File](Week03/09e-prosoro-cylinder.ipynb) · [Credits](../credits/09e.txt) | —
09F | [Can the camera regulate contact force?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week03/09f-optical-feedback.ipynb) | R04 | [File](Week03/09f-optical-feedback.ipynb) · [Credits](../credits/09f.txt) | —
09G | [Where is the carton pressing and can the grip hold?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week03/09g-contact-wrench.ipynb) | R04 | [File](Week03/09g-contact-wrench.ipynb) · [Credits](../credits/09g.txt) | —
09H | [Can a pretrained soft sensor tell when it is wrong?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week03/09h-prosoro-dome.ipynb) | R04 | [File](Week03/09h-prosoro-dome.ipynb) · [Credits](../credits/09h.txt) | —
09I | [When should a delayed contact reading expire?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week03/09i-stale-contact.ipynb) | R04 | [File](Week03/09i-stale-contact.ipynb) · [Credits](../credits/09i.txt) | —

## Week 4 · Class 10 · Grasping with motion and force control

Lab | Experiment in Colab | Model | Notebook and credits | Principal reading
---|---|---|---|---
10A | [Does a softer grip survive the return?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week04/10a-compliant-grasp.ipynb) | R08, R11, R12 | [File](Week04/10a-compliant-grasp.ipynb) · [Credits](../credits/10a.txt) | [Compliance and Force Control for Computer Controlled Manipulators](https://doi.org/10.1109/TSMC.1981.4308708)
10B | [Can the jaws squeeze harder without lifting faster?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week04/10b-hybrid-lift.ipynb) | R08 | [File](Week04/10b-hybrid-lift.ipynb) · [Credits](../credits/10b.txt) | [Hybrid Position/Force Control of Manipulators](https://doi.org/10.1115/1.3139652)
10C | [Can a balancing robot lift on target?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week04/10c-free-grasp.ipynb) | R08 | [File](Week04/10c-free-grasp.ipynb) · [Credits](../credits/10c.txt) | —
10D | [Can the gripper put the carton down and leave?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week04/10d-grasp-place.ipynb) | R07, R08 | [File](Week04/10d-grasp-place.ipynb) · [Credits](../credits/10d.txt) | —
10E | [Is the package inside and supported?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week04/10e-household-stow.ipynb) | R07 | [File](Week04/10e-household-stow.ipynb) · [Credits](../credits/10e.txt) | —
10F | [Can an empty gripper pass the lift check?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week04/10f-empty-gripper.ipynb) | R08 | [File](Week04/10f-empty-gripper.ipynb) · [Credits](../credits/10f.txt) | —
10G | [Which tactile readings justify a lift?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week04/10g-verify-grasp.ipynb) | R08 | [File](Week04/10g-verify-grasp.ipynb) · [Credits](../credits/10g.txt) | —
10H | [When can a glass turn in the grip and stand on its own?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week04/10h-glass-pivot.ipynb) | R07 | [File](Week04/10h-glass-pivot.ipynb) · [Credits](../credits/10h.txt) | —
10I | [Which side of the carton carries the load?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week04/10i-estimate-load.ipynb) | R08 | [File](Week04/10i-estimate-load.ipynb) · [Credits](../credits/10i.txt) | —
10J | [How far can each base carry and release the same carton?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week04/10j-paired-transfer.ipynb) | R07, R08 | [File](Week04/10j-paired-transfer.ipynb) · [Credits](../credits/10j.txt) | —

## Week 4 · Class 11 · Transport when the payload changes

Lab | Experiment in Colab | Model | Notebook and credits | Principal reading
---|---|---|---|---
11A | [Can a gripper feel a load move before braking?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week04/11a-history-adaptation.ipynb) | R08, R18-G1Z | [File](Week04/11a-history-adaptation.ipynb) · [Credits](../credits/11a.txt) | [RMA: Rapid Motor Adaptation for Legged Robots](https://www.roboticsproceedings.org/rss17/p011.html)
11B | [How far should a loaded robot take to stop?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week04/11b-disturbance-braking.ipynb) | R08, R13-G1Z, R18-G1Z | [File](Week04/11b-disturbance-braking.ipynb) · [Credits](../credits/11b.txt) | [ADAPT: Analytical Disturbance-Aware Policy Training for Humanoid Locomotion](https://arxiv.org/abs/2606.16542)
11C | [Can the load follow a straight path while the ball overshoots?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week04/11c-free-carry.ipynb) | R08 | [File](Week04/11c-free-carry.ipynb) · [Credits](../credits/11c.txt) | —
11D | [Where does the carton land when the payload moves?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week04/11d-moving-load.ipynb) | R08 | [File](Week04/11d-moving-load.ipynb) · [Credits](../credits/11d.txt) | —
11E | [Can the ball stop inside the delivery lane?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week04/11e-ball-braking.ipynb) | R08 | [File](Week04/11e-ball-braking.ipynb) · [Credits](../credits/11e.txt) | —
11F | [Can the grasp survive a false reading while braking?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week04/11f-grasp-in-motion.ipynb) | R08 | [File](Week04/11f-grasp-in-motion.ipynb) · [Credits](../credits/11f.txt) | —
11G | [Can the wrist keep the carton level through braking?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week04/11g-level-carry.ipynb) | R08 | [File](Week04/11g-level-carry.ipynb) · [Credits](../credits/11g.txt) | —

## Week 4 · Class 12 · Humanoid robots and applications

Lab | Experiment in Colab | Model | Notebook and credits | Principal reading
---|---|---|---|---
12A | [Which heights can four different wrists reach?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week04/12a-comparing-reach.ipynb) | R08, R18-G1Z, G1, OLI | [File](Week04/12a-comparing-reach.ipynb) · [Credits](../credits/12a.txt) | —
12B | [Which point must reach the worktop?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week04/12b-carton-registration.ipynb) | R08, R18-G1Z, G1, OLI | [File](Week04/12b-carton-registration.ipynb) · [Credits](../credits/12b.txt) | —
12C | [Can the same carton path fit eight different robots?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week04/12c-shared-transfer-path.ipynb) | R07, R08, R11, R12, R18-G1Z, R16-G1Z, G1, OLI | [File](Week04/12c-shared-transfer-path.ipynb) · [Credits](../credits/12c.txt) | —

## Week 5 · Class 13 · Humanoid policies, datasets and evaluation

Lab | Experiment in Colab | Model | Notebook and credits | Principal reading
---|---|---|---|---
13A | [Can motion alone tell us how hard to grip?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week05/13a-dataset-review.ipynb) | R11, G1 | [File](Week05/13a-dataset-review.ipynb) · [Credits](../credits/13a.txt) | —
13B | [Can the recorded actions teach a new grasp?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week05/13b-observations-actions.ipynb) | R07 | [File](Week05/13b-observations-actions.ipynb) · [Credits](../credits/13b.txt) | —

## Week 5 · Class 15 · When must the robot step?

Lab | Experiment in Colab | Model | Notebook and credits | Principal reading
---|---|---|---|---
15A | [Can a reachable target still require a step?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week05/15a-capture-step.ipynb) | R16-G1Z, R14-G1Z, R15-G1Z, R19-G1Z, R17-G1Z | [File](Week05/15a-capture-step.ipynb) · [Credits](../credits/15a.txt) | [Capture Point: A Step toward Humanoid Push Recovery](https://doi.org/10.1109/ICHR.2006.321385)
15B | [How can a walking policy respond to a force it never measures?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week05/15b-force-aware-reach.ipynb) | G1, R16-G1Z | [File](Week05/15b-force-aware-reach.ipynb) · [Credits](../credits/15b.txt) | [FALCON: Learning Force-Adaptive Humanoid Loco-Manipulation](https://proceedings.mlr.press/v331/zhang26a.html)
15C | [When should the step begin?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week05/15c-trigger-a-step.ipynb) | R16-G1Z, R14-G1Z | [File](Week05/15c-trigger-a-step.ipynb) · [Credits](../credits/15c.txt) | —
15D | [Can the wrist carry a carton through a push during walking?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week05/15d-carry-while-walking.ipynb) | G1, R16-G1Z | [File](Week05/15d-carry-while-walking.ipynb) · [Credits](../credits/15d.txt) | —

## Week 6 · Class 16 · When the object pushes back

Lab | Experiment in Colab | Model | Notebook and credits | Principal reading
---|---|---|---|---
16A | [When does wrist feedback help?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week06/16a-reactive-wrist.ipynb) | G1, R16-G1Z | [File](Week06/16a-reactive-wrist.ipynb) · [Credits](../credits/16a.txt) | [Learning Force-Reactive Humanoid Loco-Manipulation](https://arxiv.org/abs/2610.35862)
16B | [When should the hand let go?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week06/16b-object-prediction.ipynb) | R16-G1Z, G1 | [File](Week06/16b-object-prediction.ipynb) · [Credits](../credits/16b.txt) | [HAIC: Humanoid Agile Object Interaction Control via Dynamics-Aware World Model](https://www.roboticsproceedings.org/rss22/p013.html)
16C | [What changes when the tool and approach speed match?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week06/16c-align-the-tool.ipynb) | G1, R16-G1Z | [File](Week06/16c-align-the-tool.ipynb) · [Credits](../credits/16c.txt) | —
16D | [Can a carried carton push a slider gently?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week06/16d-push-a-physical-rail.ipynb) | G1, R16-G1Z | [File](Week06/16d-push-a-physical-rail.ipynb) · [Credits](../credits/16d.txt) | —
16E | [Can the hand slow down before impact and still stop the slider?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week06/16e-brake-before-contact.ipynb) | G1, R16-G1Z | [File](Week06/16e-brake-before-contact.ipynb) · [Credits](../credits/16e.txt) | —

## Week 6 · Class 17 · Learning to follow a human movement

Lab | Experiment in Colab | Model | Notebook and credits | Principal reading
---|---|---|---|---
17A | [Which mistakes did the teacher get to correct?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week06/17a-corrective-labels.ipynb) | G1 | [File](Week06/17a-corrective-labels.ipynb) · [Credits](../credits/17a.txt) | [A Reduction of Imitation Learning and Structured Prediction to No-Regret Online Learning](https://proceedings.mlr.press/v15/ross11a.html)
17B | [Which controller can finish a double turn?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week06/17b-motion-tracking.ipynb) | R11, G1 | [File](Week06/17b-motion-tracking.ipynb) · [Credits](../credits/17b.txt) | [SONIC: Supersizing motion tracking for natural humanoid whole-body control](https://doi.org/10.1126/scirobotics.aed4592)
17C | [Does the improvement survive another fit?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week06/17c-repeatable-imitation.ipynb) | G1 | [File](Week06/17c-repeatable-imitation.ipynb) · [Credits](../credits/17c.txt) | —
17D | [Which new movements expose a failure?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week06/17d-held-out-motion.ipynb) | R11, G1 | [File](Week06/17d-held-out-motion.ipynb) · [Credits](../credits/17d.txt) | —
17E | [Can a new fit recover after an unfamiliar push?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week06/17e-recover-after-a-push.ipynb) | G1 | [File](Week06/17e-recover-after-a-push.ipynb) · [Credits](../credits/17e.txt) | —
17F | [Do corrective labels change recovery from a push?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week06/17f-correction-and-recovery.ipynb) | G1 | [File](Week06/17f-correction-and-recovery.ipynb) · [Credits](../credits/17f.txt) | —
17G | [Can feedback rescue a long reach?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week06/17g-long-reach.ipynb) | G1 | [File](Week06/17g-long-reach.ipynb) · [Credits](../credits/17g.txt) | —

## Week 6 · Class 18 · Policy improvement and cross-embodiment generalization

Lab | Experiment in Colab | Model | Notebook and credits | Principal reading
---|---|---|---|---
18A | [Can one update improve recovery after a push?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week06/18a-ppo-recovery.ipynb) | G1 | [File](Week06/18a-ppo-recovery.ipynb) · [Credits](../credits/18a.txt) | [Proximal Policy Optimization Algorithms](https://arxiv.org/abs/1707.06347)
18B | [Should the policy know which body it controls?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week06/18b-body-transfer.ipynb) | G1, R08 | [File](Week06/18b-body-transfer.ipynb) · [Credits](../credits/18b.txt) | [X-WBC: A Cross-Embodiment Foundation Model for Humanoid Whole-Body Control](https://arxiv.org/abs/2609.15213)
18C | [Does reacting to a push improve recovery?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week06/18c-signed-disturbance.ipynb) | G1 | [File](Week06/18c-signed-disturbance.ipynb) · [Credits](../credits/18c.txt) | —
18D | [Can a frozen rail controller handle unfamiliar hands?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week06/18d-unseen-bodies.ipynb) | R08, R11, R12 | [File](Week06/18d-unseen-bodies.ipynb) · [Credits](../credits/18d.txt) | —
18E | [Can hand inertia stand in for a robot name?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week06/18e-identify-the-wrist-load.ipynb) | R08, R11, R12 | [File](Week06/18e-identify-the-wrist-load.ipynb) · [Credits](../credits/18e.txt) | —
18F | [Does changing the training sample change the verdict?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week06/18f-retest-the-hand.ipynb) | R12 | [File](Week06/18f-retest-the-hand.ipynb) · [Credits](../credits/18f.txt) | —
18G | [Does knowing when the rail brakes protect an unseen hand?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week06/18g-preview-the-brake.ipynb) | R12 | [File](Week06/18g-preview-the-brake.ipynb) · [Credits](../credits/18g.txt) | —

# Robots and source files

[Choose an experiment](notebooks/README.md) · [Read the lab credits](credits/)

Each row links a notebook to the original models that informed its design. A robot ID identifies a simulation configuration. It does not imply that a manufacturer offers the assembled robot. Each laboratory includes a credit file for its own software, data, modifications and terms.

## What changes between configurations?

- **Rolling balance.** Start with the reduced model in 02 · i. In 02 · ii, track the ball and the two phone locations. The original platform comes from [Wan et al.][paper] and the [MuJoCo][wan] and [Newton][newton] models. The course refits the head shell and models the two phones separately using the [asFinger geometry][builder] and [parameters][phone]. The phone mounted at the base of the spine moves with the body.
- **Arms and hands.** Separate the original [ProSoRo geometry][wan] from the [sensor study][sensor] and its [data][fem]. A simulated force reading alone does not reproduce a physical tactile sensor. The arm variants use [G1 shoulders and arms][unitree] with [Dex3-1][g1-hands], the [Galaxea gripper][lemo] or [Sharpa Wave][wave]. The Galaxea version couples the jaws. Setup rebuilds their contact geometry from [the URDF][lemo-urdf] and [original meshes][lemo-meshes] in the runtime.
- **Support and reach.** Compare rolling balance with the [R1 lift][r1], [G1-D lift][g1d], [TRON 2A feet][dasf], [TRON 2A wheel legs][wf] and [G1 legs][g1-hands]. The change of base affects both reachable height and which contacts support the load. A hybrid with G1 limbs is distinct from the complete [G1][g1] and [Oli EDU][oli].
- **Data and reuse.** The camera labs reconstruct selected views of [FreeMoCap Test Data](https://doi.org/10.6084/m9.figshare.24188454.v1) in the runtime. Keep those images and generated outputs private. Check the corresponding credits before reusing data or model assets. Source links describe provenance and do not grant additional rights.

The introductory models and 02B use chapter-specific XML. The other robot IDs identify the corresponding library designs. 02A studies an analytical contact patch.

## Class 02

| Lab | Experiment | Models | Upstream sources |
|---|---|---|---|
| [02 · i](notebooks/Week01/02-lean.ipynb) | Catch a lean | `R00` | Course XML |
| [02 · ii](notebooks/Week01/02-rollers.ipynb) | Track the two phones | `R01` | [asRoBallet][wan] · [Phones][phone] |
| [02A](notebooks/Week01/02a-limit-surface.ipynb) | Measure a friction wrench | — | Analytical model |
| [02B](notebooks/Week01/02b-asroballet.ipynb) | Balance, travel and turn | `R02` | [asRoBallet][wan] · [Phones][phone] |

## Class 03

| Lab | Experiment | Models | Upstream sources |
|---|---|---|---|
| [03A](notebooks/Week01/03a-wall-contact.ipynb) | Where did the clearance come from? | `R02` | [asRoBallet][wan] · [Phones][phone] |
| [03B](notebooks/Week01/03b-probe-and-route.ipynb) | When should the robot go around? | `R02` | [asRoBallet][wan] · [Phones][phone] |

## Class 04

| Lab | Experiment | Models | Upstream sources |
|---|---|---|---|
| [04A](notebooks/Week02/04a-two-camera.ipynb) | How far apart should the cameras be? | `R02` | [asRoBallet][wan] · [Phones][phone] |
| [04B](notebooks/Week02/04b-pose-visibility.ipynb) | Can a confident wrist estimate be wrong? | `R02` · `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [04C](notebooks/Week02/04c-phone-measurements.ipynb) | What can a phone tell us about a moving camera? | `R02` | [asRoBallet][wan] · [Phones][phone] |
| [04D](notebooks/Week02/04d-delayed-phone.ipynb) | Can an old phone reading steer a new reach? | `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [04E](notebooks/Week02/04e-match-the-clocks.ipynb) | Can camera geometry recover a missing timestamp? | `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |

## Class 05

| Lab | Experiment | Models | Upstream sources |
|---|---|---|---|
| [05A](notebooks/Week02/05a-motion-map.ipynb) | Which part of the reach should match? | `R03` · `R07` · `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [05B](notebooks/Week02/05b-contact-map.ipynb) | Does the gripper follow the board? | `R07` · `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [05C](notebooks/Week02/05c-clearance-and-lift.ipynb) | Can a clear path carry a real load? | `R07` · `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [05D](notebooks/Week02/05d-carton-transfer.ipynb) | Can the hand turn a carton and leave it standing? | `R07` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |

## Class 06

| Lab | Experiment | Models | Upstream sources |
|---|---|---|---|
| [06A](notebooks/Week02/06a-centroidal.ipynb) | Do the two arms cancel? | `R07` · `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [06B](notebooks/Week02/06b-constrained-aba.ipynb) | What changes when the clamp can turn? | `R07` · `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [06C](notebooks/Week02/06c-arm-cancellation.ipynb) | Can a second arm cancel the first? | `R07` · `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [06D](notebooks/Week02/06d-loaded-momentum.ipynb) | Whose momentum does the carton change? | `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |

## Class 07

| Lab | Experiment | Models | Upstream sources |
|---|---|---|---|
| [07A](notebooks/Week03/07a-wrench-cone.ipynb) | When does the wrist pad twist? | `R04` | [asRoBallet][wan] · [Phones][phone] |
| [07B](notebooks/Week03/07b-tactile-redistribution.ipynb) | Which supports can take the load? | `R04` · `R12` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [Wave][wave] |
| [07C](notebooks/Week03/07c-wrench-limits.ipynb) | How much twist can the fingers resist? | `R08` · `R11` · `R12` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] · [Wave][wave] |
| [07D](notebooks/Week03/07d-soft-structures.ipynb) | Which soft structure gives way first? | `R04` | [asRoBallet][wan] · [Phones][phone] |
| [07E](notebooks/Week03/07e-move-the-wrench-origin.ipynb) | How certain is the location of a touch? | `R04` | [asRoBallet][wan] · [Phones][phone] |

## Class 08

| Lab | Experiment | Models | Upstream sources |
|---|---|---|---|
| [08A](notebooks/Week03/08a-wrist-inertia.ipynb) | How heavy does the wrist feel? | `R07` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [08B](notebooks/Week03/08b-task-hierarchy.ipynb) | Which task gives way? | `R07` · `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [08C](notebooks/Week03/08c-room-reach.ipynb) | Can the hands and camera follow room targets? | `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [08D](notebooks/Week03/08d-priority-feedback.ipynb) | Can gaze and reach share a moving base? | `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [08E](notebooks/Week03/08e-carry-during-a-swing.ipynb) | Can one arm carry while the other swings? | `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |

## Class 09

| Lab | Experiment | Models | Upstream sources |
|---|---|---|---|
| [09A](notebooks/Week03/09a-deformation-wrench.ipynb) | Has the load left the hand? | `R02` · `R04` | [asRoBallet][wan] · [Phones][phone] |
| [09B](notebooks/Week03/09b-contact-belief.ipynb) | Is the hand still in contact? | `R04` · `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [09C](notebooks/Week03/09c-physical-calibration.ipynb) | Can a soft tool estimate its load? | `R04` | [asRoBallet][wan] · [Phones][phone] |
| [09D](notebooks/Week03/09d-optical-finger.ipynb) | Does an optical calibration travel to a new object? | `R04` | [asRoBallet][wan] · [Phones][phone] |
| [09E](notebooks/Week03/09e-prosoro-cylinder.ipynb) | How much can one anchor tell us? | `R04` | [asRoBallet][wan] · [Phones][phone] |
| [09F](notebooks/Week03/09f-optical-feedback.ipynb) | Can the camera regulate contact force? | `R04` | [asRoBallet][wan] · [Phones][phone] |
| [09G](notebooks/Week03/09g-contact-wrench.ipynb) | Where is the carton pressing and can the grip hold? | `R04` | [asRoBallet][wan] · [Phones][phone] |
| [09H](notebooks/Week03/09h-prosoro-dome.ipynb) | Can a pretrained soft sensor tell when it is wrong? | `R04` | [asRoBallet][wan] · [Phones][phone] |
| [09I](notebooks/Week03/09i-stale-contact.ipynb) | When should a delayed contact reading expire? | `R04` | [asRoBallet][wan] · [Phones][phone] |

## Class 10

| Lab | Experiment | Models | Upstream sources |
|---|---|---|---|
| [10A](notebooks/Week04/10a-compliant-grasp.ipynb) | Does a softer grip survive the return? | `R08` · `R11` · `R12` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] · [Wave][wave] |
| [10B](notebooks/Week04/10b-hybrid-lift.ipynb) | Can the jaws squeeze harder without lifting faster? | `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [10C](notebooks/Week04/10c-free-grasp.ipynb) | Can a balancing robot lift on target? | `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [10D](notebooks/Week04/10d-grasp-place.ipynb) | Can the gripper put the carton down and leave? | `R07` · `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [10E](notebooks/Week04/10e-household-stow.ipynb) | Is the package inside and supported? | `R07` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [10F](notebooks/Week04/10f-empty-gripper.ipynb) | Can an empty gripper pass the lift check? | `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [10G](notebooks/Week04/10g-verify-grasp.ipynb) | Which tactile readings justify a lift? | `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [10H](notebooks/Week04/10h-glass-pivot.ipynb) | When can a glass turn in the grip and stand on its own? | `R07` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [10I](notebooks/Week04/10i-estimate-load.ipynb) | Which side of the carton carries the load? | `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [10J](notebooks/Week04/10j-paired-transfer.ipynb) | How far can each base carry and release the same carton? | `R07` · `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |

## Class 11

| Lab | Experiment | Models | Upstream sources |
|---|---|---|---|
| [11A](notebooks/Week04/11a-history-adaptation.ipynb) | Can a gripper feel a load move before braking? | `R08` · `R18-G1Z` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] · [G1-D][g1d] |
| [11B](notebooks/Week04/11b-disturbance-braking.ipynb) | How far should a loaded robot take to stop? | `R08` · `R13-G1Z` · `R18-G1Z` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] · [G1-D][g1d] · [R1][r1] |
| [11C](notebooks/Week04/11c-free-carry.ipynb) | Can the load follow a straight path while the ball overshoots? | `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [11D](notebooks/Week04/11d-moving-load.ipynb) | Where does the carton land when the payload moves? | `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [11E](notebooks/Week04/11e-ball-braking.ipynb) | Can the ball stop inside the delivery lane? | `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [11F](notebooks/Week04/11f-grasp-in-motion.ipynb) | Can the grasp survive a false reading while braking? | `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [11G](notebooks/Week04/11g-level-carry.ipynb) | Can the wrist keep the carton level through braking? | `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |

## Class 12

| Lab | Experiment | Models | Upstream sources |
|---|---|---|---|
| [12A](notebooks/Week04/12a-comparing-reach.ipynb) | Which heights can four different wrists reach? | `R08` · `R18-G1Z` · `G1` · `OLI` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] · [G1-D][g1d] · [Oli][oli] |
| [12B](notebooks/Week04/12b-carton-registration.ipynb) | Which point must reach the worktop? | `R08` · `R18-G1Z` · `G1` · `OLI` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] · [G1-D][g1d] · [Oli][oli] |
| [12C](notebooks/Week04/12c-shared-transfer-path.ipynb) | Can the same carton path fit eight different robots? | `R07` · `R08` · `R11` · `R12` · `R18-G1Z` · `R16-G1Z` · `G1` · `OLI` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] · [Wave][wave] · [G1-D][g1d] · [Oli][oli] |

## Class 13

| Lab | Experiment | Models | Upstream sources |
|---|---|---|---|
| [13A](notebooks/Week05/13a-dataset-review.ipynb) | Can motion alone tell us how hard to grip? | `R11` · `G1` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] |
| [13B](notebooks/Week05/13b-observations-actions.ipynb) | Can the recorded actions teach a new grasp? | `R07` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |

## Class 15

| Lab | Experiment | Models | Upstream sources |
|---|---|---|---|
| [15A](notebooks/Week05/15a-capture-step.ipynb) | Can a reachable target still require a step? | `R16-G1Z` · `R14-G1Z` · `R15-G1Z` · `R19-G1Z` · `R17-G1Z` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] · [TRON feet][dasf] · [TRON wheels][wf] |
| [15B](notebooks/Week05/15b-force-aware-reach.ipynb) | How can a walking policy respond to a force it never measures? | `G1` · `R16-G1Z` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [15C](notebooks/Week05/15c-trigger-a-step.ipynb) | When should the step begin? | `R16-G1Z` · `R14-G1Z` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] · [TRON feet][dasf] |
| [15D](notebooks/Week05/15d-carry-while-walking.ipynb) | Can the wrist carry a carton through a push during walking? | `G1` · `R16-G1Z` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |

## Class 16

| Lab | Experiment | Models | Upstream sources |
|---|---|---|---|
| [16A](notebooks/Week06/16a-reactive-wrist.ipynb) | When does wrist feedback help? | `G1` · `R16-G1Z` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [16B](notebooks/Week06/16b-object-prediction.ipynb) | When should the hand let go? | `R16-G1Z` · `G1` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [16C](notebooks/Week06/16c-align-the-tool.ipynb) | What changes when the tool and approach speed match? | `G1` · `R16-G1Z` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [16D](notebooks/Week06/16d-push-a-physical-rail.ipynb) | Can a carried carton push a slider gently? | `G1` · `R16-G1Z` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [16E](notebooks/Week06/16e-brake-before-contact.ipynb) | Can the hand slow down before impact and still stop the slider? | `G1` · `R16-G1Z` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |

## Class 17

| Lab | Experiment | Models | Upstream sources |
|---|---|---|---|
| [17A](notebooks/Week06/17a-corrective-labels.ipynb) | Which mistakes did the teacher get to correct? | `G1` | [G1][unitree] |
| [17B](notebooks/Week06/17b-motion-tracking.ipynb) | Which controller can finish a double turn? | `R11` · `G1` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] |
| [17C](notebooks/Week06/17c-repeatable-imitation.ipynb) | Does the improvement survive another fit? | `G1` | [G1][unitree] |
| [17D](notebooks/Week06/17d-held-out-motion.ipynb) | Which new movements expose a failure? | `R11` · `G1` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] |
| [17E](notebooks/Week06/17e-recover-after-a-push.ipynb) | Can a new fit recover after an unfamiliar push? | `G1` | [G1][unitree] |
| [17F](notebooks/Week06/17f-correction-and-recovery.ipynb) | Do corrective labels change recovery from a push? | `G1` | [G1][unitree] |
| [17G](notebooks/Week06/17g-long-reach.ipynb) | Can feedback rescue a long reach? | `G1` | [G1][unitree] |

## Class 18

| Lab | Experiment | Models | Upstream sources |
|---|---|---|---|
| [18A](notebooks/Week06/18a-ppo-recovery.ipynb) | Can one update improve recovery after a push? | `G1` | [G1][unitree] |
| [18B](notebooks/Week06/18b-body-transfer.ipynb) | Should the policy know which body it controls? | `G1` · `R08` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] |
| [18C](notebooks/Week06/18c-signed-disturbance.ipynb) | Does reacting to a push improve recovery? | `G1` | [G1][unitree] |
| [18D](notebooks/Week06/18d-unseen-bodies.ipynb) | Can a frozen rail controller handle unfamiliar hands? | `R08` · `R11` · `R12` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] · [Wave][wave] |
| [18E](notebooks/Week06/18e-identify-the-wrist-load.ipynb) | Can hand inertia stand in for a robot name? | `R08` · `R11` · `R12` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [G1Z][lemo] · [Wave][wave] |
| [18F](notebooks/Week06/18f-retest-the-hand.ipynb) | Does changing the training sample change the verdict? | `R12` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [Wave][wave] |
| [18G](notebooks/Week06/18g-preview-the-brake.ipynb) | Does knowing when the rail brakes protect an unseen hand? | `R12` | [asRoBallet][wan] · [Phones][phone] · [G1][unitree] · [Wave][wave] |

[paper]: https://www.roboticsproceedings.org/rss22/p105.html
[wan]: https://github.com/asRoBallet/asRoBallet_mujoco/tree/b9830f6362d5331026db4787577030f4b00b87d2
[newton]: https://github.com/newton-physics/newton-assets/tree/f8fb7abcbeba2318814a74f3eeb02780ad7925d6/asroballet
[phone]: https://github.com/asEmbodiedAISyst/asFinger/blob/a6f194d2a6b56a87b9059595db68ee07299b475c/hardware/configs/iphone17pro_default.json
[builder]: https://github.com/asEmbodiedAISyst/asFinger/blob/a6f194d2a6b56a87b9059595db68ee07299b475c/src/asfinger/build.py
[sensor]: https://doi.org/10.1002/aisy.202500444
[fem]: https://huggingface.co/datasets/prosoro/prosoro-100k/tree/335a6321ad69d158a727c015ea5967c507c689b8
[unitree]: https://github.com/google-deepmind/mujoco_menagerie/tree/1b86ece576591213e2b666ebf59508454200ca97/unitree_g1
[g1-hands]: https://github.com/google-deepmind/mujoco_menagerie/blob/1b86ece576591213e2b666ebf59508454200ca97/unitree_g1/g1_with_hands.xml
[lemo]: https://github.com/userguide-galaxea/robot_descriptions/tree/a19269bcff8c7924dbdf205184f2934f835d60b8/lemo_description
[lemo-urdf]: https://github.com/userguide-galaxea/robot_descriptions/blob/a19269bcff8c7924dbdf205184f2934f835d60b8/lemo_description/urdf/LEMO.urdf
[lemo-meshes]: https://github.com/userguide-galaxea/robot_descriptions/tree/a19269bcff8c7924dbdf205184f2934f835d60b8/lemo_description/meshes
[wave]: https://github.com/google-deepmind/mujoco_menagerie/tree/0b8773ab17a2472e819ac366cd9f73d4df352435/sharpa_wave
[r1]: https://huggingface.co/datasets/behavior-1k/zipped-datasets/blob/9f0d57d465726976ed98138d3f8b8ca3e2186775/omnigibson-robot-assets-3.8.2.zip
[g1d]: https://github.com/unitreerobotics/unitree_ros/tree/aba18f45d1bc4398b9e78293c63f4e2e6c520b71/robots/g1_d_description
[dasf]: https://github.com/limxdynamics/tron2-robot-description/tree/a99cc68640173393c071702f221cda12d7227d94/tron2a/DASF_TRON2A
[wf]: https://github.com/limxdynamics/tron2-robot-description/tree/a99cc68640173393c071702f221cda12d7227d94/tron2a/WF_TRON2A
[g1]: https://github.com/google-deepmind/mujoco_menagerie/blob/1b86ece576591213e2b666ebf59508454200ca97/unitree_g1/scene_with_hands.xml
[oli]: https://github.com/limxdynamics/humanoid-description/blob/80fbd2d650c43c38916979c2a6eab7a4c79e38de/HU_D04_description/xml/HU_D04_01.xml

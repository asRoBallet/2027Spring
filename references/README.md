# Reading list

[Humanoid Robotics with asRoBallet](../SYLLABUS.md) · [BibTeX file](references.bib) · [Notebook index](../notebooks/README.md)

Entries 1–28 pair each paper with a teaching experiment. Use the lab link to inspect its setup and compare its assumptions with the original work. Entries 29–68 provide background for the same classes.

The reference numbers match the [textbook](https://courses.asimplemagic.com/asRoBallet/#doc-references). Titles open the original sources. Import the BibTeX file for complete author lists.

## Week 1 · Class 02

[Balancing on a rolling sphere](https://courses.asimplemagic.com/asRoBallet/#doc-chapter)

- **Lab [02A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-02a)** · [1] Goyal et al. (1991). [Planar sliding with dry friction Part 1. Limit surface and moment function](https://doi.org/10.1016/0043-1648%2891%2990104-3). Wear. `c02a`
- **Lab [02B](https://courses.asimplemagic.com/asRoBallet/#doc-lab-02b)** · [2] Wan et al. (2026). [asRoBallet: Closing the Sim2Real Gap via Friction-Aware Reinforcement Learning for Underactuated Spherical Dynamics](https://www.roboticsproceedings.org/rss22/p105.html). Robotics: Science and Systems XXII. `c02b`

**Further reading**

- [29] Featherstone (2008). [Rigid Body Dynamics Algorithms](https://doi.org/10.1007/978-1-4899-7560-7). Springer. `featherstone2008`
- [30] Featherstone (2010). [A Beginner's Guide to 6-D Vectors (Part 1)](https://doi.org/10.1109/MRA.2010.937853). IEEE Robotics & Automation Magazine. `featherstone2010`
- [31] Nagarajan et al. (2009). [State transition, balancing, station keeping, and yaw control for a dynamically stable single spherical wheel mobile robot](https://doi.org/10.1109/ROBOT.2009.5152681). 2009 IEEE International Conference on Robotics and Automation. `nagarajan2009`

## Week 1 · Class 03

[Contact-implicit planning and interactive navigation](https://courses.asimplemagic.com/asRoBallet/#doc-contact-navigation)

- **Lab [03A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-03a)** · [3] Liu et al. (2025). [Wallbounce: Push Wall to Navigate with Contact-Implicit MPC](https://doi.org/10.1109/ICRA55743.2025.11127229). 2025 IEEE International Conference on Robotics and Automation (ICRA). `c03a`
- **Lab [03B](https://courses.asimplemagic.com/asRoBallet/#doc-lab-03b)** · [4] Dai et al. (2026). [Interactive Navigation With Adaptive Non-Prehensile Mobile Manipulation](https://doi.org/10.1109/LRA.2025.3636004). IEEE Robotics and Automation Letters. `c03b`

**Further reading**

- [32] Posa et al. (2014). [A direct method for trajectory optimization of rigid bodies through contact](https://doi.org/10.1177/0278364913506757). The International Journal of Robotics Research. `posa2014`
- [33] Yu et al. (2016). [More than a million ways to be pushed. A high-fidelity experimental dataset of planar pushing](https://doi.org/10.1109/IROS.2016.7758091). 2016 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS). `yu2016`
- [34] Le Lidec et al. (2024). [Contact Models in Robotics: A Comparative Analysis](https://doi.org/10.1109/TRO.2024.3434208). IEEE Transactions on Robotics. `lelidec2024`

## Week 2 · Class 04

[Measuring motion with two cameras](https://courses.asimplemagic.com/asRoBallet/#doc-class-04)

- **Lab [04A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-04a)** · [5] Uhlrich et al. (2023). [OpenCap: Human movement dynamics from smartphone videos](https://doi.org/10.1371/journal.pcbi.1011462). PLOS Computational Biology. `c04a`
- **Lab [04B](https://courses.asimplemagic.com/asRoBallet/#doc-lab-04b)** · [6] Bazarevsky et al. (2020). [BlazePose: On-device Real-time Body Pose tracking](https://arxiv.org/abs/2006.10204). arXiv preprint 2006.10204, CVPR Workshop on Computer Vision for Augmented and Virtual Reality. `c04b`

**Further reading**

- [35] Zhang (2000). [A flexible new technique for camera calibration](https://doi.org/10.1109/34.888718). IEEE Transactions on Pattern Analysis and Machine Intelligence. `zhang2000`
- [36] Hartley & Zisserman (2004). [Multiple View Geometry in Computer Vision](https://doi.org/10.1017/CBO9780511811685). Cambridge University Press, second edition. `hartley2004`
- [37] Matthis et al. (2026). [FreeMoCap: A free, open source markerless motion capture system](https://doi.org/10.5281/zenodo.7233713). Zenodo, computer software. `matthis2026`

## Week 2 · Class 05

[Retargeting a reach without losing contact](https://courses.asimplemagic.com/asRoBallet/#doc-class-05)

- **Lab [05A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-05a)** · [7] Araújo et al. (2026). [Retargeting Matters: General Motion Retargeting for Humanoid Motion Tracking](https://doi.org/10.1109/ICRA57385.2026.11697263). 2026 IEEE International Conference on Robotics and Automation (ICRA). `c05a`
- **Lab [05B](https://courses.asimplemagic.com/asRoBallet/#doc-lab-05b)** · [8] Yang et al. (2026). [OmniRetarget: Interaction-Preserving Data Generation for Humanoid Whole-Body Loco-Manipulation and Scene Interaction](https://doi.org/10.1109/ICRA57385.2026.11696487). 2026 IEEE International Conference on Robotics and Automation (ICRA). `c05b`

**Further reading**

- [38] Wampler (1986). [Manipulator Inverse Kinematic Solutions Based on Vector Formulations and Damped Least-Squares Methods](https://doi.org/10.1109/TSMC.1986.289285). IEEE Transactions on Systems, Man, and Cybernetics. `wampler1986`
- [39] Zakka (2026). [Mink: Python inverse kinematics based on MuJoCo](https://github.com/kevinzakka/mink). Computer software, version 1.5.0. `zakka2026`
- [40] Jeong et al. (2025). [CoRe: A Hybrid Approach of Contact-Aware Optimization and Learning for Humanoid Robot Motions](https://doi.org/10.1109/Humanoids65713.2025.11203055). 2025 IEEE-RAS 24th International Conference on Humanoid Robots (Humanoids). `jeong2025`

## Week 2 · Class 06

[Momentum and support reactions](https://courses.asimplemagic.com/asRoBallet/#doc-class-06)

- **Lab [06A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-06a)** · [9] Orin et al. (2013). [Centroidal dynamics of a humanoid robot](https://doi.org/10.1007/s10514-013-9341-4). Autonomous Robots. `c06a`
- **Lab [06B](https://courses.asimplemagic.com/asRoBallet/#doc-lab-06b)** · [10] Sathya & Carpentier (2025). [Constrained Articulated Body Dynamics Algorithms](https://doi.org/10.1109/TRO.2024.3502515). IEEE Transactions on Robotics. `c06b`

**Further reading**

- [41] Featherstone (1983). [The Calculation of Robot Dynamics Using Articulated-Body Inertias](https://doi.org/10.1177/027836498300200102). The International Journal of Robotics Research. `featherstone1983`
- [42] Rotella et al. (2015). [Humanoid momentum estimation using sensed contact wrenches](https://doi.org/10.1109/Humanoids.2015.7363417). 2015 IEEE-RAS 15th International Conference on Humanoid Robots (Humanoids). `rotella2015`

## Week 3 · Class 07

[Will the patch hold?](https://courses.asimplemagic.com/asRoBallet/#doc-class-07)

- **Lab [07A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-07a)** · [11] Caron et al. (2015). [Stability of surface contacts for humanoid robots: Closed-form formulae of the Contact Wrench Cone for rectangular support areas](https://doi.org/10.1109/ICRA.2015.7139910). 2015 IEEE International Conference on Robotics and Automation (ICRA). `c07a`
- **Lab [07B](https://courses.asimplemagic.com/asRoBallet/#doc-lab-07b)** · [12] Murooka et al. (2024). [Whole-Body Multi-Contact Motion Control for Humanoid Robots Based on Distributed Tactile Sensors](https://doi.org/10.1109/LRA.2024.3475052). IEEE Robotics and Automation Letters. `c07b`

**Further reading**

- [43] Bicchi et al. (1993). [Contact Sensing from Force Measurements](https://doi.org/10.1177/027836499301200304). The International Journal of Robotics Research. `bicchi1993`
- [44] Caron et al. (2017). [ZMP Support Areas for Multicontact Mobility Under Frictional Constraints](https://doi.org/10.1109/TRO.2016.2623338). IEEE Transactions on Robotics. `caron2017`

## Week 3 · Class 08

[Which task gives way?](https://courses.asimplemagic.com/asRoBallet/#doc-class-08)

- **Lab [08A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-08a)** · [13] Khatib (1987). [A unified approach for motion and force control of robot manipulators: The operational space formulation](https://doi.org/10.1109/JRA.1987.1087068). IEEE Journal on Robotics and Automation. `c08a`
- **Lab [08B](https://courses.asimplemagic.com/asRoBallet/#doc-lab-08b)** · [14] Hoffman et al. (2025). [The Open Stack of Tasks Library: OpenSoT: A Software Dedicated to Hierarchical Whole-Body Control of Robots Subject to Constraints](https://doi.org/10.1109/MRA.2024.3487395). IEEE Robotics & Automation Magazine. `c08b`

**Further reading**

- [45] Escande et al. (2014). [Hierarchical quadratic programming: Fast online humanoid-robot motion generation](https://doi.org/10.1177/0278364914521306). The International Journal of Robotics Research. `escande2014`
- [46] Mastalli et al. (2020). [Crocoddyl: An Efficient and Versatile Framework for Multi-Contact Optimal Control](https://doi.org/10.1109/ICRA40945.2020.9196673). 2020 IEEE International Conference on Robotics and Automation (ICRA). `mastalli2020`
- [47] Jallet et al. (2025). [ProxDDP: Proximal Constrained Trajectory Optimization](https://doi.org/10.1109/TRO.2025.3554437). IEEE Transactions on Robotics. `jallet2025`

## Week 3 · Class 09

[Is it still there?](https://courses.asimplemagic.com/asRoBallet/#doc-class-09)

- **Lab [09A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-09a)** · [15] Han et al. (2025). [Anchoring Morphological Representations Unlocks Latent Proprioception in Soft Robots](https://doi.org/10.1002/aisy.202500444). Advanced Intelligent Systems. `c09a`
- **Lab [09B](https://courses.asimplemagic.com/asRoBallet/#doc-lab-09b)** · [16] Maravgakis et al. (2023). [Probabilistic Contact State Estimation for Legged Robots using Inertial Information](https://doi.org/10.1109/ICRA48891.2023.10161485). 2023 IEEE International Conference on Robotics and Automation (ICRA). `c09b`

**Further reading**

- [48] Kálmán (1960). [A New Approach to Linear Filtering and Prediction Problems](https://doi.org/10.1115/1.3662552). Journal of Basic Engineering. `kalman1960`
- [49] Yuan et al. (2017). [GelSight: High-Resolution Robot Tactile Sensors for Estimating Geometry and Force](https://doi.org/10.3390/s17122762). Sensors. `yuan2017`
- [50] Lin et al. (2022). [Legged Robot State Estimation using Invariant Kalman Filtering and Learned Contact Events](https://proceedings.mlr.press/v164/lin22b.html). Proceedings of the 5th Conference on Robot Learning, PMLR 164. `lin2022`

## Week 4 · Class 10

[Who carries the weight?](https://courses.asimplemagic.com/asRoBallet/#doc-class-10)

- **Lab [10A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-10a)** · [17] Mason (1981). [Compliance and Force Control for Computer Controlled Manipulators](https://doi.org/10.1109/TSMC.1981.4308708). IEEE Transactions on Systems, Man, and Cybernetics. `c10a`
- **Lab [10B](https://courses.asimplemagic.com/asRoBallet/#doc-lab-10b)** · [18] Raibert & Craig (1981). [Hybrid Position/Force Control of Manipulators](https://doi.org/10.1115/1.3139652). Journal of Dynamic Systems, Measurement, and Control. `c10b`

**Further reading**

- [51] Hogan (1985). [Impedance Control: An Approach to Manipulation: Part I—Theory](https://doi.org/10.1115/1.3140702). Journal of Dynamic Systems, Measurement, and Control. `hogan1985`
- [52] Bicchi & Kumar (2000). [Robotic grasping and contact: a review](https://doi.org/10.1109/ROBOT.2000.844081). 2000 IEEE International Conference on Robotics and Automation (ICRA). `bicchi2000`
- [53] Boonstra et al. (2024). [Learning to estimate incipient slip with tactile sensing to gently grasp objects](https://doi.org/10.1109/ICRA57147.2024.10611517). 2024 IEEE International Conference on Robotics and Automation (ICRA). `boonstra2024`

## Week 4 · Class 11

[How soon must the grip change?](https://courses.asimplemagic.com/asRoBallet/#doc-class-11)

- **Lab [11A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-11a)** · [19] Kumar et al. (2021). [RMA: Rapid Motor Adaptation for Legged Robots](https://www.roboticsproceedings.org/rss17/p011.html). Robotics: Science and Systems XVII. `c11a`
- **Lab [11B](https://courses.asimplemagic.com/asRoBallet/#doc-lab-11b)** · [20] Lyu et al. (2026). [ADAPT: Analytical Disturbance-Aware Policy Training for Humanoid Locomotion](https://arxiv.org/abs/2606.16542). arXiv preprint 2606.16542, accepted at the 2026 Conference on Robot Learning. `c11b`

**Further reading**

- [54] Slotine & Li (1987). [On the Adaptive Control of Robot Manipulators](https://doi.org/10.1177/027836498700600303). The International Journal of Robotics Research. `slotine1987`
- [55] Haddadin et al. (2017). [Robot Collisions: A Survey on Detection, Isolation, and Identification](https://doi.org/10.1109/TRO.2017.2723903). IEEE Transactions on Robotics. `haddadin2017`
- [56] Pankert & Hutter (2020). [Perceptive Model Predictive Control for Continuous Mobile Manipulation](https://doi.org/10.1109/LRA.2020.3010721). IEEE Robotics and Automation Letters. `pankert2020`

## Week 5 · Class 15

[When must the robot step?](https://courses.asimplemagic.com/asRoBallet/#doc-class-15)

- **Lab [15A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-15a)** · [21] Pratt et al. (2006). [Capture Point: A Step toward Humanoid Push Recovery](https://doi.org/10.1109/ICHR.2006.321385). 2006 6th IEEE-RAS International Conference on Humanoid Robots. `c15a`
- **Lab [15B](https://courses.asimplemagic.com/asRoBallet/#doc-lab-15b)** · [22] Zhang et al. (2026). [FALCON: Learning Force-Adaptive Humanoid Loco-Manipulation](https://proceedings.mlr.press/v331/zhang26a.html). Proceedings of the 8th Annual Learning for Dynamics and Control Conference, PMLR 331. `c15b`

**Further reading**

- [57] Kajita et al. (2001). [The 3D linear inverted pendulum mode: a simple modeling for a biped walking pattern generation](https://doi.org/10.1109/IROS.2001.973365). 2001 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS). `kajita2001`
- [58] Koolen et al. (2012). [Capturability-based analysis and control of legged locomotion, Part 1: Theory and application to three simple gait models](https://doi.org/10.1177/0278364912452673). The International Journal of Robotics Research. `koolen2012`
- [59] Duburcq et al. (2022). [Reactive Stepping for Humanoid Robots using Reinforcement Learning: Application to Standing Push Recovery on the Exoskeleton Atalante](https://doi.org/10.1109/IROS47612.2022.9982234). 2022 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS). `duburcq2022`

## Week 6 · Class 16

[When the object pushes back](https://courses.asimplemagic.com/asRoBallet/#doc-class-16)

- **Lab [16A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-16a)** · [23] Li et al. (2026). [Learning Force-Reactive Humanoid Loco-Manipulation](https://arxiv.org/abs/2610.35862). arXiv preprint 2610.35862. `c16a`
- **Lab [16B](https://courses.asimplemagic.com/asRoBallet/#doc-lab-16b)** · [24] Li et al. (2026). [HAIC: Humanoid Agile Object Interaction Control via Dynamics-Aware World Model](https://www.roboticsproceedings.org/rss22/p013.html). Robotics: Science and Systems XXII. `c16b`

**Further reading**

- [60] Schneider & Cannon (1992). [Object impedance control for cooperative manipulation: theory and experimental results](https://doi.org/10.1109/70.143355). IEEE Transactions on Robotics and Automation. `schneider1992`
- [61] Minniti et al. (2021). [Model Predictive Robot-Environment Interaction Control for Mobile Manipulation Tasks](https://doi.org/10.1109/ICRA48506.2021.9562066). 2021 IEEE International Conference on Robotics and Automation (ICRA). `minniti2021`
- [62] Dao et al. (2024). [Sim-to-Real Learning for Humanoid Box Loco-Manipulation](https://doi.org/10.1109/ICRA57147.2024.10610977). 2024 IEEE International Conference on Robotics and Automation (ICRA). `dao2024`

## Week 6 · Class 17

[Learning to follow a human movement](https://courses.asimplemagic.com/asRoBallet/#doc-class-17)

- **Lab [17A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-17a)** · [25] Ross et al. (2011). [A Reduction of Imitation Learning and Structured Prediction to No-Regret Online Learning](https://proceedings.mlr.press/v15/ross11a.html). Proceedings of the Fourteenth International Conference on Artificial Intelligence and Statistics, PMLR 15. `c17a`
- **Lab [17B](https://courses.asimplemagic.com/asRoBallet/#doc-lab-17b)** · [26] Luo et al. (2026). [SONIC: Supersizing motion tracking for natural humanoid whole-body control](https://doi.org/10.1126/scirobotics.aed4592). Science Robotics. `c17b`

**Further reading**

- [63] Ross & Bagnell (2010). [Efficient Reductions for Imitation Learning](https://proceedings.mlr.press/v9/ross10a.html). Proceedings of the Thirteenth International Conference on Artificial Intelligence and Statistics, PMLR 9. `ross2010`
- [64] Peng et al. (2018). [DeepMimic: Example-Guided Deep Reinforcement Learning of Physics-Based Character Skills](https://doi.org/10.1145/3197517.3201311). ACM Transactions on Graphics. `peng2018`
- [65] He et al. (2025). [ASAP: Aligning Simulation and Real-World Physics for Learning Agile Humanoid Whole-Body Skills](https://www.roboticsproceedings.org/rss21/p066.html). Robotics: Science and Systems XXI. `he2025`

## Week 6 · Class 18

[Policy improvement across bodies](https://courses.asimplemagic.com/asRoBallet/#doc-class-18)

- **Lab [18A](https://courses.asimplemagic.com/asRoBallet/#doc-lab-18a)** · [27] Schulman et al. (2017). [Proximal Policy Optimization Algorithms](https://arxiv.org/abs/1707.06347). arXiv preprint 1707.06347. `c18a`
- **Lab [18B](https://courses.asimplemagic.com/asRoBallet/#doc-lab-18b)** · [28] Zhang et al. (2026). [X-WBC: A Cross-Embodiment Foundation Model for Humanoid Whole-Body Control](https://arxiv.org/abs/2609.15213). arXiv preprint 2609.15213, accepted at the 2026 Conference on Robot Learning. `c18b`

**Further reading**

- [66] Schulman et al. (2016). [High-Dimensional Continuous Control Using Generalized Advantage Estimation](https://arxiv.org/abs/1506.02438). 4th International Conference on Learning Representations (ICLR). arXiv 1506.02438 `schulman2016`
- [67] Yang et al. (2025). [Multi-Loco: Unifying Multi-Embodiment Legged Locomotion via Reinforcement Learning Augmented Diffusion](https://proceedings.mlr.press/v305/yang25a.html). Proceedings of the 9th Conference on Robot Learning, PMLR 305. `yang2025`
- [68] Feng et al. (2026). [Knowledge Diversion for Efficient Morphology Control and Policy Transfer](https://proceedings.mlr.press/v306/feng26n.html). Proceedings of the 43rd International Conference on Machine Learning, PMLR 306. `feng2026`

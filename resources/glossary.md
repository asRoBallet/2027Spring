# Glossary · Humanoid Robotics with asRoBallet

**Spring 2027** · [Formula sheet](formula-sheet.pdf) · [Notation guide](notation.pdf)

The class links lead to the interactive textbook. Each entry names a quantity or operation and a check you can apply to a lab.

## Mechanisms, rolling and contact

[Class 01](https://courses.asimplemagic.com/asRoBallet/#doc-class-01) · [Class 02](https://courses.asimplemagic.com/asRoBallet/#doc-chapter) · [Class 03](https://courses.asimplemagic.com/asRoBallet/#doc-contact-navigation)

| Term | Meaning in a lab |
|---|---|
| Configuration | A set of coordinates that specifies a robot's pose. Record the base pose as well as the joint angles when the base moves. |
| Constraint | A condition that restricts possible configurations, motions or forces. A rigid link fixes the distance between its ends. |
| Underactuation | The motors cannot directly command every independent direction of motion. On a ball, the same motor torque acts in opposite directions on the trunk and the ball. |
| Rolling without slip | The two material points instantaneously in contact have equal tangential velocities. The ball centre can still move across the floor. |
| Friction limit surface | The boundary of the force and moment combinations a contact patch can transmit through friction. Sliding and spinning use the same contact patch. |
| Unilateral contact | A nonadhesive surface can push in the normal direction. As the gap opens, the normal reaction vanishes in the ideal rigid model. |
| Contact-implicit planning | A planner that can select contacts while solving for motion and forces. A replay with a prescribed contact sequence demonstrates a different capability. |
| Impulse | The integral of force over time, in newton seconds. To explain momentum change, add signed external impulses in common axes. |

## Perception and retargeting

[Class 04](https://courses.asimplemagic.com/asRoBallet/#doc-class-04) · [Class 05](https://courses.asimplemagic.com/asRoBallet/#doc-class-05)

| Term | Meaning in a lab |
|---|---|
| Intrinsics | Camera parameters that map normalized image coordinates to pixels. These include focal length in pixels and the principal point. |
| Extrinsics | The rotation and translation relating the camera frame to another frame. Check which direction the transform maps. |
| Optical depth | A point's coordinate along the camera's optical axis. A single image of a point determines a ray of possible depths. |
| Triangulation | Estimating a 3D point from calibrated viewing rays. Nearly parallel rays or observations from different instants can give poor depth estimates. |
| Retargeting | Choosing which features of a motion to preserve on a different body. Check where contacts occur as well as where joints move. |
| Inverse kinematics | Finding a configuration that meets a geometric target. Joint limits, support and actuator capacity require explicit checks. |
| Residual | The discrepancy left after making a prediction or fitting a model. State the order of subtraction and the unit before interpreting its sign. |

## Motion, force and sensing

[Class 06](https://courses.asimplemagic.com/asRoBallet/#doc-class-06) · [Class 07](https://courses.asimplemagic.com/asRoBallet/#doc-class-07) · [Class 08](https://courses.asimplemagic.com/asRoBallet/#doc-class-08) · [Class 09](https://courses.asimplemagic.com/asRoBallet/#doc-class-09)

| Term | Meaning in a lab |
|---|---|
| Twist | Angular velocity followed by the linear velocity of a specified point. Moving that point changes the linear part for a rotating body. |
| Wrench | Moment about a specified point followed by force. Name the body receiving the wrench, the point and the axes. |
| Jacobian | A local map from generalized velocity to task velocity. Its transpose maps a compatible task wrench back to generalized force. |
| Power pairing | The dot product of wrench and twist at a common point in common axes. It gives the rate of mechanical work. |
| Centre of pressure | The location of the resultant normal load on a plane. Report it only while the total normal load is positive. |
| Friction cone | The range of contact forces allowed by a nonnegative normal load and a bound on tangential force. Check each contributing contact. |
| Task priority | A rule for deciding which task may give up accuracy under competing demands. A finite weight alone can allow a tradeoff. |
| Observation | Information available to an estimator or controller at a particular time. A stored image can still show a contact after it has ended. |

## Manipulation and locomotion

[Class 10](https://courses.asimplemagic.com/asRoBallet/#doc-class-10) · [Class 11](https://courses.asimplemagic.com/asRoBallet/#doc-class-11) · [Class 12](https://courses.asimplemagic.com/asRoBallet/#doc-class-12) · [Class 15](https://courses.asimplemagic.com/asRoBallet/#doc-class-15) · [Class 16](https://courses.asimplemagic.com/asRoBallet/#doc-class-16)

| Term | Meaning in a lab |
|---|---|
| Internal force | A combination of contact forces that creates zero net object wrench. Opposing fingers can squeeze a block while the bench carries its entire weight. |
| Load transfer | A change in how several supports share the load. Track the bench, both fingers and object acceleration over the same time interval. |
| Compliance | The displacement response to an applied force. Specify direction and operating conditions when comparing stiffness settings. |
| Reachability | Whether a target is geometrically attainable. Compare the shoulder, tool and target in a common frame before tuning a controller. |
| Floating base | A robot base that can move relative to the world. External contact loads change its motion even if joint targets stay fixed. |
| Divergent coordinate | A combination of horizontal mass-centre position and velocity in the constant-height pendulum model. It helps assess whether the available support can arrest the motion. |
| System boundary | The bodies whose momentum you track together. A hand force applied to a cart is external to the cart alone and internal to the combined robot and cart. |

## Learning and interpreting results

[Class 13](https://courses.asimplemagic.com/asRoBallet/#doc-class-13) · [Class 17](https://courses.asimplemagic.com/asRoBallet/#doc-class-17) · [Class 18](https://courses.asimplemagic.com/asRoBallet/#doc-class-18) · [Class 19](https://courses.asimplemagic.com/asRoBallet/#doc-class-19) · [Class 20](https://courses.asimplemagic.com/asRoBallet/#doc-class-20)

| Term | Meaning in a lab |
|---|---|
| Policy | A rule that maps observations or histories to actions or an action distribution. A lower-level controller may turn those actions into motor commands. |
| Data leakage | Related information appearing in both training and evaluation data. Overlapping windows from one recording can share samples even when their start times differ. |
| Imitation loss | A measure of action disagreement with a teacher on selected histories. Report whose actions generated the histories. |
| Closed-loop rollout | A trial where current actions affect future observations and subsequent actions. Use it to assess accumulated tracking error and recovery. |
| Advantage | An estimate of how much better or worse an action performed than a baseline. Its sign determines how the clipped objective responds to the policy ratio. |
| Recorded replay | Playback of a saved sequence. Changing the frame or viewing angle leaves the underlying trial unchanged. |
| Fresh simulation | New integration of the model from a specified initial state and input. Record the runtime, reset, commands and measured outputs. |
| Signed margin | Remaining distance to a specified limit, using a convention where negative values mark violations. Keep position and force margins in their own units. |
| Physical validation | Comparison against measurements on a real system under stated conditions. A successful simulated trial establishes evidence only for that model and setup. |

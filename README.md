# Humanoid Robotics with asRoBallet

**Spring 2027** · [Interactive textbook](https://courses.asimplemagic.com/asRoBallet/) · [Syllabus](SYLLABUS.md) · [Run your first lab](GETTING_STARTED.md) · [All 83 notebooks](notebooks/README.md)

How does a robot’s body change the motion it can execute and the contacts it can maintain? Begin with a rolling sphere and work toward whole-body control, object manipulation and learning across robot designs.

## Try it in Google Colab

Start with **[Catch a lean](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week01/02-lean.ipynb)**. Predict which way the ball must move when the body leans forward. Choose a standard **CPU** runtime, review the setup and select **Runtime → Run all**. Change the initial lean and compare the ball’s displacement.

Each link opens an independent experiment. Use a Google account to run it. The notebook prepares the public inputs and checks MuJoCo 4.2.0. You can run it without a course login, GitHub account, Drive mount or GPU.

## Seven weeks and 21 classes

The collection includes 28 principal studies and 55 supporting experiments. Week 7 revisits earlier experiments. Select an experiment title to start it in Colab.

| Week | Classes | Theme | Suggested first experiment | Notebooks |
|---|---|---|---|---|
| 1 | 01–03 | [Balance and contact](SYLLABUS.md#week-1--balance-and-contact) | [Measure a friction wrench](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week01/02a-limit-surface.ipynb) | [All 6](notebooks/Week01/) |
| 2 | 04–06 | [From motion to momentum](SYLLABUS.md#week-2--from-motion-to-momentum) | [How far apart should the cameras be?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week02/04a-two-camera.ipynb) | [All 13](notebooks/Week02/) |
| 3 | 07–09 | [Contact, control and sensing](SYLLABUS.md#week-3--contact-control-and-sensing) | [When does the wrist pad twist?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week03/07a-wrench-cone.ipynb) | [All 19](notebooks/Week03/) |
| 4 | 10–12 | [Grasping and transport](SYLLABUS.md#week-4--grasping-and-transport) | [Does a softer grip survive the return?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week04/10a-compliant-grasp.ipynb) | [All 20](notebooks/Week04/) |
| 5 | 13–15 | [Evaluating a policy and choosing a step](SYLLABUS.md#week-5--evaluating-a-policy-and-choosing-a-step) | [Can a reachable target still require a step?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week05/15a-capture-step.ipynb) | [All 6](notebooks/Week05/) |
| 6 | 16–18 | [Interaction and learning](SYLLABUS.md#week-6--interaction-and-learning) | [When does wrist feedback help?](https://colab.research.google.com/github/asRoBallet/2027Spring/blob/main/notebooks/Week06/16a-reactive-wrist.ipynb) | [All 19](notebooks/Week06/) |
| 7 | 19–21 | [Transfer and synthesis](SYLLABUS.md#week-7--transfer-and-synthesis) | Review and synthesis | [Review earlier labs](notebooks/Week07/) |

## Study resources

- [Robot catalogue](robots/README.md) · Explore 20 configurations and find a related experiment for each.
- [Formula sheet](resources/formula-sheet.pdf) · [Notation guide](resources/notation.pdf) · [Glossary](resources/glossary.md)
- [Reading list](references/README.md) · [BibTeX](references/references.bib) · [Cite this course](CITATION.cff)
- [Run guide and troubleshooting](GETTING_STARTED.md) · [Notebook index as CSV](notebooks/lab-index.csv) · [Release notes](CHANGELOG.md)

## Reproduce an experiment

For a local copy, run `python3 environment/verify.py` from the repository root to verify the files. The [experiment manifest](experiments.json) records notebook and pack hashes. The [shared input index](inputs/README.md) identifies the labs using each file. Some experiments also fetch assets directly from their original providers.

See the [sources](SOURCES.md), [individual credits](credits/), [setup helpers](software/) and [rights information](LICENSE) before reusing materials. Keep camera images and generated replays private. A simulated result describes the particular model and conditions tested.

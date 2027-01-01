# Run your first experiment

[Humanoid Robotics with asRoBallet](README.md) · [Experiment index](notebooks/README.md) · [Robot catalogue](robots/README.md)

## Start in Google Colab

1. Open **Catch a lean** in the [notebook index](notebooks/README.md). Sign in to Google Colab. You can also open a direct Colab link from a classmate or instructor.
2. Select a standard CPU runtime. Inspect the setup cells, then choose **Runtime → Run all**. The notebook prepares its inputs, checks the files and loads MuJoCo 4.2.0. You do not need to sign in to GitHub, mount Drive or open the course website.
3. Watch the ball and the body. In the last cell change the initial lean, run the cell again and compare the peak displacement with the first run. Which way does the support move first?
4. Use **File → Save a copy in Drive** if you want to keep your changes. Open a fresh runtime for a different notebook.

Some experiments also fetch models, images or software from their original providers. Keep the internet connection available until setup finishes. Follow the [source notices](SOURCES.md) for images and generated outputs.

## Check your results

A finished run can show a failed grasp, slip or a fall. Keep the initial state, command and duration fixed before comparing a second run. Report the units, coordinate frame, measured quantity and the limit you used to judge it. A recorded comparison shows one previous outcome. Rerunning the code produces a new result that can vary with the runtime.

## If something goes wrong

| What you see | What to try |
|---|---|
| A notebook will not open | Use the current [index](notebooks/README.md). Older saved copies can still use retired addresses. |
| An input download times out | Check the connection, then rerun setup in a fresh runtime. Some labs use several upstream data providers. |
| An input checksum differs | Stop. Reopen the current notebook and retry once. Report the lab ID and filename if the check still fails. Keep the checksum check enabled. |
| A module or variable is missing | Run the notebook from the first cell. If a library was already loaded at a different version, restart the session first. |
| No CPU runtime is available | Try later or use the local option below. A paid accelerator is unnecessary. |

## Optional local setup

Start with an unpacked copy of the repository and Python 3.11 or newer on macOS or Linux. From its root, run the commands below in a terminal.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r environment/requirements.txt
python environment/verify.py
python -m jupyter lab
```

Open a file inside the appropriate week folder. The integrity check reads the local collection without simulating it. The notebooks also support downloading their required files. For a local input directory, launch a copy of the notebook from the repository root, beside `inputs/`. External data providers still require network access. Colab CPU is the reference environment.

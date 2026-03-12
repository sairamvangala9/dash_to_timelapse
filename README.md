# dash_to_timelapse — setup

Quick steps to create an isolated virtualenv named `v_dash_to_timelapse` and run the converters.

1) Create the reusable virtualenv (stored in `~/.virtualenvs`):

```bash
cd /Users/sr/code/dash_to_timelapse
./setup_venv.sh
```

2) Activate the venv from anywhere:

```bash
source ~/.virtualenvs/v_dash_to_timelapse/bin/activate
```

3) Run a converter, for example:

```bash
python convert_code.py
```

Notes:
- The project includes a minimal `requirements.txt` (`opencv-python`).
- If you want `workon` style activation from any directory, consider configuring `virtualenvwrapper`; see `virtualenvwrapper_snippet.txt`.

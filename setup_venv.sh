#!/usr/bin/env bash
set -euo pipefail

# Creates a reusable virtualenv named v_dash_to_timelapse under ~/.virtualenvs
# Usage: ./setup_venv.sh

VENV_HOME="${VENV_HOME:-$HOME/.virtualenvs}"
VENV_NAME="v_dash_to_timelapse"
VENV_PATH="$VENV_HOME/$VENV_NAME"

echo "Creating virtualenv at: $VENV_PATH"
mkdir -p "$VENV_HOME"
python3 -m venv "$VENV_PATH"

echo "Upgrading pip and installing requirements (if any)"
"$VENV_PATH/bin/python" -m pip install --upgrade pip
if [ -f "requirements.txt" ]; then
  "$VENV_PATH/bin/pip" install -r requirements.txt
else
  "$VENV_PATH/bin/pip" install opencv-python
fi

cat <<EOF
Virtualenv created: $VENV_PATH
Activate it in any shell with:
  source $VENV_PATH/bin/activate

If you prefer virtualenvwrapper, see virtualenvwrapper_snippet.txt for config.
EOF

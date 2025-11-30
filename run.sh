#!/usr/bin/env bash
set -euo pipefail
export FLASK_APP=app.app
export FLASK_DEBUG=1
python -m flask run --host=0.0.0.0 --port=5000

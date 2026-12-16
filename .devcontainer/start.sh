#!/usr/bin/env bash
# Runs every time the Codespace opens: makes sure the model is there, then starts the app.

bash .devcontainer/get_model.sh || exit 1

echo ""
echo "==> Starting the Question Answering app on port 5000"
echo "==> The web page will open automatically. If it doesn't, open the PORTS tab and click the globe icon next to port 5000."
echo ""
python app.py

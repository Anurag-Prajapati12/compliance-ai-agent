import subprocess

backend = subprocess.Popen(
    ["uvicorn", "app.api.main:app", "--reload"]
)

frontend = subprocess.Popen(
    ["streamlit", "run", "ui.py"]
)

backend.wait()
frontend.wait()
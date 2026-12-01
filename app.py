"""Launcher for Streamlit Community Cloud: unpacks project.zip once, then runs the real app."""
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = HERE / "hinglish-absa"
if not (APP / "hinglish" / "pipeline.py").exists():
    with zipfile.ZipFile(HERE / "project.zip") as z:
        z.extractall(HERE)
if str(APP) not in sys.path:
    sys.path.insert(0, str(APP))
main = APP / "app.py"
src = HERE / "ui.py" if (HERE / "ui.py").exists() else main
exec(compile(src.read_text(encoding="utf-8"), str(main), "exec"), {"__name__": "__main__", "__file__": str(main)})

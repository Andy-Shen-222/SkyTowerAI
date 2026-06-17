from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def main() -> int:
    project_dir = Path(__file__).resolve().parent
    app_path = project_dir / "app.py"

    try:
        import streamlit  # noqa: F401
    except ModuleNotFoundError:
        print("缺少 Streamlit，网页无法启动。")
        print("请先在当前目录运行：")
        print("  python -m pip install -r requirements.txt")
        print("然后再运行：")
        print("  python run_app.py")
        return 1

    command = [sys.executable, "-m", "streamlit", "run", str(app_path)]
    return subprocess.call(command, cwd=project_dir)


if __name__ == "__main__":
    raise SystemExit(main())

from __future__ import annotations

import importlib.util
import sys


def main() -> int:
    print(f"Python: {sys.version.split()[0]}")
    missing = []
    for package in ["streamlit"]:
        if importlib.util.find_spec(package) is None:
            missing.append(package)
            print(f"[缺少] {package}")
        else:
            print(f"[已安装] {package}")

    if missing:
        print("")
        print("请运行：python -m pip install -r requirements.txt")
        return 1

    print("")
    print("环境检查通过，可以运行：python run_app.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

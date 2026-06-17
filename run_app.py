from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path


PROJECT_PORTS = (8501, 8502, 8503)
APP_PORT = 8501


def stop_stale_streamlit_servers() -> None:
    """Close old local Streamlit servers so the bat opens the current project."""
    if os.name != "nt":
        return

    ports = ",".join(str(port) for port in PROJECT_PORTS)
    script = f"""
    $ports = @({ports})
    foreach ($port in $ports) {{
      $listeners = Get-NetTCPConnection -LocalPort $port -State Listen -ErrorAction SilentlyContinue
      foreach ($listener in $listeners) {{
        $ownerPid = $listener.OwningProcess
        $proc = Get-CimInstance Win32_Process -Filter "ProcessId=$ownerPid" -ErrorAction SilentlyContinue
        if ($proc -and $proc.CommandLine -match "streamlit" -and $proc.CommandLine -match "app.py") {{
          Stop-Process -Id $ownerPid -Force -ErrorAction SilentlyContinue
        }}
      }}
    }}
    """
    subprocess.run(
        ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", script],
        check=False,
        capture_output=True,
        text=True,
    )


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

    stop_stale_streamlit_servers()

    print(f"正在启动 SkyTower AI 最新版本：{app_path}")
    print(f"本地访问地址：http://127.0.0.1:{APP_PORT}")

    command = [
        sys.executable,
        "-m",
        "streamlit",
        "run",
        str(app_path),
        "--server.port",
        str(APP_PORT),
        "--server.address",
        "127.0.0.1",
        "--browser.gatherUsageStats",
        "false",
    ]
    return subprocess.call(command, cwd=project_dir)


if __name__ == "__main__":
    raise SystemExit(main())

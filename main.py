import os
import subprocess
import sys
import time
import webview


def main():
    python_exe = sys.executable

    process_args = [
        python_exe,
        "-m",
        "streamlit",
        "run",
        "app_ui.py",
        "--server.headless=true",
        "--browser.gatherUsageStats=false",
        "--server.enableCORS=false",
        "--server.enableXsrfProtection=false",
    ]

    creationflags = (
        subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
    )

    proc = subprocess.Popen(process_args, creationflags=creationflags)

    time.sleep(3)

    try:
        webview.create_window(
            "Streamlit in Native Pywebview", "http://localhost:8501"
        )
        webview.start()
    finally:
        proc.terminate()
        proc.wait()


if __name__ == "__main__":
    main()

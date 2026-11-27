#!/usr/bin/env python3
import subprocess
from pathlib import Path

def run_cmd(cmd: list[str]) -> str:
    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    return res.stdout.strip()

def main():
    print("==================================================")
    print("  LINUX STARTUP & PERSISTENCE AUDITOR")
    print("==================================================\n")

    # 1. Check user-level systemd timers and services
    print("[1] Active User systemd Timers:")
    timers = run_cmd(["systemctl", "--user", "list-timers", "--no-pager"])
    print(timers if timers else "  None found.")

    # 2. Check user crontab
    print("\n[2] User Crontab Entries:")
    cron = run_cmd(["crontab", "-l"])
    print(cron if cron else "  No user crontab configured.")

    # 3. Inspect ~/.config/autostart desktop entries
    print("\n[3] Desktop Autostart Entries (~/.config/autostart):")
    autostart_dir = Path.home() / ".config" / "autostart"
    if autostart_dir.exists():
        files = list(autostart_dir.glob("*.desktop"))
        if files:
            for f in files:
                print(f"  - {f.name}")
        else:
            print("  None found.")
    else:
        print("  Directory does not exist.")

if __name__ == "__main__":
    main()


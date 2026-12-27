
import os
import sys
import json
import platform
import shutil
from datetime import datetime


def inspect_system():
    disk = shutil.disk_usage(os.getcwd())

    return {
        "project": "JARVIS System Inspector",
        "timestamp": datetime.now().isoformat(),
        "system": {
            "operating_system": platform.system(),
            "os_version": platform.version(),
            "architecture": platform.machine(),
            "processor": platform.processor(),
            "cpu_cores": os.cpu_count()
        },
        "python": {
            "version": platform.python_version(),
            "executable": sys.executable
        },
        "storage": {
            "total_gb": round(disk.total / 1024**3, 2),
            "free_gb": round(disk.free / 1024**3, 2)
        }
    }


if __name__ == "__main__":
    report = inspect_system()

    print(json.dumps(report, indent=4))

    with open("jarvis_system_report.json", "w") as file:
        json.dump(report, file, indent=4)

    print("\nJARVIS inspection completed.")

import subprocess
import json

def run_command(command):
    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=True
    )
    return result.stdout.strip()


hostname = run_command(["hostname"])
disk = run_command(["df", "-h", "/"])
disk_percent = run_command(["df", "--output=pcent", "/"])
uptime = run_command(["uptime"])


def get_disk_status(output):
    lines = output.splitlines()
    percentage = lines[1].replace("%", "")
    percentage = int(percentage)

    if percentage >= 80:
        return "WARNING"
    else:
        return "HEALTHY"


disk_status = get_disk_status(disk_percent)

report = {
    "hostname": hostname,
    "disk_usage": disk,
    "disk_percent": disk_percent,
    "uptime": uptime,
    "disk_status": disk_status
}

print(json.dumps(report, indent=4))

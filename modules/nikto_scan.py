import subprocess
from datetime import datetime
from pathlib import Path


def run_nikto(target):
    results_dir = Path("results")
    results_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = results_dir / f"nikto_{timestamp}.txt"

    command = [
        "nikto",
        "-h", target,
        "-output", str(output_file)
    ]

    try:
        print(f"[+] Starting Nikto scan against {target}...")

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=600
        )

        if result.returncode != 0:
            print("[-] Nikto returned an error.")
            print(result.stderr)

        print("[+] Nikto scan completed.")
        print(f"[+] Results saved to: {output_file}")

        return output_file

    except FileNotFoundError:
        print("[-] Nikto is not installed or not in PATH.")
        return None

    except subprocess.TimeoutExpired:
        print("[-] Nikto scan timed out.")
        return None

    except Exception as error:
        print(f"[-] Unexpected error: {error}")
        return None
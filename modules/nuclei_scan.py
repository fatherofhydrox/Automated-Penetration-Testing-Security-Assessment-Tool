import subprocess
from datetime import datetime
from pathlib import Path


def run_nuclei(target):
    results_dir = Path("results")
    results_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = results_dir / f"nuclei_{timestamp}.jsonl"

    command = [
        "nuclei",
        "-u", target,
        "-jsonl",
        "-o", str(output_file)
    ]

    try:
        print(f"[+] Starting Nuclei scan against {target}...")

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=600
        )

        if result.returncode != 0:
            print("[-] Nuclei returned an error.")
            print(result.stderr)
            return None

        print("[+] Nuclei scan completed.")
        print(f"[+] Results saved to: {output_file}")

        return output_file

    except FileNotFoundError:
        print("[-] Nuclei is not installed or not in PATH.")
        return None

    except subprocess.TimeoutExpired:
        print("[-] Nuclei scan timed out.")
        return None

    except Exception as error:
        print(f"[-] Unexpected error: {error}")
        return None
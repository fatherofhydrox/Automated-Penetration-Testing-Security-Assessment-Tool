import subprocess
from datetime import datetime
from pathlib import Path


def run_nmap(target):
    """
    Run an Nmap scan against an authorized target
    and save the output to the results directory.
    """

    results_dir = Path("results")
    results_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = results_dir / f"nmap_{timestamp}.txt"

    command = [
        "nmap",
        "-sV",
        target
    ]

    try:
        print(f"[+] Starting Nmap scan against {target}...")

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=300
        )

        output_file.write_text(
            result.stdout + "\n" + result.stderr,
            encoding="utf-8"
        )

        if result.returncode != 0:
            print("[-] Nmap returned an error.")
            return False

        print(f"[+] Nmap scan completed.")
        print(f"[+] Results saved to: {output_file}")

        return True

    except FileNotFoundError:
        print("[-] Nmap is not installed or not available in PATH.")
        return False

    except subprocess.TimeoutExpired:
        print("[-] Nmap scan timed out.")
        return False

    except Exception as error:
        print(f"[-] Unexpected error: {error}")
        return False
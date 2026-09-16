import logging
from pathlib import Path

from modules.nmap_scan import run_nmap
from modules.nuclei_scan import run_nuclei
from modules.nikto_scan import run_nikto

from database.database import initialize_database
from report_generator import generate_report


# -----------------------------------
# Authorized lab targets
# -----------------------------------

AUTHORIZED_HOSTS = {
    "127.0.0.1",
    "localhost"
}

AUTHORIZED_PORT = 3000


# -----------------------------------
# Logging
# -----------------------------------

Path("logs").mkdir(exist_ok=True)

logging.basicConfig(
    filename="logs/pentest.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# -----------------------------------
# Scope validation
# -----------------------------------

def is_authorized_target(target):

    target = target.strip().lower()

    # Remove protocol if user enters it
    target = target.replace("http://", "")
    target = target.replace("https://", "")

    # Remove trailing slash
    target = target.rstrip("/")

    # Handle localhost:3000 / 127.0.0.1:3000
    if ":" in target:

        host, port = target.rsplit(":", 1)

        if host in AUTHORIZED_HOSTS and port == str(AUTHORIZED_PORT):
            return True

        return False

    # Handle just localhost / 127.0.0.1
    if target in AUTHORIZED_HOSTS:
        return True

    return False


# -----------------------------------
# Main
# -----------------------------------

def main():

    print("=" * 60)
    print("       AUTOMATED PENETRATION TESTING FRAMEWORK")
    print("=" * 60)

    target = input(
        "Enter authorized target (localhost:3000): "
    ).strip()

    if not target:

        print("[-] Target cannot be empty.")
        return

    if not is_authorized_target(target):

        print("[-] Target is outside the authorized scope.")

        logging.warning(
            "Unauthorized target rejected: %s",
            target
        )

        return

    # Normalize target
    clean_target = target

    if not clean_target.startswith(("http://", "https://")):
        clean_target = "http://" + clean_target

    print(f"[+] Authorized target: {clean_target}")

    logging.info(
        "Authorized pentest started: %s",
        clean_target
    )

    # -----------------------------------
    # Initialize database
    # -----------------------------------

    initialize_database()

    # -----------------------------------
    # Nmap
    # -----------------------------------

    print("\n[1] Running Nmap...")

    nmap_target = "127.0.0.1"

    nmap_result = run_nmap(nmap_target)

    # -----------------------------------
    # Nuclei
    # -----------------------------------

    print("\n[2] Running Nuclei...")

    nuclei_result = run_nuclei(clean_target)

    # -----------------------------------
    # Nikto
    # -----------------------------------

    print("\n[3] Running Nikto...")

    nikto_result = run_nikto(clean_target)

    # -----------------------------------
    # Report
    # -----------------------------------

    print("\n[4] Generating report...")

    report_result = generate_report()

    # -----------------------------------
    # Summary
    # -----------------------------------

    print("\n" + "=" * 60)
    print("              SCAN SUMMARY")
    print("=" * 60)

    print(f"Target : {clean_target}")

    if nmap_result:
        print("Nmap   : COMPLETED")
    else:
        print("Nmap   : FAILED")

    if nuclei_result:
        print("Nuclei : COMPLETED")
    else:
        print("Nuclei : FAILED / NOT INSTALLED")

    if nikto_result:
        print("Nikto  : COMPLETED")
    else:
        print("Nikto  : FAILED / NOT INSTALLED")

    if report_result:
        print(f"Report : {report_result}")
    else:
        print("Report : FAILED")

    logging.info(
        "Pentest completed: %s",
        clean_target
    )

    print("\n[+] Assessment completed.")


if __name__ == "__main__":
    main()
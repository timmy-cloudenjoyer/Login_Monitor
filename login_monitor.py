import argparse
import json
from collections import Counter
from pathlib import Path
from typing import TypedDict, cast


FAILED_ATTEMPT_LIMIT = 4


class LoginEvent(TypedDict):
    ip_address: str
    status: str


def validate_events(data: object) -> list[LoginEvent]:
    if not isinstance(data, list):
        raise ValueError("JSON-filen måste innehålla en lista med händelser.")

    events: list[LoginEvent] = []
    for index, event in enumerate(data, start=1):
        if not isinstance(event, dict):
            raise ValueError(f"Händelse {index} måste vara ett JSON-objekt.")

        ip_address = event.get("ip_address")
        if not isinstance(ip_address, str) or not ip_address.strip():
            raise ValueError(f"Händelse {index} saknar en giltig ip_address.")

        status = event.get("status")
        if status not in ("failed", "success"):
            raise ValueError(
                f"Händelse {index} måste ha status 'failed' eller 'success'."
            )

        events.append(cast(LoginEvent, event))

    return events


def check_attempt_threshold(events: list[LoginEvent]) -> list[dict[str, object]]:
    failed_attempts: Counter[str] = Counter()
    for event in events:
        if event["status"] == "failed":
            failed_attempts[event["ip_address"]] += 1

    return [
        {
            "severity": "warning",
            "ip_address": ip_address,
            "failed_attempts": count,
            "message": (
                f"VARNING: {ip_address} har {count} misslyckade "
                "inloggningsförsök."
            ),
        }
        for ip_address, count in failed_attempts.items()
        if count >= FAILED_ATTEMPT_LIMIT
    ]


def check_success_after_threshold(
    events: list[LoginEvent],
) -> list[dict[str, object]]:
    failed_attempts: Counter[str] = Counter()
    alerts: list[dict[str, object]] = []

    for index, event in enumerate(events, start=1):
        ip_address = event["ip_address"]
        if event["status"] == "failed":
            failed_attempts[ip_address] += 1
        else:
            count = failed_attempts[ip_address]
            if count >= FAILED_ATTEMPT_LIMIT:
                alerts.append(
                    {
                        "severity": "critical",
                        "ip_address": ip_address,
                        "failed_attempts": count,
                        "event_index": index,
                        "message": (
                            f"KRITISKT: {ip_address} lyckades logga in efter "
                            f"{count} misslyckade försök. Kontrollera loggen."
                        ),
                    }
                )
            failed_attempts[ip_address] = 0

    return alerts


def scan_log(input_path: Path, output_path: Path) -> list[dict[str, object]]:
    if input_path.resolve() == output_path.resolve():
        raise ValueError("In- och utdatafilen får inte vara samma fil.")

    with input_path.open(encoding="utf-8") as input_file:
        events = validate_events(json.load(input_file))

    alerts = check_attempt_threshold(events) + check_success_after_threshold(
        events
    )
    report = {"events": events, "alerts": alerts}
    with output_path.open("w", encoding="utf-8") as output_file:
        json.dump(report, output_file, indent=2, ensure_ascii=False)
        output_file.write("\n")

    return alerts


def main() -> None:
    project_directory = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(
        description="Skanna inloggningshändelser från en JSON-fil."
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=project_directory / "login_events.json",
        help="JSON-fil med händelser (standard: login_events.json).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=project_directory / "login_report.json",
        help="JSON-fil för logg och larm (standard: login_report.json).",
    )
    args = parser.parse_args()

    try:
        alerts = scan_log(args.input, args.output)
    except (OSError, json.JSONDecodeError, ValueError) as error:
        parser.error(str(error))

    if alerts:
        for alert in alerts:
            print(alert["message"])
    else:
        print("Inga larm. Rapporten har sparats i JSON-filen.")


if __name__ == "__main__":
    main()

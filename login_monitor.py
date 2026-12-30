import json


FAILED_ATTEMPT_LIMIT = 4


def check_attempt_threshold(events):
    failed_attempts = {}

    for event in events:
        ip_address = event["ip_address"]

        if event["status"] == "failed":
            if ip_address not in failed_attempts:
                failed_attempts[ip_address] = 0
            failed_attempts[ip_address] += 1
        elif event["status"] != "success":
            raise ValueError("Status måste vara 'failed' eller 'success'.")

    alerts = []
    for ip_address, count in failed_attempts.items():
        if count >= FAILED_ATTEMPT_LIMIT:
            alerts.append({
                "severity": "warning",
                "ip_address": ip_address,
                "failed_attempts": count,
                "message": (
                    f"VARNING: {ip_address} har {count} misslyckade försök."
                ),
            })

    return alerts


def check_success_after_threshold(events):
    failed_attempts = {}
    alerts = []
    event_number = 0

    for event in events:
        event_number += 1
        ip_address = event["ip_address"]

        if event["status"] == "failed":
            if ip_address not in failed_attempts:
                failed_attempts[ip_address] = 0
            failed_attempts[ip_address] += 1
        elif event["status"] == "success":
            if ip_address not in failed_attempts:
                failed_attempts[ip_address] = 0
            count = failed_attempts[ip_address]

            if count >= FAILED_ATTEMPT_LIMIT:
                alerts.append({
                    "severity": "critical",
                    "ip_address": ip_address,
                    "failed_attempts": count,
                    "event_index": event_number,
                    "message": (
                        f"KRITISKT: {ip_address} lyckades logga in efter "
                        f"{count} misslyckade försök. Kontrollera loggen."
                    ),
                })

            failed_attempts[ip_address] = 0
        else:
            raise ValueError("Status måste vara 'failed' eller 'success'.")

    return alerts


if __name__ == "__main__":
    with open("login_events.json", "r", encoding="utf-8") as file:
        events = json.load(file)

    alerts = check_attempt_threshold(events)
    alerts += check_success_after_threshold(events)

    with open("login_report.json", "w", encoding="utf-8") as file:
        json.dump({"events": events, "alerts": alerts}, file, indent=2)

    for alert in alerts:
        print(alert["message"])

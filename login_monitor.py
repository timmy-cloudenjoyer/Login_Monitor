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

# Här körs själva programmet dock testas våra funktioner innan.
if __name__ == "__main__":
    failed_events = [
        {"ip_address": "192.0.2.1", "status": "failed"},
        {"ip_address": "192.0.2.1", "status": "failed"},
        {"ip_address": "192.0.2.1", "status": "failed"},
        {"ip_address": "192.0.2.1", "status": "failed"},
    ]

    # Testar vår första funktion med av gränsning på 4 misslyckade försök. Samt varningen vi förväntar oss.
    warnings = check_attempt_threshold(failed_events)
    assert len(warnings) == 1, "Förväntade en varning"
    assert warnings[0]["severity"] == "warning"

    #Här läggs sedan första testet till med en lyckad inloggning.
    events_with_success = failed_events + [
        {"ip_address": "192.0.2.1", "status": "success"}
    ]
    # Testar vår andra funktion med en lyckad inloggning efter 4 misslyckade försök. Samt de larm vi förväntar oss.
    critical_alerts = check_success_after_threshold(events_with_success)
    assert len(critical_alerts) == 1, "Förväntade ett kritiskt larm"
    assert critical_alerts[0]["severity"] == "critical"

    # Sista assert-testet kontrollerar att tre misslyckade försök inte ger någon varning.
    three_failed_events = [
        {"ip_address": "192.0.2.1", "status": "failed"},
        {"ip_address": "192.0.2.1", "status": "failed"},
        {"ip_address": "192.0.2.1", "status": "failed"},
    ]
    assert check_attempt_threshold(three_failed_events) == [], (
        "Tre misslyckade försök ska inte ge en varning"
    )

    print("Alla assert-tester passerade.")

    with open("login_events.json", "r", encoding="utf-8") as file:
        events = json.load(file)

    alerts = check_attempt_threshold(events)
    alerts += check_success_after_threshold(events)

    for alert in alerts:
        print(alert["message"])

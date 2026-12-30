import unittest

from login_monitor import (
    check_attempt_threshold,
    check_success_after_threshold,
    validate_events,
)


class LoginMonitorTests(unittest.TestCase):
    def test_threshold_is_counted_per_ip(self) -> None:
        events = validate_events(
            [
                {"ip_address": "192.0.2.1", "status": "failed"},
                {"ip_address": "192.0.2.1", "status": "failed"},
                {"ip_address": "192.0.2.1", "status": "failed"},
                {"ip_address": "192.0.2.1", "status": "failed"},
                {"ip_address": "192.0.2.2", "status": "failed"},
            ]
        )

        alerts = check_attempt_threshold(events)

        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[0]["ip_address"], "192.0.2.1")
        self.assertEqual(alerts[0]["failed_attempts"], 4)

    def test_success_after_four_failures_is_critical(self) -> None:
        events = validate_events(
            [
                {"ip_address": "192.0.2.1", "status": "failed"},
                {"ip_address": "192.0.2.1", "status": "failed"},
                {"ip_address": "192.0.2.1", "status": "failed"},
                {"ip_address": "192.0.2.1", "status": "failed"},
                {"ip_address": "192.0.2.1", "status": "success"},
            ]
        )

        alerts = check_success_after_threshold(events)

        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[0]["severity"], "critical")
        self.assertEqual(alerts[0]["event_index"], 5)

    def test_success_resets_failed_attempt_count(self) -> None:
        events = validate_events(
            [
                {"ip_address": "192.0.2.1", "status": "failed"},
                {"ip_address": "192.0.2.1", "status": "failed"},
                {"ip_address": "192.0.2.1", "status": "success"},
                {"ip_address": "192.0.2.1", "status": "failed"},
                {"ip_address": "192.0.2.1", "status": "failed"},
                {"ip_address": "192.0.2.1", "status": "success"},
            ]
        )

        self.assertEqual(check_success_after_threshold(events), [])

    def test_invalid_status_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            validate_events([{"ip_address": "192.0.2.1", "status": "unknown"}])


if __name__ == "__main__":
    unittest.main()

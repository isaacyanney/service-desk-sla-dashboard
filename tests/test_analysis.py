import unittest

from src.analyze_tickets import analyze, hours_between


class AnalysisTests(unittest.TestCase):
    def test_hours_between(self):
        self.assertEqual(hours_between("2026-01-01T08:00:00", "2026-01-01T09:30:00"), 1.5)

    def test_sla_calculation(self):
        rows = [{
            "ticket_id": "INC-1",
            "opened_at": "2026-01-01T08:00:00",
            "first_response_at": "2026-01-01T08:10:00",
            "resolved_at": "2026-01-01T09:00:00",
            "priority": "P2",
            "category": "Identity",
            "channel": "Portal",
            "resolution_group": "Service Desk",
            "reopen_count": "0",
            "satisfaction": "5",
        }]
        result = analyze(rows)
        self.assertEqual(result["response_sla_percent"], 100.0)
        self.assertEqual(result["resolution_sla_percent"], 100.0)
        self.assertEqual(result["first_contact_resolution_percent"], 100.0)

    def test_empty_input_is_rejected(self):
        with self.assertRaises(ValueError):
            analyze([])


if __name__ == "__main__":
    unittest.main()

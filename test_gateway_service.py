"""Unit tests for the embedded Linux gateway telemetry service.

Run: python3 -m unittest test_gateway_service -v
"""

import io
import unittest
from contextlib import redirect_stdout

import gateway_service as gateway


class GatewayServiceTests(unittest.TestCase):
    def run_service(self) -> str:
        output = io.StringIO()
        with redirect_stdout(output):
            gateway.main()
        return output.getvalue()

    def test_no_readings_lost_during_outage(self) -> None:
        output = self.run_service()
        self.assertIn("no readings lost during the outage", output)

    def test_outage_reading_is_buffered_then_published(self) -> None:
        output = self.run_service()
        self.assertIn("network down: buffering", output)
        self.assertEqual(output.count("publish ->"), 5)

    def test_all_cycles_published_in_order(self) -> None:
        output = self.run_service()
        positions = [output.index(f'"cycle": {cycle}') for cycle in range(5)]
        # Cycle 2 appears first in the buffering line, then published in order.
        published = output.split("publish ->")[1:]
        cycles = [int(part.split('"cycle": ')[1].split("}")[0]) for part in published]
        self.assertEqual(cycles, [0, 1, 2, 3, 4])
        self.assertEqual(positions[0], min(positions))

    def test_publish_uses_telemetry_topic(self) -> None:
        output = io.StringIO()
        with redirect_stdout(output):
            gateway.publish({"device": "gateway-01", "temperature_c": 25, "cycle": 0})
        self.assertIn("publish -> gateway/telemetry:", output.getvalue())


if __name__ == "__main__":
    unittest.main()

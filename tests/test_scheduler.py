import unittest

from scheduler import (
    calculate_priority,
    judge_risk,
    schedule_flights,
)
from visualization import render_radar, render_tower_scene


class SchedulerTests(unittest.TestCase):
    def test_emergency_low_fuel_flight_gets_highest_priority(self):
        normal = {
            "flight_no": "MU2301",
            "aircraft_type": "Medium",
            "distance_nm": 12,
            "altitude_ft": 5000,
            "speed_kt": 230,
            "fuel_min": 42,
            "passengers": 160,
            "emergency": "normal",
            "wait_min": 3,
        }
        low_fuel = {
            **normal,
            "flight_no": "CA982",
            "fuel_min": 8,
            "emergency": "low_fuel",
        }

        self.assertGreater(
            calculate_priority(low_fuel, "雷暴"),
            calculate_priority(normal, "雷暴"),
        )

    def test_schedule_uses_only_open_runways(self):
        flights = [
            make_flight("CA100", fuel_min=30),
            make_flight("MU200", fuel_min=28),
            make_flight("CZ300", fuel_min=26),
        ]

        schedule = schedule_flights(flights, ["18L"], "晴天")

        self.assertEqual({item["runway"] for item in schedule}, {"18L"})

    def test_bad_weather_increases_spacing(self):
        flights = [
            make_flight("CA100", fuel_min=35),
            make_flight("MU200", fuel_min=35),
        ]

        clear_schedule = schedule_flights(flights, ["18L"], "晴天")
        storm_schedule = schedule_flights(flights, ["18L"], "雷暴")

        self.assertEqual(clear_schedule[1]["landing_time"], 3)
        self.assertEqual(storm_schedule[1]["landing_time"], 8)

    def test_low_fuel_after_wait_is_critical(self):
        plane = make_flight("CA982", fuel_min=8, emergency="low_fuel")

        self.assertEqual(judge_risk(plane, estimated_wait=5), "危急")

    def test_radar_is_embedded_as_image_not_raw_svg_markup(self):
        html = render_radar([make_flight("CA982", fuel_min=20)])

        self.assertIn("data:image/svg+xml;base64,", html)
        self.assertNotIn("<svg", html)
        self.assertNotIn("</svg>", html)

    def test_tower_scene_contains_canvas_and_state_payload(self):
        schedule = schedule_flights(
            [make_flight("CA982", fuel_min=20)],
            ["18L", "18R"],
            "storm",
        )

        html = render_tower_scene(schedule, "storm", "busy", {"18L": True, "18R": True})

        self.assertIn("<canvas", html)
        self.assertIn("requestAnimationFrame", html)
        self.assertIn("aircraftSrc", html)
        self.assertIn("drawAircraftImage", html)
        self.assertIn("linkedApproachPhase", html)
        self.assertIn("drawLeadHoldingAircraft", html)
        self.assertIn("drawLandingAircraftFromHolding", html)
        self.assertIn("function drawApproachRibbon", html)
        self.assertIn("LEFTBOUND_HOLD_TO_RIGHTBOUND_ROLLOUT", html)
        self.assertIn("leftTopApproachEntry", html)
        self.assertIn("HOLDING LEFTBOUND", html)
        self.assertIn("TURNING RIGHT TO FINAL", html)
        self.assertIn("ROLLING OUT RIGHTBOUND", html)
        self.assertNotIn("drawPhotoJet", html)
        self.assertNotIn("drawNoseAircraft", html)
        self.assertNotIn("tower_rainy_airport", html)
        self.assertIn('"weather": "storm"', html)
        self.assertIn('"traffic": "busy"', html)
        self.assertIn('"flights"', html)


def make_flight(flight_no, fuel_min=30, emergency="normal"):
    return {
        "flight_no": flight_no,
        "aircraft_type": "Medium",
        "distance_nm": 18,
        "altitude_ft": 5200,
        "speed_kt": 230,
        "fuel_min": fuel_min,
        "passengers": 180,
        "emergency": emergency,
        "wait_min": 4,
    }


if __name__ == "__main__":
    unittest.main()

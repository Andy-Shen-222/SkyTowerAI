from __future__ import annotations

import math
import random


AIRLINE_PREFIXES = ["CA", "MU", "CZ", "HU", "3U", "MF", "FM", "ZH", "SC", "JD"]
AIRCRAFT_TYPES = ["Light", "Medium", "Heavy", "Super"]


def random_flight_no(rng: random.Random) -> str:
    return f"{rng.choice(AIRLINE_PREFIXES)}{rng.randint(100, 9999)}"


def generate_flights(count: int = 14, seed: int | None = None, traffic_level: str = "正常") -> list[dict]:
    rng = random.Random(seed)
    flights = []

    for index in range(count):
        aircraft_type = rng.choices(AIRCRAFT_TYPES, weights=[1, 6, 4, 1], k=1)[0]
        emergency = rng.choices(
            ["normal", "normal", "normal", "normal", "medical", "low_fuel"],
            weights=[42, 42, 42, 42, 5, 4],
            k=1,
        )[0]

        if traffic_level == "极限拥堵":
            fuel_min = rng.randint(9, 42)
            wait_min = rng.randint(5, 20)
        elif traffic_level == "繁忙":
            fuel_min = rng.randint(10, 52)
            wait_min = rng.randint(2, 16)
        else:
            fuel_min = rng.randint(14, 65)
            wait_min = rng.randint(0, 10)

        distance = rng.randint(6, 62)
        angle = rng.uniform(0, math.tau)

        flights.append(
            {
                "id": f"F{index + 1:02d}",
                "flight_no": random_flight_no(rng),
                "aircraft_type": aircraft_type,
                "distance_nm": distance,
                "altitude_ft": rng.randint(2800, 13500),
                "speed_kt": rng.randint(170, 335),
                "fuel_min": 8 if emergency == "low_fuel" else fuel_min,
                "passengers": passenger_count(rng, aircraft_type),
                "emergency": emergency,
                "wait_min": wait_min,
                "angle": angle,
            }
        )

    return flights


def passenger_count(rng: random.Random, aircraft_type: str) -> int:
    if aircraft_type == "Light":
        return rng.randint(40, 90)
    if aircraft_type == "Medium":
        return rng.randint(110, 210)
    if aircraft_type == "Heavy":
        return rng.randint(220, 360)
    return rng.randint(380, 520)


def create_emergency_flight(kind: str, seed: int | None = None) -> dict:
    rng = random.Random(seed)
    angle = rng.uniform(0, math.tau)
    profiles = {
        "low_fuel": {
            "aircraft_type": "Medium",
            "distance_nm": rng.randint(8, 18),
            "altitude_ft": rng.randint(3200, 6000),
            "speed_kt": rng.randint(190, 250),
            "fuel_min": rng.randint(6, 10),
            "passengers": rng.randint(140, 220),
            "emergency": "low_fuel",
            "wait_min": rng.randint(8, 16),
        },
        "medical": {
            "aircraft_type": "Heavy",
            "distance_nm": rng.randint(10, 26),
            "altitude_ft": rng.randint(3600, 8200),
            "speed_kt": rng.randint(200, 290),
            "fuel_min": rng.randint(18, 36),
            "passengers": rng.randint(220, 340),
            "emergency": "medical",
            "wait_min": rng.randint(4, 12),
        },
        "engine_fault": {
            "aircraft_type": "Medium",
            "distance_nm": rng.randint(6, 15),
            "altitude_ft": rng.randint(2800, 5600),
            "speed_kt": rng.randint(185, 240),
            "fuel_min": rng.randint(12, 24),
            "passengers": rng.randint(100, 210),
            "emergency": "engine_fault",
            "wait_min": rng.randint(2, 8),
        },
        "go_around": {
            "aircraft_type": "Heavy",
            "distance_nm": rng.randint(5, 12),
            "altitude_ft": rng.randint(2500, 4200),
            "speed_kt": rng.randint(190, 245),
            "fuel_min": rng.randint(14, 30),
            "passengers": rng.randint(210, 330),
            "emergency": "go_around",
            "wait_min": rng.randint(6, 14),
        },
        "super_heavy": {
            "aircraft_type": "Super",
            "distance_nm": rng.randint(18, 38),
            "altitude_ft": rng.randint(6000, 12000),
            "speed_kt": rng.randint(230, 320),
            "fuel_min": rng.randint(24, 45),
            "passengers": rng.randint(420, 520),
            "emergency": "normal",
            "wait_min": rng.randint(2, 8),
        },
    }

    payload = profiles[kind]
    payload.update(
        {
            "id": f"E{rng.randint(100, 999)}",
            "flight_no": random_flight_no(rng),
            "angle": angle,
        }
    )
    return payload


def clone_flights(flights: list[dict]) -> list[dict]:
    return [dict(item) for item in flights]

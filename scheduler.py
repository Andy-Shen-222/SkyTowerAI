from __future__ import annotations

from collections import Counter
from statistics import mean


WEATHER_INTERVAL = {
    "晴天": 3,
    "暴雨": 5,
    "低能见度": 6,
    "大风": 6,
    "雷暴": 8,
}

WEATHER_RISK = {
    "晴天": 0,
    "暴雨": 8,
    "低能见度": 12,
    "大风": 10,
    "雷暴": 18,
}

TRAFFIC_PRESSURE = {
    "正常": 0,
    "繁忙": 4,
    "极限拥堵": 9,
}

EMERGENCY_SCORE = {
    "normal": 0,
    "medical": 80,
    "low_fuel": 90,
    "engine_fault": 100,
    "go_around": 65,
    "runway_intrusion": 55,
}

EMERGENCY_LABEL = {
    "normal": "正常",
    "medical": "医疗急救",
    "low_fuel": "低油量",
    "engine_fault": "机械故障",
    "go_around": "复飞等待",
    "runway_intrusion": "跑道入侵",
}

AIRCRAFT_INTERVAL_BONUS = {
    "Light": 0,
    "Medium": 0,
    "Heavy": 1,
    "Super": 2,
}

RISK_LEVELS = ["正常", "中风险", "高风险", "危急"]


def calculate_priority(plane: dict, weather: str, traffic_level: str = "正常") -> float:
    """Return an explainable priority score for one landing request."""
    fuel_min = float(plane["fuel_min"])
    distance_nm = float(plane["distance_nm"])
    wait_min = float(plane["wait_min"])
    passengers = float(plane["passengers"])
    emergency = plane.get("emergency", "normal")

    fuel_score = max(0, 32 - fuel_min) * 2.2
    distance_score = max(0, 55 - distance_nm) * 0.95
    wait_score = wait_min * 1.7
    passenger_score = passengers / 28
    weather_bonus = WEATHER_RISK.get(weather, 0) if fuel_min < 22 else 0
    traffic_bonus = TRAFFIC_PRESSURE.get(traffic_level, 0) if wait_min > 8 else 0

    return round(
        EMERGENCY_SCORE.get(emergency, 0)
        + fuel_score
        + distance_score
        + wait_score
        + passenger_score
        + weather_bonus
        + traffic_bonus,
        2,
    )


def get_safety_interval(weather: str, aircraft_type: str, traffic_level: str = "正常") -> int:
    base_interval = WEATHER_INTERVAL.get(weather, 4)
    type_bonus = AIRCRAFT_INTERVAL_BONUS.get(aircraft_type, 1)
    traffic_bonus = 1 if traffic_level == "极限拥堵" else 0
    return base_interval + type_bonus + traffic_bonus


def judge_risk(plane: dict, estimated_wait: int) -> str:
    fuel_min = float(plane["fuel_min"])
    emergency = plane.get("emergency", "normal")

    if fuel_min < estimated_wait + 5 or emergency == "engine_fault":
        return "危急"
    if fuel_min < estimated_wait + 10 or emergency == "low_fuel":
        return "高风险"
    if emergency != "normal":
        return "中风险"
    return "正常"


def schedule_flights(
    flights: list[dict],
    available_runways: list[str],
    weather: str,
    traffic_level: str = "正常",
) -> list[dict]:
    if not available_runways:
        return []

    scored = []
    for plane in flights:
        item = dict(plane)
        item["priority"] = calculate_priority(item, weather, traffic_level)
        scored.append(item)

    scored.sort(
        key=lambda item: (
            item["priority"],
            -float(item["fuel_min"]),
            -float(item["distance_nm"]),
        ),
        reverse=True,
    )

    runway_next_time = {runway: 0 for runway in available_runways}
    schedule = []

    for index, plane in enumerate(scored, start=1):
        runway = min(runway_next_time, key=runway_next_time.get)
        landing_time = runway_next_time[runway]
        interval = get_safety_interval(weather, plane["aircraft_type"], traffic_level)
        risk = judge_risk(plane, landing_time)
        reason = explain_decision(plane, runway, landing_time, risk, weather)

        scheduled = dict(plane)
        scheduled.update(
            {
                "sequence": index,
                "runway": runway,
                "landing_time": landing_time,
                "interval": interval,
                "risk": risk,
                "reason": reason,
            }
        )
        schedule.append(scheduled)
        runway_next_time[runway] += interval

    return schedule


def explain_decision(plane: dict, runway: str, landing_time: int, risk: str, weather: str) -> str:
    reasons = []
    emergency = plane.get("emergency", "normal")

    if emergency != "normal":
        reasons.append(f"状态为{EMERGENCY_LABEL.get(emergency, emergency)}")
    if plane["fuel_min"] < 20:
        reasons.append(f"剩余油量仅{plane['fuel_min']}分钟")
    if plane["wait_min"] >= 10:
        reasons.append(f"已等待{plane['wait_min']}分钟")
    if weather in {"雷暴", "低能见度", "暴雨"}:
        reasons.append(f"{weather}导致安全间隔增加")
    if not reasons:
        reasons.append("优先级综合距离、等待时间和乘客数量后较高")

    return (
        f"{plane['flight_no']} 分配至 {runway} 跑道，预计 {landing_time} 分钟后降落。"
        f"风险等级：{risk}；原因：" + "、".join(reasons) + "。"
    )


def summarize_schedule(schedule: list[dict], total_flights: int | None = None) -> dict:
    if not schedule:
        return {
            "total": total_flights or 0,
            "critical": 0,
            "high": 0,
            "avg_wait": 0,
            "max_wait": 0,
            "safety_score": 0,
            "top_risk": "无",
        }

    counts = Counter(item["risk"] for item in schedule)
    wait_times = [int(item["landing_time"]) for item in schedule]
    critical_penalty = counts["危急"] * 22 + counts["高风险"] * 12 + counts["中风险"] * 5
    delay_penalty = mean(wait_times) * 1.4
    safety_score = max(0, round(100 - critical_penalty - delay_penalty))
    top = max(schedule, key=lambda item: RISK_LEVELS.index(item["risk"]))

    return {
        "total": total_flights if total_flights is not None else len(schedule),
        "critical": counts["危急"],
        "high": counts["高风险"],
        "avg_wait": round(mean(wait_times), 1),
        "max_wait": max(wait_times),
        "safety_score": safety_score,
        "top_risk": top["flight_no"] if top["risk"] != "正常" else "无",
    }


def runway_status_label(runway_open: bool) -> str:
    return "OPEN" if runway_open else "CLOSED"

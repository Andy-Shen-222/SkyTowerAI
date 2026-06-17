from __future__ import annotations

from datetime import datetime

from scheduler import EMERGENCY_LABEL, summarize_schedule


def generate_report(
    schedule: list[dict],
    weather: str,
    runways: list[str],
    traffic_level: str,
    event_log: list[str],
) -> str:
    summary = summarize_schedule(schedule)
    lines = [
        "SkyTower AI 空港智能调度塔台 - 调度报告",
        "=" * 48,
        f"生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"天气状态：{weather}",
        f"机场流量：{traffic_level}",
        f"可用跑道：{', '.join(runways) if runways else '无'}",
        f"等待降落航班：{summary['total']} 架",
        f"平均等待时间：{summary['avg_wait']} 分钟",
        f"最大等待时间：{summary['max_wait']} 分钟",
        f"危急航班：{summary['critical']} 架",
        f"高风险航班：{summary['high']} 架",
        f"系统安全评分：{summary['safety_score']} / 100",
        "",
        "一、推荐降落顺序",
        "-" * 48,
    ]

    if not schedule:
        lines.append("当前无可执行调度方案。")
    else:
        for item in schedule:
            lines.append(
                f"{item['sequence']:02d}. {item['flight_no']} | 跑道 {item['runway']} | "
                f"{item['landing_time']} 分钟后降落 | 风险 {item['risk']} | "
                f"优先级 {item['priority']}"
            )

    lines.extend(["", "二、AI 决策说明", "-" * 48])
    for item in schedule[:8]:
        lines.append(item["reason"])

    lines.extend(["", "三、事件日志", "-" * 48])
    if event_log:
        lines.extend(event_log[-10:])
    else:
        lines.append("暂无突发事件。")

    lines.extend(["", "四、系统建议", "-" * 48])
    if summary["critical"] > 0:
        lines.append("存在危急航班，建议立即开放备用跑道或请求相邻机场协同接收。")
    elif summary["high"] > 0:
        lines.append("存在高风险航班，建议保持优先级队列并减少普通航班插入。")
    elif weather in {"雷暴", "低能见度"}:
        lines.append("天气条件较差，建议维持加大间隔的保守调度策略。")
    else:
        lines.append("当前调度方案稳定，可继续按照 AI 推荐顺序执行。")

    emergency_count = sum(1 for item in schedule if item.get("emergency") != "normal")
    if emergency_count:
        lines.append(f"本轮共有 {emergency_count} 架特殊状态航班，应持续跟踪其油量和高度。")
        labels = [
            EMERGENCY_LABEL.get(item.get("emergency", "normal"), item.get("emergency", "normal"))
            for item in schedule
            if item.get("emergency") != "normal"
        ]
        lines.append("特殊状态类型：" + "、".join(sorted(set(labels))))

    return "\n".join(lines)

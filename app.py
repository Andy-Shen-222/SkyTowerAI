from __future__ import annotations

import random
from datetime import datetime

try:
    import streamlit as st
    import streamlit.components.v1 as components
except ModuleNotFoundError as exc:
    raise SystemExit(
        "缺少 Streamlit。请先在本项目目录运行：python -m pip install -r requirements.txt"
    ) from exc

from data import create_emergency_flight, generate_flights
from report import generate_report
from scheduler import schedule_flights, summarize_schedule
from visualization import (
    render_alert_center,
    render_css,
    render_decision_brief,
    render_header,
    render_manifest,
    render_metrics,
    render_radar,
    render_timeline,
    render_tower_scene,
)


WEATHER_OPTIONS = ["晴天", "暴雨", "低能见度", "大风", "雷暴"]
TRAFFIC_OPTIONS = ["正常", "繁忙", "极限拥堵"]
VIEW_OPTIONS = ["塔台实景", "数据面板"]


def init_state() -> None:
    defaults = {
        "active_view": "塔台实景",
        "weather": "暴雨",
        "traffic_level": "正常",
        "runway_18l_open": True,
        "runway_18r_open": True,
        "flight_count": 14,
        "seed": 4218,
        "event_log": [],
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

    if "flights" not in st.session_state:
        st.session_state.flights = generate_flights(
            st.session_state.flight_count,
            seed=st.session_state.seed,
            traffic_level=st.session_state.traffic_level,
        )
        add_log("系统初始化：生成标准进近队列。")


def add_log(message: str) -> None:
    if "event_log" not in st.session_state:
        st.session_state.event_log = []
    st.session_state.event_log.append(f"[{datetime.now().strftime('%H:%M:%S')}] {message}")
    st.session_state.event_log = st.session_state.event_log[-18:]


def current_runways() -> list[str]:
    runways = []
    if st.session_state.runway_18l_open:
        runways.append("18L")
    if st.session_state.runway_18r_open:
        runways.append("18R")
    return runways


def regenerate_flights() -> None:
    st.session_state.seed = random.randint(1000, 9999)
    st.session_state.flights = generate_flights(
        st.session_state.flight_count,
        seed=st.session_state.seed,
        traffic_level=st.session_state.traffic_level,
    )
    add_log(f"重新生成空域：{st.session_state.flight_count} 架航班进入等待队列。")


def append_event_flight(kind: str, label: str) -> None:
    new_flight = create_emergency_flight(kind, seed=random.randint(1000, 9999))
    st.session_state.flights.append(new_flight)
    add_log(f"{label}：{new_flight['flight_no']} 已进入进近空域。")


def restore_standard_state() -> None:
    st.session_state.weather = "晴天"
    st.session_state.traffic_level = "正常"
    st.session_state.runway_18l_open = True
    st.session_state.runway_18r_open = True
    st.session_state.flight_count = 14
    regenerate_flights()
    add_log("系统恢复：晴天、双跑道、标准流量。")


def apply_preset_event(target: str, value: object, message: str) -> None:
    if target == "weather":
        st.session_state.weather = str(value)
        add_log(message)
    elif target == "runway_18r_open":
        st.session_state.runway_18r_open = bool(value)
        add_log(message)
    elif target == "flight":
        append_event_flight(str(value), message)


def render_sidebar() -> str:
    st.sidebar.markdown("### SkyTower AI")
    st.sidebar.caption("左侧切换界面；实景界面负责设置天气、流量、跑道和航班数量。")
    return st.sidebar.radio(
        "界面切换",
        VIEW_OPTIONS,
        key="active_view",
        horizontal=False,
    )


def render_control_panel() -> None:
    st.markdown(
        """
<div class="panel">
  <div class="panel-title"><span>实景控制台</span><span>SCENE CONTROL</span></div>
</div>
""",
        unsafe_allow_html=True,
    )
    st.selectbox("天气状态", WEATHER_OPTIONS, key="weather")
    st.selectbox("机场流量", TRAFFIC_OPTIONS, key="traffic_level", on_change=regenerate_flights)
    st.slider("空中等待航班数量", 8, 25, key="flight_count", on_change=regenerate_flights)
    st.checkbox("18L 跑道开放", key="runway_18l_open")
    st.checkbox("18R 跑道开放", key="runway_18r_open")

    col_a, col_b = st.columns(2)
    with col_a:
        st.button("生成新空域", use_container_width=True, on_click=regenerate_flights)
    with col_b:
        st.button(
            "重新计算",
            use_container_width=True,
            on_click=add_log,
            args=("塔台请求：AI 已重新计算当前组合下的调度方案。",),
        )

    st.button("恢复标准运行", use_container_width=True, on_click=restore_standard_state)

    st.markdown(
        '<div class="panel-title"><span>突发事件模拟器</span><span>PRESET CRISIS</span></div>',
        unsafe_allow_html=True,
    )
    events = [
        ("雷暴来袭", "weather", "雷暴", "天气突变：雷暴进入机场终端区。"),
        ("关闭 18R 跑道", "runway_18r_open", False, "跑道事件：18R 因异物入侵临时关闭。"),
        ("低油量航班", "flight", "low_fuel", "新增低油量航班"),
        ("医疗急救航班", "flight", "medical", "新增医疗急救航班"),
        ("机械故障航班", "flight", "engine_fault", "新增机械故障航班"),
        ("大型客机进场", "flight", "super_heavy", "新增超大型客机"),
        ("复飞重新排队", "flight", "go_around", "新增复飞等待航班"),
        ("能见度骤降", "weather", "低能见度", "天气突变：能见度下降，间隔增加。"),
    ]
    for label, target, value, message in events:
        st.button(
            label,
            use_container_width=True,
            on_click=apply_preset_event,
            args=(target, value, message),
        )


def render_dashboard(
    schedule: list[dict],
    summary: dict,
    runways: list[str],
    runway_states: dict[str, bool],
) -> None:
    st.markdown(
        render_header(st.session_state.weather, runways, st.session_state.traffic_level),
        unsafe_allow_html=True,
    )
    st.markdown(
        render_metrics(summary, st.session_state.weather, runways, st.session_state.traffic_level),
        unsafe_allow_html=True,
    )

    radar_col, timeline_col, alert_col = st.columns([1.15, 1.45, 0.92])
    with radar_col:
        radar_items = schedule if schedule else st.session_state.flights
        st.markdown(render_radar(radar_items), unsafe_allow_html=True)
    with timeline_col:
        st.markdown(render_timeline(schedule, runway_states), unsafe_allow_html=True)
    with alert_col:
        st.markdown(render_alert_center(schedule, st.session_state.event_log), unsafe_allow_html=True)

    left, right = st.columns([1.35, 1])
    with left:
        st.markdown(
            '<div class="panel"><div class="panel-title"><span>降落序列表</span><span>LANDING MANIFEST</span></div>'
            + render_manifest(schedule)
            + "</div>",
            unsafe_allow_html=True,
        )

    with right:
        st.markdown(
            '<div class="panel"><div class="panel-title"><span>AI 决策解释</span><span>EXPLAINABLE SCHEDULING</span></div>'
            + render_decision_brief(schedule)
            + "</div>",
            unsafe_allow_html=True,
        )

    render_report_controls(schedule, runways)


def render_tower_view(
    schedule: list[dict],
    runways: list[str],
    runway_states: dict[str, bool],
) -> None:
    st.markdown(
        render_header(st.session_state.weather, runways, st.session_state.traffic_level),
        unsafe_allow_html=True,
    )
    control_col, scene_col = st.columns([0.40, 1.60], gap="medium")
    with control_col:
        render_control_panel()
    with scene_col:
        components.html(
            render_tower_scene(
                schedule,
                st.session_state.weather,
                st.session_state.traffic_level,
                runway_states,
            ),
            height=720,
            scrolling=False,
        )

    st.markdown(
        """
<div class="panel">
  <div class="panel-title"><span>实景说明</span><span>LIVE VISUAL SIMULATION</span></div>
  <div class="alert-detail">
    当前画面为固定塔台视角：天气会以雨幕、雾层、闪电、风向袋和跑道反光呈现；
    航班会按加速时间在 18L / 18R 跑道进行进近、落地、起飞和复飞等待模拟。
    设置好变量后无需移动视角，画面会自动循环展示起降过程，并可随时切换回数据面板。
  </div>
</div>
""",
        unsafe_allow_html=True,
    )


def render_report_controls(schedule: list[dict], runways: list[str]) -> None:
    report_text = generate_report(
        schedule,
        st.session_state.weather,
        runways,
        st.session_state.traffic_level,
        st.session_state.event_log,
    )
    st.download_button(
        "下载 SkyTower AI 调度报告",
        data=report_text,
        file_name="SkyTower_AI_调度报告.txt",
        mime="text/plain",
        use_container_width=True,
    )

    with st.expander("项目说明与使用方法", expanded=False):
        st.markdown(
            """
            **项目逻辑**：系统先生成模拟进近航班，再根据紧急程度、油量、距离、等待时间、
            乘客数量、天气和跑道资源计算优先级，最后把航班分配到最早可用跑道。

            **交互方式**：左侧可切换“塔台实景”和“数据面板”。在塔台实景界面中，
            用户可以自由组合天气、流量、跑道状态和航班数量，也可以触发雷暴、跑道关闭、
            低油量、医疗急救等危机场景。

            **结果输出**：数据面板会实时更新雷达图、跑道时间轴、风险警报、AI 决策说明，
            并支持下载完整调度报告。
            """
        )


def main() -> None:
    st.set_page_config(
        page_title="SkyTower AI 空港智能调度塔台",
        page_icon="ST",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    init_state()
    active_view = render_sidebar()
    st.markdown(render_css(), unsafe_allow_html=True)

    runways = current_runways()
    schedule = schedule_flights(
        st.session_state.flights,
        runways,
        st.session_state.weather,
        st.session_state.traffic_level,
    )
    summary = summarize_schedule(schedule, total_flights=len(st.session_state.flights))
    runway_states = {
        "18L": st.session_state.runway_18l_open,
        "18R": st.session_state.runway_18r_open,
    }

    if active_view == "数据面板":
        render_dashboard(schedule, summary, runways, runway_states)
    else:
        render_tower_view(schedule, runways, runway_states)


if __name__ == "__main__":
    main()

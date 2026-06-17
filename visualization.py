from __future__ import annotations

import base64
import html
import json
import math
from pathlib import Path

from scheduler import EMERGENCY_LABEL, RISK_LEVELS


RISK_COLOR = {
    "正常": "#33f59b",
    "中风险": "#f8d65c",
    "高风险": "#ff9f43",
    "危急": "#ff3b5c",
}

RISK_GLOW = {
    "正常": "rgba(51, 245, 155, .45)",
    "中风险": "rgba(248, 214, 92, .55)",
    "高风险": "rgba(255, 159, 67, .65)",
    "危急": "rgba(255, 59, 92, .85)",
}


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def asset_data_uri(relative_path: str) -> str:
    asset_path = Path(__file__).resolve().parent / relative_path
    if not asset_path.exists():
        return ""
    mime = "image/png" if asset_path.suffix.lower() == ".png" else "image/jpeg"
    encoded = base64.b64encode(asset_path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{encoded}"


def render_css() -> str:
    return """
<style>
:root {
  --bg: #06101f;
  --panel: rgba(8, 20, 36, .84);
  --panel-strong: rgba(9, 26, 45, .94);
  --line: rgba(99, 232, 255, .22);
  --cyan: #63e8ff;
  --green: #33f59b;
  --red: #ff3b5c;
  --amber: #f8d65c;
  --text: #e8f7ff;
  --muted: #83a7ba;
}

.stApp {
  background:
    radial-gradient(circle at 18% 18%, rgba(32, 213, 255, .12), transparent 27%),
    radial-gradient(circle at 82% 8%, rgba(255, 59, 92, .11), transparent 24%),
    linear-gradient(135deg, #020711 0%, #06101f 42%, #03131b 100%);
  color: var(--text);
}

[data-testid="stHeader"],
[data-testid="stToolbar"],
#MainMenu,
footer {
  display: none !important;
  visibility: hidden !important;
}

.block-container {
  padding-top: .25rem;
  padding-left: 1rem;
  padding-right: 1rem;
  padding-bottom: 2rem;
  max-width: 1880px;
}

[data-testid="stSidebar"] {
  background:
    linear-gradient(180deg, rgba(4, 12, 24, .98), rgba(7, 22, 37, .96)),
    radial-gradient(circle at 50% 0%, rgba(99, 232, 255, .16), transparent 38%);
  border-right: 1px solid rgba(99, 232, 255, .2);
  min-width: 252px !important;
  max-width: 252px !important;
}

[data-testid="stSidebar"] * {
  color: #e8f7ff;
}

div[data-baseweb="select"] > div,
div[role="combobox"] {
  background: linear-gradient(135deg, rgba(12, 38, 58, .98), rgba(5, 18, 32, .99)) !important;
  border: 1px solid rgba(99, 232, 255, .56) !important;
  border-radius: 8px !important;
  box-shadow: inset 0 0 22px rgba(99,232,255,.08), 0 0 18px rgba(99,232,255,.06) !important;
}

div[data-baseweb="select"],
div[data-baseweb="select"] * {
  color: #f8fdff !important;
  -webkit-text-fill-color: #f8fdff !important;
  opacity: 1 !important;
}

div[data-baseweb="select"] span,
div[data-baseweb="select"] input {
  color: #f8fdff !important;
  -webkit-text-fill-color: #f8fdff !important;
  font-weight: 820 !important;
}

div[data-baseweb="select"] svg {
  fill: #63e8ff !important;
}

[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] *,
[data-testid="stCheckbox"] label,
[data-testid="stCheckbox"] label *,
[data-testid="stSlider"] label,
[data-testid="stSlider"] label * {
  color: #ffffff !important;
  -webkit-text-fill-color: #ffffff !important;
  font-weight: 860 !important;
  opacity: 1 !important;
  text-shadow: 0 0 12px rgba(99, 232, 255, .28);
}

[data-testid="stSidebar"] div[data-baseweb="select"] > div {
  background: linear-gradient(135deg, rgba(8, 26, 43, .96), rgba(4, 13, 24, .98)) !important;
  border: 1px solid rgba(99, 232, 255, .38) !important;
  border-radius: 8px !important;
  box-shadow: inset 0 0 22px rgba(99,232,255,.08), 0 0 18px rgba(99,232,255,.06) !important;
}

[data-testid="stSidebar"] [data-baseweb="select"],
[data-testid="stSidebar"] [data-baseweb="select"] div,
[data-testid="stSidebar"] [data-baseweb="select"] input {
  background-color: transparent !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] > div,
[data-testid="stSidebar"] div[role="combobox"] {
  background: linear-gradient(135deg, rgba(8, 26, 43, .98), rgba(3, 11, 21, .98)) !important;
  border-color: rgba(99, 232, 255, .42) !important;
}

[data-testid="stSidebar"] div[data-baseweb="select"] span,
[data-testid="stSidebar"] div[data-baseweb="select"] input {
  color: #f1fbff !important;
  -webkit-text-fill-color: #f1fbff !important;
  font-weight: 720 !important;
}

[data-testid="stSidebar"] div[data-baseweb="select"] svg {
  fill: #63e8ff !important;
}

div[data-baseweb="popover"] ul {
  background: #06101f !important;
  border: 1px solid rgba(99,232,255,.28) !important;
}

div[data-baseweb="popover"] li,
div[data-baseweb="popover"] li div,
div[data-baseweb="popover"] li span {
  color: #e8f7ff !important;
}

div[data-baseweb="popover"] li:hover {
  background: rgba(99,232,255,.12) !important;
}

.command-header {
  border: 1px solid rgba(99, 232, 255, .24);
  background:
    linear-gradient(135deg, rgba(14, 40, 66, .86), rgba(6, 16, 31, .88)),
    repeating-linear-gradient(90deg, rgba(255,255,255,.03) 0 1px, transparent 1px 60px);
  border-radius: 8px;
  padding: 18px 22px;
  box-shadow: 0 24px 80px rgba(0,0,0,.32), inset 0 0 45px rgba(99,232,255,.06);
  margin-bottom: 14px;
}

.title-row {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 18px;
}

.brand-kicker {
  color: var(--cyan);
  font-size: 12px;
  letter-spacing: .24em;
  text-transform: uppercase;
  margin-bottom: 3px;
}

.brand-title {
  color: #f5fcff;
  font-size: 38px;
  font-weight: 800;
  line-height: 1.05;
  text-shadow: 0 0 28px rgba(99,232,255,.32);
  letter-spacing: 0;
}

.brand-subtitle {
  color: #9fc7d9;
  font-size: 14px;
  margin-top: 8px;
}

.system-badge {
  border: 1px solid rgba(51,245,155,.5);
  color: #afffde;
  background: rgba(51,245,155,.08);
  border-radius: 8px;
  padding: 10px 14px;
  font-size: 13px;
  white-space: nowrap;
  box-shadow: 0 0 24px rgba(51,245,155,.12);
}

.metric-grid {
  display: grid;
  grid-template-columns: repeat(6, minmax(0, 1fr));
  gap: 10px;
  margin: 12px 0 15px;
}

.metric-card {
  border: 1px solid rgba(99, 232, 255, .18);
  background: linear-gradient(180deg, rgba(8, 26, 43, .92), rgba(5, 15, 28, .88));
  border-radius: 8px;
  padding: 12px 13px;
  min-height: 78px;
  box-shadow: inset 0 0 28px rgba(99,232,255,.045);
}

.metric-label {
  color: var(--muted);
  font-size: 12px;
  margin-bottom: 6px;
}

.metric-value {
  color: #f5fcff;
  font-size: 25px;
  font-weight: 800;
  letter-spacing: 0;
}

.metric-note {
  color: #79f0ff;
  font-size: 11px;
  margin-top: 4px;
}

.panel {
  border: 1px solid rgba(99, 232, 255, .2);
  background: linear-gradient(180deg, rgba(7, 22, 38, .92), rgba(3, 10, 20, .88));
  border-radius: 8px;
  padding: 13px;
  box-shadow: 0 18px 50px rgba(0,0,0,.28), inset 0 0 38px rgba(99,232,255,.04);
  margin-bottom: 12px;
}

.panel-title {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
  color: #eafaff;
  font-size: 14px;
  font-weight: 780;
  letter-spacing: .02em;
  line-height: 1.25;
  margin-bottom: 10px;
}

.panel-title span:last-child {
  color: var(--muted);
  font-size: 10px;
  font-weight: 520;
  letter-spacing: .08em;
}

.radar-shell {
  position: relative;
  border-radius: 8px;
  overflow: hidden;
  background:
    radial-gradient(circle, rgba(51,245,155,.08), rgba(5,15,27,.12) 56%, rgba(0,0,0,.18)),
    linear-gradient(180deg, rgba(3,12,20,.8), rgba(7,19,31,.84));
  border: 1px solid rgba(51,245,155,.22);
}

.radar-img {
  display: block;
  width: 100%;
  height: 420px;
  object-fit: contain;
}

.timeline-shell {
  height: auto;
}

.timeline-axis {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  color: rgba(159,199,217,.76);
  font-size: 10px;
  margin: 0 0 5px 56px;
}

.runway-lane {
  position: relative;
  height: 82px;
  margin-bottom: 10px;
  border: 1px solid rgba(99,232,255,.15);
  border-radius: 8px;
  background:
    repeating-linear-gradient(90deg, rgba(255,255,255,.055) 0 1px, transparent 1px 8.333%),
    linear-gradient(90deg, rgba(12,37,55,.72), rgba(7,17,31,.78));
  overflow: hidden;
}

.runway-label {
  position: absolute;
  left: 10px;
  top: 12px;
  color: #eafaff;
  font-weight: 800;
  font-size: 19px;
  z-index: 4;
}

.runway-state {
  position: absolute;
  left: 10px;
  top: 42px;
  color: var(--muted);
  font-size: 11px;
  z-index: 4;
}

.flight-block {
  position: absolute;
  top: 16px;
  height: 50px;
  min-width: 58px;
  border-radius: 8px;
  padding: 7px 8px;
  overflow: hidden;
  border: 1px solid rgba(255,255,255,.16);
  box-shadow: 0 0 22px rgba(0,0,0,.24);
  z-index: 2;
}

.flight-block b {
  display: block;
  color: #06101f;
  font-size: 13px;
  white-space: nowrap;
}

.flight-block small {
  display: block;
  color: rgba(2,7,14,.8);
  font-size: 10px;
  margin-top: 2px;
  white-space: nowrap;
}

.closed-lane {
  position: absolute;
  inset: 0;
  background: repeating-linear-gradient(135deg, rgba(255,59,92,.24) 0 10px, rgba(255,59,92,.08) 10px 20px);
  display: flex;
  align-items: center;
  justify-content: center;
  color: #ffd1d9;
  font-size: 20px;
  font-weight: 900;
  letter-spacing: .14em;
  z-index: 3;
}

.alert-list {
  display: grid;
  gap: 9px;
}

.alert-card {
  border: 1px solid rgba(255,59,92,.35);
  background: linear-gradient(135deg, rgba(255,59,92,.16), rgba(8,21,36,.88));
  border-radius: 8px;
  padding: 10px 11px;
}

.alert-card.safe {
  border-color: rgba(51,245,155,.28);
  background: linear-gradient(135deg, rgba(51,245,155,.12), rgba(8,21,36,.9));
}

.alert-label {
  color: #ffc2cb;
  font-size: 11px;
  font-weight: 760;
  letter-spacing: .08em;
  text-transform: uppercase;
}

.alert-card.safe .alert-label {
  color: #aaffdb;
}

.alert-main {
  color: #f7fbff;
  font-size: 15px;
  font-weight: 780;
  margin-top: 3px;
}

.alert-detail {
  color: #a8c7d6;
  font-size: 12px;
  margin-top: 4px;
  line-height: 1.45;
}

.event-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 8px;
}

.manifest-table {
  width: 100%;
  border-collapse: collapse;
  overflow: hidden;
  border-radius: 8px;
  border: 1px solid rgba(99,232,255,.18);
}

.manifest-table th {
  color: #9fc7d9;
  font-size: 12px;
  text-align: left;
  padding: 9px 10px;
  background: rgba(99,232,255,.08);
  border-bottom: 1px solid rgba(99,232,255,.18);
}

.manifest-table td {
  color: #e8f7ff;
  font-size: 12px;
  padding: 8px 10px;
  border-bottom: 1px solid rgba(255,255,255,.06);
}

.risk-pill {
  display: inline-flex;
  align-items: center;
  border-radius: 999px;
  padding: 2px 8px;
  color: #06101f;
  font-weight: 780;
  font-size: 11px;
}

.log-line {
  color: #a8c7d6;
  font-size: 12px;
  line-height: 1.55;
  border-bottom: 1px solid rgba(255,255,255,.05);
  padding: 4px 0;
}

.empty-state {
  border: 1px solid rgba(255,59,92,.36);
  background: rgba(255,59,92,.12);
  color: #ffd1d9;
  border-radius: 8px;
  padding: 14px;
  font-weight: 760;
}

div.stButton > button {
  border-radius: 8px;
  border: 1px solid rgba(99,232,255,.35);
  background: linear-gradient(135deg, rgba(13, 44, 70, .94), rgba(5, 19, 32, .96));
  color: #eafaff;
  font-weight: 760;
  box-shadow: inset 0 0 22px rgba(99,232,255,.06);
}

div.stButton > button:hover {
  border-color: rgba(51,245,155,.72);
  color: #ffffff;
  box-shadow: 0 0 24px rgba(51,245,155,.18), inset 0 0 22px rgba(51,245,155,.06);
}

div.stDownloadButton > button,
[data-testid="stDownloadButton"] button {
  border-radius: 8px !important;
  border: 1px solid rgba(51,245,155,.48) !important;
  background:
    linear-gradient(135deg, rgba(19, 86, 84, .96), rgba(7, 29, 47, .98)) !important;
  color: #f4fffb !important;
  font-weight: 850 !important;
  box-shadow: 0 0 24px rgba(51,245,155,.14), inset 0 0 26px rgba(51,245,155,.08) !important;
}

div.stDownloadButton > button *,
[data-testid="stDownloadButton"] button * {
  color: #f4fffb !important;
  -webkit-text-fill-color: #f4fffb !important;
}

div.stDownloadButton > button:hover,
[data-testid="stDownloadButton"] button:hover {
  border-color: rgba(99,232,255,.75) !important;
  background:
    linear-gradient(135deg, rgba(32, 123, 116, .98), rgba(10, 47, 72, .98)) !important;
  color: #ffffff !important;
}

[data-testid="stExpander"] {
  border: 1px solid rgba(99,232,255,.26) !important;
  border-radius: 8px !important;
  background: linear-gradient(180deg, rgba(7, 22, 38, .94), rgba(3, 10, 20, .92)) !important;
  box-shadow: inset 0 0 30px rgba(99,232,255,.04) !important;
  overflow: hidden !important;
}

[data-testid="stExpander"] details {
  background: transparent !important;
}

[data-testid="stExpander"] summary {
  background:
    linear-gradient(135deg, rgba(13, 44, 70, .98), rgba(5, 19, 32, .98)) !important;
  border-bottom: 1px solid rgba(99,232,255,.2) !important;
  color: #eafaff !important;
  font-weight: 820 !important;
}

[data-testid="stExpander"] summary *,
[data-testid="stExpander"] [data-testid="stMarkdownContainer"],
[data-testid="stExpander"] [data-testid="stMarkdownContainer"] * {
  color: #eafaff !important;
  -webkit-text-fill-color: #eafaff !important;
}

[data-testid="stExpander"] svg {
  fill: #63e8ff !important;
}

[data-testid="stExpander"] [data-testid="stMarkdownContainer"] strong {
  color: #ffffff !important;
  -webkit-text-fill-color: #ffffff !important;
}

@media (max-width: 1100px) {
  .metric-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
  .brand-title {
    font-size: 28px;
  }
}
</style>
"""


def render_header(weather: str, runways: list[str], traffic_level: str) -> str:
    runway_text = ", ".join(runways) if runways else "NO RUNWAY"
    status = "AI SCHEDULER ONLINE" if runways else "AIRPORT HOLDING"
    return f"""
<div class="command-header">
  <div class="title-row">
    <div>
      <div class="brand-kicker">Emergency Air Traffic Command System</div>
      <div class="brand-title">SkyTower AI 空港智能调度塔台</div>
      <div class="brand-subtitle">跑道冲突预测 · 应急降落排序 · 可解释 AI 决策 · 塔台态势大屏</div>
    </div>
    <div class="system-badge">{esc(status)}<br>{esc(weather)} / {esc(traffic_level)} / {esc(runway_text)}</div>
  </div>
</div>
"""


def render_metrics(summary: dict, weather: str, runways: list[str], traffic_level: str) -> str:
    runway_text = f"{len(runways)} 条" if runways else "0 条"
    metrics = [
        ("等待航班", f"{summary['total']}", "AIRBORNE QUEUE"),
        ("可用跑道", runway_text, ", ".join(runways) if runways else "全部关闭"),
        ("最高风险", summary["top_risk"], "TOP RISK"),
        ("平均等待", f"{summary['avg_wait']} min", "MEAN DELAY"),
        ("安全评分", f"{summary['safety_score']}", "SYSTEM SCORE"),
        ("运行状态", weather, traffic_level),
    ]
    cards = []
    for label, value, note in metrics:
        cards.append(
            f"""
<div class="metric-card">
  <div class="metric-label">{esc(label)}</div>
  <div class="metric-value">{esc(value)}</div>
  <div class="metric-note">{esc(note)}</div>
</div>
"""
        )
    return '<div class="metric-grid">' + "".join(cards) + "</div>"


def render_radar(items: list[dict]) -> str:
    center = 230
    max_radius = 190
    max_distance = max([float(item.get("distance_nm", 1)) for item in items] + [60])
    blips = []

    for item in items:
        risk = item.get("risk", "正常")
        color = RISK_COLOR.get(risk, RISK_COLOR["正常"])
        glow = RISK_GLOW.get(risk, RISK_GLOW["正常"])
        radius = 34 + (float(item.get("distance_nm", 1)) / max_distance) * (max_radius - 34)
        angle = float(item.get("angle", 0.0))
        x = center + math.cos(angle) * radius
        y = center + math.sin(angle) * radius
        title = (
            f"{item.get('flight_no', '')} | {risk} | "
            f"{item.get('distance_nm', '?')}nm | fuel {item.get('fuel_min', '?')}min"
        )
        label_x = min(max(x + 9, 8), 406)
        label_y = min(max(y - 8, 18), 450)
        point_radius = 6 if risk == "危急" else 5
        blips.append(
            f"""
<g>
  <title>{esc(title)}</title>
  <circle cx="{x:.1f}" cy="{y:.1f}" r="{point_radius}" fill="{color}" opacity=".96">
    <animate attributeName="r" values="{point_radius};{point_radius + 4};{point_radius}" dur="1.8s" repeatCount="indefinite" />
  </circle>
  <circle cx="{x:.1f}" cy="{y:.1f}" r="{point_radius + 8}" fill="{glow}" opacity=".35" />
  <text x="{label_x:.1f}" y="{label_y:.1f}" fill="#dffaff" font-size="10" font-family="Arial">{esc(item.get('flight_no', ''))}</text>
</g>
"""
        )

    svg_markup = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 460" width="100%" height="420" role="img">
  <defs>
    <radialGradient id="radarBg">
      <stop offset="0%" stop-color="rgba(51,245,155,.16)" />
      <stop offset="64%" stop-color="rgba(51,245,155,.04)" />
      <stop offset="100%" stop-color="rgba(5,15,27,.12)" />
    </radialGradient>
    <filter id="glow">
      <feGaussianBlur stdDeviation="3.5" result="coloredBlur"/>
      <feMerge>
        <feMergeNode in="coloredBlur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>
  <rect width="460" height="460" fill="url(#radarBg)" />
  <circle cx="230" cy="230" r="42" fill="none" stroke="rgba(51,245,155,.24)" stroke-width="1" />
  <circle cx="230" cy="230" r="86" fill="none" stroke="rgba(51,245,155,.24)" stroke-width="1" />
  <circle cx="230" cy="230" r="130" fill="none" stroke="rgba(51,245,155,.24)" stroke-width="1" />
  <circle cx="230" cy="230" r="176" fill="none" stroke="rgba(51,245,155,.24)" stroke-width="1" />
  <line x1="20" y1="230" x2="440" y2="230" stroke="rgba(51,245,155,.18)" />
  <line x1="230" y1="20" x2="230" y2="440" stroke="rgba(51,245,155,.18)" />
  <line x1="82" y1="82" x2="378" y2="378" stroke="rgba(51,245,155,.12)" />
  <line x1="378" y1="82" x2="82" y2="378" stroke="rgba(51,245,155,.12)" />
  <g filter="url(#glow)">
    <line x1="230" y1="230" x2="230" y2="38" stroke="#33f59b" stroke-width="2" opacity=".75" />
  </g>
  <circle cx="230" cy="230" r="8" fill="#63e8ff" opacity=".92" />
  <text x="20" y="28" fill="#83a7ba" font-size="11" font-family="Arial">RANGE 60 NM</text>
  <text x="350" y="28" fill="#83a7ba" font-size="11" font-family="Arial">APP CTRL</text>
  {''.join(blips)}
</svg>
"""
    svg_src = base64.b64encode(svg_markup.encode("utf-8")).decode("ascii")

    return f"""
<div class="panel">
  <div class="panel-title"><span>雷达监控屏</span><span>LIVE APPROACH RADAR</span></div>
  <div class="radar-shell">
    <img class="radar-img" alt="SkyTower AI radar display" src="data:image/svg+xml;base64,{svg_src}">
  </div>
</div>
"""


def render_timeline(schedule: list[dict], runway_states: dict[str, bool]) -> str:
    max_time = max([int(item.get("landing_time", 0)) + int(item.get("interval", 3)) for item in schedule] + [30])
    max_time = max(30, min(max_time, 90))
    axis = "".join(f"<span>{i * 10}m</span>" for i in range(7))
    lanes = []

    for runway in ["18L", "18R"]:
        open_state = runway_states.get(runway, False)
        blocks = []
        for item in [entry for entry in schedule if entry.get("runway") == runway]:
            risk = item.get("risk", "正常")
            color = RISK_COLOR.get(risk, RISK_COLOR["正常"])
            left = 14 + (float(item["landing_time"]) / max_time) * 82
            width = max(7.5, (float(item.get("interval", 3)) / max_time) * 82)
            blocks.append(
                f"""
<div class="flight-block" style="left:{left:.2f}%; width:{width:.2f}%; background:linear-gradient(135deg, {color}, #dffaff);">
  <b>{esc(item['flight_no'])}</b>
  <small>{esc(item['landing_time'])}m / {esc(risk)}</small>
</div>
"""
            )

        closed = "" if open_state else '<div class="closed-lane">RUNWAY CLOSED</div>'
        lanes.append(
            f"""
<div class="runway-lane">
  <div class="runway-label">{esc(runway)}</div>
  <div class="runway-state">{'OPEN' if open_state else 'CLOSED'}</div>
  {''.join(blocks)}
  {closed}
</div>
"""
        )

    return f"""
<div class="panel timeline-shell">
  <div class="panel-title"><span>跑道调度时间轴</span><span>NEXT {max_time} MINUTES</span></div>
  <div class="timeline-axis">{axis}</div>
  {''.join(lanes)}
</div>
"""


def render_alert_center(schedule: list[dict], event_log: list[str]) -> str:
    if not schedule:
        cards = [
            """
<div class="alert-card">
  <div class="alert-label">RED ALERT</div>
  <div class="alert-main">当前无可用跑道</div>
  <div class="alert-detail">所有降落请求进入空中等待，建议立即恢复至少一条跑道。</div>
</div>
"""
        ]
    else:
        risks = sorted(
            schedule,
            key=lambda item: (RISK_LEVELS.index(item["risk"]), item["priority"]),
            reverse=True,
        )
        top = risks[:4]
        cards = []
        for item in top:
            safe_class = " safe" if item["risk"] == "正常" else ""
            label = "CLEAR" if item["risk"] == "正常" else "ALERT"
            emergency = EMERGENCY_LABEL.get(item.get("emergency", "normal"), "正常")
            cards.append(
                f"""
<div class="alert-card{safe_class}">
  <div class="alert-label">{esc(label)} / {esc(item['risk'])}</div>
  <div class="alert-main">{esc(item['flight_no'])} → {esc(item['runway'])} / T+{esc(item['landing_time'])}m</div>
  <div class="alert-detail">{esc(emergency)}；油量 {esc(item['fuel_min'])} 分钟；优先级 {esc(item['priority'])}</div>
</div>
"""
            )

    recent_log = event_log[-4:] if event_log else ["系统初始化完成，等待塔台指令。"]
    logs = "".join(f'<div class="log-line">{esc(line)}</div>' for line in reversed(recent_log))
    return f"""
<div class="panel">
  <div class="panel-title"><span>AI 决策与警报中心</span><span>TACTICAL ADVISORY</span></div>
  <div class="alert-list">{''.join(cards)}</div>
</div>
<div class="panel">
  <div class="panel-title"><span>实时事件日志</span><span>EVENT STREAM</span></div>
  {logs}
</div>
"""


def render_manifest(schedule: list[dict]) -> str:
    if not schedule:
        return '<div class="empty-state">当前没有可执行的降落序列。请至少开放一条跑道。</div>'

    rows = []
    for item in schedule:
        color = RISK_COLOR.get(item["risk"], RISK_COLOR["正常"])
        rows.append(
            f"""
<tr>
  <td>{esc(item['sequence'])}</td>
  <td><b>{esc(item['flight_no'])}</b></td>
  <td>{esc(item['aircraft_type'])}</td>
  <td>{esc(EMERGENCY_LABEL.get(item.get('emergency', 'normal'), '正常'))}</td>
  <td>{esc(item['runway'])}</td>
  <td>{esc(item['landing_time'])} min</td>
  <td>{esc(item['fuel_min'])} min</td>
  <td><span class="risk-pill" style="background:{color};">{esc(item['risk'])}</span></td>
  <td>{esc(item['priority'])}</td>
</tr>
"""
        )

    return f"""
<table class="manifest-table">
  <thead>
    <tr>
      <th>#</th><th>航班</th><th>机型</th><th>状态</th><th>跑道</th>
      <th>降落时间</th><th>油量</th><th>风险</th><th>优先级</th>
    </tr>
  </thead>
  <tbody>{''.join(rows)}</tbody>
</table>
"""


def render_decision_brief(schedule: list[dict]) -> str:
    if not schedule:
        return '<div class="empty-state">AI 无法生成方案：跑道资源不可用。</div>'

    entries = []
    for item in schedule[:6]:
        entries.append(
            f"""
<div class="alert-card{' safe' if item['risk'] == '正常' else ''}">
  <div class="alert-label">AI DECISION #{esc(item['sequence'])}</div>
  <div class="alert-detail">{esc(item['reason'])}</div>
</div>
"""
        )
    return '<div class="alert-list">' + "".join(entries) + "</div>"


def _render_tower_scene_legacy_canvas(
    schedule: list[dict],
    weather: str,
    traffic_level: str,
    runway_states: dict[str, bool],
) -> str:
    payload = {
        "weather": weather,
        "traffic": traffic_level,
        "runways": runway_states,
        "flights": [
            {
                "flight_no": item.get("flight_no", ""),
                "runway": item.get("runway", "18L"),
                "risk": item.get("risk", "normal"),
                "landing_time": item.get("landing_time", 0),
                "aircraft_type": item.get("aircraft_type", "Medium"),
            }
            for item in schedule[:16]
        ],
    }
    state_json = json.dumps(payload, ensure_ascii=False)

    return f"""
<div class="tower-scene-shell">
  <canvas id="towerSceneCanvas"></canvas>
  <div class="scene-hud scene-hud-left">
    <div class="scene-kicker">TOWER WINDOW VIEW</div>
    <div class="scene-title">固定塔台视角 · 实时起降模拟</div>
    <div class="scene-meta">天气：{esc(weather)} / 流量：{esc(traffic_level)}</div>
  </div>
  <div class="scene-hud scene-hud-right">
    <div>18L：{esc('OPEN' if runway_states.get('18L') else 'CLOSED')}</div>
    <div>18R：{esc('OPEN' if runway_states.get('18R') else 'CLOSED')}</div>
    <div>高帧率 Canvas 动画</div>
  </div>
</div>
<style>
  html, body {{
    margin: 0;
    background: #020711;
    overflow: hidden;
  }}
  .tower-scene-shell {{
    position: relative;
    height: 735px;
    border: 1px solid rgba(99,232,255,.25);
    border-radius: 8px;
    overflow: hidden;
    background: #06101f;
    box-shadow: inset 0 0 65px rgba(99,232,255,.05), 0 18px 60px rgba(0,0,0,.36);
  }}
  #towerSceneCanvas {{
    display: block;
    width: 100%;
    height: 100%;
  }}
  .scene-hud {{
    position: absolute;
    top: 18px;
    padding: 13px 15px;
    border: 1px solid rgba(99,232,255,.28);
    border-radius: 8px;
    background: rgba(3, 12, 23, .58);
    color: #eafaff;
    font-family: Arial, "Microsoft YaHei", sans-serif;
    backdrop-filter: blur(8px);
    box-shadow: inset 0 0 26px rgba(99,232,255,.06);
  }}
  .scene-hud-left {{ left: 18px; }}
  .scene-hud-right {{
    right: 18px;
    font-size: 12px;
    line-height: 1.65;
    color: #bfefff;
  }}
  .scene-kicker {{
    color: #63e8ff;
    letter-spacing: .22em;
    font-size: 11px;
    font-weight: 800;
  }}
  .scene-title {{
    margin-top: 5px;
    font-size: 20px;
    font-weight: 900;
  }}
  .scene-meta {{
    margin-top: 5px;
    color: #a9c9d8;
    font-size: 12px;
  }}
</style>
<script>
(() => {{
  const state = {state_json};
  const canvas = document.getElementById("towerSceneCanvas");
  const ctx = canvas.getContext("2d", {{ alpha: false }});
  const DPR = Math.min(window.devicePixelRatio || 1, 2);
  let W = 1200;
  let H = 735;
  let rain = [];
  let fog = [];
  let heat = [];
  const weather = state.weather || "晴天";
  const traffic = state.traffic || "正常";
  const flights = state.flights.length ? state.flights : [
    {{ flight_no: "CA982", runway: "18L", risk: "正常", landing_time: 0, aircraft_type: "Medium" }},
    {{ flight_no: "MU5137", runway: "18R", risk: "正常", landing_time: 4, aircraft_type: "Heavy" }}
  ];

  function hasAny(value, names) {{
    return names.some(name => String(value).includes(name));
  }}
  function isStorm() {{ return hasAny(weather, ["雷暴", "storm", "Storm"]); }}
  function isRain() {{ return hasAny(weather, ["暴雨", "雷暴", "rain", "storm"]); }}
  function isFog() {{ return hasAny(weather, ["低能见度", "fog", "Fog"]); }}
  function isWind() {{ return hasAny(weather, ["大风", "wind", "Wind"]); }}
  function isClear() {{ return !isRain() && !isFog() && !isWind(); }}
  function trafficFactor() {{
    if (hasAny(traffic, ["极限", "heavy", "busy"])) return 1.4;
    if (hasAny(traffic, ["繁忙", "busy"])) return 1.18;
    return 1;
  }}

  function resize() {{
    const rect = canvas.parentElement.getBoundingClientRect();
    W = Math.max(900, Math.floor(rect.width));
    H = Math.max(620, Math.floor(rect.height));
    canvas.width = Math.floor(W * DPR);
    canvas.height = Math.floor(H * DPR);
    canvas.style.width = W + "px";
    canvas.style.height = H + "px";
    ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
    seedParticles();
  }}

  function seedParticles() {{
    rain = Array.from({{ length: isRain() ? 240 : 70 }}, () => ({{
      x: Math.random() * W,
      y: Math.random() * H,
      l: 18 + Math.random() * 34,
      v: 650 + Math.random() * 720,
      drift: isWind() ? 260 : 120
    }}));
    fog = Array.from({{ length: isFog() ? 46 : 14 }}, () => ({{
      x: Math.random() * W,
      y: 90 + Math.random() * 440,
      r: 80 + Math.random() * 180,
      v: 12 + Math.random() * 28,
      a: .025 + Math.random() * .05
    }}));
    heat = Array.from({{ length: 42 }}, () => ({{
      x: W * .3 + Math.random() * W * .42,
      y: H * .58 + Math.random() * H * .26,
      a: Math.random() * Math.PI * 2
    }}));
  }}

  function lerp(a, b, t) {{ return a + (b - a) * t; }}
  function clamp(v, a, b) {{ return Math.max(a, Math.min(b, v)); }}
  function runwayCenter(runway) {{
    return runway === "18R" ? W * .61 : W * .48;
  }}
  function runwayOpen(runway) {{
    return state.runways && state.runways[runway] !== false;
  }}

  function drawSky(t) {{
    let top = "#74b8e7", mid = "#b9d7e6", low = "#d7d3bd";
    if (isRain()) {{ top = "#26394b"; mid = "#53606a"; low = "#73746d"; }}
    if (isStorm()) {{ top = "#121a2b"; mid = "#313847"; low = "#585953"; }}
    if (isFog()) {{ top = "#b2bdc1"; mid = "#c2c9c9"; low = "#d5d3c9"; }}
    if (isWind()) {{ top = "#597d9f"; mid = "#95aebe"; low = "#c2c0ad"; }}
    const g = ctx.createLinearGradient(0, 0, 0, H * .72);
    g.addColorStop(0, top);
    g.addColorStop(.48, mid);
    g.addColorStop(1, low);
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, W, H);

    drawClouds(t);
    if (isClear()) drawSun(t);
    if (isStorm() && Math.sin(t * 1.7) > .965) drawLightning(t);
  }}

  function drawSun(t) {{
    const x = W * .82, y = H * .16;
    const glow = ctx.createRadialGradient(x, y, 10, x, y, 120);
    glow.addColorStop(0, "rgba(255,235,156,.78)");
    glow.addColorStop(1, "rgba(255,235,156,0)");
    ctx.fillStyle = glow;
    ctx.beginPath();
    ctx.arc(x, y, 120, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#ffe89d";
    ctx.beginPath();
    ctx.arc(x, y, 28 + Math.sin(t) * 2, 0, Math.PI * 2);
    ctx.fill();
  }}

  function drawClouds(t) {{
    const dark = isRain() || isStorm();
    const count = isRain() ? 11 : 7;
    for (let i = 0; i < count; i++) {{
      const x = ((i * 210 + t * (18 + i * 2)) % (W + 280)) - 160;
      const y = 65 + (i % 4) * 38 + Math.sin(t * .45 + i) * 8;
      const s = 1.05 + (i % 3) * .24;
      ctx.fillStyle = dark ? `rgba(${{38+i*7}},${{45+i*5}},${{56+i*4}},.72)` : "rgba(255,255,255,.46)";
      cloud(x, y, 78 * s, 28 * s);
    }}
  }}

  function cloud(x, y, w, h) {{
    ctx.beginPath();
    ctx.ellipse(x, y, w * .44, h, 0, 0, Math.PI * 2);
    ctx.ellipse(x + w * .3, y + 2, w * .42, h * .9, 0, 0, Math.PI * 2);
    ctx.ellipse(x - w * .28, y + 5, w * .34, h * .78, 0, 0, Math.PI * 2);
    ctx.fill();
  }}

  function drawLightning(t) {{
    const x = W * (.28 + (Math.sin(t * 3.1) + 1) * .22);
    ctx.strokeStyle = "rgba(220,245,255,.92)";
    ctx.lineWidth = 3;
    ctx.shadowColor = "#bff6ff";
    ctx.shadowBlur = 22;
    ctx.beginPath();
    ctx.moveTo(x, 90);
    ctx.lineTo(x + 28, 160);
    ctx.lineTo(x - 4, 158);
    ctx.lineTo(x + 42, 250);
    ctx.lineTo(x + 13, 232);
    ctx.lineTo(x + 50, 334);
    ctx.stroke();
    ctx.shadowBlur = 0;
  }}

  function drawAirport(t) {{
    const horizon = H * .43;
    ctx.fillStyle = isRain() ? "#314833" : "#47673d";
    ctx.fillRect(0, horizon, W, H - horizon);

    // distant terminal and hangars
    ctx.fillStyle = isFog() ? "rgba(105,115,118,.55)" : "rgba(44,59,68,.78)";
    ctx.fillRect(W * .08, horizon - 45, W * .34, 45);
    ctx.fillRect(W * .62, horizon - 38, W * .26, 38);
    ctx.fillStyle = "rgba(152,210,225,.42)";
    for (let i = 0; i < 18; i++) ctx.fillRect(W * .095 + i * 18, horizon - 34, 10, 8);

    drawRunway("18L", W * .47, horizon, t);
    drawRunway("18R", W * .61, horizon, t);
    drawTaxiways(horizon);
    drawTowerWindow();
    drawWindsock(t, horizon);
  }}

  function drawRunway(name, cx, horizon, t) {{
    const open = runwayOpen(name);
    const nearW = W * .18;
    const farW = W * .035;
    const topY = horizon + 18;
    const bottomY = H + 52;
    const poly = [
      [cx - farW, topY],
      [cx + farW, topY],
      [cx + nearW, bottomY],
      [cx - nearW, bottomY]
    ];
    const g = ctx.createLinearGradient(0, topY, 0, bottomY);
    g.addColorStop(0, open ? "#303842" : "#291820");
    g.addColorStop(1, open ? "#151a22" : "#1f1118");
    ctx.fillStyle = g;
    polygon(poly);
    ctx.fill();
    ctx.strokeStyle = open ? "rgba(190,230,245,.32)" : "rgba(255,70,100,.44)";
    ctx.lineWidth = 2;
    ctx.stroke();

    for (let i = 0; i < 11; i++) {{
      const p = i / 10;
      const y = lerp(topY + 22, bottomY - 42, p);
      const w = lerp(5, 22, p);
      const h = lerp(10, 34, p);
      ctx.fillStyle = open ? "rgba(235,245,238,.75)" : "rgba(255,90,120,.45)";
      ctx.fillRect(cx - w / 2, y, w, h);
    }}

    for (let side of [-1, 1]) {{
      for (let i = 0; i < 17; i++) {{
        const p = i / 16;
        const y = lerp(topY, bottomY - 20, p);
        const edge = lerp(farW, nearW, p);
        ctx.fillStyle = open ? (i % 2 ? "#98fff1" : "#f6ffd7") : "#ff5b76";
        ctx.globalAlpha = .45 + Math.sin(t * 7 + i) * .08;
        ctx.beginPath();
        ctx.arc(cx + side * edge, y, lerp(1.5, 4.2, p), 0, Math.PI * 2);
        ctx.fill();
      }}
    }}
    ctx.globalAlpha = 1;
    ctx.fillStyle = "rgba(235,250,255,.72)";
    ctx.font = "bold 22px Arial";
    ctx.fillText(name, cx - 23, bottomY - 78);

    if (!open) {{
      ctx.fillStyle = "rgba(255,59,92,.2)";
      polygon(poly);
      ctx.fill();
      ctx.fillStyle = "rgba(255,210,220,.9)";
      ctx.font = "bold 18px Arial";
      ctx.fillText("CLOSED", cx - 42, H * .68);
    }}
  }}

  function drawTaxiways(horizon) {{
    ctx.strokeStyle = "rgba(31,36,31,.68)";
    ctx.lineWidth = 18;
    ctx.beginPath();
    ctx.moveTo(W * .05, H * .72);
    ctx.bezierCurveTo(W * .28, H * .62, W * .38, H * .54, W * .48, horizon + 56);
    ctx.moveTo(W * .95, H * .66);
    ctx.bezierCurveTo(W * .76, H * .58, W * .69, H * .52, W * .61, horizon + 54);
    ctx.stroke();
    ctx.strokeStyle = "rgba(247,200,73,.75)";
    ctx.lineWidth = 2;
    ctx.setLineDash([16, 14]);
    ctx.stroke();
    ctx.setLineDash([]);
  }}

  function drawTowerWindow() {{
    ctx.strokeStyle = "rgba(190,235,255,.16)";
    ctx.lineWidth = 12;
    ctx.strokeRect(8, 8, W - 16, H - 16);
    ctx.strokeStyle = "rgba(3,9,18,.56)";
    ctx.lineWidth = 22;
    ctx.beginPath();
    ctx.moveTo(W * .18, 0);
    ctx.lineTo(W * .23, H);
    ctx.moveTo(W * .82, 0);
    ctx.lineTo(W * .76, H);
    ctx.stroke();
  }}

  function drawWindsock(t, horizon) {{
    const x = W * .86, y = horizon + 55;
    ctx.strokeStyle = "#d7e8ee";
    ctx.lineWidth = 4;
    ctx.beginPath();
    ctx.moveTo(x, y);
    ctx.lineTo(x, y - 82);
    ctx.stroke();
    const wind = isWind() || isStorm();
    const len = wind ? 82 : 52;
    const flap = Math.sin(t * 7) * (wind ? 12 : 5);
    ctx.fillStyle = "#ff4d5f";
    ctx.beginPath();
    ctx.moveTo(x, y - 80);
    ctx.quadraticCurveTo(x + len * .52, y - 98 + flap, x + len, y - 74 + flap * .3);
    ctx.quadraticCurveTo(x + len * .48, y - 69 + flap, x, y - 64);
    ctx.closePath();
    ctx.fill();
    ctx.fillStyle = "#f6f6f6";
    ctx.fillRect(x + 16, y - 79, 12, 18);
    ctx.fillRect(x + 44, y - 83 + flap * .15, 12, 18);
  }}

  function polygon(points) {{
    ctx.beginPath();
    points.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]));
    ctx.closePath();
  }}

  function drawAircrafts(t) {{
    const speed = .044 * trafficFactor();
    flights.forEach((f, i) => {{
      const lane = f.runway === "18R" ? "18R" : "18L";
      const open = runwayOpen(lane);
      const kind = i % 4 === 1 ? "takeoff" : "landing";
      let p = (t * speed + i * .155) % 1;
      if (!open) p = (t * speed * .35 + i * .19) % 1;

      if (kind === "landing" && open) {{
        drawLandingPlane(f, lane, p, i);
      }} else if (kind === "takeoff" && open) {{
        drawTakeoffPlane(f, lane, p, i);
      }} else {{
        drawHoldingPlane(f, p, i);
      }}
    }});
  }}

  function drawLandingPlane(f, runway, p, i) {{
    const cx = runwayCenter(runway);
    const horizon = H * .43;
    const x = lerp(cx + (i % 2 ? -W * .18 : W * .16), cx, Math.pow(p, .82));
    const y = lerp(120 + (i % 3) * 28, H * .82, Math.pow(p, 1.18));
    const s = lerp(.26, 1.65, Math.pow(p, 1.35));
    drawPlane(x, y, s, 0, f, p > .78 ? .98 : .7);
    drawApproachLights(cx, p);
  }}

  function drawTakeoffPlane(f, runway, p, i) {{
    const cx = runwayCenter(runway);
    const x = lerp(cx, cx + (i % 2 ? W * .14 : -W * .12), p);
    const y = lerp(H * .82, H * .24, Math.pow(p, .82));
    const s = lerp(1.42, .34, p);
    drawPlane(x, y, s, -0.08, f, .82);
  }}

  function drawHoldingPlane(f, p, i) {{
    const r = W * (.18 + (i % 3) * .045);
    const x = W * .52 + Math.cos(p * Math.PI * 2) * r;
    const y = H * .25 + Math.sin(p * Math.PI * 2) * r * .22;
    drawPlane(x, y, .32, .08, f, .45);
  }}

  function drawApproachLights(cx, p) {{
    if (p < .58) return;
    for (let i = 0; i < 5; i++) {{
      ctx.fillStyle = `rgba(255,248,190,${{.2 + p * .6}})`;
      ctx.beginPath();
      ctx.arc(cx + (i - 2) * 16, H * .52 + i * 3, 3.5, 0, Math.PI * 2);
      ctx.fill();
    }}
  }}

  function drawPlane(x, y, s, rot, f, alpha) {{
    ctx.save();
    ctx.translate(x, y);
    ctx.rotate(rot);
    ctx.scale(s, s);
    ctx.globalAlpha = clamp(alpha, .18, 1);
    const risk = String(f.risk || "");
    ctx.shadowColor = risk.includes("危") || risk.includes("高") ? "#ff3b5c" : "#dffaff";
    ctx.shadowBlur = risk.includes("危") || risk.includes("高") ? 16 : 8;
    ctx.fillStyle = risk.includes("危") ? "#ffd8df" : "#eef8ff";
    ctx.strokeStyle = "rgba(5,15,25,.55)";
    ctx.lineWidth = 1.2;

    ctx.beginPath();
    ctx.moveTo(0, -34);
    ctx.quadraticCurveTo(13, -12, 9, 26);
    ctx.quadraticCurveTo(0, 38, -9, 26);
    ctx.quadraticCurveTo(-13, -12, 0, -34);
    ctx.fill();
    ctx.stroke();
    ctx.fillStyle = "#d7ecf5";
    ctx.beginPath();
    ctx.moveTo(-9, -5);
    ctx.lineTo(-58, 19);
    ctx.lineTo(-12, 27);
    ctx.closePath();
    ctx.fill();
    ctx.beginPath();
    ctx.moveTo(9, -5);
    ctx.lineTo(58, 19);
    ctx.lineTo(12, 27);
    ctx.closePath();
    ctx.fill();
    ctx.fillStyle = "#c4dce8";
    ctx.fillRect(-22, 25, 14, 20);
    ctx.fillRect(8, 25, 14, 20);
    ctx.fillStyle = "#84dfff";
    ctx.fillRect(-3, -22, 6, 28);

    ctx.shadowBlur = 0;
    ctx.globalAlpha = 1;
    ctx.fillStyle = "rgba(2,8,16,.72)";
    ctx.fillRect(18, -18, 54, 17);
    ctx.fillStyle = "#eafaff";
    ctx.font = "bold 10px Arial";
    ctx.fillText(String(f.flight_no || "FLT"), 22, -6);
    ctx.restore();
  }}

  function drawWeather(t, dt) {{
    if (isRain()) {{
      ctx.strokeStyle = isStorm() ? "rgba(190,220,255,.68)" : "rgba(210,235,255,.58)";
      ctx.lineWidth = isStorm() ? 1.4 : 1;
      for (const r of rain) {{
        ctx.beginPath();
        ctx.moveTo(r.x, r.y);
        ctx.lineTo(r.x - r.drift * .045, r.y + r.l);
        ctx.stroke();
        r.x -= r.drift * dt;
        r.y += r.v * dt;
        if (r.y > H + 40 || r.x < -80) {{
          r.x = Math.random() * (W + 80);
          r.y = -40;
        }}
      }}
      ctx.fillStyle = "rgba(220,235,245,.08)";
      ctx.fillRect(0, H * .58, W, H * .42);
    }}

    if (isFog()) {{
      for (const f of fog) {{
        ctx.fillStyle = `rgba(225,233,233,${{f.a}})`;
        ctx.beginPath();
        ctx.ellipse(f.x, f.y, f.r, f.r * .23, 0, 0, Math.PI * 2);
        ctx.fill();
        f.x += f.v * dt;
        if (f.x - f.r > W) f.x = -f.r;
      }}
      ctx.fillStyle = "rgba(225,232,232,.34)";
      ctx.fillRect(0, 0, W, H);
    }}

    if (isWind() && !isRain()) {{
      ctx.strokeStyle = "rgba(225,245,255,.2)";
      ctx.lineWidth = 1;
      for (let i = 0; i < 34; i++) {{
        const y = 80 + ((i * 47 + t * 130) % (H - 160));
        const x = (i * 137 + t * 260) % (W + 200) - 100;
        ctx.beginPath();
        ctx.moveTo(x, y);
        ctx.bezierCurveTo(x + 44, y - 12, x + 86, y + 10, x + 140, y - 3);
        ctx.stroke();
      }}
    }}

    // subtle runway shimmer / wet reflections
    if (isRain() || isClear()) {{
      for (const h of heat) {{
        h.a += dt * (isRain() ? 1.5 : 2.3);
        ctx.fillStyle = isRain() ? "rgba(180,220,235,.035)" : "rgba(255,255,255,.025)";
        ctx.fillRect(h.x + Math.sin(h.a) * 8, h.y, 32, 2);
      }}
    }}
  }}

  function frame(ms) {{
    const t = ms / 1000;
    const dt = Math.min(.035, (frame.last ? t - frame.last : .016));
    frame.last = t;
    drawSky(t);
    drawAirport(t);
    drawAircrafts(t);
    drawWeather(t, dt);
    requestAnimationFrame(frame);
  }}

  window.addEventListener("resize", resize);
  resize();
  requestAnimationFrame(frame);
}})();
</script>
"""
def _render_tower_scene_reference_assets(
    schedule: list[dict],
    weather: str,
    traffic_level: str,
    runway_states: dict[str, bool],
) -> str:
    """Render the final tower scene with user-provided reference images."""
    payload = {
        "weather": weather,
        "traffic": traffic_level,
        "runways": runway_states,
        "flights": [
            {
                "flight_no": item.get("flight_no", ""),
                "runway": item.get("runway", "18L"),
                "risk": item.get("risk", "正常"),
                "landing_time": item.get("landing_time", 0),
                "aircraft_type": item.get("aircraft_type", "Medium"),
            }
            for item in schedule[:25]
        ],
    }
    state_json = json.dumps(payload, ensure_ascii=False)
    background_json = json.dumps(asset_data_uri("assets/tower_view.png"))
    aircraft_json = json.dumps(asset_data_uri("assets/landing_aircraft.png"))
    open_18l = "OPEN" if runway_states.get("18L") else "CLOSED"
    open_18r = "OPEN" if runway_states.get("18R") else "CLOSED"
    traffic_speed = 1.0
    if "极限" in str(traffic_level) or "heavy" in str(traffic_level):
        traffic_speed = 1.72
    elif "繁忙" in str(traffic_level) or "busy" in str(traffic_level):
        traffic_speed = 1.34
    weather_speed = 1.18
    weather_text = str(weather)
    if "低能见度" in weather_text or "fog" in weather_text:
        weather_speed = 0.66
    elif "雷暴" in weather_text or "storm" in weather_text:
        weather_speed = 0.72
    elif "暴雨" in weather_text or "rain" in weather_text:
        weather_speed = 0.88
    elif "大风" in weather_text or "wind" in weather_text:
        weather_speed = 1.08
    speed_label = f"{traffic_speed * weather_speed:.2f}x"

    return f"""
<div class="tower-real-shell">
  <canvas id="towerSceneCanvas"></canvas>
  <div class="real-hud real-hud-left">
    <div class="real-kicker">REAL TOWER CAMERA / SPRITE LANDING</div>
    <div class="real-title">高清塔台视角 · 真实飞机降落模拟</div>
    <div class="real-meta">天气：{esc(weather)} / 流量：{esc(traffic_level)} / 贴图：参考图飞机实时旋转位移</div>
  </div>
  <div class="real-hud real-hud-right">
    <div>18L：{esc(open_18l)}</div>
    <div>18R：{esc(open_18r)}</div>
    <div>速度倍率：{esc(speed_label)}</div>
    <div>Canvas 2D / image sprite / requestAnimationFrame</div>
  </div>
</div>
<style>
  html, body {{
    margin: 0;
    overflow: hidden;
    background: #050b14;
    font-family: Arial, "Microsoft YaHei", sans-serif;
  }}
  .tower-real-shell {{
    position: relative;
    height: 720px;
    border: 1px solid rgba(99,232,255,.28);
    border-radius: 8px;
    overflow: hidden;
    background: #050b14;
    box-shadow: inset 0 0 80px rgba(99,232,255,.04), 0 24px 80px rgba(0,0,0,.42);
  }}
  #towerSceneCanvas {{
    width: 100%;
    height: 100%;
    display: block;
  }}
  .real-hud {{
    position: absolute;
    z-index: 10;
    top: 18px;
    padding: 14px 16px;
    border: 1px solid rgba(190,230,245,.23);
    border-radius: 8px;
    background: rgba(7, 15, 24, .58);
    color: #effbff;
    backdrop-filter: blur(10px);
    box-shadow: 0 12px 38px rgba(0,0,0,.28), inset 0 0 24px rgba(99,232,255,.04);
  }}
  .real-hud-left {{ left: 18px; max-width: 430px; }}
  .real-hud-right {{
    right: 18px;
    font-size: 12px;
    line-height: 1.65;
    color: #d7f8ff;
  }}
  .real-kicker {{
    color: #77e8ff;
    font-weight: 900;
    letter-spacing: .18em;
    font-size: 10px;
  }}
  .real-title {{
    margin-top: 6px;
    font-size: 21px;
    font-weight: 950;
    text-shadow: 0 0 18px rgba(0,0,0,.46);
  }}
  .real-meta {{
    margin-top: 6px;
    color: #d7e8ee;
    font-size: 12px;
  }}
</style>
<script>
(() => {{
  const state = {state_json};
  const backgroundSrc = {background_json};
  const aircraftSrc = {aircraft_json};
  const canvas = document.getElementById("towerSceneCanvas");
  const ctx = canvas.getContext("2d", {{ alpha: false, desynchronized: true }});
  const DPR = Math.min(window.devicePixelRatio || 1, 2);
  const bg = new Image();
  const aircraft = new Image();
  let bgReady = false;
  let aircraftReady = false;
  let W = 1280;
  let H = 720;
  let rain = [];
  let fogBands = [];
  let glassDrops = [];
  let runwayLights = [];
  let lastApproachPhase = null;
  let lastPrimaryFlight = null;

  if (backgroundSrc) {{
    bg.onload = () => {{ bgReady = true; }};
    bg.src = backgroundSrc;
  }}
  if (aircraftSrc) {{
    aircraft.onload = () => {{ aircraftReady = true; }};
    aircraft.src = aircraftSrc;
  }}

  function hasAny(value, names) {{
    const text = String(value || "");
    return names.some((name) => text.includes(name));
  }}
  function isStorm() {{ return hasAny(state.weather, ["雷暴", "storm", "Storm"]); }}
  function isRain() {{ return hasAny(state.weather, ["暴雨", "雷暴", "rain", "storm"]); }}
  function isFog() {{ return hasAny(state.weather, ["低能见度", "fog", "Fog"]); }}
  function isWind() {{ return hasAny(state.weather, ["大风", "wind", "Wind"]); }}
  function isClear() {{ return !isRain() && !isFog() && !isWind(); }}
  function trafficFactor() {{
    if (hasAny(state.traffic, ["极限", "heavy"])) return 1.72;
    if (hasAny(state.traffic, ["繁忙", "busy"])) return 1.34;
    return 1;
  }}
  function weatherSpeedFactor() {{
    if (isFog()) return .66;
    if (isStorm()) return .72;
    if (isRain()) return .88;
    if (isWind()) return 1.08;
    return 1.18;
  }}
  function motionFactor() {{
    return trafficFactor() * weatherSpeedFactor();
  }}
  function runwayOpen(name) {{
    return !state.runways || state.runways[name] !== false;
  }}
  function lerp(a, b, p) {{ return a + (b - a) * p; }}
  function clamp(v, a, b) {{ return Math.max(a, Math.min(b, v)); }}
  function easeInOut(p) {{
    return p < .5 ? 2 * p * p : 1 - Math.pow(-2 * p + 2, 2) / 2;
  }}

  function resize() {{
    const rect = canvas.parentElement.getBoundingClientRect();
    W = Math.max(960, Math.floor(rect.width));
    H = Math.max(620, Math.floor(rect.height));
    canvas.width = Math.floor(W * DPR);
    canvas.height = Math.floor(H * DPR);
    canvas.style.width = W + "px";
    canvas.style.height = H + "px";
    ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
    seedAtmosphere();
  }}

  function seedAtmosphere() {{
    const rainCount = isStorm() ? 240 : isRain() ? 190 : 42;
    rain = Array.from({{ length: rainCount }}, () => ({{
      x: Math.random() * W,
      y: Math.random() * H,
      len: 18 + Math.random() * 54,
      speed: 520 + Math.random() * 650,
      drift: isWind() || isStorm() ? 235 : 115,
      alpha: .08 + Math.random() * .16
    }}));
    fogBands = Array.from({{ length: isFog() ? 42 : 16 }}, () => ({{
      x: Math.random() * W,
      y: H * (.18 + Math.random() * .52),
      w: 170 + Math.random() * 460,
      h: 24 + Math.random() * 82,
      v: 8 + Math.random() * 18,
      a: isFog() ? .055 + Math.random() * .075 : .012 + Math.random() * .02
    }}));
    glassDrops = Array.from({{ length: isRain() || isFog() ? 120 : 28 }}, () => ({{
      x: Math.random() * W,
      y: Math.random() * H,
      len: 24 + Math.random() * 110,
      speed: 9 + Math.random() * 52,
      alpha: .055 + Math.random() * .14
    }}));
    runwayLights = Array.from({{ length: 30 }}, (_, i) => ({{
      p: i / 29,
      blink: Math.random() * Math.PI * 2
    }}));
  }}

  function drawBackground(t) {{
    if (!bgReady) {{
      const g = ctx.createLinearGradient(0, 0, 0, H);
      g.addColorStop(0, "#59646b");
      g.addColorStop(1, "#101820");
      ctx.fillStyle = g;
      ctx.fillRect(0, 0, W, H);
      return;
    }}
    const iw = bg.naturalWidth || 1;
    const ih = bg.naturalHeight || 1;
    const imageRatio = iw / ih;
    const canvasRatio = W / H;
    let sx = 0;
    let sy = 0;
    let sw = iw;
    let sh = ih;
    if (imageRatio > canvasRatio) {{
      sh = ih;
      sw = ih * canvasRatio;
      sx = (iw - sw) * .5;
    }} else {{
      sw = iw;
      sh = iw / canvasRatio;
      sy = (ih - sh) * .46;
    }}

    ctx.save();
    if (isStorm()) {{
      ctx.filter = "brightness(0.62) contrast(1.18) saturate(0.76)";
    }} else if (isRain()) {{
      ctx.filter = "brightness(0.76) contrast(1.12) saturate(0.86)";
    }} else if (isFog()) {{
      ctx.filter = "brightness(0.98) contrast(0.72) saturate(0.62) blur(0.8px)";
    }} else if (isClear()) {{
      ctx.filter = "brightness(1.04) contrast(1.02) saturate(1.03)";
    }} else {{
      ctx.filter = "brightness(0.96) contrast(1.08) saturate(0.92)";
    }}
    ctx.drawImage(bg, sx, sy, sw, sh, 0, 0, W, H);
    ctx.restore();

    const tint = ctx.createLinearGradient(0, 0, 0, H);
    if (isStorm()) {{
      tint.addColorStop(0, "rgba(4,8,14,.48)");
      tint.addColorStop(.56, "rgba(10,16,24,.16)");
      tint.addColorStop(1, "rgba(0,3,7,.30)");
    }} else if (isFog()) {{
      tint.addColorStop(0, "rgba(225,232,232,.34)");
      tint.addColorStop(.6, "rgba(225,232,232,.21)");
      tint.addColorStop(1, "rgba(184,191,190,.12)");
    }} else {{
      tint.addColorStop(0, "rgba(7,12,18,.10)");
      tint.addColorStop(1, "rgba(0,0,0,.08)");
    }}
    ctx.fillStyle = tint;
    ctx.fillRect(0, 0, W, H);

    if (isStorm() && Math.sin(t * 1.7) > .976) {{
      ctx.fillStyle = "rgba(225,240,255,.18)";
      ctx.fillRect(0, 0, W, H);
      drawLightning(t);
    }}
  }}

  function drawRunwayGuidance(t) {{
    const open18L = runwayOpen("18L");
    const open18R = runwayOpen("18R");
    drawGuidanceLine("18L", W * .04, H * .585, W * .96, H * .552, open18L, t, .72);
    drawGuidanceLine("18R", W * .07, H * .684, W * .98, H * .632, open18R, t, .94);
  }}

  function drawGuidanceLine(name, x1, y1, x2, y2, open, t, intensity) {{
    ctx.save();
    ctx.globalCompositeOperation = "screen";
    ctx.strokeStyle = open ? "rgba(135,255,232,.08)" : "rgba(255,70,110,.52)";
    ctx.lineWidth = open ? 1.2 : 3;
    ctx.setLineDash(open ? [4, 26] : [14, 10]);
    ctx.lineDashOffset = -t * 26 * motionFactor();
    ctx.beginPath();
    ctx.moveTo(x1, y1);
    ctx.lineTo(x2, y2);
    ctx.stroke();
    ctx.setLineDash([]);
    for (const l of runwayLights) {{
      const x = lerp(x1, x2, l.p);
      const y = lerp(y1, y2, l.p);
      const glow = (.24 + Math.sin(t * 4.8 + l.blink) * .08) * intensity;
      ctx.fillStyle = open ? "rgba(255,232,154," + glow + ")" : "rgba(255,75,110,.72)";
      ctx.beginPath();
      ctx.arc(x, y, lerp(1.1, 3.2, l.p), 0, Math.PI * 2);
      ctx.fill();
    }}
    ctx.restore();
    if (!open) {{
      ctx.save();
      ctx.translate(x2 - 58, y2 - 42);
      ctx.rotate(-.12);
      ctx.fillStyle = "rgba(255,59,92,.22)";
      ctx.strokeStyle = "rgba(255,95,125,.88)";
      ctx.lineWidth = 2;
      ctx.fillRect(-46, -18, 92, 36);
      ctx.strokeRect(-46, -18, 92, 36);
      ctx.fillStyle = "#fff2f5";
      ctx.font = "bold 13px Arial";
      ctx.textAlign = "center";
      ctx.fillText(name + " CLOSED", 0, 5);
      ctx.restore();
    }}
  }}

  const APPROACH_STATUS = "LEFTBOUND_HOLD_TO_RIGHTBOUND_ROLLOUT";

  function linkedApproachPhase(t) {{
    const duration = 16.5 / motionFactor();
    const p = (t % duration) / duration;
    let stage = "holding";
    if (p >= .34 && p < .52) stage = "turning";
    else if (p >= .52 && p < .86) stage = "final";
    else if (p >= .86) stage = "rollout";
    return {{ p, stage, status: APPROACH_STATUS }};
  }}

  function drawAircraftSprite(t) {{
    if (!aircraftReady) return;
    const flights = state.flights && state.flights.length ? state.flights : [{{ runway: "18L", flight_no: "AI001", risk: "正常" }}];
    const primary = flights[0] || {{}};
    const runway = primary.runway === "18R" ? "18R" : "18L";
    if (!runwayOpen(runway)) {{
      drawFarTraffic(t, flights);
      drawHoldingPattern(t);
      return;
    }}
    const phase = linkedApproachPhase(t);
    lastApproachPhase = phase;
    lastPrimaryFlight = primary;
    drawFarTraffic(t, flights, phase);
    if (phase.stage === "holding" || phase.stage === "turning") {{
      drawLeadHoldingAircraft(phase, runway, primary, t);
    }} else {{
      drawLandingAircraftFromHolding(phase, runway, primary, t);
    }}
  }}

  function leadApproachPose(phase, runway) {{
    const p = phase.p;
    const laneY = runway === "18R" ? .616 : .585;
    const cruiseY = runway === "18R" ? .282 : .252;
    const entry = leftTopApproachEntry(runway, cruiseY);
    let x;
    let y;
    let width;
    let angle;
    let alpha;
    let flip = false;
    let finalProgress = 0;
    let rollProgress = 0;

    if (p < .34) {{
      const q = p / .34;
      x = lerp(W * .84, entry.x, q);
      y = H * cruiseY + Math.sin(q * Math.PI * 2) * H * .010;
      width = W * (.044 + Math.sin(q * Math.PI) * .007);
      angle = .018;
      alpha = isFog() ? .24 : .38;
      flip = true;
    }} else if (p < .52) {{
      const q = easeInOut((p - .34) / .18);
      x = lerp(entry.x, W * .22, q);
      y = lerp(entry.y, H * (cruiseY + .105), q);
      const bankNarrow = .34 + Math.abs(.5 - q) * 1.32;
      width = W * .082 * bankNarrow;
      flip = q < .56;
      angle = flip ? lerp(.04, -.20, Math.min(1, q / .56)) : lerp(.22, -.08, (q - .56) / .44);
      alpha = isFog() ? .28 : .48;
    }} else if (p < .86) {{
      const q = (p - .52) / .34;
      const e = easeInOut(q);
      x = lerp(W * .22, W * .44, e);
      y = lerp(H * (cruiseY + .105), H * laneY, e);
      width = lerp(W * .074, W * .205, Math.pow(e, .88));
      angle = lerp(-.10, .015, e);
      alpha = .86;
      flip = false;
      finalProgress = q;
    }} else {{
      const q = (p - .86) / .14;
      const e = easeInOut(q);
      x = lerp(W * .44, W * .72, e);
      y = lerp(H * laneY, H * (laneY + .018), e);
      width = lerp(W * .205, W * .172, e);
      angle = lerp(.018, -.006, e);
      alpha = .84;
      flip = false;
      finalProgress = 1;
      rollProgress = q;
    }}

    return {{ x, y, width, angle, alpha, flip, finalProgress, rollProgress }};
  }}

  function leftTopApproachEntry(runway, cruiseY) {{
    return {{
      x: runway === "18R" ? W * .18 : W * .15,
      y: H * (cruiseY + .012)
    }};
  }}

  function drawLeadHoldingAircraft(phase, runway, primary, t) {{
    const pose = leadApproachPose(phase, runway);
    drawAircraftImage(pose.x, pose.y, pose.width, pose.angle, pose.alpha, pose.flip);
    drawAircraftLights(pose.x, pose.y, pose.width, t, pose.flip);
    drawDistantBeacon(
      pose.x + (pose.flip ? -pose.width * .43 : pose.width * .43),
      pose.y - pose.width * .012,
      pose.width * .038,
      t
    );
    return pose;
  }}

  function drawLandingAircraftFromHolding(phase, runway, primary, t) {{
    const pose = leadApproachPose(phase, runway);
    const flare = pose.finalProgress > .82 && pose.finalProgress < 1;
    drawAircraftReflection(pose.x, pose.y, pose.width, phase.p);
    drawAircraftImage(pose.x, pose.y, pose.width, pose.angle, pose.alpha, pose.flip);
    drawAircraftLights(pose.x, pose.y, pose.width, t, pose.flip);
    if (flare) drawLandingMist(pose.x, pose.y + pose.width * .11, (pose.finalProgress - .82) / .18);
    if (pose.rollProgress > .03 && pose.rollProgress < .30) {{
      drawTouchdownSpray(pose.x, pose.y + pose.width * .12, pose.rollProgress);
    }}
    return pose;
  }}

  function drawAircraftImage(x, y, width, angle, alpha, flip) {{
    const iw = aircraft.naturalWidth || 1;
    const ih = aircraft.naturalHeight || 1;
    const sx = iw * .015;
    const sy = ih * .225;
    const sw = iw * .97;
    const sh = ih * .52;
    const h = width * (sh / sw);
    ctx.save();
    ctx.translate(x, y);
    ctx.rotate(angle);
    ctx.scale(flip ? -1 : 1, 1);
    ctx.globalAlpha = alpha;
    ctx.shadowColor = "rgba(0,0,0,.55)";
    ctx.shadowBlur = 18;
    ctx.shadowOffsetX = width * .012;
    ctx.shadowOffsetY = width * .024;
    if (isFog()) {{
      ctx.filter = "brightness(0.68) contrast(0.86) saturate(0.68)";
    }} else if (isStorm()) {{
      ctx.filter = "brightness(0.64) contrast(1.04) saturate(0.78)";
    }} else if (isRain()) {{
      ctx.filter = "brightness(0.72) contrast(1.05) saturate(0.84)";
    }} else {{
      ctx.filter = "brightness(0.82) contrast(1.05) saturate(0.9)";
    }}
    ctx.drawImage(aircraft, sx, sy, sw, sh, -width / 2, -h / 2, width, h);
    ctx.restore();
  }}

  function drawAircraftLights(x, y, width, t, flip) {{
    ctx.save();
    ctx.globalCompositeOperation = "screen";
    const blink = Math.sin(t * 11) > 0 ? .62 : .22;
    const noseX = x + (flip ? -width * .47 : width * .47);
    const tailX = x + (flip ? width * .45 : -width * .45);
    const lightY = y - width * .015;
    let rg = ctx.createRadialGradient(noseX, lightY, 1, noseX, lightY, width * .075);
    rg.addColorStop(0, "rgba(255,245,210,.62)");
    rg.addColorStop(1, "rgba(255,245,210,0)");
    ctx.fillStyle = rg;
    ctx.beginPath();
    ctx.arc(noseX, lightY, width * .075, 0, Math.PI * 2);
    ctx.fill();
    rg = ctx.createRadialGradient(tailX, lightY, 1, tailX, lightY, width * .05);
    rg.addColorStop(0, "rgba(255,70,80," + blink + ")");
    rg.addColorStop(1, "rgba(255,70,80,0)");
    ctx.fillStyle = rg;
    ctx.beginPath();
    ctx.arc(tailX, lightY, width * .05, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }}

  function drawAircraftReflection(x, y, width, p) {{
    if (!isRain() && !isStorm()) return;
    const strength = p > .72 ? .18 : .08;
    ctx.save();
    ctx.globalCompositeOperation = "screen";
    ctx.translate(x, y + width * .16);
    ctx.scale(1, .18);
    ctx.fillStyle = "rgba(220,235,240," + strength + ")";
    ctx.beginPath();
    ctx.ellipse(0, 0, width * .48, width * .08, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }}

  function drawLandingMist(x, y, p) {{
    if (!isRain() && !isFog() && !isStorm()) return;
    const a = clamp(p, 0, 1) * .18;
    ctx.fillStyle = "rgba(235,242,244," + a + ")";
    for (let i = 0; i < 5; i++) {{
      ctx.beginPath();
      ctx.ellipse(x - 80 + i * 42, y + i * 3, 62, 13, 0, 0, Math.PI * 2);
      ctx.fill();
    }}
  }}

  function drawTouchdownSpray(x, y, p) {{
    const a = (1 - Math.abs(p - .13) / .13) * .22;
    ctx.fillStyle = "rgba(235,240,242," + clamp(a, 0, .22) + ")";
    for (let i = 0; i < 7; i++) {{
      ctx.beginPath();
      ctx.ellipse(x - 120 + i * 38, y + 8 + i * 2, 42, 10, 0, 0, Math.PI * 2);
      ctx.fill();
    }}
  }}

  function drawApproachRibbon(phase, primary) {{
    const labels = {{
      holding: "HOLDING LEFTBOUND",
      turning: "TURNING RIGHT TO FINAL",
      final: "DESCENDING TO RUNWAY / RIGHTBOUND",
      rollout: "ROLLING OUT RIGHTBOUND"
    }};
    const flightNo = primary && primary.flight_no ? primary.flight_no : "AI001";
    const label = labels[phase.stage] || labels.holding;
    const x = 18;
    const y = H - 68;
    const w = Math.min(380, W * .46);
    const h = 46;
    ctx.save();
    ctx.globalCompositeOperation = "source-over";
    ctx.fillStyle = "rgba(4,12,20,.62)";
    ctx.strokeStyle = "rgba(115,235,255,.32)";
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.roundRect(x, y, w, h, 8);
    ctx.fill();
    ctx.stroke();
    ctx.fillStyle = "#8df0ff";
    ctx.font = "900 10px Arial";
    ctx.letterSpacing = "1.6px";
    ctx.fillText(APPROACH_STATUS, x + 15, y + 18);
    ctx.fillStyle = "#f3fbff";
    ctx.font = "800 13px Arial";
    ctx.fillText(flightNo + "  /  " + label, x + 15, y + 36);
    ctx.restore();
  }}

  function drawHoldingPattern(t) {{
    const cx = W * .60;
    const cy = H * .28;
    const count = Math.min(6, Math.max(3, Math.floor((state.flights ? state.flights.length : 8) / 4)));
    for (let i = 0; i < count; i++) {{
      const p = (t * .035 * motionFactor() + i / count) % 1;
      const x = cx + Math.cos(p * Math.PI * 2) * W * .18;
      const y = cy + Math.sin(p * Math.PI * 2) * H * .035;
      const angle = -.03 + Math.sin(p * Math.PI * 2) * .05;
      const width = W * (.055 + (i % 3) * .008);
      drawAircraftImage(x, y, width, angle, .34, true);
      drawDistantBeacon(x - width * .43, y - width * .012, width * .045, t + i);
    }}
  }}

  function drawDistantBeacon(x, y, r, t) {{
    ctx.save();
    ctx.globalCompositeOperation = "screen";
    const a = .24 + (Math.sin(t * 8) + 1) * .10;
      const rg = ctx.createRadialGradient(x, y, 1, x, y, 26);
    rg.addColorStop(0, "rgba(255,235,170," + a + ")");
      rg.addColorStop(1, "rgba(255,235,160,0)");
      ctx.fillStyle = rg;
      ctx.beginPath();
    ctx.arc(x, y, Math.max(8, r), 0, Math.PI * 2);
      ctx.fill();
    ctx.restore();
  }}

  function drawFarTraffic(t, flights, phase) {{
    const count = Math.min(7, Math.max(2, Math.floor((flights.length || 8) / 3)));
    const primaryRunway = flights && flights[0] && flights[0].runway === "18R" ? "18R" : "18L";
    const lead = phase ? leadApproachPose(phase, primaryRunway) : null;
    for (let i = 0; i < count; i++) {{
      const idx = i + 1;
      const p = (t * (.010 + idx * .0025) * motionFactor() + idx * .163) % 1;
      const row = idx % 3;
      const x = lerp(W * .88, W * .20, p);
      let y = H * (.215 + row * .055) + Math.sin(t * .5 + idx) * 5;
      let width = W * (.041 + row * .008);
      const angle = .025 - row * .015;
      let alpha = isFog() ? .18 : .31;
      if (lead && Math.abs(x - lead.x) < W * .14 && Math.abs(y - lead.y) < H * .105) {{
        y -= H * .075;
        width *= .82;
        alpha *= .72;
      }}
      drawAircraftImage(x, y, width, angle, alpha, true);
      drawDistantBeacon(x - width * .43, y - width * .012, width * .038, t + idx);
    }}
  }}

  function drawWeather(t, dt) {{
    if (isRain()) {{
      ctx.save();
      ctx.strokeStyle = isStorm() ? "rgba(220,235,255,.27)" : "rgba(225,240,250,.20)";
      ctx.lineWidth = isStorm() ? .9 : .65;
      for (const r of rain) {{
        ctx.globalAlpha = r.alpha;
        ctx.beginPath();
        ctx.moveTo(r.x, r.y);
        ctx.lineTo(r.x - r.drift * .035, r.y + r.len);
        ctx.stroke();
        r.x -= r.drift * dt;
        r.y += r.speed * dt;
        if (r.y > H + 60 || r.x < -80) {{
          r.x = Math.random() * (W + 120);
          r.y = -80;
        }}
      }}
      ctx.restore();
    }}
    if (isFog()) {{
      ctx.fillStyle = "rgba(225,232,232,.30)";
      ctx.fillRect(0, 0, W, H);
    }}
    for (const f of fogBands) {{
      ctx.fillStyle = "rgba(225,233,233," + f.a + ")";
      ctx.beginPath();
      ctx.ellipse(f.x, f.y, f.w, f.h, 0, 0, Math.PI * 2);
      ctx.fill();
      f.x += f.v * dt;
      if (f.x - f.w > W) f.x = -f.w;
    }}
    if (isWind() && !isRain()) drawWind(t);
    drawGlassDrops(dt);
  }}

  function drawWind(t) {{
    ctx.save();
    ctx.strokeStyle = "rgba(230,246,255,.18)";
    ctx.lineWidth = 1;
    for (let i = 0; i < 32; i++) {{
      const y = 80 + ((i * 43 + t * 120) % (H - 160));
      const x = (i * 127 + t * 250) % (W + 180) - 90;
      ctx.beginPath();
      ctx.moveTo(x, y);
      ctx.bezierCurveTo(x + 40, y - 10, x + 92, y + 8, x + 148, y - 3);
      ctx.stroke();
    }}
    ctx.restore();
  }}

  function drawGlassDrops(dt) {{
    if (!isRain() && !isFog() && !isStorm()) return;
    ctx.save();
    ctx.globalCompositeOperation = "screen";
    for (const d of glassDrops) {{
      ctx.strokeStyle = "rgba(245,250,255," + d.alpha + ")";
      ctx.lineWidth = .55;
      ctx.beginPath();
      ctx.moveTo(d.x, d.y);
      ctx.lineTo(d.x + Math.sin(d.y * .018) * 2.5, d.y + d.len);
      ctx.stroke();
      d.y += d.speed * dt;
      if (d.y > H + d.len) {{
        d.x = Math.random() * W;
        d.y = -Math.random() * 120;
      }}
    }}
    ctx.restore();
  }}

  function drawLightning(t) {{
    const x = W * (.22 + (Math.sin(t * 2.7) + 1) * .25);
    ctx.save();
    ctx.strokeStyle = "rgba(235,248,255,.92)";
    ctx.lineWidth = 2.6;
    ctx.shadowColor = "#d9fbff";
    ctx.shadowBlur = 26;
    ctx.beginPath();
    ctx.moveTo(x, 70);
    ctx.lineTo(x + 34, 150);
    ctx.lineTo(x + 8, 146);
    ctx.lineTo(x + 54, 244);
    ctx.lineTo(x + 30, 224);
    ctx.lineTo(x + 72, 330);
    ctx.stroke();
    ctx.restore();
  }}

  function frame(ms) {{
    const t = ms / 1000;
    const dt = Math.min(.033, frame.last ? t - frame.last : .016);
    frame.last = t;
    drawBackground(t);
    drawRunwayGuidance(t);
    drawAircraftSprite(t);
    drawWeather(t, dt);
    if (lastApproachPhase) drawApproachRibbon(lastApproachPhase, lastPrimaryFlight || {{}});
    requestAnimationFrame(frame);
  }}

  window.addEventListener("resize", resize);
  resize();
  requestAnimationFrame(frame);
}})();
</script>
"""


def render_tower_scene(
    schedule: list[dict],
    weather: str,
    traffic_level: str,
    runway_states: dict[str, bool],
) -> str:
    payload = {
        "weather": weather,
        "traffic": traffic_level,
        "runways": runway_states,
        "flights": [
            {
                "flight_no": item.get("flight_no", ""),
                "runway": item.get("runway", "18L"),
                "risk": item.get("risk", "正常"),
                "landing_time": item.get("landing_time", 0),
                "aircraft_type": item.get("aircraft_type", "Medium"),
            }
            for item in schedule[:18]
        ],
    }
    state_json = json.dumps(payload, ensure_ascii=False)
    background_json = json.dumps(asset_data_uri("assets/tower_rainy_airport.png"))
    open_18l = "OPEN" if runway_states.get("18L") else "CLOSED"
    open_18r = "OPEN" if runway_states.get("18R") else "CLOSED"

    return f"""
<div class="tower-real-shell">
  <canvas id="towerSceneCanvas"></canvas>
  <div class="real-hud real-hud-left">
    <div class="real-kicker">FIXED TERMINAL WINDOW VIEW</div>
    <div class="real-title">高清塔台实景 · 机场运行模拟</div>
    <div class="real-meta">天气：{esc(weather)} / 流量：{esc(traffic_level)} / 视角：航站楼高层玻璃窗</div>
  </div>
  <div class="real-hud real-hud-right">
    <div>18L：{esc(open_18l)}</div>
    <div>18R：{esc(open_18r)}</div>
    <div>Canvas 2D / requestAnimationFrame</div>
  </div>
</div>
<style>
  html, body {{
    margin: 0;
    overflow: hidden;
    background: #050b14;
    font-family: Arial, "Microsoft YaHei", sans-serif;
  }}
  .tower-real-shell {{
    position: relative;
    height: 780px;
    border: 1px solid rgba(99,232,255,.28);
    border-radius: 8px;
    overflow: hidden;
    background: #0a1018;
    box-shadow: inset 0 0 80px rgba(99,232,255,.04), 0 24px 80px rgba(0,0,0,.42);
  }}
  #towerSceneCanvas {{
    width: 100%;
    height: 100%;
    display: block;
  }}
  .real-hud {{
    position: absolute;
    z-index: 10;
    top: 18px;
    padding: 14px 16px;
    border: 1px solid rgba(190,230,245,.23);
    border-radius: 8px;
    background: rgba(7, 15, 24, .56);
    color: #effbff;
    backdrop-filter: blur(10px);
    box-shadow: 0 12px 38px rgba(0,0,0,.28), inset 0 0 24px rgba(99,232,255,.04);
  }}
  .real-hud-left {{ left: 18px; }}
  .real-hud-right {{
    right: 18px;
    font-size: 12px;
    line-height: 1.6;
    color: #d7f8ff;
  }}
  .real-kicker {{
    color: #77e8ff;
    font-weight: 900;
    letter-spacing: .22em;
    font-size: 11px;
  }}
  .real-title {{
    margin-top: 6px;
    font-size: 21px;
    font-weight: 950;
    text-shadow: 0 0 18px rgba(0,0,0,.4);
  }}
  .real-meta {{
    margin-top: 6px;
    color: #c8dce5;
    font-size: 12px;
  }}
</style>
<script>
(() => {{
  const state = {state_json};
  const backgroundSrc = {background_json};
  const canvas = document.getElementById("towerSceneCanvas");
  const ctx = canvas.getContext("2d", {{ alpha: false, desynchronized: true }});
  const scenePhoto = new Image();
  let photoReady = false;
  if (backgroundSrc) {{
    scenePhoto.onload = () => {{ photoReady = true; }};
    scenePhoto.src = backgroundSrc;
  }}
  const DPR = Math.min(window.devicePixelRatio || 1, 2);
  let W = 1280, H = 780;
  let rain = [], glassDrops = [], fogBands = [], serviceVehicles = [], lampFlares = [];
  const flights = state.flights.length ? state.flights : [
    {{ flight_no: "CA982", runway: "18L", risk: "正常", aircraft_type: "Heavy" }},
    {{ flight_no: "MU5137", runway: "18R", risk: "正常", aircraft_type: "Medium" }}
  ];

  function hasAny(value, names) {{
    return names.some(name => String(value || "").includes(name));
  }}
  function isStorm() {{ return hasAny(state.weather, ["雷暴", "storm", "Storm"]); }}
  function isRain() {{ return hasAny(state.weather, ["暴雨", "雷暴", "rain", "storm"]); }}
  function isFog() {{ return hasAny(state.weather, ["低能见度", "fog", "Fog"]); }}
  function isWind() {{ return hasAny(state.weather, ["大风", "wind", "Wind"]); }}
  function isClear() {{ return !isRain() && !isFog() && !isWind(); }}
  function trafficFactor() {{
    if (hasAny(state.traffic, ["极限", "heavy"])) return 1.35;
    if (hasAny(state.traffic, ["繁忙", "busy"])) return 1.16;
    return 1;
  }}
  function runwayOpen(name) {{
    return !state.runways || state.runways[name] !== false;
  }}

  function resize() {{
    const rect = canvas.parentElement.getBoundingClientRect();
    W = Math.max(960, Math.floor(rect.width));
    H = Math.max(680, Math.floor(rect.height));
    canvas.width = Math.floor(W * DPR);
    canvas.height = Math.floor(H * DPR);
    canvas.style.width = W + "px";
    canvas.style.height = H + "px";
    ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
    seed();
  }}

  function seed() {{
    const rainCount = isStorm() ? 360 : isRain() ? 280 : 72;
    rain = Array.from({{ length: rainCount }}, () => ({{
      x: Math.random() * W,
      y: Math.random() * H,
      len: 16 + Math.random() * 42,
      speed: 560 + Math.random() * 760,
      drift: isWind() || isStorm() ? 260 : 125
    }}));
    glassDrops = Array.from({{ length: isRain() || isFog() ? 210 : 65 }}, () => ({{
      x: Math.random() * W,
      y: Math.random() * H,
      r: .7 + Math.random() * 2.4,
      trail: 12 + Math.random() * 90,
      speed: 10 + Math.random() * 85,
      alpha: .18 + Math.random() * .38
    }}));
    fogBands = Array.from({{ length: isFog() ? 58 : 18 }}, () => ({{
      x: Math.random() * W,
      y: H * (.15 + Math.random() * .58),
      w: 180 + Math.random() * 420,
      h: 20 + Math.random() * 68,
      v: 8 + Math.random() * 24,
      a: isFog() ? .055 + Math.random() * .08 : .018 + Math.random() * .025
    }}));
    serviceVehicles = Array.from({{ length: 8 }}, (_, i) => ({{
      x: (i * 150 + Math.random() * 120) % W,
      lane: i % 3,
      speed: (18 + Math.random() * 32) * (i % 2 ? 1 : -1),
      color: i % 2 ? "#f5c84b" : "#e8edf1"
    }}));
    lampFlares = Array.from({{ length: 34 }}, (_, i) => ({{
      x: W * .08 + i * (W * .84 / 34) + Math.random() * 8,
      y: H * (.47 + Math.random() * .18),
      r: 12 + Math.random() * 28
    }}));
  }}

  function lerp(a, b, t) {{ return a + (b - a) * t; }}
  function clamp(v, a, b) {{ return Math.max(a, Math.min(b, v)); }}

  function skyColors() {{
    if (isStorm()) return ["#202733", "#51565a", "#78746a"];
    if (isRain()) return ["#3a4650", "#737a7d", "#99968b"];
    if (isFog()) return ["#aeb8bd", "#c6cbca", "#ddd9cd"];
    if (isWind()) return ["#6f91ab", "#a9bcc7", "#d4cfbc"];
    return ["#7fbde7", "#bddbeb", "#e8dcc6"];
  }}

  function drawSky(t) {{
    const c = skyColors();
    const g = ctx.createLinearGradient(0, 0, 0, H * .62);
    g.addColorStop(0, c[0]);
    g.addColorStop(.48, c[1]);
    g.addColorStop(1, c[2]);
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, W, H);
    drawCloudLayer(t);
    if (isClear()) drawSun();
    if (isStorm() && Math.sin(t * 1.8) > .968) drawLightning(t);
  }}

  function drawCloudLayer(t) {{
    const dark = isRain() || isStorm();
    const count = dark ? 16 : 9;
    for (let i = 0; i < count; i++) {{
      const x = ((i * 190 + t * (12 + i)) % (W + 360)) - 210;
      const y = 52 + (i % 5) * 34 + Math.sin(t * .35 + i) * 7;
      const scale = 1.2 + (i % 4) * .22;
      ctx.fillStyle = dark
        ? `rgba(${{36+i*5}},${{43+i*4}},${{50+i*3}},${{isStorm()? .78 : .64}})`
        : "rgba(255,255,255,.48)";
      cloud(x, y, 95 * scale, 34 * scale);
    }}
    if (dark) {{
      ctx.fillStyle = isStorm() ? "rgba(18,22,30,.36)" : "rgba(55,62,66,.22)";
      ctx.fillRect(0, 0, W, H * .36);
    }}
  }}

  function cloud(x, y, w, h) {{
    ctx.beginPath();
    ctx.ellipse(x, y, w * .48, h, 0, 0, Math.PI * 2);
    ctx.ellipse(x + w * .34, y + 3, w * .42, h * .88, 0, 0, Math.PI * 2);
    ctx.ellipse(x - w * .35, y + 6, w * .36, h * .72, 0, 0, Math.PI * 2);
    ctx.ellipse(x + w * .04, y - h * .35, w * .32, h * .62, 0, 0, Math.PI * 2);
    ctx.fill();
  }}

  function drawSun() {{
    const x = W * .78, y = H * .13;
    const rg = ctx.createRadialGradient(x, y, 8, x, y, 160);
    rg.addColorStop(0, "rgba(255,232,142,.78)");
    rg.addColorStop(1, "rgba(255,232,142,0)");
    ctx.fillStyle = rg;
    ctx.beginPath(); ctx.arc(x, y, 160, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = "#ffe89d";
    ctx.beginPath(); ctx.arc(x, y, 26, 0, Math.PI * 2); ctx.fill();
  }}

  function drawLightning(t) {{
    const x = W * (.22 + (Math.sin(t * 3.1) + 1) * .24);
    ctx.save();
    ctx.strokeStyle = "rgba(235,248,255,.96)";
    ctx.lineWidth = 3.2;
    ctx.shadowColor = "#d9fbff";
    ctx.shadowBlur = 30;
    ctx.beginPath();
    ctx.moveTo(x, 76);
    ctx.lineTo(x + 38, 156);
    ctx.lineTo(x + 7, 151);
    ctx.lineTo(x + 58, 250);
    ctx.lineTo(x + 28, 231);
    ctx.lineTo(x + 74, 345);
    ctx.stroke();
    ctx.fillStyle = "rgba(220,240,255,.12)";
    ctx.fillRect(0, 0, W, H);
    ctx.restore();
  }}

  function drawAirport(t) {{
    const horizon = H * .43;
    drawDistantTreeLine(horizon);
    drawTerminal(horizon, t);
    drawApron(horizon, t);
    drawRunways(horizon, t);
    drawGatesAndJetways(horizon, t);
    drawServiceTraffic(t, horizon);
    drawParkedAircraft(t, horizon);
    drawMovingAircraft(t);
    drawWindowInterior(t);
  }}

  function drawDistantTreeLine(horizon) {{
    ctx.fillStyle = isFog() ? "rgba(78,88,88,.34)" : "rgba(43,57,50,.72)";
    ctx.fillRect(0, horizon - 26, W, 28);
    for (let i = 0; i < 70; i++) {{
      const x = i * W / 70;
      const h = 8 + ((i * 17) % 19);
      ctx.fillRect(x, horizon - 28 - h, W / 65, h);
    }}
  }}

  function drawTerminal(horizon, t) {{
    const x = W * .28, y = horizon - 70, w = W * .58, h = 80;
    ctx.fillStyle = "rgba(42,50,56,.78)";
    ctx.fillRect(x, y, w, h);
    ctx.fillStyle = "rgba(81,101,111,.78)";
    ctx.fillRect(x - 28, y + 24, 44, h - 14);
    ctx.fillStyle = "rgba(65,78,86,.86)";
    ctx.fillRect(x + w * .78, y + 8, w * .24, h + 12);
    ctx.fillStyle = "rgba(160,204,213,.42)";
    for (let i = 0; i < 34; i++) {{
      const wx = x + 22 + i * (w - 70) / 34;
      ctx.fillRect(wx, y + 18, 14, 8);
      ctx.fillRect(wx, y + 40, 14, 8);
    }}
    ctx.fillStyle = "rgba(250,215,95,.72)";
    for (let i = 0; i < 14; i++) {{
      if (i % 3 !== 0) ctx.fillRect(x + 35 + i * 39, y + 62, 8, 7);
    }}
    drawControlTower(x + w * .48, y - 4, t);
  }}

  function drawControlTower(x, y, t) {{
    ctx.fillStyle = "rgba(52,63,70,.78)";
    ctx.fillRect(x - 12, y - 82, 24, 82);
    ctx.fillStyle = "rgba(40,50,58,.9)";
    ctx.fillRect(x - 32, y - 102, 64, 22);
    ctx.fillStyle = "rgba(150,215,226,.55)";
    ctx.fillRect(x - 25, y - 97, 50, 8);
    ctx.fillStyle = "rgba(255,230,130,.8)";
    ctx.beginPath(); ctx.arc(x + 34, y - 102, 3 + Math.sin(t * 6) * .5, 0, Math.PI * 2); ctx.fill();
  }}

  function drawApron(horizon, t) {{
    const gy = horizon + 8;
    const g = ctx.createLinearGradient(0, gy, 0, H);
    if (isRain() || isStorm()) {{
      g.addColorStop(0, "#555a59");
      g.addColorStop(.45, "#3d403f");
      g.addColorStop(1, "#2b2d2d");
    }} else {{
      g.addColorStop(0, "#77766c");
      g.addColorStop(.55, "#585b55");
      g.addColorStop(1, "#3c413d");
    }}
    ctx.fillStyle = g;
    ctx.fillRect(0, gy, W, H - gy);
    ctx.strokeStyle = "rgba(245,245,245,.32)";
    ctx.lineWidth = 1.2;
    for (let i = -3; i < 16; i++) {{
      const y = gy + i * 44 + (i > 6 ? (i - 6) * 8 : 0);
      ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y + 10); ctx.stroke();
    }}
    for (let i = 0; i < 14; i++) {{
      const x = W * .05 + i * W * .08;
      ctx.beginPath(); ctx.moveTo(x, gy); ctx.lineTo(x - W * .16, H); ctx.stroke();
    }}
    ctx.strokeStyle = "rgba(255,203,62,.55)";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(W * .04, H * .77);
    ctx.bezierCurveTo(W * .32, H * .68, W * .48, H * .56, W * .72, H * .52);
    ctx.stroke();
    drawWetReflections(gy, t);
  }}

  function drawWetReflections(gy, t) {{
    if (!isRain() && !isStorm()) return;
    ctx.save();
    ctx.globalCompositeOperation = "screen";
    for (const l of lampFlares) {{
      const rg = ctx.createRadialGradient(l.x, l.y + 40, 2, l.x, l.y + 80, l.r);
      rg.addColorStop(0, "rgba(255,221,130,.34)");
      rg.addColorStop(1, "rgba(255,221,130,0)");
      ctx.fillStyle = rg;
      ctx.beginPath();
      ctx.ellipse(l.x, l.y + 90, l.r * .45, l.r * 1.9, 0, 0, Math.PI * 2);
      ctx.fill();
    }}
    for (let i = 0; i < 40; i++) {{
      ctx.fillStyle = `rgba(210,235,245,${{.03 + (i % 3) * .012}})`;
      ctx.fillRect((i * 97 + t * 18) % W, gy + 40 + (i * 31) % (H - gy - 60), 80 + (i % 5) * 28, 1.4);
    }}
    ctx.restore();
  }}

  function drawRunways(horizon, t) {{
    drawPerspectiveRunway("18L", W * .48, horizon + 70, H + 40, t);
    drawPerspectiveRunway("18R", W * .62, horizon + 68, H + 48, t);
  }}

  function drawPerspectiveRunway(name, cx, topY, bottomY, t) {{
    const open = runwayOpen(name);
    const topW = W * .042;
    const botW = W * .17;
    const poly = [[cx - topW, topY], [cx + topW, topY], [cx + botW, bottomY], [cx - botW, bottomY]];
    const g = ctx.createLinearGradient(0, topY, 0, bottomY);
    g.addColorStop(0, open ? "#333943" : "#2c1720");
    g.addColorStop(1, open ? "#171b22" : "#231118");
    polygon(poly);
    ctx.fillStyle = g; ctx.fill();
    ctx.strokeStyle = open ? "rgba(235,245,250,.28)" : "rgba(255,76,108,.5)";
    ctx.lineWidth = 2; ctx.stroke();
    for (let i = 0; i < 13; i++) {{
      const p = i / 12;
      const y = lerp(topY + 16, bottomY - 52, p);
      const w = lerp(5, 25, p);
      const h = lerp(10, 34, p);
      ctx.fillStyle = open ? "rgba(240,246,240,.76)" : "rgba(255,90,120,.38)";
      ctx.fillRect(cx - w / 2, y, w, h);
    }}
    for (const side of [-1, 1]) {{
      for (let i = 0; i < 18; i++) {{
        const p = i / 17;
        const y = lerp(topY, bottomY - 18, p);
        const edge = lerp(topW, botW, p);
        const rr = lerp(1.7, 4.8, p);
        ctx.fillStyle = open ? (i % 2 ? "#a9fff0" : "#fff1b0") : "#ff5b76";
        ctx.globalAlpha = .55 + Math.sin(t * 7 + i) * .08;
        ctx.beginPath(); ctx.arc(cx + side * edge, y, rr, 0, Math.PI * 2); ctx.fill();
      }}
    }}
    ctx.globalAlpha = 1;
    if (!open) {{
      ctx.fillStyle = "rgba(255,59,92,.18)";
      polygon(poly); ctx.fill();
      ctx.fillStyle = "rgba(255,220,230,.9)";
      ctx.font = "bold 18px Arial";
      ctx.fillText("CLOSED", cx - 42, topY + 120);
    }}
  }}

  function drawGatesAndJetways(horizon, t) {{
    for (let i = 0; i < 8; i++) {{
      const x = W * .31 + i * W * .065;
      const y = horizon + 8 + (i % 2) * 10;
      ctx.fillStyle = "rgba(55,62,65,.9)";
      ctx.fillRect(x, y, 52, 12);
      ctx.fillStyle = "rgba(70,78,82,.9)";
      ctx.fillRect(x + 36, y + 10, 14, 46);
      ctx.strokeStyle = "rgba(230,236,240,.28)";
      ctx.strokeRect(x, y, 52, 12);
      ctx.fillStyle = "rgba(255,219,107,.85)";
      if ((i + Math.floor(t * 2)) % 3 === 0) ctx.fillRect(x + 4, y + 3, 7, 4);
    }}
  }}

  function drawParkedAircraft(t, horizon) {{
    for (let i = 0; i < 8; i++) {{
      const x = W * .24 + i * W * .085;
      const y = horizon + 62 + (i % 3) * 22;
      drawSideAircraft(x, y, .42 + (i % 3) * .04, i, true);
    }}
  }}

  function drawMovingAircraft(t) {{
    const speed = .046 * trafficFactor();
    flights.forEach((f, i) => {{
      const runway = f.runway === "18R" ? "18R" : "18L";
      const open = runwayOpen(runway);
      let p = (t * speed + i * .115) % 1;
      if (!open) {{
        drawHoldingPlane(f, p, i);
        return;
      }}
      if (i % 4 === 1) drawTakeoff(f, runway, p, i);
      else drawLanding(f, runway, p, i);
    }});
  }}

  function drawLanding(f, runway, p, i) {{
    const cx = runway === "18R" ? W * .62 : W * .48;
    const topY = H * .51;
    const bottomY = H * 1.04;
    const approachX = cx + (i % 2 ? -W * .24 : W * .2);
    const x = lerp(approachX, cx + (i % 2 ? -12 : 18), Math.pow(p, .86));
    const y = lerp(H * .21 + (i % 3) * 24, bottomY - 80, Math.pow(p, 1.18));
    const scale = lerp(.23, 1.38, Math.pow(p, 1.18));
    const alpha = p < .08 ? p / .08 : 1;
    drawNoseAircraft(x, y, scale, f, alpha, p > .76);
    drawWake(x, y, scale, p);
    if (p > .72) drawTouchdownSmoke(x, y + 22 * scale, p);
  }}

  function drawTakeoff(f, runway, p, i) {{
    const cx = runway === "18R" ? W * .62 : W * .48;
    const x = lerp(cx - 28, cx + (i % 2 ? W * .12 : -W * .13), p);
    const y = lerp(H * .87, H * .24, Math.pow(p, .8));
    const scale = lerp(1.18, .25, p);
    drawNoseAircraft(x, y, scale, f, .95, false, -0.08);
    if (p < .35) drawEngineHeat(x, y, scale);
  }}

  function drawHoldingPlane(f, p, i) {{
    const r = W * (.18 + (i % 3) * .04);
    const x = W * .52 + Math.cos(p * Math.PI * 2) * r;
    const y = H * .22 + Math.sin(p * Math.PI * 2) * r * .18;
    drawNoseAircraft(x, y, .23, f, .5, false);
  }}

  function drawNoseAircraft(x, y, s, f, alpha, gear, rot=0) {{
    ctx.save();
    ctx.translate(x, y);
    ctx.rotate(rot);
    ctx.scale(s, s);
    ctx.globalAlpha = alpha;
    const risk = String(f.risk || "");
    ctx.shadowColor = risk.includes("危") || risk.includes("高") ? "#ff3b5c" : "rgba(255,255,255,.5)";
    ctx.shadowBlur = risk.includes("危") || risk.includes("高") ? 18 : 7;
    const body = ctx.createLinearGradient(0, -46, 0, 52);
    body.addColorStop(0, "#ffffff");
    body.addColorStop(.5, "#dbe7ee");
    body.addColorStop(1, "#aebdc7");
    ctx.fillStyle = body;
    ctx.strokeStyle = "rgba(4,10,18,.5)";
    ctx.lineWidth = 1.2;
    ctx.beginPath();
    ctx.moveTo(0, -50);
    ctx.quadraticCurveTo(17, -20, 13, 42);
    ctx.quadraticCurveTo(0, 62, -13, 42);
    ctx.quadraticCurveTo(-17, -20, 0, -50);
    ctx.fill(); ctx.stroke();
    ctx.fillStyle = "#cfdce4";
    wing(-13, -2, -92, 34, -15, 45);
    wing(13, -2, 92, 34, 15, 45);
    ctx.fillStyle = "#a9bcc7";
    wing(-8, 38, -33, 72, -8, 76);
    wing(8, 38, 33, 72, 8, 76);
    ctx.fillStyle = "#7bdfff";
    ctx.fillRect(-3, -35, 6, 42);
    ctx.fillStyle = "rgba(4,12,20,.68)";
    ctx.fillRect(18, -23, 58, 19);
    ctx.fillStyle = "#eafaff";
    ctx.font = "bold 10px Arial";
    ctx.fillText(String(f.flight_no || "FLT"), 23, -10);
    ctx.fillStyle = "#1d3550";
    ctx.fillRect(-11, -12, 22, 4);
    if (gear) {{
      ctx.strokeStyle = "#17222b";
      ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(-13, 42); ctx.lineTo(-22, 62); ctx.moveTo(13, 42); ctx.lineTo(22, 62); ctx.stroke();
      ctx.fillStyle = "#111820";
      ctx.beginPath(); ctx.arc(-23, 64, 5, 0, Math.PI * 2); ctx.arc(23, 64, 5, 0, Math.PI * 2); ctx.fill();
    }}
    ctx.restore();

    function wing(a,b,c,d,e,g) {{
      ctx.beginPath(); ctx.moveTo(a,b); ctx.lineTo(c,d); ctx.lineTo(e,g); ctx.closePath(); ctx.fill(); ctx.stroke();
    }}
  }}

  function drawSideAircraft(x, y, s, i, parked) {{
    ctx.save();
    ctx.translate(x, y);
    ctx.scale(s, s);
    const livery = i % 3 === 0 ? "#d63142" : i % 3 === 1 ? "#2762b8" : "#1e9d7b";
    ctx.fillStyle = "rgba(0,0,0,.14)";
    ctx.beginPath(); ctx.ellipse(18, 34, 145, 16, 0, 0, Math.PI * 2); ctx.fill();
    const body = ctx.createLinearGradient(-120, -10, 125, 10);
    body.addColorStop(0, "#d5e0e7"); body.addColorStop(.45, "#ffffff"); body.addColorStop(1, "#b8c7d0");
    ctx.fillStyle = body;
    ctx.strokeStyle = "rgba(8,18,26,.42)";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(-130, 0);
    ctx.quadraticCurveTo(-94, -22, 76, -17);
    ctx.quadraticCurveTo(130, -12, 145, 3);
    ctx.quadraticCurveTo(88, 20, -95, 18);
    ctx.quadraticCurveTo(-126, 14, -130, 0);
    ctx.fill(); ctx.stroke();
    ctx.fillStyle = livery;
    ctx.beginPath(); ctx.moveTo(-118, -5); ctx.lineTo(-146, -58); ctx.lineTo(-98, -12); ctx.closePath(); ctx.fill();
    ctx.fillStyle = "#cfdde6";
    ctx.beginPath(); ctx.moveTo(-2, 7); ctx.lineTo(-44, 62); ctx.lineTo(54, 18); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = "rgba(30,50,70,.8)";
    for (let k = 0; k < 15; k++) ctx.fillRect(-78 + k * 11, -7, 5, 3);
    ctx.fillStyle = "#1b2630";
    ctx.beginPath(); ctx.arc(-88, 22, 7, 0, Math.PI * 2); ctx.arc(72, 22, 7, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  }}

  function drawWake(x, y, s, p) {{
    if (p < .18 || p > .85 || (!isRain() && !isFog())) return;
    ctx.fillStyle = "rgba(235,245,250,.08)";
    ctx.beginPath();
    ctx.ellipse(x, y + 28 * s, 90 * s, 16 * s, 0, 0, Math.PI * 2);
    ctx.fill();
  }}

  function drawTouchdownSmoke(x, y, p) {{
    if (p < .75 || p > .84) return;
    const a = 1 - Math.abs(p - .795) / .045;
    ctx.fillStyle = `rgba(235,238,235,${{.22 * a}})`;
    for (let i = 0; i < 6; i++) {{
      ctx.beginPath();
      ctx.ellipse(x + (i - 3) * 18, y + 8 + i * 2, 34, 11, 0, 0, Math.PI * 2);
      ctx.fill();
    }}
  }}

  function drawEngineHeat(x, y, s) {{
    ctx.fillStyle = "rgba(255,255,255,.06)";
    for (let i = 0; i < 5; i++) ctx.fillRect(x - 30 * s + i * 18 * s, y + 55 * s + i * 4, 40 * s, 2);
  }}

  function drawServiceTraffic(t, horizon) {{
    for (const v of serviceVehicles) {{
      const y = horizon + 152 + v.lane * 42;
      v.x += v.speed * 0.016;
      if (v.x < -80) v.x = W + 80;
      if (v.x > W + 80) v.x = -80;
      ctx.fillStyle = "rgba(0,0,0,.13)";
      ctx.fillRect(v.x + 3, y + 14, 48, 7);
      ctx.fillStyle = v.color;
      ctx.fillRect(v.x, y, 46, 18);
      ctx.fillStyle = "#1a2830";
      ctx.fillRect(v.x + 8, y + 4, 15, 6);
      ctx.fillStyle = "#0c1116";
      ctx.beginPath(); ctx.arc(v.x + 9, y + 20, 4, 0, Math.PI * 2); ctx.arc(v.x + 37, y + 20, 4, 0, Math.PI * 2); ctx.fill();
    }}
  }}

  function drawWeather(t, dt) {{
    if (isRain()) {{
      ctx.strokeStyle = photoReady
        ? (isStorm() ? "rgba(210,230,255,.25)" : "rgba(220,238,250,.18)")
        : (isStorm() ? "rgba(210,230,255,.72)" : "rgba(220,238,250,.58)");
      ctx.lineWidth = photoReady ? .7 : (isStorm() ? 1.25 : .9);
      for (const r of rain) {{
        ctx.beginPath();
        ctx.moveTo(r.x, r.y);
        ctx.lineTo(r.x - r.drift * .035, r.y + (photoReady ? r.len * .58 : r.len));
        ctx.stroke();
        r.x -= r.drift * dt;
        r.y += r.speed * dt;
        if (r.y > H + 50 || r.x < -90) {{
          r.x = Math.random() * (W + 120);
          r.y = -60;
        }}
      }}
    }}
    if (isFog()) {{
      ctx.fillStyle = "rgba(225,232,232,.28)";
      ctx.fillRect(0, 0, W, H);
    }}
    for (const f of fogBands) {{
      ctx.fillStyle = `rgba(225,233,233,${{f.a}})`;
      ctx.beginPath(); ctx.ellipse(f.x, f.y, f.w, f.h, 0, 0, Math.PI * 2); ctx.fill();
      f.x += f.v * dt;
      if (f.x - f.w > W) f.x = -f.w;
    }}
    if (isWind() && !isRain()) drawWindStreaks(t);
    drawGlassOverlay(t, dt);
  }}

  function drawWindStreaks(t) {{
    ctx.strokeStyle = "rgba(235,250,255,.18)";
    ctx.lineWidth = 1;
    for (let i = 0; i < 36; i++) {{
      const y = 80 + ((i * 47 + t * 130) % (H - 160));
      const x = (i * 137 + t * 260) % (W + 200) - 100;
      ctx.beginPath();
      ctx.moveTo(x, y);
      ctx.bezierCurveTo(x + 44, y - 12, x + 86, y + 10, x + 150, y - 3);
      ctx.stroke();
    }}
  }}

  function drawWindowInterior(t) {{
    // dark terminal interior frame in foreground, matching a real observation-window feel
    ctx.save();
    ctx.fillStyle = "rgba(7,8,10,.76)";
    ctx.fillRect(0, 0, W, 18);
    ctx.fillRect(0, H - 32, W, 32);
    ctx.fillRect(W * .69, 0, 24, H);
    ctx.fillRect(W * .02, 0, 10, H);
    ctx.strokeStyle = "rgba(255,255,255,.13)";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(W * .69 + 24, 0);
    ctx.lineTo(W * .69 + 24, H);
    ctx.stroke();
    ctx.fillStyle = "rgba(255,224,170,.08)";
    for (let i = 0; i < 4; i++) {{
      ctx.fillRect(W * (.73 + i * .06), 18, W * .035, 6);
    }}
    ctx.restore();
  }}

  function drawGlassOverlay(t, dt) {{
    if (!isRain() && !isFog() && !isStorm()) {{
      ctx.fillStyle = "rgba(255,255,255,.025)";
      ctx.fillRect(0, 0, W, H);
      return;
    }}
    ctx.save();
    ctx.globalCompositeOperation = "screen";
    for (const d of glassDrops) {{
      const dropAlpha = photoReady ? d.alpha * .28 : d.alpha;
      const dropTrail = photoReady ? d.trail * .42 : d.trail;
      ctx.strokeStyle = `rgba(238,248,255,${{dropAlpha}})`;
      ctx.lineWidth = photoReady ? Math.max(.45, d.r * .42) : d.r;
      ctx.beginPath();
      ctx.moveTo(d.x, d.y);
      ctx.lineTo(d.x + Math.sin(d.y * .02) * 3, d.y + dropTrail);
      ctx.stroke();
      if (!photoReady) {{
        ctx.fillStyle = `rgba(255,255,255,${{d.alpha * 1.25}})`;
        ctx.beginPath(); ctx.arc(d.x, d.y, d.r * 1.5, 0, Math.PI * 2); ctx.fill();
      }}
      d.y += d.speed * dt;
      if (d.y > H + d.trail) {{
        d.x = Math.random() * W;
        d.y = -Math.random() * 120;
      }}
    }}
    ctx.restore();
    if (isStorm()) {{
      ctx.fillStyle = "rgba(10,12,18,.18)";
      ctx.fillRect(0, 0, W, H);
    }}
  }}

  function polygon(points) {{
    ctx.beginPath();
    points.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]));
    ctx.closePath();
  }}

  function drawPhotoBackground(t) {{
    const iw = scenePhoto.naturalWidth || 1;
    const ih = scenePhoto.naturalHeight || 1;
    const imageRatio = iw / ih;
    const canvasRatio = W / H;
    let sx = 0, sy = 0, sw = iw, sh = ih;
    if (imageRatio > canvasRatio) {{
      sh = ih;
      sw = ih * canvasRatio;
      sx = (iw - sw) * .5;
    }} else {{
      sw = iw;
      sh = iw / canvasRatio;
      sy = (ih - sh) * .48;
    }}

    ctx.save();
    if (isStorm()) {{
      ctx.filter = "brightness(0.67) contrast(1.22) saturate(0.76)";
    }} else if (isRain()) {{
      ctx.filter = "brightness(0.82) contrast(1.14) saturate(0.88)";
    }} else if (isFog()) {{
      ctx.filter = "brightness(0.96) contrast(0.78) saturate(0.62) blur(0.7px)";
    }} else if (isWind()) {{
      ctx.filter = "brightness(1.03) contrast(1.08) saturate(0.96)";
    }} else {{
      ctx.filter = "brightness(1.08) contrast(1.04) saturate(1.03)";
    }}
    ctx.drawImage(scenePhoto, sx, sy, sw, sh, 0, 0, W, H);
    ctx.restore();

    const tint = ctx.createLinearGradient(0, 0, 0, H);
    if (isStorm()) {{
      tint.addColorStop(0, "rgba(5,9,16,.46)");
      tint.addColorStop(.56, "rgba(15,22,30,.18)");
      tint.addColorStop(1, "rgba(2,5,9,.32)");
    }} else if (isFog()) {{
      tint.addColorStop(0, "rgba(218,228,230,.34)");
      tint.addColorStop(.58, "rgba(218,228,230,.22)");
      tint.addColorStop(1, "rgba(180,190,188,.18)");
    }} else if (isClear()) {{
      tint.addColorStop(0, "rgba(122,185,230,.16)");
      tint.addColorStop(.55, "rgba(255,235,180,.06)");
      tint.addColorStop(1, "rgba(255,255,255,.03)");
    }} else {{
      tint.addColorStop(0, "rgba(22,34,46,.18)");
      tint.addColorStop(1, "rgba(4,8,12,.16)");
    }}
    ctx.fillStyle = tint;
    ctx.fillRect(0, 0, W, H);

    if (isStorm() && Math.sin(t * 1.65) > .97) {{
      ctx.fillStyle = "rgba(218,236,255,.18)";
      ctx.fillRect(0, 0, W, H);
      drawLightning(t);
    }}
  }}

  function drawPhotoOperationalOverlay(t) {{
    const horizon = H * .46;
    drawPhotoRunwayStatus("18L", W * .34, horizon + 34, W * .47, H * .82, t);
    drawPhotoRunwayStatus("18R", W * .50, horizon + 20, W * .64, H * .86, t);
    drawPhotoMovingAircraft(t);
    drawWindowInterior(t);
  }}

  function drawPhotoRunwayStatus(name, x1, y1, x2, y2, t) {{
    const open = runwayOpen(name);
    ctx.save();
    ctx.globalCompositeOperation = "screen";
    ctx.strokeStyle = open ? "rgba(120,255,232,.34)" : "rgba(255,59,92,.72)";
    ctx.lineWidth = open ? 2 : 4;
    ctx.setLineDash(open ? [8, 18] : [16, 10]);
    ctx.lineDashOffset = -t * 36;
    ctx.beginPath();
    ctx.moveTo(x1, y1);
    ctx.lineTo(x2, y2);
    ctx.stroke();
    ctx.setLineDash([]);
    for (let i = 0; i < 16; i++) {{
      const p = i / 15;
      const x = lerp(x1, x2, p);
      const y = lerp(y1, y2, p);
      const r = lerp(1.8, 5.5, p);
      ctx.fillStyle = open ? (i % 2 ? "rgba(164,255,242,.72)" : "rgba(255,229,154,.72)") : "rgba(255,78,110,.8)";
      ctx.beginPath();
      ctx.arc(x, y, r, 0, Math.PI * 2);
      ctx.fill();
    }}
    ctx.restore();
    if (!open) {{
      ctx.save();
      ctx.fillStyle = "rgba(255,59,92,.18)";
      ctx.strokeStyle = "rgba(255,95,125,.88)";
      ctx.lineWidth = 3;
      ctx.translate(x2, y2 - 72);
      ctx.rotate(-0.2);
      ctx.fillRect(-72, -30, 144, 60);
      ctx.strokeRect(-72, -30, 144, 60);
      ctx.fillStyle = "#ffeef3";
      ctx.font = "bold 18px Arial";
      ctx.textAlign = "center";
      ctx.fillText(name + " CLOSED", 0, 7);
      ctx.restore();
    }}
  }}

  function drawPhotoMovingAircraft(t) {{
    const speed = .037 * trafficFactor();
    const visibleFlights = flights.slice(0, Math.min(flights.length, 8));
    visibleFlights.forEach((f, i) => {{
      const runway = f.runway === "18R" ? "18R" : "18L";
      const open = runwayOpen(runway);
      const p = (t * speed + i * .173) % 1;
      if (!open) {{
        drawPhotoHoldingLight(p, i);
        return;
      }}
      if (i % 3 === 1) drawPhotoTakeoff(f, runway, p, i);
      else drawPhotoLanding(f, runway, p, i);
    }});
  }}

  function drawPhotoLanding(f, runway, p, i) {{
    const runwayRight = runway === "18R";
    const startX = runwayRight ? W * (.78 + (i % 2) * .08) : W * (.62 - (i % 2) * .06);
    const endX = runwayRight ? W * .63 : W * .42;
    const startY = H * (.24 + (i % 3) * .035);
    const endY = H * .70;
    const eased = Math.pow(p, 1.12);
    const x = lerp(startX, endX, eased);
    const y = lerp(startY, endY, eased);
    const s = lerp(.13, .54, eased);
    const angle = runwayRight ? .06 : -.08;
    const alpha = clamp(p < .08 ? p / .08 : 1, 0, .92);
    drawPhotoJet(x, y, s, angle, alpha, p > .7, i);
    if (p > .68) drawPhotoReflection(x, y + 34 * s, s, p);
    if (p > .76 && p < .86) drawTouchdownSmoke(x, y + 26 * s, p);
  }}

  function drawPhotoTakeoff(f, runway, p, i) {{
    const runwayRight = runway === "18R";
    const startX = runwayRight ? W * .54 : W * .36;
    const endX = runwayRight ? W * .76 : W * .58;
    const startY = H * .72;
    const endY = H * .37;
    const lift = Math.pow(p, .78);
    const x = lerp(startX, endX, lift);
    const y = lerp(startY, endY, lift);
    const s = lerp(.48, .18, lift);
    const angle = runwayRight ? -.18 : -.12;
    drawPhotoJet(x, y, s, angle, .9, p < .18, i);
    if (p < .28) drawEngineHeat(x, y, s);
    drawPhotoReflection(x, y + 40 * s, s, p);
  }}

  function drawPhotoHoldingLight(p, i) {{
    const x = W * (.22 + (i % 4) * .15 + Math.cos(p * Math.PI * 2) * .025);
    const y = H * (.28 + (i % 2) * .06 + Math.sin(p * Math.PI * 2) * .018);
    ctx.save();
    ctx.globalCompositeOperation = "screen";
    const rg = ctx.createRadialGradient(x, y, 1, x, y, 24);
    rg.addColorStop(0, "rgba(255,236,160,.86)");
    rg.addColorStop(1, "rgba(255,236,160,0)");
    ctx.fillStyle = rg;
    ctx.beginPath();
    ctx.arc(x, y, 24, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }}

  function drawPhotoJet(x, y, s, angle, alpha, gear, i) {{
    ctx.save();
    ctx.translate(x, y);
    ctx.rotate(angle);
    ctx.scale(s, s);
    ctx.globalAlpha = alpha;
    ctx.shadowColor = "rgba(0,0,0,.45)";
    ctx.shadowBlur = 14;
    ctx.shadowOffsetY = 8;

    const fuselage = ctx.createLinearGradient(-150, -12, 150, 18);
    fuselage.addColorStop(0, "#aeb9c0");
    fuselage.addColorStop(.35, "#f4f7f8");
    fuselage.addColorStop(.72, "#dce4e7");
    fuselage.addColorStop(1, "#9faab0");
    ctx.fillStyle = fuselage;
    ctx.strokeStyle = "rgba(16,24,30,.42)";
    ctx.lineWidth = 1.4;
    ctx.beginPath();
    ctx.moveTo(-138, 0);
    ctx.bezierCurveTo(-100, -18, 72, -18, 132, -6);
    ctx.quadraticCurveTo(164, 0, 132, 11);
    ctx.bezierCurveTo(74, 24, -104, 20, -138, 0);
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = "rgba(210,220,226,.92)";
    ctx.beginPath();
    ctx.moveTo(-8, 8);
    ctx.lineTo(-78, 72);
    ctx.lineTo(44, 22);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(18, -3);
    ctx.lineTo(92, -58);
    ctx.lineTo(48, 1);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    const tailColor = i % 3 === 0 ? "#b82d3a" : i % 3 === 1 ? "#2c6fb8" : "#159675";
    ctx.fillStyle = tailColor;
    ctx.beginPath();
    ctx.moveTo(-116, -4);
    ctx.lineTo(-146, -62);
    ctx.lineTo(-92, -14);
    ctx.closePath();
    ctx.fill();

    ctx.fillStyle = "rgba(18,31,42,.72)";
    for (let k = 0; k < 13; k++) ctx.fillRect(-72 + k * 11, -6, 4, 2.4);
    ctx.fillStyle = "rgba(14,22,30,.78)";
    ctx.beginPath();
    ctx.ellipse(-6, 41, 18, 8, .12, 0, Math.PI * 2);
    ctx.ellipse(46, -25, 13, 6, -.2, 0, Math.PI * 2);
    ctx.fill();

    if (gear) {{
      ctx.strokeStyle = "rgba(10,15,20,.8)";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(-58, 16); ctx.lineTo(-61, 35);
      ctx.moveTo(58, 13); ctx.lineTo(62, 34);
      ctx.stroke();
      ctx.fillStyle = "rgba(9,13,18,.86)";
      ctx.beginPath();
      ctx.arc(-61, 38, 5, 0, Math.PI * 2);
      ctx.arc(62, 37, 5, 0, Math.PI * 2);
      ctx.fill();
    }}

    ctx.globalCompositeOperation = "screen";
    ctx.shadowColor = "#fff0b0";
    ctx.shadowBlur = 18;
    ctx.fillStyle = "rgba(255,244,188,.92)";
    ctx.beginPath();
    ctx.arc(144, 0, 3.4, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }}

  function drawPhotoReflection(x, y, s, p) {{
    if (!isRain() && !isStorm()) return;
    const alpha = clamp((1 - p) * .16 + .04, .03, .18);
    ctx.save();
    ctx.globalCompositeOperation = "screen";
    ctx.fillStyle = `rgba(220,235,240,${{alpha}})`;
    ctx.beginPath();
    ctx.ellipse(x, y + 34 * s, 120 * s, 16 * s, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }}

  function frame(ms) {{
    const t = ms / 1000;
    const dt = Math.min(.033, frame.last ? t - frame.last : .016);
    frame.last = t;
    if (photoReady) {{
      drawPhotoBackground(t);
      drawPhotoOperationalOverlay(t);
      drawWeather(t, dt);
    }} else {{
      drawSky(t);
      drawAirport(t);
      drawWeather(t, dt);
    }}
    requestAnimationFrame(frame);
  }}

  window.addEventListener("resize", resize);
  resize();
  requestAnimationFrame(frame);
}})();
</script>
"""


# The reference-image implementation is the active tower scene renderer.
render_tower_scene = _render_tower_scene_reference_assets

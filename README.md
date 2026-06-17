# SkyTower AI 空港智能调度塔台

这是一个使用 Python 和 Streamlit 制作的期末作业项目。网页模拟机场塔台控制中心，可以根据天气、跑道状态、航班油量、紧急程度和机场流量，自动生成降落顺序，并以雷达图、跑道时间轴、警报中心和调度报告展示结果。

## 运行方法

在本目录打开命令行：

```powershell
python -m pip install -r requirements.txt
python run_app.py
```

也可以直接运行：

```powershell
python -m streamlit run app.py
```

Windows 用户也可以双击 `start_skytower.bat`。如果提示缺少 Streamlit，先执行上面的安装命令。

## 主要功能

- 双界面切换：`塔台实景` 和 `数据面板`
- 塔台固定视角 Canvas 实景动画
- 暴雨、雷暴、低能见度、大风等天气可视化
- 飞机起飞、降落、复飞等待的加速模拟
- 深色塔台控制中心页面
- 圆形雷达监控屏
- 跑道降落时间轴
- 可解释 AI 调度算法
- 天气、跑道、航班数量自由组合
- 雷暴、低油量、医疗急救、机械故障等突发事件按钮
- 风险等级和红色警报
- 一键下载调度报告

## 文件说明

- `app.py`：Streamlit 主网页
- `data.py`：模拟航班数据生成
- `scheduler.py`：优先级计算、风险判断、跑道调度算法
- `visualization.py`：页面样式、雷达图、时间轴、表格和警报区
- `visualization.py` 中的 `render_tower_scene()`：塔台实景 Canvas 动画
- `report.py`：生成调度报告
- `run_app.py`：启动入口
- `check_environment.py`：环境检查
- `tests/test_scheduler.py`：核心算法测试

## 测试

```powershell
python -m unittest discover -s tests
```

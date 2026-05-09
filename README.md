# IoT-DevOps-MultiAgent

IoT-DevOps-MultiAgent 是一个用于 IoT 设备开发运维的多智能体系统，集成了电路仿真、系统监控和智能推理等功能。

## 项目结构

```
IoT-DevOps-MultiAgent/
├── README.md              # 项目说明文档
├── README.md.mdt          # 项目中英文说明文档（用于评估展示）
├── agents/                # 核心 Agent 逻辑层
│   ├── __init__.py
│   ├── ltspice_agent.py   # 负责解析电路仿真文件
│   ├── os_monitor_agent.py # 负责监控 CentOS 任务调度与日志
│   └── logic_engine.py    # 主干推理 Agent，调用大模型 API
├── hardware_sim/          # 硬件电路层
│   └── bridge_circuit.log # 模拟的 LTspice 电桥测试日志文件
└── src/                   # 底层驱动与系统层
    └── sensor_task.c      # C语言编写的传感器调度与采集任务
```

## 功能模块

### LTspice Agent
- 解析 LTspice 电路仿真输出文件
- 提取电路参数和仿真结果
- 生成分析报告

### OS Monitor Agent
- 监控 CentOS 系统状态
- 任务调度管理
- 日志收集与分析

### Logic Engine
- 智能推理引擎
- 调用大模型 API
- 决策支持

## 环境要求

- Python 3.8+
- CentOS 7+ (用于监控模块)
- LTspice (用于电路仿真)

## 使用方法

```bash
# 安装依赖
pip install -r requirements.txt

# 运行主程序
python -m agents.logic_engine
```

## License

MIT License
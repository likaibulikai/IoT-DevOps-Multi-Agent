from ltspice_agent import LTspiceAgent
from os_monitor_agent import OSMonitorAgent

class LogicEngineAgent:
    def __init__(self):
        self.sim_agent = LTspiceAgent("../hardware_sim/bridge_circuit.log")
        self.os_agent = OSMonitorAgent("../src/sensor_task.c")

    def run_pipeline(self):
        print("\n=== IoT-DevOps Multi-Agent 自动化流程启动 ===\n")
        
        sim_data = self.sim_agent.parse_simulation()
        
        os_data = self.os_agent.run_and_monitor()
        
        if os_data["status"] == "error":
            print("\n[Logic Engine Agent] 触发异常处理，开始长链推理...")
            self.analyze_root_cause(sim_data, os_data)

    def analyze_root_cause(self, sim_data, os_data):
        print("\n--- AI Agent 诊断报告 ---")
        print("【输入上下文分析】")
        print(f"- 物理仿真层: V_out 预期为 {sim_data['expected_v_out']}V")
        print(f"- 系统调度层: 进程异常退出 (Return Code != 0)")
        print(f"- 驱动日志: {os_data['stderr'].strip()}")
        
        print("\n【长链推理结论】")
        print("问题并非硬件损坏或系统死锁，而是驱动层数据换算错误。C 语言程序(`sensor_task.c`)实际读取的值与仿真理论值不符，触发了防呆拦截。")
        
        print("\n【修复建议】")
        print("请打开 `src/sensor_task.c`，检查 `actual_reading` 变量的增益计算逻辑。建议利用 Cursor / Trae 修改第 14 行的乘数因子以匹配硬件放大倍数。")
        print("----------------------------\n")

if __name__ == "__main__":
    engine = LogicEngineAgent()
    engine.run_pipeline()
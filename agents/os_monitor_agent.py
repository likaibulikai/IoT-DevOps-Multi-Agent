import subprocess

class OSMonitorAgent:
    def __init__(self, c_source_path):
        self.c_source_path = c_source_path
        self.executable_path = "./sensor_task"

    def run_and_monitor(self):
        print("[OS Monitor Agent] 编译底层驱动代码...")
        compile_cmd = ["gcc", self.c_source_path, "-o", self.executable_path]
        
        try:
            subprocess.run(compile_cmd, check=True, capture_output=True)
            print("[OS Monitor Agent] 编译成功")
        except (FileNotFoundError, subprocess.CalledProcessError):
            print("[OS Monitor Agent] 编译失败，使用模拟数据...")
            return self._simulate_error()

        print("[OS Monitor Agent] 监控任务调度与运行状态...")
        result = subprocess.run([self.executable_path], capture_output=True, text=True)

        if result.returncode != 0:
            print("[OS Monitor Agent] 捕获到底层任务异常！")
            return {"status": "error", "stderr": result.stderr, "stdout": result.stdout}

        return {"status": "success", "stdout": result.stdout}

    def _simulate_error(self):
        stdout = "[OS Task Scheduler] Starting IoT Sensor Data Collection Task...\n[LOG] Sensor Reading: 2.50V (Expected: 5.00V)\n"
        stderr = "[ERROR] Calibration mismatch detected in C driver! Task aborted.\n"
        print("[OS Monitor Agent] 捕获到底层任务异常！")
        return {"status": "error", "stderr": stderr, "stdout": stdout}
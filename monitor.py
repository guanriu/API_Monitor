import json
import os
from utils.ai_diagnoser import diagnose_issue
import requests
from datetime import datetime

def load_targets(file_path="targets.json"):    
    """读取要监控的接口清单"""
    os.makedirs("reports", exist_ok=True)
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)

def check_interface(target):
    """检查单个接口的状态"""
    name = target["name"]
    url = target["url"]
    expected = target["expected_status"]
    
    print(f"[{datetime.now().strftime('%H:%M:%S')}] 正在监控: {name} ...")
    
    try:
        # 关键：timeout 设为 3 秒。如果 3 秒没回应，直接报错
        response = requests.get(url, timeout=3)
        
        if response.status_code == expected:
            print(f"  ✅ 状态正常 (状态码: {response.status_code})")
            return True, None
        else:
            print(f"  ❌ 状态异常 (预期: {expected}, 实际: {response.status_code})")
            return False, f"状态码异常: 预期{expected}, 实际{response.status_code}"
            
    except requests.exceptions.Timeout:
        # 如果接口卡死，触发了 timeout=3
        print(f"  🚨 接口超时！")
        return False, "请求超时 (Timeout)"
        
    except Exception as e:
        print(f"  🚨 请求失败: {e}")
        return False, str(e)

if __name__ == "__main__":
    targets = load_targets()
    print(f"--- 开始执行监控任务，共 {len(targets)} 个目标 ---")
    
    for target in targets:
        is_healthy, error_msg = check_interface(target)
        if not is_healthy:
            print(f"  🤖 正在呼叫 AI 诊断【{target['name']}】...")
            report = diagnose_issue(target, error_msg)

            print("\n" + "=" * 40)
            print(report)
            print("=" * 40 + "\n")

            safe_name = target["name"].replace(" ", "_")
            report_path = os.path.join("reports", f"{safe_name}_report.md")
            with open(report_path, "w", encoding="utf-8") as f:
                f.write(report)
            print(f"报告已保存：{report_path}")

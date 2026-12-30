import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY=os.getenv("ZHIPU_API_KEY")

def diagnose_issue(target,error_msg):
    if not API_KEY:
        return "m没读到ZHIPU_API_KEY，请检查.env"
    url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}"
    }
    context = f"""
接口名称：{target.get('name')}
请求地址：{target.get('url')}
请求方法：{target.get('method', 'GET')}
预期状态码：{target.get('expected_status')}
实际报错：{error_msg}
"""
    payload = {
        "model": "glm-4-flash",
        "messages": [
            {
                "role": "system",
                "content": "你是资深SRE和软件测试专家，请输出 Markdown 格式的故障诊断报告，必须包含：故障标题、严重程度(P0/P1/P2)、可能根因、排查与修复建议。"
            },
            {"role": "user", "content": context}
        ],
        "temperature": 0.2
    }


    try:
        session = requests.Session()
        session.trust_env = False
        res=requests.post(url,headers=headers,json=payload,timeout=15)
        if res.status_code==200:
            return res.json()["choices"][0]["message"]["content"]
        return f"❌ AI 诊断失败，状态码：{res.status_code}，详情：{res.text}"
    except requests.exceptions.Timeout as e:
        return f"AI诊断超时:{e}"
    except requests.exceptions.RequestException as e:
        return f"❌ AI 诊断异常：{e}"
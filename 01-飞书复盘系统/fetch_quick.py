"""快速拉取飞书日记最新内容，输出到UTF-8文件"""
import requests, json, sys, os

APP_ID = "YOUR_FEISHU_APP_ID"
APP_SECRET = "YOUR_FEISHU_APP_SECRET"
DOC_TOKEN = "MTZBd0snlooBLIxbRljctCfinDe"

OUTPUT_FILE = "C:\\Users\\CCC\\feishu_diary_latest.txt"

# 重定向输出到文件
f = open(OUTPUT_FILE, "w", encoding="utf-8")

def log(s):
    f.write(s + "\n")
    print(s)

session = requests.Session()
session.trust_env = False

resp = session.post(
    "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal",
    json={"app_id": APP_ID, "app_secret": APP_SECRET}
)
data = resp.json()
token = data.get("tenant_access_token", "")
log("Token 获取成功" if data.get("code") == 0 else f"Token 失败: {data}")

headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json; charset=utf-8"
}

log("\n" + "="*60)
log("读取主日记文档...")
log("="*60)

doc_resp = session.get(
    f"https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_TOKEN}/raw_content",
    headers=headers
)
doc_data = doc_resp.json()
if doc_data.get("code") == 0:
    content = doc_data.get("data", {}).get("content", "")
    lines = content.split("\n")

    log(f"文档总行数: {len(lines)}")

    # 查找6/29及之后的内容
    for i, line in enumerate(lines):
        if "6/29" in line or "6/30" in line or "6月29" in line or "6月30" in line or "6/28" in line or "6月28" in line:
            start = max(0, i-1)
            end = min(len(lines), i+50)
            log(f"\n--- 位置 {i}: {line} ---")
            for j in range(start, end):
                if lines[j].strip():
                    log(f"  {lines[j]}")
            log("")

    # 最后50行
    log("\n=== 文档最后50行 ===")
    for line in lines[-50:]:
        if line.strip():
            log(f"  {line}")

log("\n\n" + "="*60)
log("读取自动日记文档...")
log("="*60)

AUTO_TOKEN = "JCXTdRGzVoLGyVx8hcxcDU6OnDh"
auto_resp = session.get(
    f"https://open.feishu.cn/open-apis/docx/v1/documents/{AUTO_TOKEN}/raw_content",
    headers=headers
)
auto_data = auto_resp.json()
if auto_data.get("code") == 0:
    auto_content = auto_data.get("data", {}).get("content", "")
    auto_lines = auto_content.split("\n")
    log(f"自动日记总行数: {len(auto_lines)}")
    log(f"自动日记内容:")
    for line in auto_lines:
        if line.strip():
            log(f"  {line}")
else:
    log(f"读取自动日记失败: {auto_data}")

f.close()
log(f"\n\n结果已保存到: {OUTPUT_FILE}")

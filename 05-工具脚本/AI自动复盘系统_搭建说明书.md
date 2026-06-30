# AI自动复盘系统 — 自助搭建说明书

> 每天写3句话日记 → AI自动生成复盘报告 → 永久存档到Obsidian
> 
> 全程不需要写代码，跟着步骤走，30分钟搞定。

---

## 目录

1. [系统原理](#1-系统原理)
2. [下载安装](#2-下载安装)
3. [配置飞书API](#3-配置飞书api)
4. [部署复盘脚本](#4-部署复盘脚本)
5. [连接DeepSeek AI](#5-连接deepseek-ai)
6. [连接Obsidian](#6-连接obsidian)
7. [每日使用流程](#7-每日使用流程)
8. [提示词大全](#8-提示词大全)
9. [常见问题](#9-常见问题)

---

## 1. 系统原理

### 一句话说清楚

> 你在飞书写日记 → 系统自动拉取 → DeepSeek AI分析 → 生成复盘报告 → 存到Obsidian

### 数据流

```
你写飞书日记
    ↓
Python脚本自动拉取（通过飞书API）
    ↓
DeepSeek AI分析日记内容
    ↓
生成结构化复盘报告
    ↓
自动保存到Obsidian
```

### 你需要准备的

| 工具 | 用途 | 费用 |
|:----|:----|:----|
| 飞书 | 每天写日记 | 免费 |
| Python | 运行脚本 | 免费 |
| DeepSeek API | AI分析日记 | 约1元/1000次分析 |
| Obsidian | 存档复盘报告 | 免费 |
| Claude Code | 运行和管理脚本（可选） | 免费版够用 |

---

## 2. 下载安装

### 2.1 安装飞书

**下载地址：** https://www.feishu.cn/download

1. 注册个人账号（用手机号即可，不需要企业邮箱）
2. 下载桌面版（Windows/Mac）
3. 登录后，在"云文档"里创建一个文档，命名为「每日日记」
4. **以后每天就在这个文档里写日记**

> 💡 日记格式建议：
> ```
> 【2026/6/29】
> 复盘：
> 1. 今天做了什么
> 2. 今天没做成什么
> 3. 学到了什么
> 计划：
> 1. 明天最重要的一件事
> 灵感：
> 今天的一个感悟
> ```

### 2.2 安装Python

**下载地址：** https://www.python.org/downloads/

1. 下载最新版 Python（3.10 或更高）
2. 安装时**勾选 "Add Python to PATH"**
3. 安装完成后，打开命令提示符（cmd），输入 `python --version`，看到版本号即成功

### 2.3 安装Obsidian（可选，用于存档）

**下载地址：** https://obsidian.md/download

1. 下载安装
2. 打开后选择"打开本地仓库" → 新建一个文件夹，比如 `D:\我的复盘`
3. 以后复盘报告会自动存到这个文件夹

### 2.4 安装Claude Code（可选，用于简化操作）

**下载地址：** https://claude.ai/code （在网页下载桌面版）

1. 下载安装 Claude Code 桌面版
2. 登录你的 Claude 账号
3. 之后可以在 Claude Code 中运行复盘命令

> 如果不装Claude Code也没关系，直接用Python运行脚本即可。

---

## 3. 配置飞书API

这一步是为了让脚本能自动读取你在飞书写的日记。

### 3.1 创建飞书应用

1. 打开 https://open.feishu.cn/app
2. 点击"创建企业自建应用"
3. 应用名称填「自动复盘」（随便填）
4. 创建完成后，进入应用
5. 点击左侧「凭证与基础信息」
6. 复制 **App ID** 和 **App Secret**，保存好，后面要用

### 3.2 开通权限

1. 左侧点击「权限管理」
2. 搜索并开通以下权限：

| 权限名称 | 用途 |
|:--------|:----|
| `contact:user.base` | 读取用户信息 |
| `docx:document:readonly` | 读取云文档内容 |
| `drive:drive:readonly` | 读取云空间文件 |

### 3.3 添加应用权限

1. 左侧点击「安全设置」
2. 在「IP白名单」中暂时留空（如果有安全要求再设置）
3. 点击「版本管理与发布」
4. 创建一个版本号（如 1.0.0）
5. 点击"申请发布"
6. **重要：** 需要飞书管理员审批。如果你是自己用的个人账号，在审批页面选择"跳过审批"或联系自己审批

### 3.4 获取文档链接

1. 回到飞书桌面端
2. 打开你用来写日记的那个文档
3. 复制浏览器地址栏中的链接
4. 链接格式类似：`https://xxx.feishu.cn/docx/abc123def456`
5. 最后的 `abc123def456` 就是 **文档ID**，保存好

---

## 4. 部署复盘脚本

### 4.1 下载脚本

创建一个文件夹，比如 `D:\AI复盘系统`，在里面创建以下文件：

**文件1：`feishu_config.py`** — 配置文件

```python
"""飞书配置"""
import json, os

CONFIG_PATH = os.path.join(os.path.dirname(__file__), 'feishu_credentials.json')

def load_config():
    if not os.path.exists(CONFIG_PATH):
        print(f"请先创建 {CONFIG_PATH}")
        return None
    with open(CONFIG_PATH, encoding='utf-8') as f:
        return json.load(f)

def save_config(app_id, app_secret, doc_token):
    config = {
        'app_id': app_id,
        'app_secret': app_secret,
        'doc_token': doc_token
    }
    with open(CONFIG_PATH, 'w', encoding='utf-8') as f:
        json.dump(config, f, ensure_ascii=False, indent=2)
    print(f"配置已保存: {CONFIG_PATH}")
```

**文件2：`feishu_credentials.json`** — 你的凭证（用真实值替换）

```json
{
    "app_id": "你的App ID",
    "app_secret": "你的App Secret",
    "doc_token": "你的飞书日记文档ID"
}
```

### 4.2 安装依赖

打开命令提示符（cmd），运行：

```bash
pip install requests
```

### 4.3 数据拉取脚本

**文件3：`feishu_fetch.py`** — 拉取飞书日记

```python
"""
飞书数据拉取 — 读取飞书记录
"""
import json, requests
from datetime import datetime
from feishu_config import load_config

class FeishuClient:
    def __init__(self):
        config = load_config()
        if not config:
            raise Exception("请先配置 feishu_credentials.json")
        self.app_id = config['app_id']
        self.app_secret = config['app_secret']
        self.doc_token = config['doc_token']
        self.token = self._get_token()
        self.headers = {
            'Authorization': f'Bearer {self.token}',
            'Content-Type': 'application/json; charset=utf-8'
        }

    def _get_token(self):
        url = 'https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal'
        resp = requests.post(url, json={
            'app_id': self.app_id,
            'app_secret': self.app_secret
        })
        return resp.json().get('tenant_access_token', '')

    def get_doc_content(self):
        """读取飞书文档内容"""
        url = f'https://open.feishu.cn/open-apis/docx/v1/documents/{self.doc_token}/raw_content'
        resp = requests.get(url, headers=self.headers)
        return resp.json()

    def fetch_all(self):
        """拉取所有数据"""
        result = {'fetch_time': datetime.now().isoformat()}
        try:
            doc = self.get_doc_content()
            content = doc.get('data', {}).get('content', '')
            result['journal'] = content
            print(f"  日记文档读取成功: {len(content)} 字符")
        except Exception as e:
            print(f"  读取失败: {e}")
        return result

if __name__ == '__main__':
    client = FeishuClient()
    data = client.fetch_all()
    with open('feishu_data.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"数据已保存: feishu_data.json ({len(data.get('journal',''))} 字符)")
```

### 4.4 测试拉取

```bash
python feishu_fetch.py
```

如果显示"日记文档读取成功"，说明飞书API配置正确。如果报错，检查：
- App ID 和 App Secret 是否正确
- 飞书应用是否已发布
- 文档ID是否填写正确

---

## 5. 连接DeepSeek AI

这是核心步骤——让AI帮你分析日记，生成有洞察的复盘报告。

### 5.1 获取DeepSeek API Key

1. 打开 https://platform.deepseek.com/
2. 注册账号
3. 点击左侧「API Keys」
4. 点击「创建API Key」
5. 复制生成的Key，保存好

> 💡 **费用：** DeepSeek API 极便宜，分析一篇日记约0.001元，1000篇约1元。

### 5.2 AI复盘脚本

**文件4：`feishu_review.py`** — AI自动生成复盘报告

```python
"""
AI复盘生成器 — 用DeepSeek分析日记，生成复盘报告
"""
import json, os, requests
from datetime import datetime

DEEPSEEK_API_KEY = "你的DeepSeek API Key"  # 替换成你的Key
DEEPSEEK_URL = "https://api.deepseek.com/v1/chat/completions"

def call_deepseek(prompt):
    """调用DeepSeek API"""
    headers = {
        'Authorization': f'Bearer {DEEPSEEK_API_KEY}',
        'Content-Type': 'application/json'
    }
    data = {
        'model': 'deepseek-chat',
        'messages': [
            {'role': 'user', 'content': prompt}
        ],
        'temperature': 0.7,
        'max_tokens': 2000
    }
    resp = requests.post(DEEPSEEK_URL, headers=headers, json=data)
    return resp.json()['choices'][0]['message']['content']

def load_data():
    """读取飞书数据和抖音数据"""
    data = {}
    if os.path.exists('feishu_data.json'):
        with open('feishu_data.json', encoding='utf-8') as f:
            data['feishu'] = json.load(f)
    return data

def generate_review(data):
    """生成复盘报告"""
    now = datetime.now()
    journal = data.get('feishu', {}).get('journal', '')
    
    # 准备AI分析提示词
    prompt = f"""你是一个复盘教练。请根据以下日记内容，生成一份今日复盘报告。

日记内容：
{journal[:3000]}

请按以下结构输出：

## 一、今日完成事项
从日记中提取今天实际完成的事项，用表格列出。

## 二、核心洞察
从日记中提炼1-2个关键洞察，用一句话说清楚。

## 三、逃避模式识别
如果日记中有反复提但没做的事，标记出来。

## 四、明日行动
根据日记中的计划，给出1-2个具体可执行的建议。

格式要求：
- 用中文，口语化
- 每个观点配一句可收藏的金句
- 语气直接、不废话
- 如果日记内容不足以分析某些板块，如实说，不要编
"""

    print("  AI正在分析日记...")
    analysis = call_deepseek(prompt)
    
    # 组装完整报告
    report = f"""# 每日复盘 — {now.strftime('%Y-%m-%d %H:%M')}

{analysis}

---

*由AI自动生成 | {now.strftime('%Y-%m-%d %H:%M')}*
"""
    return report

def save_review(report):
    """保存复盘报告"""
    # 保存到当前目录
    filename = f'每日复盘_{now.strftime("%Y-%m-%d")}.md'
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(report)
    print(f"  复盘已保存: {filename}")
    
    # 同步到Obsidian
    obsidian_path = os.path.expanduser('~/Obsidian/复盘系统/复盘')
    if os.path.exists(obsidian_path):
        obsidian_file = os.path.join(obsidian_path, filename)
        with open(obsidian_file, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"  已同步到Obsidian: {obsidian_file}")
    return filename

if __name__ == '__main__':
    data = load_data()
    report = generate_review(data)
    save_review(report)
    print("复盘完成！")
```

### 5.3 测试AI复盘

```bash
python feishu_review.py
```

如果一切正常，你会看到：
1. DeepSeek分析你的日记
2. 生成 `每日复盘_2026-XX-XX.md` 文件
3. 如果配置了Obsidian，自动同步过去

---

## 6. 连接Obsidian

### 6.1 创建复盘目录

在Obsidian仓库中创建以下目录结构：

```
你的Obsidian仓库/
├── 复盘/          ← AI生成的复盘报告自动存到这里
├── 日记/          ← 可以手动记一些补充笔记
└── 附件/          ← 资源文件
```

### 6.2 确认自动同步

复盘脚本会自动检测Obsidian路径（`~/Obsidian/复盘系统/复盘/`），如果文件夹存在，自动同步。

如果你想把报告存到其他位置，修改脚本中的 `obsidian_path` 变量：

```python
obsidian_path = r'D:\你的路径\复盘'
```

---

## 7. 每日使用流程

### 你每天要做的事（只需3分钟）

**晚上睡前：**
1. 打开飞书「每日日记」文档
2. 按格式写今天的日记（3-5句话即可）

**第二天早上：**
3. 运行复盘脚本（见下方）
4. 打开Obsidian或复盘文件，看AI生成的复盘报告

### 运行复盘的方式（三选一）

**方式一：双击运行（推荐）**
创建一个 `运行复盘.bat` 文件：

```bat
cd /d D:\AI复盘系统
python feishu_fetch.py
python feishu_review.py
pause
```

以后双击这个bat文件，一键完成。

**方式二：在Claude Code中运行**
如果你装了Claude Code，直接说："复盘"。

**方式三：命令行运行**
```bash
cd D:\AI复盘系统
python feishu_fetch.py
python feishu_review.py
```

---

## 8. 提示词大全

### 8.1 日记模板（你每天写这个）

```
【2026/X/X】
复盘：
1. 今天做了什么？
2. 今天没做成什么？
3. 学到了什么/有什么觉察？
计划：
1. 明天最重要的一件事
灵感：
今天的一个感悟或点子
```

### 8.2 AI分析提示词（已内嵌在脚本中）

复盘脚本中使用的提示词：

```
你是一个复盘教练。请根据以下日记内容，生成一份今日复盘报告。

请按以下结构输出：

## 一、今日完成事项
从日记中提取今天实际完成的事项，用表格列出。

## 二、核心洞察
从日记中提炼1-2个关键洞察，用一句话说清楚。

## 三、逃避模式识别
如果日记中有反复提但没做的事，标记出来。

## 四、明日行动
根据日记中的计划，给出1-2个具体可执行的建议。

格式要求：
- 用中文，口语化
- 每个观点配一句可收藏的金句
- 语气直接、不废话
```

### 8.3 自定义提示词

如果你想让AI用不同的风格分析，修改 `feishu_review.py` 中的 `prompt` 变量。

**严厉教练风格：**
```
你是一个严厉的复盘教练。发现问题直接指出来，不要委婉。
重点标记：哪些事是借口，哪些事是真正的问题。
```

**温柔鼓励风格：**
```
你是一个温暖的复盘伙伴。先肯定今天的进步，再给出温和的建议。
重点标记：今天做对了什么，值得继续的方向。
```

**数据导向风格：**
```
你是一个数据分析师。量化今天的完成率，对比前几天的趋势。
重点标记：完成率变化、时间分配优化建议。
```

---

## 9. 常见问题

### Q1: 飞书API连接失败

**原因：** 最常见的是应用未发布或权限未开通。

**检查：**
1. 确认在飞书开放平台已发布应用（版本管理与发布 → 申请发布）
2. 确认已开通 `docx:document:readonly` 权限
3. 确认 `feishu_credentials.json` 中的 App ID 和 App Secret 正确

### Q2: DeepSeek API报错

**检查：**
1. API Key 是否正确复制
2. DeepSeek账户是否有余额（新注册送15元额度）
3. 网络是否能访问 `api.deepseek.com`（如果遇到网络问题，可以尝试使用国内镜像）

### Q3: 日记读取为空

**检查：**
1. 飞书文档ID是否正确（在文档链接末尾）
2. 文档是否对应用开放了权限（在飞书中将文档权限设为"组织内可阅读"）

### Q4: Obsidian没有同步

**检查：**
1. Obsidian仓库路径是否正确
2. `复盘/` 文件夹是否已创建
3. 脚本中的路径是否匹配

### Q5: 我想用其他AI替代DeepSeek

替换为OpenAI（ChatGPT）：

```python
import openai
openai.api_key = "你的OpenAI Key"
response = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[{"role": "user", "content": prompt}]
)
```

替换为通义千问（阿里）：

```python
# 替换API端点和Key即可，代码结构相同
url = "https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation"
```

---

## 附录：完整文件清单

你的 `D:\AI复盘系统` 文件夹应该包含：

```
AI复盘系统/
├── feishu_credentials.json    ← 你的飞书凭证（自己填）
├── feishu_config.py           ← 配置读取工具
├── feishu_fetch.py            ← 日记拉取脚本
├── feishu_review.py           ← AI复盘生成脚本（含DeepSeek）
├── 运行复盘.bat               ← 一键运行（可选）
├── feishu_data.json           ← 拉取的数据（自动生成）
└── 每日复盘_2026-XX-XX.md     ← 复盘报告（自动生成）
```

---

> **最后提醒：** 这套系统最值钱的部分不是技术，是你的日记。你写的每一篇日记都是数据资产，AI分析得越好，复盘质量越高。所以核心只有一件事——**每天写3句话。**

---

*说明书版本 1.0 | 2026-06-29*

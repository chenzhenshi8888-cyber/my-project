"""
飞书应用配置
============
使用前请先到 https://open.feishu.cn 创建一个企业自建应用，获取以下信息：
1. App ID
2. App Secret
3. 在"权限管理"中添加所需权限
4. 发布应用（审批后生效）
"""
import os
import json

CONFIG_PATH = os.path.join(os.path.dirname(__file__), 'feishu_credentials.json')


def load_config():
    """加载飞书配置"""
    if not os.path.exists(CONFIG_PATH):
        # 首次运行，创建配置模板
        template = {
            "app_id": "请填写你的 App ID",
            "app_secret": "请填写你的 App Secret",
            "note": "请到 https://open.feishu.cn 创建应用获取以上信息"
        }
        with open(CONFIG_PATH, 'w', encoding='utf-8') as f:
            json.dump(template, f, ensure_ascii=False, indent=2)
        print(f"配置文件已创建: {CONFIG_PATH}")
        print("请编辑此文件，填入你的飞书 App ID 和 App Secret")
        return None

    with open(CONFIG_PATH, 'r', encoding='utf-8') as f:
        config = json.load(f)

    if config.get('app_id', '').startswith('请填写') or not config.get('app_id'):
        print("请先编辑 feishu_credentials.json，填入真实的 App ID 和 App Secret")
        return None

    return config


def get_tenant_token(app_id, app_secret):
    """获取 tenant_access_token"""
    import requests
    resp = requests.post(
        'https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal',
        json={'app_id': app_id, 'app_secret': app_secret}
    )
    data = resp.json()
    if data.get('code') != 0:
        raise Exception(f"获取token失败: {data}")
    return data['tenant_access_token']


if __name__ == '__main__':
    config = load_config()
    if config:
        try:
            token = get_tenant_token(config['app_id'], config['app_secret'])
            print(f"飞书连接成功! Token: {token[:20]}...")
        except Exception as e:
            print(f"连接失败: {e}")

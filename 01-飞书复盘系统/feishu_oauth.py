"""
飞书数据拉取（OAuth 用户授权版）
==========================
不需要在后台配权限，运行时弹出浏览器，你点"授权"即可。
"""
import json
import os
import sys
import time
import requests
import webbrowser
from datetime import datetime, timedelta

APP_ID = 'YOUR_FEISHU_APP_ID'
APP_SECRET = 'YOUR_FEISHU_APP_SECRET'
REDIRECT_URI = 'http://127.0.0.1:9999/callback'
CREDENTIALS_FILE = r'C:\Users\CCC\feishu_user_token.json'


def get_user_token():
    """通过 OAuth 获取用户授权 token"""
    # 检查是否有缓存的 token
    if os.path.exists(CREDENTIALS_FILE):
        with open(CREDENTIALS_FILE, 'r') as f:
            saved = json.load(f)
        # 检查是否过期
        expire_time = saved.get('expire_time', 0)
        if time.time() < expire_time - 300:
            print('使用缓存 token...')
            return saved['access_token']
        else:
            # 尝试刷新
            refresh_token = saved.get('refresh_token', '')
            if refresh_token:
                resp = requests.post(
                    'https://open.feishu.cn/open-apis/authen/v1/oidc/refresh_access_token',
                    json={
                        'grant_type': 'refresh_token',
                        'refresh_token': refresh_token,
                        'client_id': APP_ID,
                        'client_secret': APP_SECRET,
                    }
                )
                data = resp.json()
                if data.get('code') == 0:
                    print('Token 已刷新')
                    token = data['data']['access_token']
                    new_refresh = data['data']['refresh_token']
                    expires = data['data']['expires_in']
                    with open(CREDENTIALS_FILE, 'w') as f:
                        json.dump({
                            'access_token': token,
                            'refresh_token': new_refresh,
                            'expire_time': time.time() + expires,
                        }, f)
                    return token

    # 生成 OAuth 链接
    auth_url = (
        'https://open.feishu.cn/open-apis/authen/v1/authorize'
        '?app_id=' + APP_ID +
        '&redirect_uri=' + REDIRECT_URI +
        '&scope=user_access'
    )

    print('\n' + '=' * 60)
    print('将在浏览器中打开飞书授权页面...')
    print('请在浏览器中点击"授权"')
    print('=' * 60 + '\n')

    webbrowser.open(auth_url)

    # 启动本地服务器接收回调
    import http.server

    auth_code = [None]

    class CallbackHandler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            query = self.path.split('?', 1)[-1] if '?' in self.path else ''
            params = dict(p.split('=', 1) for p in query.split('&') if '=' in p)
            auth_code[0] = params.get('code', '')
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            if auth_code[0]:
                self.wfile.write(b'<h2>OK!</h2><p>OK</p><script>window.close()</script>')
            else:
                self.wfile.write(b'<h2>ERROR!</h2>')

        def log_message(self, format, *args):
            pass  # 静默

    server = http.server.HTTPServer(('127.0.0.1', 9999), CallbackHandler)
    server.timeout = 120  # 2分钟超时

    print('等待授权... (超时120秒)')
    try:
        server.handle_request()
    except:
        pass

    if not auth_code[0]:
        print('未收到授权码，请重试')
        return None

    # 用授权码换 token
    resp = requests.post(
        'https://open.feishu.cn/open-apis/authen/v1/oidc/access_token',
        json={
            'grant_type': 'authorization_code',
            'code': auth_code[0],
            'client_id': APP_ID,
            'client_secret': APP_SECRET,
        }
    )
    data = resp.json()
    if data.get('code') != 0:
        print(f'获取token失败: {data}')
        return None

    token = data['data']['access_token']
    refresh_token = data['data']['refresh_token']
    expires = data['data']['expires_in']

    with open(CREDENTIALS_FILE, 'w') as f:
        json.dump({
            'access_token': token,
            'refresh_token': refresh_token,
            'expire_time': time.time() + expires,
        }, f)

    print('授权成功! Token 已保存')
    return token


def fetch_data(token):
    """拉取数据"""
    headers = {
        'Authorization': f'Bearer {token}',
        'Content-Type': 'application/json; charset=utf-8'
    }

    data = {
        'fetch_time': datetime.now().isoformat(),
        'tasks': [],
        'calendar_events': [],
    }

    # 任务
    try:
        resp = requests.get(
            'https://open.feishu.cn/open-apis/task/v2/tasks',
            headers=headers,
            params={'page_size': 50}
        )
        result = resp.json()
        if result.get('code') == 0:
            for item in result.get('data', {}).get('items', []):
                data['tasks'].append({
                    'title': item.get('summary', ''),
                    'status': item.get('is_completed', False),
                    'due_date': str(item.get('due', {})),
                    'url': item.get('url', ''),
                })
            print(f'  任务: {len(data["tasks"])} 个')
        else:
            print(f'  任务获取失败: {result.get("msg")}')
    except Exception as e:
        print(f'  任务异常: {e}')

    # 日历
    try:
        now = datetime.now()
        start = (now - timedelta(days=1)).strftime('%Y-%m-%dT00:00:00+08:00')
        end = (now + timedelta(days=7)).strftime('%Y-%m-%dT23:59:59+08:00')
        resp = requests.get(
            'https://open.feishu.cn/open-apis/calendar/v4/calendars/primary/events',
            headers=headers,
            params={'page_size': 50, 'start_time': start, 'end_time': end}
        )
        result = resp.json()
        if result.get('code') == 0:
            for item in result.get('data', {}).get('items', []):
                data['calendar_events'].append({
                    'summary': item.get('summary', ''),
                    'start_time': str(item.get('start_time', {})),
                    'end_time': str(item.get('end_time', {})),
                })
            print(f'  日历: {len(data["calendar_events"])} 个')
        else:
            print(f'  日历获取失败: {result.get("msg")}')
    except Exception as e:
        print(f'  日历异常: {e}')

    # 保存
    output = r'C:\Users\CCC\feishu_data.json'
    with open(output, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f'\n数据已保存: {output}')
    return data


if __name__ == '__main__':
    print('飞书数据拉取 (OAuth版)')
    token = get_user_token()
    if token:
        data = fetch_data(token)

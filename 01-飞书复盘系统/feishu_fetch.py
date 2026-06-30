"""
飞书数据拉取 — 任务、日历、文件
"""
import json
import requests
from datetime import datetime, timedelta
from feishu_config import load_config, get_tenant_token


class FeishuClient:
    def __init__(self):
        config = load_config()
        if not config: raise Exception("请先配置 feishu_credentials.json")
        self.token = get_tenant_token(config['app_id'], config['app_secret'])
        self.headers = {
            'Authorization': f'Bearer {self.token}',
            'Content-Type': 'application/json; charset=utf-8'
        }
        # Get current user's open_id
        self.open_id = self._get_open_id()

    def _get_open_id(self):
        data = self._get('https://open.feishu.cn/open-apis/contact/v3/users', {'page_size': 5})
        users = data.get('data', {}).get('items', [])
        if users:
            return users[0].get('open_id', '')
        return ''

    def _get(self, url, params=None):
        if params is None: params = {}
        resp = requests.get(url, headers=self.headers, params=params)
        return resp.json()

    def _post(self, url, body=None):
        if body is None: body = {}
        resp = requests.post(url, headers=self.headers, json=body)
        return resp.json()

    # === 任务 ===
    def get_tasks(self):
        tasks = []
        page_token = None
        while True:
            params = {'page_size': 50, 'user_id_type': 'open_id'}
            if page_token: params['page_token'] = page_token
            data = self._get('https://open.feishu.cn/open-apis/task/v2/tasks', params)
            if data.get('code') != 0: break
            for item in data.get('data', {}).get('items', []):
                tasks.append({
                    'title': item.get('summary', ''),
                    'status': 'done' if item.get('is_completed') else 'pending',
                    'due': str(item.get('due', {})),
                    'url': item.get('url', ''),
                })
            if not data.get('data', {}).get('has_more'): break
            page_token = data.get('data', {}).get('page_token')
        return tasks

    # === 日历 ===
    def get_calendar_events(self, days=7):
        now = datetime.now()
        start = (now - timedelta(days=1)).strftime('%Y-%m-%dT00:00:00+08:00')
        end = (now + timedelta(days=days)).strftime('%Y-%m-%dT23:59:59+08:00')

        # 获取所有日历
        cal_data = self._get('https://open.feishu.cn/open-apis/calendar/v4/calendars')
        calendars = [c['calendar_id'] for c in cal_data.get('data', {}).get('calendar_list', [])]
        if not calendars:
            calendars = ['primary']

        events = []
        for cal_id in calendars:
            page_token = None
            while True:
                params = {'page_size': 50, 'start_time': start, 'end_time': end, 'user_id_type': 'open_id'}
                if page_token: params['page_token'] = page_token
                data = self._get(f'https://open.feishu.cn/open-apis/calendar/v4/calendars/{cal_id}/events', params)
                if data.get('code') != 0: break
                for item in data.get('data', {}).get('items', []):
                    events.append({
                        'summary': item.get('summary', ''),
                        'start': str(item.get('start_time', {})),
                        'end': str(item.get('end_time', {})),
                        'calendar': cal_id,
                    })
                if not data.get('data', {}).get('has_more'): break
                page_token = data.get('data', {}).get('page_token')
        return events

    # === 文档内容 ===
    def get_doc_content(self, doc_token):
        """获取飞书文档原始内容"""
        data = self._get(f'https://open.feishu.cn/open-apis/docx/v1/documents/{doc_token}/raw_content')
        if data.get('code') != 0:
            print(f"获取文档失败: {data.get('msg')}")
            return ''
        return data.get('data', {}).get('content', '')

    def get_wiki_doc(self, wiki_token):
        """获取知识库文档内容"""
        # 先获取wiki节点信息
        node = self._get(f'https://open.feishu.cn/open-apis/wiki/v2/spaces/get_node?token={wiki_token}')
        if node.get('code') != 0:
            return None
        obj_token = node.get('data', {}).get('node', {}).get('obj_token', '')
        title = node.get('data', {}).get('node', {}).get('title', '')
        if obj_token:
            content = self.get_doc_content(obj_token)
            return {'title': title, 'content': content, 'obj_token': obj_token}
        return None
    def get_files(self):
        files = []
        page_token = None
        while True:
            params = {'page_size': 50, 'order_by': 'EditedTime', 'direction': 'DESC'}
            if page_token: params['page_token'] = page_token
            data = self._get('https://open.feishu.cn/open-apis/drive/v1/files', params)
            if data.get('code') != 0: break
            for item in data.get('data', {}).get('files', []):
                files.append({
                    'name': item.get('name', ''),
                    'type': item.get('type', ''),
                    'url': item.get('url', ''),
                    'modified': item.get('modified_time', ''),
                })
            if not data.get('data', {}).get('has_more'): break
            page_token = data.get('data', {}).get('page_token')
        return files


def fetch_all():
    client = FeishuClient()
    print("=" * 50)
    print(f"飞书数据拉取 - {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print(f"用户 ID: {client.open_id}")
    print("=" * 50)

    data = {
        'fetch_time': datetime.now().isoformat(),
        'open_id': client.open_id,
        'tasks': [],
        'calendar_events': [],
        'files': [],
    }

    try:
        data['tasks'] = client.get_tasks()
        done = sum(1 for t in data['tasks'] if t['status'] == 'done')
        print(f"\n任务: {len(data['tasks'])} 个 ({done} 完成)")
        for t in data['tasks']:
            icon = 'DONE' if t['status'] == 'done' else 'TODO'
            print(f"  [{icon}] {t['title']}")
    except Exception as e:
        print(f"任务异常: {e}")

    try:
        data['calendar_events'] = client.get_calendar_events()
        print(f"\n日历: {len(data['calendar_events'])} 个事件")
        for e in data['calendar_events'][:10]:
            print(f"  {e['start'][:16]} | {e['summary']}")
    except Exception as e:
        print(f"日历异常: {e}")

    try:
        data['files'] = client.get_files()
        print(f"\n文件: {len(data['files'])} 个")
        for f in data['files'][:10]:
            print(f"  {f['name']}")
    except Exception as e:
        print(f"文件异常: {e}")

    # 拉取指定的Wiki文档
    try:
        print("\n飞书文档:")
        wiki = client.get_wiki_doc('QrAHwAZFYiaH81kFgOlc7aW4nlV')
        if wiki:
            data['wiki_doc'] = wiki
            print(f"  {wiki['title']} ({len(wiki['content'])} 字符)")
        else:
            print(f"  获取失败")
    except Exception as e:
        print(f"文档异常: {e}")

    # 拉取自动写入的日记文档
    try:
        auto_content = client.get_doc_content('JCXTdRGzVoLGyVx8hcxcDU6OnDh')
        if auto_content:
            data['auto_journal'] = {
                'title': '自动日记',
                'content': auto_content
            }
            print(f"  自动日记: ({len(auto_content)} 字符)")
    except Exception as e:
        print(f"  自动日记异常: {e}")

    import os
    os.makedirs(r'C:\Users\CCC\ClaudeCode\06-数据', exist_ok=True)
    with open(r'C:\Users\CCC\ClaudeCode\06-数据\feishu_data.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"\n已保存: feishu_data.json")
    return data


if __name__ == '__main__':
    fetch_all()

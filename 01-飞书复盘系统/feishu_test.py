"""快速测试飞书API"""
import requests, json

APPID = 'YOUR_FEISHU_APP_ID'
SECRET = 'YOUR_FEISHU_APP_SECRET'

r = requests.post('https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal',
                   json={'app_id': APPID, 'app_secret': SECRET})
token = r.json()['tenant_access_token']
h = {'Authorization': 'Bearer ' + token}

# 1. 获取用户列表
print('1. 用户列表:')
r = requests.get('https://open.feishu.cn/open-apis/contact/v3/users?page_size=20', headers=h)
users = r.json().get('data', {}).get('items', [])
print(f'   找到 {len(users)} 个用户, code={r.json().get("code")}')
for u in users[:5]:
    print(f'   {u.get("name","?")} | {u.get("open_id","?")}')

# 2. 用 open_id 查任务
if users:
    my_id = users[0].get('open_id', '')
    print(f'\n2. 用 {my_id} 查任务:')
    r2 = requests.get(
        'https://open.feishu.cn/open-apis/task/v2/tasks',
        headers=h,
        params={'page_size': 10, 'user_id_type': 'open_id'}
    )
    tasks = r2.json().get('data', {}).get('items', [])
    print(f'   任务: {len(tasks)} 个, code={r2.json().get("code")}')

# 3. 日历列表
print('\n3. 日历:')
r3 = requests.get('https://open.feishu.cn/open-apis/calendar/v4/calendars', headers=h)
cals = r3.json().get('data', {}).get('calendar_list', [])
print(f'   日历: {len(cals)} 个, code={r3.json().get("code")}')

# 4. 聊天列表
print('\n4. 聊天:')
r4 = requests.get('https://open.feishu.cn/open-apis/im/v1/chats', headers=h, params={'page_size': 10})
chats = r4.json().get('data', {}).get('items', [])
print(f'   聊天: {len(chats)} 个, code={r4.json().get("code")}')

# 5. 文件列表
print('\n5. 文件:')
r5 = requests.get('https://open.feishu.cn/open-apis/drive/v1/files', headers=h, params={'page_size': 10})
files = r5.json().get('data', {}).get('files', [])
print(f'   文件: {len(files)} 个, code={r5.json().get("code")}')

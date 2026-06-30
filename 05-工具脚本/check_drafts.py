"""check draft status"""
import requests, json, os, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import importlib.util
spec = importlib.util.spec_from_file_location("pub", r"C:\Users\CCC\ClaudeCode\05-工具脚本\publish_waiting_for_happiness.py")
mod = importlib.util.module_from_spec(spec)

APPID = 'YOUR_WECHAT_APPID'
SECRET = 'YOUR_WECHAT_SECRET'

r = requests.get('https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&appid=' + APPID + '&secret=' + SECRET)
token = r.json()['access_token']

# List drafts
resp = requests.post('https://api.weixin.qq.com/cgi-bin/draft/batchget?access_token=' + token, json={'offset': 0, 'count': 5})
data = resp.json()
if 'item' in data:
    for item in data['item']:
        art = item.get('content', {}).get('news_item', [{}])[0]
        title = art.get('title', '')
        print(f'  - {title}')
else:
    print(data)

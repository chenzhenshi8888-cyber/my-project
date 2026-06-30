"""查询公众号状态"""
import requests, json
from datetime import datetime

APPID = 'YOUR_WECHAT_APPID'
SECRET = 'YOUR_WECHAT_SECRET'

r = requests.get('https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&appid=' + APPID + '&secret=' + SECRET)
token = r.json()['access_token']

print('=== 已发布素材数 ===')
r = requests.get('https://api.weixin.qq.com/cgi-bin/material/get_materialcount?access_token=' + token)
print(json.dumps(r.json(), indent=2, ensure_ascii=False))

print()
print('=== 最近草稿 ===')
r = requests.post('https://api.weixin.qq.com/cgi-bin/draft/batchget?access_token=' + token,
    json={'offset':0, 'count':5, 'no_content':1})
if 'errcode' in r.json():
    print('失败:', r.json())
else:
    for item in r.json().get('items', []):
        art = item.get('content',{}).get('news_item',[{}])[0]
        title = art.get('title','')
        t = item.get('update_time',0)
        print(f'  [{datetime.fromtimestamp(t).strftime("%m/%d %H:%M")}] {title}')

print()
print('=== 已发布内容 ===')
r = requests.post('https://api.weixin.qq.com/cgi-bin/freepublish/batchget?access_token=' + token,
    json={'offset':0, 'count':10, 'no_content':1})
if 'errcode' in r.json():
    print('错误:', r.json())
else:
    items = r.json().get('item', [])
    print(f'已发布: {len(items)} 篇')
    for item in items:
        a = item.get('article_list', [{}])[0]
        title = a.get('title', '')
        t = item.get('publish_time', 0)
        print(f'  [{datetime.fromtimestamp(t).strftime("%m/%d %H:%M")}] {title}')


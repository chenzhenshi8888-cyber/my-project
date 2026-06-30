import json

d = json.load(open('C:\\Users\\CCC\\douyin_data.json', 'r', encoding='utf-8'))
api = d.get('_api_responses', {})
items = api.get('list', {}).get('items', [])

print(f'items数量: {len(items)}')
print(f'\n=== 第一个item的keys ===')
item = items[0]
print(list(item.keys()))
print(f'\n=== 完整结构 ===')
print(json.dumps(item, ensure_ascii=False, indent=2))

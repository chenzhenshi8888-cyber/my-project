import json

d = json.load(open('C:\\Users\\CCC\\douyin_data.json', 'r', encoding='utf-8'))

print('=== 顶层keys ===')
for k in d.keys():
    print(f'  {k}')

print(f'\n=== videos 数量: {len(d.get("videos", []))} ===')
print(f'=== overview ===')
ov = d.get('overview', {})
print(json.dumps(ov, ensure_ascii=False, indent=2)[:500])

print(f'\n=== body_preview 长度: {len(d.get("_body_preview", ""))} ===')
body = d.get('_body_preview', '')
if body:
    print(body[:1000])

print(f'\n=== debug_body 长度: {len(d.get("_debug_body", ""))} ===')
debug = d.get('_debug_body', '')
if debug:
    print(debug[:1000])

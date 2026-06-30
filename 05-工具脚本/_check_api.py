import json

d = json.load(open('C:\\Users\\CCC\\douyin_data.json', 'r', encoding='utf-8'))
api = d.get('_api_responses', {})
print(f'API响应数量: {len(api)}')
print(f'Keys: {list(api.keys())}')

for k, v in api.items():
    print(f'\n=== {k} ===')
    if isinstance(v, dict):
        print(f'顶层keys: {list(v.keys())}')
        for k2, v2 in v.items():
            if isinstance(v2, list):
                print(f'  {k2}: list of {len(v2)}')
            elif isinstance(v2, dict):
                print(f'  {k2}: dict keys={list(v2.keys())[:10]}')
                for k3, v3 in v2.items():
                    if isinstance(v3, list):
                        print(f'    {k2}.{k3}: list of {len(v3)}')
            else:
                val = str(v2)
                print(f'  {k2}: {val[:80]}')
    else:
        print(f'  value: {str(v)[:200]}')

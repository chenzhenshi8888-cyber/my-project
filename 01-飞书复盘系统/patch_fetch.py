"""修改 feishu_fetch.py 读取新文档"""
with open('feishu_fetch.py', 'r', encoding='utf-8') as f:
    content = f.read()

old = '''    except Exception as e:
        print(f"文档异常: {e}")

    import os'''

new = '''    except Exception as e:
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

    import os'''

if old in content:
    content = content.replace(old, new)
    with open('feishu_fetch.py', 'w', encoding='utf-8') as f:
        f.write(content)
    print('PASS: feishu_fetch.py updated')
else:
    print('FAIL: could not find the target string')
    # Debug
    import re
    for m in re.finditer(r'except.*文档异常', content):
        print(f'Found at: ...{content[m.start()-20:m.end()+100]}...')

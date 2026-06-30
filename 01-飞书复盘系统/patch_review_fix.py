"""Fix leftover 'entries' references in feishu_review.py"""
with open('feishu_review.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find and fix the leftover block
new_lines = []
skip = False
in_old_block = False

for i, line in enumerate(lines):
    # Check if this is the start of the old duplicate block
    if 'if entries:' in line and i > 160:
        in_old_block = True
        continue

    if in_old_block:
        # Check if we've reached the next section
        if '# ===' in line:
            in_old_block = False
            new_lines.append(line)
        continue

    new_lines.append(line)

with open('feishu_review.py', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

# Verify
with open('feishu_review.py', 'r', encoding='utf-8') as f:
    content = f.read()
if 'if entries:' in content:
    # Find remaining occurrences
    for i, l in enumerate(content.split('\n')):
        if 'if entries:' in l:
            print(f'Still has entries at line {i+1}: {l.strip()[:60]}')
else:
    print('PASS: All entries references removed')

"""Fix all remaining 'entries' references"""
with open('feishu_review.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace remaining 'if entries' with 'if merged'
content = content.replace('if entries and len(entries) >= 2:', 'if merged and len(merged) >= 2:')
content = content.replace("if prev.get('plans'):", "if prev.get('plans'):")  # preserve

# Fix the reference in the suggestions section where entries is used
# Find: "prev = entries[-2]"
content = content.replace('prev = entries[-2]', 'prev = merged[-2]')

with open('feishu_review.py', 'w', encoding='utf-8') as f:
    f.write(content)

# Verify no remaining 'entries' variable references
import re
for i, line in enumerate(content.split('\n')):
    # Only flag variable usage, not comments or function definitions
    if re.search(r'\bentries\b', line) and 'def ' not in line and '#' not in line:
        print(f'Still at line {i+1}: {line.strip()[:80]}')

print('Done')

import re

with open('tests/integrity_check.cjs', 'r', encoding='utf-8') as f:
    cjs_text = f.read()
with open('tests/index.html', 'r', encoding='utf-8') as f:
    html_text = f.read()

# Buscar assert(..., '...')
# Buscar addTestResult(..., '...')
cjs_tests = re.findall(r"assert\([^,]+,\s*['\"]([^'\"]+)['\"]\)", cjs_text)
html_tests = re.findall(r"addTestResult\([^,]+,\s*['\"]([^'\"]+)['\"]\)", html_text)

print(f"Total CJS parsed: {len(cjs_tests)}")
print(f"Total HTML parsed: {len(html_tests)}")

cjs_set = set(cjs_tests)
html_set = set(html_tests)

missing_in_html = [t for t in cjs_tests if t not in html_set]
missing_in_cjs = [t for t in html_tests if t not in cjs_set]

print(f"\n--- EN CJS PERO NO EN HTML ({len(missing_in_html)}) ---")
for m in missing_in_html:
    print("  -", m)

print(f"\n--- EN HTML PERO NO EN CJS ({len(missing_in_cjs)}) ---")
for m in missing_in_cjs:
    print("  -", m)

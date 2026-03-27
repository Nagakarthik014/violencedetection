# Read the file
with open('app.py', 'r') as f:
    lines = f.readlines()

# Fix line 125 - remove extra spaces before comment
for i, line in enumerate(lines):
    if line.strip() == '# Add minimal overlay (no detection info shown)':
        lines[i] = '                # Add minimal overlay (no detection info shown)\n'

# Write back
with open('app.py', 'w') as f:
    f.writelines(lines)

print("Line 125 indentation fixed!")

# Read the file
with open('app.py', 'r') as f:
    content = f.read()

# Fix all indentation issues
lines = content.split('\n')
fixed_lines = []

for i, line in enumerate(lines):
    # Remove leading spaces from comment lines
    if line.strip().startswith('#'):
        fixed_lines.append(line.lstrip())
    # Remove leading spaces from code lines
    else:
        fixed_lines.append(line.rstrip())

# Write back
with open('app.py', 'w') as f:
    f.write('\n'.join(fixed_lines))

print("All indentation issues fixed!")

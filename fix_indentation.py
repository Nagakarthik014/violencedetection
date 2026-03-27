import re

# Read the file
with open('app.py', 'r') as f:
    content = f.read()

# Fix indentation issues
content = re.sub(r'(\n\s+)(# Add minimal overlay)', r'\1\2', content)
content = re.sub(r'(\n\s+)(except Exception as e:)', r'\1\2', content)

# Write back
with open('app.py', 'w') as f:
    f.write(content)

print("Indentation fixed!")

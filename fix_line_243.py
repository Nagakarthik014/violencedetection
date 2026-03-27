# Read the file
with open('app.py', 'r') as f:
    content = f.read()

# Fix the specific indentation issue - remove extra spaces
content = content.replace('                \n', '\n')

# Write back
with open('app.py', 'w') as f:
    f.write(content)

print("Line 243 indentation fixed!")

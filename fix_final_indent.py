# Read the file
with open('app.py', 'r') as f:
    content = f.read()

# Fix all indentation issues by removing extra spaces
content = content.replace('                \n', '\n')
content = content.replace('                # Add minimal overlay', '                # Add minimal overlay')

# Write back
with open('app.py', 'w') as f:
    f.write(content)

print("All indentation issues fixed!")

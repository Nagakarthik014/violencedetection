# Read the file
with open('app.py', 'r') as f:
    lines = f.readlines()

# Fix the specific indentation issue
for i, line in enumerate(lines):
    if line.strip() == '# Add minimal overlay (no detection info shown)':
        # Remove extra spaces before the comment
        lines[i] = '                # Add minimal overlay (no detection info shown)\n'
    elif line.strip().startswith('overlay_frame = frame.copy()'):
        # Fix indentation for overlay_frame line
        lines[i] = '                overlay_frame = frame.copy()\n'

# Write back
with open('app.py', 'w') as f:
    f.writelines(lines)

print("Indentation fixed at line 126!")

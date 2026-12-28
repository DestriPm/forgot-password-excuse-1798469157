import os

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write("Forgot my password again because my cat Gary walked on the keyboard and now I live in permanent digital exile with zero backups.")

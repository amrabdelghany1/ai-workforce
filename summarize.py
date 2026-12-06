import sys

if len(sys.argv) < 2:
    print("الاستخدام: python3 summarize.py <ملف>")
    sys.exit(1)

path = sys.argv[1]
with open(path, encoding="utf-8") as f:
    lines = f.readlines()

words = sum(len(line.split()) for line in lines)
headings = [line.strip() for line in lines if line.lstrip().startswith("#")]

print("الملف:", path)
print("عدد السطور:", len(lines))
print("عدد الكلمات:", words)
print("عدد العناوين:", len(headings))
for h in headings:
    print(h)

from collections import Counter

LIMIT = 3
failed = Counter()

with open("auth.log") as f:
    for line in f:
        if "Failed password" in line:
            ip = line.split("from ")[1].strip()
            failed[ip] += 1

print("Failed login report")
print("-" * 30)
for ip, count in failed.most_common():
    alert = "  <-- SUSPICIOUS" if count >= LIMIT else ""
    print(f"{ip}: {count} failed attempts{alert}")
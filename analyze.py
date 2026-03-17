import re
from collections import Counter

# Step 1 — Read the file

with open("Clove_Dental_20260312.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

print("Total log entries:", len(lines))
print(lines[0])


# Step 2 — Extract campaign names

campaigns = []

for line in lines:
    match = re.search(r'\s([A-Za-z_]+_Search_[A-Za-z_]+)', line)
    if match:
        campaigns.append(match.group(1))

campaign_counts = Counter(campaigns)

print("Top campaigns:")
print(campaign_counts.most_common(10))
print(lines[:5])

# Step 3 — Detect change types
change_types = []

for line in lines:
    if "changed" in line:
        change_types.append("changed")
    if "paused" in line:
        change_types.append("paused")
    if "create" in line.lower():
        change_types.append("created")

from collections import Counter

print("\nChange Types Count:")
print(Counter(change_types))

# Step 4 — Extract user emails

emails = []

for line in lines:
    match = re.search(r'[\w\.-]+@[\w\.-]+', line)
    if match:
        emails.append(match.group())

from collections import Counter

print("\nMost Active Users:")
print(Counter(emails).most_common(5))

# Step 5 — Extract campaign names
campaigns = []

for line in lines:
    match = re.search(r'Implant_[A-Za-z_]+', line)
    if match:
        campaigns.append(match.group())

from collections import Counter

print("\nTop Campaigns:")
print(Counter(campaigns).most_common(5))

# Step 6 — Extract timestamps
timestamps = []

for line in lines:
    match = re.search(r'\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}', line)
    if match:
        timestamps.append(match.group())

print("\nFirst 10 timestamps:")
print(timestamps[:10])

# Step 7 — Detect changed fields
fields = []

for line in lines:
    if "field_type changed" in line:
        fields.append("field_type")

    if "resource_name changed" in line:
        fields.append("resource_name")

    if "source changed" in line:
        fields.append("source")

from collections import Counter

print("\nMost Changed Fields:")
print(Counter(fields))
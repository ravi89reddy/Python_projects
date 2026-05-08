# Simple table using string formatting

headers = ["Name", "Age", "City"]
rows = [
    ["Alice", 30, "New York"],
    ["Bob", 25, "London"],
    ["Charlie", 35, "Tokyo"],
    ["Diana", 28, "Paris"],
]

col_widths = [max(len(str(row[i])) for row in [headers] + rows) for i in range(len(headers))]

def print_row(row):
    print("| " + " | ".join(str(cell).ljust(col_widths[i]) for i, cell in enumerate(row)) + " |")

def print_separator():
    print("+-" + "-+-".join("-" * w for w in col_widths) + "-+")

print_separator()
print_row(headers)
print_separator()
for row in rows:
    print_row(row)
print_separator()

chart = [

    ["Empty", "Empty", "Empty", "Empty"],
    ["Empty", "Empty", "Empty", "Empty"],
    ["Empty", "Empty", "Empty", "Empty"],

]

while True:
    name = input("Student name (or press Enter to finish): ").strip()
    if name == "":
        break

    row = int(input("Row (0-2): "))
    col = int(input("Seat (0-3): "))

    if row < 0 or row >= len(chart) or col < 0 or col >= len(chart[row]):
        print("Invalid seat. Try again.")
        continue

    if chart[row][col] != "Empty":
        print(f"Seat is occupied by {chart[row][col]}.")
        continue

    chart[row][col] = name

    print(chart[0])
    print(chart[1])
    print(chart[2])

empty = sum(row.count("Empty") for row in chart)
print(f"empty: {empty}")




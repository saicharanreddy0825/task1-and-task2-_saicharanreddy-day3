target = int(input("Enter target units: "))
workers = int(input("Enter workers per shift: "))
defect_rate = int(input("Enter defect rate (%): "))

total_produced = 0

for shift in range(1, 4):

    produced = 0
    defects = 0

    print("\nShift", shift)

    for cycle in range(1, 21):

        if total_produced >= target:
            break

        defect = int(input("Enter 1 for defect item, 0 for good item: "))

        if defect == 1:
            defects += 1
            continue

        produced += 1
        total_produced += 1

    productivity = produced / workers

    print("Items Produced =", produced)
    print("Defects =", defects)
    print("Worker Productivity =", productivity)

    if total_produced >= target:
        print("Target Reached!")
        break

print("\nTotal Production =", total_produced)

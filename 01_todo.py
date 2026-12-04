tasks = []

tasks.append(input("Task 1: "))
tasks.append(input("Task 2: "))
tasks.append(input("Task 3: "))

print(tasks)
print(f"You have {len(tasks)} tasks")
print(f"First job: {tasks[0]}")
print(f"second job: {tasks[1]}")
print(f"third Job: {tasks[2]}")

number = int(input("Done with task: "))
done = tasks.pop(number - 1)

print(f"completed: {tasks}")
print(f"remaining: {tasks}")


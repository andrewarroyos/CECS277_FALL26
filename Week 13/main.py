# Group 16
# Andrew Arroyos
# Michael Sena
# Lab 13 - Iterator - Task List

import check_input
from tasklist import Tasklist

def main():
  """
  Create a program that maintains a task list for the user.
  The user should be able to view the tasks in three different ways:
    - the list in its original order (insertion order),
    - the list ordered by the tasks’ due dates,
    - or the list ordered by the tasks priorities.
  The user will also be able to add new tasks to the list, as well as marking a task as completed.
  The program will read the list from a file (‘tasklist.txt’) when the program begins and then write back any remaining incomplete tasks back to the file when the user quits the program.
  """
  tasks = Tasklist("tasklist.txt")

  choice = 0
  while choice != 6:
    print("-Tasklist-")
    print("1. View all tasks")
    print("2. View tasks by deadline")
    print("3. View tasks by priority")
    print("4. Add task")
    print("5. Mark task complete")
    print("6. Save and quit")
    choice = check_input.get_int_range("Enter choice: ", 1, 6)

    if choice == 1:
      for task in tasks:
        print(task)
    elif choice == 2:
      for task in tasks.deadline_iterator():
        print(task)
    elif choice == 3:
      for task in tasks.priority_iterator():
        print(task)
    elif choice == 4:
      name = input("Enter task name: ")
      month = check_input.get_int_range("Enter due month: ", 1, 12)
      day = check_input.get_int_range("Enter due day: ", 1, 31)
      year = check_input.get_int_range("Enter due year: ", 2000, 2100)
      priority = check_input.get_int_range("Enter priority (1 = High, 2 = Med, 3 = Low): ", 1, 3)
      # :02d zero-pads month and day to two digits (e.g. 3 -> 03)
      date = f"{month:02d}/{day:02d}/{year}"
      tasks.add_task(name, date, priority)
    elif choice == 5:
      # display 1-based numbers, then convert back to a 0-based index
      for num, task in enumerate(tasks, 1):
        print(f"{num}. {task}")
      index = check_input.get_int_range("Enter task to mark complete: ", 1, len(tasks))
      tasks.mark_complete(index - 1)

  tasks.save_file("tasklist.txt")

main()

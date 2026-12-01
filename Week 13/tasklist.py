from task import Task

class Tasklist:

  # function: initializer
  def __init__(self, filename):
    """
    read in the tasks from the file (name,date,priority per line),
    construct each Task object, and append it to the tasklist.
    """
    self.tasklist = []
    with open(filename) as file:
      for line in file:
        line = line.strip()
        if line:
          name, date, priority = line.split(",")
          self.tasklist.append(Task(name, date, priority))

  # function: __iter__
  def __iter__(self):
    """
    initialize the iterator attribute i and return self.
    """
    self.i = 0
    return self

  # function: __next__
  def __next__(self):
    """
    return the Task at the current position and advance,
    raising StopIteration at the end of the tasklist.
    """
    if self.i >= len(self.tasklist):
      raise StopIteration
    task = self.tasklist[self.i]
    self.i += 1
    return task

  # function: __len__
  def __len__(self):
    """
    returns the number of tasks in the list.
    """
    return len(self.tasklist)

  # function: add_task
  def add_task(self, name, date, priority):
    """
    construct a new task and append it to the tasklist.
    """
    self.tasklist.append(Task(name, date, priority))

  # function: mark_complete
  def mark_complete(self, index):
    """
    call complete_task on the task at the given (0-based) index.
    """
    self.tasklist[index].complete_task()

  # function: save_file
  def save_file(self, filename):
    """
    write the remaining incomplete tasks back to the file
    using the Task's repr method.
    """
    with open(filename, "w") as file:
      for task in self.tasklist:
        if not task.completed:
          file.write(repr(task) + "\n")

  # function: deadline_iterator
  def deadline_iterator(self):
    """
    construct and return a DeadlineIterator object.
    """
    return DeadlineIterator(self.tasklist)

  # function: priority_iterator
  def priority_iterator(self):
    """
    construct and return a PriorityIterator object.
    """
    return PriorityIterator(self.tasklist)


class DeadlineIterator:

  # function: initializer
  def __init__(self, tasks):
    """
    add all incomplete tasks to the tasklist and
    sort them using by_due_date as the key.
    """
    self.tasklist = []
    for task in tasks:
      if not task.completed:
        self.tasklist.append(task)
    self.tasklist.sort(key=self.by_due_date)

  # function: __iter__
  def __iter__(self):
    """
    initialize the iterator attribute i and return self.
    """
    self.i = 0
    return self

  # function: __next__
  def __next__(self):
    """
    return the Task at the current position and advance,
    raising StopIteration at the end of the tasklist.
    """
    if self.i >= len(self.tasklist):
      raise StopIteration
    task = self.tasklist[self.i]
    self.i += 1
    return task

  # function: by_due_date
  def by_due_date(self, task):
    """
    split the due date (mm/dd/yyyy) and return
    (year, month, day, name) for sorting.
    """
    month, day, year = task.date.split("/")
    return (int(year), int(month), int(day), task.name)


class PriorityIterator:

  # function: initializer
  def __init__(self, tasks):
    """
    add all incomplete tasks to the tasklist and
    sort them using by_priority as the key.
    """
    self.tasklist = []
    for task in tasks:
      if not task.completed:
        self.tasklist.append(task)
    self.tasklist.sort(key=self.by_priority)

  # function: __iter__
  def __iter__(self):
    """
    initialize the iterator attribute i and return self.
    """
    self.i = 0
    return self

  # function: __next__
  def __next__(self):
    """
    return the Task at the current position and advance,
    raising StopIteration at the end of the tasklist.
    """
    if self.i >= len(self.tasklist):
      raise StopIteration
    task = self.tasklist[self.i]
    self.i += 1
    return task

  # function: by_priority
  def by_priority(self, task):
    """
    return (priority, name) for sorting.
    """
    return (int(task.priority), task.name)

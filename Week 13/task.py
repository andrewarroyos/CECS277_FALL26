class Task:
  
  #function: initializer
  def __init__(self, name, date, priority):
    """
    assign the parameters to the attributes
    and set the completion status to False.
    """
    self.name = name
    self.date = date
    self.priority = priority
    self.completed = False

  # function: __str__
  def __str__(self):
    """
    returns the task for display in the format:
    '[X] name Due: due_date Priority: priority'
    """
    check = "X" if self.completed else " "
    levels = {1: "High", 2: "Med", 3: "Low"}
    return f"[{check}] {self.name} Due: {self.date} Priority: {levels[int(self.priority)]}"

  # function: __repr__
  def __repr__(self):
    """
    returns the task for writing to the file in the format:
    'name,due_date,priority'
    """
    return f"{self.name},{self.date},{self.priority}"

  # function: complete_task
  def complete_task(self):
    """
    sets the completed attribute to True
    """
    self.completed = True

class Task:
  
  #function: initializer
  def __init__(self, name, date, priority):
    """
    assign the parameters to the attributes
    and set the completion status to False.
    """
    self._name = name
    self._date = date
    self._priority = priority
    self._completed = False

  # function: name getter
  @property
  def name(self):
    return self._name

  # function: date getter
  @property
  def date(self):
    return self._date

  # function: priority getter
  @property
  def priority(self):
    return self._priority

  # function: completed getter
  @property
  def completed(self):
    return self._completed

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
    self._completed = True

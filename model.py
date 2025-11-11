import random
from agents import DirtyTail, CleaningRobot
import mesa

class CleaningModel(mesa.Model):
  def __init__(self,width,height,num_cleaning_robots,dirt_percent):
    super().__init__()
    self.width = width
    self.height = height
    self.num_cleaning_robots = num_cleaning_robots
    self.dirt_percent = dirt_percent
    self.dirty_initial_tails = 0
    self.cleaned_cells = 0
    self.total_movements = 0
    self.steps_needed = 0

    #grid for simulation
    self.grid = mesa.space.MultiGrid(self.width, self.height, torus=True)

    #init dirty cells
    for x in range(self.grid.width):
      for y in range(self.grid.height):
        if random.random() < dirt_percent:
          dirty_tail = DirtyTail(self)
          self.grid.place_agent(dirty_tail,(x,y))
          self.dirty_initial_tails += 1

    #init cleaning robots
    for _ in range(num_cleaning_robots):
      robot = CleaningRobot(self)
      self.grid.place_agent(robot,(0,0))

    self.running = True

  def step(self):
    self.agents.shuffle_do("step")

  def run_model(self, step_count):
    for i in range(step_count):
      if self.dirty_initial_tails == self.cleaned_cells:
        break
      if self.running:
        self.step()
        self.steps_needed += 1
    self.running = False

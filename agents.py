import mesa
import random


class DirtyTail(mesa.Agent):
  def __init__(self, model) -> None:
    super().__init__(model)
    self.isDirty = True

class CleaningRobot(mesa.Agent):
  def __init__(self, model) -> None:
    super().__init__(model)
    self.movements = 0
  def step(self):
    x, y = self.pos
    #cleaning logic
    cell_agents = self.model.grid.get_cell_list_contents([self.pos])
    for agent in cell_agents:
      if agent is not self:
        if isinstance(agent, DirtyTail):
          if agent.isDirty:
            agent.isDirty = False;
            self.model.cleaned_cells += 1
            return
    # moving logic
    moves = [(-1,-1), (-1,0), (-1,1),
              (0,-1),          (0,1),
              (1,-1),  (1,0),  (1,1)]
    dx, dy = random.choice(moves)
    nx, ny = x + dx, y + dy
    if 0 <= nx < self.model.width and 0 <= ny < self.model.height:
        self.model.grid.move_agent(self, (nx, ny))
        self.movements += 1
        self.model.total_movements += 1

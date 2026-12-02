from environment import Environment
from events import Events

class Game_name:
    def __init__(self):
        self.game_environment = Environment()
        self.game_events = Events(self.game_environment)
    def run_program(self):
        keep_running = True
        while keep_running:
            keep_running = self.game_events.process()

    def finish(self):
        self.game_environment.finish()

program = Game_name()
program.run_program()
program.finish()
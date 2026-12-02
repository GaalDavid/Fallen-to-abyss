from InputHandler import InputHandler
from collision import Collision
from drawing import Drawing
from player import Player

class Events:
    def __init__(self ,environment):
        self.env = environment
        self.player = Player(self.env.spawn_x, self.env.spawn_y)
        self.collision = Collision(self.env, self.player, self.env.map)
        self.drawing = Drawing(self.env, self.player)
        self.input_handler = InputHandler(self.env, self.player)

    def process(self):
        for event in self.env.event_get():
            if event.type == self.env.QUIT:
                print("Game closed")
                return False # we need to terminate, return no more processing!

            self.input_handler.handle_event(event)

        #back to handle
        self.player.update(
            self.env.tick(60),
            self.input_handler.get_direction(),
        )
        self.collision.resolve_movement()
        self.drawing.draw()
        return True # we can continues
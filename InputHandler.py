class InputHandler:
    def __init__(self, environment, player):
        self.env = environment
        self.player = player
        self.jump_keys = (self.env.key_space, self.env.key_up, self.env.key_W)

    def handle_event(self, event):
        if event.type == self.env.KEYDOWN():
            self.handle_keyboard(event)
        elif event.type == self.env.KEYUP():
            self.handle_key_release(event)
        elif event.type == self.env.MOUSEBUTTONDOWN():
            self.handle_mouse(event)

    def handle_mouse(self, event):
        if event.button == self.env.mousescroll_up:
            print("Mouse wheel scrolled up")
        elif event.button == self.env.mousescroll_down:
            print("Mouse wheel scrolled down")
        elif event.button == self.env.mouse_middle:
            print("Middle mouse button clicked")
            mouse_x, mouse_y = self.env.mouse_get_pos()
            print(f"Mouse position: ({mouse_x}, {mouse_y})")
        elif event.button == self.env.mouse_left:
            print("Left mouse button clicked")
        elif event.button == self.env.mouse_right:
            print("Right mouse button clicked")

    def handle_keyboard(self, event):
        if event.key == self.env.key_F11:
            self.env.toggle_screen()


    def handle_key_release(self, event):
        if event.key in self.jump_keys:
            self.jump_released = self.env.get_ticks()


    def get_direction(self):
        keys = self.env.key_get_pressed()
        direction_x = int(keys[self.env.key_right] or keys[self.env.key_D]) - int(
            keys[self.env.key_left] or keys[self.env.key_A]
        )
        direction_y = int(keys[self.env.key_down] or keys[self.env.key_S]) - int(
            keys[self.env.key_up] or keys[self.env.key_W]
        )
        return self.env.Vector2(direction_x, direction_y)

    def key_got_pressed(self, dt):
        keys = self.env.key_get_pressed()
        if keys[self.env.key_space] or keys[self.env.key_up] or keys[self.env.key_W]:
            direction = self.get_direction()
            self.player.jump(direction, dt)
        
        if keys[self.env.key_left] or keys[self.env.key_A]:
            direction = self.get_direction()
            self.player.walk(direction, dt)
        if keys[self.env.key_right] or keys[self.env.key_D]:
            direction = self.get_direction()
            self.player.walk(direction, dt)
        if keys[self.env.key_down] or keys[self.env.key_S]:
            direction = self.get_direction()
            self.player.walk(direction, dt)
        
        if keys[self.env.shift]:
            pass
class Player:
    def __init__(self, spawn_x, spawn_y):
        self.speed = 300
        self.size = 16
        self.x = spawn_x
        self.y = spawn_y
        self.width = 11
        self.height = 21
        self.future_x = self.x
        self.future_y = self.y

        self.gravity = 1000
        self.jump_strength = 300
        self.max_jump_hold_time = 150
        self.velocity_y = 0
        self.on_ground = False

    def update(self, dt, direction):
        if direction.length_squared() > 0:
            direction = direction.normalize()

        self.future_x = self.x + direction.x * self.speed * dt
        if not self.on_ground:
            self.velocity_y += self.gravity * dt
        else:
            self.velocity_y = 0
        self.future_y = self.y + self.velocity_y * dt

    def jump(self, jump_pressed_time, jump_released_time, dt):
        if not self.on_ground:
            print("Jump requested but player is not on the ground.")
            return
        print(dt)
        held_ms = max(0, jump_released_time - jump_pressed_time)
        hold_ratio = min(1.0, held_ms / self.max_jump_hold_time)
        jump_scale = 0.55 + 0.45 * hold_ratio
        self.velocity_y = -self.jump_strength * jump_scale
        self.future_y = self.y + self.velocity_y * dt
        self.on_ground = False

#dash
#cancel jump movement when atacking downwards
#improving jump mechanism 1 diable jigglepeak, 2 advanced gravisty
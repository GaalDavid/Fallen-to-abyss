class Player:
    def __init__(self, spawn_x, spawn_y):
        self.block_size = 16
        self.x = spawn_x
        self.y = spawn_y
        self.width = 11
        self.height = 21
        self.future_x = self.x
        self.future_y = self.y
        self.last_direction_x = 1
        self.last_direction_y = 0

        self.walk_velocity = (8 * self.block_size)  
        self.sprint_velocity_time = 0.5
        self.sprint_max_speed = (16 * self.block_size)
        self.horizontal_speed = 0
        self.iswalking = True


        self.jump_count = 2
        self.initial_gravity = (10 * self.block_size)
        self.jump_strength = 100
        self.max_jump_hold_time = 150
        self.gforce = 0
        self.on_ground = False

        self.dash_velocity = (20 * self.block_size)
        self.dash_cooldown = 1.0

    def update(self, dt):
        if self.on_ground == False:
            self.apply_gravity(dt)
        if self.on_ground == True:
            pass

    def sneak(self, direction, dt):
        pass

    def apply_gravity(self, dt):
        self.gforce += self.initial_gravity * dt
        self.future_y += self.gforce * dt

    def walk(self, direction, dt):
        if direction.length_squared() > 0:
            direction = direction.normalize()
            if self.on_ground:
                self.future_x = self.x + direction.x * self.walk_velocity * dt
            elif self.on_ground == False:
                self.future_x = self.x + direction.x * self.walk_velocity * dt

    def sprint(self, direction, dt):
        if direction.length_squared() > 0:
            direction = direction.normalize()
            if self.on_ground:
                self.future_x = self.x + direction.x * self.sprint_max_speed * dt
        
    def dash(self, direction, dt):
        if direction.length_squared() > 0:
            direction = direction.normalize()
            if self.on_ground:
                self.future_x = self.x + self.dash_velocity * dt

    def jump(self,direction, dt):
        if self.on_ground == True:
            self.gforce = -self.jump_strength
            self.future_y += self.gforce * dt
            self.jump_count -= 1

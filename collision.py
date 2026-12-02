class Collision:
    def __init__(self, env, player, game_map):
        self.env = env
        self.player = player
        self.map = game_map

    def collision_detected(self, x, y):
        player_rect = self.env.Rectangle(x, y, self.player.width, self.player.height)

        for layer in self.map.visible_layers:
            if getattr(layer, "name", "").lower() != "collision":
                continue

            for tile_x, tile_y, gid in layer:
                if gid == 0:
                    continue

                tile_rect = self.env.Rectangle(
                    tile_x * self.map.tilewidth,
                    tile_y * self.map.tileheight,
                    self.map.tilewidth,
                    self.map.tileheight,
                )

                if player_rect.colliderect(tile_rect):
                    return True

        return False

    def resolve_movement(self):
        next_x = self.player.future_x
        next_y = self.player.future_y

        if self.collision_detected(next_x, self.player.y):
            next_x = self.player.x

        self.player.on_ground = False
        if self.collision_detected(next_x, next_y):
            if next_y > self.player.y:
                self.player.on_ground = True
                self.player.velocity_y = 0
            elif next_y < self.player.y:
                self.player.velocity_y = max(self.player.velocity_y, 0)
            next_y = self.player.y
        elif next_y >= self.player.y and self.collision_detected(next_x, next_y + 1):
            self.player.on_ground = True
            self.player.velocity_y = 0

        self.player.x = next_x
        self.player.y = next_y
        self.player.future_x = next_x
        self.player.future_y = next_y
#





class Collision:
    def __init__(self, env, player, game_map):
        self.env = env
        self.player = player
        self.map = game_map

    #check the whole map for collision with the player, if the player collides with any tile in the collision layer return True, else return False
    def collision_detected(self, x, y):
        #x, y are the future positions of the player, we need to check if the player will collide with any tiles in the collision layer
        player_rect = self.env.Rectangle(x, y, self.player.width, self.player.height)

        for layer in self.map.visible_layers:
            #skip layers that are not the collision layer
            if getattr(layer, "name", "").lower() != "collision":
                continue

            #check if the player rectangle collides with any tiles in the collision layer.
            for tile_x, tile_y, gid in layer:
                if gid == 0:
                    continue

                #create a rectangle for the tile
                tile_rect = self.env.Rectangle(
                    tile_x * self.map.tilewidth,
                    tile_y * self.map.tileheight,
                    self.map.tilewidth,
                    self.map.tileheight,
                )

                #check if the player rectangle collides with the tile rectangle
                if player_rect.colliderect(tile_rect):
                    return True

        return False

    def resolve_movement(self):
        next_x = self.player.future_x
        next_y = self.player.future_y


        # Check for horizontal collisions if player will hit a wall it will stop moving in that direction
        if self.collision_detected(next_x, self.player.y):
            next_x = self.player.x

            self.player.on_ground = False

        # Check for vertical collisions
        if self.collision_detected(next_x, next_y):
            
            #if we are moving down
            if next_y > self.player.y:
                self.player.on_ground = True
                self.player.gforce = 0
            
            #if we are moving up
            elif next_y < self.player.y:
                next_y = max(next_y, 0)
            
            next_y = self.player.y
        
        #check if we are on the ground, if we are not on the ground and we are moving down, we need to check if we are colliding with the ground
        elif next_y >= self.player.y and self.collision_detected(next_x, next_y + 1):
            self.player.on_ground = True
            self.player.gforce = 0

        self.player.x = next_x
        self.player.y = next_y
        self.player.future_x = next_x
        self.player.future_y = next_y
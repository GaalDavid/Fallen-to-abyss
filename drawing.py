class Drawing:
    def __init__(self, environment, player):
        self.env = environment
        self.player = player
        self.map = self.env.map

    def _draw_layer_tiles(self, layer):
        for x, y, gid in layer:
            if gid == 0:
                continue

            tile = self.map.get_tile_image_by_gid(gid)
            pos = (x * self.map.tilewidth, y * self.map.tileheight)
            self.env.screen.blit(tile, pos)

    def draw(self):
        self.env.screen.fill((0, 0, 0))

        for layer in self.map.visible_layers:
            layer_name = getattr(layer, "name", "").lower()
            if layer_name == "background":
                self._draw_layer_tiles(layer)
            elif layer_name == "collision":
                self._draw_layer_tiles(layer)

        self.env.screen.blit(self.env.player_image, (self.player.x, self.player.y))
        self.env.display_update()
import os
import pygame
import sys
from pytmx.util_pygame import load_pygame
from pathlib import Path

class Environment:
    def __init__(self):
        os.environ['SDL_VIDEO_CENTERED'] = '1'
        pygame.init()
        self.clock = pygame.time.Clock()

        #keydefenition
        self.key_u = pygame.K_u
        self.QUIT = pygame.QUIT
        self.resize = pygame.VIDEORESIZE
        self.key_up = pygame.K_UP
        self.key_right = pygame.K_RIGHT
        self.key_left = pygame.K_LEFT
        self.key_down = pygame.K_DOWN
        self.key_W = pygame.K_w
        self.key_D = pygame.K_d
        self.key_A = pygame.K_a
        self.key_S = pygame.K_s
        self.key_space = pygame.K_SPACE
        self.key_F11 = pygame.K_F11
        self.key_ESCAPE = pygame.K_ESCAPE
        self.mouse_left = pygame.BUTTON_LEFT
        self.mouse_right = pygame.BUTTON_RIGHT
        self.mouse_middle = pygame.BUTTON_MIDDLE
        self.mousescroll_up = pygame.BUTTON_WHEELUP
        self.mousescroll_down = pygame.BUTTON_WHEELDOWN

        #display defenition
        self.is_fullscreen = True
        self.display_info = pygame.display.Info()
        self.fullscreen_w = self.display_info.current_w
        self.fullscreen_h = self.display_info.current_h
        self.screen_mid_x = self.fullscreen_w // 2
        self.screen_mid_y = self.fullscreen_h // 2
        self.vsync = 0 
        self.screen = pygame.display.set_mode(
                size=(self.fullscreen_w, self.fullscreen_h), #screen resolution
                flags=pygame.RESIZABLE | pygame.DOUBLEBUF, #screen adjusting permission
                vsync=self.vsync
            )
        pygame.display.set_caption("Fallen to abyss") #Game_name_on the window

        #asset defenition
        asset_dir = Path(__file__).resolve().parent / "assets"
        self.mappath = asset_dir / "maps" / "map.tmx"
        self.map = load_pygame(str(self.mappath))
        #mappath = Path(__file__).parent / "assets" / "maps" / "map.tmx"
        self.map = load_pygame(str(self.mappath)) #load map with pygame tile surfaces
        self.player_image = pygame.image.load(Path(__file__).parent / "assets" / "textures" / "player" / "ShadeSidev3.png").convert_alpha() #load player sprite
        #self.collision_layer = self.map.get_layer_by_name("collision") #get collision layer

        #player defenition
        player_objects = self.map.get_layer_by_name("Player")
        spawn = next(obj for obj in player_objects if obj.name == "Starting_point")
        self.spawn_x = spawn.x
        self.spawn_y = spawn.y

    def toggle_screen(self):
        if self.is_fullscreen == True:  # fullscreen mode
            self.screen = pygame.display.set_mode(
                size=(self.fullscreen_w // 2, self.fullscreen_h // 2),
                flags=pygame.RESIZABLE | pygame.DOUBLEBUF,
                vsync=self.vsync
            )
            pygame.event.clear()
            print("windowed")

        else:  # windowed mode
            self.screen = pygame.display.set_mode(
                size=(self.fullscreen_w, self.fullscreen_h),
                flags=pygame.RESIZABLE | pygame.DOUBLEBUF,
                vsync=self.vsync
            )
            pygame.event.clear()
            print("fullscreen")
        self.is_fullscreen = not self.is_fullscreen

    def event_get(self):
        return pygame.event.get()
    
    def KEYDOWN(self):
        return pygame.KEYDOWN
    
    def KEYUP(self):
        return pygame.KEYUP

    def MOUSEBUTTONDOWN(self):
        return pygame.MOUSEBUTTONDOWN

    def MOUSEBUTTONUP(self):
        return pygame.MOUSEBUTTONUP

    def key_get_pressed(self):
        return pygame.key.get_pressed()
    
    def tick(self, fps):
        return min(self.clock.tick(fps) / 1000, 0.05)

    def get_ticks(self):
        return pygame.time.get_ticks()

    def mouse_get_pos(self):
        return pygame.mouse.get_pos()

    def Rectangle(self, x, y, width, height):
        return pygame.Rect(x, y, width, height)

    def Vector2(self, x, y):
        return pygame.Vector2(x, y)

    def display_update(self):
        pygame.display.flip()
    
    def finish(self):
        pygame.quit()
        sys.exit()
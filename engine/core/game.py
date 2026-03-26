import pygame

from config import WIDTH, HEIGHT, BASE_WIDTH, BASE_HEIGHT, FPS, TITLE, BG_COLOR
from engine.assets.asset_manager import AssetManager
from engine.render.camera import Camera
from engine.render.renderer import Renderer
from game.scenes.editor_scene import EditorScene


class Game:
    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.running = True
        self.bg_color = BG_COLOR

        self.internal_surface = pygame.Surface((BASE_WIDTH, BASE_HEIGHT))

        self.assets = AssetManager()
        self.camera = Camera()
        self.renderer = Renderer(self.screen, self.internal_surface)
        self.renderer.set_camera(self.camera)

        self.current_scene = EditorScene(self)

    def change_scene(self, new_scene):
        self.current_scene = new_scene

    def to_internal_pos(self, screen_pos):
        x, y = screen_pos
        internal_x = int(x * BASE_WIDTH / WIDTH)
        internal_y = int(y * BASE_HEIGHT / HEIGHT)
        return internal_x, internal_y

    def run(self):
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                else:
                    self.current_scene.handle_event(event)

            self.current_scene.update(dt)

            self.internal_surface.fill(self.bg_color)
            self.current_scene.render()

            scaled_surface = pygame.transform.scale(
                self.internal_surface,
                (WIDTH, HEIGHT)
            )
            self.screen.blit(scaled_surface, (0, 0))

            pygame.display.flip()

        pygame.quit()

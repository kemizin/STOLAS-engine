import pygame

from engine.core.scene import Scene
from engine.render.sprite import Sprite


class TestScene(Scene):
    def __init__(self, game):
        super().__init__(game)

        self.game.renderer.create_layer("background", 0)
        self.game.renderer.create_layer("main", 1)
        self.game.renderer.create_layer("foreground", 2)

        player_image = self.game.assets.load_image(
            "player",
            "assets/images/player.png"
        )

        self.player = Sprite(player_image, x=300, y=200, scale=1)
        self.speed = 100

    def handle_event(self, event):
        pass

    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.player.x -= self.speed * dt
        if keys[pygame.K_d]:
            self.player.x += self.speed * dt
        if keys[pygame.K_w]:
            self.player.y -= self.speed * dt
        if keys[pygame.K_s]:
            self.player.y += self.speed * dt

        self.game.camera.x = self.player.x - 160
        self.game.camera.y = self.player.y - 90

    def render(self):
        self.game.renderer.clear_layers()
        self.game.renderer.add_to_layer("main", self.player)
        self.game.renderer.draw()
import pygame

from engine.core.scene import Scene
from engine.editor.canvas import Canvas


class EditorScene(Scene):
    def __init__(self, game):
        super().__init__(game)

        self.canvas = Canvas(
            width=16,
            height=16,
            pixel_size=10
        )

        self.colors = [
            (255, 255, 255),
            (255, 0, 0),
            (0, 255, 0),
            (0, 0, 255),
            (255, 255, 0),
            (0, 255, 255),
        ]

        self.selected_color = 0

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                self.selected_color = 0
            if event.key == pygame.K_2:
                self.selected_color = 1
            if event.key == pygame.K_3:
                self.selected_color = 2
            if event.key == pygame.K_4:
                self.selected_color = 3
            if event.key == pygame.K_5:
                self.selected_color = 4
            if event.key == pygame.K_6:
                self.selected_color = 5

            self.canvas.set_color(self.colors[self.selected_color])

    def update(self, dt):
        mouse_pos = self.game.to_internal_pos(pygame.mouse.get_pos())
        mouse_pressed = pygame.mouse.get_pressed()

        self.canvas.handle_mouse(mouse_pos, mouse_pressed)

    def render(self):
        self.canvas.draw(self.game.internal_surface)

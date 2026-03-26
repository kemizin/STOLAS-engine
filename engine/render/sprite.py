import pygame


class Sprite:
    def __init__(
        self,
        image: pygame.Surface,
        x: float = 0,
        y: float = 0,
        scale: float = 1.0
    ):
        self.original_image = image
        self.image = image
        self.x = x
        self.y = y
        self.scale = scale

        self._apply_scale()

    def _apply_scale(self):
        if self.scale == 1.0:
            self.image = self.original_image
            return

        width = int(self.original_image.get_width() * self.scale)
        height = int(self.original_image.get_height() * self.scale)

        self.image = pygame.transform.scale(self.original_image, (width, height))

    def set_scale(self, scale: float):
        self.scale = scale
        self._apply_scale()

    def draw(self, screen: pygame.Surface, camera=None):
        draw_x = self.x
        draw_y = self.y

        if camera is not None:
            draw_x, draw_y = camera.apply(self.x, self.y)

        screen.blit(self.image, (draw_x, draw_y))
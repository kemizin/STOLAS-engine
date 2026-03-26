import pygame


class Canvas:
    def __init__(self, width, height, pixel_size):
        self.width = width
        self.height = height
        self.pixel_size = pixel_size
        self.offset_x = 80
        self.offset_y = 10

        self.pixels = [
            [(0, 0, 0, 0) for _ in range(width)]
            for _ in range(height)
        ]

        self.current_color = (255, 255, 255)

    def set_color(self, color):
        self.current_color = color

    def draw_pixel(self, x, y):
        if 0 <= x < self.width and 0 <= y < self.height:
            self.pixels[y][x] = self.current_color

    def erase_pixel(self, x, y):
        if 0 <= x < self.width and 0 <= y < self.height:
            self.pixels[y][x] = (0, 0, 0, 0)

    def handle_mouse(self, mouse_pos, mouse_pressed):
        mx, my = mouse_pos

        grid_x = (mx - self.offset_x) // self.pixel_size
        grid_y = (my - self.offset_y) // self.pixel_size

        if mouse_pressed[0]:  # botão esquerdo
            self.draw_pixel(grid_x, grid_y)

        if mouse_pressed[2]:  # botão direito
            self.erase_pixel(grid_x, grid_y)

    def draw(self, surface):
        for y in range(self.height):
            for x in range(self.width):
                color = self.pixels[y][x]

                if len(color) == 3 or (len(color) == 4 and color[3] != 0):
                    pygame.draw.rect(
                        surface,
                        color,
                        (
                            self.offset_x + x * self.pixel_size,
                            self.offset_y + y * self.pixel_size,
                            self.pixel_size,
                            self.pixel_size
                        )
                    )

        # grid
        for x in range(self.width):
            pygame.draw.line(
                surface,
                (50, 50, 50),
                (self.offset_x + x * self.pixel_size, self.offset_y),
                (self.offset_x + x * self.pixel_size, self.offset_y + self.height * self.pixel_size)
            )

        for y in range(self.height):
            pygame.draw.line(
                surface,
                (50, 50, 50),
                (self.offset_x, self.offset_y + y * self.pixel_size),
                (self.offset_x + self.width * self.pixel_size, self.offset_y + y * self.pixel_size)
            )

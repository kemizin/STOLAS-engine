import pygame


class Renderer:
    def __init__(self, screen, internal_surface):
        self.screen = screen
        self.internal_surface = internal_surface
        self.layers = {}
        self.camera = None

    def set_camera(self, camera):
        self.camera = camera

    def create_layer(self, name, order):
        if name not in self.layers:
            self.layers[name] = {
                "order": order,
                "items": []
            }

    def add_to_layer(self, layer_name, drawable):
        if layer_name not in self.layers:
            raise KeyError(f"Layer '{layer_name}' não existe.")
        self.layers[layer_name]["items"].append(drawable)

    def clear_layers(self):
        for layer in self.layers.values():
            layer["items"].clear()

    def draw(self):
        ordered_layers = sorted(
            self.layers.values(),
            key=lambda layer: layer["order"]
        )

        for layer in ordered_layers:
            for item in layer["items"]:
                if hasattr(item, "draw"):
                    item.draw(self.internal_surface, self.camera)
                elif isinstance(item, tuple) and len(item) == 2:
                    surface, position = item
                    x, y = position

                    if self.camera is not None:
                        x, y = self.camera.apply(x, y)

                    self.internal_surface.blit(surface, (x, y))
                elif callable(item):
                    item(self.internal_surface)
import os
import pygame


class AssetManager:
    def __init__(self):
        self.images = {}

    def load_image(self, key: str, path: str, convert_alpha: bool = True):
        if key in self.images:
            return self.images[key]

        if not os.path.exists(path):
            raise FileNotFoundError(f"Imagem não encontrada: {path}")

        image = pygame.image.load(path)

        if convert_alpha:
            image = image.convert_alpha()
        else:
            image = image.convert()

        self.images[key] = image
        return image

    def get_image(self, key: str):
        if key not in self.images:
            raise KeyError(f"Imagem '{key}' não foi carregada.")
        return self.images[key]

    def unload_image(self, key: str):
        if key in self.images:
            del self.images[key]

    def clear(self):
        self.images.clear()
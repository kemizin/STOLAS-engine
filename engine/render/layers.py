class Layer:
    def __init__(self, name, order):
        self.name = name
        self.order = order
        self.items = []

    def add(self, item):
        self.items.append(item)

    def clear(self):
        self.items.clear()
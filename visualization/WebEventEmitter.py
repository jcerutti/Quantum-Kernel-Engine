class WebEventEmitter:
    def __init__(self):
        self.listeners = []

    def subscribe(self, callback):
        self.listeners.append(callback)

    def emit(self, event):
        for cb in self.listeners:
            cb(event)

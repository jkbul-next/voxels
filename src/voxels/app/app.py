import glfw

from .window import Window

class App:
    def __init__(self):
        if not glfw.init():
            raise RuntimeError("could not initialize GLFW")

        self.running = False
        self.window = Window()

        now = glfw.get_time()

        self.frame_last = now
        self.frame_curr = now
        self.frame_delta = 0.0

    def run(self):
        self.running = True

        while self.running:
            self.frame_curr = glfw.get_time()
            self.frame_delta = self.frame_curr - self.frame_last

            self.update()
            self.render()
            
            # OS window closure check
            if self.window.should_close():
                self.running = False

            self.frame_last = glfw.get_time()
        
        self.window.close()

    def update(self):
        self.window.poll_events()

    def render(self):
        self.window.swap_buffers()
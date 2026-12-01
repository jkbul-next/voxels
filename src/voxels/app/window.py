import glfw

class Window:
    def __init__(self):
        monitor = glfw.get_primary_monitor()
        mode = glfw.get_video_mode(monitor)
        
        handle = glfw.create_window(
            mode.size.width,
            mode.size.height,
            "test",
            None,
            None,
        )

        glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 3)
        glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 3)

        if not handle:
            raise RuntimeError("could not create window")

        self.handle = handle

    def swap_buffers(self):
        glfw.swap_buffers(self.handle)

    def poll_events(self):
        glfw.poll_events()

    def should_close(self) -> bool:
        return bool(glfw.window_should_close(self.handle))
    
    def close(self):
        glfw.destroy_window(self.handle)
        glfw.terminate()
from src.engine.scene.Scene import Scene
from src.engine.model.Polygon import Polygon

class Task11Scene(Scene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        local_rect = Polygon(0, 0, 1, 0, 1, 1, 0, 1)
        local_rect["color"] = "blue"
        local_rect["line_style"] = "-"
        local_rect.show_local_frame()
        self["local_shape"] = local_rect

        global_rect = Polygon(
            2.0, 3.4,
            4.9, 4.0,
            4.5, 6.0,
            1.6, 5.4
        )
        global_rect["color"] = "red"
        global_rect["line_style"] = "--"
        self["global_shape"] = global_rect


if __name__ == '__main__':
    scene = Task11Scene(
        image_size=(10, 10),
        coordinate_rect=(-1, -1, 6, 7),
        title="Завдання 11",
        axis_show=True,
        grid_show=True,
        keep_aspect_ratio=True
    )

    scene.show()
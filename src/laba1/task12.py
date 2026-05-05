import numpy as np

from src.engine.scene.Scene import Scene
from src.engine.model.Polygon import Polygon


class Task12Scene(Scene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        local_rect = Polygon(0, 0, 1, 0, 1, 1, 0, 1)
        local_rect["color"] = "blue"
        local_rect["line_style"] = "-"
        local_rect.show_local_frame()
        self["local_shape"] = local_rect


        T = np.array([
            [0.866, 0.5, 4.0],
            [0.5, 0.866, 3.0],
            [0.0, 0.0, 1.0]
        ])

        points = np.array([
            [0, 1, 1, 0],
            [0, 0, 1, 1],
            [1, 1, 1, 1]
        ])

        new_points = T @ points

        global_rect = Polygon(
            new_points[0, 0], new_points[1, 0],
            new_points[0, 1], new_points[1, 1],
            new_points[0, 2], new_points[1, 2],
            new_points[0, 3], new_points[1, 3]
        )
        global_rect["color"] = "red"
        global_rect["line_style"] = "-"

        self["global_shape"] = global_rect


if __name__ == '__main__':
    scene = Task12Scene(
        image_size=(8, 8),
        coordinate_rect=(-1, -1, 6, 6),
        title="Завдання 12",
        axis_show=True,
        grid_show=True,
        keep_aspect_ratio=True
    )

    scene.show()
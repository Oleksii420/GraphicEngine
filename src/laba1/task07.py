import numpy as np

from src.engine.animation.RotationAnimation import RotationAnimation
from src.engine.model.Polygon import Polygon
from src.engine.scene.AnimatedScene import AnimatedScene

FIGURE_KEY = "square"


class Task7AnimatedScene(AnimatedScene):
    def __init__(self, pivot_x, pivot_y, **kwargs):
        super().__init__(**kwargs)

        polygon = Polygon(0, 0, 1, 0, 1, 1, 0, 1)

        polygon.show_local_frame()
        polygon.set_local_frame_parameters(line_style="-.", color=("brown", "orange"), line_width=1)

        polygon.pivot(pivot_x, pivot_y)
        polygon.show_pivot()

        polygon["color"] = "blue"
        polygon["line_style"] = "-"

        self[FIGURE_KEY] = polygon


if __name__ == '__main__':
    #(0.5, 0.5), (0, 1), (1, 1), (2, 2)
    P_x = 0.5
    P_y = 0.5

    scene = Task7AnimatedScene(
        pivot_x=P_x,
        pivot_y=P_y,
        image_size=(8, 8),
        coordinate_rect=(-2, -2, 5, 5),
        title=f"Завдання 7({P_x}, {P_y})",
        base_axis_show=False,
        axis_show=True,
        axis_color=("red", "green"),
        axis_line_width=2.0,
        axis_line_style="--",
        keep_aspect_ratio=True,
    )

    rotation = RotationAnimation(
        end=np.radians(60),
        frames=60,
        channel=FIGURE_KEY,
    )

    scene.add_animation(rotation)
    scene.show()
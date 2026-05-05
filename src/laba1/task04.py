import numpy as np

from src.engine.animation.RotationAnimation import RotationAnimation
from src.engine.animation.ScaleAnimation import ScaleAnimation
from src.engine.model.Polygon import Polygon
from src.engine.scene.AnimatedScene import AnimatedScene

FIGURE_KEY = "square"


class Task4AnimatedScene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        polygon = Polygon(
            0, 0,
            1, 0,
            1, 1,
            0, 1
        )

        polygon.show_local_frame()
        polygon.set_local_frame_parameters(line_style="-.", color=("brown", "orange"), line_width=1)

        polygon.pivot(0, 0)
        polygon.show_pivot()

        polygon["color"] = "blue"
        polygon["line_style"] = "-"

        self[FIGURE_KEY] = polygon


if __name__ == '__main__':
    scene = Task4AnimatedScene(
        image_size=(8, 8),
        coordinate_rect=(-2, -1, 4, 4),
        title="Завдання 4",
        base_axis_show=False,
        axis_show=True,
        axis_color=("red", "green"),
        axis_line_width=2.0,
        axis_line_style="--",
        keep_aspect_ratio=True,
    )

    scale = ScaleAnimation(
        end=(1, 2),
        frames=40,
        channel=FIGURE_KEY,
    )

    rotation = RotationAnimation(
        end=np.radians(60),
        frames=40,
        channel=FIGURE_KEY,
    )

    scene.add_animation(scale)
    scene.add_animation(rotation)

    scene.show()
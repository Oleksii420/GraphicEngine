import numpy as np

from src.engine.animation.ScaleAnimation import ScaleAnimation
from src.engine.animation.TranslationAnimation import TranslationAnimation
from src.engine.model.Polygon import Polygon
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Vec3 import vertex

FIGURE_KEY = "square"


class Task9AnimatedScene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        polygon = Polygon(0, 0, 1, 0, 1, 1, 0, 1)

        polygon.show_local_frame()
        polygon.set_local_frame_parameters(line_style="-.", color=("brown", "orange"), line_width=1)


        polygon.pivot(1, 1)
        polygon.show_pivot()

        polygon["color"] = "blue"
        polygon["line_style"] = "-"

        self[FIGURE_KEY] = polygon


if __name__ == '__main__':

    ORDER = 1

    scene = Task9AnimatedScene(
        image_size=(10, 6),
        coordinate_rect=(-2, -4, 9, 3),
        title=f"Завдання 9 {ORDER}",
        base_axis_show=False,
        axis_show=True,
        axis_color=("red", "green"),
        axis_line_width=2.0,
        axis_line_style="--",
        keep_aspect_ratio=True,
    )

    scale = ScaleAnimation(
        end=(2, 1),
        frames=40,
        channel=FIGURE_KEY,
    )

    translation = TranslationAnimation(
        end=vertex(3, -2),
        frames=40,
        channel=FIGURE_KEY,
    )

    if ORDER == 1:
        scene.add_animation(scale)
        scene.add_animation(translation)
    elif ORDER == 2:
        scene.add_animation(translation)
        scene.add_animation(scale)

    scene.show()
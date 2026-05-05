import numpy as np

from src.engine.animation.ScaleAnimation import ScaleAnimation
from src.engine.animation.RotationAnimation import RotationAnimation
from src.engine.animation.TranslationAnimation import TranslationAnimation
from src.engine.model.Polygon import Polygon
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Vec3 import vertex

FIGURE_KEY = "square"


class Task10AnimatedScene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        polygon = Polygon(0, 0, 1, 0, 1, 1, 0, 1)

        polygon.show_local_frame()
        polygon.set_local_frame_parameters(line_style="-.", color=("brown", "orange"), line_width=1)

        polygon.pivot(0.5, 0.5)
        polygon.show_pivot()

        polygon["color"] = "blue"
        polygon["line_style"] = "-"

        self[FIGURE_KEY] = polygon


if __name__ == '__main__':

    ORDER = 1

    scene = Task10AnimatedScene(
        image_size=(10, 8),
        coordinate_rect=(-2, -4, 6, 4),
        title=f"Завдання 10 {ORDER}",
        base_axis_show=False,
        axis_show=True,
        axis_color=("red", "green"),
        axis_line_width=2.0,
        axis_line_style="--",
        keep_aspect_ratio=True,
    )

    scale = ScaleAnimation(end=(2, 2), frames=40, channel=FIGURE_KEY)
    rotation = RotationAnimation(end=np.radians(30), frames=40, channel=FIGURE_KEY)
    translation = TranslationAnimation(end=vertex(1, -1), frames=40, channel=FIGURE_KEY)

    if ORDER == 1:
        scene.add_animation(scale)
        scene.add_animation(rotation)
        scene.add_animation(translation)
    elif ORDER == 2:
        scene.add_animation(translation)
        scene.add_animation(scale)
        scene.add_animation(rotation)
    elif ORDER == 3:
        scene.add_animation(scale)
        scene.add_animation(translation)
        scene.add_animation(rotation)

    scene.show()
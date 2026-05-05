import numpy as np

# Якщо в тебе ці імпорти світяться червоним,
# прибери 'src.' на початку кожного з них, як ми розбирали раніше
from src.engine.animation.RotationAnimation import RotationAnimation
from src.engine.animation.TranslationAnimation import TranslationAnimation
from src.engine.model.Polygon import Polygon
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Vec3 import vertex

FIGURE_KEY = "square"


class Task1AnimatedScene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        polygon = Polygon(
            0, 0,
            1, 0,
            1, 1,
            0, 1
        )

        polygon.show_local_frame()
        polygon.set_local_frame_parameters(
            line_style="-.",
            color=("brown", "orange"),
            line_width=1
        )

        polygon.pivot(0, 0)
        polygon.show_pivot()

        polygon["color"] = "blue"
        polygon["line_style"] = "-"

        self[FIGURE_KEY] = polygon


if __name__ == '__main__':
    scene = Task1AnimatedScene(
        image_size=(8, 8),
        coordinate_rect=(-1, -1, 5, 5),
        title="Завдання 1",
        base_axis_show=False,
        axis_show=True,
        axis_color=("red", "green"),
        axis_line_width=2.0,
        axis_line_style="--",
        keep_aspect_ratio=True,
    )


    rotation = RotationAnimation(
        end=np.radians(30),
        frames=60,
        channel=FIGURE_KEY,
    )

    translation = TranslationAnimation(
        end=vertex(2, 3),
        frames=60,
        channel=FIGURE_KEY,
    )

    scene.add_animation(rotation)
    scene.add_animation(translation)

    scene.show()
import numpy as np

from src.engine.animation.RotationAnimation import RotationAnimation
from src.engine.animation.TranslationAnimation import TranslationAnimation
from src.engine.model.Polygon import Polygon
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Vec3 import vertex

FIGURE_KEY = "cube"


class Task1_3D_Scene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # Описуємо куб
        # (Припускаємо, що Polygon у 3D версії приймає координати трійками x, y, z)
        # Малюємо грані куба однією лінією (або стільки, скільки дозволяє рушій)
        polygon = Polygon(
            0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0,  # Нижня грань
            0, 0, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 0, 0, 1  # Верхня грань (з'єднана)
        )

        polygon.show_local_frame()
        polygon.set_local_frame_parameters(line_style="-.", color=("brown", "orange"), line_width=1)

        # Опорна точка - початок координат
        polygon.pivot(0, 0, 0)
        polygon.show_pivot()

        polygon["color"] = "blue"
        polygon["line_style"] = "-"

        self[FIGURE_KEY] = polygon


if __name__ == '__main__':
    scene = Task1_3D_Scene(
        image_size=(8, 8),
        coordinate_rect=(-2, -2, 5, 5),
        title="Завдання 1: Композиція 3D",
        base_axis_show=False,
        axis_show=True,
        axis_color=("red", "green", "blue"),  # 3 осі для 3D простору
        axis_line_width=2.0,
        axis_line_style="--",
        keep_aspect_ratio=True,
    )

    # 1. Анімація обертання на 45 градусів навколо осі (1, 1, 0)
    # Примітка: додано параметр axis для 3D обертання
    rotation = RotationAnimation(
        end=np.radians(45),
        axis=vertex(1, 1, 0),
        frames=60,
        channel=FIGURE_KEY,
    )

    # 2. Анімація переміщення на вектор (2, -1, 3)
    translation = TranslationAnimation(
        end=vertex(2, -1, 3),
        channel=FIGURE_KEY,
        frames=60,
    )

    # Додаємо анімації на сцену у вказаному порядку
    scene.add_animation(rotation)
    scene.add_animation(translation)

    scene.show()
from collections.abc import Sequence

Point = tuple[float, float]


def de_casteljau_levels(points: Sequence[Point], t: float) -> list[list[Point]]:
    if not points:
        raise ValueError("At least one control point is required")
    if not 0.0 <= t <= 1.0:
        raise ValueError("t must be between 0 and 1")

    levels = [list(points)]
    while len(levels[-1]) > 1:
        previous = levels[-1]
        levels.append(
            [
                (
                    (1.0 - t) * first[0] + t * second[0],
                    (1.0 - t) * first[1] + t * second[1],
                )
                for first, second in zip(previous, previous[1:])
            ]
        )
    return levels


def bezier_point(points: Sequence[Point], t: float) -> Point:
    return de_casteljau_levels(points, t)[-1][0]
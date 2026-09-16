import matplotlib.pyplot as plt

ALL_CLASSES: list[str] = [
    "OK",
    "REFERENCE",
    "REFERENCE_LARGE",
    "TIGHT_SCREW",
    "CROSS_THREADING",
    "DAMAGED_SCREW_DRIVE",
    "SCREW_EXTRACTION",
    "PLASTIFICATION_THREAD",
    "BURSTING_TUBE",
    "DAMAGED_HEAD_LARGE",
    "INCORRECT_DRIVE",
    "DAMAGED_DRIVE",
]

_COLOR_CYCLE = [plt.cm.tab20(i) for i in range(20)]
_FALLBACK_COLOR = "black"

CLASS_COLORS: dict[str, str] = {
    cls_name: _COLOR_CYCLE[i % len(_COLOR_CYCLE)]
    for i, cls_name in enumerate(ALL_CLASSES)
}


def get_color(class_name: str):
    """Returns the project-wide consistent color for a class."""
    if class_name not in CLASS_COLORS:
        print(f"WARNING: '{class_name}' is missing from ALL_CLASSES, please add it.")
        return _FALLBACK_COLOR
    return CLASS_COLORS[class_name]

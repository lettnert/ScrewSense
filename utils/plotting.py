from collections import Counter

import matplotlib.pyplot as plt
from .colors import get_color
from .dataset import ScrewdrivingDataset


def overlay_curves(
    dataset: ScrewdrivingDataset,
    series: str = "torque",
    x: str = "angle",
    figsize: tuple[float, float] = (8, 4),
    alpha: float = 0.3,
    loc: str | None = "best",
    legend_n_cols: int = 2,
    title: str | None = None,
    line_width: float = 1.0,
):
    """
    Overlays all curves of a dataset in a single plot, colored by class using the central color mapping (utils/colors.py) - e.g. "OK" always gets the same color, regardless of dataset/plot.

    Args:
        dataset: A ScrewdrivingDataset (e.g. assm_a).
        series: Column to plot ("torque" or "angle").
        x: Column for the x-axis. Default: "time".
        figsize: Figure size.
        alpha: Curve transparency.
        loc: Legend position. "bottom" places it below the plot.
        legend_n_cols: Number of legend columns (only used with loc="bottom").
        title: Custom title. None = auto-generated, "" = no title.
        line_width: Line width of the curves.
    """
    plt.figure(figsize=figsize)

    for sample in dataset:
        plt.plot(
            sample.data[x],
            sample.data[series],
            label=sample.class_name,
            color=get_color(sample.class_name),
            alpha=alpha,
            linewidth=line_width,
        )

    if title == "":
        pass
    elif title is None:
        plt.title(f"Overview {dataset.basepath.name}")
    else:
        plt.title(title)

    plt.xlabel(x)
    plt.ylabel(series)

    handles, labels = plt.gca().get_legend_handles_labels()
    by_label = dict(zip(labels, handles))
    legend_handles = [
        plt.Line2D([0], [0], color=handle.get_color(), alpha=1.0, label=label)
        for label, handle in by_label.items()
    ]

    if loc is None:
        pass
    elif loc == "bottom":
        plt.legend(
            handles=legend_handles,
            loc="upper center",
            bbox_to_anchor=(0.5, -0.20),
            fancybox=True,
            shadow=True,
            ncol=legend_n_cols,
        )
    else:
        plt.legend(handles=legend_handles, loc=loc)

    plt.grid(True)
    plt.tight_layout()
    plt.show()


def plot_class_distribution(
    datasets: dict[str, ScrewdrivingDataset], 
    figsize_per_dataset: float = 4, 
    title: str | None = "Class Distribution Across Datasets"
):
    """
    Plot the class distribution for multiple datasets.

    Args:
        datasets: Dictionary mapping dataset names to dataset objects. Each dataset must have `.samples`, where each sample has a `.class_name` attribute.
        figsize_per_dataset: Width of each subplot in inches.
        title: Overall figure title.
    """

    n_datasets = len(datasets)

    fig, axes = plt.subplots(
        1, n_datasets, figsize=(figsize_per_dataset * n_datasets, 4), sharey=True
    )

    if n_datasets == 1:
        axes = [axes]

    for ax, (ds_name, ds) in zip(axes, datasets.items()):
        counts = Counter(sample["class_name"] for sample in ds.samples)

        classes_sorted = sorted(counts.keys())
        values = [counts[c] for c in classes_sorted]
        colors = [get_color(c) for c in classes_sorted]

        bars = ax.bar(classes_sorted, values, color=colors)

        ax.bar_label(bars, padding=2)
        ax.margins(y=0.2)

        ax.set_title(f"{ds_name} ({len(ds)} samples)")

        ax.set_ylabel("Count")
        ax.tick_params(axis="x", rotation=90)

    plt.tight_layout()

    fig.suptitle(title, fontsize=16, y=1.1)

    plt.show()

"""Arial labels, black axes and grids, user-supplied scientific line palettes."""

from pathlib import Path

import matplotlib as mpl
from matplotlib import font_manager


BLACK = "#000000"
# Hex labels in the five reference images, in their original order.
# For paired swatches, use the dark color for data and the light one for fills.
LINE_PALETTES = {
    1: ("#EEA235", "#E95F42", "#D43F3B", "#5BB85B", "#05A087", "#4DBBD6"),
    2: (BLACK, "#198E5C", "#5C8DC7", "#EF7F29", "#A64294", "#EC050E"),
    3: ("#E9212C", "#01844F", "#7195C5", "#414986"),
    4: ("#F47D1F", "#CAB82E", "#199C77", "#A7CEE3", "#C8B3D3", "#6D3E99"),
    5: ("#0A8B4F", "#E7252D"),
}
FILL_PALETTES = {
    2: ("#E9E7E8", "#EFF7E8", "#E3EFFB", "#FBEDE3", "#F4E2EE", "#FDEDED"),
    3: ("#FCE8DD", "#D2E7D4", "#D0D8EB", "#C2BDDB"),
    5: ("#D3E7D5", "#FFEBE0"),
}
FILL_BY_LINE = {
    line: fill for key, fills in FILL_PALETTES.items()
    for line, fill in zip(LINE_PALETTES[key], fills)
}
# Default order separates the first two series by hue and lightness.
CATEGORICAL = (
    "#E9212C", "#414986", "#01844F", "#EF7F29", "#A64294", "#4DBBD6",
)
PPT_COLORS = {"red": "#C00000", "blue": "#0070C0", "dark_blue": "#002060"}


def check_fonts(chinese_font=None, english_font="Arial"):
    """Resolve requested fonts without silently accepting a substitute."""
    resolved = {}
    missing = []
    for family in (english_font, chinese_font):
        if not family:
            continue
        try:
            resolved[family] = font_manager.findfont(
                font_manager.FontProperties(family=family),
                fallback_to_default=False,
            )
        except ValueError:
            missing.append(family)
    if missing:
        raise RuntimeError(
            "Required fonts unavailable: " + ", ".join(missing)
            + ". Make them available or explicitly choose and disclose replacements."
        )
    return resolved


def apply_style(base_size=9.0, chinese_font=None, english_font="Arial", *, palette=None):
    """Call before creating axes. Use palette=1..5 for a reference image's line order."""
    if base_size <= 0:
        raise ValueError("base_size must be positive")
    if palette is not None and palette not in LINE_PALETTES:
        raise ValueError("palette must be None or a reference number from 1 to 5")
    colors = CATEGORICAL if palette is None else LINE_PALETTES[palette]
    fonts = check_fonts(chinese_font, english_font)
    mpl.rcParams.update({
        "font.family": [english_font] + ([chinese_font] if chinese_font else []),
        "font.sans-serif": [english_font],
        "font.size": base_size,
        "axes.labelsize": base_size,
        "axes.titlesize": base_size + 1,
        "xtick.labelsize": max(6.0, base_size - 1),
        "ytick.labelsize": max(6.0, base_size - 1),
        "legend.fontsize": max(6.0, base_size - 1),
        "axes.edgecolor": BLACK,
        "axes.labelcolor": BLACK,
        "xtick.color": BLACK,
        "ytick.color": BLACK,
        "xtick.labelcolor": BLACK,
        "ytick.labelcolor": BLACK,
        "axes.linewidth": 0.7,
        "lines.linewidth": 1.25,
        "xtick.major.width": 0.6,
        "ytick.major.width": 0.6,
        "grid.color": BLACK,
        "grid.linewidth": 0.25,
        "grid.alpha": 1.0,
        "grid.linestyle": "--",
        "figure.facecolor": "white",
        # Compact gaps for layout="constrained", leaving manual layouts intact.
        "figure.constrained_layout.w_pad": 0.04,
        "figure.constrained_layout.h_pad": 0.04,
        "figure.constrained_layout.wspace": 0.01,
        "figure.constrained_layout.hspace": 0.01,
        "axes.facecolor": "white",
        "savefig.facecolor": "white",
        "axes.prop_cycle": mpl.cycler(color=colors),
        "mathtext.fontset": "custom",
        "mathtext.rm": english_font,
        "mathtext.sf": english_font,
        "mathtext.it": english_font + ":italic",
        "mathtext.bf": english_font + ":bold",
        "mathtext.tt": english_font,
        "mathtext.cal": english_font,
        "axes.unicode_minus": True,
        "savefig.format": "png",
        "savefig.dpi": 300,
    })
    if "mathtext.bfit" in mpl.rcParams:
        mpl.rcParams["mathtext.bfit"] = english_font + ":bold:italic"
    return fonts


def plot_uncertainty(ax, y, *, samples=None, density=None, median=None, inner=None,
                     outer=None, color=None, fill=None, height=0.78,
                     bw_method="scott", show_tails=False):
    """Draw a horizontal density, thin outer interval, thick inner interval and white median.

    Supply unweighted samples OR summary values in data units, optionally with
    density=(x, pdf). For samples, use empirical 2.5/25/50/75/97.5 percentiles.
    Set bw_method=None to omit KDE. For published or weighted results, pass the
    source quantiles explicitly. No density is reconstructed from intervals.
    Returns a dict of the artists that were actually drawn.
    """
    import numpy as np

    def vector(values):
        if np.ma.is_masked(values):
            raise ValueError("Handle masked observations explicitly before plotting")
        a = np.asarray(values, dtype=float)
        if a.ndim != 1 or not a.size or not np.isfinite(a).all():
            raise ValueError("Expected a nonempty, finite 1-D array")
        return a

    if not np.isfinite([y, height]).all() or height <= 0:
        raise ValueError("Use a finite row position and a positive height")
    if samples is not None:
        if any(v is not None for v in (median, inner, outer, density)):
            raise ValueError("Use samples or precomputed summaries, not both")
        values = vector(samples)
        lo, q1, median, q3, hi = np.quantile(values, [.025, .25, .5, .75, .975])
        if values.size > 1 and values.min() < values.max():
            inner, outer = (q1, q3), (lo, hi)
        if bw_method is not None and np.unique(values).size >= 3:
            from scipy.stats import gaussian_kde
            x = np.linspace(values.min(), values.max(), 401)
            density = x, gaussian_kde(values, bw_method=bw_method)(x)
    elif show_tails:
        raise ValueError("Tail markers require actual samples")

    if median is None or np.ndim(median) or not np.isfinite(median):
        raise ValueError("Supply a finite median or raw samples")
    left = right = median
    for bounds in (inner, outer):
        if bounds is not None:
            lo, hi = vector(bounds)
            if not lo <= left <= right <= hi:
                raise ValueError("Intervals must be ordered and nested around the median")
            left, right = lo, hi

    if color is None:
        color = mpl.rcParams["axes.prop_cycle"].by_key()["color"][0]
    color = mpl.colors.to_hex(color).upper()
    if fill is None:
        fill = FILL_BY_LINE.get(color, mpl.colors.to_rgba(color, 0.28))
    artists = {}
    if density is not None:
        x, pdf = map(vector, density)
        if (len(x) != len(pdf) or len(x) < 2 or np.any(np.diff(x) <= 0)
                or np.any(pdf < 0) or pdf.max() <= 0):
            raise ValueError("Provide increasing x and a matching nonnegative, nonzero density")
        half = (height / 2) * (pdf / pdf.max())
        # Include one zero at each boundary but do not join long empty tails.
        positive = pdf > 0
        keep = positive.copy()
        keep[1:] |= positive[:-1]
        keep[:-1] |= positive[1:]
        artists["body"] = ax.fill_between(
            x, y - half, y + half, where=keep, facecolor=fill, edgecolor=color,
            linewidth=0.9, zorder=2)
    if outer is not None:
        artists["outer"], = ax.plot(outer, [y, y], color=color, lw=1.25,
                                      marker="o", ms=3.8, mew=0, zorder=3)
    if show_tails and outer is not None:
        tails = values[(values < outer[0]) | (values > outer[1])]
        if tails.size:
            artists["tails"], = ax.plot(tails, np.full_like(tails, y), ls="none",
                                          marker="o", color=color, ms=2.2, mew=0, zorder=3)
    if inner is not None:
        artists["inner"], = ax.plot(inner, [y, y], color=color, lw=4.6,
                                      solid_capstyle="round", zorder=4)
    artists["median"], = ax.plot(median, y, marker="o", ms=3.9, markerfacecolor="white",
                                   markeredgecolor=color, mew=1.1, ls="none", zorder=5)
    return artists


def add_panel_label(ax, label, x=0, y=None, size=None, *, family="Arial"):
    """Place a 15 pt bold label above the axes. Explicit y retains top anchoring."""
    if size is None:
        size = 15
    text_method = ax.text2D if getattr(ax, "name", "") == "3d" else ax.text
    return text_method(
        x, 1.02 if y is None else y, str(label), transform=ax.transAxes,
        fontsize=size, fontfamily=family, fontweight="bold", ha="left",
        va="bottom" if y is None else "top", clip_on=False,
    )


def style_3d_axes(ax, elev=24, azim=-55, projection="ortho", box_aspect=None):
    """Use public APIs; do not alter data, limits, or axis direction.

    Camera values are starting points, not scientific optimization. Supply a
    box_aspect only when its meaning and any exaggeration are understood.
    """
    if getattr(ax, "name", "") != "3d":
        raise ValueError("style_3d_axes requires a 3D axes")
    ax.view_init(elev=elev, azim=azim)
    ax.set_proj_type(projection)
    if box_aspect is not None:
        ax.set_box_aspect(box_aspect)
    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        # Let the face and border keep independent opacity.
        axis.pane.set_alpha(None)
        axis.pane.set_facecolor((1, 1, 1, 0))
        axis.pane.set_edgecolor(BLACK)
        axis.line.set_color(BLACK)
        axis.label.set_color(BLACK)
    ax.tick_params(pad=1)
    return ax


def export_figure(fig, stem, formats=("png",), dpi=300):
    """Write a single PNG and return its path in a list for existing callers."""
    if isinstance(formats, str):
        formats = (formats,)
    if {fmt.lower().lstrip(".") for fmt in formats} != {"png"}:
        raise ValueError("Only PNG figure output is supported")
    if dpi <= 0:
        raise ValueError("dpi must be positive")
    target = Path(stem).with_suffix(".png")
    target.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(target, format="png", dpi=dpi, bbox_inches="tight", facecolor="white")
    return [target]

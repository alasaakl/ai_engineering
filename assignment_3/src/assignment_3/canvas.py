from collections.abc import Callable
from io import BytesIO

from PIL import Image, ImageColor, ImageDraw

CANVAS_SIZE = 200


def _clamp(value: int, upper: int) -> int:
    return max(0, min(upper - 1, int(value)))


def _parse_required_color(color: str | None) -> tuple[int, int, int]:
    if color is None:
        raise ValueError("color is required")
    if not isinstance(color, str):
        raise TypeError(f"expected color string, got {type(color).__name__}")
    rgb = ImageColor.getrgb(color.strip())
    return (rgb[0], rgb[1], rgb[2])


def _parse_color(color: str | None) -> tuple[int, int, int] | None:
    if color is None:
        return None
    return _parse_required_color(color)


class Canvas:
    """In-memory 200x200 RGB drawing surface mutated by Painter tools."""

    def __init__(self, width: int = CANVAS_SIZE, height: int = CANVAS_SIZE) -> None:
        self.width = width
        self.height = height
        self._image = Image.new("RGB", (width, height), (255, 255, 255))

    def _normalize_box(
        self, x0: int, y0: int, x1: int, y1: int
    ) -> tuple[int, int, int, int]:
        cx0 = _clamp(x0, self.width)
        cy0 = _clamp(y0, self.height)
        cx1 = _clamp(x1, self.width)
        cy1 = _clamp(y1, self.height)
        return (min(cx0, cx1), min(cy0, cy1), max(cx0, cx1), max(cy0, cy1))

    def draw_rectangle(
        self,
        x0: int,
        y0: int,
        x1: int,
        y1: int,
        fill: str | None = None,
        outline: str | None = None,
        width: int = 1,
    ) -> str:
        """Draw a rectangle from (x0, y0) to (x1, y1) on the 200x200 canvas."""
        try:
            fill_rgb = _parse_color(fill)
            outline_rgb = _parse_color(outline)
        except (ValueError, TypeError) as exc:
            return f"Error: invalid color ({exc}). Use #RRGGBB hex or a standard color name."

        try:
            box = self._normalize_box(x0, y0, x1, y1)
            stroke_width = max(1, int(width))
        except (ValueError, TypeError) as exc:
            return f"Error: invalid coordinates or width ({exc})."

        ImageDraw.Draw(self._image).rectangle(
            box, fill=fill_rgb, outline=outline_rgb, width=stroke_width
        )
        return f"Drew rectangle {box} fill={fill} outline={outline}."

    def draw_ellipse(
        self,
        x0: int,
        y0: int,
        x1: int,
        y1: int,
        fill: str | None = None,
        outline: str | None = None,
        width: int = 1,
    ) -> str:
        """Draw an ellipse bounded by (x0, y0) and (x1, y1) on the 200x200 canvas."""
        try:
            fill_rgb = _parse_color(fill)
            outline_rgb = _parse_color(outline)
        except (ValueError, TypeError) as exc:
            return f"Error: invalid color ({exc}). Use #RRGGBB hex or a standard color name."

        try:
            box = self._normalize_box(x0, y0, x1, y1)
            stroke_width = max(1, int(width))
        except (ValueError, TypeError) as exc:
            return f"Error: invalid coordinates or width ({exc})."

        ImageDraw.Draw(self._image).ellipse(
            box, fill=fill_rgb, outline=outline_rgb, width=stroke_width
        )
        return f"Drew ellipse {box} fill={fill} outline={outline}."

    def draw_polygon(
        self,
        points: list[list[int]],
        fill: str | None = None,
        outline: str | None = None,
        width: int = 1,
    ) -> str:
        """Draw a polygon given at least 3 [x, y] coordinate pairs on the 200x200 canvas."""
        if not isinstance(points, (list, tuple)) or len(points) < 3:
            return f"Error: draw_polygon requires at least 3 points, got {len(points) if isinstance(points, (list, tuple)) else type(points).__name__}."
        if any(not isinstance(pt, (list, tuple)) or len(pt) != 2 for pt in points):
            return "Error: each point in draw_polygon must be a [x, y] pair."
        try:
            fill_rgb = _parse_color(fill)
            outline_rgb = _parse_color(outline)
        except (ValueError, TypeError) as exc:
            return f"Error: invalid color ({exc}). Use #RRGGBB hex or a standard color name."

        try:
            clamped = [
                (_clamp(pt[0], self.width), _clamp(pt[1], self.height)) for pt in points
            ]
            stroke_width = max(1, int(width))
        except (ValueError, TypeError) as exc:
            return f"Error: invalid polygon coordinates or width ({exc})."

        ImageDraw.Draw(self._image).polygon(
            clamped, fill=fill_rgb, outline=outline_rgb, width=stroke_width
        )
        return f"Drew polygon with {len(clamped)} points fill={fill} outline={outline}."

    def draw_line(
        self,
        x0: int,
        y0: int,
        x1: int,
        y1: int,
        color: str = "#000000",
        width: int = 1,
    ) -> str:
        """Draw a straight line from (x0, y0) to (x1, y1) on the 200x200 canvas."""
        try:
            color_rgb = _parse_required_color(color)
        except (ValueError, TypeError) as exc:
            return f"Error: invalid color ({exc}). Use #RRGGBB hex or a standard color name."

        try:
            p0 = (_clamp(x0, self.width), _clamp(y0, self.height))
            p1 = (_clamp(x1, self.width), _clamp(y1, self.height))
            stroke_width = max(1, int(width))
        except (ValueError, TypeError) as exc:
            return f"Error: invalid coordinates or width ({exc})."

        ImageDraw.Draw(self._image).line([p0, p1], fill=color_rgb, width=stroke_width)
        return f"Drew line from {p0} to {p1} color={color} width={stroke_width}."

    def flood_fill(self, x: int, y: int, color: str) -> str:
        """Flood-fill the contiguous region starting at (x, y) with the given color."""
        try:
            color_rgb = _parse_required_color(color)
        except (ValueError, TypeError) as exc:
            return f"Error: invalid color ({exc}). Use #RRGGBB hex or a standard color name."

        try:
            seed = (_clamp(x, self.width), _clamp(y, self.height))
        except (ValueError, TypeError) as exc:
            return f"Error: invalid coordinates ({exc})."

        ImageDraw.floodfill(self._image, seed, color_rgb)
        return f"Flood-filled region at {seed} with color={color}."

    def to_png_bytes(self) -> bytes:
        """Render the current canvas state as PNG bytes."""
        buffer = BytesIO()
        self._image.save(buffer, format="PNG")
        return buffer.getvalue()

    def drawing_tools(self) -> list[Callable[..., str]]:
        """Return ADK-compatible tool callables bound to this canvas."""
        return [
            self.draw_rectangle,
            self.draw_ellipse,
            self.draw_polygon,
            self.draw_line,
            self.flood_fill,
        ]

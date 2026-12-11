from io import BytesIO
from typing import Any, cast

from PIL import Image

from assignment_3.canvas import Canvas


def _pixel_at(canvas: Canvas, x: int, y: int) -> tuple[int, int, int]:
    with Image.open(BytesIO(canvas.to_png_bytes())) as img:
        pixel = img.getpixel((x, y))
        assert isinstance(pixel, tuple) and len(pixel) == 3
        return (int(pixel[0]), int(pixel[1]), int(pixel[2]))


def test_drawing_tools_exposes_all_five_primitives() -> None:
    canvas = Canvas()
    tool_names = [getattr(tool, "__name__", None) for tool in canvas.drawing_tools()]
    assert tool_names == [
        "draw_rectangle",
        "draw_ellipse",
        "draw_polygon",
        "draw_line",
        "flood_fill",
    ]


def test_draw_rectangle_normalizes_swapped_corners_and_clamps() -> None:
    canvas = Canvas()
    result = canvas.draw_rectangle(x0=250, y0=120, x1=150, y1=80, fill="#102030")

    assert "rectangle" in result.lower()
    assert _pixel_at(canvas, 199, 100) == (0x10, 0x20, 0x30)
    assert _pixel_at(canvas, 10, 10) == (255, 255, 255)


def test_draw_ellipse_normalizes_corners_and_accepts_named_color() -> None:
    canvas = Canvas()
    result = canvas.draw_ellipse(x0=120, y0=120, x1=80, y1=80, fill="blue")

    assert "ellipse" in result.lower()
    assert _pixel_at(canvas, 100, 100) == (0, 0, 255)
    assert _pixel_at(canvas, 10, 10) == (255, 255, 255)


def test_draw_polygon_fills_clamped_triangle() -> None:
    canvas = Canvas()
    result = canvas.draw_polygon(
        points=[[100, -20], [50, 100], [150, 100]],
        fill="#00FF00",
    )

    assert "polygon" in result.lower()
    assert _pixel_at(canvas, 100, 60) == (0, 255, 0)
    assert _pixel_at(canvas, 10, 10) == (255, 255, 255)


def test_draw_line_clamps_endpoints_and_draws_stroke() -> None:
    canvas = Canvas()
    result = canvas.draw_line(x0=-10, y0=50, x1=250, y1=50, color="#FF8800", width=5)

    assert "line" in result.lower()
    assert _pixel_at(canvas, 0, 50) == (255, 0x88, 0)
    assert _pixel_at(canvas, 199, 50) == (255, 0x88, 0)
    assert _pixel_at(canvas, 100, 10) == (255, 255, 255)


def test_flood_fill_fills_enclosed_region_and_clamps_seed() -> None:
    canvas = Canvas()
    canvas.draw_rectangle(x0=40, y0=40, x1=160, y1=160, outline="#000000", width=2)
    result = canvas.flood_fill(x=100, y=100, color="#FFCC00")

    assert "flood" in result.lower() or "fill" in result.lower()
    assert _pixel_at(canvas, 100, 100) == (255, 0xCC, 0)
    assert _pixel_at(canvas, 10, 10) == (255, 255, 255)

    clamped = canvas.flood_fill(x=-50, y=-50, color="#0B1026")
    assert "error" not in clamped.lower()
    assert _pixel_at(canvas, 0, 0) == (0x0B, 0x10, 0x26)


def test_invalid_color_returns_error_without_raising() -> None:
    canvas = Canvas()
    res_rect = canvas.draw_rectangle(0, 0, 50, 50, fill="not-a-real-color")
    res_ellipse = canvas.draw_ellipse(0, 0, 50, 50, outline="bogus")
    res_poly = canvas.draw_polygon([[0, 0], [20, 0], [10, 20]], fill="nope")
    res_line = canvas.draw_line(0, 0, 50, 50, color="invalid")
    res_line_none = canvas.draw_line(0, 0, 50, 50, color=cast(Any, None))
    res_flood = canvas.flood_fill(10, 10, color="invalid")
    res_flood_none = canvas.flood_fill(10, 10, color=cast(Any, None))

    for res in (
        res_rect,
        res_ellipse,
        res_poly,
        res_line,
        res_line_none,
        res_flood,
        res_flood_none,
    ):
        assert "error" in res.lower()
        assert "color" in res.lower()

    # Canvas remained untouched white
    assert _pixel_at(canvas, 10, 10) == (255, 255, 255)


def test_draw_polygon_rejects_fewer_than_three_points() -> None:
    canvas = Canvas()
    result = canvas.draw_polygon(points=[[10, 10], [50, 50]], fill="#FF0000")

    assert "error" in result.lower()
    assert "3" in result
    assert _pixel_at(canvas, 10, 10) == (255, 255, 255)


def test_malformed_coordinates_widths_and_polygon_shapes_return_errors() -> None:
    canvas = Canvas()
    results = [
        canvas.draw_polygon(points=cast(Any, [10, 20, 30, 40, 50, 60]), fill="#FF0000"),
        canvas.draw_rectangle(cast(Any, "10px"), 0, 50, 50, fill="#FF0000"),
        canvas.draw_ellipse(0, 0, 50, 50, fill="#FF0000", width=cast(Any, None)),
        canvas.draw_line(0, 0, 50, 50, color="#FF0000", width=cast(Any, "bad")),
        canvas.flood_fill(cast(Any, "10px"), 10, color="#FF0000"),
    ]

    for res in results:
        assert "error" in res.lower()

    assert _pixel_at(canvas, 10, 10) == (255, 255, 255)

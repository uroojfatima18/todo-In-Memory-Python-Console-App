# tests/unit/test_ui/test_box.py
"""Tests for box drawing utilities."""

import pytest


class TestBoxCharacters:
    """Test box drawing character constants."""

    def test_top_left_corner(self):
        """TOP_LEFT should be Unicode top-left corner."""
        from src.cli.ui.box import TOP_LEFT
        assert TOP_LEFT == "┌"

    def test_top_right_corner(self):
        """TOP_RIGHT should be Unicode top-right corner."""
        from src.cli.ui.box import TOP_RIGHT
        assert TOP_RIGHT == "┐"

    def test_bottom_left_corner(self):
        """BOTTOM_LEFT should be Unicode bottom-left corner."""
        from src.cli.ui.box import BOTTOM_LEFT
        assert BOTTOM_LEFT == "└"

    def test_bottom_right_corner(self):
        """BOTTOM_RIGHT should be Unicode bottom-right corner."""
        from src.cli.ui.box import BOTTOM_RIGHT
        assert BOTTOM_RIGHT == "┘"

    def test_horizontal_line(self):
        """HORIZONTAL should be Unicode horizontal line."""
        from src.cli.ui.box import HORIZONTAL
        assert HORIZONTAL == "─"

    def test_vertical_line(self):
        """VERTICAL should be Unicode vertical line."""
        from src.cli.ui.box import VERTICAL
        assert VERTICAL == "│"

    def test_left_t_junction(self):
        """LEFT_T should be Unicode left T-junction."""
        from src.cli.ui.box import LEFT_T
        assert LEFT_T == "├"

    def test_right_t_junction(self):
        """RIGHT_T should be Unicode right T-junction."""
        from src.cli.ui.box import RIGHT_T
        assert RIGHT_T == "┤"

    def test_top_t_junction(self):
        """TOP_T should be Unicode top T-junction."""
        from src.cli.ui.box import TOP_T
        assert TOP_T == "┬"

    def test_bottom_t_junction(self):
        """BOTTOM_T should be Unicode bottom T-junction."""
        from src.cli.ui.box import BOTTOM_T
        assert BOTTOM_T == "┴"

    def test_cross_junction(self):
        """CROSS should be Unicode cross junction."""
        from src.cli.ui.box import CROSS
        assert CROSS == "┼"


class TestDrawHorizontalLine:
    """Test horizontal line drawing function."""

    def test_draw_horizontal_line_default_width(self):
        """draw_horizontal_line should create line of specified width."""
        from src.cli.ui.box import draw_horizontal_line
        result = draw_horizontal_line(5)
        assert result == "─────"

    def test_draw_horizontal_line_width_10(self):
        """draw_horizontal_line should work with width 10."""
        from src.cli.ui.box import draw_horizontal_line
        result = draw_horizontal_line(10)
        assert result == "──────────"
        assert len(result) == 10

    def test_draw_horizontal_line_width_zero(self):
        """draw_horizontal_line should return empty string for width 0."""
        from src.cli.ui.box import draw_horizontal_line
        result = draw_horizontal_line(0)
        assert result == ""


class TestDrawBox:
    """Test box drawing function."""

    def test_draw_box_single_line(self):
        """draw_box should create a box around single line text."""
        from src.cli.ui.box import draw_box
        result = draw_box("Hello", width=10)
        lines = result.split("\n")
        assert len(lines) == 3
        assert lines[0].startswith("┌")
        assert lines[0].endswith("┐")
        assert lines[1].startswith("│")
        assert lines[1].endswith("│")
        assert "Hello" in lines[1]
        assert lines[2].startswith("└")
        assert lines[2].endswith("┘")

    def test_draw_box_pads_content(self):
        """draw_box should pad content to fill width."""
        from src.cli.ui.box import draw_box
        result = draw_box("Hi", width=10)
        lines = result.split("\n")
        # Middle line should have content padded
        middle = lines[1]
        # Width 10 = 8 inner + 2 borders
        assert len(middle) == 10

    def test_draw_box_multiline(self):
        """draw_box should handle multiple lines."""
        from src.cli.ui.box import draw_box
        result = draw_box("Line1\nLine2", width=10)
        lines = result.split("\n")
        assert len(lines) == 4  # top, line1, line2, bottom
        assert "Line1" in lines[1]
        assert "Line2" in lines[2]


class TestDrawBoxRow:
    """Test row drawing for tables."""

    def test_draw_row_with_columns(self):
        """draw_row should create a row with column separators."""
        from src.cli.ui.box import draw_row
        result = draw_row(["A", "B", "C"], [5, 5, 5])
        assert result.startswith("│")
        assert result.endswith("│")
        assert result.count("│") == 4  # Start, 2 separators, end


class TestDrawSeparator:
    """Test separator line drawing."""

    def test_draw_separator_top(self):
        """draw_separator with 'top' should use top corners."""
        from src.cli.ui.box import draw_separator
        result = draw_separator([5, 5], position="top")
        assert result.startswith("┌")
        assert result.endswith("┐")
        assert "┬" in result

    def test_draw_separator_middle(self):
        """draw_separator with 'middle' should use T-junctions."""
        from src.cli.ui.box import draw_separator
        result = draw_separator([5, 5], position="middle")
        assert result.startswith("├")
        assert result.endswith("┤")
        assert "┼" in result

    def test_draw_separator_bottom(self):
        """draw_separator with 'bottom' should use bottom corners."""
        from src.cli.ui.box import draw_separator
        result = draw_separator([5, 5], position="bottom")
        assert result.startswith("└")
        assert result.endswith("┘")
        assert "┴" in result

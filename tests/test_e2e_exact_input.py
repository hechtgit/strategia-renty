"""Presný vstup ostáva ovládateľný aj pri naplánovanej cudzej navigácii."""
from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path


SPEC = importlib.util.spec_from_file_location("e2e_app", Path(__file__).with_name("e2e_app.py"))
assert SPEC and SPEC.loader
e2e_app = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(e2e_app)


class Field:
    def __init__(self, display: "Display") -> None:
        self.display = display
        self.value = str(display.value).replace(".", ",")

    def fill(self, value: str) -> None:
        self.value = value

    def input_value(self) -> str:
        return self.value

    def press(self, key: str, *, no_wait_after: bool = False) -> None:
        if not no_wait_after:
            raise TimeoutError("waiting for scheduled navigations")
        if key == "Enter":
            self.display.value = e2e_app.number(self.value)
        self.display.field = None


class Display:
    def __init__(self, value: float) -> None:
        self.value = value
        self.field: Field | None = None

    def scroll_into_view_if_needed(self) -> None:
        pass

    def click(self) -> None:
        self.field = Field(self)

    def locator(self, selector: str) -> Field:
        assert selector == "input" and self.field is not None
        return self.field

    def inner_text(self) -> str:
        return str(self.value).replace(".", ",") + " % ročne"


class Frame:
    def __init__(self) -> None:
        self.display = Display(5.0)

    def locator(self, selector: str) -> Display:
        assert selector == "#vynos-rent-v"
        return self.display


class ExactInputTest(unittest.TestCase):
    def test_enter_saves_value_without_waiting_for_navigation(self) -> None:
        frame = Frame()
        e2e_app.set_exact(frame, "vynos-rent-v", 5.5)
        self.assertEqual(frame.display.value, 5.5)
        self.assertIsNone(frame.display.field)


if __name__ == "__main__":
    unittest.main()

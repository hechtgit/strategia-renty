"""Regresia pre kliknutie prepínača, po ktorom Playwright čaká na navigáciu."""
from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path


SPEC = importlib.util.spec_from_file_location("e2e_app", Path(__file__).with_name("e2e_app.py"))
assert SPEC and SPEC.loader
e2e_app = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(e2e_app)


class Toggle:
    def __init__(self, selects: bool) -> None:
        self.selects = selects
        self.checked = False

    def click(self, *, no_wait_after: bool = False) -> None:
        if not no_wait_after:
            raise TimeoutError("waiting for scheduled navigations")
        self.checked = self.selects

    def get_attribute(self, name: str) -> str:
        assert name == "aria-checked"
        return "true" if self.checked else "false"


class Frame:
    def __init__(self, toggle: Toggle) -> None:
        self.toggle = toggle

    def locator(self, selector: str) -> Toggle:
        assert selector == '[data-mode="lump"]'
        return self.toggle


class ToggleClickTest(unittest.TestCase):
    def test_selected_toggle_does_not_wait_for_navigation(self) -> None:
        e2e_app.click(Frame(Toggle(selects=True)), '[data-mode="lump"]')

    def test_click_that_does_not_select_toggle_fails(self) -> None:
        with self.assertRaisesRegex(AssertionError, "nezvolil"):
            e2e_app.click(Frame(Toggle(selects=False)), '[data-mode="lump"]')


if __name__ == "__main__":
    unittest.main()

import unittest
from pathlib import Path

from snapback.capture import Source, capture
from snapback.geometry import project

FIXTURES = Path(__file__).parent / "fixtures"
TV = "LG Electronics LG TV SSCR2 SERIAL3"
PORTRAIT = "Ancor Communications Inc ROG PG279Q #SERIAL1"


class StalePositions(unittest.TestCase):
    def test_tiled_window_on_a_moved_hidden_workspace_is_measured_where_it_was_laid_out(self):
        import copy
        from snapback.capture import Source, capture
        source = Source.from_dir(Path(__file__).parent / "fixtures" / "tv-on-scene")
        source = Source(copy.deepcopy(source.snapshot), source.workspaces)
        portrait = next(m["id"] for m in source.snapshot["monitors"] if m["name"] == "DP-2")
        t1 = next(c for c in source.snapshot["clients"] if c["initialClass"] == "snapback-test-t1")
        t1["monitor"] = portrait  # Hyprland moved it, the position is still on the main ROG
        window = next(w for w in capture(source) if w.app == "snapback-test-t1")
        self.assertEqual((window.placement.dx, window.placement.dy), (12, 38))
        self.assertEqual(window.placement.monitor_w, 2560)

    def test_a_scrolling_column_beside_its_monitor_is_measured_on_its_own_monitor(self):
        # Scrolling lays columns out past the monitor's edge; one whose middle
        # is over the next monitor must not be measured there, or the saved
        # column order is lost.
        import copy
        source = Source.from_dir(Path(__file__).parent / "fixtures" / "tv-on-scene")
        source = Source(copy.deepcopy(source.snapshot), source.workspaces)
        main = next(m for m in source.snapshot["monitors"] if m["name"] == "DP-3")
        t1 = next(c for c in source.snapshot["clients"] if c["initialClass"] == "snapback-test-t1")
        t1["monitor"] = main["id"]
        t1["at"] = [main["x"] + 2000, main["y"] + 38]  # its middle is past the right edge
        ws = next(w for w in source.snapshot["workspaces"] if w["id"] == t1["workspace"]["id"])
        for layout, dx in (("dwindle", None), ("scrolling", 2000)):
            ws["tiledLayout"] = layout
            window = next(w for w in capture(source) if w.app == "snapback-test-t1")
            if dx is None:
                self.assertNotEqual(window.placement.monitor_w, 2560)  # the old guess: another monitor
            else:
                self.assertEqual((window.placement.dx, window.placement.monitor_w), (2000, 2560))


class DeskWithTvOn(unittest.TestCase):
    """Recorded from the real desk: TV on, two windows on the TV, one on the portrait ROG."""

    def setUp(self):
        self.source = Source.from_dir(FIXTURES / "tv-on-3-windows")
        self.windows = capture(self.source)

    def test_every_window_has_an_owner_and_slot(self):
        self.assertEqual(len(self.windows), 3)
        for w in self.windows:
            self.assertIsNotNone(w.owner, w.app)
            self.assertIsNotNone(w.placement, w.app)

    def test_owners_match_the_screens(self):
        owners = sorted((w.owner, w.slot) for w in self.windows)
        self.assertEqual(owners, [(PORTRAIT, 1), (TV, 1), (TV, 1)])

    def test_windows_are_shown_on_their_owner(self):
        for w in self.windows:
            self.assertEqual(w.shown_on, w.owner)

    def test_every_window_projects_back_to_where_it_was(self):
        monitors = {m.identity: m for m in self.source.monitors()}
        clients = {c["address"]: c for c in self.source.snapshot["clients"]}
        for w in self.windows:
            rect = project(w.placement, monitors[w.shown_on])
            client = clients[w.address]
            self.assertEqual((rect.x, rect.y, rect.w, rect.h), (*client["at"], *client["size"]))


if __name__ == "__main__":
    unittest.main()


class Hyprland057Workspaces(unittest.TestCase):
    """Hyprland 0.57 leaves "id" out of special workspaces; saving crashed on them."""

    def strip_special_ids(self, snapshot):
        def strip(ws):
            if ws and ws.get("id", 1) <= 0:
                del ws["id"]
                ws["type"] = "special" if ws["name"] else ""
        for w in snapshot["workspaces"]:
            strip(w)
        for c in snapshot["clients"]:
            strip(c["workspace"])
        for m in snapshot["monitors"]:
            strip(m.get("specialWorkspace"))

    def test_a_window_on_a_special_workspace_is_saved_as_before(self):
        import copy
        from snapback import hypr
        old = Source.from_dir(FIXTURES / "tv-on-scene")
        snapshot = copy.deepcopy(old.snapshot)
        self.strip_special_ids(snapshot)
        for what, data in snapshot.items():
            hypr.normalize(what, data)
        new = capture(Source(snapshot, old.workspaces))
        before = sorted((w.app, w.workspace, w.owner, w.slot) for w in capture(old))
        self.assertEqual(sorted((w.app, w.workspace, w.owner, w.slot) for w in new), before)
        self.assertIn(("snapback-test-s1", "special:snapback-test", None, None), before)

    def test_normalize_gives_regular_special_and_empty_workspaces_their_old_kind_of_id(self):
        from snapback import hypr
        workspaces = [{"name": "22"}, {"name": "special:scratchpad"}, {"id": 5, "name": "5"}]
        hypr.normalize("workspaces", workspaces)
        self.assertEqual([w["id"] for w in workspaces], [22, -1, 5])
        monitors = [{"activeWorkspace": {"id": 1, "name": "1"}, "specialWorkspace": {"name": ""}}]
        hypr.normalize("monitors", monitors)
        self.assertEqual(monitors[0]["specialWorkspace"]["id"], 0)

# Snapback

Save your desk as setups. Switch with one click.

<p align="center">
  <img src=".github/assets/switch.gif" width="100%" alt="Two screens switching from a Coding setup (Zed, a terminal, Chromium, btop) to a Browsing setup of three Chromium windows, then back with Undo" />
</p>

Snapback is an Omarchy bar widget. Save the windows you have open as a **setup** (coding, video
editing, browsing and music, a clean desk for gaming) and switch between them from the bar. Click
a setup and your desk becomes it: Snapback opens the setup's apps and puts them back on their
screens and workspaces, laid out the way you left them, and the windows it doesn't have close.
Changed your mind? One more click undoes the switch.

It also keeps your desk saved as you work, and can put it back after a reboot.

## What comes back

- **Every window on its screen and workspace.** Screens are remembered by make, model and serial,
  not by port names like `DP-1` that change when you replug.
- **Tiled layouts, rebuilt.** Apps reopen in any order; Snapback puts the splits back so each
  workspace has the shape you saved. That's for dwindle, Omarchy's tiling layout; on a scrolling
  or master workspace windows go back in their saved order, but column widths and splits stay as
  the layout makes them.
- **Workspace layouts.** Each workspace comes back in the layout you gave it with Super + L
  (tiling, scrolling or floating), empty ones too, and keeps it after a reboot. A setup with no
  windows at all can still set up your screens: say tiling on one, scrolling on another.
- **Floating windows** at their size and spot, and **full screen** or **full width** windows that way.
- **Browser tabs, per window.** For Chromium, Google Chrome and Brave, each window comes back with
  its own tabs: your dashboard window with the dashboard, not a blank New Tab.
- **Web apps** (Omarchy's Discord, WhatsApp and the like), **terminals in their folder**, and
  terminal apps opened from Omarchy's menu, such as btop.
- **What each screen was showing.**

Windows already open are used where they can be, so a switch only opens what's missing. New
windows open straight on their own workspace, out of sight, instead of flashing up on the screen in
front of you first.

## Switching setups

<img src=".github/assets/panel.png" width="320" align="right" alt="The Snapback panel: three setups, the save field, Undo, and the main screen" />

- **Click a setup** to switch to it. Windows the setup doesn't have are asked to close, the same
  way their own close button does, so an app with unsaved work can still ask you about it.
  Snapback never kills a window; one that stays open is reported.
- **Undo:** the desk as it was is kept as **Before switch**. Click it to switch back.
- **Pinned windows stay.** A switch never closes a pinned window, nor, while one is pinned, the
  other windows of that app. So a video call keeps going behind its picture-in-picture.
- **Apps never reopened stay too:** a switch doesn't close an app on the `never_restore` list
  (Zoom by default, see below), so it never ends a call.
- **Add without closing:** the layers button on a setup puts its windows back and closes nothing.
- **Save open windows as…** under the list adds a setup; the delete button on a setup removes it.

Keys in the panel: arrows (or `j`/`k`) to move, Enter or Space to switch, `a` to add without
closing, `x` or Delete to delete, `s` to name a new setup, Escape to close.

<br clear="right" />

## One screen or three

A setup works on whatever screens you have plugged in.

- **At your desk** every window goes back to its own screen.
- **Somewhere else** (the laptop alone, a different monitor at work), Snapback matches screens by
  role: the setup's main screen goes on your main screen here, side screens on the side you'd
  expect. Windows of screens that aren't there fold into spare workspaces, the way Omarchy itself
  folds an unplugged screen, and Omarchy moves them home when you plug back in.
- **Main screen:** with more than one screen, the panel shows which one Snapback takes as main.
  Click it to choose another. Snapback remembers your choice.

Snapback was built on a three-screen desk. The laptop and docking cases were tested there by
switching screens off and faking a different set of screens, not on a real laptop. If a window
lands somewhere it shouldn't when your screens change,
[open an issue](https://github.com/XimmersiveX/omarchy-snapback/issues) and say which screens you
had when you saved and when you switched.

## Restore at login

Turn on **Restore my windows at login** in the panel. Snapback then keeps your desk saved as
windows change, and puts it back after you log in. It does this with one file,
`~/.config/omarchy/hooks/post-boot.d/snapback`, which Omarchy runs after each login. Turning the
switch off removes it. Nothing is written until you turn it on.

## Install

Snapback is on the
[Omarchy plugin marketplace](https://plugins.omarchy.org/plugin.html?id=io.github.ximmersivex.snapback).
To install it from a terminal:

```bash
omarchy plugin add https://github.com/XimmersiveX/omarchy-snapback --enable
```

Requirements:

- Omarchy 4 with its Quickshell bar (tested on Omarchy 4.5 and 4.6, Hyprland 0.56 and 0.57)
- Nothing else to install: Snapback runs on the `python3` Omarchy already has

### First steps

1. Open your windows the way you like them.
2. Click the Snapback icon on the right of the bar (a window with a restore arrow).
3. Type a name in **Save open windows as a setup…** and press Enter. Save a second setup the same
   way after changing your desk.
4. Click a setup to switch to it. **Before switch** takes you back.
5. Optional: turn on **Restore my windows at login**.

## Update

```bash
omarchy plugin update io.github.ximmersivex.snapback
```

Review the changes when asked (`--yes` skips the question), then load the new panel:

```bash
omarchy restart shell
```

The autosave behind **Restore my windows at login** keeps the old version until your next login,
which also brings the login hook up to date. What changed in each version is in
[CHANGELOG.md](CHANGELOG.md).

## Remove

Turn off **Restore my windows at login** first, then:

```bash
omarchy plugin remove io.github.ximmersivex.snapback
```

If you forget the switch, the login hook notices Snapback is gone and deletes itself at the next
login. Your setups stay in `~/.local/state/snapback/` until you delete that folder.

## Good to know

- **Where things live:** setups in `~/.local/state/snapback/sessions/`, readable only by you.
  They hold window titles and, for browsers, tab addresses; nothing leaves your computer.
- **Only installed apps reopen.** Snapback opens apps through their desktop entries (what the app
  launcher uses) or a terminal in a folder. It never replays a saved command line.
- **Terminals come back in their folder, at a fresh prompt,** each as the terminal it was (foot,
  Alacritty, Kitty and Ghostty are tested). Programs you started inside a terminal, coding agents
  included, aren't restarted. A window with several tabs comes back as one, in its newest tab's folder.
- **A browser that's closed** and set to continue where you left off brings back its own last
  session when it starts. Switching to a setup handles that: Snapback starts the browser out of
  sight, opens the setup's windows with their tabs, and closes the ones the browser brought back.
  A plain restore or the one at login lets the browser's own session stand.
- **Firefox** windows come back without their tabs. Pinned windows are left alone but not re-pinned.
- **Workspaces:** numbered ones and special ones (the scratchpad) come back. A window on a named
  workspace (`name:...`) is reported as having no workspace to go back to.
- **An app Snapback can't place:** if a window's app has no desktop entry Snapback can find, map
  it in `~/.config/snapback/config.toml`:

  ```toml
  [apps]
  "the-window-class" = "the-app.desktop"
  ```

  `never_restore = ["zoom"]` in the same file lists apps never reopened (Zoom by default, so a
  restore never rejoins a call).

## From the command line or a keybinding

```bash
omarchy-shell snapback toggle            # open or close the panel
omarchy-shell snapback switchTo Coding   # switch to a setup
```

The `snapback` command does everything the panel does and more (`status`, `save`, `restore
--dry-run`, `screens`, `doctor`). Run it from the plugin folder:

```bash
cd ~/.config/omarchy/plugins/io.github.ximmersivex.snapback && python3 -m snapback --help
```

## Development

```bash
python3 -m unittest discover -s tests -t .
omarchy plugin validate .
```

The panel's helpers are tested under `node` and its logic in an offscreen Quickshell; those tests
are skipped where either isn't installed. `tools/preview.html` is the source of `preview.png`.
Before opening an issue or a pull request, read [CONTRIBUTING.md](CONTRIBUTING.md).

Asked for in Omarchy's discussions
([Save/Restore hyprland sessions](https://github.com/omacom/omarchy/discussions/2123),
[start with a save option for opened apps](https://github.com/omacom/omarchy/discussions/472)) and
issues ([window layout snapshots](https://github.com/omacom/omarchy/issues/8535),
[multi-window session not fully restored](https://github.com/omacom/omarchy/issues/7085)).

## License

MIT, see [LICENSE](LICENSE).

---
weight: 40
title: hyprlauncher
---

[hyprlauncher](https://github.com/hyprwm/hyprlauncher) is a multipurpose and versatile launcher/picker for Hyprland.
It's fast, simple, and provides various modules.

## Usage

Hyprlauncher is _always_ a daemon.
Launching it spawns a daemon that will listen to requests.
If launched with `hyprlauncher -d`, it will not open a window for the first launch.

To open hyprlauncher, just bind `hyprlauncher` to a key.

## Configuration

### Theming

Theme follows your [hyprtoolkit](../../dev/hyprtoolkit) theme.

### Config

`~/.config/hypr/hyprlauncher.conf`

Config categories and their values:

#### General

| Option | Description | Type | Default |
| -- | -- | -- | -- |
| `grab_focus` | Whether to force a full keyboard focus grab. | bool | `true` |
| `show_apps_on_open` | Show results from default finder when search is empty | bool | `false` |

#### Locale

| Option | Description | Type | Default |
| -- | -- | -- | -- |
| `override` | E.g. `it_IT`. Leave empty to use the system locale | string | [[Empty]] |

#### Cache

| Option | Description | Type | Default |
| -- | -- | -- | -- |
| enabled | Controls whether modules keep a cache of often used entries. <br> That history is stored on your disk, in plain text, in `~/.local/share/hyprlauncher`. | bool | `true` |

#### Finders

Available finders: `math`, `desktop`, `unicode`, `font`.

Prefixes can only be one character.

| Option | Description | Type | Default |
| -- | -- | -- | -- |
| `default_finder` | Controls the default finder used. | string | `desktop` |
| `desktop_prefix` | Prefix for the desktop finder to be used. | string | [[Empty]] |
| `unicode_prefix` | Prefix for the Unicode finder to be used. | string | `.` |
| `math_prefix` | Prefix for the math finder to be used. | string | `=` |
| `font_prefix` | Prefix for the font finder to be used. | string | `'` |
| `desktop_launch_prefix` | Launch prefix for each desktop app, e.g. `uwsm app -- `. | string | [[Empty]] |
| `desktop_icons` | Whether to enable desktop icons in the results. | bool | `true` |
| `desktop_terminal` | Terminal (e.g. `kitty`) for `.desktop` files with `Terminal=true` (e.g. vim or htop) | string | [[Empty]] |

#### UI

| Option | Description | Type | Default |
| -- | -- | -- | -- |
| window_size | the size of the launcher | vec2 | `400 260` |

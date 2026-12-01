---
weight: 15
title: hyprscreenshot
---

[hyprscreenshot](https://github.com/hyprwm/hyprscreenshot) is a screenshot utility for Hyprland.

It supports annotation, decorating the output, copy / save / copy + save, altering the selection, etc.

## Usage

`hyprscreenshot` is the basic screenshot mode.

Further behavior is done via the CLI:

| option | description |
| -- | -- |
| `--output-dir` / `-o` | Set the output directory for saving |
| `--decorate` / `-d` | Decorate the resulting image, e.g. `"round,shadow"` or `"round=12,shadow=12"` for pixel values |
| `--notify` / `-n` | Notify of the result after saving / copying |

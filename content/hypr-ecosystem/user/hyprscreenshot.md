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
| `--filename` / `-f` | Set the filename for the screenshot, default is `"%Y-%m-%d_%H-%M-%S"`. See `strftime(3)` for more. |
| `--cursor` / `-c` | Capture the cursor too |
| `--region` / `-r` | Capture a region without prompting for selection, e.g. `"10,20 300x400"` |
| `--monitor` / `-m` | Same as above, with a monitor name |
| `--all` / `-a` | Same as above, with all monitors |
| `--action` | Choose the action for a preselected region. Can be `copy`, `save`, or `copy,save` |
| `--stdout` | Write the image to stdout instead of a file or clipboard |
| `--ocr <lang>` | Set OCR language and enable the OCR popup. Powered via Tesseract, needs to be installed alongside the language you want to use. |

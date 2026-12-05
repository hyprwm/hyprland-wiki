---
weight: 20
title: hyprscreenshot
---

[hyprscreenshot](https://github.com/hyprwm/hyprscreenshot) is a screenshot utility for Hyprland.

It supports annotation, copy/save/copy&save, changing the selection region, and more.

## Usage

`hyprscreenshot` is the basic screenshot mode.

Further behavior is done via the CLI:

<!-- Sort:
`region`, `monitor`, `all` grouped together because they all are about regions
`stdout` after `output-dir` because it makes sense and look better VS afer region stuff
-->

| Option | Description |
| -- | -- |
| `--action` | Choose the action for a preselected region. Can be `copy`, `save`, or `copy,save` |
| `--cursor` / `-c` | Capture the cursor too |
| `--decorate` / `-d` | Decorate the resulting image, e.g. `"round,shadow"` or `"round=12,shadow=12"` for pixel values |
| `--filename` / `-f` | Set the filename for the screenshot, default is `"%Y-%m-%d_%H-%M-%S"`. See `strftime(3)` for more |
| `--notify` / `-n` | Notify of the result after saving / copying |
| `--ocr <lang>` | Set OCR language and enable the OCR popup. Powered by Tesseract, needs to be installed alongside the language you want to use |
| `--output-dir` / `-o` | Set the output directory for saving |
| `--stdout` | Write the image to stdout instead of a file or clipboard |
| `--region` / `-r` | Capture a region without prompting for selection, e.g. `"10,20 300x400"` |
| `--monitor` / `-m` | Same as above, with a monitor name |
| `--all` / `-a` | Same as above, with all monitors |

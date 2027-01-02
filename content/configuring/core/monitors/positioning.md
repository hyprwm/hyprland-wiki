---
weight: 20
title: Positioning
---

> [!WARNING]
> No monitors can overlap.
> Overlapping monitors will raise a warning and will not be registered.

## Position

The `position` field gives the coordinates of a monitor’s top-left corner in logical pixels.
Positive X points right and positive Y points down.
To find each monitor’s logical width and height, divide its mode width and height by its own scale.
For a 90° or 270° rotation, swap the resulting width and height.

For example, a 3840×2160 monitor at `0x0` with scale 2 has a logical width of 1920, so place a 1080p monitor at `1920x0` to put it immediately to the right.
If you rotate the 4K monitor by 90°, place the second monitor at `1080x0` instead.

To center a monitor above another one, set its position to `auto-center-up` (see [Positions](#positions)).

To set the coordinates yourself instead, put the lower monitor at `0x0` and calculate the position of the upper one from the logical sizes:

- `x = (lower_width - upper_width) / 2` lines up the centers.
  It is negative when the upper monitor is wider.
- `y = -upper_height` puts the bottom edge of the upper monitor on the top edge of the lower one.

These are the positions for a 4K monitor above a 2560×1440 monitor with scale 2, which has a logical size of 1280×720:

| Upper display mode | Scale | Logical size | Position |
| --- | --- | --- | --- |
| 3840×2160 | 1.25 | 3072×1728 | `-896x-1728` |
| 3840×2160 | 2 | 1920×1080 | `-320x-1080` |

{{% details title="Example" closed="true" %}}

This is the first row of the table, with DP-1 as the lower monitor and DP-2 as the upper one.

```lua
hl.monitor({ output = "DP-1", mode = "2560x1440@60Hz", position = "0x0", scale = 2 })
hl.monitor({ output = "DP-2", mode = "3840x2160@60Hz", position = "-896x-1728", scale = 1.25 })
```

```text
                x = 640 (centerline)
                |
+---------------:---------------+
| DP-2          :               |
+--------+------:------+--------+  shared edge at y = 0
         | DP-1 :      |
         +------:------+
```

{{% /details %}}

"Invalid scale" warnings will pop up if your scale does not create valid logical pixels.
A valid scale must divide your resolution cleanly (without decimals).
For example:
- 1920×1080 / 1.5 = 1280×720 → ok
- 1920×1080 / 1.4 = 1371.4286×771.42857 → not ok.

### Positions

- `auto` - let Hyprland decide on a position.
  By default, it places each new monitor to the right of existing ones, using the monitor's top left corner as the root point.
- `auto-right/left/up/down` - place the monitor to the right/left, above or below other monitors, also based on each monitor's top left corner as the root.
- `auto-center-right/left/up/down` - place the monitor to the right/left, above or below other monitors, but calculate placement from each monitor's center rather than its top left corner.

If direction in special position is specified for the first output in the monitor layout, it will be ignored and monitor will be placed at (0,0).

The direction is always from the center out, so you can specify `auto-up`, then `auto-left`, but the left monitors will just be left of the origin and above the origin.
You can also specify duplicate directions and monitors will continue to go in that direction.

{{% details title="Examples" closed="true" %}}

```lua
hl.monitor({ output = "DP-1", mode = "1920x1080@120Hz", position = "0x0", scale = 1 })
hl.monitor({ output = "DP-2", mode = "1920x1080@120Hz", position = "1920x0", scale = 1 })
```

will tell Hyprland to put DP-2 on the _right_ of DP-1, while

```lua
hl.monitor({ output = "DP-1", mode = "1920x1080@120Hz", position = "1920x0", scale = 1 })
hl.monitor({ output = "DP-2", mode = "1920x1080@120Hz", position = "0x0", scale = 1 })
```

will tell Hyprland to put DP-1 on the _right_ of DP-2.

The `position` may contain _negative_ values, so the above example could also be written as:

```lua
hl.monitor({ output = "DP-1", mode = "1920x1080@120Hz", position = "0x0", scale = 1 })
hl.monitor({ output = "DP-2", mode = "1920x1080@120Hz", position = "-1920x0", scale = 1 })
```

As another example,

```lua
hl.monitor({ output = "DP-1", mode = "1920x1080@120Hz", position = "0x0", scale = 1 })
hl.monitor({ output = "DP-2", mode = "1920x1080@120Hz", position = "0x-1080", scale = 1 })
```

will tell Hyprland to put DP-2 _above_ DP-1, while

```lua
hl.monitor({ output = "DP-1", mode = "1920x1080@120Hz", position = "0x0", scale = 1 })
hl.monitor({ output = "DP-2", mode = "1920x1080@120Hz", position = "0x1080", scale = 1 })
```

will tell Hyprland to put DP-2 _below_.

{{% /details %}}

## Rotation

If you want to rotate a monitor, use the `transform` field:

```lua
hl.monitor({ output = "eDP-1", mode = "2880x1800@90", position = "0x0", scale = 1, transform = 1 })
```

Transform values have the following meanings:
- 0: normal (no transforms)
- 1: 90 degrees
- 2: 180 degrees
- 3: 270 degrees
- 4: flipped
- 5: flipped + 90 degrees
- 6: flipped + 180 degrees
- 7: flipped + 270 degrees

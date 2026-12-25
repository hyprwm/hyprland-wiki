---
weight: 10
title: Mouse
---

> [!NOTE]
> Mouse binds, despite their name, behave like normal binds.
> You are free to use whatever keys/mods you please.
> When they are held, the mouse function will be activated, and you can then press the relevant mouse button.

## Mouse buttons

You can bind mouse buttons by prefixing a keycode with `mouse:`.
Common mouse button key codes (check `wev` for other buttons) are:

- Left Mouse Button: 272
- Right Mouse Button: 273
- Middle Mouse Button: 274

```lua
-- Bind SUPER + LMB to launch kitty terminal.
hl.bind("SUPER + mouse:272", hl.dsp.exec_cmd("kitty"))
```

## Movement

Some dispatchers rely on mouse movement and need to have `mouse` flag set to `true`

| Name | Description |
| ---- | ----------- |
| `window.drag()` | Moves the active window |
| `window.resize()` | Resizes the active window. Detailed in [Resizing](#resizing) |
| `window.resize({ keep_aspect_ratio })` | Resizes the active window, overriding the window’s keep_aspect_ratio prop temporarily |

`binds.drag_threshold` config option can be used to differentiate between clicks and drags with the same button:

```lua
hl.config({
    binds = {
        -- Fire a drag event only after dragging for more than 10px
        drag_threshold = 10
    }
})

-- ALT + LMB: Move a window by dragging more than 10px.
hl.bind("ALT + mouse:272", hl.dsp.window.drag(), { mouse = true })
-- ALT + LMB (click): Floats a window by clicking
hl.bind("ALT + mouse:272", hl.dsp.window.float(), { click = true })
-- ALT + LMB: Resizes a window by dragging
hl.bind("ALT + mouse:273", hl.dsp.window.resize(), { mouse = true })
```

You can also bind mouse wheel events with `mouse_up` and `mouse_down` (or `mouse_left` and `mouse_right` if your mouse supports horizontal scrolling):

```lua
hl.bind("SUPER + mouse_down", hl.dsp.focus({ workspace = "e-1" }))
```

### Resizing

The part of the window to resize is determined based on position of the cursor at the start of the resize event:

- If `general.resize_edge` is enabled, grabbing near the middle of an edge selects only that edge.
- Otherwise, the closest corner is selected.

The zones for selection of edges are defined by two options:

- `general.resize_edge_depth` defines how far the zone extends inward from the edge, as a percentage of the window's size perpendicular to the edge.
- `general.resize_edge_width` defines how much of the edge's length the zone covers, as a percentage of the window's size along the edge, centered on the middle of the edge.

On floating windows, `general.resize_corner` can override this and force `window.resize()` to use a particular corner (`1`-`4`) or edge (`5`-`8`, only if `general.resize_edge` is enabled).

Resize behavior depends on selection:

- **Corner:** dragging moves that corner and resize alters both axes.
- **Edge:** resizing only alters dimensions perpendicular to it. The cursor movements along the other axis are ignored.
    - If aspect-ratio is being preserved, then the other dimension changes to maintain the ratio. Otherwise the other axis remains locked.
    - For tiled windows, an edge sharing a boundary with the monitor can't be resized. Except for scrolling mode, the scrolling tape can be resized along the scrolling direction even when it shares a boundary with the monitor.

> [!NOTE]
> There is a cooldown between consecutive scroll events.
> You can control this with the `binds.scroll_event_delay` config value.

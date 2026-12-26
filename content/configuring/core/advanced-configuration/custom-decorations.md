---
weight: 50
title: Custom decorations
---

You can build your own window decorations (title bars, side panels, buttons, etc.) directly in the Lua config.
They are drawn with [hyprtoolkit](../../../../hypr-ecosystem/user/hyprtoolkit), so you get real widgets like buttons, text and layouts.

Making one takes two steps:

1. Register the decoration with `hl.decoration.register(name, spec)`.
2. Give it to windows with the `decorations` [window rule](../../rules/window-rules).

## A minimal example

This adds a plain 24px bar to the top of every window:

```lua
local ht = require("hyprtoolkit")

hl.decoration.register("my_bar", {
    edge = "top",
    size = 24,

    create = function(deco)
        local background = ht.RectangleBuilder.begin()
            :color(ht.color(0xFF1E1E2E))
            :size(ht.dynamic_size(ht.HT_SIZE_PERCENT, ht.HT_SIZE_PERCENT, 1, 1))
            :commence()

        deco.root:add_child(background)
    end,
})

hl.window_rule({ match = { class = ".*" }, decorations = "my_bar" })
```

`require("hyprtoolkit")` gives you the [hyprtoolkit-lua](../../../../hypr-ecosystem/dev/hyprtoolkit-lua) bindings.
See their docs for the full list of widgets and methods.
Hyprland owns the backend and the windows, so `Backend.create()` and `WindowBuilder` aren't available here.

## The spec

The second argument of `hl.decoration.register` is a table with these fields:

| Field | Description | Type | Default |
| --- | --- | --- | --- |
| edge | Which side of the window the decoration sits on: `"top"`, `"bottom"`, `"left"` or `"right"` | string | **required** |
| size | Thickness of the decoration in logical pixels, from 1 to 10000 | int | **required** |
| create | Called once for every window that gets the decoration. Build your widgets here. See [below](#the-deco-object) | function | **required** |
| priority | Decorations are placed from the highest priority to the lowest, the highest sits closest to the window. Above `10000` puts it inside the window's border, which is what you want for a classic title bar | int | `10` |
| reserved | Whether the decoration takes up space, so tiled windows don't overlap it | bool | `true` |
| layer | Draw layer: `"bottom"`, `"under"`, `"over"` or `"overlay"` | string | `"over"` |
| input | Whether the decoration receives mouse input | bool | `true` |

Decoration names cannot contain whitespace, as the window rule takes a space-separated list of them.

## The `deco` object

`create` receives a `deco` object for the window it's being added to:

| Field | Description |
| --- | --- |
| `deco.window` | The window this decoration belongs to |
| `deco.name` | The name the decoration was registered with |
| `deco.root` | The root hyprtoolkit element. Add your widgets to it with `add_child` |
| `deco:on(event, callback)` | Same as [`hl.on`](../events), but the subscription is removed automatically when the decoration goes away |
| `deco:drag()` | Starts moving the window once the mouse moves. Call it when the left mouse button is pressed on the decoration |

> [!WARNING]
> Inside `create`, always use `deco:on()` instead of `hl.on()`.
> `hl.on()` subscriptions stay around after the window closes and keep the decoration's widgets alive until the config is reloaded.

## Applying decorations to windows

Use the `decorations` window rule with a space-separated list of names:

```lua
-- one decoration
hl.window_rule({ match = { class = "kitty" }, decorations = "my_bar" })

-- several at once
hl.window_rule({ match = { class = "kitty" }, decorations = "my_bar my_side_panel" })
```

Since apps that draw their own title bar (client-side decorations, or CSD) would otherwise end up with two, you can skip them with the `csd` match prop:

```lua
hl.window_rule({ match = { csd = false }, decorations = "my_bar" })
```

Setting `decorate = false` on a window hides its custom decorations too.

## Events

Two [events](../events) are emitted when the mouse interacts with a custom decoration:

| Event | Parameters |
| --- | --- |
| decoration.pointer_move | Window; string: decoration name; number: x; number: y |
| decoration.pointer_button | Window; string: decoration name; int: button; bool: pressed; number: x; number: y |

`x` and `y` are relative to the decoration's top-left corner.
`button` is a Linux input event code, e.g. `272` for the left mouse button.

These fire for every decoration on every window, so check that the window and name are the ones you care about.

## A full example

A title bar with the window's title and maximize and close buttons.
Dragging the title moves the window, and clicking anywhere on the bar focuses it.

{{% details title="Title bar example" closed="true" %}}

```lua
local ht = require("hyprtoolkit")

local BAR_HEIGHT = 28

local function fill()
    return ht.dynamic_size(ht.HT_SIZE_PERCENT, ht.HT_SIZE_PERCENT, 1, 1)
end

local function button(label, on_click)
    return ht.ButtonBuilder.begin()
        :label(label)
        :no_border(true)
        :size(ht.dynamic_size(ht.HT_SIZE_ABSOLUTE, ht.HT_SIZE_PERCENT, BAR_HEIGHT, 1))
        :on_main_click(on_click)
        :commence()
end

hl.decoration.register("titlebar", {
    edge = "top",
    size = BAR_HEIGHT,

    create = function(deco)
        local window = deco.window

        local background = ht.RectangleBuilder.begin()
            :color(ht.color(0xEE1E1E2E))
            :size(fill())
            :commence()

        local row = ht.RowLayoutBuilder.begin()
            :gap(4)
            :size(fill())
            :commence()

        -- everything left of the buttons: shows the title, drags the window
        local drag_area = ht.NullBuilder.begin():commence()
        drag_area:set_grow(true)
        drag_area:set_receives_mouse(true)
        drag_area:set_mouse_button(function(mouse_button, pressed)
            if pressed and mouse_button == ht.MOUSE_BUTTON_LEFT then
                deco:drag()
            end
        end)

        local title = ht.TextBuilder.begin()
            :text(window.title)
            :color(ht.color(0xFFCDD6F4))
            :commence()
        title:set_position_flag(ht.HT_POSITION_FLAG_VCENTER, true)
        drag_area:add_child(title)

        row:add_child(drag_area)
        row:add_child(button("□", function()
            hl.dispatch(hl.dsp.window.fullscreen({ mode = "maximized", action = "toggle", window = window }))
        end))
        row:add_child(button("✕", function()
            hl.dispatch(hl.dsp.window.close({ window = window }))
        end))

        background:add_child(row)
        deco.root:add_child(background)

        -- keep the title up to date
        deco:on("window.title", function(w)
            if w == window then
                title:set_text(w.title)
            end
        end)

        -- focus the window when its bar is clicked
        deco:on("decoration.pointer_button", function(w, name, _, pressed)
            if pressed and w == window and name == deco.name then
                hl.dispatch(hl.dsp.focus({ window = w }))
            end
        end)
    end,
})

hl.window_rule({ match = { csd = false }, decorations = "titlebar" })
```

{{% /details %}}

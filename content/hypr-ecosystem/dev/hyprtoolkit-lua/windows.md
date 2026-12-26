---
weight: 40
title: Windows
---

This page describes how to create windows, and what you can do with them.

> [!NOTE]
> Apps that embed hyprtoolkit-lua own their windows, so `WindowBuilder:commence()` fails there.

## Creating windows

Windows are made with `ht.WindowBuilder`, after [creating a backend](../backend#creating-a-backend):

```lua
local window = assert(ht.WindowBuilder.begin()
    :app_title("My app")
    :app_class("my-app")
    :preferred_size(ht.vec2(600, 400))
    :commence())

window:root():add_child(content)
window:open()
```

`commence()` creates the window, but doesn't show it.
Add your elements to `window:root()`, then call `open()`.

Sizes and positions of windows are in logical pixels.

## Window types

The `type` option picks what kind of window to make:

| Type | Description |
| --- | --- |
| `HT_WINDOW_TOPLEVEL` | A regular app window. The default |
| `HT_WINDOW_POPUP` | A popup attached to another window, like a menu |
| `HT_WINDOW_LAYER` | A layer surface, like a bar, a dock or a notification |
| `HT_WINDOW_LOCK_SURFACE` | A lock screen surface. Requires a [session lock](../backend#session-lock) |

## Builder options

| Option | Argument | Description |
| --- | --- | --- |
| `app_class` | string | The app class, which the compositor uses to tell apps apart |
| `app_title` | string | The window title |
| `max_size` | vector | The largest size of the window |
| `min_size` | vector | The smallest size of the window |
| `preferred_size` | vector | The size the window starts with |
| `type` | integer | The [window type](#window-types) |

### Toplevel options

These only apply to `HT_WINDOW_TOPLEVEL`:

| Option | Argument | Description |
| --- | --- | --- |
| `autosize` | boolean | Resizes the window to fit the root element whenever the layout changes. Requires an `HT_SIZE_AUTO` root element |
| `inhibit_shortcuts` | boolean | Asks the compositor not to run its keybinds while the window is focused. Useful for modal prompts |
| `resizable` | boolean | Lets the user resize the window by dragging its edges |
| `server_side_decorations` | boolean | Asks the compositor to decorate the window. On by default. hyprtoolkit draws no decorations, so off means an undecorated window |

### Popup options

These only apply to `HT_WINDOW_POPUP`:

| Option | Argument | Description |
| --- | --- | --- |
| `parent` | window | The window the popup belongs to |
| `pos` | vector | The position of the popup, relative to its parent |

### Layer options

These only apply to `HT_WINDOW_LAYER`, except `preferred_output`, which also applies to `HT_WINDOW_LOCK_SURFACE`:

| Option | Argument | Description |
| --- | --- | --- |
| `anchor` | integer | The edges to attach to, a combination of `HT_LAYER_ANCHOR_*` flags |
| `exclusive_edge` | integer | The edge the exclusive zone applies to, a single `HT_LAYER_ANCHOR_*` flag |
| `exclusive_zone` | integer | How much space to reserve along the anchored edge, so other windows don't cover the surface. `-1` ignores other surfaces' zones |
| `kb_interactive` | integer | Whether the surface gets keyboard input, see below |
| `layer` | integer | The layer to be on: `HT_LAYER_BACKGROUND`, `HT_LAYER_BOTTOM`, `HT_LAYER_TOP` or `HT_LAYER_OVERLAY` |
| `margin_bottom_right` | vector | The distance from the bottom and right edges |
| `margin_top_left` | vector | The distance from the top and left edges |
| `preferred_output` | [output](../backend#outputs) | The monitor to show the surface on |

The keyboard modes are:

| Mode | Description |
| --- | --- |
| `HT_LAYER_KEYBOARD_NONE` | Never gets keyboard input |
| `HT_LAYER_KEYBOARD_EXCLUSIVE` | Takes all keyboard input while shown |
| `HT_LAYER_KEYBOARD_ON_DEMAND` | Gets keyboard input when focused, like a regular window |

For example, a 30 pixel tall bar at the top of the screen:

```lua
local bar = assert(ht.WindowBuilder.begin()
    :type(ht.HT_WINDOW_LAYER)
    :app_class("my-bar")
    :layer(ht.HT_LAYER_TOP)
    :anchor(ht.HT_LAYER_ANCHOR_TOP | ht.HT_LAYER_ANCHOR_LEFT | ht.HT_LAYER_ANCHOR_RIGHT)
    :exclusive_edge(ht.HT_LAYER_ANCHOR_TOP)
    :exclusive_zone(30)
    -- a width of 0 stretches it between the left and right anchors
    :preferred_size(ht.vec2(0, 30))
    :commence())
```

## Methods

| Method | Description |
| --- | --- |
| `close()` | Hides the window. It can be opened again |
| `cursor_pos()` | Returns the position of the cursor in the window |
| `open()` | Shows the window |
| `pixel_size()` | Returns the size of the window, in physical pixels |
| `root()` | Returns the root element. `root_element()` is an alias |
| `scale()` | Returns the scale of the window |
| `set_fullscreen(fullscreen)` | Asks the compositor to make the window fullscreen, or not. Toplevels only |
| `set_idle_inhibit(inhibit)` | Keeps the session from going idle, e.g. the screen from locking, while the window is shown |
| `set_key_filter(fn)` | Sets a function which sees key events first, see [Key filter](#key-filter) |
| `set_size(size)` | Asks the compositor to resize the window. Toplevels and layer surfaces only |
| `set_title(title)` | Changes the title. Toplevels only |
| `start_interactive_resize(edges)` | Lets the user resize the window from an edge or corner, one of the `HT_RESIZE_EDGE_*` constants. Call it from a mouse button press callback. Toplevels only |

`set_size` and `set_fullscreen` are only requests.
The compositor decides in the end, so listen to `on_resized` for the size the window actually got.

Title, fullscreen and idle inhibit changes are kept when you close and open the window again.

## Signals

Signals call your function every time something happens.
Each returns a [connection](../lifetime#connections), which you have to keep, or the function stops being called.

| Signal | Description |
| --- | --- |
| `on_close_request(fn)` | Calls `fn()` when the user asks to close the window. The window isn't closed for you |
| `on_keyboard_key(fn)` | Calls `fn(event)` on every key event in the window, see [Key events](#key-events) |
| `on_layer_closed(fn)` | Calls `fn()` when a layer surface was closed by the compositor |
| `on_mouse_button(fn)` | Calls `fn(button, down)` on every mouse button event in the window, whatever is under the cursor |
| `on_popup_closed(fn)` | Calls `fn()` when a popup was closed, e.g. by clicking outside of it |
| `on_resized(fn)` | Calls `fn(size)` when the window was resized. `size` is in logical pixels |

```lua
local close_connection = window:on_close_request(function()
    window:close()
    backend:destroy()
end)
```

### Key events

Key callbacks get a table with these fields:

| Field | Description |
| --- | --- |
| `down` | `true` on press, `false` on release |
| `modmask` | The [modifiers](../types#input) held |
| `repeating` | Whether this is a repeat from holding the key down |
| `utf8` | The text the key types, if any |
| `xkb_keysym` | The XKB keysym of the key |

```lua
local key_connection = window:on_keyboard_key(function(event)
    if event.down and event.utf8 == "q" then
        window:close()
        backend:destroy()
    end
end)
```

### Key filter

`set_key_filter(fn)` calls `fn(event)` for every key event, before anything else sees it.
Return `true` to consume the event, so neither `on_keyboard_key` nor the focused element gets it.
Pass `nil` to remove the filter.

```lua
window:set_key_filter(function(event)
    -- 0x73 is XKB_KEY_s
    if event.down and event.modmask & ht.HT_MODIFIER_CTRL ~= 0 and event.xkb_keysym == 0x73 then
        save()
        return true
    end
    return false
end)
```

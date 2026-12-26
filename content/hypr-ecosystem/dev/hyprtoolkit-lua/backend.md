---
weight: 50
title: Backend
---

The backend connects to the compositor and runs your app's event loop.
This page also describes everything else that isn't an element or a window: timers, outputs, icons, the palette and more.

> [!NOTE]
> Apps that embed hyprtoolkit-lua own the backend, so there `Backend.create()` returns `nil` and there is no backend object.
> [Palettes](#palette), [markup](#markup) and [desktop methods](#desktop-methods) still work.

## Creating a backend

```lua
local backend, err = ht.Backend.create()
assert(backend, err)
```

`Backend.create()` returns the backend, or `nil` and an error.
There can only be one backend per process, and it can't be created again once destroyed.

## The event loop

| Method | Description |
| --- | --- |
| `backend:enter_loop()` | Runs the event loop until the backend is destroyed |
| `backend:destroy()` | Destroys the backend, which ends the loop |

Everything your app does after `enter_loop()` happens in callbacks, like button clicks, timers or signals.

```lua
local close_connection = window:on_close_request(function()
    window:close()
    backend:destroy()
end)

window:open()
backend:enter_loop()
```

> [!WARNING]
> Close your windows before destroying the backend.
> Once it's destroyed, methods of windows, elements and other objects which need it raise errors.

hyprtoolkit is single-threaded.
To react to other event sources, like sockets or pipes, use [file descriptors](#file-descriptors) instead of blocking.

## Timers

| Method | Description |
| --- | --- |
| `backend:add_timer(timeout_ms, fn, force)` | Calls `fn(timer)` once, after `timeout_ms` milliseconds. `force` is optional, see `can_force_update` below. Returns a timer |
| `backend:add_repeating_timer(interval_ms, fn)` | Calls `fn(timer)` every `interval_ms` milliseconds, until it's cancelled. Returns a timer |
| `backend:add_idle(fn)` | Calls `fn()` once, as soon as possible, after all pending events |

You don't need to keep the returned timers, they fire anyway.
Keep them if you want to cancel or change them later.

```lua
local seconds = 0
backend:add_repeating_timer(1000, function(timer)
    seconds = seconds + 1
    label:set_text(seconds .. " seconds")

    if seconds == 10 then
        timer:cancel()
    end
end)
```

Timers from `add_timer` have these methods:

| Method | Description |
| --- | --- |
| `cancel()` | Stops the timer from firing |
| `cancelled()` | Returns whether the timer was cancelled |
| `can_force_update()` | Returns the `force` flag the timer was created with |
| `left_ms()` | Returns how many milliseconds are left until it fires |
| `passed()` | Returns whether its time has passed |
| `update_timeout(timeout_ms)` | Makes it fire `timeout_ms` milliseconds from now instead |

Timers from `add_repeating_timer` have these methods:

| Method | Description |
| --- | --- |
| `cancel()` | Stops the timer from firing again |
| `cancelled()` | Returns whether the timer was cancelled |

## File descriptors

| Method | Description |
| --- | --- |
| `backend:add_fd(fd, fn)` | Calls `fn()` from the event loop whenever `fd` is readable |
| `backend:remove_fd(fd)` | Stops watching `fd` |

The backend doesn't own the file descriptors, so you have to read from and close them yourself.

## Logging

`backend:set_log_fn(fn)` calls `fn(level, message)` for every log message of hyprtoolkit, instead of printing it.
`level` is one of the `HT_LOG_*` [constants](../types#backend).
Pass `nil` to go back to the default.

```lua
backend:set_log_fn(function(level, message)
    if level >= ht.HT_LOG_WARNING then
        io.stderr:write(message, "\n")
    end
end)
```

## Outputs

Outputs are the monitors of the session.

| Method | Description |
| --- | --- |
| `backend:get_outputs()` | Returns an array of the current outputs |
| `backend:on_output_added(fn)` | Calls `fn(output)` when an output is added. Returns a [connection](../lifetime#connections) |

Outputs have these methods:

| Method | Description |
| --- | --- |
| `desc()` | Returns the output's description, usually its make and model. `description()` is an alias |
| `fps()` | Returns the refresh rate |
| `handle()` | Returns a number which identifies the output |
| `logical_box()` | Returns where the output is in the layout of all outputs, as a [box](../types#boxes) in logical pixels. Empty if not known |
| `on_removed(fn)` | Calls `fn()` when the output is removed. Returns a [connection](../lifetime#connections) |
| `pixel_size()` | Returns the size in physical pixels, as rotated. Zero if not known |
| `port()` | Returns the name of the port, e.g. `DP-1` |

Outputs are used by the `preferred_output` [window option](../windows#layer-options).
Stop using an output once it's removed.

## System icons

`backend:system_icons()` returns an icon factory, which looks up icons from the user's icon theme.

| Method | Description |
| --- | --- |
| `factory:lookup_icon(name)` | Returns an icon by its name, or `nil` |

Icons have these methods:

| Method | Description |
| --- | --- |
| `exists()` | Returns whether the icon was found |
| `scalable()` | Returns whether the icon is scalable, e.g. an SVG |

Icons are used by the `icon` option of [Image](../elements#image) and [Button](../elements#button):

```lua
local icon = backend:system_icons():lookup_icon("folder")

if icon and icon:exists() then
    container:add_child(ht.ImageBuilder.begin()
        :icon(icon)
        :size(ht.dynamic_size(ht.HT_SIZE_ABSOLUTE, ht.HT_SIZE_ABSOLUTE, 32, 32))
        :commence())
end
```

## Palette

The palette holds the user's theme: colors, font sizes, fonts and rounding.
Use it, so your app looks like the rest of the user's hyprtoolkit apps.

| Function or method | Description |
| --- | --- |
| `backend:get_palette()` | Returns the palette in use |
| `backend:on_palette_changed(fn)` | Calls `fn()` when the palette changes, e.g. because the user edited their config. Returns a [connection](../lifetime#connections) |
| `Palette.empty()` | Creates an all black palette |

When the palette changes, call `get_palette()` again, as the old one is stale.
Elements with [color functions](../types#color-functions) update on their own.

> [!NOTE]
> Embedded backends never emit `on_palette_changed`.

### Colors

| Method | Description |
| --- | --- |
| `palette:color(name)` | Returns the color called `name` |
| `palette:set_color(name, color)` | Changes the color called `name` |

Every color also has its own method, e.g. `palette:accent()`.
The colors are:

| Name | Description |
| --- | --- |
| `accent` | The accent color, e.g. for highlighted buttons |
| `accent_secondary` | A second accent color |
| `alternate_base` | An alternative to `base`, e.g. for the borders of elements |
| `background` | The background of windows |
| `base` | The background of elements, like buttons and textboxes |
| `bright_text` | Text on dark or accented backgrounds |
| `link_text` | The color of links |
| `text` | The color of text |

### Variables

| Method | Description |
| --- | --- |
| `palette:set_var(name, value)` | Changes the variable called `name` |
| `palette:var(name)` | Returns the variable called `name` |

Every variable also has its own method, e.g. `palette:font_size()`.
The variables are:

| Name | Description | Type |
| --- | --- | --- |
| `big_rounding` | The rounding of large elements, in logical pixels | int |
| `font_family` | The regular font | string |
| `font_family_monospace` | The monospace font | string |
| `font_size` | The size of regular text, in points | int |
| `h1_size` | The size of the biggest headings, in points | int |
| `h2_size` | The size of medium headings, in points | int |
| `h3_size` | The size of small headings, in points | int |
| `icon_theme` | The icon theme. Empty means the first one found | string |
| `small_font_size` | The size of small text, in points | int |
| `small_rounding` | The rounding of small elements, in logical pixels | int |

## Modifiers

`backend:current_modifiers()` returns the keyboard modifiers held right now, as a mask of `HT_MODIFIER_*` [constants](../types#input).
Useful in mouse callbacks, e.g. for a ctrl+click.

## Session lock

Lock screens lock the session first, then show `HT_WINDOW_LOCK_SURFACE` [windows](../windows#window-types) on it.

`backend:acquire_session_lock()` locks the session, and returns a session lock.
If that fails, it returns `nil` and one of these errors:

| Error | Description |
| --- | --- |
| `LOCK_ERROR_PLATFORM_UNINITIALIZED` | Session locking isn't available, e.g. because the compositor doesn't support it |
| `LOCK_ERROR_DENIED` | The compositor didn't allow it, e.g. because the session is already locked |

Session locks have these methods:

| Method | Description |
| --- | --- |
| `locked()` | Returns whether the session is locked, meaning nothing but the lock surfaces is shown. Only then is it safe to e.g. suspend |
| `on_finished(fn)` | Calls `fn()` when the lock is over, so there's nothing left to unlock. Apps usually exit then. Returns a [connection](../lifetime#connections) |
| `on_locked(fn)` | Calls `fn()` once the session is locked. Check `locked()` first, it might be already. Returns a [connection](../lifetime#connections) |
| `unlock()` | Unlocks the session |

## Markup

`Markup.escape(text)` returns `text` with Pango markup characters escaped, so it's shown as-is in elements with markup on.

```lua
title:set_text("<b>" .. ht.Markup.escape(file_name) .. "</b>")
```

## Desktop methods

`DesktopMethods.open_link(url)` opens a link in the user's default app.
It returns `true`, or `nil` and an error.

```lua
local ok, err = ht.DesktopMethods.open_link("https://hypr.land")
if not ok then
    print("couldn't open the link: " .. err)
end
```

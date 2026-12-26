---
weight: 60
title: Callbacks and lifetime
---

This page describes how callbacks run, and how long objects live.
Reading it can save you from listeners that stop working, and from memory leaks.

## Callbacks

Callbacks are the functions you pass to builder options, setters, signals and timers.

- They run on the main Lua thread, from the event loop.
- They can't yield, even if you registered them from a coroutine.
- You can leave out arguments you don't need, e.g. `function(button, down)` for a mouse button callback.

### Errors

Errors raised in callbacks are caught, so your app keeps running.
They are written to stderr, prefixed with `hyprtoolkit-lua callback error:`.
Apps that embed hyprtoolkit-lua may report them in their own way instead.

Callbacks which have to return something, like [color functions](../types#color-functions) or the [key filter](../windows#key-filter), fall back to a default when they fail: a transparent color, or not consuming the key.

## Connections

Signals, like `window:on_close_request(fn)` or `backend:on_output_added(fn)`, return a connection.
The function is called for as long as the connection exists.

> [!WARNING]
> Keep the connection in a variable.
> If it's garbage collected, the function silently stops being called, which may happen long after it worked at first.

| Method | Description |
| --- | --- |
| `connection:connected()` | Returns whether the connection is still active |
| `connection:disconnect()` | Stops the function from being called |

```lua
-- good: the connection lives as long as the script does
local close_connection = window:on_close_request(function()
    window:close()
    backend:destroy()
end)

-- bad: nothing keeps the connection, so it can be collected at any time
window:on_close_request(function()
    window:close()
    backend:destroy()
end)
```

To listen only once, disconnect from inside the callback:

```lua
local locked_connection
locked_connection = lock:on_locked(function()
    print("locked")
    locked_connection:disconnect()
end)
```

## Element callbacks

Callbacks of elements, like `on_main_click` or `set_mouse_button`, are kept by the element, for as long as it exists.
Set another one to replace it, or `nil` to remove it.

Elements exist while they are in a window's tree, or while you hold a reference to them.
You don't need to keep references to elements you've added to the tree, unless you want to change them later.

## Ownership cycles

hyprtoolkit-lua keeps your callbacks alive from C++, where Lua's garbage collector can't see.
So if a callback holds a reference to the object which owns it, neither is ever freed.

The usual causes are:

- An element's callback which captures the element itself.
- A signal callback which captures its own connection, without ever disconnecting it.

For elements, use the element the callback gets as its first argument instead:

```lua
-- bad: the callback keeps the button alive, and the button keeps the callback alive
local button
button = ht.ButtonBuilder.begin()
    :label("Click me")
    :on_main_click(function() button:set_label("Clicked") end)
    :commence()

-- good
local button = ht.ButtonBuilder.begin()
    :label("Click me")
    :on_main_click(function(self) self:set_label("Clicked") end)
    :commence()
```

Otherwise, break the cycle yourself when you're done: set the callback to `nil`, or disconnect the connection.

> [!NOTE]
> Cycles only matter for objects you create and throw away repeatedly, like the rows of a list.
> Elements which live as long as your app can't leak.

## Timers

- One-shot timers release their callback after they fire.
- Repeating timers keep it until they are cancelled.
- `cancel()` releases the callback right away.

You don't need to keep timers for them to fire.

## Shutting down

Destroying the backend ends the event loop:

1. Close your windows.
2. Call `backend:destroy()`.

After that, objects which need the backend, like windows, elements, outputs and timers, raise errors when used.
The backend can't be created again in the same Lua state.

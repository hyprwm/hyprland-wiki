---
weight: 55
title: hyprtoolkit-lua
---

[hyprtoolkit-lua](https://github.com/hyprwm/hyprtoolkit-lua) provides Lua 5.5 bindings for [hyprtoolkit](../hyprtoolkit).
They let you write hyprtoolkit apps in Lua, and build widgets in apps that embed Lua, like Hyprland's [custom decorations](../../../configuring/core/advanced-configuration/custom-decorations).

This section contains the following pages:
{{< subpage_list >}}

## Installing

You need the following dependencies:

- hyprtoolkit
- Lua 5.5
- libdrm
- CMake
- pkg-config

Then, build and install:

```sh
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build
sudo cmake --install build
```

This installs:

| File | Description |
| --- | --- |
| `hyprtoolkit.so` | The Lua module, installed to `<libdir>/lua/5.5`. Loaded with `require("hyprtoolkit")` |
| `hyprtoolkit-lua` | A script runner, see [below](#running-scripts) |
| `libhyprtoolkit-lua.so` | The library used by apps that embed the bindings |

A Nix package and a development shell are available from the repo's flake.

> [!NOTE]
> If `require("hyprtoolkit")` can't find the module, your Lua might not look in the directory it was installed to.
> Add it to `LUA_CPATH`, e.g. `LUA_CPATH="/usr/lib/lua/5.5/?.so;;"`.

## Running scripts

There are two ways to run a hyprtoolkit-lua script:

- With the `lua` interpreter, loading the module with `require("hyprtoolkit")`.
- With the `hyprtoolkit-lua script.lua` runner. It opens the standard libraries and sets the module as the `hyprtoolkit` global.

To support both, start your script with:

```lua
local ht = hyprtoolkit or require("hyprtoolkit")
```

> [!NOTE]
> Apps that embed the bindings own the backend and the windows.
> There, `Backend.create()` returns `nil` and `WindowBuilder:commence()` fails.
> You get a root element from the app instead, like `deco.root` in [custom decorations](../../../configuring/core/advanced-configuration/custom-decorations).

## Hello world

This opens a window with a label and a button, which counts its clicks:

```lua
local ht = hyprtoolkit or require("hyprtoolkit")

local backend = assert(ht.Backend.create())

local function fill()
    return ht.dynamic_size(ht.HT_SIZE_PERCENT, ht.HT_SIZE_PERCENT, 1, 1)
end

local window = assert(ht.WindowBuilder.begin()
    :app_title("Hello")
    :app_class("hello-hyprtoolkit")
    :preferred_size(ht.vec2(400, 200))
    :commence())

local background = ht.RectangleBuilder.begin()
    :color(function() return backend:get_palette():background() end)
    :size(fill())
    :commence()

local layout = ht.ColumnLayoutBuilder.begin()
    :gap(8)
    :size(fill())
    :commence()
layout:set_margin(8)

local clicks = 0

local label = ht.TextBuilder.begin()
    :text("Not clicked yet")
    :color(function() return backend:get_palette():text() end)
    :commence()

local button = ht.ButtonBuilder.begin()
    :label("Click me")
    :on_main_click(function()
        clicks = clicks + 1
        label:set_text("Clicked " .. clicks .. " times")
    end)
    :commence()

layout:add_child(label)
layout:add_child(button)
background:add_child(layout)
window:root():add_child(background)

-- keep the connection, dropping it removes the listener
local close_connection = window:on_close_request(function()
    window:close()
    backend:destroy()
end)

window:open()
backend:enter_loop()
```

Here's what happens:

1. `Backend.create()` connects to the compositor. There can only be one backend.
2. `WindowBuilder` creates a window handle. It isn't shown until `open()`.
3. Elements are made with builders, and put in the window's tree with `add_child`.
4. Colors are given as functions, so they follow the user's [palette](./backend#palette).
5. `enter_loop()` runs the app until the backend is destroyed.

hyprtoolkit is a retained mode toolkit.
Once your elements are in the tree, it lays them out, draws them and handles input for you.
You only need to change them when something should change.

## Conventions

### Naming

- Functions, methods and fields use `snake_case`, e.g. `set_text` or `on_main_click`.
- Classes are tables on the module, e.g. `ht.TextBuilder` or `ht.Backend`.
- Constants are integers on the module, e.g. `ht.HT_SIZE_PERCENT`. Flags can be combined with `|`.
- Objects use methods, so call them with `:`, e.g. `window:open()`.
- `ht.version` is the version of the bindings.

### Builders

Every element and window is made with a builder:

```lua
local text = ht.TextBuilder.begin()
    :text("Hi")
    :commence()
```

`begin()` creates a builder.
Every option returns the builder, so options can be chained.
`commence()` creates the element or window.

You can change an existing element with [`rebuild()`](./elements#rebuilding).

### Values

- Vectors are tables with `x` and `y` fields, see [Vectors](./types#vectors).
- Boxes are tables with `x`, `y`, `w` and `h` fields, see [Boxes](./types#boxes).
- Sizes, fonts and colors are objects made with their own constructors, see [Types](./types).

### Indexes and offsets

- Spinbox items, combobox items and `insert_child` positions are one-based, as is usual in Lua.
- Textbox cursor and selection positions are zero-based byte offsets into the UTF-8 text.

### Errors

- Passing wrong arguments raises a Lua error, which you can catch with `pcall`.
- Operations which can fail on their own return `nil` and an error instead, e.g. `Backend.create()`.
- Errors raised inside callbacks are caught and written to stderr, see [Callbacks and lifetime](./lifetime#errors).

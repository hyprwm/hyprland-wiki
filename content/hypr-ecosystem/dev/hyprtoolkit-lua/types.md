---
weight: 10
title: Types
---

This page describes the values you pass to and get from hyprtoolkit-lua.

## Vectors

Vectors are plain tables with `x` and `y` fields.
`ht.vec2(x, y)` creates one:

```lua
local size = ht.vec2(400, 200)
print(size.x, size.y) -- 400 200
```

Anything that takes a vector also accepts `{x = 400, y = 200}` or `{400, 200}`.
Vectors returned by hyprtoolkit-lua have both forms, so `size[1]` works too.

## Boxes

Boxes are plain tables with `x`, `y`, `w` and `h` fields.
Anything that takes a box also accepts `{x, y, w, h}`.
Boxes returned by hyprtoolkit-lua have both forms.

## Dynamic sizes

A dynamic size tells the layout how big an element should be, separately for each axis.
See [Layout](../layout#sizing) for how they are used.

```lua
ht.dynamic_size(type_x, type_y, x, y)
ht.dynamic_size(type_x, type_y, vector)
```

The types are:

| Type | Meaning of the value |
| --- | --- |
| `HT_SIZE_ABSOLUTE` | A fixed size, in logical pixels |
| `HT_SIZE_PERCENT` | A fraction of the parent's size, from `0` to `1` |
| `HT_SIZE_AUTO` | Ignored. The element fits its content |

For example, an element which fills the width of its parent and is 30 pixels tall:

```lua
ht.dynamic_size(ht.HT_SIZE_PERCENT, ht.HT_SIZE_ABSOLUTE, 1, 30)
```

`DynamicSize.new` is an alias of `dynamic_size`.

| Method | Description |
| --- | --- |
| `size:calculate(parent_size)` | Returns the vector this size resolves to inside a parent of `parent_size` |

## Font sizes

A font size is relative to one of the sizes set in the user's [palette](../backend#palette), so text follows the user's preferences.

```lua
ht.font_size(base, multiplier)
```

`multiplier` is optional and defaults to `1`.

| Base | Size |
| --- | --- |
| `HT_FONT_H1` | The palette's `h1_size` |
| `HT_FONT_H2` | The palette's `h2_size` |
| `HT_FONT_H3` | The palette's `h3_size` |
| `HT_FONT_TEXT` | The palette's `font_size` |
| `HT_FONT_SMALL` | The palette's `small_font_size` |
| `HT_FONT_ABSOLUTE` | The multiplier is the size, in points |

For example, `ht.font_size(ht.HT_FONT_TEXT, 1.5)` is one and a half times the regular text size.

`FontSize.new` is an alias of `font_size`.

| Method | Description |
| --- | --- |
| `size:pt_size()` | Returns the resolved size, in points |

## Colors

```lua
ht.color(0xFF1E1E2E)     -- 0xAARRGGBB
ht.color(r, g, b)        -- from 0 to 1, fully opaque
ht.color(r, g, b, a)     -- from 0 to 1
```

`Color.new` is an alias of `color`.

Colors are immutable.
Their channels can be read with `c.r`, `c.g`, `c.b` and `c.a`, which go from `0` to `1`.
Two colors can be compared with `==`.

| Method | Description |
| --- | --- |
| `c:as_hsl()` | Returns a table with `h`, `s` and `l` fields |
| `c:as_oklab()` | Returns a table with `l`, `a` and `b` fields |
| `c:as_rgb()` | Returns a table with `r`, `g` and `b` fields |
| `c:brighten(amount)` | Returns a brighter color |
| `c:darken(amount)` | Returns a darker color |
| `c:get_a()` | Returns the alpha channel, same as `c.a` |
| `c:get_as_hex()` | Returns the color as a `0xAARRGGBB` integer |
| `c:get_b()` | Returns the blue channel, same as `c.b` |
| `c:get_g()` | Returns the green channel, same as `c.g` |
| `c:get_r()` | Returns the red channel, same as `c.r` |
| `c:mix(other, amount)` | Returns a mix of both colors. `0` is `c`, `1` is `other` |
| `c:strip_a()` | Returns the color, fully opaque |

### Color functions

Builder options that take a color, like `color` or `border_color`, also take a function which returns a color.
The function is called again whenever the colors need to be updated, e.g. when the palette changes, or when you call [`refresh_colors()`](../elements#common-methods).

Use functions with [palette](../backend#palette) colors, so your app follows the user's theme:

```lua
:color(function() return backend:get_palette():accent() end)
```

### Gradients

`border_gradient` takes a color, or a table with these fields:

| Field | Description |
| --- | --- |
| `colors` | A non-empty array of colors |
| `angle` | The angle of the gradient, in radians. Optional, defaults to `0` |

```lua
:border_gradient({ colors = { ht.color(0xFF33CCFF), ht.color(0xFF00FF99) }, angle = math.pi / 4 })
```

Like colors, it also takes a function which returns either of those.

## Corner radii

`rounding` takes an integer, which rounds every corner the same, or a table with some of these integer fields:

- `top_left`
- `top_right`
- `bottom_right`
- `bottom_left`

Corners you leave out aren't rounded.

```lua
:rounding({ top_left = 10, top_right = 10 })
```

## Animations

Animations are plain tables.
These functions create them:

| Function | Description |
| --- | --- |
| `ht.no_animation()` | Changes happen instantly |
| `ht.bezier_animation(duration_ms, control1, control2)` | A curve over a fixed time. `control1` and `control2` are the curve's control points, and are optional together. They default to `{0.23, 1}` and `{0.32, 1}` |
| `ht.spring_animation(stiffness, damping, mass, value_epsilon, velocity_epsilon)` | A spring simulation. Can also be called without arguments for the defaults, or with a table with some of these fields |

`Animation.none`, `Animation.bezier` and `Animation.spring` are aliases of these.

There are also ready spring presets:

| Preset | Description |
| --- | --- |
| `Animation.slow` | A slow, soft spring |
| `Animation.medium` | The default spring, same as `spring_animation()` |
| `Animation.fast` | A quicker spring |
| `Animation.snappy` | The quickest spring |
| `Animation.bouncy` | A spring which overshoots a bit |

Presets can't be changed, but you can make a spring from one, then change the copy:

```lua
local spring = ht.spring_animation(ht.Animation.fast)
spring.damping = spring.damping * 2
```

Animations are used by the `animate_*` element methods, see [Animations](../elements#animations).

## Constants

Constants are integers on the module, e.g. `ht.HT_LAYER_TOP`.
The ones marked as flags can be combined with `|`.

### Sizes and text

| Group | Constants |
| --- | --- |
| [Size types](#dynamic-sizes) | `HT_SIZE_ABSOLUTE`, `HT_SIZE_PERCENT`, `HT_SIZE_AUTO` |
| [Font size bases](#font-sizes) | `HT_FONT_H1`, `HT_FONT_H2`, `HT_FONT_H3`, `HT_FONT_TEXT`, `HT_FONT_SMALL`, `HT_FONT_ABSOLUTE` |
| Text alignment | `HT_FONT_ALIGN_LEFT`, `HT_FONT_ALIGN_CENTER`, `HT_FONT_ALIGN_RIGHT` |

### Layout

| Group | Constants |
| --- | --- |
| [Position modes](../layout#positioning) | `HT_POSITION_ABSOLUTE`, `HT_POSITION_AUTO` |
| [Position flags](../layout#positioning) (flags) | `HT_POSITION_FLAG_LEFT`, `HT_POSITION_FLAG_RIGHT`, `HT_POSITION_FLAG_TOP`, `HT_POSITION_FLAG_BOTTOM`, `HT_POSITION_FLAG_HCENTER`, `HT_POSITION_FLAG_VCENTER`, `HT_POSITION_FLAG_CENTER`, `HT_POSITION_FLAG_ALL` |
| [Layout alignment](../layout#rows-and-columns) | `HT_LAYOUT_ALIGN_START`, `HT_LAYOUT_ALIGN_CENTER`, `HT_LAYOUT_ALIGN_END`, `HT_LAYOUT_ALIGN_STRETCH` |
| [Layout justification](../layout#rows-and-columns) | `HT_LAYOUT_JUSTIFY_START`, `HT_LAYOUT_JUSTIFY_CENTER`, `HT_LAYOUT_JUSTIFY_END`, `HT_LAYOUT_JUSTIFY_SPACE_BETWEEN` |

### Elements

| Group | Constants |
| --- | --- |
| [Checkbox styles](../elements#checkbox) | `HT_CHECKBOX_STYLE_CHECKMARK`, `HT_CHECKBOX_STYLE_RADIO` |
| [Image fit modes](../elements#image) | `IMAGE_FIT_MODE_STRETCH`, `IMAGE_FIT_MODE_COVER`, `IMAGE_FIT_MODE_CONTAIN`, `IMAGE_FIT_MODE_TILE` |
| [Pointer shapes](../elements#input) | `HT_POINTER_ARROW`, `HT_POINTER_POINTER`, `HT_POINTER_TEXT`, `HT_POINTER_RESIZE_NS`, `HT_POINTER_RESIZE_EW`, `HT_POINTER_RESIZE_NESW`, `HT_POINTER_RESIZE_NWSE`, `HT_POINTER_MOVE`, `HT_POINTER_GRAB`, `HT_POINTER_GRABBING`, `HT_POINTER_CROSSHAIR`, `HT_POINTER_NOT_ALLOWED`, `HT_POINTER_WAIT`, `HT_POINTER_PROGRESS` |

### Windows

| Group | Constants |
| --- | --- |
| [Window types](../windows#window-types) | `HT_WINDOW_TOPLEVEL`, `HT_WINDOW_POPUP`, `HT_WINDOW_LAYER`, `HT_WINDOW_LOCK_SURFACE` |
| [Resize edges](../windows#methods) | `HT_RESIZE_EDGE_NONE`, `HT_RESIZE_EDGE_TOP`, `HT_RESIZE_EDGE_BOTTOM`, `HT_RESIZE_EDGE_LEFT`, `HT_RESIZE_EDGE_RIGHT`, `HT_RESIZE_EDGE_TOP_LEFT`, `HT_RESIZE_EDGE_TOP_RIGHT`, `HT_RESIZE_EDGE_BOTTOM_LEFT`, `HT_RESIZE_EDGE_BOTTOM_RIGHT` |
| [Layers](../windows#layer-options) | `HT_LAYER_BACKGROUND`, `HT_LAYER_BOTTOM`, `HT_LAYER_TOP`, `HT_LAYER_OVERLAY` |
| [Layer anchors](../windows#layer-options) (flags) | `HT_LAYER_ANCHOR_NONE`, `HT_LAYER_ANCHOR_TOP`, `HT_LAYER_ANCHOR_BOTTOM`, `HT_LAYER_ANCHOR_LEFT`, `HT_LAYER_ANCHOR_RIGHT`, `HT_LAYER_ANCHOR_ALL` |
| [Layer keyboard modes](../windows#layer-options) | `HT_LAYER_KEYBOARD_NONE`, `HT_LAYER_KEYBOARD_EXCLUSIVE`, `HT_LAYER_KEYBOARD_ON_DEMAND` |

### Input

| Group | Constants |
| --- | --- |
| Mouse buttons | `MOUSE_BUTTON_UNKNOWN`, `MOUSE_BUTTON_LEFT`, `MOUSE_BUTTON_RIGHT`, `MOUSE_BUTTON_MIDDLE`, `MOUSE_BUTTON_BACK`, `MOUSE_BUTTON_FORWARD` |
| Scroll axes | `AXIS_AXIS_HORIZONTAL`, `AXIS_AXIS_VERTICAL` |
| Scroll sources | `AXIS_SOURCE_UNKNOWN`, `AXIS_SOURCE_WHEEL`, `AXIS_SOURCE_FINGER`, `AXIS_SOURCE_CONTINUOUS`, `AXIS_SOURCE_WHEEL_TILT` |
| Modifiers (flags) | `HT_MODIFIER_SHIFT`, `HT_MODIFIER_CAPS`, `HT_MODIFIER_CTRL`, `HT_MODIFIER_ALT`, `HT_MODIFIER_MOD2`, `HT_MODIFIER_MOD3`, `HT_MODIFIER_META`, `HT_MODIFIER_MOD5`, `HT_MODIFIER_CTRL_SHIFT` |

Modifier masks, like the ones in mouse and keyboard events, are checked with `&`:

```lua
if mod_mask & ht.HT_MODIFIER_CTRL ~= 0 then
    -- ctrl is held
end
```

### Backend

| Group | Constants |
| --- | --- |
| [Log levels](../backend#logging) | `HT_LOG_TRACE`, `HT_LOG_DEBUG`, `HT_LOG_WARNING`, `HT_LOG_ERROR`, `HT_LOG_CRITICAL` |
| [Session lock errors](../backend#session-lock) | `LOCK_ERROR_PLATFORM_UNINITIALIZED`, `LOCK_ERROR_DENIED` |

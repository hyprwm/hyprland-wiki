---
weight: 20
title: Layout
---

This page describes how hyprtoolkit sizes and positions elements.

## The element tree

Every window has a root element, which you get with `window:root()`.
Elements are added to it, and to each other, with `add_child`, making a tree.
Each element is laid out inside its parent.

How a child is placed depends on its parent:

- Inside a [row or column](#rows-and-columns), the layout places its children one after another.
- Inside anything else, children are [positioned](#positioning) on their own.

Hidden elements, set with `set_visible(false)`, take up no space.
Use `set_opacity(0)` to hide an element while keeping its space.

## Sizing

Every element has a [dynamic size](../types#dynamic-sizes), set with the builder's `size` option.
Each axis has its own type:

- `HT_SIZE_ABSOLUTE` makes the element a fixed number of logical pixels.
- `HT_SIZE_PERCENT` makes the element a fraction of its parent, from `0` to `1`.
- `HT_SIZE_AUTO` makes the element fit its content, like its children or its text.

```lua
-- fill the parent
ht.dynamic_size(ht.HT_SIZE_PERCENT, ht.HT_SIZE_PERCENT, 1, 1)

-- 200 pixels wide, half of the parent's height
ht.dynamic_size(ht.HT_SIZE_ABSOLUTE, ht.HT_SIZE_PERCENT, 200, 0.5)

-- fit the content
ht.dynamic_size(ht.HT_SIZE_AUTO, ht.HT_SIZE_AUTO, 0, 0)
```

The default size depends on the element.
Rectangles, images, textboxes and lines fill their parent, progress bars fill its width, and everything else fits its content.

> [!NOTE]
> Some elements, like Text, size themselves.
> Leave them `HT_SIZE_AUTO` to avoid confusion.

### Margin

`element:set_margin(px)` adds space between the element's edges and its children, on every side.

### Measuring

`element:measure()` returns the size an element wants to be, without laying anything out.
It works even before the element is in a window.

`element:measure(max_size)` measures it inside a limited space.
An axis of `max_size` that's `0` isn't limited.

`element:size()` returns the size an element got in the last layout.
`element:pos_from_parent()` returns its position inside its parent.

## Rows and columns

`RowLayout` places its children side by side, from left to right.
`ColumnLayout` places them on top of each other, from top to bottom.
They work similarly to CSS's `flex`, but they never wrap.
If the children don't fit, and can't shrink, the ones that overflow disappear.

```lua
local row = ht.RowLayoutBuilder.begin()
    :gap(4)
    :size(ht.dynamic_size(ht.HT_SIZE_PERCENT, ht.HT_SIZE_AUTO, 1, 0))
    :commence()
```

Layouts have three options which control where their children go:

| Option | Description |
| --- | --- |
| `gap` | The space between children, in logical pixels |
| `align` | Where children go across the layout, so vertically in a row and horizontally in a column. Defaults to `HT_LAYOUT_ALIGN_CENTER` |
| `justify` | Where the space that's left along the layout goes. Defaults to `HT_LAYOUT_JUSTIFY_START` |

The alignments are:

| Alignment | Description |
| --- | --- |
| `HT_LAYOUT_ALIGN_START` | At the top of a row, or the left of a column |
| `HT_LAYOUT_ALIGN_CENTER` | In the middle |
| `HT_LAYOUT_ALIGN_END` | At the bottom of a row, or the right of a column |
| `HT_LAYOUT_ALIGN_STRETCH` | As big as the layout |

The justifications are:

| Justification | Description |
| --- | --- |
| `HT_LAYOUT_JUSTIFY_START` | Children are packed at the start, the space is left at the end |
| `HT_LAYOUT_JUSTIFY_CENTER` | Children are packed in the middle |
| `HT_LAYOUT_JUSTIFY_END` | Children are packed at the end |
| `HT_LAYOUT_JUSTIFY_SPACE_BETWEEN` | The space is spread evenly between the children |

### Growing

`element:set_grow(true)` makes a child of a layout take all the space that's left.
`element:set_grow(horizontal, vertical)` sets it per axis.

This is useful to push elements apart.
For example, a title bar with a title on the left and buttons on the right:

```lua
local title = ht.TextBuilder.begin():text("My app"):commence()
title:set_grow(true)

row:add_child(title)
row:add_child(close_button)
```

## Positioning

Children of anything other than a row or a column are placed according to their position mode.

By default, the mode is `HT_POSITION_AUTO`, which places the child in the top left corner of its parent.

With `HT_POSITION_ABSOLUTE`, the child can also be placed with flags and an offset:

```lua
child:set_position_mode(ht.HT_POSITION_ABSOLUTE)
child:set_position_flag(ht.HT_POSITION_FLAG_CENTER, true)
```

| Flag | Description |
| --- | --- |
| `HT_POSITION_FLAG_LEFT` | Against the left edge |
| `HT_POSITION_FLAG_RIGHT` | Against the right edge |
| `HT_POSITION_FLAG_TOP` | Against the top edge |
| `HT_POSITION_FLAG_BOTTOM` | Against the bottom edge |
| `HT_POSITION_FLAG_HCENTER` | Centered horizontally |
| `HT_POSITION_FLAG_VCENTER` | Centered vertically |
| `HT_POSITION_FLAG_CENTER` | Centered on both axes |
| `HT_POSITION_FLAG_ALL` | Every flag, useful to clear them all with `set_position_flag(ht.HT_POSITION_FLAG_ALL, false)` |

`set_position_flag(flag, enabled)` turns one flag on or off, leaving the others alone.

`element:set_absolute_position(offset)` moves the child by `offset` logical pixels, after the flags are applied.
For example, to place a child 20 pixels from the top right corner:

```lua
child:set_position_mode(ht.HT_POSITION_ABSOLUTE)
child:set_position_flag(ht.HT_POSITION_FLAG_RIGHT, true)
child:set_absolute_position(ht.vec2(-20, 20))
```

> [!NOTE]
> Text also uses `HT_POSITION_FLAG_HCENTER` and `HT_POSITION_FLAG_VCENTER` to center its text inside its own box, in any position mode.

## When layout happens

Changes to elements, like new children, sizes or text, are laid out on the next frame.
You don't need to request it.

`element:set_repositioned(fn)` calls `fn` without arguments every time the element is laid out.
Pass `nil` to remove it.

`element:force_reposition()` lays an element out right away, e.g. to read its size before the next frame.

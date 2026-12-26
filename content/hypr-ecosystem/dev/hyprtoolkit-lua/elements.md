---
weight: 30
title: Elements
---

This page lists all elements, their builder options and their methods.

## Creating elements

Each element has a builder, e.g. `ht.ButtonBuilder`.
`begin()` creates a builder, every option returns it, and `commence()` creates the element:

```lua
local button = ht.ButtonBuilder.begin()
    :label("Save")
    :on_main_click(function(button) save() end)
    :commence()

parent:add_child(button)
```

Using an option which an element doesn't have raises an error, e.g. `method 'gap' is not available on ButtonBuilder`.

Options which take a callback also take `nil`, which removes it.
Callbacks of elements get the element as the first argument.

### Rebuilding

`element:rebuild()` returns a builder with the element's current options.
Change what you need, then call `commence()` to apply the changes to the same element:

```lua
button:rebuild()
    :label("Saved")
    :enabled(false)
    :commence()
```

> [!WARNING]
> Nothing changes until you call `commence()`.

Many elements also have methods for common changes, like `set_text` or `set_value`, which are cheaper than a rebuild.

### Comparing elements

Every time hyprtoolkit-lua gives you an element, like in a callback or from `RadioGroup:selected()`, it's a new Lua value.
Two values for the same element aren't equal with `==`.
Keep your own references, or some other state, to tell elements apart.

## Common methods

These methods are available on every element.

### Tree

| Method | Description |
| --- | --- |
| `add_child(child)` | Adds a child at the end |
| `insert_child(child, index)` | Adds a child at a one-based index. A child that's already there is moved. An index past the end adds it at the end |
| `remove_child(child)` | Removes a child |
| `clear_children()` | Removes all children |

### Layout

See [Layout](../layout) for how these work.

| Method | Description |
| --- | --- |
| `force_reposition()` | Lays the element out right away |
| `measure(max_size)` | Returns the size the element wants to be. `max_size` is optional, an axis of it that's `0` isn't limited |
| `pos_from_parent()` | Returns the element's position in its parent, as of the last layout |
| `set_absolute_position(offset)` | Moves the element by `offset`, in `HT_POSITION_ABSOLUTE` mode |
| `set_grow(grow)` | Makes the element take the space that's left in a row or column |
| `set_grow(horizontal, vertical)` | Same as above, per axis |
| `set_margin(px)` | Sets the space between the element's edges and its children |
| `set_position_flag(flag, enabled)` | Turns a position flag on or off |
| `set_position_mode(mode)` | Sets the position mode, `HT_POSITION_AUTO` or `HT_POSITION_ABSOLUTE` |
| `set_repositioned(fn)` | Calls `fn()` every time the element is laid out |
| `size()` | Returns the element's size, as of the last layout |

### Visibility

| Method | Description |
| --- | --- |
| `refresh_colors()` | Calls the [color functions](../types#color-functions) of the element and its children again, without a rebuild |
| `set_grouped(grouped)` | Draws the element's children right after it, so nothing else ends up between them. Most interactive elements are grouped already |
| `set_opacity(opacity)` | Sets the opacity, from `0` to `1`. The element keeps its space |
| `set_visible(visible)` | Shows or hides the element. Hidden elements, and their children, take up no space, aren't drawn and get no input |
| `visible()` | Returns whether the element is visible |

### Input

Elements don't get mouse or touch input until you turn it on with `set_receives_mouse(true)` or `set_receives_touch(true)`.
Interactive elements, like buttons, already have it on.

| Method | Description |
| --- | --- |
| `set_mouse_axis(fn)` | Calls `fn(axis, delta, value120, source)` on scroll, see [below](#scrolling) |
| `set_mouse_button(fn)` | Calls `fn(button, down, pos, mod_mask, click_count)` on mouse button presses and releases, see [below](#mouse-buttons) |
| `set_mouse_enter(fn)` | Calls `fn(pos)` when the mouse enters the element |
| `set_mouse_leave(fn)` | Calls `fn()` when the mouse leaves the element |
| `set_mouse_move(fn)` | Calls `fn(pos)` when the mouse moves over the element |
| `set_pointer_shape(shape)` | Sets the cursor shown over the element, e.g. `HT_POINTER_POINTER`. `nil` goes back to the element's own |
| `set_receives_mouse(receives)` | Turns mouse input on or off |
| `set_receives_touch(receives)` | Turns touch input on or off |
| `set_tooltip(text)` | Shows a tooltip when the mouse rests on the element. An empty string removes it |
| `set_touch_cancel(fn)` | Calls `fn(event)` when a touch is cancelled |
| `set_touch_down(fn)` | Calls `fn(event)` when a finger touches the element |
| `set_touch_motion(fn)` | Calls `fn(event)` when a finger moves |
| `set_touch_up(fn)` | Calls `fn(event)` when a finger is lifted |

Pass `nil` instead of a function to remove a callback.
Positions are vectors, relative to the element's top left corner.

#### Mouse buttons

| Argument | Description |
| --- | --- |
| `button` | One of the `MOUSE_BUTTON_*` [constants](../types#input) |
| `down` | `true` on press, `false` on release |
| `pos` | Where the mouse is |
| `mod_mask` | The [modifiers](../types#input) held |
| `click_count` | `1` for a click, `2` for a double click, `3` for a triple click, and so on |

You can leave out the arguments you don't need:

```lua
area:set_receives_mouse(true)
area:set_mouse_button(function(button, down)
    if down and button == ht.MOUSE_BUTTON_LEFT then
        print("clicked")
    end
end)
```

#### Scrolling

| Argument | Description |
| --- | --- |
| `axis` | `AXIS_AXIS_VERTICAL` or `AXIS_AXIS_HORIZONTAL` |
| `delta` | How far it scrolled |
| `value120` | Wheel steps, `120` per notch. `0` if not known |
| `source` | One of the `AXIS_SOURCE_*` [constants](../types#input) |

#### Touch events

Touch callbacks get a table with these fields:

| Field | Description |
| --- | --- |
| `id` | The touch point, to tell fingers apart |
| `pos` | Where the finger is |
| `time_ms` | A timestamp, in milliseconds |

### Animations

Animations make changes smooth, instead of instant.
Each method sets an [animation](../types#animations) which is used for all future changes of that property, until you set another.

| Method | Description |
| --- | --- |
| `animate_geometry(animation)` | Animates changes of the element's position and size |
| `animate_opacity(animation)` | Animates changes of the element's opacity |

Text and Rectangle can also animate their colors, see their sections below.

```lua
card:animate_opacity(ht.Animation.fast)
card:set_opacity(0) -- fades out
```

> [!NOTE]
> Geometry animations are only visual.
> Layout and input use the final position right away.

## Text

Shows text.
Fits its content by default.

| Option | Argument | Description |
| --- | --- | --- |
| `a` | number | The opacity, from `0` to `1` |
| `align` | integer | The alignment of the lines: `HT_FONT_ALIGN_LEFT`, `HT_FONT_ALIGN_CENTER` or `HT_FONT_ALIGN_RIGHT` |
| `async` | boolean | Renders the text in the background. Until it's done, an older rendering may be shown |
| `callback` | function | Calls `fn()` every time the text finishes rendering |
| `clamp_size` | vector | The largest the text can be, in logical pixels. An axis that's `0` isn't limited |
| `color` | [color](../types#colors) or function | The color of the text |
| `font_family` | string | The font. Defaults to the palette's `font_family` |
| `font_size` | [font size](../types#font-sizes) | The size of the text |
| `interactable` | boolean | Whether the text gets mouse input. On by default if the text has links |
| `markup` | boolean | Whether the text is [Pango markup](https://docs.gtk.org/Pango/pango_markup.html). On by default |
| `no_ellipsize` | boolean | Wraps text that doesn't fit, instead of cutting it off with "…" |
| `size` | [dynamic size](../types#dynamic-sizes) | The size of the element |
| `text` | string | The text |

| Method | Description |
| --- | --- |
| `animate_color(animation)` | Animates color changes |
| `set_text(text)` | Changes the text |

> [!WARNING]
> Markup is on by default.
> Escape text you don't control, like file names or window titles, with [`Markup.escape`](../backend#markup), or turn markup off.

## Rectangle

A rectangle, with optional rounding and border.
Useful for backgrounds and cards.
Fills its parent by default.

| Option | Argument | Description |
| --- | --- | --- |
| `border_color` | [color](../types#colors) or function | The border color |
| `border_gradient` | [gradient](../types#gradients) or function | A border gradient, instead of a single color |
| `border_thickness` | integer | The border thickness, in logical pixels |
| `color` | [color](../types#colors) or function | The fill color |
| `rounding` | integer or [table](../types#corner-radii) | The corner radius, in logical pixels |
| `size` | [dynamic size](../types#dynamic-sizes) | The size of the element |

| Method | Description |
| --- | --- |
| `animate_border_color(animation)` | Animates border color changes |
| `animate_color(animation)` | Animates fill color changes |

## Button

A clickable button with a label.
Fits its content by default.

| Option | Argument | Description |
| --- | --- | --- |
| `accent` | boolean | Colors the button with the palette's accent color, e.g. for the main action of a dialog |
| `align_text` | integer | The alignment of the label: `HT_FONT_ALIGN_LEFT`, `HT_FONT_ALIGN_CENTER` or `HT_FONT_ALIGN_RIGHT` |
| `ellipsize` | boolean | Cuts the label off with "…" when it doesn't fit. Only works when the button's width is limited |
| `enabled` | boolean | Whether the button can be clicked |
| `font_family` | string | The font of the label |
| `font_size` | [font size](../types#font-sizes) | The size of the label |
| `icon` | [icon](../backend#system-icons) | Shown instead of the label, if the icon theme has it. As big as the font |
| `label` | string | The label |
| `markup` | boolean | Whether the label is Pango markup. On by default |
| `no_bg` | boolean | Hides the background |
| `no_border` | boolean | Hides the border |
| `on_main_click` | function | Calls `fn(button)` on a left click |
| `on_right_click` | function | Calls `fn(button)` on a right click |
| `size` | [dynamic size](../types#dynamic-sizes) | The size of the element |

| Method | Description |
| --- | --- |
| `set_enabled(enabled)` | Changes whether the button can be clicked |
| `set_label(label)` | Changes the label |

## Textbox

A text field.
Fills its parent by default.

| Option | Argument | Description |
| --- | --- | --- |
| `default_text` | string | The text it starts with |
| `eye_icon` | boolean | Shows a button to reveal the text of a password field |
| `font_size` | [font size](../types#font-sizes) | The size of the text and the placeholder |
| `multiline` | boolean | Allows more than one line |
| `on_focus_changed` | function | Calls `fn(textbox, focused)` when the textbox gets or loses keyboard focus |
| `on_submit` | function | Calls `fn(textbox, text)` when Enter is pressed in a single-line textbox |
| `on_text_edited` | function | Calls `fn(textbox, text)` when the user changes the text |
| `password` | boolean | Hides the text |
| `placeholder` | string | Shown while the textbox is empty |
| `size` | [dynamic size](../types#dynamic-sizes) | The size of the element |

| Method | Description |
| --- | --- |
| `current_text()` | Returns the text |
| `cursor_pos()` | Returns the cursor position |
| `erase_backwards()` | Like pressing backspace. Doesn't call `on_text_edited` |
| `focus(focused)` | Gives the textbox keyboard focus, or takes it away with `false`. `focused` is optional and defaults to `true` |
| `insert_text(text)` | Like typing `text`, at the cursor or over the selection. Doesn't call `on_text_edited` |
| `select_all()` | Selects all text |
| `selection()` | Returns the start and end of the selection, or `-1, -1` if nothing is selected |
| `set_password(password)` | Changes whether the text is hidden |
| `set_selection(start, end)` | Selects text, and moves the cursor to the end. An empty selection only moves the cursor |
| `set_text(text)` | Replaces the text |

> [!NOTE]
> Cursor and selection positions are zero-based byte offsets into the UTF-8 text, not characters.

## Checkbox

A checkbox with an optional label.
Fits its content by default.

| Option | Argument | Description |
| --- | --- | --- |
| `label` | string | The label |
| `markup` | boolean | Whether the label is Pango markup. On by default |
| `on_toggled` | function | Calls `fn(checkbox, checked)` when the user toggles it |
| `size` | [dynamic size](../types#dynamic-sizes) | The size of the element |
| `style` | integer | `HT_CHECKBOX_STYLE_CHECKMARK` for a checkbox, or `HT_CHECKBOX_STYLE_RADIO` for a radio button |
| `toggled` | boolean | Whether it starts checked |

| Method | Description |
| --- | --- |
| `set_state(checked)` | Checks or unchecks it |
| `state()` | Returns whether it's checked |

### Radio groups

A radio group makes sure only one of its checkboxes is checked at a time.
It doesn't lay anything out, so add the checkboxes to your layout yourself.

```lua
local group = ht.RadioGroup.create()

for _, name in ipairs({ "Small", "Medium", "Large" }) do
    local radio = ht.CheckboxBuilder.begin()
        :label(name)
        :style(ht.HT_CHECKBOX_STYLE_RADIO)
        :commence()

    group:add(radio)
    column:add_child(radio)
end
```

| Function or method | Description |
| --- | --- |
| `RadioGroup.create()` | Creates a radio group |
| `group:add(checkbox)` | Adds a checkbox to the group |
| `group:on_selected(fn)` | Calls `fn(checkbox)` when the selection changes. `nil` removes it |
| `group:selected()` | Returns the checked checkbox, or `nil` |
| `group:set_selected(checkbox)` | Checks a checkbox. `nil` unchecks all |

## Slider

A slider to pick a number from a range.
Fits its content by default.

| Option | Argument | Description |
| --- | --- | --- |
| `max` | number | The largest value |
| `min` | number | The smallest value |
| `on_changed` | function | Calls `fn(slider, value)` while the user changes the value |
| `on_released` | function | Calls `fn(slider, value)` when the user is done dragging |
| `size` | [dynamic size](../types#dynamic-sizes) | The size of the element |
| `snap_int` | boolean | Only allows whole numbers |
| `val` | number | The value it starts with |

| Method | Description |
| --- | --- |
| `set_value(value)` | Changes the value. Doesn't call `on_changed` |
| `sliding()` | Returns whether the user is dragging it |
| `value()` | Returns the value |

## Spinbox

Picks one of a list of items with previous and next buttons.
Fits its content by default.

| Option | Argument | Description |
| --- | --- | --- |
| `current_item` | integer | The one-based index of the item it starts on |
| `fill` | boolean | Stretches it to the width of its parent |
| `items` | array of strings | The items |
| `label` | string | The label |
| `markup` | boolean | Whether the label and items are Pango markup. On by default |
| `on_changed` | function | Calls `fn(spinbox, index)` when the user picks an item. `index` is one-based |
| `size` | [dynamic size](../types#dynamic-sizes) | The size of the element |

| Method | Description |
| --- | --- |
| `current()` | Returns the one-based index of the current item, or `nil` |
| `set_current(index)` | Changes the current item, by one-based index |

## Combobox

Picks one of a list of items from a dropdown.
Fits its content by default.

| Option | Argument | Description |
| --- | --- | --- |
| `current_item` | integer | The one-based index of the item it starts on |
| `items` | array of strings | The items |
| `markup` | boolean | Whether the items are Pango markup. On by default |
| `on_changed` | function | Calls `fn(combobox, index)` when the user picks an item. `index` is one-based |
| `size` | [dynamic size](../types#dynamic-sizes) | The size of the element |

| Method | Description |
| --- | --- |
| `current()` | Returns the one-based index of the current item, or `nil` |
| `set_current(index)` | Changes the current item, by one-based index |

## ProgressBar

Shows progress.
Fills the width of its parent and is 16 pixels tall by default.

| Option | Argument | Description |
| --- | --- | --- |
| `indeterminate` | boolean | Shows a looping pulse instead of the value, for when progress isn't known |
| `size` | [dynamic size](../types#dynamic-sizes) | The size of the element |
| `value` | number | The progress, from `0` to `1`. Ignored when `indeterminate` is on |

| Method | Description |
| --- | --- |
| `set_value(value)` | Changes the progress |
| `value()` | Returns the progress |

## ScrollArea

Makes its children scrollable when they don't fit.
Fits its content by default, so give it a size.

| Option | Argument | Description |
| --- | --- | --- |
| `block_user_scroll` | boolean | Stops the user from scrolling. `set_scroll` still works |
| `on_scrolled` | function | Calls `fn(scroll_area, scroll)` when the scroll changes, whether the user, `set_scroll` or a layout did it |
| `scroll_x` | boolean | Allows scrolling horizontally. Off by default |
| `scroll_y` | boolean | Allows scrolling vertically. Off by default |
| `show_scrollbar` | boolean | Shows scrollbars. Off by default |
| `size` | [dynamic size](../types#dynamic-sizes) | The size of the element |

| Method | Description |
| --- | --- |
| `ensure_visible(target)` | Scrolls just enough to show `target`, an element in the scroll area or a [box](../types#boxes) in content coordinates. Done on the next layout, so it works on new elements too |
| `get_current_scroll()` | Returns the scroll position, as a vector |
| `get_max_scroll()` | Returns the largest scroll position, as of the last layout |
| `set_scroll(scroll)` | Scrolls to a position |

```lua
local list = ht.ScrollAreaBuilder.begin()
    :scroll_y(true)
    :show_scrollbar(true)
    :size(ht.dynamic_size(ht.HT_SIZE_PERCENT, ht.HT_SIZE_ABSOLUTE, 1, 300))
    :commence()

local column = ht.ColumnLayoutBuilder.begin():commence()
list:add_child(column)
```

## Image

Shows an image from a file, from memory or from the icon theme.
Fills its parent by default.

| Option | Argument | Description |
| --- | --- | --- |
| `a` | number | The opacity, from `0` to `1` |
| `animate` | boolean | Plays animated images, or shows their first frame. On by default |
| `data` | string | The contents of an image file, e.g. from `io.open(path, "rb"):read("a")` |
| `fit_mode` | integer | How the image fits the element, see below. Defaults to `IMAGE_FIT_MODE_STRETCH` |
| `icon` | [icon](../backend#system-icons) | An icon from the icon theme |
| `on_loaded` | function | Calls `fn(image, event)` after the image loaded or failed to load, see below |
| `path` | string | The path to an image file |
| `rounding` | integer or [table](../types#corner-radii) | The corner radius, in logical pixels |
| `size` | [dynamic size](../types#dynamic-sizes) | The size of the element |
| `sync` | boolean | Loads the image right away, instead of in the background |

The fit modes are:

| Fit mode | Description |
| --- | --- |
| `IMAGE_FIT_MODE_STRETCH` | Stretches the image to the element |
| `IMAGE_FIT_MODE_COVER` | Scales the image to cover the element, cutting off what doesn't fit |
| `IMAGE_FIT_MODE_CONTAIN` | Scales the image to fit inside the element |
| `IMAGE_FIT_MODE_TILE` | Repeats the image |

`on_loaded` is called again for every reload, e.g. for a new source, or an SVG rendered at a new size.
Its `event` is a table with these fields:

| Field | Description |
| --- | --- |
| `success` | Whether the image loaded |
| `pixel_size` | The size of what was loaded, as a vector. Not set if it failed |

## Line

Draws a line through a list of points.
Fills its parent by default.

| Option | Argument | Description |
| --- | --- | --- |
| `color` | [color](../types#colors) or function | The color of the line |
| `points` | array of vectors | The points, from `{0, 0}` (top left) to `{1, 1}` (bottom right) of the element |
| `size` | [dynamic size](../types#dynamic-sizes) | The size of the element |
| `thick` | integer | The thickness, in logical pixels |

```lua
local diagonal = ht.LineBuilder.begin()
    :points({ ht.vec2(0, 0), ht.vec2(1, 1) })
    :thick(2)
    :color(ht.color(0xFFFFFFFF))
    :commence()
```

## Null

An invisible element.
Useful as a container to group or position children, or as an area for [input](#input).
Fits its content by default.

| Option | Argument | Description |
| --- | --- | --- |
| `size` | [dynamic size](../types#dynamic-sizes) | The size of the element |

## RowLayout and ColumnLayout

Lay their children out side by side, or on top of each other.
See [Rows and columns](../layout#rows-and-columns) for details.
Fit their content by default.

| Option | Argument | Description |
| --- | --- | --- |
| `align` | integer | Where children go across the layout, one of the `HT_LAYOUT_ALIGN_*` constants. Defaults to `HT_LAYOUT_ALIGN_CENTER` |
| `gap` | integer | The space between children, in logical pixels |
| `justify` | integer | Where the space that's left goes, one of the `HT_LAYOUT_JUSTIFY_*` constants. Defaults to `HT_LAYOUT_JUSTIFY_START` |
| `size` | [dynamic size](../types#dynamic-sizes) | The size of the element |

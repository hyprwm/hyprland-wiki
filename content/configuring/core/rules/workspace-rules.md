---
weight: 20
title: Workspace Rules
---

You can set workspace rules to achieve workspace-specific behaviors.
For instance, you can define a workspace where all windows are drawn without borders or gaps.

Some layouts have their own specific rules, which can be found on the corresponding layout page.
See [Layouts](../../../layouts).

## Syntax

```lua
hl.workspace_rule({
    workspace = workspace_selector,
    rule1 = some_value,
    rule2 = other_value,
})
```

## Rules

<!-- SORT: monitor and default are together because it is easier to understand like that -->
| Rule | Description | Type | Limits |
| --- | --- | --- | --- |
| animation | The animation style to use for this workspace | string | |
| border_size | Set the border size around windows | int | |
| decorate | Whether to draw window decorations or not | bool | |
| default_name | A default name for the workspace | string | |
| float_gaps | Set the gaps for floating windows | css_gaps | |
| gaps_in | Set the gaps between windows | css_gaps | |
| gaps_out | Set the gaps between windows and monitor edges | css_gaps | |
| layout | The layout to use for this workspace | string | |
| layout_opts | A table of layout-specific options for this workspace. Keys and values depend on the layout | table | |
| monitor | Binds a workspace to a monitor. See [syntax](#syntax) and [Monitors](../../monitors) | string | |
| default | Whether this workspace should be the default workspace for the given monitor | bool | |
| no_border | Whether to disable borders | bool | |
| no_rounding | Whether to disable rounded windows | bool | |
| no_shadow | Whether to disable shadows | bool | |
| persistent | Keep this workspace alive even if empty and inactive | bool | |
| single_window_aspect_ratio | Overrides `layout:single_window_aspect_ratio` for this workspace. A value of `0 0` disables it here even when the global option is set | vec2 | |
| single_window_aspect_ratio_tolerance | Overrides `layout:single_window_aspect_ratio_tolerance` for this workspace | float | [0.0 - 1.0] |

{{% details title="Examples" closed="true" %}}

```lua
hl.workspace_rule({ workspace = "3", no_rounding = true, decorate = false })
hl.workspace_rule({ workspace = "name:coding", no_rounding = true, decorate = false, gaps_in = 0, gaps_out = 0, no_border = true, monitor = "DP-1" })
hl.workspace_rule({ workspace = "8", border_size = 8 })
hl.workspace_rule({ workspace = "name:Hello", monitor = "DP-1", default = true })
hl.workspace_rule({ workspace = "name:gaming", monitor = "desc:Chimei Innolux Corporation 0x150C", default = true })
hl.workspace_rule({ workspace = "15", animation = "slidevert", default_name = "slider" })
```

{{% /details %}}

### Per-workspace layouts

Use workspace rules to set per-workspace layouts:

```lua
hl.workspace_rule({ workspace = "2", layout = "scrolling" })
hl.workspace_rule({ workspace = "3", layout = "dwindle" })
```

### Per-workspace single-window aspect ratio

Use `single_window_aspect_ratio` to override the global `layout:single_window_aspect_ratio` on a workspace:

```lua
hl.workspace_rule({ workspace = "3", single_window_aspect_ratio = "1 1" })
```

A value of `0 0` disables the ratio on that workspace even when the global option is set.
The tolerance can be overridden on the workspace the same way with `single_window_aspect_ratio_tolerance`.
Workspaces without either rule follow the global option.

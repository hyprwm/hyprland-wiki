---
weight: 40
title: Tearing
---

Allowing tearing lets fullscreen applications (usually games) show new frames immediately instead of waiting for the display's next refresh. This can slightly reduce latency, not by much, but is also not worth the torn image. Variable Refresh Rate (VRR) and a framerate within the display's range, gives you practically the same low latency without tearing, making tearing unnecessary.

## Enabling tearing

> [!WARNING]
> It's a common myth that tearing makes a big difference to input latency in games. In practice, the difference is negligible. If you want the lowest possible latency without tearing, use Variable Refresh Rate (VRR) instead and leave tearing disabled. Optionally, also enable direct scanout.
>
> If you experience graphical issues, you may be out of luck.
> Tearing support is experimental and not recomended.
> See the likely culprits below.

To enable tearing:

- Set `general.allow_tearing` to `true`.
  This is a "master toggle".
- Add an `immediate` windowrule effect to your application of choice.
  This makes sure that Hyprland will tear it.

> [!NOTE]
> Tearing will only be in effect when the application is in fullscreen and the only thing visible on the screen.
> Check the `tearingBlockedBy` field from `hyprctl monitors` for details.

Example snippet:

```lua
hl.config({
  general = {
    allow_tearing = true
  }
})

hl.window_rule({
  match = { class = "cs2" }, immediate = true
})
```

## Common issues

### No tearing at all

Make sure your window rules are matching and you have the master toggle enabled.

Also make sure nothing except for your game is showing on your monitor.
No notifications, overlays, lock screens, bars, other windows, etc.
(Having these elements on a different monitor is fine.)

### Apps that should tear, freeze

Almost definitely means your GPU driver does not support tearing.

Please _do not_ report issues if this is the culprit.

### Graphical artifacts (random colorful pixels, etc.)

Likely issue with your graphics driver.

Please _do not_ report issues if this is the culprit.
Unfortunately, it's most likely your GPU driver's fault.

---
weight: 40
title: Color management and HDR
aliases:
    - /configuring/core/monitors/colors/
---

Many modern monitors and TVs stretch sRGB content across their wider color gamut.
This can look more vibrant, but it makes colors oversaturated, which is most noticeable on skin tones.
Hyprland provides an assortment of color management (CM) options for accurate color reproduction.

This page will help you configure Hyprland for accurate colors in SDR, as well as setting up HDR.

> [!NOTE]
> Accurate colors will look less vibrant than what your monitor shows by default.
> This is expected, and not a bug!

## Accurate colors in SDR

Accurate colors in SDR means clamping sRGB content to the sRGB gamut, instead of letting it stretch across your display's entire range of colors.
Either Hyprland or your monitor can do this clamping, and both have their own downsides.

| Clamped by | `cm` | Monitor color profile |
| --- | --- | --- |
| Your monitor | `srgb` | sRGB |
| Hyprland | `edid` | Native / wide gamut |

If you play games with [direct scanout](#direct-scanout-with-color-management) enabled, clamping with your monitor is the better choice, as your colors will stay the same in fullscreen.

Don't combine `edid` with your monitor's sRGB mode.
The colors get clamped twice, and will look dull.

### Clamping with your monitor

Set `cm` to `srgb`, and select the sRGB color profile in your monitor's on-screen display (OSD).

```lua
hl.monitor({ output = "DP-1", cm = "srgb" })
```

Many modern monitors, especially gaming or prosumer ones, provide a factory-calibrated sRGB mode, which will usually produce the most accurate colors.
Check the box your monitor arrived in, as many brands include a printout showing the sRGB calibration of your specific unit.

The downsides are:

- Many monitors lock other OSD settings in their sRGB mode
- If your monitor doesn't have an sRGB mode, this will not work for you, use `edid` or an [ICC profile](#icc-profiles) instead

### Clamping with Hyprland

Set `cm` to `edid`, and select the native or wide gamut color profile in your monitor's OSD.

```lua
hl.monitor({ output = "DP-1", cm = "edid" })
```

Hyprland will use the primaries from your display's EDID to clamp your colors.
This is similar to "Auto Color Management (ACM)" in Windows 11, and the "Built-in" color profile in KWin.

The downsides are:

- Your monitor's EDID has to provide correct primaries.
  Some monitors provide completely incorrect ones, or a basic set that is "close enough", but not calibrated for your specific unit
- Colors can become oversaturated again in fullscreen, see [Direct scanout with color management](#direct-scanout-with-color-management)

### Wide color gamut in SDR

> [!WARNING]
> Some monitors only support wide color gamut in HDR, even if their EDID lists support for it.
> Hyprland has no way to detect this.

Some monitors and TVs support a third option, which is wide color gamut (WCG) / BT2020 in SDR.
For this, set `cm` to `wide`.

If your monitor doesn't support WCG in SDR, `wide` will look very desaturated compared to the options above.
If this is the case for you, don't use `wide`, and stick with one of the other options instead.

## Direct scanout with color management

Direct scanout (DS) sends a fullscreen app's image straight to your monitor, skipping Hyprland's rendering.
By default, this also skips all CM done by Hyprland in SDR.
If you enabled `render.direct_scanout` and use `edid`, you will see a noticeable (and incorrect) increase in saturation when an app enters DS.

To avoid this, you can either:

- Use [your monitor's sRGB mode](#clamping-with-your-monitor), so that Hyprland has nothing to convert
- Disable DS
- Set `render.non_shader_cm` to `2`.
  This makes your GPU's display hardware convert the colors in DS.
  They will be closer, but likely still not fully correct

Proper CM in DS needs [DRM Color Pipeline support](https://github.com/hyprwm/Hyprland/discussions/16942), which Hyprland doesn't have yet.

## CM presets

`srgb`, `edid` and `wide` are explained above.
Using the other presets is not recommended unless you know what you're doing!

| Preset | Description |
| --- | --- |
| `srgb` | sRGB primaries (default) |
| `edid` | Primaries from the EDID, `srgb` if it has none |
| `auto` | Same as `edid` |
| `wide` | BT2020 primaries |
| `dcip3` | DCI-P3 primaries |
| `dp3` | Display P3 (Apple P3) primaries |
| `adobe` | Adobe RGB primaries |
| `hdr` | BT2020 primaries and PQ transfer function, see [HDR](#hdr) |

## ICC profiles

> [!WARNING]
> ICC profiles are fundamentally incompatible with HDR gaming.
> Funky stuff may happen.

If you have an ICC profile for your monitor, you can load it with the `icc` option.
The path must be absolute.

```lua
hl.monitor({ output = "DP-1", icc = "/path/to/icc.icm" })
```

For the best results, use a profile measured on your own unit, with the same OSD color profile that you use day to day.

Please note:

- `icc` overrides `cm`, and turns off auto HDR for that monitor
- `sdr_eotf` has no effect with an ICC profile, SDR apps follow `render.cm_sdr_eotf` instead

## Gamma curve

Hyprland uses gamma 2.2 for SDR by default (`render.cm_sdr_eotf`), just like KWin and wlroots.
Most monitors follow a gamma 2.2 curve, even in their sRGB mode, so don't change this unless you're very sure you know what you're doing!

If your monitor really does follow the piecewise sRGB curve instead, set `sdr_eotf` to `srgb` in your monitor config.
If you're using the wrong curve, expect shadows to be too dark or too bright.

## 10 bit support

> [!WARNING]
> Some monitors may state they have 10 bit support, but in reality they emulate it with 8 bit + [FRC](https://wikipedia.org/wiki/Frame_rate_control).
> Be aware that this may cause serious eye strain.
> If that's the case for your model, please leave `bitdepth` at `8`!

If your monitor supports 10 bit, it's recommended to always enable it, especially with `wide` and HDR.
It helps to reduce banding, which is most visible in darker colors.

```lua
hl.monitor({ output = "DP-1", bitdepth = 10 })
```

There are two quirks with 10 bit:

- Colors registered in Hyprland (e.g. the border color) do _not_ support 10 bit
- Many applications do _not_ support 10 bit screen capture, so Hyprland captures in 8 bit by default (`misc.screencopy_force_8b`)

These don't really have much effect though, so feel free to use bitdepth 10 as you please.

## HDR

> [!NOTE]
> Many monitors advertise HDR support, but can only accept an HDR signal, not display it well.
> For good HDR, you need high contrast (OLED or Mini-LED), high peak brightness and a wide color gamut.
> Check reviews of your monitor, such as those from [RTINGS](https://www.rtings.com/monitor) or [Monitors Unboxed](https://www.youtube.com/@monitorsunboxed).
> If yours falls short, HDR will likely look worse than SDR. Simply keep HDR disabled.

Auto HDR is enabled by default.
If everything is configured correctly, your monitor will switch into HDR when the fullscreen content is HDR.
If you don't like this behavior, set `render.cm_auto_hdr` to `0`, so that your monitor stays in SDR.

You can also set `cm` to `hdr` to use HDR all the time.
We don't really recommend this, as it causes unnecessary complications with displaying SDR content, but it may work well for some.

### SDR content in HDR

To configure how SDR content looks within HDR, set `sdr_min_luminance` and `sdr_max_luminance`.
They have no effect while your monitor is in SDR.

```lua
hl.monitor({
    output = "DP-1",
    sdr_min_luminance = 0.005,
    sdr_max_luminance = 203,
})
```

- `sdr_min_luminance` is the black level, `0.2` by default.
  If you're using an OLED monitor, we recommend `0.005`, so that SDR black gets very close to true black
- `sdr_max_luminance` is the brightness of white, `80` by default.
  This is likely too low for many people.
  A value of `203` should bring SDR and HDR content closer together, and we don't recommend going much higher than this

It is NOT recommended to touch `sdrbrightness` and `sdrsaturation` from their default `1.0`.
They are applied on top of the correct conversion, and make it less accurate.

### HDR in games

Valve's Proton doesn't support native Wayland, which is needed for HDR in Hyprland without `gamescope`.
Use [Proton-GE](https://github.com/GloriousEggroll/proton-ge-custom) or [Proton-CachyOS](https://github.com/CachyOS/proton-cachyos) instead, and set these launch options in Steam:

```plain
# Proton-GE
PROTON_ENABLE_WAYLAND=1 PROTON_FORCE_HDR=1 %command%

# Proton-CachyOS
PROTON_ENABLE_WAYLAND=1 DXVK_HDR=1 %command%
```

Then, enable HDR in the game's own settings.

The HDR variables are needed for auto HDR.
Your monitor is still in SDR when the game starts, so without them the game won't offer HDR, and Hyprland will never switch to it.

For more details and other options, see the READMEs of [Proton-GE](https://github.com/GloriousEggroll/proton-ge-custom#enable-hdr) and [Proton-CachyOS](https://github.com/CachyOS/proton-cachyos#readme).

Some games report a wrong maximum luminance, which makes them look too dark or blown out.
Set the peak brightness in the game's settings to match your monitor first.
If that doesn't help, try the `tonemap` [window rule](../../rules/window-rules).
It has no effect in direct scanout, as Hyprland isn't rendering the game.

### HDR in mpv

mpv has more advanced tone mapping than Hyprland, so it's best to let mpv adapt HDR videos to your monitor.
To do this with auto HDR, mpv needs to know that HDR is available before your monitor switches to it.
Tell it with the `prefer_hdr` [window rule](../../rules/window-rules):

```lua
hl.window_rule({
    match = { class = "mpv" },
    prefer_hdr = true,
})
```

By default, mpv will then use HDR for SDR videos in fullscreen too.
To keep those in SDR, add this to the top of your `mpv.conf`, before any profiles:

```ini
target-colorspace-hint-mode=source
```

Then add this profile to the end, so that mpv still tonemaps HDR videos:

```ini
[hdr]
profile-cond=get("video-params/gamma") == "pq" or get("video-params/gamma") == "hlg"
profile-restore=copy
target-colorspace-hint-mode=target
```

If you use `cm = "hdr"` all the time, you don't need any of this.

### Disabling auto HDR for an app

Some apps trigger HDR in fullscreen when they shouldn't.
You can stop this with the `no_auto_hdr` [window rule](../../rules/window-rules):

```lua
hl.window_rule({
    match = { class = "foot" },
    no_auto_hdr = true,
})
```

### Black screen when toggling HDR

> [!WARNING]
> Only use `supports_wide_color = 2` if your monitor ignores BT2020 in SDR.
> If it doesn't, `srgb` and `edid` will look oversaturated.

In most cases, it's expected for your screen to go black for a moment when switching between SDR and HDR.
However, with some combinations of GPU driver and monitor, this only happens because the BT2020 signal is switched on and off, and it can be avoided.

To test this, set `supports_wide_color` to `2`, so that Hyprland always sends the BT2020 signal.

```lua
hl.monitor({ output = "DP-1", cm = "srgb", supports_wide_color = 2 })
```

Then compare your colors in SDR, and switch between SDR and HDR content:

- If your SDR colors didn't change, your monitor ignores BT2020 in SDR.
  If the black screen is gone too, then congrats, keep this setting!
- If your SDR colors became more vibrant, your monitor does support [WCG in SDR](#wide-color-gamut-in-sdr).
  Set `supports_wide_color` back to `0`, and use `cm = "wide"` instead, which also always sends the BT2020 signal
- If the screen still goes black, your GPU driver or monitor can't avoid it.
  Set `supports_wide_color` back to `0`

## Troubleshooting

| Problem | Likely cause | See |
| --- | --- | --- |
| Colors are oversaturated | `srgb` without your monitor's sRGB mode | [Accurate colors in SDR](#accurate-colors-in-sdr) |
| Colors are dull | `edid` combined with your monitor's sRGB mode, or `wide` on a monitor that doesn't support it in SDR | [Accurate colors in SDR](#accurate-colors-in-sdr) |
| Colors change in fullscreen | Direct scanout skips CM | [Direct scanout with color management](#direct-scanout-with-color-management) |
| Shadows are too dark or too bright | Wrong gamma curve | [Gamma curve](#gamma-curve) |
| SDR content is too dim in HDR | `sdr_max_luminance` is too low | [SDR content in HDR](#sdr-content-in-hdr) |
| HDR doesn't turn on in a game | The game isn't offered HDR | [HDR in games](#hdr-in-games) |
| HDR doesn't turn on in mpv | mpv isn't told that HDR is available | [HDR in mpv](#hdr-in-mpv) |

You can check which preset is active with `hyprctl monitors`, under `colorManagementPreset`.

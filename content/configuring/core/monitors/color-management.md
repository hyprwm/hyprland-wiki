---
weight: 40
title: Color management and HDR
aliases:
    - colors
---

Many modern monitors and TVs stretch [sRGB](https://en.wikipedia.org/wiki/SRGB) content across their wider color [gamut](https://en.wikipedia.org/wiki/Gamut).
This can look more vibrant, but it makes colors oversaturated and inaccurate.
Hyprland provides an assortment of color management (CM) options to fix this.

This page will help you configure Hyprland and your monitor for accurate colors in SDR, as well as setting up HDR.

## CM presets

The `cm` option tells Hyprland which colors your monitor expects, so that it can convert everything to match.
Most people only need `srgb` or `edid`, see [Accurate colors in SDR](#accurate-colors-in-sdr).

| Preset | When to use it |
| --- | --- |
| `srgb` | Your monitor is in its sRGB mode (default) |
| `edid` | Your monitor is in its native or wide gamut mode |
| `hdr` | You want HDR all the time, see [HDR](#hdr) |
| `wide` | Your monitor supports BT2020 in SDR, which is rare. If colors look desaturated compared to `edid`, it doesn't |
| `dp3` | Your monitor is in its P3 mode, usually called Display P3 or DCI-P3 |
| `dcip3` | Your monitor is in a cinema P3 mode, which is rare |
| `adobe` | Your monitor is in its Adobe RGB mode |

<!-- TODO: auto not documented here. needs removal / rework in HL -->

You can check which preset is active with `hyprctl monitors`, under `colorManagementPreset`.

## Accurate colors in SDR

To get accurate colors in SDR, sRGB content has to be converted for your monitor.
This means remapping its colors, so that they look right on a screen with a wider gamut.
This is often called an "sRGB clamp".
Either Hyprland or your monitor can do this conversion, and both have their own downsides.

> [!NOTE]
> Accurate colors will look less vibrant than what you're used to.
> This is intentional, as the colors your monitor shows by default are actually oversaturated.

### Using your monitor's sRGB mode

Many modern monitors, especially gaming or prosumer ones, have a factory-calibrated sRGB mode, which will usually produce the most accurate colors.
Reviews of your monitor, such as those from [RTINGS](https://www.rtings.com/monitor) or [Monitors Unboxed](https://www.youtube.com/@monitorsunboxed), will usually tell you if it has one, and how accurate it is.
If yours doesn't, use [`edid`](#using-your-monitors-edid) or an [ICC profile](#icc-profiles) instead.

Set the `cm` option in your monitor config to `srgb`, and select the sRGB color profile in your monitor's on-screen display (OSD).

```lua
hl.monitor({ output = "DP-1", cm = "srgb" })
```

### Using your monitor's EDID

Your monitor's [EDID](https://en.wikipedia.org/wiki/Extended_Display_Identification_Data) is information that it sends to your PC about itself.
This includes its primaries, which are the exact red, green and blue it can show.
With `edid`, Hyprland uses those to convert colors.
This is similar to "Auto Color Management (ACM)" in Windows 11, and the "Built-in" color profile in KWin.

To see what your monitor reports, run `edid-decode < /sys/class/drm/card1-DP-1/edid`, with your own card and output in the path.

The downsides of using `edid` are:

- Your monitor's EDID has to provide correct primaries.
  Some monitors provide completely incorrect ones, or a basic set that is "close enough", but not calibrated for your specific unit
- Colors can become oversaturated again in fullscreen, see [Direct scanout with color management](#direct-scanout-with-color-management)

Set the `cm` option in your monitor config to `edid`, and select the native or wide gamut color profile in your monitor's OSD.

```lua
hl.monitor({ output = "DP-1", cm = "edid" })
```

Don't use your monitor's sRGB mode together with `edid`.
Your monitor doesn't know that Hyprland already converted the colors, so it will convert them again, and they will look dull and desaturated.

## Direct scanout with color management

<!-- TODO: document DS / gaming as a whole somewhere -->

With [`render.direct_scanout`](../../config-options#render) enabled, fullscreen apps skip Hyprland's color management in SDR.
If you use a `cm` preset other than `srgb`, this makes their colors oversaturated.

To avoid this, pick one of these:

- Use `srgb` with [your monitor's sRGB mode](#using-your-monitors-srgb-mode) instead
- Disable direct scanout
- Set `render.non_shader_cm` to `2`, so that your GPU converts the colors instead.
  They will be closer, but likely still not fully correct

A proper fix needs [DRM Color Pipeline support](https://github.com/hyprwm/Hyprland/discussions/16942), which Hyprland doesn't have yet.

## ICC profiles

If you have an ICC profile for your monitor, you can load it with the `icc` option.
The path must be absolute.

```lua
hl.monitor({ output = "DP-1", icc = "/path/to/icc.icm" })
```

For the best results, use a profile measured on your own unit, with the same OSD color profile that you use day to day.

Please note:

- ICC profiles and HDR can't be active together: `icc` overrides `cm`, and turns off auto HDR for that monitor
- `sdr_eotf` has no effect with an ICC profile, SDR apps follow `render.cm_sdr_eotf` instead

## Gamma curve

Hyprland uses a [gamma](https://en.wikipedia.org/wiki/Gamma_correction) 2.2 curve for SDR by default, which matches most monitors, even in their sRGB mode.
If shadows look too dark or too bright, and reviews say that your monitor follows the piecewise sRGB curve, set `sdr_eotf` to `srgb` in your monitor config.

## 10 bit support

> [!WARNING]
> Some monitors may state they have 10 bit support, but in reality they emulate it with 8 bit + [FRC](https://wikipedia.org/wiki/Frame_rate_control).
> Be aware that this may cause serious eye strain.
> If that's the case for your model, please leave `bitdepth` at `8`!

If your monitor supports 10 bit, it's recommended to always enable it, especially with HDR.
It helps to reduce [banding](https://en.wikipedia.org/wiki/Colour_banding), which is most visible in darker colors.

```lua
hl.monitor({ output = "DP-1", bitdepth = 10 })
```

There are two quirks with 10 bit:

- Colors registered in Hyprland (e.g. the border color) do _not_ support 10 bit
- Many applications do _not_ support 10 bit screen capture, so Hyprland captures in 8 bit by default (`misc.screencopy_force_8b`)

## HDR

> [!NOTE]
> Many monitors advertise HDR support, but can't display it well.
> Check reviews of yours, such as those from [RTINGS](https://www.rtings.com/monitor) or [Monitors Unboxed](https://www.youtube.com/@monitorsunboxed).
> If HDR looks worse than SDR, set `render.cm_auto_hdr` to `0` to turn off auto HDR.

Auto HDR is enabled by default.
If everything is configured correctly, your monitor will switch into HDR when the fullscreen content is HDR.
Your screen may go black for a moment when this happens, which is expected.
Hyprland reads your monitor's HDR brightness from its EDID, so you don't need to set that yourself.

Setting `cm` to `hdr` keeps your monitor in HDR all the time.
All SDR content then has to be converted to HDR, so how it looks depends on the settings in [SDR content in HDR](#sdr-content-in-hdr).

### SDR content in HDR

To configure how SDR content looks within HDR, set `sdr_min_luminance` and `sdr_max_luminance`.
They have no effect while your monitor is in SDR.

<!-- TODO: we should change these defaults -->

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
  We recommend `203`, which is the brightness of normal white in HDR content, so that SDR and HDR match

Leave `sdrbrightness` and `sdrsaturation` at `1.0`.
They are extra filters on top of the finished conversion, so they make colors less accurate.
To change how bright SDR content is, use `sdr_max_luminance` instead.

### HDR in games

Valve's Proton doesn't support native Wayland, which is needed for HDR in Hyprland without `gamescope`.
Use [Proton-GE](https://github.com/GloriousEggroll/proton-ge-custom#enable-hdr) or [Proton-CachyOS](https://github.com/CachyOS/proton-cachyos#readme) instead, and set these environment variables:

```plain
# Proton-GE
PROTON_ENABLE_WAYLAND=1 PROTON_FORCE_HDR=1

# Proton-CachyOS
PROTON_ENABLE_WAYLAND=1 DXVK_HDR=1
```

Then, enable HDR in the game, and configure its brightness settings to match your monitor.

The HDR variables are needed for auto HDR.
When the game starts, the monitor will be in SDR, so without them the game won't offer HDR, and Hyprland will never switch to it.

Some other apps, such as `gamescope`, also check for HDR when they start.
This breaks auto HDR for them, and can cause a white screen or flickering.
To fix it, set `quirks.prefer_hdr` to `2` for `gamescope`, or to `1` for all apps.

### HDR in mpv

If you use `cm = "hdr"`, you can skip this section.

[Tone mapping](https://en.wikipedia.org/wiki/Tone_mapping) means fitting HDR content into the brightness range that your monitor can show.
mpv is better at this than Hyprland, so it's best to let mpv adapt HDR videos to your monitor.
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

### Disabling auto HDR for an app

Some apps trigger HDR in fullscreen when they shouldn't.
You can stop this with the `no_auto_hdr` [window rule](../../rules/window-rules):

```lua
hl.window_rule({
    match = { class = "foot" },
    no_auto_hdr = true,
})
```

---
weight: 25
title: Blur variants
---

This page documents the blur variants that can be set with [`decoration.blur.variant`](../config-options#blur), and their options.

> [!WARNING]
> Variants may significantly increase GPU and CPU usage, especially the animated ones.

## Available variants

<!-- SORT: kawase on first position because it is default -->
- `kawase` - default
- `acrylic` - similar to liquid glass
- `aurora` - aurora-like light streaks
- `drops` - rain on a window pane
- `fluid_jar` - 2D fluid simulation
- `frost` - cracked ice
- `haze` - a different diffused effect
- `heat_shimmer` - a small shimmer with aberration
- `prism` - triangular refraction mask
- `ripple` - ripple on click
- `water` - ripple done with a heightmap

## Variant options

Some options may be reused by different blur variants.

### Acrylic

Used by: `acrylic`  
Category: `decoration.blur.acrylic`

| Name | Description | Type | Default | Limits |
| --- | --- | --- | --- | --- |
| aberration | Relative chromatic separation in the acrylic lens | float | `0.025` | [0.0 - 0.25] |
| bulb | Width of the curved acrylic edge in pixels | float | `48.0` | [4.0 - 256.0] |
| clarity | Amount of sharp backdrop passing through the acrylic surface | float | `0.82` | [0.0 - 1.0] |
| refraction | Maximum acrylic lens displacement in pixels | float | `24.0` | [0.0 - 48.0] |
| tint | Acrylic tint color. Alpha channel controls optical absorption | color | `0x14EEF5FF` | |

### Aurora

Used by: `aurora`  
Category: `decoration.blur.aurora`

| Name | Description | Type | Default | Limits |
| --- | --- | --- | --- | --- |
| color1 | First aurora curtain color. Alpha controls its contribution | color | `0x29F0A0FF` | |
| color2 | Second aurora curtain color. Alpha controls its contribution | color | `0x7A4DFFFF` | |
| intensity | Strength of the aurora color contribution | float | `0.35` | [0.0 - 1.0] |
| speed | Animation speed. 0 freezes the animation | float | `1.0` | [0.0 - 10.0] |

### Drops

Used by: `drops`  
Category: `decoration.blur.drops`

| Name | Description | Type | Default | Limits |
| --- | --- | --- | --- | --- |
| speed | Animation speed. 0 disables the animation | float | `3.0` | [0.0 - 10.0] |

### Fluid jar

Used by: `fluid_jar`  
Category: `decoration.blur.fluid_jar`

| Name | Description | Type | Default | Limits |
| --- | --- | --- | --- | --- |
| color | Fluid color | color | `0xCC3399FF` | |
| distortion | Fluid refraction distortion multiplier | float | `8.0` | [0.0 - 10.0] |
| fill_amount | Fill level of the fluid | float | `0.5` | [0.0 - 1.0] |
| mass | Fluid's Inertial mass | float | `1.4` | [0.1 - 10.0] |
| precision | Fluid simulation precision multiplier. 2x is a good compromise. 4x is expensive. 8x is extreme and unnecessary | float | `2.0` | [0.5 - 8.0] |
| speed | Animation speed | float | `3.7` | [0.0 - 10.0] |
| turbulence | Interior fluid turbulence multiplier | float | `1.2` | [0.0 - 5.0] |

### Glass

Used by: `aurora`, `drops`, `frost`, `heat_shimmer`, `prism`  
Category: `decoration.blur.glass`

| Name | Description | Type | Default | Limits |
| --- | --- | --- | --- | --- |
| refraction | Maximum refraction displacement for glass blur types in pixels | float | `20.0` | [0.0 - 20.0] |
| roughness | Strength of the glass relief shading | float | `1.0` | [0.0 - 1.0] |
| size | Pattern size for glass blur types in pixels | float | `40.0` | [4.0 - 512.0] |

### Haze

Used by: `haze`  
Category: `decoration.blur.haze`

| Name | Description | Type | Default | Limits |
| --- | --- | --- | --- | --- |
| intensity | Strength of the haze pearlescent sheen | float | `0.35` | [0.0 - 1.0] |
| iridescence | Strength of the haze pearlescent color shift | float | `0.7` | [0.0 - 1.0] |

### Heat shimmer

Used by: `heat_shimmer`  
Category: `decoration.blur.heat_shimmer`

| Name | Description | Type | Default | Limits |
| --- | --- | --- | --- | --- |
| speed | Animation speed. 0 disables the animation| float | `1.0` | [0.0 - 10.0] |

### Ripple

Used by: `ripple`  
Category: `decoration.blur.ripple`

| Name | Description | Type | Default | Limits |
| --- | --- | --- | --- | --- |
| duration | Duration in seconds | float | `0.45` | [0.05 - 5.0] |
| radius | Maximum radius in pixels | float | `400.0` | [1.0 - 1000.0] |
| strength | Maximum refraction displacement in pixels | float | `30.0` | [0.0 - 32.0] |
| width | Width of waves in pixels | float | `32.0` | [1.0 - 200.0] |

### Water

Used by: `water`  
Category: `decoration.blur.water`

| Name | Description | Type | Default | Limits |
| --- | --- | --- | --- | --- |
| damping | Decay damping | float | `0.95` | [0.0 - 1.0] |
| duration | Maximum duration in seconds | float | `12.0` | [0.5 - 60.0] |
| radius | Pointer radius in pixels | float | `20.0` | [1.0 - 1000.0] |
| speed | Propagation speed | float | `0.76` | [0.0 - 10.0] |
| strength | Maximum refraction displacement and injection strength in pixels | float | `32.0` | [0.0 - 32.0] |

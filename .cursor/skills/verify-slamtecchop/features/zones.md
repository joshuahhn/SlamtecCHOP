# Zones and blob outputs

Zones route tracked targets to inside and outside outputs and expose trigger state for downstream networks.

## Sub-features

- `zone-shape` configures a rectangle, circle, or polygon.
- `zone-routing` separates an inside blob and an outside blob and updates zone trigger counts.

## How to get to it (user POV)

- Import the tool or open the wired TOE. Select **Open Control UI**, then **Zones**. Add a zone and use its shape controls. Use **Edit Zone** to draw a polygon.
- Use the tool's CHOP outputs for the trigger, ROI blobs, and outside blobs.

## Driving it with TouchDesigner Python

- **Set up.** Activate a packaged sensor with [Streaming and diagnostics](streaming.md) and verify a stationary target appears in the view. Use `tool.par.Addzone.pulse()` and wait for `base_lidar_view/zone_2`. Check the zone ID. Set `zone.par.Enable = True`, `Shape = "rect"`, `Cx = 0`, `Cy = 0`, `W = 2`, `H = 2`. Position the target inside these boundaries or translate the zone to cover it. Keep other zones clear of the target.
- **Cross.** Capture `out_trigger`, `out_roi_blobs`, and `out_outside_blobs` while the target is inside. Move it slowly across the zone boundary while it stays inside the tracked ROI. Require `z2_active` to change from 1 to 0, and the target's `in_z2` sample on `out_roi_blobs` to change from 1 to 0. Check that the same blob ID now has `valid = 1` on `out_outside_blobs`. Repeat for `Shape = "circle"` and with a polygon drawn in the panel when verifying those paths.

## Gotchas

- Zone dimensions and position are in metres. Verify a visible, resolvable blob away from the boundary before checking routing.
- The polygon panel operation requires the real panel. Editing its backing table bypasses the drawing flow.

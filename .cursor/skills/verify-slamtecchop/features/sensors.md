# Load the tool and add sensors

The packaged tool imports into a new project and exposes a control panel for combining LiDAR sensors.

## Sub-features

- `import` opens the tool from the TOX or the wired visualizer project.
- `replicate` adds a disabled sensor with a distinct ID and routes it into the merged scan.
- `align` changes a sensor's translation and rotation in the shared view.

## How to get to it (user POV)

- Drag `SlamtecLidarTool.tox` into a TouchDesigner network or open `LidarVisualizer.toe` in a disposable session.
- Use **Open Control UI**, then the **Sensors** and **Align** tabs. The tool also exposes **Add Sensor** on its parameter page.

## Driving it with TouchDesigner Python

- **Import.** Follow [Drive](../SKILL.md). Set `tool` to the loaded `SlamtecLidar` COMP. Check that `sensor_1.par.Active` is off and verify `out_view`, `out_trigger`, `out_roi_blobs`, and `out_outside_blobs` exist. In the TOE, also check that `null_view` and `null_trigger` receive the expected tool outputs.
- **Add.** With the UI closed or in a disposable project, call `tool.par.Addsensor.pulse()`. Allow TD to advance frames until `sensor_2` appears. Check that its `Sensorid` is distinct, its `Active` is off, and both sensor outputs reach `join_sensors`. To cover the panel entry, open it with `tool.par.Openui.pulse()` and use **+** next to the sensor selector on **Sensors**.
- **Align.** Activate `sensor_2` using the packaged sensor steps in [Streaming and diagnostics](streaming.md). Set its `Tx` to `1` and `Rot` to `90` from zero, or use the matching **Align** controls. Capture the affected sensor's `out_world` coordinates and the merged view before and after. Compare a distinct stationary target between the two positions.

## Gotchas

- Import and replication can run with every sensor inactive. Alignment requires live or reproducible scan input.
- Confirm a new sensor's plugin path before activating it. The master can retain the relative path shipped with the TOX.

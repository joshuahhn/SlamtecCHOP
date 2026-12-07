# Native CHOP loading and inactive output

A user can load the plugin without a sensor and choose the layout of its output channels.

## Sub-features

- `native-load` loads the Release binary into a standard CPlusPlus CHOP.
- `inactive-output` verifies the Polar and Cartesian channel layouts, precision, and inactive sentinel.
- `inactive-diagnostics` reads the CHOP's status from an attached Info DAT.

## How to get to it (user POV)

- Add a **CPlusPlus CHOP** and set **Plugin Path** to the installed DLL or bundle.
- Inspect the output through the CHOP viewer and attach an **Info DAT**.
- The README also documents installing `Slamtec` as a custom operator. Verify that registration separately when the change affects plugin discovery.

## Driving it with TouchDesigner Python

After Doctor, substitute the absolute checkout path and the printed run directory. Run via TDMCP `execute_code` or paste the same lines into the Textport:

```python
from pathlib import Path
repo = Path(r"C:/Users/me/Projects/SlamtecCHOP")
run_dir = Path(r"C:/Users/me/AppData/Local/Temp/verify-slamtecchop-<run-id>")
script = repo / ".cursor/skills/verify-slamtecchop/native_smoke.py"
exec(compile(script.read_text(encoding="utf-8"), str(script), "exec"))
```

Read `native-smoke.json`. Require Polar with 720 samples and Cartesian with 1440 samples, four named channels, all samples `-1`, `Inactive` in Info DAT, no cook errors, and `scratch_removed: true`. Run Cleanup and reopen the JSON.

## Gotchas

- A CHOP with its plugin absent can exist without the plugin's custom parameters. Require `Active` to be present.
- An inactive test needs no device or network fixture. Use [Streaming and diagnostics](streaming.md) for acceptance of real scans.

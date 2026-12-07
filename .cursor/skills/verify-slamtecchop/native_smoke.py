"""Run inside TouchDesigner with run_dir set to the verification directory."""

import json
import traceback
from pathlib import Path

run_dir = Path(run_dir).resolve()
plugin = run_dir / "dist" / ("SlamtecCHOP.dll" if app.osName == "Windows" else "SlamtecCHOP.plugin")
assert plugin.exists(), plugin
assert op("/project1") is not None, "Open a TD project with /project1"
assert op("/project1/verify_slamtecchop") is None, "Another verification owns the scratch COMP"

evidence = {
    "project": project.name,
    "td_build": app.build,
    "plugin": plugin.as_posix(),
    "observations": [],
}

scratch = op("/project1").create(baseCOMP, "verify_slamtecchop")
try:
    scan = scratch.create(cplusplusCHOP, "slamtec")
    scan.par.plugin = plugin.as_posix()
    scan.cook(force=True)
    assert scan.par.Active is not None and not scan.par.Active.eval(), scan.errors()

    info = scratch.create(infoDAT, "scan_info")
    info.par.op = scan.name

    for mode, precision, channels in (
        ("Polar", 2, ["angle", "distance", "quality", "flag"]),
        ("Cartesian", 4, ["x", "y", "quality", "flag"]),
    ):
        scan.par.Coordsystem = mode
        scan.par.Precision = precision
        scan.cook(force=True)
        info.cook(force=True)
        data = scan.numpyArray()
        diagnostics = {row[0].val: row[1].val for row in info.rows() if len(row) == 2}
        observed = {
            "action": {"Active": False, "Coordsystem": mode, "Precision": precision},
            "channels": [channel.name for channel in scan.chans()],
            "samples": scan.numSamples,
            "min": float(data.min()),
            "max": float(data.max()),
            "status": diagnostics.get("Lidar status"),
            "plugin_target": diagnostics.get("TouchDesigner target"),
            "errors": scan.errors() + info.errors(),
        }
        evidence["observations"].append(observed)
        assert observed["channels"] == channels, observed
        assert observed["samples"] == 360 * precision, observed
        assert observed["min"] == observed["max"] == -1, observed
        assert observed["status"] == "Inactive", observed
        assert not observed["errors"], observed
except Exception:
    evidence["failure"] = traceback.format_exc()
    raise
finally:
    scratch.destroy()
    evidence["scratch_removed"] = op("/project1/verify_slamtecchop") is None
    (run_dir / "native-smoke.json").write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")

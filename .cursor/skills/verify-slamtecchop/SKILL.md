---
name: verify-slamtecchop
description: Verify SlamtecCHOP in TouchDesigner after changes to the native LiDAR CHOP, packaged multi-sensor tool, zone outputs, or TUIO and UDP JSON. Start with a hardware-free native smoke run or select a journey from the feature map.
---

# Verify SlamtecCHOP

Use [the feature map](features/README.md) to pick a user journey. The native CHOP comes from CMake. The multi-LiDAR UI and visualizer ship as checked-in TouchDesigner assets.

## Launch

From the repo root, initialize the pinned SDK with `git submodule update --init --recursive`. Build and install a Release plugin in a fresh run directory. Stop on the first failed command.

Windows x64, PowerShell:

```powershell
$run = Join-Path $env:TEMP ('verify-slamtecchop-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $run -ErrorAction Stop | Out-Null
$generator = 'Visual Studio 17 2022' # Use 'Visual Studio 18 2026' on a VS 2026 host.
cmake -S . -B "$run/build" -G $generator -A x64 -DBUILD_TESTING=OFF
if ($LASTEXITCODE -ne 0) { throw 'CMake configure failed' }
cmake --build "$run/build" --config Release --parallel
if ($LASTEXITCODE -ne 0) { throw 'CMake build failed' }
cmake --install "$run/build" --config Release --prefix "$run/dist"
if ($LASTEXITCODE -ne 0) { throw 'CMake install failed' }
$plugin = Join-Path $run 'dist/SlamtecCHOP.dll'
$hash = (Get-FileHash -LiteralPath $plugin -ErrorAction Stop).Hash
$commit = git rev-parse HEAD
if ($LASTEXITCODE -ne 0) { throw 'Unable to identify the source commit' }
@("commit $commit", "sha256 $hash") | Set-Content -LiteralPath "$run/build-identity.txt" -ErrorAction Stop
$run
```

macOS arm64, Terminal:

```sh
run=$(mktemp -d "${TMPDIR:-/tmp}/verify-slamtecchop-XXXXXXXX") &&
  cmake -S . -B "$run/build" -DCMAKE_BUILD_TYPE=Release -DCMAKE_OSX_ARCHITECTURES=arm64 -DCMAKE_OSX_DEPLOYMENT_TARGET=14.0 -DBUILD_TESTING=OFF &&
  cmake --build "$run/build" --parallel &&
  cmake --install "$run/build" --prefix "$run/dist" &&
  commit=$(git rev-parse HEAD) &&
  hash=$(shasum -a 256 "$run/dist/SlamtecCHOP.plugin/Contents/MacOS/SlamtecCHOP") &&
  printf 'commit %s\nsha256 %s\n' "$commit" "${hash%% *}" > "$run/build-identity.txt" &&
  printf '%s\n' "$run"
```

Reuse an authorized local TouchDesigner session, or launch into a blank project. On Windows, run `& 'C:/Program Files/Derivative/TouchDesigner/bin/TouchDesigner.exe'` with the path to the chosen build. On macOS, run `open -a TouchDesigner` when the running app is already the intended target or no other TD session is open. The plugin targets TD 2025.33230. Record the actual host build and license in the proof when they affect the result.

Use TDMCP on the target project when available. Use TD's Textport to execute the same Python when that project has no usable MCP connection. The required baseline is an authorized session with `/project1` and an unused scratch path, even in an empty project. Keep an existing project open and unsaved during the run. Use a disposable project for journeys that open a viewer or require changing the project folder.

## Doctor

Use TDMCP `project_info` to confirm the target project and then run this read-only check with `execute_code` or the Textport:

```python
print(app.build, app.osName, project.name, project.folder,
      op('/project1') is not None, op('/project1/verify_slamtecchop') is None)
```

Require the intended project and two `True` values. Check the installed plugin's hash against `build-identity.txt`. A live host and an installed binary establish readiness to attempt the plugin load. A successful cook with its custom parameters and Info DAT proves the load. If TD prompts for plugin approval, handle the normal Allow for the exact built path and known hash using the available `td-plugin-allow` workflow.

## Drive

Run [Native CHOP loading and inactive output](features/native-chop.md) first for a hardware-free check of the build. For a component journey, create a fresh `/project1/verify_slamtecchop` base and drag `SlamtecLidarTool.tox` into it, or call `scratch.loadTox(str(repo / "SlamtecLidarTool.tox"))` in TD Python. Here `repo` is the absolute checkout path as a `Path` and `scratch` is the run's base COMP. The result is `SlamtecLidar`. The checked-in `LidarVisualizer.toe` opens the integrated tool and wired outputs as a project. Open it only in a disposable session.

Use the public component and CHOP parameters and pulses. For live native sensors, check `slamtec_in.par.plugin` on the sensor master and the sensor instance before activation. Point them at the fresh plugin if the packaged relative path resolves elsewhere. Wait for observable state such as a rising `scanSequence` or a received packet, with a deadline. Keep any physical serial port exclusive and reserve unique loopback ports for network recipes.

## Evidence

Save artifacts under the printed run directory. Keep `build-identity.txt`, `native-smoke.json` for the scripted journey, and a transcript or capture for any other journey. Record the entry point, action, observed TD state, and external side effect where applicable. A packet capture belongs alongside the CHOP values for network output. Mark hardware, UDP/TCP fixtures, and other unavailable paths with the failed precondition and the attempted action. CTest covers receiver and SDK fixtures separately from real TD cooks.

## Cleanup

On success or failure, disable only the run's active sensors and outbound toggles, close its viewer, and destroy the scratch COMP you created. The native helper destroys its scratch COMP in a `finally` block. Run Doctor again to verify the scratch path is absent. Stop any external fixture process by its recorded PID, release its ports, and keep TouchDesigner open. Leave the user's project unsaved.

Verify the resolved `build` directory is inside this run's unique temp directory, then remove that build directory. Keep `dist` with the tested binary and identity and evidence files. Confirm `native-smoke.json` still opens after cleanup.

## Helpers

- [native_smoke.py](native_smoke.py) runs inside the TouchDesigner Python interpreter. Use the exact invocation in [Native CHOP loading and inactive output](features/native-chop.md).

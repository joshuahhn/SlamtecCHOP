# Streaming and diagnostics

The CHOP receives complete scans from a sensor and marks output unavailable when scans stop.

## Sub-features

- `connect` starts Serial, TCP, or UDP acquisition.
- `stream` publishes rising scan counts, current mode, and live sweep data.
- `stop` retires the scan and releases the connection.

## How to get to it (user POV)

- Set up a **CPlusPlus CHOP** with the plugin and attach an **Info CHOP** and **Info DAT**. In the packaged tool, use the **Sensors** tab or the target sensor COMP's parameters.
- Set the connection parameters, then toggle **Active**.

## Driving it with TouchDesigner Python

- **Serial.** In the scratch COMP, create a CPlusPlus CHOP and set its `plugin` path as in the smoke helper. For a C1, set `Connectiontype = False`, `Comport` to the observed exclusive device port, `Baudrate = "460800"`, and `Standartmode = False`.
- **Network.** Set `Connectiontype = True`, `Networktype = True` for UDP or `False` for TCP, and set the numeric `Ipaddress` and `Ipport` of the sensor or a compatible RPLIDAR wire-protocol fixture.
- **Drive.** Set `Active = True` and sample the attached Info CHOP and Info DAT while TD cooks. Within 10 seconds require `Lidar status = Streaming`, rising `scanSequence`, and nonzero live distance bins. Record the actual `Current scan mode`. For the C1, compare it with the device-reported typical mode. Deactivate before reconfiguring.
- **Stop.** Set `Active = False` and require `Inactive` and every sample on all four channels to be `-1`. Activate again and require fresh scans, then deactivate. For serial, reopen the port after deactivation and record that it is available.
- **Packaged sensor.** On the tool's inactive `sensor_1` or `sensor_2` COMP, set `Inputmode = "internal"`. For serial, set `Networktype = False`, `Comport` and `Baudrate`. For network, set `Networktype = True`, `Useudp` true for UDP or false for TCP, and `Ipaddress` and `Ipport`. Verify `slamtec_in` uses the built plugin, then set the sensor COMP's `Active = True`. Observe `Streaming` in an Info DAT attached to `slamtec_in` and require at least one sample with `valid = 1` on the sensor's `out_world` before driving align, zones, or network output. Set the sensor COMP's `Active = False` at cleanup.

## Gotchas

- This journey requires a physical LiDAR or a compatible wire-protocol endpoint. The C++ in-process fixtures in `tests/receiver_tests.cpp` are used by CTest.
- The CHOP invalidates scans after 500 ms. Capture status and sweep evidence close together. Keep the fixture serving until the live observations have been made.

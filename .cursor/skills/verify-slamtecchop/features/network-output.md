# TUIO and UDP JSON

The tool can stream tracking and trigger state to a TUIO 1.1 client or a UDP JSON receiver.

## Sub-features

- `tuio` sends `/tuio/2Dcur` messages with active IDs and normalized positions.
- `udp-json` sends blob and per-zone state as JSON.
- `disable` stops datagrams from the corresponding output.

## How to get to it (user POV)

- Open the tool's **Output** tab and configure **TUIO** or **UDP JSON**. The corresponding parameters are on `base_network_out`.

## Driving it with TouchDesigner Python

- **Listen.** Start two UDP listeners on unique ports bound to `127.0.0.1`, one for OSC and one for JSON. Keep TD playing and use an inside blob from [Zones and blob outputs](zones.md) as the positive fixture.
- **TUIO.** Set `base_network_out.par.Tuiohost = "127.0.0.1"`, set `Tuioport` to the OSC listener port, and set `Tuioenable = True`. Capture and decode datagrams. Require `/tuio/2Dcur` messages with `source`, `alive`, `set`, and increasing `fseq`. Compare the live ID and normalized position with the CHOP output.
- **JSON.** Set `Udphost = "127.0.0.1"`, set `Udpport` to the JSON listener port, and set `Udpenable = True`. Parse a datagram and require matching `count`, `blobs[].id`, `trigger.count`, and `zones[].blob_ids` for the same inside target. Move the target out and capture the updated membership.
- **Disable.** Set each enable parameter to `False`, drain buffered datagrams, and use a one-second read deadline on each listener to confirm silence during continued cooking.

## Gotchas

- An empty frame can establish that the receiver can decode a payload. Use an inside target for ID and zone claims.
- Capture from the receiving socket. A configured output DAT alone cannot establish datagram delivery.

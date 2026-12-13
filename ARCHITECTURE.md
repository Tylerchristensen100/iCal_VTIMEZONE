# iCal_VTIMEZONE Architecture

Python generator (`pytz` + `icalendar`) that emits a VTIMEZONE block for every IANA zone, as individual `.ics` files and as one `timezones.json`.

- The output is consumed by `examples/` in Go, Python, TypeScript, C# and Dart, so it works in any ecosystem.
- Known limit: valid 1970–2038.

**Skills shown:** data generation, polyglot ecosystem thinking, feeding a pipeline into the iCal library.

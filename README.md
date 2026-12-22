# tzbridge

Time zone converter MCP server: converts meeting times between IANA zones with daylight saving handled, and lists overlapping work hours.

Experimental Model Context Protocol server for scheduling questions across cities. It converts a wall-clock time from one IANA zone to others using the system tz database, and finds the hours when everyone is inside a working day.

Status: experimental, a small learning project. Tool names and outputs may change.

## Tools

- `convert`: Convert 'YYYY-MM-DD HH:MM' in from_zone to each zone in to_zones.
- `overlap`: UTC hours on the given date when every zone is between start_hour and end_hour local time.

## Run

```
uvx --from git+https://github.com/tahuq/tzbridge tzbridge
```

Client config (Claude Desktop, Cursor, or any MCP client that launches stdio servers):

```json
{"mcpServers": {"tzbridge": {"command": "uvx", "args": ["--from", "git+https://github.com/tahuq/tzbridge", "tzbridge"]}}}
```

## Develop

```
python tests/test_core.py
```

The core functions have no MCP dependency, so the tests run with the standard library only.

## License

MIT

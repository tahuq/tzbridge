"""Pure functions behind the tzbridge tools (no MCP dependency, easy to test)."""
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

def convert(time: str, from_zone: str, to_zones: list[str]) -> dict:
    """Convert 'YYYY-MM-DD HH:MM' in from_zone to each zone in to_zones."""
    t = datetime.strptime(time, "%Y-%m-%d %H:%M").replace(tzinfo=ZoneInfo(from_zone))
    return {z: t.astimezone(ZoneInfo(z)).strftime("%Y-%m-%d %H:%M %Z") for z in to_zones}

def overlap(date: str, zones: list[str], start_hour: int = 9, end_hour: int = 17) -> list[str]:
    """UTC hours on the given date when every zone is between start_hour and end_hour local time."""
    day = datetime.strptime(date, "%Y-%m-%d").replace(tzinfo=ZoneInfo("UTC"))
    out = []
    for h in range(24):
        t = day + timedelta(hours=h)
        if all(start_hour <= t.astimezone(ZoneInfo(z)).hour < end_hour for z in zones):
            out.append(t.strftime("%H:00 UTC"))
    return out

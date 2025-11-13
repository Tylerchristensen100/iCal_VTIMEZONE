"""
Example of how to read timezone data from a JSON file and retrieve VTIMEZONE information.
*This was created with help from Gemini 2.5 Flash*
"""

import json


_filename_: str = "timezones.json"
tz_map: dict[str, str] = {}


def open_timezone_file() -> dict[str, str]:
    """Opens and reads the JSON file containing timezone data."""
    try:
        with open(_filename_, "r") as f:
            data = json.load(f)
            f.close()
            return data
    except FileNotFoundError:
        raise FileNotFoundError(f"The file {_filename_} was not found.")
    except json.JSONDecodeError as e:
        raise ValueError(f"Error decoding JSON from {_filename_}: {e}")
    except Exception as e:
        raise RuntimeError(
            f"An unexpected error occurred while reading {_filename_}: {e}"
        )


def get_timezone(tzid: str) -> str | None:
    """Retrieve the VTIMEZONE data for a given timezone ID."""
    global tz_map

    if not tz_map:
        tz_map = open_timezone_file()
    if tzid in tz_map:
        return tz_map[tzid]
    else:
        raise KeyError(f"Time Zone ID '{tzid}' not found in the timezone map.")


def main() -> None:
    """"""
    try:
        tz_newyork = get_timezone("America/New_York")
        print("America/New_York VTIMEZONE data:\n")
        print(tz_newyork)

        tz_unknown = get_timezone("Unknown/Timezone")
        print("Unknown/Timezone VTIMEZONE data:\n")
        print(tz_unknown)

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()

"""
Generates iCalendar VTIMEZONE components for all IANA time zones using pytz and icalendar.
Most, if not all timezones are valid until 2038.

*This was created with help from Gemini 2.5 Flash
"""
import os
import json
import pytz
from icalendar import Timezone



def generate_ical_timezone(tzid: str) -> str:
    """
    Generates a full iCalendar VTIMEZONE component string for a given time zone ID
    using pytz and the icalendar library.

    Args:
        tzid: The IANA Time Zone ID (e.g., 'America/New_York').
    Returns:
        A string containing the complete VTIMEZONE component, or an error message.
    """
    try:
        pytz_tz = pytz.timezone(tzid)
        ical_tz = Timezone.from_tzinfo(pytz_tz)
        return ical_tz.to_ical().decode('utf-8')
    except pytz.UnknownTimeZoneError:
        return f"Error: Time Zone ID '{tzid}' is unknown by pytz."
    except Exception as e:
        return f"An unexpected error occurred: {e}"

  

def write_timezone_to_file(file: str, filename: str) -> None:
    """
    Writes the iCalendar VTIMEZONE component string to a file.
    Args:
        file: The iCalendar VTIMEZONE component string.
        filename: The desired filename (without extension).
    """
    path = f"./tz/{filename}.ics"
    create = 'x'
    write = 'w'

    try:
        with open(path, write) as f:
                f.write(file)
                f.close()
    except FileExistsError:
        with open(path, create) as f:
                f.write(file)
                f.close()
    except Exception as e:
        print(f"An unexpected error occurred while writing to file: {e}")
        
    



def timezone_ids() -> list[str]:
    """Returns a list of all available IANA time zone IDs from pytz."""
    return pytz.all_timezones


def main() -> None:
    """
    Main function to generate VTIMEZONE components for all IANA time zones
    and save them to individual .ics files and a JSON mapping file.
    """
    processed: list[str] = []
    tz_map: dict[str, str] = {}
    os.makedirs('./tz', exist_ok=True)

    for tzid in timezone_ids():
        processed.append(tzid)
        ical_tz = generate_ical_timezone(tzid)
        tz_map[tzid] = ical_tz
        print(f"Generated VTIMEZONE for: {tzid}")
        filename = tzid.replace('/', '_')
        write_timezone_to_file(ical_tz, filename)



    with open('./tz/timezones.json', 'w') as f:
        json.dump(tz_map, f, indent=4)
        f.close()

    with open('./tz/generated_timezones.txt', 'w') as f:
        for tzid in processed:
            f.write(f"{tzid}\n")
        f.close()
    
    print(f"Processed {len(processed)} time zones.")
    print("List saved to 'tz/generated_timezones.txt'.")
    

if __name__ == "__main__":
    main()
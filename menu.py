import zoneinfo
from collections import defaultdict
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
import datetime
from matplotlib.pylab import choice
from datetime import datetime

DEFAULT_TZ_NAME = "Hongkong"   

def show_diff(target_name: str, default_name: str = DEFAULT_TZ_NAME) -> None:

    tz_target  = ZoneInfo(target_name)
    tz_default = ZoneInfo(default_name)

    now_target  = datetime.now(tz_target)
    now_default = datetime.now(tz_default)

    offset_diff = now_target.utcoffset() - now_default.utcoffset() # precise method using utc, it gives timedelta object

    total_min = int(offset_diff.total_seconds() // 60) # "//" is floor division

    sign = "+" if total_min >= 0 else "-"

    h, m = divmod(abs(total_min), 60) # divmod(a,b) = (a//b, a%b)

    if m:
        diff_str = f"{sign}{h}h{m:02d}m" # 5m to 05min
    else:
        diff_str = f"{sign}{h}h"

    day_diff = (now_target.date() - now_default.date()).days

    if day_diff > 0:
        day_str = f"{day_diff} day(s) later"
    elif day_diff < 0:
        day_str = f"{abs(day_diff)} day(s) earlier"
    else:
        day_str = "Same day"

    print(f"\n {target_name} relative to {default_name}:")
    print(f"   Clock difference: {diff_str}  ({target_name} {'is faster for' if total_min >= 0 else 'is slower for'} {h} h {m:02d} m)")
    print(f"   Day difference: {day_str}")
    print(f"   {target_name:20} Current: {now_target.strftime('%Y-%m-%d %H:%M:%S %Z')}")
    print(f"   {default_name:20} Current: {now_default.strftime('%Y-%m-%d %H:%M:%S %Z')}")


def get_all_zones() -> list[str]:

    try:
        return sorted(zoneinfo.available_timezones())
    
    except zoneinfo.ZoneInfoNotFoundError:
        print("error")
        return []


def search_zone(all_zones: list[str], keyword: str) -> list[str]:
    return [z for z in all_zones if keyword.lower() in z.lower()]


def program() -> None:
    print("\n")
    print("=" * 45)
    print(" Time Zone Searcher")
    print("=" * 45)

    all_zones = get_all_zones()

    if not all_zones:
        print("Error")
        return

    while True:
        print("\n")
        print("Options：")
        print("  1) Search with keyword")
        print("  2) Quit")
        print("\n")

        choice = input("Enter option: ").strip()
        print("\n")

        if choice == "1":
            while True:
                keyword = input("Enter the place you want to search for: ").strip()

                if not keyword:
                    print("\nKeyword cannot be empty.")
                    continue

                matches = search_zone(all_zones, keyword)

                if matches:
                    print(f"\nMatched {len(matches)} zones:")
                    for z in matches:
                        print(f"  {z}")
                        print("\n")
                else:
                    print(f"No zones matched '{keyword}'.")
                    print("\n")

                precise = input("Enter the precise name on the list (e.g. Asia/Tokyo) or 'Back' to search again: ").strip()
                print("\n")

                if precise.lower() == "back":
                    continue

                try:
                    tztext = precise
                    precise = ZoneInfo(precise)
                    
                except (ZoneInfoNotFoundError, ValueError):
                    print("Error")
                    print("\n")
                    continue

                current_time = datetime.now(precise) 
                formatted_time = current_time.strftime('%Y-%m-%d %H:%M:%S %Z') # %Z is the timezone name
                print(f"Current time in {tztext}:")
                print(f"{formatted_time}\n")

                while True:
                    print("Options：")
                    print("  1) Check time difference with default timezone")
                    print("  2) Back to search")
                    print("  3) Exit")
                    print("\n")

                    opt = input("Enter option: ").strip()

                    if opt == "1":

                        try:
                            show_diff(tztext, DEFAULT_TZ_NAME)

                        except Exception as e:
                            print(f"Error: {e} ")

                        input("\nPress Enter to continue...")

                        print()

                        continue

                    elif opt == "2":
                        print("\n")
                        break        
                       
                    elif opt == "3":
                        print("\n")
                        print("Exiting")
                        print("\n")
                        raise SystemExit   # or sys.exit()，stop the exe

                    else:
                        print("Please input 1, 2 or 3.")

        elif choice == "2":
            print("Exiting.")
            print("\n")
            break
        else:
            print("\nInvalid input. Please enter 1 or 2.\n")

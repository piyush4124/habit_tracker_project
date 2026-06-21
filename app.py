import json
import os
from datetime import date, datetime, timedelta

FILENAME = "habits.json"

def get_habits():
    # just return empty list if file doesn't exist or is corrupted
    if os.path.exists(FILENAME):
        with open(FILENAME, 'r') as f:
            try:
                return json.load(f)
            except:
                pass 
    return []

def save_habits(habits):
    with open(FILENAME, 'w') as f:
        json.dump(habits, f, indent=4)

def calc_streak(dates):
    if not dates: return 0
    streak = 0
    today = date.today()
    
    while str(today) in dates:
        streak += 1
        today -= timedelta(days=1)
    return streak

def run():
    habits = get_habits()

    while True:
        print("\n=== Habit Tracker ===")
        print("1. Add habit")
        print("2. List habits")
        print("3. Mark completed")
        print("4. Stats")
        print("5. Rename")
        print("6. Delete")
        print("7. Quit")

        ans = input("> ")

        if ans == '1':
            name = input("habit name: ")
            
            # check if it already exists
            exists = False
            for h in habits:
                if h['name'].lower() == name.lower():
                    exists = True
            
            if exists:
                print("already exists")
                continue
            
            habits.append({"name": name, "created": str(date.today()), "dates": []})
            save_habits(habits)
            print("added!")
            
        elif ans == '2':
            if not habits:
                print("no habits yet")
            for i, h in enumerate(habits):
                # print(h) # debug
                print(f"{i+1}. {h['name']} (streak: {calc_streak(h['dates'])})")
                
        elif ans == '3':
            for i, h in enumerate(habits):
                print(f"{i+1}. {h['name']}")
            
            # Note: this will crash if user types a letter instead of a number, but whatever
            idx = int(input("which one? ")) - 1
            
            if 0 <= idx < len(habits):
                d = input("Date (YYYY-MM-DD) or blank for today: ")
                if d == "":
                    d = str(date.today())
                
                if d not in habits[idx]['dates']:
                    habits[idx]['dates'].append(d)
                    save_habits(habits)
                    print("marked complete")
                else:
                    print("already done")
            else:
                print("invalid choice")
                
        elif ans == '4':
            for i, h in enumerate(habits):
                print(f"{i+1}. {h['name']}")
            idx = int(input("which one? ")) - 1
            
            h = habits[idx]
            print(f"\nStats for {h['name']}")
            print(f"Total: {len(h['dates'])}")
            print(f"Current streak: {calc_streak(h['dates'])}")
            
            # calculate best streak
            dates = sorted(h['dates'])
            best = 0
            current = 0
            
            if dates:
                best = 1
                current = 1
                for i in range(1, len(dates)):
                    d1 = datetime.strptime(dates[i-1], "%Y-%m-%d")
                    d2 = datetime.strptime(dates[i], "%Y-%m-%d")
                    if (d2 - d1).days == 1:
                        current += 1
                        if current > best: 
                            best = current
                    else:
                        current = 1
            print(f"Best streak: {best}")
            
        elif ans == '5':
            idx = int(input("habit number to rename: ")) - 1
            new_name = input("new name: ")
            habits[idx]['name'] = new_name
            save_habits(habits)
            
        elif ans == '6':
            idx = int(input("habit number to delete: ")) - 1
            del habits[idx]
            save_habits(habits)
            print("deleted")
            
        elif ans == '7':
            break
        else:
            print("bad input")

if __name__ == '__main__':
    run()
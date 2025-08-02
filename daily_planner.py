import re

def parse_schedule(text):
    """
    Parses natural language text for time-task pairs like '9am meeting'
    Returns a list of formatted strings like '- 9am — Meeting'
    """
    # Match things like '10am meeting', '2:30pm lunch', etc.
    time_task_pairs = re.findall(r'(\d{1,2}(?::\d{2})?\s*(?:am|pm)?)\s+([a-zA-Z\s]+?)(?=,|$)', text, re.IGNORECASE)

    schedule = []
    for time, task in time_task_pairs:
        schedule.append(f"- {time.strip()} — {task.strip().capitalize()}")
    return schedule

def main():
    print("🧠 Welcome to Daily Planner AI")
    user_input = input("📝 What do you need to do today?\n> ")

    schedule = parse_schedule(user_input)

    if schedule:
        print("\n🗓️ Your Day Plan:")
        for item in schedule:
            print(item)
    else:
        print("\n⚠️ Sorry, I couldn't find any tasks with times. Try formatting like '10am meeting, 1pm lunch'.")

if __name__ == "__main__":
    main()
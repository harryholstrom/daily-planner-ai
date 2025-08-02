# Daily Planner AI

A simple Python application that helps you create a daily schedule by parsing natural language input for time-task pairs.

## Features

- Parses natural language text for time-task combinations
- Supports various time formats (e.g., "10am", "2:30pm", "3pm")
- Formats output into a clean, readable schedule
- Interactive command-line interface

## Usage

Run the application:
```bash
python3 daily_planner.py
```

Enter your tasks with times when prompted:
```
📝 What do you need to do today?
> 10am meeting, 2pm lunch, 4:30pm gym
```

The program will output:
```
🗓️ Your Day Plan:
- 10am — Meeting
- 2pm — Lunch
- 4:30pm — Gym
```

## Requirements

- Python 3.x
- No external dependencies required

## Installation

1. Clone this repository
2. Navigate to the project directory
3. Run `python3 daily_planner.py`

## Example Input Formats

- "9am breakfast, 12pm lunch, 3pm meeting"
- "10:30am call, 2pm gym, 6pm dinner"
- "8am workout, 1:30pm lunch, 5pm shopping" 
Print("Welcom to my Python program")
hours = input("How many hours did you work today?")
hours = float(hours)
weekly_hours = hours * 7
Print(f"You are on track to work {weekly_hours} hours this week.")
try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number.")
    exit()
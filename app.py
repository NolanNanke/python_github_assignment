Print("Welcom to my Python program")
#ask user for input
hours = input("How many hours did you work today?")
hours = float(hours) #convert to number
weekly_hours = hours * 7 #calculate weekly total
Print(f"You are on track to work {weekly_hours} hours this week.")
#try converting input and calculating weekly hours
try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number.")
    exit()
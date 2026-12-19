
#     Create a list with the days of the week.
#     Create a dictionary such as {1: "Monday", 2: "Tuesday", ...}, preferably with a dict comprehension.
#     Create the reverse dictionary {"Monday": 1, "Tuesday": 2, ...}.

# Before running, write comments predicting days[0], week[1] and reverse_week["Sunday"]. Print and compare.

# AI log: none

days_of_week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

week_dict = {i : day for i, day in enumerate(days_of_week, start = 1)}
reverse_week_dict = {day : i for i, day in enumerate(days_of_week, start = 1)}

# days_of_week[0] -> "Monday"
# week_dict[1] -> "Monday"
# reverse_week_dict["Sunday"] -> 7
print(f"days[0] -> {days_of_week[0]}")
print(f"week[1] -> {week_dict[1]}")
print(f"reverse_week['Sunday'] -> {reverse_week_dict['Sunday']}")
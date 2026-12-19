days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
week = {i + 1: days[i] for i in range (len(days))}
reverse_week = {value: key for key, value in week.items()}

print(days[0])
print(week[1])
print(reverse_week["Sunday"])

# days[0] will return "Monday".
# week[1] will return "Monday".
# reverse_week["Sunday"] will return 7.

#AI log: used to check my code; to explain errors.
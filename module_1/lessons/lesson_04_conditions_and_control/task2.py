# AI log: none

have_umbrella = True
rain_level = 6.0
have_hood = False
is_workday = False

prepared = have_umbrella or rain_level < 5 and have_hood or not (rain_level > 0 and is_workday)
print(prepared)

# run 1, nothing changed
# prediction: prepared=true

# run 2, checking the umbrella condition
# prediction: prepared always true if we have umbrella

# run 3, checking the hood and rain heavyness condition
# prediction: prepared is true if we have hood and rain level less than 5

# run 4, checking the rain level and workday condition
# prediction: since there is no parentheses is_workday will affect the whole expression, so without umbrella, no rain and no hood prepared will be false

# fix: add parentheses around rain_level + is_workday check
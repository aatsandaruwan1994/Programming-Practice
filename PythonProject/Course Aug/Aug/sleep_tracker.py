#write a simple sleep tracker,

#take no of hrs of sleep taken by user for a week

# calculate the avg sleep user took over the week
#calculate how many days user slept for more than 8 hrs

no_of_hrs_per_week = []

for i in range(1,8)  :
    user_input = float(input(f"Insert no of hrs slept for day {i}"))
    no_of_hrs_per_week.append(user_input)
print(f"average sleep you took - {sum(no_of_hrs_per_week)// len(no_of_hrs_per_week)}")
more_than_8_hrs = [ i for i in  no_of_hrs_per_week if i > 8]

print(f" no of days you slept more than 8 hrs - {len(more_than_8_hrs)}")





#collect temps 3 times per day in random hrs, we do this for 7 days , our app should be able to add a temp user specified the day and the hour
#user should be able to view temp for a day for a specific hour
#user should be able to get an avg temp for a given day
#find the avg for whole week

# temps_for_a_week_per_day = [[0.0 for i in range(3) for i in range (7)]]     #by single line

temps_for_a_week_per_day = []

for i in range(7):
    temps = []
    for j in range (3):
        temps.append(0.0)
    temps_for_a_week_per_day.append(temps)

while True :
    print(
        """
        1). Press 1 to add a temperature
        2). Press 2 to view a temperature
        3). Press 3 to view Avg temp of a day
        4). Press 4 to view avg for whole week
        
        """
    )

    user_selection = int(input("Enter your selection : "))

    if user_selection == 1 :
        day = int(input("Enter day from ( 1 - 7)"))

        if day in range (1 , 8):
            hour = int(input("Enter hour from ( 1 - 3)"))
            if hour in range(1 , 4) :
                temperature = float(input("Enter temperature"))

                temps_for_a_week_per_day[day - 1] [hour -1] = temperature

            else :
                print("Enter valid hour")
        else:
            print("valid date")

    elif user_selection == 2:
        day = int(input("enter day from (1 - 7) :"))

        if day in range (1 , 8) :
            hour = int(input("Enter hour from ( 1 - 3)"))
            if hour in range(1 , 4):
                print(f"your temperature for the day is "
                      f"\: {temps_for_a_week_per_day[day - 1] [hour - 1]}")


            else:
                print("Enter valid hour")

        else:
            print("valid date")

    elif user_selection == 3 :
        day = int(input("enter day from ( 1- 7) : "))

        if day in range (1 , 8) :
            print(f"Average temperature" 
                  f"for the day {sum(temps_for_a_week_per_day [day - 1 ] ) / 3}")


    elif user_selection == 4:
        total = 0
        for day in temps_for_a_week_per_day:
            for temp in day:
                total += temp

            print(f"average temp for the whole week {total / 21}")

        #flattening method
        # flattened_arr = []
        #
        # for day in temps_for_a_week_per_day:
        #     for tem in day:
        #         flattened_arr.append(temp)
        #     print(f"average temp - {sum(flattened_arr) / len(flattened_arr)}")
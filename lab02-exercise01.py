'''
Author: Ava Kohlmeier
KUID: 3211340 
Date: 9/08/25
Lab: Lab2
Last modified: 9/08/25
Purpose: Lab2
'''

favor = (float(input("How many points is your team favored by?: ")))

home = (str(input("Is your team at home? (Enter H or h if yes): ")))

bengals = (str(input("Are you picking the Bengals? (Enter Y or y if yes): ")))

if bengals == "Y" or bengals == "y": 
    print("NO! NO! NO!")

elif favor >= 7.5: 
    print("Slam it")

elif favor < 7.5 and favor >= 3 and home == "h": 
    print("Good bet")

elif favor < 7.5 and favor > 3: 
    print("Okay bet")

elif favor <= 3 and favor > 0 and home ==  "h": 
    print("Highly risky")

elif favor <= 3 and favor > 0: 
    print("Don't beat")

elif favor <= 0: 
    print("Don't beat")
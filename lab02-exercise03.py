'''
Author: Ava Kohlmeier
KUID: 3211340 
Date: 9/08/25
Lab: Lab2
Last modified: 9/08/25
Purpose: Lab2
'''
ask = int(input("How many sodas do you have?: "))

fridge = ask // 24

six = (ask%24) // 6

single = (ask%24)%6

print(f"Fridge Cubes: {fridge}")

print(f"Six-packs: {six}")

print(f"Singles: {single}")


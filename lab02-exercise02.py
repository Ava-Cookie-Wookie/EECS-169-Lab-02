'''
Author: Ava Kohlmeier
KUID: 3211340 
Date: 9/08/25
Lab: Lab2
Last modified: 9/08/25
Purpose: Lab2
'''

num = int(input("Enter a numerator: "))

dem = int(input("Enter a denominator: "))

equal = num % dem

other = num // dem

print(f"{num}/{dem} = {other} Remainder", equal)

print("Exiting...")
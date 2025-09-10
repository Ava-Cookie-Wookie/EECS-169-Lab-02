'''
Author: Ava Kohlmeier
KUID: 3211340 
Date: 9/09/25
Lab: Lab2
Last modified: 9/09/25
Purpose: Lab2
'''

#Intro 
print("=========================\nWELCOME TO THE RESTAURANT\n=========================")

#For the pasta 
pasta = str(input("Do you want Cold Pasta? (y/n): "))

if pasta == "Y" or pasta == "y": 
    pas1 = int(input("How many?: "))
    if pas1 <= 0: 
        pas1 = (0) 

if pasta == "n" or pasta == "N":
    pas1 = (0)


#For the Grilled Cheese
grill = str(input("Do you want Grilled Cheese? (y/n): "))

if grill == "Y" or grill == "y": 
    grill1 = int(input("How many?: "))
    if grill1 <= 0: 
        grill1 = (0) 

if grill == "n" or grill == "N":
    grill1 = (0)


#For the pie
pie = str(input("Do you want Pie? (y/n): "))

if pie == "Y" or pie == "y": 
    pie1 = int(input("How many?: "))
    if pie1 <= 0: 
        pie1 = (0) 

if pie == "n" or pie == "N":
    pie1 = (0)

#User's age 

age = int(input("How old are you?: "))

#Cost Pasta

pasta_cost = float(2.50)

pasta_total = float(pasta_cost * pas1)

print(f"{pas1} Cold Pasta @ {"%.2f" % round(pasta_cost, 2)} => ${"%.2f" % round(pasta_total, 2)}")

#Cost Grilled Cheese

grill_cost = float(5.55)

grill_total = float(grill_cost * grill1)

print(f"{grill1} Grilled Cheese @ {"%.2f" % round(grill_cost, 2)} => ${"%.2f" % round(grill_total, 2)}")

#Cost Pie 

pie_cost = float(3)

if age <= 10:
    pie_total = int(0)
else:
    pie_total = float(pie_cost * pie1)

print(f"{pie1} Pie @ {"%.2f" % round(pie_cost,2)} => ${"%.2f" % round(pie_total, 2)}")

#Subtotal 

sub = float(pasta_total + pie_total + grill_total)


#tax and Subtotal 

tax = float(.08)

sub_tax = float(tax * sub)

sub_total = float(sub + sub_tax)

print(f"Subtotal: ${"%.2f" % round(sub_total, 2)}")

print(f"Tax: ${"%.2f" % round(sub_tax, 2)}")

#Discount

if age <= 10: 
    kid_taxaway = float(sub - pie_total)
    kid_tax = float(kid_taxaway * tax)
    discount = float(kid_tax + kid_taxaway)
    #discount = float(kid_final)
elif age >= 55: 
    senior = float(.55)
    discount = float(senior * sub_total)
    #discount = float(sub_total - senior_new)
else: 
    discount = float(0)

print(f"Discount: ${"%.2f" % round(discount, 2)}")

print("=========================")

#Total 
Total = float(sub_total - discount)

print(f"Total: ${"%.2f" % round(Total, 2)}")

print("Please come again!")
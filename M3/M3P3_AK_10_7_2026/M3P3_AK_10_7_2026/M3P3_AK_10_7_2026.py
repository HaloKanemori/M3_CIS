# M3P3 Splitting Job Pay

#copy
#String = string(input("Enter ___: "))
#Float = float(input("Enter ___: "))
#int = int(input("Enter ___: "))
#guess = input("Enter ___: ")


#Input
last_name_1 = input("Enter first last name: ")
last_name_2 = input("Enter second last name: ")
last_name_3 = input("Enter third last name: ")
total_pay = float(input("Enter total job payment: $"))

#Process
part_per_person = total_pay / 3

#Output
print(last_name_1, f"${part_per_person:.2f}")
print()
print(last_name_2, f"${part_per_person:.2f}")
print()
print(last_name_3, f"${part_per_person:.2f}")

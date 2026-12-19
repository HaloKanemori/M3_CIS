# M3P4 Auto Discount

#copy
#String = string(input("Enter ___: "))
#Float = float(input("Enter ___: "))
#int = int(input("Enter ___: "))
#guess = input("Enter ___: ")


#Input
car_make = input("Enter car make: ")
car_model = input("Enter car model: ")
car_msrp = float(input("Enter MSRP price: "))
car_discount = float(
    input("Enter discount percent as a decimal (EX: 0.4 for 40%): ")
)

#Process
amount_off = car_msrp * car_discount
discount_price = car_msrp - amount_off

#Output
print("Car Make:", car_make)
print("Car Model:", car_model)
print()
print("MSRP:", f"${car_msrp:.2f}")
print("Discount:", f"{car_discount * 100:.2f}%")
print("Amount Off:", f"${amount_off:.2f}")
print("Discounted Price:", f"${discount_price:.2f}")

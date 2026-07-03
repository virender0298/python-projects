## inputs we need :
## total rent 
## total food order 
## elctricity
## charge per unit 
## total number of persons living together

## output
## total ammount you have to pay

rent=int(input('Enter you Hostel/Flat rent = '))
food=int(input('Enter the amount of food ordered = '))
electricity_spend= int(input('Enter the total of electricity units spend = '))
charge_per_unit=int(input('Enter the charge per unit of electricty = '))
persons=int(input('Enter the number of perosns living together'))

total_bill=electricity_spend*charge_per_unit
output=(food+rent+total_bill)//persons
print('Each person will pay = ',output)

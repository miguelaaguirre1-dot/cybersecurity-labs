# Original coursework (identifying header omitted)
#Display a welcome message for program
print ('Welcome to cable cost calculations with discounts!')
#Capture the number of feet of fiber optic to be installed from the user
feet_of_cable = input("Please enter the number of feet of fiber optic cable:")
feet_of_cable = float(feet_of_cable)
#cost of cable with a discount of .37
if (feet_of_cable >500):
  cost_of_cable = feet_of_cable * .50
  #cost of cable with a discount of .17
elif (feet_of_cable >250):
  cost_of_cable = feet_of_cable * .70
  #cost of cable with a discount of .07
elif (feet_of_cable >100):
  cost_of_cable = feet_of_cable * .80
  #cost of cable with no discount
else:
  cost_of_cable = feet_of_cable * .87
message = "The cost is: " + str(cost_of_cable)
#Display the calculated information and company name.
print(message)
print ("Thank you for using cable cost calculations with discounts!")

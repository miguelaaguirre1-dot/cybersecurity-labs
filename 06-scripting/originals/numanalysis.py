# Assignment 6 - original coursework (identifying header omitted)
def number_analysis():
  #Ask the user to enter a series of 20 numbers
  numbers = [float(input(f"Enter number {i+1}: ")) for i in range(20)]

  #Calculate the lowest number
  lowest = min(numbers)
  print(f"The lowest number is {lowest}")

  #Calculate the highest number
  highest = max(numbers)
  print(f"The highest number is {highest}")

  #Calculate the total of the numbers
  total = sum(numbers)
  print(f"The total of the numbers is {total}")

  #Display the avarage of the numbers
  avarege = total / len(numbers)

#Rune the number_analysys function
number_analysis()

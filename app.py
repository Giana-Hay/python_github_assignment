print("Welcome to my Python program!") 
dollars = input("How much money was earned this week? ")
#Print message about weekly earnings
print(f"You earned {dollars} dollars this week. Great Job!!")
# Convert input to float and calculate weekly earnings
money = float(dollars)
# Calculate weekly earnings
weekly_money = money * 7
# Displaying weekly earnings message
print(f"You are on track to earn {weekly_money} dollars this week.")
# Message about numeric earning 
try:
    money = float(dollars)
except ValueError:
    print("Please enter a valid number.")
    exit()
# Displaying message to insert numeric value 
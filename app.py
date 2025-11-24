print("Welcome to my Python program!") 
dollars = input("How much money was earned today? ")
print(f"You earned {dollars} dollars today. Great Job!!")
money = float(dollars)
weekly_money = money * 7
print(f"You are on track to earn {weekly_money} dollars this week.")
try:
    money = float(dollars)
except ValueError:
    print("Please enter a valid number.")
    exit()
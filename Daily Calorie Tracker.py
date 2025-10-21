# ------------------------------------------------------------
# Name        : Krish Raj
# Date          : 21/10/2025
# Project Title : Daily Calorie Tracker CLI
#Project Description : A simple program to track your daily calorie intake, calculate total and average calories, and compare with a daily calorie limit.
# ------------------------------------------------------------

print("---------------------------------------------")
print("      Welcome to the Daily Calorie Tracker  ")
print("---------------------------------------------")
print("This tool helps you log your meals, calculate total and average calories,")
print("and check whether you are within your daily calorie limit.\n")

meals = []
calories = []

num_meals = int(input("How many meals do you want to enter? "))

for i in range(num_meals):
    meal_name = input(f"\nEnter meal name #{i+1}: ")
    calorie_amount = float(input(f"Enter calories for {meal_name}: "))
    meals.append(meal_name)
    calories.append(calorie_amount)

total_calories = sum(calories)
average_calories = total_calories / num_meals

daily_limit = float(input("\nEnter your daily calorie limit: "))

if total_calories > daily_limit:
    status_message = "⚠️ Warning: You have exceeded your daily calorie limit!"
else:
    status_message = "✅ Great! You are within your daily calorie limit."

print("\n========== Daily Calorie Summary ==========")
print("Meal Name\tCalories")
print("-------------------------------------------")

for i in range(num_meals):
    print(f"{meals[i]}\t\t{calories[i]}")

print("-------------------------------------------")
print(f"Total:\t\t{total_calories}")
print(f"Average:\t{average_calories:.2f}")
print("-------------------------------------------")
print(status_message)
print("===========================================\n")
print("Thank you for using the Daily Calorie Tracker!")
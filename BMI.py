weight = float(input("Enter your weight in kgs : "))
height = float(input("Enter your height in meters : "))
BMI = weight / height ** 2
print(f"Your BMI is {BMI}")
if BMI <= 18.5 :
    print("You are underweight")
elif BMI <= 24.9 :
    print("You are healthy")
elif BMI <= 29.9 :
    print("You are overweight")
elif BMI <= 34.9 :
    print("You are obese")
else :
    print("You are severely obese")
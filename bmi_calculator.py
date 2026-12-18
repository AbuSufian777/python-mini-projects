# BMI calculator - takes weight and height and shows the result

weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in metre: "))

bmi = weight / (height * height)
print("Your BMI is:", round(bmi, 2))

if bmi < 18.5:
    print("You are underweight")
elif bmi < 25:
    print("Your weight is normal")
elif bmi < 30:
    print("You are overweight")
else:
    print("You are obese")

import time
print("Welcome to BMI calculator")
time.sleep(0.5)
print("What is BMI?")
time.sleep(0.5)
print("BMI is a number that shows whether your weight is healthy for your height")
time.sleep(0.5)

height=float(input("enter your height(in meters)"))
weight=float(input("enter your weight (in kg's)"))

BMI= weight/(height**2)
print(f"your BMI is{BMI,2}")

if BMI < 18.5:
    print("Under Weight")
    print("eat healthy food and increase your weight")

elif 18.5 <= BMI <= 24.9:
    print("Normal/healthy weight")
    print("maintain the same flow")

elif 25 <= BMI <= 29.9:
    print("Overweight")
    print("you need to follow a diet!")

else:
    print("Your BMI indicates that you fall in the Obese category")
    print("you need to follow a strict diet")

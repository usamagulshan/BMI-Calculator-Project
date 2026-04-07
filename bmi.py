# Getting started to my BMI Calculator in Python. 
print("Elite BMI Calculator Project.")

weight = float(input("Enter weight in kgs: "))
height_unit = input("Enter height in (cm,ft,m): ")
# Adding formula for centimeters
if height_unit == "cm":
    height_cm = float(input("Enter height in cm: "))
    height = height_cm / 100
# Adding formula for Feets
elif height_unit == "ft":
    height_ft = float(input("Enter height in ft: "))
    height = height_ft * 0.3048
# Adding formula for Meters
elif height_unit == "m":
    height = float(input("Enter height in m: "))
    
else:
    print("Invalid unit selected")
    exit()
# Main Formula for BMI Calculator. 
bmi = weight / (height ** 2)
print(f"Your BMI is: {bmi}")

if bmi < 18.5:
    print("UnderWeight")

elif bmi <= 25:
    print("Normal")
    
elif bmi <= 30:
    print("OverWeight")
    
else:
    print("Obese")
    
# Code Finalized. 
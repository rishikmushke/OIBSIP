#BMI calculator
print("----WELCOME TO BODY MASS INDEX CALCULATOR----")
weight=float(input("ENTER THE WEIGHT IN (KG): "))
height=float(input("ENTER THE HEIGHT IN (METERS) :"))
if weight<=0 or height<=0:
    print("ERROR: INVALID INPUT")
    exit(0)
        
print("----CALCULATING THE BODY MASS INDEX---")
bmi=weight/(height**2)
bmi=round(bmi,2)
print("YOUR BODY MASS INDEX IS: ",bmi)
if bmi<18.5:
    print("YOU ARE UNDER WEIGHT ")
elif 18.5 <= bmi <= 24.9:
    print("YOU ARE NORMAL WEIGHT ")
elif 25 <= bmi <= 29.9:
    print("YOU ARE OVER WEIGHT ")
elif bmi>=30:
    print("YOU ARE OBESE")

print (" BMI calculator" )
import csv
import os
file_path="C:/Users/Tamil selvan/OneDrive/Desktop/bmi _records.csv"
if not os.path.exists(file_path) or os.path.getsize(file_path)== 0:
    with open(file_path,"w",newline="")as file:
        writer=csv.writer(file)
        writer.writerow(["patient ID","weight","height","BMI","category"])
while True:
    try:
       weight = float(input("Enter your weight in kg :"))
       height = float(input("Enter your height in metres :"))

       if weight<=0 or height<=0:
            print("Invalid input! weight and height must be positive.")
       else:
            bmi = weight/(height**2)
            print("_______________")
            print("  BMI REPORT")
            print("weight:",weight,"kg")
            print("height:",height,"metres")
            print("Your BMI is :",round(bmi,2))

            if bmi<18.5:
                 category = "Underweight"
            elif bmi<25:
                 category = "Normal weight"
            elif bmi<30:
                 category = "Overweight"
            else:
                 category = "Obesity"
            print("category:",category)
            patient_id=input("Enter patient ID:").strip()
            while patient_id=="":
                print("Error!patient ID cannot be empty.")
                patient_id=input("Enter patient ID:").strip()
            with open("C:/Users/Tamil selvan/OneDrive/Desktop/bmi_records.csv","a",newline="")as file:
                   writer=csv.writer(file)
                   writer.writerow([patient_id,weight,height,round(bmi,2),category])
                   print("patient record saved sucessfully!")
    except ValueError:
               print("Error! please enter numbers only,")
    choice=input("Do you want to calculate again?(yes/no):")
    if choice.lower()!="yes":
               print("Thank you for using BMI calculator!")
               break
    

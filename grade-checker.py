try:
    score = int(input("enter test score 0-100: "))

    if score >= 90:
          print("Grade: A - Impressive!")
    elif score >= 80:
          print("Grade: B - Great Job!")
    elif score >= 70:
          print("Grade: C - Keep up the Good Work")
    elif score >= 60:
          print("Grade: D - Not Bad")
    else:
          print("Grade: F - Better Luck Nextime")
 
except ValueError:
   print("Error! please try again")  

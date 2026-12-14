choose = str(input("Enter the gender : "))

age = int(input("Enter the age : "))

H_level= float(input("Enter H level : "))

if choose == "C":
    if age < 2 :
        if 10.5 <= H_level <= 13.5 :
           print("normal")
        else:
            print("Abnormal")
    elif 2 < age < 6:
        if 11.5 <= H_level <= 13.5:
            print("normal")
        else:
            print("Abnormal")
    elif 6 < age < 12:
            if 11.5 <= H_level <= 15.5:
                print("normal")
            else:
                print("Abnormal")
elif choose == "M":
      if 12 <= age <= 18 :
            if 12.0 <= H_level <= 16.0 :
               print("normal")
            else:
                print("Abnormal")
      elif age > 18 :
            if 13.6 <= H_level <= 17.7:
                print("normal")
            else:
                print("Abnormal")
elif choose == "F":
      if 12 <= age <= 18 :
            if 12.0 <= H_level <= 16.0 :
               print("normal")
            else:
                print("Abnormal")
      elif age >= 18 :
            if 12.1 <= H_level <= 15.1:
                print("normal")
            else:
                print("Abnormal")
else:
     print("INVALID")



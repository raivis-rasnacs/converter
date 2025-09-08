"""
THIS IS CONVERTER
"""

# convert c value to f value
def convertCtoF():
    C = float(input("Ievadi C:"))
    F = (C * 9/5) + 32
    print(F)

# convert kms to miles
def convertKilometersToMiles():
    kms = float(input("Ievadi attālumu:"))
    if kms > 0:
        miles = round(kms/1.6, 2)
        print(f"Rezultāts ir {miles}")
    else:
        print("Vērtība nederīga!")

#convertKilometersToMiles()
    
def convertArea():
    square_m = int(input("Kvadrātmetri: "))
    ha = square_m / 10000
    print(f"{square_m} kvadrātmetri ir {ha} hektāri.")

convertArea()
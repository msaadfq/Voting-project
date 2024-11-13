
#starting again
import sys
import csv
import pandas as pd
from datetime import datetime, timedelta




# this function will ask user for their name and age to see if they are 18 plus
# def weclome_age():
#     while True:
#         name = input("Please enter your name: ").upper()
#         if name.isalpha():
#             print("Hello", name, "Welcome to the voting analysis programme.")
#             break  # Exit the loop if the name is valid
#         else:
#             print("Please enter alphabets only.")
#     while True:
#         dob_input=input("Pls enter your date of birth in the format: YYYY-MM-DD.")
#         try:
#             birthday =datetime.strptime(dob_input,"%Y-%m-%d")
#             break
#         except ValueError:
#             print("Invalid date format, try again and use the following format: YYYY-MM-DD.")
#     todays_date=datetime.now()
#     age=todays_date - birthday
#     age_in_years=int(age.days /365)
#     header="Name","Age"
#     data = [[name],[age_in_years]]
#     df = pd.DataFrame(data)
#     df.to_csv("name_age.csv", mode="a",header=header, index=False)
#
#     if age_in_years >= 18:
#         print("Your age is: ", age_in_years," You can continue with this programme.")
#     else:
#         print("Your age is: ", age_in_years," You cannot continue with this programme.")
#         sys.exit()



# weclome_age()




with open('FullDataFor2024.csv', newline='') as csvfile:
    class Constituency:
        def __init__(self, name, region, country, ctype):
            self.cName = name
            self.cRegion = region
            self.cCountry = country
            self.cType = ctype
            self.description = {'Country name': self.cName, 'Region name': self.cRegion,
                                'Constituency type': self.cType}

        def __str__(self):
            return self.cName

        def GetDescription():
            return description

        name_of_const()


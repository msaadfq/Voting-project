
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
#     info = [[name],[age_in_years]]
#     df = pd.DataFrame(info)
#     df.to_csv("name_age.csv", mode="a",header=header, index=False)
#
#     if age_in_years >= 18:
#         print("Your age is: ", age_in_years," You can continue with this programme.")
#     else:
#         print("Your age is: ", age_in_years," You cannot continue with this programme.")
#         sys.exit()
#
#
#
# weclome_age()




# with open('FullDataFor2024.csv', newline='') as csvfile:
#     reader=csv.DictReader(csvfile)
#     for row in reader:
#         print(row)
class Constituency:
    def __init__(self, name, region, country, type):
        self.Name = name
        self.Region = region
        self.Country = country
        self.Type = type
        self.description = {'Constituency name': self.Name, 'Region name': self.Region,
                            'Constituency type': self.Type,'Country name':self.Country}



        options={"1":"Enter Constituency name",
                 "2":"Enter Region name",
                 "3":"EnterConstituency type",
                 "4":"Enter Country name"}
        print(options)
        ask_for_num=int(input("Enter a number:"))
        print(ask_for_num)

        def const():
            if ask_for_num == "1":
                const_name=input("Enter Constituency name:").lower()
                df=pd.read_csv("FullDataFor2024.csv")
                for row in df:
                    print(row[const_name])


        const()
Constituency()

        def __str__(self):
            return self.Name

        # def GetDescription():
        #     return description
        #
        #


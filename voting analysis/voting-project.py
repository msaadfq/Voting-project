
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
# class Constituency:
#     def __init__(self, name, region, country, type):
#         self.Name = name
#         self.Region = region
#         self.Country = country
#         self.Type = type
#         self.description = {'Constituency name': self.Name, 'Region name': self.Region,
#                             'Constituency type': self.Type,'Country name':self.Country}






#         const()
# Constituency()
#
#         def __str__(self):
#             return self.Name
#
#         # def GetDescription():
#         #     return description
#         #
#         #
#



class Region_based:
    def __init__(self,file):
        self.file=file

    def disp_const():
        print("Region names List:" 
                "1: East Midlands"
                "2: East of England"
                "3: London"
                "4: North East"
                "5: North West"
                "6: Scotland"
                "6: South East"
                "7: South West"
                "8: Wales"
                "9: West Midlands"
                "10: Yorkshire and The Humber")
        user_ans=int(input("Pls enter the Number that corresponds to the region You want to look for constituency: "))
        if user_ans.is_integer() and user_ans <=10 and user_ans >=1:
            print("Showing Data: ")
            break
        else:
            print("Pls enter a Number from 1-10 only")
    disp_const()



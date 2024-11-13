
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



class RegionBased:
    # Define region_dict as a class-level attribute without using `self`
    region_dict = {
        1: "East Midlands",
        2: "East of England",
        3: "London",
        4: "North East",
        5: "North West",
        6: "Scotland",
        7: "South East",
        8: "South West",
        9: "Wales",
        10: "Yorkshire and The Humber"
    }

    def __init__(self, file):
        self.file = file

    def disp_const(self):
        print("Region names List:")
        for num, region in self.region_dict.items():
            print(f"{num}: {region}")

        try:
            user_ans = int(
                input("Please enter the number corresponding to the region you want to look for constituency: "))
            if user_ans in self.region_dict:
                selected_region = self.region_dict[user_ans]
                print(f"Showing data for the selected region: {selected_region}")
                df = pd.read_csv(self.file)
                print("Columns in CSV file:", df.columns["Constituency name"])

                if "Region" in df.columns["Constituency name"]:
                    matching_rows = df[df["Region"] == selected_region]
                    print(matching_rows)
                else:
                    print("Error:Region column not found in the file.")


            else:
                print("Please enter a number from 1 to 10 only.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")


region_based = RegionBased('FullDataFor2024.csv')
region_based.disp_const()


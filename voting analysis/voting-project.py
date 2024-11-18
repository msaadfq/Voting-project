
#starting again
import sys
import csv
import pandas as pd
from datetime import datetime, timedelta




# this function will ask user for their name and age to see if they are 18 plus
# def welcome_age():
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
#     info = {"Name":[name],"Age":[age_in_years]}
#     df = pd.DataFrame(info)
#
#     # if file doesn't exist
#     # df.to_csv("name_age.csv", mode="w", index=False)
#
#     # if file exist
#     df.to_csv("name_age.csv", mode="a", header=False, index=False)
#
#     if age_in_years >= 18:
#         print("Your age is: ", age_in_years," You can continue with this programme.")
#     else:
#         print("Your age is: ", age_in_years," You cannot continue with this programme.")
#         sys.exit()
#
# welcome_age()


# testing file read

# def test_func():
    # reigion_dictionary = {1: ":East Midlands",
    #                       2: ":East of England",
    #                       3: ": London",
    #                       4: ": North East",
    #                       5: ": North West",
    #                       6: ": Scotland",
    #                       7: ": South East",
    #                       8: ": South West",
    #                       9: ": Wales",
    #                       10: ":Yorkshire and The Humber"}
    # for key,rg_name in region_dictionary.items():
    #     print(key,rg_name)
# test_func()
#class RegionBased:

#     region_dictionary = { 1: "East Midlands",
#                           2: "East of England",
#                           3: "London",
#                           4: "North East",
#                           5: "North West",
#                           6: "Scotland",
#                           7: "South East",
#                           8: "South West",
#                           9: "Wales",
#                           10: "Yorkshire and The Humber"}
#     def __init__(self, file):
#         self.file = file

#     def disp_consti(self):
#         print("Showing list of regions: ")
#         for key,rg_name in self.region_dictionary.items():
#             print(key,rg_name)

#         try:
#             user_input=int(input("Please enter the number corresponding to the region you want to look for constituency: "))

#             if user_input in self.region_dictionary:
#                 rgn_input= self.region_dictionary[user_input]
#                 print("Data for: ",rgn_input)
#                 df=pd.read_csv(self.file)
#                 print(df.columns)
#                 if "Region name" in df.columns:
#                     print(df[df["Region name"] == rgn_input][["Constituency name","Region name","Country name","Constituency type"]])
#                 else:
#                     print("not found")
#             else:
#                 print("Enter a valid number from 1-10")
#         except ValueError:
#             print("Invalid input")
# #git statment 2




#     def disp_const(self):
#         print("Region names List:\n"
#               "1: East Midlands\n"
#               "2: East of England\n"
#               "3: London\n"
#               "4: North East\n"
#               "5: North West\n"
#               "6: Scotland\n"
#               "7: South East\n"
#               "8: South West\n"
#               "9: Wales\n"
#               "10: Yorkshire and The Humber")
#
#         try:
#             user_ans = int(
#                 input("Please enter the number corresponding to the region you want to look for constituency: "))
#             if 1 <= user_ans <= 10:
#                 print("Showing Data for selected region.")
#                 if user_ans == 1:
#                     df = pd.read_csv(self.file)
#                     rg_east = df[(df["Region name"] == "East Midlands") ][["Constituency name","Region name","Country name","Constituency type"]]
#                     print(rg_east)
#                 elif user_ans == 2:
#                     df=pd.read_csv(self.file)
#                     rg_est_eng = df[(df["Region name"] == "East of England") ][["Constituency name","Region name","Country name","Constituency type"]]
#                     print(rg_est_eng)
#                 # try:
#                 #     rg_df = pd.read_csv(self.file)
#                 #     print("CSV file loaded successfully.")
#                 #     print("First few rows of the file:", rg_df.head())
#
#                 # except FileNotFoundError:
#                 #     print(f"Error: The file '{self.file}' was not found.")
#                 # except Exception as e:
#                 #     print("An unexpected error occurred while reading the file:", e)
#
#             else:
#                 print("Please enter a number from 1 to 10 only.")
#
#         except ValueError:
#             print("Invalid input. Please enter a valid number.")
#
#
# r1 = RegionBased('EditedData.csv')
# r1.disp_consti()


# "Member gender","Result","First party","Second party","Electorate"	"Valid votes"	"Invalid votes"	"Majority""Member first name","Member surname"
#test stt

def mp():
    parties_dict = {
        1: "APNI",
        2: "Con",
        3: "DUP",
        4: "Green",
        5: "Ind",
        6: "Lab",
        7: "LD",
        8: "PC",
        9: "RUK",
        10: "SDLP",
        11: "SF",
        12: "SNP",
        13: "Spk",
        14: "TUV",
        15: "UUP"
    }

    for key,partyname in parties_dict.items():
        print(key,partyname)
    try:
        ask_user=int(input("Pls enter the corresponding number to the party to see the number of Mps: "))
        if ask_user in parties_dict:
            user_ans= parties_dict[ask_user]
            column_name= "First party"
            df=pd.read_csv("EditedData.csv")
            if column_name in df.columns:
                counter = df[column_name].value_counts()
                count=counter.get(user_ans)
                print("the number of mps is: ", count)
            else:
                print("party not found")

        else:
            print("enter a valid number")
    except ValueError:
        print("Invalid input")




mp()


#starting again
# import sys
import pandas as pd
from datetime import datetime, timedelta



# will ask user for name and age to see if they are 18 plus
def welcome_age():
    while True:
        name = input("Please enter your name: ").upper()
        if name.isalpha():
            print("Hello", name, "Welcome to the voting analysis programme.")
            break  # Exit the loop if the name is valid
        else:
            print("Please enter alphabets only.")
    while True:
        dob_input=input("Pls enter your date of birth in the format: YYYY-MM-DD.")
        try:
            birthday =datetime.strptime(dob_input,"%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date format, try again and use the following format: YYYY-MM-DD.")
    todays_date=datetime.now()
    age=todays_date - birthday
    age_in_years=int(age.days /365)
    info = {"Name":[name],"Age":[age_in_years]}
    df = pd.DataFrame(info)

    # if file doesn't exist
    # df.to_csv("name_age.csv", mode="w", index=False)

    # if file exist
    df.to_csv("name_age.csv", mode="a", header=False, index=False)

    if age_in_years >= 18:
        print("Your age is: ", age_in_years," You can continue with this programme.")
    else:
        print("Your age is: ", age_in_years," You cannot continue with this programme.")
        exit()

# def main_menu():
#     print("-----------------")
#     print("Options: ")
#     print(" 1: Search Constituency based on Region")
#     print(" 2: Search the Number of Mps for a party")
#     print(" 3: Look at statistics for a specific Party")
#     print( "4: Exit the Program")
#     ask_for_option=int(input("Pls Enter the option number: "))
#     print(ask_for_option)
#     if ask_for_option >= 1 and ask_for_option <= 3:
#
#
#         # while ask_for_option >= 1 and ask_for_option <= 4:
#         if ask_for_option == 1:
#             r1 = RegionBased('EditedData.csv')
#             r1.disp_consti()
#         elif ask_for_option == 2:
#             p1 = Party("EditedData.csv")
#             p1.mp()
#         elif ask_for_option == 3:
#             p1=Party("EditedData.csv")
#             p1.vote_count()
#         else:
#             sys.exit()
#     else:
#         print("Pls enter a number from 1-4 ")
# main_menu()
def read_data():
    return  pd.read_csv('EditedData.csv')

class RegionBased:

    region_dictionary = { 1: "East Midlands",
                          2: "East of England",
                          3: "London",
                          4: "North East",
                          5: "North West",
                          6: "Scotland",
                          7: "South East",
                          8: "South West",
                          9: "Wales",
                          10: "Yorkshire and The Humber"}
    def __init__(self, data):
        self.df = data

    def disp_consti(self):
        County=0
        Borough=0
        while True:
            print("Showing list of regions: ")
            for key,rg_name in self.region_dictionary.items():
                print(key,rg_name)

            try:
                user_input=int(input("Please enter the number corresponding to the region you want to look for constituency: "))

                if user_input in self.region_dictionary:
                    rgn_input= self.region_dictionary[user_input]
                    print("Showing Data for: ",rgn_input)
                    # df=pd.read_csv(self.file)
                    if "Region name" in self.df.columns:
                        print(self.df[self.df["Region name"] == rgn_input][
                                  ["Constituency name", "Member first name", "Result"]])
                        # counter=[]
                        counter=self.df[self.df["Region name"] == rgn_input][["Constituency type"]]
                        counts = counter.value_counts()
                        for constituency_type, count in counts.items():
                            # print(type(constituency_type))
                            print(f"{constituency_type[0]} : {count}")
                            # main_menu(data)
                        # for val in counter:
                        # print(counter.value_counts()).to_string(index=True)
                        # print(counter.value_counts())
                        break
                        main_menu(data)
                    # else:
                    #     print("mm")
                    #     print(Borough, " ", County)
                else:
                    print("Enter a valid number from 1-10")
            except ValueError:
                print("Invalid input")


        # print(Borough," " ,County)


# r1 = RegionBased('EditedData.csv')
# r1.disp_consti()
# #








# peter said use statistics to calculate

class Party:

    parties_dict = {
        1: "APNI",
        2: "Con",
        3: "DUP",
        4: "Green",
        5: "Lab",
        6: "LD",
        7: "PC",
        8: "RUK",
        9: "SDLP",
        10: "SF",
        11: "SNP",
        12: "UUP"
    }

    def __init__(self,data):
        self.df=data

    def mp(self):
        while True:
            for key,partyname in Party.parties_dict.items():
                print(key,partyname)
            try:
                ask_user=int(input("Pls enter the corresponding number to the party to see the number of Mps: "))
                if ask_user in Party.parties_dict:
                    user_ans= Party.parties_dict[ask_user]
                    column_name= "First party"
                    if column_name in self.df.columns:
                        counter = self.df[column_name].value_counts()
                        count=counter.get(user_ans)
                        print("the number of mps is: ", count)
                        main_menu()
                        break

                    else:
                        print("party not found")

                else:
                    print("enter a valid number")
            except ValueError:
                print("Invalid input")
            except FileNotFoundError:
                print("File not found")
                exit()


    def vote_count(self):
        while True:


            for key,partyname in Party.parties_dict.items():
                print(key,partyname)
            try:
                user_input=int(input("Enter the corresponding number to party for which you want to see the Statistics: "))
                if user_input in Party.parties_dict:
                    name_of_party = Party.parties_dict[user_input]
                    # df=pd.read_csv(self.file)
                    if name_of_party in self.df.columns:
                        sum_of_votes = int(self.df[name_of_party].sum())
                        # print(type(df))
                        # for num in name_of_party:
                        #     if num > 0:
                        avg_of_votes = int(self.df[self.df[name_of_party]>0][name_of_party].mean())


                        most_votes_received=int(self.df[name_of_party].max())
                        print("Showing the Stats for the selected party: ")
                        print("----------------------------------------")
                        print("The total sum of votes for this party is: ", sum_of_votes)
                        print("The average number of votes for this party is: ", avg_of_votes)
                        print("The maximum number of votes for this party is: ",  most_votes_received)
                        main_menu()
                        break

                    else:
                        print("This party doesnt exist")

                else:
                    print("Invalid number. Please select a valid party number.")
            except ValueError:
                print("Invalid input. Please enter a number.")
            # except FileNotFoundError:
            #     print("File not found")



# p1=Party("EditedData.csv")
 # p1.mp()
# p1.vote_count()
def main_menu(data):


    # try:
    #     data = read_data()
    # except FileNotFoundError:
    #     print("File not found")
    #     exit()

    print("-----------------")
    print("Options: ")
    print(" 1: Search Constituency based on Region")
    print(" 2: Search the Number of Mps for a party")
    print(" 3: Look at statistics for a specific Party")
    print(" 4: Exit the Program")
    while True:

        try:

            ask_for_option=int(input("Pls Enter the option number: "))
            # print(ask_for_option)
            if ask_for_option >= 1 and ask_for_option <= 4:

                # while ask_for_option >= 1 and ask_for_option <= 4:
                if ask_for_option == 1:
                    r1 = RegionBased(data)
                    r1.disp_consti()
                elif ask_for_option == 2:
                    p1 = Party(data)
                    p1.mp()
                elif ask_for_option == 3:
                    p1=Party(data)
                    p1.vote_count()
                elif ask_for_option == 4:
                    print("Thank you for using this Program")
                    print("--------------------------------")
                    exit()

                    # print("???")
                # else:
                #     print("invalid input")

            else:
                print("Pls enter a number from 1-4 ")
        except ValueError:
            print("Invalid input")

#main
try:
    data = read_data()
except FileNotFoundError:
    print("File not found")
    exit()

# welcome_age()
main_menu(data)

#




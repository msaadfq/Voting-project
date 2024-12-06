import os
import pandas as pd
from datetime import datetime, timedelta

# will ask user for name and age to see if they are 18 plus
def welcome_age():
    while True:
        name = input("Please enter your name: ").upper() #convert the name to upper case letters only
        if name.isalpha(): #check if the input is alphabets only
            print("Hello", name, "Welcome to the voting analysis programme.")
            break  # Exit the loop if the name is valid
        else:
            print("Please enter alphabets only.") #will print this message if the user doesnt enter alphabets
    while True:
        dob_input=input("Pls enter your date of birth in the format: YYYY-MM-DD.")
        try:
            birthday =datetime.strptime(dob_input,"%Y-%m-%d") #this will validate the date format
            break
        except ValueError:
            print("Invalid date format, try again and use the following format: YYYY-MM-DD.") #it will print this if the format is wrong
    todays_date=datetime.now() # this will get todays date
    age=todays_date - birthday #this will calculate the age in days
    age_in_years=int(age.days /365) #will convert the age to years #Ismail Tasdelen (2023)

    #this will save the name and age that user will input to a file
    info = {"Name":[name],"Age":[age_in_years]}
    df = pd.DataFrame(info)
    if not os.path.exists('name_age.csv'):
        df.to_csv("name_age.csv", mode="w", index=False)
    else:
        # edn (2018)
        df.to_csv("name_age.csv", mode="a", header=False, index=False) #this will append the name and age for each user to the file

    if age_in_years >= 18:  # if loop to check if  you are above 18 or not
        print("Your age is: ", age_in_years," You can continue with this programme.")
    else:
        print("Your age is: ", age_in_years," You cannot continue with this programme.")
        exit() #this will exit the program if the user isnt 18 plus

def read_data(): #this funnction will read the file so everytime i want to read the file i will just call this function
    return  pd.read_csv('EditedData.csv')

class RegionBased: #this class will search for contituency based on the region


    #this dictionary reprensents numbers that correspond to the region name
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
        self.df = data #this will link the data in the file to the class instance

    def disp_consti(self): # this method will display constituencies and their results based on the user input
        while True:
            print("Showing list of regions: ")
            for key,rg_name in self.region_dictionary.items():
                print(key,rg_name) #this will print the whole dictionary

            try:
                user_input=int(input("Please select a region by entering its corresponding number to view the constituencies and their results. "))

                if user_input in self.region_dictionary: #this will validate region selection
                    rgn_input= self.region_dictionary[user_input] #match key to value
                    print("Showing Data for: ",rgn_input)
                    if "Region name" in self.df.columns: #this will filter the data based on the selection of region
                        print(self.df[self.df["Region name"] == rgn_input][
                                  ["Constituency name", "Member first name", "Result"]]) #GeeksforGeeks. (2019).
                        counter=self.df[self.df["Region name"] == rgn_input][["Constituency type"]] #this will count the const. and display them
                        counts = counter.value_counts() #GeeksforGeeks. (2018)
                        for constituency_type, count in counts.items():
                            print(f"{constituency_type[0]} : {count}") #this will only accesses the first element which will print a more clear data
                        break
                else:
                    print("Enter a valid number from 1-10")
            except ValueError:
                print("Invalid input")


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

    def mp(self): #this method will display the number of MPs for a selected party
        while True:
            for key,partyname in Party.parties_dict.items():
                print(key,partyname) #GeeksforGeeks. (2018)
            try:
                ask_user=int(input("Pls enter the corresponding number to the party to see the number of Mps: "))
                if ask_user in Party.parties_dict: #validate the selection of party
                    user_ans= Party.parties_dict[ask_user] #this will retrieve the party name corresponding to the number entered by the user
                    column_name= "First party"
                    if column_name in self.df.columns: #this will see if that column exists in the file, which there is
                        counter = self.df[column_name].value_counts()
                        count=counter.get(user_ans) # this will get the count of occurrences of the selected party from the value_counts result
                        print("the number of mps is: ", count)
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


    def vote_count(self): #this method is gonna display vote statistics for the selected party
        while True:


            for key,partyname in Party.parties_dict.items():
                print(key,partyname)
            try:
                user_input=int(input("Enter the corresponding number to party for which you want to see the Statistics: "))
                if user_input in Party.parties_dict:
                    name_of_party = Party.parties_dict[user_input]
                    if name_of_party in self.df.columns:
                        sum_of_votes = int(self.df[name_of_party].sum()) #sum of votes
                        avg_of_votes = int(self.df[self.df[name_of_party]>0][name_of_party].mean()) #avg of votes
                        most_votes_received=int(self.df[name_of_party].max()) #max no. of votes # pandas.pydata.org.(n.d.).
                        print("Showing the Stats for the selected party: " ,name_of_party)
                        print("----------------------------------------")
                        print("The total sum of votes for this party is: ", sum_of_votes)
                        print("The average number of votes for this party is: ", avg_of_votes)
                        print("The maximum number of votes for this party is: ",  most_votes_received)
                        info = {"Name of Party": [name_of_party], "Total votes recieved": [sum_of_votes],"Average number of votes": [avg_of_votes], "Maximum votes received": [most_votes_received]}
                        df = pd.DataFrame(info)
                        if not os.path.exists('stats.csv'):
                            df.to_csv("stats.csv", mode="w", index=False)
                        else:
                            df.to_csv("stats.csv", mode="a", header=False, index=False)
                        break

                    else:
                        print("This party doesnt exist")

                else:
                    print("Invalid number. Please select a valid party number.")
            except ValueError:
                print("Invalid input. Please enter a number.")
class CandidateSearch:
    def __init__(self, data):
        self.df = data

    def search_candidate(self):
        while True:
            candidate_name = input("Enter the candidate's FIRST name to search: ")
            if "Member first name" in self.df.columns: #see if that is a column
                #Alex The Analyst (2023).
                show_by_name = self.df[(self.df["Member first name"].str.contains(candidate_name,case=False))]#look for first name and makes sure its not case sensitive
                if not show_by_name.empty: #this will see if there are any candidates with that name #Zangiev, A. (2016)
                    print("Showing results:")
                    print(show_by_name[["Member first name", "Member surname", "Constituency name", "Result"]])
                    break
                else:
                    print("No candidate found with the name:", candidate_name)
def main_menu(data):
    while True:
        print("-----------------")
        print("Options: ")
        print(" 1: Search Constituency based on Region")
        print(" 2: Search the Number of Mps for a party")
        print(" 3: Look at statistics for a specific Party")
        print(" 4: Search by candidate name")
        print(" 5: Exit the Program")
        # while True:
        try:
            ask_for_option=int(input("Pls Enter the option number: "))
            if ask_for_option >= 1 and ask_for_option <= 5: #this is going to validate menu option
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
                    c1=CandidateSearch(data)
                    c1.search_candidate()
                elif ask_for_option == 5:
                    print("Thank you for using this Program")
                    print("--------------------------------")
                    exit()
            else:
                print("Pls enter a number from 1-5 ")
        except ValueError:
            print("Invalid input")
try: #this is basically just going to read data from the file and handle missing file scenario as apejoye told us we need to add this
    data = read_data()
except FileNotFoundError:
    print("File not found")
    exit()

welcome_age()
main_menu(data)



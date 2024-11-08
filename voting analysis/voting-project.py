import csv

import pandas as pd
def welcome_page():
    print("welcome to voting analysis programme")

welcome_page()
# class party:
#     def __init__(self):
#         with open("FullDataFor2024.csv", "r") as f:
#

df= pd.read_csv("FullDatafor2024.csv")
print(df.head())
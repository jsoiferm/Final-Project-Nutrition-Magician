# foods_data.py
"""
This module defines a function for reading all food data into organized lists, and a function for searching up a food
Module name: foods_data.py
"""

import pandas as pd
import classes

breakfast_array = []
breakfast_names = []
lunch_array = []
lunch_names = []
dinner_array = []
dinner_names = []
dessert_array = []
dessert_names = []
snack_array = []
snack_names = []
all_foods = []

#read_and_store_data
def read_and_store_data():
    """"
    Reads all food data from the csv file into organized lists that correspond to each meal. 
    """
    try:
        fooddoc = pd.read_csv('food_data.csv') #Read the CSV file into a pandas dataframe
        #Specify that we want to append to the arrays defined outside the function
        global all_foods
        global breakfast_array
        global breakfast_names
        global lunch_array
        global lunch_names
        global dinner_array 
        global dinner_names
        global dessert_array
        global dessert_names
        global snack_array
        global snack_names
        #For each food, create the food object after converting to the correct type and storing into attribute variables
        for i in range(fooddoc.shape[0]):
            food_name = str(fooddoc.iloc[i, 0])
            food_type = str(fooddoc.iloc[i, 1])
            calories = float(fooddoc.iloc[i, 2])
            fat = float(fooddoc.iloc[i, 3])
            saturated_fat = float(fooddoc.iloc[i, 4])
            carbs = float(fooddoc.iloc[i, 7])
            sugar = float(fooddoc.iloc[i, 8])
            protein = float(fooddoc.iloc[i, 9])
            dietary_fiber = float(fooddoc.iloc[i, 10])
            cholesterol = float(fooddoc.iloc[i, 11])
            sodium = float(fooddoc.iloc[i, 12])
            food_object = classes.Food(food_name, food_type, calories, fat, saturated_fat, carbs, sugar, protein, dietary_fiber, cholesterol, sodium)
            #Put each food into its proper list according to meal type
            if food_type == 'Breakfast':
                breakfast_array.append(food_object)
                breakfast_names.append(food_name)
            elif food_type == 'Lunch':
                lunch_array.append(food_object)
                lunch_names.append(food_name)
            elif food_type == 'Dinner':
                dinner_array.append(food_object)
                dinner_names.append(food_name)
            elif food_type == 'Dessert':
                dessert_array.append(food_object)
                dessert_names.append(food_name)
            else:
                snack_array.append(food_object)
                snack_names.append(food_name)
            all_foods = breakfast_array + lunch_array + dinner_array + dessert_array + snack_array #Update the all_foods list
        return
    except FileNotFoundError as e: #Catch the FileNotFoundError in case the csv file is not there. 
        print("Error: ", e)
#food_exists
def food_exists(food):
    """"
    Function for looking up whether a food exists in any of the five name arrays

    Parameters:

    food(string): the name of the food that is being searched up

    Returns:

    (boolean): whether or not the food was found
    """
    #Specify that we want to use the lists from outside the function itself
    global breakfast_names
    global lunch_names
    global dinner_names
    global dessert_names
    global snack_names
    #Convert food to lowercase, then check if the food is in any of the arrays to determine if it exists
    food = str.lower(food)
    return food in breakfast_names or food in lunch_names or food in dinner_names or food in dessert_names or food in snack_names

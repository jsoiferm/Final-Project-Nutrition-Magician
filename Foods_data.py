import pandas as pd
import csv

def read_and_store_data():
    """"
    Reads the data from the CSV and returns a Breakfast, Lunch, Dinner, Dessert, and Snack array of Food objects. 
    """
    with open('.csv', newline='') as csvfile: # put csv name here before ".csv"
        fooddoc = csv.reader(csvfile)
        breakfast_array = []
        lunch_array = []
        dinner_array = []
        dessert_array = []
        snack_array = []
        for row in fooddoc: # change row names as needed these are just default names
            food_name = row['Food']
            food_type = row['Type']
            calories = int(row['Calories'])
            protein = float(row['Protein'])
            carbs = float(row['Carbs'])
            fat = float(row['Fat']) # nova reference
            food_object = (food_name, food_type, calories, protein, carbs, fat)
            if food_type == 'Breakfast':
                breakfast_array.append(food_object)
            elif food_type == 'Lunch':
                lunch_array.append(food_object)
            elif food_type == 'Dinner':
                dinner_array.append(food_object)
            elif food_type == 'Dessert':
                dessert_array.append(food_object)
            elif food_type == 'Snack':
                snack_array.append(food_object)
    return breakfast_array, lunch_array, dinner_array, dessert_array, snack_array # not sure how many indents this should have

def food_exists():
    """"
    Method for looking up whether a food exists in any of the five arrays. Returns a boolean. 
    """
    pass
import pandas as pd
from collections import defaultdict
import csv

def read_and_store_data():
    """"
    Reads the data from the CSV and returns a Breakfast, Lunch, Dinner, Dessert, and Snack array of Food objects. 
    """
    columns = defaultdict(list)
    with open('food_data.csv', 'r') as csvfile:
        fooddoc = csv.reader(csvfile, delimiter = ",")
        next(csvfile, None)

        breakfast_array = []
        lunch_array = []
        dinner_array = []
        dessert_array = []
        snack_array = []
        for row in fooddoc:
            for i in range(len(row)):
                columns[i].append(row[i])
            food_name = columns[0] # change rows to columns
            food_type = columns[1]

            calories = str(columns[2])
            fat = str(columns[3]) # nova reference
            saturated_fat = str(columns[4])
            carbs = str(columns[7])
            sugar = str(columns[8])
            protein = str(columns[9])
            dietary_fiber = str(columns[10])
            cholesterol = str(columns[11])
            sodium = str(columns[12])

            food_object = (food_name, food_type, calories, fat, saturated_fat, carbs, sugar, protein, dietary_fiber, cholesterol, sodium)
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

    return breakfast_array, lunch_array, dinner_array, dessert_array, snack_array

def food_exists():
    """"
    Method for looking up whether a food exists in any of the five arrays. Returns a boolean. 
    """
    pass

foods = read_and_store_data()
for food in foods:
    print(food)
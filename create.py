# create.py
"""
This module defines functions for creating foods and recipes
Module name: create.py
"""

import verify_stats
import classes
import foods_data
import random
import numpy as np
#create_meal
def create_meal(inputs, meal_type):
    """
    Instantiates a meal object using the given inputs

    Parameters:

    inputs (list of strings): the list of nutritional stat ranges (low, medium, high) for each stat
    meal_type (string): breakfast, lunch, dinner, snack, or dessert

    Returns:

    (Meal): A Meal object representing the user's created meal
    """
    #Based on meal type, determine the list of foods that will be filtered through
    if meal_type == "breakfast":
        array = foods_data.breakfast_array
    elif meal_type == "lunch":
        array = foods_data.lunch_array
    elif meal_type == "dinner":
        array = foods_data.dinner_array
    elif meal_type == "dessert":
        array = foods_data.dessert_array
    else:
        array = foods_data.snack_array
    food_options = verify_stats.filter_meal(array, inputs[0], inputs[1], inputs[2], inputs[3], inputs[4], inputs[5], inputs[6], inputs[7], inputs[8]) #Determine which foods belonging to the specified mealtype meet all nutritional requirements
    foods = np.array([]) #Numpy array for storing the foods for the meal
    if len(food_options) != 0: #If there are food options, the length will determine which ones are part of the meal
        if len(food_options) == 1: #If there is only one food option, that food will be part of the meal.
            foods = np.append(foods, food_options[0])
        elif len(food_options) == 2: #If there are two food options, those two foods will be part of the meal. 
            foods = np.append(foods, food_options[0])
            foods = np.append(foods, food_options[1])
        elif len(food_options) == 3: #If there are three food options, those three foods will be part of the meal.
            foods = np.append(foods, food_options[0])
            foods = np.append(foods, food_options[1])
            foods = np.append(foods, food_options[2])
        else: #If there are more than three food options, choose three of the food options randomly for the meal, and filter out any duplicates. 
            foods = np.append(foods, food_options[random.randrange(len(food_options))])
            foods = np.append(foods, food_options[random.randrange(len(food_options))])
            foods = np.append(foods, food_options[random.randrange(len(food_options))])
            foods = np.unique(foods)
    foods = foods.tolist() #Convert back to regular list
    stats =["Calories", "Fat", "Saturated Fat", "Carbohydrates", "Sugar", "Protein", "Dietary Fiber", "Cholesterol", "Sodium"]
    nutritional_requirements = {}
    for i in range(len(stats)): #Fill nutritional requirements dictionary with specified ranges
        nutritional_requirements[stats[i]] = inputs[i]
    return classes.Meal(meal_type, nutritional_requirements, foods) #Return an instance of a Meal object with the inputs defined earlier as attributes.
#create_recipe
def create_recipe(inputs):
    """
    Instantiates a recipe object as long as all ingredients exist and meet the nutritional requirements of the user.

    Parameters:

    inputs (list) has the following elements: the list of ranges for each nutritional stat (low, medium, high), a dictionary of food names and their amounts, and the recipe name string

    Returns:

    (false) if any foods do not exist or do not meet requirements,
    (Recipe) otherwise

    """
    #Give each of the items in input a name that distinguishes their purpose
    stat_ranges = inputs[0]
    foods = list((inputs[1]).keys())
    amounts = list((inputs[1]).values())
    recipe_name = inputs[2]
    foods_no_exist = [] #list for storing foods that do not exist in the data
    stats =["Calories", "Fat", "Saturated Fat", "Carbohydrates", "Sugar", "Protein", "Dietary Fiber", "Cholesterol", "Sodium"]
    nutritional_requirements = {}
    #Fill the nutritional_requirements dictionary with the required range for each stat
    for i in range(len(stats)):
        nutritional_requirements[stats[i]] = stat_ranges[i]
    #List comprehension that gives all foods the user wrote that do not exist
    foods_no_exist = [food for food in foods if not foods_data.food_exists(food)]
    all_these_foods = [] #List for storing all food objects for the foods the user listed
    #List comprehension that gives all objects corresponding to the foods the user listed
    for food in foods:
        all_these_foods+=[food_obj for food_obj in foods_data.all_foods if food_obj.food_name.lower().strip() == food.lower().strip()]
    #Gives a list of all foods the user inputted that do not meet their nutritional requirements
    foods_no_valid = verify_stats.verify_recipe(all_these_foods, stat_ranges[0], stat_ranges[1], stat_ranges[2], stat_ranges[3], stat_ranges[4], stat_ranges[5], stat_ranges[6], stat_ranges[7], stat_ranges[8])
    if len(foods_no_exist) > 0: #Print any foods that do not exist
        print("Foods that do not exist:")
        for food in foods_no_exist:
            print(food)
    if len(foods_no_valid) > 0: #Print any foods that do not meet nutritional requirements
        print("Foods that do not meet your nutritional requirements:")
        for food in foods_no_valid:
            print(food.food_name)
    if len(all_these_foods) == 0:
        print("Recipe must have at least one food.")
    if len(foods_no_exist) > 0 or len(foods_no_valid) > 0 or len(all_these_foods) == 0: #Return false if there are any foods that do not exist or do not meet nutritional requirements
        return False
    else: #Otherwise, return a Recipe object instance with the inputted information as attributes
        return classes.Recipe(nutritional_requirements, foods, recipe_name, amounts)

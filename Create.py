import Verify_Stats
import Classes
import Foods_data
import random
import numpy as np
def create_meal(inputs, meal_type):
    """
    Value Range for each of the nutritional stats and the meal type as input, all in an array. Calls the Filter_meal method from the Verify_Stats module, and allows the user to input which food(s) they want as part of their meal. Returns an instance of a meal object. 
    """
    food_options = Verify_Stats.filter_meal(Foods_data.breakfast_array, inputs[0], inputs[1], inputs[2], inputs[3], inputs[4], inputs[5], inputs[6], inputs[7], inputs[8])
    foods = np.array([])
    if len(food_options) != 0:
        if len(food_options) == 1:
            np.append(foods, food_options[0])
        elif len(food_options) == 2:
            np.append(foods, food_options[0])
            np.append(foods, food_options[1])
        elif len(food_options) == 3:
            np.append(foods, food_options[0])
            np.append(foods, food_options[1])
            np.append(foods, food_options[2])
        else:
            foods.append(food_options[random.randrange(len(food_options))])
            foods.append(food_options[random.randrange(len(food_options))])
            foods.append(food_options[random.randrange(len(food_options))])
            np.unique(foods)
    foods = foods.tolist()
    stats =["Calories", "Fat", "Saturated Fat", "Carbohydrates", "Sugar", "Protein", "Dietary Fiber", "Cholesterol", "Sodium"]
    nutritional_requirements = {}
    for i in range(len(stats)):
        nutritional_requirements[stats[i]] = inputs[i]
    return Classes.Meal(meal_type, nutritional_requirements, foods)
def create_recipe(inputs):
    """
    Value Range for each of the nutritional stats, the foods, and the amounts of each food as input, all in an array. Calls the food lookup method and verify_recipe method, and prints an error message and returns false if either is violated. Otherwise, returns an instance of a meal object
    """
    stat_ranges = inputs[0]
    foods = inputs[1].keys
    amounts = inputs[1].values
    recipe_name = inputs[2]
    foods_no_exist = []
    stats =["Calories", "Fat", "Saturated Fat", "Carbohydrates", "Sugar", "Protein", "Dietary Fiber", "Cholesterol", "Sodium"]
    nutritional_requirements = {}
    for i in range(len(stats)):
        nutritional_requirements[stats[i]] = stat_ranges[i]
    foods_no_exist = [food for food in foods if not Foods_data.food_exists(food.food_name)]
    foods_no_valid = Verify_Stats.verify_recipe(foods, stat_ranges[0], stat_ranges[1], stat_ranges[2], stat_ranges[3], stat_ranges[4], stat_ranges[5], stat_ranges[6], stat_ranges[7], stat_ranges[8])
    if len(foods_no_exist) > 0:
        print("Foods that do not exist:")
        for food in foods_no_exist:
            print(food.food_name)
    if len(foods_no_valid) > 0:
        print("Foods that do not meet your nutritional requirements:")
        for food in foods_no_valid:
            print(food.food_name)
    if len(foods_no_exist) > 0 or len(foods_no_valid) > 0:
        return False
    else:
        return Classes.Recipe(nutritional_requirements, foods, recipe_name, amounts)

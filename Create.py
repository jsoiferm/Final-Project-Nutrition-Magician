import Verify_Stats
import Classes
import Foods_data
import random
import numpy as np
def create_meal(inputs, meal_type):
    """
    Value Range for each of the nutritional stats and the meal type as input, all in an array. Calls the Filter_meal method from the Verify_Stats module, and allows the user to input which food(s) they want as part of their meal. Returns an instance of a meal object. 
    """
    if meal_type == "breakfast":
        array = Foods_data.breakfast_array
    elif meal_type == "lunch":
        array = Foods_data.lunch_array
    elif meal_type == "dinner":
        array = Foods_data.dinner_array
    elif meal_type == "dessert":
        array = Foods_data.dessert_array
    else:
        array = Foods_data.snack_array
    food_options = Verify_Stats.filter_meal(array, inputs[0], inputs[1], inputs[2], inputs[3], inputs[4], inputs[5], inputs[6], inputs[7], inputs[8])
    foods = np.array([])
    if len(food_options) != 0:
        if len(food_options) == 1:
            foods = np.append(foods, food_options[0])
        elif len(food_options) == 2:
            foods = np.append(foods, food_options[0])
            foods = np.append(foods, food_options[1])
        elif len(food_options) == 3:
            foods = np.append(foods, food_options[0])
            foods = np.append(foods, food_options[1])
            foods = np.append(foods, food_options[2])
        else:
            foods = np.append(foods, food_options[random.randrange(len(food_options))])
            foods = np.append(foods, food_options[random.randrange(len(food_options))])
            foods = np.append(foods, food_options[random.randrange(len(food_options))])
            foods = np.unique(foods)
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
    foods = list((inputs[1]).keys())
    amounts = list((inputs[1]).values())
    recipe_name = inputs[2]
    foods_no_exist = []
    stats =["Calories", "Fat", "Saturated Fat", "Carbohydrates", "Sugar", "Protein", "Dietary Fiber", "Cholesterol", "Sodium"]
    nutritional_requirements = {}
    for i in range(len(stats)):
        nutritional_requirements[stats[i]] = stat_ranges[i]
    foods_no_exist = [food for food in foods if not Foods_data.food_exists(food)]
    all_these_foods = []
    for food in foods:
        all_these_foods+=[food_obj for food_obj in Foods_data.all_foods if food_obj.food_name.lower().strip() == food.lower().strip()]
    foods_no_valid = Verify_Stats.verify_recipe(all_these_foods, stat_ranges[0], stat_ranges[1], stat_ranges[2], stat_ranges[3], stat_ranges[4], stat_ranges[5], stat_ranges[6], stat_ranges[7], stat_ranges[8])
    if len(foods_no_exist) > 0:
        print("Foods that do not exist:")
        for food in foods_no_exist:
            print(food)
    if len(foods_no_valid) > 0:
        print("Foods that do not meet your nutritional requirements:")
        for food in foods_no_valid:
            print(food.food_name)
    if len(all_these_foods) == 0:
        print("Recipe must have at least one food.")
    if len(foods_no_exist) > 0 or len(foods_no_valid) > 0 or len(all_these_foods) == 0:
        return False
    else:
        return Classes.Recipe(nutritional_requirements, foods, recipe_name, amounts)

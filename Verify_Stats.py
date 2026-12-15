# verify_stats.py
"""
This module contains methods for checking the nutritional stats of foods for meals and recipes
Module name: verify_stats.py
"""
#filter_meal
def filter_meal(arr, cal_need, fat_need, sat_fat_need, carbs_need, sugar_need, protein_need, di_fiber_need, chol_need, sodium_need): #these are "Low", "Medium", or "High", not numbers
    """
    Function that filters through the specified array (Breakfast, Lunch, Dinner, Dessert, Snack) based on the user's specified nutritional needs and gives back only the foods that meet their requirements

    Parameters:

    arr (list of Foods): the list of either Breakfast, Lunch, Dinner, Dessert, or Snack foods
    cal_need, fat_need, sat_fat_need, carbs_need, sugar_need, protein_need, di_fiber_need, chol_need, sodium_need (string): each either low, medium, or high

    Returns:

    list (Food): the list of Foods that meet the specified nutritional requirements
    """
    def filter_meal_helper(food):
        """
        Helper function that determines if a food meets all nutritional requirements

        Parameters:

        food (Food): the food being checked

        Returns:

        (boolean): whether or not the food meets the nutritional requirements
        """
        #For each stat, get the range the food is in
        cal = check_range(food, 'caloric_value')
        fat = check_range(food, 'fat')
        sat_fat = check_range(food, 'saturated_fat')
        carbs = check_range(food, 'carbohydrates')
        sugar = check_range(food, 'sugar')
        protein = check_range(food, 'protein')
        di_fiber = check_range(food, 'dietary_fiber')
        chol = check_range(food, 'cholesterol')
        sodium = check_range(food, 'sodium')
        #If any of the stats do not meet the nutritional requirements, return false, otherwise true
        return cal.lower() == cal_need.lower() and fat.lower() == fat_need.lower() and sat_fat.lower() == sat_fat_need.lower() and carbs.lower() == carbs_need.lower() and sugar.lower() == sugar_need.lower() and protein.lower() == protein_need.lower() and di_fiber.lower() == di_fiber_need.lower() and chol.lower() == chol_need.lower() and sodium.lower() == sodium_need.lower()
    filtered_arr = list(filter(filter_meal_helper, arr)) #filter through the array of foods for foods that meet all nutritional requirements
    return filtered_arr 
#verify_recipe
def verify_recipe(foods, cal_need, fat_need, sat_fat_need, carbs_need, sugar_need, protein_need, di_fiber_need, chol_need, sodium_need):
    """
    Method that takes the foods in a recipe and leaves the foods that do not meet the nutritional requirements.

    Parameters:

    foods (list of Foods): the list of foods that need to be verified.
    cal_need, fat_need, sat_fat_need, carbs_need, sugar_need, protein_need, di_fiber_need, chol_need, sodium_need (string): each either low, medium, or high
    """
    invalid = []
    for value in foods:
            #For each food, for each stat, check if the stat meets the requirement
            cal = check_range(value, 'caloric_value')
            fat = check_range(value, 'fat')
            sat_fat = check_range(value, 'saturated_fat')
            carbs = check_range(value, 'carbohydrates')
            sugar = check_range(value, 'sugar')
            protein = check_range(value, 'protein')
            di_fiber = check_range(value, 'dietary_fiber')
            chol = check_range(value, 'cholesterol')
            sodium = check_range(value, 'sodium')
            if cal.lower() == cal_need.lower() and fat.lower() == fat_need.lower() and sat_fat.lower() == sat_fat_need.lower() and carbs.lower() == carbs_need.lower() and sugar.lower() == sugar_need.lower() and protein.lower() == protein_need.lower() and di_fiber.lower() == di_fiber_need.lower() and chol.lower() == chol_need.lower() and sodium.lower() == sodium_need.lower():
                pass
            else:
                invalid.append(value) #Add any foods that violate at least one requirement to the invalid list
    return invalid #Return the invalid list
#check_range
def check_range(food, stat):
    """
    A helper function that takes a food and a nutritional stat as input and returns the range it belongs to (Low, Medium, High)

    Parameters:

    food (Food): the food being checked
    stat (string): the nutritional stat being checked

    Returns:

    r (string): either low, medium, or high
    """
    #Assign the specified stat to a range based on the value of that stat for the food
    if stat == 'caloric_value':
        if food.caloric_value >= 0 and food.caloric_value < 70:
            r = "Low"
        elif food.caloric_value >= 70 and food.caloric_value < 200:
            r = "Medium"
        elif food.caloric_value >= 200:
            r = "High"
    elif stat == 'fat':
        if food.fat >= 0 and food.fat < 1:
            r = "Low"
        elif food.fat >= 1 and food.fat < 6:
            r = "Medium"
        elif food.fat >= 6:
            r = "High"
    elif stat == 'saturated_fat':
        if food.saturated_fat >= 0 and food.saturated_fat < 0.5:
            r = "Low"
        elif food.saturated_fat >= 0.5 and food.saturated_fat < 2:
            r = "Medium"
        elif food.saturated_fat >= 2:
            r = "High"
    elif stat == 'carbohydrates':
        if food.carbohydrates >= 0 and food.carbohydrates < 5:
            r = "Low"
        elif food.carbohydrates >= 5 and food.carbohydrates < 20:
            r = "Medium"
        elif food.carbohydrates >= 20:
            r = "High"
    elif stat == "sugar":
        if food.sugar >= 0 and food.sugar < 1:
            r = "Low"
        elif food.sugar >= 1 and food.sugar < 5:
            r = "Medium"
        elif food.sugar >= 5:
            r = "High"
    elif stat == "protein":
        if food.protein >= 0 and food.protein < 2:
            r = "Low"
        elif food.protein >= 2 and food.protein < 8:
            r = "Medium"
        elif food.protein >= 8:
            r = "High"
    elif stat == 'dietary_fiber':
        if food.dietary_fiber >= 0 and food.dietary_fiber < 1:
            r = "Low"
        elif food.dietary_fiber >= 1 and food.dietary_fiber < 3:
            r = "Medium"
        elif food.dietary_fiber >= 3:
            r = "High"
    elif stat == 'cholesterol':
        if food.cholesterol >= 0 and food.cholesterol < 10:
            r = "Low"
        elif food.cholesterol >= 10 and food.cholesterol < 50:
            r = "Medium"
        elif food.cholesterol >= 50:
            r = "High"
    elif stat == 'sodium':
        if food.sodium >= 0 and food.sodium < 0.05:
            r = "Low"
        elif food.sodium >= 0.05 and food.sodium < 0.2:
            r = "Medium"
        elif food.sodium >= 0.2:
            r = "High"
    return r #Return the range the stat belongs to for that food

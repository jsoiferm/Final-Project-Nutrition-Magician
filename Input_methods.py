# input_methods.py
"""
This module defines functions for prompting users for input for their meals and recipes, as well as functions that allow users to view meal plan and recipe details. 
Module name: input_methods.py
"""
#inputs_helper
def inputs_helper(stat):
    """
    Helper method that repeatedly asks the user to input a range for the inputted stat until it is a valid range string (low, medium, high)
    
    Parameters:

    stat (string): the nutritional stat that the user needs to provide input for. 
    
    Returns:

    response (string): low, medium, or high
    """
    #Keep prompting the user for a response until they put in either low, medium, or high (case insensitive)
    valid = False
    while valid == False:
        response = input(f"Please enter your range for {stat} in your meals")
        if response.lower().strip() != 'low' and response.lower().strip() != 'medium' and response.lower().strip() != 'high':
            print("Response must be either low, medium, or high")
        else:
            valid = True
    return response
#meal_inputs
def meal_inputs():
    """
    Provides the user with prompts to enter their nutritional range preferences for each stat. 

    Returns:

    inputs (list of strings): a list of the user's preferred nutrition ranges for each nutritional stat
    """
    print(f"Please enter your nutritional range preferences for your meals. Please enter either low, medium, or high for each nutritional stat.")
    inputs = []
    stats = ["Calories", "Fat", "Saturated Fat", "Carbohydrates", "Sugar", "Protein", "Dietary Fiber", "Cholesterol", "Sodium"]
    #Loop through the list of stats, and call the helper for each stat to get the required range
    for stat in stats:
        inputs.append(inputs_helper(stat))
    return inputs #Return the list of preferred nutrition ranges
#recipe_inputs
def recipe_inputs():
    """
    Provides the user with prompts to enter their nutritional range preferences, ingredients/amounts, and name for their recipe. 

    Returns:

    stat_inputs (list of strings): the list of range preferences for each nutritional stat
    food_and_amounts (dictionary): stores each food name as a key and food amounts as values
    recipe_name (string): the name the user chooses for the recipe
    """
    print("Please enter your nutritional range preferences for your recipe. Please enter either low, medium, or high for each nutritional stat.")
    stat_inputs = []
    stats =["Calories", "Fat", "Saturated Fat", "Carbohydrates", "Sugar", "Protein", "Dietary Fiber", "Cholesterol", "Sodium"]
    #Loop through the list of stats, and call the helper for each stat to get the required range
    for stat in stats:
        stat_inputs.append(inputs_helper(stat))
    foods_and_amounts = {} #Dictionary for storing the foods as keys and amounts as values
    while True: #Prompts the user to add ingredients and amounts for those ingredients until they decide to stop
        addStop = ""
        while addStop.lower().strip() != "y" and addStop.lower().strip() != "n":
            addStop = input("Would you like to add an ingredient to your recipe? (y/n)")
        if addStop == "n":
            break
        else:
            food = input("Please type the ingredient you want to add")
            valid = False
            while valid == False:
                try:
                    amount = float(input("Please type the amount of the ingredient, in grams, you want in the recipe"))
                    if amount <= 0: #Negative or zero amounts should be considered value errors
                        raise ValueError()
                    valid = True
                except ValueError as e: #Catch value errors
                    print("Error: Amount must be a non-zero, non-negative number")
            foods_and_amounts[food] = amount #Add the (food, amount) to the foods_and_amounts dictionary to store
    recipe_name = "" #The user must put in a non-empty recipe name
    while len(recipe_name.strip()) == 0:
        recipe_name = input("What would you like to call your recipe?")
    return stat_inputs, foods_and_amounts, recipe_name
#view_meal_plan_inputs     
def view_meal_plan_inputs(meal_plans):
    """
    Provides the user with prompts to enter which meal plan and what details they want to view, and prints those details.

    Parameters:

    meal_plans (list of MealPlans): a list of all meal plans the user has created so far.

    """
    if len(meal_plans) == 0: #If there are no meal plans yet, inform the user there is no info to view, and return prematurely
        print("No meal plans to view at this time.")
        return None
    valid = False
    while valid == False: #Prompt the user to choose one of their existing meal plans until they put in a valid option number
        try:
            print("Here are your existing meal plans:")
            for i in range(len(meal_plans)):
                print(f"{i+1}. {meal_plans[i].meal_plan_name}")
            plan_num = int(input("Which meal plan do you choose? (Enter number)"))
            if plan_num < 1 or plan_num > len(meal_plans): #User must put in a number corresponding to one of their meal plans
                raise ValueError
            print(meal_plans[i]) #Print some summary information about the meal plan
            valid = True
        except ValueError as e: #Catch value error
            print("Error: Option must be a number between 1 and the number of meal plans, inclusive")
    valid = False
    while valid == False: #Repeatedly prompt the user to choose an option until they choose a valid option
        try:
            print("Please choose from the below options:")
            print("1. Rename your meal plan")
            print("2. View details about your breakfast")
            print("3. View details about your lunch")
            print("4. View details about your dinner")
            print("5. View details about your dessert")
            print("6. View details about your snack")
            response = int(input("Which meal plan do you choose? (enter number)"))
            if response < 1 or response > 6: #numbers out of range are considered invalid
                raise ValueError("Option must be a number 1-6")
            valid = True
        except ValueError as e: #Catch ValueError
            print("Error: ", e)
    meal = ""
    if response == 1: #Repeatedly prompt the user for a non-empty name and then rename the meal plan
        meal_plan_name = ""
        while len(meal_plan_name.strip()) == 0:
            meal_plan_name = input("What would you like to call your meal plan?")
        meal_plans[plan_num-1].rename_meal_plan(meal_plan_name)
    else:
        #Depending on which meal the user chooses, set the meal variable to be that meal from the meal plan
        if response == 2: 
            meal = meal_plans[plan_num-1].breakfast
        elif response == 3:
            meal = meal_plans[plan_num-1].lunch
        elif response == 4:
            meal = meal_plans[plan_num-1].dinner
        elif response == 5:
            meal = meal_plans[plan_num-1].dessert
        else:
            meal = meal_plans[plan_num-1].snack
        if len(meal.foods) != 0: #For meals that have at least one food in them
            valid = False
            while valid == False: #Repeatedly prompt the user until they choose a valid option
                try:
                    print("Please choose from one of the below options:")
                    print("1. View meal summary")
                    print("2. View number of foods")
                    print("3. View nutritional ranges")
                    print("4. View nutritional stats")
                    response2 = int(input("Which option do you choose? (enter number)"))
                    if response2 < 1 or response2 > 4: #Options out of range must be considered invalid
                        raise ValueError("Option must be a number 1-4")
                    valid = True
                except ValueError as e: #Catch ValueError
                    print("Error: ", e)
            if response2 == 1: #Uses the __str__ override for the Meal object to print a summary for that meal
                print(meal)
            elif response2 == 2: #Uses the __len__ override for the Meal Object to print the number of foods in that meal
                print(f"Number of foods in this meal: {len(meal)}")
            elif response2 == 3: #For each nutritional stat, print the required range for this meal
                stats = ["Calories", "Fat", "Saturated Fat", "Carbohydrates", "Sugar", "Protein", "Dietary Fiber", "Cholesterol", "Sodium"]
                for stat in stats:
                    print(f"{stat}: {meal.get_nutritional_range(stat)}")
            else: #Calls the get_all_nutritional_stats method to print the numerical values for each nutritional stat
                meal.get_all_nutritional_stats()
        else: #If the meal doesn't have any foods, let the user know and end the function run
            print("This meal does not have any foods that meet your nutritional requirements")
#view_recipe_inputs
def view_recipe_inputs(recipes):
    """
        Provides the user with prompts to enter which recipe and what details they want to view, and prints these details.
    
        Parameters:
    
        recipes (list of Recipes): a list of all recipes the user has created so far.
        """
    if len(recipes) == 0: #If the user has not created any recipes yet, let them know and return prematurely
        print("No recipes to view at this time.")
        return None
    valid = False
    while valid == False: #Repeatedly prompt the user to choose a recipe until they type a valid option
        valid = False
        while valid == False:
            try:
                print("Here are your existing recipes:")
                for i in range(len(recipes)):
                    print(f"{i+1}. {recipes[i].recipe_name}")
                r_num = int(input("Which recipe do you choose? (Enter number)"))
                if r_num < 1 or r_num > len(recipes): #Any options out of range are considered invalid
                    raise ValueError
                recipe = recipes[r_num-1]
                valid = True
            except ValueError as e: #Catch value error
                print("Error: Option must be a number between 1 and the number of recipes, inclusive")
    valid = False
    while valid == False: #Repeatedly prompt the user to choose an option until they type a valid number
        try:
            print("Please choose from one of the below options:")
            print("1. Rename Recipe")
            print("2. View Recipe Summary")
            print("3. View number of ingredients")
            print("4. View nutritional ranges")
            print("5. View ingredient amounts")
            response = int(input("Which option do you choose?"))
            if response < 1 or response > 5: #Any options out of range should be considered invalid
                raise ValueError("Option must be a number 1-5")
            valid = True
        except ValueError as e: #Catch value error
            print("Error: ", e)
    if response == 1: #Repeatedly prompt the user until they type a non-empty name
        recipe_name = ""
        while len(recipe_name.strip()) == 0:
            recipe_name = input("What would you like to call your recipe?")
            recipe.rename_recipe(recipe_name) #Update the recipe name
    elif response == 2: #Uses the Recipe __str__ override to print a summary of the recipe
        print(recipe)
    elif response == 3: #Uses the Recipe __len__ override to print the number of foods in the recipe
        print(f"Number of ingredients in this recipe: {len(recipe)}")
    elif response == 4: #For each nutritional stat, print the required range 
        stats = ["Calories", "Fat", "Saturated Fat", "Carbohydrates", "Sugar", "Protein", "Dietary Fiber", "Cholesterol", "Sodium"]
        for stat in stats:
            print(f"{stat}: {recipe.get_nutritional_range(stat)}")
    else: #For each ingredient, print the amount in grams the user specified
        for food in recipe.foods:
            print(f"{food}: {recipe.get_food_amount(food)} grams")

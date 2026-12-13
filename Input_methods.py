import Classes

def inputs_helper(mealtype, stat):
    valid = False
    while valid == False:
        response = input(f"Please enter your range for {stat} in your {mealtype}")
        if response.lower().strip() != 'low' and response.lower().strip() != 'medium' and response.lower().strip() != 'high':
            print("Response must be either low, medium, or high")
        else:
            valid = True
    return response

def meal_inputs(mealtype):
    """
    Provides the user with prompts to enter their nutritional range preferences, with proper exception handling. Returns these range preferences for each category to be passed in as input to the create function. 
    """
    print("What type of meal would you like to eat?")

    # Assertion error for calories
    valid = False
    while valid == False:
        try:
            range = input("Please enter your range for calories in your meal:")
            assert nutrition_range == "low"
            valid = True
        except AssertionError as a:
            print("hi", a)

    print("Please enter your nutritional range preferences for your {mealtype} in terms of 'low', 'medium', and 'high'.")
    print("Please enter your range for calories in your {mealtype}")
    low, medium, high = input().split

    print("Please enter your range for sodium in your {mealtype}")
    low, medium, high = input().split
    
    valid = False
    while valid == False:
        try:
            range = input("Please enter your range for sodium in your meal:")
            assert nutrition_range == "low"
            valid = True
        except AssertionError as a:
            print("hi", a)

    print("Please enter your range for carbohydrates in your {mealtype}")
    low, medium, high = input().split

    print("Please enter your range for calories in your {mealtype}")
    low, medium, high = input().split

def recipe_inputs():
    """
    Provides the user with prompts to enter their nutritional range preferences, foods, food amounts, and recipe name, with proper exception handling. Returns the range preferences, foods, and food amounts to be passed in as input to the create function. 
    """
    print("Please enter your nutritional range preferences for your recipe. Please enter either low, medium, or high for each nutritional stat.")
    stat_inputs = []
    stats =["Calories", "Fat", "Saturated Fat", "Carbohydrates", "Sugar", "Protein", "Dietary Fiber", "Cholesterol", "Sodium"]
    for stat in stats:
        stat_inputs.append(inputs_helper("recipe", stat))
    foods_and_amounts = {}
    while True:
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
                    amount = int(input("Please type the amount of the ingredient, in grams, you want in the recipe"))
                    if amount <= 0:
                        raise ValueError()
                    valid = True
                except ValueError as e:
                    print("Error: Amount must be a non-zero, non-negative number")
            foods_and_amounts[food] = amount 
    recipe_name = ""
    while len(recipe_name.strip()) == 0:
        recipe_name = input("What would you like to call your recipe?")
    return stat_inputs, foods_and_amounts, recipe_name
            
def view_meal_plan_inputs(meal_plans):
    """
    Provides the user with prompts to enter which meal plan and what details they want to view.
    """
    if meal_plans.length == 0:
        print("No meal plans to view at this time.")
        return None
    valid = False
    while valid == False:
        try:
            print("Here are your existing meal plans:")
            for i in range(len(meal_plans)):
                print(f"{i+1}. {meal_plans[i].meal_plan_name}")
            plan_num = int(input("Which meal plan do you choose? (Enter number)"))
            if plan_num < 1 or plan_num > len(meal_plans):
                raise ValueError
            print(meal_plans[i])
            valid = True
        except ValueError as e:
            print("Error: Option must be a number 1-5")
    valid = False
    while valid == False:
        try:
            print("Please choose from the below options:")
            print("1. Rename your meal plan")
            print("2. View details about your breakfast")
            print("3. View details about your lunch")
            print("4. View details about your dinner")
            print("5. View details about your dessert")
            print("6. View details about your snack")
            response = int(input("Which meal plan do you choose? (enter number)"))
            if response < 1 or response > 6:
                raise ValueError("Option must be a number 1-6")
            valid = True
        except ValueError as e:
            print("Error: ", e)
    meal = ""
    if response == 1:
        meal_plan_name = ""
        while len(meal_plan_name.strip()) == 0:
            meal_plan_name = input("What would you like to call your meal plan?")
        meal_plans[plan_num-1].rename_meal_plan(meal_plan_name)
    else:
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
        valid = False
        while valid == False:
            try:
                print("Please choose from one of the below options:")
                print("1. View meal summary")
                print("2. View number of foods")
                print("3. View nutritional ranges")
                print("4. View nutritional stats")
                response2 = int(input("Which option do you choose? (enter number)"))
                if response2 < 1 or response2 > 4:
                    raise ValueError("Option must be a number 1-6")
                valid = True
            except ValueError as e:
                print("Error: ", e)
        if response2 == 1:
            print(meal)
        elif response2 == 2:
            print(f"Number of foods in this meal: {len(meal)}")
        elif response2 == 3:
            stats = ["Calories", "Fat", "Saturated Fat", "Carbohydrates", "Sugar", "Protein", "Dietary Fiber", "Cholesterol", "Sodium"]
            for stat in stats:
                print(f"{stat}: {meal.get_nutritional_range(stat)}")
        else:
            meal.get_all_nutritional_stats()
def view_recipe_inputs(recipes):
    """
    Provides the user with prompts to enter which recipe and what details they want to view
    """
    if recipes.length == 0:
        print("No recipes to view at this time.")
        return None
    valid = False
    while valid == False:
        valid = False
        while valid == False:
            try:
                print("Here are your existing recipes:")
                for i in range(len(recipes)):
                    print(f"{i+1}. {recipes[i].recipe_name}")
                r_num = int(input("Which recipe do you choose? (Enter number)"))
                if r_num < 1 or r_num > len(recipes):
                    raise ValueError
                recipe = recipes[r_num-1]
                valid = True
            except ValueError as e:
                print("Error: Option must be a number 1-5")
        try:
            print("Please choose from one of the below options:")
            print("1. Rename Recipe")
            print("2. View Recipe Summary")
            print("3. View number of ingredients")
            print("4. View nutritional ranges")
            print("5. View nutritional stats")
            print("6. View ingredient amounts")
            response = int(input("Which option do you choose?"))
            if response < 1 or response > 6:
                raise ValueError("Option must be a number 1-6")
            
            valid = True
        except ValueError as e:
            print("Error: ", e)
    if response == 1:
        recipe_name = ""
        while len(recipe_name.strip()) == 0:
            recipe_name = input("What would you like to call your recipe?")
            recipe.rename_recipe(recipe_name)
    elif response == 2:
        print(recipe)
    elif response == 3: 
        print(f"Number of ingredients in this recipe: {len(recipe)}")
    elif response == 4:
        stats = ["Calories", "Fat", "Saturated Fat", "Carbohydrates", "Sugar", "Protein", "Dietary Fiber", "Cholesterol", "Sodium"]
        for stat in stats:
            print(f"{stat}: {recipe.get_nutritional_range(stat)}")
    elif response == 5:
        recipe.get_all_nutritional_stats()
    else:
        for food in recipe.foods:
            print(f"{food}: {recipe.get_food_amount(food)} grams")

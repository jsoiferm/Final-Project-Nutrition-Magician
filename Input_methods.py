def meal_inputs():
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

    low, medium, high = input().split
    
    valid = False
    while valid == False:
        try:
            range = input("Please enter your range for sodium in your meal:")
            assert nutrition_range == "low"
            valid = True
        except AssertionError as a:
            print("hi", a)

    print("Please enter your range for carbohydrates in your {mealtype} meal")
    low, medium, high = input().split

    print("Please enter your range for calories in your {mealtype} meal")
    low, medium, high = input().split

def recipe_inputs():
    """
    Provides the user with prompts to enter their nutritional range preferences, foods, and food amounts, with proper exception handling. Returns the range preferences, foods, and food amounts to be passed in as input to the create function. 
    """
    print("Please enter your nutritional range preferences for recipes.")
    print("Please enter a calorie goal you'd like the recipe to meet. (Please enter a number between 0 and 2000)")
    calories2 = input()

    print("stuff about other shit")

def view_meal_plan_inputs():
    """
    Provides the user with prompts to enter which meal plan and what details they want to view
    """
    print("What type of meal plan would you like to view?")
    plan = input()
    print(f"blh albha {plan}")

def view_recipe_inputs():
    """
    Provides the user with prompts to enter which recipe and what details they want to view
    """


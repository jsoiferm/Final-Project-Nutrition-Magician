# classes.py
"""
This module defines all classes used in the program. It provides definitions for Meal, Recipe, Meal_Plan, and Food.
Module name: classes.py
"""
#Meal
class Meal:
    """
    A class that defines a meal object. 
    Attributes: Meal_type (breakfast, lunch, dinner, dessert, or snack), nutritional_requirements (a dictionary specifying the required range for each nutritional stat), and Foods (an aray of food objects.)
    Methods: __init__, __str__, __len__, get_nutritional_range(stat), get_all_nutritional_stats()
    """
    def __init__(self, meal_type, nutritional_requirements, foods): #Initializer method
        self.meal_type = meal_type
        self.nutritional_requirements = nutritional_requirements
        self.foods = foods
    #print method
    def __str__(self):
        foods_str = ""
        if len(self.foods) == 0: #If there are no foods, print that no foods met the nutritional requirements
            foods_str = "No foods met your nutrition requirements for this meal"
        for food in self.foods: #Otherwise, add each food name to the string representation, with commas separating each food
            if self.foods.index(food) != self.foods.index(self.foods[len(self.foods)-1]):
                foods_str+=food.food_name+", "
            else:
                foods_str+=food.food_name
        return f"Your {self.meal_type} has the following foods: {foods_str}" #Give a quick summary of the foods in the meal
    def get_nutritional_range(self, stat): #Gives the required range for the specified nutritional stat
        return self.nutritional_requirements[stat]  
    def get_all_nutritional_stats(self): #Calls the __str__ method for each Food object, which prints all stats for that food
        for food in self.foods:
            print(food)
    def __len__(self): #The length of a meal is the number of foods in that meal
        return len(self.foods)
#Recipe
class Recipe(Meal):
    """
    A subclass of meal that defines a recipe object. Recipes inherit attributes from meal that pertain to both types of objects. A recipe is a meal that also has a name and amounts.
    Attributes: All attributes from Meal as well as recipe_name (string) and amounts (numbers)
    Methods: All methods from Meal as well as it's own __init__, __str__, get_food_amount(food), and rename_recipe(new_name)
    """
    def __init__(self, nutritional_requirements, foods, recipe_name, amounts): #Initializer method
        super().__init__("recipe", nutritional_requirements, foods) #Inherit these attributes from the Meal class
        self.recipe_name = recipe_name
        self.amounts = amounts
    def __str__(self): #Prints each of the ingredients in the recipe in a concise and readable format
        foods_str = "\n"
        for i in range(len(self.foods)):
            foods_str+=f"{self.amounts[i]} g of {self.foods[i]}\n"
        return f"Your recipe {self.recipe_name} has the following ingredients: {foods_str}"
    def get_food_amount(self, food): #Takes in a food and returns the amount, in grams, specified for that food in the recipe
        index = self.foods.index(food)
        return self.amounts[index]
    def rename_recipe(self, new_name): #Renames the recipe to the new_name field
        self.recipe_name = new_name
#MealPlan
class MealPlan:
    """
    A class representing an entire meal plan. Contains instances of the Meal class as component attributes. 
    Attributes: breakfast (type Breakfast), lunch (type Lunch), dinner (type Dinner), snack (type Snack), dessert (type Dessert), meal_plan_name (string) 
    Methods: __init__, __str__, rename_meal_plan(new_name) 
    """
    def __init__(self, breakfast, lunch, dinner, dessert, snack, meal_plan_name): #Intializer method
        self.breakfast = breakfast
        self.lunch = lunch
        self.dinner = dinner
        self.dessert = dessert
        self.snack = snack
        self.meal_plan_name = meal_plan_name
    def __str__(self): #For each meal, format the foods as a concise and readable string. If there are no foods, print that none of the foods meet the nutritional requirements. 
        breakfast_foods_str = ""
        if len(self.breakfast.foods) == 0:
            breakfast_foods_str = "No breakfast foods met your nutrition requirements"
        for food in self.breakfast.foods:
            if self.breakfast.foods.index(food) != self.breakfast.foods.index(self.breakfast.foods[len(self.breakfast.foods)-1]):
                breakfast_foods_str+=food.food_name+", "
            else:
                breakfast_foods_str+=food.food_name
        lunch_foods_str = ""
        if len(self.lunch.foods) == 0:
            lunch_foods_str = "No lunch foods met your nutrition requirements"
        for food in self.lunch.foods:
            if self.lunch.foods.index(food) != self.lunch.foods.index(self.lunch.foods[len(self.lunch.foods)-1]):
                lunch_foods_str+=food.food_name+", "
            else:
                lunch_foods_str+=food.food_name
        dinner_foods_str = ""
        if len(self.dinner.foods) == 0:
            dinner_foods_str = "No dinner foods met your nutrition requirements"
        for food in self.dinner.foods:
            if self.dinner.foods.index(food) != self.dinner.foods.index(self.dinner.foods[len(self.dinner.foods)-1]):
                dinner_foods_str+=food.food_name+", "
            else:
                dinner_foods_str+=food.food_name
        snack_foods_str = ""
        if len(self.snack.foods) == 0:
            snack_foods_str = "No snack foods met your nutrition requirements"
        for food in self.snack.foods:
            if self.snack.foods.index(food) != self.snack.foods.index(self.snack.foods[len(self.snack.foods)-1]):
                snack_foods_str+=food.food_name+", "
            else:
                snack_foods_str+=food.food_name
        dessert_foods_str = ""
        if len(self.dessert.foods) == 0:
            dessert_foods_str = "No dessert foods met your nutrition requirements"
        for food in self.dessert.foods:
            if self.dessert.foods.index(food) != self.dessert.foods.index(self.dessert.foods[len(self.dessert.foods)-1]):
                dessert_foods_str+=food.food_name+", "
            else:
                dessert_foods_str+=food.food_name
        return f"Your meal plan {self.meal_plan_name}: \nBreakfast: {breakfast_foods_str}\nLunch: {lunch_foods_str}\nDinner: {dinner_foods_str}\nDessert: {dessert_foods_str}\nSnack: {snack_foods_str}"
    def rename_meal_plan(self, new_name): #Rename the meal plan to new_name
        self.meal_plan_name = new_name
#Food
class Food:
    """
    A class representing a single food. 
    Attributes: Caloric Value (float), Fat (float), Saturated Fat (float), Carbohydrates (float), Sugar (float), Protein (float), Dietary Fiber (float), Cholesterol (float), Sodium (float), and meal_type (Breakfast, Lunch, Dinner, Dessert, or Snack). 
    Methods: __init__, __str__, __eq__, __lt__
    """
    def __init__(self, food_name, meal_type, caloric_value, fat, saturated_fat, carbohydrates, sugar, protein, dietary_fiber, cholesterol, sodium): #Initializer method
        self.food_name = food_name
        self.caloric_value = caloric_value
        self.fat = fat
        self.saturated_fat = saturated_fat
        self.carbohydrates = carbohydrates
        self.sugar = sugar
        self.protein = protein
        self.dietary_fiber = dietary_fiber
        self.cholesterol = cholesterol
        self.sodium = sodium
        self.meal_type = meal_type
    def __str__(self): #Prints the food name and each nutritional stat in a concise and readable format
        return f'Food: {self.food_name}\nStats (per 100 grams):\nCaloric Value: {self.caloric_value}\nFat: {self.fat}\nSaturated Fat: {self.saturated_fat}\nCarbohydrates: {self.carbohydrates}\nSugar: {self.sugar}\nProtein: {self.protein}\nDietary Fiber: {self.dietary_fiber}\nCholesterol: {self.cholesterol}\nSodium: {self.sodium}'
    #Overrides the = and < operators so that np.unique functions as intended in the create function
    def __eq__(self, other):
        return self.food_name == other.food_name
    def __lt__(self, other):
        return self.food_name < other.food_name

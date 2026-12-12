class Meal:
    """
    a class representing a meal. Attributes: Meal_type (breakfast, lunch, dinner, dessert, or snack), nutritional_requirements (a dictionary specifying the required range for each nutritional stat), Foods (string array), nutritional_stats (a dictionary specifying the value for each nutritional stat) Methods: __init__, __str__, get_meal_type, get_nutritional_stat(stat), get_nutritional_range(stat), get_all_nutritional_stats()
    """
    def __init__(self, meal_type, nutritional_requirements, foods):
        self.meal_type = meal_type
        self.nutritional_requirements = nutritional_requirements
        self.foods = foods
    def __str__(self):
        foods_str = ""
        for food in self.foods:
            foods_str+=food.name+" "
        return f"Your {self.meal_type} has the following foods: {foods_str}"
    def get_nutritional_stat(self, food, stat):
        index = self.foods.index(food)
        if stat == "caloric_value":
            return self.foods[index].caloric_value
        elif stat == "fat":
            return self.foods[index].fat
        elif stat == "saturated_fat":
            return self.foods[index].saturated_fat
        elif stat == "carbohydrates":
            return self.foods[index].carbohydrates
        elif stat == "sugar":
            return self.foods[index].sugar
        elif stat == "protein":
            return self.foods[index].protein
        elif stat == "dietary_fiber":
            return self.foods[index].dietary_fiber
        elif stat == "cholesterol":
            return self.foods[index].cholesterol
        else:
            return self.foods[index].sodium
    def get_nutritional_range(self, stat):
        return self.nutritional_requirements[stat]  
    def get_all_nutritional_stats(self):
        for food in self.foods:
            print(food)
    def get_nutritional_stats(self, food):
        print(food)
    def __len__(self):
        return len(self.foods)
class Recipe(Meal):
    """
    a subclass of meal representing a recipe. Attributes: recipe_name (user-inputted string), nutritional_requirements (a dictionary specifying the required range for each nutritional stat), Foods (dictionary {string: int}, overrides the Food attribute of the parent class and includes amounts of the foods), nutritional_stats (a dictionary specifying the value for each nutritional stat) Methods: __init__, __str__, get_recipe_name, get_nutritional_stat(stat), get_nutritional_range(stat), get_all_nutritional_stats, get_food_amount(food), rename_recipe(new_name), __len__
    """
    def __init__(self, meal_type, nutritional_requirements, foods, recipe_name, amounts):
        super().__init__(meal_type, nutritional_requirements, foods)
        self.recipe_name = recipe_name
        self.amounts = amounts
    def __str__(self):
        foods_str = ""
        for i in range(len(self.foods)):
            foods_str+=f"{self.amounts[i]} of {self.foods[i]}/n"
        return f"Your recipe {self.recipe_name} has the following ingredients: {foods_str}"
    def get_food_amount(self, food):
        index = self.foods.index(food)
        return self.amounts[index]
    def rename_recipe(self, new_name):
        self.recipe_name = new_name
class Meal_Plan:
    """
    A class representing an entire meal plan. Contains instances of the Meal class as component attributes. Attributes: breakfast (type Breakfast), lunch (type Lunch), dinner (type Dinner), snack (type Snack), dessert (type Dessert), meal_plan_name (string) Methods: all meal methods for each meal, rename_meal_plan(new_name), get_meal_plan_name(). 
    """
    def __init__(self, breakfast, lunch, dinner, dessert, snack, meal_plan_name):
        self.breakfast = breakfast
        self.lunch = lunch
        self.dinner = dinner
        self.dessert = dessert
        self.snack = snack
        self.meal_plan_name = meal_plan_name
    def __str__(self):
        breakfast_foods_str = ""
        for food in self.breakfast.foods:
            breakfast_foods_str+=food.name+" "
        lunch_foods_str = ""
        for food in self.lunch.foods:
            lunch_foods_str+=food.name+" "
        dinner_foods_str = ""
        for food in self.dinner.foods:
            dinner_foods_str+=food.name+" "
        snack_foods_str = ""
        for food in self.snack.foods:
            snack_foods_str+=food.name+" "
        dessert_foods_str = ""
        for food in self.dessert.foods:
            dessert_foods_str+=food.name+" "
        return f"Your meal plan {self.meal_plan_name}: \nBreakfast: {breakfast_foods_str}\nLunch: {lunch_foods_str}\nDinner: {dinner_foods_str}\nDessert: {dessert_foods_str}\nSnack: {snack_foods_str}"
    def rename_meal_plan(self, new_name):
        self.meal_plan_name = new_name
class Food:
    """
    A class representing a single food. Attributes: Caloric Value, Fat, Saturated Fat, Carbohydrates, Sugar, Protein, Dietary Fiber, Cholesterol, Sodium, and meal_type (Breakfast, Lunch, Dinner, Dessert, or Snack). Methods: __init__, __str__, getters for each nutritional value, get_meal_type
    """
    def __init__(self, food_name, meal_type, caloric_value, fat, saturated_fat, carbohydrates, sugar, protein, dietary_fiber, cholesterol, sodium):
        self.name = food_name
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
    def __str__(self):
        return f'Food: {self.food.name}\nStats (per 100 grams):\nCaloric Value: {self.food.caloric_value}\nFat: {self.food.fat}\nSaturated Fat: {self.food.saturated_fat}\nCarbohydrates: {self.food.carbohydrates}\nSugar: {self.food.sugar}\nProtein: {self.food.protein}\nDietary Fiber: {self.food.dietary_fiber}\nCholesterol: {self.food.cholesterol}\nSodium: {self.food.sodium}'
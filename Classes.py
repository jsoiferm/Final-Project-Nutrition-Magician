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
        if len(self.foods) == 0:
            foods_str = "No foods met your nutrition requirements for this meal"
        for food in self.foods:
            if self.foods.index(food) != self.foods.index(self.foods[len(self.foods)-1]):
                foods_str+=food.food_name+", "
            else:
                foods_str+=food.food_name
        return f"Your {self.meal_type} has the following foods: {foods_str}"
    def get_nutritional_range(self, stat):
        return self.nutritional_requirements[stat]  
    def get_all_nutritional_stats(self):
        for food in self.foods:
            print(food)
    def __len__(self):
        return len(self.foods)
class Recipe(Meal):
    """
    a subclass of meal representing a recipe. Attributes: recipe_name (user-inputted string), nutritional_requirements (a dictionary specifying the required range for each nutritional stat), Foods (dictionary {string: int}, overrides the Food attribute of the parent class and includes amounts of the foods), nutritional_stats (a dictionary specifying the value for each nutritional stat) Methods: __init__, __str__, get_recipe_name, get_nutritional_stat(stat), get_nutritional_range(stat), get_all_nutritional_stats, get_food_amount(food), rename_recipe(new_name), __len__
    """
    def __init__(self, nutritional_requirements, foods, recipe_name, amounts):
        super().__init__("recipe", nutritional_requirements, foods)
        self.recipe_name = recipe_name
        self.amounts = amounts
    def __str__(self):
        foods_str = "\n"
        for i in range(len(self.foods)):
            foods_str+=f"{self.amounts[i]} g of {self.foods[i]}\n"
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
    def rename_meal_plan(self, new_name):
        self.meal_plan_name = new_name
class Food:
    """
    A class representing a single food. Attributes: Caloric Value, Fat, Saturated Fat, Carbohydrates, Sugar, Protein, Dietary Fiber, Cholesterol, Sodium, and meal_type (Breakfast, Lunch, Dinner, Dessert, or Snack). Methods: __init__, __str__, getters for each nutritional value, get_meal_type
    """
    def __init__(self, food_name, meal_type, caloric_value, fat, saturated_fat, carbohydrates, sugar, protein, dietary_fiber, cholesterol, sodium):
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
    def __str__(self):
        return f'Food: {self.food_name}\nStats (per 100 grams):\nCaloric Value: {self.caloric_value}\nFat: {self.fat}\nSaturated Fat: {self.saturated_fat}\nCarbohydrates: {self.carbohydrates}\nSugar: {self.sugar}\nProtein: {self.protein}\nDietary Fiber: {self.dietary_fiber}\nCholesterol: {self.cholesterol}\nSodium: {self.sodium}'
    def __eq__(self, other):
        return self.food_name == other.food_name
    def __lt__(self, other):
        return self.food_name < other.food_name
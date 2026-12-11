class Meal:
    """
    a class representing a meal. Attributes: Meal_type (breakfast, lunch, dinner, dessert, or snack), nutritional_requirements (a dictionary specifying the required range for each nutritional stat), Foods (string array), nutritional_stats (a dictionary specifying the value for each nutritional stat) Methods: __init__, __str__, get_meal_type, get_nutritional_stat(stat), get_nutritional_range(stat), get_all_nutritional_stats()
    """
class Recipe:
    """
    a subclass of meal representing a recipe. Attributes: recipe_name (user-inputted string), nutritional_requirements (a dictionary specifying the required range for each nutritional stat), Foods (dictionary {string: int}, overrides the Food attribute of the parent class and includes amounts of the foods), nutritional_stats (a dictionary specifying the value for each nutritional stat) Methods: __init__, __str__, get_recipe_name, get_nutritional_stat(stat), get_nutritional_range(stat), get_all_nutritional_stats, get_food_amount(food), rename_recipe(new_name), __len__
    """
class Meal_plan:
    """
    A class representing an entire meal plan. Contains instances of the Meal class as component attributes. Attributes: breakfast (type Breakfast), lunch (type Lunch), dinner (type Dinner), snack (type Snack), dessert (type Dessert), meal_plan_name (string) Methods: all meal methods for each meal, rename_meal_plan(new_name), get_meal_plan_name(). 
    """
class Food:
    """
    A class representing a single food. Attributes: Caloric Value, Fat, Saturated Fat, Carbohydrates, Sugar, Protein, Dietary Fiber, Cholesterol, Sodium, and meal_type (Breakfast, Lunch, Dinner, Dessert, or Snack). Methods: __init__, __str__, getters for each nutritional value, get_meal_type
    """
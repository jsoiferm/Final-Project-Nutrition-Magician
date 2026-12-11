def filter_meal():
    """
    method that filters through the specified array (Breakfast, Lunch, Dinner, Dessert, Snack) based on the user’s specified nutritional needs. The user will be able to choose between the Low, Medium, High, or No Preferences ranges for Caloric Value, Fat, Saturated Fat, Carbohydrates, Sugar, Protein, Dietary Fiber, Cholesterol, and Sodium (we will need to decide what these ranges are). The method will return foods for that meal that fall in the required ranges for all stats.
    """
def verify_recipe():
    """
    Method that takes the foods in a recipe and their amounts and verifies whether the recipe meets all specified dietary requirements. The input will be the foods, the grams of each food, and the specified range for each nutritional stat. The ranges may differ from the Filter_meal ranges, since the amounts are based on literal amounts rather than simply the 100 g definition. This will return a boolean indicating whether the food meets the requirements, as well as an array of which requirements were violated. 
    """
def check_range():
    """
    A helper method that takes a food and a nutritional stat as input and returns the range it belongs to (Low, Medium, High, No Preference)
    """
def calculate_stat_by_food_amount():
    """
    Helper method for Verify_recipe for calculating each nutritional stat based on food amount specified. 
    """
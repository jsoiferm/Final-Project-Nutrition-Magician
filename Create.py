import Verify_Stats
import Classes
def create_meal(meal_type, cal_range, fat_range, sat_fat_range, carbs_range, sugar_range, protein_range, di_fiber_range, chol_range, sodium_range):
    """
    Value Range for each of the nutritional stats and the meal type as input, all in an array. Calls the Filter_meal method from the Verify_Stats module, and allows the user to input which food(s) they want as part of their meal. Returns an instance of a meal object. 
    """
    print("What meal would you like to create?")
    
    Verify_Stats.filter_meal()
def create_recipe():
    """
    Value Range for each of the nutritional stats, the foods, and the amounts of each food as input, all in an array. Calls the food lookup method and verify_recipe method, and prints an error message and returns false if either is violated. Otherwise, returns an instance of a meal object
    """
    #hi

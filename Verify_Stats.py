import Foods_data
import Classes
def filter_meal(arr, cal_need, fat_need, sat_fat_need, carbs_need, sugar_need, protein_need, di_fiber_need, chol_need, sodium_need): #these are "Low", "Medium", or "High", not numbers
    """
    method that filters through the specified array (Breakfast, Lunch, Dinner, Dessert, Snack) based on the user's specified nutritional needs. The user will be able to choose between the Low, Medium, High, or No Preferences ranges for Caloric Value, Fat, Saturated Fat, Carbohydrates, Sugar, Protein, Dietary Fiber, Cholesterol, and Sodium (we will need to decide what these ranges are). The method will return foods for that meal that fall in the required ranges for all stats.
    """
    filtered_arr = []
    for value in arr:
        cal = check_range(value, 'caloric_value')
        fat = check_range(value, 'fat')
        sat_fat = check_range(value, 'saturated_fat')
        carbs = check_range(value, 'carbohydrates')
        sugar = check_range(value, 'sugar')
        protein = check_range(value, 'protein')
        di_fiber = check_range(value, 'dietary_fiber')
        chol = check_range(value, 'cholesterol')
        sodium = check_range(value, 'sodium')
        if cal == cal_need and fat == fat_need and sat_fat == sat_fat_need and carbs == carbs_need and sugar == sugar_need and protein == protein_need and di_fiber == di_fiber_need and chol == chol_need and sodium == sodium_need:
            filtered_arr.append(value)
    print(filtered_arr)
    return filtered_arr

def verify_recipe(recipe, cal_need, fat_need, sat_fat_need, carbs_need, sugar_need, protein_need, di_fiber_need, chol_need, sodium_need):
    """
    Method that takes the foods in a recipe and their amounts and verifies whether the recipe meets all specified dietary requirements. The input will be the foods, the grams of each food, and the specified range for each nutritional stat. The ranges may differ from the Filter_meal ranges, since the amounts are based on literal amounts rather than simply the 100 g definition. This will return a boolean indicating whether the food meets the requirements, as well as an array of which requirements were violated. 
    """
    arr = recipe.foods
    valid = []
    invalid = []
    for value in arr:
            cal = check_range(value, 'caloric_value')
            fat = check_range(value, 'fat')
            sat_fat = check_range(value, 'saturated_fat')
            carbs = check_range(value, 'carbohydrates')
            sugar = check_range(value, 'sugar')
            protein = check_range(value, 'protein')
            di_fiber = check_range(value, 'dietary_fiber')
            chol = check_range(value, 'cholesterol')
            sodium = check_range(value, 'sodium')
            if cal == cal_need and fat == fat_need and sat_fat == sat_fat_need and carbs == carbs_need and sugar == sugar_need and protein == protein_need and di_fiber == di_fiber_need and chol == chol_need and sodium == sodium_need:
                valid.append(True)
            else:
                valid.append(False)
                invalid.append[value]
    for value in valid:
        if valid[value] == False:
            return False
    return True
    

def check_range(food, stat):
    """
    A helper method that takes a food and a nutritional stat as input and returns the range it belongs to (Low, Medium, High)
    """
    if stat == 'caloric_value':
        if food.caloric_value >= 0 and food.caloric_value < 500:
            r = "Low"
        elif food.caloric_value >= 500 and food.caloric_value < 1000:
            r = "Medium"
        elif food.caloric_value >= 1000:
            r = "High"
    elif stat == 'fat':
        if food.fat >= 0 and food.fat < 10:
            r = "Low"
        elif food.fat >= 10 and food.fat < 100:
            r = "Medium"
        elif food.fat >= 100:
            r = "High"
    elif stat == 'saturated_fat':
        if food.saturated_fat >= 0 and food.saturated_fat < 10:
            r = "Low"
        elif food.saturated_fat >= 10 and food.saturated_fat < 100:
            r = "Medium"
        elif food.saturated_fat >= 100:
            r = "High"
    elif stat == 'carbohydrates':
        if food.carbohydrates >= 0 and food.carbohydrates < 20:
            r = "Low"
        elif food.carbohydrates >= 20 and food.carbohydrates < 50:
            r = "Medium"
        elif food.carbohydrates >= 50:
            r = "High"
    elif stat == "sugar":
        if food.sugar >= 0 and food.sugar < 20:
            r = "Low"
        elif food.sugar >= 20 and food.sugar < 50:
            r = "Medium"
        elif food.sugar >= 50:
            r = "High"
    elif stat == "protein":
        if food.protein >= 0 and food.protein < 10:
            r = "Low"
        elif food.protein >= 10 and food.protein < 50:
            r = "Medium"
        elif food.protein >= 50:
            r = "High"
    elif stat == 'dietary_fiber':
        if food.dietary_fiber >= 0 and food.dietary_fiber < 5:
            r = "Low"
        elif food.dietary_fiber >= 5 and food.dietary_fiber < 15:
            r = "Medium"
        elif food.dietary_fiber >= 15:
            r = "High"
    elif stat == 'cholesterol':
        if food.cholesterol >= 0 and food.cholesterol < 50:
            r = "Low"
        elif food.cholesterol >= 50 and food.cholesterol < 100:
            r = "Medium"
        elif food.cholesterol >= 100:
            r = "High"
    elif stat == 'sodium':
        if food.sodium >= 0 and food.sodium < 0.5:
            r = "Low"
        elif food.sodium >= 0.5 and food.sodium < 1.5:
            r = "Medium"
        elif food.sodium >= 1.5:
            r = "High"
    return r
def calculate_stat_by_food_amount(food_amt, stat): #both numebrs here
    """
    Helper method for Verify_recipe for calculating each nutritional stat based on food amount specified. 
    """
    stat_num = (food_amt*stat)/100
    return stat_num
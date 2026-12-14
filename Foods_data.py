import pandas as pd
import Classes

breakfast_array = []
breakfast_names = []
lunch_array = []
lunch_names = []
dinner_array = []
dinner_names = []
dessert_array = []
dessert_names = []
snack_array = []
snack_names = []
all_foods = []

def read_and_store_data():
    """"
    Reads the data from the CSV and returns a Breakfast, Lunch, Dinner, Dessert, and Snack array of Food objects. 
    """
    try:
        fooddoc = pd.read_csv('food_data.csv')
        global all_foods
        global breakfast_array
        global lunch_array
        global dinner_array 
        global dessert_array
        global snack_array
        
        for i in range(fooddoc.shape[0]):
            food_name = str(fooddoc.iloc[i, 0])
            food_type = str(fooddoc.iloc[i, 1])
            calories = float(fooddoc.iloc[i, 2])
            fat = float(fooddoc.iloc[i, 3])
            saturated_fat = float(fooddoc.iloc[i, 4])
            carbs = float(fooddoc.iloc[i, 7])
            sugar = float(fooddoc.iloc[i, 8])
            protein = float(fooddoc.iloc[i, 9])
            dietary_fiber = float(fooddoc.iloc[i, 10])
            cholesterol = float(fooddoc.iloc[i, 11])
            sodium = float(fooddoc.iloc[i, 12])
            food_object = Classes.Food(food_name, food_type, calories, fat, saturated_fat, carbs, sugar, protein, dietary_fiber, cholesterol, sodium)
            
            if food_type == 'Breakfast':
                breakfast_array.append(food_object)
                breakfast_names.append(food_name)
            elif food_type == 'Lunch':
                lunch_array.append(food_object)
                lunch_names.append(food_name)
            elif food_type == 'Dinner':
                dinner_array.append(food_object)
                dinner_names.append(food_name)
            elif food_type == 'Dessert':
                dessert_array.append(food_object)
                dessert_names.append(food_name)
            else:
                snack_array.append(food_object)
                snack_names.append(food_name)
            all_foods = breakfast_array + lunch_array + dinner_array + dessert_array + snack_array
        return
    except FileNotFoundError as e:
        print("Error: ", e)

def food_exists(food):
    """"
    Method for looking up whether a food exists in any of the five arrays. Returns a boolean. 
    """
    global breakfast_array
    global lunch_array
    global dinner_array 
    global dessert_array
    global snack_array
    food = str.lower(food)
    return food in breakfast_names or food in lunch_names or food in dinner_names or food in dessert_names or food in snack_names

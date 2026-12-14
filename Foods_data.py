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

def read_and_store_data():
    """"
    Reads the data from the CSV and returns a Breakfast, Lunch, Dinner, Dessert, and Snack array of Food objects. 
    """
    try:
        fooddoc = pd.read_csv('food_data.csv')
        global breakfast_array
        global lunch_array
        global dinner_array 
        global dessert_array
        global snack_array
        
        for i in range(fooddoc.shape[0]):
            food_name = str(fooddoc.iloc[i, 0])
            food_type = str(fooddoc.iloc[i, 1])
            calories = str(fooddoc.iloc[i, 2])
            fat = str(fooddoc.iloc[i, 3])
            saturated_fat = str(fooddoc.iloc[i, 4])
            carbs = str(fooddoc.iloc[i, 7])
            sugar = str(fooddoc.iloc[i, 8])
            protein = str(fooddoc.iloc[i, 9])
            dietary_fiber = str(fooddoc.iloc[i, 10])
            cholesterol = str(fooddoc.iloc[i, 11])
            sodium = str(fooddoc.iloc[i, 12])
            food_object = Classes.Food(food_name, food_type, calories, fat, saturated_fat, carbs, sugar, protein, dietary_fiber, cholesterol, sodium)
            
            if food_type == 'Breakfast':
                breakfast_array.append(food_object.food)
                breakfast_names.append(food_name)
            elif food_type == 'Lunch':
                lunch_array.append(food_object.food)
                lunch_names.append(food_name)
            elif food_type == 'Dinner':
                dinner_array.append(food_object.food)
                dinner_names.append(food_name)
            elif food_type == 'Dessert':
                dessert_array.append(food_object.food)
                dessert_names.append(food_name)
            else:
                snack_array.append(food_object.food)
                snack_names.append(food_name)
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

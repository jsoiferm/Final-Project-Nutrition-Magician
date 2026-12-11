import pandas as pd

def read_and_store_data():
    """"
    Reads the data from the CSV and returns a Breakfast, Lunch, Dinner, Dessert, and Snack array of Food objects. 
    """
    with open('food_data.csv', newline='') as csvfile:
        fooddoc = pd.read_csv(csvfile)
        breakfast_array = []
        lunch_array = []
        dinner_array = []
        dessert_array = []
        snack_array = []
        for row in fooddoc: # change row names as needed these are just default names
            food_name = row['food']
            food_type = row['type']

            calories = int(row['Caloric Value'])
            fat = float(row['Fat']) # nova reference
            saturated_fat = float(row['Saturated Fats'])
            carbs = float(row['Carbohydrates'])
            sugar = float(row['Sugars'])
            protein = float(row['Protein'])
            dietary_fiber = float(row['Dietary Fiber'])
            cholesterol = float(row['Cholesterol'])
            sodium = float(row['Sodium'])

            food_object = (food_name, food_type, calories, fat, saturated_fat, carbs, sugar, protein, dietary_fiber, cholesterol, sodium)
            if food_type == 'Breakfast':
                breakfast_array.append(food_object)
            elif food_type == 'Lunch':
                lunch_array.append(food_object)
            elif food_type == 'Dinner':
                dinner_array.append(food_object)
            elif food_type == 'Dessert':
                dessert_array.append(food_object)
            elif food_type == 'Snack':
                snack_array.append(food_object)

    return breakfast_array, lunch_array, dinner_array, dessert_array, snack_array

def food_exists():
    """"
    Method for looking up whether a food exists in any of the five arrays. Returns a boolean. 
    """
    pass

# foods = read_and_store_data()
# for food in foods:
#     print(food)
# Final-Project-Nutrition-Magician
Repository for the food recommendation system Nutrition Magician. Contributors are Jared Soiferman (jsoiferm), Sofia Stoeckel (sostoeckel), and Alex Nemirovsky (alexn41).

## Project Description
Nutrition Magician is a script that can help the user determine what to eat based on their nutritional needs. The program allows the user to either get a suggested meal plan from their nutritional requirements, create a recipe that meets their nutritional requirements, or view various details about their meal plans and recipes and change the names of these if they choose to. 

## Project File/Module Structure

Please take note of the following modules:

- classes.py: Defines the four classes Meal, Recipe, MealPlan, and Food used throughout the program
- create.py: Functions for creating meals and recipes
- foods_data.py: Functions for reading and storing data into organized lists based on meal type, as well as for searching for a food
- input_methods.py: Functions that display user input prompts, as well as various details about recipes and meals
- verify_stats.py: Functions used to verify foods and recipes to determine if they meet nutritional requirements

Additionally, the test_check_range.py and test_food_exists.py modules can be run directly as our two test case files for testing these two functions. Finally, the food_data.csv file is the food data that is being read in our program, and the main.ipynb is our main Jupyter Notebook file for running the program. 

NOTE: AI was used to generate the meal type category for all of the foods in the dataset (breakfast, lunch, dinner, dessert, or snack). AI was also used to determine the low, medium, and high range values for each nutritional stat in the dataset. All other data is from the following dataset:

[Food Nutrition Dataset](https://www.kaggle.com/datasets/utsavdey1410/food-nutrition-dataset?resource=download) 

## Dependencies/Environments/Libraries

If the following libraries are not already installed, please install them. Download Pandas using the instructions on the [Pandas site](https://pandas.pydata.org/docs/getting_started/install.html), download NumPy using the instructions on the [NumPy site](https://numpy.org/install/), and download pytest using the instructions on the [Pytest site](https://docs.pytest.org/en/stable/getting-started.html). Please make sure your Python is installed and fully up to date by running the command: python --version (for Windows and Mac), or an alternative if that doesn't work: python3 --version (for Mac or Linux). Make sure to also have Jupyter notebook installed, instructions on the [Jupyter site](https://jupyter.org/install) on how to do that.

Jupyter Notebook Kernel Information: 3.14.6 | packaged by Anaconda, Inc. | (main, Jul  9 2026, 14:29:05) [MSC v.1942 64 bit (AMD64)]

## How the Project Requirements are Met

Part 1:

1. Classes are Meal, Food, Recipe, and MealPlan. The Meal and Recipe classes have an inheritance relationship; the Meal class is the parent class of Recipe, since Recipe "is a" meal that has additional attributes like amounts and name. The MealPlan class also has Meal objects as composite attributes.
2. Our program contains far more than two functions that contribute directly to solving the identified problem. For example, see the verify_stats module for functions that filter through foods based on nutritional requirements and check recipes for invalid foods.
3. We use NumPy for an easy way of finding the unique elements in the NumPy array, Pandas for reading the food/nutritional data into a dataframe object, and Pytest for our test cases.
4. See the foods_data module for exception handling for if the csv file is missing, and the input_methods and main files for handling input value exceptions. Our PyTest cases can be found in the test_check_range.py and test_food_exists.py modules.
5. Our foods_data module has a function that reads from the food_data.csv file.
6. Our program has many more than two loops and many more than two if statements.
7. We use lists and dictionaries and mutable types, and immutable types include string, int, and float.
8. Our classes uses __str__(), __len__(), __eq__(), and __lt__()
9. Proper docstrings, header information, and meaningful comments can be found for all modules, classes, and functions.
10. __name__ is used in our test cases to run the tests within the same script.

Part 2:

1. See line 86 of create.py for List Comprehension (foods_no_exist)
2. create.py uses the built in random module
3. In verify_stats.py, the filter_meal function uses the special filter function on line 44
4. Our test cases use the @fixture decorators for providing test data

Grading Rubrics:

- The program executes successfully and produces correct results for inputs, including edge cases, and handles invalid inputs and errors. For instance, users cannot type a numbered option that is out of range, invalid nutritional ranges are not accepted, empty inputs for names are not accepted, etc.
- Our program has the expected program structure, descriptive names that follow conventions with clear and consistent formatting, and a logical program flow that avoids unnecessary complexity and duplication.

## Instructions on How to Run (Applies to both Windows and Mac)

Once you have all specified libraries as well as Python and Jupyter Notebook installed and up-to-date, download the repository files as a .zip file (click the "<> Code" dropdown right above the files, on the right, downloading the .zip should be the last option in that menu). When the repository has been downloaded, navigate to the directory you downloaded the file to (most likely your Downloads) and unzip the file into a directory you can easily find.

Under "files" in Jupyter Notebook, navigate to the directory you unzipped the project into through the "files" section. Ensure that ALL files listed in above the Project Files/Module Structure section are present, and click on the file "main.ipynb". Once you have this file open, run it by hovering on "Kernel" in the top left, then clicking on "Restart kernel and run all cells...". Make sure to restart the kernel prior to each time you run the program. From here, just follow the instructions given in the prompts that appear below the second cell, and enter a number corresponding to an option in the menu to get started. To stop execution, type "5" when the main menu appears. 

To run the test cases, open the same folder that you unzipped the project into in VS Code. Click on either test_check_range.py or test_food_exists.py, and click the play button at the top right corner. 

## Sample Nutritional Stat Values that Give Foods for All 5 Meals (for easy, dynamic testing)

1. All low
2. All low, except medium sodium
3. All low, except sugar medium
4. Low calories, medium fat, medium saturated fat, all other stats low
5. High calories, high fat, high saturated fat, all other stats low

NOTE: To see foods that can be inputted for recipes, you can open the food_data.csv, which lists all foods in the dataset. 

## Group Members

1. Alex Nemirovsky- anemirov@stevens.edu, 20023805
2. Jared Soiferman- jsoiferm@stevens.edu, 20010419
3. Sofia Stoeckel- sstoecke@stevens.edu, 20023554

## Group Contributions

- Alex- verify_stats module, Pytests, general debugging and fixes, testing
- Jared- classes and create module, main file, fixing other modules, testing
- Sofia- foods_data module, input_methods module, video script, general debugging

NOTE: a lot of the code was written collaboratively, with frequent discussion throughout our time working on the project.

## Project Video

[Link to our project video](https://youtu.be/C7zEEup3C8g) 




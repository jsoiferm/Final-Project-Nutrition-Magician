# test_food_exists.py
"""
This module defines pytest test cases for the food_exists function.
"""
import pytest
import foods_data

foods_data.read_and_store_data()

#Defining data to test with using the fixture decorator
@pytest.fixture
def sampledata1():
    return 'corn dog'

@pytest.fixture
def sampledata2():
    return 'iphone'

#asserting test values are equal to actual values
def test_check_range(sampledata1, sampledata2):
    assert foods_data.food_exists(sampledata1) == True
    assert foods_data.food_exists(sampledata2) == False

print('Beginning of the test.\n')

#Calling pytest using __name__ == "__main__"
if __name__ == "__main__":
    pytest.main(["-v", "test_food_exists.py"])

print('\nEnd of the test.')
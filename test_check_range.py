# test_check_range.py
"""
This module defines pytest test cases for the check_range function.
"""
import pytest
import foods_data
import verify_stats

foods_data.read_and_store_data()

#Defining data to test with using the fixture decorator
@pytest.fixture
def sampledata1():
    return foods_data.breakfast_array[0], 'carbohydrates'

@pytest.fixture
def sampledata2():
    return foods_data.lunch_array[0], 'dietary_fiber'

@pytest.fixture
def sampledata3():
    return foods_data.dinner_array[0], 'caloric_value'

#asserting test values are equal to actual values
def test_check_range(sampledata1, sampledata2, sampledata3):
    assert verify_stats.check_range(sampledata1[0], sampledata1[1]) == 'Low'
    assert verify_stats.check_range(sampledata2[0], sampledata2[1]) == 'Low'
    assert verify_stats.check_range(sampledata3[0], sampledata3[1]) == 'Low'

print('Beginning of the test.\n')

#Calling pytest using __name__ == "__main__"
if __name__ == "__main__":
    pytest.main(["-v", "test_check_range.py"])

print('\nEnd of the test.')
# Declaring Variables and Identifying Data Types
from pyscript import display, document

# string
_name = 'Frances Andrea D. Torculas'
# integer
age = 15
# float
height = 157.48 
# list
countries = "[Malaysia, Japan, Netherlands]" 
# boolean
student_type = False
# dictionary
dictionary = "{'color':'Silver', 'car_brand':'Toyota', 'shoe_size':'7',  'best_friend': 'my friend group'}"
# set
fruits = "{'Mango', 'Grapes', 'Watermelon', 'Apple', 'Pear'}"
# tuple
days_of_the_week = "('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')"

document.getElementById('result').innerHTML = f'Hello! My name is {_name} and I am {age} years old. My height is {height} cm. <br><br>Three countries I would love to visit in the future are {countries}. Am I a new student? {student_type}. <br><br>Here are some random stuff! {dictionary}.<br><br>My favorite fruits are {fruits}. Here are the days of the week {days_of_the_week}.'
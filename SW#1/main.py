from pyscript import document

name = "Chan" # String
age = 15 # Integer
height_cm1 = 167 # Integer
travel_list_ = ["Seychelles", "Iceland", "Greece"] # List
student_type = False # Boolean
my_info = {"color": "Pink","car_brand": "Toyota","shoe_size": 7.5,"best_friend": "Mica"} # Dictionary
favorite_fruits = {"Strawberries", "Grapes","Mangoes", "Raspberries", "Lychees"} # Set
days_of_the_week = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday") # Tuple

travel_str = ", ".join(travel_list_)
fruits_str = ", ".join(favorite_fruits)
days_str = ", ".join(days_of_the_week)
info_str = ", ".join([f"{k.replace('_', ' ').title()}: {v}" for k, v in my_info.items()])
student_str = "Yes" if student_type else "No"

output = f"""

<p><strong>Name:</strong> {name}</p>
<p><strong>Age:</strong> {age}</p>
<p><strong>Height:</strong> {height_cm1} cm</p>
<p><strong>Travel List:</strong> {travel_str}</p>
<p><strong>New Student:</strong> {student_str}</p>
<p><strong>My Info:</strong> {info_str}</p>
<p><strong>Favorite Fruits:</strong> {fruits_str}</p>
<p><strong>Days of the Week:</strong> {days_str}</p>

"""

document.querySelector("#output").innerHTML = output
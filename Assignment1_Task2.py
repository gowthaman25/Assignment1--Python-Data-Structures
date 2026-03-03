## Assignment 1 - Python Data Structures 
# Task 2 - Categories(Sets)

categories_set = {}

categories = {"Electronics","Garments","Furnitures"}

# Updating new elements and duplicates removal 

new_Category = ["Plastics","Garments"]

categories.update(new_Category)

unique_set = set(categories)

print("without duplicate", unique_set)

iteam_available = "Plastics" in unique_set

print("Boolean Result for Iteam Available",iteam_available )

print("Number of Items in set", len(unique_set))


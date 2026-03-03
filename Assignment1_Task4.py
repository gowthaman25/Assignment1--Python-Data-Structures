## Assignment 1 - Python Data Structures 

Products = ["Mobile","TV","Mouse","Shirt","Table","Pants"]

new_products = ["Radio","Jockey"]

for item in new_products:
    Products.append(item)

print("New Product list is :",Products )

categories_set = {}

categories = {"Electronics","Garments","Furnitures"}

new_Category = ["Plastics","Garments"]

categories.update(new_Category)

prices = [30000,50000,500,1200,874.50,1600]

#------------------------------------------
# Task 4 Combined Operations

catalog = (Products, prices, categories)

categories_to_products = {"Electronics":["Mobile","TV","Mouse","Radio","Jockey"],"Garments" :["Shirt","Pants"] ,"Furnitures" :["Table"]}

max_category = {}
max_prod = 0

for category, products in categories_to_products.items():
    max_item = len(products)
    if max_item > max_prod:
        max_prod = max_item
        max_category.update({category : products})
        
print("Max no of products are ",max_prod , "and its categories are", max_category)

#------------------------------------------

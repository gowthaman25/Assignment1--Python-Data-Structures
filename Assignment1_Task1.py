## Assignment 1 - Python Data Structures 

## Task 1 - Product Collections (List and Tuples)

Products = ["Mobile","TV","Mouse","Shirt","Table","Pants"]

print("The Second is", Products[1], "and Last Product is:", Products[-1])

new_products = ["Radio","Jockey"]

for item in new_products:
    Products.append(item)

print("New Product list is :",Products )

sample_product = ("Mobile", 25000,"Electronics")

sample_product = list(sample_product)

sample_product[1] = 30000

sample_product = tuple(sample_product)

print("Modified Sample Products:",sample_product)

#------------------------------------------

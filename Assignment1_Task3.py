## Assignment 1 - Python Data Structures 

Products = ["Mobile","TV","Mouse","Shirt","Table","Pants"]

#------------------------------------------
# Task 3 Product Pricing

price_dist = {}

prices = [30000,50000,500,1200,874.50,1600]

price_dist = dict(zip(Products,prices))

print("Dict with Product and its Price",price_dist)

# include new product and price

new_item = {"bat": 700 }

price_dist.update(new_item)

print(f"After updating with new items: {price_dist}")

remove_item = "bottle"

if remove_item in price_dist:
    del price_dist[remove_item]
else:
    print("Given item to remove is not availabe in dict")
    
print("Updated Price Dict",price_dist )


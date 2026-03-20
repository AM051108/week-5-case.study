import random

item_stock= 60

#entering item info
item_name= input("Enter item name: ")
item_quantity= input("Enter item quantity: ")
item_price= input("Enter item price: ")

#price calculating + id generator
total_price= int(item_quantity) * float(item_price)
item_id = random.randint(1, 1000)
update_inventory=  int(item_stock - int(item_quantity))

#printing item info
print("item: ", item_name)
print("id: ",item_id)
print("item quality: ", item_quantity)
print("item price: ", item_price)
print("total price: ",total_price)
print("inventory: ",update_inventory)

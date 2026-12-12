products = {
    'Laptop': 990,
    'Smartphone': 600,
    'Tablet': 250,
    'Headphones': 70,
}

# looping over values

# for price in products.values():
#     print(price)

# looping over keys 
# (option 1)

# for product in products.keys():
#     print(product)

# (option 2)

# for product in products:
#     print(product)


# looping over key-value paris

# for product in products.items():
#     print(product)

# for key, value in products.items():
#     print(key, value)

# # definint product and price in loop variable

# for product, price in products.items():
#     print(product, price)

# for product, price in products.items():
#     products[product] = round(price * 0.8)

# print (products)

# using the enumerate function
# for product in enumerate(products):
#     print(product)

# for index, product in enumerate(products):
#     print(index, product)

# using enumerate with Values and Items
# for price in enumerate(products.values()):
#     print(price)

person = {
    'name': 'Doug', 
    'age': 54 
}

# for index, person in enumerate(person.items()):
#     print(index, person)

for product in enumerate(person.items()):
    print(product)



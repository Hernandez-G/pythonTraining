pizza = {
    'name': 'Margherita Pizza',
    'price': 8.9,
    'calories_per_slice': 250,
    'toppings': ['mozzarella', 'basil']
}

# pizzaMarg = {
#     'name': 'Margherita Pizza',
#     'price': 8.9,
#     'calories_per_slice': 250,
#     'toppings': ['mozzarella', 'basil']
# }

price = pizza.pop('price', 10)
pizzaUpdate = pizza.update({'price': 15, 'total_time': 25})

print(pizza)

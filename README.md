# Elora's Pizza Delivery System

An interactive Python-based pizza ordering system that allows customers to select pizza sizes, flavors, and add extras with itemized cost calculations.

## Features

- **Pizza Size Selection**: Choose from Small, Medium, or Large pizzas with size-based pricing
- **Flavor Options**: Pepperoni, Barbecue, Vegetarian, or Hawaiian
- **Extras Menu**: Add multiple toppings/extras with individual pricing
- **Quantity Support**: Select quantities for each extra item
- **Itemized Receipt**: View detailed breakdown of base price, extras, and grand total
- **Input Validation**: Validates all user inputs for size, flavor, and extras

## Data Structure

### Size Pricing Dictionary
Sizes are stored as a dictionary mapping option codes to tuples of (name, price):
```python
size_prices = {
    "1": ("Small", 6.00),
    "2": ("Medium", 8.00),
    "3": ("Large", 10.00),
}
```

### Extras Dictionary
Extras are stored as a dictionary mapping option codes to dictionaries containing name and unit price:
```python
extras_map = {
    "1": {"name": "Cheese", "price": 0.50},
    "2": {"name": "Sausage", "price": 1.00},
    "3": {"name": "Pepperoni", "price": 1.00},
    "4": {"name": "Pineapple", "price": 0.75},
    "5": {"name": "Bacon", "price": 1.25},
    "6": {"name": "Ham", "price": 1.00},
    "7": {"name": "Onions", "price": 0.30},
    "8": {"name": "Mushroom", "price": 0.60},
    "9": {"name": "Shredded chicken", "price": 1.50},
}
```

## How to Run

1. Navigate to the project directory:
```bash
cd "c:\datascience\projects\pizza delivery"
```

2. Run the script:
```bash
python pizzadelivery.py
```

3. Follow the prompts to:
   - Select pizza size (1/2/3)
   - Choose flavor (1/2/3/4)
   - Add extras if desired (select numbers separated by commas)
   - Enter quantity for each extra (or press Enter for default of 1)

## Example Interaction

```
Welcome to Elora's Pizza Deliveries! What size of pizza would you like to order?
choose pizza size:
1. small
2. medium
3. large
size(1/2/3): 2

Order summary so far: Medium pizza (base $8.00)

Would you like some extras to go with that?
yes or no: yes

Choose extras (you can select multiple):
1. Cheese ($0.50 each)
2. Sausage ($1.00 each)
3. Pepperoni ($1.00 each)
...

Your selected extras:
- Cheese: 2 x $0.50 = $1.00
- Sausage: 1 x $1.00 = $1.00

Base price: $8.00
Extras total: $2.00
Grand total: $10.00
```

## Future Enhancements

- Add flavor pricing variations
- Implement drink menu
- Add dessert options
- Create order history/logging
- Refactor into functions for unit testing
- Add GUI interface using tkinter or PyQt

## License

MIT License

## Author

Elora's Pizza Deliveries

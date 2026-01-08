#welcome message
print("Welcome to Elora's Pizza Deliveries! What size of pizza would you like to order?")

#choose size of pizza
print("choose pizza size:")
print("1. small")
print("2. medium")
print("3. large")

size = input("size(1/2/3):")

#validate size
if size not in ["1", "2", "3"]:
	print("invalid size selected!")
	exit()

#choose flavor
print("\nChoose your flavor:")
print("1. Pepperoni")
print("2. Barbecue")
print("3. Vegetarian")
print("4. Hawaiian")

flavor = input("flavor(1/2/3/4):")

#validate flavor
if flavor not in ["1", "2", "3", "4"]:
	print("invalid flavor selected!")
	exit()

#ask for extras
print("\nWould you like some extras to go with that?")
extras = input("yes or no:").lower()
# define pricing for sizes (name, unit price)
size_prices = {
	"1": ("Small", 6.00),
	"2": ("Medium", 8.00),
	"3": ("Large", 10.00),
}

# look up selected size name and base price (already validated above)
size_name, base_price = size_prices[size]

print(f"\nOrder summary so far: {size_name} pizza (base ${base_price:.2f})")

print("\nWould you like some extras to go with that?")
extras = input("yes or no:").lower()

if extras == "yes":
	# extras defined as a dictionary mapping option -> {name, price}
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

	print("\nChoose extras (you can select multiple):")
	for key, info in extras_map.items():
		print(f"{key}. {info['name']} (${info['price']:.2f} each)")

	extras_input = input("enter extras numbers separated by commas (e.g. 1,2,3), or leave blank to skip:")

	# convert input string to list of numbers, ignoring empty entries
	selected_extras = [num.strip() for num in extras_input.split(",") if num.strip()]

	# validate extras
	valid_extras = set(extras_map.keys())
	for item in selected_extras:
		if item not in valid_extras:
			print(f"invalid extra option: {item}")
			exit()

	# gather quantities and compute totals
	extras_summary = []
	extras_total = 0.0
	for item in selected_extras:
		info = extras_map[item]
		# prompt for quantity (default to 1)
		qty_input = input(f"Quantity for {info['name']} (default 1): ")
		try:
			qty = int(qty_input) if qty_input.strip() else 1
			if qty < 1:
				raise ValueError()
		except ValueError:
			print("Invalid quantity; using 1")
			qty = 1

		item_cost = qty * info['price']
		extras_total += item_cost
		extras_summary.append((info['name'], qty, info['price'], item_cost))

	# Print itemized extras
	if extras_summary:
		print("\nYour selected extras:")
		for name, qty, unit_price, cost in extras_summary:
			print(f"- {name}: {qty} x ${unit_price:.2f} = ${cost:.2f}")
	else:
		print("\nNo extras selected.")

	grand_total = base_price + extras_total
	print(f"\nBase price: ${base_price:.2f}")
	print(f"Extras total: ${extras_total:.2f}")
	print(f"Grand total: ${grand_total:.2f}")
	print("\nThank you for your order! Go to checkout to complete your purchase.")

elif extras == "no":
	print(f"\nNo extras selected. Total due: ${base_price:.2f}")
	print("\nThank you for your order! Go to checkout to complete your purchase.")

else:
	print("invalid input for extras!")
	exit()

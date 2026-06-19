# Define the valid range
MIN_VALUE = 1
MAX_VALUE = 100

# Accept input from the user
value = input("Enter a value: ")

# Check if value is missing
if value.strip() == "":
    print("Result: Missing value")

else:
    # Convert input to a number
    value = int(value)

    # Check if value is out of range
    if value < MIN_VALUE or value > MAX_VALUE:
        print("Result: Out of range")

    # Value is valid
    else:
        print("Result: Valid")

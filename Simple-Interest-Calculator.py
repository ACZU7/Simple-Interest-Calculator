# Simple Interest Calculator
while True:
    try:
        # Input Collection
        # Collects user input for the principal amount, annual interest rate, and time period.
        principal_amount = float(input("Enter the principal amount deposited: $"))
        interest_rate = float(input("Enter the annual interest rate (%): "))
        time_period = float(input("Enter the time period for interest calculation (in years): "))
        # Validation
        # Checks if any of the input values are negative. Displays an error message if negative values are detected.
        if principal_amount < 0 or interest_rate < 0 or time_period < 0:
            raise ValueError("Error: Please enter positive numbers for principal amount, interest rate, and time period.")
        # Interest Calculation
        # Calculates the total interest earned using the simple interest formula: (principal * rate * time) / 100
        total_interest = (principal_amount * interest_rate * time_period) / 100
        # Balance Calculation
        # Calculates the balance at the end of the given time period by adding the total interest to the principal.
        balance_at_end = principal_amount + total_interest
        # Display Results
        # Prints the results including the principal amount, interest rate, time period, total interest, and final balance.
        print("\nResults:")
        print(f"Principal Amount: ${principal_amount}")
        print(f"Annual Interest Rate: {interest_rate}%")
        print(f"Time Period: {time_period} years")
        print(f"Total Interest Earned: ${total_interest:.2f}")
        print(f"Balance at the end of {time_period} years: ${balance_at_end:.2f}")

        # Exit the loop if the input is valid
        break
    except ValueError as e:
        print(e)
        print("Please try again.")

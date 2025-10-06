# Electricity Bill Calculator Program

# Input: number of units consumed
units = int(input("Enter number of units consumed: "))

# Rate per unit
rate_per_unit = 5

# Calculate total bill
total_bill = units * rate_per_unit

# Apply 10% discount if bill exceeds ₹1000
if total_bill > 1000:
    discount = total_bill * 0.10
else:
    discount = 0

# Final bill after discount
final_bill = total_bill - discount

# Display the results
print("Units Consumed:", units)
print("Total Bill: ₹", total_bill)
print("Discount Applied: ₹", discount)
print("Final Bill: ₹", final_bill)

def calculate_discount(price, discount_percent):
    """
    Calculates the final price after applying a discount if the discount is 20% or higher.
    
    Parameters:
    price (float): Original price of the item
    discount_percent (float): Discount percentage
    
    Returns:
    float: Final price after discount (or original price if discount < 20%)
    """
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

def main():
    """Main function to handle user input and output."""
    print("🛒 Discount Calculator")
    print("----------------------")
    
    try:
        # Get user input
        original_price = float(input("Enter the original price of the item: $"))
        discount_percentage = float(input("Enter the discount percentage: "))
        
        # Validate input
        if original_price <= 0:
            print("❌ Price must be greater than zero.")
            return
            
        if discount_percentage < 0:
            print("❌ Discount percentage cannot be negative.")
            return
        
        # Calculate final price
        final_price = calculate_discount(original_price, discount_percentage)
        
        # Display results
        print("\n" + "="*40)
        if discount_percentage >= 20:
            print(f"🎉 Discount applied! {discount_percentage}% off")
            print(f"Original price: ${original_price:.2f}")
            print(f"Final price: ${final_price:.2f}")
            print(f"You saved: ${original_price - final_price:.2f}")
        else:
            print(f"❌ Discount too low ({discount_percentage}% - minimum 20% required)")
            print(f"Final price: ${final_price:.2f}")
            
    except ValueError:
        print("❌ Please enter valid numbers for price and discount percentage!")

# Run the program
if __name__ == "__main__":
    main()
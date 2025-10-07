# 1. Slicing & Methods
def format_phone_number(phone):
    # Remove spaces and hyphens
    cleaned = phone.replace(" ", "").replace("-", "")
    # Ensure only digits remain
    digits = "".join(ch for ch in cleaned if ch.isdigit())
    # Format as (XXX) XXX-XXXX
    formatted = f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
    return formatted


# 2. Formatting 
item = "Book"
price = 15.99
quantity = 2
total = price * quantity
receipt = f"{quantity} x {item} @ ${price:.2f} ea. = ${total:.2f}"


# 3. Validation & Search
def is_valid_username(username):
    return username.isalnum() and 5 <= len(username) <= 12


# 4. Complex Manipulation (Mask Credit Card)
def mask_credit_card(card_number):
    # Keep only digits
    digits = "".join(ch for ch in card_number if ch.isdigit())
    # Mask all but last 4 digits
    masked = "*" * (len(digits) - 4) + digits[-4:]
    return masked


# --- Example Tests ---

print("TASK 1: Slicing & Methods")
print(format_phone_number(" 555-123-4567 "))  # Output: (555) 123-4567

print("\nTASK 2: Formatting")
print(receipt)  # Output: 2 x Book @ $15.99 ea. = $31.98

print("\nTASK 3: Validation & Search: ")
print(is_valid_username("User123"))   # True
print(is_valid_username("usr"))       # False (too short)
print(is_valid_username("user_name")) # False (not alphanumeric)

print("\nTASK 4: Complex Manipulation")
print(mask_credit_card("1234567812345670"))  # Output: ************5670

# 1. Basic Function
def count_vowels(text):
    vowels = "aeiouAEIOU"
    count = sum(1 for char in text if char in vowels)
    return count


# 2. Default & Keyword Arguments
def make_shirt(size="Large", message="I love Python"):
    print(f"The shirt size is {size} and it will have the message: '{message}'.")


# 3. *args Practice
def merge_strings(*args):
    return " ".join(args)


# 4. **kwargs Practice (CLI Simulation)
def setup_application(app_name, version, **kwargs):
    config = {"app_name": app_name, "version": version}
    config.update(kwargs)
    return config


# --- Example Tests ---

# Task 1
print(count_vowels("Programming is fun!"))  # Output: 5

# Task 2
make_shirt()  # Uses default values
make_shirt("Medium", "Keep Coding!")  # Custom values

# Task 3
print(merge_strings("Hello", "world!", "This", "is", "Python."))  
# Output: "Hello world! This is Python."

# Task 4
app_config = setup_application("MyApp", "1.0", debug=True, port=3000, environment="production")
print(app_config)
# Output: {'app_name': 'MyApp', 'version': '1.0', 'debug': True, 'port': 3000, 'environment': 'production'}

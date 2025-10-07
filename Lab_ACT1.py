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

print("TASK 1: Basic Function")
word = "Programming is fun!"
print(f"There are {count_vowels(word)} vowels in '{word}'")  # Output: 5

print("\nTASK 2: Default & Keyword Arguments")
make_shirt()  # Uses default values
make_shirt("Medium", "Keep Coding!")  # Custom values

print("\nTASK 3: *args Practice") 
print(merge_strings("Hello", "Sekai!", "This", "is", "ZA WARUDO!."))  
# Output: "Hello world! This is Python."

print("\nTASK 4: **kwargs Practice (CLI Simulation)")
app_config = setup_application("MyApp", "1.0", debug=True, port=3000, environment="production")
print(app_config)
# Output: {'app_name': 'MyApp', 'version': '1.0', 'debug': True, 'port': 3000, 'environment': 'production'}

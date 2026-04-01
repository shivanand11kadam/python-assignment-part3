# -------------------------------
# Task 1 — File Read & Write
# -------------------------------

# Part A — Writing to file

notes = [
    "Topic 1: Variables store data. Python is dynamically typed.",
    "Topic 2: Lists are ordered and mutable.",
    "Topic 3: Dictionaries store key-value pairs.",
    "Topic 4: Loops automate repetitive tasks.",
    "Topic 5: Exception handling prevents crashes."
]

# writing to file
with open("python_notes.txt", "w", encoding="utf-8") as f:
    for line in notes:
        f.write(line + "\n")

print("File written successfully.")


# appending extra lines
with open("python_notes.txt", "a", encoding="utf-8") as f:
    f.write("Topic 6: Functions help reuse code.\n")
    f.write("Topic 7: Strings can be manipulated in many ways.\n")

print("Lines appended.")


# -------------------------------
# Part B — Reading file
# -------------------------------

print("\n--- Reading File ---")

lines = []

with open("python_notes.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

# printing numbered lines
count = 1
for line in lines:
    print(f"{count}. {line.strip()}")
    count += 1

# total lines
print("\nTotal lines:", len(lines))


# keyword search
keyword = input("\nEnter keyword to search: ").lower()

found = False

for line in lines:
    if keyword in line.lower():
        print(line.strip())
        found = True

if not found:
    print("No matching lines found.")

    # -------------------------------
# Task 2 — API Integration
# -------------------------------

import requests

print("\n--- Fetching Products ---")

url = "https://dummyjson.com/products?limit=20"

try:
    response = requests.get(url)
    data = response.json()
    
    products = data["products"]
    
    print("\nID  | Title                      | Category      | Price    | Rating")
    print("----|----------------------------|---------------|----------|-------")
    
    for p in products:
        print(f"{p['id']:<3} | {p['title'][:26]:<26} | {p['category']:<13} | ${p['price']:<8} | {p['rating']}")
    

    # -------------------------------
    # Step 2 — Filter & Sort
    # -------------------------------
    
    print("\n--- High Rated Products (>=4.5) ---")
    
    filtered = []
    
    for p in products:
        if p["rating"] >= 4.5:
            filtered.append(p)
    
    # sort by price (descending)
    filtered.sort(key=lambda x: x["price"], reverse=True)
    
    for p in filtered:
        print(p["title"], "-", p["price"], "-", p["rating"])
    

except Exception as e:
    print("Error fetching products:", e)


# -------------------------------
# Step 3 — Category Search
# -------------------------------

print("\n--- Laptops Category ---")

url2 = "https://dummyjson.com/products/category/laptops"

try:
    response2 = requests.get(url2)
    data2 = response2.json()
    
    laptops = data2["products"]
    
    for item in laptops:
        print(item["title"], "-", item["price"])

except Exception as e:
    print("Error fetching laptops:", e)


# -------------------------------
# Step 4 — POST Request
# -------------------------------

print("\n--- Adding Product (POST) ---")

post_url = "https://dummyjson.com/products/add"

new_product = {
    "title": "My Custom Product",
    "price": 999,
    "category": "electronics",
    "description": "A product I created via API"
}

try:
    response3 = requests.post(post_url, json=new_product)
    result = response3.json()
    
    print("Response from server:")
    print(result)

except Exception as e:
    print("Error in POST request:", e)
    # -------------------------------
# Task 3 — Exception Handling
# -------------------------------

# Part A — Guarded Calculator

def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except TypeError:
        return "Error: Invalid input types"


print("\n--- Safe Divide Tests ---")
print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide("ten", 2))


# -------------------------------
# Part B — Guarded File Reader
# -------------------------------

def read_file_safe(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            content = f.read()
            return content
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    finally:
        print("File operation attempt complete.")


print("\n--- File Read Tests ---")
print(read_file_safe("python_notes.txt"))
print(read_file_safe("ghost_file.txt"))


# -------------------------------
# Part C — Robust API Calls
# -------------------------------

print("\n--- Robust API Example ---")

url_test = "https://dummyjson.com/products?limit=5"

try:
    res = requests.get(url_test, timeout=5)
    data = res.json()
    
    for p in data["products"]:
        print(p["title"])

except requests.exceptions.ConnectionError:
    print("Connection failed. Please check your internet.")
except requests.exceptions.Timeout:
    print("Request timed out. Try again later.")
except Exception as e:
    print("Error:", e)


# POST example with handling
try:
    res_post = requests.post("https://dummyjson.com/products/add", json={"title": "Test"}, timeout=5)
    print("\nPOST status:", res_post.status_code)
except requests.exceptions.ConnectionError:
    print("Connection failed. Please check your internet.")
except requests.exceptions.Timeout:
    print("Request timed out. Try again later.")
except Exception as e:
    print("Error:", e)


# -------------------------------
# Part D — Input Validation Loop
# -------------------------------

print("\n--- Product Lookup ---")

while True:
    user_input = input("Enter product ID (1–100) or 'quit': ")
    
    if user_input.lower() == "quit":
        break
    
    # validate integer
    if not user_input.isdigit():
        print("Invalid input. Please enter a number.")
        continue
    
    product_id = int(user_input)
    
    if product_id < 1 or product_id > 100:
        print("Please enter ID between 1 and 100.")
        continue
    
    # API call
    try:
        res = requests.get(f"https://dummyjson.com/products/{product_id}", timeout=5)
        
        if res.status_code == 404:
            print("Product not found.")
        elif res.status_code == 200:
            data = res.json()
            print(data["title"], "-", data["price"])
    
    except requests.exceptions.ConnectionError:
        print("Connection failed. Please check your internet.")
    except requests.exceptions.Timeout:
        print("Request timed out. Try again later.")
    except Exception as e:
        print("Error:", e)

        # -------------------------------
# Task 4 — Logging to File
# -------------------------------

from datetime import datetime

log_file = "error_log.txt"

# function to write logs
def log_error(source, error_type, message):
    time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(f"[{time_now}] ERROR in {source}: {error_type} — {message}\n")


print("\n--- Logging Test ---")

# 1. Trigger ConnectionError
try:
    bad_url = "https://this-host-does-not-exist-xyz.com/api"
    requests.get(bad_url, timeout=5)
except requests.exceptions.ConnectionError as e:
    print("Connection error triggered")
    log_error("fetch_products", "ConnectionError", str(e))


# 2. Trigger HTTP error manually (404)
try:
    res = requests.get("https://dummyjson.com/products/999", timeout=5)
    
    if res.status_code != 200:
        print("HTTP error triggered (404)")
        log_error("lookup_product", "HTTPError", f"{res.status_code} Not Found for product ID 999")

except Exception as e:
    log_error("lookup_product", "Exception", str(e))

# -------------------------------
# Print log file contents
# -------------------------------

print("\n--- Error Log Contents ---")

try:
    with open(log_file, "r", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("Log file not found.")
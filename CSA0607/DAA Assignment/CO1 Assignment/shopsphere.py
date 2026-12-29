
import math

# M1 - Duplicate Listing Detector
def detect_duplicates(products):
    duplicates = []
    n = len(products)

    for i in range(n - 1):
        for j in range(i + 1, n):
            if products[i]["title"] == products[j]["title"] and products[i]["seller"] == products[j]["seller"]:
                duplicates.append(j)

    return duplicates


# M2 - API Rate Limiter
def rate_limiter(n):
    i = 1
    count = 0

    while i < n:
        for j in range(i):
            count += 1
        i *= 2

    return count


# M3 - Product Search
def sequential_search(products, key):
    for i in range(len(products)):
        if products[i] == key:
            return i
    return -1


def binary_search(products, key):
    low = 0
    high = len(products) - 1

    while low <= high:
        mid = (low + high) // 2

        if products[mid] == key:
            return mid
        elif key < products[mid]:
            high = mid - 1
        else:
            low = mid + 1

    return -1


# M4 - Recommendation Engine
def current_design(n):
    if n <= 1:
        return 1

    return 4 * current_design(n // 2) + n


def redesigned_design(n):
    if n <= 1:
        return 1

    return 2 * redesigned_design(n // 2) + n


# M5 - Sales Analytics Engine
def sales_analytics(n):
    if n <= 1:
        return 1

    return 2 * sales_analytics(n // 2) + n * math.log2(n)


# Nightly Report Generator
def report_generator(n):
    return 3 * n**2 + 10 * n * math.log2(n) + 50


# Main Program
products = [
    {"title": "Laptop", "seller": "A"},
    {"title": "Mobile", "seller": "B"},
    {"title": "Laptop", "seller": "A"},
    {"title": "Keyboard", "seller": "C"}
]

sorted_products = [101, 105, 110, 115, 120, 125, 130]
requests = 1024
n = 16

print("SHOPSPHERE SCALABILITY AUDIT")

print("\nM1 - Duplicate Listing Detector")
print("Duplicate positions:", detect_duplicates(products))

print("\nM2 - API Rate Limiter")
print("Audit operations:", rate_limiter(requests))

print("\nM3 - Product Search")
print("Sequential Search:", sequential_search(sorted_products, 120))
print("Binary Search:", binary_search(sorted_products, 120))

print("\nM4 - Recommendation Engine")
print("Current Design:", current_design(n))
print("Redesigned Design:", redesigned_design(n))

print("\nM5 - Sales Analytics Engine")
print("Sales Analytics Operations:", sales_analytics(n))

print("\nNightly Report Generator")
print("Report Operations:", int(report_generator(1000)))

print("\nSCALABILITY ESTIMATE FOR 1,000,000 RECORDS")
large_n = 1_000_000

m1 = large_n * (large_n - 1) // 2
m2 = 2 ** ((large_n - 1).bit_length()) - 1
m3 = math.ceil(math.log2(large_n)) + 1
m4_current = large_n ** 2
m4_redesigned = large_n * math.log2(large_n)
m5 = large_n * math.log2(large_n) * (math.log2(large_n) + 1) / 2
report = report_generator(large_n)

print("M1 Operations:", m1)
print("M2 Operations:", m2)
print("S2 Operations (approx.):", m3)
print("M4 Current (approx.):", int(m4_current))
print("M4 Redesigned (approx.):", int(m4_redesigned))
print("M5 Operations (approx.):", int(m5))
print("Report Generator Operations:", int(report))

print("\nESTIMATED EXECUTION TIMES")
for name, operations in [
    ("M1", m1),
    ("M2", m2),
    ("S2", m3),
    ("M4 Current", m4_current),
    ("M4 Redesigned", m4_redesigned),
    ("M5", m5),
    ("Report Generator", report)
]:
    seconds = operations / 100_000_000
    print(name, ":", round(seconds, 4), "seconds")

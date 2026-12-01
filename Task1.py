# 1) take_cube (dongu ile)
def take_cube(L):
    result = []
    for elem in L:
        if elem % 2 == 0:
            result.append(elem ** 3)
    return result

# 2) take_cube (list comprehension)
def take_cube_comp(L):
    return [elem ** 3 for elem in L if elem % 2 == 0]

print("take_cube:", take_cube([2, 3, 1]))
print("take_cube_comp:", take_cube_comp([2, 3, 1]))

# 3) eliminate_integers (dongu ile)
def eliminate_integers(L):
    result = []
    for elem in L:
        if type(elem) != int:
            result.append(elem)
    return result

# 4) eliminate_integers (list comprehension)
def eliminate_integers_comp(L):
    return [elem for elem in L if type(elem) != int]

print("eliminate_integers:", eliminate_integers([1, "a", 3.5, 2, "b"]))
print("eliminate_integers_comp:", eliminate_integers_comp([1, "a", 3.5, 2, "b"]))

# ==========================================
# DEFAULT ARGUMENTS
# ==========================================

def calc_power(base,exp=2):
    return base **exp

print("calc_power(5):", calc_power(5))
print("calc_power(5, 3):", calc_power(5, 3))
print("calc_power(2, exp=4):", calc_power(2, exp=4))

# ==========================================
# FUNCTIONS RETURNING FUNCTIONS
# ==========================================

# 2) make_multiplier
def make_multiplier(factor):
    def multiply(x):
        return x * factor
    return multiply

double = make_multiplier(2)
triple = make_multiplier(3)
print("double(5):", double(5))
print("triple(5):", triple(5))

# 3) multiply_all, sum_all, combine_range
def multiply_all(numbers):
    result = 1
    for n in numbers:
        result *= n
    return result

def sum_all(numbers):
    result = 0
    for n in numbers:
        result += n
    return result

def combine_range(n, combiner):
    numbers = list(range(1, n + 1))
    return combiner(numbers)

print("factorial(5):", combine_range(5, multiply_all))
print("sum(1..5):", combine_range(5, sum_all))


# ==========================================
# HANDLING EXCEPTIONS
# ==========================================

# 1) Robust multiply_all ve sum_all (string girdilere karşı)
def multiply_all_robust(numbers):
    result = 1
    for n in numbers:
        try:
            result *= n
        except TypeError:
            result *= int(n)
    return result

def sum_all_robust(numbers):
    result = 0
    for n in numbers:
        try:
            result += n
        except TypeError:
            result += int(n)
    return result

print("multiply_all_robust:", multiply_all_robust(["3", "4", "5", "6"]))
print("sum_all_robust:", sum_all_robust(["3", "4", "5", "6"]))

# 2) divide (ZeroDivisionError)
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return float("inf")

print("divide(10, 2):", divide(10, 2))
print("divide(10, 0):", divide(10, 0))

# 3) print_half (hata olsa da devam eden)
def print_half(L):
    for elem in L:
        try:
            print(elem / 2)
        except Exception as e:
            print(f"Skipping {elem!r}: {e}")

print("print_half:")
print_half([4, "8", 10])

# 4) pairwise_mult (ValueError)
def pairwise_mult(L1, L2):
    result = []
    for a, b in zip(L1, L2):
        if isinstance(a, str) or isinstance(b, str):
            raise ValueError("Lists cannot contain strings.")
        result.append(a * b)
    return result

print("pairwise_mult valid:", pairwise_mult([4, 5, 6], [1, 2, 3]))
try:
    print(pairwise_mult([4, 5, 6], [1, "2", 3]))
except ValueError as e:
    print("pairwise_mult error:", e)


# ==========================================
# ASSERTIONS
# ==========================================

# 1) pairwise_mult (assert ile)
def pairwise_mult_assert(L1, L2):
    for a, b in zip(L1, L2):
        assert isinstance(a, int) and isinstance(b, int), "All elements must be integers."
    return [a * b for a, b in zip(L1, L2)]

print("pairwise_mult_assert valid:", pairwise_mult_assert([4, 5, 6], [1, 2, 3]))
try:
    print(pairwise_mult_assert([4, 5, 6], [1, "2", 3]))
except AssertionError as e:
    print("pairwise_mult_assert error:", e)

# 2) years_to_days
def years_to_days(age_text):
    try:
        age = int(age_text)
    except ValueError:
        print("Invalid number!")
        return None
    assert age >= 0, "Age cannot be negative"
    return age * 365

print("years_to_days('20'):", years_to_days("20"))
print("years_to_days('hello'):", years_to_days("hello"))
try:
    print("years_to_days('-5'):", years_to_days("-5"))
except AssertionError as e:
    print("years_to_days('-5') error:", e)


# ==========================================
# DICTIONARIES
# ==========================================

prices = {"coffee": 50, "tea": 30, "cake": 80}
print("Price of tea:", prices["tea"])
prices["juice"] = 45
prices["coffee"] = 60
print("Updated prices:", prices)
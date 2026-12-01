import copy

full_name = input("Enter your full name: ")
student_id = input("Enter your student ID: ")

instructor = (full_name, student_id)
read_full_name = instructor[0]
list_full_name = read_full_name.split()
full_name_sorted = sorted(list_full_name)

list_full_name.reverse()
print("Surname first:", " ".join(list_full_name))
print("Sorted:", full_name_sorted)

# 2) Copying & Aliasing
L1 = ['Anna', 'Bell', ('age', 40), ['gender', 'female']]

# Alias
L2 = L1
# Shallow Copy
L3 = copy.copy(L1)
# Deep Copy
L4 = copy.deepcopy(L1)

# Top-level değişiklik (L1 ve L2 değişir; L3 ve L4 değişmez)
L1[0] = 'John'
# Deeper-layer değişiklik (L1, L2 ve L3 değişir; L4 değişmez)
L1[3][1] = 'male'

print("L1 (Original):", L1)
print("L2 (Alias):", L2)
print("L3 (Shallow Copy):", L3)
print("L4 (Deep Copy):", L4)

# 3) remove_odds
def remove_odds(L):
    return [x for x in L if x % 2 == 0]

print("remove_odds:", remove_odds(list(range(1, 100))))

# 4) scale_list
def scale_list(L, coeff):
    return [x * coeff for x in L]

print("scale_list:", scale_list(list(range(5, 26)), 2))
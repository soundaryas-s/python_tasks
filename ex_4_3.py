# 1. create two lists
list1 = ["apple", "banana", "orange", "mango"]
list2 = ["banana", "mango", "grapes", "kiwi"]
# 2. convert both to sets
set1 = set(list1)
set2 = set(list2)
# 3. find the common items with &
common_items = set1 & set2
# 4. print the result
print(f"Common items are: {sorted(common_items)}")
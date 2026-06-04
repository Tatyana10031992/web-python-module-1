def process_list(lst):
    if not lst:
        return lst
    
    n = len(lst)
    avg = sum(lst) / n
    
    if avg > 0:
        split_index = 2 * n // 3
        sorted_part = sorted(lst[:split_index])
        reversed_part = lst[split_index:][::-1]
        return sorted_part + reversed_part
    else:
        split_index = n // 3
        sorted_part = sorted(lst[:split_index])
        reversed_part = lst[split_index:][::-1]
        return sorted_part + reversed_part
    
original_list = [3, 1, 4, 1, 5, 9, 2, 6]
result = process_list(original_list)
print("Исходный список:", original_list)
print("Обработный список:", result)
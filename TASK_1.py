
matrix_numbers = [ [15, 2, 7, 8, 9, 10, 3, 5, 14, 11], [6, 12, 18, 4, 3, 9, 17, 11, 6, 2], [13, 5, 8, 9, 1, 20, 6, 17, 3, 14], [7, 11, 4, 16, 10, 9, 2, 14, 8, 6], [5, 3, 1, 6, 12, 7, 19, 8, 14, 15], [9, 13, 11, 15, 5, 7, 2, 6, 3, 10], [2, 7, 13, 10, 9, 8, 5, 4, 12, 1], [6, 17, 9, 4, 3, 12, 14, 5, 8, 20], [16, 5, 11, 13, 3, 9, 6, 8, 10, 1], [4, 18, 7, 9, 13, 11, 2, 3, 6, 8] ]


total_sum = 0
max = matrix_numbers[0][0]
min = matrix_numbers[0][0]
freq = {}



for i in matrix_numbers:
    for n in i:
        total_sum += n

        if n > max:
            max = n
        if n < min:
            min = n

        if n in freq: 
            freq[n] += 1
        else: 
            freq[n] = 1


mode = 0
max_count = 0
for k in freq:
    if freq[k] > max_count:
        max_count = freq[k]
        mode = k
    



description = {
    "sum": total_sum, 
    "max": max,
    "min": min,
    "mode": mode
}

print(description)
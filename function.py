def processArray(arr, operasi):
    if not isinstance(arr, list):
        return "Error: input harus berupa list"
    if not all(isinstance(x, (int, float)) for x in arr):
        return "Error: semua elemen harus angka"
    

    if any(x < 0 for x in arr):
        return "Error: array mengandung nilai negatif"


    if operasi == "sum":
        return sum(arr)
    elif operasi == "avg":
        return sum(arr) / len(arr) if len(arr) > 0 else 0
    elif operasi == "max":
        return max(arr)
    elif operasi == "min":
        return min(arr)
    else:
        return "Error: operasi tidak valid"


# Contoh penggunaan
data = [3, 2, 30, 5]

print(processArray(data, "sum"))  # 100


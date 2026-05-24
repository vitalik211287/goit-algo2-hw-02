def find_min_max(arr):

    if not arr:
        return None

    if len(arr) <= 2:
        return min(arr), max(arr)

    mid = len(arr) // 2

    left_min, left_max = find_min_max(arr[:mid])
    right_min, right_max = find_min_max(arr[mid:])

    return (
        min(left_min, right_min),
        max(left_max, right_max)
    )


numbers = [5,1,101,2,3,4,0,34,12,89,26667,5,12,8,21,63]

print(find_min_max(numbers))



    



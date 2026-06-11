def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid

        elif arr[mid] < target:
            left = mid + 1

        else:
            right = mid - 1

    return -1


numbers = [1, 3, 5, 7, 9, 11, 13]
target = int(input("찾을 숫자 입력: "))

result = binary_search(numbers, target)

if result != -1:
    print(f"{target}의 인덱스는 {result}입니다.")
else:
    print("찾는 값이 없습니다.")

def remove_duplication(arr: list[int]) -> list[int]:
    return [i for i in arr if arr.count(i) == 1]
menu = [
    "Home",
    ["Products", ["Laptops", "Phones"], "Services"],
    "About",
    ["Help", ["FAQ"]],
]
data = [3, 8, 15, 21, 34, 42, 57, 63]


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def count_items(menu):
    total = 0
    for item in menu:
        if isinstance(item, list):
            total += count_items(item)
        else:
            total += 1
    return total


def depth(menu):
    if not isinstance(menu, list):
        return 0
    if len(menu) == 0:
        return 1
    max_sub_depth = 0
    for item in menu:
        if isinstance(item, list):
            sub_d = depth(item)
            if sub_d > max_sub_depth:
                max_sub_depth = sub_d
    return 1 + max_sub_depth


def binary_search(data, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    print(f"low={low}, high={high}, mid={mid}, val={data[mid]}")
    if data[mid] == target:
        return mid
    elif target < data[mid]:
        return binary_search(data, target, low, mid - 1)
    else:
        return binary_search(data, target, mid + 1, high)


if __name__ == "__main__":
    print("factorial(4):", factorial(4))
    print("count_items(menu):", count_items(menu))
    print("depth(menu):", depth(menu))

    print("\n--- Searching for 34 ---")
    res_34 = binary_search(data, 34, 0, len(data) - 1)
    print("Result for 34:", res_34)

    print("\n--- Searching for 40 ---")
    res_40 = binary_search(data, 40, 0, len(data) - 1)
    print("Result for 40:", res_40)

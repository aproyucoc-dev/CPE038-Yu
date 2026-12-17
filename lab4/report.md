# Lab 4 Report: Recursion

## Base Cases and Recursive Cases

- **`factorial(n)`**
  - **Base case:** When `n <= 1`, return `1` without another recursive call.
  - **Recursive case:** When `n > 1`, return `n * factorial(n - 1)` on a smaller number.
- **`count_items(menu)`**
  - **Base case:** When an element in `menu` is not a `list` (a single item), add `1` to the count without recursing further.
  - **Recursive case:** When an element in `menu` is a `list` (a sub-menu), call `count_items(item)` and add the returned count.
- **`depth(menu)`**
  - **Base case:** If `menu` is not a list, return `0`; if `menu` is an empty list `[]`, return `1`.
  - **Recursive case:** For each sub-menu list inside `menu`, call `depth(item)` to find the deepest sub-level and return `1 + max_sub_depth`.
- **`binary_search(data, target, low, high)`**
  - **Base case:** Stop and return `-1` when `low > high` (search range is empty), or return `mid` when `data[mid] == target`.
  - **Recursive case:** Narrow the search range to the left half (`low` to `mid - 1`) if `target < data[mid]`, or the right half (`mid + 1` to `high`) if `target > data[mid]`.

## Trace Tables

### `factorial(4)` Trace

| Call | Waits for | Returns |
| :--- | :--- | :--- |
| `factorial(4)` | `factorial(3)` | `24` |
| `factorial(3)` | `factorial(2)` | `6` |
| `factorial(2)` | `factorial(1)` | `2` |
| `factorial(1)` | None (base case) | `1` |

### Binary Search Trace

| Search for | Calls `(low, high, mid)` | Result |
| :--- | :--- | :--- |
| 34 | `(0, 7, 3)`, `(4, 7, 5)`, `(4, 4, 4)` | `4` |
| 40 | `(0, 7, 3)`, `(4, 7, 5)`, `(4, 4, 4)` (then `low=5, high=4` stops) | `-1` |

## Analysis Questions

1. **What happens if a recursive function has no base case?**  
   The function keeps calling itself infinitely until Python hits the recursion limit and raises a `RecursionError`.

2. **How many calls did binary search make for 34? For 40? Why is this faster than checking every item on large sorted data?**  
   For `34`, it made 3 calls with `mid` printed (`(0, 7, 3)`, `(4, 7, 5)`, `(4, 4, 4)`). For `40`, it made 3 calls with `mid` printed and 1 more call where `low > high` (`5 > 4`) returned `-1`. It is faster than checking item by item because each step cuts the remaining search range roughly in half.

3. **Give one example of recursive data in a web system other than a menu.**  
   Nested comment threads on a post or forum, where a comment can have replies, and each reply can have replies of its own.

4. **Which part of your beneficiary profile is still unclear, and how will you find out?**  
   Exact meeting frequency and how staff prefer to log *utang* and *vale* day-to-day are still things to confirm. I will ask the beneficiary directly during our interview and brief check-in.

## Reflection

1. **Which function was hardest to get right, and what was the bug?**  
   `depth(menu)` was the trickiest to get right because it is easy to miscount levels when switching between the outer list and inner sub-lists. A common bug is forgetting to add `1` for the current level or returning `0` for an empty list when the top level itself counts as `1`. Checking the base case and sub-menu maximum carefully made the depth count accurate.

2. **What do you expect to learn from your beneficiary next week?**  
   I expect to learn how the store handles real daily tasks like recording sales, tracking *utang*, and computing *vale* deductions. Seeing their actual workflow will help me make sure the system features are practical and easy for them to use. I also hope to confirm clear expectations and schedule times that fit their routine.

## AI Usage Disclosure
AI was used to help organize code structure, trace tables, and report drafts; all code and answers were reviewed and understood.

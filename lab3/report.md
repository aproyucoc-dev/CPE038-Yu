# Lab 3 Report: Data Structures

## Prediction Table

| Task | Your prediction | Actual output | Same? If not, why? |
| :--- | :--- | :--- | :--- |
| Queue | Served: `['C1', 'C2', 'C3']`<br>Waiting: `['C4', 'C5', 'C6']` | Served: `['C1', 'C2', 'C3']`<br>Waiting: `['C4', 'C5', 'C6']` | Yes — `popleft()` removes from the front first, leaving `C4`, `C5`, and `C6`. |
| Stack | Remaining: `['type A', 'type B']` | Remaining: `['type A', 'type B']` | Yes — `pop()` removes the last three items (`delete`, `type C`, and `bold`). |
| Dictionary | `coffee`: 3, `tea`: 2, `bread`: 1 | `{'coffee': 3, 'tea': 2, 'bread': 1}` | Yes — each item is counted across the list. |
| Set | Count: `4`, Sorted: `['U1', 'U2', 'U3', 'U4']` | Count: `4`, Sorted: `['U1', 'U2', 'U3', 'U4']` | Yes — duplicate IDs are removed and `sorted()` orders them alphabetically. |

## Analysis Questions

1. **Why is `deque` better than a list for the queue task?**  
   In a Python `list`, removing from the front (`pop(0)`) shifts every remaining element over, which is slow as the list grows. `collections.deque` provides fast `popleft()` from the front, making it a better fit for a queue.

2. **What would go wrong if you used a list instead of a set to count unique visitors?**  
   A list keeps duplicate entries such as `'U3'` and `'U1'`, so counting its items directly would return `6` instead of `4` unique visitors unless duplicates are filtered out first.

## Reflection

1. **Which prediction in Lab 3 was wrong, and what did you learn from it?**  
   None of my predictions in Lab 3 were wrong because I traced each operation by hand before running `tasks.py`. Doing the prediction first helped me visualize how `popleft()` removes from the front while `pop()` removes from the end. It also reinforced how `set()` and `sorted()` work together when you need unique values in a predictable order.

2. **Where could you use a dictionary or a set in your future project?**  
   In my mini-mart system, I can use a dictionary to map each product name or code to its current stock count or price for fast lookups. I can use a set to track unique customer names or unique product categories so duplicate entries are avoided. Choosing the right data structure keeps the program cleaner and less error-prone.

## AI Usage Disclosure
AI was used to help organize and format the report draft and review explanations; all code and answers were checked and understood.

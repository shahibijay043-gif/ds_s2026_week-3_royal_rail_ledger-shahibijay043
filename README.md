[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/TeyGQAqr)
# The Royal Rail Ledger

## Summary
In this assignment, I practiced working with singly linked lists and doubly linked lists in Python.  
I implemented functions to build linked lists, convert them back into Python lists, find repeated values, remove nodes, and check palindrome patterns.  
This project helped me improve my understanding of node traversal, pointer connections, and linked list operations.  
I also learned how to handle edge cases carefully while keeping the code clean and organized.

---

## Approach

- `build_sll_from_list`
  - I created a singly linked list from a Python list by connecting nodes one by one.

- `sll_to_list`
  - I traversed the linked list and stored each value into a Python list.

- `find_first_repeat_sll`
  - I used a set to track values that were already visited and returned the first repeated value.

- `remove_all_from_dll`
  - I traversed the doubly linked list and removed every node matching the target value while updating links correctly.

- `is_train_palindrome`
  - I used two pointers from both ends of the doubly linked list and compared values toward the center.

---

## Complexity reasoning

| Function | Time Complexity | Why |
|---|---|---|
| `build_sll_from_list` | O(n) | I visited each value once to create linked list nodes |
| `sll_to_list` | O(n) | I traversed the linked list one time |
| `find_first_repeat_sll` | O(n) | I checked each node once using a set |
| `remove_all_from_dll` | O(n) | I traversed the doubly linked list once |
| `is_train_palindrome` | O(n) | I compared nodes from both ends toward the center |

---

## Edge-case checklist

- [x] empty linked list
- [x] one-node linked list
- [x] repeated values
- [x] no repeated values
- [x] removing head node
- [x] removing tail node
- [x] removing multiple matching nodes
- [x] palindrome with even length
- [x] palindrome with odd length
- [x] non-palindrome sequence

---

## Assistance / Sources

- Person / tool / website:
  - Help received:
    - Helped me improve code formatting, readability, and organization.

- Person / tool / website:
  - Python Documentation
  - Help received:
    - Used to review linked list concepts and Python class structure.
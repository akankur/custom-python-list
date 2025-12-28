# MeraList – Custom Python Dynamic Array Implementation

MeraList is a custom implementation of Python’s built-in `list` using **ctypes** to simulate a **dynamic array**.  
This project is built from scratch to understand how lists work internally, including **resizing, indexing, insertion, deletion, and sorting**.

---

## 📌 Features Implemented

- Dynamic resizing (capacity doubles when full)
- Append elements
- Insert at a specific position
- Delete elements
- Pop last element
- Find element index
- Remove element by value
- Extend list with another iterable
- Sorting (Bubble Sort)
- Minimum value
- Sum of numeric values
- Index-based access
- Length calculation
- String representation

---

## 🧠 Concepts Covered

- Dynamic Arrays
- Amortized resizing
- Memory management using `ctypes`
- Time complexity understanding
- Object-oriented programming in Python
- Internal working of Python lists

---

## 🛠️ Technologies Used

- **Python**
- **ctypes module**

---

## 📂 Code Structure

- `MeraList` class
- Internal array created using `ctypes.py_object`
- Automatic resizing logic
- Custom implementations of common list operations

---

## 🚀 Example Usage

```python
from meralist import MeraList

l = MeraList()

l.append(5)
l.append(2)
l.append(9)
l.append(1)

print(l)          # [5,2,9,1]

l.sort()
print(l)          # [1,2,5,9]

l.extend([10, 3])
print(l)          # [1,2,5,9,10,3]

print(l.sum())    # 30
print(l.min())    # 1

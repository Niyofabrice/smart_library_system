# Smart Library System

A Python-based library management system demonstrating advanced Python features including OOP, Decorators, and Duck Typing.

## MRO Analysis

If we were to create a `DigitalBook` class inheriting from both `Book` and a hypothetical `Software` class:

```python
class DigitalBook(Book, Software):
    pass
```

The Method Resolution Order (MRO) would be determined by the C3 Linearization algorithm.

**MRO:** `DigitalBook` -> `Book` -> `Software` -> `object`

**Explanation:**

1. Python looks at `DigitalBook` first.
2. Then it looks at the first parent, `Book`.
3. Since `Book` inherits from `object`, but `Software` is also in the hierarchy and hasn't been visited, Python checks `Software` next (depth-first, left-to-right, keeping order consistent).
4. Finally, it reaches `object`.

This ensures that methods in `Book` override those in `Software` if they share names, respecting the order of inheritance.

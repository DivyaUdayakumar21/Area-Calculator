# Shapes Area Calculator

A Python program using Abstract Base Classes to calculate areas of Rectangle, Circle, and Triangle.

## Features
- Abstract base class Shapes with get_area() method
- Input validation for numbers and positive values
- Read-only properties for dimensions
- Unit tests for all cases
- Polymorphic area calculation

## Usage
```python
rect = Rectangle(5, 3)
circle = Circle(2)
triangle = Triangle(4, 6)

shapes = [rect, circle, triangle]
total_area = sum(s.get_area() for s in shapes)
print(total_area)

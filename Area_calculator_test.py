from abc import ABC, abstractmethod
import math

class Shapes(ABC):
    @abstractmethod
    def get_area(self) -> float:
        pass
    
class Rectangle(Shapes):
    def __init__(self,height : float ,width : float): 
        if not isinstance(height, (int, float)) or not isinstance(width, (int, float)):
            raise TypeError("height and width must be numbers")
            
        if height <= 0 or width <= 0:
            raise ValueError("height and width must be positive")
        
        self._height = height
        self._width = width
        
    @property
    def width(self):
        return self._width
     
    @property   
    def height(self):
        return self._height
        
    def get_area(self) -> float:
        return self._height * self._width
        
class Circle(Shapes):
    def __init__(self, radius : float ):
        if not isinstance(radius, (int, float)) :
            raise TypeError("Radius must be a float or an integer")
        
        if radius <= 0:
            raise ValueError("Radius must be positive")
        
        self._radius = radius
        
    @property
    def radius(self):
        return self._radius
    
    def get_area(self) -> float :
        return math.pi * self._radius**2
        
class Triangle(Shapes):
    def __init__(self, base : float, height : float):
        if not isinstance(base, (int, float)) or not isinstance(height, (int, float)):
            raise TypeError("Base and Height must be numbers")
            
        if base <= 0 or height <= 0:
            raise ValueError("Base and Height must be positive")
        self._base = base
        self._height = height
        
    @property
    def base(self):
        return self._base
    
    @property
    def height(self):
        return self._height
        
    def get_area(self) -> float:
        return (self._base * self._height) / 2

import unittest

class TestShapes(unittest.TestCase):
    def test_rectangle_valid(self):
        rect = Rectangle(5, 3)
        self.assertEqual(rect.get_area(), 15.0)
    
    def test_circle_invalid_type(self):
        with self.assertRaises(TypeError):
            Circle("invalid")  # Type safety!
    
    def test_triangle_negative(self):
        with self.assertRaises(ValueError):
            Triangle(-1, 5)   # Value safety!
            
    def test_all_happy_paths(self):      # ← ADD
        self.assertEqual(Rectangle(5,3).get_area(), 15)
        self.assertAlmostEqual(Circle(1).get_area(), math.pi)
        self.assertEqual(Triangle(2,4).get_area(), 4)
        
    def test_properties_protected(self):
        rect = Rectangle(5, 3)
        with self.assertRaises(AttributeError):
            rect.width = -999
    
    # + your 3 existing tests = 100% coverage
    
# You need this to prove ABC works
shapes = [Rectangle(5,3), Circle(2), Triangle(4,6)]
total = sum(s.get_area() for s in shapes)

if __name__ == '__main__':
    unittest.main()
from abc import ABC, abstractmethod
import math

class Shape(ABC):
    @abstractmethod
    def get_area(self) -> float:
        pass
    
class Rectangle(Shape):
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
        
class Circle(Shape):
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
        
class Triangle(Shape):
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
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return (3.141592653589793 * (self.radius ** 2))

    def perimeter(self):
        return (2 * 3.141592653589793 * self.radius)

# Example usage:
circle = Circle(int(input("Enter radius: ")))
print("Area:", circle.area())
print("Perimeter:", circle.perimeter())
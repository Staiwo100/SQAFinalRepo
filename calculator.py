import math

class Calculator:
    """Does arthimitic operations. Raises exceptions for invalid inputs."""

    def add(self, a: float, b: float) -> float:
        """Returns sum of A and B."""
        return a + b

    def subtract(self, a: float, b: float) -> float:
        """Returns difference of A and B."""
        return a - b

    def multiply(self, a: float, b: float) -> float:
        """Returns product of A and B."""
        return a * b

    def divide(self, a: float, b: float) -> float:
        """Returns quotient of A divided by B. Raises ZeroDivisionError if b is 0."""
        if b==0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b

    def power(self, base: float, exp: int) -> float:
        """Returns exponential of base raised to exp exponent."""
        return math.pow(base, exp)

    def square_root(self, a: float) -> float:
        """Returns square root of a. Raises valueError if a is negative."""
        if a<0:
            raise ValueError("Cannot calculate the square root of a negative number.")
        return math.sqrt(a)

    def modulus(self, a: float, b: float) -> float:
        """Returns the remainder of a divided by b. Raises zeroDivisionError if b is 0."""
        if b==0:
            raise ZeroDivisionError("Cannot calculate the modulus when divisor is 0.")
        return a % b

    def floor_divide(self, a: float, b: float) -> float:
        """Returns floor division of a divided by b. Raises ZeroDivisionError if b is 0."""
        if b==0:
            raise ZeroDivisionError("Cannot calculate the floor divide when divisor is 0.")
        return a // b
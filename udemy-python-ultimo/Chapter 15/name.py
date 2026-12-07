"""Chapter 15 - Name class demonstrating object instantiation."""

class Name:
    """Represents a person's full name with first, middle, and last components."""

    def __init__(self, first, middle, last):
        self.first = first
        self.middle = middle
        self.last = last

    def full_name(self):
        """Return the full name as a single string."""
        return f"{self.first} {self.middle} {self.last}"

    def initials(self):
        """Return the initials of the name."""
        return f"{self.first[0]}.{self.middle[0]}.{self.last[0]}."


def main():
    """Demonstrate the Name class."""
    a_name = Name('Mary', 'Elizabeth', 'Smith')
    print(a_name.full_name())
    print(a_name.initials())


if __name__ == "__main__":
    main()

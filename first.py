# Personal Information Manager

class PersonalInfoManager:
    def __init__(self, name, age, city, hobbies):
        self.name = name
        self.age = age
        self.city = city
        self.hobbies = hobbies

    def display_info(self):
        print("+--------------------------------------------------+")
        print("|               PERSONAL INFORMATION               |")
        print("+--------------------------------------------------+")
        print(f"| Name    : {self.name:<37} |")
        print(f"| Age     : {self.age:<37} |")
        print(f"| City    : {self.city:<37} |")
        print("| Hobbies :                                        |")
        for hobby in self.hobbies:
            print(f"|   - {hobby:<42} |")
        print("+--------------------------------------------------+")


# Example Usage
name = input("Enter your name: ")
age = input("Enter your age: ")
city = input("Enter your city: ")
hobbies = input("Enter your hobbies (comma-separated): ").split(",")

# Create an instance of PersonalInfoManager
person = PersonalInfoManager(name, age, city, [h.strip() for h in hobbies])

# Display formatted information
print("\nYour stored information:\n")
person.display_info()

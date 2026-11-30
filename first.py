# The variable scope is the range of a variable where it can be accessed.
# Local Scope
def order():
    food = "Idli with Sambar"
    print("You are Ordered:", food)
print("")
order()

# Enclosing Scope
def coupen():
    discount = 20
    def checkout():
        print("Now you have the dicount:", discount, "%")
    checkout()
print("")
coupen()

# Global Scope
user = "karthi_1904"
def homepage():
    print("Hi", user)
def profile():
    print("Welcome to the profile page", user)
print("")
homepage()
profile()

# Build-in Scope
print("")
print(f"{__file__}\n")


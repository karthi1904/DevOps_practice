# Define a function with declare '**kwargs' that is used to get multiple parameters as key and value.
def profile(**kwargs):
    print("\n---User Profile---")

    # Looping as key and value in 'kwargs' and then 'items()' function listout the entire data.
    for key,value in kwargs.items():
        print(f"\n{key} \n{value}")

# Call the function with keys and values.
profile(
        Name = "Karthikeyan G",
        Age = 21,
        Field = "Software Developer",
        Skill = "Python"
        )

print("\n---Your profile displayed successfully!---\n")

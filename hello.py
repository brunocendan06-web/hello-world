# ask user name remove whitespace from str and capitalize the first letter of each word
name = input("what´s your full name?").strip().title()

#Split user´s name into first name and last name
first, last = name.split()

# Say hello to the user
print(f"Hello, {first}","welcome to my first program!")

#Ask the user how they are doing
feeling = input("How are you doing today?").strip()

# Reply to the user
print("Thank you for sharing, have an amazing day")

# share with him your github profile
github_url = "https://github.com/brunocendan06-web" 
print(f"I hope we cross paths in my upcoming programs, {first}", f"and remember to follow my Git Hub profile: {github_url}" )

 
#Unit 2 Practical Task : String Formatter

first_name = str(input("Enter your first name: "))
last_name = str(input("Enter your last name: "))
bio_message = str(input("Enter a short bio about yourself: ")).strip()

username = (first_name[0] + last_name).lower()
full_name = first_name.title() + " " + last_name.title()
bio_message = bio_message.replace("I am", "I'm")
print(full_name)
print(len(bio_message))


print(f"My name is {full_name}. This is my bio: {bio_message}. My username is {username}.")

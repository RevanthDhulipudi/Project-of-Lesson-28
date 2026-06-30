import random
import string

length = int(input("Enter the password length: "))

characters = string.ascii_lowercase + string.ascii_uppercase + string.digits

password = [random.choice(characters) for i in range(length)]

random.shuffle(password)

password = "".join(password)

print("Generated Password:", password)
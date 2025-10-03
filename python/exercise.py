# Write a python program to translate a message into secret code language. Use the rules below to translate normal English into secret code language

# Coding:
# if the word contains atleast 3 characters, remove the first letter and append it at the end
#   now append three random characters at the starting and the end
# else:
#   simply reverse the string

# Decoding:
# if the word contains less than 3 characters, reverse it
# else:
#   remove 3 random characters from start and end. Now remove the last letter and append it to the beginning

# Your program should ask whether you want to code or decode

import random
import string

def generate_random_chars(n=3):
    return ''.join(random.choices(string.ascii_lowercase, k=n))

def encode_word(word):
    if len(word) >= 3:
        first_letter = word[0]
        transformed = word[1:] + first_letter
        return generate_random_chars() + transformed + generate_random_chars()
    else:
        return word[::-1]

def decode_word(word):
    if len(word) < 3:
        return word[::-1]
    else:
        core = word[3:-3]
        last_letter = core[-1]
        return last_letter + core[:-1]

def process_message(message, mode):
    words = message.split()
    if mode == 'code':
        return ' '.join(encode_word(word) for word in words)
    elif mode == 'decode':
        return ' '.join(decode_word(word) for word in words)
    else:
        return "Invalid mode. Use 'code' or 'decode'."


choice = input("Do you want to 'code' or 'decode' a message? ").strip().lower()
user_message = input("Enter your message: ")

result = process_message(user_message, choice)
print(f"Result: {result}")
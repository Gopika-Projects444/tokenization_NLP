import nltk
from nltk.tokenize import word_tokenize

# Download tokenizer model
nltk.download('punkt')

def tokenize_text(text):
    return word_tokenize(text)

# Take input from user
user_text = input("Enter a sentence for tokenization: ")

tokens = tokenize_text(user_text)

print("Input Text:", user_text)
print("Tokens:", tokens)

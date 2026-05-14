from collections import defaultdict
from stats import total_words_of_text, counting_letters, order_dict
import json
import sys

def get_book_text(file_path):
    with open(file_path) as file:
        file_contents = file.read()
        return file_contents


##absolute path: /home/gabriellerosa/Downloads/bookbot/books/frankenstein.txt
##
##relative path: books/frankenstein.txt
'''
# The Path: You are currently using an absolute path (one that starts from the root directory /home/...). A relative path is a path described in relation to where your terminal is currently "standing" (your current working directory).
# What is a Relative Path?
# If your terminal is inside the bookbot folder and you have a books folder inside that, you don't need to tell Python about your Downloads or home folders. You just start from where you are.

# Imagine you are standing in a hallway:

# Absolute path: "Go to the building at 123 Maple St, enter the front door, and go to the third room on the left."
# Relative path: "Go two doors down on the left."
#If your main.py and your books folder are in the same directory, your relative path might look like this:
# "books/frankenstein.txt"
'''

def main():

    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    #text = get_book_text("books/frankenstein.txt")
    text = get_book_text(sys.argv[1])
    
    #print(text)
    number_of_words = total_words_of_text(text)

    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {number_of_words} total words")
    
    words_count = {}
    ## pega o texto e conta as letras e coloca num map A = 40 a letra e quantas vzs ela apreceu
    words_count = counting_letters(text)

    print("--------- Character Count -------")
    ## ordena o dicionario para que apareca do maior valor para o menor 
    result = {}
    result = order_dict(words_count)

    for key, value in result:
        if key.isalpha():
            print(f"{key}: {value}")
    #print(result)
    #print(json.dumps(result, indent=4, ensure_ascii=False))

    print("============= END ===============")

main()
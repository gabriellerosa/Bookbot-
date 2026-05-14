from collections import defaultdict

def total_words_of_text(text):
    list_of_words = text.split()

    return len(list_of_words)

def counting_letters(text):
    map_words_quantity = defaultdict(int)

    for char in text:
        lowered_char = char.lower()
        map_words_quantity[lowered_char] += 1       

    return map_words_quantity

def order_dict(dict):

    items = list(dict.items())
    items.sort(key=lambda x: x[1], reverse=True)

    return items
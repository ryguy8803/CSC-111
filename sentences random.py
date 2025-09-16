import random

def main():
    tense = ["past", "present", "future"]
    quantity = [1,2]
    quantity = random.choice(quantity)
    tense = random.choice(tense)
    sentence = make_sentence(quantity, tense)
    print(sentence)
    

def get_determiner(quantity):
    if quantity == 1:
        words = ["a", "one", "the"]
    else:
        words = ["some", "many", "the"]
    # Randomly choose and return a determiner.
 
    return random.choice(words)


def get_noun(quantity):
    if quantity == 1: 
        words = ["bird", "boy", "car", "cat", "child",
        "dog", "girl", "man", "rabbit", "woman"]
    else:
        words = ["birds", "boys", "cars", "cats", "children",
        "dogs", "girls", "men", "rabbits", "women"]

    return random.choice(words)


def get_verb(quantity, tense):
    if tense == "past":
       words = ["drank", "ate", "grew", "laughed", "thought",
        "ran", "slept", "talked", "walked", "wrote"]
    if tense == "present" and quantity == 1:
        words = ["drinks", "eats", "grows", "laughs", "thinks",
        "runs", "sleeps", "talks", "walks", "writes"]
    if tense == "present" and quantity != 1:
        words = ["drink", "eat", "grow", "laugh", "think",
        "run", "sleep", "talk", "walk", "write"]
    if tense == "future":
        words = ["will drink", "will eat", "will grow", "will laugh",
        "will think", "will run", "will sleep", "will talk",
        "will walk", "will write"]

    return random.choice(words)


def make_sentence(quantity, tense):
    Dword = get_determiner(quantity)
    Nword = get_noun(quantity)
    Vword = get_verb(quantity, tense)
    Dword = Dword.capitalize()
    sentence = (f"{Dword} {Nword} {Vword}")
    return sentence

main()
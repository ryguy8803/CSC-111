import random

def main():
    tenses = ["past", "present", "future"]
    quantities = [1,2]
    for tense in tenses:
        for quantity in quantities:
            sentence = make_sentence(quantity, tense)
            print(sentence)
    

def get_determiner(quantity):
    if quantity == 1:
        words = ["a", "one", "the"]
    else:
        words = ["some", "many", "the"]
 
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


def get_preposition(quantity):
    words = ["about", "above", "across", "after", "along",
        "around", "at", "before", "behind", "below",
        "beyond", "by", "despite", "except", "for",
        "from", "in", "into", "near", "of",
        "off", "on", "onto", "out", "over",
        "past", "to", "under", "with", "without"]

    return random.choice(words)


def get_prepositional_phrase(quantity):
    Pword = get_preposition(quantity)
    Dword = get_determiner(quantity)
    Nword = get_noun(quantity)
    phrase = (f"{Pword} {Dword} {Nword}")
    return phrase
    
    
def make_sentence(quantity, tense):
    Dword = get_determiner(quantity)
    Nword = get_noun(quantity)
    Vword = get_verb(quantity, tense)
    phrase1 = get_prepositional_phrase(quantity)
    phrase2 = get_prepositional_phrase(quantity)
    phrase1 = phrase1.capitalize()
    sentence = (f"{phrase1} {phrase2} {Dword} {Nword} {Vword}")
    return sentence 

main()
# wordlist.txt is downloaded from https://github.com/OpenTaal/opentaal-wordlist
# and renamed to wordlist_dutch.txt for clarity

def load_wordlist(filename="wordlist_dutch.txt", word_length=None):
    with open(filename, "r", encoding="utf-8") as f:
        words = [line.strip() for line in f if line.strip()]
    if word_length is not None:
        words = [word for word in words if len(word) == word_length and word.isalpha() and word.islower()]
    return set(words)

def pick_words(words, number_of_words):
    if not words:
        raise ValueError("No words to choose from")
    if number_of_words > len(words):
        raise ValueError("Requested more words than available")
    import random
    return random.sample(list(words), number_of_words)

if __name__ == "__main__":
    # Example: load only 8-letter words
    eight_letter_words = load_wordlist(word_length=8)
    print(f"Loaded {len(eight_letter_words)} eight-letter words.")
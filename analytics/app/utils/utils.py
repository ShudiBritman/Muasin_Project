

def count_all_words(text, words):
    count_words = 0
    for word in text.lower().split():
        if word in words:
            count_words += 1
    return count_words
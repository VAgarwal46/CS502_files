def count_vowels(text):
    """Count the number of vowels in a string"""
    vowels = "aeiou"
    count = 0
    for char in text:
        if char.lower() in vowels:
            count += 1
    return count


def reverse_words(sentence):
    """Reverse the order of words in a sentence"""
    words = sentence.split()
    reversed_words = []
    for i in range(len(words)-1, -1, -1):
        reversed_words.append(words[i])
    return " ".join(reversed_words)


def is_palindrome(text):
    """Check if a string is a palindrome (ignoring spaces and case)"""
    # Remove spaces and convert to lowercase
    cleaned = text.replace(" ", "").lower()
    # Compare with reverse
    return cleaned == cleaned[::-1]


def capitalize_first_letter(sentence):
    """Capitalize the first letter of each word"""
    words = sentence.split()
    capitalized = []
    for word in words:
        new_word = word[0].upper() + word[1:]
        capitalized.append(new_word)
    return " ".join(capitalized)


def test():
    # Test 1: Count vowels
    test_text = "Hello World to You and Everyone"
    print(f"Text: '{test_text}'")
    print(f"Vowel count: {count_vowels(test_text)}")
    print(f"Expected: 11\n")
    
    # Test 2: Reverse words
    sentence = "The quick brown fox"
    print(f"Original: '{sentence}'")
    print(f"Reversed: '{reverse_words(sentence)}'")
    print(f"Expected: 'fox brown quick The'\n")
    
    # Test 3: Palindrome check
    test_words = ["racecar", "hello", "A man a plan a canal Panama"]
    print("Palindrome tests:")
    for word in test_words:
        print(f"  '{word}' -> {is_palindrome(word)}")
    print()
    
    # Test 4: Capitalize first letters
    test_sentence = "hello world from python"
    print(f"Original: '{test_sentence}'")
    print(f"Capitalized: '{capitalize_first_letter(test_sentence)}'")
    print(f"Expected: 'Hello World From Python'")

test()
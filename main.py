class ReverseString:
    def __init__(self, text):
        self.text = text

    def reverse_words(self):
        # Split the string into words
        words = self.text.split()
        
        # Reverse the list of words
        reversed_words = words[::-1]
        
        # Join them back into a string
        return ' '.join(reversed_words)


# Example usage
input_string = input("Enter a sentence: ")
obj = ReverseString(input_string)

result = obj.reverse_words()
print("Reversed (word by word):", result)
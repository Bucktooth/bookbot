# Accepts the text from the book as a string and returns the number of words in the string
def get_num_words(text: str) -> int:
	words = text.split()
	return len(words)

# Takes the text from the book as a string and returns the number of times each char appears in the string
def get_num_chars(text: str) -> dict[str, int]:
	num_chars = {}
	for char in text:
		char = char.lower()
		if char in num_chars:
			num_chars[char] += 1
		else:
			num_chars[char] = 1
	return num_chars

# Helper function to return the count value from sorted_list
def sort_on(sorted_list: tuple[str, int]) -> int:
	return sorted_list[1]

# Takes dict of chars and their counts and returns a list of sorted tuples
def chars_dict_to_sorted_list(num_chars: dict[str, int]) -> list[tuple[str, int]]:
	sorted_list = []
	for char, count in num_chars.items():
		sorted_list.append((char, count))
	sorted_list = sorted(sorted_list, reverse=True, key=sort_on)
	return sorted_list

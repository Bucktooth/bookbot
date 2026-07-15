import sys
from stats import get_num_words, get_num_chars, chars_dict_to_sorted_list

# Takes a filepath as input and returns the contents of the file (book) as a string
def get_book_text(path: str) -> str:
	with open(path) as f:
		return f.read()

# Print a report in this format:
def print_report(path, num_words, sorted_list):
	print("============ BOOKBOT ============")
	print(f"Analyzing book found at {path}...")
	print("----------- Word Count ----------")
	print(f"Found {num_words} total words")
	print("--------- Character Count -------")
	for char, count in sorted_list:
		if char.isalpha():
			print(f"{char}: {count}")
	print("============= END ===============")

def main():
	if len(sys.argv) < 2:
		print("Usage: python3 main.py <path_to_book>")
		sys.exit(1)
	path = sys.argv[1]
	text = get_book_text(path)
	num_words = get_num_words(text)
	num_chars = get_num_chars(text)
	sorted_list = chars_dict_to_sorted_list(num_chars)
	print_report(path, num_words, sorted_list)

if __name__ == "__main__":
	main()
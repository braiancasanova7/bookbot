from stats import get_book_test, count_words, number_of_chartypes, chars_dict_to_sorted_list
import sys

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    text: str = get_book_test(sys.argv[1])
    num_words: int = count_words(text)
    char_count: dict[str, int] = number_of_chartypes(text)
    chars_order: list[tuple[str, int]] = chars_dict_to_sorted_list(char_count)

    print_report(sys.argv[1], num_words, chars_order)

def print_report(book_path: str, num_words: int, sorted_list: list) -> str:
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for char in sorted_list:
        if char[0].isalpha():
            print(f"{char[0]}: {char[1]}")
    print("============= END ===============")

main()

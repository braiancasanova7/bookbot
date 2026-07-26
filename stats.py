def get_book_test(book_path: str) -> str:
    with open(book_path) as book:
        book_content = book.read()
    return book_content

def count_words(book_text: str) -> int:
    return len(book_text.split())

def number_of_chartypes(book_text: str) -> dict[str, int]:
    char_count = {}
    for char in book_text.lower():
        if char not in char_count:
            char_count[char] = 1
        else:
            char_count[char] += 1
    return char_count

def sort_on(char: tuple[str, int]) -> int:
    return char[1]

def chars_dict_to_sorted_list(char_dict: dict[str, int]) -> list[tuple[str, int]]:
    char_list = []
    for char in char_dict:
        char_list.append((char, char_dict[char]))
    char_sorted_list = sorted(char_list, reverse=True, key=sort_on)

    return char_sorted_list

import re
from collections import Counter


def count_specific_word(text: str, search_word: str) -> int:
    """Count how many times search_word appears in text as a whole word."""
    if not text or not search_word:
        return 0

    matches = re.findall(rf"\b{re.escape(search_word)}\b", text, flags=re.IGNORECASE)
    return len(matches)


def identify_most_common_word(text: str) -> str | None:
    """Return the most common word in the text, or None for empty input."""
    if not text or not text.strip():
        return None

    words = re.findall(r"[A-Za-z0-9']+", text.lower())
    if not words:
        return None

    most_common = Counter(words).most_common(1)
    return most_common[0][0]


def calculate_average_word_length(text: str) -> float:
    """Calculate the average length of words in the text."""
    if not text or not text.strip():
        return 0.0

    words = re.findall(r"[A-Za-z0-9']+", text)
    if not words:
        return 0.0

    total_length = 0
    for word in words:
        total_length += len(word)

    return total_length / len(words)


def count_paragraphs(text: str) -> int:
    """Count paragraphs defined by blocks of non-empty lines separated by blank lines."""
    if not text:
        return 1

    paragraphs = 0
    in_paragraph = False

    for line in text.splitlines():
        if line.strip():
            if not in_paragraph:
                paragraphs += 1
                in_paragraph = True
        else:
            in_paragraph = False

    return paragraphs if paragraphs > 0 else 1


def count_sentences(text: str) -> int:
    """Count sentences separated by periods, exclamation marks, or question marks."""
    if not text or not text.strip():
        return 1

    fragments = re.split(r"[.!?]+", text)
    sentences = [fragment for fragment in fragments if fragment.strip()]
    return len(sentences) if sentences else 1


def display_analysis(text: str, search_word: str) -> None:
    """Analyze the text and print the results."""
    word_count = count_specific_word(text, search_word)
    most_common = identify_most_common_word(text)
    average_length = calculate_average_word_length(text)
    paragraphs = count_paragraphs(text)
    sentences = count_sentences(text)

    print("\n--- Text Analysis Results ---")
    print(f"Search word: '{search_word}'")
    print(f"Count of specified word: {word_count}")
    print(f"Most common word: {most_common}")
    print(f"Average word length: {average_length:.2f}")
    print(f"Number of paragraphs: {paragraphs}")
    print(f"Number of sentences: {sentences}")
    print("-----------------------------\n")


def main() -> None:
    print("News Article Text Analysis")
    print("Enter a news article and the word to search for.")
    print("Type 'quit' at any prompt to exit.")

    while True:
        article_text = input("\nEnter article text: ").strip()
        if article_text.lower() == "quit":
            print("Exiting program.")
            break

        search_word = input("Enter search word: ").strip()
        if search_word.lower() == "quit":
            print("Exiting program.")
            break

        if not search_word:
            print("Please enter a valid search word.")
            continue

        display_analysis(article_text, search_word)

        continue_choice = input("Analyze another article? (yes/no): ").strip().lower()
        if continue_choice not in ("yes", "y"):
            print("Thank you for using the text analysis tool.")
            break


if __name__ == "__main__":
    main()

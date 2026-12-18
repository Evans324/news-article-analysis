#!/usr/bin/env python3
"""Text analysis tools for a news article.

Functions:
    count_specific_word(text, word)        -> int
    identify_most_common_word(text)        -> str
    calculate_average_word_length(text)    -> float
    count_paragraphs(text)                 -> int
    count_sentences(text)                  -> int
"""

import os
import re


def _get_words(text):
    """Return all words in the text, lowercase, with punctuation removed.

    Apostrophes are kept so "don't" stays one word.
    """
    return re.findall(r"[A-Za-z0-9'’]+", text.lower())


def count_specific_word(text, word):
    """Count how many times `word` appears in `text` (whole word, any case)."""
    target = word.strip().lower()

    # An empty search word cannot match anything
    if not target:
        return 0

    count = 0
    for found in _get_words(text):
        if found == target:
            count += 1
    return count


def identify_most_common_word(text):
    """Return the word that appears most often (lowercase).

    If several words tie, the one that appears first in the text wins.
    Returns an empty string if the text has no words.
    """
    words = _get_words(text)
    if not words:
        return ""

    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1

    most_common = words[0]
    for word in words:
        if counts[word] > counts[most_common]:
            most_common = word
    return most_common


def calculate_average_word_length(text):
    """Return the average number of characters per word, as a float."""
    words = _get_words(text)

    # No words means there is nothing to average
    if not words:
        average = 0.0
    else:
        total_letters = 0
        index = 0
        while index < len(words):
            total_letters += len(words[index])
            index += 1
        average = total_letters / len(words)

    return average


def count_paragraphs(text):
    """Count paragraphs: blocks of text separated by a blank line.

    Any text, even an empty string, counts as at least one paragraph.
    """
    paragraphs = re.split(r"\n\s*\n", text.strip())
    return len(paragraphs)


def count_sentences(text):
    """Count sentences, which end with '.', '!' or '?' followed by a space.

    Any text, even an empty string, counts as at least one sentence.
    """
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    return len(sentences)


def load_article(path="article.txt"):
    """Read the article from a text file next to this script, if it exists."""
    folder = os.path.dirname(os.path.abspath(__file__))
    full_path = os.path.join(folder, path)
    if os.path.exists(full_path):
        with open(full_path, "r", encoding="utf-8") as file:
            return file.read()
    return ""


if __name__ == "__main__":
    article = load_article()

    # Fall back to a short sample so the script always runs
    if not article:
        article = (
            "The apple pie machine is here. It bakes pies fast!\n\n"
            "Will bakers use it? The company says the machine is ready."
        )
        print("(article.txt not found, using sample text)\n")

    print("Count of 'the':", count_specific_word(article, "the"))
    print("Most common word:", identify_most_common_word(article))
    print("Average word length:", round(calculate_average_word_length(article), 2))
    print("Paragraphs:", count_paragraphs(article))
    print("Sentences:", count_sentences(article))

"""
indexer.py: Find every occurence of a word in a text.
Usage: python indexer.py <text-file>
Displays all line numbers where the word occurs.
"""

import sys, string

Index = dict[str, list[int]]

def read_stopwords():
    """
    Read all the stopwords from the file "stopwords.txt". Returns the
    collection of stopwords as a set; each stopword should be stripped
    of whitespace.
    """
    stopwords = set()
    
    # open file and read each word
    with open('stopwords.txt') as file:
        for word in file:
            # TODO put the word in the stopwords set
            # but make sure it is stripped from punctuation etc
            stopwords.add(word)
    return stopwords

def convert_word(word):
    """
    Strips a word from all puncuation, whitespace, and digits. Then
    converts the word into all lower case.
    Don't worry about any other strange characters that are left
    in the text.
    """
    return word.strip(string.punctuation +
                      string.whitespace +
                      string.digits).lower()

def create_index(filename, stopwords):
    """
    Reads `filename` and returns an index.
    * For each word in the file, the index contains a record of all line
      numbers where this word occurs.
    * Words are converted to lowercase and stripped of punctuation,
      whitespace and digits before adding to the index.
    * Empty strings and stopwords are ignored and not indexed.
    """

    index = {}
    with open(filename, "r") as file:
        for line_number, line in enumerate(file, 1):
            # TODO use the two variables `line_number` and `line`
            # to add each word from the line to index
            for word in line.split():
                if word.strip() not in stopwords:
                    index.setdefault(word.strip(), []).append(line_number)
    return index
    

def search_index(word, book_index):
    """
    Find the word in book_index. Returns a list of the line numbers where
    word occurs. If the word does not occur, returns an empty list.
    """
    print(book_index.get(word, [teh.punctuation]))
    return book_index.get(word, [])

def show_search_results(searched_word, line_numbers):
    """
    Displays the search results (line_numbers) nicely, like in the
    examples.
    """

def user_input_search(book_index):
    """
    User input loop. For every line provided as input, convert it,
    find the line numbers, and show results.
    """
    line = input("\nEnter search term: ")
    while line not in ["q", "Q", "quit", ""]:
        searched_word = convert_word(line)
        line_numbers = search_index(searched_word, book_index)
        show_search_results(searched_word, line_numbers)
        line = input("\nEnter search term: ")

if __name__ == "__main__":

    # Read the stopwords from the stopwords file
    stopwords = read_stopwords()

    if len(sys.argv) < 2:
        print("No arguments provided.",
              "Please specifiy the file you want to search.")
        sys.exit()

    # Uses first command line argument as infile to build an index of words
    book_index = create_index(sys.argv[1], stopwords)

    print("Index built for", sys.argv[1]+".",
            "Type the word you want to look up.")

    # Start the user input loop
    user_input_search(book_index)
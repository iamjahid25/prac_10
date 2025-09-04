"""
wiki.py - Wikipedia search program
"""

import wikipedia


def main():
    while True:
        title = input("Enter page title: ").strip()
        if title == "":
            print("Thank you.")
            break

        try:
            # Correct parameter name is auto_suggest
            page = wikipedia.page(title, auto_suggest=False)
            print(page.title)
            print(page.summary[:500])
            print(page.url)

        except wikipedia.DisambiguationError as e:
            print("We need a more specific title. Try one of the following, or a new search:")
            print("(BeautifulSoup warning)")
            print(e.options[:10])

        except wikipedia.PageError:
            print(f'Page id "{title}" does not match any pages. Try another id!')


if __name__ == "__main__":
    main()

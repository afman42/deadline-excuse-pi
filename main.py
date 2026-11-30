"""Write a deterministic deadline excuse for the make.fun entry."""

import os


def main():
    text = (
        "Sorry I missed the deadline. My kid locked me out and demanded $20 to let me in. "
        "I had to walk to an ATM."
    )
    assert 1 <= len(text) <= 120
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as entry:
        entry.write(text)


if __name__ == '__main__':
    main()

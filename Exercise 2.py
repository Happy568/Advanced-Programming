import random

def load_jokes(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        jokes = file.readlines()
    return jokes

def tell_joke(jokes):
    joke = random.choice(jokes).strip()
    if '?' in joke:
        setup, punchline = joke.split('?', 1)
        print(setup + '?')
        input()
        print(punchline)
    else:
        print(joke)
        input()

def main():
    jokes = load_jokes('randomJokes.txt')
    while True:
        phrase = input("Say 'Alexa tell me a Joke' or 'quit': ")
        if phrase.lower() == 'quit':
            break
        elif 'alexa tell me a joke' in phrase.lower():
            tell_joke(jokes)
        else:
            print("I don't understand.")

if __name__ == "__main__":
    main()
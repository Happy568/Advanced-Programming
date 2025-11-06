import random

def displayMenu():
    print("DIFFICULTY LEVEL")
    print("1. Easy")
    print("2. Moderate")
    print("3. Advanced")

def getLevel():
    while True:
        choice = input("Choose difficulty (1/2/3 or easy/moderate/advanced): ").strip().lower()
        if choice in ["1", "easy"]:
            return 1
        elif choice in ["2", "moderate"]:
            return 2
        elif choice in ["3", "advanced"]:
            return 3
        else:
            print("Invalid choice, try again!\n")

def randomInt(level):
    if level == 1:
        return random.randint(0, 9)
    elif level == 2:
        return random.randint(10, 99)
    else:
        return random.randint(1000, 9999)

def decideOperation():
    return random.choice(['+', '-'])

def displayProblem(num1, num2, op):
    print(f"{num1} {op} {num2} = ")
    while True:
        try:
            return int(input())
        except ValueError:
            print("Please enter a number!")

def isCorrect(answer, num1, num2, op):
    return answer == (num1 + num2 if op == '+' else num1 - num2)

def displayResults(score):
    print(f"Your score: {score}/100")
    if score >= 90:
        print("A+")
    elif score >= 80:
        print("A")
    elif score >= 70:
        print("B")
    elif score >= 60:
        print("C")
    elif score >= 50:
        print("D")
    else:
        print("F")

def main():
    while True:
        displayMenu()
        level = getLevel()
        score = 0
        for _ in range(10):
            num1 = randomInt(level)
            num2 = randomInt(level)
            op = decideOperation()
            answer = displayProblem(num1, num2, op)
            if isCorrect(answer, num1, num2, op):
                print("Correct!")
                score += 10
            else:
                print("Incorrect. Try again.")
                answer = displayProblem(num1, num2, op)
                if isCorrect(answer, num1, num2, op):
                    print("Correct!")
                    score += 5
                else:
                    print("Incorrect.")
        displayResults(score)
        again = input("Play again? (y/n): ")
        if again.lower() != 'y':
            break

if __name__ == "__main__":
    main()

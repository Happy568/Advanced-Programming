import random

def displayMenu():
    print("DIFFICULTY LEVEL")
    print("1. Easy")
    print("2. Moderate")
    print("3. Advanced")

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
    return int(input())

def isCorrect(answer, num1, num2, op):
    if op == '+':
        correct = num1 + num2
    else:
        correct = num1 - num2
    return answer == correct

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
        level = int(input())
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
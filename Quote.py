import random
import datetime

quotes = [
    "Code is like humor. When you have to explain it, it’s bad.",
    "Talk is cheap. Show me the code.",
    "Programs must be written for people to read.",
    "First, solve the problem. Then, write the code.",
    "Experience is the name everyone gives to their mistakes.",
    "In order to be irreplaceable, one must always be different."
]

def random_quote():
    today = datetime.date.today().strftime("%A, %B %d, %Y")
    print(f"\n💡 Today is {today}")
    print("Here’s your random coding quote:\n")
    print(f"👉 {random.choice(quotes)}\n")

if __name__ == "__main__":
    random_quote()

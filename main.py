from flask import Flask

app = Flask(__name__)

def is_leap(year: int) -> bool:
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

@app.route("/check/<int:year>")
def check(year):
    if is_leap(year):
        return f"{year} is a Leap Year ✅"
    else:
        return f"{year} is NOT a Leap Year ❌"

if __name__ == "__main__":
    test_year = int(input("Enter a year: "))
    print(check(test_year))

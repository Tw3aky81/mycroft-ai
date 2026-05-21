from functions.run_python_file import run_python_file


def test() -> None:
    result = run_python_file("calculator", "main.py")
    print("Result of running 'main.py' file:")
    print("Expected: should print the calculator's usage instructions")
    print(result)
    print("")

    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print("Result of running 'main.py' file:")
    print("Expected: should run the calculator...")
    print(result)
    print("")

    result = run_python_file("calculator", "tests.py")
    print("Result of running 'tests.py' file:")
    print("Expected: should run the calculator's tests successfully")
    print(result)
    print("")

    result = run_python_file("calculator", "../main.py")
    print("Result of running '../main.py' file:")
    print("Expected: this should return an error")
    print(result)
    print("")

    result = run_python_file("calculator", "nonexistent.py")
    print("Result of running 'nonexistent.py' file:")
    print("Expected: this should return an error")
    print(result)
    print("")

    result = run_python_file("calculator", "lorem.txt")
    print("Result of running 'lorem.txt' file:")
    print("Expected: this should return an error")
    print(result)
    print("")


if __name__ == "__main__":
    test()

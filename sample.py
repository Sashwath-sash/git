def greet(name):
    return f"Hello, {name}! Welcome to Git and VS Code."

def main():
    user_name = input("Enter your name: ")
    message = greet(user_name)
    print(message)

if __name__ == "__main__":
    main()
    #teat
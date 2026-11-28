def main() -> None:
    with open("data/subscribers.csv") as file:
        text = file.read()

    print(type(text))
    print(text)

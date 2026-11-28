def read_subscribers() -> str:
    with open("data/subscribers.csv") as file:
        text = file.read()
    return text


def main() -> None:
    text = read_subscribers()

    print(type(text))
    print(text)

from app.agent import get_response


def main():

    print("\n==============================")
    print("       FEWWH AI")
    print(" Your Personal AI Assistant")
    print("==============================\n")

    while True:

        user_message = input("You: ")

        if user_message.lower() == "exit":
            print("Fewwh: Goodbye!")
            break

        response = get_response(user_message)

        print("\nFewwh:", response)
        print()


if __name__ == "__main__":
    main()
from app.agent import get_response_with_memory

from app.process_memory import process_memory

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

        response = get_response_with_memory(3,user_message)

        print("\nFewwh:", response)
        print()
        process_memory(user_id=3,user_message=user_message)

if __name__ == "__main__":
    main()
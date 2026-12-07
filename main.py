"""Entry point: input -> normalise -> classify -> execute -> print."""
import greetings
from executor import Assistant

BANNER = "=" * 43


def main() -> None:
    print(BANNER, "        MINI ALEXA - VIRTUAL ASSISTANT", BANNER, sep="\n")
    name = greetings.get_user_name()
    bot = Assistant(name)
    print(f"{greetings.ASSISTANT_NAME}: {greetings.build_greeting(name)}")
    while True:
        try:
            text = input("\nYou: ")
            reply, done = bot.respond(text)
        except (KeyboardInterrupt, EOFError):
            print(f"\n{greetings.ASSISTANT_NAME}: Goodbye, {name}!")
            break
        except Exception as exc:  # last-resort guard: never crash the session
            reply, done = f"Oops, something went wrong ({exc}). Let's continue.", False
        print(f"{greetings.ASSISTANT_NAME}: {reply}")
        if done:
            break
    print(BANNER)


if __name__ == "__main__":
    main()

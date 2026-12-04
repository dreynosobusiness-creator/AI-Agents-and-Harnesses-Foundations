import os

from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY is not set")


def main() -> None:
    print("Hello from ai-agents-and-harnesses-foundations!")
    print(OPENAI_API_KEY)


if __name__ == "__main__":
    main()

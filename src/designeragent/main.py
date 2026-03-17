from dotenv import load_dotenv
load_dotenv()

from designeragent.agents.drawio.agent import DrawioAgent


def main():
    print("=== Draw.io Designer Agent ===")
    description = input("Describe your diagram: ").strip()

    if not description:
        print("No description provided.")
        return

    print("\n[Agent running...]\n")
    agent = DrawioAgent()
    result = agent.run(description)

    print("\n=== Result ===")
    print(result)


if __name__ == "__main__":
    main()
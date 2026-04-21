"""Smoke test — proves the API key and SDK wiring work end to end."""

from claude_api_course import load_client


def main() -> None:
    client = load_client()
    response = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=256,
        messages=[
            {"role": "user", "content": "Say hi in one short sentence."},
        ],
    )
    for block in response.content:
        if block.type == "text":
            print(block.text)


if __name__ == "__main__":
    main()

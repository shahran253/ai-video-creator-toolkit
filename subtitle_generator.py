
def create_subtitles():
    print("\nYOUTUBE SUBTITLE GENERATOR")

    lines = []

    print("Enter your narration line by line.")
    print("Type 'done' when finished.")

    while True:
        text = input("\nEnter subtitle: ")

        if text.lower() == "done":
            break

        if text.strip():
            lines.append(text)

    print("\n--- YOUR SUBTITLES ---")

    for number, line in enumerate(lines, 1):
        print(f"{number}. {line}")


create_subtitles()

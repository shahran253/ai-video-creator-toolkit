
def generate_story(topic):

    story_parts = [
        ("HOOK", f"What if everything you knew about {topic} was wrong?"),
        ("BEGINNING", f"Let's discover the story behind {topic}."),
        ("MYSTERY", "But something unexpected was about to happen..."),
        ("CLIMAX", "The biggest twist changes everything."),
        ("ENDING", "And now you know the hidden story.")
    ]

    print("\nSTORY GENERATOR")
    print("Topic:", topic)

    for title, description in story_parts:
        print(f"\n{title}:")
        print(description)


topic = input("Enter your story topic: ")
generate_story(topic)

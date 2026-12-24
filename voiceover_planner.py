
def create_voiceover(topic):
    print("\nVOICEOVER PLANNER")
    print("Topic:", topic)

    sections = [
        "Opening: Start with a powerful hook.",
        "Introduction: Introduce the topic clearly.",
        "Background: Explain the history.",
        "Main Story: Describe important events.",
        "Interesting Facts: Add surprising information.",
        "Ending: Finish with a memorable message."
    ]

    for i, section in enumerate(sections, 1):
        print(f"\nPart {i}: {section}")
        print("Voice: Clear and natural narration")
        print("Tone: Engaging and expressive")
        print("Pacing: Comfortable and easy to follow")


topic = input("Enter your video topic: ")
create_voiceover(topic)

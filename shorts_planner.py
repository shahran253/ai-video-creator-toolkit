
def create_shorts_plan(topic):
    scenes = [
        ("0-3 seconds", "Powerful hook to grab attention"),
        ("3-10 seconds", "Introduce the mystery or topic"),
        ("10-25 seconds", "Show the main story"),
        ("25-40 seconds", "Reveal an interesting fact"),
        ("40-50 seconds", "Build suspense"),
        ("50-60 seconds", "End with a memorable message")
    ]

    print("\nYOUTUBE SHORTS PLAN")
    print("Topic:", topic)

    for time, idea in scenes:
        print(f"\n{time}: {idea}")
        print("Visual: Engaging cinematic animation")
        print("Audio: Clear voiceover and sound effects")


topic = input("Enter your Shorts topic: ")
create_shorts_plan(topic)

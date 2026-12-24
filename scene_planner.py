
def create_scenes(topic):
    scenes = [
        ("The Hook", "Start with a surprising question."),
        ("Introduction", "Introduce the topic."),
        ("Background", "Explain how it started."),
        ("Main Story", "Show important events."),
        ("Interesting Facts", "Reveal surprising details."),
        ("Conclusion", "End with a memorable message.")
    ]

    print("\nDOCUMENTARY SCENE PLAN")
    print("Topic:", topic)

    for i, (title, description) in enumerate(scenes, 1):
        print(f"\nScene {i}: {title}")
        print(description)
        print("Visual: Cinematic animation")
        print("Audio: Narration and background music")


topic = input("Enter documentary topic: ")
create_scenes(topic)

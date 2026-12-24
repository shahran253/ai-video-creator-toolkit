
def create_sound_plan(topic):

    sounds = [
        ("Opening", "Dramatic cinematic boom"),
        ("Introduction", "Soft background atmosphere"),
        ("Mystery", "Suspense sound effect"),
        ("Action", "Impact and movement sounds"),
        ("Emotional scene", "Soft cinematic piano"),
        ("Ending", "Deep cinematic final hit")
    ]

    print("\nSOUND EFFECTS PLANNER")
    print("Topic:", topic)

    for scene, sound in sounds:
        print(f"\nScene: {scene}")
        print(f"Suggested sound: {sound}")


topic = input("Enter your video topic: ")
create_sound_plan(topic)

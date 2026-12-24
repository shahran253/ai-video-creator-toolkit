
def create_video_plan(topic, duration):
    print("\nVIDEO:", topic)
    print("DURATION:", duration)
    print("\n--- VIDEO PLAN ---")

    scenes = [
        "Powerful opening hook",
        "Introduce the topic",
        "Explain the background",
        "Show important events",
        "Reveal interesting facts",
        "Conclude with a strong message"
    ]

    for number, scene in enumerate(scenes, start=1):
        print(f"\nScene {number}: {scene}")
        print("Visual: Show cinematic documentary-style animation.")
        print("Audio: Add suitable background music and narration.")

    print("\nVideo plan completed!")


topic = input("Enter your video topic: ")
duration = input("Enter video duration: ")

create_video_plan(topic, duration)

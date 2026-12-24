
def generate_thumbnail_ideas(topic):

    ideas = [
        "A mysterious close-up with dramatic lighting",
        "A surprising before-and-after comparison",
        "A shocked character with a bold background",
        "A cinematic scene with a hidden mystery",
        "A dramatic moment with contrasting colours"
    ]

    print("\nYOUTUBE THUMBNAIL IDEAS")
    print("Video Topic:", topic)

    for number, idea in enumerate(ideas, 1):
        print(f"\nIdea {number}: {idea}")
        print("Style: High-quality cinematic 3D design")
        print("Text: Short and attention-grabbing")


topic = input("Enter your video topic: ")
generate_thumbnail_ideas(topic)

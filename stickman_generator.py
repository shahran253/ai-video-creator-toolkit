
def generate_stickman_prompt(topic):

    print("\nSTICKMAN ANIMATION PROMPT")
    print("Topic:", topic)

    scenes = [
        "A dramatic opening with a cinematic camera zoom.",
        "The stickman walks into the scene.",
        "The character looks around with realistic movements.",
        "A sudden unexpected event creates suspense.",
        "The character reacts with expressive body language.",
        "A dramatic final scene leaves viewers curious."
    ]

    for i, scene in enumerate(scenes, 1):
        print(f"\nScene {i}: {scene}")
        print("Animation: Smooth 3D character movement")
        print("Camera: Cinematic camera angles")
        print("Lighting: Dramatic realistic lighting")
        print("Sound: Suitable cinematic sound effects")


topic = input("Enter your story topic: ")
generate_stickman_prompt(topic)

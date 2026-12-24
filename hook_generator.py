
def generate_hook(topic):
    hooks = [
        f"What if everything you know about {topic} is wrong?",
        f"The untold story of {topic} will surprise you.",
        f"Nobody expected what happened next with {topic}.",
        f"Here is the truth about {topic} that you should know.",
        f"How did {topic} change the world forever?"
    ]

    print("\nVIDEO HOOK IDEAS\n")

    for number, hook in enumerate(hooks, 1):
        print(f"{number}. {hook}")


topic = input("Enter your video topic: ")
generate_hook(topic)

import math

# The Character Class
class AnimeDormCharacter:
    def __init__(self, name, sleep, friendly, strength, eating, accountability):
        self.name = name
        self.stats = [sleep, friendly, strength, eating]
        self.accountability = accountability

# --- The Character Roster ---
# (Sleep, Friendly, Strength, Eating, Accountability%)
characters = [
    AnimeDormCharacter("Luffy", 4, 5, 5, 5, 40),
    AnimeDormCharacter("Zoro", 5, 2, 5, 3, 60),
    AnimeDormCharacter("Sanji", 2, 4, 4, 5, 95),
    AnimeDormCharacter("Gojo", 3, 4, 5, 4, 50),
    AnimeDormCharacter("Sukuna", 1, 1, 5, 3, 10),
    AnimeDormCharacter("Yuji", 3, 5, 4, 4, 90),
    AnimeDormCharacter("Megumi", 4, 2, 4, 2, 85),
    AnimeDormCharacter("Nami", 2, 3, 2, 2, 100)
]

print("--- Welcome to DormHarmony: Anime Matcher ---")
print("Rate yourself from 1 to 5 for the following:")

try:
    # Taking User Input
    u_sleep = int(input("How much do you sleep? (1=Never, 5=Always): "))
    u_friendly = int(input("How friendly are you? (1=Lone Wolf, 5=Social Butterfly): "))
    u_strength = int(input("Physical/Mental Strength? (1=Chill, 5=Beast Mode): "))
    u_eating = int(input("How much do you eat? (1=Bird, 5=Black Hole): "))

    user_stats = [u_sleep, u_friendly, u_strength, u_eating]

    # Matching Logic
    best_match = None
    smallest_diff = float('inf')

    for char in characters:
        # Distance formula to find the closest match
        diff = math.sqrt(sum((u - c) ** 2 for u, c in zip(user_stats, char.stats)))
        if diff < smallest_diff:
            smallest_diff = diff
            best_match = char

    # Results
    print("\n" + "="*30)
    print(f"RESULT: You are most like {best_match.name}!")
    print(f"Accountability Score: {best_match.accountability}%")
    print("="*30)

except ValueError:
    print("\nOops! Please enter numbers only (1, 2, 3, 4, or 5).")

# THIS LINE KEEPS THE WINDOW OPEN
input("\nPress Enter to close the program...")

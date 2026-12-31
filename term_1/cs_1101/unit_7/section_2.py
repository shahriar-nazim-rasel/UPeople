raw_feedback = "  THE SPEAKER WAS GREAT but THE ROOM WAS COLD  "
cleaned = raw_feedback.strip().lower()
standardized = cleaned.replace("speaker", "presenter")
normalized = " ".join(standardized.split())
final_feedback = normalized.title()
print(f"Cleaned Feedback: {final_feedback}\n")

feedback_list = [
    final_feedback,
    "The Workshop Activities Were Very Informative",
    "The Interactive Session Was Great And Engaging",
]
with open("feedback.txt", "w", encoding="utf-8") as file:
    for item in feedback_list:
        file.write(item + "\n")

with open("feedback.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())

with open("feedback.txt", "a", encoding="utf-8") as file:
    file.write("The Venue Seating Was Comfortable\n")

with open("feedback.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())

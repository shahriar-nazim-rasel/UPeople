raw_feedback = "  THE SPEAKER WAS GREAT but THE ROOM WAS COLD  "
cleaned = raw_feedback.strip().lower()
standardized = cleaned.replace("speaker", "presenter")
normalized = " ".join(standardized.split())
final_feedback = normalized.title()
print(f"Cleaned Feedback: {final_feedback}\n")

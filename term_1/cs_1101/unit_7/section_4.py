with open("feedback.txt", "r", encoding="utf-8") as file:
    all_entries = [line.strip() for line in file if line.strip()]

total_feedback = len(all_entries)
great_mentions = sum(1 for entry in all_entries if entry.lower().find("great") != -1)

summary_text = (
    "=== Workshop Feedback Summary ===\n"
    f"Total Feedback: {total_feedback}\n"
    f"Mentions of 'Great': {great_mentions}\n"
)

with open("summary.txt", "w", encoding="utf-8") as summary_file:
    summary_file.write(summary_text)

print("=== Workshop Feedback Summary ===")
print(f"Total Feedback: {total_feedback}")
print(f"Mentions of 'Great': {great_mentions}")

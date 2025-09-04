# text_processor.py

def process_file():
    try:
        # Step 1: Read from input.txt
        with open("input.txt", "r") as infile:
            content = infile.read()

        # Step 2: Count words
        words = content.split()
        word_count = len(words)

        # Step 3: Convert text to uppercase
        processed_text = content.upper()

        # Step 4: Write processed text and word count to output.txt
        with open("output.txt", "w") as outfile:
            outfile.write("=== PROCESSED TEXT ===\n")
            outfile.write(processed_text + "\n\n")
            outfile.write(f"Word Count: {word_count}\n")

        # Step 5: Print success message
        print("✅ Processing complete! Results saved in output.txt")

    except FileNotFoundError:
        print("⚠️ input.txt not found! Please create the file first.")

# Run the function
process_file()

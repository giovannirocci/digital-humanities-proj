"""Script to calculate the average word count per sentence for the cleaned text files in a directory and save the
data to a CSV file."""
import os
import argparse
import csv


def calculate_average_sentence_length(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()
        if not lines:
            return 0, 0  # Return zero for both average and line count if no lines are found
        # Get the total number of words for each file
        total_words = sum(len(line.strip().split()) for line in lines)
        # Calculate the average word count per line (number of words / number of sentences)
        average_word_count = total_words / len(lines) if len(lines) > 0 else 0
        return average_word_count  # Return average word count and number of lines


def process_directory(directory_path, output_file):
    stats = []

    # Process each file in the directory
    for filename in os.listdir(directory_path):
        file_path = os.path.join(directory_path, filename)
        if os.path.isfile(file_path):
            avg_word_count = calculate_average_sentence_length(file_path)
            stats.append((filename, avg_word_count))

    # Write stats to the output CSV file
    with open(output_file, 'w', newline='', encoding='utf-8') as out_file:
        csv_writer = csv.writer(out_file)
        csv_writer.writerow(['Filename', 'Average Word Count per Sentence'])
        csv_writer.writerows(stats)
    print(f"Statistics written to {output_file}")


def main():
    parser = argparse.ArgumentParser(
        description="Calculate the average word count per sentence for files in a directory.")
    parser.add_argument("input_directory", type=str, help="The directory containing the text files.")
    parser.add_argument("output_file", type=str, help="The file to write the output statistics.")

    args = parser.parse_args()

    process_directory(args.input_directory, args.output_file)


if __name__ == "__main__":
    main()

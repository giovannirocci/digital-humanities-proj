"""Script to calculate lexical diversity for cleaned text files in a directory and save the data to a CSV file."""
import os
import csv
import argparse


def calculate_lexical_diversity(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        # Split the text into words
        words = file.read().split()
        # Remove repeated words
        unique_words = set(words)
        # Calculate the lexical diversity (ratio of unique words to total words in the text)
        diversity = len(unique_words) / len(words) if words else 0
    return diversity


def process_files(directory_path, output_csv):
    # Header for CSV file
    header = ['Filename', 'Lexical Diversity']

    # Data container for CSV
    diversity_data = []

    # Process each file in the input directory
    for filename in os.listdir(directory_path):
        if filename.endswith(".txt"):  # Filter for text files
            file_path = os.path.join(directory_path, filename)
            diversity = calculate_lexical_diversity(file_path)
            diversity_data.append([filename, diversity])

    # Write diversity data to CSV
    with open(output_csv, 'w', newline='', encoding='utf-8') as csvfile:
        csvwriter = csv.writer(csvfile)
        csvwriter.writerow(header)  # Write header
        csvwriter.writerows(diversity_data)  # Write data


def main():
    parser = argparse.ArgumentParser(description="Calculate lexical diversity for text files in a directory.")
    parser.add_argument("input_directory", type=str, help="The directory containing the text files.")
    parser.add_argument("output_csv", type=str, help="The CSV file to save the lexical diversity data.")

    args = parser.parse_args()

    process_files(args.input_directory, args.output_csv)


if __name__ == "__main__":
    main()

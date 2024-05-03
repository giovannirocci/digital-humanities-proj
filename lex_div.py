import os
import csv
import argparse


def calculate_lexical_diversity(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        words = file.read().split()
        unique_words = set(words)
        diversity = len(unique_words) / len(words) if words else 0
    return diversity


def process_files(directory_path, output_csv):
    # Header for CSV file
    header = ['Chunk', 'Lexical Diversity']

    # Data container for CSV
    diversity_data = []

    count = 0
    for filename in os.listdir(directory_path):
        if filename.endswith(".txt"):  # Filter for text files
            count += 1
            file_path = os.path.join(directory_path, filename)
            diversity = calculate_lexical_diversity(file_path)
            diversity_data.append([f"{directory_path.split('/')[1]} {count}", diversity])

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

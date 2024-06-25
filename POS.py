"""Script to extract POS tag frequencies from text files in a directory and save the data to a CSV file."""
from nltk.tokenize import word_tokenize
from nltk import pos_tag
from collections import Counter
import csv
import argparse
import os


def get_pos_tag_frequencies(text):
    # Tokenize the text with NLTK and get the POS tags
    tokens = word_tokenize(text)
    tags = pos_tag(tokens)
    # Count the frequency of each tag
    tag_counts = Counter(tag for word, tag in tags)
    return tag_counts


def process_files(directory_path, output_csv):
    # Define the header for the output CSV file with a set of POS tags
    predefined_tags = [
        'CC', 'CD', 'DT', 'EX', 'FW', 'IN', 'JJ', 'JJR', 'JJS',
        'LS', 'MD', 'NN', 'NNS', 'NNP', 'NNPS', 'PDT', 'POS', 'PRP',
        'PRP$', 'RB', 'RBR', 'RBS', 'RP', 'TO', 'UH', 'VB', 'VBD', 'VBG',
        'VBN', 'VBP', 'VBZ', 'WDT', 'WP', 'WP$', 'WRB'
    ]

    with open(output_csv, 'w', newline='', encoding='utf-8') as csvfile:
        csvwriter = csv.writer(csvfile)
        # Write the header
        csvwriter.writerow(['Filename'] + predefined_tags)

        # Process each file in the input directory
        for filename in os.listdir(directory_path):
            if filename.endswith(".txt"):  # Filter for text files
                file_path = os.path.join(directory_path, filename)
                with open(file_path, 'r', encoding='utf-8') as file:
                    text = file.read()
                    tag_counts = get_pos_tag_frequencies(text)
                    # Get the counts for the previously defined tags
                    row = [tag_counts.get(tag, 0) for tag in predefined_tags]
                    # Write to CSV file
                    csvwriter.writerow([filename] + row)


def main():
    # Parse command-line arguments
    parser = argparse.ArgumentParser(description="Extract POS tag frequencies from text files in a directory.")
    parser.add_argument("input_directory", type=str, help="The directory containing the text files.")
    parser.add_argument("output_csv", type=str, help="The CSV file to save the POS tag frequencies data.")

    args = parser.parse_args()

    process_files(args.input_directory, args.output_csv)


if __name__ == "__main__":
    main()

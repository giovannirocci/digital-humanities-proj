"""Script to calculate the frequency of punctuation marks in cleaned text files in a directory."""
import csv
import collections
import os
import argparse

# Define the punctuation marks to count
punctuation_marks = ['?', '!', '"', '\'', ',']

# Define the corresponding file names
file_names = ['questionmark', 'exclamationmark', 'doublequote', 'singlequote', 'comma']


def count_punctuation(text):
    # Replace all types of apostrophes with a standard apostrophe
    text = text.replace("“", '"').replace("‘", "'").replace("”", '"').replace("’", "'")
    # Use a collections.Counter to count the punctuation marks in the text
    counter = collections.Counter(text)
    # Return a dictionary with the frequency of each punctuation mark
    return {mark: counter[mark] for mark in punctuation_marks}


# Create a parser object
parser = argparse.ArgumentParser(description='Calculate punctuation frequencies in text files.')
# Add arguments for the input directory and the output directory
parser.add_argument('input_directory', type=str, help='The directory with the text files.')
parser.add_argument('output_directory', type=str, help='The directory to save the output CSV files.')
# Parse the arguments
args = parser.parse_args()

# Get a list of all text files in the input directory
text_files = [f for f in os.listdir(args.input_directory) if f.endswith('.txt')]

# Prepare the results
results = []

for text_file in text_files:
    with open(os.path.join(args.input_directory, text_file), 'r') as file:
        # Read the content of the file
        content = file.read()
        # Count the punctuation marks
        punctuation_counts = count_punctuation(content)
        # Calculate the total number of characters
        total_characters = len(content)
        # Calculate the frequency of each punctuation mark
        punctuation_frequencies = {mark: count / total_characters for mark, count in punctuation_counts.items()}
        # Add the results to the list
        results.append((text_file, punctuation_frequencies))

# Write the results to a CSV file for each punctuation mark in the output directory
for mark, file_name in zip(punctuation_marks, file_names):
    with open(os.path.join(args.output_directory, f'{args.input_directory[11]}_{file_name}.csv'), 'w',
              newline='') as file:
        writer = csv.writer(file)
        # Write the header
        writer.writerow(['Filename', f'Freq of {mark}'])
        # Write the data
        for text_file, punctuation_frequencies in results:
            writer.writerow([text_file, punctuation_frequencies.get(mark, 0)])

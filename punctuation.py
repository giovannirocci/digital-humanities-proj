import csv
import collections
import string
import os
import argparse

# Define the punctuation marks to count
punctuation_marks = ['?', '!', '"', '\'', ',']
# Define the headers for the CSV file
headers = ['Question Mark', 'Exclamation Mark', 'Double Quote', 'Single Quote', 'Comma']

def count_punctuation(text):
    # Replace all types of apostrophes with a standard apostrophe
    text = text.replace("“", '"').replace("‘", "'").replace("”", '"').replace("’", "'")
    # Use a collections.Counter to count the punctuation marks in the text
    counter = collections.Counter(text)
    # Return a dictionary with the frequency of each punctuation mark
    return {mark: counter[mark] for mark in punctuation_marks}

# Create a parser object
parser = argparse.ArgumentParser(description='Calculate punctuation frequencies in text files.')
# Add arguments for the directory and the output file
parser.add_argument('directory', type=str, help='The directory with the text files.')
parser.add_argument('output_file', type=str, help='The output CSV file.')
# Parse the arguments
args = parser.parse_args()

# Get a list of all text files in the directory
text_files = [f for f in os.listdir(args.directory) if f.endswith('.txt')]

# Prepare the results
results = []

for text_file in text_files:
    with open(os.path.join(args.directory, text_file), 'r') as file:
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

# Write the results to a CSV file
with open(args.output_file, 'w', newline='') as file:
    writer = csv.writer(file)
    # Write the header
    writer.writerow(['file'] + headers)
    # Write the data
    for text_file, punctuation_frequencies in results:
        writer.writerow([text_file] + [punctuation_frequencies.get(mark, 0) for mark in punctuation_marks])
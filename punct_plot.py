"""Script to plot the frequency of each punctuation mark from the CSV files in the input directory."""
import pandas as pd
import matplotlib.pyplot as plt
import os
import argparse

# Define the punctuation marks and their corresponding file names
punctuation_marks = ['Freq of ?', 'Freq of !', 'Freq of "', 'Freq of \'', 'Freq of ,']
file_names = ['questionmark', 'exclamationmark', 'doublequote', 'singlequote', 'comma']

# Create a parser object
parser = argparse.ArgumentParser(description='Plot punctuation frequencies in text files.')
# Add arguments for the input directory and the output directory
parser.add_argument('input_directory', type=str, help='The directory with the CSV files.')
parser.add_argument('output_directory', type=str, help='The directory to save the plots.')
# Parse the arguments
args = parser.parse_args()

# Loop over the punctuation marks and their file names
for mark, file_name in zip(punctuation_marks, file_names):
    if "Dickens" in args.input_directory:
        file_name = f"D_{file_name}.csv"
    elif "Twain" in args.input_directory:
        file_name = f"T_{file_name}.csv"

    # Read the CSV file into a pandas DataFrame
    df = pd.read_csv(os.path.join(args.input_directory, file_name))

    # Plot the frequency of the punctuation mark in each file
    plt.figure(figsize=(10, 6))
    plt.bar(df.index, df[mark], color='magenta')
    plt.title(f'Frequency of {mark.lstrip("Freq of")} in each file')
    plt.xlabel('Chunks of Text')
    plt.ylabel('Frequency')
    plt.xticks(rotation=90)
    plt.tight_layout()
    # Save the plot in the 'plots' folder of the corresponding author
    plt.savefig(os.path.join(args.output_directory, f'{file_name}.png'))

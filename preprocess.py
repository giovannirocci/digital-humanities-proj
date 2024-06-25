"""Script to preprocess the raw data by removing the Project Gutenberg boilerplate, cleaning the text, and splitting
it into chunks of a fixed number of sentences."""
import os
import argparse
import regex as re
import nltk


def remove_boilerplate(input_file):
    # Define the start and end markers for the Project Gutenberg boilerplate
    start_marker = re.compile(r"\*\*\* START OF (THE|THIS) PROJECT GUTENBERG EBOOK")
    end_marker = re.compile(r"\*\*\* END OF (THE|THIS) PROJECT GUTENBERG EBOOK")
    start_found = False
    lines_to_write = []
    # Read the input file line by line
    with open(input_file, 'r', encoding='utf-8') as infile:
        for line in infile:
            if not start_found:
                if start_marker.search(line):
                    start_found = True
            else:  # Start has been found
                if end_marker.search(line):
                    break
                # Append the line if the end has not been found
                lines_to_write.append(line)

    return lines_to_write


def clean_lines(lines):
    cleaned = []
    # Remove leading whitespace and empty lines
    for line in lines:
        if line != "\n":
            line = line.lstrip()
            cleaned.append(line)
    return cleaned


def split_in_chunks(lines, n):
    # Join the lines list into a single string and replace newline characters with spaces
    text = ''.join(lines)
    text = text.replace('\n', ' ')
    # Use NLTK to tokenize the text into sentences
    sentences = nltk.sent_tokenize(text)
    chunks = []
    # Split the sentences into chunks of size n
    for i in range(0, len(sentences), n):
        chunk = '\n'.join(sentences[i:i + n])
        chunks.append(chunk)
    return chunks


# Write the output to a file
def write_output(lines, output_file):
    with open(output_file, 'w', encoding='utf-8') as outfile:
        outfile.writelines(lines)


def main():
    parser = argparse.ArgumentParser(description='Preprocess the raw data')

    parser.add_argument('-i', '--input', type=str, help='Path to the raw data', required=True)
    parser.add_argument('-o', '--output', type=str, help='Path to the preprocessed data', required=True)
    parser.add_argument('-s', '--sentences_number', type=int, help='Number of sentences for each chunk', required=True)

    args = parser.parse_args()

    # Create the output directory if it doesn't exist
    os.makedirs(args.output, exist_ok=True)

    # Process each text file in the input directory
    for filename in os.listdir(args.input):
        if filename.endswith('.txt'):
            input_file_path = os.path.join(args.input, filename)
            # Create the base output file path
            output_file_path_base = os.path.join(args.output, f"CLEAN_{os.path.splitext(filename)[0]}")
            # Remove the Project Gutenberg boilerplate, clean the text, and split it into chunks
            lines = remove_boilerplate(input_file_path)
            lines = clean_lines(lines)
            chunks = split_in_chunks(lines, args.sentences_number)

            # Write each chunk to a separate file
            for i, chunk in enumerate(chunks):
                output_file_path = f"{output_file_path_base}_{i}.txt"
                write_output(chunk, output_file_path)
                print(f"Processed {filename} - Chunk {i}")


if __name__ == "__main__":
    main()

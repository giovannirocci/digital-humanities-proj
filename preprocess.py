""" This script takes the unaltered txt files of all the books in the raw folder and
deletes all the Gutenberg boilerplate. write arguments for the script to be able to create
different kinds of preprocessed data (ex. lowercase/ exclude stopwords/ etc.... ) """

import os
import argparse
import regex as re
import nltk


def remove_boilerplate(input_file):
    start_marker = re.compile(r"\*\*\* START OF (THE|THIS) PROJECT GUTENBERG EBOOK")
    end_marker = re.compile(r"\*\*\* END OF (THE|THIS) PROJECT GUTENBERG EBOOK")
    start_found = False
    lines_to_write = []

    with open(input_file, 'r', encoding='utf-8') as infile:
        for line in infile:
            if not start_found:
                if start_marker.search(line):
                    start_found = True
            else:  # Start has been found
                if end_marker.search(line):
                    break
                lines_to_write.append(line)

    return lines_to_write


def clean_lines(lines):
    cleaned = []
    for line in lines:
        if line != "\n":
            line = line.lstrip()
            cleaned.append(line)
    return cleaned


def split_in_chunks(lines, n):
    text = ''.join(lines)
    text = text.replace('\n', ' ')
    sentences = nltk.sent_tokenize(text)
    chunks = []
    for i in range(0, len(sentences), n):
        chunk = '\n'.join(sentences[i:i + n])
        chunks.append(chunk)
    return chunks


def write_output(lines, output_file):
    with open(output_file, 'w', encoding='utf-8') as outfile:
        outfile.writelines(lines)


def main():
    parser = argparse.ArgumentParser(description='Preprocess the raw data')

    parser.add_argument('-i', '--input', type=str, help='Path to the raw data', required=True)
    parser.add_argument('-o', '--output', type=str, help='Path to the preprocessed data', required=True)
    parser.add_argument('-l', '--lowercase', action='store_true', help='Convert text to lowercase')
    parser.add_argument('-rs', '--remove_stopwords', action='store_true', help='Remove stopwords')
    parser.add_argument('-s', '--sentences_number', type=int, help='Number of sentences for each chunk', required=True)

    args = parser.parse_args()

    # Create the output directory if it doesn't exist
    os.makedirs(args.output, exist_ok=True)

    for filename in os.listdir(args.input):
        if filename.endswith('.txt'):
            input_file_path = os.path.join(args.input, filename)
            output_file_path_base = os.path.join(args.output, f"CLEAN_{os.path.splitext(filename)[0]}")

            lines = remove_boilerplate(input_file_path)
            lines = clean_lines(lines)
            chunks = split_in_chunks(lines, args.sentences_number)

            for i, chunk in enumerate(chunks):
                output_file_path = f"{output_file_path_base}_{i}.txt"
                write_output(chunk, output_file_path)
                print(f"Processed {filename} - Chunk {i}")


if __name__ == "__main__":
    main()

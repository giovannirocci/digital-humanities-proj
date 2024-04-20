""" This script takes the unaltered txt files of all the books in the raw folder and
deletes all the Gutenberg boilerplate. write arguments for the script to be able to create
different kinds of preprocessed data (ex. lowercase/ exclude stopwords/ etc.... ) """

import os
import argparse
import sys
import regex as re
import spacy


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


nlp = spacy.load('en_core_web_sm')


def tokenize(lines):
    tokenized_lines = []

    for line in lines:
        doc = nlp(line)
        tokenized = " ".join([token.text for token in doc])

        tokenized_lines.append(tokenized)
    return tokenized_lines


def write_output(lines, output_file):
    with open(output_file, 'w', encoding='utf-8') as outfile:
        outfile.writelines(lines)


def main():
    parser = argparse.ArgumentParser(description='Preprocess the raw data')

    parser.add_argument('-i', '--input', type=str, help='Path to the raw data', required=True)
    parser.add_argument('-o', '--output', type=str, help='Path to the preprocessed data', required=True)
    parser.add_argument('-l', '--lowercase', action='store_true', help='Convert text to lowercase')
    parser.add_argument('-rs', '--remove_stopwords', action='store_true', help='Remove stopwords')
    parser.add_argument('-at', '--already_tokenized', action='store_true', help='Specify if the input is already tokeinzed')

    args = parser.parse_args()

    # Create the output directory if it doesn't exist
    os.makedirs(args.output, exist_ok=True)

    for filename in os.listdir(args.input):
        if filename.endswith('.txt'):
            input_file_path = os.path.join(args.input, filename)
            output_file_path = os.path.join(args.output, f"CLEAN_{filename}")
            lines = remove_boilerplate(input_file_path)
            lines = clean_lines(lines)
            if not args.already_tokenized:
                tokenized = tokenize(lines)
                write_output(tokenized, output_file_path)
            else:
                write_output(lines, output_file_path)
            print(f"Processed {filename}")


if __name__ == "__main__":
    main()

""" This script takes the unaltered txt files of all the books in the raw folder and
deletes all the Gutenberg boilerplate. write arguments for the script to be able to create
different kinds of preprocessed data (ex. lowercase/ exclude stopwords/ etc.... ) """

import os
import argparse
import sys
import regex as re

parser = argparse.ArgumentParser(description='Preprocess the raw data')

parser.add_argument('--input', type=str, help='Path to the raw data', required=True)
parser.add_argument('--output', type=str, help='Path to the preprocessed data', required=True)
parser.add_argument('-l', '--lowercase', action='store_true', help='Convert text to lowercase')
parser.add_argument('-rs', '--remove_stopwords', action='store_true', help='Remove stopwords')


def remove_boilerplate(input_file, output_file):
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

  with open(output_file, 'w', encoding='utf-8') as outfile:
    outfile.writelines(lines_to_write)


def process_directory(input_dir, output_dir):
  for filename in os.listdir(input_dir):
    if filename.endswith('.txt'):
      input_file_path = os.path.join(input_dir, filename)
      output_file_path = os.path.join(output_dir, filename)
      remove_boilerplate(input_file_path, output_file_path)
      print(f"Processed {filename}")


def main():

  parser = argparse.ArgumentParser(description='Preprocess the raw data')

  parser.add_argument('--input', type=str, help='Path to the raw data', required=True)
  parser.add_argument('--output', type=str, help='Path to the preprocessed data', required=True)
  parser.add_argument('-l', '--lowercase', action='store_true', help='Convert text to lowercase')
  parser.add_argument('-rs', '--remove_stopwords', action='store_true', help='Remove stopwords')

  args = parser.parse_args()

  # Create the output directory if it doesn't exist
  os.makedirs(args.output, exist_ok=True)

  # Process each file in the input directory
  process_directory(args.input, args.output)


if __name__ == "__main__":
  main()
""" This script takes the unaltered txt files of all the books in the raw folder and
deletes all the Gutenberg boilerplate. write arguments for the script to be able to create
different kinds of preprocessed data (ex. lowercase/ exclude stopwords/ etc.... ) """

import argparse
import sys

parser = argparse.ArgumentParser(description='Preprocess the raw data')

parser.add_argument('--input', type=str, help='Path to the raw data', required=True)
parser.add_argument('--output', type=str, help='Path to the preprocessed data', required=True)
parser.add_argument('-l', '--lowercase', action='store_true', help='Convert text to lowercase')
parser.add_argument('-rs', '--remove_stopwords', action='store_true', help='Remove stopwords')
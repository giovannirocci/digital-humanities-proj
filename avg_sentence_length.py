import os
import argparse

def calculate_average_sentence_length(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()
        if not lines:
            return 0, 0  # Return zero for both average and line count if no lines are found
        total_words = sum(len(line.strip().split()) for line in lines)
        average_word_count = total_words / len(lines) if len(lines) > 0 else 0
        return average_word_count, len(lines)  # Return average word count and number of lines

def process_directory(directory_path, output_file):
    stats = []
    total_words = 0
    total_sentences = 0

    # Process each file in the directory
    for filename in os.listdir(directory_path):
        file_path = os.path.join(directory_path, filename)
        if os.path.isfile(file_path):
            avg_word_count, num_lines = calculate_average_sentence_length(file_path)
            stats.append(f"{filename}: Average Word Count per Sentence = {avg_word_count:.2f}, Number of Sentences = {num_lines}\n")
            total_words += avg_word_count * num_lines
            total_sentences += num_lines

    # Calculate total average word count for all files
    if total_sentences > 0:
        total_average_word_count = total_words / total_sentences
        stats.append(f"Total Average Word Count Across All Files = {total_average_word_count:.2f}\n")

    # Write stats to the output file
    with open(output_file, 'w', encoding='utf-8') as out_file:
        out_file.writelines(stats)
    print(f"Statistics written to {output_file}")

def main():
    parser = argparse.ArgumentParser(description="Calculate the average word count per sentence for files in a directory.")
    parser.add_argument("input_directory", type=str, help="The directory containing the text files.")
    parser.add_argument("output_file", type=str, help="The file to write the output statistics.")

    args = parser.parse_args()

    process_directory(args.input_directory, args.output_file)

if __name__ == "__main__":
    main()

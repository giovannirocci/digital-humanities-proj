"""Script to merge all CSV files with extracted features from one or two directories into a single CSV file,
that constitutes classifier training data."""
import pandas as pd
import os
import argparse


def merge_csv_files(directory):
    # Initialize an empty DataFrame
    merged_df = pd.DataFrame()

    # Iterate over all files in the given directory
    for filename in os.listdir(directory):
        if filename.endswith(".csv"):
            file_path = os.path.join(directory, filename)
            # Read the CSV file into a DataFrame
            df = pd.read_csv(file_path)
            # If the merged DataFrame is empty, assign the current DataFrame to it
            if merged_df.empty:
                merged_df = df
            else:
                # Otherwise, merge the DataFrames on the filename column
                merged_df = pd.merge(merged_df, df, on='Filename')

    # Add a column for the author based on the directory name
    if "Dickens" in directory:
        merged_df["Author"] = "Dickens"
    elif "Twain" in directory:
        merged_df["Author"] = "Twain"

    return merged_df


# Function to get the author name for the test data
def get_author_from_filename(filename):
    if "Life_on_the_Mississippi" in filename:
        return "Twain"
    elif "The_mystery_of_Edwin_Drood" in filename:
        return "Dickens"
    else:
        return ""


def main():
    # Parse command-line arguments
    parser = argparse.ArgumentParser(description="Merge CSV files from given directories.")
    parser.add_argument("-d1", "--directory1", type=str, help="The first directory containing CSV files.")
    parser.add_argument("-d2", "--directory2", required=False, type=str,
                        help="The second directory containing CSV files.")
    parser.add_argument("-o", "--output_file", type=str, help="The file to write the merged CSV.")
    parser.add_argument("-test", required=False, type=bool, help="Whether the (classifier) test data is being merged.")
    args = parser.parse_args()

    df_1 = merge_csv_files(args.directory1)

    # If a second directory is provided, merge the files from both directories
    if not args.test:
        df_2 = merge_csv_files(args.directory2)
        final_df = pd.concat([df_1, df_2], axis=0, ignore_index=True)
    else:
        # If the test data is being merged, only use the first directory
        final_df = df_1
        # Add a column for the actual author based on the filename
        final_df["Actual Author"] = final_df["Filename"].apply(get_author_from_filename)

    # Drop unnecessary columns
    final_df = final_df.drop(columns=["Interjections", "Total Nouns", "Total Verbs", "Pronouns", "Freq of '", "Freq "
                                                                                                              "of \""])
    # Write the merged DataFrame to a CSV file
    final_df.to_csv(args.output_file, index=False)


if __name__ == "__main__":
    main()

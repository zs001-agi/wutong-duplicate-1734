import os
import hashlib
import json
from argparse import ArgumentParser

def hash_file(file_path):
    with open(file_path, 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()

def find_duplicates(directory):
    file_hashes = {}
    duplicates = []

    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith('.txt'):  # Example: only process .txt files
                file_path = os.path.join(root, file)
                hash_value = hash_file(file_path)
                
                if hash_value in file_hashes:
                    duplicates.append((hash_value, file_path))
                else:
                    file_hashes[hash_value] = file_path
    
    return duplicates

def save_duplicates(duplicates, output_file):
    with open(output_file, 'w') as f:
        json.dump(duplicates, f, indent=4)

if __name__ == "__main__":
    parser = ArgumentParser(description="Duplicate file finder with hash comparison")
    parser.add_argument("directory", type=str, help="Directory to search for duplicates")
    parser.add_argument("--json", action="store_true", help="Output results in JSON format")
    parser.add_argument("--output", type=str, help="File to save the output")

    args = parser.parse_args()

    try:
        duplicates = find_duplicates(args.directory)
        
        if args.json:
            save_duplicates(duplicates, 'duplicates.json')
        else:
            print("Duplicate files:")
            for hash_value, file_path in duplicates:
                print(f"Hash: {hash_value}, File: {file_path}")
    
    except Exception as e:
        print(f"An error occurred: {e}")
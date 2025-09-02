import os
import glob
import tifffile
import natsort
import argparse

def get_args():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="A command-line tool to stack TIFF sequences from directories.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )
    parser.add_argument(
        "-i", "--input",
        required=True,
        help="Path to the source directory. Can be a parent folder of sequences or a single folder of images."
    )
    parser.add_argument(
        "-o", "--output",
        required=True,
        help="Path to the destination directory for the final stacked TIFFs."
    )
    return parser.parse_args()

def process_sequence(sequence_path, output_dir):
    """Processes a single directory of images into a TIFF stack."""
    print(f"\nProcessing directory: '{os.path.basename(sequence_path)}'")
    
    # Find all .tif files in the target directory
    image_files = glob.glob(os.path.join(sequence_path, '*.tif'))
    
    if not image_files:
        print("  Warning: No .tif files found in this directory. Skipping.")
        return

    # Sort images naturally (e.g., img1, img2, ... img10)
    sorted_files = natsort.natsorted(image_files)

    # Define the output file path.
    sequence_name = os.path.basename(sequence_path)
    output_path = os.path.join(output_dir, f"{sequence_name}_stack.tif")
    
    # Write the sorted images to the new stack file
    try:
        with tifffile.TiffWriter(output_path) as stack:
            total_files = len(sorted_files)
            for i, filename in enumerate(sorted_files):
                print(f"\r  Status: Adding image {i+1} of {total_files}", end="")
                image_data = tifffile.imread(filename)
                stack.save(image_data)
        # Pad with spaces to clear the line in the terminal
        print(f"\r  Status: Stack created successfully: {os.path.basename(output_path)}      ")
    except Exception as e:
        print(f"\n  Error: Failed to process {sequence_name}. Reason: {e}")

def main(input_dir, output_dir):
    """
    Identifies image sequences and saves each as a stacked TIFF file.
    """
    os.makedirs(output_dir, exist_ok=True)

    # Case 1: The input directory contains subdirectories (each a sequence)
    subdirectories = [f.path for f in os.scandir(input_dir) if f.is_dir()]

    if subdirectories:
        print(f"Found {len(subdirectories)} subdirectories to process.")
        for subdir_path in subdirectories:
            process_sequence(subdir_path, output_dir)
            
    # Case 2: The input directory itself is a single sequence of .tif files
    elif glob.glob(os.path.join(input_dir, '*.tif')):
        print("No subdirectories detected. Processing the input directory as a single sequence.")
        process_sequence(input_dir, output_dir)
        
    # Case 3: No valid image sequences found
    else:
        print(f"Error: No subdirectories or .tif files found in '{input_dir}'. Please verify the path.")
        return

    print("\nProcessing complete.")

if __name__ == "__main__":
    args = get_args()
    main(args.input, args.output)

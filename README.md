# Batch TIFF Stacker

A Python CLI tool for batch-stacking 2D TIFF sequences from subfolders. It uses natural sorting to ensure correct frame order.

### Prerequisites

- Python 3.6+
- pip

### Usage

1.  **Clone & Install Dependencies:**
    ```bash
    git clone [https://github.com/your-username/batch-tiff-stacker.git](https://github.com/your-username/batch-tiff-stacker.git)
    cd batch-tiff-stacker
    pip install -r requirements.txt
    ```

2.  **Run the Script:**
    Provide an input directory containing subfolders of `.tif` files and an output directory for the final stacks.
    ```bash
    python batch_stacker.py -i /path/to/input_folders -o /path/to/output_destination
    ```
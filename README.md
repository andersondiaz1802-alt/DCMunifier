## DICOM Consolidator

This desktop app consolidates DICOM study files from multiple subfolders into a single destination folder, automatically splitting them into multiple parts when the file count exceeds a configurable limit.

## Problem

DICOM studies are typically exported across multiple subfolders (one per series). Manually merging hundreds or thousands of images is slow and prone to human error. This tool automates the process in a single step through a simple UI.

## Features

- Iterates over all subfolders of a selected directory.
- Sorts files in natural order (e.g., `serie_2` before `serie_10`).
- Supports a configurable file limit per output folder (default: 1,300 to avoid manual upload errors in DCM4CHEE), automatically creating additional subfolders as needed.
- Does not overwrite existing files: if a filename already exists in the output folder, the file is skipped.
- Resumable execution: ignores already consolidated files and picks up where it left off.
- Displays a summary of the number of files moved and skipped.

## Requirements

- Python 3.8 or higher
- Tkinter

Uses only standard libraries with no external dependencies. If you installed Python on macOS via Homebrew and Tkinter is missing, run:

```bash
brew install python-tk
```

## Usage

```bash
git clone [https://github.com/andersondiaz1802-alt/DCMunifier.git](https://github.com/andersondiaz1802-alt/DCMunifier.git)
cd DCMunifier
python3 main.py
```

The UI is in Spanish:

1. Click **"Examinar"** and select the main study folder.
2. Click **"Consolidar archivo"**.
3. Verify the final result.

## Example

**Before:**
```text
study/
├── serie_1/    (900 files)
└── serie_2/    (900 files)
```

**After** *(assuming no duplicate filenames)*:
```text
study/
├── serie_0/            (1300 files)
├── serie_0_parte_2/    (500 files)
├── serie_1/            (empty)
└── serie_2/            (empty)
```

## Settings

The file limit per folder can be changed at the top of `main.py`:

```python
MAX_ARCHIVOS = 1300
```

## Known Limitations

- Moves all files without checking whether they are valid `.dcm` files.
- Files with duplicate names are skipped and left in their original folders.
- Original folders are not deleted.
- The `serie_0` and `serie_0_parte_N` folders are treated as destination folders, so their contents are not processed.

## Next Steps

1. Validate each file as a DICOM file using the `pydicom` library.
2. Handle duplicate filenames without skipping images.
3. Add an option to copy files instead of moving them.
4. Add automated tests.

## Privacy

This repository does not include any medical images or patient data.

## Author

Anderson Diaz — [LinkedIn](https://www.linkedin.com/in/adn09/) | [GitHub](https://github.com/andersondiaz1802-alt)

> **Warning:** Files are **moved**, not copied. It is strongly recommended to work on a backup copy of the study.

## DICOM Consolidator

This desktop app unifies in a subfolder the files of a DICOM study originally ordered by various subfolders and also divide it in X parts when the amount of files exceed a configurable limit


## Problem

The DICOM studies usually are exported in a lot of subfolders per series. Unify manually hundreds or thousands images is a slow process and can lead in human errors. This tool make this in just one-step through a simple UI.

## Features

- Iterates over subfolders of a folder selected.
- Order the files in natural way (serie_2 before serie_10).
- The number of files in the output folder(s) can be set by a configurable limit (1300 default to avoid errors of manual uploads in DCM4CHEE) and create an additional subfolders if is necessary.
- Do not overwrite: if the name already exists in the output, skips the file.
- Could be executed again: ignores the files already unified and continues where it leaves before.
- Deploy a summary of amount of files moved and skipped

## Requirements

- Python 3.8 or above
- Tkinter

Only uses standard libraries, without external dependencies. If you already installed Python in macOS with Homebrew and Tkinter is missing:

brew install python-tk

## USE 

git clone https://github.com/andersondiaz1802-alt/DCMunifier.git
cd DCMunifier
python3 main.py

The UI is in spanish languaje:

1. Go to "Examinar" and select the principal folder of the study
2. Press "Consolidar archivo" 
3. Verify the final result


*WARNING* The files are moved, not copied. Is recommended to work with a copy of the study



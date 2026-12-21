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

- git clone https://github.com/andersondiaz1802-alt/DCMunifier.git
- cd DCMunifier
- python3 main.py

The UI is in spanish languaje:

1. Go to "Examinar" and select the principal folder of the study
2. Press "Consolidar archivo" 
3. Verify the final result

## Example

*Before*
study/
├── serie_1/    (900 files)
└── serie_2/    (900 files)

*After: If there is not duplicated file names*
estudio/
├── serie_0/            (1300 files)
├── serie_0_parte_2/    (500 files)
├── serie_1/            (empty)
└── serie_2/            (empty)

## Settings

The limit per folder can be changed in the beggining of main.py:

MAX_ARCHIVOS = 1300

## Known limits
- Move all the files, without check if is a .dcm file.
- The files with repeated name are skipped and leads in their original folder
- The original folders are not deleted.
- The folders "serie_0" and "serie_0_parte_N" are treated as destination, so their content are not proccesed.

## NEXT STEPS

1. To validate each file are DICOM with pydicom library
2. To resolve repeated or duplicated names withput skip images
3. Add the copy option instead of movde
4. Add automatic tests

## PRIVACY

This repository do not include any images or patien data


## Autor

Anderson Diaz https://www.linkedin.com/in/adn09/ - https://github.com/andersondiaz1802-alt

*WARNING* The files are moved, not copied. Is recommended to work with a copy of the study



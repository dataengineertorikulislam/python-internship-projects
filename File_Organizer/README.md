# File Organizer

A Python script that sorts files in the `TestFiles` folder into
subfolders by file type.

## Categories

| Folder | Extensions |
|--------|------------|
| Images | .jpg, .jpeg, .png |
| Documents | .pdf, .txt, .docx |
| Python | .py |
| Others | everything else |

## How to Run

1. Put some files directly inside `TestFiles`.
2. Run:

```bash
python file_organizer.py
```

If a file with the same name already exists in the target folder, it is skipped.
If `TestFiles` does not exist, the script shows a clear message.

## Sample Output

```
Test folder path: ...\File_Organizer\TestFiles
Moved notes.pdf to Documents
Moved photo.jpg to Images
Moved test.py to Python
Moved data.xyz to Others
Done. 4 file(s) organized.
```
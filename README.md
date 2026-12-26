# folder-organizer

This is a Python script which prompts for a folder path and then organizes said folder by file extension.

![folder-organizer preview](assets/preview.png)

## Requirements

- Python 3.8 or newer
- Standard library only

## Usage

Interactive:

```bash
python3 organize2.py
```

```text
Enter Path:
```

Non-interactive:

```bash
python3 organize2.py ~/Downloads
python3 organize2.py ~/Downloads --dry-run
```

`--dry-run` prints what would move without moving anything.

Example:

```text
Moved 3 file(s):
  notes.txt -> txt/notes.txt
  photo.jpg -> jpg/photo.jpg
  report.PDF -> pdf/report.PDF
Left in place 2 item(s):
  .secret (hidden file)
  README (no extension)
```

## Safety

- Only files directly inside the chosen folder are moved. Subfolders are not scanned.
- Hidden files (names starting with `.`), symbolic links, `organize2.py`, and `organize2.exe` are left alone.
- Files with no extension are left where they are.
- An existing file is never overwritten. If the destination name is taken, a numbered name such as `photo (1).jpg` is used.
- Extension folders are lowercase, so `report.PDF` goes into `pdf`.

## Windows executable

[`organize2.exe`](https://github.com/1amASK/folder-organizer/raw/main/organize2.exe) is the original 2023 Windows build of the earlier script. It does not include the safety checks above. Prefer running `organize2.py` with Python 3.

## License

[MIT](LICENSE)

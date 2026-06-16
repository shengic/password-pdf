# Password PDF Unlocker

A small Python utility that removes passwords from PDF files when you already know the password.

The script asks for:

- The folder containing password-protected PDF files
- The PDF password

It creates an `unencrypted` folder next to the protected PDF folder and saves unlocked copies there.

## Example

If your protected PDFs are in:

```text
J:\mypython\password pdf\pdf
```

The unlocked PDFs will be written to:

```text
J:\mypython\password pdf\unencrypted
```

## Requirements

Install the required Python package:

```bash
pip install pikepdf
```

## Usage

Run the script:

```bash
python removePassword.py
```

Then enter the requested folder path and password when prompted.

## Notes

- The password is requested at runtime and is not stored in the script.
- The `pdf/` and `unencrypted/` folders are ignored by Git so PDF files are not accidentally committed.
- Only use this for PDFs you own or have permission to unlock.
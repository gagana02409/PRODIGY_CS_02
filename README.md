# Task 02: Pixel Manipulation for Image Encryption

**Internship:** Prodigy InfoTech – Cyber Security Internship  
**Task:** 02  
**Language:** Python

## Project Overview

This project demonstrates image encryption and decryption using pixel manipulation and the XOR (Exclusive OR) operation.

The program allows users to select an image from their computer, encrypt or decrypt it using a numerical key, and choose where to save the processed image.

## Features

- Encrypt images using XOR-based pixel manipulation.
- Decrypt encrypted images using the same key.
- Select images using a file browser.
- Choose an output location using a Save dialog.
- Support PNG, JPG, JPEG, BMP, and GIF as input formats supported by Pillow.
- Save processed images in PNG format.
- Validate encryption keys (0–255).
- Handle invalid inputs and missing file selections.
- Preserve the image's alpha channel during processing.

## Technologies Used

- Python 3
- Pillow (PIL)
- Tkinter

## Requirements

- Python 3.12 or later
- Pillow library

## Installation

1. Clone or download this repository.
2. Open the project folder in a terminal.
3. Install Pillow:

```bash
python -m pip install Pillow
```

## How to Run

Execute the following command:

```bash
python image_encryption.py
```

1. Choose encryption or decryption.
2. Browse and select an image.
3. Choose where to save the processed image.
4. Enter an encryption key between 0 and 255.
5. The processed image will be saved in PNG format.

**Important:** Use the same key for encryption and decryption.

## How It Works

The program applies the XOR operation to each red, green, and blue pixel value.

The same XOR operation reverses the transformation when the same key is used:

`Original Pixel XOR Key = Encrypted Pixel`

`Encrypted Pixel XOR Key = Original Pixel`

The alpha channel (transparency) remains unchanged.

## Testing

The program was tested with multiple images and encryption keys.

The decrypted images were compared with their original images using pixel-by-pixel verification. The tested images were identical after decryption.

## Limitations and Security Disclaimer

This project is an educational demonstration of pixel manipulation and XOR operations.

The single-key XOR method is not secure encryption for protecting confidential images. It should not be used for real-world data confidentiality.

## Learning Outcomes

- Understanding image processing with Pillow.
- Learning pixel-level manipulation.
- Understanding the XOR operation.
- Implementing reversible transformations.
- Working with file dialogs using Tkinter.
- Handling user input and exceptions in Python.

---

**Developed as part of the Prodigy InfoTech Cyber Security Internship.**
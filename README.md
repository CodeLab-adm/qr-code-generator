# 📱 QR Code Generator

**CodeLab | 100 Days of Code | Python Edition | Day 03**

A simple Python application that generates QR Code images from text or URLs.

## 🚀 Features

- Generate QR Codes from text or links.
- Customize the output file name.
- Save QR Codes as PNG images.
- Automatically add the `.png` extension when needed.
- Handle basic file-saving errors.

## 🛠️ Technologies

- Python 3
- [qrcode](https://pypi.org/project/qrcode/)
- [Pillow](https://pypi.org/project/pillow/)

## 💻 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/CodeLab-adm/qr-code-generator.git
```

### 2. Navigate to the project directory

```bash
cd qr-code-generator
```

### 3. Install the dependencies

```bash
python3 -m pip install "qrcode[pil]"
```

### 4. Run the application

```bash
python3 main.py
```

## 🖥️ Example Usage

```text
Enter a link or text: https://github.com/CodeLab-adm

File name (default: qrcode.png): codelab

Saved as codelab.png
```

The generated QR Code will be saved as a PNG image in the current working directory.

## 🎯 Project Goal

This project is part of **100 Days of Code: Python Edition**, an initiative by CodeLab to build practical projects, improve programming skills, and share the learning journey.

**One day. One project. One step forward.**

---

**CodeLab**

*We don't just write code. We build things.*
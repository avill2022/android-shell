# Android Shell

Android Shell is a CLI tool to refactor and prepare Android projects quickly.

It helps you:

- Refactor package names
- Update Manifest references
- Edit Gradle files
- Update Firebase configs
- Clean unnecessary files
- Validate Android project structure

---

## Installation

### Option 1 — Install from local source

pip install .

### Option 2 — Install in editable mode (recommended for development)
pip install -e .

## Usage

After installation:

android-shell --help

## Example: Using with MyShellApplicationKotlinXML

Assume your project structure:

Projects/
│
├── MyShellApplication/
└── android-shell/

# Step 1 — Navigate to the Android project
cd MyShellApplication

# Step 2 — Run Android Shell

Example:

android-shell refactor \
  --project-path . \
  --old-package com.example.myshell \
  --new-package com.company.production

(Adjust parameters based on your CLI implementation.)

📌 Requirements

Python 3.10+

pip

📄 License

See LICENSE file for details.
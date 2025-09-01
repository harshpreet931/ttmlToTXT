# TTML to TXT Converter

A Python utility to convert TTML (Timed Text Markup Language) files to plain text format.

## Usage

```bash
python3 ttml_to_txt.py input.ttml [-o output.txt]
```

### Arguments

- `input.ttml` - Path to the input TTML file
- `-o, --output` - Optional output file path. If not specified, prints to stdout
- `-t, --timestamps` - Include timestamp information (not yet implemented)

### Examples

Convert TTML to stdout:
```bash
python3 ttml_to_txt.py sample.ttml
```

Convert TTML to file:
```bash
python3 ttml_to_txt.py sample.ttml -o output.txt
```

## Features

- Extracts text content from TTML files
- Handles nested span elements
- Preserves line breaks
- Supports both namespaced and non-namespaced TTML files
- Clean text output with normalized whitespace

## Requirements

- Python 3.x
- No external dependencies (uses only standard library)
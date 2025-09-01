#!/usr/bin/env python3
"""
TTML to TXT Converter

Converts TTML (Timed Text Markup Language) files to plain text format.
"""

import xml.etree.ElementTree as ET
import argparse
import sys
from pathlib import Path


class TTMLConverter:
    def __init__(self):
        self.namespaces = {
            'tt': 'http://www.w3.org/ns/ttml',
            'tts': 'http://www.w3.org/ns/ttml#styling',
            'ttp': 'http://www.w3.org/ns/ttml#parameter'
        }
    
    def parse_ttml(self, ttml_content):
        try:
            root = ET.fromstring(ttml_content)
        except ET.ParseError as e:
            raise ValueError(f"Invalid TTML XML: {e}")
        
        for prefix, uri in self.namespaces.items():
            ET.register_namespace(prefix, uri)
        
        text_elements = []
        
        body = root.find('.//tt:body', self.namespaces)
        if body is None:
            body = root.find('.//body')
        
        if body is not None:
            for p_elem in body.findall('.//tt:p', self.namespaces):
                text_content = self._extract_text_from_element(p_elem)
                if text_content.strip():
                    text_elements.append(text_content.strip())
            
            if not text_elements:
                for p_elem in body.findall('.//p'):
                    text_content = self._extract_text_from_element(p_elem)
                    if text_content.strip():
                        text_elements.append(text_content.strip())
        
        return text_elements
    
    def _extract_text_from_element(self, element):
        text_parts = []
        
        if element.text:
            text_parts.append(element.text.strip())
        
        for child in element:
            if child.tag.endswith('span') or 'span' in child.tag:
                child_text = self._extract_text_from_element(child)
                if child_text:
                    text_parts.append(child_text)
            elif child.tag.endswith('br') or 'br' in child.tag:
                text_parts.append(' ')
            
            if child.tail:
                text_parts.append(child.tail.strip())
        
        result = ' '.join(text_parts).strip()
        return ' '.join(result.split())
    
    def convert_file(self, input_file, output_file=None, include_timestamps=False):
        try:
            with open(input_file, 'r', encoding='utf-8') as f:
                ttml_content = f.read()
        except FileNotFoundError:
            raise FileNotFoundError(f"Input file not found: {input_file}")
        except UnicodeDecodeError:
            try:
                with open(input_file, 'r', encoding='latin-1') as f:
                    ttml_content = f.read()
            except UnicodeDecodeError:
                raise ValueError("Unable to decode input file. Please ensure it's a valid text file.")
        
        text_elements = self.parse_ttml(ttml_content)
        
        if not text_elements:
            print("Warning: No text content found in TTML file")
            return
        
        output_text = '\n'.join(text_elements)
        
        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(output_text)
            print(f"Converted text saved to: {output_file}")
        else:
            print(output_text)


def main():
    parser = argparse.ArgumentParser(description='Convert TTML files to plain text')
    parser.add_argument('input', help='Input TTML file path')
    parser.add_argument('-o', '--output', help='Output TXT file path (optional)')
    parser.add_argument('-t', '--timestamps', action='store_true', 
                       help='Include timestamp information (not implemented yet)')
    
    args = parser.parse_args()
    
    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: Input file '{args.input}' does not exist", file=sys.stderr)
        sys.exit(1)
    
    if not input_path.suffix.lower() in ['.ttml', '.xml']:
        print(f"Warning: Input file '{args.input}' doesn't have .ttml or .xml extension")
    
    converter = TTMLConverter()
    
    try:
        converter.convert_file(args.input, args.output, args.timestamps)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
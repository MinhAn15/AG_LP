import zipfile
import xml.etree.ElementTree as ET
import sys
import os

def extract_text(docx_path, output_path):
    if not os.path.exists(docx_path):
        return f"File not found: {docx_path}"
    try:
        with zipfile.ZipFile(docx_path) as z:
            xml_content = z.read('word/document.xml')
        
        tree = ET.fromstring(xml_content)
        ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
        
        text_parts = []
        for node in tree.iter():
            if node.tag.endswith('}p'):
                text_parts.append('\n')
            elif node.tag.endswith('}t'):
                if node.text:
                    text_parts.append(node.text)
            elif node.tag.endswith('}tab'):
                text_parts.append('\t')
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(''.join(text_parts))
        return f"Successfully wrote to {output_path}"
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    path = r"c:\Users\an.ly\Downloads\AG_LP\THESIS_VER1.docx"
    output = r"c:\Users\an.ly\Downloads\AG_LP\thesis_text.txt"
    print(extract_text(path, output))

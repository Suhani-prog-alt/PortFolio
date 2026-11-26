import zipfile, xml.etree.ElementTree as ET

def get_docx_text(path):
    with zipfile.ZipFile(path) as docx:
        tree = ET.XML(docx.read('word/document.xml'))
        paragraphs = []
        for paragraph in tree.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p'):
            texts = [node.text for node in paragraph.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t') if node.text]
            if texts: paragraphs.append(''.join(texts))
        return '\n'.join(paragraphs)

text = get_docx_text(r'c:\Users\HP\OneDrive\Documents\Resume\Suhani_Cover.docx')
with open(r'c:\Users\HP\OneDrive\Documents\Resume\PortFolio\cover.txt', 'w', encoding='utf-8') as f:
    f.write(text)

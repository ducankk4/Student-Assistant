import re

def merge_lines(text):
    # remove page number and text name on page
    pattern = r'^\s*(\d+\s+SỔ TAY SINH VIÊN KHÓA\s*\d+|SỔ TAY SINH VIÊN KHÓA\s*\d+\s+\d+)\s*$\n?'
    text = re.sub(pattern, '', text, flags= re.MULTILINE)
    # thay xuong dong thanh khoang trang khi chua ket thuc cau
    text = re.sub(r'(?<![.!?;:])\n(?!\n)', ' ', text)
    # xoa khoang trong thua
    text = re.sub(r'\n{2,}', '\n\n', text)

    return text
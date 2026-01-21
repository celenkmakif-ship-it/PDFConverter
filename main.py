from pdf2docx import Converter

pdf_path="Sample.pdf"
docx_path="Sample.docx"

cv=Converter(pdf_file=pdf_path)
cv.convert(docx_filename=docx_path)
cv.close()
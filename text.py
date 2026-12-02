from pypdf import PdfReader
from PIL import Image

reader = PdfReader("/Users/tanusaini/Python_/sample pdf/Graphs-Complete-Course (3).pdf")
# ek ek page ko lo directory ke amdar text extract kro text ke ander dal do
print(len(reader.pages))

for page in reader.pages:
    text = page.extract_text()
    print(text)

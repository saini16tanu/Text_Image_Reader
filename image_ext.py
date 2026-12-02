from pypdf import PdfReader
from PIL import Image
from pytesseract import pytesseract
from pathlib import Path

path = Path("/Users/tanusaini/Python_/sample pdf/Graphs-Complete-Course (3).pdf")
output_folder = Path("output/images")
# output.text m sara text chala jayega
output_folder.mkdir(parents=True,exist_ok=True)
# main folder ke karan parents
reader = PdfReader(path)
# path ko read
print(f"Number of pages in the PDF:{len(reader.pages)}")
print(f"Extracting images from {path} and saving to {output_folder}")


# page read and image read kro now:
with open(path ,"w" , encoding="utf-8") as file :
    for page in reader.pages:
        for image in page.images:
            text = pytesseract.image_to_string(images)
            print(text)
            file.write(text + "/n")
print("Done.Extracted text saved in image.txt")

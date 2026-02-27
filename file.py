import PyPDF2

def read_pdf(file_path):
    try:
        # Open PDF file in read-binary mode
        with open(file_path, "rb") as file:
            reader = PyPDF2.PdfReader(file)
            
            print(f"Total Pages: {len(reader.pages)}\n")
            
            # Loop through all pages
            for page_number in range(len(reader.pages)):
                page = reader.pages[page_number]
                text = page.extract_text()
                
                print(f"--- Page {page_number + 1} ---")
                print(text)
                print("\n")
                
    except Exception as e:
        print("Error reading PDF:", e)

# 🔹 Change this to your PDF file path
pdf_path = r"C:\Users\asus\Downloads\Individual Documentation sample_1724214982575.pdf"

read_pdf(pdf_path)
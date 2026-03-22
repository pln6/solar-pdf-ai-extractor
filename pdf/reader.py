import pypdf
import config.exceptions as ex

# Function to read and extract text from .pdf files
def pdf_reader(file_path):
    try:
        # Open .pdf file
        reader = pypdf.PdfReader(file_path)

        # Get all pages
        pages_all = reader.pages[:]

        # Extract and combine text from all pages
        file_text = ""
        for page in pages_all:
            file_text += page.extract_text()
        
        # Return extracted text
        return file_text
    
    # Handle exceptions
    except tuple(ex.exceptions.keys()) as e:
        return ex.exceptions[type(e)]

    except Exception as e:
        return "Something went wrong with the pdf file", e
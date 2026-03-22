
# **☀️ Solar-Panel Manual PDF Extractor☀️**

## **1\. Project Description**

**PDF Extractor** is a Python application that processes technical PDF documents (specifically solar-panel manuals) and extracts structured technical parameters using OpenAI’s AI model.

  

The project consists of three main components:

1.  **PDF Text Extraction**
    
    Uses the pypdf library to parse and extract text from PDF files. Only unscanned PDFs are supported.
    
2.  **AI-Powered Parameter Extraction**
    
    Sends the extracted text to OpenAI’s ```GPT-3.5-turbo``` free model using the ```openai``` Python library. The model is prompted to return a strict list of key–value pairs describing technical specifications.
    
3.  **Interactive Web Interface (```Shiny``` for Python)**
    
    Provides a drag-and-drop UI for uploading a PDF and viewing AI-extracted results in a formatted output. The code is generated using Claude AI and accompanied by comprehensive documentation. 
  
### **Use Cases**

-   Extracting technical parameters from solar-panel manuals and similar technical documents.
    
-   Converting unstructured manuals into machine-readable key–value pairs.
    
-   Quickly validating whether a PDF contains relevant technical specifications.

## **2\. Project Structure**

    project/
    ├── main.py                      # Entry point; launches Shiny app
    ├── pdf/
    │   └── reader.py                # Extracts text from PDF files using pypdf
    ├── extractor/
    │   └── ai_extractor.py          # Sends extracted text to OpenAI (GPT-3.5-turbo)
    ├── ui/
    │   ├── ai_ui.py                 # Shiny UI + server factory
    │   └── documentation_ui.md      # Supplementary UI documentation
    ├── config/
    │   ├── key.py                   # OpenAI API key configuration
    │   └── exceptions.py            # Maps errors to user-friendly messages
    ├── test_data/                   # Sample solar-panel manuals for testing
    │   ├── example1.pdf
    │   └── ...
    ├── requirements.txt             # Python library dependencies
    └── README.md                    # Project documentation

### **Component Descriptions**

-   **```main.py```**
    
    Initializes the OpenAI client, loads UI and server, and runs the Shiny application.
    
-   **```pdf/reader.py```**
    
    Uses pypdf to open PDFs, extract text from all pages, and return it as a single string. Only supports unscanned PDFs. Handles exceptions mapped in exceptions.py.
    
-   **```extractor/ai_extractor.py```**
    
    Uses the openai library to send extracted text to GPT-3.5-turbo. Returns a formatted string of key–value pairs. If the document is not recognized as a solar panel manual, the response will be exactly: "It is not a solar panel manual". Exceptions are handled using exceptions.py.
    
-   **```ui/ai_ui.py```**
    
    Implements a ```Shiny``` front-end with a drag-and-drop file uploader and an output container. Handles reactive file processing with results display.
    
-   **```config/exceptions.py```**
    
    Maps OpenAI and Python exceptions to user-friendly messages.
    
-   **```test_data/```**
    
    Contains sample PDFs of solar-panel manuals for testing.
    
-   **```requirements.txt```**
    
    Lists all necessary Python packages.

## **3\. Installation**
### **Prerequisites**

-   Python 3.9+
    
-   An **OpenAI API key** (see configuration below)

### **Install Dependencies**

    pip install -r requirements.txt

### **Libraries and Usage**
| **Library** | **Used In** | **Purpose** |
| --- | --- | --- |
| ```pypdf``` | ```pdf/reader.py``` | Extract text from PDF pages |
| ```openai``` | ```extractor/ai_extractor.py``` | Call GPT-3.5-turbo model to extract key–value pairs |
| ```shiny``` | ```ui/ai_ui.py``` & ```main.py``` | Build reactive web interface for PDF upload and results display |
---
## **4\. Configuration**

### **Generate an OpenAI API Key**

1.  Go to [OpenAI API Keys](https://platform.openai.com/account/api-keys).
    
2.  Click **Create new secret key**.
    
3.  Copy the generated key.

### **Configure the Key in the Project**
1.  Open ```config/key.py```:

   ``` 
   OPENAI_API_KEY = "your_key"
   ```
    
2.  Replace ```your_key``` with your actual API key.

**Security Warning:**

Do not share or commit your API key. Keep it secret.

## **5\. OpenAI Model Configuration**

-   **Model:** ```gpt-3.5-turbo```
    
-   **Prompt:** The model receives instructions to extract technical parameters from PDF text.
    

  

**Prompt Behavior:**

-   Returns only **key: value** pairs, one per line.
    
-   Example output:
   
    ```
    height: 200
    width: 400
    color: blue
    ```
    
-   If no solar-panel technical specifications are detected, returns exactly:
    

    ```It is not a solar panel manual```

## **6\. Usage Guide**

### **Running the Application**
From the project root:

    python main.py

-   The ```Shiny``` interface will open in a browser.
    
-   Upload a **single PDF** (drag-and-drop or browse).
    
-   The app extracts text, queries ```gpt-3.5-turbo```, and displays results.

### **Limitations**

-   Only **PDF files** are supported.
    
-   **Scanned PDFs are not supported** (text must be digital).
    
-   Only **one PDF at a time** can be processed.
  
## **7\. Testing & Examples**

### **Using Test Files**

-   The ```test_data/``` folder contains sample solar-panel manuals.
    
-   Upload these files in the ```Shiny``` interface to test the extraction workflow.

### **Expected Output**

-   List of key–value pairs extracted from the PDF.
    
-   If the document is not recognized as a solar-panel manual:
    
    ```It is not a solar panel manual```

### **Usage example**

![Start](assets/ui_example1.png)

![Output example](assets/ui_example2.png)

## **8\. Exception Handling**

Exceptions are mapped in config/exceptions.py:

| **Exception Type** | **Returned Message** |
| --- | --- |
| ```RateLimitError``` | “Quota exceeded.” |
| ```AuthenticationError``` | “Invalid API key.” |
| ```APIError``` | “Problem with OpenAI server.” |
| ```OpenAIError``` | “OpenAI returned an error.” |
| ```BadRequestError``` | “Invalid request.” |
| ```TypeError``` | “Invalid data type.” |
| ```ValueError``` | “Invalid data value.” |

-   Errors in ```pdf_reader``` or ```AI_extractor``` return a friendly message.
    
-   Unexpected exceptions are caught and displayed as: ```Something went wrong during extraction``` / ```Something went wrong with the pdf file```

## **9\. Further Development**

This section outlines key areas for future improvement:

-   **Reliable Data Parsing:** Implement **JSON Mode** and/or **Pydantic** validation in the OpenAI API call for more rigorous and reliable structured data extraction, moving beyond strict text formatting.
    
-   **OCR & Format Extension:** Integrate the **`textract`** library (or a dedicated OCR solution) to support image-based/scanned PDFs. Extend the input compatibility to include other formats like **DOCX** files and **Web Pages** (URLs).
    
-   **Scalability:** Enable batch processing of multiple files simultaneously within the **Shiny** interface.
    
-   **Model Upgrade:** Transition to a **newer OpenAI model** for enhanced extraction accuracy and reasoning capabilities.
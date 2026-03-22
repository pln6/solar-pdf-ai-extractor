#  ☀️ PDF Extractor UI ☀️

## Overview

This code component provides the **user interface (UI)** and the **server-side logic factory** for a Python **Shiny** application designed to process uploaded PDF files.

The core functionality involves:

-   Presenting a **fluid UI** with a file upload input optimized for PDF files.
    
-   Defining a server-side function that utilizes two externally provided callable functions: one for **PDF text extraction** and one for **AI-based text processing**.
    
-   **Automatically processing** the uploaded PDF file upon selection.
    
-   Displaying the final AI-processed output in a styled results container.

## Scope

This documentation pertains exclusively to the **Shiny UI definition (`create_ui`)** and the **Shiny server function factory (`create_server`)** contained within this file. It **does not** cover the implementation details of the external `pdf_reader` or `ai_extractor` functions, nor does it cover the overall project structure or other components of the application.

## Installation

This component requires the **`shiny`** package for Python.

To integrate this component, you would typically:

1.  Ensure `shiny` is installed: `pip install shiny`.
    
2.  Import the functions from this component file into your main `main.py` or equivalent file.
    
3.  Define or import the required `pdf_reader`, `ai_extractor`, and `client` dependencies (as detailed in the API Reference).
    
4.  Construct the Shiny app object using the components.
    

**Example Integration Context (Conceptual):**

Python

    # In your main app file (e.g., main.py)
    from openai import OpenAI
    from shiny import App
    from pdf.reader import pdf_reader
    from extractor.ai_extractor import AI_extractor
    from ui.ai_ui import create_ui, create_server
    import config.key as api_key

    def main():
        # Initialize OpenAI client
        client = OpenAI(api_key=api_key.OPENAI_API_KEY)

        # Initialize interface and app
        app_ui = create_ui()
        app_server = create_server(pdf_reader, AI_extractor, client)
        app = App(app_ui, app_server)

        # Run app
        app.run(launch_browser = True)

## Usage

The primary usage is to call the two provided functions, `create_ui()` and `create_server()`, to assemble the core of a Shiny application.

### Step-by-Step Usage:

1.  **Define Dependencies:** Create or import the necessary functions for PDF text extraction and AI processing, along with the AI client object.
    
2.  **Generate UI:** Call `create_ui()` to get the application's user interface tree.
    
3.  **Generate Server:** Call `create_server(pdf_reader, ai_extractor, client)` to generate the server-side function (`server(input, output, session)`) which contains the reactive logic.
    
4.  **Launch App:** Pass the generated UI and server function to the `shiny.App` constructor.
    
## API Reference

### `def create_ui()`

-   **Description:** Creates and returns the `shiny.ui.page_fluid` object defining the front-end structure.
    
-   **Parameters:** None.
    
-   **Return Value:** A `ui.page_fluid` object.
    
-   **Behaviors:**
    
    -   Creates a main header: `"☀️PDF Extractor☀️"`.
        
    -   Defines a single file upload input (`ui.input_file` with ID **`file_upload`**) accepting only **`.pdf`** files.
        
    -   Defines an output UI container (`ui.output_ui` with ID **`results_container`**) for displaying processing results.
        

### `def create_server(pdf_reader, ai_extractor, client)`

-   **Description:** A factory function that constructs and returns the primary Shiny server function (`server(input, output, session)`).
    
-   **Parameters:**
    
    -   **`pdf_reader` (callable):** A function required for Step 1. It must accept a single string argument (`file_path` for the temporary uploaded file) and return a string of the extracted text.
        
        -   **Signature:** `(file_path: str) -> str`
            
    -   **`ai_extractor` (callable):** A function required for Step 2. It must accept the provided `client` object and the `file_text` string, and return a string containing the AI's final processed output.
        
        -   **Signature:** `(client: object, file_text: str) -> str`
            
    -   **`client` (object):** The initialized AI client object to be passed directly to `ai_extractor`.
        
-   **Return Value:** The constructed Shiny server function: `def server(input, output, session)`.
    
-   **Behaviors (of the returned server function):**
    
    -   **File Processing (`@reactive.event(input.file_upload)`):**
        
        -   Triggers reactively when a file is uploaded to the `file_upload` input, running the processing logic outside of the main UI thread.
            
        -   Calls `pdf_reader` with the temporary file path.
            
        -   Passes the extracted text and the `client` to `ai_extractor`.
            
        -   Stores the results (file name and AI output) in a reactive value.
            
        -   **Error Handling:** Catches any exception during `pdf_reader` or `ai_extractor` and stores an error message in the results.
            
    -   **Results Display (`@render.ui def results_container()`):**
        
        -   Reactively updates the `results_container` using the @render.ui decorator whenever the processing results reactive value changes.
            
        -   Displays the uploaded file name and the AI output in a pre-formatted, styled container.
            
## Examples

See the **Installation** section for a conceptual example demonstrating how to integrate the functions into a complete Shiny application. The component itself is a factory and is used as described in Section 5.

## Limitations

-   **External Dependencies:** This component is non-functional without the external **`pdf_reader`**, **`ai_extractor`**, and **`client`** objects being correctly provided to `create_server`. The quality and correctness of the application depend entirely on these external implementations.
    
-   **Single File:** The UI is configured for `multiple=False`, meaning only one PDF can be uploaded at a time.
    
-   **No Progress Bar:** The user interface does not include any explicit progress indicator for the text extraction or AI processing steps, which can be time-consuming.
    
-   **No Input/Output Specifications:** The specific schema for the AI output is **unknown** and is not enforced by this component; it simply displays the string returned by `ai_extractor`.
    
## Error Handling

Error handling is implemented within the `process_file` reactive effect inside the server factory.

-   A `try...except Exception as e:` block surrounds the calls to `pdf_reader` and `ai_extractor`.
    
-   If an exception occurs during either of these steps, the results reactive value is updated to include a standard error message: `"Error processing file: {str(e)}"`.
    
-   This error message is then displayed to the user in the `results_container` in place of the expected AI output.

**Documentation of Unknown Fields:**

-   The output field structure is known (a dictionary: `{"file_name": str, "ai_output": str}`).
    
-   The exact content/format of the `ai_output` string (i.e., the AI response schema) is an **unknown field** to this component, as it depends entirely on the implementation of the external `ai_extractor` function. This component simply displays the raw string it receives.
    
## Additional Notes

The component is designed to be highly modular by accepting its core business logic (PDF reading and AI processing) as injected dependencies. This design facilitates testing and swapping out different implementations for those tasks without modifying the UI or the reactive flow.
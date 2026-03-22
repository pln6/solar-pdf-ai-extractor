from shiny import ui, render, reactive

def create_ui():
    """Create and return the Shiny UI"""
    return ui.page_fluid(
        ui.h2("☀️Solar-Panel Manuals PDF Extractor☀️", style="margin-bottom: 30px;"),
        
        # File upload area with drag-and-drop
        ui.input_file(
            "file_upload",
            "Upload PDF File",
            accept=[".pdf"],
            multiple=False,
            button_label="Browse...",
            placeholder="Drag and drop a PDF file here or click to browse"
        ),
        
        ui.br(),
        
        # Results container
        ui.output_ui("results_container")
    )

def create_server(pdf_reader, ai_extractor, client):
    """
    Create and return the Shiny server function.

    This function sets up the reactive logic for file processing and result display.

    Args:
        pdf_reader (callable): Function that extracts text from PDF (file_path: str) -> str.
        ai_extractor (callable): Function that processes text with AI (client: object, file_text: str) -> str.
        client (object): AI client object to pass to ai_extractor (e.g., initialized API client).
    """
    def server(input, output, session):
        # Reactive value to store processing results: {"file_name": str, "ai_output": str} or None
        results = reactive.Value(None)
        
        @reactive.Effect
        @reactive.event(input.file_upload)
        def process_file():
            # """Automatically process file when uploaded"""
            file_info = input.file_upload()
            
            if file_info is None or len(file_info) == 0:
                results.set(None)
                return
            
            # Get the uploaded file information
            file_data = file_info[0]
            file_name = file_data["name"]
            file_path = file_data["datapath"]
            
            try:
                # Step 1: Extract text from PDF using existing function
                extracted_text = pdf_reader(file_path)
                
                # Step 2: Process with AI using existing function
                ai_output = ai_extractor(client, extracted_text)
                
                # Store results
                results.set({
                    "file_name": file_name,
                    "ai_output": ai_output
                })
                
            except Exception as e:
                results.set({
                    "file_name": file_name,
                    "ai_output": f"Error processing file: {str(e)}"
                })
        
        @output
        @render.ui
        def results_container():
            # """Display results in a styled container"""
            result_data = results.get()
            
            if result_data is None:
                return ui.div()
            
            return ui.div(
                ui.p(
                    ui.strong("Uploaded File: "),
                    result_data["file_name"],
                    style="margin-bottom: 15px;"
                ),
                ui.div(
                    ui.h5("Extraction Output:", style="margin-top: 0; margin-bottom: 10px;"),
                    ui.pre(
                        result_data["ai_output"],
                        style="white-space: pre-wrap; word-wrap: break-word; margin: 0;"
                    )
                ),
                style="""
                    background-color: #f5f5f5;
                    padding: 20px;
                    border-radius: 8px;
                    margin-top: 20px;
                    border: 1px solid #e0e0e0;
                """
            )
    
    return server
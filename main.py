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


if __name__ == "__main__":
    main()

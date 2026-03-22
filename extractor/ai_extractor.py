import config.exceptions as ex

# Function to extract technical parameters from text using OpenAI
def AI_extractor(client, file_text):
    try:
        # call OpenAI API
        response = client.responses.create(
        model = "gpt-3.5-turbo",
        input = ("Extract all technical parameters from the text below. Return the output as a list of key-value pairs where each pair is on a new line. "
                 "STRICT FORMATTING RULE: The only acceptable output format is **key: value**. Do not use any extra punctuation, prefixes, suffixes, titles, curly braces, or quotes"
                 "The colon (:) must be the only separator."
                 "Example Output Format:\n"
                 "height: 200\n" 
                 "width: 400\n"
                 "color: blue\n"
                 "If the text does not contain technical specifications (like those for solar panels or other technical devices), return the exact text 'It is not a solar panel manual'.\n"
                 "Text:\n") + file_text
        )

        # return output from OpenAI
        return response.output_text
    
    # Handle exceptions
    except tuple(ex.exceptions.keys()) as e:
        return ex.exceptions[type(e)]

    except Exception as e:
        return "Something went wrong during extraction",e

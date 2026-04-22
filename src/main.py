from pypdf import PdfReader
import os
import sys
import scrape

def main(pdf_path):
    print("Parsing PDF")
    if os.path.exists(pdf_path) == False:
        print("Error: The file " + pdf_path + " doesn't exist. Make sure you're writing the full file path.")
        sys.exit(1)
    
    resume_text = parsepdf(pdf_path)
    print("PDF Successfully Parsed")

    print("Initiating Scraper Agent")
    result = scrape.scrape_agent.invoke(
        {"messages": [
            {
                "role": "user",
                "content": resume_text
            }
        ]})

    print(result["messages"][-1].content)

def parsepdf(path):
    reader = PdfReader(path)

    if len(reader.pages) > 5:
        print("Error: Input PDF page length too long.")
        sys.exit(1)

    all_text = ""
    for page in reader.pages:
        all_text += page.extract_text()
    
    return all_text

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <pdf_path>")
        sys.exit(1)

    pdf_path = sys.argv[1]
    main(pdf_path)
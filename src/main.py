from pypdf import PdfReader
import os
import sys
import scrape
import strengths
import search
import score

def main(pdf_path):
    # Phase 1: Parse Resume PDF
    print("Parsing PDF")
    if os.path.exists(pdf_path) == False:
        print("Error: The file " + pdf_path + " doesn't exist. Make sure you're writing the full file path.")
        sys.exit(1)
    
    resume_text = parsepdf(pdf_path)
    print("PDF Successfully Parsed")

    # Phase 2: Scrape Resume
    print("Initiating Scraper Agent")
    scrape_result = scrape.scrape_agent.invoke(
        {"messages": [
            {
                "role": "user",
                "content": resume_text
            }
        ]})

    scrape_content = scrape_result["messages"][-1].content

    # Phase 3: Determine Strengths and Relevant Job Titles
    print("Initiating Strengths Agent")
    strength_result = strengths.strength_agent.invoke(
        {"messages": [
            {
                "role": "user",
                "content": scrape_content
            }
        ]})

    strengths_content = strength_result["messages"][-1].content

    # Phase 4: Search the Web for Relevant Jobs
    print("Initiating Search Agent")
    search_result = search.search_agent.invoke(
        {"messages": [
            {
                "role": "user",
                "content": strengths_content
            }
        ]})
    
    search_content = search_result["messages"][-1].content

    # Phase 5: Score Agent + Write to Markdown File
    print("Initiating Score Agent")
    score_result = score.score_agent.invoke(
    {"messages": [
        {
            "role": "user",
            "content": f"Keywords: {scrape_content}\n\nStrengths: {strengths_content}\n\nJobs: {search_content}"
        }
    ]})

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
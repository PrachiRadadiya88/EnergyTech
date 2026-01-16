import argparse
import json
import os
import datetime
from arxiv_client import ArxivClient
from llm_client import get_llm_client
from dotenv import load_dotenv

def generate_report(papers, filename="report.md"):
    """Generates a Markdown report from the processed papers."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    md_content = f"# Energy Tech Innovation Scout Report\n\n"
    md_content += f"**Generated:** {timestamp}\n"
    md_content += f"**Total Papers:** {len(papers)}\n\n"
    
    for i, paper in enumerate(papers, 1):
        md_content += f"## {i}. {paper['title']}\n\n"
        md_content += f"**Authors:** {', '.join(paper['authors'])}\n\n"
        md_content += f"**Published:** {paper['published']}\n\n"
        md_content += f"**Link:** [{paper['arxiv_id']}]({paper['link']}) | [PDF]({paper['pdf_link']})\n\n"
        md_content += f"### Abstract\n{paper['abstract']}\n\n"
        md_content += f"### AI Summary & Insights\n> {paper.get('llm_summary', 'No summary available.')}\n\n"
        md_content += "---\n\n"
        
    with open(filename, "w", encoding='utf-8') as f:
        f.write(md_content)
    
    print(f"Report generated: {filename}")

def main():
    load_dotenv()
    
    parser = argparse.ArgumentParser(description="Scout for recent Energy Tech innovations on arXiv.")
    parser.add_argument("--query", type=str, default='all:"energy technology" OR "renewable energy" OR "battery storage"', help="Search query for arXiv.")
    parser.add_argument("--limit", type=int, default=5, help="Number of papers to fetch.")
    parser.add_argument("--provider", type=str, default="mock", choices=["mock", "openai"], help="LLM provider for summarization.")
    parser.add_argument("--output", type=str, default="report.md", help="Output filename for the report.")
    
    args = parser.parse_args()
    
    print(f"--- Energy Tech Scout ---")
    print(f"Query: {args.query}")
    print(f"Limit: {args.limit}")
    print(f"Provider: {args.provider}")
    
    # 1. Fetch Papers
    arxiv = ArxivClient()
    papers = arxiv.search(args.query, max_results=args.limit)
    
    if not papers:
        print("No papers found.")
        return

    print(f"Found {len(papers)} papers. Generating summaries...")
    
    # 2. Initialize LLM
    # Note: For OpenAI, ensure OPENAI_API_KEY is set in .env or environment
    llm = get_llm_client(provider=args.provider)
    
    # 3. Process Papers
    for paper in papers:
        print(f"Summarizing: {paper['title'][:50]}...")
        summary = llm.summarize(paper['abstract'])
        paper['llm_summary'] = summary
        
    # 4. Generate Output
    generate_report(papers, filename=args.output)
    
    # Optional: Save JSON as well for data reuse
    json_filename = args.output.rsplit('.', 1)[0] + '.json'
    with open(json_filename, "w", encoding='utf-8') as f:
        json.dump(papers, f, indent=2)
    print(f"JSON data saved: {json_filename}")

if __name__ == "__main__":
    main()

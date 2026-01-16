import urllib.request
import urllib.parse
import feedparser
import time
from config import ARXIV_BASE_URL

class ArxivClient:
    def search(self, query, max_results=10, sort_by='submittedDate', sort_order='descending'):
        """
        Search arXiv for papers.
        
        Args:
            query (str): The search query (e.g., 'all:energy technology').
            max_results (int): Number of results to fetch.
            sort_by (str): 'submittedDate', 'lastUpdatedDate', 'relevance'.
            sort_order (str): 'ascending', 'descending'.
            
        Returns:
            list: List of dictionaries containing paper details.
        """
        # Construct the query
        search_query = urllib.parse.quote(query)
        url = f'{ARXIV_BASE_URL}search_query={search_query}&start=0&max_results={max_results}&sortBy={sort_by}&sortOrder={sort_order}'
        
        print(f"Fetching from arXiv: {url}")
        
        try:
            # Respect arXiv API rate limits (3 seconds between requests generally recommended, 
            # but for a single request it's fine. If looping, add sleep).
            with urllib.request.urlopen(url) as response:
                xml_data = response.read()
                
            feed = feedparser.parse(xml_data)
            
            papers = []
            for entry in feed.entries:
                # Extract key fields
                paper = {
                    'title': entry.title.replace('\n', ' ').strip(),
                    'abstract': entry.summary.replace('\n', ' ').strip(),
                    'authors': [author.name for author in entry.authors],
                    'published': entry.published,
                    'link': entry.link,
                    'pdf_link': next((link.href for link in entry.links if link.type == 'application/pdf'), None),
                    'arxiv_id': entry.id.split('/abs/')[-1]
                }
                papers.append(paper)
                
            return papers
            
        except Exception as e:
            print(f"Error fetching data from arXiv: {e}")
            return []

if __name__ == "__main__":
    # verification
    client = ArxivClient()
    results = client.search('all:"energy technology"', max_results=2)
    for p in results:
        print(f"Title: {p['title']}")
        print(f"Date: {p['published']}")
        print("---")

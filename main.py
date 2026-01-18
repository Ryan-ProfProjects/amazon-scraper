from selectorlib import Extractor
import csv

# Create an Extractor by reading from the YAML file
e = Extractor.from_yaml_file('search_results.yml')

def scrape_local(file_path):
    with open(file_path, 'r', encoding='utf-8') as html_file:
        html_content = html_file.read()
    return e.extract(html_content)

# Input file containing the paths to locally saved HTML files
input_file_path = "paths.txt"

# Output CSV file to store the scraped data
output_file_path = "search_results_pathed.csv"

with open(input_file_path, 'r') as urllist, open(output_file_path, 'w', newline='', encoding='utf-8') as outfile:
    writer = csv.DictWriter(outfile, fieldnames=["title", "price", "rating", "reviews", "amount_sold_last_month", "search_url"], extrasaction='ignore')
    writer.writeheader()
    for file_path in urllist.read().splitlines():
        data = scrape_local(file_path)
        if data:
            for product in data['products']:
                product['search_url'] = file_path
                print("Saving Product:", product['title'])
                writer.writerow(product)

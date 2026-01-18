import pandas as pd
import urllib.parse

# Read product names from the CSV file
def read_product_names_from_csv(csv_file):
    df = pd.read_csv(csv_file)
    product_names = df['product-name'].tolist()
    return product_names

# Base URL for Amazon
base_url = "https://www.amazon.com/s?k="

# Function to generate Amazon URLs
def generate_amazon_urls(product_names, output_file):
    with open(output_file, 'w') as file:
        for product_name in product_names:
            # Convert product_name to string explicitly
            product_name_str = str(product_name)
            # Concatenate the base URL with the encoded product name
            product_url = base_url + urllib.parse.quote_plus(product_name_str)
            file.write(product_url + '\n')


# CSV file containing product names
csv_file = "products.csv"

# Output file for saving URLs
output_file = "amazon_urls.txt"

# Read product names from the CSV file
product_names = read_product_names_from_csv(csv_file)

# Generate Amazon URLs for the products and save them to a text file
generate_amazon_urls(product_names, output_file)

print("Amazon URLs saved to", output_file)

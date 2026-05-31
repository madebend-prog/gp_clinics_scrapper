# GP Clinic Scraper — healthdirect.gov.au

Scrapes GP clinic data from healthdirect.gov.au for a given suburb and exports to CSV.

## Data Collected
- Clinic name
- Address
- Suburb
- State
- Postcode
- Email (where available)

## Tech Stack
- Python
- requests
- BeautifulSoup
- csv

## How It Works
1. Fetches paginated HTML from healthdirect.gov.au
2. Parses clinic data from embedded Next.js JSON (`__NEXT_DATA__`)
3. Deduplicates by name + address
4. Exports to CSV

## How to Run
pip install -r requirements.txt
python main.py

## Output
`output/clinics.csv` — 29 clinic records for Melbourne 3000

## Notes
- Includes 1–3s random delay between requests to avoid blocking
- Coverage can be extended by adding more suburb URLs
from fetch_gp import fetch
from parse_gp import parse
from export import export

result = []
for num in range(0, 40, 10):
    url = f'https://www.healthdirect.gov.au/australian-health-services/search/melbourne-3000-vic/gp-general-practice/788007007?offset={num}'

    html = fetch(url)
    if not html:
        print(f"skipping offset {num} -  failed fetch")
        continue
    data = parse(html)

    result.extend(data)
    print(f'Fetched {len(data)} records')

export(result, filename = 'output/clinics.csv')

from bs4 import BeautifulSoup
import json
# HTML → BeautifulSoup → find script tag → get text → json.loads → Python dict
def parse(html):
    result = []
    soup = BeautifulSoup(html, 'html.parser')
    raw = soup.find('script', id= "__NEXT_DATA__")
    if not raw:
        return []
    
    data = json.loads(raw.text) # dict. dict_keys(['props', 'page', 'query', 'buildId', ........., 'defaultLocale', 'scriptLoader']). check output.json

    services = data['props']['pageProps']['healthcareServices']['services'] # services = list
    # len(services)= 10 clinics per page
    for clinic in services: # clinic is a dict inside services list.
        name = clinic['organisation']['name']
        post_code = clinic['location']['physicalLocation']['postcode']
        suburb = clinic['location']['physicalLocation'].get('suburb', {}).get('label')
        state = clinic['location']['physicalLocation'].get('state', {}).get('label')

        loc = clinic['location']['physicalLocation']
        address = " ".join(filter(None, [
            loc.get("addressLine1"),
            loc.get("addressLine2"),
            loc.get("addressLine3")
            ]))

        email = None
        for contact in clinic.get('contacts', []):
            if contact['valueType']['label'] == 'Email':
                email = contact['value']
                break 

        result.append({
            "name": name,
            "address": address,
            "suburb": suburb,
            "state": state,
            "postcode": post_code,
            "email": email
        })
        
    seen = set()
    unique = []
    for clinic in result:
        key = (clinic['name'], clinic['address'])
        if key not in seen:
            seen.add(key)
            unique.append(clinic)
    return unique
    



if __name__ == "__main__":
    from fetch_gp import fetch
    html = fetch('https://www.healthdirect.gov.au/australian-health-services/search/melbourne-3000-vic/gp-general-practice/788007007')
    result = parse(html)
    print(result[8])



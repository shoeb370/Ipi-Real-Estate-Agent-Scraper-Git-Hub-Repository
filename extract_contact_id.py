import requests
import constants
from bs4 import BeautifulSoup
import unicodedata
import re
import json
import pandas as pd

# Wesbite name: https://www.ipi.be/agent-immobilier
# Project details: https://www.upwork.com/jobs/Web-Scraping-Expert-Needed-for-Real-Estate-Data-Extraction_~022013553606260381695/?referrer_url_path=find_work_home


def contact_id_response(url):
    headers = constants.contact_id_headers
    params = {
        '_wrapper_format': 'drupal_ajax',
    }

    data = {
        'location': 'Wavre',
        '_drupal_ajax': '1',
        'ajax_page_state[theme]': 'itr_theme',
        'ajax_page_state[theme_token]': '',
        'ajax_page_state[libraries]': 'eJxdjlGWgzAIRTeUmiV5SKSRDgk5gG3dfa2Op535Ad7lfdw8i2GLeV9Dwms4zjjp0oGHI_3CkSmd1WwWsiieRVhcstTO6BiKSGEcHUos2_ifB7jB8y-sgVzHpPKDGiv0PfqMFWNhScAX85Wpla9HgzsVcJL2BS2rMFtfQweFotBnOx0_ZFhaXxKTzTgFRevSjO5vmbQpXYl90_jwy86DkeODJhyBUT1SIw-2mmONCQxfkkCBlw',
    }
    response = requests.post(url, params=params,  headers=headers, data=data)
    print(response,'=========================',url)
    if response.status_code == 200:
        return response.json()
    else:
        return None

def extract_contact_id(contact_id_response):
    try:
        map_data = contact_id_response['map_data']['locations']
        listing_data = []
        for location in map_data:
            contact_id = location.get('biv_number', None)
            name = location.get('title',None)
            if contact_id:
                slugified_name = slugify_name(name)
                listing_data.append({slugified_name: contact_id})

        return listing_data
    except (IndexError, KeyError) as e:
        print(f'Error extracting contact_id: {e}')
        return False
def slugify_name(name: str) -> str:
    # Normalize accents (é → e)
    name = unicodedata.normalize("NFKD", name)
    name = name.encode("ascii", "ignore").decode("ascii")

    # Lowercase
    name = name.lower()

    # Replace non-letters with hyphen
    name = re.sub(r"[^a-z]+", "-", name)

    # Remove leading/trailing hyphens
    return name.strip("-")

def url_creation(contact_id_result):
    base_url = constants.base_url
    urls = []
    for item in contact_id_result:
        for name, contact_id in item.items():
            url = f"{base_url}{name}-{contact_id}"
            urls.append(url)
    return urls

def extract_contact_page(url):
    headers = constants.pdp_headers
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.text
    else:
        return None

def extract_agent_json(app_json):
    try:
        json_content = app_json.string
        data = json.loads(json_content)
        contact_json = {}
        try:
            contact_json['agent_name'] = data['@graph'][0]['name']
        except:
            contact_json['agent_name'] = '-'
        try:
            contact_json['agent_url'] = 'https://www.ipi.be'+data['@graph'][0]['url']
        except:
            contact_json['agent_url'] = '-'
        try:
            contact_json['postal_address'] = data['@graph'][0]['address']['postalCode']
        except:
            contact_json['postal_address'] = '-'
        try:
            contact_json['locality'] = data['@graph'][0]['address']['addressLocality']
        except:
            contact_json['locality'] = '-'
        try:
            contact_json['address_country'] = data['@graph'][0]['address']['addressCountry']
        except:
            contact_json['address_country'] = '-'
        try:
            contact_json['region'] = data['@graph'][0]['address']['addressRegion']
        except:
            contact_json['region'] = '-'
        return contact_json
    except Exception as e:
        print(f'Error extracting agent name: {e}')
    return None

def extract_map_url(soup):
    map_url = ''
    try:
        a_tag = soup.find_all('a', href=True)
        for i in a_tag:
            if 'Directions' in i:
                map_url = i['href']
                return map_url    
    except Exception as e:
        print(f'Error extracting map url: {e}')

def extract_contact_details(soup, contact_data):
    try:
        # Find all col-md-6 divs
        col_divs = soup.find_all('div', {'class': 'col-md-6'})
        
        # Find the one containing 'Contact' text
        for col_div in col_divs:
            if 'Contact' in col_div.get_text():
                # Found the contact div, now extract each small-link
                a_tags = col_div.find_all('a', {'class': 'small-link'})
                
                for a_tag in a_tags:
                    href = a_tag.get('href', '')
                    
                    if 'http' in href and 'mailto' not in href and 'tel' not in href:
                        contact_data['website'] = href
                    elif 'mailto:' in href:
                        contact_data['email'] = href.replace('mailto:', '')
                    elif 'tel:' in href:
                        contact_data['phone'] = href.replace('tel:', '')
                
                return contact_data
        
        return contact_data
    except Exception as e:
        print(f'Error extracting contact details: {e}')
        return None
def extract_data(page_content):
    soup = BeautifulSoup(page_content, 'html.parser')
    application_json = soup.find_all('script', type='application/ld+json')
    for app_json in application_json:
        if '"@type": "RealEstateAgent"' in str(app_json):
            break
    contact_json ={}
    contact_json = extract_agent_json(app_json)
    contact_json['map_url'] = extract_map_url(soup)
    contact_json = extract_contact_details(soup, contact_json)
    return contact_json    

if __name__ == "__main__":
    url = constants.contact_id_url
    contact_id_response = contact_id_response(url)
    agent_list = []
    if contact_id_response:
        result = extract_contact_id(contact_id_response)
        urlsList = url_creation(result)
        if urlsList:
            for url in urlsList:
                print(url) 
                page_content = extract_contact_page(url)
                if page_content:
                    data = extract_data(page_content)
                    agent_list.append(data)
            df = pd.DataFrame(agent_list)
            df.to_excel('ipi_contact_details.xlsx', index=False)
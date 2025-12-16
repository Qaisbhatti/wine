import csv
import itertools
import json
import random
import re
import string
import time
import traceback
import hrequests

import pandas as pd
import requests
from bs4 import BeautifulSoup
from time import sleep
from openpyxl import load_workbook
import cloudscraper
import threading
from datetime import date
import json
from lxml import etree
from selenium.common import TimeoutException
from playwright.sync_api import sync_playwright


def get_proxy():
    while True:
        try:
            # username = "datatoleads-autoReplace-True-country-US"
            # password = "c08b20-a1b63b-0355cd-9d6d72-993c31"
            # PROXY_RACK_DNS = f"private.residential.proxyrack.net:1000{random.randint(0, 4)}"
            # proxy_dict = {
            #     "http": "http://{}:{}@{}".format(username, password, PROXY_RACK_DNS),
            #     "https": "http://{}:{}@{}".format(username, password, PROXY_RACK_DNS)}

            proxy_dict = {
                "http": "http://sl22003:8dd1Qxls0s3tpyUNoF@us.smartproxy.com:10000", 
                "https": "http://sl22003:8dd1Qxls0s3tpyUNoF@us.smartproxy.com:10000"
                }
            
    
            print(proxy_dict)
            # resp = requests.get("https://www.searchpeoplefree.com/", proxies=proxy_dict)
            # print(resp)
            # if resp.status_code == 200:
            return proxy_dict
        except:
            # traceback.print_exc()
            pass


def get_cookies_plw(url):

    cookie_string = ""
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False, timeout=0)
        context = browser.new_context()
        page = context.new_page()
        page.goto(url)
        time.sleep(15)
        page.reload()
        cookies = page.context.cookies()
        cookie_string = '; '.join([f"{cookie['name']}={cookie['value']}" for cookie in cookies])
        browser.close()

    return cookie_string


proxy = 'socks5://equator:kaM2mrUc@nl1.cloudcollab.uk:28654'

# Proxies dictionary

proxy_arg = {
    'http': proxy,
    'https': proxy,
}
# cookie_str = get_cookie()
main_data = []
urls = [
    # "https://www.wine-searcher.com/regions-spain?srsltid=AfmBOopTLWALT7sWCfoTEzRu9zI10Jo4bkoQzJshIORMOcaoNnZEliEd",
    "https://www.wine-searcher.com/regions-italy?srsltid=AfmBOoo2hDnkqUJbYfipF-sk6Z28blV_VYkGWNy0wpoWo4pCmTa6PGTK"
    # "https://www.wine-searcher.com/regions-alsace",
    # "https://www.wine-searcher.com/regions-armagnac",
    # "https://www.wine-searcher.com/regions-beaujolais",
    # "https://www.wine-searcher.com/regions-bordeaux",
    # "https://www.wine-searcher.com/regions-brittany",
    # "https://www.wine-searcher.com/regions-burgundy",
    # "https://www.wine-searcher.com/regions-champagne",
    # "https://www.wine-searcher.com/regions-cognac",
    # "https://www.wine-searcher.com/regions-corsica",
    # "https://www.wine-searcher.com/regions-coteaux+du+lyonnais",
    # "https://www.wine-searcher.com/regions-jura",
    # "https://www.wine-searcher.com/regions-languedoc-roussillon",
    # "https://www.wine-searcher.com/regions-loire",
    # "https://www.wine-searcher.com/regions-moselle",
    # "https://www.wine-searcher.com/regions-normandy",
    # "https://www.wine-searcher.com/regions-provence",
    # "https://www.wine-searcher.com/regions-rhone",
    # "https://www.wine-searcher.com/regions-savoie",
    # "https://www.wine-searcher.com/regions-south+west+france",
    # "https://www.wine-searcher.com/regions-vin+de+france+-+vin+de+table",
    # "https://www.wine-searcher.com/regions-vin+de+pays+-+igp"
]
for url in urls:
    payload = {}
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:126.0) Gecko/20100101 Firefox/126.0',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
        'Connection': 'keep-alive',
        'Cookie': get_cookies_plw(url),
        'Upgrade-Insecure-Requests': '1',
        'Sec-Fetch-Dest': 'document',
        'Sec-Fetch-Mode': 'navigate',
        'Sec-Fetch-Site': 'none',
        'Sec-Fetch-User': '?1',
        'Priority': 'u=1',
    }


    while True:
        try:
            # response = requests.request("GET", url, headers=headers, data=payload, proxies=proxy_arg)
            # print(response.status_code)

            proxies = {
                "http": "http://sl22003:8dd1Qxls0s3tpyUNoF@us.smartproxy.com:10000",
                "https": "http://sl22003:8dd1Qxls0s3tpyUNoF@us.smartproxy.com:10000",
            }

            session = hrequests.firefox.Session()
            session.proxies = proxies

            response = session.get(url, timeout=60)
            print(url, response.status_code)

            if response.status_code == 200:
                break
            else:
                cookie_str = get_cookies_plw(url)
        except:
            pass

    print(response)
    if response.status_code == 200:
        soup = BeautifulSoup(response.content, "html.parser")
        tree = etree.HTML(str(soup))
        try:
            sub_links = [
                'https://www.wine-searcher.com' + BeautifulSoup(etree.tostring(x), 'html.parser').find('a')['href'] for
                x in tree.xpath('//div[contains(@class,"sub-menu__item")]/a')[1:]]
        except:
            sub_links = ""
        main_region = soup.find_all('li', itemprop="itemListElement")[-1].find('span').get_text().strip()
        for sub_link in sub_links:
            proxy_arg = get_proxy()
            payload = {}

            print(sub_link)
            while True:
                try:
                    # response = requests.request("GET", sub_link, headers=headers, data=payload, proxies=proxy_arg)
                    # print(sub_link, response.status_code)

                    proxies = {
                        "http": "http://sl22003:8dd1Qxls0s3tpyUNoF@us.smartproxy.com:10000",
                        "https": "http://sl22003:8dd1Qxls0s3tpyUNoF@us.smartproxy.com:10000",
                    }

                    session = hrequests.firefox.Session()
                    session.proxies = proxies

                    response = session.get(sub_link, data=payload, timeout=60)
                    print(response.status_code)

                    if response.status_code == 200:
                        break
                    else:
                        pass
                        cookie_str = get_cookies_plw(url)
                except:
                    pass

            print(response)
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, "html.parser")
                tree = etree.HTML(str(soup))
                sub_region = soup.find_all('li', itemprop="itemListElement")[-1].find('span').get_text().strip()
                while True:
                    proxy_arg = get_proxy()
                    for i in tree.xpath('//tr/td[2]/div[1]/a'):
                        wine_name = BeautifulSoup(etree.tostring(i), 'html.parser').find('a').get_text()
                        wine_link = BeautifulSoup(etree.tostring(i), 'html.parser').find('a')['href']
                        proxies = {
                            "http": "http://sl22003:8dd1Qxls0s3tpyUNoF@us.smartproxy.com:10000",
                            "https": "http://sl22003:8dd1Qxls0s3tpyUNoF@us.smartproxy.com:10000",
                        }
                        headers = {
                            'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
                            'accept-language': 'en-US,en;q=0.9',
                            'cache-control': 'max-age=0',
                            # 'Cookie': cookies_string,
                            'priority': 'u=0, i',
                            'sec-ch-ua': '"Chromium";v="128", "Not;A=Brand";v="24", "Google Chrome";v="128"',
                            'sec-ch-ua-mobile': '?0',
                            'sec-ch-ua-platform': '"Windows"',
                            'sec-fetch-dest': 'document',
                            'sec-fetch-mode': 'navigate',
                            'sec-fetch-site': 'none',
                            'sec-fetch-user': '?1',
                            'upgrade-insecure-requests': '1',
                            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36',
                        }
                        
                        color_url = f'https://www.wine-searcher.com{wine_link}'
                        print(color_url)
                        color_count = 0
                        while True:
                            try:                                
                                color_response = hrequests.get(color_url, headers=headers,proxies=proxies, timeout=60)
                                print(color_response)
                                if color_response.status_code != 200:
                                    color_count += 1
                                    continue
                                if color_count == 5:
                                    break
                                break
                            except:
                                color_count += 1
                                if color_count == 5:
                                    break
                                continue

                        color_soup = BeautifulSoup(color_response.text, 'html.parser')
                        try:
                            wine_color = color_soup.find('li',{'class':'product-details__styles d-flex align-items-center mb-2A'}).find("span",{"class":"align-middle"}).text.replace('\n','').strip()
                            print(wine_color)
                        except:
                            wine_color = ""

                        main_data.append([main_region, sub_region, 'France', wine_link, wine_name, wine_color])
                    df = pd.DataFrame(main_data,
                          columns=[
                              'main_region', 'sub_region', 'country', 'wine_link', 'wine_name', 'wine_color'
                          ])
                    df.to_csv('wine_searcher_links_1.csv', index=False)
                    try:
                        next_link = 'https://www.wine-searcher.com' + soup.find('a', title='Next Page')['href']
                    except:
                        next_link = None
                        pass
                    if next_link:
                        print(next_link)
                        while True:
                            try:
                                # response = requests.request("GET", next_link, headers=headers, data=payload, proxies=proxy_arg, timeout=10)
                                # print(next_link, response.status_code)

                                proxies = {
                                    "http": "http://sl22003:8dd1Qxls0s3tpyUNoF@us.smartproxy.com:10000",
                                    "https": "http://sl22003:8dd1Qxls0s3tpyUNoF@us.smartproxy.com:10000",
                                }

                                session = hrequests.firefox.Session()
                                session.proxies = proxies

                                response = session.get(next_link, data=payload, timeout=60)
                                print(next_link, response.status_code)

                                if response.status_code == 200:
                                    break
                                else:
                                    pass
                                    cookie_str = get_cookies_plw(url)
                            except:
                                traceback.print_exc()
                                pass
                        sleep(5)
                        print(response)
                        if response.status_code == 200:
                            soup = BeautifulSoup(response.content, "html.parser")
                            tree = etree.HTML(str(soup))
                    else:
                        break

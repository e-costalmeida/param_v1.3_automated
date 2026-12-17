# Packages
import time
import pandas as pd
from IPython.display import clear_output
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By

# Saves website content as a txt file
def source_txt(driver):
    web = open('source.txt','w')
    web.write(driver.page_source)
    web.close()
    return(open('source.txt','r').read())

# Page didn't load?
def wait_for_page_load(driver, timeout = 30):
    old_page = driver.find_element_by_tag_name('html')
    yield
    WebDriverWait(driver, timeout).until(staleness_of(old_page))

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get('https://stev.oapd.inaf.it/cgi-bin/param_1.3')
time.sleep(1.5)

df = pd.read_csv('PARAM.csv')

names1 = ['teff', 'e_teff', 'feh', 'e_feh', 'V', 'e_V', 'parallax', 'parallax_error'] # Input parameters from PARAM.csv
names2 = ['teff', 'sigteff', 'feh', 'sigfeh', 'vmag', 'sigvmag', 'parallax', 'sigparallax'] # Input parameters (website)

for i, star in enumerate(df['star']):

    print(i, star, 'em progresso.')

    for j in range(8):           

        driver.find_element('name', 'star_' + names2[j]).clear()
        driver.find_element('name', 'star_' + names2[j]).send_keys(str(df.loc[i, names1[j]]))

    # Select the parallax method
    driver.find_element('name', 'flag_sismo').click()
    driver.find_element(By.CSS_SELECTOR, "div > input:nth-child(14)").click()

    # Get website content
    filedata = driver.page_source

    # Wait for the page to load
    while 'Your job was submitted on' not in filedata:

        filedata = driver.page_source

    # Resend if the results were not calculated
    while 'Age' not in filedata:

        driver.back()
        driver.find_element(By.CSS_SELECTOR, "div > input:nth-child(14)").click()
        filedata = driver.page_source

        # Wait for the page to load
        while 'Your job was submitted on' not in filedata:
            filedata = driver.page_source

    # Save results in PARAM.csv
    if 'nan @$\pm$@ nan' not in filedata:

        char_i = ['Age=', 'Mass=', 'log<i>g</i>=', '<i>R</i>=', '(<i>B-V</i>)<sub>0</sub>=']
        char_f = ['Gyr', '<i>M</i>', '(cgs)', '(<i>B-V</i>)<sub>0</sub>=', 'mag\n <br>']
        names3 = ['age', 'mass', 'logg_param', 'radius', 'bv0']

        for j in range(5):
    
            par = filedata[filedata.find(char_i[j]):filedata.find(char_f[j])]
            
            value = ''.join(c for c in par[:par.find('@$\pm$@')] if c.isdigit() or c == '.')
            e_value = ''.join(c for c in par[par.find('@$\pm$@'):] if c.isdigit() or c == '.')
    
            df.loc[i, names3[j]] = float(value)
            df.loc[i, 'e_' + names3[j]] = float(e_value)

    # Save PARAM.csv
    df.to_csv('PARAM.csv', index = False)

    # Go back to main page
    driver.back()

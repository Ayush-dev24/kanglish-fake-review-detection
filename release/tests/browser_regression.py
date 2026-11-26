"""Real Chromium checks with synthetic inputs. Only the simulated outage uses routing."""
import csv
import io
import json
import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

url=os.environ.get("APP_URL","http://127.0.0.1:8000/")
with sync_playwright() as p:
    browser=p.chromium.launch(channel='chromium')
    page=browser.new_page(viewport={'width':1280,'height':800},color_scheme='light')
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('console',lambda m: errors.append(m.text) if m.type=='error' else None)
    page.on('request',lambda req:external.append(req.url) if req.url.startswith('http') and not req.url.startswith(url) else None)
    page.goto(url)
    page.keyboard.press('Tab')
    expect(page.locator('.skip-link')).to_be_focused()
    page.keyboard.press('Enter')
    for width in (1280,768,375):
        page.set_viewport_size({'width':width,'height':820})
        for name in ('dashboard','screening','batch','evaluation','dataset','methodology'):
            nav=page.locator('#nav-'+name)
            nav.focus();page.keyboard.press('Enter')
            expect(page.locator('#page-'+name)).to_be_visible()
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(width,name)
    page.locator('#theme-toggle').click();page.reload()
    expect(page.locator('html')).to_have_attribute('data-theme','dark')
    page.locator('#nav-batch').click()
    text='Phone tumba chennagide, camera quality swalpa kadime ide.\nBattery "OK" ide.'
    buf=io.StringIO(); writer=csv.writer(buf);writer.writerows([['text','note'],[text,'one'],['','two']])
    file=page.locator('#batch-file')
    file.set_input_files({'name':'test.csv','mimeType':'text/csv','buffer':buf.getvalue().encode()})
    with page.expect_response(lambda res:res.url==url+'screen-batch') as pending:
        page.locator('#batch-screen-btn').click()
    response=pending.value
    assert response.request.post_data_json=={'reviews':[{'text':text},{'text':''}]}
    data=response.json()
    expect(page.locator('#batch-table-body tr')).to_have_count(2)
    with page.expect_download() as download:
        page.get_by_text('Export CSV',exact=True).click()
    rows=list(csv.DictReader(Path(download.value.path()).read_text().splitlines()))
    assert float(rows[0]['fake_like'])==data[0]['fake_like']
    assert rows[1]['fake_like']=='' and rows[1]['status']=='insufficient_evidence'
    file.set_input_files({'name':'invalid.csv','mimeType':'text/csv','buffer':b'text\n"incomplete'})
    expect(page.locator('#batch-error')).to_be_visible()
    expect(page.locator('#batch-screen-btn')).to_be_disabled()
    page.locator('#nav-screening').click()
    page.locator('#screen-input').fill('short')
    page.locator('#screen-btn').click()
    expect(page.locator('#screen-result')).to_be_visible()
    expect(page.locator('#score-fake')).to_have_text(chr(0x2014))
    expect(page.locator('#screen-status')).to_contain_text('Insufficient evidence')
    assert not external,external
    assert not errors,errors
    def unavailable(route):
        assert page.locator('#screen-loading').is_visible()
        route.fulfill(status=503,json={'error':'model_unavailable'})
    page.route('**/screen',unavailable)
    page.locator('#screen-btn').click()
    expect(page.locator('#screen-error')).to_have_text('model_unavailable')
    expect(page.locator('#screen-loading')).to_be_hidden()
    assert all('503' in e for e in errors),errors
    browser.close()
    print('PASS keyboard navigation, three viewport widths on six pages, persistent theme, multiline CSV round trip, invalid CSV, null scores, loading/outage, console and same-origin checks')


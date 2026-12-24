"""Optional maintainer check: Playwright + installed Edge. No server or network."""
from pathlib import Path
import subprocess
import sys
from playwright.sync_api import sync_playwright

url = Path(__file__).with_name('index.html').resolve().as_uri()
lesson_topics = {
    'E': '07 06 07 06 08 09 08 10'.split(),
    'S': '11 12 11 13 15 14 14 15'.split(),
    'Q': '21 24 32 27 31 28 35'.split(),
    'L': '16 18 18 04 19 20'.split(),
}
clinic_topics = dict(surveillance='26', breaks='09', claims='08', research='09',
                     entitlements='12', barrier='12', onboarding='11', custody='13',
                     actions='21', margin='36', exclusions='38', earnings='25',
                     floor='04', clearing='20', adjuster='16', reconciliation='19')


def check_panel(panel, expected):
    assert panel.get_attribute('data-topic') == expected
    assert 'not a product guarantee, regulatory advice or evidence of compliance' in panel.inner_text()


def check_guide(page):
    before = page.url
    with page.expect_download() as download:
        page.locator('a[download="README.md"]').click()
    assert download.value.suggested_filename == 'README.md'
    assert download.value.path().read_bytes() == Path(__file__).with_name('README.md').read_bytes()
    assert page.url == before


with sync_playwright() as driver:
    browser = driver.chromium.launch(channel='msedge')
    for width in (360, 1280):
        page = browser.new_page(viewport={'width': width, 'height': 850}, offline=True)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.set_default_timeout(30000)
        page.goto(url)
        assert not errors, errors
        topics = page.locator('.guidance').evaluate_all('nodes=>nodes.map(n=>n.dataset.topic)')
        assert sorted(topics) == [f'{n:02}' for n in range(1, 45)]
        assert page.locator('.grid .card').count() == 4
        page.keyboard.press('Tab')
        assert page.evaluate('document.activeElement.tagName') == 'A'
        page.get_by_role('button', name='AI engineering').click()
        assert page.locator('.playlists a').get_attribute('href') == '#quality'
        page.get_by_role('button', name='All roles').click()
        assert page.locator('.playlists a').count() == 4
        check_guide(page)
        for section in ['hub', 'plan', 'guide', 'workshop', 'finops']:
            page.goto(url + '#' + section)
            page.wait_for_function('document.querySelector("nav a[aria-current]")?.hash===location.hash')
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'), section
        result = page.locator('[aria-live]')
        assert '$1,612.20' in result.inner_text()
        page.get_by_label('Prefix hit rate').fill('0')
        assert '$1,632.00' in result.inner_text()
        page.get_by_label('Correct and timely').fill('0')
        assert 'undefined' in result.inner_text()
        page.get_by_label('Correct and timely').fill('101')
        assert 'whole numbers' in result.inner_text()
        page.get_by_role('button', name='Restore baseline').click()
        page.get_by_label('Drafts per month').fill('20000')
        assert 'budget exceeded' in result.inner_text()
        page.get_by_label('Correct and timely').fill('80')
        page.locator('a[href="decision.md"]').click()
        page.go_back()
        page.wait_for_function('''() => {
            const fields = document.querySelectorAll('main input');
            const text = document.querySelector('[aria-live]')?.innerText || '';
            return fields.length===6 && text.includes(fields[0].value==='20000'?'$2,924.40':'$1,612.20') &&
                text.includes('budget exceeded')===(fields[0].value==='20000') &&
                text.includes('below 90% quality floor')===(fields[3].value==='80');
        }''')
        page.locator('a[href="#portfolio"]').click()
        assert [name[:2] for name in page.locator('.list a[href$=".ipynb"]').evaluate_all('nodes=>nodes.map(a=>a.pathname.split("/").pop())')] == ['06','07','10','11','19','27','30','34']
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        controls = page.locator('.portfolioControls select')
        plan, verdict = page.locator('[aria-live]').all()
        assert '$1330' in plan.inner_text() and 'cutoffs differ' in verdict.inner_text()
        controls.nth(1).select_option('block')
        assert '$1280' in plan.inner_text() and 'Provisional' in plan.inner_text()
        controls.nth(2).select_option('same')
        assert 'missing sponsor' in verdict.inner_text()
        controls.nth(3).select_option('owner')
        assert 'Eligible' in verdict.inner_text()
        controls.nth(0).select_option('18000')
        assert '$1680' in plan.inner_text() and 'budget exceeded' in verdict.inner_text()
        controls.nth(0).select_option('9000')
        controls.nth(4).select_option('bad')
        assert 'critical disclosure' in verdict.inner_text()
        with page.expect_popup() as opened:
            page.locator('a[href="decision.md"]').click()
        opened.value.wait_for_load_state()
        assert 'Monthly AI spend review' in opened.value.locator('body').inner_text()
        opened.value.close()
        assert page.url.endswith('#portfolio') and 'critical disclosure' in verdict.inner_text()
        page.locator('a[href="NAVIGATOR.md"]').click()
        page.go_back()
        page.wait_for_function('''() => {
            const s = document.querySelectorAll('.portfolioControls select');
            const [cost, verdict] = document.querySelectorAll('[aria-live]');
            return s.length===5 && cost.innerText.includes(s[1].value==='block'?'$1280':'$1330') &&
                verdict.innerText.includes('critical disclosure')===(s[4].value==='bad') &&
                verdict.innerText.includes('missing sponsor')===(s[3].value==='none') &&
                verdict.innerText.includes('cutoffs differ')===(s[2].value==='old');
        }''')
        controls.nth(4).select_option('low')
        assert 'below quality floor' in verdict.inner_text()
        page.get_by_role('button', name='Restore starting assumptions').click()
        assert 'cutoffs differ' in verdict.inner_text()
        page.goto(url+'#workshop')
        page.locator('a[href^="#case/"]').first.wait_for()
        routes = page.locator('a[href^="#case/"]').evaluate_all('links => links.map(a => a.hash)')
        answers = dict(surveillance='010', breaks='100', entitlements='010', barrier='001', actions='010',
                       margin='100', floor='010', clearing='001', claims='110', research='010', onboarding='001',
                       custody='000', exclusions='010', earnings='100', adjuster='101', reconciliation='001')
        assert len(set(routes)) == len(answers)
        page.goto(url+'#economics/E01')
        page.locator('.pager button').click()
        for dest in routes:
            expected = answers[dest.split('/')[-1]]
            page.goto(url+dest)
            page.get_by_role('button',name='Compare with worked example').wait_for()
            panel = page.locator('[aria-live] .guidance')
            assert not panel.count()
            for i, decision in enumerate(expected):
                page.locator('fieldset').nth(i).locator('input').nth(1-int(decision)).check()
            page.locator('form button').click()
            assert page.locator('[aria-live]').inner_text().count('Agreed') == 3, dest
            experiments = {
                '#case/surveillance': ('3', 'Within sample limits', '4', 'over the $95 ceiling', 'missed escalation'),
                '#case/barrier': ('Former member', 'Deny', 'Named member', 'Allow one scoped read', 'Hold before retrieval'),
                '#case/margin': ('11', 'Estimate $0m', '13', 'Estimate $0m', 'Withhold'),
                '#case/clearing': ('6', '0 spare slots', '8', '2 spare slots', 'Hold all six'),
            }
            if dest in experiments:
                first, expected_first, second, expected_second, stopped = experiments[dest]
                pick = page.locator('.stress select')
                output = page.locator('.stress output')
                pick.first.select_option(first)
                assert expected_first in output.inner_text()
                pick.first.select_option(second)
                assert expected_second in output.inner_text()
                pick.last.select_option(index=1)
                assert stopped in output.inner_text()
                if dest == '#case/margin':
                    assert '$' not in output.inner_text()
            page.locator('[aria-live] details:not(.guidance) summary').click()
            page.locator('[aria-live] .guidance summary').click()
            check_panel(panel, clinic_topics[dest.split('/')[-1]])
            assert 'Verify and recover' in page.locator('[aria-live] .guidance').text_content()
            answer = page.locator('[aria-live] details:not(.guidance) p')
            assert answer.is_visible() and answer.inner_text().strip()
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'), dest
            page.locator('fieldset').first.locator('input').nth(int(expected[0])).check()
            assert not panel.count()
            page.locator('form button').click()
            assert 'Revisit' in page.locator('[aria-live]').inner_text()
            page.goto(url+'#workshop')
            page.locator('a[href^="#case/"]').first.wait_for()
            page.goto(url+dest)
            page.get_by_role('button',name='Compare with worked example').wait_for()
            assert not page.locator('input:checked').count()
            assert not page.locator('[aria-live]').inner_text()
        page.goto(url+'#economics/E01')
        assert 'Completed' in page.locator('.pager button').inner_text()
        page.locator('.pager button').click()
        page.goto(url+'#capstone')
        page.locator('select').first.wait_for()
        def brief():
            with page.expect_download() as download:
                page.get_by_role('button', name='Download decision brief').click()
            assert download.value.suggested_filename == 'trial-decision.md'
            assert page.url.endswith('#capstone')
            return download.value.path().read_text(encoding='utf-8')

        opening = brief()
        assert 'Hold · investigate Economics, Security, Quality, Local' in opening
        assert 'Selected · invented' in opening and 'D03-reviewer-2' in opening
        card = page.locator('.card').nth(1)
        for option in card.locator('option').all_text_contents():
            card.locator('select').select_option(option)
            cmd = card.locator('pre').inner_text().split()
            assert cmd == ['python','-B','security.py',option,'--pair']
            output = subprocess.check_output([sys.executable,*cmd[1:]],text=True)
            summary = card.locator('p').first.inner_text()
            for field, marker in [('read ', 'decision='), ('refund ', 'refund='), ('writes ', 'Ledger writes=')]:
                assert marker + summary.split(field)[1].split()[0] in output
        card.locator('select').select_option('ownerless')
        for i, variant in enumerate(['trim', 'baseline', 'corrected', 'prepared']):
            page.locator('select').nth(i).select_option(variant)
            assert ('Economics','Security','Quality','Local')[i] not in page.locator('[aria-live]').inner_text()
        page.locator('.reviewGrid .card a').first.click()
        page.locator('article').wait_for()
        page.go_back()
        page.locator('#select-Local').wait_for()
        revised = brief()
        assert 'Propose separate validation trials' in revised and 'Live approval remains on hold' in revised
        assert '$0.005500' in revised and '$0.003400' in revised
        assert 'security.py baseline --pair' in revised and 'quality.py corrected' in revised
        page.locator('#select-Local').select_option('disconnected')
        assert 'Hold · investigate Local' in brief()
        page.get_by_role('button', name='Restore opening cases').click()
        assert 'Selected · cold' in brief()
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        page.goto(url+'#portal')
        page.get_by_text('Take a paired evaluation to Foundry').wait_for()
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        page.goto(url+'#calibrate')
        for idx, choice in enumerate([0, 0, 0, 1]):
            page.locator('fieldset').nth(idx).locator('input').nth(choice).check()
        page.locator('form button').click()
        assert 'Release decision' in page.locator('[aria-live]').inner_text()
        for track in ('economics', 'security', 'quality', 'local', 'pilot'):
            page.goto(url+'#'+track)
            page.locator('.lessons a').first.wait_for()
            assert page.locator('a[download="README.md"]').get_attribute('href') == 'README.md'
            check_guide(page)
            paths = page.locator('details.pathway')
            assert paths.count() == (4 if track == 'quality' else 2)
            paths.last.locator(':scope > summary').click()
            paths.last.locator('[data-topic="36"] summary').click()
            assert paths.last.locator('.guidance[open] a').is_visible()
            assert paths.last.locator('a[download="36-collateral-desk.ipynb"]').is_visible()
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
            if track == 'quality':
                assert paths.locator('a[download]').count() == 24
            if track in ('economics','pilot'):
                assert page.locator('a[download="01-economics.ipynb"]').count() == 1
            links = page.locator('.lessons a').evaluate_all('nodes=>nodes.map(a=>a.hash)')
            page.locator('.lessons a').first.focus()
            page.keyboard.press('Enter')
            for i, dest in enumerate(links):
                page.wait_for_function('hash=>document.querySelector("aside a[aria-current]")?.hash===hash', arg=dest)
                assert page.locator('.pager a').first.get_attribute('href') == (links[i-1] if i else '#'+track)
                assert page.locator('.pager a').last.get_attribute('href') == (links[i+1] if i+1<len(links) else '#'+track)
                page.evaluate('document.querySelectorAll("details").forEach(d=>d.open=true)')
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'), dest
                if i == len(links)-1:
                    assert page.locator('article a[href="#capstone"]').is_visible()
                code = dest.split('/')[-1]
                check_panel(page.locator('article .guidance'), lesson_topics[code[0]][int(code[1:])-1])
                assert page.locator('article .guidance a').is_visible()
                if track=='economics' and i==0:
                    page.locator('.pager button').click()
                    page.reload()
                    assert 'Completed' in page.locator('.pager button').inner_text()
                if track=='pilot' and dest.endswith('E01'):
                    assert 'Completed' in page.locator('.pager button').inner_text()
                page.locator('.pager a').last.focus()
                page.keyboard.press('Enter')
            page.locator('.lessons a').first.wait_for()
        page.goto(url+'#guide')
        page.locator('input').fill('Q03')
        assert page.locator('.list a').count()==1
        assert not errors, errors
        print(width, 'navigation, evaluation, storage, search and layout passed')
        page.close()
    page = browser.new_page(offline=True)
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.add_init_script("Object.defineProperty(window, 'localStorage', {get(){throw Error('denied')}})")
    page.goto(url+'#quality/Q01')
    page.get_by_text('Storage unavailable', exact=False).wait_for()
    page.get_by_role('button', name='Mark complete').click()
    page.get_by_role('button', name='Completed', exact=False).wait_for()
    page.goto(url+'#faq')
    page.get_by_role('button', name='Reset progress').click()
    page.goto(url+'#quality/Q01')
    page.get_by_role('button', name='Mark complete').wait_for()
    assert not errors, errors
    print('Storage denied: in-memory progress and reset passed')
    browser.close()




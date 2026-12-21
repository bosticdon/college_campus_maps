import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg = await b.new_page(viewport={'width':1440,'height':900}); errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8791/index.html')
        await pg.evaluate("localStorage.setItem('he_gate', JSON.stringify({email:'t@hawkeyeinnovations.com',domain:'hawkeyeinnovations.com',until:Date.now()+1e7}))")
        await pg.goto('http://localhost:8791/schools/olemiss/index.html'); await pg.wait_for_timeout(8000)
        for v in ['gillom','sb']:
            await pg.evaluate(f"__select('{v}')"); await pg.wait_for_timeout(4000)
            print(v, await pg.evaluate("!!document.querySelector('.tgc')"))
        await pg.evaluate("__select('gillom')"); await pg.wait_for_timeout(9000)
        await pg.evaluate("document.querySelector('.tgc') && document.querySelector('.tgc').scrollIntoView()")
        await pg.screenshot(path='/tmp/inst.png'); print(errs[:3]); await b.close()
asyncio.run(main())

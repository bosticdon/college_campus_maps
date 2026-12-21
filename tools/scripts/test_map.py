import asyncio, sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg = await b.new_page(viewport={'width':1440,'height':900}); errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: errs.append('console '+m.text) if m.type=='error' else None)
        await pg.goto('http://localhost:8777/index.html'); await pg.wait_for_timeout(9000)
        await pg.screenshot(path='/tmp/olm_ov.png')
        for v in sys.argv[1:]:
            await pg.evaluate(f"__select('{v}')"); await pg.wait_for_timeout(13000)
            await pg.screenshot(path=f'/tmp/olm_{v}.png')
        print(errs[:5]); await b.close()
asyncio.run(main())

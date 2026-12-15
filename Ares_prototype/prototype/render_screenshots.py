import asyncio, sys
from playwright.async_api import async_playwright
URL='file:///workspace/prototype/index.html'
OUT='/workspace/prototype/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for name,vp,dsf,mobile in [('desktop',{'width':1440,'height':900},1,False),('mobile',{'width':390,'height':844},2,True)]:
            pg=await b.new_page(viewport=vp,device_scale_factor=dsf,is_mobile=mobile,has_touch=mobile)
            await pg.goto(URL); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
            await pg.screenshot(path=OUT+f'{name}_hero.png')
            # full page: hide sticky header/mbar duplicates? keep sticky elements as-is
            await pg.evaluate("(()=>{const h=document.querySelector('.hero');h.style.minHeight=h.getBoundingClientRect().height+'px';})()")
            H=await pg.evaluate('document.documentElement.scrollHeight')
            await pg.set_viewport_size({'width':vp['width'],'height':H}); await pg.wait_for_timeout(300)
            await pg.screenshot(path=OUT+f'{name}_full.png',full_page=True)
            w=await pg.evaluate('[document.documentElement.scrollWidth, document.documentElement.clientWidth, document.documentElement.scrollHeight]')
            fonts=await pg.evaluate('[...document.fonts].map(f=>f.family+":"+f.status)')
            print(name,w,fonts)
            await pg.close()
        await b.close()
asyncio.run(main())

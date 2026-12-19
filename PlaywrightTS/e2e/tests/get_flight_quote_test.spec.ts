import {test,expect,Page, BrowserContext, Browser, chromium} from '@playwright/test'
import { CheckOutPage } from '@pages/checkout_page';

let page : Page;

test.beforeEach(async()=>{
    const browser : Browser = await chromium.launch({
        executablePath : '/Applications/Brave Browser.app',
        args : ['--incognito'] 
    });
    const context : BrowserContext = await browser.newContext();
    page = await context.newPage();
})

test.afterEach(async()=>{
    await page.close();
})

test.describe('Test Scenarios',()=>{
    test('Test Select Flight',async()=>{
        const checkoutPage : CheckOutPage = new CheckOutPage(page);
        test.step('Specifying Flight specs',async()=>{
            await checkoutPage.searchQuote('SCL','MIA','01/01/2027');
        })
        test.step('Expecting results',async()=>{
            await expect(checkoutPage.expectFlightList()).toBe(true);
        })
    })
    test('API request Interception with status 500',async()=>{
        await page.route('https://failed_url',async(route)=>{
            route.fulfill({
                status:500,
                body:JSON.stringify({ error: 'Internal Server Error', code: 'GATEWAY_DOWN' })
            })
        });
    })
})
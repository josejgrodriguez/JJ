import { test, expect, chromium, Page, Browser, BrowserContext } from '@playwright/test';
import { HomePage } from '@pages/home_page';

let page : Page;

test.beforeEach(async ()=>{
  const browser : Browser = await chromium.launch({
  executablePath: '/Applications/Brave Browser.app/Contents/MacOS/Brave Browser',
  args: ['--incognito']
});   

const context : BrowserContext = await browser.newContext();
page = await context.newPage();
});

test.afterEach(async()=>{
  await page.close();
});


test('has title', async ( ) => {
  await page.goto('https://playwright.dev/');

  // Expect a title "to contain" a substring.
  await expect(page).toHaveTitle(/Playwright/);
});

test('get started link', async (  ) => {
  await page.goto('https://playwright.dev/');

  // Click the get started link.
  await page.getByRole('link', { name: 'Get started' }).click();

  // Expects page to have a heading with the name of Installation.
  await expect(page.getByRole('heading', { name: 'Installation' })).toBeVisible();
});

test.describe('Is at home page sample with steps',{
  tag:'@smoke',
  annotation:{
    type:'Test',
    description:'This is an example'
}},()=>{
  test('Is at Home Page',async()=>{
  await test.step('Navigate to Playwright Page',async()=>{
     await page.goto('https://playwright.dev/');
  });  
  await test.step('Validate Home Page elements are visible',async()=>{
    const home_page : HomePage = new HomePage(page);
    const is_at : Boolean = await home_page.isAt();
    await expect(is_at).toEqual(true);
  })
})
})

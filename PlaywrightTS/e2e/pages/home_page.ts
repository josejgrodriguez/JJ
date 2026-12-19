import { Page, Locator } from "@playwright/test";

export class HomePage{
    
    private readonly page : Page;
    protected readonly playwright_icon : Locator;
    protected readonly playwright_title : Locator;
    constructor(page : Page){
        this.page = page;
        this.playwright_icon = page.getByRole('img',{name:'Playwright logo'});
        this.playwright_title = page.locator('//b[contains(text(),"Playwright")]');
    }

     public async isAt() : Promise<Boolean>{
        let counter : number = 0;
        let is_visible : Array<Boolean> = [];
        let is_at = false;

        Promise.all([
            await this.playwright_icon.isEnabled() ? is_visible.push(true) : is_visible.push(false),
            await this.playwright_title.isEnabled() ? is_visible.push(true) : is_visible.push(false)
        ])
            await is_visible.forEach(el =>{
                if(el)
                    counter++;
            })

        await counter == 2 ? is_at = true : is_at = false
    
        return is_at;
    }
}
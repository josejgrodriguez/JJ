import {Locator, Page} from '@playwright/test'

export class CheckOutPage{
    private readonly page : Page;
    private readonly originTextArea : Locator;
    private readonly destinationTextArea : Locator;
    private readonly flightDate : Locator;
    private readonly searchButton : Locator;
    constructor(page : Page){
        this.page = page;
        this.originTextArea = page.getByRole('textbox',{name:'origin'})
        this.destinationTextArea = page.getByRole('textbox',{name:'destination'})
        this.flightDate =  page.getByRole('textbox',{name:'date'})
        this.searchButton = page.locator('//button[contains(text(),"Search")]');
    }

    async searchQuote(origin : string, destination : string, flightDate : string){
        Promise.all([
            await this.originTextArea.waitFor({state:'visible'}),
            await this.originTextArea.fill(origin),
            await this.destinationTextArea.waitFor({state:'visible'}),
            await this.destinationTextArea.fill(destination),
            await this.flightDate.waitFor({state:'visible'}),
            await this.flightDate.fill(flightDate),
            await this.searchButton.waitFor({state:'visible'}),
            await this.searchButton.click()
        ])
    }
    async expectFlightList() : Promise<Boolean>{
        return true
    }
}
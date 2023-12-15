using System;
using Microsoft.Playwright;

namespace SpecFlowPlaywrightExample.Hooks
{
    [Binding]
    public class Hooks
    {
        public IPage user { get; private set; } = null!;

        [BeforeScenario]
        public async Task RegisterSingleInstancePracticioner()
        {
            IPlaywright playwright = await Playwright.CreateAsync();
            IBrowser chrome = await playwright.Chromium.LaunchAsync(new BrowserTypeLaunchOptions { 
                Headless = false 
            });
            //IBrowserContext context = await chrome.NewContextAsync();
            user = await chrome.NewPageAsync();

        }
    }
}

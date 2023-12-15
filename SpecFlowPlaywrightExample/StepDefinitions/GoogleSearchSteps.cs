using Microsoft.Playwright;
using SpecFlowPlaywrightExample.Pages;
using TechTalk.SpecFlow;
using SpecFlowPlaywrightExample.Hooks;


namespace SpecFlowPlaywrightExample.StepDefinitions
{
    [Binding]
    public class GoogleSearchSteps
    {
        private readonly IPage _user;
        private readonly GoogleSearchPage _page;
        private readonly GoogleSearchResults _results;

        public GoogleSearchSteps(Hooks.Hooks hook, GoogleSearchPage page, GoogleSearchResults results)
        {
            _user = hook.user;
            _page = page;
            _results = results;
        }

    [Given(@"That open the browser and write the url: (.*)")]
        public async Task GivenThatOpenTheBrowserAndWriteTheUrlHttpsWww_Google_Com(String url)
        {
            await _user.GotoAsync(url);
            await _page.AssertPageContent();
        }

    [When(@"Try to search: (.*)")]
        public async Task WhenTryToSearchVisualStudio(String text)
        {
            await _page.FillGoogleSearchBar(text);
           
        }
    
    [Then(@"Press Search button")]
    public async Task ThenPressSearchButton()
        {
            await _page.PressSearchOnGoogleButton();
        }

    [Then(@"presents the results (.*)")]
        public async Task ThenPresentsTheResultsVisualStudio(String text)
        {
            await _results.GoogleSearchResultsAssertions(text);
        }
    }
}

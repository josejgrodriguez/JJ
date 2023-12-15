using Microsoft.Playwright;

namespace SpecFlowPlaywrightExample.Pages
{
    public class GoogleSearchResults
    {
        private readonly IPage _user;

        public GoogleSearchResults(Hooks.Hooks hook)
        {
            _user = hook.user;
        }

        public async Task GoogleSearchResultsAssertions(String searchText)
        {
            int countElements = await _user.Locator("//a//h3[contains(text(),´"+ searchText + "´]").CountAsync();
         
            Boolean elementsTrue = false;
                if(countElements > 0) {
                elementsTrue = true; 
            }
            Assertions.Equals(elementsTrue, true);
           
        }
    }
}

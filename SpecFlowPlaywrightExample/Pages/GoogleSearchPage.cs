using FluentAssertions;
using Microsoft.Playwright;
using SpecFlowPlaywrightExample.Hooks;

namespace SpecFlowPlaywrightExample.Pages
{
    
    public class GoogleSearchPage
    {
        private readonly IPage _user;
        ILocator? SearchInputButtonGoogle;

        public GoogleSearchPage(Hooks.Hooks hook)
        {
            _user = hook.user;
        }

        private ILocator SearchInputBarGoogle => _user.Locator("textarea[role='combobox'][type='search']");
        private Task<IReadOnlyList<ILocator>> SearchInputButtonGoogleList => _user.Locator("input[type='submit'][role='button'][tabindex='0']").AllAsync();
        private async Task GetRealButton()
        {
            foreach (var locator in await SearchInputButtonGoogleList)
            {
                SearchInputButtonGoogle = locator;
            }
        }
        public async Task AssertPageContent()
        {
            await Assertions.Expect(SearchInputBarGoogle).ToBeVisibleAsync();
            await GetRealButton();
            await Assertions.Expect(SearchInputButtonGoogle).ToBeVisibleAsync();
        }

        public async Task FillGoogleSearchBar(String searchText)
        {
            await SearchInputBarGoogle.ClearAsync();
            await SearchInputBarGoogle.FillAsync(searchText);
            await SearchInputBarGoogle.Page.Mouse.ClickAsync(640,200);
            //String getText = await SearchInputBarGoogle.TextContentAsync();
            //getText.Should().Be(searchText);
        }

        public async Task PressSearchOnGoogleButton()
        {
            await GetRealButton();
            await SearchInputButtonGoogle.ClickAsync();
        }

    }
}


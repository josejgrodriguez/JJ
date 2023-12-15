Feature: Search on Google
![Google](https://www.google.com/)
Simple search in Google Search bar

Link to a feature: [Calculator](SpecFlowPlaywrightExample/Features/Google.feature)

@Google
Scenario Outline: Search Visual Studio text
	Given That open the browser and write the url: <url>
	When Try to search: <searchText>
	Then Press Search button
	Then presents the results <searchText>

	Examples:
			|url|searchText|
			| https://www.google.com/ | Visual Studio |

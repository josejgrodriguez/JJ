package PageObject;

import org.openqa.selenium.WebDriver;

public class AbstractPage {
	
	protected WebDriver driver;
	
	public AbstractPage(WebDriver driver) {
		this.driver=driver;
	}
	
	public WebDriver getDriver(){
		return driver;
	}
	public EmailPage NavigateToEmailPage(){
		
		driver.navigate().to("https://accounts.google.com/ServiceLogin?service=mail&continue=https://mail.google.com/mail/&hl=es#identifier");
		return new EmailPage(driver);
	}
}

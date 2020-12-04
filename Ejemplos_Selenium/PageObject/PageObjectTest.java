package PageObject;

import org.junit.Test;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;

public class PageObjectTest{
	WebDriver driver;
	
	@Test
	public void test() {
		System.setProperty("webdriver.chrome.driver","F:\\Varios\\Programacion y Pruebas\\Programas\\API\\Selenium Lib\\chromedriver.exe");
		driver = new ChromeDriver();
		EmailPage onEmailPage = new EmailPage(driver);
		onEmailPage.NavigateToEmailPage();
		onEmailPage.FulFieldEmail();
		onEmailPage.ClickNext();
	}

}

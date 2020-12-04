package PruebaSelenium;

import java.util.List;

import org.junit.Test;
import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.chrome.ChromeDriver;


public class CollectionTest {
	WebDriver test;
	@Test
	public void test() {
		System.setProperty("webdriver.chrome.driver","F:\\Varios\\Programacion y Pruebas\\Programas\\API\\Selenium Lib\\chromedriver.exe");
		test = new ChromeDriver();
		test.navigate().to("https://accounts.google.com/ServiceLogin?service=mail&continue=https://mail.google.com/mail/&hl=es#identifier");
		List<WebElement> links=test.findElements(By.tagName("input"));
		for (WebElement link : links){
			if (link.equals("input")){
				System.out.println(link);
				break;
			}else {
				System.out.println(link);
			}
		}

	}
}



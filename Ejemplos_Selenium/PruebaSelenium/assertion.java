package PruebaSelenium;

import static org.junit.Assert.*;
import org.junit.Test;
import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;


public class assertion{
	WebDriver test;
	
	@Test
		public void testMain() {
			System.setProperty("webdriver.chrome.driver","F:\\Varios\\Programacion y Pruebas\\Programas\\API\\Selenium Lib\\chromedriver.exe");
			test = new ChromeDriver();
			test.navigate().to("https://accounts.google.com/ServiceLogin?service=mail&continue=https://mail.google.com/mail/&hl=es#identifier");
		    assertTrue("Se espera que este vacio antes de escribir",test.findElement(By.id("Email")).getText().isEmpty());
			type(By.id("Email"),"josej.grodriguez");
			click(By.id("next"));
			assertTrue("Se espera que sea Gmail",test.getTitle().equals("mail"));
		}
		
		public void type (By by,String value){
			test.findElement(by).sendKeys(value);
		}
		public void click (By by){
			test.findElement(by).click();
		}
}

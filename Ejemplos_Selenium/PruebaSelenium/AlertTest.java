package PruebaSelenium;

import org.junit.Test;
import org.openqa.selenium.Alert;
import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;

public class AlertTest {
	WebDriver test;
	@Test
	public void test() {
		System.setProperty("webdriver.chrome.driver","F:\\Varios\\Programacion y Pruebas\\Programas\\API\\Selenium Lib\\chromedriver.exe");
		test = new ChromeDriver();
		test.navigate().to("https://accounts.google.com/ServiceLogin?service=mail&continue=https://mail.google.com/mail/&hl=es#identifier");
		//ID
		test.findElement(By.cssSelector("#Email")).sendKeys("josej.grodriguez");
		test.findElement(By.id("Email")).clear();
		test.findElement(By.id("next")).click();
		//Alert alert=test.switchTo().alert();
		//System.out.println(alert.getText());
		String windowsparent=test.getWindowHandle();
		
		for(String currentwindows : test.getWindowHandles()){
			System.out.println(test.switchTo().window(currentwindows));
			if (currentwindows.equals(windowsparent)){
				System.out.println(test.getTitle());
				System.out.println(test.getCurrentUrl());
			} else {
				System.out.println("Es otra ventana "+test.getCurrentUrl());
			}
		}

	}
}
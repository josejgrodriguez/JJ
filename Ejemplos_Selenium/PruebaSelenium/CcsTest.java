package PruebaSelenium;

import org.junit.Test;
import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;

public class CcsTest {
	WebDriver test;
	@Test
	public void test() {
		System.setProperty("webdriver.chrome.driver","F:\\Varios\\Programacion y Pruebas\\Programas\\API\\Selenium Lib\\chromedriver.exe");
		test = new ChromeDriver();
		test.navigate().to("https://accounts.google.com/ServiceLogin?service=mail&continue=https://mail.google.com/mail/&hl=es#identifier");
		//ID
		test.findElement(By.cssSelector("#Email")).sendKeys("josej.grodriguez");
		test.findElement(By.id("Email")).clear();
		//Atributo
		test.findElement(By.cssSelector("[placeholder='Introduce tu correo electrónico']")).sendKeys("josej.grodriguez");
		test.findElement(By.id("Email")).clear();
		//Etiqueta
		test.findElement(By.cssSelector("input")).sendKeys("josej.grodriguez");
		test.findElement(By.id("Email")).clear();
		//Clase
		test.findElement(By.cssSelector(".hidden-label")).sendKeys("josej.grodriguez");
		test.findElement(By.id("Email")).clear();
		//test.findElement(By.id("next")).click();
	}

}

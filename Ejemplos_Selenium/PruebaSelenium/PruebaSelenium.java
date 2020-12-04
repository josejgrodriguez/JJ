package PruebaSelenium;
import static org.junit.Assert.*;
	import org.openqa.selenium.By;
	import org.openqa.selenium.WebDriver;
	import org.openqa.selenium.chrome.ChromeDriver;
	
public class PruebaSelenium {
	
	public static void main(String[] args) {
		// TODO Auto-generated method stub

		WebDriver test;
		System.setProperty("webdriver.chrome.driver","F:\\Varios\\Programacion y Pruebas\\Programas\\API\\Selenium Lib\\chromedriver.exe");
		test=new ChromeDriver();
		test.navigate().to("https://accounts.google.com/ServiceLogin?service=mail&continue=https://mail.google.com/mail/&hl=es#identifier");
		assertTrue("Se espera que este vacio antes de escribir",test.findElement(By.id("Email")).getText().isEmpty());
		test.findElement(By.id("Email")).sendKeys("josej.grodriguez");
		test.findElement(By.id("next")).click();
		assertTrue("Se espera que sea Gmail",test.getTitle().equals("mail"));
		test.close();
	}

}

package SelectClass;

import static org.junit.Assert.*;

import java.util.List;

import org.junit.Test;
import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.support.ui.Select;

public class SelectClass {
	WebDriver test;
	@Test
	public void test() {
		System.setProperty("webdriver.chrome.driver","F:\\Varios\\Programacion y Pruebas\\Programas\\API\\Selenium Lib\\chromedriver.exe");
		test = new ChromeDriver();
		test.navigate().to("https://www.metrosantiago.cl/");
		Select List=new Select(test.findElement(By.className("s_linea")));
		List.selectByIndex(1);
		List.selectByVisibleText("Línea 4a");
		List.selectByValue("l5");
	}

}

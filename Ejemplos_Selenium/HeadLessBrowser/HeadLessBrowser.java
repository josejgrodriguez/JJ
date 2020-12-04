package HeadLessBrowser;

import static org.junit.Assert.*;

import java.io.IOException;

import org.junit.Test;
import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.htmlunit.HtmlUnitDriver;
import org.openqa.selenium.support.ui.Select;

import ScreenShots.Utils;

public class HeadLessBrowser {
	
	@Test
	public void test() throws IOException {
		System.setProperty("webdriver.chrome.driver","F:\\Varios\\Programacion y Pruebas\\Programas\\API\\Selenium Lib\\chromedriver.exe");
		WebDriver test = new HtmlUnitDriver();
		Utils util = new Utils(test);
		test.navigate().to("https://www.metrosantiago.cl/");
		Select List=new Select(test.findElement(By.className("s_linea")));
		
		List.selectByIndex(1);
		
		List.selectByVisibleText("Línea 4a");
		
		List.selectByValue("l5");
		
		test.quit();
	}

}

package ScreenShots;

import static org.junit.Assert.*;

import java.io.IOException;

import org.junit.Test;
import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.support.ui.Select;

public class ScreenShoots {

		
		@Test
		public void test() throws IOException {
			System.setProperty("webdriver.chrome.driver","F:\\Varios\\Programacion y Pruebas\\Programas\\API\\Selenium Lib\\chromedriver.exe");
			WebDriver test = new ChromeDriver();
			Utils util = new Utils(test);
			test.navigate().to("https://www.metrosantiago.cl/");
			Select List=new Select(test.findElement(By.className("s_linea")));
			util.TakeScreenShoot("Metro");
			List.selectByIndex(1);
			util.TakeScreenShoot("Index1");
			List.selectByVisibleText("Línea 4a");
			util.TakeScreenShoot("Línea 4a");
			List.selectByValue("l5");
			util.TakeScreenShoot("Valuel5");
			test.quit();
		}
}


package Parameters;

import java.io.FileInputStream;
import java.io.IOException;
import java.io.InputStream;
import java.util.Properties;
import org.junit.Test;
import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;

public class Parameters {
	WebDriver test;
	public String emailfield="";
	public String emailvalue="";
	public String nextvalue="";
	
	@Test
	public void propertymanager() {
		Properties prop = new Properties();
		InputStream input=null;
		try{
			input = new FileInputStream("F:/Varios/selenium/Prueba/src/Parameters/Parameters.properties");
			prop.load(input);
			emailfield=prop.get("id_field").toString();
			emailvalue=prop.get("id_value").toString();
			nextvalue=prop.getProperty("id_next").toString();
		}catch(IOException e){
			e.printStackTrace();
			}
		System.setProperty("webdriver.chrome.driver","F:\\Varios\\Programacion y Pruebas\\Programas\\API\\Selenium Lib\\chromedriver.exe");
		test = new ChromeDriver();
		test.navigate().to("https://accounts.google.com/ServiceLogin?service=mail&continue=https://mail.google.com/mail/&hl=es#identifier");
		test.findElement(By.id(emailfield)).sendKeys(emailvalue);
		test.findElement(By.id(nextvalue)).click();
	}
		
}

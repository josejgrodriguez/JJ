package PageObject;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;

public class EmailPage extends AbstractPage{
	
	public EmailPage(WebDriver driver) {
		super(driver);
	}
	public EmailPage FulFieldEmail(){
		driver.findElement(By.id("Email")).sendKeys("josej.grodriguez");
		return new EmailPage(driver);
	}
	public EmailPage ClickNext(){
		driver.findElement(By.id("next")).click();
		return new EmailPage(driver);
	}

}

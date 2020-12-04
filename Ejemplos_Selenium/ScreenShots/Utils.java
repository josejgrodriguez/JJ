package ScreenShots;

import java.io.File;
import java.io.IOException;

import org.apache.commons.io.FileUtils;
import org.openqa.selenium.OutputType;
import org.openqa.selenium.TakesScreenshot;
import org.openqa.selenium.WebDriver;

public class Utils {
	WebDriver test;
	public Utils(WebDriver test) {
		this.test=test;
	}
	public void TakeScreenShoot(String FileName) throws IOException{
		File screenShotFile=((TakesScreenshot)test).getScreenshotAs(OutputType.FILE);
		FileUtils.copyFile(screenShotFile, new File("F:\\Varios\\selenium\\Prueba\\src\\ScreenShots\\"+FileName+".png"));
	}
}

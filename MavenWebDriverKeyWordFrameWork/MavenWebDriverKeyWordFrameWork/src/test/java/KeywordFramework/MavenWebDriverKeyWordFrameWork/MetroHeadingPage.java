package KeywordFramework.MavenWebDriverKeyWordFrameWork;

import java.util.ArrayList;
import java.util.List;

import org.junit.After;
import org.junit.Before;
import org.junit.Test;
import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;

import junit.framework.Assert;

public class MetroHeadingPage {

	WebDriver test;
	ExcelFileHandler excel;
	
	@Before
	public void septUp (){
		System.setProperty("webdriver.chrome.driver","F:\\Varios\\Programacion y Pruebas\\Programas\\API\\Selenium Lib\\chromedriver.exe");
		test = new ChromeDriver();
		excel = new ExcelFileHandler();
	}
	@After
	public void tearDown(){
		test.quit();
	}
	
	@Test
	public void shouldTestPageHeading(){
		List<List<String>> data = excel.readFromFile("KeyWordFrameWork.xls");
		List<String> results = new ArrayList<String>();
		results.add("Results");
		
		for (int i = 1;i < data.size(); i++){
			System.out.println(data.get(i));
			for (int j = 0;j < data.get(i).size();j++){
				test.navigate().to("https://www.metrosantiago.cl/");
				
				test.findElement(By.className(data.get(i).get(j).toLowerCase())).click();
				
				if (test.getTitle().contains(data.get(i).get(++j))){
					System.out.println(data.get(i).get(j));
					results.add("Pass");
				} else {
					
					results.add("Fail");
				}
				j++;
			}
		}
		System.out.println("Imprimiendo desde el arreglo de resultados");
		
		excel.writeToFile("KeyWordFrameWork.xls", results);
		
		for (int i = 1;i < data.size();i++){
			System.out.println(results.get(i));
		}
	}

}

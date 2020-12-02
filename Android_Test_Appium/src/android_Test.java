import io.appium.java_client.MobileElement;
import io.appium.java_client.android.AndroidDriver;
import io.appium.java_client.android.AndroidElement;
import io.appium.java_client.remote.MobileCapabilityType;
import org.openqa.selenium.remote.DesiredCapabilities;
import org.testng.Assert;

import java.net.MalformedURLException;
import java.net.URL;
import java.util.List;
import java.util.concurrent.TimeUnit;

public class android_Test {

    public static void main(String args[]) throws MalformedURLException {
        DesiredCapabilities dc = new DesiredCapabilities();
        dc.setCapability(MobileCapabilityType.DEVICE_NAME,"emulator-5554");
        dc.setCapability("platformName","android");
        dc.setCapability("appPackage","com.uharris.wedding");
        dc.setCapability("appActivity",".presentation.sections.splash.SplashActivity");
        AndroidDriver<AndroidElement> driver = new AndroidDriver<AndroidElement>(new URL("http://127.0.0.1:4723/wd/hub"), dc);
        driver.manage().timeouts().implicitlyWait(30, TimeUnit.SECONDS);

        //Login Page
        MobileElement el1 = (MobileElement) driver.findElementById("com.uharris.wedding:id/nameEditText");
        el1.sendKeys("Jose");

        MobileElement el2 = (MobileElement) driver.findElementById("com.uharris.wedding:id/lastNameEditText");
        el2.sendKeys("Gonzalez");
        MobileElement el3 = (MobileElement) driver.findElementById("com.uharris.wedding:id/codeEditText");
        el3.sendKeys("230219");

        MobileElement el4 = (MobileElement) driver.findElementById("com.uharris.wedding:id/logInButton");
        el4.click();

        MobileElement el5 = (MobileElement) driver.findElementById("com.uharris.wedding:id/toolbar_title");
        Assert.assertTrue(el5.getText().equals("ASO Conference"));

        //View Location Details
        MobileElement el6 = driver.findElementByXPath("//android.widget.FrameLayout[@content-desc=\"Sitios de Interés\"]/android.widget.ImageView");
        el6.click();

        List<AndroidElement> el7 = driver.findElementsById("com.uharris.wedding:id/siteTitle");
        Assert.assertTrue(el7.get(0)!=null);

        Assert.assertTrue(el7.get(1)!=null);


        //Comments
        MobileElement el10 = driver.findElementById("com.uharris.wedding:id/navigation_wishes");
        el10.click();

        MobileElement el11 = driver.findElementById("com.uharris.wedding:id/action_create_wish");
        Assert.assertTrue(el11!=null);
        el11.click();

        MobileElement el12 = driver.findElementById("com.uharris.wedding:id/wishEditText");
        Assert.assertTrue(el12!=null);
        el12.sendKeys("Comentario de prueba");

        MobileElement el13 = driver.findElementById("com.uharris.wedding:id/sendButton");
        Assert.assertTrue(el13!=null);
        el13.click();
        //Finish Test
        driver.close();
    }
}
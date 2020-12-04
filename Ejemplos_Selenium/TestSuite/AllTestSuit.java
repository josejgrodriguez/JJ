package TestSuite;

import org.junit.runners.Suite;
import org.junit.runner.RunWith;

@RunWith(Suite.class)
@Suite.SuiteClasses({
	AbstractClass.class,
	LoginPage.class
})

public class AllTestSuit {

}

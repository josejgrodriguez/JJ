package TestSuite;

import org.junit.BeforeClass;
import org.junit.Test;

public class LoginPage{

	@BeforeClass
	public static void setUpBeforeClass() throws Exception {
		System.out.println("Configuracion Segundo");
	}

	@Test
	public void test() {
		System.out.println("Prueba Segundo");
	}

}

package TestSuite;

import org.junit.BeforeClass;
import org.junit.Test;

public class AbstractClass {

	@BeforeClass
	public static void setUpBeforeClass() throws Exception {
		System.out.println("Configuracion Primero");
	}

	@Test
	public void test() {
		System.out.println("Prueba Primero");
	}

}

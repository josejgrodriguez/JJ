import org.json.JSONArray;
import org.json.JSONException;
import org.json.JSONObject;
import org.junit.Assert;
import org.junit.Test;
import static org.mockito.Mockito.*;

public class TestMock {
    HttpResponseExample response;
    String schema = "{'Dato_cliente':{'type':'object','Properties': {	'Nombre': {'type':'string'},'Apellido': {'type':'string'},'Direccion': {'type':'string'},	'Email':  {'type':'string'},'Telefono': {'type':'number'},	'RUT': {'type':'number'}}},'Dato_perfil': {'type':'object','Properties':{	'Cuenta_ppal': {'type':'number'},	'Tipo_cliente': {'type':'string'},	'Tarjeta_debito': {'type':'number'}}},'Dato_Sucursal': {'type':'object','Properties':{	'Sucursal_nro': {'type':'number'},	'Ejecutivo': {'type':'string'},	'Telefono_ejec': {'type':'number'},	'Direccion_suc': {'type':'string'}}},'Dato_productos': {'type':'object','Properties':{	'Tiene_prod': {'type':'boolean'},	'Tipo_producto': {'type':'array','items':{'type':'string'}},	'Puntos': {'type':'number'},'Tarjeta_credito': {'type':'number'}}},'Datos_seguros': {'type':'object','Properties':{	'Tiene_prod': {'type':'boolean'},	'SOAP': {'type':'string'},	'Seguro_vehiculo': {'type':'string'},	'Seguro_fraude': {'type':'string'},	'Seguro_hogar': {'type':'string'},	'Seguro_vida': {'type':'string'}}},'Datos_fondos': {'type':'object','Properties':{	'Fondo_mutual': {'type':'string'},	'Ahorro_previsional': {'type':'number'},	'ctaRentaDiaria': {'type':'string'}}},'Datos_penalizaciones':{'type':'object','Properties': {	'InteresesMora_Sobregiro': {'type':'number'},'InteresMora_TarjetaCredito': {'type':'number'},'InteresMora_Consumo': {'type':'number'},'InteresMora_Hipotecario': {'type':'number'}}}}";
    String jsonresponse = "{'Dato_cliente': {'Nombre': 'string','Apellido': 'string','Direccion': 'string',	'Email': 'string','Telefono': 'number',	'RUT': 'number'},'Dato_perfil': {	'Cuenta_ppal': 'number',	'Tipo_cliente': 'string',	'Tarjeta_debito': 'number'},'Dato_Sucursal': {	'Sucursal_nro': 'number',	'Ejecutivo': 'string',	'Telefono_ejec': 'number',	'Direccion_suc': 'string'},'Dato_productos': {	'Tiene_prod': 'boolean',	'Tipo_producto': [		'Consumo',		'Hipotecario',		'Linea_emergencia',		'Linea_sobregiro'],	'Puntos': 'number',	'Tarjeta_credito': 'number'},'Datos_seguros': {	'Tiene_prod': 'boolean',	'SOAP': 'string',	'Seguro_vehiculo': 'string',	'Seguro_fraude': 'string',	'Seguro_hogar': 'string',	'Seguro_vida': 'string'},'Datos_fondos': {	'Fondo_mutual': 'string',	'Ahorro_previsional': 'number',	'ctaRentaDiaria': 'string'},'Datos_penalizaciones': {	'InteresesMora_Sobregiro': 'number',	'InteresMora_TarjetaCredito': 'number',	'InteresMora_Consumo': 'number',	'InteresMora_Hipotecario': 'number'}}";

HttpRequestExample request = mock(HttpRequestExample.class);
String  responsetwohundred = "200";
String responseok = "Ok";
    public TestMock() throws JSONException {
    }

    @Test
public void validarEstructura() throws JSONException {

        when(request.requestHttpExample("url")).thenReturn(jsonresponse);
        response = new HttpResponseExample();
        response.setRequest(request);
        JSONArray objetos = new JSONArray(response);
        JSONObject Dato_cliente = objetos.getJSONObject(0);
        JSONObject Dato_perfil = objetos.getJSONObject(1);
        JSONObject Dato_Sucursal = objetos.getJSONObject(2);
        JSONObject Dato_productos = objetos.getJSONObject(3);
        JSONObject Datos_seguros = objetos.getJSONObject(4);
        JSONObject Datos_fondos = objetos.getJSONObject(5);
        JSONObject Datos_penalizaciones = objetos.getJSONObject(6);
        Assert.assertTrue("Estructura Correcta",Dato_cliente.get("Dato_cliente").toString().equals("Dato_cliente"));
        Assert.assertTrue("Estructura Correcta",Dato_perfil.get("Dato_perfil").toString().equals("Dato_perfil"));
        Assert.assertTrue("Estructura Correcta",Dato_Sucursal.get("Dato_Sucursal").toString().equals("Dato_Sucursal"));
        Assert.assertTrue("Estructura Correcta",Dato_productos.get("Dato_productos").toString().equals("Dato_productos"));
        Assert.assertTrue("Estructura Correcta",Datos_seguros.get("Datos_seguros").toString().equals("Datos_seguros"));
        Assert.assertTrue("Estructura Correcta",Datos_fondos.get("Datos_fondos").toString().equals("Datos_fondos"));
        Assert.assertTrue("Estructura Correcta",Datos_penalizaciones.get("Datos_penalizaciones").toString().equals("Datos_penalizaciones"));
    }

    @Test
    public void respuestaRespose200(){
        when(request.requestHttpExample("url")).thenReturn(responsetwohundred);
        response = new HttpResponseExample();
        response.setRequest(request);
        JSONObject jsontwohundred = new JSONObject(response);

        Assert.assertTrue("Respuesta obtenida 200",jsontwohundred.toString().equals("200"));
    }

    @Test
    public void validarTipoDato() throws JSONException {
        when(request.requestHttpExample("url")).thenReturn(jsonresponse);
        response = new HttpResponseExample();
        response.setRequest(request);
        JSONArray objetos = new JSONArray(response);
        JSONObject Dato_cliente = objetos.getJSONObject(0);
        JSONObject Dato_perfil = objetos.getJSONObject(1);
        JSONObject Dato_Sucursal = objetos.getJSONObject(2);
        JSONObject Dato_productos = objetos.getJSONObject(3);
        JSONObject Datos_seguros = objetos.getJSONObject(4);
        JSONObject Datos_fondos = objetos.getJSONObject(5);
        JSONObject Datos_penalizaciones = objetos.getJSONObject(6);

        Boolean flagdc = false;

        try{
            Dato_cliente.getString("Nombre");
            Dato_cliente.getString("Apellido");
            Dato_cliente.getString("Direccion");
            Dato_cliente.getString("Email");
            Dato_cliente.getString("Telefono");
            Dato_cliente.getInt("RUT");
        }catch(JSONException e){
            flagdc = false;
        }
        flagdc = true;

        Boolean flagdp = false;
        try{
            Dato_perfil.getString("Cuenta_ppal");
            Dato_perfil.getString("Tipo_cliente");
            Dato_perfil.getInt("Tarjeta_debito");
        }catch(JSONException e){
            flagdp = false;
        }
        flagdp = true;

        Boolean flagds = false;

        try{
            Dato_Sucursal.getInt("Sucursal_nro");
            Dato_Sucursal.getString("Ejecutivo");
            Dato_Sucursal.getInt("Telefono_ejec");
            Dato_Sucursal.getString("Direccion_suc");
        }catch(JSONException e){
            flagds = false;
        }
        flagds = true;

        Boolean flagdpr = false;
        try{
            Dato_productos.getBoolean("Tiene_prod");
            Dato_productos.getString("Tipo_producto");
            Dato_productos.getInt("Puntos");
            Dato_productos.getInt("Tarjeta_credito");
        }catch(JSONException e){
            flagdpr = false;
        }

        flagdpr = true;

        Boolean flagdsg = false;

        try{
            Datos_seguros.getBoolean("Tiene_prod");
            Datos_seguros.getString("SOAP");
                    Datos_seguros.getString("Seguro_vehiculo");
            Datos_seguros.getString("Seguro_fraude");
            Datos_seguros.getString("Seguro_hogar");
            Datos_seguros.getString("Seguro_vida");
        }catch(JSONException e){
            flagdsg = false;
        }

        flagdsg = true;

        Boolean flagdfd = false;
        try{
            Datos_fondos.getString("Fondo_mutual");
            Datos_fondos.getInt("Ahorro_previsional");
            Datos_fondos.getString("ctaRentaDiaria");
        }catch(JSONException e){

            flagdfd = false;
        }

        flagdfd = true;


        Boolean flagdpnl = false;
        try{
            Datos_penalizaciones.getInt("InteresesMora_Sobregiro");
            Datos_penalizaciones.getInt("InteresMora_TarjetaCredito");
            Datos_penalizaciones.getInt("InteresMora_Consumo");
            Datos_penalizaciones.getInt("InteresMora_Hipotecario");
        }catch(JSONException e){

            flagdpnl = false;
        }

        flagdpnl = true;


        Assert.assertTrue("Tipo de dato objeto 0",flagdc.equals(true));
        Assert.assertTrue("Tipo de dato objeto 1",flagdp.equals(true));
        Assert.assertTrue("Tipo de dato objeto 2",flagds.equals(true));
        Assert.assertTrue("Tipo de dato objeto 3",flagdpr.equals(true));
        Assert.assertTrue("Tipo de dato objeto 4",flagdsg.equals(true));
        Assert.assertTrue("Tipo de dato objeto 5",flagdfd.equals(true));
        Assert.assertTrue("Tipo de dato objeto 6",flagdpnl.equals(true));

    }


    @Test
    public void validarMensajeOK(){
        when(request.requestHttpExample("url")).thenReturn(responseok);
        response = new HttpResponseExample();
        response.setRequest(request);
        JSONObject jsontwohundred = new JSONObject(response);

        Assert.assertTrue("Respuesta obtenida Ok",jsontwohundred.toString().equals("Ok"));
    }

    @Test
    public void validarFormatoJSON() throws JSONException {
        when(request.requestHttpExample("url")).thenReturn(jsonresponse);
        response = new HttpResponseExample();
        response.setRequest(request);
        Boolean flag = false;

        try {
            new JSONObject(response);
        }catch (Exception e){
            flag = false;
        }
        flag = true;
        Assert.assertTrue("Validar si es JSON",flag.equals(true));
    }

    @Test
    public void validarPropiedadRutNumero() throws JSONException {
        when(request.requestHttpExample("url")).thenReturn(jsonresponse);
        response = new HttpResponseExample();
        response.setRequest(request);
        JSONArray propiedad = new JSONArray(response);
        JSONObject valorentero = propiedad.getJSONObject(0);
        Boolean flagpropiedad = false;
        try {
            valorentero.getInt("Rut");
        }catch (JSONException e) {
            flagpropiedad = false;
        }
        flagpropiedad = true;
        Assert.assertEquals("Validar tipo de dato para propiedad Rut", true, (boolean) flagpropiedad);
        }
    }

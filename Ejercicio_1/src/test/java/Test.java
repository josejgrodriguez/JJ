class HttpResponseExample {
    HttpRequestExample request;

    public HttpRequestExample getRequest(){
        return request;
    }
    public void setRequest(HttpRequestExample request){

        this.request = request;
    }



    public String responseHttpRequest(){

        return request.requestHttpExample("url");
    }

}

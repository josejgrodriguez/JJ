import 'axios';
import axios, { AxiosInstance } from 'axios';
import { error } from 'node:console';
import { FlightCriteria } from '../interfaces/FlightCriteria';
import { QuoteResponse } from '../interfaces/QuoteResponse';



export class FlightApiClient{
    private client:AxiosInstance;

    constructor(baseUrl:string){
        this.client = axios.create({
            url:baseUrl,
            timeout:5000,
            headers:{'Content-Type':'application/json'}
        });
    }

    async getQuote(criteria : FlightCriteria) : Promise<QuoteResponse>{
        try{
            const response = await this.client.post<QuoteResponse>('/v1/quotes',criteria)
            return response.data;
        }catch(error){
            throw new Error(`${error}`);
        }
    }
}
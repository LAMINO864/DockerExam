import Axios from "axios";
const axios = Axios.create({});

// L'url devrait etre configurable et pas hardcodées
class IncrementApi {
    getNumber(){
        return axios.get("http://localhost:5000/compteur");
    }

    incr(){
        return axios.post("http://localhost:5000/increment");
    }

    decr(){
        return axios.post("http://localhost:5000/decrement");
    }
}

export default new IncrementApi();
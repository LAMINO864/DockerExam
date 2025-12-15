import IncrementApi from "@/api/IncrementApi";

class IncrementService {
    getNumber(){
        return IncrementApi.getNumber();
    }

    incr(){
        return IncrementApi.incr();
    }

    decr(){
        return IncrementApi.decr();
    }
}

export default new IncrementService();
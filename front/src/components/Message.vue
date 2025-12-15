<template>
  <div>
      Le numéro : {{ num }}
      <br>
      <form @submit.prevent="incr">
        <input type="submit" value="Incrémente"/>
      </form>
      <br>
      <form @submit.prevent="decr">
        <input type="submit" value="Décrémente"/>
      </form>
  </div>
</template>

<script>

import IncrementService from '@/services/IncrementService';

export default {
  name: 'MessageTest',

  data(){
    return{
      num: 0
    }
  },

  methods: {
    incr(){
      IncrementService.incr().then((response) => {
        this.num = response.data.valeur
      }).catch((error) => {
        console.log(error)
      }).finally(() => {
        console.log("fin")
      });
    },
    decr(){
      IncrementService.decr().then((response) => {
        this.num = response.data.valeur
      }).catch((error) => {
        console.log(error)
      }).finally(() => {
        console.log("fin")
      })
    }
  },

  mounted(){
    IncrementService.getNumber().then((response) => {
      this.num = response.data.valeur
    }).catch((error) => {
      console.log(error);
    }).finally(() => {
      console.log("fin");
    });
  }
}
</script>

<!-- Add "scoped" attribute to limit CSS to this component only -->
<style scoped>
h3 {
  margin: 40px 0 0;
}
ul {
  list-style-type: none;
  padding: 0;
}
li {
  display: inline-block;
  margin: 0 10px;
}
a {
  color: #42b983;
}
</style>

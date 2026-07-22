<template>
  <div class="vf">
    <div class="header">
    <h1>Buenos Aires Cafe Cards</h1>
    </div>
    <div class="cafe-list">
    <HelloWorld
    cafe-name="Café Martínez"
    barrio="Palermo"
    address="Av. Santa Fe 1234"
    :tags="['wifi', 'quiet', 'good coffee']"/>
    <HelloWorld
    cafe-name="Poloko"
    barrio="Belgrano"
    address="Av. Libertador 4499"
    :img-id="36"
    :tags="['outdoor', 'quiet', 'hot chocolate']"/>
    <HelloWorld
    cafe-name="Mendoza Cafe"
    barrio="Villa Urquiza"
    address="Moldes 2323"
    :img-id="37"
    :tags="['outdoor', 'loud', 'dogs']"/>
  </div>
</div>
</template>

<script lang="ts" setup>
  import HelloWorld from '@/components/HelloWorld.vue'
</script>


<style>
.vf{
  padding-left: 5vw;
  padding-right: 5vw;
}
.header{
  text-align: center;
  font-size: x-large;
  font-family: 'Times New Roman', Times, serif;
}
.cafe-list {
  display: flex;
  gap: 16px;
  flex-wrap: wrap;
}
</style>

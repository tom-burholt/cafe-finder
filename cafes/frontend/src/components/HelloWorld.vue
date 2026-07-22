<template>
  <v-card :title="cafeName">
    <v-img :src="`https://picsum.photos/id/${imgId}/300/200`" />
    <v-card-text>
      <div class="mb-2">
        <v-icon>mdi-star</v-icon>
        <strong>{{ averageRating }}</strong>
      </div>
      <v-icon start>mdi-map-marker</v-icon>{{ barrio }}, {{ address }}
      
      <v-divider class="my-4" />

      <div class="mb-3">
        <div class="mb-1">Add your rating:</div>
        <v-rating hover half-increments @update:model-value="addRating" />
      </div>
      
      <v-divider class="my-4" />

      <div>
        <div class="mb-2">
          <v-btn
            rounded="pill"
            @click="showTags = !showTags"
            :prepend-icon="showTags ? 'mdi-chevron-up' : 'mdi-chevron-down'">
            Show tags
          </v-btn>
        </div>

        <div v-show="showTags">
          <v-chip v-for="(tag, index) in tags" :key="index" class="ma-1">
            {{ tag }}
          </v-chip>
        </div>
      </div>
    </v-card-text>
  </v-card>
</template>

<script>
export default {
  data() {
    return {
      showTags: false,
      ratings: [4.5, 5, 3.5, 4, 4.5, 5, 4, 3.5, 4.5, 5],
    };
  },
  props: {
    cafeName: {
      type: String,
      required: true,
    },
    barrio: {
      type: String,
      required: true,
    },
    address: {
      type: String,
      required: true,
    },
    imgId: {
      type: Number,
      default: 30,
    },
    tags: {
      type: Array,
      default: () => [],
    },
    showTagsSync: {
      type: Boolean,
      default: null,
    },
  },
  watch: {
    showTagsSync(newVal) {
      if (newVal !== null) {
        this.showTags = newVal;
      }
    },
  },
  computed: {
    tagCount() {
      return this.tags.length;
    },
    averageRating() {
      if (this.ratings.length === 0) return 0;
      const sum = this.ratings.reduce((acc, rating) => acc + rating, 0);
      return (sum / this.ratings.length).toFixed(1);
    },
  },
  methods: {
    addRating(rating) {
      this.ratings.push(rating);
    },
  },
};
</script>

<style>
.card-title{font-family: 'Times New Roman', Times, serif;}

</style>
/**
 * plugins/vuetify.ts
 *
 * Framework documentation: https://vuetifyjs.com`
 */

// Composables
import { createVuetify } from 'vuetify'
// Styles
import '@mdi/font/css/materialdesignicons.css'
import 'vuetify/styles'

// https://vuetifyjs.com/en/introduction/why-vuetify/#feature-guides
export default createVuetify({
  theme: {
    defaultTheme: 'cafeTheme',
    themes: {
      cafeTheme: {
        dark: false,
        colors: {
          background: '#fdf6ec',
          surface: '#fffaf0',
          primary: '#8b5e34',
        },
        
      },
    },
  },
})

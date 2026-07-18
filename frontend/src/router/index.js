import { createRouter, createWebHistory } from 'vue-router'

import Products from '../views/Products.vue'


const router = createRouter({

    history: createWebHistory(),

    routes: [
        {
            path: '/',
            name: 'products',
            component: Products
        }
    ]

})


export default router
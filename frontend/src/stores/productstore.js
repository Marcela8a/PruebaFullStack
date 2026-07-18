import { defineStore } from 'pinia'
import api from '../services/api'


export const useProductStore = defineStore('products', {

    state: () => ({
        products: [],
        loading: false,
        error: null
    }),


    actions: {

        async getProducts(search = ''){

    try{

        this.loading = true

        const response = await api.get('/products/', {

            params: {

                search: search

            }

        })

        this.products = response.data

    }catch(error){

        console.log(error)

        this.error = "Error cargando productos"

    }finally{

        this.loading = false

    }

},
async deleteProduct(id){

    await api.delete(`/products/${id}`)

    await this.getProducts()

},


async changeStatus(id){

    await api.patch(`/products/${id}/status`)

    await this.getProducts()

},


async getHistory(id){

    const response = await api.get(`/products/${id}/history`)

    return response.data

},
async createProduct(product){

    await api.post('/products/', product)

    await this.getProducts()

},
async updateProduct(id, product){

    await api.put(`/products/${id}`, product)

    await this.getProducts()

},

    }

})
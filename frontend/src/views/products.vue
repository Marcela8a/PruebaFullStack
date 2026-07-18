<template>

<div class="container">

    <h1 class="title">
        📦 Gestión de Productos
    </h1>

    <div class="content">

        <div class="left-panel">

            <ProductForm
                :product="selectedProduct"
                @save="saveProduct"
                @cancel="selectedProduct = null"
            />

        </div>

        <div class="right-panel">

            <div class="search-box">

                <input
                    type="text"
                    v-model="search"
                    @input="searchProducts"
                    placeholder="🔍 Buscar producto..."
                >

            </div>

            <p
                v-if="store.loading"
                class="loading"
            >
                Cargando...
            </p>

            <p
                v-if="store.error"
                class="error"
            >
                {{ store.error }}
            </p>

            <ProductTable
                v-if="!store.loading"
                :products="paginatedProducts"
                @edit="editProduct"
                @delete="deleteProduct"
                @status="changeStatus"
                @history="showHistory"
            />

            <div
                class="pagination"
                v-if="totalPages > 1"
            >

                <button
                    @click="currentPage--"
                    :disabled="currentPage === 1"
                >
                    ← Anterior
                </button>

                <span>

                    Página {{ currentPage }} de {{ totalPages }}

                </span>

                <button
                    @click="currentPage++"
                    :disabled="currentPage === totalPages"
                >
                    Siguiente →
                </button>

            </div>

        </div>

    </div>
<div
    class="history-card"
    v-if="history.length"
>

    <div class="history-header">

        <h2>
            📜 Historial del producto
        </h2>

        <span>
            {{ history.length }} registros
        </span>

    </div>


    <table class="history-table">

        <thead>

            <tr>

                <th>Fecha</th>
                <th>Acción</th>
                <th>Descripción</th>

            </tr>

        </thead>


        <tbody>

            <tr
                v-for="item in history"
                :key="item.id"
            >

                <td>
                    {{ new Date(item.created_at).toLocaleString() }}
                </td>


                <td>

                    <span
                        class="action-badge"
                        :class="item.action.toLowerCase()"
                    >
                        {{ item.action }}
                    </span>

                </td>


                <td>
                    {{ item.description }}
                </td>


            </tr>

        </tbody>


    </table>


</div>

</div>

</template>

<script setup>

import { onMounted, ref, computed } from 'vue'

import ProductTable from '../components/ProductTable.vue'
import ProductForm from '../components/ProductForm.vue'

import { useProductStore } from '../stores/productStore'

const store = useProductStore()

const selectedProduct = ref(null)

const history = ref([])

const search = ref('')

const currentPage = ref(1)

const itemsPerPage = 5

onMounted(() => {

    searchProducts()

})

async function searchProducts(){

    currentPage.value = 1

    await store.getProducts(search.value)

}

async function saveProduct(product){

    if(selectedProduct.value){

        await store.updateProduct(
            selectedProduct.value.id,
            product
        )

        selectedProduct.value = null

    }else{

        await store.createProduct(product)

    }

    await searchProducts()

}

function editProduct(product){

    selectedProduct.value = product

}

async function deleteProduct(id){

    if(confirm("¿Desea eliminar este producto?")){

        await store.deleteProduct(id)

        await searchProducts()

    }

}

async function changeStatus(id){

    await store.changeStatus(id)

    await searchProducts()

}

async function showHistory(id){

    history.value = await store.getHistory(id)

}

const totalPages = computed(() => {

    return Math.max(
        1,
        Math.ceil(store.products.length / itemsPerPage)
    )

})

const paginatedProducts = computed(() => {

    const start = (currentPage.value - 1) * itemsPerPage

    return store.products.slice(
        start,
        start + itemsPerPage
    )

})

</script>

<style scoped>

.container{

    max-width:1400px;
    margin:auto;
    padding:30px;
    background:#f4f6f9;
    min-height:100vh;

}

.title{

    text-align:center;
    margin-bottom:30px;
    color:#1f2937;
    font-size:34px;

}

.content{

    display:flex;
    gap:30px;
    align-items:flex-start;

}

.left-panel{

    width:340px;
    flex-shrink:0;

}

.right-panel{

    flex:1;
    background:white;
    padding:20px;
    border-radius:10px;
    box-shadow:0 3px 10px rgba(0,0,0,.1);

}

.search-box{

    margin-bottom:18px;

}

.search-box input{

    width:90%;
    padding:12px;
    border-radius:8px;
    border:1px solid #ccc;
    font-size:15px;

}

.loading{

    color:#2563eb;
    font-weight:bold;

}

.error{

    color:red;

}

.pagination{

    margin-top:20px;
    display:flex;
    justify-content:center;
    align-items:center;
    gap:20px;

}

.pagination button{

    padding:10px 18px;
    background:#2563eb;
    color:white;
    border:none;
    border-radius:6px;
    cursor:pointer;

}

.pagination button:disabled{

    background:#bdbdbd;
    cursor:not-allowed;

}

.history-card{

    margin-top:35px;
    background:white;
    padding:20px;
    border-radius:10px;
    box-shadow:0 3px 10px rgba(0,0,0,.1);

}

table{

    width:100%;
    border-collapse:collapse;

}

th{

    background:#2563eb;
    color:white;
    padding:12px;

}

td{

    padding:10px;
    border-bottom:1px solid #ddd;

}

tr:hover{

    background:#f7f7f7;

}

@media(max-width:900px){

    .content{

        flex-direction:column;

    }

    .left-panel{

        width:100%;

    }

}

.history-card{

    margin-top:35px;
    background:white;
    padding:25px;
    border-radius:12px;
    box-shadow:0 4px 15px rgba(0,0,0,.08);

}


.history-header{

    display:flex;
    justify-content:space-between;
    align-items:center;
    margin-bottom:20px;

}


.history-header h2{

    margin:0;
    color:#1f2937;

}


.history-header span{

    background:#e0e7ff;
    color:#3730a3;
    padding:6px 12px;
    border-radius:20px;
    font-size:14px;

}


.history-table{

    width:100%;
    border-collapse:collapse;

}


.history-table th{

    background:#374151;
    color:white;
    padding:12px;

}


.history-table td{

    padding:12px;
    border-bottom:1px solid #eee;

}


.history-table tr:hover{

    background:#f9fafb;

}


.action-badge{

    padding:6px 12px;
    border-radius:20px;
    font-size:12px;
    font-weight:bold;

}


.create{

    background:#dcfce7;
    color:#166534;

}


.update{

    background:#dbeafe;
    color:#1e40af;

}


.delete{

    background:#fee2e2;
    color:#991b1b;

}


.status_change{

    background:#fef3c7;
    color:#92400e;

}
</style>
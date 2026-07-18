<template>

    <div class="product-form">

        <h2>
            {{ isEditing ? 'Editar Producto' : 'Nuevo Producto' }}
        </h2>

        <form @submit.prevent="saveProduct">

            <div>

                <label>Nombre</label>

                <input
                    type="text"
                    v-model="form.nombre"
                    maxlength="100"
                    required
                >

            </div>

            <div>

                <label>Descripción</label>

                <textarea
                    v-model="form.descripcion"
                ></textarea>

            </div>

            <div>

                <label>Precio</label>

                <input
                    type="number"
                    v-model="form.precio"
                    min="1"
                    required
                >

            </div>

            <div>

                <label>Stock</label>

                <input
                    type="number"
                    v-model="form.stock"
                    min="0"
                    required
                >

            </div>

            <div class="buttons">

                <button type="submit">
                    {{ isEditing ? 'Actualizar' : 'Guardar' }}
                </button>

                <button
                    v-if="isEditing"
                    type="button"
                    @click="cancelEdit"
                >
                    Cancelar
                </button>

            </div>

        </form>

    </div>

</template>

<script setup>

import { reactive, computed, watch } from 'vue'

const props = defineProps({

    product: {
        type: Object,
        default: null
    }

})

const emit = defineEmits([
    'save',
    'cancel'
])

const form = reactive({

    nombre: '',
    descripcion: '',
    precio: 0,
    stock: 0

})

const isEditing = computed(() => props.product !== null)

watch(

    () => props.product,

    (newProduct) => {

        if(newProduct){

            form.nombre = newProduct.nombre
            form.descripcion = newProduct.descripcion
            form.precio = newProduct.precio
            form.stock = newProduct.stock

        }else{

            clearForm()

        }

    },

    { immediate: true }

)

function clearForm(){

    form.nombre = ''
    form.descripcion = ''
    form.precio = 0
    form.stock = 0

}

function saveProduct(){

    emit('save', {
        ...form
    })

    clearForm()

}

function cancelEdit(){

    clearForm()

    emit('cancel')

}

</script>

<style scoped>

.product-form{

    margin-bottom:20px;
    padding:20px;
    border:1px solid #ddd;
    border-radius:8px;

}

.product-form div{

    margin-bottom:15px;

}

label{

    display:block;
    margin-bottom:5px;
    font-weight:bold;

}

input,
textarea{

    width:100%;
    padding:8px;
    box-sizing:border-box;
    border:1px solid #ccc;
    border-radius:4px;

}

textarea{

    resize:vertical;
    min-height:80px;

}

.buttons{

    display:flex;
    gap:10px;
    margin-top:20px;

}

button{

    padding:10px 18px;
    cursor:pointer;
    border:none;
    border-radius:5px;

}

button:first-child{

    background:#2563eb;
    color:white;

}

button:last-child{

    background:#6b7280;
    color:white;

}

button:hover{

    opacity:.9;

}

</style>
<template>

<div class="table-container">

    <table>

        <thead>

            <tr>

                <th>Producto</th>
                <th>Descripción</th>
                <th>Precio</th>
                <th>Stock</th>
                <th>Estado</th>
                <th>Acciones</th>

            </tr>

        </thead>


        <tbody>

            <tr
                v-for="product in products"
                :key="product.id"
            >

                <td class="name">
                    {{ product.nombre }}
                </td>


                <td>
                    {{ product.descripcion || 'Sin descripción' }}
                </td>


                <td>
                    $ {{ product.precio }}
                </td>


                <td>
                    {{ product.stock }}
                </td>


                <td>

                    <span
                        :class="product.estado ? 'active' : 'inactive'"
                    >

                        {{ product.estado ? 'Activo' : 'Inactivo' }}

                    </span>

                </td>


                <td>

                    <div class="actions">

                        <button
                            class="edit"
                            @click="$emit('edit', product)"
                        >
                            ✏ Editar
                        </button>


                        <button
                            class="delete"
                            @click="$emit('delete', product.id)"
                        >
                            🗑 Eliminar
                        </button>


                        <button
                            class="status"
                            @click="$emit('status', product.id)"
                        >
                            🔄 Estado
                        </button>


                        <button
                            class="history"
                            @click="$emit('history', product.id)"
                        >
                            📜 Historial
                        </button>

                    </div>

                </td>


            </tr>


        </tbody>


    </table>


</div>

</template>


<script setup>

defineProps({

    products:{
        type:Array,
        default:()=>[]
    }

})


defineEmits([

    'edit',
    'delete',
    'status',
    'history'

])

</script>


<style scoped>


.table-container{

    overflow-x:auto;

}


table{

    width:100%;
    border-collapse:collapse;

}


thead{

    background:#1f2937;
    color:white;

}


th{

    padding:14px;
    text-align:left;

}


td{

    padding:12px;
    border-bottom:1px solid #e5e7eb;

}


tbody tr:hover{

    background:#f9fafb;

}


.name{

    font-weight:bold;
    color:#111827;

}


.active,
.inactive{

    padding:6px 12px;
    border-radius:20px;
    font-size:13px;
    font-weight:bold;

}


.active{

    background:#dcfce7;
    color:#166534;

}


.inactive{

    background:#fee2e2;
    color:#991b1b;

}


.actions{

    display:flex;
    gap:8px;
    flex-wrap:wrap;

}


button{

    border:none;
    padding:7px 12px;
    border-radius:6px;
    cursor:pointer;
    color:white;
    font-size:13px;

}


.edit{

    background:#2563eb;

}


.delete{

    background:#dc2626;

}


.status{

    background:#d97706;

}


.history{

    background:#7c3aed;

}


button:hover{

    opacity:.85;

}


</style>
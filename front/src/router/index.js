import { createRouter, createWebHistory } from "vue-router";
import Hello from "@/view/HelloWorld.vue";

const routes = [
    {
        path: '/Hello',
        name: 'Hello',
        component:Hello
    }
]

const router = createRouter({
    history: createWebHistory(process.env.BASE_URL),
    routes
});

export default router
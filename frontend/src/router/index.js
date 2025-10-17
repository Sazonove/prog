import { createRouter, createWebHistory } from 'vue-router'
import Home from '../pages/Home.vue';
import Login from '../pages/Login.vue';
import Register from '../pages/Register.vue';
import LessonView from '../pages/LessonView.vue';
import Quiz from '../pages/Quiz.vue';
import Profile from '../pages/Profile.vue';

const routes = [
    { path: '/', component: Home, name: 'Home', meta: { requiresAuth: true } },
    { path: '/login', component: Login, name: 'Login' },
    { path: '/register', component: Register, name: 'Register' },
    { path: '/lesson/:id', component: LessonView, name: 'Lesson' },
    { path: '/quiz', component: Quiz, name: 'Quiz' },
    { path: '/profile', component: Profile, name: 'Profile' }
];

export const router = createRouter({
    history: createWebHistory(),
    routes
});

router.beforeEach((to, from, next) => {
    const isLoggedIn = !!localStorage.getItem('user_id');
    if (to.meta.requiresAuth && !isLoggedIn) {
        next({ name: 'Login' });
    } else if ((to.name === 'Login' || to.name === 'Register') && isLoggedIn) {
        next({ name: 'Home' });
    } else {
        next();
    }
});
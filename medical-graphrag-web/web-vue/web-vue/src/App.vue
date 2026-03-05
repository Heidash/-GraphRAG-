<!-- MD5: b51a2873f66b80a4910cc4fd3e5796e7 -->
<script setup lang="ts">
// 空的 setup 块
</script>

<!--
COPYRIGHT © 2025 羊羊小栈(GJQ)
Developer: 羊羊小栈 / Date: 2025-10-10 15:27:03

原创系统 - 禁止二次销售！系统视频文档禁止二次发布！
Violators must stop infringement immediately and compensate according to
【羊羊小栈系统版权声明及保护条款】，并承担法律责任。
-->

<template>
  <router-view v-slot="{ Component, route }">
    <transition name="page" mode="out-in">
      <component :is="Component" :key="route.path" />
    </transition>
  </router-view>
</template>

<style>
#app {
  width: 100%;
  height: 100vh;
  overflow: hidden;
}

/* 全局页面切换动画 */
.page-enter-active,
.page-leave-active {
  transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
}

.page-enter-from {
  opacity: 0;
  transform: translateX(20px);
}

.page-leave-to {
  opacity: 0;
  transform: translateX(-20px);
}

/* 为登录注册页面特别的动画 */
.page-enter-active {
  transition-delay: 0.05s;
}
</style>

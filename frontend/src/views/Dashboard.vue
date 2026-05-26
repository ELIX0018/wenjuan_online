<template>
  <div>
    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px;">
      <h2>我的问卷</h2>
      <router-link to="/questionnaire/create" class="btn btn-primary">创建问卷</router-link>
    </div>

    <div v-if="loading" style="text-align: center; padding: 40px;">加载中...</div>

    <div v-else-if="questionnaires.length === 0" class="card" style="text-align: center;">
      <p style="color: #909399;">暂无问卷，点击右上角创建</p>
    </div>

    <div v-else>
      <div v-for="q in questionnaires" :key="q.id" class="card questionnaire-card">
        <div class="card-main">
          <div class="card-info">
            <h3 style="margin-bottom: 6px;">{{ q.title }}</h3>
            <div style="font-size: 13px; color: #909399;">
              <span class="badge" :class="q.status === 'active' ? 'badge-active' : 'badge-stopped'">
                {{ q.status === 'active' ? '收集中' : '已停止' }}
              </span>
              <span class="response-count">
                收到 <strong>{{ q.response_count }}</strong> 份回复
              </span>
              <span style="margin-left: 12px;">创建于 {{ formatDate(q.created_at) }}</span>
              <span v-if="q.deadline" style="margin-left: 12px;">截止 {{ formatDate(q.deadline) }}</span>
            </div>
          </div>
          <div class="card-actions">
            <router-link :to="`/questionnaire/${q.id}`" class="btn btn-primary">查看详情</router-link>
            <button v-if="q.status === 'active'" class="btn btn-warning" @click="handleStop(q.id)">停止</button>
            <button v-else class="btn btn-success" @click="handleActivate(q.id)">启用</button>
            <button class="btn btn-danger" @click="handleDelete(q.id)">删除</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { listQuestionnaires, stopQuestionnaire, activateQuestionnaire, deleteQuestionnaire } from '../api/questionnaire'

const questionnaires = ref([])
const loading = ref(true)

async function fetchList() {
  loading.value = true
  const res = await listQuestionnaires()
  questionnaires.value = res.data
  loading.value = false
}

async function handleStop(id) {
  await stopQuestionnaire(id)
  await fetchList()
}

async function handleActivate(id) {
  await activateQuestionnaire(id)
  await fetchList()
}

async function handleDelete(id) {
  if (!confirm('确定要删除这份问卷吗？所有数据将被清除。')) return
  await deleteQuestionnaire(id)
  await fetchList()
}

function formatDate(dateStr) {
  if (!dateStr) return ''
  return new Date(dateStr).toLocaleString('zh-CN', { year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' })
}

onMounted(fetchList)
</script>

<style scoped>
.questionnaire-card {
  padding: 16px 20px;
}
.card-main {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.card-info {
  flex: 1;
  min-width: 0;
}
.card-actions {
  display: flex;
  gap: 8px;
  flex-shrink: 0;
  margin-left: 16px;
}
.response-count {
  margin-left: 12px;
  color: #409eff;
}
.response-count strong {
  font-size: 15px;
}
</style>

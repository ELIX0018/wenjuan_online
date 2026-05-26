<template>
  <div>
    <div v-if="loading" style="text-align: center; padding: 40px;">加载中...</div>

    <template v-else-if="questionnaire">
      <div class="card">
        <div style="display: flex; justify-content: space-between; align-items: flex-start;">
          <div>
            <h2>{{ questionnaire.title }}</h2>
            <p v-if="questionnaire.description" style="color: #606266; margin-top: 6px;">{{ questionnaire.description }}</p>
          </div>
          <span class="badge" :class="questionnaire.status === 'active' ? 'badge-active' : 'badge-stopped'">
            {{ questionnaire.status === 'active' ? '收集中' : '已停止' }}
          </span>
        </div>

        <div style="margin-top: 16px;">
          <strong style="font-size: 13px; color: #606266;">分享链接：</strong>
          <code style="background: #f5f7fa; padding: 4px 8px; border-radius: 4px; font-size: 13px;">
            {{ shareLink }}
          </code>
          <button class="btn btn-primary" style="margin-left: 8px; padding: 4px 10px; font-size: 12px;" @click="copyLink">
            复制
          </button>
        </div>

        <div v-if="questionnaire.deadline" style="margin-top: 8px; font-size: 13px; color: #909399;">
          截止日期：{{ formatDate(questionnaire.deadline) }}
        </div>
      </div>

      <div class="card">
        <div class="stats-box">
          <div class="stat-item">
            <div class="number">{{ stats.total }}</div>
            <div class="label">总回复数</div>
          </div>
          <div class="stat-item">
            <div class="number">{{ stats.today_count }}</div>
            <div class="label">今日回复</div>
          </div>
        </div>
      </div>

      <div class="card">
        <h3 style="margin-bottom: 12px;">回复列表</h3>
        <div v-if="stats.responses.length === 0" style="color: #909399; text-align: center; padding: 20px;">
          暂无回复
        </div>
        <table v-else>
          <thead>
            <tr>
              <th>#</th>
              <th>提交时间</th>
              <th>IP地址</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(r, i) in stats.responses" :key="r.id">
              <td>{{ i + 1 }}</td>
              <td>{{ formatDate(r.submitted_at) }}</td>
              <td>{{ r.ip_address || '-' }}</td>
              <td>
                <router-link :to="`/questionnaire/${questionnaire.id}/response/${r.id}`" class="btn btn-primary" style="padding: 3px 10px; font-size: 12px;">
                  查看详情
                </router-link>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </template>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { getQuestionnaire } from '../api/questionnaire'
import { getResponses } from '../api/response'

const route = useRoute()
const id = route.params.id
const loading = ref(true)
const questionnaire = ref(null)
const stats = ref({ total: 0, today_count: 0, responses: [] })

const shareLink = computed(() => {
  if (!questionnaire.value) return ''
  return `${window.location.origin}/fill/${questionnaire.value.share_code}`
})

function copyLink() {
  navigator.clipboard.writeText(shareLink.value)
  alert('链接已复制到剪贴板')
}

function formatDate(dateStr) {
  if (!dateStr) return ''
  return new Date(dateStr).toLocaleString('zh-CN', { year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' })
}

onMounted(async () => {
  try {
    const [qRes, rRes] = await Promise.all([
      getQuestionnaire(id),
      getResponses(id),
    ])
    questionnaire.value = qRes.data
    stats.value = rRes.data
  } finally {
    loading.value = false
  }
})
</script>

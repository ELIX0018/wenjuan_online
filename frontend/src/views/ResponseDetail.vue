<template>
  <div>
    <div v-if="loading" style="text-align: center; padding: 40px;">加载中...</div>

    <template v-else-if="response && questionnaire">
      <div style="margin-bottom: 16px;">
        <router-link :to="`/questionnaire/${questionnaireId}`" style="color: #409eff; font-size: 14px;">
          ← 返回问卷详情
        </router-link>
      </div>

      <div class="card">
        <h2>回复详情</h2>
        <p style="color: #909399; font-size: 13px; margin-top: 4px;">
          提交时间：{{ formatDate(response.submitted_at) }}
          <span v-if="response.ip_address" style="margin-left: 12px;">IP：{{ response.ip_address }}</span>
        </p>
      </div>

      <div class="card">
        <div v-for="q in questionnaire.questions" :key="q.id" class="answer-block">
          <div class="answer-question">
            <span class="q-num">Q{{ q.order + 1 }}</span>
            <span class="q-type">[{{ typeLabel(q.type) }}]</span>
            {{ q.title }}
            <span v-if="q.required" style="color: #f56c6c;">*</span>
          </div>
          <div class="answer-content">
            {{ getAnswerDisplay(q) }}
          </div>
        </div>
      </div>
    </template>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { getQuestionnaire } from '../api/questionnaire'
import { getResponseDetail } from '../api/response'

const route = useRoute()
const questionnaireId = route.params.id
const responseId = route.params.rid

const loading = ref(true)
const questionnaire = ref(null)
const response = ref(null)

function typeLabel(type) {
  const map = { single_choice: '单选', multi_choice: '多选', short_answer: '简答' }
  return map[type] || type
}

function getAnswerDisplay(question) {
  const answer = response.value.answers.find(a => a.question_id === question.id)
  if (!answer) return '（未作答）'

  if (question.type === 'short_answer') {
    return answer.content
  }

  const optionIds = answer.content.split(',')
  const selectedOptions = question.options
    .filter(opt => optionIds.includes(String(opt.id)))
    .map(opt => opt.content)

  return selectedOptions.length > 0 ? selectedOptions.join('、') : answer.content
}

function formatDate(dateStr) {
  if (!dateStr) return ''
  return new Date(dateStr).toLocaleString('zh-CN', { year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', second: '2-digit' })
}

onMounted(async () => {
  try {
    const [qRes, rRes] = await Promise.all([
      getQuestionnaire(questionnaireId),
      getResponseDetail(questionnaireId, responseId),
    ])
    questionnaire.value = qRes.data
    response.value = rRes.data
  } finally {
    loading.value = false
  }
})
</script>

<style scoped>
.answer-block {
  margin-bottom: 20px;
  padding-bottom: 16px;
  border-bottom: 1px solid #ebeef5;
}
.answer-block:last-child {
  border-bottom: none;
  margin-bottom: 0;
  padding-bottom: 0;
}
.answer-question {
  font-size: 14px;
  font-weight: 500;
  margin-bottom: 8px;
}
.q-num {
  color: #409eff;
  font-weight: 700;
  margin-right: 4px;
}
.q-type {
  color: #909399;
  font-size: 12px;
  margin-right: 4px;
}
.answer-content {
  padding-left: 24px;
  color: #333;
  font-size: 14px;
  background: #f9f9f9;
  padding: 10px 16px;
  border-radius: 4px;
}
</style>

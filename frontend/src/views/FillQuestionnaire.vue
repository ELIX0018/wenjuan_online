<template>
  <div>
    <div v-if="loading" style="text-align: center; padding: 60px;">加载中...</div>

    <div v-else-if="errorMsg" class="card" style="text-align: center;">
      <p style="color: #f56c6c; font-size: 16px;">{{ errorMsg }}</p>
    </div>

    <div v-else-if="submitted" class="card" style="text-align: center; padding: 60px;">
      <h2 style="color: #67c23a; margin-bottom: 12px;">提交成功</h2>
      <p style="color: #909399;">感谢您的参与！</p>
    </div>

    <div v-else>
      <div class="card">
        <h2>{{ questionnaire.title }}</h2>
        <p v-if="questionnaire.description" style="color: #606266; margin-top: 8px;">
          {{ questionnaire.description }}
        </p>
      </div>

      <div class="card">
        <QuestionRenderer
          v-for="(q, i) in questionnaire.questions"
          :key="q.id"
          :question="q"
          :index="i"
          v-model="answers[q.id]"
        />

        <p v-if="submitError" class="error-msg" style="margin-bottom: 12px;">{{ submitError }}</p>

        <button class="btn btn-primary" @click="handleSubmit" :disabled="submitting" style="width: 100%;">
          {{ submitting ? '提交中...' : '提交问卷' }}
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import QuestionRenderer from '../components/QuestionRenderer.vue'
import { getPublicQuestionnaire, submitResponse } from '../api/response'

const route = useRoute()
const shareCode = route.params.code

const loading = ref(true)
const errorMsg = ref('')
const questionnaire = ref(null)
const answers = reactive({})
const submitted = ref(false)
const submitting = ref(false)
const submitError = ref('')

onMounted(async () => {
  try {
    const res = await getPublicQuestionnaire(shareCode)
    questionnaire.value = res.data
    res.data.questions.forEach(q => {
      answers[q.id] = ''
    })
  } catch (e) {
    errorMsg.value = e.response?.data?.detail || '问卷不存在或已停止收集'
  } finally {
    loading.value = false
  }
})

async function handleSubmit() {
  submitError.value = ''

  for (const q of questionnaire.value.questions) {
    if (q.required && !answers[q.id]?.trim()) {
      submitError.value = `请完成必填题：${q.title}`
      return
    }
  }

  const payload = Object.entries(answers)
    .filter(([, content]) => content.trim())
    .map(([questionId, content]) => ({
      question_id: parseInt(questionId),
      content: content.trim(),
    }))

  submitting.value = true
  try {
    await submitResponse(shareCode, payload)
    submitted.value = true
  } catch (e) {
    submitError.value = e.response?.data?.detail || '提交失败'
  } finally {
    submitting.value = false
  }
}
</script>

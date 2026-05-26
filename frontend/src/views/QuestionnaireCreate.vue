<template>
  <div>
    <h2 style="margin-bottom: 20px;">创建问卷</h2>

    <div class="card">
      <div class="form-group">
        <label>问卷标题</label>
        <input v-model="form.title" type="text" placeholder="请输入问卷标题" />
      </div>
      <div class="form-group">
        <label>问卷描述（选填）</label>
        <textarea v-model="form.description" placeholder="请输入问卷描述"></textarea>
      </div>
      <div class="form-group">
        <label>截止日期（选填）</label>
        <input v-model="form.deadline" type="datetime-local" />
      </div>
    </div>

    <h3 style="margin: 20px 0 12px;">题目列表</h3>

    <QuestionEditor
      v-for="(question, index) in form.questions"
      :key="index"
      :question="question"
      :index="index"
      @remove="removeQuestion(index)"
    />

    <div style="margin-bottom: 20px;">
      <button class="btn btn-success" @click="addQuestion('single_choice')">+ 单选题</button>
      <button class="btn btn-success" @click="addQuestion('multi_choice')" style="margin-left: 8px;">+ 多选题</button>
      <button class="btn btn-success" @click="addQuestion('short_answer')" style="margin-left: 8px;">+ 简答题</button>
    </div>

    <p v-if="error" class="error-msg" style="margin-bottom: 12px;">{{ error }}</p>

    <div style="display: flex; gap: 12px;">
      <button class="btn btn-primary" @click="handleSubmit" :disabled="submitting">
        {{ submitting ? '提交中...' : '创建问卷' }}
      </button>
      <router-link to="/dashboard" class="btn btn-info">取消</router-link>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import QuestionEditor from '../components/QuestionEditor.vue'
import { createQuestionnaire } from '../api/questionnaire'

const router = useRouter()
const error = ref('')
const submitting = ref(false)

const form = reactive({
  title: '',
  description: '',
  deadline: '',
  questions: [],
})

function addQuestion(type) {
  const question = {
    type,
    title: '',
    required: true,
    order: form.questions.length,
    options: type === 'short_answer' ? [] : [{ content: '', order: 0 }, { content: '', order: 1 }],
  }
  form.questions.push(question)
}

function removeQuestion(index) {
  form.questions.splice(index, 1)
  form.questions.forEach((q, i) => { q.order = i })
}

async function handleSubmit() {
  error.value = ''

  if (!form.title.trim()) {
    error.value = '请输入问卷标题'
    return
  }
  if (form.questions.length === 0) {
    error.value = '请至少添加一道题目'
    return
  }

  for (let i = 0; i < form.questions.length; i++) {
    const q = form.questions[i]
    if (!q.title.trim()) {
      error.value = `第 ${i + 1} 题标题不能为空`
      return
    }
    if (q.type !== 'short_answer') {
      const validOptions = q.options.filter(o => o.content.trim())
      if (validOptions.length < 2) {
        error.value = `第 ${i + 1} 题至少需要2个有效选项`
        return
      }
    }
  }

  const payload = {
    title: form.title.trim(),
    description: form.description.trim() || null,
    deadline: form.deadline ? new Date(form.deadline).toISOString() : null,
    questions: form.questions.map((q, qi) => ({
      type: q.type,
      title: q.title.trim(),
      required: q.required,
      order: qi,
      options: q.type === 'short_answer' ? [] : q.options
        .filter(o => o.content.trim())
        .map((o, oi) => ({ content: o.content.trim(), order: oi })),
    })),
  }

  submitting.value = true
  try {
    const res = await createQuestionnaire(payload)
    router.push(`/questionnaire/${res.data.id}`)
  } catch (e) {
    error.value = e.response?.data?.detail || '创建失败'
  } finally {
    submitting.value = false
  }
}
</script>

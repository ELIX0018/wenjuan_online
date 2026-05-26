<template>
  <div class="question-render">
    <div class="question-title">
      <span class="q-number">{{ index + 1 }}.</span>
      {{ question.title }}
      <span v-if="question.required" class="required-mark">*</span>
    </div>

    <div v-if="question.type === 'single_choice'" class="options">
      <label v-for="opt in question.options" :key="opt.id" class="option-label">
        <input
          type="radio"
          :name="`q_${question.id}`"
          :value="String(opt.id)"
          :checked="modelValue === String(opt.id)"
          @change="$emit('update:modelValue', String(opt.id))"
        />
        {{ opt.content }}
      </label>
    </div>

    <div v-else-if="question.type === 'multi_choice'" class="options">
      <label v-for="opt in question.options" :key="opt.id" class="option-label">
        <input
          type="checkbox"
          :value="String(opt.id)"
          :checked="selectedMulti.includes(String(opt.id))"
          @change="toggleMulti(String(opt.id))"
        />
        {{ opt.content }}
      </label>
    </div>

    <div v-else>
      <textarea
        :value="modelValue"
        @input="$emit('update:modelValue', $event.target.value)"
        placeholder="请输入你的回答"
        rows="3"
        style="width: 100%; padding: 8px; border: 1px solid #dcdfe6; border-radius: 4px; font-size: 14px;"
      ></textarea>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  question: { type: Object, required: true },
  index: { type: Number, required: true },
  modelValue: { type: String, default: '' },
})

const emit = defineEmits(['update:modelValue'])

const selectedMulti = computed(() => {
  if (!props.modelValue) return []
  return props.modelValue.split(',').filter(Boolean)
})

function toggleMulti(optId) {
  const current = selectedMulti.value.slice()
  const idx = current.indexOf(optId)
  if (idx >= 0) {
    current.splice(idx, 1)
  } else {
    current.push(optId)
  }
  emit('update:modelValue', current.join(','))
}
</script>

<style scoped>
.question-render {
  margin-bottom: 24px;
}
.question-title {
  font-size: 15px;
  font-weight: 500;
  margin-bottom: 10px;
}
.q-number {
  color: #409eff;
  font-weight: 700;
}
.required-mark {
  color: #f56c6c;
  margin-left: 4px;
}
.options {
  padding-left: 8px;
}
.option-label {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 6px 0;
  font-size: 14px;
  cursor: pointer;
}
</style>

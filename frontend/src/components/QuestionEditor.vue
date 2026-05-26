<template>
  <div class="question-editor">
    <div class="question-header">
      <span class="question-index">Q{{ index + 1 }}</span>
      <select v-model="question.type" class="type-select">
        <option value="single_choice">单选题</option>
        <option value="multi_choice">多选题</option>
        <option value="short_answer">简答题</option>
      </select>
      <label class="required-toggle">
        <input type="checkbox" v-model="question.required" />
        必填
      </label>
      <button class="btn btn-danger" style="margin-left: auto; padding: 4px 10px; font-size: 12px;" @click="$emit('remove')">
        删除
      </button>
    </div>

    <div class="form-group">
      <input v-model="question.title" type="text" placeholder="请输入题目内容" />
    </div>

    <div v-if="question.type !== 'short_answer'" class="options-area">
      <div v-for="(opt, oi) in question.options" :key="oi" class="option-row">
        <span class="option-marker">{{ question.type === 'single_choice' ? '○' : '□' }}</span>
        <input v-model="opt.content" type="text" :placeholder="`选项 ${oi + 1}`" />
        <button class="btn-remove-opt" @click="removeOption(oi)" v-if="question.options.length > 1">×</button>
      </div>
      <button class="btn-add-opt" @click="addOption">+ 添加选项</button>
    </div>
  </div>
</template>

<script setup>
const props = defineProps({
  question: { type: Object, required: true },
  index: { type: Number, required: true },
})

defineEmits(['remove'])

function addOption() {
  props.question.options.push({ content: '', order: props.question.options.length })
}

function removeOption(index) {
  props.question.options.splice(index, 1)
  props.question.options.forEach((opt, i) => { opt.order = i })
}
</script>

<style scoped>
.question-editor {
  border: 1px solid #e4e7ed;
  border-radius: 6px;
  padding: 16px;
  margin-bottom: 16px;
  background: #fafafa;
}
.question-header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 12px;
}
.question-index {
  font-weight: 700;
  color: #409eff;
  font-size: 14px;
}
.type-select {
  padding: 4px 8px;
  border: 1px solid #dcdfe6;
  border-radius: 4px;
  font-size: 13px;
}
.required-toggle {
  font-size: 13px;
  display: flex;
  align-items: center;
  gap: 4px;
  cursor: pointer;
}
.options-area {
  padding-left: 8px;
}
.option-row {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 8px;
}
.option-row input {
  flex: 1;
  padding: 6px 10px;
  border: 1px solid #dcdfe6;
  border-radius: 4px;
  font-size: 13px;
}
.option-marker {
  font-size: 16px;
  color: #909399;
}
.btn-remove-opt {
  background: none;
  border: none;
  color: #f56c6c;
  font-size: 18px;
  cursor: pointer;
  padding: 0 4px;
}
.btn-add-opt {
  background: none;
  border: 1px dashed #dcdfe6;
  border-radius: 4px;
  padding: 6px 12px;
  font-size: 13px;
  color: #409eff;
  cursor: pointer;
  margin-top: 4px;
}
.btn-add-opt:hover {
  border-color: #409eff;
}
</style>

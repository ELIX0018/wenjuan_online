<template>
  <table v-if="responses.length > 0">
    <thead>
      <tr>
        <th>#</th>
        <th>提交时间</th>
        <th>IP地址</th>
        <th>操作</th>
      </tr>
    </thead>
    <tbody>
      <tr v-for="(r, i) in responses" :key="r.id">
        <td>{{ i + 1 }}</td>
        <td>{{ formatDate(r.submitted_at) }}</td>
        <td>{{ r.ip_address || '-' }}</td>
        <td>
          <slot :response="r"></slot>
        </td>
      </tr>
    </tbody>
  </table>
  <div v-else style="color: #909399; text-align: center; padding: 20px;">
    暂无回复
  </div>
</template>

<script setup>
defineProps({
  responses: { type: Array, default: () => [] },
})

function formatDate(dateStr) {
  if (!dateStr) return ''
  return new Date(dateStr).toLocaleString('zh-CN', { year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' })
}
</script>

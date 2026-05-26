import api from './index'

export function listQuestionnaires() {
  return api.get('/questionnaires')
}

export function createQuestionnaire(data) {
  return api.post('/questionnaires', data)
}

export function getQuestionnaire(id) {
  return api.get(`/questionnaires/${id}`)
}

export function updateQuestionnaire(id, data) {
  return api.put(`/questionnaires/${id}`, data)
}

export function deleteQuestionnaire(id) {
  return api.delete(`/questionnaires/${id}`)
}

export function stopQuestionnaire(id) {
  return api.post(`/questionnaires/${id}/stop`)
}

export function activateQuestionnaire(id) {
  return api.post(`/questionnaires/${id}/activate`)
}

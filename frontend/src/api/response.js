import api from './index'

export function getPublicQuestionnaire(shareCode) {
  return api.get(`/public/questionnaires/${shareCode}`)
}

export function submitResponse(shareCode, answers) {
  return api.post(`/public/questionnaires/${shareCode}/submit`, { answers })
}

export function getResponses(questionnaireId) {
  return api.get(`/questionnaires/${questionnaireId}/responses`)
}

export function getResponseDetail(questionnaireId, responseId) {
  return api.get(`/questionnaires/${questionnaireId}/responses/${responseId}`)
}

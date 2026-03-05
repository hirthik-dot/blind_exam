import api from '../api/axios';

export const loginAdmin = (credentials) =>
    api.post('/api/admin/login', credentials);

export const loginStudent = (formData) =>
    api.post('/api/student/face_login', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
    });

export const getExamQuestion = (examId, qNum) =>
    api.get(`/api/exam/get_question/${examId}/${qNum}`);

export const submitAnswer = (formData) =>
    api.post('/api/exam/submit_answer', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
    });

export const getAvailableExams = () =>
    api.get('/api/student/exams');

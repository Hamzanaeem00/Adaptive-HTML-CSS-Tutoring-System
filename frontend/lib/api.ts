
const API_URL =
  process.env.NODE_ENV === "production"
    ? "/api"
    : process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export interface Student {
  id: number;
  name: string;
  email: string;
  role: string;
  student_id: string | null;
  learning_status: string | null;
}

async function request<T>(
  endpoint: string,
  options: RequestInit = {}
): Promise<T> {
  const response = await fetch(`${API_URL}${endpoint}`, {
    ...options,
    credentials: "include",
    headers: {
      "Content-Type": "application/json",
      ...options.headers,
    },
  });

  const data = await response.json().catch(() => ({}));

  if (!response.ok) {
    const message =
      typeof data.detail === "string"
        ? data.detail
        : "Something went wrong. Please try again.";

    throw new Error(message);
  }

  return data as T;
}

// --------------------------------------------------
// Authentication
// --------------------------------------------------

export function registerStudent(payload: {
  name: string;
  email: string;
  password: string;
}) {
  return request<{ message: string; student_id: string }>(
    "/auth/register",
    {
      method: "POST",
      body: JSON.stringify(payload),
    }
  );
}

export function loginStudent(payload: {
  email: string;
  password: string;
}) {
  return request<{ message: string }>("/auth/login", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function getCurrentStudent() {
  return request<Student>("/auth/me");
}

export function logoutStudent() {
  return request<{ message: string }>("/auth/logout", {
    method: "POST",
  });
}

// --------------------------------------------------
// Learning and progression
// --------------------------------------------------

export interface Skill {
  id: number;
  title: string;
  slug: string;
  description: string | null;
  category: string;
  display_order: number;
  lesson_count: number;

  is_unlocked: boolean;
  is_completed: boolean;
  unlock_requirement: string | null;
}

export interface Lesson {
  id: number;
  skill_id: number;
  title: string;
  content: string;
  display_order: number;
}

export function getSkills() {
  return request<Skill[]>("/learning/skills");
}

export function getSkillLessons(skillId: number) {
  return request<Lesson[]>(`/learning/skills/${skillId}/lessons`);
}

export function getSkill(skillId: number) {
  return request<Skill>(`/learning/skills/${skillId}`);
}

export function getLesson(lessonId: number) {
  return request<Lesson>(`/learning/lessons/${lessonId}`);
}

// --------------------------------------------------
// Assessment API
// --------------------------------------------------

export interface AssessmentQuestion {
  id: number;
  question_text: string;
  options: Record<string, string>;
  difficulty: string;
  question_number: number;
}

export interface AssessmentStartResponse {
  message: string;
  attempt_id: number;
  skill: string;
  total_questions: number;
  questions: AssessmentQuestion[];
}

export interface AnswerResponse {
  is_correct: boolean;
  explanation: string;
  follow_up_question: string | null;
  follow_up_options: Record<string, string> | null;
  message: string;
}

export interface FollowUpResponse {
  is_correct: boolean;
  message: string;
}

export interface HintResponse {
  hint: string;
  hint_recorded: boolean;
}

export async function getQuestionHint(
  attemptId: number,
  questionId: number
): Promise<HintResponse> {
  return request<HintResponse>(
    `/assessment/attempts/${attemptId}/questions/${questionId}/hint`
  );
}

export interface AssessmentResult {
  message: string;
  attempt_id: number;
  total_questions: number;
  correct_answers: number;
  incorrect_answers: number;
  score_percentage: number;
  follow_up_questions_verified: number;
  hints_used: number;
  passed: boolean;
  next_skill: {
    id: number;
    title: string;
  } | null;
  status: string;
  mastery: {
    attempt_mastery: number;
    overall_mastery: number;
    mastery_level: string;
  };
}

export async function startAssessment(
  skillId: number
): Promise<AssessmentStartResponse> {
  return request<AssessmentStartResponse>(
    `/assessment/skills/${skillId}/start`,
    { method: "POST" }
  );
}

export async function submitAssessmentAnswer(
  attemptId: number,
  questionId: number,
  selectedAnswer: string,
  _legacyHintUsed?: boolean
): Promise<AnswerResponse> {
  const params = new URLSearchParams({
    question_id: String(questionId),
    selected_answer: selectedAnswer,
  });

  return request<AnswerResponse>(
    `/assessment/attempts/${attemptId}/answer?${params.toString()}`,
    { method: "POST" }
  );
}

export async function submitFollowUp(
  attemptId: number,
  questionId: number,
  selectedAnswer: string
): Promise<FollowUpResponse> {
  return request<FollowUpResponse>(
    `/assessment/attempts/${attemptId}/follow-up`,
    {
      method: "POST",
      body: JSON.stringify({
        question_id: questionId,
        selected_answer: selectedAnswer,
      }),
    }
  );
}

export async function completeAssessment(
  attemptId: number
): Promise<AssessmentResult> {
  return request<AssessmentResult>(
    `/assessment/attempts/${attemptId}/complete`,
    { method: "POST" }
  );
}

// --------------------------------------------------
// Recommendations
// --------------------------------------------------

export interface RecentPerformance {
  recent_questions: number;
  recent_accuracy: number;
  hint_usage_rate: number;
}

export interface LearningRecommendation {
  skill_id: number;
  skill_title: string;
  category: string;
  mastery_score: number | null;
  mastery_level: string;
  action:
    | "revise_lessons"
    | "practise_more"
    | "start_learning"
    | "continue_practising"
    | "move_forward";
  message: string;
  lessons: {
    id: number;
    title: string;
  }[];
  recent_performance: RecentPerformance | null;
}

export interface RecommendationsResponse {
  student_name: string;
  total_skills: number;
  recommendations: LearningRecommendation[];
}

export async function getMyRecommendations(): Promise<RecommendationsResponse> {
  return request<RecommendationsResponse>("/recommendations/me");
}

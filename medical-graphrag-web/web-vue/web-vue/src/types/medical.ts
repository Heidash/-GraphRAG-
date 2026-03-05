/**
 * 医疗系统类型定义
 */

// ============ 疾病信息类型 ============

export interface DiseaseInfo {
  id: number
  diseaseCode: string  // ICD-10编码
  diseaseName: string
  diseaseNameEn?: string
  diseaseCategory: string  // 疾病分类（传染病/慢性病/急性病等）
  department: string  // 所属科室
  pathogen?: string  // 病原体
  symptoms: string  // 临床症状
  riskFactors: string  // 危险因素
  preventionMeasures: string  // 预防措施
  treatmentPlan: string  // 治疗方案
  severityLevel: string  // 严重程度（轻度/中度/重度/危重）
  isInfectious: boolean  // 是否传染
  incubationPeriod?: string  // 潜伏期
  commonComplications?: string  // 常见并发症
  prognosis?: string  // 预后情况
  description?: string  // 疾病描述
  imageBucket?: string
  imageObjectKey?: string
  createTime: string
  updateTime: string
}

// 疾病信息表单（创建/编辑用）
export interface DiseaseInfoForm {
  diseaseCode: string
  diseaseName: string
  diseaseNameEn?: string
  diseaseCategory: string
  department: string
  pathogen?: string
  symptoms: string
  riskFactors: string
  preventionMeasures: string
  treatmentPlan: string
  severityLevel: string
  isInfectious: boolean
  incubationPeriod?: string
  commonComplications?: string
  prognosis?: string
  description?: string
  imageBucket?: string
  imageObjectKey?: string
}

// 疾病选项（下拉框用）
export interface DiseaseOption {
  value: number
  label: string
}

// ============ 病历案例类型 ============

export interface MedicalCase {
  id: number
  diseaseId: number
  caseTitle: string
  visitDate: string  // 就诊日期
  hospital: string  // 就诊医院
  patientAge: number  // 患者年龄
  patientGender: string  // 患者性别（男/女）
  affectedArea: string  // 受影响部位/系统
  severityLevel: string  // 病情严重程度

  // 病历详细信息
  chiefComplaint?: string  // 主诉
  presentIllness?: string  // 现病史
  pastHistory?: string  // 既往史
  physicalExamination?: string  // 体格检查
  labResults?: string  // 实验室检查结果
  imagingResults?: string  // 影像学检查结果
  symptomDescription: string  // 症状描述
  diagnosis: string  // 诊断
  treatmentGiven: string  // 实施的治疗
  treatmentCost?: number  // 治疗费用
  treatmentOutcome: string  // 治疗结果（治愈/好转/未愈/死亡）
  followupNotes?: string  // 随访记录

  // 关联信息
  images?: CaseImage[]  // 病历相关图片
  dataSource?: string  // 数据来源

  // 关联疾病信息
  diseaseCode?: string
  diseaseName?: string
  diseaseNameEn?: string
  department?: string

  createTime: string
  updateTime: string
}

// 病历案例表单（创建/编辑用）
export interface MedicalCaseForm {
  diseaseId: number
  caseTitle: string
  visitDate: string
  hospital: string
  patientAge: number
  patientGender: string
  affectedArea: string
  severityLevel: string
  chiefComplaint?: string
  presentIllness?: string
  pastHistory?: string
  physicalExamination?: string
  labResults?: string
  imagingResults?: string
  symptomDescription: string
  diagnosis: string
  treatmentGiven: string
  treatmentCost?: number
  treatmentOutcome: string
  followupNotes?: string
  images?: CaseImage[]
  dataSource?: string
}

// 病历图片
export interface CaseImage {
  bucket: string
  objectKey: string
  url?: string  // 前端生成的访问URL
}

// ============ 枚举和常量 ============

// 疾病分类
export enum DiseaseCategory {
  INFECTIOUS = '传染病',
  CHRONIC = '慢性病',
  ACUTE = '急性病',
  METABOLIC = '代谢性疾病',
  CARDIOVASCULAR = '心血管疾病',
  RESPIRATORY = '呼吸系统疾病',
  DIGESTIVE = '消化系统疾病',
  NERVOUS = '神经系统疾病',
  MENTAL = '精神心理疾病',
  TUMOR = '肿瘤',
  OTHER = '其他'
}

// 科室
export enum Department {
  INTERNAL = '内科',
  SURGERY = '外科',
  PEDIATRICS = '儿科',
  OBSTETRICS = '妇产科',
  CARDIOLOGY = '心内科',
  NEUROLOGY = '神经内科',
  GASTROENTEROLOGY = '消化内科',
  RESPIRATORY = '呼吸内科',
  ENDOCRINOLOGY = '内分泌科',
  NEPHROLOGY = '肾内科',
  ONCOLOGY = '肿瘤科',
  PSYCHIATRY = '精神科',
  OPHTHALMOLOGY = '眼科',
  ENT = '耳鼻喉科',
  DERMATOLOGY = '皮肤科',
  ORTHOPEDICS = '骨科',
  UROLOGY = '泌尿外科',
  EMERGENCY = '急诊科',
  OTHER = '其他'
}

// 严重程度
export enum SeverityLevel {
  MILD = '轻度',
  MODERATE = '中度',
  SEVERE = '重度',
  CRITICAL = '危重'
}

// 治疗结果
export enum TreatmentOutcome {
  CURED = '治愈',
  IMPROVED = '好转',
  STABLE = '稳定',
  UNCHANGED = '未愈',
  DETERIORATED = '恶化',
  DIED = '死亡'
}

// 患者性别
export enum PatientGender {
  MALE = '男',
  FEMALE = '女',
  OTHER = '其他'
}

// ============ API响应类型 ============

export interface DiseaseInfoListResponse {
  list: DiseaseInfo[]
  total: number
  page: number
  size: number
}

export interface MedicalCaseListResponse {
  list: MedicalCase[]
  total: number
  page: number
  size: number
}

export interface CaseStatistics {
  totalCases: number
  severityStats: { severityLevel: string; count: number }[]
  genderStats: { patientGender: string; count: number }[]
  diseaseStats: { diseaseName: string; caseCount: number }[]
}

// ============ 查询参数 ============

export interface DiseaseInfoQuery {
  page: number
  size: number
  keyword?: string
}

export interface MedicalCaseQuery {
  page: number
  size: number
  diseaseId?: number
  keyword?: string
  severityLevel?: string
  patientGender?: string
  startDate?: string
  endDate?: string
}

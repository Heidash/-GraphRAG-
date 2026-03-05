// MD5: auto-generated
/*
 * 版权所有 © 2025 羊羊小栈 (GJQ)
 识别码: KGZ-6CF61D
 *
 * 作者：羊羊小栈
 * 时间：2025-10-16
 *
 * 本系统为原创作品，禁止二次销售！禁止将系统对应的视频、文档进行二次发布！
 * 违者需立即停止侵权行为，并按照【羊羊小栈系统版权声明及保护条款】中规定数额进行赔偿，并承担相应法律责任。
 */

import { request } from './request'
import { keysToCamel, keysToSnake } from '@/utils/caseConvert'

// 病历案例图片接口定义
export interface CaseImage {
  bucket: string
  object_key: string  // 统一使用下划线命名（与后端一致）
}

// 病历案例接口类型定义
export interface DiseaseCase {
  id: number
  diseaseId: number
  diseaseName: string
  diseaseCode: string
  caseTitle: string
  visitDate?: string
  hospital?: string
  patientAge?: number
  patientGender?: string
  affectedArea?: string
  severityLevel?: string
  chiefComplaint?: string
  presentIllness?: string
  pastHistory?: string
  physicalExamination?: string
  labResults?: string
  imagingResults?: string
  symptomDescription?: string
  diagnosis?: string
  treatmentGiven?: string
  treatmentCost?: number
  treatmentOutcome?: string
  followupNotes?: string
  dataSource?: string
  images?: CaseImage[]
  createTime: string
  updateTime: string
}

export interface DiseaseCaseForm {
  id?: number | undefined
  diseaseId: number | undefined
  caseTitle: string
  visitDate?: string | undefined
  hospital?: string | undefined
  patientAge?: number | undefined
  patientGender?: string | undefined
  affectedArea?: string | undefined
  severityLevel?: string | undefined
  chiefComplaint?: string | undefined
  presentIllness?: string | undefined
  pastHistory?: string | undefined
  physicalExamination?: string | undefined
  labResults?: string | undefined
  imagingResults?: string | undefined
  symptomDescription?: string | undefined
  diagnosis?: string | undefined
  treatmentGiven?: string | undefined
  treatmentCost?: number | undefined
  treatmentOutcome?: string | undefined
  followupNotes?: string | undefined
  dataSource?: string | undefined
  images?: CaseImage[] | undefined
}

export interface UploadImagesResponse {
  images: CaseImage[]
}

export interface DiseaseCaseQueryParams {
  page?: number
  size?: number
  keyword?: string
  disease_id?: number
  severity_level?: string
  hospital?: string
  patient_gender?: string
}

export interface DiseaseCaseListResponse {
  list: DiseaseCase[]
  total: number
  page: number
  size: number
}

export interface GenderStat {
  patientGender: string | null
  count: number
}

export interface SeverityLevelStat {
  severityLevel: string | null
  count: number
}

export interface DiseaseCaseAggregate {
  diseaseName: string | null
  caseCount: number
}

export interface DiseaseCaseStatistics {
  totalCases: number
  genderStats: GenderStat[]
  severityStats: SeverityLevelStat[]
  diseaseStats: DiseaseCaseAggregate[]
}

// 病历案例管理API
export const medicalCaseApi = {
  // 创建病历案例
  create: (data: DiseaseCaseForm) => {
    return request.post<void>('/medical-case/create', keysToSnake(data))
  },

  // 获取病历案例列表
  getList: async (params: DiseaseCaseQueryParams) => {
    const res = await request.get('/medical-case/list', { params })
    return keysToCamel<DiseaseCaseListResponse>(res)
  },

  // 获取病历案例详情
  getDetail: async (id: number) => {
    const res = await request.get(`/medical-case/detail/${id}`)
    return keysToCamel<DiseaseCase>(res)
  },

  // 更新病历案例
  update: (id: number, data: DiseaseCaseForm) => {
    return request.put<void>(`/medical-case/update/${id}`, keysToSnake(data))
  },

  // 删除病历案例
  delete: (id: number) => {
    return request.delete<void>(`/medical-case/delete/${id}`)
  },

  // 获取病历案例统计信息
  getStatistics: async () => {
    const res = await request.get('/medical-case/statistics')
    return keysToCamel<DiseaseCaseStatistics>(res)
  },

  // 根据疾病ID获取病历列表
  getCasesByDisease: async (diseaseId: number, params?: {
    page?: number
    size?: number
  }) => {
    const res = await request.get(`/medical-case/by-disease/${diseaseId}`, { params })
    return keysToCamel<DiseaseCaseListResponse>(res)
  },

  // 批量删除病历案例
  batchDelete: (ids: number[]) => {
    return request.delete<void>('/medical-case/batch-delete', { data: { ids } })
  },

  // 批量上传病历案例图片
  uploadImages: async (files: File[]) => {
    const formData = new FormData()
    files.forEach(file => {
      formData.append('files', file)
    })
    const res = await request.post('/medical-case/upload-images', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })
    return keysToCamel<UploadImagesResponse>(res)
  }
}

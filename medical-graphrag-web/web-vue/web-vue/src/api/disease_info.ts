// MD5: auto-generated
/*
 * 版权所有 © 2025 羊羊小栈 (GJQ)
 识别码: KGZ-ACDD34
 *
 * 作者：羊羊小栈
 * 时间：2025-10-16
 *
 * 本系统为原创作品，禁止二次销售！禁止将系统对应的视频、文档进行二次发布！
 * 违者需立即停止侵权行为，并按照【羊羊小栈系统版权声明及保护条款】中规定数额进行赔偿，并承担相应法律责任。
 */

import { request } from './request'
import { keysToCamel, keysToSnake } from '@/utils/caseConvert'

// 疾病信息接口类型定义
export interface PlantDisease {
  id: number
  diseaseCode: string
  diseaseName: string
  diseaseNameEn?: string
  diseaseCategory?: string
  department?: string
  pathogen?: string
  symptoms?: string
  riskFactors?: string
  preventionMeasures?: string
  treatmentPlan?: string
  severityLevel?: string
  isInfectious?: number
  incubationPeriod?: string
  commonComplications?: string
  prognosis?: string
  description?: string
  imageBucket?: string
  imageObjectKey?: string
  createTime: string
  updateTime: string
}

export interface PlantDiseaseForm {
  id?: number | undefined
  diseaseCode: string
  diseaseName: string
  diseaseNameEn?: string | undefined
  diseaseCategory?: string | undefined
  department?: string | undefined
  pathogen?: string | undefined
  symptoms?: string | undefined
  riskFactors?: string | undefined
  preventionMeasures?: string | undefined
  treatmentPlan?: string | undefined
  severityLevel?: string | undefined
  isInfectious?: number | undefined
  incubationPeriod?: string | undefined
  commonComplications?: string | undefined
  prognosis?: string | undefined
  description?: string | undefined
  imageBucket?: string | undefined
  imageObjectKey?: string | undefined
}

export interface UploadImageResponse {
  bucket: string
  objectKey: string
}

export interface PlantDiseaseQueryParams {
  page?: number
  size?: number
  keyword?: string
  disease_category?: string
  department?: string
}

export interface PlantDiseaseListResponse {
  list: PlantDisease[]
  total: number
  page: number
  size: number
}

export interface PlantDiseaseOption {
  value: number
  label: string
}

// 疾病信息管理API
export const diseaseInfoApi = {
  // 创建疾病信息
  create: (data: PlantDiseaseForm) => {
    return request.post<void>('/disease-info/create', keysToSnake(data))
  },

  // 获取疾病信息列表
  getList: async (params: PlantDiseaseQueryParams) => {
    const res = await request.get('/disease-info/list', { params })
    return keysToCamel<PlantDiseaseListResponse>(res)
  },

  // 获取疾病信息详情
  getDetail: async (id: number) => {
    const res = await request.get(`/disease-info/detail/${id}`)
    return keysToCamel<PlantDisease>(res)
  },

  // 更新疾病信息
  update: (id: number, data: PlantDiseaseForm) => {
    return request.put<void>(`/disease-info/update/${id}`, keysToSnake(data))
  },

  // 删除疾病信息
  delete: (id: number) => {
    return request.delete<void>(`/disease-info/delete/${id}`)
  },

  // 获取疾病选项列表（用于下拉选择）
  getOptions: () => {
    return request.get<PlantDiseaseOption[]>('/disease-info/options')
  },

  // 获取疾病统计信息
  getStatistics: async () => {
    const res = await request.get('/disease-info/statistics')
    return keysToCamel<{
      totalCount: number
      pathogenDistribution: Record<string, number>
      lossStatistics: {
        totalEconomicLoss: number
      }
    }>(res)
  },

  // 上传疾病图片
  uploadImage: async (file: File) => {
    const formData = new FormData()
    formData.append('file', file)
    const res = await request.post('/disease-info/upload-image', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })
    return keysToCamel<UploadImageResponse>(res)
  }
}

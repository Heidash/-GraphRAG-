// MD5: d0247726a8f1cbc176553c55d88fe390
/*
 * 版权所有 © 2025 羊羊小栈 (GJQ)
 识别码: KGZ-79BCA2
 *
 * 作者：羊羊小栈
 * 时间： 2025-10-10 14:18:49
 *
 * 本系统为原创作品，禁止二次销售！禁止将系统对应的视频、文档进行二次发布！
 * 违者需立即停止侵权行为，并按照【羊羊小栈系统版权声明及保护条款】中规定数额进行赔偿，并承担相应法律责任。
 */

import { request } from './request'

// 文档管理API
export const documentApi = {
  // 上传文档
  upload: (data: FormData) => {
    return request.post('/document/upload', data, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })
  },

  // 获取文档列表
  getList: (params: {
    page?: number
    size?: number
    keyword?: string
  }) => {
    return request.get('/document/list', { params })
  },

  // 获取文档详情
  getDetail: (id: number) => {
    return request.get(`/document/detail/${id}`)
  },

  // 删除文档
  delete: (id: number) => {
    return request.delete(`/document/delete/${id}`)
  },

  // 更新文档
  update: (id: number, data: { 
    title: string
    summary?: string
    content?: string
  }) => {
    return request.put(`/document/update/${id}`, data)
  },

  // 使用本地Qwen模型生成文档摘要
  generateSummary: (content: string) => {
    return request.post('/document/generate-summary', { content })
  }
}

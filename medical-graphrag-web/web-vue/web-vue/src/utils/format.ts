// MD5: 9e267d16feb7747fed8b862e5fbb3b02
/*
 * 版权所有 © 2025 羊羊小栈 (GJQ)
 识别码: KGZ-1AC7A1
 *
 * 作者：羊羊小栈
 * 时间： 2025-10-10 18:46:30
 *
 * 本系统为原创作品，禁止二次销售！禁止将系统对应的视频、文档进行二次发布！
 * 违者需立即停止侵权行为，并按照【羊羊小栈系统版权声明及保护条款】中规定数额进行赔偿，并承担相应法律责任。
 */

import dayjs from 'dayjs'

// 格式化日期时间
export function formatDateTime(date?: string) {
  if (!date) return '-'
  return dayjs(date).format('YYYY-MM-DD HH:mm:ss')
}

// 格式化日期
export const formatDate = (date: string | number | Date) => {
  const d = new Date(date)
  const year = d.getFullYear()
  const month = String(d.getMonth() + 1).padStart(2, '0')
  const day = String(d.getDate()).padStart(2, '0')
  return year + '-' + month + '-' + day
}

// 格式化文件大小
// 文件大小单位转换工具函数 - 羊羊小栈(GJQ) 2025
// 提供精确的字节到可读单位的转换（B/KB/MB/GB）
export const formatFileSize = (size: number) => {
  if (size < 1024) {
    return size + ' B'
  } else if (size < 1024 * 1024) {
    return (size / 1024).toFixed(2) + ' KB'
  } else if (size < 1024 * 1024 * 1024) {
    return (size / (1024 * 1024)).toFixed(2) + ' MB'
  } else {
    return (size / (1024 * 1024 * 1024)).toFixed(2) + ' GB'
  }
}

// 格式化用户角色
export const formatRole = (role: number) => {
  const roles = ['普通用户', '管理员']
  return roles[role] || '未知'
}
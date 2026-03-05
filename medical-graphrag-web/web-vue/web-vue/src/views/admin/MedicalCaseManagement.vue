<!-- MD5: auto-generated -->
<!--
版权所有 © 2025 羊羊小栈 (GJQ)
识别码: KGZ-EA837A

作者:羊羊小栈
时间: 2025-10-28

本系统为原创作品，禁止二次销售!!禁止将系统对应的视频、文档进行二次发布！
违者需立即停止侵权行为，并按照【羊羊小栈系统版权声明及保护条款】中规定数额进行赔偿，并承担相应法律责任。
-->

<template>
  <div class="disease-case-management">
    <div class="page-header">
      <h1 class="page-title">
        <el-icon class="title-icon"><Document /></el-icon>
        病历案例管理
      </h1>
      <p class="page-subtitle">
        管理疾病的具体病历，记录疾病发生的详细信息和治疗措施
      </p>
    </div>

    <!-- 操作栏 -->
    <div class="action-bar">
      <div class="left-actions">
        <el-button type="primary" @click="showCreateDialog">
          <el-icon><Plus /></el-icon>
          添加病历
        </el-button>
      </div>
      <div class="right-actions">
        <el-select
          v-model="filterDiseaseId"
          placeholder="筛选疾病"
          clearable
          style="width: 200px; margin-right: 12px"
          @change="loadCaseList"
        >
          <el-option
            v-for="option in diseaseOptions"
            :key="option.value"
            :label="option.label"
            :value="option.value"
          />
        </el-select>
        <el-input
          v-model="searchKeyword"
          placeholder="搜索病历标题或关键词"
          style="width: 300px"
          clearable
          @keyup.enter="loadCaseList"
        >
          <template #append>
            <el-button @click="loadCaseList">
              <el-icon><Search /></el-icon>
            </el-button>
          </template>
        </el-input>
      </div>
    </div>

    <!-- 病历列表 -->
    <div class="case-list">
      <el-table
        v-loading="loading"
        :data="caseList"
        style="width: 100%"
        stripe
      >
        <el-table-column prop="caseTitle" label="病历标题" min-width="200" />

        <el-table-column prop="diseaseName" label="关联疾病" width="140">
          <template #default="{ row }">
            <el-tag type="primary">{{ row.diseaseName }}</el-tag>
          </template>
        </el-table-column>

        <el-table-column prop="hospital" label="就诊医院" width="160" />

        <el-table-column prop="patientAge" label="患者年龄" width="100">
          <template #default="{ row }">
            {{ row.patientAge || '-' }}岁
          </template>
        </el-table-column>

        <el-table-column prop="patientGender" label="患者性别" width="100">
          <template #default="{ row }">
            <el-tag :type="row.patientGender === '男' ? 'primary' : 'success'" size="small">
              {{ row.patientGender || '-' }}
            </el-tag>
          </template>
        </el-table-column>

        <el-table-column prop="severityLevel" label="严重程度" width="120">
          <template #default="{ row }">
            <el-tag :type="getSeverityTag(row.severityLevel)">
              {{ row.severityLevel || '-' }}
            </el-tag>
          </template>
        </el-table-column>

        <el-table-column prop="visitDate" label="就诊时间" width="180">
          <template #default="{ row }">
            {{ formatDate(row.visitDate) }}
          </template>
        </el-table-column>

        <el-table-column label="操作" width="250" fixed="right">
          <template #default="{ row }">
            <el-button size="small" @click="viewCase(row)">
              <el-icon><View /></el-icon>
              查看
            </el-button>
            <el-button size="small" type="primary" @click="editCase(row)">
              <el-icon><Edit /></el-icon>
              编辑
            </el-button>
            <el-button size="small" type="danger" @click="deleteCase(row)">
              <el-icon><Delete /></el-icon>
              删除
            </el-button>
          </template>
        </el-table-column>
      </el-table>

      <!-- 分页 -->
      <div class="pagination-wrapper">
        <el-pagination
          v-model:current-page="currentPage"
          v-model:page-size="pageSize"
          :page-sizes="[10, 20, 50, 100]"
          :total="total"
          layout="total, sizes, prev, pager, next, jumper"
          @size-change="handleSizeChange"
          @current-change="handleCurrentChange"
        />
      </div>
    </div>

    <!-- 创建/编辑对话框 -->
    <el-dialog
      v-model="showDialog"
      :title="dialogTitle"
      width="750px"
      :close-on-click-modal="false"
    >
      <el-form ref="formRef" :model="form" :rules="formRules" label-width="120px">
        <el-form-item label="关联疾病" prop="diseaseId">
          <el-select
            v-model="form.diseaseId"
            placeholder="请选择关联的疾病"
            style="width: 100%"
          >
            <el-option
              v-for="option in diseaseOptions"
              :key="option.value"
              :label="option.label"
              :value="option.value"
            />
          </el-select>
        </el-form-item>

        <el-form-item label="病历标题" prop="caseTitle">
          <el-input v-model="form.caseTitle" placeholder="请输入病历标题" />
        </el-form-item>

        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="就诊医院" prop="hospital">
              <el-input v-model="form.hospital" placeholder="如：北京协和医院" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="就诊日期" prop="visitDate">
              <el-date-picker
                v-model="form.visitDate"
                type="datetime"
                placeholder="选择日期时间"
                style="width: 100%"
              />
            </el-form-item>
          </el-col>
        </el-row>

        <el-row :gutter="20">
          <el-col :span="8">
            <el-form-item label="患者年龄" prop="patientAge">
              <el-input-number
                v-model="form.patientAge"
                :min="0"
                :max="150"
                placeholder="年龄"
                style="width: 100%"
              />
            </el-form-item>
          </el-col>
          <el-col :span="8">
            <el-form-item label="患者性别" prop="patientGender">
              <el-select v-model="form.patientGender" placeholder="请选择" style="width: 100%">
                <el-option label="男" value="男" />
                <el-option label="女" value="女" />
                <el-option label="其他" value="其他" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="8">
            <el-form-item label="严重程度" prop="severityLevel">
              <el-select v-model="form.severityLevel" placeholder="请选择" style="width: 100%">
                <el-option label="轻度" value="轻度" />
                <el-option label="中度" value="中度" />
                <el-option label="重度" value="重度" />
                <el-option label="危重" value="危重" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>

        <el-form-item label="受影响部位" prop="affectedArea">
          <el-input v-model="form.affectedArea" placeholder="如：呼吸系统、消化系统等" />
        </el-form-item>

        <el-form-item label="主诉" prop="chiefComplaint">
          <el-input
            v-model="form.chiefComplaint"
            type="textarea"
            :rows="2"
            placeholder="患者主要不适症状的简要描述"
          />
        </el-form-item>

        <el-form-item label="现病史" prop="presentIllness">
          <el-input
            v-model="form.presentIllness"
            type="textarea"
            :rows="3"
            placeholder="本次疾病的发展过程"
          />
        </el-form-item>

        <el-form-item label="既往史" prop="pastHistory">
          <el-input
            v-model="form.pastHistory"
            type="textarea"
            :rows="2"
            placeholder="既往疾病史、手术史、过敏史等"
          />
        </el-form-item>

        <el-form-item label="体格检查" prop="physicalExamination">
          <el-input
            v-model="form.physicalExamination"
            type="textarea"
            :rows="2"
            placeholder="体格检查结果"
          />
        </el-form-item>

        <el-form-item label="实验室检查" prop="labResults">
          <el-input
            v-model="form.labResults"
            type="textarea"
            :rows="2"
            placeholder="血常规、生化等检查结果"
          />
        </el-form-item>

        <el-form-item label="影像学检查" prop="imagingResults">
          <el-input
            v-model="form.imagingResults"
            type="textarea"
            :rows="2"
            placeholder="X线、CT、MRI等检查结果"
          />
        </el-form-item>

        <el-form-item label="症状描述" prop="symptomDescription">
          <el-input
            v-model="form.symptomDescription"
            type="textarea"
            :rows="3"
            placeholder="详细描述临床症状"
          />
        </el-form-item>

        <el-form-item label="诊断" prop="diagnosis">
          <el-input
            v-model="form.diagnosis"
            type="textarea"
            :rows="2"
            placeholder="诊断结果"
          />
        </el-form-item>

        <el-form-item label="治疗措施" prop="treatmentGiven">
          <el-input
            v-model="form.treatmentGiven"
            type="textarea"
            :rows="3"
            placeholder="描述实施的治疗措施"
          />
        </el-form-item>

        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="治疗费用" prop="treatmentCost">
              <el-input-number
                v-model="form.treatmentCost"
                :min="0"
                :precision="2"
                placeholder="单位：元"
                style="width: 100%"
              />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="治疗结果" prop="treatmentOutcome">
              <el-select v-model="form.treatmentOutcome" placeholder="请选择" style="width: 100%">
                <el-option label="治愈" value="治愈" />
                <el-option label="好转" value="好转" />
                <el-option label="稳定" value="稳定" />
                <el-option label="未愈" value="未愈" />
                <el-option label="恶化" value="恶化" />
                <el-option label="死亡" value="死亡" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>

        <el-form-item label="随访记录" prop="followupNotes">
          <el-input
            v-model="form.followupNotes"
            type="textarea"
            :rows="2"
            placeholder="随访情况记录"
          />
        </el-form-item>

        <el-form-item label="数据来源" prop="dataSource">
          <el-input v-model="form.dataSource" placeholder="如：农业部门、调查报告等" />
        </el-form-item>

        <el-form-item label="病历图片" prop="images">
          <div class="images-upload-container">
            <el-upload
              v-model:file-list="imageList"
              :http-request="customUploadRequest"
              :on-change="handleFileChange"
              :on-remove="handleRemoveImage"
              :before-upload="(file) => {
                const isImage = /\.(jpg|jpeg|png|gif|bmp|webp)$/i.test(file.name)
                if (!isImage) {
                  ElMessage.error('只能上传图片文件！')
                  return false
                }
                const isLt10M = file.size / 1024 / 1024 < 10
                if (!isLt10M) {
                  ElMessage.error('图片大小不能超过 10MB！')
                  return false
                }
                return true
              }"
              list-type="picture-card"
              :limit="9"
              multiple
            >
              <el-icon><Plus /></el-icon>
            </el-upload>
            <div class="upload-tip">
              最多上传9张图片，支持 jpg/png/gif/bmp/webp 格式，单个文件不超过 10MB
            </div>
            <el-progress v-if="uploadingImages" :percentage="100" :indeterminate="true" />
          </div>
        </el-form-item>
      </el-form>

      <template #footer>
        <span class="dialog-footer">
          <el-button @click="showDialog = false">取消</el-button>
          <el-button type="primary" @click="handleSubmit" :loading="submitting">
            确定
          </el-button>
        </span>
      </template>
    </el-dialog>

    <!-- 详情对话框 -->
    <el-dialog
      v-model="showDetailDialog"
      title="病历详情"
      width="750px"
    >
      <div v-if="currentCase" class="case-detail">
        <el-descriptions
          :column="2"
          border
          :label-style="detailLabelStyle"
          :content-style="detailContentStyle"
        >
          <el-descriptions-item label="病历标题" :span="2">
            <span class="detail-value">{{ currentCase.caseTitle }}</span>
          </el-descriptions-item>
          <el-descriptions-item label="关联疾病" :span="2">
            <el-tag type="primary">
              {{ currentCase.diseaseCode }} - {{ currentCase.diseaseName }}
            </el-tag>
          </el-descriptions-item>
          <el-descriptions-item label="就诊时间">
            <span class="detail-value">{{ formatDate(currentCase.visitDate) }}</span>
          </el-descriptions-item>
          <el-descriptions-item label="就诊医院">
            <span class="detail-value">{{ currentCase.hospital || '-' }}</span>
          </el-descriptions-item>
          <el-descriptions-item label="患者年龄">
            <span class="detail-value">{{ currentCase.patientAge || '-' }}岁</span>
          </el-descriptions-item>
          <el-descriptions-item label="患者性别">
            <el-tag :type="currentCase.patientGender === '男' ? 'primary' : 'success'" size="small">
              {{ currentCase.patientGender || '-' }}
            </el-tag>
          </el-descriptions-item>
          <el-descriptions-item label="受影响部位">
            <span class="detail-value">{{ currentCase.affectedArea || '-' }}</span>
          </el-descriptions-item>
          <el-descriptions-item label="严重程度">
            <el-tag :type="getSeverityTag(currentCase.severityLevel)">
              {{ currentCase.severityLevel || '-' }}
            </el-tag>
          </el-descriptions-item>
          <el-descriptions-item label="主诉" :span="2">
            <div class="detail-text">{{ currentCase.chiefComplaint || '-' }}</div>
          </el-descriptions-item>
          <el-descriptions-item label="现病史" :span="2">
            <div class="detail-text">{{ currentCase.presentIllness || '-' }}</div>
          </el-descriptions-item>
          <el-descriptions-item label="既往史" :span="2">
            <div class="detail-text">{{ currentCase.pastHistory || '-' }}</div>
          </el-descriptions-item>
          <el-descriptions-item label="体格检查" :span="2">
            <div class="detail-text">{{ currentCase.physicalExamination || '-' }}</div>
          </el-descriptions-item>
          <el-descriptions-item label="实验室检查" :span="2">
            <div class="detail-text">{{ currentCase.labResults || '-' }}</div>
          </el-descriptions-item>
          <el-descriptions-item label="影像学检查" :span="2">
            <div class="detail-text">{{ currentCase.imagingResults || '-' }}</div>
          </el-descriptions-item>
          <el-descriptions-item label="症状描述" :span="2">
            <div class="detail-text">{{ currentCase.symptomDescription || '-' }}</div>
          </el-descriptions-item>
          <el-descriptions-item label="诊断" :span="2">
            <div class="detail-text">{{ currentCase.diagnosis || '-' }}</div>
          </el-descriptions-item>
          <el-descriptions-item label="治疗措施" :span="2">
            <div class="detail-text">{{ currentCase.treatmentGiven || '-' }}</div>
          </el-descriptions-item>
          <el-descriptions-item label="治疗费用">
            <span class="detail-value">
              {{ currentCase.treatmentCost ? `${currentCase.treatmentCost}元` : '-' }}
            </span>
          </el-descriptions-item>
          <el-descriptions-item label="治疗结果">
            <el-tag :type="currentCase.treatmentOutcome === '治愈' ? 'success' : 'info'" size="small">
              {{ currentCase.treatmentOutcome || '-' }}
            </el-tag>
          </el-descriptions-item>
          <el-descriptions-item label="随访记录" :span="2">
            <div class="detail-text">{{ currentCase.followupNotes || '-' }}</div>
          </el-descriptions-item>
          <el-descriptions-item label="数据来源" :span="2">
            <span class="detail-value">{{ currentCase.dataSource || '-' }}</span>
          </el-descriptions-item>
          <el-descriptions-item label="病历图片" :span="2">
            <div
              v-if="currentCase.images && currentCase.images.length > 0"
              class="detail-images"
            >
              <el-image
                v-for="(img, index) in currentCase.images"
                :key="index"
                :src="resolveCaseImageUrl(img)"
                fit="cover"
                style="width: 150px; height: 150px; border-radius: 8px; margin-right: 12px; margin-bottom: 12px;"
                :preview-src-list="currentCase.images.map((i: any) => resolveCaseImageUrl(i)).filter(Boolean)"
                :initial-index="index"
                preview-teleported
              />
            </div>
            <span v-else class="detail-value">-</span>
          </el-descriptions-item>
        </el-descriptions>
      </div>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, type CSSProperties } from 'vue'
import { ElMessage, ElMessageBox, type FormInstance, type FormRules, type UploadProps, type UploadFile, type UploadUserFile } from 'element-plus'
import {
  Document, Plus, Search, View, Edit, Delete, Upload, Picture, Delete as DeleteIcon
} from '@element-plus/icons-vue'
import { medicalCaseApi, type CaseImage } from '@/api/medical_case'
import { diseaseInfoApi } from '@/api/disease_info'
import { fileRequest } from '@/api/file_request'

// 列表相关
const loading = ref(false)
const caseList = ref<any[]>([])
const searchKeyword = ref('')
const filterDiseaseId = ref<number | null>(null)
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(0)

// 疾病选项
const diseaseOptions = ref<any[]>([])

// 对话框相关
const showDialog = ref(false)
const showDetailDialog = ref(false)
const dialogTitle = ref('')
const isEdit = ref(false)
const currentCase = ref<any>(null)
const submitting = ref(false)
const detailLabelStyle: CSSProperties = {
  minWidth: '100px',
  whiteSpace: 'nowrap',
  paddingRight: '12px',
  fontWeight: '500',
  color: '#606266'
}
const detailContentStyle: CSSProperties = {
  wordBreak: 'break-word',
  paddingLeft: '12px'
}

type RawCaseImage = Partial<CaseImage> & {
  object_key?: string
  objectKey?: string
  objectkey?: string
  name?: string
  url?: string
}

const extractObjectKey = (img: RawCaseImage | null | undefined): string => {
  if (!img) return ''
  return (
    img.objectKey ||
    img.object_key ||
    img.objectkey ||
    img.name ||
    ''
  )
}

const resolveCaseImageUrl = (img: RawCaseImage | null | undefined): string => {
  if (!img) return ''
  if (img.url) return img.url
  const bucket = img.bucket
  const key = extractObjectKey(img)
  if (bucket && key) {
    return fileRequest.getFileUrl(bucket, key)
  }
  return ''
}

const normalizeCaseImages = (images?: RawCaseImage[]): CaseImage[] => {
  if (!images || !Array.isArray(images)) return []
  return images.map((img) => {
    const objectKey = extractObjectKey(img)
    const normalized = {
      ...(img as Record<string, any>),
      bucket: img.bucket || '',
      objectKey,
      object_key: objectKey
    }

    return {
      ...normalized,
      url: resolveCaseImageUrl(normalized)
    } as CaseImage & Record<string, any>
  })
}

// 表单相关
const formRef = ref<FormInstance>()
const form = ref({
  id: undefined as number | undefined,
  diseaseId: undefined as number | undefined,
  caseTitle: '',
  visitDate: undefined as string | undefined,
  hospital: undefined as string | undefined,
  patientAge: undefined as number | undefined,
  patientGender: undefined as string | undefined,
  affectedArea: undefined as string | undefined,
  severityLevel: undefined as string | undefined,
  chiefComplaint: undefined as string | undefined,
  presentIllness: undefined as string | undefined,
  pastHistory: undefined as string | undefined,
  physicalExamination: undefined as string | undefined,
  labResults: undefined as string | undefined,
  imagingResults: undefined as string | undefined,
  symptomDescription: undefined as string | undefined,
  diagnosis: undefined as string | undefined,
  treatmentGiven: undefined as string | undefined,
  treatmentCost: undefined as number | undefined,
  treatmentOutcome: undefined as string | undefined,
  followupNotes: undefined as string | undefined,
  dataSource: undefined as string | undefined,
  images: [] as CaseImage[]
})

// 图片上传相关
const uploadingImages = ref(false)
const imageList = ref<UploadUserFile[]>([])
const caseImages = ref<CaseImage[]>([])
const processedFileUids = new Set<string | number>() // 记录已处理的文件UID

const formRules: FormRules = {
  diseaseId: [
    { required: true, message: '请选择关联的疾病', trigger: 'change' }
  ],
  caseTitle: [
    { required: true, message: '请输入病历标题', trigger: 'blur' }
  ]
}

// 图片上传处理
const handleImagesUpload = async (files: File[]) => {
  if (files.length === 0) return

  uploadingImages.value = true
  try {
    const result = await medicalCaseApi.uploadImages(files)

    // 先清除临时添加的文件项（status为'ready'的），并从Set中移除它们的UID
    imageList.value.forEach(item => {
      if (item.status === 'ready' && item.uid) {
        processedFileUids.delete(item.uid)
      }
    })
    imageList.value = imageList.value.filter(item => item.status !== 'ready')

    const normalized = normalizeCaseImages(result.images as RawCaseImage[])

    normalized.forEach((img) => {
      const newUid = Date.now() + Math.random()
      caseImages.value.push(img)
      imageList.value.push({
        name: extractObjectKey(img),
        url: img.url,
        uid: newUid,
        status: 'success'
      })
      processedFileUids.add(newUid)
    })

    form.value.images = [...caseImages.value]
    ElMessage.success(`成功上传 ${files.length} 张图片`)
  } catch (error: any) {
    // 上传失败时也要清除临时文件项，并从Set中移除它们的UID
    imageList.value.forEach(item => {
      if (item.status === 'ready' && item.uid) {
        processedFileUids.delete(item.uid)
      }
    })
    imageList.value = imageList.value.filter(item => item.status !== 'ready')
    ElMessage.error(error.message || '图片上传失败')
  } finally {
    uploadingImages.value = false
  }
}

// 删除图片
const handleRemoveImage = (file: UploadFile) => {
  const imageIndex = imageList.value.findIndex(item => item.uid === file.uid)
  if (imageIndex === -1) return

  imageList.value.splice(imageIndex, 1)
  caseImages.value.splice(imageIndex, 1)
  form.value.images = [...caseImages.value]

  if (file.uid) {
    processedFileUids.delete(file.uid)
  }
}

// 自定义上传请求
const customUploadRequest: UploadProps['httpRequest'] = (options) => {
  // 不立即上传，而是收集文件
  return {} as any
}

// 处理文件改变（批量上传）
const handleFileChange: UploadProps['onChange'] = async (file, fileList) => {
  // 过滤出新添加且未处理的文件
  const newFiles: File[] = []
  fileList.forEach(item => {
    if (item.raw && item.status === 'ready' && item.uid && !processedFileUids.has(item.uid)) {
      newFiles.push(item.raw)
      processedFileUids.add(item.uid) // 标记为已处理
    }
  })

  if (newFiles.length > 0) {
    await handleImagesUpload(newFiles)
  }
}

// 加载疾病选项
const loadDiseaseOptions = async () => {
  try {
    const res = await diseaseInfoApi.getOptions()
    diseaseOptions.value = res
  } catch (error: any) {
    console.error('获取疾病选项失败:', error)
  }
}

// 加载病历列表
const loadCaseList = async () => {
  loading.value = true
  try {
    const params: any = {
      page: currentPage.value,
      size: pageSize.value,
      keyword: searchKeyword.value
    }

    if (filterDiseaseId.value) {
      params.disease_id = filterDiseaseId.value
    }

    const res = await medicalCaseApi.getList(params)
    caseList.value = res.list
    total.value = res.total
  } catch (error: any) {
    ElMessage.error(error.message || '获取病历列表失败')
  } finally {
    loading.value = false
  }
}

// 显示创建对话框
const showCreateDialog = () => {
  isEdit.value = false
  dialogTitle.value = '添加病历案例'
  form.value = {
    id: undefined,
    diseaseId: undefined,
    caseTitle: '',
    visitDate: undefined,
    hospital: undefined,
    patientAge: undefined,
    patientGender: undefined,
    affectedArea: undefined,
    severityLevel: undefined,
    chiefComplaint: undefined,
    presentIllness: undefined,
    pastHistory: undefined,
    physicalExamination: undefined,
    labResults: undefined,
    imagingResults: undefined,
    symptomDescription: undefined,
    diagnosis: undefined,
    treatmentGiven: undefined,
    treatmentCost: undefined,
    treatmentOutcome: undefined,
    followupNotes: undefined,
    dataSource: undefined,
    images: []
  }
  imageList.value = []
  caseImages.value = []
  processedFileUids.clear() // 清空已处理文件记录
  showDialog.value = true
}

// 查看病历
const viewCase = async (row: any) => {
  try {
    const res = await medicalCaseApi.getDetail(row.id)
    const normalizedImages = normalizeCaseImages(res.images as RawCaseImage[])
    const normalizedImageUrls = normalizeCaseImages(res.imageUrls as RawCaseImage[])

    currentCase.value = {
      ...res,
      images: normalizedImages.length > 0 ? normalizedImages : normalizedImageUrls,
      imageUrls: normalizedImageUrls
    }
    showDetailDialog.value = true
  } catch (error: any) {
    ElMessage.error(error.message || '获取病历详情失败')
  }
}

// 编辑病历
const editCase = async (row: any) => {
  try {
    const res = await medicalCaseApi.getDetail(row.id)
    isEdit.value = true
    dialogTitle.value = '编辑病历案例'
    const normalizedImages = normalizeCaseImages(res.images as RawCaseImage[])
    const normalizedImageUrls = normalizeCaseImages(res.imageUrls as RawCaseImage[])
    const baseImages = normalizedImages.length > 0 ? normalizedImages : normalizedImageUrls

    form.value = {
      id: res.id,
      diseaseId: res.diseaseId,
      caseTitle: res.caseTitle,
      visitDate: res.visitDate,
      hospital: res.hospital,
      patientAge: res.patientAge,
      patientGender: res.patientGender,
      affectedArea: res.affectedArea,
      severityLevel: res.severityLevel,
      chiefComplaint: res.chiefComplaint,
      presentIllness: res.presentIllness,
      pastHistory: res.pastHistory,
      physicalExamination: res.physicalExamination,
      labResults: res.labResults,
      imagingResults: res.imagingResults,
      symptomDescription: res.symptomDescription,
      diagnosis: res.diagnosis,
      treatmentGiven: res.treatmentGiven,
      treatmentCost: res.treatmentCost,
      treatmentOutcome: res.treatmentOutcome,
      followupNotes: res.followupNotes,
      dataSource: res.dataSource,
      images: baseImages
    }

    // 加载已有图片 - 确保 caseImages 和 imageList 从同一数据源构建
    processedFileUids.clear() // 清空已处理文件记录
    caseImages.value = baseImages.map(img => ({ ...img }))
    form.value.images = [...caseImages.value]

    imageList.value = baseImages.map((img, index) => {
      const uid = Date.now() + index
      processedFileUids.add(uid)
      return {
        name: extractObjectKey(img),
        url: img.url,
        uid,
        status: 'success'
      }
    })

    showDialog.value = true
  } catch (error: any) {
    ElMessage.error(error.message || '获取病历详情失败')
  }
}

// 删除病历
const deleteCase = (row: any) => {
  ElMessageBox.confirm(
    `确定要删除病历"${row.caseTitle}"吗？`,
    '删除确认',
    {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    }
  ).then(async () => {
    try {
      await medicalCaseApi.delete(row.id)
      ElMessage.success('删除成功')
      loadCaseList()
    } catch (error: any) {
      ElMessage.error(error.message || '删除失败')
    }
  }).catch(() => {})
}

// 提交表单
const handleSubmit = async () => {
  if (!formRef.value) return

  await formRef.value.validate(async (valid) => {
    if (!valid) return

    submitting.value = true
    try {
      if (isEdit.value) {
        await medicalCaseApi.update(form.value.id!, form.value)
        ElMessage.success('更新成功')
      } else {
        await medicalCaseApi.create(form.value)
        ElMessage.success('创建成功')
      }
      showDialog.value = false
      loadCaseList()
    } catch (error: any) {
      ElMessage.error(error.message || '操作失败')
    } finally {
      submitting.value = false
    }
  })
}

// 分页处理
const handleSizeChange = () => {
  currentPage.value = 1
  loadCaseList()
}

const handleCurrentChange = () => {
  loadCaseList()
}

const getSeverityTag = (level: string) => {
  const map: any = {
    '轻度': 'success',
    '中度': 'warning',
    '重度': 'danger',
    '严重': 'danger'
  }
  return map[level] || 'info'
}

const formatDate = (dateStr: string) => {
  if (!dateStr) return '-'
  const date = new Date(dateStr)
  const year = date.getFullYear()
  const month = String(date.getMonth() + 1).padStart(2, '0')
  const day = String(date.getDate()).padStart(2, '0')
  const hours = String(date.getHours()).padStart(2, '0')
  const minutes = String(date.getMinutes()).padStart(2, '0')
  return `${year}-${month}-${day} ${hours}:${minutes}`
}

// 初始化
onMounted(() => {
  loadDiseaseOptions()
  loadCaseList()
})
</script>

<style scoped>
.disease-case-management {
  padding: 20px;
}

.page-header {
  margin-bottom: 24px;
}

.page-title {
  display: flex;
  align-items: center;
  font-size: 24px;
  font-weight: 600;
  color: #2c3e50;
  margin: 0 0 8px 0;
}

.title-icon {
  margin-right: 12px;
  font-size: 28px;
  color: #e6a23c;
}

.page-subtitle {
  color: #64748b;
  font-size: 14px;
  margin: 0;
}

.action-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding: 16px;
  background: #fff;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
}

.right-actions {
  display: flex;
  align-items: center;
}

.case-list {
  background: #fff;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
}

.pagination-wrapper {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
}

.case-detail {
  padding: 10px 0;
}

/* 强制设置描述列表标签宽度 */
.case-detail :deep(.el-descriptions__label) {
  min-width: 100px !important;
  width: 100px !important;
  max-width: 100px !important;
}

.detail-value {
  color: #303133;
  font-weight: 400;
}

.detail-text {
  color: #303133;
  line-height: 1.6;
  white-space: pre-wrap;
  word-break: break-word;
}

/* 图片上传相关样式 */
.images-upload-container {
  width: 100%;
}

.upload-tip {
  font-size: 12px;
  color: #909399;
  margin-top: 8px;
  line-height: 1.5;
}

.detail-images {
  display: flex;
  flex-wrap: wrap;
  padding: 8px 0;
  align-content: flex-start;
  max-height: 320px;
  overflow-y: auto;
}

:deep(.el-upload--picture-card) {
  width: 100px;
  height: 100px;
}

:deep(.el-upload-list--picture-card .el-upload-list__item) {
  width: 100px;
  height: 100px;
}

</style>

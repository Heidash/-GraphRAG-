# MD5: auto_generated
"""
【版权提醒】GJQ·羊°羊小栈 2025 ©；Author＝Y·Y 小栈
识别码: KGZ-24FC22 | 发布时刻：14:02:07 · 2025年11月11日

原创系统，严禁二销；配套视频/文档不可二次发布。
如有侵权，请立即停止，并按《羊羊小栈系统版权声明》承担责任与损失。
"""

"""
Word文档生成工具
用于生成医疗问诊记录Word文档
"""

import os
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from docx.oxml.ns import qn
from datetime import datetime


class WordGenerator:
    """Word文档生成器"""

    def __init__(self, font_path=None):
        """
        初始化Word生成器

        Args:
            font_path: 字体文件路径，默认使用微软雅黑
        """
        self.font_path = font_path or '/Users/guojianqiang/Documents/project/medical-graphrag-web/web-flask/utils/font/MSYH.TTC'
        self.font_name = '微软雅黑'

    def create_medical_consultation_report(self, consultation_data: dict, output_path: str) -> dict:
        """
        创建医疗问诊记录Word文档

        Args:
            consultation_data: 问诊数据字典，包含以下字段：
                - patient_name: 患者姓名
                - patient_gender: 性别
                - patient_age: 年龄
                - chief_complaint: 主诉
                - present_illness: 现病史
                - past_history: 既往史
                - allergy_history: 过敏史
                - family_history: 家族史
                - physical_examination: 体格检查
                - auxiliary_examination: 辅助检查
                - diagnosis: 初步诊断
                - treatment_plan: 治疗方案
                - medical_advice: 医嘱
                - consultation_summary: 问诊小结
            output_path: 输出文件路径

        Returns:
            dict: {"success": True/False, "file_path": "...", "error": "..."}
        """
        try:
            doc = Document()

            # 设置文档默认字体
            doc.styles['Normal'].font.name = self.font_name
            doc.styles['Normal']._element.rPr.rFonts.set(qn('w:eastAsia'), self.font_name)

            # 标题
            title = doc.add_heading('医疗问诊记录', 0)
            title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
            self._set_font(title.runs[0], self.font_name, 22, bold=True)

            # 生成时间
            time_para = doc.add_paragraph()
            time_para.alignment = WD_PARAGRAPH_ALIGNMENT.RIGHT
            time_run = time_para.add_run(f'生成时间: {datetime.now().strftime("%Y年%m月%d日 %H:%M:%S")}')
            self._set_font(time_run, self.font_name, 10, color=RGBColor(128, 128, 128))

            doc.add_paragraph()  # 空行

            # 基本信息
            self._add_section_title(doc, '一、基本信息')
            info_items = []
            if consultation_data.get('patient_name'):
                info_items.append(f"姓名: {consultation_data['patient_name']}")
            if consultation_data.get('patient_gender'):
                info_items.append(f"性别: {consultation_data['patient_gender']}")
            if consultation_data.get('patient_age'):
                info_items.append(f"年龄: {consultation_data['patient_age']}")

            if info_items:
                info_para = doc.add_paragraph('    ' + '    '.join(info_items))
                self._set_font(info_para.runs[0], self.font_name, 11)
            else:
                self._add_content(doc, '    患者基本信息未在问诊中提及')

            doc.add_paragraph()

            # 主诉
            self._add_section_title(doc, '二、主诉')
            self._add_content(doc, consultation_data.get('chief_complaint') or '未记录')

            # 现病史
            self._add_section_title(doc, '三、现病史')
            self._add_content(doc, consultation_data.get('present_illness') or '未记录')

            # 既往史
            self._add_section_title(doc, '四、既往史')
            self._add_content(doc, consultation_data.get('past_history') or '未记录')

            # 过敏史
            self._add_section_title(doc, '五、过敏史')
            self._add_content(doc, consultation_data.get('allergy_history') or '无药物及食物过敏史')

            # 家族史
            if consultation_data.get('family_history'):
                self._add_section_title(doc, '六、家族史')
                self._add_content(doc, consultation_data['family_history'])

            # 体格检查
            if consultation_data.get('physical_examination'):
                self._add_section_title(doc, '七、体格检查')
                self._add_content(doc, consultation_data['physical_examination'])

            # 辅助检查
            if consultation_data.get('auxiliary_examination'):
                self._add_section_title(doc, '八、辅助检查')
                self._add_content(doc, consultation_data['auxiliary_examination'])

            # 初步诊断
            self._add_section_title(doc, '九、初步诊断')
            self._add_content(doc, consultation_data.get('diagnosis') or '待进一步检查明确诊断', bold=True)

            # 治疗方案
            self._add_section_title(doc, '十、治疗方案')
            self._add_content(doc, consultation_data.get('treatment_plan') or '请遵医嘱')

            # 医嘱
            self._add_section_title(doc, '十一、医嘱')
            self._add_content(doc, consultation_data.get('medical_advice') or '请按时复诊')

            # 问诊小结
            if consultation_data.get('consultation_summary'):
                doc.add_page_break()  # 新页
                self._add_section_title(doc, '问诊小结')
                self._add_content(doc, consultation_data['consultation_summary'])

            # 页脚说明
            doc.add_paragraph()
            doc.add_paragraph()
            footer = doc.add_paragraph()
            footer.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
            footer_run = footer.add_run('本问诊记录由AI智能问答系统自动生成，仅供参考，不能替代医生的专业诊断\n请以实际就诊医生的诊断和建议为准')
            self._set_font(footer_run, self.font_name, 9, color=RGBColor(150, 150, 150), italic=True)

            # 保存文档
            doc.save(output_path)

            return {
                'success': True,
                'file_path': output_path
            }

        except Exception as e:
            print(f"[错误] 生成Word文档失败: {str(e)}")
            import traceback
            traceback.print_exc()
            return {
                'success': False,
                'error': str(e)
            }

    def _add_section_title(self, doc, title_text: str):
        """添加章节标题"""
        para = doc.add_paragraph()
        run = para.add_run(title_text)
        self._set_font(run, self.font_name, 14, bold=True, color=RGBColor(0, 102, 204))
        para.paragraph_format.space_before = Pt(12)
        para.paragraph_format.space_after = Pt(6)

    def _add_content(self, doc, content: str, bold=False, italic=False):
        """添加正文内容"""
        para = doc.add_paragraph()
        para.paragraph_format.line_spacing = 1.5  # 1.5倍行距
        para.paragraph_format.first_line_indent = Inches(0.25)  # 首行缩进

        run = para.add_run(f'    {content}')
        self._set_font(run, self.font_name, 11, bold=bold, italic=italic)

    def _set_font(self, run, font_name: str, size: int = 11, bold=False, italic=False, color=None):
        """设置字体样式"""
        run.font.name = font_name
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.italic = italic
        if color:
            run.font.color.rgb = color
        # 设置中文字体
        run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)


# 创建全局实例
word_generator = WordGenerator()

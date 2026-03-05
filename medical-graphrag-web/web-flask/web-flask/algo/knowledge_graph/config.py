# MD5: d5aea0a0783223c023213c3675e81f6f
"""
版权所有 © 2025 羊羊小栈 (GJQ)
识别码: KGZ-291724

作者：羊羊小栈
时间：2025-10-01 15:44:01

本系统为原创作品，禁止二次销售！禁止将系统对应的视频、文档进行二次发布！
违者需立即停止侵权行为，并按照【羊羊小栈系统版权声明及保护条款】中规定数额进行赔偿，并承担相应法律责任。
"""

"""
疾病知识图谱配置
"""
import os

# Neo4j数据库配置
NEO4J_URI = "bolt://localhost:7687" #os.getenv('NEO4J_URI', 'bolt://localhost:7687')
NEO4J_USER = "neo4j" #os.getenv('NEO4J_USER', 'neo4j')
NEO4J_PASSWORD = "neo4j123" #os.getenv('NEO4J_PASSWORD', 'neo4j123')
NEO4J_BROWSER_URL = os.getenv('NEO4J_BROWSER_URL', 'http://localhost:7474/browser/')

# # 节点类型定义
# NODE_TYPES = [
#     'Disease',           # 疾病
#     'Symptom',           # 症状
#     'BodyPart',          # 身体部位/器官系统
#     'Pathogen',          # 病原体
#     'Drug',              # 药物
#     'Treatment',         # 治疗方法（非药物治疗）
#     'Examination',       # 检查项目
#     'Complication',      # 并发症
#     'RiskFactor',        # 危险因素
#     'Department',        # 科室
#     'Document',          # 文档
#     'TimePoint'          # 时间点
# ]

# # 关系类型定义
# RELATIONSHIP_TYPES = [
#     'SHOWS_SYMPTOM',     # 疾病表现症状
#     'AFFECTS',           # 疾病影响/累及身体部位
#     'CAUSED_BY',         # 疾病由病原体引起
#     'TREATED_BY',        # 用治疗方法治疗
#     'USES_DRUG',         # 使用药物
#     'REQUIRES_EXAM',     # 需要检查
#     'LEADS_TO',          # 导致/引发并发症
#     'RISK_FACTOR',       # 危险因素
#     'BELONGS_TO',        # 属于科室
#     'DOCUMENTED_IN',     # 记录于文档
#     'OCCURS_AT',         # 发生于时间
#     'RELATED_TO'         # 通用相关关系
# ]

# # 关系类型中文名称映射
# RELATIONSHIP_NAMES = {
#     'SHOWS_SYMPTOM': '表现症状',
#     'AFFECTS': '影响/累及',
#     'CAUSED_BY': '由...引起',
#     'TREATED_BY': '治疗方法',
#     'USES_DRUG': '使用药物',
#     'REQUIRES_EXAM': '需要检查',
#     'LEADS_TO': '导致/引发',
#     'RISK_FACTOR': '危险因素',
#     'BELONGS_TO': '属于科室',
#     'DOCUMENTED_IN': '记录于',
#     'OCCURS_AT': '发生时间',
#     'RELATED_TO': '相关'
# }

# # 节点类型中文名称映射
# NODE_NAMES = {
#     'Disease': '疾病',
#     'Symptom': '症状',
#     'BodyPart': '身体部位',
#     'Pathogen': '病原体',
#     'Drug': '药物',
#     'Treatment': '治疗方法',
#     'Examination': '检查项目',
#     'Complication': '并发症',
#     'RiskFactor': '危险因素',
#     'Department': '科室',
#     'Document': '文档',
#     'TimePoint': '时间点'
# }

# # 节点类型颜色配置（用于图表可视化）
# NODE_COLORS = {
#     'Disease': '#ee6666',       # 红色 - 疾病
#     'Symptom': '#fac858',       # 黄色 - 症状
#     'BodyPart': '#73c0de',      # 青色 - 身体部位
#     'Pathogen': '#fc8452',      # 橙色 - 病原体
#     'Drug': '#9a60b4',          # 紫色 - 药物
#     'Treatment': '#5470c6',     # 蓝色 - 治疗方法
#     'Examination': '#ea7ccc',   # 粉色 - 检查项目
#     'Complication': '#d48265',  # 棕红色 - 并发症
#     'RiskFactor': '#3ba272',    # 深绿 - 危险因素
#     'Department': '#ca8622',    # 棕色 - 科室
#     'Document': '#8c564b',      # 褐色 - 文档
#     'TimePoint': '#e377c2'      # 浅紫 - 时间点
# }

# # 节点类型属性定义（用于LLM提取指导）
# # 所有节点统一使用 name（必须）和 description（可选）两个属性
# # description 字段用于存储节点的详细描述信息，LLM 可以从中理解节点内容
# NODE_PROPERTIES = {
#     'Disease': ['name', 'description'],
#     'Symptom': ['name', 'description'],
#     'BodyPart': ['name', 'description'],
#     'Pathogen': ['name', 'description'],
#     'Drug': ['name', 'description'],
#     'Treatment': ['name', 'description'],
#     'Examination': ['name', 'description'],
#     'Complication': ['name', 'description'],
#     'RiskFactor': ['name', 'description'],
#     'Department': ['name', 'description'],
#     'Document': ['name', 'description'],
#     'TimePoint': ['name', 'description']
# } 



# 节点类型定义

NODE_TYPES = [
    'LandscapeGene',         # 景观基因
    'EcologicalElement',     # 生态要素
    'ArchitecturalGene',     # 建筑基因
    'MaterialObject',        # 物质材质
    'SemanticConcept',       # 语义概念
    'DesignConstraint',      # 设计约束
    'AIGCPrompt',            # AI提示词参数
    'SiteContext',           # 场地环境
    'HistoricalEvent',       # 历史事件
    'Document',              # 文档来源
    'TimePoint',             # 时间点
]

# 关系类型定义

RELATIONSHIP_TYPES = [
    'REVEALS',           # 揭示
    'CONSTRAINS',        # 约束
    'METAPHORIZES',      # 隐喻
    'ENCAPSULATES',      # 封装
    'LOCATED_IN',        # 位于
    'EVOLVED_FROM',      # 演变
    'DOCUMENTED_IN',     # 记录于
    'OCCURS_AT',         # 发生时间
    'RELATED_TO',        # 通用相关关系
]

# 关系类型中文名称映射

RELATIONSHIP_NAMES = {
    'REVEALS': '揭示场所精神',
    'CONSTRAINS': '约束设计参数',
    'METAPHORIZES': '语义/文化转译',
    'ENCAPSULATES': '封装提示词',
    'LOCATED_IN': '物理/地理位置',
    'EVOLVED_FROM': '基因演变自',
    'DOCUMENTED_IN': '文献记载于',
    'OCCURS_AT': '发生时间',
    'RELATED_TO': '相关'
}

# 节点类型中文名称映射

NODE_NAMES = {
    'LandscapeGene': '景观基因',
    'EcologicalElement': '生态要素',
    'ArchitecturalGene': '建筑基因',
    'MaterialObject': '物质材质',
    'SemanticConcept': '语义概念',
    'DesignConstraint': '设计约束',
    'AIGCPrompt': 'AI提示词参数',
    'SiteContext': '场地环境',
    'HistoricalEvent': '历史事件',
    'Document': '文档来源',
    'TimePoint': '时间点',
}

# 节点类型颜色配置（用于图表可视化）

NODE_COLORS = {
    'LandscapeGene': '#ca8622',         # 赭石 - 景观基因
    'EcologicalElement': '#3ba272',     # 绿色 - 生态要素
    'ArchitecturalGene': '#d48265',     # 砖红 - 建筑基因
    'MaterialObject': '#73c0de',        # 青色 - 物质/青瓷
    'SemanticConcept': '#9a60b4',       # 紫色 - 抽象语义
    'DesignConstraint': '#ee6666',       # 红色 - 核心约束
    'AIGCPrompt': '#fac858',            # 金色 - 生成参数
    'SiteContext': '#5470c6',           # 蓝色 - 场地
    'HistoricalEvent': '#fc8452',       # 橙色 - 历史
    'Document': '#8c564b',              # 褐色 - 文献
    'TimePoint': '#e377c2'              # 浅紫 - 时间
}

# 节点类型属性定义（用于LLM提取指导）
# 所有节点统一使用 name（必须）和 description（可选）两个属性
# description 字段用于存储节点的详细描述信息，LLM 可以从中理解节点内容

NODE_PROPERTIES = {
    'LandscapeGene': ['name', 'description'],
    'EcologicalElement': ['name', 'description'],
    'ArchitecturalGene': ['name', 'description'],
    'MaterialObject': ['name', 'description'],
    'SemanticConcept': ['name', 'description'],
    'DesignConstraint': ['name', 'description'],
    'AIGCPrompt': ['name', 'description'],
    'SiteContext': ['name', 'description'],
    'HistoricalEvent': ['name', 'description'],
    'Document': ['name', 'description'],
    'TimePoint': ['name', 'description']
}
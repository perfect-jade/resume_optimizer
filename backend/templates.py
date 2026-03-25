# 简历模板库
from typing import Dict, List
from enum import Enum


class TemplateStyle(Enum):
    MODERN = "modern"
    PROFESSIONAL = "professional"
    CREATIVE = "creative"
    MINIMALIST = "minimalist"
    TECHNICAL = "technical"


class ResumeTemplate:
    def __init__(self, template_id: str, name: str, style: TemplateStyle,
                 description: str, structure: Dict, sample_content: str):
        self.template_id = template_id
        self.name = name
        self.style = style
        self.description = description
        self.structure = structure  # 模板结构定义
        self.sample_content = sample_content  # 示例内容


# 模板库定义
TEMPLATE_LIBRARY: Dict[str, ResumeTemplate] = {
    "modern": ResumeTemplate(
        template_id="modern",
        name="现代简约",
        style=TemplateStyle.MODERN,
        description="适合互联网、科技公司，简洁明了，突出技能和项目经验",
        structure={
            "sections": [
                {"id": "header", "name": "个人信息", "required": True, "order": 1},
                {"id": "summary", "name": "个人简介", "required": True, "order": 2},
                {"id": "experience", "name": "工作经历", "required": True, "order": 3},
                {"id": "skills", "name": "专业技能", "required": True, "order": 4},
                {"id": "education", "name": "教育背景", "required": True, "order": 5},
                {"id": "projects", "name": "项目经验", "required": False, "order": 6}
            ],
            "format": {
                "font": "微软雅黑/Arial",
                "header_style": "bold_centered",
                "list_style": "bullet_points",
                "spacing": "1.5_lines"
            }
        },
        sample_content="""姓名：张三
电话：138-0000-0000 | 邮箱：zhangsan@email.com | LinkedIn：linkedin.com/in/zhangsan

个人简介
5年全栈开发经验，擅长Python和JavaScript，具备丰富的大型系统架构设计能力。热衷于技术创新，曾主导多个千万级用户产品的研发，在性能优化和团队管理方面有突出表现。

工作经历
高级软件工程师 | ABC科技有限公司
2020.06 - 至今
• 主导公司核心业务系统的微服务架构改造，提升系统可扩展性50%
• 负责团队技术决策，推动引入新技术栈，提升开发效率30%
• 优化核心接口性能，将平均响应时间从200ms降至50ms
• 指导初级工程师，建立代码审查机制，代码质量显著提升

软件工程师 | XYZ互联网公司
2018.07 - 2020.05
• 参与电商平台后端开发，支持双11千万级并发
• 设计并实现消息队列系统，提升系统稳定性
• 编写自动化测试脚本，测试覆盖率提升至85%

专业技能
• 编程语言：Python（精通）、JavaScript（熟练）、Java（了解）
• 框架技术：Django、Flask、React、Vue.js、Spring Boot
• 数据库：MySQL、PostgreSQL、MongoDB、Redis
• 开发工具：Git、Docker、Jenkins、AWS、Linux
• 软技能：团队管理、技术决策、跨部门沟通

教育背景
清华大学 | 计算机科学与技术 | 本科
2014.09 - 2018.06
• GPA：3.8/4.0，专业排名前10%
• 获得国家奖学金、校级优秀毕业生

项目经验
开源项目：分布式任务调度系统
2019.01 - 2019.12
• 独立设计并实现基于Redis的分布式任务调度系统
• 支持任务依赖、失败重试、优先级调度等功能
• GitHub Star 500+，被多家公司采用"""
    ),

    "professional": ResumeTemplate(
        template_id="professional",
        name="专业商务",
        style=TemplateStyle.PROFESSIONAL,
        description="适合传统行业、金融、咨询等，正式规范，强调职业素养",
        structure={
            "sections": [
                {"id": "header", "name": "联系信息", "required": True, "order": 1},
                {"id": "summary", "name": "职业概述", "required": True, "order": 2},
                {"id": "experience", "name": "工作经历", "required": True, "order": 3},
                {"id": "education", "name": "教育背景", "required": True, "order": 4},
                {"id": "skills", "name": "核心技能", "required": True, "order": 5},
                {"id": "certifications", "name": "证书认证", "required": False, "order": 6}
            ],
            "format": {
                "font": "宋体/Times New Roman",
                "header_style": "conservative",
                "list_style": "numbered",
                "spacing": "1.15_lines"
            }
        },
        sample_content="""张三
北京市海淀区中关村大街1号 | 138-0000-0000 | zhangsan@email.com

职业概述
拥有5年财务管理与分析经验，具备扎实的财务专业知识。擅长财务规划、预算管理和风险控制，曾为多家企业提供专业的财务咨询服务。工作严谨细致，责任心强，具有良好的沟通协调能力。

工作经历
高级财务分析师 | 华夏投资集团
2020年8月 - 至今
1. 负责集团年度预算编制与执行监控，管理预算规模超过5亿元
2. 建立财务分析体系，为管理层决策提供数据支持
3. 主导财务流程优化项目，提升工作效率30%
4. 指导团队完成月度财务报告，确保数据准确性
5. 参与重大投资项目的财务评估与风险分析

财务分析师 | 民生银行
2018年7月 - 2020年7月
1. 负责企业客户的财务状况分析与授信评估
2. 编写行业研究报告，为业务拓展提供参考
3. 协助完成银行内部审计与合规检查
4. 参与制定客户财务改善方案

教育背景
北京大学 | 金融学 | 硕士
2016年9月 - 2018年6月
• GPA：3.7/4.0，获得校级奖学金
• 主修课程：公司金融、投资学、财务报表分析

中国人民大学 | 会计学 | 本科
2012年9月 - 2016年6月
• GPA：3.6/4.0，优秀毕业生

核心技能
• 财务分析：精通财务报表分析、现金流管理、成本控制
• 工具软件：熟练使用Excel、SAP、Oracle、Power BI
• 专业证书：注册会计师（CPA）、金融风险管理师（FRM）
• 语言能力：英语六级，具备良好的商务英语能力

证书认证
• 注册会计师（CPA）| 2019年获得
• 金融风险管理师（FRM）| 2020年获得
• 证券从业资格证 | 2018年获得"""
    ),

    "creative": ResumeTemplate(
        template_id="creative",
        name="创意设计",
        style=TemplateStyle.CREATIVE,
        description="适合设计师、创意行业，突出个性和作品，风格活泼",
        structure={
            "sections": [
                {"id": "header", "name": "自我介绍", "required": True, "order": 1},
                {"id": "portfolio", "name": "作品集", "required": True, "order": 2},
                {"id": "experience", "name": "创作经历", "required": True, "order": 3},
                {"id": "skills", "name": "创意技能", "required": True, "order": 4},
                {"id": "education", "name": "教育经历", "required": True, "order": 5},
                {"id": "awards", "name": "获奖经历", "required": False, "order": 6}
            ],
            "format": {
                "font": "方正黑体/Impact",
                "header_style": "creative_bold",
                "list_style": "emoji_bullet",
                "spacing": "1.3_lines"
            }
        },
        sample_content="""✨ 张三 | 视觉设计师 🎨
📍 上海 | 📧 design@zhangsan.com | 🎂 26岁

💡 关于我
充满热情的视觉设计师，拥有4年品牌设计和UI/UX经验。擅长用创意解决商业问题，相信好的设计不仅美观，更要有效。曾为50+品牌提供视觉解决方案，作品多次获得行业认可。

🎨 作品集精选
🌟 某知名电商平台品牌视觉升级 - 主导设计
🌟 国潮奶茶品牌VI系统设计 - 独立完成
🌟 科技公司官网UI设计 - 团队核心成员
🌟 移动应用界面设计 - 获得2024年最佳用户体验奖

✍️ 创作经历
高级视觉设计师 | 创意星球设计公司
2021年至今
💫 负责多个知名品牌的视觉设计项目，服务客户包括互联网、消费品、教育等行业
💫 主导年度品牌设计大赛，挖掘优秀设计人才
💫 建立设计规范体系，提升团队协作效率
💫 创新的设计思维，帮助客户提升品牌影响力40%

UI设计师 | 某科技公司
2019年 - 2021年
🚀 参与多款移动应用的界面设计，用户好评率达95%
🚀 设计图标库和组件库，提升开发效率
🚀 与产品经理紧密配合，优化用户体验流程

🛠️ 创意技能
▫️ 设计软件：Photoshop、Illustrator、Figma、Sketch（精通）
▫️ 动效设计：After Effects、Principle（熟练）
▫️ 3D设计：Cinema 4D、Blender（了解）
▫️ 前端基础：HTML、CSS（了解）
▫️ 软技能：创意思维、沟通表达、团队协作

📚 教育经历
中国美术学院 | 视觉传达设计 | 本科
2015年 - 2019年
• 毕业设计获得校级优秀奖
• 担任设计协会会长，组织多次设计展览

🏆 获奖经历
• 2024年：中国设计智造大奖 - 优秀作品奖
• 2023年：红点概念设计奖 - 入围
• 2022年：站酷年度优秀设计师"""
    ),

    "minimalist": ResumeTemplate(
        template_id="minimalist",
        name="极简主义",
        style=TemplateStyle.MINIMALIST,
        description="极简风格，突出核心信息，适合所有行业",
        structure={
            "sections": [
                {"id": "header", "name": "基本信息", "required": True, "order": 1},
                {"id": "experience", "name": "经历", "required": True, "order": 2},
                {"id": "skills", "name": "技能", "required": True, "order": 3},
                {"id": "education", "name": "教育", "required": True, "order": 4}
            ],
            "format": {
                "font": "Helvetica",
                "header_style": "minimal",
                "list_style": "simple_bullet",
                "spacing": "1.2_lines"
            }
        },
        sample_content="""张三
138-0000-0000 | zhangsan@email.com | 北京

经历

高级软件工程师
ABC科技 | 2020.06 - 至今
- 微服务架构改造
- 团队技术管理
- 性能优化提升
- 代码质量把控

软件工程师
XYZ互联网 | 2018.07 - 2020.05
- 电商平台开发
- 系统性能优化
- 自动化测试

技能

编程：Python, JavaScript, Java
框架：Django, React, Spring
数据库：MySQL, MongoDB, Redis
工具：Git, Docker, Jenkins

教育

清华大学 | 计算机科学与技术 | 2014-2018
本科 | GPA 3.8/4.0"""
    ),

    "technical": ResumeTemplate(
        template_id="technical",
        name="技术专业",
        style=TemplateStyle.TECHNICAL,
        description="适合研发、工程类岗位，强调技术深度和项目经验",
        structure={
            "sections": [
                {"id": "header", "name": "开发者信息", "required": True, "order": 1},
                {"id": "summary", "name": "技术概述", "required": True, "order": 2},
                {"id": "technical_skills", "name": "技术栈", "required": True, "order": 3},
                {"id": "experience", "name": "开发经历", "required": True, "order": 4},
                {"id": "projects", "name": "开源项目", "required": False, "order": 5},
                {"id": "education", "name": "技术教育", "required": True, "order": 6}
            ],
            "format": {
                "font": "Consolas/Monaco",
                "header_style": "code_style",
                "list_style": "code_bullet",
                "spacing": "1.4_lines"
            }
        },
        sample_content="""// 开发者信息
Name: 张三 (zhangsan-dev)
Email: zhangsan@dev.com
GitHub: github.com/zhangsan-dev
Location: Beijing, China
Available: Yes

// 技术概述
5年全栈开发工程师，专注于高并发系统设计和性能优化。熟练掌握Python、Go、JavaScript等技术栈，在微服务架构、分布式系统、云原生技术方面有深入研究和丰富经验。开源社区活跃贡献者，多个项目Star超过1k。

// 技术栈
Languages: Python(Expert), Go(Senior), JavaScript(Senior), Rust(Intermediate)
Backend: Django, FastAPI, Gin, gRPC, Spring Boot
Frontend: React, Vue.js, TypeScript, Next.js
Database: PostgreSQL, MySQL, MongoDB, Redis, Elasticsearch
Infrastructure: Docker, Kubernetes, Terraform, AWS, GCP
Tools: Git, Jenkins, GitLab CI, Prometheus, Grafana
Architecture: Microservices, Event-Driven, CQRS, Domain-Driven Design

// 开发经历
Senior Backend Engineer | 字节跳动
2020.06 - Present
- 架构设计：设计并实现支撑千万级用户的推荐系统微服务架构
- 性能优化：通过缓存策略和数据库优化，将QPS从10k提升至100k+
- 技术选型：主导技术栈升级，引入Go和gRPC，降低系统延迟30%
- 团队建设：建立技术分享机制，推动团队技术成长
- 开源贡献：主导开源组件开发，GitHub获得2k+ Stars

Backend Developer | 阿里巴巴
2018.07 - 2020.05
- 系统开发：参与双十一交易核心链路开发，支撑百亿级交易
- 中间件：开发分布式消息中间件，提升系统可靠性
- 监控体系：搭建全链路监控系统，故障定位时间缩短70%
- 自动化：实现CI/CD流水线，部署效率提升50%

// 开源项目
```json
{
  "distributed-task-scheduler": {
    "description": "基于Redis的分布式任务调度系统",
    "stars": 2000+,
    "contributors": 50+,
    "features": ["任务依赖", "失败重试", "优先级调度", "监控面板"]
  },
  "api-gateway": {
    "description": "高性能API网关",
    "stars": 1500+,
    "features": ["限流熔断", "负载均衡", "服务发现", "灰度发布"]
  }
}
```

// 技术教育
清华大学 | 计算机科学与技术 | 本科
2014.09 - 2018.06
GPA: 3.8/4.0 | 专业排名前10%
核心课程：数据结构、操作系统、计算机网络、分布式系统"""
    )
}


def get_template(template_id: str) -> ResumeTemplate:
    """获取指定模板"""
    return TEMPLATE_LIBRARY.get(template_id)


def list_templates() -> List[Dict]:
    """列出所有可用模板"""
    return [
        {
            "id": template.template_id,
            "name": template.name,
            "style": template.style.value,
            "description": template.description,
            "sections": [s["name"] for s in template.structure["sections"]]
        }
        for template in TEMPLATE_LIBRARY.values()
    ]


def apply_template(content: str, template_id: str) -> str:
    """应用模板到简历内容"""
    template = get_template(template_id)
    if not template:
        raise ValueError(f"Template {template_id} not found")

    # 解析用户输入的内容
    parsed_sections = parse_resume_content(content)

    # 根据模板结构重新组织内容
    formatted_content = format_content_by_template(parsed_sections, template)

    return formatted_content


def parse_resume_content(content: str) -> Dict[str, List[str]]:
    """智能解析简历内容，提取各个章节"""
    sections = {
        "header": [],
        "summary": [],
        "experience": [],
        "skills": [],
        "education": [],
        "projects": [],
        "certifications": [],
        "portfolio": [],
        "awards": [],
        "technical_skills": []
    }

    # 定义章节关键词映射
    section_keywords = {
        "header": ["姓名", "名字", "联系", "电话", "邮箱", "地址", "个人", "简介"],
        "summary": ["个人简介", "自我介绍", "职业概述", "技术概述", "关于", "简介"],
        "experience": ["工作经历", "工作经验", "工作", "经历", "开发经历", "创作经历", "实习"],
        "skills": ["技能", "专业技能", "核心技能", "创意技能", "技术"],
        "education": ["教育背景", "学历", "教育", "学习", "专业", "毕业"],
        "projects": ["项目", "项目经验", "开源项目", "作品"],
        "certifications": ["证书", "认证", "资格", "证书认证"],
        "portfolio": ["作品", "作品集", "设计"],
        "awards": ["获奖", "荣誉", "奖项", "成就"],
        "technical_skills": ["技术栈", "编程", "语言", "框架", "数据库"]
    }

    lines = content.strip().split('\n')
    current_section = "header"
    section_buffer = []

    for line in lines:
        stripped_line = line.strip()

        if not stripped_line:
            if section_buffer:
                sections[current_section].extend(section_buffer)
                section_buffer = []
            continue

        # 检测是否是新的章节标题
        is_new_section = False
        for section_name, keywords in section_keywords.items():
            if any(keyword in stripped_line for keyword in keywords):
                # 保存当前章节内容
                if section_buffer:
                    sections[current_section].extend(section_buffer)
                    section_buffer = []
                current_section = section_name
                sections[current_section].append(stripped_line)  # 保存标题
                is_new_section = True
                break

        if not is_new_section:
            section_buffer.append(stripped_line)

    # 保存最后一个章节
    if section_buffer:
        sections[current_section].extend(section_buffer)

    return sections


def format_content_by_template(parsed_sections: Dict[str, List[str]], template: ResumeTemplate) -> str:
    """根据模板结构格式化内容"""
    result_lines = []

    # 获取模板的章节顺序
    template_sections = sorted(template.structure["sections"], key=lambda x: x["order"])

    # 章节名称映射
    section_name_map = {
        "header": "个人信息",
        "summary": "个人简介",
        "experience": "工作经历",
        "skills": "专业技能",
        "education": "教育背景",
        "projects": "项目经验",
        "certifications": "证书认证",
        "portfolio": "作品集",
        "awards": "获奖经历",
        "technical_skills": "技术栈"
    }

    # 获取模板的列表样式
    list_style = template.format.get("list_style", "bullet_points")
    bullet_char = get_bullet_char(list_style, template.style.value)

    # 按模板顺序组织内容
    for section in template_sections:
        section_id = section["id"]
        section_name = section["name"]
        section_content = parsed_sections.get(section_id, [])

        if not section_content:
            continue

        # 添加章节标题
        result_lines.append("")
        result_lines.append(section_name)
        result_lines.append("")

        # 格式化章节内容
        for i, line in enumerate(section_content):
            # 跳过标题行（如果内容的第一行就是章节名称）
            if i == 0 and any(
                    keyword in line for keyword in ["姓名", "联系", "工作", "技能", "教育", "项目", "证书", "作品", "获奖", "技术"]):
                continue

            # 格式化列表项
            if line.strip():
                # 检测是否已经是列表项
                if line.startswith(('•', '-', '*', '1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.', '9.')):
                    result_lines.append(f"  {line}")
                # 检测是否是日期或公司信息（不添加列表符号）
                elif any(
                        pattern in line for pattern in ['|', '20', '19', '18', '17', '16', '15', '14', '至今', '年', '月']):
                    result_lines.append(f"  {line}")
                else:
                    result_lines.append(f"  {bullet_char} {line}")

    # 清理空行
    result_lines = [line for line in result_lines if line.strip() or (i > 0 and result_lines[i - 1].strip())]

    return '\n'.join(result_lines)


def get_bullet_char(list_style: str, template_style: str) -> str:
    """根据模板样式获取列表符号"""
    if template_style == "creative":
        return "▫️"
    elif template_style == "professional":
        return "•"
    elif template_style == "technical":
        return "-"
    elif list_style == "numbered":
        return "•"
    else:
        return "•"


def format_with_default_structure(content: str) -> str:
    """使用默认结构格式化内容（当没有选择模板时）"""
    parsed_sections = parse_resume_content(content)

    result_lines = []

    # 默认章节顺序
    default_sections = [
        ("header", "个人信息"),
        ("summary", "个人简介"),
        ("experience", "工作经历"),
        ("skills", "专业技能"),
        ("education", "教育背景"),
        ("projects", "项目经验"),
        ("certifications", "证书认证")
    ]

    for section_id, section_name in default_sections:
        section_content = parsed_sections.get(section_id, [])

        if not section_content:
            continue

        # 添加章节标题
        result_lines.append("")
        result_lines.append(section_name)
        result_lines.append("")

        # 格式化内容
        for i, line in enumerate(section_content):
            # 跳过标题行
            if i == 0 and any(keyword in line for keyword in ["姓名", "联系", "工作", "技能", "教育", "项目", "证书"]):
                continue

            if line.strip():
                # 检测是否已经是列表项
                if line.startswith(('•', '-', '*')):
                    result_lines.append(f"  {line}")
                # 检测是否是日期或公司信息
                elif any(
                        pattern in line for pattern in ['|', '20', '19', '18', '17', '16', '15', '14', '至今', '年', '月']):
                    result_lines.append(f"  {line}")
                else:
                    result_lines.append(f"  • {line}")

    # 清理空行
    result_lines = [line for line in result_lines if line.strip()]

    return '\n'.join(result_lines)

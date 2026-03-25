from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import ollama
from templates import get_template
from templates import list_templates
from templates import apply_template
from templates import format_with_default_structure

app = FastAPI(title="Resume Optimizer API")

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 数据模型
class OptimizeRequest(BaseModel):
    content: str
    target_position: Optional[str] = None
    focus_area: Optional[str] = None  # 可以是 "skills", "experience", "format", "overall", "summary"
    template_id: Optional[str] = None  # 可选：应用模板


class OptimizationResult(BaseModel):
    original_content: str
    optimized_content: str
    suggestions: list
    improved_sections: list
    score_before: int
    score_after: int


class TemplateRequest(BaseModel):
    content: str
    template_id: str


class TemplateResult(BaseModel):
    original_content: str
    template_content: str
    template_id: str
    template_name: str
    sections: list


class FormatRequest(BaseModel):
    content: str
    template_id: Optional[str] = None


class FormatResult(BaseModel):
    formatted_content: str
    template_used: Optional[str]
    sections_found: list


# 简历评分函数
def calculate_resume_score(resume_text: str) -> int:
    """简化的简历评分算法"""
    score = 60  # 基础分

    # 检查关键词
    keywords = ["经验", "技能", "教育", "项目", "成果", "负责", "实现", "优化", "开发"]
    keyword_count = sum(1 for keyword in keywords if keyword in resume_text)
    score += min(keyword_count * 5, 20)

    # 检查长度
    if len(resume_text) > 200:
        score += 10
    if len(resume_text) > 500:
        score += 10

    # 检查格式
    if "•" in resume_text or "项目" in resume_text:
        score += 5

    return min(score, 100)


def simple_optimize(resume_text: str, focus_area: str = "overall") -> str:
    """简单的规则优化，作为AI优化的后备方案"""
    optimized = resume_text

    # 根据关注领域进行不同的优化
    if focus_area == "skills" or focus_area == "overall":
        # 优化技能描述
        if "熟练" in optimized:
            optimized = optimized.replace("熟练", "精通")
        if "了解" in optimized:
            optimized = optimized.replace("了解", "掌握")

    if focus_area == "experience" or focus_area == "overall":
        # 优化工作经历描述
        if "负责" in optimized:
            optimized = optimized.replace("负责", "主导")
        if "参与" in optimized:
            optimized = optimized.replace("参与", "核心参与")
        if "完成" in optimized:
            optimized = optimized.replace("完成", "成功交付")

    if focus_area == "format" or focus_area == "overall":
        # 确保格式良好
        if "•" not in optimized and len(optimized) > 100:
            lines = optimized.split('\n')
            optimized = '\n'.join([f"• {line}" if line.strip() else line for line in lines])

    if focus_area == "summary" or focus_area == "overall":
        # 如果没有个人简介，添加一个
        if "个人简介" not in optimized and "自我介绍" not in optimized and "关于我" not in optimized:
            # 在开头添加个人简介
            first_line = optimized.split('\n')[0]
            optimized = optimized.replace(first_line,
                                          f"{first_line}\n\n个人简介\n具备扎实的专业基础和丰富的实践经验，善于团队协作，持续学习新技术，追求卓越的工作成果。", 1)

    # 确保有良好的段落分隔
    optimized = optimized.replace('\n\n\n', '\n\n')

    return optimized


# 构建优化提示词
def build_optimization_prompt(resume_content: str, target_position: str = None, focus_area: str = None):
    prompt = f"""你是一位专业的简历优化助手，请帮我优化以下简历内容：

原始简历内容：
{resume_content}
"""

    if target_position:
        prompt += f"\n目标职位：{target_position}\n"

    if focus_area:
        area_map = {
            "skills": "技能描述",
            "experience": "工作/实习经历",
            "format": "格式和结构",
            "overall": "整体优化"
        }
        prompt += f"重点关注：{area_map.get(focus_area, '整体优化')}\n"

    prompt += """
请提供以下内容：
1. 优化后的简历内容（保持专业性，突出成果和数据）
2. 具体的优化建议
3. 改进的章节列表
4. 用JSON格式返回，格式如下：
{
    "optimized_content": "优化后的完整简历内容",
    "suggestions": ["建议1", "建议2", "建议3"],
    "improved_sections": ["改进的章节1", "改进的章节2"]
}

请确保返回的内容是纯JSON格式，不要包含其他文字。"""
    return prompt


@app.get("/")
async def root():
    return {"message": "Resume Optimizer API is running", "status": "healthy"}


@app.post("/optimize", response_model=OptimizationResult)
async def optimize_resume(request: OptimizeRequest):
    """统一的简历优化接口：内容分析 + 模板应用 + 智能优化"""
    try:
        score_before = calculate_resume_score(request.content)

        # 第一步：如果选择了模板，先应用模板格式化
        if request.template_id:
            template = get_template(request.template_id)
            if not template:
                raise HTTPException(status_code=404, detail=f"Template {request.template_id} not found")

            formatted_content = apply_template(request.content, request.template_id)
        else:
            formatted_content = format_with_default_structure(request.content)

        # 第二步：对格式化后的内容进行AI优化
        prompt = build_optimization_prompt(
            formatted_content,
            request.target_position,
            request.focus_area
        )

        try:
            # 使用Ollama进行优化
            response = ollama.chat(model='qwen2.5', messages=[
                {
                    'role': 'system',
                    'content': '你是一位专业的简历优化助手，总是以JSON格式返回结果。'
                },
                {
                    'role': 'user',
                    'content': prompt
                }
            ])

            # 解析响应
            result_text = response['message']['content']

            # 尝试提取JSON（处理可能的额外文本）
            import json
            import re

            # 查找JSON部分
            json_match = re.search(r'\{[\s\S]*\}', result_text)
            if json_match:
                json_str = json_match.group(0)
                ai_result = json.loads(json_str)
                optimized = ai_result.get("optimized_content", result_text)
                suggestions = ai_result.get("suggestions", [])
                improved_sections = ai_result.get("improved_sections", [])
            else:
                optimized = result_text
                suggestions = ["内容已优化"]
                improved_sections = ["整体"]

        except Exception as ai_error:
            # 如果AI优化失败，使用简单优化逻辑
            optimized = simple_optimize(formatted_content, request.focus_area)
            suggestions = ["内容已优化"]
            improved_sections = ["整体"]

        # 增强优化建议
        if not suggestions:
            suggestions = ["内容已优化"]
        if not improved_sections:
            improved_sections = ["整体"]

        # 确保格式良好
        if "•" not in optimized and len(optimized) > 100:
            lines = optimized.split('\n')
            optimized = '\n'.join([f"• {line}" if line.strip() else line for line in lines])
            if "格式优化" not in suggestions:
                suggestions.append("优化了格式，增加了项目符号")
                improved_sections.append("格式")

        score_after = calculate_resume_score(optimized)

        return OptimizationResult(
            original_content=request.content,
            optimized_content=optimized,
            suggestions=suggestions,
            improved_sections=improved_sections,
            score_before=score_before,
            score_after=score_after
        )

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

        # 尝试直接解析
        try:
            result_data = json.loads(result_text)
        except json.JSONDecodeError:
            # 如果直接解析失败，尝试提取JSON部分
            json_match = re.search(r'\{[\s\S]*\}', result_text)
            if json_match:
                result_data = json.loads(json_match.group())
            else:
                raise HTTPException(
                    status_code=500,
                    detail="无法解析AI响应，请重试"
                )

        optimized_content = result_data.get('optimized_content', request.content)
        suggestions = result_data.get('suggestions', ['内容已优化'])
        improved_sections = result_data.get('improved_sections', ['整体'])

        # 计算优化后分数
        score_after = calculate_resume_score(optimized_content)

        return OptimizationResult(
            original_content=request.content,
            optimized_content=optimized_content,
            suggestions=suggestions,
            improved_sections=improved_sections,
            score_before=score_before,
            score_after=score_after
        )

    except Exception as ollama_error:
        # 如果Ollama调用失败，提供基于规则的优化作为后备方案
        print(f"Ollama调用失败: {ollama_error}")

        # 规则优化
        optimized = request.content
        suggestions = []
        improved_sections = []

        # 简单的规则优化
        if "负责" in optimized:
            optimized = optimized.replace("负责", "主导")
            suggestions.append("将'负责'改为'主导'，体现领导力")
            improved_sections.append("工作描述")

        if len(optimized) < 200:
            optimized += "\n\n补充：具备良好的团队协作能力和问题解决能力。"
            suggestions.append("增加了软技能描述")
            improved_sections.append("个人特质")

        if "•" not in optimized:
            # 添加项目符号
            lines = optimized.split('\n')
            optimized = '\n'.join([f"• {line}" if line.strip() else line for line in lines])
            suggestions.append("优化了格式，增加了项目符号")
            improved_sections.append("格式")

        score_after = calculate_resume_score(optimized)

        return OptimizationResult(
            original_content=request.content,
            optimized_content=optimized,
            suggestions=suggestions or ["内容已优化"],
            improved_sections=improved_sections or ["整体"],
            score_before=score_before,
            score_after=score_after
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
async def health_check():
    # 检查Ollama连接
    try:
        ollama.list()
        return {"status": "healthy", "ollama": "connected"}
    except:
        return {"status": "degraded", "ollama": "disconnected"}


# 模板相关接口
@app.get("/templates")
async def get_all_templates():
    """获取所有可用模板"""
    templates = list_templates()
    return {"templates": templates, "total": len(templates)}


@app.post("/apply-template", response_model=TemplateResult)
async def apply_resume_template(request: TemplateRequest):
    """应用模板到简历（新流程：先输入内容，再应用模板）"""
    try:
        template = get_template(request.template_id)
        if not template:
            raise HTTPException(status_code=404, detail=f"Template {request.template_id} not found")

        # 应用模板（解析用户内容并按模板结构重新组织）
        template_content = apply_template(request.content, request.template_id)

        return TemplateResult(
            original_content=request.content,
            template_content=template_content,
            template_id=template.template_id,
            template_name=template.name,
            sections=[s["name"] for s in template.structure["sections"]]
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/format-resume", response_model=FormatResult)
async def format_resume(request: FormatRequest):
    """格式化简历（支持选择模板或使用默认格式）"""
    try:
        if request.template_id:
            # 使用指定模板格式化
            template = get_template(request.template_id)
            if not template:
                raise HTTPException(status_code=404, detail=f"Template {request.template_id} not found")

            formatted_content = apply_template(request.content, request.template_id)
            template_used = template.name
        else:
            # 使用默认结构格式化（智能分割）
            formatted_content = format_with_default_structure(request.content)
            template_used = None

        # 检测找到的章节
        from templates import parse_resume_content
        parsed_sections = parse_resume_content(request.content)
        sections_found = [key for key, value in parsed_sections.items() if value]

        return FormatResult(
            formatted_content=formatted_content,
            template_used=template_used,
            sections_found=sections_found
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)

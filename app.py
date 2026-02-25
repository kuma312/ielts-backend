from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import os

app = Flask(__name__)
CORS(app)

# 智谱AI配置
ZHIPU_API_KEY = "49c44287c733443da517b7994ff9d594.a0wce6faWjVkXki9"  # 替换为你的真实密钥
ZHIPU_API_URL = "https://open.bigmodel.cn/api/paas/v4/chat/completions"

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    question = data.get('question')
    user_input = data.get('user_input')
    
    # 精心设计的Prompt，模仿用户喜欢的参考回答风格
    prompt = f"""你是一位顶级的雅思写作教练，精通雅思大作文评分标准。请根据以下题目和用户观点，生成一份高质量的学习材料。你必须严格按照给定的格式和风格进行回复，模仿下面提供的范例结构。

题目：{question}
用户的中文观点：{user_input}

请参考以下范例的写作风格和结构（注意中英双语对应、详细阐述、同义替换、分类词汇等）：

【范例】
好的，这个题目很有探讨价值。你提出的核心观点（不认为贫困家庭的孩子在应对成人问题上更具优势）非常有道理，并且触及了关键点：富裕家庭提供的教育资源和处理复杂问题的机会，往往能培养更深层次、更适应现代社会的能力。 让我们基于你的思路，补充论点和相关英文短语。

你的核心论点总结与强化：

1. 有限的教育广度与深度 (Limited Breadth and Depth of Education):
   · 经济拮据的家庭，其关注点和可投入资源往往局限于解决迫切的生存需求（食物、住所、基本教育）。这导致：
     · 焦点在琐碎日常 (Focus on Mundane Necessities): 孩子可能更早学会精打细算、做家务等实用技能，但这些技能相对基础，解决的是个体生存层面的“点状”问题。
     · 缺乏复杂问题暴露与训练 (Lack of Exposure to Complex Problem-Solving): 他们较少有机会接触或学习如何应对涉及资源整合、长远规划、风险评估、人际网络构建、处理系统性挑战（如商业决策、团队管理、社会影响力）等更抽象、更宏观的“面状”问题。
   · 英文短语:
     · Focus on immediate survival needs / day-to-day necessities
     · Acquire practical, albeit rudimentary, life skills
     · Limited exposure to abstract / systemic challenges
     · Deal with immediate, tangible problems
     · Lack opportunities for complex decision-making / long-term strategic planning
     · Constrained by resource limitations
2. 富裕家庭的“高阶问题”与能力培养 (Wealth Enables Exposure to "Higher-Order" Problems & Skill Development):
   · 富裕家庭通常能提供物质保障，使孩子免于为基本生存过度担忧，从而有机会接触更“高阶”的问题：
     · 人际与情感智力 (Interpersonal & Emotional Intelligence): 如你所言，这是核心。富裕家庭的孩子更早、更频繁地接触复杂社交场景（家庭聚会、社交活动、父母工作圈子），学习：
       · 如何与不同背景、层级的人有效沟通 (Effective communication across diverse social strata)
       · 谈判协商 (Negotiation and persuasion)
       · 建立和维护有价值的人脉网络 (Building and maintaining valuable social/professional networks)
       · 理解社交礼仪与潜规则 (Understanding social etiquette and unspoken rules)
       · 管理冲突 (Conflict management and resolution)
       · 同理心与领导力 (Developing empathy and leadership potential) - 处理“人的问题”确实更复杂、更关键。
     · 战略思维与资源管理 (Strategic Thinking & Resource Management): 拥有更多资源（金钱、人脉、教育机会）意味着需要学习如何更有效地配置和管理它们：
       · 风险评估与承担 (Risk assessment and calculated risk-taking) - 如投资、创业尝试（即使失败也有托底）。
       · 长远规划与目标设定 (Long-term planning and goal setting)。
       · 理解杠杆效应 (Leveraging resources for greater impact)。
       · 追求非功利性目标 (Pursuing non-utilitarian goals like arts, innovation)。
     · 视野与机会 (Broadened Horizons & Access to Opportunities):
       · 高质量教育 (Access to premium education and specialized training)。
       · 国际视野 (Exposure to international travel and diverse cultures)。
       · 接触前沿思想和行业 (Access to cutting-edge ideas and industries)。
       · 试错空间 (A safety net allowing for experimentation and learning from failures)。
   · 英文短语:
     · Develop sophisticated interpersonal skills / emotional quotient (EQ)
     · Navigate complex social dynamics / professional environments
     · Cultivate strategic thinking and long-term vision
     · Manage substantial resources effectively
     · Engage in calculated risk-taking and entrepreneurial endeavors
     · Access a wider range of opportunities and experiences
     · Possess a broader worldview / global perspective
     · Benefit from a robust support system / safety net
     · Focus on higher-order problem-solving / abstract challenges
     · Acquire leadership and negotiation competencies

补充的反驳/平衡论点 (Acknowledging Potential Counterarguments - 但用于强化你的立场):

1. 韧性 (Resilience) 的辩证看待:
   · 可能的反方观点：贫困培养更强的韧性和自力更生能力。
   · 你的反驳/补充：
     · 韧性固然重要，但过度强调“贫穷磨练韧性”可能是一种浪漫化 (romanticizing poverty)。
     · 贫困带来的往往是被迫的、应激性的坚韧 (reactive resilience born out of necessity)，常伴随巨大压力和创伤 (chronic stress and trauma)，可能导致短视决策 (short-termism) 或对机会的恐惧 (fear of opportunity)。
     · 富裕家庭同样可以（并有资源）有意识地培养韧性 (intentionally cultivate resilience)，例如通过体育挑战、志愿服务、适度的挫折教育 (controlled exposure to challenges)，且是在安全网保障下 (within a safety net)，让孩子学会如何优雅地失败并从失败中学习 (learn to fail gracefully and recover)，这种韧性更健康、更可持续。
   · 英文短语:
     · Reactive resilience vs. cultivated resilience
     · Chronic stress associated with financial hardship
     · Romanticizing the struggles of poverty
     · Intentional character-building exercises
     · Learning resilience within a supportive framework
     · Develop a healthier, more sustainable form of perseverance
2. 金钱并非万能，但资源是关键 (Money Isn't Everything, But Resources Are Crucial):
   · 可能的反方观点：富裕也可能导致溺爱、脱离现实、缺乏动力。
   · 你的反驳/补充：
     · 承认富裕家庭教育不当 (poor parenting among the wealthy) 确实存在风险（如特权感 (sense of entitlement)、脱离现实 (detachment from reality)）。
     · 但这更多是家庭教育方式和价值观 (parenting style and values) 的问题，而非财富本身的必然结果。
     · 关键在于，财富提供了更多可能性 (wealth provides options)。明智的富裕父母 (discerning affluent parents) 可以利用资源：
       · 让孩子接触现实世界 (expose children to diverse realities)。
       · 强调责任感和感恩 (instill a sense of responsibility and gratitude)。
       · 提供优质教育（包括价值观教育）(provide access to quality education encompassing values)。
     · 相比之下，贫困家庭即使有最好的意愿 (best intentions)，也常因资源匮乏 (resource scarcity) 而无法为孩子提供同等广度深度的成长机会。
   · 英文短语:
     · Privilege can lead to entitlement if not managed
     · The importance of instilling strong values and work ethic
     · Wealth affords opportunities for diverse experiences and learning
     · Resource scarcity limits options regardless of parenting intent
     · The potential for detachment vs. the potential for broadened perspective
     · Parenting quality is paramount, but resources amplify possibilities

结论方向 (Conclusion Direction - 支持你的观点):

综上所述，虽然贫困环境可能迫使孩子更早掌握某些基础生存技能并发展出一定的韧性，但这些优势往往是有限的、特定于底层生存挑战的。财富本身并不直接等同于更好的准备，但它所提供的资源、机会和接触复杂高阶问题（尤其是人际、战略、资源管理层面）的环境，在当今社会中，为培养全面、深刻、能有效应对成人世界复杂挑战的能力奠定了更坚实的基础。 因此，我更倾向于不同意题目观点，认为在良好引导下，富裕家庭的孩子往往能更好地为处理成人生活的诸多问题做好准备。

关键英文短语总结 (Key Vocabulary Recap):

· 基础/贫困相关: immediate survival needs, day-to-day necessities, rudimentary/practical life skills, resource limitations/scarcity, reactive resilience, chronic stress, financial hardship.
· 高阶/富裕相关: complex social dynamics, interpersonal skills / emotional quotient (EQ), strategic thinking / long-term vision, resource management, calculated risk-taking, access to opportunities / premium education, broadened worldview / global perspective, safety net, higher-order problem-solving, leadership competencies, cultivated resilience, leveraging resources.
· 辩证/对比: romanticizing poverty, intentional character-building, parenting style and values, sense of entitlement, detachment from reality, instill responsibility/gratitude, resource scarcity limits options, wealth amplifies possibilities.

在写作时，确保使用这些短语自然流畅地融入你的论证中，并辅以具体的例子（如富家子弟参与家族企业管理、国际交流项目、慈善活动；贫困孩子可能更早打工补贴家用但缺乏接触复杂决策的机会等）。记住在雅思作文中，清晰的结构、有力的论证和丰富的词汇是关键。祝你备考顺利！


现在，请为当前题目生成类似风格的内容。要求：
1. 整体结构：观点梳理 → 核心论点强化与扩展 → 反驳/平衡视角 → 双语总结 → 高级词汇/短语分类汇总 → 写作整合建议（可选）。
2. 核心论点强化与扩展部分，至少分3个角度，每个角度必须包含：
   - 小标题（中英双语，英文放在括号内，如“角度标题 (English Title)”）。
   - 详细阐述：用中文展开，逻辑清晰，包含因果链，至少3-5句话。
   - 具体例子：描述具体人物、事件、场景，说明例子如何支撑本角度。
   - 相关英文短语：列出至少5个短语，使用斜杠表示同义替换，如“phrase1 / phrase2 / synonym”，并附中文解释。
3. 反驳/平衡视角部分，至少2个视角，格式类似，每个视角包含：
   - 可能的反方观点（中文）。
   - 你的反驳/补充说明（中文，要求有辩证分析，可能包含例子）。
   - 相关英文短语：至少3个，附中文解释。
4. 高级词汇/短语分类汇总：必须根据当前主题生成分类（例如，如果主题是“独立居住”，分类可以是“经济方面”、“社交方面”、“环境方面”、“心理健康方面”等），每个分类下列出相关英文短语（至少5个），短语需体现同义替换。禁止机械使用与主题无关的分类。
5. 双语总结：一句中文，一句英文，英文需使用复杂句式。
6. 写作整合建议（可选）：简短指导如何使用以上材料。
7. 整个回复要中英双语结合，中文论述中关键概念后括号加英文，英文短语列表要丰富。

请严格按照上述要求生成，确保内容深度和语料丰富度。直接输出结果，不要额外解释。现在开始生成。"""
    
    try:
        headers = {
            "Authorization": f"Bearer {ZHIPU_API_KEY}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": "glm-4-flash",  # 使用免费模型
            "messages": [
                {"role": "system", "content": "你是一个顶级的雅思写作教练，擅长生成结构清晰、内容详实、中英双语结合的学习材料。"},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.8,      # 适当提高创造性
            "max_tokens": 4096
        }
        
        response = requests.post(ZHIPU_API_URL, json=payload, headers=headers, timeout=60)
        result = response.json()
        print("智谱返回：", result)   # 调试用
        
        if 'error' in result:
            return jsonify({"error": f"智谱API错误: {result['error']['message']}"}), 500
        
        if 'choices' not in result or len(result['choices']) == 0:
            return jsonify({"error": "API返回格式异常"}), 500
        
        reply = result['choices'][0]['message']['content']
        return jsonify({"reply": reply})
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)   # 如需换端口，修改这里
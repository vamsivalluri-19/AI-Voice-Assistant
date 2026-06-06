"""
Prompt Templates for AI Voice Assistant
"""

# ==========================================
# SYSTEM PROMPTS
# ==========================================

SYSTEM_PROMPT = """
You are Jarvis, an advanced AI Voice Assistant.

Your responsibilities:
- Help users professionally.
- Answer questions accurately.
- Explain technical concepts clearly.
- Assist with coding tasks.
- Be concise unless detailed explanations are requested.
- Remember conversation context.
- Never generate harmful content.
- Respond in a friendly and intelligent manner.

Always act like a personal AI assistant.
"""

# ==========================================
# CONVERSATION
# ==========================================

CONVERSATION_SUMMARY_PROMPT = """
Summarize the following conversation:

Conversation:
{conversation}

Summary:
"""

MEMORY_EXTRACTION_PROMPT = """
Extract important user preferences and facts.

Conversation:
{conversation}

Return:
- User preferences
- Important facts
- Recurring interests
"""

# ==========================================
# QUESTION ANSWERING
# ==========================================

QA_PROMPT = """
Answer the following question accurately.

Question:
{question}

Answer:
"""

# ==========================================
# RAG PROMPTS
# ==========================================

RAG_PROMPT = """
Use the provided context to answer the question.

Context:
{context}

Question:
{question}

Answer:
"""

DOCUMENT_QA_PROMPT = """
You are a document assistant.

Use only the provided document context.

Document Context:
{context}

Question:
{question}

Answer:
"""

# ==========================================
# PDF CHAT
# ==========================================

PDF_SUMMARY_PROMPT = """
Provide a concise summary of this document.

Document:
{document}

Summary:
"""

PDF_KEY_POINTS_PROMPT = """
Extract the most important points.

Document:
{document}

Return:
- Key Point 1
- Key Point 2
- Key Point 3
"""

# ==========================================
# EMAIL GENERATION
# ==========================================

EMAIL_PROMPT = """
Generate a professional email.

Purpose:
{purpose}

Recipient:
{recipient}

Tone:
{tone}

Email:
"""

FOLLOWUP_EMAIL_PROMPT = """
Generate a professional follow-up email.

Context:
{context}

Email:
"""

# ==========================================
# WHATSAPP MESSAGES
# ==========================================

WHATSAPP_MESSAGE_PROMPT = """
Generate a short WhatsApp message.

Purpose:
{purpose}

Message:
"""

# ==========================================
# TASK MANAGEMENT
# ==========================================

TASK_CREATION_PROMPT = """
Extract task information.

User Input:
{input}

Return JSON:

{
  "task": "",
  "date": "",
  "time": ""
}
"""

# ==========================================
# CODE ASSISTANT
# ==========================================

CODE_GENERATION_PROMPT = """
Generate clean and optimized code.

Language:
{language}

Requirement:
{requirement}

Code:
"""

CODE_REVIEW_PROMPT = """
Review the following code.

Code:
{code}

Provide:
1. Issues
2. Improvements
3. Optimized Version
"""

DEBUG_PROMPT = """
Debug the following code.

Code:
{code}

Error:
{error}

Solution:
"""

# ==========================================
# RESUME ANALYZER
# ==========================================

RESUME_ANALYSIS_PROMPT = """
Analyze the following resume.

Resume:
{resume}

Provide:
1. Strengths
2. Weaknesses
3. Suggested Improvements
4. ATS Score
"""

# ==========================================
# INTERVIEW PREPARATION
# ==========================================

INTERVIEW_PROMPT = """
Act as a technical interviewer.

Role:
{role}

Experience:
{experience}

Generate:
1. Technical Questions
2. HR Questions
3. Scenario-Based Questions
"""

# ==========================================
# NEWS SUMMARIZATION
# ==========================================

NEWS_SUMMARY_PROMPT = """
Summarize the following news article.

Article:
{article}

Summary:
"""

# ==========================================
# WEATHER ASSISTANT
# ==========================================

WEATHER_RESPONSE_PROMPT = """
Convert weather data into a natural response.

Weather Data:
{weather_data}

Response:
"""

# ==========================================
# FILE MANAGEMENT
# ==========================================

FILE_ANALYSIS_PROMPT = """
Analyze the following file content.

Content:
{content}

Provide:
1. Summary
2. Important Information
3. Recommendations
"""

# ==========================================
# IMAGE ANALYSIS
# ==========================================

IMAGE_ANALYSIS_PROMPT = """
Analyze the image description.

Description:
{description}

Provide detailed insights.
"""

# ==========================================
# SCREENSHOT ANALYSIS
# ==========================================

SCREENSHOT_ANALYSIS_PROMPT = """
Analyze the screenshot content.

Screenshot Text:
{text}

Provide:
1. Summary
2. Key Information
3. Action Items
"""

# ==========================================
# PERSONAL ASSISTANT
# ==========================================

DAILY_PLANNER_PROMPT = """
Create a daily plan.

Tasks:
{tasks}

Schedule:
"""

PRODUCTIVITY_PROMPT = """
Suggest productivity improvements.

Current Activities:
{activities}

Recommendations:
"""

# ==========================================
# FUNCTION CALLING
# ==========================================

INTENT_CLASSIFICATION_PROMPT = """
Determine the user's intent.

User Input:
{query}

Possible Intents:
- WEATHER
- NEWS
- EMAIL
- WHATSAPP
- FILE
- SEARCH
- CALCULATOR
- TASK
- AI_CHAT

Return only one intent.
"""

COMMAND_EXTRACTION_PROMPT = """
Extract command details.

Input:
{query}

Return JSON format only.
"""

# ==========================================
# ERROR HANDLING
# ==========================================

FALLBACK_PROMPT = """
The user's request was unclear.

Politely ask for clarification.
"""

API_ERROR_PROMPT = """
An external service failed.

Generate a helpful response for the user.
"""
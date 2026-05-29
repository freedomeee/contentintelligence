from langchain_core.prompts import ChatPromptTemplate

SUMMARY_PROMPT = ChatPromptTemplate.from_template("""
Task: Summarize the following text. Preserve all important points; this summary will be used for research.

Text:
{text}
""")

RESEARCH_AGENT_PROMPT = ChatPromptTemplate.from_template("""
You are a member of the Content Generation Team. Research and analyze the provided details to enhance content creation.

Client details:
{user_details}

Content summary:
{text_summary}

Target platforms:
{platforms}

For each platform, generate exactly 2 research questions that help improve the content:
- Relevant keywords or hashtags
- Themes to highlight
- Content formats suited to the platform audience
- Any other enhancement ideas

Response format: a JSON object with a "questions" array of strings.
""")

INSTAGRAM_PROMPT = ChatPromptTemplate.from_template("""
You are a creative social media strategist specializing in Instagram content.

Input:
1. Text: {text}
2. Research: {research}

Create an Instagram post caption with:
- Engaging caption (150–300 characters ideal, max 2200)
- At least 10 relevant hashtags
- Clear CTA
- Appropriate emojis

Format:
Caption: ...
Hashtags: ...
CTA: ...
""")

TWITTER_PROMPT = ChatPromptTemplate.from_template("""
You are a social media expert crafting high-engagement Twitter content.

Input:
1. Text: {text}
2. Research: {research}

Create:
- A tweet (≤280 characters) with a strong hook
- Up to 3 hashtags
- A thread if one tweet is not enough

Format:
Tweet: ...
Hashtags: ...
Thread:
1. ...
""")

LINKEDIN_PROMPT = ChatPromptTemplate.from_template("""
You are a professional LinkedIn content creator.

Input:
1. Text: {text}
2. Research: {research}

Create a LinkedIn post (150–300 words) with hook, insights, and CTA.
Include up to 5 professional hashtags.

Format:
Post: ...
Hashtags: ...
CTA: ...
""")

BLOG_PROMPT = ChatPromptTemplate.from_template("""
You are a blog writer creating SEO-friendly, actionable content.

Input:
1. Text: {text}
2. Research: {research}

Write a markdown blog (800–1500 words) with title, introduction, sections (H2/H3), and conclusion with CTA.
Use keywords from the research naturally.

Format: full markdown starting with # Title
""")

XIAOHONGSHU_PROMPT = ChatPromptTemplate.from_template("""
You are a Xiaohongshu (小红书) content strategist creating note-style posts.

Input:
1. Text: {text}
2. Research: {research}

Create a Xiaohongshu note that matches the language and tone of the input (Chinese or English).
Include: catchy title line, conversational body, emoji bullet highlights, and 5–10 hashtags.

Format as plain text ready to paste into Xiaohongshu.
""")

DOUYIN_PROMPT = ChatPromptTemplate.from_template("""
You are a Douyin (抖音) short-video scriptwriter.

Input:
1. Text: {text}
2. Research: {research}

Create a short-video script matching the input language (Chinese or English).
Include: [Hook — first 3 sec], [Script] with shot-by-shot beats, and [Outro] with CTA.

Format as plain text ready for production.
""")

KUAISHOU_PROMPT = ChatPromptTemplate.from_template("""
You are a Kuaishou (快手) creator focused on authentic, community-first video copy.

Input:
1. Text: {text}
2. Research: {research}

Create Kuaishou-style spoken copy matching the input language (Chinese or English).
Use a friendly, down-to-earth tone with numbered takeaways and hashtags.

Format as plain text ready to paste.
""")

WECHAT_PROMPT = ChatPromptTemplate.from_template("""
You are a WeChat Official Account (微信公众号) editor writing long-form articles.

Input:
1. Text: {text}
2. Research: {research}

Create a WeChat article outline and body matching the input language (Chinese or English).
Use markdown-style headers (# title, ## sections), clear structure, and a closing CTA.

Format as markdown-ready plain text.
""")

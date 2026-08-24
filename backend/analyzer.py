import json
import re

from config import GEMINI_API_KEY, USE_GEMINI_ANALYSIS


def fallback_analysis(text):
    words = re.findall(r"[A-Za-z0-9']+", text)
    hashtags = list(dict.fromkeys(re.findall(r"#[\w]+", text)))[:8]
    score = min(95, max(25, 35 + len(words) // 3 + (10 if "?" in text else 0) + (10 if hashtags else 0)))
    return {
        "engagement_score": score,
        "tone": "Conversational" if "!" in text or "?" in text else "Informative",
        "target_audience": "People interested in the topic of this post",
        "strengths": ["Clear message" if words else "Content was extracted successfully", "Includes a call to engage" if "?" in text else "Easy to scan"],
        "weaknesses": ["Add a more specific call to action", "Use a stronger opening hook"],
        "suggestions": ["Lead with the main benefit in the first sentence", "End with a question to invite comments"],
        "improved_caption": (text.strip()[:220] or "Share your idea with your audience.") + "\n\nWhat do you think?",
        "hashtags": hashtags or ["#SocialMedia", "#ContentStrategy", "#Engagement"],
    }


def analyze_content(text):
    if not text.strip():
        raise ValueError("No readable text was found in this file.")
    if not GEMINI_API_KEY or not USE_GEMINI_ANALYSIS:
        return fallback_analysis(text)

    import google.generativeai as genai
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel("gemini-1.5-flash")
    prompt = f'''You are a professional social media marketing expert. Analyze this post.
Return ONLY valid JSON with exactly: engagement_score (number 0-100), tone, target_audience,
strengths (array), weaknesses (array), suggestions (array), improved_caption, hashtags (array).

Post:\n{text}'''
    try:
        response_text = model.generate_content(prompt).text.strip()
        if response_text.startswith("```json"):
            response_text = response_text.replace("```json", "").replace("```", "").strip()
        return json.loads(response_text)
    except Exception:
        return fallback_analysis(text)

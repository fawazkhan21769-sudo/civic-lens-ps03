# scripts/rule_analyzer.py

# Keywords commonly found in social media rumors, viral clickbait, and phishing
KEYWORDS = [
    "warning", "share fast", "urgent", "viral karo", "big news", 
    "hot news", "forward kariye", "click the link below", "100% free", 
    "miracle", "shocking secret", "tap this link", "guaranteed"
]

def analyse_text_rules(text: str) -> dict:
    c = 0
    k = []
    text_lower = text.lower()  # Handle case sensitivity cleanly

    # 1. Exclamation Check
    if text.count("!") > 1:
        c += 10
        k.append("Excessive exclamation marks (!) used")

    # 2. Keyword Search
    for word in KEYWORDS:
        if word in text_lower:
            c += 20
            k.append(f"Marked keyword found: '{word}'")

    # 3. All-Caps Check (Over-capitalization)
    if text.isupper() and len(text) > 5:
        c += 30
        k.append("Over capitalization (All Caps)")

    # 4. Text Length Check
    if len(text) > 150:
        c += 5
        k.append("Unusually long promotional/forwarded message")

    # 5. Link Detection
    if "http://" in text_lower or "https://" in text_lower or "bit.ly" in text_lower:
        c += 40
        k.append("Unverified or shortened web link detected")

    # Cap rule score at 100 max
    fc = min(c, 100)
    
    return {
        "text_rule_risk": fc,
        "risk_lev": "HIGH" if fc >= 50 else ("MEDIUM" if fc >= 25 else "LOW"),
        "reason": k
    }

# Alias mapping for seamless backend integration
analyze_text_rules = analyse_text_rules

if __name__ == "__main__":
    test_input = "URGENT: Free recharge offer! Click http://bit.ly/test now!"
    result = analyse_text_rules(test_input)
    print("Rule Analyzer Output:", result)

# AI Content QA System

sample_content = """
Boost your business with our AI marketing solution.

Our platform helps businesses automate workflows, improve customer engagement, and increase productivity.

Contact us today to get started.
"""

seo_keyword = "AI marketing"

def check_seo(content, keyword):
    return keyword.lower() in content.lower()

def check_cta(content):
    cta_words = ["contact us", "get started", "book a call", "sign up"]
    return any(word in content.lower() for word in cta_words)

def check_length(content):
    return len(content.split()) >= 20

def check_tone(content):
    professional_words = ["solution", "business", "productivity", "engagement"]
    matches = sum(word in content.lower() for word in professional_words)
    return matches >= 2

# Run checks
seo_result = check_seo(sample_content, seo_keyword)
cta_result = check_cta(sample_content)
length_result = check_length(sample_content)
tone_result = check_tone(sample_content)

# Score calculation
score = 0

if seo_result:
    score += 25

if cta_result:
    score += 25

if length_result:
    score += 25

if tone_result:
    score += 25

# Output
print("=" * 40)
print(" AI CONTENT QA REPORT ")
print("=" * 40)

print(f"SEO Keyword Check: {'✅ PASS' if seo_result else '❌ FAIL'}")
print(f"CTA Check: {'✅ PASS' if cta_result else '❌ FAIL'}")
print(f"Content Length Check: {'✅ PASS' if length_result else '❌ FAIL'}")
print(f"Professional Tone Check: {'✅ PASS' if tone_result else '❌ FAIL'}")

print("\nOverall Score:", score, "/ 100")

if score >= 75:
    print("Status: CONTENT APPROVED")
else:
    print("Status: NEEDS IMPROVEMENT")

print("=" * 40)